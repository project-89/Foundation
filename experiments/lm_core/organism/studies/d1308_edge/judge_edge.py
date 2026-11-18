"""11.308 judge (run once): controls, then the lines of pred_edge.json. usage: judge_edge.py OUT RUNS1304
Everything is log Z differences at T = 1 scale (the stored alignment already carries K / T)."""
import glob
import json
import os
import re
import sys

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import i0, i1

from edge_lib import NB, XE, box_delta, bulk, curve, draws, load, mean_of, model_cross, root, stat

OUT, RUNS = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
PRED = json.load(open(os.path.join(HERE, "pred_edge.json")))
rng = np.random.default_rng(1308)
FRS = [0.84, 0.88, 0.92, 0.96, 0.9775, 1.00, 1.04, 1.08]
verd = {}


def say(line, ok, text):
    verd[line] = bool(ok)
    print(f"{line}: {'HOLDS' if ok else 'FAILS'} ({text})")


def inside(v, rg):
    return v == v and rg[0] <= v <= rg[1]


names = [ln.split()[0] for k in range(1, 9) for ln in open(os.path.join(HERE, f"jobs_{k}.txt")) if ln.strip()]
missing = [n for n in names if not os.path.exists(os.path.join(OUT, n + ".json"))]
say("E-C0", not missing, f"{len(names) - len(missing)} of {len(names)} outputs")
if missing:
    print("missing:", missing[:12])
    sys.exit(1)

# ---- controls of the instrument
U = {L: load(OUT, f"U{L}") for L in (32, 64, 128)}
ub = {L: (U[L]["C"] / (2.0 * L * L), U[L]["Cse"] / (2.0 * L * L)) for L in U}
ok, txt = True, []
for xv in (0.1, 0.2):
    k = int(np.argmin(abs(U[128]["x"] - xv)))
    t = i1(xv) / i0(xv)
    ok &= abs(ub[128][0][k] - (t + 2 * t ** 3)) <= 3 * ub[128][1][k] + 30 * t ** 5
    txt.append(f"x {xv}: {ub[128][0][k]:.5f} against the series {t + 2 * t ** 3:.5f}, error {ub[128][1][k]:.5f}")
say("E-C1", ok, "; ".join(txt))
xm = load(OUT, "X24_metro")
um, sm = xm["C"][0] / 1152.0, xm["Cse"][0] / 1152.0
ul = {dt: load(OUT, f"X24_lang_dt{dt}") for dt in ("0.02", "0.01", "0.005")}
ul = {dt: (j["C"][0] / 1152.0, j["Cse"][0] / 1152.0) for dt, j in ul.items()}
u0, s0 = 2 * ul["0.005"][0] - ul["0.01"][0], np.sqrt(4 * ul["0.005"][1] ** 2 + ul["0.01"][1] ** 2)
say("E-C1b", abs(um - u0) <= 3 * np.sqrt(sm ** 2 + s0 ** 2) + 0.001,
    f"side 24 at the edge: exact sampler {um:.5f} +- {sm:.5f}; time-stepped {ul['0.02'][0]:.5f}, {ul['0.01'][0]:.5f}, "
    f"{ul['0.005'][0]:.5f} at dt 0.02, 0.01, 0.005, to zero step {u0:.5f} +- {s0:.5f}")
ok, txt = True, []
for L, f in ((24, "1.00"), (24, "1.08"), (48, "1.00")):
    mine = [load(OUT, os.path.basename(p)[:-5]) for p in sorted(glob.glob(os.path.join(OUT, f"T{L}_f{f}_s*.json")))]
    a = np.array([j["C"][0] / (2.0 * L * L) for j in mine])
    se_run = max(float(np.mean([j["Cse"][0] / (2.0 * L * L) for j in mine])), float(a.std(ddof=1)))
    st = np.array([json.load(open(p))["half"]["cos"]
                   for p in sorted(glob.glob(os.path.join(RUNS, f"S_L{L}_static_f{f}_s*.json")))])
    tol = 3 * se_run * np.sqrt(1.0 / len(a) + 1.0 / max(len(st), 1)) + 0.0005
    ok &= len(st) > 0 and abs(a.mean() - st.mean()) <= tol
    txt.append(f"L {L} at {f}: {a.mean():.5f} ({len(a)} seeds) against the stored twins {st.mean():.5f} ({len(st)}), allowed {tol:.5f}")
