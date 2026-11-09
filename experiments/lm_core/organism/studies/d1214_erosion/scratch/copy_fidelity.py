"""Copy fidelity of the depth law's probe (DESIGN 11.214's checkpoints). The twin (twin_1213.sh) showed that a
checkpoint does not disturb the trained organism. This checks the other half: that the checkpoint's deep copy scores
exactly what the original organism would score at that point. One probe run (snapshot run-5b55b83a2, the twin's
setting: FCXP0K R128, D4, K8, seed 105, tag 0, PER_COMBO 16, checkpoint 12). At the checkpoint, the copy is evaluated
(as the probe does), then the original itself (hooks off, as main's own evaluation does). Then the run stops.
PASS: normal, shuffled, frozen, registers and the traced onsets are identical."""
import json
import os
import sys

import numpy as np

SNAP = "/Users/parzival/workspace/foundation-runs/run-5b55b83a2/experiments/lm_core/organism/studies"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "copy_fidelity")
sys.path.insert(0, os.path.join(SNAP, "d1213_law"))
import run_probe as rp  # noqa: E402

real_copy, real_eval = rp.fresh_copy, rp.evaluate_copy
held = {}


def copy_and_hold(org):
    held["org"] = org
    return real_copy(org)


def same(a, b):
    if isinstance(a, dict):
        return isinstance(b, dict) and set(a) == set(b) and all(same(a[k], b[k]) for k in a)
    if isinstance(a, (list, tuple)):
        return isinstance(b, (list, tuple)) and len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    if isinstance(a, np.ndarray):
        return isinstance(b, np.ndarray) and a.shape == b.shape and np.array_equal(a, b)
    return a == b


def both(ev, world, fillers, seed, combos, contexts, targets, codes, trace):
    a = real_eval(ev, world, fillers, seed, combos, contexts, targets, codes, trace)
    org = held["org"]
    for k in rp.HOOKS:
        org.__dict__.pop(k, None)
    tb = {"match": [], "reading": [], "rows": []}
    b = real_eval(org, world, fillers, seed, combos, contexts, targets, codes, tb)
    names = ("normal", "shuffled", "frozen", "registers")
    rep = {n: same(x, y) for n, x, y in zip(names, a, b)}
    rep.update({f"trace_{k}": same(trace[k], tb[k]) for k in ("match", "reading", "rows")})
    rep["copy"] = {n: (x["target"] if n != "registers" else None) for n, x in zip(names, a) if n != "registers"}
    rep["original"] = {n: x["target"] for n, x in zip(names[:3], b[:3])}
    ok = all(v for k, v in rep.items() if k not in ("copy", "original"))
    rep["verdict"] = "COPY FIDELITY PASSED" if ok else "COPY FIDELITY FAILED"
    json.dump(rep, open(OUT + ".json", "w"), indent=1)
    print(json.dumps(rep, indent=1), flush=True)
    os._exit(0 if ok else 3)


rp.fresh_copy, rp.evaluate_copy = copy_and_hold, both
X = open("/Users/parzival/workspace/foundation-runs/d1213/fcxp0k_r128.json").read()
sys.argv = ["run_probe.py", "105", "8", "4", OUT + "_run.json", "16", X, "12"]
rp.main()
print("the checkpoint never ran", flush=True)
sys.exit(4)
