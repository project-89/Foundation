"""Each slot's key current at the target cues (post hoc, no line): |sum_j K[k, j] e^{i theta_j}| on each of the slot's
units, K = C[slot units, sensory], theta the clean cue code (sensory units at unit amplitude), for the two targets; with
the slot's role and answer norm. usage: key_currents.py PKL"""
import collections
import os
import pickle
import sys

import numpy as np

SNAP = "/Users/parzival/workspace/foundation-runs/run-5b55b83a2/experiments/lm_core/organism/studies"
sys.path = [os.path.join(SNAP, "d1213_law")] + sys.path[1:]
import run_probe as rp  # noqa: E402,F401

ev = pickle.load(open(sys.argv[1], "rb"))
body, C = ev.body, ev.body.C
W = body.width
mouth = np.asarray(ev._mouth_units)
codes = np.asarray(ev.world.cue_codes) if hasattr(ev, "world") else None
world, _ = rp.hw.make_history_world(106, 8, 16, 2, width=64)
tz = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diag", "L16_106_t0_diag.json.trace.npz"),
             allow_pickle=True)
p = np.asarray(tz["pres"]); dep = int(np.asarray(tz["meta"])[2])
rc = collections.defaultdict(collections.Counter)
for q in range(len(p)):
    rc[int(p[q, 3])][0 if p[q, 1] == 0 else (2 if p[q, 1] == dep else 1)] += 1
role = {h: c.most_common(1)[0][0] for h, c in rc.items()}
names = ("context", "filler", "target")
out = collections.defaultdict(list)
for t in (8, 9):
    cue = np.exp(1j * np.asarray(world.cue_codes[t], float))
    for s in range(body.registers):
        u = body.register_units(s)
        K = C[np.ix_(u, np.arange(W))]
        cur = np.abs(K @ cue)
        A = C[np.ix_(mouth, u)]
        out[role.get(s, -1)].append((t, s, float(cur.max()), float(np.linalg.norm(A))))
for r_, v in sorted(out.items()):
    cur = np.array([x[2] for x in v])
    print(f"{names[r_] if r_ >= 0 else 'unused'} slots ({len(v) // 2}): key current at the targets, median {np.median(cur):.2f}, "
          f"max {cur.max():.2f}; the largest: {sorted(v, key=lambda x: -x[2])[:4]}")