say("E-C2", ok, "; ".join(txt))
ch = load(OUT, "C24_chains")
z = (ch["S"] - 552.0 * i1(ch["x"]) / i0(ch["x"])) / ch["Sse"]
dch = draws(ch["x"], ch["S"], ch["Sse"], rng)
ints = {xv: stat([A(xv) for _, A in dch]) for xv in (1.0, 1.9)}
ok = np.mean(z ** 2) <= 2.0 and np.max(abs(z)) <= 4.5
ok &= all(abs(v - 552 * np.log(i0(xv))) <= 3 * s + 1e-3 * 552 * np.log(i0(xv)) for xv, (v, s) in ints.items())
say("E-C3", ok, f"open chains: mean z^2 {np.mean(z ** 2):.2f}, largest |z| {np.max(abs(z)):.2f}; integral to 1.0 "
    f"{ints[1.0][0]:.3f} +- {ints[1.0][1]:.3f} against {552 * np.log(i0(1.0)):.3f}; to 1.9 {ints[1.9][0]:.3f} +- "
    f"{ints[1.9][1]:.3f} against {552 * np.log(i0(1.9)):.3f}")
dU = {L: draws(U[L]["x"], ub[L][0], ub[L][1], rng) for L in U}
B = {L: [bulk(sp, A) for sp, A in dU[L]] for L in U}
bs = {L: stat([XE / b[0] for b in B[L]]) for L in U}
fsp = {L: stat([XE / b[1] for b in B[L]]) for L in U}
gain = stat([b[2] for b in B[128]])
say("E-C4", abs(bs[64][0] - bs[128][0]) <= 0.01, "the bulk number at sides 32, 64, 128: "
    + ", ".join(f"{bs[L][0]:.4f} +- {bs[L][1]:.4f}" for L in (32, 64, 128)))
z2 = []
for nm in ["W24"] + [f"B24_R{R}" for R in range(12, 25)]:
    a, b = load(OUT, nm + "_s1"), load(OUT, nm + "_s2")
    z2.append(float(np.mean((a["S"] - b["S"]) ** 2 / (a["Sse"] ** 2 + b["Sse"] ** 2))))
say("E-C5", np.mean(z2) <= 1.5, f"two seeds of every side-24 pattern: mean z^2 {np.mean(z2):.2f}, largest {np.max(z2):.2f}")

# ---- the bulk lines
print(f"\nbulk (exact sampler, side 128): gathered is the higher state above {bs[128][0]:.4f} +- {bs[128][1]:.4f} of the edge "
      f"(K/T {XE / bs[128][0]:.4f}); the whole lattice loses its own stability at {fsp[128][0]:.4f} +- {fsp[128][1]:.4f} "
      f"(sides 32, 64: {fsp[32][0]:.4f}, {fsp[64][0]:.4f}); at the edge the divided lattice is higher by "
      f"{100 * gain[0]:.2f}% +- {100 * gain[1]:.2f}%; weak share there 1 - b^2 = {1 - bs[128][0] ** 2:.3f}")
say("E-BULK", inside(bs[128][0], PRED["E-BULK"]), f"{bs[128][0]:.4f} against {PRED['E-BULK']}")
say("E-SPIN", inside(fsp[128][0], PRED["E-SPIN"]), f"{fsp[128][0]:.4f} against {PRED['E-SPIN']}")

