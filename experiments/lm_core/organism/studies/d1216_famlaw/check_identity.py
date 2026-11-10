"""The birth trace's identity check: its presentation rows (trial, position, cue, winner) must equal the original
run's (its trace's "pres" rows) on every presentation the replay made. usage: check_identity.py BIRTH.npz RUN.json"""
import sys

import numpy as np

b = np.load(sys.argv[1])["pres"]
o = np.load(sys.argv[2] + ".trace.npz")["pres"][:, :4]
n = len(b)
same = n <= len(o) and np.array_equal(b, o[:n])
print(f"{n} presentations: {'IDENTICAL' if same else 'DIFFER'} to the original run's first {n}")
if not same:
    bad = np.flatnonzero((b != o[:n]).any(axis=1))
    print("first difference at row", bad[0], "replay", b[bad[0]].tolist(), "original", o[bad[0]].tolist())
sys.exit(0 if same else 1)
