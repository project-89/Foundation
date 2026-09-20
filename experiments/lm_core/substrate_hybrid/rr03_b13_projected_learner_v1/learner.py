"""B13 causal exact-rational reference; NOT the SH06/oscillator learning law.

Only keys/tags and shared learned coordinates persist. No label table, replay,
global target solver, evaluator, random source or model enters this module.
Run fixtures/evaluation only through their separately registered commands.
"""
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
import json

DIM, BITS, CAPACITY, HORIZON = 16, 3, 8, 4
BOUND, FRACTION_BITS, OP_LIMIT, SLOT_LIMIT, BYTE_LIMIT = 32, 128, 50000, 4096, 32768
FLOOR = F(1, 64)
DOMAINS = ("RR03-B13-fixture-v1", "RR03-B13-evaluation-v1")
MODES = ("projected", "delta", "zero", "reset", "mismatch")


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


def rat(x):
    if type(x) is not F or max(abs(x.numerator).bit_length(), x.denominator.bit_length()) > FRACTION_BITS:
        raise Refusal("fraction_bits")
    return x


def wire(x):
    rat(x)
    return [x.numerator, x.denominator]


def unwire(x):
    if type(x) is not list or len(x) != 2:
        raise ValueError("rational pair")
    a, b = x
    integer(a, -(2**FRACTION_BITS - 1), 2**FRACTION_BITS - 1)
    integer(b, 1, 2**FRACTION_BITS - 1)
    value = F(a, b)
    if wire(value) != x:
        raise ValueError("unreduced rational")
    return value


class Refusal(ValueError):
    """Declared resource/capacity refusal; not a certificate failure."""


class CertificateError(RuntimeError):
    pass


class Meter:
    """One observation-wide budget, including failed work and certificates.

    Slot reservation is conservative shape accounting, not Python heap size.
    1024 covers old/working/candidate96-coordinate memories, four simultaneous
    16x3 matrices, all residual/readout/encoding scalar temporaries; add two
    16-entry vectors and two norms per protected cue for basis and certificate
    reconstruction. The largest protected set has7 cues: reservation1262.
    Original cue generation, metadata scans and codec costs are separate.
    """
    def __init__(self, limit=OP_LIMIT):
        self.limit = integer(limit, 0, OP_LIMIT)
        self.operations = self.validations = self.peak_slots_bound = 0
        self.metadata_scans = self.codec_bytes = self.codec_rationals = 0
        self.cue_hashes = self.cue_hash_input_bytes = self.cue_coordinates_generated = 0

    def reserve(self, protected):
        size = 1024 + 34 * protected
        self.peak_slots_bound = max(self.peak_slots_bound, size)
        if size > SLOT_LIMIT:
            raise Refusal("workspace_slots")

    def tick(self):
        if self.operations >= self.limit:
            raise Refusal("rational_operations")
        self.operations += 1

    def checked(self, x):
        self.validations += 1
        return rat(x)

    def binary(self, a, b, op):
        if op == "div" and self.compare(b, F(0), "eq"):
            raise CertificateError("division by zero")
        self.tick()
        self.checked(a); self.checked(b)
        if op == "add":
            value = a + b
        elif op == "sub":
            value = a - b
        elif op == "mul":
            value = a * b
        elif op == "div":
            value = a / b
        else:
            raise ValueError("operation")
        return self.checked(value)

    def add(self, a, b): return self.binary(a, b, "add")
    def sub(self, a, b): return self.binary(a, b, "sub")
    def mul(self, a, b): return self.binary(a, b, "mul")
    def div(self, a, b): return self.binary(a, b, "div")

    def absolute(self, a):
        return self.mul(F(-1), a) if self.compare(a, F(0), "lt") else a

    def compare(self, a, b, kind):
        self.tick(); self.checked(a); self.checked(b)
        if kind == "eq": return a == b
        if kind == "lt": return a < b
        if kind == "le": return a <= b
        raise ValueError("comparison")

    def dot(self, a, b):
        if len(a) != DIM or len(b) != DIM:
            raise ValueError("vector dimension")
        result = F(0)
        for x, y in zip(a, b, strict=True):
            result = self.add(result, self.mul(x, y))
        return result

    def audit(self):
        return {"rational_operations": self.operations, "rational_validations": self.validations,
                "workspace_slots_upper_bound": self.peak_slots_bound,
                "metadata_scans": self.metadata_scans, "codec_bytes": self.codec_bytes,
                "codec_rationals": self.codec_rationals, "operation_limit": self.limit,
                "cue_hashes": self.cue_hashes, "cue_hash_input_bytes": self.cue_hash_input_bytes,
                "cue_coordinates_generated": self.cue_coordinates_generated}


