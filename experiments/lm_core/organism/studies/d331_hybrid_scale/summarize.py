"""Summarize K-context world runs (context_world_k.py outputs): per arm and K, targets per seed and mean, the nulls,
the context cues, memories for the targets, and splits.
usage: python3 summarize.py RESULTS_WORLD_DIR [ARM ...]"""
import glob
import json
import os
import sys

import numpy as np

d, arms = sys.argv[1], sys.argv[2:]
runs = {}
for f in glob.glob(os.path.join(d, "*_K*_*.json")):
    arm, k, s = os.path.basename(f)[:-5].rsplit("_", 2)
    runs[(arm, int(k[1:]), int(s))] = json.load(open(f))
arms = arms or sorted({a for a, _, _ in runs})
print("| arm | K | ceiling | targets per seed | mean | nulls (shuffled/frozen, mean) | context cues min | memories for the targets | splits |")
print("|---|---|---|---|---|---|---|---|---|")
for a in arms:
    for K in sorted({k for b, k, _ in runs if b == a}):
        rs = [runs[(a, K, s)] for s in sorted(s for b, k, s in runs if b == a and k == K)]
        t = [r["eval"]["target"] for r in rs]
        sh = np.mean([r["shuffled"]["target"] for r in rs]) if all("shuffled" in r for r in rs) else float("nan")
        fr = np.mean([r["frozen"]["target"] for r in rs]) if all("frozen" in r for r in rs) else float("nan")
        mem = [sum(r["memories_per_target"].values()) if isinstance(r.get("memories_per_target"), dict)
               else r.get("memories_per_target") for r in rs]
        spl = [r.get("stats", {}).get("context_splits", 0) for r in rs]
        print(f"| {a} | {K} | {1 / min(K, 4) if K > 1 else 1:.2f} | {' '.join(f'{x:.2f}' for x in t)} | {np.mean(t):.3f} | "
              f"{sh:.2f}/{fr:.2f} | {min(r['eval']['context'] for r in rs):.2f} | {mem} | {spl} |")
