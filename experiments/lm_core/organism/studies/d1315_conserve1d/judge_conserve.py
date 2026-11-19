"""11.315 judge, written BEFORE any registered run; run ONCE. usage: judge_conserve.py OUT
Reads pred.json (predict_static.py's output, stored at registration), jobs.txt and OUT/NAME.json.
Measures: the kink's speed at a record = its place twenty units later less its place twenty units earlier, over
forty; the momentum given by then, P = 2 pi int F dt, is stored by the instrument. Slow inertia M = the value at
zero speed of P / v fitted as M (1 + b v^2) over the records with speed in the window named below.
Controls: C-C0 every output exists. C-C1 after the ramp and before any tear the total energy of every conserving
run moves by less than 1e-8. C-C2 every run starts from the predicted rest energy (1e-9).
Lines (limits in LIM):
  M-FIX, M-SP0, M-COV   slow inertia within 0.3% of S_theta(fixed), S_theta(learned), M_cov; four cells each
  V-FIX, V-COV, V-SP0   speed against momentum follows the prediction within LIM["v"] (har: 0.010, cos: 0.015) up
                        to P/M = 1.2 (arms with no predicted tear) or to 0.9 of the momentum at the predicted tear.
                        Prediction: the continuum curve of predict_static.py with its momentum scaled by lattice
                        inertia over continuum inertia (for har FIX and COV0 this is the relativistic law).
  T-TEAR                every arm with a predicted tear below 0.95 tears, at a speed within 0.05 of it
  T-NONE                har FIX and har COV0 do not tear before P/M = 1.5
  K-DIP                 (added before any run, after the independent derivation named it the sharpest separator)
                        SPACE0 and COV0: the dip of the smallest coupling below K0 follows the predicted dip at the
                        measured speed within 8% of it plus 0.001, over the range judged for the V lines, from
                        speed 0.1 up. Predicted: under SPACE0 the dip deepens with speed; under COV0 it does not
                        (har) or hardly (cos).
  MU                    (M(mu) - M(0)) / mu within 10% of S_K for mu = 40, 80, 160
  D-TERM, D-TIME        first-order rule: terminal speed within 3% of 2 pi F eta / S_K; time to approach it within
                        10% of S_theta eta / S_K (eta = 0.2, 0.5, 1)
  LINK                  S_K read from the drag (2 pi F eta / terminal speed, mean of three) and from the inertia
                        (slope of M against mu, four points) agree within 10%"""
import json
import os
import sys

import numpy as np
from scipy.optimize import curve_fit

OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
PRED = json.load(open(os.path.join(HERE, "pred.json")))
LIM = dict(dip_rel=0.08, dip_abs=0.001, mass=0.003, v=dict(har=0.010, cos=0.015), tear=0.05, mu=0.10, term=0.03, time=0.10, link=0.10)
verd = {}


def say(line, state, text):
    verd[line] = state
    print(f"{line}: {state} ({text})")


jobs = [ln.split() for ln in open(os.path.join(HERE, "jobs.txt")) if ln.strip() and not ln.startswith("#")]
missing = [j[0] for j in jobs if not os.path.exists(os.path.join(OUT, j[0] + ".json"))]
say("C-C0", "HOLDS" if not missing else "FAILS", f"{len(jobs) - len(missing)} of {len(jobs)} outputs" + (": missing " + ", ".join(missing) if missing else ""))
if missing:
    sys.exit(1)
R = {j[0]: json.load(open(os.path.join(OUT, j[0] + ".json"))) for j in jobs}


def cellkey(r):
    return r["family"] + ("_a" if abs(r["h"] - 0.04) < 1e-9 else "_b")


def series(r):
    t = np.array([q["t"] for q in r["records"]])
    x = np.array([q["x"] for q in r["records"]])
    P = np.array([q["P"] for q in r["records"]])
    km = np.array([q["K_min"] for q in r["records"]])
    w = 20
    k = np.arange(w, len(t) - w)
    if r["torn_at"] is not None:
        k = k[t[k] + w < r["torn_at"]]
    return t[k], (x[k + w] - x[k - w]) / (t[k + w] - t[k - w]), P[k], km[k]


def slow_mass(r, lo, hi):
    t, v, P, _ = series(r)
    m = (v >= lo) & (v <= hi)
    c = np.polyfit(v[m] ** 2, P[m] / v[m], 1)
    return float(c[1]), int(m.sum())


