"""11.310, POST HOC (after both judges were read; no verdict). log Z of the banded lattice minus the whole one against
the band's width, from the stored means: how deep the dip before a band pays, where it starts to pay, where it is best.
usage: posthoc_profile.py OUT"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from edge_lib import box_delta, curve, load, mean_of  # noqa: E402

OUT = sys.argv[1]
for L, seeds, ms in ((24, (1, 2), list(range(0, 13))), (48, (1,), list(range(0, 25))), (96, (1,), [0, 1, 2, 3] + list(range(4, 49, 2)))):
    xa, ya, _ = mean_of([load(OUT, f"W{L}_s{s}") for s in seeds])
    Aw = curve(xa, ya)[1]
    As = {}
    for m in ms:
        xb, yb, _ = mean_of([load(OUT, f"B{L}_R{L - m}_s{s}") for s in seeds])
        As[m] = curve(xb, yb)[1]
    for fr in (0.96, 0.9775, 1.00, 1.0352):
        d = {m: box_delta(Aw, As[m], L, m, fr) for m in ms}
        d = {m: v for m, v in d.items() if v == v}
        best = max(d, key=d.get)
        pay = next((m for m in sorted(d) if d[m] > 0), None)
        print(f"side {L} at {fr}: one row of bonds at zero {d[0]:+.2f}; a band pays from "
              + (f"{2 * pay + 1} rows" if pay is not None else "no width") + f"; best {d[best]:+.2f} at {2 * best + 1} rows")
        if fr in (1.00, 1.0352):
            print("    rows: difference  " + "  ".join(f"{2 * m + 1}: {d[m]:+.1f}" for m in sorted(d)))
