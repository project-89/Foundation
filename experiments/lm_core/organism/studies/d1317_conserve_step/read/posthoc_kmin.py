"""POST HOC, after the judge of DESIGN 11.317 (not a registered line). usage: posthoc_kmin.py OUT OLD
R-SPEED's second clause compared the smallest coupling at the coarse run's instants with the fine run's records
interpolated to them. The smallest coupling flickers as the kink crosses sites. Here: its mean and its lowest
value over the last 300 common time units in each run, which do not need matching instants."""
import json, os, sys
import numpy as np
OUT, OLD = sys.argv[1], sys.argv[2]
print("run: mean of the smallest coupling over the last 300 common units, step 0.003 and step 0.02; lowest value in that stretch, both; flicker (max - min), both")
for f in sorted(os.listdir(OUT)):
    if not f.startswith("R_PUSH") or not f.endswith(".json"):
        continue
    r, o = json.load(open(os.path.join(OUT, f))), json.load(open(os.path.join(OLD, f[2:])))
    if r["arm"] == "fix":
        continue
    t, k = np.array([q["t"] for q in r["records"]]), np.array([q["K_min"] for q in r["records"]])
    to, ko = np.array([q["t"] for q in o["records"]]), np.array([q["K_min"] for q in o["records"]])
    te = min(t[-1], to[-1])
    a, b = k[(t > te - 300) & (t <= te)], ko[(to > te - 300) & (to <= te)]
    print(f"  {f[:-5]}: {a.mean():.5f}, {b.mean():.5f}; {a.min():.5f}, {b.min():.5f}; {a.max() - a.min():.5f}, {b.max() - b.min():.5f}")
