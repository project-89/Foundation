"""Paid controls for B13. The SH06 primitive and B1 policy are imported unchanged."""
from copy import deepcopy
from hashlib import sha256
import json

from . import learner as L
from ..rr03_b1_controller_world_v1 import controller as C
from ..rr03_b2_semantic_memory_v1 import memory as D

ARMS = L.MODES + ("sh06", "kv")


def tapes(nonce=None):
    result = D.Tapes()
    if nonce is not None:
        if type(nonce) is not bytes or len(nonce) != 32:
            raise ValueError("read-only restore nonce")
        result.nonce = nonce
    return result


class Control:
    def __init__(self, arm, domain=L.DOMAINS[0], lineage=0):
        if arm not in ("sh06", "kv") or domain not in L.DOMAINS:
            raise ValueError("control configuration")
        self.arm, self.domain, self.lineage = arm, domain, L.integer(lineage, 0, 3)
        self.clock, self.keys, self.tags = 0, [], [None] * L.HORIZON
        self.bank = C.initial(128, 75, 4) if arm == "sh06" else None
        self.current, self.records = {}, []

    def checkpoint(self, cost=None):
        data = {"version": "RR03-B13-control-v1", "arm": self.arm,
                "domain": self.domain, "lineage": self.lineage, "clock": self.clock}
        if self.arm == "sh06":
            data.update(bank=C.checkpoint(self.bank).hex(), keys=self.keys, tags=self.tags)
        else:
            data.update(current=[[k, v] for k, v in sorted(self.current.items())], records=self.records)
        raw = L.canonical(data)
        if cost is not None:
            cost["codec_bytes"] += len(raw)
            cost["checkpoint_serializations"] += 1
        if len(raw) > L.BYTE_LIMIT:
            if cost is not None:
                cost["checkpoint_serialization_refusals"] += 1
            raise L.Refusal("checkpoint_bytes")
        return raw

    @classmethod
    def restore(cls, raw, cost=None):
        if type(raw) is not bytes or len(raw) > L.BYTE_LIMIT:
            raise ValueError("control checkpoint bytes")
        if cost is not None:
            cost["codec_bytes"] += len(raw)
            cost["checkpoint_decodings"] += 1
        data = json.loads(raw, object_pairs_hook=L.unique)
        if type(data) is not dict or data.get("version") != "RR03-B13-control-v1":
            raise ValueError("control checkpoint version")
        obj = cls(data["arm"], data["domain"], data["lineage"])
        obj.clock = L.integer(data["clock"], 0, 65535)
        common = {"version", "arm", "domain", "lineage", "clock"}
        if obj.arm == "sh06":
            if set(data) != common | {"bank", "keys", "tags"}:
                raise ValueError("SH06 schema")
            obj.bank = C.restore(bytes.fromhex(data["bank"]))
            if (len(obj.bank.values), obj.bank.atoms, obj.bank.support) != (128, 75, 4):
                raise ValueError("SH06 geometry")
            keys, tags = data["keys"], data["tags"]
            if type(keys) is not list or len(keys) > L.CAPACITY or keys != sorted(set(keys)):
                raise ValueError("SH06 keys")
            obj.keys = [L.integer(k, 0, 16) for k in keys]
            if type(tags) is not list or len(tags) != L.HORIZON:
                raise ValueError("SH06 tags")
            for slot, tag in enumerate(tags):
                if tag is not None:
                    if type(tag) is not list or len(tag) != 2:
                        raise ValueError("SH06 tag")
                    L.integer(tag[0], 0, 65535); L.integer(tag[1], 1, obj.clock)
                    if obj.clock - tag[1] >= L.HORIZON or (tag[1] - 1) % L.HORIZON != slot:
                        raise ValueError("SH06 expired/misplaced tag")
            obj.tags = tags
        else:
            if set(data) != common | {"current", "records"}:
                raise ValueError("KV schema")
            rows, records = data["current"], data["records"]
            if type(rows) is not list or type(records) is not list:
                raise ValueError("KV records")
            for row in rows:
                if type(row) is not list or len(row) != 2:
                    raise ValueError("KV current row")
                key, value = row
                L.integer(key, 0, 65535); L.integer(value, 0, 7)
                if key in obj.current:
                    raise ValueError("duplicate KV key")
                obj.current[key] = value
            last = 0
            for row in records:
                if type(row) is not list or len(row) != 3:
                    raise ValueError("KV history row")
                tick, key, value = row
                L.integer(tick, last + 1, obj.clock)
                L.integer(key, 0, 65535); L.integer(value, 0, 7)
                last = tick
            obj.records = records
        if obj.checkpoint(cost) != raw:
            raise ValueError("noncanonical control checkpoint")
        return obj

    def observe(self, key, value, tick, innovation=None):
        L.integer(key, 0, 65535); L.integer(value, 0, 7); L.integer(tick, self.clock + 1, 65535)
        report = {"current": {"admitted": False}, "history": {"admitted": False},
                  "cost": {"metadata_scans": 0, "record_evictions": 0,
                           "attempted_record_evictions": 0, "discarded_record_evictions": 0,
                           "codec_bytes": 0, "checkpoint_serializations": 0,
                           "checkpoint_serialization_refusals": 0, "checkpoint_decodings": 0}}
        cost = report["cost"]
        before = self.checkpoint(cost)
        work = self.restore(before, cost)
        work.clock = tick
        if self.arm == "kv":
            for name in ("current", "history"):
                old_current, old_records = dict(work.current), deepcopy(work.records)
                if name == "current":
                    cost["metadata_scans"] += len(work.current)
                    work.current[key] = value
                else:
                    work.records.append([tick, key, value])
                evicted = 0
                while True:
                    try:
                        raw = work.checkpoint(cost)
                        report[name]["admitted"] = True
                        cost["record_evictions"] += evicted
                        break
                    except L.Refusal:
                        # Full-byte control, not a hand-imposed eight-key/four-tick cap.
                        if work.records and (name == "current" or len(work.records) > 1):
                            work.records.pop(0); evicted += 1
                            cost["attempted_record_evictions"] += 1
                        else:
                            work.current, work.records = old_current, old_records
                            cost["discarded_record_evictions"] += evicted
                            report[name]["refusal"] = "checkpoint_bytes"
                            break
        else:
            stream = tapes() if innovation is None else innovation
            cost["metadata_scans"] += len(work.tags)
            work.tags = [tag if tag is not None and tick - tag[1] < L.HORIZON else None for tag in work.tags]
            slot = (tick - 1) % L.HORIZON
            work.tags[slot] = None
            for name, address in (("current", key), ("history", 17 + slot)):
                trace = report[name]
                if name == "current":
                    cost["metadata_scans"] += len(work.keys)
                    if key > 16 or key not in work.keys and len(work.keys) >= L.CAPACITY:
                        trace["refusal"] = "address_capacity" if key > 16 else "current_capacity"
                        continue
                candidate, bit_trace = work.bank, []
                for bit in range(L.BITS):
                    result = C.observe(candidate, address * 3 + bit, bool(value >> bit & 1),
                                       stream.read(), stream.training(4))
                    candidate = result.state
                    row = {field: getattr(result, field) for field in (
                        "mode", "prediction", "rounds", "proposals", "admitted_proposals",
                        "saturations", "changed_coordinates", "knownness_changed",
                        "endpoint_samples", "provided_training_bytes", "used_training_bytes")}
                    row["atom"] = address * 3 + bit
                    bit_trace.append(row)
                    for field in ("proposals", "admitted_proposals", "saturations", "changed_coordinates",
                                  "endpoint_samples", "provided_training_bytes", "used_training_bytes"):
                        cost[field] = cost.get(field, 0) + row[field]
                # No projected certificate/margin gate. The original coordinate guard is unchanged.
                old_bank, old_keys, old_tags = work.bank, work.keys[:], deepcopy(work.tags)
                work.bank = candidate
                if name == "current":
                    work.keys = sorted(set(work.keys + [key]))
                else:
                    work.tags[slot] = [key, tick]
                try:
                    raw = work.checkpoint(cost)
                    trace["admitted"] = True
                except L.Refusal:
                    work.bank, work.keys, work.tags = old_bank, old_keys, old_tags
                    trace["refusal"] = "checkpoint_bytes"
                trace["bits"] = bit_trace
            report["tapes"] = stream.audit()
        after = work.checkpoint(cost)
        self.__dict__.update(work.__dict__)
        report.update(before_sha256=sha256(before).hexdigest(), after_sha256=sha256(after).hexdigest())
        return report

    def read(self, key, at=None, innovation=None):
        L.integer(key, 0, 65535)
        if at is not None:
            L.integer(at, 1, 65535)
        if self.arm == "kv":
            if at is None:
                return self.current.get(key), {"cost": {"metadata_scans": len(self.current)}}
            value, scans = None, 0
            for tick, stored, result in self.records:
                scans += 1
                if tick == at and stored == key:
                    value = result
            return value, {"cost": {"metadata_scans": scans}}
        if at is None:
            address = key if key in self.keys else None
            scans = len(self.keys)
        else:
            address = next((17 + slot for slot, tag in enumerate(self.tags) if tag == [key, at]), None)
            scans = len(self.tags)
        if address is None:
            return None, {"cost": {"metadata_scans": scans, "endpoint_samples": 0}, "bits": []}
        stream = tapes() if innovation is None else innovation
        reads = [C.read(self.bank, address * 3 + bit, stream.read()) for bit in range(L.BITS)]
        decoded = [r.decision for r in reads]
        value = None if None in decoded else sum(int(x) << bit for bit, x in enumerate(decoded))
        return value, {"bits": [{"decision": r.decision, "positives": r.positives, "samples": r.samples} for r in reads],
            "tapes": stream.audit(), "cost": {"metadata_scans": scans, "endpoint_samples": sum(r.samples for r in reads)}}


