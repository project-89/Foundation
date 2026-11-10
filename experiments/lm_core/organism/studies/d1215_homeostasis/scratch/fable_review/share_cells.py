"""The reading share and the copies beyond the world's own homes, by depth and checkpoint, with the spread over runs
(from the judge's link rows). Development, no line. usage: python3 share_cells.py LINK_ROWS_JSON"""
import json
import math
import sys

import numpy as np

PS = (24, 48, 96, 160, 256)
DS = (16, 24, 32)


def main(argv):
    rows = json.load(open(argv[0]))
    def v(D, P, k):
        return np.array([r[k] for r in rows if r["D"] == D and r["P"] == P], float)
    print("1. READING SHARE s2: mean (sd over the 6 runs)")
    for P in PS:
        m = [v(D, P, "s2") for D in DS]
        flat = np.mean([m[1].mean(), m[2].mean()])
        trend = m[2].mean() * 2 ** (-math.log2(m[0].mean() / m[2].mean()))
        print(f"  P{P}: " + ", ".join(f"D{D} {x.mean():.4f} ({x.std(ddof=1):.4f})" for D, x in zip(DS, m))
              + f"; at 64 back: {flat:.4f} if flat past 24 back, {trend:.4f} if the 16-to-32 fall continues")
    print("2. THE SHARE BY SEED AT P96 AND P256")
    for P in (96, 256):
        print(f"  P{P}: " + "; ".join(
            f"D{D} " + " / ".join(f"{np.mean([r['s2'] for r in rows if r['D'] == D and r['P'] == P and r['s'] == s]):.4f}"
                                  for s in (105, 106)) for D in DS))
    print("3. SLOTS BEYOND THE WORLD'S 26 HOMES: mean, and the exponent from 16 to 32 back")
    for P in PS:
        c = [v(D, P, "in_use").mean() - 26 for D in DS]
        print(f"  P{P}: {c[0]:.1f}, {c[1]:.1f}, {c[2]:.1f}; exponent {math.log2(c[2] / c[0]):+.2f} "
              f"(16 to 24: {math.log2(c[1] / c[0]) / math.log2(1.5):+.2f}; 24 to 32: {math.log2(c[2] / c[1]) / math.log2(4 / 3):+.2f})")
    print("4. WRONG-CLASS HOMES IN THE RACE n_W, AND THE RIGHT HOME'S GAIN u* (designated right home)")
    for k in ("n_W", "u_star"):
        print(f"  {k}: " + " | ".join(f"D{D}: " + " ".join(f"{v(D, P, k).mean():.2f}" for P in PS) for D in DS))


if __name__ == "__main__":
    main(sys.argv[1:])
