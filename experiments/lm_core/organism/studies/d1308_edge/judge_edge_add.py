"""11.308 ADDENDUM judge (prepared after two reviewers' reports and before any output was read; run once, right
after judge_edge.py, which is unchanged). usage: judge_edge_add.py OUT RUNS1304
What it adds: a check of every curve's error bars by its own smoothness (E-C6) and of the settling (E-C7, E-C5b);
the map from the time-stepped lattice's nominal fraction to the exact lattice's; verdicts in three ways (HOLDS,
FAILS, NOT SEPARATED) with four standard errors for the best of many widths; pooled errors for groups of stored
states; the model against the direct boxes; and the row-averaged stored bands."""
import glob
import json
import os
import re
import sys

import numpy as np
from scipy.interpolate import CubicSpline

from edge_lib import NB, XE, box_delta, curve, draws, load, mean_of, model_cross, root, stat

OUT, RUNS = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
PRED = json.load(open(os.path.join(HERE, "pred_edge.json")))
NUM = json.load(open(os.path.join(OUT, "judge_edge_numbers.json")))
rng = np.random.default_rng(13081)
FRS = [0.84, 0.88, 0.92, 0.96, 0.9775, 1.00, 1.04, 1.08]
verd = {}


def say(line, state, text):
    verd[line] = state
    print(f"{line}: {state} ({text})")


def three(lo, hi, rg):
    if not (lo == lo and hi == hi):
        return "NOT ASSESSABLE"
    return "HOLDS" if rg[0] <= lo and hi <= rg[1] else ("FAILS" if hi < rg[0] or lo > rg[1] else "NOT SEPARATED")


def sep(d, se):
    if not (d == d and se == se):
        return "NOT ASSESSABLE"
    return "HOLDS" if d > 3 * se else ("FAILS" if d < -3 * se else "NOT SEPARATED")


def loo_z2(j):
    S, se = j["S"], j["Sse"]
    if len(S) < 20:
        return None
    pred = (-S[:-4] + 4 * S[1:-3] + 4 * S[3:-1] - S[4:]) / 6.0
    var = se[2:-2] ** 2 + (se[:-4] ** 2 + 16 * se[1:-3] ** 2 + 16 * se[3:-1] ** 2 + se[4:] ** 2) / 36.0
    return float(np.mean((S[2:-2] - pred) ** 2 / var))


def zcmp(a, b):
    ia = {round(float(x), 6): k for k, x in enumerate(a["x"])}
    return np.array([(b["S"][k] - a["S"][ia[round(float(x), 6)]]) / np.hypot(b["Sse"][k], a["Sse"][ia[round(float(x), 6)]])
                     for k, x in enumerate(b["x"]) if round(float(x), 6) in ia])


names = [ln.split()[0] for k in range(1, 10) for ln in open(os.path.join(HERE, f"jobs_{k}.txt")) if ln.strip()]
missing = [n for n in names if not os.path.exists(os.path.join(OUT, n + ".json"))]
if missing:
    print("missing outputs:", missing[:12])
    sys.exit(1)

# ---- E-C6: each curve's errors against its own smoothness; a side whose mean z^2 exceeds 1.5 has its errors widened
z2 = {}
for n in names:
    m = re.match(r"(U|W|B)(\d+)", n)
    key = int(m.group(2)) if m else ("F" + str(json.load(open(os.path.join(RUNS, n[2:] + ".json")))["L"]) if n.startswith("F_") else None)
    v = loo_z2(load(OUT, n)) if key is not None and not n.endswith("_t") else None
    if v is not None:
        z2.setdefault(key, []).append(v)
fac = {k: (float(np.sqrt(np.mean(v))) if np.mean(v) > 1.5 else 1.0) for k, v in z2.items()}
say("E-C6", "HOLDS" if all(f == 1.0 for f in fac.values()) else "FAILS",
    "mean z^2 of each point against its neighbours' cubic, by side: " + "; ".join(f"{k}: {np.mean(v):.2f} ({len(v)} curves)" for k, v in sorted(z2.items(), key=lambda t: str(t[0])))
    + "; errors widened by " + (", ".join(f"{k}: x{f:.2f}" for k, f in fac.items() if f > 1.0) or "nothing"))
