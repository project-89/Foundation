"""Exact supplied-mark scheduler scaffold; no RNG, learner, or physical rate law."""

from fractions import Fraction
import hashlib
import json


class ProbeError(ValueError):
    pass


def rational(value, *, positive=False):
    if (type(value) is not list or len(value) != 2
            or any(type(x) is not int for x in value)
            or value[0] < 0 or value[1] <= 0
            or any(x.bit_length() > 64 for x in value)):
        raise ProbeError("expected bounded nonnegative [numerator, denominator]")
    result = Fraction(*value)
    if positive and result <= 0:
        raise ProbeError("hazard must be positive")
    return result


def pair(value):
    return [value.numerator, value.denominator]


def elapsed_pair(value):
    # Exact sums of bounded rationals can have very large coprime components.
    # Encode those components in hexadecimal without disabling Python's
    # process-wide decimal conversion guard. Small outputs stay JSON integers.
    return [x if x.bit_length() <= 1024 else "hex:" + format(x, "x")
            for x in pair(value)]


def rates_from_data(data):
    if type(data) is not list or not 1 <= len(data) <= 32:
        raise ProbeError("requires 1..32 channels")
    rates = []
    for item in data:
        if (type(item) is not list or len(item) != 2
                or type(item[0]) is not str or not 1 <= len(item[0]) <= 64):
            raise ProbeError("invalid channel")
        rates.append((item[0], rational(item[1])))
    if len({name for name, _ in rates}) != len(rates):
        raise ProbeError("duplicate channel")
    return rates


def event(row):
    """Return one exact deterministic event, or None for a zero-rate row."""
    if type(row) is not dict or set(row) != {"rates", "hazard", "mark"}:
        raise ProbeError("invalid row fields")
    rates = rates_from_data(row["rates"])
    hazard, mark = rational(row["hazard"], positive=True), rational(row["mark"])
    if mark >= 1:
        raise ProbeError("mark must be in [0,1)")
    total = sum((rate for _, rate in rates), Fraction())
    if not total:
        return None
    threshold, cumulative = mark * total, Fraction()
    for name, rate in rates:
        cumulative += rate
        if threshold < cumulative:
            return {"channel": name, "delay": pair(hazard / total),
                    "total_rate": pair(total)}
    raise ProbeError("categorical partition failed")


def projected_intensity(rate_data, destinations, target):
    """Aggregate marked rates for one projection, preserving multiplicity.

    This is not a complete generator: a generator also subtracts its origin
    observable, and projected self-loops contribute zero to that difference.
    """
    rates = rates_from_data(rate_data)
    if type(destinations) is not dict or set(destinations) != {n for n, _ in rates}:
        raise ProbeError("projection must cover exactly the channel labels")
    return sum((q for name, q in rates if destinations[name] == target), Fraction())


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def replay(tape, checkpoint=None, *, stop_after=None):
    """Replay <=64 public fixture rows; validate checkpoints by prefix replay.

    The whole tape is supplied by the test coordinator. It is NOT learner
    memory, an adaptive rate callback, a random stream, or crash-safe storage.
    Checkpoint validation provides consistency, not adversarial authentication.
    """
    if type(tape) is not list or not 1 <= len(tape) <= 64:
        raise ProbeError("requires 1..64 rows")
    prepared = [event(row) for row in tape]
    identity = hashlib.sha256(canonical(tape).encode()).hexdigest()
    offset, elapsed = 0, Fraction()
    if checkpoint is not None:
        if (type(checkpoint) is not dict
                or set(checkpoint) != {"schema", "tape_sha256", "offset", "elapsed"}
                or type(checkpoint["schema"]) is not int or checkpoint["schema"] != 1
                or checkpoint["tape_sha256"] != identity
                or type(checkpoint["offset"]) is not int
                or not 0 <= checkpoint["offset"] <= len(tape)):
            raise ProbeError("checkpoint identity or offset mismatch")
        offset = checkpoint["offset"]
        if any(item is None for item in prepared[:offset]):
            raise ProbeError("checkpoint crossed absorption")
        elapsed = sum((Fraction(*item["delay"]) for item in prepared[:offset]), Fraction())
        # Elapsed sums may exceed input rational size limits: compare canonical
        # exact output rather than using the bounded input parser.
        supplied = checkpoint["elapsed"]
        expected = elapsed_pair(elapsed)
        if (type(supplied) is not list or len(supplied) != 2
                or any(type(x) is not type(y) for x, y in zip(supplied, expected))
                or supplied != expected):
            raise ProbeError("checkpoint elapsed time mismatch")
    if stop_after is None:
        stop_after = len(tape)
    if type(stop_after) is not int or not offset <= stop_after <= len(tape):
        raise ProbeError("invalid absolute stop boundary")
    events, absorbed = [], False
    while offset < stop_after:
        item = prepared[offset]
        if item is None:
            absorbed = True
            break
        elapsed += Fraction(*item["delay"])
        events.append({**item, "offset": offset, "elapsed": elapsed_pair(elapsed)})
        offset += 1
    return {"checkpoint": {"schema": 1, "tape_sha256": identity,
                           "offset": offset, "elapsed": elapsed_pair(elapsed)},
            "events": events, "absorbed": absorbed}


if __name__ == "__main__":
    # Only deterministic JSON fixture transport, suitable for a fresh-process
    # serialization test. No filesystem output or experiment-launch capability.
    import sys
    request = json.load(sys.stdin)
    if type(request) is not dict or set(request) != {"tape", "checkpoint", "stop_after"}:
        raise ProbeError("invalid replay request")
    print(canonical(replay(**request)))
