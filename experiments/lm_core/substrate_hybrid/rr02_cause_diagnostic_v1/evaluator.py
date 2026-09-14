"""Saved-data validation and diagnostic contrasts; never imported by worker."""
import itertools
import json
import math

from experiments.lm_core.substrate_hybrid.rr02_composition_v1.evaluator import truth, rulers
from . import protocol as P

TOLERANCE = 1e-4


def key(context):
    return json.dumps(context, sort_keys=True)


def finite(value):
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ValueError("nonfinite or nonnumeric score")
    return value


def exact_fields(value, fields):
    if type(value) is not dict or set(value) != set(fields.split()):
        raise ValueError("noncanonical fields")


def counts(value):
    exact_fields(value, "full reference greedy")
    if any(type(v) is not int or v < 0 for v in value.values()):
        raise ValueError("invalid forward counts")


def validate_results(rows, eos):
    if type(eos) is not int or not 0 <= eos < 2**31:
        raise ValueError("invalid EOS identity")
    if type(rows) is not list or len(rows) != 164:
        raise ValueError("wrong context census")
    for row, expected in zip(rows, P.contexts(), strict=True):
        exact_fields(row, "context prompt prompt_ids scores generation forward_counts")
        P.validate(row["context"])
        if row["context"] != expected or row["prompt"] != P.prompt(expected):
            raise ValueError("context order/identity or prompt drift")
        P.token_ids(row["prompt_ids"])
        if len(row["prompt_ids"]) + 8 > 256:
            raise ValueError("oversized context")
        if type(row["scores"]) is not list or len(row["scores"]) != 3:
            raise ValueError("wrong encoding census")
        for record, name in zip(row["scores"], P.ENCODINGS, strict=True):
            exact_fields(record, "encoding suffixes margin_total margin_mean action_total action_mean")
            if record["encoding"] != name or type(record["suffixes"]) is not list or len(record["suffixes"]) != 2:
                raise ValueError("encoding/continuation drift")
            for suffix, text, expected_ids in zip(record["suffixes"], P.ENCODINGS[name], P.SUFFIX_IDS[name], strict=True):
                exact_fields(suffix, "text ids joint_ids full_logps reference_logps total mean")
                P.token_ids(suffix["ids"])
                P.token_ids(suffix["joint_ids"])
                if suffix["text"] != text or suffix["ids"] != expected_ids:
                    raise ValueError("suffix token/text drift")
                for field in ("full_logps", "reference_logps"):
                    values = suffix[field]
                    if type(values) is not list or len(values) != len(expected_ids):
                        raise ValueError("wrong token score census")
                    for value in values:
                        finite(value)
                total, mean = finite(suffix["total"]), finite(suffix["mean"])
                if abs(total - math.fsum(suffix["full_logps"])) > TOLERANCE or mean != total / len(expected_ids):
                    raise ValueError("score aggregation drift")
                # Reference disagreement remains data; NEVER replace scores or
                # reject a finite, structurally complete disagreeing row here.
            for aggregate in ("total", "mean"):
                if finite(record["margin_" + aggregate]) != record["suffixes"][1][aggregate] - record["suffixes"][0][aggregate]:
                    raise ValueError("score margin drift")
                action = record["action_" + aggregate]
                if type(action) is not bool or action is not (record["suffixes"][1][aggregate] > record["suffixes"][0][aggregate]):
                    raise ValueError("score action/tie drift")
        generation = row["generation"]
        exact_fields(generation, "ids text action stop first_top5")
        P.token_ids(generation["ids"])
        ids = generation["ids"]
        if len(ids) > 8 or eos in ids[:-1]:
            raise ValueError("greedy token/EOS census")
        if generation["stop"] == "eos":
            if ids[-1] != eos:
                raise ValueError("false EOS claim")
        elif generation["stop"] != "limit" or len(ids) != 8 or eos in ids:
            raise ValueError("false generation limit claim")
        if generation["action"] is not P.parse_answer(generation["text"]):
            raise ValueError("greedy parser drift")
        top = generation["first_top5"]
        if type(top) is not list or len(top) != 5:
            raise ValueError("top-five census")
        for token in top:
            exact_fields(token, "id logp text")
            P.token_ids([token["id"]])
            finite(token["logp"])
            if type(token["text"]) is not str:
                raise ValueError("token text type")
        if len({v["id"] for v in top}) != 5 or [v["logp"] for v in top] != sorted((v["logp"] for v in top), reverse=True):
            raise ValueError("top-five identity/order")
        counts(row["forward_counts"])
        if row["forward_counts"] != dict(full=6, reference=9, greedy=len(ids)):
            raise ValueError("per-context forward census")
    return rows