def cue(domain, lineage, kind, key, meter=None):
    if domain not in DOMAINS or kind not in ("C", "H"):
        raise ValueError("cue domain")
    integer(lineage, 0, 3); integer(key, 0, 65535)
    raw = (b"RR03-B13-cue-v1\0" + domain.encode("ascii") + b"\0" +
           lineage.to_bytes(4, "big") + kind.encode("ascii") + key.to_bytes(2, "big"))
    if meter is not None:
        meter.cue_hashes += 1; meter.cue_hash_input_bytes += len(raw)
        meter.cue_coordinates_generated += DIM
    return tuple(F(1 if byte & 1 else -1, 4) for byte in sha256(raw).digest()[:DIM])


def direction(c, protected, meter, mode):
    """Construct AND check the actual residual, including dependent cue spans."""
    if mode == "delta":
        # No protected-geometry computation can refuse the unprotected control.
        meter.reserve(0)
        norm = meter.dot(c, c)
        v = tuple(meter.div(x, norm) for x in c)
        target_dot = meter.dot(c, v)
        if not meter.compare(target_dot, F(1), "eq"):
            raise CertificateError("normalized unprotected target")
        return v, {"cue": [wire(x) for x in c], "direction": [wire(x) for x in v],
                   "normalizer": wire(norm), "target_dot": wire(target_dot),
                   "protected_cues": [], "mechanism": "unprotected_normalized_delta"}
    meter.reserve(len(protected))
    basis, norms = [], []
    for p in protected:
        q = tuple(p)
        for b, norm in zip(basis, norms, strict=True):
            coefficient = meter.div(meter.dot(p, b), norm)
            q = tuple(meter.sub(x, meter.mul(coefficient, z)) for x, z in zip(q, b, strict=True))
        norm = meter.dot(q, q)
        if not meter.compare(norm, F(0), "eq"):
            basis.append(q); norms.append(norm)
    residual = tuple(c)
    for b, norm in zip(basis, norms, strict=True):
        coefficient = meter.div(meter.dot(c, b), norm)
        residual = tuple(meter.sub(x, meter.mul(coefficient, z))
                         for x, z in zip(residual, b, strict=True))
    energy = meter.dot(residual, residual)
    trace = {"cue": [wire(x) for x in c], "protected_cues": [[wire(x) for x in p] for p in protected],
             "basis": [[wire(x) for x in b] for b in basis], "basis_norms": [wire(x) for x in norms],
             "residual": [wire(x) for x in residual], "energy": wire(energy)}
    # Check all original cues and every actual basis vector, not assumed GS laws.
    for i, b in enumerate(basis):
        if not meter.compare(meter.dot(b, b), norms[i], "eq"):
            raise CertificateError("basis norm")
        for d in basis[:i]:
            if not meter.compare(meter.dot(b, d), F(0), "eq"):
                raise CertificateError("basis not orthogonal")
    for p in protected:
        if not meter.compare(meter.dot(p, residual), F(0), "eq"):
            raise CertificateError("residual not protected")
    if not meter.compare(meter.dot(c, residual), energy, "eq"):
        raise CertificateError("residual energy identity")
    reconstructed = tuple(c)
    for b, norm in zip(basis, norms, strict=True):
        coefficient = meter.div(meter.dot(c, b), norm)
        reconstructed = tuple(meter.sub(x, meter.mul(coefficient, z))
                              for x, z in zip(reconstructed, b, strict=True))
    if not all(meter.compare(x, y, "eq") for x, y in zip(reconstructed, residual, strict=True)):
        raise CertificateError("residual reconstruction")
    if meter.compare(energy, FLOOR, "lt"):
        trace["refusal"] = "innovation_floor"
        return None, trace
    v = tuple(meter.div(x, energy) for x in residual)
    target_dot = meter.dot(c, v)
    collateral = [meter.dot(p, v) for p in protected]
    trace.update(direction=[wire(x) for x in v], target_dot=wire(target_dot),
                 protected_dots=[wire(x) for x in collateral])
    if not meter.compare(target_dot, F(1), "eq"):
        raise CertificateError("normalized target")
    if not all(meter.compare(x, F(0), "eq") for x in collateral):
        raise CertificateError("normalized protection")
    return v, trace


