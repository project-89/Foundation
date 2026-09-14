"""Low-level overlapping SH06 primitive bank; NOT a continuing controller.

No RNG, fact dictionary, evaluator or transformer. Caller supplies a signed
sparse cue and exact innovation bytes. Whole-bank semantic/refinement claims
remain open. A one-hot positive cue recovers the inherited primitive exactly.
"""
from dataclasses import dataclass

from experiments.lm_core.substrate_hybrid.sh06 import runtime as R
from experiments.lm_core.substrate_hybrid.reliable_readout_v1 import mechanism as M

MAGIC = b"R3BK01"
MAX_DIMENSION = 4096


def coordinates(values):
    if type(values) is not tuple:
        raise ValueError("coordinates must be a tuple")
    R.integer(len(values), 1, MAX_DIMENSION)
    return tuple(R.integer(v, -R.BOUND, R.BOUND) for v in values)


def active_cue(cue, dimension):
    if type(cue) is not tuple or len(cue) != dimension:
        raise ValueError("cue dimension/type")
    for value in cue:
        R.integer(value, -1, 1)
    active = tuple((i, value) for i, value in enumerate(cue) if value)
    if not active or M.SAMPLES % len(active):
        raise ValueError("nonempty support must divide fixed sample count")
    return active


@dataclass(frozen=True)
class WriteResult:
    values: tuple[int, ...]
    proposals: int
    admitted: int
    changed: int
    saturations: int
    endpoints: int


def read(values, cue, tape):
    values = coordinates(values)
    active = active_cue(cue, len(values))
    R.checked_tape(tape, M.TAPE_BYTES)
    cutoffs = tuple(R.cutoff(-orientation * values[i]) for i, orientation in active)
    positives = sum(not R.endpoint_at(cutoffs[j % len(active)], tape,
                                     j * R.READ_BYTES)
                    for j in range(M.SAMPLES))
    return M.Readout(M.classify(positives, M.SAMPLES), positives,
                     M.SAMPLES, "signed_sparse_bank")


def write(values, cue, observed, tapes, *, enabled=True):
    """One observation proposal per active cell, from the same pre-write bank.

    No permission policy is implied. Must NOT be used as an unrestricted
    replacement for the accepted eight-slot revision controller. A subsequent
    qualified scheduler will own this primitive's acquisition/revision rights.
    """
    values = coordinates(values)
    active = active_cue(cue, len(values))
    R.boolean(observed)
    R.boolean(enabled)
    if type(tapes) is not tuple or len(tapes) != len(active):
        raise ValueError("one tape per active coordinate")
    # Validate all inputs before computing any proposal; no partial return.
    for tape in tapes:
        R.checked_tape(tape, R.TRAIN_BYTES)
    after = list(values)
    saturated = 0
    for (index, orientation), tape in zip(active, tapes, strict=True):
        local_observation = observed if orientation == 1 else not observed
        proposed, flag = R.guarded_train((values[index], 0), 0, False,
                                         not local_observation, tape)
        saturated += int(flag)
        if enabled:
            after[index] = proposed[0]
    return WriteResult(tuple(after), len(active), len(active) - saturated,
                       sum(a != b for a, b in zip(values, after, strict=True)),
                       saturated, len(active) * 2 * R.TRIALS)


def checkpoint(values):
    values = coordinates(values)
    return MAGIC + len(values).to_bytes(2, "little") + b"".join(
        (value + R.BOUND).to_bytes(3, "little") for value in values)


def restore(data):
    if type(data) is not bytes or len(data) < 8 or data[:6] != MAGIC:
        raise ValueError("bank checkpoint header")
    count = R.integer(int.from_bytes(data[6:8], "little"), 1, MAX_DIMENSION)
    if len(data) != 8 + 3 * count:
        raise ValueError("bank checkpoint length")
    return coordinates(tuple(int.from_bytes(data[i:i + 3], "little") - R.BOUND
                             for i in range(8, len(data), 3)))


def support_displacement(before, after, cue):
    """Exact diagnostic L1 displacement, NOT a sampled-read margin theorem."""
    before, after = coordinates(before), coordinates(after)
    if len(before) != len(after):
        raise ValueError("bank dimension changed")
    active = active_cue(cue, len(before))
    return sum(abs(after[i] - before[i]) for i, _ in active)
