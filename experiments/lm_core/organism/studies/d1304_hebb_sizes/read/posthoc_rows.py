"""11.306 addendum, POST HOC (after the reviewers' reports; no line). usage: posthoc_rows.py RUNS_11304
For the cooled band parent's runs (side 24): the number of weak bonds (|K| below half the budget's coupling) at the
end, as a multiple of 24 (one row of bonds), separately for the bonds along x and along y, and how many rows of
each kind are weak in full (all 24 bonds), in part, or not at all."""
import glob, os, sys, json
import numpy as np
runs = sys.argv[1]
n_mult = n_all = 0
for arm in ("coolfloor", "cool"):
    for f in ("0.92", "1.00", "1.04", "1.08", "1.20"):
        for p in sorted(glob.glob(os.path.join(runs, f"*{arm}_p32*f{f}_s*.npz")) + glob.glob(os.path.join(runs, f"*{arm}*p32*{f}*.npz"))):
            name = os.path.basename(p)
            if arm == "cool" and "coolfloor" in name:
                continue
            z = np.load(p)
            Kx, Ky = np.abs(z["Kx"]), np.abs(z["Ky"])
            wx, wy = Kx < 0.75, Ky < 0.75
            tot = int(wx.sum() + wy.sum())
            def rows(w):
                best = None
                for ax in (0, 1):
                    c = w.sum(axis=ax)
                    full, part = int((c == w.shape[ax]).sum()), int(((c > 0) & (c < w.shape[ax])).sum())
                    if best is None or full > best[0]:
                        best = (full, part)
                return best
            fx, fy = rows(wx), rows(wy)
            mult = tot % 24 == 0
            n_all += 1; n_mult += mult
            print(f"{name[:44]:44s} weak bonds {tot:4d} = {tot / 24:6.2f} rows  {'whole rows' if mult else '          '}  x-bonds: {fx[0]} full, {fx[1]} part   y-bonds: {fy[0]} full, {fy[1]} part")
print(f"{n_mult} of {n_all} band runs end with a whole number of rows of weak bonds")
