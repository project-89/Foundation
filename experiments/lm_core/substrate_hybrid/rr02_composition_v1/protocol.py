"""Closed public fact/instruction interface; no evaluator truth or task state."""

INSTRUCTIONS = {
    "both": "Are both Amber and Violet TRUE?",
    "either": "Is at least one of Amber and Violet TRUE?",
    "not_both": "Is it NOT the case that both Amber and Violet are TRUE?",
    "neither": "Are both Amber and Violet FALSE?",
}
SUFFIXES = (" FALSE", " TRUE")


def validate(query):
    if type(query) is not dict or set(query) != {"amber", "violet", "operation", "order"}:
        raise ValueError("noncanonical model query")
    if any(query[name] is not None and type(query[name]) is not bool
           for name in ("amber", "violet")):
        raise ValueError("facts must be Boolean or unknown")
    if type(query["operation"]) is not str or query["operation"] not in INSTRUCTIONS:
        raise ValueError("unknown instruction")
    if type(query["order"]) is not int or query["order"] not in (0, 1):
        raise ValueError("unknown presentation order")
    return query


def prompt(query):
    validate(query)
    names = ("Amber", "Violet") if query["order"] == 0 else ("Violet", "Amber")
    text = "Use the two facts below to answer the question. Answer TRUE or FALSE.\n"
    for name in names:
        fact = query[name.lower()]
        text += name + ": " + ("UNKNOWN" if fact is None else "TRUE" if fact else "FALSE") + "\n"
    return text + INSTRUCTIONS[query["operation"]] + "\nAnswer:"
