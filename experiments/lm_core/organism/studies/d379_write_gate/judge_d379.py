"""d379 (DESIGN 11.147): the learned write gate through d376's battery. Development screen, exact kernel, dev seeds
105-108. X2 = d376's X1 (FS4RXOST + recency_period 6) + write_gate "successor"; X1 = d376's runs (same seeds, worlds and
budgets; the organism code since d376's snapshot changes nothing with the new options off, d376_recency/probes/
bitid_x1.txt). Written before X2 runs. A missing run is a miss.
  P  (DEPTH 8, the range): X2's mean over the seeds at least X1's + 0.10; on every X2 run SHUFFLED and FROZEN <= 0.40,
     contexts and fillers >= 0.95.  P+ (the claim line): X2's targets >= 0.85 on at least 3 of 4.
  G0 (DEPTH 6): X2's targets >= 0.85 on at least 3 of 4 and X2's mean at least X1's - 0.05; clean as in P.
  G1 (DEPTH 2 and 4): DEPTH 2: X2's targets >= 0.85 on 4 of 4; DEPTH 4: X2's mean at least X1's - 0.05; clean.
  G2 (stage 2's worlds): K = 32: S32's lines (targets >= 0.85 on 3 of 4; nulls <= 0.40; context cues >= 0.95; no
     collapse: the last eighth of training at least its best eighth - 0.10; memories per target <= 16); K = 8: S8's
     lines (targets >= 0.85 on 3 of 4; nulls <= 0.40; context cues >= 0.95). Judged on X2, X1 reported.
  G3 (the Gate, life and controls): on each rung R1-R5 X2 passes on at least as many seeds as X1; and on every seed the
     chain's hop in life (chain_in_life_hop) at least X1's - 0.05 (the gate shuts the channel of a cue that follows
     another predictably; the hop is where that would show).
X2 goes to the claims (d377) if P and G0-G3 hold, DEPTH 8 claimed there only if P+ also holds; otherwise the claims run
on X1 (d376's decision). Writes verdict_d379.json beside the results.
usage: python3 judge_d379.py X2_RESULTS_DIR X1_RESULTS_DIR"""
import json
import os
import re
import sys

import numpy as np

R2, R1 = sys.argv[1], sys.argv[2]
DIRS = {"X1": R1, "X2": R2}
SEEDS = (105, 106, 107, 108)


def load(arm, name):
    p = os.path.join(DIRS[arm], name)
    return json.load(open(p)) if os.path.exists(p) else None


