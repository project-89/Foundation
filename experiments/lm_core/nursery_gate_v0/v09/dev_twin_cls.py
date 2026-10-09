#!/usr/bin/env python3
"""Dev check of the registration comparator TwinConsistency (baselines_v091) through the REAL W1/2s harness (train,
evaluate, suites), memory on/off, G2 G1 bandit ladder, dev seeds 101-104."""
import json
import numpy as np
import gate_v09 as GV
import baselines_v091 as BL
G = GV.G
res = {}
for mem in (True, False):
    G.build = lambda arm, role, s, tag, mem=mem: (None, BL.TwinConsistency(memory=mem, seed=s * 100 + tag))
    for seed in (101, 102, 103, 104):
        r = {}
        for suite in ("G2", "G1"):
            o = G.suite_factor("kv-equal-bytes", "native", seed, G.CFG["per_cue"], suite); r[suite] = (o["test_after"], o["train_after"])
        o = G.suite_bandit("kv-equal-bytes", "native", seed, G.CFG["per_cue"]); r["bandit"] = (o["A_after_A"], o["B_after_B"], o["A_after_B"])
        o = G.suite_ladder("kv-equal-bytes", "native", seed, G.CFG["per_cue"]); r["ladder"] = (o["A12"]["after"], o["A24"]["after"])
        res[(mem, seed)] = r
        print("memory" if mem else "organ-only", seed, json.dumps({k: [round(x, 3) for x in v] for k, v in r.items()}), flush=True)
for mem in (True, False):
    rows = [res[(mem, s)] for s in (101, 102, 103, 104)]
    print(("TWIN+memory" if mem else "TWIN organ-only"), "means:",
          {k: np.round(np.mean([r[k] for r in rows], axis=0), 3).tolist() for k in rows[0]})
