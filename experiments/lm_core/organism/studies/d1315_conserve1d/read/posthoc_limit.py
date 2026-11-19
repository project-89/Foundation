"""POST HOC, after the judge of DESIGN 11.315 (nothing here is a registered line). usage: posthoc_limit.py OUT
1. What a pushed kink does where its smooth branch was predicted to end: speed over the last stretches of the run,
   the momentum fed in by then, the steepest bond and the smallest coupling, and the energy the run holds beyond
   what a kink at that speed carries by the predicted curve (energy gone into waves).
2. The slow inertia read a second way: momentum over speed on the predicted curve's own scale, in windows after the
   ramp (speeds 0.12 to 0.30), to see whether the common 0.7% of cell a is the judge's first window or the chain."""
import json, os, sys
import numpy as np
OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
PRED = json.load(open(os.path.join(HERE, "..", "pred.json")))
jobs = [ln.split() for ln in open(os.path.join(HERE, "..", "jobs.txt")) if ln.strip() and not ln.startswith("#")]
print("run: speed in four late windows of 100 units (last one last); momentum fed in at the end over the momentum at the predicted end;")
print("     steepest bond and smallest coupling at the end; energy above rest at the end, and the predicted kink's at the end speed")
for j in jobs:
    n = j[0]
    if not n.startswith("PUSH_"):
        continue
    r = json.load(open(os.path.join(OUT, n + ".json")))
    rec = r["records"]
    t = np.array([q["t"] for q in rec]); x = np.array([q["x"] for q in rec]); P = np.array([q["P"] for q in rec])
    E = np.array([q["kin"] + q["bond"] + q["pin"] + q["tilt"] for q in rec])
    cell = PRED["cells"][r["family"] + ("_a" if abs(r["h"] - 0.04) < 1e-9 else "_b")]
    rows = [q for q in cell["curve"][r["arm"]] if q["exists"]]
    cv, cP, cE = np.array([q["v"] for q in rows]), np.array([q["P"] for q in rows]), np.array([q["E"] for q in rows])
    vt = cell["tear"][r["arm"]]
    te = t[-1]
    vs = [float((x[np.searchsorted(t, te - 100 * k)] - x[np.searchsorted(t, te - 100 * (k + 1))]) / 100.0) for k in (3, 2, 1, 0)]
    # the work done by the torque on the whole chain is in "tilt"; energy of kink + waves above the start:
    work = (rec[-1]["kin"] + rec[-1]["bond"] + rec[-1]["pin"]) - (rec[0]["kin"] + rec[0]["bond"] + rec[0]["pin"])
    ek = float(np.interp(vs[-1], cv, cE) - cE[0])
    Pend = float(np.interp(vt, cv, cP)) if vt and vt < 0.95 else float("nan")
    print(f"  {n}: {vs[0]:.4f} {vs[1]:.4f} {vs[2]:.4f} {vs[3]:.4f}; P/P_end {P[-1] / Pend:.2f}; steepest {rec[-1]['D_max']:.3f}, K_min {rec[-1]['K_min']:.4f}; "
          f"energy gained {work:.4f}, a kink at that speed {ek:.4f}" + (f"; predicted end {vt:.3f}" if vt and vt < 0.95 else "; no end predicted"))
print("\nslow inertia a second way: P on the predicted curve at the measured speed, over the P fed in (1 = the curve), by speed window")
for j in jobs:
    n = j[0]
    if not n.startswith("PUSH_"):
        continue
    r = json.load(open(os.path.join(OUT, n + ".json")))
    rec = r["records"]
    t = np.array([q["t"] for q in rec]); x = np.array([q["x"] for q in rec]); P = np.array([q["P"] for q in rec])
    cell = PRED["cells"][r["family"] + ("_a" if abs(r["h"] - 0.04) < 1e-9 else "_b")]
    rows = [q for q in cell["curve"][r["arm"]] if q["exists"]]
    cv, cP = np.array([q["v"] for q in rows]), np.array([q["P"] for q in rows])
    pm = {"fix": cell["fix"]["S_theta"], "space0": cell["learn"]["S_theta"], "cov0": cell["learn"]["M_cov"]}[r["arm"]]
    scale = pm / (cP[0] / cv[0])
    w = 20; k = np.arange(w, len(t) - w); v = (x[k + w] - x[k - w]) / (t[k + w] - t[k - w]); tt, PP = t[k], P[k]
    out = []
    for lo, hi in ((0.02, 0.06), (0.06, 0.10), (0.12, 0.20), (0.20, 0.30)):
        m = (v >= lo) & (v < hi)
        out.append(f"{lo:.2f}-{hi:.2f}: {float(np.mean(np.interp(v[m], cv, cP) * scale / PP[m])):.4f} (t {tt[m][0]:.0f}-{tt[m][-1]:.0f})" if m.any() else f"{lo:.2f}-{hi:.2f}: none")
    print(f"  {n}: " + "; ".join(out))
