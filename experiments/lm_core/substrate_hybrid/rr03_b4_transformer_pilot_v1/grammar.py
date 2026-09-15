"""Declared compositional lexical comparator: public current input only."""
import re

from experiments.lm_core.substrate_hybrid.rr03_b2_semantic_memory_v1 import schema as S
from . import protocol as P

NAME = r"([a-z][a-z0-9_]{0,31})"
NUMBER = r"([0-9]+|one|two|three|four|five|six|seven|eight|nine|ten)"
NUMBERS = dict(zip(("one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"),
                   range(1, 11)))


def number(raw):
    return NUMBERS[raw] if raw in NUMBERS else int(raw)


def translate(raw):
    S.fields(raw, ("text", "now", "schema"))
    public = P.context(raw["text"], raw["now"], raw["schema"])
    schema = S.Schema.from_wire(public["schema"])
    text = " ".join(public["text"].lower().split()).rstrip(".?!")
    text = re.sub(r"^(?:correction\s*:\s*|actually\s*,\s*|please\s+)", "", text)

    def match(pattern):
        return re.fullmatch(pattern, text)

    def compiled(value):
        return P.compile_value(value, public["now"], schema)

    m = match(r"(?:bring|deliver|take) (?:the )?" + NAME + r" to " + NAME)
    if m:
        return compiled(["deliver", *m.groups()])
    m = match(r"where is (?:the )?" + NAME)
    if m:
        return compiled(["get", ["ref", m[1], None]])
    m = match(r"which room is (?:the )?" + NAME + r" in(?: now)?")
    if m:
        return compiled(["get", ["ref", m[1], None]])
    m = match(r"where was (?:the )?" + NAME + r" at tick " + NUMBER)
    if not m:
        m = match(r"which room did (?:the )?" + NAME + r" occupy at tick " + NUMBER)
    if m:
        return compiled(["get", ["ref", m[1], number(m[2])]])
    m = match(r"where was (?:the )?" + NAME + r" " + NUMBER + r" ticks (?:ago|earlier)")
    if m:
        return compiled(["get", ["ref", m[1], {"ago": number(m[2])}]])
    m = match(r"(?:put|place) (?:the )?" + NAME + r" where " + NAME + r" was " + NUMBER +
              r" ticks (?:ago|earlier)")
    if not m:
        m = match(r"(?:relocate|move) (?:the )?" + NAME + r" to the room that " + NAME +
                  r" occupied " + NUMBER + r" ticks (?:ago|earlier)")
    if m:
        return compiled(["put", m[1], "at", "", ["ref", m[2], {"ago": number(m[3])}]])
    m = match(NAME + r" (?:moved|relocated|has moved) (?:to|into) " + NAME)
    if not m:
        m = match(NAME + r" is (?:now )?(?:located )?in " + NAME)
    if m:
        return compiled(["put", m[1], "at", "", m[2]])
    m = match(r"(?:the )?(?:passage|path|route) from " + NAME + r" to " + NAME +
              r" is (not )?(open|closed)")
    if m:
        value = m[4] == "open"
        return compiled(["put", m[1], "open", m[2], not value if m[3] else value])
    m = match(r"travel from " + NAME + r" to " + NAME + r" is (not )?(permitted|allowed|forbidden)")
    if m:
        value = m[4] != "forbidden"
        return compiled(["put", m[1], "open", m[2], not value if m[3] else value])
    m = match(NAME + r" is (not )?(restricted|unrestricted)")
    if m:
        value = m[3] == "restricted"
        return compiled(["put", m[1], "restricted", "", not value if m[2] else value])
    m = match(r"entry to " + NAME + r" is (not )?(forbidden|permitted|allowed)")
    if m:
        value = m[3] == "forbidden"
        return compiled(["put", m[1], "restricted", "", not value if m[2] else value])
    return None
