"""d365 readings (DESIGN 11.136; development, no claim): the old cue under born open (CBP_O) and born open with first
sure (CBP_OS), each against the baseline FS4RX_CBP run on the same 8 development seeds (109-116), d352's many-cues
world through d361's trace. Reported per arm: new-target errors and their ratio to the baseline, target 0's final
accuracy and its paired difference from the baseline (mean, range, seeds losing more than 0.05), the targets 1-5 final
mean, and the new targets reaching 0.9.
The reading written before the run: CBP_OS's old-cue cost is no larger than the baseline's own drift if its mean
paired target-0 difference is at least -0.03 AND at most 2 of 8 seeds lose more than 0.05.
usage: python3 judge_d365.py TRACE_DIR"""
import json
import os
import sys

import numpy as np

tdir = sys.argv[1]
SEEDS = list(range(109, 117))


def load(arm, s):
    d = json.load(open(os.path.join(tdir, f"{arm}_{s}.json")))
    return {"errors": sum(t["errors"] for t in d["targets"]), "t0": d["final"]["0"],
            "later": float(np.mean([d["final"][str(j)] for j in range(1, d["T"])])),
            "reached": sum(1 for t in d["targets"] if t["blocks_to_0.9"] is not None)}


base = {s: load("FS4RX_CBP", s) for s in SEEDS}
print("== FS4RX_CBP (baseline): errors " + " ".join(str(base[s]["errors"]) for s in SEEDS) + "; target 0 final "
      + " ".join(f"{base[s]['t0']:.2f}" for s in SEEDS) + f" (mean {np.mean([base[s]['t0'] for s in SEEDS]):.3f}); "
      "targets 1-5 final " + " ".join(f"{base[s]['later']:.2f}" for s in SEEDS) + "; reached 0.9 "
      + " ".join(str(base[s]["reached"]) for s in SEEDS))
for arm in ("CBP_O", "CBP_OS"):
    A = {s: load(arm, s) for s in SEEDS}
    ratio = np.array([A[s]["errors"] / base[s]["errors"] for s in SEEDS])
    dt0 = np.array([A[s]["t0"] - base[s]["t0"] for s in SEEDS])
    dl = np.array([A[s]["later"] - base[s]["later"] for s in SEEDS])
    print(f"== {arm}: errors " + " ".join(str(A[s]["errors"]) for s in SEEDS) + "; ratio " + " ".join(f"{x:.2f}" for x in ratio)
          + f" (mean {ratio.mean():.2f}); reached 0.9 " + " ".join(str(A[s]["reached"]) for s in SEEDS))
    print("    target 0 final " + " ".join(f"{A[s]['t0']:.2f}" for s in SEEDS) + f"; paired difference mean {dt0.mean():+.3f} "
          f"(range {dt0.min():+.2f} to {dt0.max():+.2f}); seeds losing more than 0.05: {int(np.sum(dt0 < -0.05))}/8")
    print(f"    targets 1-5 final, paired difference mean {dl.mean():+.3f} (range {dl.min():+.2f} to {dl.max():+.2f})")
    if arm == "CBP_OS":
        ok = dt0.mean() >= -0.03 and int(np.sum(dt0 < -0.05)) <= 2
        print(f"    the reading: CBP_OS's old-cue cost {'is no larger than the baseline drift' if ok else 'is REAL'} "
              f"(mean {dt0.mean():+.3f} vs -0.03; losing seeds {int(np.sum(dt0 < -0.05))} vs 2)")
