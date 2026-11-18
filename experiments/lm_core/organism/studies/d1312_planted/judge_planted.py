"""11.312: the planted bands, judged ONCE after the driver's "11.312 done". usage: judge_planted.py OUT PARENTS RUNS1304 [LISTDIR]
Width of a band: rows of weak bonds = (share of bonds below half the starting coupling 1.5) x 2 x side.
  final width   the mean of that over the last quarter of the run
  closed        the weak share of the final state is below 0.02 (11.308's threshold for a whole lattice)
  one band      the weak rows of the final state are one unbroken band (either direction) holding 9 in 10 of the weak bonds
  moving        the width at the end differs from the width at three quarters of the run by more than one row
Controls: P-C0 every output exists. P-C1 the total is held (1e-9). P-C2 every plant is as meant (first record's width
is the planted one; the settled couplings are the parent's, bit for bit). P-C3 a stored run of 11.304 is given back.
Lines (windows in pred_planted.json): P-ONE48, P-ONE96, P-ONE24 the planted bands of one side end at one width;
P-WIDTH48, P-MAP96 where that width lies; P-NARROW48 the band of 3 rows closes; P-WHOLE48, P-WHOLE96 whole starts stay
whole. A line that asks for one width HOLDS if no band closed, each is one band and the widths lie within the limit;
it is NOT FINISHED if they do not and a band is still moving; otherwise it FAILS."""
import json
import os
import re
import sys

import numpy as np

OUT, PARENTS, RUNS = sys.argv[1], sys.argv[2], sys.argv[3]
HERE = os.path.dirname(os.path.abspath(__file__))
LISTS = sys.argv[4] if len(sys.argv) > 4 else HERE
PRED = json.load(open(os.path.join(HERE, "pred_planted.json")))
SMALL, MID, LARGE = (8, 12, 16) if os.environ.get("PLANTED_TOY") == "1" else (24, 48, 96)
K0 = 1.5
verd = {}


def say(line, state, text):
    verd[line] = state
    print(f"{line}: {state} ({text})")


def unbroken(flags):
    """True if the True entries of a ring are one unbroken run (or there is none)."""
    n = int(np.sum(flags))
    return n == 0 or n == len(flags) or int(np.sum(flags & ~np.roll(flags, 1))) == 1