cons = [n for n, r in R.items() if r["arm"] != "drag"]
worst = max(R[n]["energy_drift"] or 0.0 for n in cons)
say("C-C1", "HOLDS" if worst < 1e-8 else "FAILS", f"largest movement of the total energy in a conserving run: {worst:.1e}")
bad = [n for n, r in R.items() if abs(r["E0_rest"] - PRED["cells"][cellkey(r)]["fix" if r["arm"] == "fix" else "learn"]["E0"]) > 1e-9]
say("C-C2", "HOLDS" if not bad else "FAILS", "every run starts from the predicted rest energy" if not bad else ", ".join(bad))

print("\nslow inertia (push runs, speeds 0.02 to 0.10): predicted; measured; ratio; and M c^2 / E0 measured")
push = {n: r for n, r in R.items() if n.startswith("PUSH_")}
mass, ok = {}, {"fix": [], "space0": [], "cov0": []}
for n, r in sorted(push.items()):
    c = PRED["cells"][cellkey(r)]
    pm = {"fix": c["fix"]["S_theta"], "space0": c["learn"]["S_theta"], "cov0": c["learn"]["M_cov"]}[r["arm"]]
    M, cnt = slow_mass(r, 0.02, 0.10)
    mass[n] = (M, pm)
    ok[r["arm"]].append(abs(M / pm - 1) <= LIM["mass"])
    print(f"  {n}: {pm:.5f}; {M:.5f}; {M / pm:.5f}; {M / r['E0_rest']:.5f}  ({cnt} records)")
for line, arm in (("M-FIX", "fix"), ("M-SP0", "space0"), ("M-COV", "cov0")):
    say(line, "HOLDS" if all(ok[arm]) else "FAILS", f"{sum(ok[arm])} of {len(ok[arm])} cells within {LIM['mass']:.1%}")

print("\nspeed against momentum: largest departure from the predicted curve, the speed where it happens, the range judged")
vres, tear_ok, none_ok, dip_ok, dip_lines = {"fix": [], "space0": [], "cov0": []}, [], [], [], []
for n, r in sorted(push.items()):
    fam, c = r["family"], PRED["cells"][cellkey(r)]
    rows = [q for q in c["curve"][r["arm"]] if q["exists"]]
    cv, cP = np.array([q["v"] for q in rows]), np.array([q["P"] for q in rows])
    M, pm = mass[n]
    scale = pm / (cP[0] / cv[0])                                   # lattice inertia over continuum inertia
    vt = c["tear"][r["arm"]]
    tears = vt is not None and vt < 0.95
    t, v, P, km = series(r)
    Pmax = 0.9 * float(np.interp(vt, cv, cP)) * scale if tears else 1.2 * pm
    m = P <= Pmax
    if r["arm"] != "fix":
        md = m & (v >= 0.1)
        dp = 1.0 - np.interp(v[md], cv, np.array([q["K_centre"] for q in rows]))
        dm = 1.0 - km[md]
        gap = np.abs(dm - dp) - (LIM["dip_rel"] * dp + LIM["dip_abs"])
        dip_ok.append(bool(md.any() and gap.max() <= 0))
        j = int(np.argmax(np.abs(dm - dp) / dp))
        dip_lines.append(f"  {n}: dip at speed {v[md][0]:.2f}: {dm[0]:.4f} (predicted {dp[0]:.4f}); at speed {v[md][-1]:.2f}: {dm[-1]:.4f} ({dp[-1]:.4f}); "
                         f"largest departure {abs(dm[j] - dp[j]) / dp[j]:.1%} at speed {v[md][j]:.2f}")
    dev = np.abs(v[m] - np.interp(P[m] / scale, cP, cv))
    k = int(np.argmax(dev))
    reached = bool(P[m].max() >= 0.98 * Pmax) if m.any() else False
    vres[r["arm"]].append(bool(dev[k] <= LIM["v"][fam] and reached))
    line = f"  {n}: {dev[k]:.4f} at speed {v[m][k]:.3f}; judged to P = {Pmax:.3f} (speed {v[m][-1]:.3f}){'' if reached else ', RANGE NOT REACHED'}"
    if tears:
        if r["torn_at"] is None:
            tear_ok.append(False)
            line += f"; predicted tear at {vt:.3f}: NO TEAR, fastest speed {v.max():.3f}"
        else:
            tt, vv, _, _ = series(r)
            vb = float(vv[(tt >= r["torn_at"] - 50) & (tt <= r["torn_at"] - 21)].mean()) if np.any(tt >= r["torn_at"] - 50) else float("nan")
            tear_ok.append(bool(abs(vb - vt) <= LIM["tear"]))
            line += f"; predicted tear at {vt:.3f}: torn at t {r['torn_at']:.0f}, speed before it {vb:.3f}"
    else:
        Pt = r["records"][-1]["P"] if r["torn_at"] is None else [q["P"] for q in r["records"] if q["t"] <= r["torn_at"]][-1]
        none_ok.append(bool(r["torn_at"] is None or Pt >= 1.5 * pm))
        line += f"; no tear predicted: {'none' if r['torn_at'] is None else 'TORN at t %.0f, P/M %.2f' % (r['torn_at'], Pt / pm)}"
    print(line)
