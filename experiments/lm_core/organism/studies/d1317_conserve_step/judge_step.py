"""11.317 judge, written BEFORE any run of this study; run ONCE. usage: judge_step.py OUT OLD   (OLD = 11.315's out)
Speed at a record = place twenty units later less place twenty units earlier, over the time between.
Controls and lines:
  R-C0     every output exists.          R-C1  total energy of every run kept to 1e-8 after the ramp
  R-PLACE  the twelve pushes repeated at step 0.003: the kink's place differs from the run at step 0.02 by at most
           half a site at every common time (places compared at the coarse run's records, the fine run interpolated)
  R-SPEED  ... and the speed over the last 300 common units by at most 0.001; the smallest coupling by at most 0.002
  M-AFTER  inertia read after the ramp: momentum on the predicted curve at the measured speed over the momentum fed
           in, mean over speeds 0.12 to 0.30, within 0.3% of one in all twelve (seen at step 0.02 in 11.316, post hoc)
  S-TOP    har SPACE0 at pinnings 0.01, 0.025, 0.06 (never run): the speed over the last 200 units is within 2% of
           sqrt(1 - sqrt(12 h)) and its two halves differ by less than 0.003
  S-FREE   har COV0 at the same pinnings and torques: when the momentum fed in is twice SPACE0's predicted momentum
           at its top speed, COV0 is at least 0.05 faster than that top speed and within 0.02 of the relativistic
           law v = (P/M) / sqrt(1 + (P/M)^2), M its lattice inertia"""
import json
import os
import sys

import numpy as np

OUT, OLD = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
PRED = json.load(open(os.path.join(HERE, "..", "d1315_conserve1d", "pred.json")))
NEW = json.load(open(os.path.join(HERE, "pred_new.json")))
verd = {}


def say(line, state, text):
    verd[line] = state
    print(f"{line}: {state} ({text})")


def arr(r, key):
    return np.array([q[key] for q in r["records"]])


def speed(t, x, w=20.0):
    k = np.where((t >= t[0] + w) & (t <= t[-1] - w))[0]
    return t[k], (np.interp(t[k] + w, t, x) - np.interp(t[k] - w, t, x)) / (2 * w)


jobs = [ln.split() for ln in open(os.path.join(HERE, "jobs_fine.txt")) if ln.strip() and not ln.startswith("#")]
missing = [j[0] for j in jobs if not os.path.exists(os.path.join(OUT, j[0] + ".json"))]
say("R-C0", "HOLDS" if not missing else "FAILS", f"{len(jobs) - len(missing)} of {len(jobs)} outputs" + (": missing " + ", ".join(missing) if missing else ""))
if missing:
    sys.exit(1)
R = {j[0]: json.load(open(os.path.join(OUT, j[0] + ".json"))) for j in jobs}
worst = max(r["energy_drift"] or 0.0 for r in R.values())
say("R-C1", "HOLDS" if worst < 1e-8 else "FAILS", f"largest movement of the total energy: {worst:.1e}; by run: " + ", ".join(f"{(r['energy_drift'] or 0):.0e}" for r in R.values()))
print("\nthe twelve pushes at step 0.003 against step 0.02: largest difference in place; in speed over the last 300 common units; in the smallest coupling; inertia after the ramp")
pl, sp, ma = [], [], []
for n, r in sorted(R.items()):
    if not n.startswith("R_"):
        continue
    o = json.load(open(os.path.join(OLD, n[2:] + ".json")))
    to, xo, ko = arr(o, "t"), arr(o, "x"), arr(o, "K_min")
    t, x, km, P = arr(r, "t"), arr(r, "x"), arr(r, "K_min"), arr(r, "P")
    m = to <= min(t[-1], to[-1])
    dx = float(np.max(np.abs(np.interp(to[m], t, x) - xo[m])))
    te = to[m][-1]
    vn = (np.interp(te, t, x) - np.interp(te - 300, t, x)) / 300.0
    vo = (np.interp(te, to, xo) - np.interp(te - 300, to, xo)) / 300.0
    dk = float(np.max(np.abs(np.interp(to[m], t, km) - ko[m])))
    cell = PRED["cells"][r["family"] + ("_a" if abs(r["h"] - 0.04) < 1e-9 else "_b")]
    rows = [q for q in cell["curve"][r["arm"]] if q["exists"]]
    cv, cP = np.array([q["v"] for q in rows]), np.array([q["P"] for q in rows])
    pm = {"fix": cell["fix"]["S_theta"], "space0": cell["learn"]["S_theta"], "cov0": cell["learn"]["M_cov"]}[r["arm"]]
    ts, v = speed(t, x)
    w = (v >= 0.12) & (v <= 0.30)
    ratio = float(np.mean(np.interp(v[w], cv, cP) * (pm / (cP[0] / cv[0])) / np.interp(ts[w], t, P)))
    pl.append(dx <= 0.5)
    sp.append(abs(vn - vo) <= 0.001 and dk <= 0.002)
    ma.append(abs(ratio - 1) <= 0.003)
    print(f"  {n}: {dx:.4f} sites; {abs(vn - vo):.5f} ({vn:.4f}, {vo:.4f}); {dk:.5f}; {ratio:.5f}")
