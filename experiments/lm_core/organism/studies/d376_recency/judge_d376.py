"""d376 (DESIGN 11.146): the recency window in the cue's own time. Development screen, exact kernel, dev seeds 105-108;
X0 = d367's organism (FS4RXOST) as built, X1 = X0 + recency_period 6. Written before X1 runs. A missing run is a miss.
  P1 (DEPTH 6, the range): X1's targets >= 0.85 on at least 3 of 4 seeds, and X1's mean over the seeds at least X0's
     + 0.10; on every X1 run SHUFFLED and FROZEN <= 0.40, contexts and fillers >= 0.95.
  P2 (DEPTH 8): reported, the same quantities.
  G1 (the history world's guards): DEPTH 2: X1's targets >= 0.85 on 4 of 4; DEPTH 4: X1's mean at least X0's - 0.05;
     on every X1 run at DEPTH 2 and 4 the nulls <= 0.40, contexts and fillers >= 0.95.
  G2 (stage 2's worlds): K = 32: S32's lines on four seeds (targets >= 0.85 on 3 of 4; nulls <= 0.40; context cues
     >= 0.95; no collapse: the last eighth of training at least its best eighth - 0.10; memories per target <= 16);
     K = 8: S8's lines (targets >= 0.85 on 3 of 4; nulls <= 0.40; context cues >= 0.95). Judged on X1, X0 reported.
  G3 (the Gate, life and controls): on each rung R1-R5, X1 passes on at least as many seeds as X0.
X1 goes to fresh seeds only if P1 and G1-G3 hold.
usage: python3 judge_d376.py RESULTS_DIR"""
import json
import os
import re
import sys

import numpy as np

R = sys.argv[1]
SEEDS = (105, 106, 107, 108)


def load(name):
    p = os.path.join(R, name)
    return json.load(open(p)) if os.path.exists(p) else None


