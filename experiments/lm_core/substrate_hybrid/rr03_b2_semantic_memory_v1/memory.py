"""Paid persistent memories. No evaluator, model, transcript, or exact bank values."""
from copy import deepcopy
from hashlib import sha256, shake_256
import math
import secrets
import struct

from . import schema as S
from experiments.lm_core.substrate_hybrid.rr03_b1_controller_world_v1 import controller as C
from experiments.lm_core.substrate_hybrid.sh06 import runtime as R
from experiments.lm_core.substrate_hybrid.reliable_readout_v1 import mechanism as M

MAGIC = b"R3SM01"
RECORD_KINDS = ("kv", "retrieval", "attention")


class Tapes:
    """Audit-only PRG state; never serialized with a memory or given a label."""
    def __init__(self):
        self.nonce = None
        self.counter = self.bytes = 0
        self.chain = bytes(32)

    def tape(self, size):
        if self.nonce is None:
            self.nonce = secrets.token_bytes(32)
        domain = b"RR03-B2-tape-v1\0" + self.nonce + self.counter.to_bytes(8, "big")
        data = bytearray(shake_256(domain).digest(size))
        data[::3] = bytes(x & 1 for x in data[::3])
        result = bytes(data)
        self.counter += 1
        self.bytes += size
        self.chain = sha256(self.chain + sha256(result).digest()).digest()
        return result

    def read(self):
        return self.tape(M.TAPE_BYTES)

    def training(self, support):
        return tuple(tuple(self.tape(R.TRAIN_BYTES) for _ in range(support))
                     for _ in range(C.MAX_ROUNDS))

    def audit(self):
        return {"nonce": self.nonce.hex() if self.nonce is not None else None,
                "tapes": self.counter, "bytes": self.bytes, "digest_chain": self.chain.hex()}


def costs():
    return dict.fromkeys(("semantic_reads", "index_records_examined", "endpoint_samples",
                         "provided_training_bytes", "used_training_bytes", "proposals",
                         "admitted_proposals", "saturations", "changed_coordinates",
                         "observations", "record_evictions", "recurrent_updates",
                         "attention_slots", "lexical_scores"), 0)


def features(address, dimension, domain=b"RR03-B2-recurrent-v1\0"):
    raw = shake_256(domain + address.to_bytes(4, "big")).digest(dimension)
    return tuple(1 if x & 1 else -1 for x in raw)


def tokens(key):
    return frozenset(("s:" + key.subject, "r:" + key.relation, "o:" + key.object))


def embedding(key):
    raw = shake_256(b"RR03-B2-attention-v1\0" + S.canonical(
        [key.subject, key.relation, key.object])).digest(32)
    return tuple((1 if x & 1 else -1) / math.sqrt(32) for x in raw)