def eighths(r):
    c = np.asarray(r["train_curve"], float)
    return [c[k * len(c) // 8:(k + 1) * len(c) // 8].mean() for k in range(8)]


def history(depth):
    rows = {}
    for arm in ("X1", "X2"):
        rows[arm] = [load(arm, f"{arm}_H{depth}_{s}.json") for s in SEEDS]
    print(f"DEPTH {depth}:")
    for arm, rs in rows.items():
        cells = []
        for s, r in zip(SEEDS, rs):
            if r is None:
                cells.append(f"{s} -"); continue
            ev = r["eval"]
            cells.append(f"{s} {ev['target']:.3f} (nulls {r['shuffled']['target']:.2f}/{r['frozen']['target']:.2f}, "
                         f"ctx {ev['context']:.2f}, fill {ev.get('filler', float('nan')):.2f}, in use {r['in_use']})")
        have = [r["eval"]["target"] for r in rs if r is not None]
        print(f"  {arm}: mean {np.mean(have) if have else float('nan'):.3f} over {len(have)} | " + "; ".join(cells))
    return rows


def clean(rs):
    return all(r is not None and max(r["shuffled"]["target"], r["frozen"]["target"]) <= 0.40
               and r["eval"]["context"] >= 0.95 and r["eval"].get("filler", 1.0) >= 0.95 for r in rs)


def mean_t(rs):
    return float(np.mean([r["eval"]["target"] if r is not None else 0.0 for r in rs]))


def n85(rs):
    return sum(r is not None and r["eval"]["target"] >= 0.85 for r in rs)


h8 = history(8)
p = mean_t(h8["X2"]) >= mean_t(h8["X1"]) + 0.10 and clean(h8["X2"])
p_plus = n85(h8["X2"]) >= 3
print(f"P: means X2 {mean_t(h8['X2']):.3f} vs X1 {mean_t(h8['X1']):.3f} (need +0.10); clean {clean(h8['X2'])} -> "
      f"{'HOLDS' if p else 'FAILS'}; P+: X2 >= 0.85 on {n85(h8['X2'])}/4 (need 3) -> {'HOLDS' if p_plus else 'FAILS'}")
h6 = history(6)
g0 = n85(h6["X2"]) >= 3 and mean_t(h6["X2"]) >= mean_t(h6["X1"]) - 0.05 and clean(h6["X2"])
print(f"G0: X2 >= 0.85 on {n85(h6['X2'])}/4 (need 3); means X2 {mean_t(h6['X2']):.3f} vs X1 {mean_t(h6['X1']):.3f} "
      f"(X2 >= X1 - 0.05); clean {clean(h6['X2'])} -> {'HOLDS' if g0 else 'FAILS'}")
h2, h4 = history(2), history(4)
g1a = n85(h2["X2"]) == 4
g1b = mean_t(h4["X2"]) >= mean_t(h4["X1"]) - 0.05
g1 = g1a and g1b and clean(h2["X2"]) and clean(h4["X2"])
print(f"G1: DEPTH 2 X2 >= 0.85 on 4/4 {g1a}; DEPTH 4 means X2 {mean_t(h4['X2']):.3f} vs X1 {mean_t(h4['X1']):.3f} "
      f"(X2 >= X1 - 0.05: {g1b}); clean {clean(h2['X2']) and clean(h4['X2'])} -> {'HOLDS' if g1 else 'FAILS'}")


def kworld(K):
    out = {}
    for arm in ("X1", "X2"):
        t, nul, ctx, mem, col, miss = [], [], [], [], [], 0
        cells = []
        for s in SEEDS:
            r = load(arm, f"{arm}_K{K}_{s}.json")
            if r is None:
                miss += 1; cells.append(f"{s} -"); continue
            e = eighths(r)
            t.append(r["eval"]["target"]); nul.append(max(r["shuffled"]["target"], r["frozen"]["target"]))
            ctx.append(r["eval"]["context"]); mem.append(max(r["memories_per_target"].values()))
            col.append(e[-1] < max(e) - 0.10)
            cells.append(f"{s} {t[-1]:.3f} (nulls {nul[-1]:.2f}, ctx {ctx[-1]:.3f}, mem {mem[-1]}, in use "
                         f"{r['in_use']}{', COLLAPSE' if col[-1] else ''})")
        k85 = sum(x >= 0.85 for x in t)
        ok = (miss == 0 and k85 >= 3 and max(nul) <= 0.40 and min(ctx) >= 0.95
              and (K != 32 or (not any(col) and max(mem) <= 16)))
        out[arm] = ok
        print(f"  K = {K} {arm}: >= 0.85 on {k85}/4, mean {np.mean(t) if t else float('nan'):.3f} -> "
              f"{'passes' if ok else 'fails'} | " + "; ".join(cells))
    return out


print("G2, stage 2's worlds:")
k32, k8 = kworld(32), kworld(8)
g2 = k32["X2"] and k8["X2"]
print(f"G2 -> {'HOLDS' if g2 else 'FAILS'} (X1: K32 {'passes' if k32['X1'] else 'fails'}, "
      f"K8 {'passes' if k8['X1'] else 'fails'})")


def rung_counts(arm):
    path = os.path.join(DIRS[arm], "gate_score.txt")
    if not os.path.exists(path):
        return {}
    counts, cur = {}, None
    for line in open(path):
        m = re.match(r"^== (X\d)\b", line)
        if m:
            cur = m.group(1); continue
        m = re.search(r"(R[1-5]): (\d+)/\d+ seeds pass", line)
        if m and cur == arm:
            counts[m.group(1)] = int(m.group(2))
    return counts


def hops(arm):
    out = []
    for s in SEEDS:
        r = load(arm, os.path.join("gate", f"{arm}_R64_W64_life_{s}.json"))
        out.append(None if r is None else float(r["chain_in_life_hop"]))
    return out


c1, c2 = rung_counts("X1"), rung_counts("X2")
h1, h2_ = hops("X1"), hops("X2")
g3_rungs = len(c1) == 5 and len(c2) == 5 and all(c2[k] >= c1[k] for k in c1)
g3_hop = all(a is not None and b is not None and b >= a - 0.05 for a, b in zip(h1, h2_))
g3 = g3_rungs and g3_hop
print("G3, the Gate: " + "; ".join(f"{k} X2 {c2.get(k, '-')} vs X1 {c1.get(k, '-')}" for k in ("R1", "R2", "R3", "R4", "R5"))
      + f"; hop X2 {h2_} vs X1 {h1} -> {'HOLDS' if g3 else 'FAILS'}")
go = p and g0 and g1 and g2 and g3
verdict = {"P": p, "P_plus": p_plus, "G0": g0, "G1": g1, "G2": g2, "G3": g3, "x2_goes_on": go,
           "depth8_claimed": go and p_plus, "arm": "X2" if go else "X1"}
json.dump(verdict, open(os.path.join(R2, "verdict_d379.json"), "w"), indent=1)
print(f"d379: P {'holds' if p else 'fails'} (P+ {'holds' if p_plus else 'fails'}), G0 {'holds' if g0 else 'fails'}, "
      f"G1 {'holds' if g1 else 'fails'}, G2 {'holds' if g2 else 'fails'}, G3 {'holds' if g3 else 'fails'} -> "
      + (f"X2 GOES TO THE CLAIMS{' (DEPTH 8 CLAIMED)' if p_plus else ' (DEPTH 8 reported)'}" if go
         else "the claims run on X1"))
