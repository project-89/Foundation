"""d345b's judge (DESIGN 11.117): each run against the preregistered expectations.
usage: python3 judge_d345b.py RESULTS_DIR"""
import glob
import json
import os
import sys

import numpy as np


def row(path):
    o = json.load(open(path))
    c = np.array(o["train_curve"], float)
    e = np.array_split(c, 8)
    eighths = [float(x.mean()) for x in e]
    s = o["stats"]
    lit = max(s.get("outcome_lit", 0), 1)
    return {"run": os.path.basename(path)[:-5], "eighths": eighths,
            "collapse": eighths[-1] < max(eighths) - 0.10,
            "multi": s.get("outcome_lit_multi", 0) / lit, "none": s.get("outcome_lit_none", 0) / lit,
            "target": o["eval"]["target"], "context": o["eval"]["context"],
            "shuffled": o["shuffled"]["target"], "frozen": o["frozen"]["target"],
            "mem": sum(o["memories_per_target"].values()), "in_use": o["in_use"],
            "merges": s.get("merges", 0), "splits": s.get("context_splits", 0)}


def main(d):
    rows = [row(p) for p in sorted(glob.glob(os.path.join(d, "*.json")))]
    for r in rows:
        print(f"{r['run']:18s} target {r['target']:.3f} (shuffled {r['shuffled']:.2f}, frozen {r['frozen']:.2f}) "
              f"context {r['context']:.3f} | eighths " + " ".join(f"{x:.2f}" for x in r["eighths"])
              + f" collapse {'yes' if r['collapse'] else 'no'} | multi-lit {r['multi']:.3f} none {r['none']:.3f} | "
              f"memories for targets {r['mem']} in use {r['in_use']} merges {r['merges']} splits {r['splits']}")
    print()
    for arm in ("FB_R128_K32", "FBM_R128_K32", "FGM_R128_K32", "FB_R64_K8", "FBM_R64_K8"):
        rs = [r for r in rows if r["run"].startswith(arm + "_")]
        if not rs:
            continue
        n = len(rs)
        t = [r["target"] for r in rs]
        line = f"{arm} ({n} runs): mean target {np.mean(t):.3f}; "
        if "K32" in arm:
            line += (f"no collapse {sum(not r['collapse'] for r in rs)}/{n}, multi-lit <= 0.05 "
                     f"{sum(r['multi'] <= 0.05 for r in rs)}/{n}, targets >= 0.85 {sum(x >= 0.85 for x in t)}/{n}, "
                     f"context >= 0.95 {sum(r['context'] >= 0.95 for r in rs)}/{n}, memories <= 16 "
                     f"{sum(r['mem'] <= 16 for r in rs)}/{n}, collapse {sum(r['collapse'] for r in rs)}/{n}")
        else:
            line += (f"within 0.05 of 0.977: {'yes' if abs(np.mean(t) - 0.977) <= 0.05 else 'no'}; >= 0.85 "
                     f"{sum(x >= 0.85 for x in t)}/{n}")
        print(line)


if __name__ == "__main__":
    main(sys.argv[1])
