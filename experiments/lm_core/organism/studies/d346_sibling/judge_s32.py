"""d347's claim S32 (DESIGN 11.127): thirty-two contexts per cue on fresh seeds, FS4R. K = 32 targets >= 0.85 on at least
6 of 8 seeds; SHUFFLED and FROZEN targets <= 0.40 on every seed; context cues >= 0.95 on every seed; no collapse on any
seed (the last eighth of training at least its best eighth - 0.10); memories per target <= 16 on every seed. Judged once.
usage: python3 judge_s32.py KWORLD_DIR ARM SEEDS"""
import json
import os
import sys

import numpy as np

d, arm, seeds = sys.argv[1], sys.argv[2], [int(s) for s in sys.argv[3].split(",")]
print("| seed | targets | SHUFFLED | FROZEN | context cues | memories per target (max) | slots in use | eighths |")
print("|---|---|---|---|---|---|---|---|")
t, nul, ctx, mem, col = [], [], [], [], []
for s in seeds:
    r = json.load(open(os.path.join(d, f"{arm}_K32_{s}.json")))
    c = np.asarray(r["train_curve"], float)
    e = [c[k * len(c) // 8:(k + 1) * len(c) // 8].mean() for k in range(8)]
    t.append(r["eval"]["target"]); nul.append(max(r["shuffled"]["target"], r["frozen"]["target"]))
    ctx.append(r["eval"]["context"]); mem.append(max(r["memories_per_target"].values())); col.append(e[-1] < max(e) - 0.10)
    print(f"| {s} | {t[-1]:.3f} | {r['shuffled']['target']:.3f} | {r['frozen']['target']:.3f} | {ctx[-1]:.3f} | {mem[-1]} | "
          f"{r['in_use']} | {' '.join(f'{x:.2f}' for x in e)}{' COLLAPSE' if col[-1] else ''} |")
n85 = sum(x >= 0.85 for x in t)
ok = n85 >= 6 and max(nul) <= 0.40 and min(ctx) >= 0.95 and not any(col) and max(mem) <= 16
print(f"S32 targets >= 0.85 on {n85}/{len(seeds)} (need 6; mean {np.mean(t):.3f}); nulls max {max(nul):.3f} (line 0.40); "
      f"context cues min {min(ctx):.3f} (line 0.95); collapses {sum(col)}; memories per target max {max(mem)} (line 16) "
      f"-> {'PASSES' if ok else 'FAILS'}")
