"""slot_actions.py STUDIES RUN.final.pkl OUT.json: each slot's answer, read from its couplings to the mouth (no replay).
Per register s: its answer block A_s = C[mouth, s's units]; per action b, the block's overlap with b's unit code,
||c_b^H A_s|| (c_b normalized); the dominant action, its share of the summed squared overlaps, and the block's norm.
Used with analyze.py to ask whether a second slot lit in a recall answers like the winner (a duplicate home of the same
answer, one of the family) or not (a competitor). Post hoc, development, no line."""
import json
import os
import pickle
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
STUDIES, PKL, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path = [os.path.join(STUDIES, "d1213_law")] + [p for p in sys.path[1:] if os.path.abspath(p or ".") != HERE]
import run_probe as rp  # noqa: E402,F401  (installs the snapshot's modules for the pickle)

ev = pickle.load(open(PKL, "rb"))
body = ev.body
first, R = body.first_hidden, body.registers
mouth = np.asarray(ev._mouth_units)
codes = np.exp(1j * np.asarray(ev.action_codes, float))
codes = codes / np.linalg.norm(codes, axis=1, keepdims=True)
out = {}
for s in range(R):
    A = body.C[np.ix_(mouth, body.register_units(s))]
    ov = np.linalg.norm(codes.conj() @ A, axis=1)
    sq = ov ** 2
    b = int(np.argmax(ov))
    out[s] = {"action": b, "share": float(sq[b] / sq.sum()) if sq.sum() > 0 else 0.0,
              "overlap": [float(v) for v in ov], "norm": float(np.linalg.norm(A))}
json.dump({"pkl": os.path.basename(PKL), "n_actions": int(codes.shape[0]), "slots": out}, open(OUT, "w"), indent=1)
print(os.path.basename(PKL), "slots", R, "actions", codes.shape[0])
