"""Suite means for U3, V4, d176-d178, d180, d182b, d183, d186, d186b, d187 on dev seeds 101-104, fresh seeds 105-108 and all 8 (markdown table).
argv: [arms ...] (default U3 V4 d177 d178)"""
import json, os, sys  # noqa: E401
import numpy as np
NG = "/Users/parzival/workspace/foundation-v08/experiments/lm_core/nursery_gate_v0"
DEV = os.path.join(NG, "v09", "artifacts", "v014_dev")
sys.path.insert(0, os.path.join(NG, "v15"))
from score_dev import r5  # noqa: E402

CAPT = ("capacity", "similar14", "pressure", "bandit")
ARMS = {
    "U3": lambda s, sd: ("d166_u3_lean" if sd < 105 else "d174_u3_fresh", "CaptureU3L" if s in CAPT else "NurseryV015U3"),
    "V4": lambda s, sd: ("d173_drivehop_twin" if sd < 105 else "d174_drivehop_fresh", "DriveIndexHopTwinU3"),
    "d176": lambda s, sd: ("d176_physcommit_learn", "PhysCommitLearnU3"),
    "d177": lambda s, sd: ("d177_physcommit_out", "PhysCommitLearnU3b"),
    "d178": lambda s, sd: ("d178_physcommit_sup", "PhysCommitSupU3"),
    "d180": lambda s, sd: ("d180_physcommit_topup", "PhysCommitTopUpU3"),
    "d182b": lambda s, sd: ("d182b_regref", "RegRefV4"),
    "d183": lambda s, sd: ("d183_hebb_store", "HebbRefitV4"),
    "d186": lambda s, sd: ("d186_streak_protect", "StreakProtectV4"),
    "d186b": lambda s, sd: ("d186b_weakest", "WeakestRecycleV4"),
    "d187": lambda s, sd: ("d187_topup_streak", "TopUpStreakProtectU3"),
    "d187b": lambda s, sd: ("d187b_topup_weakest", "TopUpWeakestRecycleU3"),
}


def load(arm, suite, sd):
    t, c = ARMS[arm](suite, sd)
    p = os.path.join(DEV, t, f"{c}_{suite}_{sd}.json")
    return json.load(open(p))["result"] if os.path.exists(p) else None


def kept(d):
    g = d["A_after_A"] - d["A_pre"]
    return (d["A_after_S"] - d["A_pre"]) / g if g > 0 else np.nan


METRICS = [
    ("R5 pass", "bandit", lambda d: float(r5(d)[0]), "count"),
    ("R5_SLEEP pass", "bandit", lambda d: float(r5(d)[1]), "count"),
    ("bandit A / B", "bandit", lambda d: (d["A_after_B_pooled"], d["B_after_B_pooled"]), "pair"),
    ("pressure maint A kept / maint B", "pressure", lambda d: (d["maint_A_kept"], d["maint_B"]), "pair"),
    ("capacity A24 (worst)", "capacity", lambda d: d["A_after"], "worst"),
    ("near-copy A kept / S", "similar14", lambda d: (kept(d), d["S_after_S"]), "pair"),
    ("composed A final kept", "composed", lambda d: d["A_final_kept"], "mean"),
    ("G1 / G2 held-out", None, None, "g"),
    ("chain x -> a", "chain", lambda d: d["CHAIN"]["chained_x_to_a"], "mean"),
]


def cell(arm, name, suite, fn, kind, seeds):
    if kind == "g":
        a = [load(arm, "G1", s) for s in seeds]
        b = [load(arm, "G2", s) for s in seeds]
        if not all(a) or not all(b):
            return f"({sum(map(bool, a))}+{sum(map(bool, b))}/{2 * len(seeds)})"
        return f"{np.mean([x['test_after'] for x in a]):.3f} / {np.mean([x['test_after'] for x in b]):.3f}"
    ds = [load(arm, suite, s) for s in seeds]
    if not all(ds):
        return f"({sum(map(bool, ds))}/{len(seeds)})"
    vals = [fn(d) for d in ds]
    if kind == "count":
        return f"{int(sum(vals))}/{len(seeds)}"
    if kind == "pair":
        a, b = zip(*vals)
        return f"{np.nanmean(a):.3f} / {np.nanmean(b):.3f}"
    if kind == "worst":
        return f"{np.mean(vals):.3f} ({np.min(vals):.3f})"
    return f"{np.mean(vals):.3f}"


arms = sys.argv[1:] or ["U3", "V4", "d177", "d178"]
for label, seeds in (("dev seeds 101-104", range(101, 105)), ("fresh seeds 105-108", range(105, 109)),
                     ("all 8 seeds", range(101, 109))):
    print(f"\n### {label}\n")
    print("| suite | " + " | ".join(arms) + " |")
    print("|---|" + "---|" * len(arms))
    for name, suite, fn, kind in METRICS:
        print(f"| {name} | " + " | ".join(cell(a, name, suite, fn, kind, list(seeds)) for a in arms) + " |")