class Memory:
    def __init__(self, configuration):
        self.schema = S.validate_config(configuration)
        self.config = deepcopy(configuration)
        self.kind = configuration["kind"]
        self.clock = -1
        self.records = []
        self.cursor = self.count = 0
        self.slots = [(65535, 0)] * configuration.get("history_slots", 0)
        self.current_seen = bytes((len(self.schema.keys) + 7) // 8)
        self.bank = None
        self.weights = []
        if self.kind == "bank":
            self.bank = C.initial(configuration["dimension"],
                (len(self.schema.keys) + len(self.slots)) * self.schema.bits,
                configuration["support"])
        elif self.kind == "recurrent":
            self.weights = [[0.0] * configuration["dimension"] for _ in range(self.schema.bits)]
        self.checkpoint()
        if self.kind in RECORD_KINDS and self.capacity < 1:
            raise ValueError("budget cannot retain one record")

    def _header(self):
        raw = S.canonical(self.config)
        return MAGIC + len(raw).to_bytes(4, "big") + raw

    @property
    def capacity(self):
        return min(65535, (self.config["byte_budget"] - len(self._header()) - 6) // 8)

    def checkpoint(self):
        if self.kind in RECORD_KINDS:
            payload = struct.pack(">iH", self.clock, len(self.records))
            payload += b"".join(struct.pack(">HIH", *r) for r in self.records)
        elif self.kind == "empty":
            payload = b""
        else:
            payload = struct.pack(">iHH", self.clock, self.cursor, self.count)
            payload += b"".join(struct.pack(">HI", *s) for s in self.slots)
            if self.kind == "bank":
                payload += C.checkpoint(self.bank)
            else:
                payload += self.current_seen
                payload += b"".join(struct.pack(">d", w) for row in self.weights for w in row)
        result = self._header() + payload
        if len(result) > self.config["byte_budget"]:
            raise ValueError("persistent byte budget exhausted")
        return result

    @classmethod
    def restore(cls, data):
        if type(data) is not bytes or not 10 <= len(data) <= S.MAX_BYTES or data[:6] != MAGIC:
            raise ValueError("memory checkpoint header/length")
        end = 10 + int.from_bytes(data[6:10], "big")
        if end > len(data):
            raise ValueError("config truncation")
        configuration = S.loads(data[10:end], S.MAX_BYTES)
        obj = cls(configuration)
        payload = data[end:]
        try:
            obj._restore_payload(payload)
        except (struct.error, IndexError, OverflowError) as error:
            raise ValueError("corrupt memory payload") from error
        if obj.checkpoint() != data:
            raise ValueError("noncanonical or trailing checkpoint bytes")
        return obj

    def _restore_payload(self, payload):
        keys, bits = self.schema.keys, self.schema.bits
        if self.kind in RECORD_KINDS:
            self.clock, count = struct.unpack(">iH", payload[:6])
            S.integer(count, 0, self.capacity)
            if len(payload) != 6 + 8 * count:
                raise ValueError("record payload census")
            self.records = [struct.unpack(">HIH", payload[6 + 8*i:14 + 8*i]) for i in range(count)]
            previous = -1
            for key, at, code in self.records:
                S.integer(key, 0, len(keys) - 1)
                S.integer(at, previous + 1)
                if self.schema.encode(keys[key], self.schema.decode(keys[key], code)) != code:
                    raise ValueError("invalid exact value code")
                previous = at
            if self.clock != previous:
                raise ValueError("record clock")
            return
        if self.kind == "empty":
            if payload:
                raise ValueError("empty memory has no payload")
            return
        self.clock, self.cursor, self.count = struct.unpack(">iHH", payload[:8])
        S.integer(self.clock, -1)
        S.integer(self.cursor, 0, len(self.slots) - 1)
        S.integer(self.count, 0, len(self.slots))
        end = 8 + 6 * len(self.slots)
        self.slots = [struct.unpack(">HI", payload[8 + 6*i:14 + 6*i]) for i in range(len(self.slots))]
        order = (list(range(self.count)) if self.count < len(self.slots)
                 else [(self.cursor + i) % len(self.slots) for i in range(self.count)])
        if self.count < len(self.slots) and self.cursor != self.count:
            raise ValueError("partial ring cursor")
        previous = -1
        for i in order:
            key, at = self.slots[i]
            S.integer(key, 0, len(keys) - 1)
            S.integer(at, previous + 1)
            previous = at
        if any(s != (65535, 0) for i, s in enumerate(self.slots) if i not in order):
            raise ValueError("noncanonical vacant slot")
        if self.clock != previous:
            raise ValueError("ring clock")
        if self.kind == "bank":
            bank = C.restore(payload[end:])
            if (bank.atoms != (len(keys) + len(self.slots)) * bits
                    or len(bank.values) != self.config["dimension"]
                    or bank.support != self.config["support"]):
                raise ValueError("bank/config mismatch")
            for address in range(len(keys) + len(self.slots)):
                known = bank.known(address * bits)
                if any(bank.known(address * bits + j) != known for j in range(bits)):
                    raise ValueError("partial value knownness")
                if address >= len(keys) and known != (address - len(keys) in order):
                    raise ValueError("history knownness/index mismatch")
            if any(not bank.known(key * bits) for key, _ in self.slots if key != 65535):
                raise ValueError("missing current knownness")
            self.bank = bank
        else:
            seen_bytes = len(self.current_seen)
            self.current_seen = payload[end:end + seen_bytes]
            raw = payload[end + seen_bytes:]
            dim = self.config["dimension"]
            if len(self.current_seen) != seen_bytes or len(raw) != bits * dim * 8:
                raise ValueError("recurrent payload length")
            if len(keys) % 8 and self.current_seen[-1] >> (len(keys) % 8):
                raise ValueError("unused recurrent knownness")
            if any(not self._seen(key) for key, _ in self.slots if key != 65535):
                raise ValueError("missing recurrent current knownness")
            values = [x[0] for x in struct.iter_unpack(">d", raw)]
            if any(not math.isfinite(x) or not -8 <= x <= 8
                   or (x == 0 and math.copysign(1, x) < 0) for x in values):
                raise ValueError("invalid recurrent state")
            self.weights = [values[i * dim:(i + 1) * dim] for i in range(bits)]

    def _seen(self, key):
        return bool(self.current_seen[key // 8] & (1 << (key % 8)))

    def _address(self, index, at, audit):
        if at is None:
            if self.kind == "recurrent" and not self._seen(index):
                return None
            return index
        audit["index_records_examined"] += len(self.slots)
        matches = [(time, slot) for slot, (key, time) in enumerate(self.slots)
                   if key == index and time <= at]
        return len(self.schema.keys) + max(matches)[1] if matches else None

    def read(self, key, at=None, *, tapes=None, audit=None):
        index = self.schema.index(key)
        if at is not None:
            S.integer(at)
        audit = costs() if audit is None else audit
        audit["semantic_reads"] += 1
        if self.kind == "empty":
            return None
        if self.kind in RECORD_KINDS:
            code = self._record_read(index, at, audit)
        else:
            address = self._address(index, at, audit)
            if address is None:
                return None
            answers = []
            if self.kind == "bank":
                tapes = Tapes() if tapes is None else tapes
                for bit in range(self.schema.bits):
                    result = C.read(self.bank, address * self.schema.bits + bit, tapes.read())
                    answers.append(result.decision)
                    audit["endpoint_samples"] += result.samples
            else:
                feature = features(address, self.config["dimension"])
                for row in self.weights:
                    score = math.fsum(w * x for w, x in zip(row, feature, strict=True))
                    answers.append(True if score > 0.25 else False if score < -0.25 else None)
            if any(x is None for x in answers):
                return None
            code = sum(int(x) << i for i, x in enumerate(answers))
        return self.schema.decode(key, code)

    def _record_read(self, index, at, audit):
        audit["index_records_examined"] += len(self.records)
        latest = {}
        for key, time, code in self.records:
            if at is None or time <= at:
                latest[key] = (time, code)
        if index not in latest:
            return 0
        if self.kind == "kv":
            return latest[index][1]
        if self.kind == "retrieval":
            query = tokens(self.schema.keys[index])
            scored = []
            for key, (time, code) in latest.items():
                document = tokens(self.schema.keys[key])
                score = len(query & document) / len(query | document)
                scored.append((score, time, code))
            audit["lexical_scores"] += len(scored)
            return max(scored)[2]
        query = embedding(self.schema.keys[index])
        scored = [(math.fsum(a*b for a, b in zip(query, embedding(self.schema.keys[k]), strict=True))
                   * 12, code) for k, (_, code) in latest.items()]
        highest = max(score for score, _ in scored)
        weights = [(math.exp(score - highest), code) for score, code in scored]
        total = math.fsum(w for w, _ in weights)
        votes = {}
        for weight, code in weights:
            votes[code] = votes.get(code, 0.0) + weight / total
        audit["attention_slots"] += len(scored)
        return next((code for code, vote in sorted(votes.items()) if vote > 0.5), 0)

    def observe(self, key, value, at, *, tapes=None, audit=None):
        index = self.schema.index(key)
        code = self.schema.encode(key, value)
        S.integer(at, self.clock + 1)
        audit = costs() if audit is None else audit
        candidate = deepcopy(self)
        candidate._write(index, code, at, Tapes() if tapes is None else tapes, audit)
        candidate.checkpoint()  # validate capacity before changing persistent state
        if self.config["learning"] and self.kind != "empty":
            self.__dict__.update(candidate.__dict__)
        audit["observations"] += 1

    def _write(self, index, code, at, tapes, audit):
        learning = self.config["learning"]
        if self.kind == "empty":
            return
        if self.kind in RECORD_KINDS:
            if not learning:
                return
            self.records.append((index, at, code))
            while len(self.records) > self.capacity:
                latest = {key: i for i, (key, _, _) in enumerate(self.records)}
                victim = next((i for i, (key, _, _) in enumerate(self.records) if latest[key] != i), 0)
                self.records.pop(victim)
                audit["record_evictions"] += 1
            self.clock = at
            return
        for address in (index, len(self.schema.keys) + self.cursor):
            if self.kind == "bank":
                for bit in range(self.schema.bits):
                    result = C.observe(self.bank, address * self.schema.bits + bit,
                        bool((code >> bit) & 1), tapes.read(), tapes.training(self.config["support"]),
                        learning=learning)
                    self.bank = result.state
                    for field in ("endpoint_samples", "provided_training_bytes", "used_training_bytes",
                                  "proposals", "admitted_proposals", "saturations", "changed_coordinates"):
                        audit[field] += getattr(result, field)
            elif learning:
                feature = features(address, self.config["dimension"])
                for bit, row in enumerate(self.weights):
                    target = 1 if (code >> bit) & 1 else -1
                    error = target - math.fsum(w*x for w, x in zip(row, feature, strict=True))
                    self.weights[bit] = [max(-8.0, min(8.0, w + error*x/len(row))) or 0.0
                                         for w, x in zip(row, feature, strict=True)]
                audit["recurrent_updates"] += self.schema.bits
        if learning:
            self.slots[self.cursor] = (index, at)
            self.cursor = (self.cursor + 1) % len(self.slots)
            self.count = min(len(self.slots), self.count + 1)
            if self.kind == "recurrent":
                flags = bytearray(self.current_seen)
                flags[index // 8] |= 1 << (index % 8)
                self.current_seen = bytes(flags)
            self.clock = at
