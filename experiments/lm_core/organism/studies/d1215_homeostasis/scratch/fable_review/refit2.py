"""Second part of the independent re-read (development, no line). Reads only the ladder's saved .law.json files and
the judge's link rows; single thread.

F. what each form of the depth shift predicts for the 64-back runs' three checkpoints (written before any exists);
G. the horizon pair's first three checkpoints (a fourth noise path at 32 back) against the ladder's fit;
H. slots in use against accuracy inside a cell (same depth, same checkpoint);
I. the local exponents of the reading share, the slots and the accuracy shift.
usage: python3 refit2.py RUNS_DIR LINK_ROWS_JSON"""
import json
import math
import sys
from collections import defaultdict

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import refit as R


def main(argv):
    rows = R.load(argv[0])
    link = json.load(open(argv[1]))
    cells = R.cells_of(rows)
    fits = {form: R.fit(cells, form)[0] for form in ("power", "log", "linear")}
    print("F. THE 64-BACK RUNS (C64d: seeds 105-106, tags 0-2; 120 per combination, checkpoints at 48 and 96)")
    for form, p in fits.items():
        c64 = float(R.shift(form, np.array(64.0), p[2:4]))
        c32 = float(R.shift(form, np.array(32.0), p[2:4]))
        c128 = float(R.shift(form, np.array(128.0), p[2:4]))
        print(f"  {form:6s}: half-way training P50(64) {2 ** c64:.1f} (log2 {c64:.3f}); local exponent 32 to 64 "
              f"{c64 - c32:.3f}, 64 to 128 {c128 - c64:.3f}; mean accuracy at P48 / P96 / P120: "
              + " / ".join(f"{float(R.model(form, p, 64.0, float(P))):.3f}" for P in (48, 96, 120)))
    for s in (105, 106):
        cs = R.cells_of(rows, lambda r, s=s: r["s"] == s)
        out = []
        for form in ("power", "log", "linear"):
            ps = R.fit(cs, form)[0]
            out.append(f"{form} " + "/".join(f"{float(R.model(form, ps, 64.0, float(P))):.3f}" for P in (48, 96, 120)))
        print(f"  seed {s} alone, at P48/P96/P120: " + "; ".join(out))
    # how well one cell mean pins the shift: slope of the curve in log2 P at 64 back (power form)
    p = fits["power"]
    for P in (48, 96, 120):
        f = (float(R.model("power", p, 64.0, float(P))) - 0.25) / (p[0] - 0.25)
        print(f"  slope of accuracy per log2 unit of shift at (64, {P}): {0.75 * p[1] * math.log(2) * f * (1 - f):.3f}")

    print("G. THE HORIZON PAIR'S FIRST CHECKPOINTS (32 back, tag 3: a fourth noise path; read from their logs)")
    hz = {105: (0.3125, 0.5755, 0.9010), 106: (0.2630, 0.3359, 0.7682)}
    for i, P in enumerate((24, 48, 96)):
        obs = np.mean([hz[s][i] for s in hz])
        print(f"  P{P}: pair mean {obs:.3f} (105 {hz[105][i]:.3f}, 106 {hz[106][i]:.3f}); the fit {float(R.model('power', p, 32.0, float(P))):.3f}; "
              f"the ladder's cell mean {np.mean(cells[(32, P)]):.3f}")

    print("H. SLOTS IN USE AGAINST ACCURACY INSIDE A CELL")
    for Ps, name in (((48, 96), "P48 and P96"), ((160, 256), "P160 and P256")):
        da, du = [], []
        for D in (16, 24, 32):
            for P in Ps:
                v = [r for r in rows if r["D"] == D and r["P"] == P]
                ma, mu = np.mean([r["acc"] for r in v]), np.mean([r["in_use"] for r in v])
                da += [r["acc"] - ma for r in v]
                du += [r["in_use"] - mu for r in v]
        c = np.corrcoef(du, da)[0, 1]
        slope = np.polyfit(du, da, 1)[0]
        print(f"  {name}: correlation of (slots - cell mean) with (accuracy - cell mean) over {len(da)} run-checkpoints "
              f"{c:+.2f}; slope {slope:+.4f} per slot")
    # the same with the seed's mean removed (inside a seed and cell)
    da, du = [], []
    for D in (16, 24, 32):
        for P in (48, 96):
            for s in (105, 106):
                v = [r for r in rows if r["D"] == D and r["P"] == P and r["s"] == s]
                ma, mu = np.mean([r["acc"] for r in v]), np.mean([r["in_use"] for r in v])
                da += [r["acc"] - ma for r in v]
                du += [r["in_use"] - mu for r in v]
    print(f"  P48 and P96, inside a seed as well: correlation {np.corrcoef(du, da)[0, 1]:+.2f} over {len(da)}")
    for s in (105, 106):
        print(f"  seed {s}, slots at P96 / P256: " + "; ".join(
            f"D{D} {np.mean([r['in_use'] for r in rows if r['D'] == D and r['P'] == 96 and r['s'] == s]):.1f} / "
            f"{np.mean([r['in_use'] for r in rows if r['D'] == D and r['P'] == 256 and r['s'] == s]):.1f}"
            for D in (16, 24, 32)))

    print("I. LOCAL EXPONENTS PER DOUBLING OF DEPTH (16 to 24, 24 to 32, 16 to 32)")
    def ex(a, b, c):
        return (f"{math.log2(a / b) / math.log2(24 / 16):+.2f}, {math.log2(b / c) / math.log2(32 / 24):+.2f}, "
                f"{math.log2(a / c):+.2f}")
    for P in (24, 48, 96, 160, 256):
        s2 = [np.mean([r["s2"] for r in link if r["D"] == D and r["P"] == P]) for D in (16, 24, 32)]
        xr = [np.mean([r["x_read"] for r in link if r["D"] == D and r["P"] == P]) for D in (16, 24, 32)]
        iu = [np.mean([r["in_use"] for r in rows if r["D"] == D and r["P"] == P]) for D in (16, 24, 32)]
        print(f"  P{P}: reading share falls {ex(*s2)}; per-write rate falls {ex(*xr)}; slots rise "
              f"{ex(1 / iu[0], 1 / iu[1], 1 / iu[2])}")
    from scipy.optimize import least_squares             # one free shift per depth (shared A and k), as the judge's
    keys = sorted(k for k, v in cells.items() if len(v) >= 2)
    y = np.array([np.mean(cells[k]) for k in keys])
    w = np.array([len(cells[k]) / max(np.var(cells[k], ddof=1), 0.03 ** 2) for k in keys])
    Ds = np.array([k[0] for k in keys]); Ps_ = np.array([k[1] for k in keys], float)
    def mdl(q):
        cD = np.array([q[2 + (16, 24, 32).index(int(d))] for d in Ds])
        return 0.25 + (q[0] - 0.25) / (1.0 + 2.0 ** (-q[1] * (np.log2(Ps_) - cD)))
    res = least_squares(lambda q: np.sqrt(w) * (mdl(q) - y), [0.9, 2.0, 6.0, 6.0, 6.0],
                        bounds=([0.3, 0.2, 2, 2, 2], [1.0, 20.0, 12, 12, 12]))
    Jm = res.jac
    cov = np.linalg.inv(Jm.T @ Jm)
    c16, c24, c32 = res.x[2:5]
    e1 = math.sqrt(cov[2, 2] + cov[3, 3] - 2 * cov[2, 3]) / math.log2(24 / 16)
    e2 = math.sqrt(cov[3, 3] + cov[4, 4] - 2 * cov[3, 4]) / math.log2(32 / 24)
    print(f"  the accuracy's shift rises {(c24 - c16) / math.log2(24 / 16):+.2f} (se {e1:.2f}), "
          f"{(c32 - c24) / math.log2(32 / 24):+.2f} (se {e2:.2f}), {c32 - c16:+.2f} "
          f"(se {math.sqrt(cov[2, 2] + cov[4, 4] - 2 * cov[2, 4]):.2f}); the standard errors are from the cell "
          "weights (they treat the 6 runs of a cell as independent)")

    print("J. 64 AND 128 BACK AS A FUNCTION OF THE LOCAL EXPONENT (the free-shift fit's A, k and 32-back shift; "
          "the shift at 64 back = the 32-back shift + e, at 128 back + 2e)")
    A_, k_ = res.x[0], res.x[1]
    def acc(c, P):
        return 0.25 + (A_ - 0.25) / (1.0 + 2.0 ** (-k_ * (math.log2(P) - c)))
    print(f"  A {A_:.3f}, k {k_:.2f}, shifts {c16:.3f}, {c24:.3f}, {c32:.3f} (se of the 32-back shift "
          f"{math.sqrt(cov[4, 4]):.3f})")
    for e in (0.00, 0.20, 0.25, 0.30, 0.335, 0.44, 0.61):
        print(f"  e {e:.3f}: 64 back at P48 / P96 / P120: "
              + " / ".join(f"{acc(c32 + e, P):.3f}" for P in (48, 96, 120))
              + "; 128 back at P120 / P160 / P192: "
              + " / ".join(f"{acc(c32 + 2 * e, P):.3f}" for P in (120, 160, 192)))
    # how well six 64-back runs pin e: one checkpoint's cell mean, the path sd inside a seed, the curve's slope
    sd_path = 0.067
    for P, e0 in ((96, 0.44), (120, 0.44)):
        f = (acc(c32 + e0, P) - 0.25) / (A_ - 0.25)
        slope = (A_ - 0.25) * k_ * math.log(2) * f * (1 - f)
        se_shift = sd_path / math.sqrt(6) / slope
        print(f"  six runs at P{P}: slope {slope:.3f} per unit of shift; the 64-back shift to about +-{se_shift:.3f}, "
              f"e to about +-{math.sqrt(se_shift ** 2 + cov[4, 4]):.3f} (path sd {sd_path} inside a seed; the two "
              "seeds are the ladder's own)")


if __name__ == "__main__":
    main(sys.argv[1:])
