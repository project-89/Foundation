"""11.321 judge, written BEFORE any run of this study; run ONCE. usage: judge_torque.py OUT OUT17
OUT17 = 11.317's outputs, for the two stored runs at the base torques (NEW_har_h025_space0, R_PUSH_har_b_space0).
The steady speed of a run = (place at the end less place 200 units earlier) / 200; its two halves likewise.
Lines:
  T-C0    every output exists.     T-C1  total energy kept to 1e-8 after the ramp in every run
  T-SAME  pinning 0.025: the steady speeds at torques 2e-4, 8e-4, 1.6e-3 and the stored 4e-4 all lie within 1% of
          one another, each steady (halves within 0.003); pinning 1/64: torque 6.4e-4 within 1% of the stored 3.2e-4
  T-LONG  pinning 0.025, torque 4e-4, pushed to five times the boundary momentum: no bond torn, the smallest
          coupling never below 0.5, the steady speed within 0.003 of the stored run's"""
import json
import os
import sys

import numpy as np

OUT, OUT17 = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
verd = {}


def say(line, state, text):
    verd[line] = state
    print(f"{line}: {state} ({text})")


def steady(r):
    t, x = np.array([q["t"] for q in r["records"]]), np.array([q["x"] for q in r["records"]])
    te = t[-1]
    v1 = (np.interp(te - 100, t, x) - np.interp(te - 200, t, x)) / 100.0
    v2 = (np.interp(te, t, x) - np.interp(te - 100, t, x)) / 100.0
    return 0.5 * (v1 + v2), v1, v2


jobs = [ln.split()[0] for ln in open(os.path.join(HERE, "jobs_torque.txt")) if ln.strip() and not ln.startswith("#")]
missing = [n for n in jobs if not os.path.exists(os.path.join(OUT, n + ".json"))]
say("T-C0", "HOLDS" if not missing else "FAILS", f"{len(jobs) - len(missing)} of {len(jobs)} outputs" + (": missing " + ", ".join(missing) if missing else ""))
if missing:
    sys.exit(1)
R = {n: json.load(open(os.path.join(OUT, n + ".json"))) for n in jobs}
worst = max(r["energy_drift"] or 0.0 for r in R.values())
say("T-C1", "HOLDS" if worst < 1e-8 else "FAILS", "movement of the total energy by run: " + ", ".join(f"{(r['energy_drift'] or 0):.0e}" for r in R.values()))
base25 = json.load(open(os.path.join(OUT17, "NEW_har_h025_space0.json")))
baseb = json.load(open(os.path.join(OUT17, "R_PUSH_har_b_space0.json")))
print("\nrun: torque; steady speed (its two halves); momentum fed in at the end; steepest bond and smallest coupling at the end; torn")
rows = [("stored, h 0.025", base25)] + [(n, R[n]) for n in ("T_h025_F2e-4", "T_h025_F8e-4", "T_h025_F16e-4")]
sp, st = [], []
for n, r in rows:
    v, v1, v2 = steady(r)
    sp.append(v)
    st.append(abs(v2 - v1) < 0.003 and r["torn_at"] is None)
    q = r["records"][-1]
    print(f"  {n}: {r['F']:g}; {v:.4f} ({v1:.4f}, {v2:.4f}); {q['P']:.3f}; {q['D_max']:.4f}, {q['K_min']:.4f}; {r['torn_at']}")
vb, vb1, vb2 = steady(baseb)
vn, vn1, vn2 = steady(R["T_hb_F64e-5"])
print(f"  stored, h 1/64: {baseb['F']:g}; {vb:.4f} ({vb1:.4f}, {vb2:.4f})")
print(f"  T_hb_F64e-5: {R['T_hb_F64e-5']['F']:g}; {vn:.4f} ({vn1:.4f}, {vn2:.4f}); torn {R['T_hb_F64e-5']['torn_at']}")
spread25 = (max(sp) - min(sp)) / min(sp)
okb = abs(vn / vb - 1) <= 0.01 and abs(vn2 - vn1) < 0.003 and R["T_hb_F64e-5"]["torn_at"] is None
say("T-SAME", "HOLDS" if spread25 <= 0.01 and all(st) and okb else "FAILS",
    f"pinning 0.025: speeds {', '.join(f'{v:.4f}' for v in sp)} at torques 4e-4 (stored), 2e-4, 8e-4, 1.6e-3: spread {spread25:.2%}, steady {sum(st)} of 4; "
    f"pinning 1/64: {vn:.4f} against {vb:.4f} ({vn / vb - 1:+.2%})")
rl = R["T_h025_F4e-4_long"]
vl, vl1, vl2 = steady(rl)
kmin = min(q["K_min"] for q in rl["records"])
say("T-LONG", "HOLDS" if rl["torn_at"] is None and kmin >= 0.5 and abs(vl - sp[0]) <= 0.003 else "FAILS",
    f"pushed to P = {rl['records'][-1]['P']:.2f}: steady speed {vl:.4f} ({vl1:.4f}, {vl2:.4f}) against {sp[0]:.4f}; smallest coupling seen {kmin:.4f}; "
    f"steepest bond at the end {rl['records'][-1]['D_max']:.4f}; torn {rl['torn_at']}")
print("\nverdicts: " + "; ".join(f"{k} {v}" for k, v in verd.items()))
