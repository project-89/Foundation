"""ORACLE write gate (development probe; no claim): d369's history world, run exactly as history_world.main, except that
while a FILLER (the shared, fully predictable middle of every trial) is presented, every slot's channel into the bank
conducts eps x g instead of g (substrate.bank_resource, the strike-depression hook, with no use and no recovery). The
oracle knows which cues are fillers (nearest clean code to the presented phases). Question: if the predictable middle
does not write, does DEPTH 8 learn like DEPTH 1-2? If not even the oracle helps, a learned surprise gate is moot.
usage (from the snapshot's studies/d369_history): python3 probe_oracle.py SEED DEPTH OUT PER_COMBO EPS EXTRA_JSON"""
import json
import sys

import numpy as np

sys.path[:0] = ["."]
import history_world as hw  # noqa: E402
from lm_core.organism import gate  # noqa: E402

seed, depth, out, per_combo, eps = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), float(sys.argv[5])
extra = json.loads(sys.argv[6])
_make = gate.make_organism
counts = {"filler": 0, "other": 0}


def make(config, world, s, tag):
    org = _make(config, world, s, tag)
    codes = np.asarray(world.cue_codes)
    fillers = set(int(f) for f in world.sets.get("filler", []))
    low = np.full(org.body.registers, eps)
    _respond = org.respond

    def respond(cue, mask, *a, **kw):
        c, m = np.ravel(cue), np.ravel(mask).astype(bool)
        q = int(np.argmax(np.abs((np.exp(1j * (c[None, :] - codes)) * m[None, :]).sum(1))))
        if q in fillers:
            org.substrate.bank_resource = low.copy()
            counts["filler"] += 1
        else:
            org.substrate.bank_resource = None
            counts["other"] += 1
        return _respond(cue, mask, *a, **kw)

    org.respond = respond
    return org


gate.make_organism = make
hw.main(seed, 8, depth, out, per_combo, extra)
r = json.load(open(out))
r["oracle"] = {"eps": eps, "presentations": counts}
json.dump(r, open(out, "w"))
print("oracle presentations", counts)
