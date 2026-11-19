"""POST HOC, after the review of DESIGN 11.313 (nothing here is a registered line). usage: posthoc_body.py OUT
For every planted band at the end: the median coupling k_b of the body's bonds six rows or more from the band, the
body point k_b / T, the budget share 1 - (K0 / k_b)^2, and that share in rows beside the count of weak rows."""
import glob
import json
import os
import sys

import numpy as np

OUT, K0 = sys.argv[1], 1.5
print("run: weak rows at the end; median coupling of the body's bonds 6 rows or more from the band; body point k_b / T;")
print("     budget share 1 - (K0 / k_b)^2; that share in rows, and its excess over the weak rows")
for f in sorted(glob.glob(os.path.join(OUT, "P_*.json"))):
    j, z = json.load(open(f)), np.load(f[:-5] + ".npz")
    L, n = j["L"], os.path.basename(f)[:-5]
    w = np.array([r["weak_frac"] for r in j["records"]])[-10:].mean() * 2 * L
    kx, ky = z["Kx"], z["Ky"]
    wk = (kx.mean(axis=1) < 0.75) | (ky.mean(axis=1) < 0.75)
    near = wk.copy()
    for d in range(1, 7):
        near |= np.roll(wk, d) | np.roll(wk, -d)
    far = ~near
    kb = float(np.median(np.concatenate([kx[far].ravel(), ky[far].ravel()])))
    sh = 1 - (K0 / kb) ** 2
    print(f"  {n:14s} {w:5.2f}; {kb:.4f}; {kb / j['T']:.4f}; {sh:.4f}; {sh * 2 * L:5.2f} ({sh * 2 * L - w:+.2f})")
