"""B7 transactional learner; no evaluator truth, means, or outcome feedback."""
from contextlib import contextmanager
from fractions import Fraction
from hashlib import sha256
from unittest.mock import patch

from ..rr03_b6_memory_repair_v1 import repair as P

G, D, C, S, B, R, M = P.G, P.D, P.C, P.S, P.B, P.R, P.M
ARMS = ("base8", "guard8", "base24", "guard24", "reject8", "kv")
MAGIC = b"R3B701"
RESERVE = Fraction(1, 32)
_active = False


def costs():
    return {**D.costs(), **dict.fromkeys(("guard_reads", "target_checks",
        "guard_cutoff_evaluations", "admitted_observations", "rejected_observations"), 0)}


def configuration(arm):
    if type(arm) is not str or arm not in ARMS:
        raise ValueError("B7 arm")
    if arm == "kv":
        return G.configuration("kv")
    return S.config("bank", G.SCHEMA, learning=True, dimension=128, support=4,
                    history_slots=24 if arm.endswith("24") else 8)


def partitioned_cue(state, atom):
    if type(state) is not C.State or len(state.values) != 128 or state.atoms not in (75, 123) or state.support != 4:
        raise ValueError("B7 fixed geometry")
    R.integer(atom, 0, state.atoms - 1)
    domain = b"RR03-B1-cue-v1\0" + atom.to_bytes(2, "little")
    pool = range(88) if atom < 51 else range(88, 128)
    ranked = sorted((sha256(domain + i.to_bytes(2, "little")).digest(), i) for i in pool)
    cue = [0] * 128
    for digest, i in ranked[:4]:
        cue[i] = 1 if digest[-1] & 1 else -1
    return tuple(cue)


def sampled_margin(positives, target):
    R.integer(positives, 0, 8192)
    R.boolean(target)
    p = Fraction(positives, 8192)
    return p - Fraction(1, 2) if target else Fraction(62, 128) - p


def protection_check(positives, damage):
    R.integer(positives, 0, 8192)
    if type(damage) is not Fraction or damage < 0:
        raise ValueError("nonnegative exact damage bound")
    prediction = True if positives > 4096 else False if positives < 3968 else None
    return prediction, prediction is not None and sampled_margin(positives, prediction) > damage + RESERVE


def acquisition_check(positives, target):
    return sampled_margin(positives, target) > RESERVE


def structural_damage(before, after, active, audit):
    """Public cutoff displacement; does not evaluate any target truth margin."""
    if len(active) != 4:
        raise ValueError("four-coordinate query")
    total = 0
    for i, sign in active:
        audit["guard_cutoff_evaluations"] += 2
        total += abs(R.cutoff(-sign * after.values[i]) - R.cutoff(-sign * before.values[i]))
    return Fraction(63 * total, 4 * 64 * 65536)


class Memory:
    def __init__(self, arm):
        self.arm = arm
        self.inner = D.Memory(configuration(arm))
        self.last_admitted = None
        self._tapes = self._emit = None

    def __getattr__(self, name):
        return getattr(self.inner, name)

    def checkpoint(self):
        raw = MAGIC + bytes([ARMS.index(self.arm)]) + self.inner.checkpoint()
        if len(raw) > 16384:
            raise ValueError("B7 persistent ceiling")
        return raw

    @classmethod
    def restore(cls, raw):
        if type(raw) is not bytes or not 8 <= len(raw) <= 16384 or raw[:6] != MAGIC or raw[6] >= len(ARMS):
            raise ValueError("B7 checkpoint")
        obj = cls(ARMS[raw[6]])
        obj.inner = D.Memory.restore(raw[7:])
        if obj.inner.config != configuration(obj.arm) or obj.checkpoint() != raw:
            raise ValueError("B7 configuration/canonical drift")
        return obj

    def read(self, key, at=None, *, tapes=None, audit=None):
        return self.inner.read(key, at, tapes=tapes, audit=audit)

    def observe(self, key, value, at, *, tapes=None, audit=None):
        if self._emit is None or tapes is not self._tapes:
            raise RuntimeError("B7 observation requires active audited scope")
        audit = costs() if audit is None else audit
        old = self.inner
        index = old.schema.index(key)
        code = old.schema.encode(key, value)
        S.integer(at, old.clock + 1)
        candidate = D.Memory.restore(old.checkpoint())
        candidate.observe(key, value, at, tapes=tapes, audit=audit)
        self._emit({"kind": "proposal_complete", "checkpoint_hex": candidate.checkpoint().hex(),
                    "candidate_work_not_committed_work": True})
        passed = self.arm != "reject8"
        checks = targets = 0
        failures = []
        if self.arm.startswith("guard"):
            target_atoms = tuple(address * 3 + bit for address in
                (index, len(old.schema.keys) + old.cursor) for bit in range(3))
            for atom in range(old.bank.atoms):
                if atom in target_atoms or not old.bank.known(atom):
                    continue
                active = B.active_cue(partitioned_cue(old.bank, atom), 128)
                if all(old.bank.values[i] == candidate.bank.values[i] for i, _ in active):
                    self._emit({"kind": "structural_protection", "atom": atom})
                    continue
                damage = structural_damage(old.bank, candidate.bank, active, audit)
                before_read = C.read(old.bank, atom, tapes.read())
                audit["endpoint_samples"] += before_read.samples
                audit["guard_reads"] += 1
                prediction, safe = protection_check(before_read.positives, damage)
                checks += 1
                if not safe:
                    failures.append(atom)
                passed = passed and safe
                self._emit({"kind": "protection_check", "atom": atom,
                    "damage": [damage.numerator, damage.denominator],
                    "positives": before_read.positives, "samples": before_read.samples,
                    "prediction": prediction, "passed": safe})
            for atom in target_atoms:
                target = bool(code >> (atom % 3) & 1)
                result = C.read(candidate.bank, atom, tapes.read())
                audit["endpoint_samples"] += result.samples
                audit["target_checks"] += 1
                safe = acquisition_check(result.positives, target)
                targets += 1
                passed = passed and safe
                self._emit({"kind": "acquisition_check", "atom": atom, "target": target,
                    "positives": result.positives, "samples": result.samples, "passed": safe})
        if passed:
            self.inner = candidate
        self.last_admitted = passed
        audit["admitted_observations" if passed else "rejected_observations"] += 1
        self._emit({"kind": "transaction", "admitted": passed,
            "guard_reads": checks, "target_checks": targets, "failed_protected_atoms": failures,
            "forced_rejection": self.arm == "reject8",
            "history_horizon": len(self.inner.slots), "admitted_clock": self.inner.clock})

    @contextmanager
    def scope(self, tapes, emit):
        global _active
        if _active:
            raise RuntimeError("B7 nested/concurrent scope forbidden")
        _active = True
        self._tapes, self._emit = tapes, emit

        def checked(*args, **kwargs):
            return P.checked_observe(*args, **kwargs, extra_read=tapes.read, emit=emit)

        try:
            with patch.object(C, "cue_for", partitioned_cue), patch.object(C, "observe", checked), G.observe_calls(emit):
                yield self
        finally:
            self._tapes = self._emit = None
            _active = False
