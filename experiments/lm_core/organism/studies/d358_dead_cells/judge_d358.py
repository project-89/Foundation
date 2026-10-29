"""d358 screen judge (DESIGN 11.130). An arm PASSES if (T) B trained >= 0.90 and A >= 0.95 on at least 3 of 4 seeds,
and (K) targets >= 0.95 on at least 3 of 4 with no dead (class, target) cell (cell mean <= 0.25) on any seed. Writes
passed.json (the passing arms, in arms.txt order).
usage: python3 judge_d358.py RESULTS_DIR"""
import json
import os
import sys

import numpy as np

rdir = sys.argv[1]
arms = [line.split("|")[0] for line in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "arms.txt"))
        if line.strip()]
TSEEDS, KSEEDS = (105, 106, 107, 108), (431, 434, 435, 437)
BASE_T = {"B_trained": (0.750, 0.750, 0.750, 0.688), "A": (0.719, 0.990, 1.000, 0.984)}
BASE_K = (1.000, 0.870, 0.818, 0.872)


def cells(r):
    """(class, target) cell means from a K-world or transfer-world eval's by_combo."""
    out = {}
    for k, v in r["eval"]["by_combo"].items():
        c, t = map(int, k.split("_"))
        out.setdefault((c % 4, t), []).append(v)
    return {k: float(np.mean(v)) for k, v in out.items()}


print("== the rule (DESIGN 11.130)")
print("FS4R (d357, d347): T B trained " + " ".join(f"{x:.3f}" for x in BASE_T["B_trained"]) + "; A "
      + " ".join(f"{x:.3f}" for x in BASE_T["A"]) + "; K8 " + " ".join(f"{x:.3f}" for x in BASE_K))
passed = []
for arm in arms:
    T = {s: json.load(open(os.path.join(rdir, "T", f"{arm}_same_{s}.json"))) for s in TSEEDS}
    K = {s: json.load(open(os.path.join(rdir, "K", f"{arm}_K8_{s}.json"))) for s in KSEEDS}
    bt = np.array([T[s]["eval"]["B_trained"] for s in TSEEDS])
    a = np.array([T[s]["eval"]["A"] for s in TSEEDS])
    bh = np.array([T[s]["eval"]["B_held"] for s in TSEEDS])
    tmem = [len(T[s]["registers"]["B_trained"]) for s in TSEEDS]
    kt = np.array([K[s]["eval"]["target"] for s in KSEEDS])
    dead = {s: [k for k, v in cells(K[s]).items() if v <= 0.25] for s in KSEEDS}
    tdead = {s: [k for k, v in cells(T[s]).items() if v <= 0.25 and k[1] == 9 and any(
        c in T[s]["trained_b"] for c in range(8) if c % 4 == k[0])] for s in TSEEDS}
    kmem = [max(K[s]["memories_per_target"].values()) for s in KSEEDS]
    print(f"== {arm}")
    print("  T: B trained " + " ".join(f"{x:.3f}" for x in bt) + "; A " + " ".join(f"{x:.3f}" for x in a)
          + "; B held " + " ".join(f"{x:.3f}" for x in bh) + f"; B memories {tmem}; dead B cells {tdead}")
    print("  K: targets " + " ".join(f"{x:.3f}" for x in kt) + f"; dead cells {dead}; memories per target max {kmem}")
    t_ok = int(np.sum((bt >= 0.90) & (a >= 0.95))) >= 3
    k_ok = int(np.sum(kt >= 0.95)) >= 3 and not any(dead.values())
    print(f"    T (B trained >= 0.90 and A >= 0.95 on >= 3/4): {'yes' if t_ok else 'NO'}")
    print(f"    K (targets >= 0.95 on >= 3/4, no dead cell): {'yes' if k_ok else 'NO'}")
    print(f"    {arm}: {'PASSES' if t_ok and k_ok else 'does not pass'}")
    if t_ok and k_ok:
        passed.append(arm)
json.dump({"passed": passed}, open(os.path.join(rdir, "passed.json"), "w"))
print(f"passing arms: {passed if passed else 'none'}")
