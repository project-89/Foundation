"""d182b vs V4 on capacity: per arm, means over all available runs (V4 k = 0, 1, 2; d182b k = 0, 1, 2) of A24,
registers-only, store-only, committed registers and distinct owned cues; per-seed paired differences of A24."""
import json, os
import numpy as np
DEV = "/Users/parzival/workspace/foundation-v08/experiments/lm_core/nursery_gate_v0/v09/artifacts/v014_dev"
ARMS = {"V4": [lambda s: f"{'d173_drivehop_twin' if s < 105 else 'd174_drivehop_fresh'}/DriveIndexHopTwinU3_capacity_{s}.json",
               lambda s: f"d179_noise/DriveIndexHopNoise1U3_capacity_{s}.json", lambda s: f"d179_noise/DriveIndexHopNoise2U3_capacity_{s}.json"],
        "d182b": [lambda s: f"d182b_regref/RegRefV4_capacity_{s}.json", lambda s: f"d179_noise/RegRefNoise1V4_capacity_{s}.json",
                  lambda s: f"d179_noise/RegRefNoise2V4_capacity_{s}.json"]}
rows = {a: [] for a in ARMS}
per = {a: {} for a in ARMS}
for a, fs in ARMS.items():
    for s in range(101, 109):
        for f in fs:
            p = os.path.join(DEV, f(s))
            if os.path.exists(p):
                r = json.load(open(p))["result"]
                own = {v for v in r["owners"].values() if v >= 0}
                rows[a].append((r["A_after"], r["registers_only"], r["slow_store_only"], r["n_committed"], len(own)))
                per[a].setdefault(s, []).append(r["A_after"])
for a in ARMS:
    X = np.array(rows[a])
    if len(X):
        print(f"{a:6s} runs {len(X):2d}: A24 {X[:, 0].mean():.3f}  registers-only {X[:, 1].mean():.3f}  store-only {X[:, 2].mean():.3f}  "
              f"committed {X[:, 3].mean():.1f}  owned cues {X[:, 4].mean():.1f}")
d = [np.mean(per["d182b"][s]) - np.mean(per["V4"][s]) for s in range(101, 109) if s in per["d182b"] and s in per["V4"]]
print("d182b - V4 per seed:", np.round(d, 3).tolist(), f"mean {np.mean(d):+.3f} ± {np.std(d, ddof=1) / np.sqrt(len(d)):.3f} (n {len(d)})" if len(d) > 1 else "")
