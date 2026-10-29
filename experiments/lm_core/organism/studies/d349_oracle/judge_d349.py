"""d349's preregistered rule (DESIGN 11.121), applied once to the development results.

Part A, the transfer world (K = 8), per class_chord arm (FS9R_C05, FS9R_C10), seeds 105-108:
  O1 (sufficiency)  "same" B held out >= 0.85 on at least 3 of 4 seeds;
  O2 (the signature of carrying A's classes) "other" B held out <= 0.15 on at least 3 of 4 seeds;
  O3 (no harm)      "same" A >= 0.95 and B trained >= 0.90 on every seed, context cues >= 0.95 on every seed;
  O4 (nulls)        "same" SHUFFLED and FROZEN B trained <= 0.40 on every seed.
  The chord 0 baseline is d348's FS9R (../d348_transfer/results), printed alongside.
Part B, the K-context world (K = 32, 128 per combination), seeds 105-108:
  P1  with the chord (FS4R_C10, FS9R_C10), targets >= 0.85 on at least 3 of 4 seeds;
  P2  with the chord, memories per target <= 8 on every seed;
  reported, no rule: the first eighth of the training curve at or above 0.85, with and without the chord; registers in
  use; context cues.
usage: python3 judge_d349.py RESULTS_DIR"""
import json
import os
import sys

import numpy as np

rdir = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
SEEDS = [105, 106, 107, 108]


def load(path):
    return json.load(open(path))


print("== Part A: the transfer world, K = 8")
base = {(p, s): load(os.path.join(here, "../d348_transfer/results", f"FS9R_{p}_{s}.json")) for p in ("same", "other") for s in SEEDS}
g0 = lambda p, k: np.array([base[(p, s)]["eval"][k] for s in SEEDS])
print("  FS9R chord 0 (d348): same B held " + " ".join(f"{x:.3f}" for x in g0("same", "B_held"))
      + "; other B held " + " ".join(f"{x:.3f}" for x in g0("other", "B_held")))
for arm in ("FS9R_C05", "FS9R_C10"):
    R = {(p, s): load(os.path.join(rdir, "transfer", f"{arm}_{p}_{s}.json")) for p in ("same", "other") for s in SEEDS}
    g = lambda p, k: np.array([R[(p, s)]["eval"][k] for s in SEEDS])
    sh = np.array([R[("same", s)]["shuffled"]["B_trained"] for s in SEEDS])
    fr = np.array([R[("same", s)]["frozen"]["B_trained"] for s in SEEDS])
    lines = {
        "O1 same B held >= 0.85 on >= 3/4": int(np.sum(g("same", "B_held") >= 0.85)) >= 3,
        "O2 other B held <= 0.15 on >= 3/4": int(np.sum(g("other", "B_held") <= 0.15)) >= 3,
        "O3 same A >= 0.95, B trained >= 0.90, context >= 0.95 every seed":
            bool(np.all(g("same", "A") >= 0.95) and np.all(g("same", "B_trained") >= 0.90) and np.all(g("same", "context") >= 0.95)),
        "O4 same shuffled and frozen B trained <= 0.40 every seed": bool(np.all(sh <= 0.40) and np.all(fr <= 0.40)),
    }
    print(f"== {arm}")
    for p in ("same", "other"):
        print(f"  {p}: A " + " ".join(f"{x:.3f}" for x in g(p, "A")) + "; B trained " + " ".join(f"{x:.3f}" for x in g(p, "B_trained"))
              + "; B held " + " ".join(f"{x:.3f}" for x in g(p, "B_held")) + "; context " + " ".join(f"{x:.3f}" for x in g(p, "context")))
    print("  same nulls on B trained: shuffled " + " ".join(f"{x:.2f}" for x in sh) + ", frozen " + " ".join(f"{x:.2f}" for x in fr))
    for s in SEEDS:                              # B's learning speed: first eighth of its training trials at >= 0.9
        cur = [ok for isb, ok in R[("same", s)]["train_curve"] if isb]
        e = [np.mean(cur[k * len(cur) // 8:(k + 1) * len(cur) // 8]) for k in range(8)]
        cur0 = [ok for isb, ok in base[("same", s)]["train_curve"] if isb]
        e0 = [np.mean(cur0[k * len(cur0) // 8:(k + 1) * len(cur0) // 8]) for k in range(8)]
        print(f"    seed {s} same, B's training by eighths: chord " + " ".join(f"{x:.2f}" for x in e)
              + " | chord 0 " + " ".join(f"{x:.2f}" for x in e0))
    for k, v in lines.items():
        print(f"    {k}: {'yes' if v else 'NO'}")

print("== Part B: the K-context world, K = 32, 128 per combination")
for arm in ("FS4R_C0", "FS4R_C10", "FS9R_C0", "FS9R_C10"):
    R = {s: load(os.path.join(rdir, "k32", f"{arm}_{s}.json")) for s in SEEDS}
    t = np.array([R[s]["eval"]["target"] for s in SEEDS])
    mem = np.array([max(R[s]["memories_per_target"].values()) for s in SEEDS])
    first = []
    for s in SEEDS:
        c = np.asarray(R[s]["train_curve"], float)
        e = [c[k * len(c) // 8:(k + 1) * len(c) // 8].mean() for k in range(8)]
        first.append(next((k + 1 for k, x in enumerate(e) if x >= 0.85), None))
    print(f"  {arm}: targets " + " ".join(f"{x:.3f}" for x in t) + f" (mean {t.mean():.3f}); memories per target "
          + " ".join(str(int(x)) for x in mem) + "; in use " + " ".join(str(R[s]["in_use"]) for s in SEEDS)
          + "; context " + " ".join(f"{R[s]['eval']['context']:.3f}" for s in SEEDS)
          + "; first eighth >= 0.85: " + " ".join(str(x) for x in first))
    if arm.endswith("C10"):
        print(f"    P1 targets >= 0.85 on >= 3/4: {'yes' if int(np.sum(t >= 0.85)) >= 3 else 'NO'}")
        print(f"    P2 memories per target <= 8 every seed: {'yes' if bool(np.all(mem <= 8)) else 'NO'}")