def action(row, encoding, aggregation):
    if encoding == "greedy":
        return row["generation"]["action"]
    return next(r["action_" + aggregation] for r in row["scores"] if r["encoding"] == encoding)


def cell(rows, fmt, wording, encoding, aggregation):
    selected = [r for r in rows if r["context"].get("kind") == "composition" and
                r["context"]["format"] == fmt and r["context"]["wording"] == wording]
    known = [r for r in selected if r["context"]["query"]["amber"] is not None]
    by_q = {key(r["context"]["query"]): action(r, encoding, aggregation) for r in selected}
    actions = [action(r, encoding, aggregation) for r in known]
    correct = sum(a is truth(r["context"]["query"]) for a, r in zip(actions, known, strict=True))
    pairs = []
    for a, b, order, ops in itertools.product((False, True), (False, True), (0, 1),
                                             (("both", "not_both"), ("either", "neither"))):
        values = [by_q[key(dict(amber=a, violet=b, operation=op, order=order))] for op in ops]
        pairs.append(all(type(v) is bool for v in values) and values[0] is not values[1])
    consistent = []
    for a, b, op in itertools.product((False, True), (False, True), P.INSTRUCTIONS):
        values = [by_q[key(dict(amber=a, violet=b, operation=op, order=order))] for order in (0, 1)]
        consistent.append(all(type(v) is bool for v in values) and values[0] is values[1])
    masked = sum(by_q[key(dict(r["context"]["query"], amber=None, violet=None))] is truth(r["context"]["query"])
                 for r in known)
    strata = [dict(operation=op, order=order, denominator=4,
                   correct=sum(action(r, encoding, aggregation) is truth(r["context"]["query"])
                               for r in known if r["context"]["query"]["operation"] == op and
                               r["context"]["query"]["order"] == order))
              for op, order in itertools.product(P.INSTRUCTIONS, (0, 1))]
    return dict(format=fmt, wording=wording, encoding=encoding, aggregation=aggregation,
                correct=correct, denominator=32, parsed=sum(a is not None for a in actions),
                true=sum(a is True for a in actions), false=sum(a is False for a in actions),
                complement_reversals=sum(pairs), order_consistent=sum(consistent),
                both_unknown_correct=masked, both_unknown_denominator=32, strata=strata)