for line, arm in (("V-FIX", "fix"), ("V-COV", "cov0"), ("V-SP0", "space0")):
    say(line, "HOLDS" if all(vres[arm]) else "FAILS", f"{sum(vres[arm])} of {len(vres[arm])} cells within the limit over the whole range")
say("T-TEAR", "HOLDS" if all(tear_ok) else "FAILS", f"{sum(tear_ok)} of {len(tear_ok)} predicted tears happened within {LIM['tear']} of the predicted speed")
say("T-NONE", "HOLDS" if all(none_ok) else "FAILS", f"{sum(none_ok)} of {len(none_ok)} arms with no predicted tear kept their kink to P/M = 1.5")
print("\nthe dip of the coupling at the kink's centre against speed (measured, predicted)")
print("\n".join(dip_lines))
say("K-DIP", "HOLDS" if all(dip_ok) else "FAILS", f"{sum(dip_ok)} of {len(dip_ok)} runs within {LIM['dip_rel']:.0%} of the predicted dip plus {LIM['dip_abs']}")

c = PRED["cells"]["cos_a"]["learn"]
SK, STH = c["S_K"], c["S_theta"]
slow = {r["par"] if r["arm"] == "spacemu" else 0.0: slow_mass(r, 0.01, 0.05)[0] for n, r in R.items() if n.startswith("SLOW_")}
mus = sorted(m for m in slow if m > 0)
inc = {m: (slow[m] - slow[0.0]) / m for m in mus}
print("\ncouplings with inertia (slow pushes, speeds 0.01 to 0.05): mu; inertia; increase per unit mu; over S_K")
print(f"  0: {slow[0.0]:.5f} (predicted {STH:.5f})")
for m in mus:
    print(f"  {m:g}: {slow[m]:.5f}; {inc[m]:.6f}; {inc[m] / SK:.3f}")
say("MU", "HOLDS" if all(abs(inc[m] / SK - 1) <= LIM["mu"] for m in mus) else "FAILS", f"S_K {SK:.6f}; ratios " + ", ".join(f"{inc[m] / SK:.3f}" for m in mus))
sk_mass = float(np.polyfit([0.0] + mus, [slow[0.0]] + [slow[m] for m in mus], 1)[0])

print("\nthe first-order rule under a steady push: eta; terminal speed measured and predicted; approach time measured and predicted")
term, tim, sk_drag = [], [], []
for n, r in sorted(R.items()):
    if not n.startswith("DRAG_"):
        continue
    t, v, P, _ = series(r)
    vt_pred, tau_pred = 2 * np.pi * r["F"] * r["par"] / SK, STH * r["par"] / SK
    vt = float(v[t >= r["t_end"] - 520].mean())
    m = t >= r["tramp"]
    (tau,), _ = curve_fit(lambda tt, ta: vt * (1 - np.exp(-(tt - 0.5 * r["tramp"]) / ta)), t[m], v[m], p0=[tau_pred])
    term.append(abs(vt / vt_pred - 1) <= LIM["term"])
    tim.append(abs(tau / tau_pred - 1) <= LIM["time"])
    sk_drag.append(2 * np.pi * r["F"] * r["par"] / vt)
    print(f"  {r['par']:g}: {vt:.5f}, {vt_pred:.5f} ({vt / vt_pred:.3f}); {tau:.1f}, {tau_pred:.1f} ({tau / tau_pred:.3f})")
say("D-TERM", "HOLDS" if all(term) else "FAILS", f"{sum(term)} of {len(term)} rates within {LIM['term']:.0%}")
say("D-TIME", "HOLDS" if all(tim) else "FAILS", f"{sum(tim)} of {len(tim)} rates within {LIM['time']:.0%}")
sd = float(np.mean(sk_drag))
say("LINK", "HOLDS" if abs(sd / sk_mass - 1) <= LIM["link"] else "FAILS", f"S_K from the rest state {SK:.6f}; from the drag {sd:.6f}; from the inertia {sk_mass:.6f}; drag over inertia {sd / sk_mass:.3f}")
print("\nverdicts: " + "; ".join(f"{k} {v}" for k, v in verd.items()))