def propose(weights, c, protected, value, meter, mode):
    v, trace = direction(c, protected, meter, mode)
    if v is None:
        return None, trace
    after, old_scores, errors = [], [], []
    for bit, w in enumerate(weights):
        before = meter.dot(w, c)
        error = meter.sub(F(1 if value >> bit & 1 else -1), before)
        old_scores.append(before); errors.append(error)
        after.append(tuple(meter.add(x, meter.mul(error, d)) for x, d in zip(w, v, strict=True)))
    trace.update(old_scores=[wire(x) for x in old_scores], errors=[wire(x) for x in errors])
    fits = True
    coordinate_headroom, triangle_bounds, triangle_premises, gains = [], [], [], []
    normalizer = unwire(trace["normalizer"] if mode == "delta" else trace["energy"])
    for bit, row in enumerate(after):
        gain = meter.div(errors[bit], normalizer)
        gain_ceiling = meter.mul(F(64), meter.absolute(errors[bit]))
        gains.append({"coefficient": wire(gain), "floor_bound": wire(gain_ceiling),
                      "floor_bound_holds": meter.compare(meter.absolute(gain), gain_ceiling, "le")})
        rooms, bounds, premises = [], [], []
        for index, x in enumerate(row):
            fits = meter.compare(F(-BOUND), x, "le") and fits
            fits = meter.compare(x, F(BOUND), "le") and fits
            rooms.append(wire(meter.sub(F(BOUND), meter.absolute(x))))
            bound = meter.add(meter.absolute(weights[bit][index]),
                meter.mul(meter.absolute(errors[bit]), meter.absolute(v[index])))
            bounds.append(wire(bound)); premises.append(meter.compare(bound, F(BOUND), "le"))
        coordinate_headroom.append(rooms); triangle_bounds.append(bounds); triangle_premises.append(premises)
    trace.update(coordinate_headroom=coordinate_headroom, triangle_bounds=triangle_bounds,
                 triangle_headroom_premises=triangle_premises, gains=gains,
                 coordinate_bound_passed=fits,
                 triangle_and_gain_are_diagnostics_not_extra_admission_gates=True)
    if not fits:
        trace["refusal"] = "coordinate_bound"
        return None, trace
    trace["candidate"] = [[wire(x) for x in row] for row in after]
    return tuple(after), trace


def zeros():
    return tuple((F(0),) * DIM for _ in range(BITS))


