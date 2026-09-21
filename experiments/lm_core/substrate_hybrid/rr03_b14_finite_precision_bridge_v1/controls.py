"""B14 deterministic controls; exact and KV implementations remain unchanged."""
import json
from . import learner as L
from ..rr03_b13_projected_learner_v1 import learner as R, controls as B

ARMS = ("exact",) + L.MODES + ("kv",)
Control = B.Control


def make(arm, domain, lineage):
    if arm == "exact": return R.Memory("projected", domain, lineage)
    if arm == "kv": return B.Control("kv", domain, lineage)
    if arm in L.MODES: return L.Memory(arm, domain, lineage)
    raise ValueError("arm")


def restore(raw):
    if type(raw) is not bytes or len(raw) > L.BYTE_LIMIT:
        raise ValueError("checkpoint bytes")
    data = json.loads(raw, object_pairs_hook=L.unique)
    if type(data) is not dict:
        raise ValueError("checkpoint object")
    version = data.get("version")
    if version == "RR03-B14-fixed-v1": return L.Memory.restore(raw)
    if version == "RR03-B13-linear-v1": return R.Memory.restore(raw)
    if version == "RR03-B13-control-v1" and data.get("arm") == "kv": return B.Control.restore(raw)
    raise ValueError("not an allowed B14 checkpoint")


def read_batch(raw, requests):
    if type(requests) is not list or len(requests) > 12:
        raise ValueError("restore query bound")
    memory = restore(raw)
    answers, details = [], []
    for request in requests:
        if type(request) is not list or len(request) != 2:
            raise ValueError("restore query")
        value, detail = memory.read(*request)
        answers.append(value); details.append(detail)
    checkpoint = memory.checkpoint()
    if checkpoint != raw:
        raise RuntimeError("read mutation")
    return {"checkpoint_hex": checkpoint.hex(), "answers": answers, "details": details}


def main():
    import sys
    raw = sys.stdin.buffer.read(131073)
    if len(raw) > 131072:
        raise ValueError("restore input ceiling")
    request = json.loads(raw, object_pairs_hook=L.unique)
    if type(request) is not dict or set(request) != {"checkpoint_hex", "requests"}:
        raise ValueError("restore request schema")
    encoded = request["checkpoint_hex"]
    if type(encoded) is not str or len(encoded) > 2*L.BYTE_LIMIT:
        raise ValueError("checkpoint hex ceiling")
    result = read_batch(bytes.fromhex(encoded), request["requests"])
    sys.stdout.buffer.write(L.canonical(result) + b"\n")


if __name__ == "__main__":
    main()
