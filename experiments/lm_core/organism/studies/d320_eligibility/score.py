"""Score d320 context-world runs: targets per seed, nulls, splits, crossings, memories per target cue.
usage: python3 score.py RESULTS_DIR ARM [ARM ...]"""
import json
import os
import sys

import numpy as np

d = sys.argv[1]
for arm in sys.argv[2:]:
    files = sorted(f for f in os.listdir(d) if f.startswith(arm + "_") and f.endswith(".json")
                   and f[len(arm) + 1:-5].isdigit())
    rows = []
    for f in files:
        r = json.load(open(os.path.join(d, f)))
        cr = r.get("crossings", [])
        per = {}
        for t, m, o in cr:
            per[m] = per.get(m, 0) + 1
        rows.append((r["seed"], r["eval"]["target"], r["eval"]["context"], r.get("shuffled", {}).get("target"),
                     r.get("frozen", {}).get("target"), r["splits"], len(cr), max(per.values()) if per else 0,
                     len(r["registers"]["2"]) + len(r["registers"]["3"]), r["eval"]["by_combo"],
                     r["training"]["target"], r.get("depressions", 0)))
    if not rows:
        continue
    t = np.array([x[1] for x in rows])
    print(f"== {arm}: targets mean {t.mean():.3f}, >=0.85 on {np.sum(t >= 0.85)}/{len(t)}, min {t.min():.3f}; "
          f"nulls mean {np.mean([x[3] for x in rows] + [x[4] for x in rows]):.3f}")
    for x in rows:
        combos = " ".join(f"{k}:{v:.2f}" for k, v in x[9].items())
        print(f"  {x[0]}: targets {x[1]:.3f} ctx {x[2]:.2f} shuf {x[3]:.2f} frz {x[4]:.2f} | splits {x[5]} "
              f"crossings {x[6]} (max/memory {x[7]}) X/Y memories {x[8]} | {combos} | train {x[10]:.2f} dep {x[11]}")