def info(name):
    j, z = json.load(open(os.path.join(OUT, name + ".json"))), np.load(os.path.join(OUT, name + ".npz"))
    L, rec = j["L"], j["records"]
    w = np.array([r["weak_frac"] for r in rec]) * 2 * L
    lt = np.array([r["step"] for r in rec]) * j["dt"] * j["eta"]
    wx, wy = z["Kx"] < 0.5 * K0, z["Ky"] < 0.5 * K0
    best = (False, 0, 0.0)
    for ax in (1, 0):                          # a band along the rows (as planted), then along the columns
        a, b = (wx, wy) if ax == 1 else (wy, wx)
        ra, rb = a.mean(axis=ax) > 0.5, b.mean(axis=ax) > 0.5
        inside = (a[ra, :].sum() + b[rb, :].sum()) if ax == 1 else (a[:, ra].sum() + b[:, rb].sum())
        lines_ = int(ra.sum() + rb.sum())
        if lines_ >= best[1]:
            best = (unbroken(ra) and unbroken(rb), lines_, float(inside) / max(int(wx.sum() + wy.sum()), 1))
    m = re.match(r"P_L\d+_w(\d+)_s", name)
    return dict(name=name, L=L, planted=int(m.group(1)) if m else 0, w=w, lt=lt, final=j["last_quarter"]["weak_frac"] * 2 * L,
                end=float(w[-1]), closed=rec[-1]["weak_frac"] < 0.02, peak=float(w.max()) / (2 * L),
                one_band=bool(best[0] and best[2] >= 0.9) or rec[-1]["weak_frac"] < 0.02, band_rows=best[1],
                moving=abs(w[-1] - w[(3 * len(w)) // 4]) > 1.0, hold=max(abs(r["budget_ratio"] - 1.0) for r in rec), j=j)


jobs = [ln.split() for k in range(1, 9) for ln in open(os.path.join(LISTS, f"jobs_{k}.txt")) if ln.strip()]
missing = [j[0] for j in jobs if not os.path.exists(os.path.join(OUT, j[0] + ".json"))]
say("P-C0", "HOLDS" if not missing else "FAILS", f"{len(jobs) - len(missing)} of {len(jobs)} outputs" + (": missing " + ", ".join(missing[:6]) if missing else ""))
if missing:
    sys.exit(1)
R = {j[0]: info(j[0]) for j in jobs if not j[0].startswith("settle_")}
say("P-C1", "HOLDS" if all(r["hold"] <= 1e-9 for r in R.values()) else "FAILS", f"largest departure of the total from its start: {max(r['hold'] for r in R.values()):.1e}")
bad = []
for n, r in R.items():
    if r["planted"]:
        zp = np.load(os.path.join(PARENTS, f"band_L{r['L']}_m{(r['planted'] - 1) // 2}.npz"))
        zs = np.load(os.path.join(OUT, "settle_" + n + ".npz"))
        if abs(r["w"][0] - r["planted"]) > 1e-9 or not (np.array_equal(zp["Kx"], zs["Kx"]) and np.array_equal(zp["Ky"], zs["Ky"])):
            bad.append(n)
say("P-C2", "HOLDS" if not bad else "FAILS", "every plant as meant" if not bad else ", ".join(bad[:6]))
cn = [n for n in R if n.startswith("C_stored_")]
if cn:
    new, old = R[cn[0]]["j"], json.load(open(os.path.join(RUNS, "S_L24_coolfloor_p32_f1.00_s71.json")))
    diff = [k for k in old if k not in ("start", "wall_s") and new.get(k) != old[k]]
    say("P-C3", "HOLDS" if not diff else "FAILS", "the stored run of 11.304 is given back, every number" if not diff else "differs in " + ", ".join(diff[:8]))
else:
    say("P-C3", "NOT ASSESSABLE", "no stored control in the lists (toy)")

print("\nrun: planted rows; width at 0, a quarter, half, three quarters and the end of the run; final width; state")
for n in sorted(R, key=lambda n: (R[n]["L"], R[n]["planted"], n)):
    r, q = R[n], len(R[n]["w"]) // 4
    print(f"  {n}: {r['planted']:2d}; " + ", ".join(f"{r['w'][i]:.1f}" for i in (0, q, 2 * q, 3 * q, -1)) + f"; {r['final']:.1f}; "
          + ("closed" if r["closed"] else ("one band" if r["one_band"] else f"NOT one band ({r['band_rows']} weak lines)")) + (", still moving" if r["moving"] else "")
          + f" (run of {r['lt'][-1]:.0f} learning times)")


def one_width(line, side, least_rows, limit):
    g = [r for r in R.values() if r["L"] == side and r["planted"] >= least_rows]
    f, p = np.array([r["final"] for r in g]), np.array([r["planted"] for r in g], float)
    slope = float(np.polyfit(p, f, 1)[0]) if len(set(p)) > 1 else float("nan")
    text = (f"side {side}, {len(g)} bands planted at {sorted(set(int(x) for x in p))} rows: final widths {f.min():.1f} to {f.max():.1f} (mean {f.mean():.1f}), "
            f"limit {limit}; final against planted width has slope {slope:+.2f}; closed {sum(r['closed'] for r in g)}, not one band {sum(not r['one_band'] for r in g)}, still moving {sum(r['moving'] for r in g)}")
    if any(r["closed"] for r in g) or not all(r["one_band"] for r in g):
        st = "FAILS"
    else:
        st = "HOLDS" if f.max() - f.min() <= limit else ("NOT FINISHED" if any(r["moving"] for r in g) else "FAILS")
    say(line, st, text)
    return st, float(f.mean())


print()
s48, m48 = one_width("P-ONE48", MID, 9 if MID == 48 else 5, PRED["P-ONE48"])
s96, m96 = one_width("P-ONE96", LARGE, 1, PRED["P-ONE96"])
one_width("P-ONE24", SMALL, 1, PRED["P-ONE24"])
a, b = PRED["P-WIDTH48"]
say("P-WIDTH48", ("HOLDS" if a <= m48 <= b else "FAILS") if s48 == "HOLDS" else "NOT ASSESSABLE", f"mean final width {m48:.1f} against [{a}, {b}]")
win = next((k for k, (lo, hi) in PRED["P-MAP96_windows"].items() if lo <= m96 < hi), "none of the three")
a, b = PRED["P-MAP96"]
say("P-MAP96", ("HOLDS" if a <= m96 < b else "FAILS") if s96 == "HOLDS" else "NOT ASSESSABLE", f"mean final width {m96:.1f} against [{a}, {b}); it lies in the window of: {win}")
nar = [r for r in R.values() if r["L"] == MID and r["planted"] == 3]
say("P-NARROW48", "HOLDS" if nar and all(r["closed"] for r in nar) else "FAILS", "bands of 3 rows: " + "; ".join(f"final {r['final']:.1f}, {'closed' if r['closed'] else 'open'}" for r in nar))
for line, side in (("P-WHOLE48", MID), ("P-WHOLE96", LARGE)):
    g = [r for n, r in R.items() if n.startswith(f"W_L{side}_")]
    say(line, "HOLDS" if g and all(r["peak"] < 0.02 for r in g) else "FAILS", "largest weak share seen in each whole start: " + ", ".join(f"{r['peak']:.4f}" for r in g))
print("\nverdicts: " + "; ".join(f"{k} {v}" for k, v in verd.items()))
