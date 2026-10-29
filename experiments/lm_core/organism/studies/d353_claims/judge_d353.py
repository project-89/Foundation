"""d353's preregistered CLAIMS (DESIGN 11.125), applied once to the fresh-seed results (seeds 421-428).

arms.txt holds two arms: the claim arm (first line; claim bells on) and the same organism without claim bells (second).
The transfer world (K = 8):
  C1 (transfer)       claim arm, "same" B held out >= 0.60 on at least 6 of 8 seeds (the line set before the run from
                      d351b's development mean 0.79 < 0.80: 0.60, else it would have been 0.70);
  C2 (A's classes)    claim arm, "same" minus "other" B held out >= 0.30 on at least 6 of 8 seeds, and the mean of
                      "other" B held out below chance (0.25);
  C3 (no harm)        claim arm, "same" A >= 0.95 and B trained >= 0.90 on at least 7 of 8 seeds;
  C4 (the context)    claim arm, "same" SHUFFLED and FROZEN B held out <= 0.40 on every seed;
  C5 (the cause)      claim arm minus the arm without, "same" B held out >= 0.20 on at least 7 of 8 seeds.
The Gate (life and controls, the same seeds):
  C6 (no harm)        claim arm: every rung R1-R5 passes on at least as many seeds as the arm without; A after B min
                      >= 0.98 or no lower than without; single hops min >= 0.85 or no lower than without; every
                      control <= 0.55.
Each claim stands or falls on its own line; all six is the full claim.
usage: python3 judge_d353.py RESULTS_DIR"""
import json
import os
import sys

import numpy as np

sys.path[:0] = [os.path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402

rdir = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
SEEDS = [421, 422, 423, 424, 425, 426, 427, 428]
CTRL_KEYS = ("frozen_A", "frozen_B", "shuffled_A", "shuffled_B", "frozen_new_rule")
names = [line.split("|", 1)[0] for line in open(os.path.join(here, "arms.txt")) if line.strip()]
claim, base = names[0], names[1]


def load(*p):
    return json.load(open(os.path.join(*p)))


T = {(a, p, s): load(rdir, "transfer", f"{a}_{p}_{s}.json") for a in (claim, base) for p in ("same", "other") for s in SEEDS}
g = lambda a, p, k: np.array([T[(a, p, s)]["eval"][k] for s in SEEDS])
same, other = g(claim, "same", "B_held"), g(claim, "other", "B_held")
A, Bt = g(claim, "same", "A"), g(claim, "same", "B_trained")
sh = np.array([T[(claim, "same", s)]["shuffled"]["B_held"] for s in SEEDS])
fr = np.array([T[(claim, "same", s)]["frozen"]["B_held"] for s in SEEDS])
base_same = g(base, "same", "B_held")
print(f"== the transfer world, K = 8, seeds {SEEDS}")
for a in (claim, base):
    for p in ("same", "other"):
        print(f"  {a} {p}: A " + " ".join(f"{x:.3f}" for x in g(a, p, "A")) + "; B trained "
              + " ".join(f"{x:.3f}" for x in g(a, p, "B_trained")) + "; B held " + " ".join(f"{x:.3f}" for x in g(a, p, "B_held")))
print("  claim arm same nulls on B held: shuffled " + " ".join(f"{x:.2f}" for x in sh) + ", frozen " + " ".join(f"{x:.2f}" for x in fr))
lines = {
    "C1 same B held >= 0.60 on >= 6/8": int(np.sum(same >= 0.60)) >= 6,
    "C2 same - other >= 0.30 on >= 6/8, mean other < 0.25": int(np.sum(same - other >= 0.30)) >= 6 and float(other.mean()) < 0.25,
    "C3 same A >= 0.95 and B trained >= 0.90 on >= 7/8": int(np.sum((A >= 0.95) & (Bt >= 0.90))) >= 7,
    "C4 same shuffled and frozen B held <= 0.40 every seed": bool(np.all(sh <= 0.40) and np.all(fr <= 0.40)),
    "C5 claim - without, same B held >= 0.20 on >= 7/8": int(np.sum(same - base_same >= 0.20)) >= 7,
}
print(f"  same - other: " + " ".join(f"{x:+.2f}" for x in same - other) + f"; mean other {other.mean():.3f}; claim - without: "
      + " ".join(f"{x:+.2f}" for x in same - base_same))


def gate_summary(name):
    R = {}
    for s in SEEDS:
        for part in ("life", "controls"):
            R[(part, s)] = load(rdir, "gate", f"{name}_R64_W64_{part}_{s}.json")
    rungs = {s: gate.seed_rungs(R, s) for s in SEEDS}
    count = {k: sum(bool(rungs[s].get(k, False)) for s in SEEDS) for k in ("R1", "R2", "R3", "R4", "R5")}
    ab = min(R[("life", s)]["A_after_B"] for s in SEEDS)
    hop = min(R[("life", s)]["chain_in_life_hop"] for s in SEEDS)
    ctrl = max(R[("controls", s)][k] for s in SEEDS for k in CTRL_KEYS)
    return count, ab, hop, ctrl


print("== the Gate, the same seeds")
c1, ab1, hop1, ctrl1 = gate_summary(claim)
c0, ab0, hop0, ctrl0 = gate_summary(base)
for nm, (c, ab, hop, ctrl) in ((claim, (c1, ab1, hop1, ctrl1)), (base, (c0, ab0, hop0, ctrl0))):
    print(f"  {nm}: R1-R5 {[c[k] for k in ('R1', 'R2', 'R3', 'R4', 'R5')]}/8, A after B min {ab:.3f}, hops min {hop:.3f}, "
          f"largest control {ctrl:.3f}")
lines["C6 Gate no harm"] = (all(c1[k] >= c0[k] for k in c1) and (ab1 >= 0.98 or ab1 >= ab0)
                            and (hop1 >= 0.85 or hop1 >= hop0) and ctrl1 <= 0.55)
for k, v in lines.items():
    print(f"    {k}: {'HOLDS' if v else 'FAILS'}")
print(f"ALL CLAIMS {'HOLD' if all(lines.values()) else 'DO NOT ALL HOLD'}")
