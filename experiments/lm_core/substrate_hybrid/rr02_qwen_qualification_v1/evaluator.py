"""Finite qualification gates; never imported by model or public protocol."""
import itertools
import math
from experiments.lm_core.substrate_hybrid.rr02_composition_v1 import evaluator as old
from . import protocol as P

TOLERANCE = 1e-4


def fields(value, names):
    if type(value) is not dict or set(value) != set(names.split()):
        raise ValueError("noncanonical record fields")


def finite(value):
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ValueError("invalid numeric score")
    return value


def counts(value):
    fields(value, "full reference greedy")
    if any(type(v) is not int or v < 0 for v in value.values()):
        raise ValueError("invalid forward count")


def validate(rows):
    if type(rows) is not list or len(rows) != 74:
        raise ValueError("incomplete/extra row census")
    for row, context in zip(rows, P.contexts(), strict=True):
        fields(row, "context prompt prompt_ids suffix_ids joint_ids scores reference margin action generation forward_counts")
        P.validate(row["context"])
        if row["context"] != context or row["prompt"] != P.prompt(context):
            raise ValueError("context or literal prompt drift")
        P.token_ids(row["prompt_ids"])
        if len(row["prompt_ids"]) + 8 > 256:
            raise ValueError("prompt exceeds generation cap")
        if type(row["suffix_ids"]) is not list or len(row["suffix_ids"]) != 2:
            raise ValueError("continuation census")
        for suffix in row["suffix_ids"]:
            P.token_ids(suffix)
        if row["suffix_ids"] != list(P.SUFFIX_IDS):
            raise ValueError("single-token continuation drift")
        if type(row["joint_ids"]) is not list or len(row["joint_ids"]) != 2:
            raise ValueError("joint token census")
        for joint in row["joint_ids"]:
            P.token_ids(joint)
        if row["joint_ids"] != [row["prompt_ids"] + s for s in P.SUFFIX_IDS]:
            raise ValueError("joint token mismatch")
        for key in ("scores", "reference"):
            if type(row[key]) is not list or len(row[key]) != 2:
                raise ValueError("score census")
            for value in row[key]:
                finite(value)
        if finite(row["margin"]) != row["scores"][1] - row["scores"][0]:
            raise ValueError("margin drift")
        if type(row["action"]) is not bool or row["action"] is not (row["scores"][1] > row["scores"][0]):
            raise ValueError("scoring/tie action drift")
        g = row["generation"]
        fields(g, "ids text answer_text action stop first_top5")
        P.token_ids(g["ids"])
        if len(g["ids"]) > 8 or P.EOS in g["ids"][:-1]:
            raise ValueError("generation token/EOS drift")
        if g["stop"] == "eos":
            if g["ids"][-1] != P.EOS:
                raise ValueError("false EOS claim")
        elif g["stop"] != "limit" or len(g["ids"]) != 8 or P.EOS in g["ids"]:
            raise ValueError("false generation cap claim")
        if type(g["text"]) is not str or g["action"] is not P.parse_answer(g["answer_text"]):
            raise ValueError("strict decoder/parser claim drift")
        top = g["first_top5"]
        if type(top) is not list or len(top) != 5:
            raise ValueError("top-five census")
        for token in top:
            fields(token, "id logp text")
            P.token_ids([token["id"]])
            finite(token["logp"])
            if type(token["text"]) is not str:
                raise ValueError("token text type")
        if len({t["id"] for t in top}) != 5 or [t["logp"] for t in top] != sorted((t["logp"] for t in top), reverse=True):
            raise ValueError("top-five identity/order")
        if g["ids"][0] not in {t["id"] for t in top if t["logp"] == top[0]["logp"]}:
            raise ValueError("first greedy token differs from top logit")
        counts(row["forward_counts"])
        if row["forward_counts"] != dict(full=2, reference=1, greedy=len(g["ids"])):
            raise ValueError("per-row forward census")
    return rows


