"""POST HOC, after the review of DESIGN 11.313 (nothing here is a registered line). usage: posthoc_stops.py OUT
For every planted band: the learning time from which the width stays within 0.25 row of its end value (the stopped
period), the price 2 lam x 2T averaged over that whole period with a block standard error (blocks of 20 records), the
price over the last 150 learning times of movement, the median coupling inside the band at the end, and
(rows + 3) / (2 x side). For bands still moving the stopped period is empty."""
import glob
import json
import os
import re
import sys

import numpy as np

OUT = sys.argv[1]
print("run: plant; end width; stopped from (learning time); price over the stopped period +- block s.e. (records);")
print("     price over the last 150 learning times of movement; median coupling inside the band; (rows + 3) / (2 x side)")
for f in sorted(glob.glob(os.path.join(OUT, "P_*.json"))):
    j = json.load(open(f))
    name, L, rec = os.path.basename(f)[:-5], j["L"], j["records"]
    z = np.load(f[:-5] + ".npz")
    w = np.array([r["weak_frac"] for r in rec]) * 2 * L
    t = np.array([r["step"] for r in rec]) * j["dt"] * j["eta"]
    pr = np.array([np.nan if r["lam"] is None else r["lam"] * 4 * j["T"] for r in rec])
    end = float(w[-10:].mean())
    far = np.nonzero(np.abs(w - end) > 0.25)[0]
    i0 = 0 if not len(far) else far[-1] + 1
    moving = abs(w[-10:].mean() - w[-110:-100].mean()) > 0.25
    plant = int(re.match(r"P_L\d+_w(\d+)_s", name).group(1))
    if moving or i0 >= len(w) - 20:
        stop = "still moving"
    else:
        p = pr[max(i0, 1):]
        nb = len(p) // 20
        bl = p[len(p) - nb * 20:].reshape(nb, 20).mean(axis=1) if nb >= 2 else np.array([np.nanmean(p)])
        se = float(bl.std(ddof=1) / np.sqrt(nb)) if nb >= 2 else float("nan")
        stop = f"from {t[i0]:5.0f}; {np.nanmean(p):.4f} +- {se:.4f} ({len(p)})"
    mv = pr[max(i0 - 25, 1):max(i0, 2)]
    weak = np.concatenate([z["Kx"].ravel(), z["Ky"].ravel()])
    weak = weak[weak < 0.75]
    print(f"  {name:14s} {plant:2d}; {end:5.2f}; {stop}; {np.nanmean(mv):.4f}; {np.median(weak):.3f}; {(end + 3) / (2 * L):.4f}")
