"""d354's preregistered rule (DESIGN 11.126): transfer at scale (K = 16 and 32), development.

arms.txt: the claim-bell arm (first) and the same organism without (second). Per K, seeds 105-108:
  X1 (transfer at scale)  claim arm, "same" B held out >= 0.70 on at least 3 of 4;
  X2 (the cause)          claim arm minus without, "same" B held out >= 0.30 on at least 3 of 4;
  X3 (A's classes)        claim arm, "same" minus "other" B held out >= 0.40 on at least 3 of 4;
  X4 (no harm)            claim arm, "same" A >= 0.90 and B trained >= 0.85 on at least 3 of 4.
Reported: everything per seed, and the nulls.
usage: python3 judge_d354.py RESULTS_DIR"""
import json
import os
import sys

import numpy as np

rdir = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
names = [line.split("|", 1)[0] for line in open(os.path.join(here, "arms.txt")) if line.strip()]
claim, base = names[0], names[1]
SEEDS = [105, 106, 107, 108]
for K in (16, 32):
    try:
        T = {(a, p, s): json.load(open(os.path.join(rdir, f"{a}_K{K}_{p}_{s}.json")))
             for a in (claim, base) for p in ("same", "other") for s in SEEDS}
    except FileNotFoundError as e:
        print(f"== K = {K}: missing {e}")
        continue
    g = lambda a, p, k: np.array([T[(a, p, s)]["eval"][k] for s in SEEDS])
    print(f"== K = {K}")
    for a in (claim, base):
        for p in ("same", "other"):
            print(f"  {a} {p}: A " + " ".join(f"{x:.3f}" for x in g(a, p, "A")) + "; B trained "
                  + " ".join(f"{x:.3f}" for x in g(a, p, "B_trained")) + "; B held " + " ".join(f"{x:.3f}" for x in g(a, p, "B_held"))
                  + "; nulls " + " ".join(f"{T[(a, p, s)]['shuffled']['B_held']:.2f}/{T[(a, p, s)]['frozen']['B_held']:.2f}" for s in SEEDS))
    same, other, bs = g(claim, "same", "B_held"), g(claim, "other", "B_held"), g(base, "same", "B_held")
    A, Bt = g(claim, "same", "A"), g(claim, "same", "B_trained")
    lines = {"X1 same B held >= 0.70 on >= 3/4": int(np.sum(same >= 0.70)) >= 3,
             "X2 claim - without >= 0.30 on >= 3/4": int(np.sum(same - bs >= 0.30)) >= 3,
             "X3 same - other >= 0.40 on >= 3/4": int(np.sum(same - other >= 0.40)) >= 3,
             "X4 A >= 0.90 and B trained >= 0.85 on >= 3/4": int(np.sum((A >= 0.90) & (Bt >= 0.85))) >= 3}
    for k, v in lines.items():
        print(f"    {k}: {'yes' if v else 'NO'}")
