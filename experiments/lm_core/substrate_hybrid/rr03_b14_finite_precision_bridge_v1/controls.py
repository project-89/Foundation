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


def restore(raw, with_cost=False):
    if type(raw) is not bytes or len(raw) > L.BYTE_LIMIT:
        raise ValueError("checkpoint bytes")
    data = json.loads(raw, object_pairs_hook=L.unique)
    if type(data) is not dict:
        raise ValueError("checkpoint object")
    version = data.get("version")
    if version == "RR03-B14-fixed-v1":
        meter = L.Meter()
        memory = L.Memory.restore(raw, meter)
    elif version == "RR03-B13-linear-v1":
        meter = R.Meter()
        memory = R.Memory.restore(raw, meter)
    elif version == "RR03-B13-control-v1" and data.get("arm") == "kv":
        meter = {"codec_bytes": 0, "checkpoint_decodings": 0, "checkpoint_serializations": 0,
                 "checkpoint_serialization_refusals": 0}
        memory = B.Control.restore(raw, meter)
    else:
        raise ValueError("not an allowed B14 checkpoint")
    return (memory, meter) if with_cost else memory


def read_batch(raw, requests):
    if type(requests) is not list or len(requests) > 12:
        raise ValueError("restore query bound")
    memory, meter = restore(raw, with_cost=True)
    answers, details = [], []
    for request in requests:
        if type(request) is not list or len(request) != 2:
            raise ValueError("restore query")
        value, detail = memory.read(*request)
        answers.append(value); details.append(detail)
    checkpoint = memory.checkpoint(meter)
    if checkpoint != raw:
        raise RuntimeError("read mutation")
    cost = dict(meter) if type(meter) is dict else meter.audit()
    cost.update(dispatch_decode_bytes=len(raw), dispatch_decodings=1)
    return {"checkpoint_hex": checkpoint.hex(), "answers": answers, "details": details,
            "restore_codec_cost": cost}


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
