"""A post hoc look (no preregistered line): are the weak winners of DESIGN 11.262 the winners whose gain is low?

Passive: reads stored files only (each run's .json.trace.npz and .json.cert.json). No organism code is imported and
no dynamics are run. For the six C64d runs (64 back) and the six C128d runs (128 back), at 120 per combination:
- the winner's row match at each evaluation target onset (ck120_match[row, winner]) and its as-built bar gain
  (floor 3/5, neutral 17/20, lift 7/5; bar 0.15, ramp 0.15);
- the read certificate's stored summaries (winner power 5th percentile and median, certified share).
usage: winner_look.py [RUNS_ROOT]"""
import glob
import json
import os
import sys

import numpy as np

R = sys.argv[1] if len(sys.argv) > 1 else "/Users/parzival/workspace/foundation-runs"
CELLS = {64: sorted(glob.glob(os.path.join(R, "d1215", "runs64_ks", "C64d_*.json.cert.json"))),
         128: sorted(glob.glob(os.path.join(R, "d1247", "runs", "C128d_*.json.cert.json")))}
THETA, RAMP, NEUT, UP, G = 0.15, 0.15, 0.85, 0.4, 0.4


def bar_gain(m):
    lift = np.clip((m - THETA) / RAMP, 0.0, 1.0)
    drop = np.clip((-m - THETA) / RAMP, 0.0, 1.0)
    return NEUT + (1.0 + UP - NEUT) * lift - (NEUT - (1.0 - G)) * drop


rows = []
print("run                depth  n_right  g5    g50   lift  ramp  neut  below  m5     m50    | P5    P50   cert  acc")
for depth, files in CELLS.items():
    for cf in files:
        c = json.load(open(cf))
        base = cf[:-len(".cert.json")]
        z = np.load(base + ".trace.npz", allow_pickle=True)
        match, rw = z["ck120_match"], z["ck120_rows"]
        win, ok = rw[:, 3], rw[:, 5] == 1
        m = match[np.arange(len(rw)), win]
        g = bar_gain(m)
        mr, gr = m[ok], g[ok]
        v = dict(depth=depth, n=int(ok.sum()), g5=np.percentile(gr, 5), g50=np.median(gr),
                 lift=np.mean(gr >= 1.39), ramp=np.mean((gr > 0.86) & (gr < 1.39)),
                 neut=np.mean(np.abs(gr - 0.85) <= 0.01), below=np.mean(gr < 0.84),
                 m5=np.percentile(mr, 5), m50=np.median(mr), P5=c["winner_power_5pct"],
                 P50=c["winner_power_median"], cert=c["share_certified"], acc=c["target_accuracy_replay"],
                 g_all5=np.percentile(g, 5), below_lift=np.mean(gr < 1.39))
        rows.append(v)
        print(f"{os.path.basename(base)[:-5]:<18} {depth:<6} {v['n']:<8} {v['g5']:.3f} {v['g50']:.3f} {v['lift']:.3f} "
              f"{v['ramp']:.3f} {v['neut']:.3f} {v['below']:.3f}  {v['m5']:+.3f} {v['m50']:+.3f} | {v['P5']:.2f}  "
              f"{v['P50']:.2f}  {v['cert']:.3f} {v['acc']:.3f}")

keys = ["g5", "g50", "lift", "ramp", "neut", "below", "below_lift", "m5", "m50", "P5", "P50", "cert", "acc"]
print("\ncell means (sd over the six runs)")
for depth in CELLS:
    sel = [r for r in rows if r["depth"] == depth]
    print(depth, "  ".join(f"{k} {np.mean([r[k] for r in sel]):.3f} ({np.std([r[k] for r in sel], ddof=1):.3f})"
                           for k in keys))
print("\n128 less 64:", "  ".join(
    f"{k} {np.mean([r[k] for r in rows if r['depth'] == 128]) - np.mean([r[k] for r in rows if r['depth'] == 64]):+.3f}"
    for k in keys))


def corr(a, b):
    a, b = np.array([r[a] for r in rows]), np.array([r[b] for r in rows])
    return float(np.corrcoef(a, b)[0, 1])


print("\ncorrelations over the 12 runs")
for a, b in [("g5", "P5"), ("m5", "P5"), ("g50", "P50"), ("below_lift", "cert"), ("lift", "cert"), ("below", "cert"),
             ("g5", "cert"), ("m5", "cert"), ("m50", "cert"), ("lift", "P5"), ("lift", "acc")]:
    print(f"  r({a}, {b}) = {corr(a, b):+.2f}")
print("\nwithin each cell (six runs)")
for depth in CELLS:
    sel = [r for r in rows if r["depth"] == depth]
    for a, b in [("g5", "P5"), ("below_lift", "cert"), ("lift", "P5")]:
        x, y = np.array([r[a] for r in sel]), np.array([r[b] for r in sel])
        print(f"  {depth}: r({a}, {b}) = {float(np.corrcoef(x, y)[0, 1]):+.2f}")

# Added after the first output was read (exploratory, no expectation written): the uncertified share against the
# share of right winners at neutral gain or below, and against the share below the lift.
print("\nadded after the first read: uncertified share against the winners' gain classes")
print("run                uncert  neut_or_below  below_lift")
runs = []
for depth, files in CELLS.items():
    for cf in files:
        runs.append(os.path.basename(cf)[:-len(".json.cert.json")])
for name, r in zip(runs, rows):
    r["uncert"] = 1.0 - r["cert"]
    r["nb"] = r["neut"] + r["below"]
    print(f"{name:<18} {r['uncert']:.3f}   {r['nb']:.3f}          {r['below_lift']:.3f}")
for depth in CELLS:
    sel = [r for r in rows if r["depth"] == depth]
    print(f"{depth}: uncert {np.mean([r['uncert'] for r in sel]):.3f}  neut_or_below "
          f"{np.mean([r['nb'] for r in sel]):.3f}  below_lift {np.mean([r['below_lift'] for r in sel]):.3f}")
u = np.array([r["uncert"] for r in rows])
for k in ("nb", "below_lift"):
    x = np.array([r[k] for r in rows])
    slope, icpt = np.polyfit(x, u, 1)
    print(f"  uncert = {icpt:+.3f} + {slope:.2f} x {k};  r = {float(np.corrcoef(x, u)[0, 1]):+.2f}")
nb, bl = np.array([r["nb"] for r in rows]), np.array([r["below_lift"] for r in rows])
print(f"  runs with neut_or_below <= uncert <= below_lift: {int(np.sum((nb <= u) & (u <= bl)))} of 12")