say("R-PLACE", "HOLDS" if all(pl) else "FAILS", f"{sum(pl)} of {len(pl)} pushes within half a site at every common time")
say("R-SPEED", "HOLDS" if all(sp) else "FAILS", f"{sum(sp)} of {len(sp)} pushes within 0.001 in the late speed and 0.002 in the smallest coupling")
say("M-AFTER", "HOLDS" if all(ma) else "FAILS", f"{sum(ma)} of {len(ma)} pushes within 0.3% of the predicted inertia after the ramp")
print("\nnew pinnings (har): SPACE0's speed over the last 200 units, its two halves, the closed form; COV0 when the momentum fed is twice SPACE0's at its top")
top_ok, free_ok = [], []
for key in ("0.01", "0.025", "0.06"):
    c = NEW[key]
    tag = f"h{int(round(c['h'] * 1000)):03d}"
    rs, rc = R[f"NEW_har_{tag}_space0"], R[f"NEW_har_{tag}_cov0"]
    t, x = arr(rs, "t"), arr(rs, "x")
    te = t[-1] if rs["torn_at"] is None else rs["torn_at"] - 1
    v1 = (np.interp(te - 100, t, x) - np.interp(te - 200, t, x)) / 100.0
    v2 = (np.interp(te, t, x) - np.interp(te - 100, t, x)) / 100.0
    vt = 0.5 * (v1 + v2)
    ok = rs["torn_at"] is None and abs(vt / c["top_closed_form"] - 1) <= 0.02 and abs(v2 - v1) < 0.003
    top_ok.append(bool(ok))
    tc, xc, Pc = arr(rc, "t"), arr(rc, "x"), arr(rc, "P")
    ts, v = speed(tc, xc)
    Ps = np.interp(ts, tc, Pc)
    goal = 2 * c["P_end"]
    reached = Ps.max() >= goal and rc["torn_at"] is None
    vg = float(np.interp(goal, Ps, v)) if reached else float("nan")
    M = c["learn"]["M_cov"]
    law = (goal / M) / np.sqrt(1 + (goal / M) ** 2)
    okf = bool(reached and vg >= c["top_closed_form"] + 0.05 and abs(vg - law) <= 0.02)
    free_ok.append(okf)
    print(f"  h {c['h']:g}: SPACE0 {vt:.4f} ({v1:.4f}, {v2:.4f}), closed form {c['top_closed_form']:.4f}, torn {rs['torn_at']}, smallest coupling at the end {rs['records'][-1]['K_min']:.4f}; "
          f"COV0 {vg:.4f}, the law {law:.4f}, torn {rc['torn_at']}, fastest {v.max():.4f}")
say("S-TOP", "HOLDS" if all(top_ok) else "FAILS", f"{sum(top_ok)} of 3 pinnings: steady within 2% of the closed form")
say("S-FREE", "HOLDS" if all(free_ok) else "FAILS", f"{sum(free_ok)} of 3 pinnings: COV0 past SPACE0's top speed by 0.05 and on the relativistic law within 0.02")
print("\nverdicts: " + "; ".join(f"{k} {v}" for k, v in verd.items()))
