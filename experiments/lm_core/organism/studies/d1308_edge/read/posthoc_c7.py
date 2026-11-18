"""11.310, POST HOC (written after both judges were read; it changes no verdict). What E-C7's failure amounts to.
usage: posthoc_c7.py OUT
1. z of every point of the five long-settled curves against the standard ones.
2. The box differences and the bulk numbers with the long-settled points put in place of the standard ones."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from edge_lib import XE, box_delta, bulk, curve, load  # noqa: E402

OUT = sys.argv[1]
pairs = [("U128", "U128_t"), ("W96_s1", "W96_t"), ("B96_R72_s1", "B96_R72_t"), ("W48_s1", "W48_t"), ("B48_R36_s1", "B48_R36_t")]


def sub(a, b, key="S"):
    """the standard curve with the long-settled points in place of its own, and the list of (x, z, shift in se)"""
    y, ia, zs = a[key].copy(), {round(float(x), 6): k for k, x in enumerate(a["x"])}, []
    for k, x in enumerate(b["x"]):
        i = ia.get(round(float(x), 6))
        if i is not None:
            zs.append((float(x), float((b[key][k] - a[key][i]) / np.hypot(b[key + "se"][k], a[key + "se"][i])),
                       float((b[key][k] - a[key][i]) / abs(a[key][i]))))
            y[i] = b[key][k]
    return y, zs


J = {n: load(OUT, n) for p in pairs for n in p}
print("1. z of each long-settled point against the standard one (long minus standard), with the relative difference")
for a, b in pairs:
    _, zs = sub(J[a], J[b])
    print(f"  {b}: " + "; ".join(f"{x:.2f}: {z:+.2f}" for x, z, _ in zs))
    big = max(zs, key=lambda t: abs(t[1]))
    print(f"     largest at K/T {big[0]:.2f}: z {big[1]:+.2f}, relative difference {big[2]:+.2e}; mean relative difference {np.mean([r for _, _, r in zs]):+.2e}")
print("\n2. the same quantities with the long-settled points in place of the standard ones")
for L, m in ((96, 24), (48, 12)):
    w, s = J[f"W{L}_s1"], J[f"B{L}_R{L - m}_s1"]
    yw, _ = sub(w, J[f"W{L}_t"])
    ys, _ = sub(s, J[f"B{L}_R{L - m}_t"])
    for fr in (0.9775, 1.00, 1.04):
        d0 = box_delta(curve(w["x"], w["S"])[1], curve(s["x"], s["S"])[1], L, m, fr)
        d1 = box_delta(curve(w["x"], yw)[1], curve(s["x"], ys)[1], L, m, fr)
        print(f"  side {L}, band of {2 * m + 1} rows, at {fr}: log Z difference {d0:+.3f} standard, {d1:+.3f} long-settled, shift {d1 - d0:+.3f}")
u = J["U128"]
yu, _ = sub(u, J["U128_t"], "C")
for tag, y in (("standard", u["C"]), ("long-settled", yu)):
    sp, A = curve(u["x"], y / 32768.0)
    xs, xp, gain = bulk(sp, A)
    print(f"  bulk, side 128, {tag}: gathered higher above {XE / xs:.5f} of the edge; whole lattice's own onset {XE / xp:.4f}; gain at the edge {100 * gain:.3f}%")