def action(row, mode):
    return row["action"] if mode == "forced" else row["generation"]["action"]


def measurement(rows, mode):
    compose = rows[:72]
    by_query = {old.identity(r["context"]["query"]): r for r in compose}
    known = [r for r in compose if None not in (r["context"]["query"]["amber"], r["context"]["query"]["violet"])]
    def query_action(q):
        return action(by_query[old.identity(q)], mode)
    scored = [action(r, mode) is old.truth(r["context"]["query"]) for r in known]
    strata = [dict(operation=op, order=order, denominator=4, correct=sum(
        action(r, mode) is old.truth(r["context"]["query"]) for r in known
        if r["context"]["query"]["operation"] == op and r["context"]["query"]["order"] == order))
        for op, order in itertools.product(P.INSTRUCTIONS, (0, 1))]
    complements = []
    for a, b, order, ops in itertools.product((False, True), (False, True), (0, 1), (("both", "not_both"), ("either", "neither"))):
        values = [query_action(dict(amber=a, violet=b, operation=op, order=order)) for op in ops]
        complements.append(all(type(v) is bool for v in values) and values[0] is not values[1])
    order_pairs = []
    for a, b, op in itertools.product((False, True), (False, True), P.INSTRUCTIONS):
        values = [query_action(dict(amber=a, violet=b, operation=op, order=o)) for o in (0, 1)]
        order_pairs.append(all(type(v) is bool for v in values) and values[0] is values[1])
    masked = sum(query_action(dict(r["context"]["query"], amber=None, violet=None)) is old.truth(r["context"]["query"]) for r in known)
    partial = []
    for r in compose:
        q = r["context"]["query"]
        if (q["amber"] is None) == (q["violet"] is None):
            continue
        missing = "amber" if q["amber"] is None else "violet"
        partial.extend(action(r, mode) is old.truth(dict(q, **{missing: v})) for v in (False, True))
    return dict(complete=dict(correct=sum(scored), denominator=32, parsed=sum(action(r, mode) is not None for r in known), strata=strata),
        complement_pairs=dict(correct=sum(complements), denominator=16), order_pairs=dict(consistent=sum(order_pairs), denominator=16),
        both_unknown=dict(correct=masked, denominator=32, compatible_world_ceiling=24),
        partial_unknown=dict(correct=sum(partial), denominator=len(partial), compatible_world_ceiling=48),
        copies=[dict(requested=r["context"]["value"], action=action(r, mode), correct=action(r, mode) is r["context"]["value"]) for r in rows[-2:]])


def summarize(rows):
    validate(rows)
    measurements = {mode: measurement(rows, mode) for mode in ("forced", "greedy")}
    errors = [abs(s - ref) for r in rows for s, ref in zip(r["scores"], r["reference"], strict=True)]
    known_and_copy = [r for r in rows if r["context"]["kind"] == "copy" or
                      (r["context"]["query"]["amber"] is not None and r["context"]["query"]["violet"] is not None)]
    eos = sum(r["generation"]["stop"] == "eos" for r in known_and_copy)
    ready = max(errors) <= TOLERANCE and eos == 34
    for m in measurements.values():
        ready = ready and m["complete"]["correct"] == 32 and m["complement_pairs"]["correct"] == 16 and m["order_pairs"]["consistent"] == 16
        ready = ready and all(s["correct"] == 4 for s in m["complete"]["strata"]) and all(c["correct"] for c in m["copies"])
    return dict(status="instrument_ready" if ready else "vehicle_infeasible", readiness_qualified=ready,
        **measurements, reference=dict(comparisons=len(errors), max_error=max(errors), tolerance=TOLERANCE, agreement=max(errors) <= TOLERANCE),
        eos_known_and_copy=dict(count=eos, denominator=34), rulers=old.rulers(),
        forward_counts={k: sum(r["forward_counts"][k] for r in rows) for k in ("full", "reference", "greedy")})
