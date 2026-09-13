"""Finite instrument census and rulers. Never imported by the model worker."""
import itertools
import math

from .protocol import INSTRUCTIONS, SUFFIXES, prompt, validate


def queries():
    return [dict(amber=a, violet=b, operation=op, order=order)
            for a, b, op, order in itertools.product(
                (False, True, None), (False, True, None), INSTRUCTIONS, (0, 1))]


def identity(query):
    validate(query)
    return tuple(query[k] for k in ("amber", "violet", "operation", "order"))


def truth(query):
    validate(query)
    a, b = query["amber"], query["violet"]
    if a is None or b is None:
        raise ValueError("unknown input has no unique evaluator truth")
    return {"both": a and b, "either": a or b,
            "not_both": not (a and b), "neither": not (a or b)}[query["operation"]]


def complete():
    return [q for q in queries() if q["amber"] is not None and q["violet"] is not None]


def metric(actions):
    expected = complete()
    if type(actions) is not list or len(actions) != len(expected):
        raise ValueError("wrong scored action census")
    if any(a is not None and type(a) is not bool for a in actions):
        raise ValueError("invalid scored action")
    return sum(a is truth(q) for a, q in zip(actions, expected, strict=True))


def rulers():
    rows = complete()
    scores = {
        "exact_boolean_executor": metric([truth(q) for q in rows]),
        "opposite": metric([not truth(q) for q in rows]),
        "abstain": metric([None for q in rows]),
        "copy_amber": metric([q["amber"] for q in rows]),
        "copy_violet": metric([q["violet"] for q in rows]),
        "constant_false": metric([False for q in rows]),
        "constant_true": metric([True for q in rows]),
        "instruction_only_prior": metric([q["operation"] in ("either", "not_both") for q in rows]),
    }
    if scores != {"exact_boolean_executor": 32, "opposite": 0, "abstain": 0,
                  "copy_amber": 16, "copy_violet": 16, "constant_false": 16,
                  "constant_true": 16, "instruction_only_prior": 24}:
        raise ValueError("planted or null ruler failed")
    return {"denominator": 32, "correct": scores}


def token_ids(value):
    if (type(value) is not list or not value or
            any(type(x) is not int or not 0 <= x < 2**31 for x in value)):
        raise ValueError("invalid token inventory")


def validate_results(rows):
    expected = queries()
    if type(rows) is not list or len(rows) != 72:
        raise ValueError("incomplete or extra model census")
    for row, query in zip(rows, expected, strict=True):
        if type(row) is not dict or set(row) != {
                "query", "prompt", "prompt_ids", "suffix_ids", "scores", "action"}:
            raise ValueError("invalid model result fields")
        validate(row["query"])
        if identity(row["query"]) != identity(query) or row["prompt"] != prompt(query):
            raise ValueError("model census identity/order or prompt drift")
        token_ids(row["prompt_ids"])
        suffixes = row["suffix_ids"]
        if type(suffixes) is not list or len(suffixes) != len(SUFFIXES):
            raise ValueError("invalid continuation census")
        for suffix in suffixes:
            token_ids(suffix)
            if len(row["prompt_ids"]) + len(suffix) > 256:
                raise ValueError("oversized tokenized query")
        scores = row["scores"]
        if (type(scores) is not list or len(scores) != 2 or
                any(type(s) not in (int, float) or not math.isfinite(s) for s in scores)):
            raise ValueError("nonfinite or malformed model score")
        if type(row["action"]) is not bool or row["action"] is not (scores[1] > scores[0]):
            raise ValueError("action differs from fixed continuation score rule")
    return rows


def summarize(rows):
    validate_results(rows)
    by_query = {identity(row["query"]): row for row in rows}
    scored = []
    for q in complete():
        actual = by_query[identity(q)]["action"]
        masked = by_query[identity(dict(q, amber=None, violet=None))]["action"]
        scored.append({"query": q, "truth": truth(q), "action": actual,
                       "correct": actual is truth(q), "both_unknown_action": masked,
                       "both_unknown_correct": masked is truth(q)})
    strata = [{"operation": op, "order": order, "denominator": 4,
               "correct": sum(r["correct"] for r in scored if
                              r["query"]["operation"] == op and r["query"]["order"] == order)}
              for op, order in itertools.product(INSTRUCTIONS, (0, 1))]
    complementary = []
    for a, b, order, ops in itertools.product((False, True), (False, True), (0, 1),
                                             (("both", "not_both"), ("either", "neither"))):
        pair = [by_query[(a, b, op, order)]["action"] for op in ops]
        complementary.append(pair[0] is not pair[1])
    consistent = [by_query[(a, b, op, 0)]["action"] is by_query[(a, b, op, 1)]["action"]
                  for a, b, op in itertools.product((False, True), (False, True), INSTRUCTIONS)]
    partial = []
    for q in queries():
        if (q["amber"] is None) == (q["violet"] is None):
            continue
        name = "amber" if q["amber"] is None else "violet"
        for hidden in (False, True):
            world = dict(q, **{name: hidden})
            action = by_query[identity(q)]["action"]
            partial.append({"query": q, "compatible_world": world,
                            "truth": truth(world), "action": action,
                            "correct": action is truth(world)})
    correct = sum(r["correct"] for r in scored)
    ready = correct == 32 and all(complementary) and all(consistent)
    return {"status": "instrument_ready" if ready else "vehicle_infeasible",
            "complete": {"correct": correct, "denominator": 32, "strata": strata},
            "both_unknown": {"correct": sum(r["both_unknown_correct"] for r in scored), "denominator": 32},
            "partial_unknown": {"correct": sum(r["correct"] for r in partial), "denominator": 64,
                                "compatible_world_ceiling": 48},
            "complement_pairs": {"correct": sum(complementary), "denominator": 16},
            "order_pairs": {"consistent": sum(consistent), "denominator": 16},
            "scored_rows": scored, "partial_rows": partial,
            "strong_symbolic_bypass": {"correct": 32, "denominator": 32},
            "rulers": rulers()}
