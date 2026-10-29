"""d359's choice (DESIGN 11.131), applied once to d359's results; writes chosen_d359.json here.
An arm QUALIFIES if 11.118's E1-E8 hold (judge_d346.py's chosen.json lists the qualifiers). The CHOSEN arm: among the
qualifiers that also meet d353's C1-C6 in Part C (its judge prints ALL CLAIMS HOLD), the highest K = 32 mean target;
within 0.01, the fewer registers in use at K = 32 (mean over seeds). If no qualifier meets C1-C6, the highest-K = 32
qualifier is chosen for stage 2 alone ("shared": false) and the shared-context claims wait.
Part C's verdict is read from C.log and judge.out: in d359 the judge's copy (one folder deeper than its original) failed
on its import path, and it was rerun unchanged with PYTHONPATH set; judge.out holds that output.
usage: python3 choose_d359.py D359_DIR"""
import json
import os
import sys

import numpy as np

d = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
E = json.load(open(os.path.join(d, "results_E", "chosen.json")))
arms = {line.split("|", 1)[0]: line.split("|", 1)[1].strip() for line in open(os.path.join(d, "arms_E.txt")) if line.strip()}
rows = []
for arm in E.get("qualifiers", []):
    k32 = [json.load(open(os.path.join(d, "results_E", "kworld", f"{arm}_K32_{s}.json"))) for s in (105, 106, 107, 108)]
    log = "".join(open(p).read() for p in (os.path.join(d, f"C_{arm}", n) for n in ("C.log", "judge.out"))
                  if os.path.exists(p))
    rows.append({"arm": arm, "k32_mean": float(np.mean([r["eval"]["target"] for r in k32])),
                 "in_use_mean": float(np.mean([r["in_use"] for r in k32])),
                 "shared": "ALL CLAIMS HOLD" in log and "DO NOT ALL HOLD" not in log})
for r in rows:
    print(f"{r['arm']}: E1-E8 hold; K = 32 mean {r['k32_mean']:.3f}, in use {r['in_use_mean']:.1f}; C1-C6 "
          f"{'hold' if r['shared'] else 'do not all hold'}")
pool = [r for r in rows if r["shared"]] or rows
out = {"chosen": None, "shared": False, "qualifiers": [r["arm"] for r in rows]}
if pool:
    best = max(r["k32_mean"] for r in pool)
    pick = min([r for r in pool if r["k32_mean"] >= best - 0.01], key=lambda r: r["in_use_mean"])
    out.update(chosen=pick["arm"], shared=pick["shared"], k32_mean=pick["k32_mean"], in_use_mean=pick["in_use_mean"],
               extra=json.loads("{" + arms[pick["arm"]] + "}"))
print(f"chosen: {out['chosen']} (shared-context claims {'run' if out['shared'] else 'wait'})" if out["chosen"]
      else "no arm qualifies: d360 does not run")
json.dump(out, open(os.path.join(here, "chosen_d359.json"), "w"), indent=1)
