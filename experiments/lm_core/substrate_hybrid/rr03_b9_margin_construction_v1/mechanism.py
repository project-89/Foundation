"""Privileged analytic controller; no evaluator truth, stochastic learner or model."""
from fractions import Fraction as F
import numpy as np
from ..rr03_b8_constructive_probe_v1 import probe as P

A, E = P.A, P.E
RESERVE, PAD = F(1, 32), F(1, 4096)
BASE, SCALE = F(63, 128), F(63, 64)
ARMS = ("identity", "acquire", "equality", "margin", "kv")
MAGIC = b"R3B901"


def protection_interval(old_mean):
    label = P.classify(old_mean)
    if label is None:
        return F(31, 64), F(1, 2), label, None
    floor = min(P.margin(old_mean, label), RESERVE)
    return ((F(1, 2) + floor, None, label, floor) if label else
            (None, F(31, 64) - floor, label, floor))


def protection_passes(old_mean, new_mean):
    low, high, label, _ = protection_interval(old_mean)
    return (P.classify(new_mean) is label and
            (low is None or new_mean >= low) and (high is None or new_mean <= high))


def problem(state, targets):
    P.require(type(state) is A.C.State and len(state.values) == 128 and state.support == 4,
              "fixed bank geometry")
    P.require(len(targets) == 6, "six target atoms")
    for atom, value in targets.items():
        A.R.integer(atom, 0, state.atoms - 1)
        A.R.boolean(value)
    cues = [A.partitioned_cue(state, atom) for atom in range(state.atoms)]
    protected = tuple(atom for atom in range(state.atoms) if state.known(atom) and atom not in targets)
    return cues, protected


def inequalities(old, cues, targets, protected):
    rows, rhs = [], []

    def interval(atom, low, high):
        row = np.asarray(cues[atom], dtype=np.float64) / 4
        if low is not None:
            rows.append(row)
            rhs.append(float((low - BASE) / SCALE))
        if high is not None:
            rows.append(-row)
            rhs.append(float((BASE - high) / SCALE))

    for atom in sorted(targets):
        interval(atom, F(1, 2) + F(1, 16) if targets[atom] else None,
                 None if targets[atom] else F(31, 64) - F(1, 16))
    for atom in sorted(protected):
        low, high, _, _ = protection_interval(P.mean(old, cues[atom]))
        interval(atom, None if low is None else low + PAD,
                 None if high is None else high - PAD)
    return np.asarray(rows), np.asarray(rhs)


def dykstra(old, matrix, rhs, table):
    P.require(matrix.ndim == 2 and matrix.shape[1] == len(old) and
              rhs.shape == (matrix.shape[0],) and len(rhs) > 0 and
              np.all(np.isfinite(matrix)) and np.all(np.isfinite(rhs)), "halfspace domain")
    active = [np.flatnonzero(row) for row in matrix]
    normals = [row[indices] for row, indices in zip(matrix, active, strict=True)]
    norms = [float(normal @ normal) for normal in normals]
    P.require(all(norm > 0 for norm in norms), "zero halfspace normal")
    z = np.array([P.response(k) for k in old], dtype=np.float64)
    corrections = np.zeros(len(rhs))
    box_correction = np.zeros(len(old))
    for _ in range(256):
        for j, (indices, normal, norm) in enumerate(zip(active, normals, norms, strict=True)):
            y = z[indices] + corrections[j] * normal
            step = max(0., (rhs[j] - float(normal @ y)) / norm)
            z[indices] = y + step * normal
            corrections[j] = -step
        y = z + box_correction
        z = np.clip(y, table[0], table[-1])
        box_correction = y - z
    P.require(np.all(np.isfinite(z)), "nonfinite proposal")
    values = P.quantize(z, table)
    return values, {"sweeps": 256, "halfspaces": len(rhs),
                    "terminal_max_violation": max(0., float(np.max(rhs - matrix @ z))),
                    "quantized_max_violation": max(0., float(np.max(
                        rhs - matrix @ np.array([P.response(k) for k in values])))),
                    "terminal_bound_coordinates": sum(abs(k) == 32768 for k in values)}


def propose(state, targets, operator, table):
    P.require(operator in ARMS[:-1], "bank operator")
    cues, protected = problem(state, targets)
    if operator == "identity":
        return state.values, None
    if operator == "equality":
        rows = [np.array(cues[a]) / 4 for a in sorted(targets)]
        desired = [1/14 if targets[a] else -1/14 for a in sorted(targets)]
        old_z = np.array([P.response(k) for k in state.values])
        for atom in protected:
            row = np.array(cues[atom]) / 4
            rows.append(row)
            desired.append(float(row @ old_z))
        return P.construct(state.values, rows, desired, table)
    rows, rhs = inequalities(state.values, cues, targets, protected if operator == "margin" else ())
    return dykstra(state.values, rows, rhs, table)


