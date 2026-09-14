"""Frozen scientific census/evaluator rules. Never imported by model/memory workers."""
import hashlib

PROTOCOL = "RR02_QWEN_HYBRID_LEARNING_V1"
DOMAIN = PROTOCOL + "|evaluation-v1"
FIXTURE_DOMAIN = PROTOCOL + "|engineering-fixtures-v1"
WORLDS = ((False, False), (False, True), (True, False), (True, True))
ARMS = ("treatment", "reset", "no_learning", "scramble", "lookup", "recurrent",
        "attention", "context_only", "oracle_facts", "unchanged_world_twin")
ALL_ARMS = ARMS + ("symbolic_bypass",)
OPERATIONS = ("both", "either", "not_both", "neither")
CENTERS = (32768, 98304)
OFFSETS = (-3072, 3072)
BOUNDARIES = (0, 4, 13)
MAX_CONTEXTS = 1674
MAX_FORWARDS = 18414


def truth(facts, operation):
    if len(facts) != 2 or any(type(x) is not bool for x in facts):
        raise ValueError("evaluator truth needs two Boolean facts")
    a, b = facts
    return {"both": a and b, "either": a or b,
            "not_both": not (a and b), "neither": not (a or b)}[operation]


def symbolic(facts, operation):
    return None if None in facts else truth(facts, operation)


def current(world, arm, boundary):
    a, b = WORLDS[world]
    return (not a if boundary >= 5 and arm != "unchanged_world_twin" else a, b)


def operation_at(state, step):
    if type(state) is not int or state not in {0, 1} or type(step) is not int or not 0 <= step < 4:
        raise ValueError("invalid reached trajectory state")
    return (("both", "not_both"), ("either", "neither"))[state][step % 2]


def tape(world, replicate, purpose, ordinal, size, *, domain):
    if domain not in {DOMAIN, FIXTURE_DOMAIN}:
        raise ValueError("unregistered tape domain")
    address = f"{domain}|{world}|{replicate}|{purpose}|{ordinal}"
    raw = bytearray(hashlib.shake_256(address.encode("ascii")).digest(size))
    if purpose != "scramble":
        if size % 3:
            raise ValueError("word tape size")
        for i in range(0, size, 3):
            raw[i] &= 1
    value = bytes(raw)
    return value, dict(address=address, bytes=size, sha256=hashlib.sha256(value).hexdigest())


def query(facts, operation, order):
    return {"kind": "composition", "query": dict(amber=facts[0], violet=facts[1],
                                                  operation=operation, order=order)}