def make(arm, domain, lineage):
    if arm not in ARMS:
        raise ValueError("arm")
    return L.Memory(arm, domain, lineage) if arm in L.MODES else Control(arm, domain, lineage)


def restore(raw):
    if type(raw) is not bytes or len(raw) > L.BYTE_LIMIT:
        raise ValueError("checkpoint bytes")
    data = json.loads(raw, object_pairs_hook=L.unique)
    if type(data) is not dict:
        raise ValueError("checkpoint object")
    if data.get("version") == "RR03-B13-linear-v1":
        return L.Memory.restore(raw)
    return Control.restore(raw)


def read_batch(raw, requests, nonce):
    """Only a checkpoint and read inputs enter the fresh-process boundary."""
    if type(nonce) is not bytes or len(nonce) != 32:
        raise ValueError("read-only restore nonce")
    memory = restore(raw)
    if type(requests) is not list or len(requests) > 12:
        raise ValueError("restore query bound")
    stream = tapes(nonce) if isinstance(memory, Control) and memory.arm == "sh06" else None
    answers, details = [], []
    for request in requests:
        if type(request) is not list or len(request) != 2:
            raise ValueError("restore query")
        result = memory.read(*request, innovation=stream) if stream is not None else memory.read(*request)
        if "tapes" in result[1]:
            result[1]["tape_prefix_audit"] = result[1].pop("tapes")
        answers.append(result[0]); details.append(result[1])
    result = {"checkpoint_hex": memory.checkpoint().hex(), "answers": answers, "details": details}
    if stream is not None:
        result["tapes"] = stream.audit()
    return result


def main():
    import sys
    raw = sys.stdin.buffer.read(131073)
    if len(raw) > 131072:
        raise ValueError("restore input ceiling")
    request = json.loads(raw, object_pairs_hook=L.unique)
    if type(request) is not dict or set(request) != {"checkpoint_hex", "requests", "nonce"}:
        raise ValueError("restore request schema")
    result = read_batch(bytes.fromhex(request["checkpoint_hex"]), request["requests"], bytes.fromhex(request["nonce"]))
    sys.stdout.buffer.write(L.canonical(result) + b"\n")


if __name__ == "__main__":
    main()
