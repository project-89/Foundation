"""d368 Part G judge (DESIGN 11.138): the gap on FRESH seeds, ARM (the chosen arm with the repaired claim bells) against the
matched control FS4RX_CBP, d352's many-cues world through d361's trace, the same seeds.
  G1 (cheaper new cues): ARM's mean new-target errors over the seeds <= 0.8 x the control's, and its errors below the
     control's on at least 7 of 8 seeds;
  G2 (the old cue kept): target 0's final accuracy >= the control's - 0.05 on at least 7 of 8;
  G3 (new cues learned): the mean final accuracy of targets 1-5 >= the control's + 0.10, on average over the seeds.
Each line stands or falls on its own; all three is the full claim.
usage: python3 judge_g.py TRACE_DIR 'SEEDS' ARM"""
import json
import math
import os
import sys

import numpy as np

tdir, seeds = sys.argv[1], [int(x) for x in sys.argv[2].split()]
n = len(seeds)
need = math.ceil(7 * n / 8)


def load(arm, s):
    d = json.load(open(os.path.join(tdir, f"{arm}_{s}.json")))
    return {"errors": sum(t["errors"] for t in d["targets"]), "t0": d["final"]["0"],
            "later": float(np.mean([d["final"][str(j)] for j in range(1, d["T"])])),
            "reached": sum(1 for t in d["targets"] if t["blocks_to_0.9"] is not None),
            "first": float(np.mean([t["curve"][1] for t in d["targets"] if t["target"] >= 2]))}


ARM = sys.argv[3]
A = {s: load(ARM, s) for s in seeds}
C = {s: load("FS4RX_CBP", s) for s in seeds}
print(f"== the gap, seeds {seeds}")
for name, X in ((ARM, A), ("FS4RX_CBP (control)", C)):
    print(f"  {name}: errors " + " ".join(f"{X[s]['errors']:4d}" for s in seeds) + "; target 0 final "
          + " ".join(f"{X[s]['t0']:.2f}" for s in seeds) + "; targets 1-5 final " + " ".join(f"{X[s]['later']:.2f}" for s in seeds)
          + "; reached 0.9 " + " ".join(str(X[s]['reached']) for s in seeds) + "; first block (t2-5) "
          + " ".join(f"{X[s]['first']:.2f}" for s in seeds))
ea, ec = np.array([A[s]["errors"] for s in seeds]), np.array([C[s]["errors"] for s in seeds])
g1 = ea.mean() <= 0.8 * ec.mean() and int(np.sum(ea < ec)) >= need
t0 = int(sum(A[s]["t0"] >= C[s]["t0"] - 0.05 for s in seeds))
g2 = t0 >= need
gain = float(np.mean([A[s]["later"] - C[s]["later"] for s in seeds]))
g3 = gain >= 0.10
print(f"    G1 mean errors {ea.mean():.1f} vs {ec.mean():.1f} (ratio {ea.mean() / ec.mean():.3f}, line 0.8); below the control on "
      f"{int(np.sum(ea < ec))}/{n} (need {need}): {'HOLDS' if g1 else 'FAILS'}")
print(f"    G2 target 0 kept (>= control - 0.05) on {t0}/{n} (need {need}): {'HOLDS' if g2 else 'FAILS'}")
print(f"    G3 targets 1-5 final, mean gain over the control {gain:+.3f} (line +0.10): {'HOLDS' if g3 else 'FAILS'}")
print("ALL CLAIMS HOLD" if g1 and g2 and g3 else "ALL CLAIMS DO NOT ALL HOLD")
