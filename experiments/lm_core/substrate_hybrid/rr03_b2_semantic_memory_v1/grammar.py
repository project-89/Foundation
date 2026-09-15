"""Strict small-language control. No model, evaluator, or repair fallback.

This intentionally limited baseline is not a held-out transformer evaluation.
Names are literal schema identifiers. Case/punctuation beyond this grammar
abstain; a future language corpus and frozen model adapter are separate work.
"""
import re
from . import schema as S

N = r"([a-z][a-z0-9_]{0,31})"


def reference(entity, at=None):
    return {"ref": {"key": S.Key(entity, "at").wire(), "at": at}}


def parse(text, now):
    S.integer(now)
    if type(text) is not str or len(text.encode("utf-8")) > 4096:
        raise ValueError("bounded language input")
    if text.startswith("correction: "):
        text = text[len("correction: "):]
    match = re.fullmatch("where is " + N + r"\?", text)
    if match:
        return {"op": "query", "time": now, "value": reference(match[1])}
    match = re.fullmatch("where was " + N + r" ([0-9]{1,10}) ticks ago\?", text)
    if match:
        delta = S.integer(int(match[2]))
        return {"op": "query", "time": now, "value": reference(match[1], {"delta": -delta})}
    match = re.fullmatch(N + " is where " + N + r" was ([0-9]{1,10}) ticks ago\.", text)
    if match:
        delta = S.integer(int(match[3]))
        return {"op": "observe", "time": now, "key": S.Key(match[1], "at").wire(),
                "value": reference(match[2], {"delta": -delta})}
    match = re.fullmatch(N + " is at " + N + r"\.", text)
    if match:
        return {"op": "observe", "time": now, "key": S.Key(match[1], "at").wire(),
                "value": {"lit": match[2]}}
    match = re.fullmatch("passage " + N + " to " + N + r" is (not )?open\.", text)
    if match:
        return {"op": "observe", "time": now, "key": S.Key(match[1], "open", match[2]).wire(),
                "value": {"not": {"lit": True}} if match[3] else {"lit": True}}
    match = re.fullmatch(N + r" is (not )?restricted\.", text)
    if match:
        return {"op": "observe", "time": now, "key": S.Key(match[1], "restricted").wire(),
                "value": {"not": {"lit": True}} if match[2] else {"lit": True}}
    # A goal's sensed pose is supplied separately by the parent, never parsed.
    match = re.fullmatch("deliver " + N + " to " + N + r"\.", text)
    if match:
        return {"item": {"lit": match[1]}, "recipient": {"lit": match[2]}}
    return None
