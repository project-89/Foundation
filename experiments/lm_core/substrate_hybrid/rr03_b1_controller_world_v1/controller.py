"""Finite continuing observation controller. No model, evaluator or hidden values.

Atom identity is supplied; SHA256 cue assignment is public, not semantic learning.
Only State crosses a restart. Costs are audit outputs, never learner inputs.
"""
from dataclasses import dataclass
from hashlib import sha256

from experiments.lm_core.substrate_hybrid.rr03_language_memory_v1 import bank as B
from experiments.lm_core.substrate_hybrid.sh06 import runtime as R
from experiments.lm_core.substrate_hybrid.reliable_readout_v1 import mechanism as M

MAGIC = b"R3CT01"
MAX_ROUNDS = 8


@dataclass(frozen=True)
class State:
    values: tuple[int, ...]
    atoms: int
    support: int
    seen: bytes

    def __post_init__(self):
        B.coordinates(self.values)
        R.integer(self.atoms, 1, 65536)
        R.integer(self.support, 1, 4)
        if self.support not in (1, 4) or self.support > len(self.values):
            raise ValueError("support must be 1 or 4 within dimension")
        if type(self.seen) is not bytes or len(self.seen) != (self.atoms + 7) // 8:
            raise ValueError("knownness bitset length/type")
        if self.atoms % 8 and self.seen[-1] >> (self.atoms % 8):
            raise ValueError("noncanonical unused knownness bits")

    def known(self, atom):
        R.integer(atom, 0, self.atoms - 1)
        return bool(self.seen[atom // 8] & (1 << (atom % 8)))


def initial(dimension, atoms, support=4):
    R.integer(dimension, 1, B.MAX_DIMENSION)
    R.integer(atoms, 1, 65536)
    return State((0,) * dimension, atoms, support, bytes((atoms + 7) // 8))


def cue_for(state, atom):
    if type(state) is not State:
        raise ValueError("controller state")
    R.integer(atom, 0, state.atoms - 1)
    # Uniformity/optimality of this assignment is NOT claimed. No search or seed.
    prefix = b"RR03-B1-cue-v1\0" + atom.to_bytes(2, "little")
    ranked = sorted((sha256(prefix + i.to_bytes(2, "little")).digest(), i)
                    for i in range(len(state.values)))
    cue = [0] * len(state.values)
    for digest, index in ranked[:state.support]:
        cue[index] = 1 if digest[-1] & 1 else -1
    return tuple(cue)


def policy(known, prediction, observed):
    R.boolean(known)
    R.boolean(observed)
    if prediction is not None:
        R.boolean(prediction)
    if not known:
        return "acquire", 2
    if prediction is None:
        return "reacquire", 8
    if prediction != observed:
        return "revise", 8
    return "agree", 0


def read(state, atom, tape):
    cue = cue_for(state, atom)
    raw = B.read(state.values, cue, tape)
    return M.Readout(raw.decision if state.known(atom) else None,
                     raw.positives, raw.samples, "known_signed_sparse_bank")


@dataclass(frozen=True)
class Observation:
    state: State
    mode: str
    prediction: bool | None
    rounds: int
    proposals: int
    admitted_proposals: int
    saturations: int
    changed_coordinates: int
    knownness_changed: bool
    endpoint_samples: int
    provided_training_bytes: int
    used_training_bytes: int


def observe(state, atom, observed, read_tape, training_tapes, *, learning=True):
    cue = cue_for(state, atom)
    R.boolean(observed)
    R.boolean(learning)
    R.checked_tape(read_tape, M.TAPE_BYTES)
    if type(training_tapes) is not tuple or len(training_tapes) != MAX_ROUNDS:
        raise ValueError("exact eight-round innovation envelope")
    for round_tapes in training_tapes:
        if type(round_tapes) is not tuple or len(round_tapes) != state.support:
            raise ValueError("per-support tape tuple")
        for tape in round_tapes:
            R.checked_tape(tape, R.TRAIN_BYTES)
    own = read(state, atom, read_tape)
    mode, rounds = policy(state.known(atom), own.decision, observed)
    values = state.values
    proposals = admitted = saturations = changes = endpoints = 0
    for tapes in training_tapes[:rounds]:
        result = B.write(values, cue, observed, tapes, enabled=learning)
        values = result.values
        proposals += result.proposals
        admitted += result.admitted
        saturations += result.saturations
        changes += result.changed
        endpoints += result.endpoints
    seen = bytearray(state.seen)
    if learning:
        seen[atom // 8] |= 1 << (atom % 8)
    after = State(values, state.atoms, state.support, bytes(seen))
    return Observation(after, mode, own.decision, rounds, proposals, admitted,
                       saturations, changes, after.seen != state.seen,
                       endpoints + own.samples,
                       MAX_ROUNDS * state.support * R.TRAIN_BYTES,
                       rounds * state.support * R.TRAIN_BYTES)


def checkpoint(state):
    if type(state) is not State:
        raise ValueError("controller state")
    return (MAGIC + state.atoms.to_bytes(3, "little") + bytes([state.support])
            + B.checkpoint(state.values) + state.seen)


def restore(data):
    if type(data) is not bytes or len(data) < 18 or data[:6] != MAGIC:
        raise ValueError("controller checkpoint header")
    atoms = R.integer(int.from_bytes(data[6:9], "little"), 1, 65536)
    dimension = R.integer(int.from_bytes(data[16:18], "little"), 1, B.MAX_DIMENSION)
    end = 18 + 3 * dimension
    if len(data) != end + (atoms + 7) // 8:
        raise ValueError("controller checkpoint length")
    return State(B.restore(data[10:end]), atoms, data[9], data[end:])