# ---- the boxes
box, keep = {}, {}
for L, seeds, ms in ((24, (1, 2), list(range(0, 13))), (48, (1,), list(range(0, 25))),
                     (96, (1,), [0, 1, 2, 3] + list(range(4, 49, 2)))):
    dw = draws(*mean_of([load(OUT, f"W{L}_s{s}") for s in seeds]), rng)
    strips = {m: draws(*mean_of([load(OUT, f"B{L}_R{L - m}_s{s}") for s in seeds]), rng) for m in ms}
    keep[L] = (dw, strips)
    for fr in FRS:
        res = {m: stat([box_delta(dw[k][1], strips[m][k][1], L, m, fr) for k in range(NB + 1)]) for m in ms}
        res = {m: v for m, v in res.items() if v[0] == v[0]}
        best = max(res, key=lambda m: res[m][0])
        state = "gathered" if res[best][0] > 3 * res[best][1] else (
            "whole" if all(v[0] + 3 * v[1] < 0 for v in res.values()) else "not separated")
        box[(L, fr)] = (state, 2 * best + 1, res[best][0], res[best][1])
print("\nboxes: the best banded lattice against the whole one (rows of bonds at zero; log Z difference)")
for L in (24, 48, 96):
    print(f"  side {L}: " + "; ".join(f"{fr}: {box[(L, fr)][0]}, {box[(L, fr)][1]} rows, {box[(L, fr)][2]:+.2f} +- {box[(L, fr)][3]:.2f}" for fr in FRS))
say("E-EDGE24", box[(24, 1.00)][0] == PRED["E-EDGE24"], f"side 24 at 1.00: {box[(24, 1.00)][0]}")
say("E-EDGE96", box[(96, 1.00)][0] == PRED["E-EDGE96"], f"side 96 at 1.00: {box[(96, 1.00)][0]}")
say("E-CAL-IDEAL", box[(24, 1.08)][0] == "gathered" and box[(24, 0.84)][0] == "whole",
    f"side 24 at 1.08: {box[(24, 1.08)][0]}; at 0.84: {box[(24, 0.84)][0]}")
ok, txt = True, []
for fr in (0.92, 1.00, 1.04, 1.08):
    lo, hi = PRED["E-WIDTH"][f"{fr:.2f}"]
    rows = box[(24, fr)][1]
    ok &= lo - 2 <= rows <= hi + 2
    txt.append(f"{fr}: {rows} rows against the stored {lo} to {hi}")
say("E-WIDTH", ok, "; ".join(txt))

# ---- the boundary's term and the side at which a band begins to pay
xg = np.linspace(0.05, 1.9, 75)
w96 = [m for m in keep[96][1] if 8 <= m <= 48]


def g_curve(k):
    gs = [(keep[96][1][m][k][1](xg) - (2 * (96 - m) - 1) * 96 * dU[128][k][1](xg)) / 192.0 for m in w96]
    return CubicSpline(xg, np.mean(gs, axis=0)), float(np.mean(np.std(gs, axis=0)[xg > 1.0]))


g0, g_sd = g_curve(0)
cross = {fr: model_cross(dU[128][0][1], g0, fr) for fr in FRS}
c100 = [model_cross(dU[128][k][1], g_curve(k)[0], 1.00) for k in range(1, 41)]
print(f"\nboundary term per unit length of one boundary at K/T 1.2, 1.3, 1.4: {float(g0(1.2)):.3f}, {float(g0(1.3)):.3f}, "
      f"{float(g0(1.4)):.3f} (spread between widths {g_sd:.3f})")
print("smallest side with a banded lattice higher than the whole one: " + "; ".join(f"{fr}: {cross[fr]}" for fr in FRS)
      + f"; at 1.00 over 40 resamplings {min(c100)} to {max(c100)}")
say("E-CROSS", inside(cross[1.00], PRED["E-CROSS"]), f"{cross[1.00]} against {PRED['E-CROSS']}")
json.dump(dict(b_star=bs[128], f_spin=fsp[128], gain=gain, cross={str(k): v for k, v in cross.items()},
               box={f"{k[0]}_{k[1]}": v for k, v in box.items()}), open(os.path.join(OUT, "judge_edge_numbers.json"), "w"))
exec(open(os.path.join(HERE, "judge_edge_part2.py")).read())
