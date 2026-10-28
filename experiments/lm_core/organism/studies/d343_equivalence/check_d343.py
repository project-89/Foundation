"""d343's preregistered rule (DESIGN 11.116). For each workload (the K-context world at K = 8 and stage 2's own world,
seeds 109-112): d_sr = the mean over seeds of |FGsr - FG| (targets), d_x1 = the mean over seeds of |FGx1 - FG| (the same
organism on another noise stream: how far exact runs differ from each other). The active-set simulation is ADOPTED for
development runs if d_sr <= d_x1 + 0.02 on both workloads (the Gate already held under it in d340). Not for claims.
usage: python3 check_d343.py RESULTS_DIR"""
import json
import os
import sys

import numpy as np

d = sys.argv[1]
S = [109, 110, 111, 112]
ok = True
for name, sub, fmt in (("K = 8", "kworld", "{}_K8_{}.json"), ("stage 2's world", "world", "{}_{}.json")):
    t = {a: np.array([json.load(open(os.path.join(d, sub, fmt.format(a, s))))["eval"]["target"] for s in S])
         for a in ("FG", "FGx1", "FGsr")}
    secs = {a: np.mean([json.load(open(os.path.join(d, sub, fmt.format(a, s))))["seconds"] for s in S]) for a in t}
    d_sr, d_x1 = float(np.mean(np.abs(t["FGsr"] - t["FG"]))), float(np.mean(np.abs(t["FGx1"] - t["FG"])))
    good = d_sr <= d_x1 + 0.02
    ok &= good
    print(f"{name}: " + "; ".join(f"{a} " + " ".join(f"{x:.3f}" for x in v) + f" (mean {v.mean():.3f}, {secs[a]:.0f} s)"
                                  for a, v in t.items()))
    print(f"  d_sr {d_sr:.3f}, d_x1 {d_x1:.3f}: {'yes' if good else 'NO'}")
print("ACTIVE-SET SIMULATION " + ("ADOPTED for development runs" if ok else "NOT adopted"))