pairs = [("U128", "U128_t"), ("W96_s1", "W96_t"), ("B96_R72_s1", "B96_R72_t"), ("W48_s1", "W48_t"), ("B48_R36_s1", "B48_R36_t")]
zs = {b: zcmp(load(OUT, a), load(OUT, b)) for a, b in pairs}
allz = np.concatenate(list(zs.values()))
say("E-C7", "HOLDS" if np.mean(allz ** 2) <= 2.0 and np.max(abs(allz)) <= 3.5 and abs(allz.mean()) * np.sqrt(len(allz)) <= 3.0 else "FAILS",
    f"five times the settling, K/T 0.9 to 1.6: mean z^2 {np.mean(allz ** 2):.2f}, largest |z| {np.max(abs(allz)):.2f}, mean z {allz.mean():+.2f} over {len(allz)} points; "
    + "; ".join(f"{b}: {np.mean(z):+.2f}" for b, z in zs.items()))
zs2 = {a: zcmp(load(OUT, a + "_s1"), load(OUT, a + "_s2")) for a in ("W96", "B96_R70", "B96_R68")}
say("E-C5b", "HOLDS" if all(np.mean(z ** 2) <= 1.5 for z in zs2.values()) else "FAILS",
    "second seeds at side 96: mean z^2 " + "; ".join(f"{a}: {np.mean(z ** 2):.2f}" for a, z in zs2.items()))

# ---- the map: which exact K/T has the alignment of the time-stepped lattice (dt 0.02) at nominal 1.00, side 24
xw, yw, sw = mean_of([load(OUT, "W24_s1"), load(OUT, "W24_s2")])
spw = curve(xw, yw / 1152.0)[0]
udt = load(OUT, "X24_lang_dt0.02")["C"][0] / 1152.0
smap = XE / root(lambda x: float(spw(x)) - udt, 0.8, 1.4)
u108 = np.mean([load(OUT, os.path.basename(p)[:-5])["C"][0] / 1152.0 for p in sorted(glob.glob(os.path.join(OUT, "T24_f1.08_s*.json")))])
s108 = (XE / 1.08) / root(lambda x: float(spw(x)) - u108, 0.8, 1.4)
ok_map = smap == smap and 1.0 <= smap <= 1.04
print(f"\nmap: the time-stepped lattice at nominal fraction f has the alignment of the exact lattice at {smap:.4f} f "
      f"(from nominal 1.00; from nominal 1.08: {s108:.4f}); used below: {'yes' if ok_map else 'NO (outside 1.00 to 1.04): mapped readings are not assessable'}")
MAPF = {f: round(smap * f, 4) for f in (0.84, 0.92, 1.00, 1.04, 1.08)} if ok_map else {}
FRA = sorted(set(FRS + list(MAPF.values())))

# ---- boxes, as amended: errors widened by E-C6; "gathered" needs four standard errors on the best of many widths
U128 = load(OUT, "U128")
dU = draws(U128["x"], U128["C"] / 32768.0, fac.get(128, 1.0) * U128["Cse"] / 32768.0, rng)
box, keep = {}, {}
for L, seeds, ms in ((24, (1, 2), list(range(0, 13))), (48, (1,), list(range(0, 25))), (96, (1,), [0, 1, 2, 3] + list(range(4, 49, 2)))):
    f_ = fac.get(L, 1.0)
    xa, ya, sa = mean_of([load(OUT, f"W{L}_s{s}") for s in seeds])
    dw = draws(xa, ya, sa * f_, rng)
    strips = {}
    for m in ms:
        xb, yb, sb = mean_of([load(OUT, f"B{L}_R{L - m}_s{s}") for s in seeds])
        strips[m] = draws(xb, yb, sb * f_, rng)
    keep[L] = (dw, strips)
    for fr in FRA:
        res = {m: stat([box_delta(dw[k][1], strips[m][k][1], L, m, fr) for k in range(NB + 1)]) for m in ms}
        res = {m: v for m, v in res.items() if v[0] == v[0]}
        best = max(res, key=lambda m: res[m][0])
        wide = max((m for m in res if m >= 2), key=lambda m: res[m][0])
        state = "gathered" if res[best][0] > 4 * res[best][1] else ("whole" if all(v[0] + 3 * v[1] < 0 for v in res.values()) else "not separated")
        box[(L, fr)] = (state, 2 * best + 1, res[best][0], res[best][1], 2 * wide + 1, res[wide][0])
print("\nboxes as amended (state, rows of the best band, log Z difference; in brackets the best band of two free rows or more)")
for L in (24, 48, 96):
    print(f"  side {L}: " + "; ".join(f"{fr}: {b[0]}, {b[1]} rows, {b[2]:+.2f} +- {b[3]:.2f} [{b[4]} rows, {b[5]:+.2f}]" for fr, b in ((fr, box[(L, fr)]) for fr in FRA)))
exec(open(os.path.join(HERE, "judge_edge_add2.py")).read())
