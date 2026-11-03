"""d385 Part L (DESIGN 11.189): long range on FRESH seeds 741-748, the arm of decision_d385.json (FCX). Written before the
run. A missing run counts as a miss.
  L1 sixteen back (d378's long world, DEPTH 16, the full training: PER_COMBO 384, 64 registers, bank 384): targets
     >= 0.80 on at least 6 of 8 seeds; SHUFFLED and FROZEN <= 0.40 on every seed; contexts and fillers >= 0.95 on every
     seed.
  L2 thirty-two back from scratch (DEPTH 32, a quarter: PER_COMBO 96, 128 registers, bank 768): targets >= 0.65 on at
     least 6 of 8; nulls <= 0.40 on every seed; and above the as-built arm (XPSR, the same seeds and protocol) on at least
     6 of 8 with a mean difference of at least +0.10.
usage: python3 judge_l385.py L_DIR DECISION_JSON"""
import json
import os
import sys

import numpy as np

d, dec = sys.argv[1], json.load(open(sys.argv[2]))
SEEDS = tuple(range(741, 749))
ARM = dec["arm"]


def load(name):
    p = os.path.join(d, name)
    return json.load(open(p)) if os.path.exists(p) else None


def fmt(xs):
    return " ".join("  -  " if x is None else f"{x:.2f}" for x in xs)


print(f"== d385 Part L, {ARM}, FRESH seeds {SEEDS[0]}-{SEEDS[-1]}")
rs = [load(f"{ARM}_L16_{s}.json") for s in SEEDS]
t = [None if r is None else r["eval"]["target"] for r in rs]
nul = [None if r is None else max(r["shuffled"]["target"], r["frozen"]["target"]) for r in rs]
easy = [None if r is None else min(r["eval"]["context"], r["eval"].get("filler", 1.0)) for r in rs]
n80 = sum(x is not None and x >= 0.80 for x in t)
l1 = n80 >= 6 and all(x is not None and x <= 0.40 for x in nul) and all(x is not None and x >= 0.95 for x in easy)
print(f"DEPTH 16: targets {fmt(t)} | >= 0.80 on {n80}/8 | nulls max {fmt(nul)} | contexts/fillers min {fmt(easy)}")
print(f"L1 {'HOLDS' if l1 else 'FAILS'}")
ra = [load(f"{ARM}_L32_{s}.json") for s in SEEDS]
rb = [load(f"XPSR_L32_{s}.json") for s in SEEDS]
ta = [None if r is None else r["eval"]["target"] for r in ra]
tb = [None if r is None else r["eval"]["target"] for r in rb]
nul = [None if r is None else max(r["shuffled"]["target"], r["frozen"]["target"]) for r in ra]
n65 = sum(x is not None and x >= 0.65 for x in ta)
above = sum(a is not None and b is not None and a > b for a, b in zip(ta, tb))
diff = float(np.mean([a - b for a, b in zip(ta, tb) if a is not None and b is not None])) if all(
    a is not None and b is not None for a, b in zip(ta, tb)) else float("nan")
l2 = (n65 >= 6 and all(x is not None and x <= 0.40 for x in nul) and above >= 6 and diff >= 0.10)
print(f"DEPTH 32 {ARM}: {fmt(ta)} | >= 0.65 on {n65}/8 | nulls max {fmt(nul)}")
print(f"DEPTH 32 XPSR (as built): {fmt(tb)} | {ARM} above on {above}/8, mean difference {diff:+.3f}")
print(f"L2 {'HOLDS' if l2 else 'FAILS'}")
