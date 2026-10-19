"""d179n summary: capacity noise realizations per arm and seed (k = 0 original, k = 1, 2 replicates), per-seed mean and
SD, the arm's mean over seeds with its standard error, paired differences against V4, and the distinct-owned-cues
covariate. Run from anywhere."""
import json, os
import numpy as np
DEV = "/Users/parzival/workspace/foundation-v08/experiments/lm_core/nursery_gate_v0/v09/artifacts/v014_dev"
ARMS = {
    "V4": [lambda s: f"{'d173_drivehop_twin' if s < 105 else 'd174_drivehop_fresh'}/DriveIndexHopTwinU3_capacity_{s}.json",
           lambda s: f"d179_noise/DriveIndexHopNoise1U3_capacity_{s}.json", lambda s: f"d179_noise/DriveIndexHopNoise2U3_capacity_{s}.json"],
    "d178": [lambda s: f"d178_physcommit_sup/PhysCommitSupU3_capacity_{s}.json",
             lambda s: f"d179_noise/PhysCommitSupNoise1U3_capacity_{s}.json", lambda s: f"d179_noise/PhysCommitSupNoise2U3_capacity_{s}.json"],
    "d182b": [lambda s: f"d182b_regref/RegRefV4_capacity_{s}.json",
              lambda s: f"d179_noise/RegRefNoise1V4_capacity_{s}.json", lambda s: f"d179_noise/RegRefNoise2V4_capacity_{s}.json"],
    "d183": [lambda s: f"d183_hebb_store/HebbRefitV4_capacity_{s}.json"],
    "d186": [lambda s: f"d186_streak_protect/StreakProtectV4_capacity_{s}.json",
             lambda s: f"d179_noise/StreakProtectNoise1V4_capacity_{s}.json", lambda s: f"d179_noise/StreakProtectNoise2V4_capacity_{s}.json"],
    "d180": [lambda s: f"d180_physcommit_topup/PhysCommitTopUpU3_capacity_{s}.json"],
    "d186b": [lambda s: f"d186b_weakest/WeakestRecycleV4_capacity_{s}.json"],
    "d187": [lambda s: f"d187_topup_streak/TopUpStreakProtectU3_capacity_{s}.json"],
    "d187b": [lambda s: f"d187b_topup_weakest/TopUpWeakestRecycleU3_capacity_{s}.json"],
    "ctl900": [lambda s: f"d177c_jolt/DriveIndexHopJoltU3_capacity_{s}.json"],
}
SEEDS = range(101, 109)


def load(p):
    p = os.path.join(DEV, p)
    if not os.path.exists(p):
        return None
    r = json.load(open(p))["result"]
    return r["A_after"], len(set(v for v in r["owners"].values() if v >= 0))


data = {a: {s: [x for x in (load(f(s)) for f in fs) if x is not None] for s in SEEDS} for a, fs in ARMS.items()}
print("| arm | " + " | ".join(str(s) for s in SEEDS) + " | mean of seed means (SE) | mean within-seed SD |")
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
    full = len(means) == len(SEEDS)
    m = f"{np.mean(means):.3f} ({np.std(means, ddof=1) / np.sqrt(len(means)):.3f})" if full else f"({len(means)}/8 seeds)"
    print(f"| {a} | " + " | ".join(cells) + f" | {m} | {np.mean(sds):.3f} |" if sds else f"| {a} | " + " | ".join(cells) + f" | {m} | – |")
print()
for a in ARMS:
    if a == "V4":
        continue
    d = [np.mean([x[0] for x in data[a][s]]) - np.mean([x[0] for x in data["V4"][s]]) for s in SEEDS if data[a][s] and data["V4"][s]]
    if len(d) >= 2:
        print(f"{a} - V4 per seed (means over available realizations): {np.round(d, 3).tolist()}; mean {np.mean(d):+.3f} ± {np.std(d, ddof=1) / np.sqrt(len(d)):.3f} (n {len(d)})")
pts = [(x[0], x[1]) for a in ARMS for s in SEEDS for x in data[a][s]]
A, n = np.array(pts).T
fit = np.polyfit(n, A, 1)
print(f"\nall runs: corr(A24, distinct owned cues) {np.corrcoef(A, n)[0, 1]:.2f}; slope {fit[0]:.4f} per owned cue (n runs {len(A)})")
for a in ARMS:
    v = [(x[0] - np.polyval(fit, x[1])) for s in SEEDS for x in data[a][s]]
    if v:
        print(f"  {a}: mean residual after the owned-cue covariate {np.mean(v):+.3f} (n {len(v)})")
