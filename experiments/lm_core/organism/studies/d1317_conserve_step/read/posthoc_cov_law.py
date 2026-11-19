"""POST HOC, after the review of DESIGN 11.316 and 11.320 (not a registered line). usage: posthoc_cov_law.py OUT17 OUT15
The adversary's point: S-FREE judged the covariant law at ONE momentum. Here, for every harmonic run of FIX and
COV0, the speed against the relativistic law v = (P/M)/sqrt(1 + (P/M)^2) (M the arm's lattice inertia) at a
ladder of momenta up to the end of the run, and the steepest bond at the end of the SPACE0 runs against the
bond's point of greatest pull, sqrt(2/3) (harmonic alignment)."""
import json, os, sys
import numpy as np
OUT17, OUT15 = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
P15 = json.load(open(os.path.join(HERE, "..", "..", "d1315_conserve1d", "pred.json")))
PN = json.load(open(os.path.join(HERE, "..", "pred_new.json")))
def series(r, w=20.0):
    t = np.array([q["t"] for q in r["records"]]); x = np.array([q["x"] for q in r["records"]]); P = np.array([q["P"] for q in r["records"]])
    k = np.where((t >= t[0] + w) & (t <= t[-1] - w))[0]
    return (np.interp(t[k] + w, t, x) - np.interp(t[k] - w, t, x)) / (2 * w), P[k]
print("harmonic alignment: speed minus the relativistic law at P/M = 0.5, 1.0, 1.5, 2.0, 2.5, 3.0 and at the end of the run (P/M there)")
cells = [("h 0.04", "R_PUSH_har_a_", P15["cells"]["har_a"]), ("h 1/64", "R_PUSH_har_b_", P15["cells"]["har_b"]),
         ("h 0.01", "NEW_har_h010_", PN["0.01"]), ("h 0.025", "NEW_har_h025_", PN["0.025"]), ("h 0.06", "NEW_har_h060_", PN["0.06"])]
for tag, pre, c in cells:
    for arm, M in (("fix", c["fix"]["S_theta"]), ("cov0", c["learn"]["M_cov"])):
        f = os.path.join(OUT17, pre + arm + ".json")
        if not os.path.exists(f):
            continue
        v, P = series(json.load(open(f)))
        law = lambda p: (p / M) / np.sqrt(1 + (p / M) ** 2)
        out = []
        for pm in (0.5, 1.0, 1.5, 2.0, 2.5, 3.0):
            out.append(f"{float(np.interp(pm * M, P, v)) - law(pm * M):+.4f}" if P.max() >= pm * M else "  -   ")
        out.append(f"{v[-1] - law(P[-1]):+.4f} ({P[-1] / M:.2f}; speed {v[-1]:.4f})")
        print(f"  {tag} {arm:5s}: " + " ".join(out))
print("\nSPACE0, harmonic: steepest bond over the last 200 units (mean of the stored record, and its largest value); the bond's point of greatest pull is 0.8165")
for tag, name in (("h 0.04", "R_PUSH_har_a_space0"), ("h 1/64", "R_PUSH_har_b_space0"), ("h 0.01", "NEW_har_h010_space0"), ("h 0.025", "NEW_har_h025_space0"), ("h 0.06", "NEW_har_h060_space0")):
    r = json.load(open(os.path.join(OUT17, name + ".json")))
    t = np.array([q["t"] for q in r["records"]]); d = np.array([q["D_max"] for q in r["records"]])
    m = t > t[-1] - 200
    print(f"  {tag}: {d[m].mean():.4f}, {d[m].max():.4f}")
