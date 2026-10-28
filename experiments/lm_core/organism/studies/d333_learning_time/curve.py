"""d333 (DESIGN 11.112): learning curves on the K-context world. Per run: the evaluation (learning off), training target
accuracy by eighths of training, splits by eighths, memories for the targets; beside it the same arm and seed at 96
pairs per combination (HX from d331, F2 from d332), and the preregistered reading.
usage: python3 curve.py RESULTS_KWORLD_DIR"""
import glob
import json
import os
import sys

import numpy as np

d = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
short = {"HX": os.path.join(here, "../d331_hybrid_scale/results/world"),
         "F2": os.path.join(here, "../d332_facilitation/results/kworld")}
runs = {}
for f in glob.glob(os.path.join(d, "*_K*_*.json")):
    arm, k, s = os.path.basename(f)[:-5].rsplit("_", 2)
    runs[(arm, int(k[1:]), int(s))] = json.load(open(f))
print("| arm | K | seed | eval at 96 | eval at 384 | training by eighths | splits by eighths | memories |")
print("|---|---|---|---|---|---|---|---|")
verdict = {}
for (arm, K, s) in sorted(runs):
    r = runs[(arm, K, s)]
    c = np.array(r["train_curve"], float)
    n = len(c)
    eighths = [c[i * n // 8:(i + 1) * n // 8].mean() for i in range(8)]
    sp = np.bincount(np.minimum(np.array(r["split_trials"], int) * 8 // n, 7), minlength=8) if r["split_trials"] else np.zeros(8, int)
    p = os.path.join(short[arm], f"{arm}_K{K}_{s}.json")
    e96 = json.load(open(p))["eval"]["target"] if os.path.exists(p) else float("nan")
    mem = sum(r["memories_per_target"].values())
    print(f"| {arm} | {K} | {s} | {e96:.2f} | {r['eval']['target']:.2f} | {' '.join(f'{x:.2f}' for x in eighths)} | "
          f"{' '.join(str(int(x)) for x in sp)} | {mem} |")
    late = eighths[4:]
    verdict.setdefault((arm, K), []).append((r["eval"]["target"], max(late) - min(late), eighths[7] - eighths[3]))
print()
for (arm, K), v in sorted(verdict.items()):
    ev = np.array([x[0] for x in v])
    print(f"{arm} K={K}: eval {' '.join(f'{x:.2f}' for x in ev)} (mean {ev.mean():.3f}); >= 0.85 on {int(np.sum(ev >= 0.85))}/4, "
          f">= 0.70 on {int(np.sum(ev >= 0.70))}/4, <= 0.55 on {int(np.sum(ev <= 0.55))}/4; second-half spread "
          f"{' '.join(f'{x[1]:.2f}' for x in v)}; last eighth minus fourth {' '.join(f'{x[2]:+.2f}' for x in v)}")
