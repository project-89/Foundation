#!/usr/bin/env python3
"""D6 analysis (dev): each churn arm vs the D5 fixed16 baseline (same seeds, same harness), paired by seed.
Regression: arm none / bandit / 101 must reproduce fixed16 exactly."""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "artifacts", "dev")
KEYS = ("A12", "A24", "A_after_A", "B_after_B", "A_after_B")


def val(r):
    return {k: (v.get("after") if isinstance(v, dict) and "after" in v else v) for k, v in r["out"].items() if k in KEYS}


base = {}
for r in json.load(open(os.path.join(D, "probe_d5_structural.json"))):
    if r["arm"] == "fixed16":
        base.setdefault(r["seed"], {}).update(val(r))
        base[r["seed"]]["recycled_" + r["suite"]] = r["recycled"]
rows = json.load(open(os.path.join(D, "probe_d6_churn.json")))
for r in rows:
    if r["arm"] == "none":
        got, ref = val(r), base[r["seed"]]
        print("REGRESSION", "EXACT" if all(abs(got[k] - ref[k]) < 1e-12 for k in got) else "MISMATCH", got)
arms = sorted({r["arm"] for r in rows} - {"none"})
print(f"{'arm':11s} " + " ".join(f"{k:>16s}" for k in KEYS))
print(f"{'fixed16':11s} " + " ".join(f"{np.mean([base[s][k] for s in base]):16.3f}" for k in KEYS))
for a in arms:
    res = {}
    for r in rows:
        if r["arm"] == a:
            res.setdefault(r["seed"], {}).update(val(r))
    cells = []
    for k in KEYS:
        d = [res[s][k] - base[s][k] for s in res if k in res[s] and s in base]
        m = np.mean([res[s][k] for s in res if k in res[s]]) if d else float("nan")
        cells.append(f"{m:6.3f} ({np.mean(d):+.3f},{sum(x > 0 for x in d)}/{len(d)})" if d else f"{'-':>16s}")
    print(f"{a:11s} " + " ".join(f"{c:>16s}" for c in cells))
print("\nchurn (per learner; ladder = [A12, A24]):")
for r in sorted(rows, key=lambda r: (r["arm"], r["suite"], r["seed"])):
    print(r["arm"], r["suite"], r["seed"], [{k: c[k] for k in ("recycled", "committed", "deferred", "refused_evict",
                                                               "pend_carve", "pend_carve_true", "organ_conf_defer",
                                                               "archive_reg_minus1")} for c in r["churn"]])
