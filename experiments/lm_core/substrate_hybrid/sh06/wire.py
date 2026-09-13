"""Closed cooperative worker messages; no filesystem or evaluator access."""
import json


def stable(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       allow_nan=False, ensure_ascii=True) + "\n").encode("ascii")


def object_pairs(pairs):
    value = {}
    for key, item in pairs:
        if key in value:
            raise ValueError("duplicate message key")
        value[key] = item
    return value


def decode(raw, maximum):
    if type(raw) is not bytes or len(raw) > maximum or not raw.endswith(b"\n"):
        raise ValueError("oversized or incomplete worker message")
    value = json.loads(raw.decode("ascii"), object_pairs_hook=object_pairs,
                       parse_constant=lambda _: (_ for _ in ()).throw(ValueError("nonfinite JSON")))
    if type(value) is not dict or stable(value) != raw:
        raise ValueError("noncanonical worker message")
    return value


def fields(value, expected):
    if type(value) is not dict or set(value) != set(expected):
        raise ValueError("unexpected worker fields")


def receive(stream, maximum):
    raw = stream.readline(maximum + 1)
    if not raw:
        raise EOFError("worker input ended before close")
    return decode(raw, maximum)


def send(stream, value):
    stream.write(stable(value))
    stream.flush()