class Memory:
    def __init__(self, mode="projected", domain=DOMAINS[0], lineage=0):
        if mode not in MODES or domain not in DOMAINS:
            raise ValueError("configuration")
        self.mode, self.domain, self.lineage = mode, domain, integer(lineage, 0, 3)
        self.current, self.history = zeros(), zeros()
        self.keys, self.tags, self.clock = [], [None] * HORIZON, 0

    def checkpoint(self, meter=None):
        raw = canonical({"version": "RR03-B13-linear-v1", "mode": self.mode,
            "domain": self.domain, "lineage": self.lineage, "clock": self.clock,
            "keys": self.keys, "tags": self.tags,
            "current": [[wire(x) for x in row] for row in self.current],
            "history": [[wire(x) for x in row] for row in self.history]})
        if meter is not None:
            meter.codec_bytes += len(raw); meter.codec_rationals += 2 * BITS * DIM
        if len(raw) > BYTE_LIMIT:
            raise Refusal("checkpoint_bytes")
        return raw

    @classmethod
    def restore(cls, raw, meter=None):
        if type(raw) is not bytes or len(raw) > BYTE_LIMIT:
            raise ValueError("checkpoint bytes")
        if meter is not None:
            meter.codec_bytes += len(raw)
        data = json.loads(raw, object_pairs_hook=unique)
        if type(data) is not dict or set(data) != {"version", "mode", "domain", "lineage", "clock", "keys", "tags", "current", "history"}:
            raise ValueError("checkpoint schema")
        if data["version"] != "RR03-B13-linear-v1":
            raise ValueError("checkpoint version")
        obj = cls(data["mode"], data["domain"], data["lineage"])
        obj.clock = integer(data["clock"], 0, 65535)
        keys = data["keys"]
        if type(keys) is not list or len(keys) > CAPACITY or keys != sorted(set(keys)):
            raise ValueError("current key inventory")
        obj.keys = [integer(k, 0, 65535) for k in keys]
        tags = data["tags"]
        if type(tags) is not list or len(tags) != HORIZON:
            raise ValueError("history tag inventory")
        for slot, tag in enumerate(tags):
            if tag is not None:
                if type(tag) is not list or len(tag) != 2:
                    raise ValueError("history tag")
                integer(tag[0], 0, 65535); integer(tag[1], 1, obj.clock)
                if obj.clock - tag[1] >= HORIZON or (tag[1] - 1) % HORIZON != slot:
                    raise ValueError("expired or misplaced tag")
        obj.tags = tags
        for name in ("current", "history"):
            rows = data[name]
            if type(rows) is not list or len(rows) != BITS or any(type(r) is not list or len(r) != DIM for r in rows):
                raise ValueError("state dimension")
            values = tuple(tuple(unwire(x) for x in row) for row in rows)
            for row in values:
                for x in row:
                    if meter is not None:
                        meter.codec_rationals += 1
                        valid = meter.compare(F(-BOUND), x, "le")
                        valid = meter.compare(x, F(BOUND), "le") and valid
                    else:
                        valid = -BOUND <= x <= BOUND
                    if not valid:
                        raise ValueError("coordinate bounds")
            setattr(obj, name, values)
        if obj.checkpoint(meter) != raw:
            raise ValueError("noncanonical checkpoint")
        return obj

    def _cue(self, kind, key, meter=None):
        return cue(self.domain, self.lineage, kind, key, meter)

    def observe(self, key, value, tick):
        integer(key, 0, 65535); integer(value, 0, 7); integer(tick, self.clock + 1, 65535)
        meter = Meter(); meter.reserve(0)
        before = self.checkpoint(meter)
        work = self.restore(before, meter)
        work.clock = tick
        meter.metadata_scans += len(work.tags)
        work.tags = [tag if tag is not None and tick - tag[1] < HORIZON else None for tag in work.tags]
        slot = (tick - 1) % HORIZON
        work.tags[slot] = None
        supplied = value ^ 1 if self.mode == "mismatch" else value
        report = {"current": {}, "history": {}, "supplied_value": supplied}
        for name, address, kind in (("current", key, "C"), ("history", slot, "H")):
            trace = {"admitted": False}
            report[name] = trace
            try:
                meter.metadata_scans += len(work.keys) if kind == "C" else len(work.tags)
                if kind == "C" and key not in work.keys and len(work.keys) >= CAPACITY:
                    raise Refusal("current_capacity")
                ids = ([k for k in work.keys if k != key] if kind == "C" else
                       [s for s, tag in enumerate(work.tags) if tag is not None and s != slot])
                protected = [] if self.mode == "delta" else [work._cue(kind, k, meter) for k in ids]
                candidate, detail = propose(getattr(work, name), work._cue(kind, address, meter),
                    protected, supplied, meter, "delta" if self.mode == "delta" else "projected")
                trace.update(detail, protected_ids=[] if self.mode == "delta" else ids, reference_ids=ids)
                if candidate is None:
                    continue
                if self.mode == "zero":
                    trace["refusal"] = "writes_disabled"
                    continue
                previous = getattr(work, name)
                prior_keys, prior_tags = work.keys[:], deepcopy(work.tags)
                setattr(work, name, candidate)
                if kind == "C":
                    work.keys = sorted(set(work.keys + [key]))
                else:
                    work.tags[slot] = [key, tick]
                try:
                    work.checkpoint(meter)
                except Refusal:
                    setattr(work, name, previous)
                    work.keys, work.tags = prior_keys, prior_tags
                    raise
                trace["admitted"] = True
            except Refusal as error:
                trace["refusal"] = str(error)
        after = work.checkpoint(meter)
        self.__dict__.update(work.__dict__)
        report.update(cost=meter.audit(), before_sha256=sha256(before).hexdigest(),
                      after_sha256=sha256(after).hexdigest())
        return report

    def read(self, key, at=None):
        integer(key, 0, 65535)
        meter = Meter(); meter.reserve(0)
        if at is None:
            meter.metadata_scans += len(self.keys)
            address = key if key in self.keys else None
            kind, weights = "C", self.current
        else:
            integer(at, 1, 65535)
            meter.metadata_scans += len(self.tags)
            address = next((slot for slot, tag in enumerate(self.tags) if tag == [key, at]), None)
            kind, weights = "H", self.history
        if address is None:
            return None, {"scores": [], "cost": meter.audit()}
        c = self._cue(kind, address, meter)
        scores = [meter.dot(w, c) for w in weights]
        decoded = []
        for x in scores:
            if meter.compare(F(1, 2), x, "lt"):
                decoded.append(True)
            elif meter.compare(x, F(-1, 2), "lt"):
                decoded.append(False)
            else:
                decoded.append(None)
        code = None if None in decoded else sum(int(x) << i for i, x in enumerate(decoded))
        return code, {"scores": [wire(x) for x in scores], "cost": meter.audit()}

    def reset(self):
        self.__dict__.update(Memory(self.mode, self.domain, self.lineage).__dict__)