def verify(state, new, targets):
    A.B.coordinates(new)
    P.require(len(new) == 128, "candidate dimension")
    cues, protected = problem(state, targets)
    legacy = P.verify(state.values, new, cues, targets, protected)
    checks = []
    census = {"strong": 0, "weak": 0, "abstaining": 0}
    for atom in protected:
        old_mean, new_mean = P.mean(state.values, cues[atom]), P.mean(new, cues[atom])
        low, high, label, floor = protection_interval(old_mean)
        category = "abstaining" if label is None else "strong" if floor == RESERVE else "weak"
        census[category] += 1
        checks.append({"atom": atom, "before_mean": P.ratio(old_mean), "after_mean": P.ratio(new_mean),
                       "label": label, "margin_floor": None if floor is None else P.ratio(floor),
                       "category": category, "passed": protection_passes(old_mean, new_mean)})
    preserved = all(c["passed"] for c in checks)
    return {"acquired": legacy["acquired"], "preserved": preserved,
            "joint": legacy["acquired"] and preserved, "protection": checks,
            "protection_census": census, "empty_protection": not protected,
            "b8": legacy}


def target_atoms(memory, key, value):
    index, code = memory.schema.index(key), memory.schema.encode(key, value)
    return {address * 3 + bit: bool(code >> bit & 1)
            for address in (index, len(memory.schema.keys) + memory.cursor) for bit in range(3)}


def commit_bank(old, values, targets, key, tick):
    candidate = A.D.Memory.restore(old.checkpoint())
    flags = bytearray(old.bank.seen)
    for atom in targets:
        flags[atom // 8] |= 1 << (atom % 8)
    candidate.bank = A.C.State(values, old.bank.atoms, 4, bytes(flags))
    candidate.slots[old.cursor] = (old.schema.index(key), tick)
    candidate.cursor = (old.cursor + 1) % len(old.slots)
    candidate.count = min(len(old.slots), old.count + 1)
    candidate.clock = tick
    return A.D.Memory.restore(candidate.checkpoint())


class Memory:
    def __init__(self, operator, horizon=0):
        P.require(operator in ARMS, "operator")
        P.require(horizon == 0 if operator == "kv" else horizon in (8, 24), "horizon")
        self.operator = operator
        self.inner = A.D.Memory(A.configuration("kv" if operator == "kv" else "base" + str(horizon)))

    def checkpoint(self):
        raw = MAGIC + bytes([ARMS.index(self.operator)]) + self.inner.checkpoint()
        P.require(len(raw) <= 16384, "inclusive persistent limit")
        return raw

    @classmethod
    def restore(cls, raw):
        P.require(type(raw) is bytes and 8 <= len(raw) <= 16384 and raw[:6] == MAGIC and
                  raw[6] < len(ARMS), "B9 checkpoint")
        inner = A.D.Memory.restore(raw[7:])
        operator = ARMS[raw[6]]
        result = cls(operator, inner.config.get("history_slots", 0))
        P.require(result.inner.config == inner.config, "B9 configuration")
        result.inner = inner
        P.require(result.checkpoint() == raw, "noncanonical B9 bytes")
        return result

    def observe(self, key, value, tick, table):
        A.S.integer(tick, self.inner.clock + 1)
        if self.operator == "kv":
            self.inner.observe(key, value, tick)
            return {"admitted": True, "metrics": None, "proposal": None, "numerical": None}
        targets = target_atoms(self.inner, key, value)
        candidate, numerical = propose(self.inner.bank, targets, self.operator, table)
        metrics = verify(self.inner.bank, candidate, targets)
        admitted = (metrics["acquired"] if self.operator == "acquire" else
                    metrics["joint"] if self.operator in ("equality", "margin") else False)
        if admitted:
            self.inner = commit_bank(self.inner, candidate, targets, key, tick)
        return {"admitted": admitted, "metrics": metrics, "proposal": list(candidate),
                "targets": targets, "numerical": numerical}

    def read(self, key, at=None):
        if self.operator == "kv":
            return self.inner.read(key, at), {"reader": "exact_kv"}
        address = self.inner._address(self.inner.schema.index(key), at, A.D.costs())
        if address is None:
            return None, {"reader": "exact_mean", "unavailable_history": True, "bits": []}
        bits = []
        for bit in range(3):
            atom = address * 3 + bit
            mean = P.mean(self.inner.bank.values, A.partitioned_cue(self.inner.bank, atom))
            known = self.inner.bank.known(atom)
            bits.append({"atom": atom, "known": known, "mean": P.ratio(mean),
                         "answer": P.classify(mean) if known else None})
        code = None if any(b["answer"] is None for b in bits) else sum(
            int(b["answer"]) << i for i, b in enumerate(bits))
        value = None if code is None else self.inner.schema.decode(key, code)
        return value, {"reader": "exact_mean", "unavailable_history": False, "bits": bits}
