"""Checked fixed-point B14 learner. No floating/exact shadow or label cache.

Numerical primitive counts are not CPU costs. Python is only the integer carrier.
Execute fixtures/evaluation only through separately registered commands.
"""
from copy import deepcopy
from hashlib import sha256
import json

DIM, BITS, CAPACITY, HORIZON = 16, 3, 8, 4
S = 1 << 24
S2, LIMIT, BOUND = S*S, 100000, 32*S
BYTE_LIMIT, SLOT_LIMIT = 32768, 4096
LO, HI = -(1 << 127), (1 << 127)-1
DOMAINS = ("RR03-B13-fixture-v1", "RR03-B13-evaluation-v1")
MODES = ("projected", "delta", "zero", "reset", "mismatch")
TARGET_BOUND = S//2 + 256*S2//65536 + 2*S
DRIFT_BOUND = 256*S2//65536 + 2*S


def integer(x, lo, hi):
    if type(x) is not int or not lo <= x <= hi:
        raise ValueError("integer domain/type")
    return x


def canonical(x):
    return json.dumps(x, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")


def unique(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise ValueError("duplicate JSON key")
        out[k] = v
    return out


class Refusal(ValueError):
    pass


class CertificateError(RuntimeError):
    """Fatal, never caught as learning refusal."""


class Meter:
    def __init__(self, limit=LIMIT):
        self.limit = integer(limit, 0, LIMIT)
        self.operations = self.validations = self.structural_steps = 0
        self.codec_bytes = self.codec_integers = 0
        self.cue_hashes = self.cue_hash_input_bytes = self.cue_coordinates_generated = 0
        # Conservative shape reservation: 1024 state/codec/working scalars,
        # 2048 retained certificate scalars across both banks, 1024 temporaries.
        # No operation history is retained: only bounded per-sweep residuals.
        self.peak_slots_bound = SLOT_LIMIT

    def tick(self):
        if self.operations >= self.limit:
            raise Refusal("integer_operations")
        self.operations += 1

    def checked(self, x):
        self.validations += 1
        if type(x) is not int or not LO <= x <= HI:
            raise Refusal("integer_width")
        return x

    def binary(self, a, b, op):
        self.checked(a); self.checked(b)
        if op == "div" and self.compare(b, 0, "le"):
            raise Refusal("denominator")
        self.tick()
        if op == "add": value = a+b
        elif op == "sub": value = a-b
        elif op == "mul": value = a*b
        elif op == "div": value = a//b
        else: raise ValueError("operation")
        return self.checked(value)

    def add(self, a, b): return self.binary(a, b, "add")
    def sub(self, a, b): return self.binary(a, b, "sub")
    def mul(self, a, b): return self.binary(a, b, "mul")
    def div(self, a, b): return self.binary(a, b, "div")

    def absolute(self, a):
        self.checked(a); self.tick()
        return self.checked(abs(a))

    def compare(self, a, b, kind):
        self.checked(a); self.checked(b); self.tick()
        if kind == "eq": return a == b
        if kind == "lt": return a < b
        if kind == "le": return a <= b
        raise ValueError("comparison")

    def dot(self, a, b):
        self.structural_steps += 1
        if len(a) != DIM or len(b) != DIM:
            raise ValueError("vector dimension")
        out = 0
        for x, y in zip(a, b, strict=True):
            self.structural_steps += 1
            out = self.add(out, self.mul(x, y))
        return out

    def rounded(self, a, b):
        if self.compare(b, 0, "le"):
            raise Refusal("denominator")
        q = self.div(self.add(self.mul(2, self.absolute(a)), b), self.mul(2, b))
        if self.compare(a, 0, "lt"):
            q = self.sub(0, q)
        residual = self.sub(self.mul(b, q), a)
        if not self.compare(self.mul(2, self.absolute(residual)), b, "le"):
            raise CertificateError("rounding certificate")
        return q, residual

    def range(self, vector, bound):
        for x in vector:
            self.structural_steps += 1
            if not self.compare(self.absolute(x), bound, "le"):
                raise Refusal("coordinate_bound" if bound == BOUND else "vector_bound")

    def audit(self):
        return {"integer_operations": self.operations, "integer_validations": self.validations,
                "workspace_slots_upper_bound": self.peak_slots_bound,
                "structural_steps": self.structural_steps, "codec_bytes": self.codec_bytes,
                "codec_integers": self.codec_integers, "operation_limit": self.limit,
                "cue_hashes": self.cue_hashes, "cue_hash_input_bytes": self.cue_hash_input_bytes,
                "cue_coordinates_generated": self.cue_coordinates_generated}


def cue(domain, lineage, kind, key, meter=None):
    if domain not in DOMAINS or kind not in ("C", "H"):
        raise ValueError("cue domain")
    integer(lineage, 0, 3); integer(key, 0, 65535)
    raw = (b"RR03-B13-cue-v1\0" + domain.encode("ascii") + b"\0" +
           lineage.to_bytes(4, "big") + kind.encode("ascii") + key.to_bytes(2, "big"))
    if meter is not None:
        meter.structural_steps += 4
        meter.cue_hashes += 1; meter.cue_hash_input_bytes += len(raw)
        meter.cue_coordinates_generated += DIM
    return tuple(S//4 if byte & 1 else -S//4 for byte in sha256(raw).digest()[:DIM])


def sweep(c, basis, norms, meter, steps=None):
    q = tuple(c)
    steps = [] if steps is None else steps
    meter.range(q, 4*S)
    for b, norm in zip(basis, norms, strict=True):
        dot = meter.dot(q, b)
        shifts, residuals = [], []
        step = {"dot": dot, "denominator": norm, "rounding_residuals": residuals,
                "complete": False}
        steps.append(step)
        for x in b:
            shift, residual = meter.rounded(meter.mul(dot, x), norm)
            shifts.append(shift); residuals.append(residual)
        q = tuple(meter.sub(x, y) for x, y in zip(q, shifts, strict=True))
        meter.range(q, 4*S)
        step["complete"] = True
        meter.structural_steps += DIM + 1
    return q, steps


def direction_certificate(c, v, protected, meter, trace=None):
    target = meter.dot(c, v)
    collateral = []
    if trace is not None:
        trace.update(target_dot=target, protected_dots=collateral)
    for p in protected:
        collateral.append(meter.dot(p, v))
    passed = meter.compare(meter.absolute(meter.sub(target, S2)), S2//65536, "le")
    for dot in collateral:
        passed = meter.compare(meter.absolute(dot), S2//65536, "le") and passed
    return passed, target, collateral


def direction(c, protected, meter, mode, trace=None):
    trace = {} if trace is None else trace
    trace.update(cue=c, protected_cues=protected, direction_complete=False)
    if len(protected) > CAPACITY-1:
        raise ValueError("protected shape")
    if mode == "delta":
        trace.update(direction=c, protected_cues=[], target_dot=meter.dot(c, c),
                     protected_dots=[], direction_complete=True)
        return tuple(c), trace
    basis, norms, sweeps = [], [], []
    trace.update(basis=basis, basis_norms=norms, basis_sweeps=sweeps)
    for p in protected:
        steps = []
        sweeps.append(steps)
        q, _ = sweep(p, basis, norms, meter, steps)
        trace["pending_basis_residual"] = q
        norm = meter.dot(q, q)
        if not meter.compare(norm, 0, "eq"):
            basis.append(q); norms.append(norm)
    steps = []
    trace["projection_sweep"] = steps
    residual, _ = sweep(c, basis, norms, meter, steps)
    trace["residual"] = residual
    energy = meter.dot(residual, residual)
    trace["energy"] = energy
    normalizer = meter.dot(c, residual)
    trace["normalizer"] = normalizer
    if meter.compare(energy, S2//64, "lt") or meter.compare(normalizer, S2//64, "lt"):
        trace["refusal"] = "innovation_floor"
        return None, trace
    v, rounding = [], []
    trace.update(direction=v, normalization_residuals=rounding)
    for x in residual:
        q, r = meter.rounded(meter.mul(x, S2), normalizer)
        v.append(q); rounding.append(r)
    meter.range(v, 128*S)
    passed, target, collateral = direction_certificate(c, v, protected, meter, trace)
    trace.update(target_dot=target, protected_dots=collateral, direction_complete=True)
    if not passed:
        trace["refusal"] = "certificate_tolerance"
        return None, trace
    return tuple(v), trace


def verify_error(actual, bound, meter, name):
    if not meter.compare(meter.absolute(actual), bound, "le"):
        raise CertificateError(name)


def propose(weights, c, protected, value, meter, mode, trace=None):
    trace = {} if trace is None else trace
    trace["proposal_complete"] = False
    v, trace = direction(c, protected, meter, mode, trace)
    if v is None:
        return None, trace
    after, bits = [], []
    trace.update(bits=bits, candidate=after, target_bound_raw=TARGET_BOUND, drift_bound_raw=DRIFT_BOUND)
    for bit, w in enumerate(weights):
        detail = {"bit": bit, "complete": False}
        bits.append(detail)
        before = meter.dot(w, c)
        detail["raw_before"] = before
        z, read_residual = meter.rounded(before, S)
        detail.update(own_score=z, reader_residual=read_residual)
        target = S if value >> bit & 1 else -S
        e = meter.sub(target, z)
        detail["error"] = e
        if not meter.compare(meter.absolute(e), 256*S, "le"):
            raise Refusal("error_bound")
        row, rounding = [], []
        detail.update(rounding_residuals=rounding, partial_candidate=row)
        for x, d in zip(w, v, strict=True):
            shift, residual = meter.rounded(meter.mul(e, d), S)
            rounding.append(residual); row.append(meter.add(x, shift))
        meter.range(row, BOUND)
        new_dot = meter.dot(row, c)
        error = meter.sub(new_dot, meter.mul(target, S))
        detail["target_error_raw"] = error
        lhs = meter.mul(error, S)
        rhs = meter.add(meter.add(meter.mul(meter.sub(before, meter.mul(z, S)), S),
                       meter.mul(e, meter.sub(trace["target_dot"], S2))), meter.dot(rounding, c))
        if not meter.compare(lhs, rhs, "eq"):
            raise CertificateError("update identity")
        verify_error(error, TARGET_BOUND, meter, "target error")
        drifts = []
        detail["protected_drifts_raw"] = drifts
        for p in protected:
            drift = meter.sub(meter.dot(row, p), meter.dot(w, p))
            drifts.append(drift)
            verify_error(drift, DRIFT_BOUND, meter, "protected drift")
        detail["complete"] = True
        after.append(tuple(row))
    trace["proposal_complete"] = True
    return tuple(after), trace


def zeros():
    return tuple((0,)*DIM for _ in range(BITS))


class Memory:
    def __init__(self, mode="projected", domain=DOMAINS[0], lineage=0):
        if mode not in MODES or domain not in DOMAINS:
            raise ValueError("configuration")
        self.mode, self.domain, self.lineage = mode, domain, integer(lineage, 0, 3)
        self.current, self.history = zeros(), zeros()
        self.keys, self.tags, self.clock = [], [None]*HORIZON, 0

    def checkpoint(self, meter=None):
        raw = canonical({"version": "RR03-B14-fixed-v1", "scale": S, "mode": self.mode,
            "domain": self.domain, "lineage": self.lineage, "clock": self.clock,
            "keys": self.keys, "tags": self.tags, "current": self.current, "history": self.history})
        if meter is not None:
            meter.codec_bytes += len(raw); meter.codec_integers += 96
            meter.structural_steps += 110 + len(self.keys)
        if len(raw) > BYTE_LIMIT:
            raise Refusal("checkpoint_bytes")
        return raw

    @classmethod
    def restore(cls, raw, meter=None):
        if type(raw) is not bytes or len(raw) > BYTE_LIMIT:
            raise ValueError("checkpoint bytes")
        if meter is not None:
            meter.codec_bytes += len(raw); meter.structural_steps += 110
        data = json.loads(raw, object_pairs_hook=unique)
        if type(data) is not dict or set(data) != {"version", "scale", "mode", "domain", "lineage", "clock", "keys", "tags", "current", "history"}:
            raise ValueError("checkpoint schema")
        if data["version"] != "RR03-B14-fixed-v1" or type(data["scale"]) is not int or data["scale"] != S:
            raise ValueError("checkpoint version/scale")
        obj = cls(data["mode"], data["domain"], data["lineage"])
        obj.clock = integer(data["clock"], 0, 32)
        keys = data["keys"]
        if type(keys) is not list or len(keys) > CAPACITY:
            raise ValueError("key inventory")
        obj.keys = [integer(k, 0, 65535) for k in keys]
        if keys != sorted(set(keys)):
            raise ValueError("key order")
        tags = data["tags"]
        if type(tags) is not list or len(tags) != HORIZON:
            raise ValueError("tag inventory")
        for slot, tag in enumerate(tags):
            if tag is not None:
                if type(tag) is not list or len(tag) != 2:
                    raise ValueError("tag")
                integer(tag[0], 0, 65535); integer(tag[1], 1, obj.clock)
                if obj.clock-tag[1] >= HORIZON or (tag[1]-1) % HORIZON != slot:
                    raise ValueError("expired/misplaced tag")
        obj.tags = tags
        for name in ("current", "history"):
            rows = data[name]
            if type(rows) is not list or len(rows) != BITS or any(type(r) is not list or len(r) != DIM for r in rows):
                raise ValueError("state dimension")
            values = tuple(tuple(integer(x, -BOUND, BOUND) for x in row) for row in rows)
            if meter is not None:
                meter.codec_integers += 48
                for row in values:
                    meter.range(row, BOUND)
            setattr(obj, name, values)
        if obj.checkpoint(meter) != raw:
            raise ValueError("noncanonical checkpoint")
        return obj

    def _cue(self, kind, key, meter=None):
        return cue(self.domain, self.lineage, kind, key, meter)

    def observe(self, key, value, tick):
        integer(key, 0, 65535); integer(value, 0, 7); integer(tick, self.clock+1, 32)
        meter = Meter()
        before = self.checkpoint(meter)
        work = self.restore(before, meter)
        work.clock = tick
        meter.structural_steps += 30
        work.tags = [tag if tag is not None and tick-tag[1] < HORIZON else None for tag in work.tags]
        slot = (tick-1) % HORIZON
        work.tags[slot] = None
        supplied = value ^ 1 if self.mode == "mismatch" else value
        report = {"current": {}, "history": {}, "supplied_value": supplied}
        for name, address, kind in (("current", key, "C"), ("history", slot, "H")):
            trace = {"admitted": False}
            report[name] = trace
            try:
                meter.structural_steps += 20 + 4*len(work.keys) + 4*len(work.tags)
                if kind == "C" and key not in work.keys and len(work.keys) >= CAPACITY:
                    raise Refusal("current_capacity")
                ids = ([k for k in work.keys if k != key] if kind == "C" else
                       [s for s, tag in enumerate(work.tags) if tag is not None and s != slot])
                protected = [] if self.mode == "delta" else [work._cue(kind, k, meter) for k in ids]
                trace.update(protected_ids=[] if self.mode == "delta" else ids, reference_ids=ids)
                candidate, _ = propose(getattr(work, name), work._cue(kind, address, meter),
                    protected, supplied, meter, "delta" if self.mode == "delta" else "projected", trace)
                if candidate is None:
                    continue
                if self.mode == "zero":
                    trace["refusal"] = "writes_disabled"
                    continue
                previous = getattr(work, name)
                prior_keys, prior_tags = work.keys[:], deepcopy(work.tags)
                setattr(work, name, candidate)
                if kind == "C": work.keys = sorted(set(work.keys+[key]))
                else: work.tags[slot] = [key, tick]
                try:
                    work.checkpoint(meter)
                except Refusal:
                    setattr(work, name, previous)
                    work.keys, work.tags = prior_keys, prior_tags
                    raise
                trace["admitted"] = True
            except Refusal as error:
                trace["refusal"] = str(error)
            except CertificateError as error:
                trace["fatal"] = str(error)
                report.update(cost=meter.audit(), observation_committed=False)
                error.partial_observation = report
                raise
        after = work.checkpoint(meter)
        self.__dict__.update(work.__dict__)
        report.update(cost=meter.audit(), before_sha256=sha256(before).hexdigest(),
                      after_sha256=sha256(after).hexdigest())
        return report

    def read(self, key, at=None):
        integer(key, 0, 65535)
        meter = Meter(); meter.structural_steps += 20
        if at is None:
            address = key if key in self.keys else None
            kind, weights = "C", self.current
        else:
            integer(at, 1, 32)
            address = next((slot for slot, tag in enumerate(self.tags) if tag == [key, at]), None)
            kind, weights = "H", self.history
        if address is None:
            return None, {"scores": [], "cost": meter.audit()}
        c = self._cue(kind, address, meter)
        raw = [meter.dot(w, c) for w in weights]
        rounded = [meter.rounded(x, S) for x in raw]
        scores, decoded = [x[0] for x in rounded], []
        for x in scores:
            if meter.compare(S//2, x, "lt"): decoded.append(True)
            elif meter.compare(x, -S//2, "lt"): decoded.append(False)
            else: decoded.append(None)
        code = None if None in decoded else sum(int(x) << i for i, x in enumerate(decoded))
        return code, {"scores": [[x, S] for x in scores], "raw_scores": raw,
                      "reader_residuals": [x[1] for x in rounded], "cost": meter.audit()}

    def reset(self):
        self.__dict__.update(Memory(self.mode, self.domain, self.lineage).__dict__)
