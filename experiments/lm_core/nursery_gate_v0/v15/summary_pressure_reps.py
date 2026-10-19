"""Pressure (R3 stress) noise realizations per arm and seed (k = 0 original, k = 1, 2 replicates): maintenance-on A kept
per run, per-seed means, the arm's mean over seeds (SE), and paired differences against V4. Run from anywhere."""
import json, os
import numpy as np
DEV = "/Users/parzival/workspace/foundation-v08/experiments/lm_core/nursery_gate_v0/v09/artifacts/v014_dev"
ARMS = {
    "V4": [lambda s: f"{'d173_drivehop_twin' if s < 105 else 'd174_drivehop_fresh'}/DriveIndexHopTwinU3_pressure_{s}.json",
           lambda s: f"d179_noise/DriveIndexHopNoise1U3_pressure_{s}.json", lambda s: f"d179_noise/DriveIndexHopNoise2U3_pressure_{s}.json"],
    "d186": [lambda s: f"d186_streak_protect/StreakProtectV4_pressure_{s}.json",
             lambda s: f"d179_noise/StreakProtectNoise1V4_pressure_{s}.json", lambda s: f"d179_noise/StreakProtectNoise2V4_pressure_{s}.json"],
    "d187b": [lambda s: f"d187b_topup_weakest/TopUpWeakestRecycleU3_pressure_{s}.json",
              lambda s: f"d179_noise/TopUpWeakestRecycleNoise1U3_pressure_{s}.json",
              lambda s: f"d179_noise/TopUpWeakestRecycleNoise2U3_pressure_{s}.json"],
}
SEEDS = range(101, 109)


def load(p):
    p = os.path.join(DEV, p)
    if not os.path.exists(p):
        return None
    r = json.load(open(p))["result"]
    return r["maint_A_kept"], r["nomaint_A_kept"], r["maint_B"]


data = {a: {s: [x for x in (load(f(s)) for f in fs) if x is not None] for s in SEEDS} for a, fs in ARMS.items()}
print("| arm | " + " | ".join(str(s) for s in SEEDS) + " | mean of seed means (SE) | within-seed SD |")
print("|---|" + "---|" * (len(SEEDS) + 2))
for a in ARMS:
    cells, means, sds = [], [], []
    for s in SEEDS:
        v = [x[0] for x in data[a][s]]
        cells.append("/".join(f"{x:.3f}" for x in v) if v else "–")
        if v:
            means.append(np.mean(v))
        if len(v) > 1:
            sds.append(np.std(v, ddof=1))
    se = np.std(means, ddof=1) / np.sqrt(len(means)) if len(means) > 1 else float("nan")
    print(f"| {a} | " + " | ".join(cells) + f" | {np.mean(means):.3f} ({se:.3f}) n={len(means)} | {np.mean(sds) if sds else float('nan'):.3f} |")
print()
for a in ARMS:
    if a == "V4":
        continue
    pairs = [(s, np.mean([x[0] for x in data[a][s]]) - np.mean([x[0] for x in data["V4"][s]]), len(data[a][s])) for s in SEEDS if data[a][s] and data["V4"][s]]
    d = [p[1] for p in pairs]
    if len(d) >= 2:
        print(f"{a} - V4 maint A kept per seed: {[(p[0], round(p[1], 3), p[2]) for p in pairs]}; mean {np.mean(d):+.3f} ± {np.std(d, ddof=1) / np.sqrt(len(d)):.3f} (n {len(d)})")
