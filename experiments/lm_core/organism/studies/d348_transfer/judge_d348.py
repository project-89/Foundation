"""d348's preregistered rule (DESIGN 11.120), applied once to the baseline results.

For each arm (FG, FS9R), K = 8, seeds 105-108:
  T1  no transfer today: "same" B held out <= 0.40 on every seed (chance 0.25).
  T2  the control: "other" B held out <= 0.40 on every seed.
  T3  the test can speak: "same" A >= 0.85 and B trained >= 0.85 on at least 3 of 4 seeds.
  T4  B trained uses the context: "same" SHUFFLED and FROZEN B trained <= 0.40 on every seed where B trained >= 0.85.
Reported, no rule: the mean of ("same" - "other") B held out; B held out per class; registers answering B held out.
usage: python3 judge_d348.py RESULTS_DIR"""
import json
import os
import sys

import numpy as np

rdir = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
arms = [line.split("|", 1)[0] for line in open(os.path.join(here, "arms.txt")) if line.strip()]
SEEDS = [105, 106, 107, 108]
for arm in arms:
    R = {(p, s): json.load(open(os.path.join(rdir, f"{arm}_{p}_{s}.json"))) for p in ("same", "other") for s in SEEDS}
    g = lambda p, k: np.array([R[(p, s)]["eval"][k] for s in SEEDS])
    held_s, held_o, a, bt = g("same", "B_held"), g("other", "B_held"), g("same", "A"), g("same", "B_trained")
    sh = np.array([R[("same", s)]["shuffled"]["B_trained"] for s in SEEDS])
    fr = np.array([R[("same", s)]["frozen"]["B_trained"] for s in SEEDS])
    good = bt >= 0.85
    lines = {
        "T1 same B held <= 0.40 every seed": bool(np.all(held_s <= 0.40)),
        "T2 other B held <= 0.40 every seed": bool(np.all(held_o <= 0.40)),
        "T3 same A and B trained >= 0.85 on >= 3/4": int(np.sum((a >= 0.85) & good)) >= 3,
        "T4 shuffled and frozen B trained <= 0.40 where B trained >= 0.85": bool(np.all((sh[good] <= 0.40) & (fr[good] <= 0.40))),
    }
    print(f"== {arm}")
    for p in ("same", "other"):
        print(f"  {p}: A " + " ".join(f"{x:.3f}" for x in g(p, "A")) + "; B trained " + " ".join(f"{x:.3f}" for x in g(p, "B_trained"))
              + "; B held " + " ".join(f"{x:.3f}" for x in g(p, "B_held")) + "; context " + " ".join(f"{x:.3f}" for x in g(p, "context")))
    print(f"  same - other, B held: mean {np.mean(held_s - held_o):+.3f}; nulls on B trained: shuffled "
          + " ".join(f"{x:.2f}" for x in sh) + ", frozen " + " ".join(f"{x:.2f}" for x in fr))
    for s in SEEDS:
        r = R[("same", s)]
        K = r["K"]
        per_class = [np.mean([r["eval"]["by_combo"][f"{c}_{K + 1}"] for c in r["held_b"] if c % 4 == q]) for q in range(4)]
        print(f"    seed {s} same: B held by class " + " ".join(f"{x:.2f}" for x in per_class)
              + f"; registers answering B held {r['registers']['B_held']}, B trained {r['registers']['B_trained']}; in use {r['in_use']}")
    for k, v in lines.items():
        print(f"    {k}: {'yes' if v else 'NO'}")
