"""SH06 engineering candidate: exact-integer port, NOT a validated translation.

The semantic reference is ExecutableAssociationKernel/Controller. No floating
point sigmoid, smaller batch, fitted update, or different retention rule is used.
This module has no random generator, evaluator, target table, model, or I/O loop.
"""
from dataclasses import dataclass, replace
from math import factorial

BOUND = 32768
TRIALS = 16384
STEPS = 6
READ_BYTES = STEPS * 3
TRAIN_BYTES = 2 * TRIALS * READ_BYTES
DEN = factorial(12) * 65536**12
Memory = tuple[int, int]


def integer(value, lower, upper):
    if type(value) is not int or not lower <= value <= upper:
        raise ValueError("integer outside declared domain")
    return value


def boolean(value):
    if type(value) is not bool:
        raise ValueError("expected a Boolean, not an integer or string")
    return value


def memory(value):
    if type(value) is not tuple or len(value) != 2:
        raise ValueError("memory must contain exactly two integer coordinates")
    return tuple(integer(x, -BOUND, BOUND) for x in value)


def sign(value):
    return 1 if boolean(value) else -1


def cutoff(argument):
    integer(argument, -65536, 65536)
    numerator = sum((factorial(12) // factorial(j)) * argument**j *
                    65536**(12-j) for j in range(13))
    # Positive denominator: Python // matches Lean Int Euclidean division here.
    return 65536 * numerator // (DEN + numerator)


def checked_tape(data, size):
    if type(data) is not bytes or len(data) != size:
        raise ValueError("wrong innovation tape length/type")
    if any(data[j] > 1 for j in range(0, size, 3)):
        raise ValueError("noncanonical lazy flag")
    return data


def endpoint_at(threshold, data, start):
    state = True
    for pos in range(start, start + READ_BYTES, 3):
        if data[pos] == 0:
            state = (data[pos + 1] + 256 * data[pos + 2]) < threshold
    return state


def predict(coordinate, cue, words):
    integer(coordinate, -BOUND, BOUND)
    checked_tape(words, READ_BYTES)
    return endpoint_at(cutoff(coordinate * sign(cue)), words, 0)


def proposal(state, cell, cue, oscillator_outcome, words):
    """Raw SH01 proposal at one cell; its result may be inadmissible."""
    state = memory(state)
    integer(cell, 0, 1)
    boolean(cue)
    boolean(oscillator_outcome)
    checked_tape(words, TRAIN_BYTES)
    totals = []
    for plus in (False, True):
        a = state[cell] * sign(cue) + BOUND * sign(plus) * sign(oscillator_outcome)
        threshold = cutoff(a)  # Loop invariant, not a substitute sampler.
        offset = int(plus) * TRIALS * READ_BYTES
        total = 0
        for trial in range(TRIALS):
            sample = endpoint_at(threshold, words, offset + trial * READ_BYTES)
            total += 1 if cue == sample else -1
        totals.append(total)
    result = list(state)
    result[cell] -= totals[0] - totals[1]
    return tuple(result)


def guarded_train(state, cell, cue, oscillator_outcome, words):
    proposed = proposal(state, cell, cue, oscillator_outcome, words)
    saturated = abs(proposed[cell]) > BOUND
    return (state if saturated else proposed), saturated


def sense(sample):
    integer(sample, 0, 131072)
    return 0 if sample < 49152 else 1 if sample > 81920 else None


def read(state, sample, cue, words):
    state = memory(state)
    boolean(cue)
    checked_tape(words, READ_BYTES)
    cell = sense(sample)
    return None if cell is None else cue == predict(state[cell], cue, words)


@dataclass(frozen=True)
class Control:
    """Six active SH05 fields; an active-field projection, not full-state equality.

    Translation qualification must embed the ten omitted idealized fields at
    their Lean defaults and establish preservation on reachable transitions.
    """
    decoded: int | None = None
    prediction: bool | None = None
    observed: bool | None = None
    permitted: bool = False
    remaining: int = 0
    saturation: bool = False


@dataclass(frozen=True)
class Runtime:
    memory: Memory = (0, 0)
    pending: tuple[int, bool] | None = None
    control: Control = Control()

    def __post_init__(self):
        memory(self.memory)
        if self.pending is not None:
            if type(self.pending) is not tuple or len(self.pending) != 2:
                raise ValueError("invalid prediction latch")
            integer(self.pending[0], 0, 1)
            boolean(self.pending[1])
        if type(self.control) is not Control:
            raise ValueError("invalid control type")
        integer(self.control.remaining, 0, 8)
        boolean(self.control.permitted)
        boolean(self.control.saturation)
        if self.control.decoded is not None:
            integer(self.control.decoded, 0, 1)
        for value in (self.control.prediction, self.control.observed):
            if value is not None:
                boolean(value)

    @property
    def busy(self):
        return self.pending is not None or self.control.permitted


def acquire(state, sample, observed, words):
    """One observed SH05 acquisition proposal at cue=False, on either cell.

    This is not a revision-permission bypass in a frozen experiment: acquisition
    must be confined to the externally preregistered acquisition epoch.
    """
    boolean(observed)
    checked_tape(words, TRAIN_BYTES)
    cell = sense(sample)
    if state.busy or cell is None:
        return state
    next_memory, _ = guarded_train(state.memory, cell, False, not observed, words)
    return replace(state, memory=next_memory)


def query(state, sample, cue, words):
    sense(sample)
    boolean(cue)
    checked_tape(words, READ_BYTES)
    if state.busy:
        return state, None
    prediction = read(state.memory, sample, cue, words)
    if prediction is None:
        return state, None
    return replace(state, pending=(sense(sample), prediction)), prediction


def observe(state, observed):
    boolean(observed)
    if state.pending is None:
        return state
    cell, prediction = state.pending
    grant = Control(cell, prediction, observed, True, 8) if (
        cell == 0 and prediction != observed) else Control()
    return replace(state, pending=None, control=grant)


def advance(state, words):
    checked_tape(words, TRAIN_BYTES)
    control = state.control
    if not (control.permitted and control.remaining > 0 and
            control.decoded == 0 and control.observed is not None):
        return replace(state, control=Control())
    next_memory, flag = guarded_train(state.memory, 0, False,
                                      not control.observed, words)
    next_control = (Control(saturation=flag) if control.remaining == 1 else
                    replace(control, remaining=control.remaining - 1, saturation=flag))
    return replace(state, memory=next_memory, control=next_control)


def checkpoint(state):
    """Canonical five-byte little-endian encoding of the SH05 34-bit wire.

    Extra high bits, unused coordinate codes, and extra bytes are rejected on
    restore. This is a byte codec, not a filesystem/crash-atomicity claim.
    """
    values = memory(state.memory)
    value = (values[0] + BOUND) * 131072 + values[1] + BOUND
    return value.to_bytes(5, "little")


def restore(data):
    if type(data) is not bytes or len(data) != 5:
        raise ValueError("expected exactly five checkpoint bytes")
    value = int.from_bytes(data, "little")
    if value >= 2**34:
        raise ValueError("nonzero unused high bits")
    high, low = divmod(value, 131072)
    if high > 65536 or low > 65536:
        raise ValueError("unused coordinate code")
    return Runtime((high - BOUND, low - BOUND))
