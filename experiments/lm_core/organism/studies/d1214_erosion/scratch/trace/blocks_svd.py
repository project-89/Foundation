"""The answer blocks' shape (post hoc): per slot, the block norm, its top singular value's share, the unit pattern's
spread (|u_k| of the top right singular vector), each unit's column norm, and the top left vector's overlap with each
action code. usage: blocks_svd.py PKL"""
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
mouth = np.asarray(ev._mouth_units)
codes = np.exp(1j * np.asarray(ev.action_codes, float))
codes = codes / np.linalg.norm(codes, axis=1, keepdims=True)
tz = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diag", "L16_106_t0_diag.json.trace.npz"),
             allow_pickle=True)
p = np.asarray(tz["pres"]); dep = int(np.asarray(tz["meta"])[2])
rc = collections.defaultdict(collections.Counter)
for q in range(len(p)):
    rc[int(p[q, 3])][0 if p[q, 1] == 0 else (2 if p[q, 1] == dep else 1)] += 1
role = {h: c.most_common(1)[0][0] for h, c in rc.items()}
print("codes' Gram |c_i^H c_j|:", np.round(np.abs(codes.conj() @ codes.T), 3).tolist())
rows = []
for s in range(body.registers):
    A = C[np.ix_(mouth, body.register_units(s))]
    nrm = float(np.linalg.norm(A))
    if nrm < 0.5:
        continue
    U, sv, Vh = np.linalg.svd(A, full_matrices=False)
    cols = np.linalg.norm(A, axis=0)
    ov = np.abs(codes.conj() @ U[:, 0])
    rows.append((role.get(s, -1), s, nrm, sv[0] / nrm, np.abs(Vh[0]).round(3).tolist(), cols.round(2).tolist(),
                 int(ov.argmax()), float(ov.max())))
for r in sorted(rows, key=lambda x: (x[0], -x[2])):
    print(f"role {('context', 'filler', 'target')[r[0]] if r[0] >= 0 else '?':8s} slot {r[1]:3d}: norm {r[2]:6.2f}, "
          f"top share {r[3]:.3f}, |u| {r[4]}, columns {r[5]}, action {r[6]} (overlap {r[7]:.3f})")