def summarize(rows, eos):
    validate_results(rows, eos)
    cells = [cell(rows, fmt, wording, encoding, aggregation)
             for fmt, wording, encoding, aggregation in itertools.product(P.FORMATS, P.WORDINGS, P.ENCODINGS, ("total", "mean"))]
    greedy = [cell(rows, fmt, wording, "greedy", None) for fmt, wording in itertools.product(P.FORMATS, P.WORDINGS)]
    copies = [dict(format=r["context"]["format"], requested=r["context"]["value"], encoding=enc,
                   aggregation=agg, action=action(r, enc, agg), correct=action(r, enc, agg) is r["context"]["value"])
              for r in rows if r["context"]["kind"] == "copy"
              for enc, agg in [*itertools.product(P.ENCODINGS, ("total", "mean")), ("greedy", None)]]
    log_errors, sum_errors, boundary_mismatches = [], [], 0
    for row in rows:
        for record in row["scores"]:
            for suffix in record["suffixes"]:
                log_errors.extend(abs(a - b) for a, b in zip(suffix["full_logps"], suffix["reference_logps"], strict=True))
                sum_errors.append(abs(suffix["total"] - math.fsum(suffix["reference_logps"])))
                boundary_mismatches += suffix["joint_ids"] != row["prompt_ids"] + suffix["ids"]
    contrasts = []
    def contrast(name, left, right):
        if len(left) != 32 or len(right) != 32:
            raise ValueError("contrast denominator")
        contrasts.append(dict(name=name, denominator=32,
                              different=sum(a is not b for a, b in zip(left, right, strict=True)),
                              left_unparsed=sum(a is None for a in left), right_unparsed=sum(a is None for a in right)))
    def vector(fmt, wording, enc, agg):
        return [action(r, enc, agg) for r in rows if r["context"]["kind"] == "composition" and
                r["context"]["format"] == fmt and r["context"]["wording"] == wording and
                r["context"]["query"]["amber"] is not None]
    for fmt, wording in itertools.product(P.FORMATS, P.WORDINGS):
        for enc in P.ENCODINGS:
            contrast(f"aggregation:{fmt}:{wording}:{enc}", vector(fmt, wording, enc, "total"), vector(fmt, wording, enc, "mean"))
            for agg in ("total", "mean"):
                contrast(f"greedy:{fmt}:{wording}:{enc}:{agg}", vector(fmt, wording, "greedy", None), vector(fmt, wording, enc, agg))
        for a, b in itertools.combinations(P.ENCODINGS, 2):
            for agg in ("total", "mean"):
                contrast(f"encoding:{fmt}:{wording}:{a}:{b}:{agg}", vector(fmt, wording, a, agg), vector(fmt, wording, b, agg))
    for enc, agg in [*itertools.product(P.ENCODINGS, ("total", "mean")), ("greedy", None)]:
        for wording in P.WORDINGS:
            contrast(f"format:{wording}:{enc}:{agg}", vector("plain", wording, enc, agg), vector("native", wording, enc, agg))
        for fmt in P.FORMATS:
            contrast(f"wording:{fmt}:{enc}:{agg}", vector(fmt, "original", enc, agg), vector(fmt, "explicit_rules", enc, agg))
    return dict(status="diagnostic_complete", readiness_qualified=False, cells=cells, greedy=greedy,
                copies=copies, contrasts=contrasts, rulers=rulers(),
                reference=dict(tolerance=TOLERANCE, max_token_error=max(log_errors), max_sum_error=max(sum_errors),
                               token_comparisons=len(log_errors), continuation_comparisons=len(sum_errors),
                               agreement=max(log_errors + sum_errors) <= TOLERANCE),
                joint_tokenization_mismatches=boundary_mismatches,
                forward_counts={k: sum(r["forward_counts"][k] for r in rows) for k in ("full", "reference", "greedy")})


def history_comparison(saved, fmt, rows):
    previous = {key(r["query"]): r for r in saved["model"]["rows"]}
    complete = [r for r in saved["model"]["rows"] if r["query"]["amber"] is not None and r["query"]["violet"] is not None]
    means = [r["scores"][1] / len(r["suffix_ids"][1]) > r["scores"][0] / len(r["suffix_ids"][0]) for r in complete]
    differences = []
    for row in rows:
        ctx = row["context"]
        if ctx["kind"] == "composition" and ctx["format"] == fmt and ctx["wording"] == "original":
            old = previous[key(ctx["query"])]
            differences.extend(abs(s["total"] - old_value) for s, old_value in zip(row["scores"][0]["suffixes"], old["scores"], strict=True))
    return dict(format=fmt, saved_complete_correct=saved["summary"]["complete"]["correct"], denominator=32,
                diagnostic_mean_correct=sum(v is truth(r["query"]) for v, r in zip(means, complete, strict=True)),
                diagnostic_mean_action_changes=sum(v is not r["action"] for v, r in zip(means, complete, strict=True)),
                remeasured_contexts=40, max_raw_score_difference=max(differences),
                reproduction_within_tolerance=max(differences) <= TOLERANCE,
                historical_verdict_changed=False)
