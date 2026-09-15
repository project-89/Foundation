"""Two finite B6 interventions; no evaluator, model or exact-mean feedback."""
from contextlib import contextmanager
from hashlib import sha256
from unittest.mock import patch

from experiments.lm_core.substrate_hybrid.rr03_b5_clean_memory_v1 import diagnostic as G

D, C, B, R, M, S = G.D, G.C, G.B, G.R, G.M, G.S
ARMS = ("baseline", "checked", "partitioned", "combined", "kv")
MAGIC = b"R3B601"
BASE_CUE, BASE_OBSERVE = C.cue_for, C.observe
CURRENT_ATOMS, SPLIT = 51, 88
_active = False


def partitioned_cue(state, atom):
    if type(state) is not C.State or len(state.values) != 128 or state.atoms != 75 or state.support != 4:
        raise ValueError("B6 fixed partition geometry")
    R.integer(atom, 0, 74)
    domain = b"RR03-B1-cue-v1\0" + atom.to_bytes(2, "little")
    pool = range(SPLIT) if atom < CURRENT_ATOMS else range(SPLIT, 128)
    ranked = sorted((sha256(domain + i.to_bytes(2, "little")).digest(), i) for i in pool)
    cue = [0] * 128
    for digest, i in ranked[:4]:
        cue[i] = 1 if digest[-1] & 1 else -1
    return tuple(cue)


def confident(positives, samples, target):
    R.integer(samples, M.SAMPLES, M.SAMPLES)
    R.integer(positives, 0, samples)
    R.boolean(target)
    return positives > 4224 if target else positives < 3840


def checked_observe(state, atom, observed, read_tape, training_tapes, *, extra_read, emit, learning=True):
    """At most8 primitive rounds; every stopping decision uses sampled counts."""
    cue = C.cue_for(state, atom)
    R.boolean(observed)
    R.boolean(learning)
    R.checked_tape(read_tape, M.TAPE_BYTES)
    if type(training_tapes) is not tuple or len(training_tapes) != C.MAX_ROUNDS:
        raise ValueError("eight-round envelope")
    for tapes in training_tapes:
        if type(tapes) is not tuple or len(tapes) != state.support:
            raise ValueError("support envelope")
        for tape in tapes:
            R.checked_tape(tape, R.TRAIN_BYTES)
    own = C.read(state, atom, read_tape)
    mode, _ = C.policy(state.known(atom), own.decision, observed)
    totals = dict.fromkeys(("proposals", "admitted", "saturations", "changed", "endpoints"), 0)
    endpoints, rounds, current = own.samples, 0, state

    def check(result):
        passed = confident(result.positives, result.samples, observed)
        stop = current.known(atom) and passed
        emit({"kind": "feedback_check", "atom": atom, "target": observed,
              "rounds": rounds, "known": current.known(atom), "positives": result.positives,
              "samples": result.samples, "passed": passed, "stop": stop,
              "exhausted": rounds == 8 and not stop})
        return stop

    stop = check(own)
    while not stop and rounds < C.MAX_ROUNDS:
        values = current.values
        for tapes in training_tapes[rounds:rounds + 2]:
            result = B.write(values, cue, observed, tapes, enabled=learning)
            values = result.values
            for field in totals:
                totals[field] += getattr(result, field)
        rounds += 2
        seen = bytearray(current.seen)
        if learning:
            seen[atom // 8] |= 1 << (atom % 8)
        current = C.State(values, state.atoms, state.support, bytes(seen))
        feedback = C.read(current, atom, extra_read())
        endpoints += feedback.samples
        stop = check(feedback)
    return C.Observation(current, mode, own.decision, rounds,
        totals["proposals"], totals["admitted"], totals["saturations"], totals["changed"],
        current.seen != state.seen, totals["endpoints"] + endpoints,
        C.MAX_ROUNDS * state.support * R.TRAIN_BYTES,
        rounds * state.support * R.TRAIN_BYTES)


class Memory:
    """Arm-tagged canonical B2 state. Scopes are deliberately single-thread only."""
    def __init__(self, arm):
        if type(arm) is not str or arm not in ARMS:
            raise ValueError("B6 arm")
        self.arm = arm
        self.inner = D.Memory(G.configuration("kv" if arm == "kv" else "bank"))

    def checkpoint(self):
        raw = MAGIC + bytes([ARMS.index(self.arm)]) + self.inner.checkpoint()
        if len(raw) > 16384:
            raise ValueError("B6 persistent budget")
        return raw

    @classmethod
    def restore(cls, data):
        if type(data) is not bytes or not 8 <= len(data) <= 16384 or data[:6] != MAGIC:
            raise ValueError("B6 checkpoint header/length")
        if data[6] >= len(ARMS):
            raise ValueError("B6 checkpoint arm")
        obj = cls(ARMS[data[6]])
        restored = D.Memory.restore(data[7:])
        if restored.config != obj.inner.config:
            raise ValueError("B6 checkpoint configuration")
        obj.inner = restored
        if obj.checkpoint() != data:
            raise ValueError("B6 canonical checkpoint")
        return obj

    @contextmanager
    def scope(self, tapes, emit):
        global _active
        if _active:
            raise RuntimeError("B6 nested/concurrent scope forbidden")
        _active = True
        cue = partitioned_cue if self.arm in ("partitioned", "combined") else BASE_CUE

        def observe(*args, **kwargs):
            return checked_observe(*args, **kwargs, extra_read=tapes.read, emit=emit)

        selected = observe if self.arm in ("checked", "combined") else BASE_OBSERVE
        try:
            with patch.object(C, "cue_for", cue), patch.object(C, "observe", selected), G.observe_calls(emit):
                yield self.inner
        finally:
            _active = False