def eighths(r):
    c = np.asarray(r["train_curve"], float)
    return [c[k * len(c) // 8:(k + 1) * len(c) // 8].mean() for k in range(8)]


def history(depth):
    rows = {}
    for arm in ("X0", "X1"):
        rows[arm] = [load(f"{arm}_H{depth}_{s}.json") for s in SEEDS]
    print(f"DEPTH {depth}:")
    for arm, rs in rows.items():
        cells = []
        for s, r in zip(SEEDS, rs):
            if r is None:
                cells.append(f"{s} -"); continue
            ev = r["eval"]
            cells.append(f"{s} {ev['target']:.3f} (nulls {r['shuffled']['target']:.2f}/{r['frozen']['target']:.2f}, "
                         f"ctx {ev['context']:.2f}, fill {ev.get('filler', float('nan')):.2f})")
        have = [r["eval"]["target"] for r in rs if r is not None]
        print(f"  {arm}: mean {np.mean(have) if have else float('nan'):.3f} over {len(have)} | " + "; ".join(cells))
    return rows


def clean(rs):
    return all(r is not None and max(r["shuffled"]["target"], r["frozen"]["target"]) <= 0.40
               and r["eval"]["context"] >= 0.95 and r["eval"].get("filler", 1.0) >= 0.95 for r in rs)


def mean_t(rs):
    return float(np.mean([r["eval"]["target"] if r is not None else 0.0 for r in rs]))


h6 = history(6)
n85 = sum(r is not None and r["eval"]["target"] >= 0.85 for r in h6["X1"])
p1 = n85 >= 3 and mean_t(h6["X1"]) >= mean_t(h6["X0"]) + 0.10 and clean(h6["X1"])
print(f"P1: X1 >= 0.85 on {n85}/4 (need 3); means X1 {mean_t(h6['X1']):.3f} vs X0 {mean_t(h6['X0']):.3f} "
      f"(need +0.10); clean {clean(h6['X1'])} -> {'HOLDS' if p1 else 'FAILS'}")
h8 = history(8)
print(f"P2 (reported): X1 >= 0.85 on {sum(r is not None and r['eval']['target'] >= 0.85 for r in h8['X1'])}/4; "
      f"means X1 {mean_t(h8['X1']):.3f} vs X0 {mean_t(h8['X0']):.3f}")
h2, h4 = history(2), history(4)
g1a = sum(r is not None and r["eval"]["target"] >= 0.85 for r in h2["X1"]) == 4
g1b = mean_t(h4["X1"]) >= mean_t(h4["X0"]) - 0.05
g1 = g1a and g1b and clean(h2["X1"]) and clean(h4["X1"])
print(f"G1: DEPTH 2 X1 >= 0.85 on 4/4 {g1a}; DEPTH 4 means X1 {mean_t(h4['X1']):.3f} vs X0 {mean_t(h4['X0']):.3f} "
      f"(X1 >= X0 - 0.05: {g1b}); clean {clean(h2['X1']) and clean(h4['X1'])} -> {'HOLDS' if g1 else 'FAILS'}")


def kworld(K):
    out = {}
    for arm in ("X0", "X1"):
        t, nul, ctx, mem, col, miss = [], [], [], [], [], 0
        cells = []
        for s in SEEDS:
            r = load(f"{arm}_K{K}_{s}.json")
            if r is None:
                miss += 1; cells.append(f"{s} -"); continue
            e = eighths(r)
            t.append(r["eval"]["target"]); nul.append(max(r["shuffled"]["target"], r["frozen"]["target"]))
            ctx.append(r["eval"]["context"]); mem.append(max(r["memories_per_target"].values()))
            col.append(e[-1] < max(e) - 0.10)
            cells.append(f"{s} {t[-1]:.3f} (nulls {nul[-1]:.2f}, ctx {ctx[-1]:.3f}, mem {mem[-1]}, in use "
                         f"{r['in_use']}{', COLLAPSE' if col[-1] else ''})")
        n85 = sum(x >= 0.85 for x in t)
        ok = (miss == 0 and n85 >= 3 and max(nul) <= 0.40 and min(ctx) >= 0.95
              and (K != 32 or (not any(col) and max(mem) <= 16)))
        out[arm] = ok
        print(f"  K = {K} {arm}: >= 0.85 on {n85}/4, mean {np.mean(t) if t else float('nan'):.3f} -> "
              f"{'passes' if ok else 'fails'} | " + "; ".join(cells))
    return out


print("G2, stage 2's worlds:")
k32, k8 = kworld(32), kworld(8)
g2 = k32["X1"] and k8["X1"]
print(f"G2 -> {'HOLDS' if g2 else 'FAILS'} (X0: K32 {'passes' if k32['X0'] else 'fails'}, "
      f"K8 {'passes' if k8['X0'] else 'fails'})")

g3 = False
score = os.path.join(R, "gate_score.txt")
if os.path.exists(score):
    counts, arm = {}, None
    for line in open(score):
        m = re.match(r"^== (X[01])\b", line)
        if m:
            arm = m.group(1); counts.setdefault(arm, {}); continue
        m = re.search(r"(R[1-5]): (\d+)/\d+ seeds pass", line)
        if m and arm is not None:
            counts[arm][m.group(1)] = int(m.group(2))
    if set(counts) == {"X0", "X1"} and all(len(c) == 5 for c in counts.values()):
        g3 = all(counts["X1"][k] >= counts["X0"][k] for k in counts["X0"])
    print("G3, the Gate: " + "; ".join(f"{k} X1 {counts.get('X1', {}).get(k, '-')} vs X0 "
                                         f"{counts.get('X0', {}).get(k, '-')}" for k in ("R1", "R2", "R3", "R4", "R5"))
          + f" -> {'HOLDS' if g3 else 'FAILS'}")
else:
    print("G3, the Gate: not run -> FAILS")
print(f"d376: P1 {'holds' if p1 else 'fails'}, G1 {'holds' if g1 else 'fails'}, G2 {'holds' if g2 else 'fails'}, "
      f"G3 {'holds' if g3 else 'fails'} -> X1 {'GOES TO FRESH SEEDS' if (p1 and g1 and g2 and g3) else 'does not go on'}")
