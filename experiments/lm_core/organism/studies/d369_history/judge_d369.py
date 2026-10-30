"""d369 readings (DESIGN 11.139; development, no claim): Michael's sequences as a history-depth sweep.
Per DEPTH (1 2 3 4 6 8; seeds 105-108): the targets' accuracy, the nulls (SHUFFLED, FROZEN), the contexts' and the
fillers' accuracy, memories per target, registers in use and context splits; and the no-history learner at DEPTH 2.
The readings, written before the run:
  H1 Michael's case (DEPTH 2: A, B, then C's answer set by A): the targets reach 0.85 on at least 3 of 4 seeds, with
     SHUFFLED and FROZEN at most 0.40 on each of those seeds, and the no-history learner at most 0.40 on every seed;
  H2 the horizon: the largest DEPTH such that it and every smaller DEPTH swept meet H1's organism lines; reported, no
     line.
usage: python3 judge_d369.py RESULTS_DIR"""
import json
import os
import sys

d = sys.argv[1]
SEEDS = (105, 106, 107, 108)
DEPTHS = (1, 2, 3, 4, 6, 8)


def load(name):
    p = os.path.join(d, name)
    return json.load(open(p)) if os.path.exists(p) else None


def good(r):
    return (r is not None and r["eval"]["target"] >= 0.85 and r["shuffled"]["target"] <= 0.40
            and r["frozen"]["target"] <= 0.40)


def fmt(rows, f):
    return " ".join("  -  " if r is None else f"{f(r):.2f}" for r in rows)


print("== the sweep, d367's organism (FS4RXOST), K = 8, seeds " + " ".join(map(str, SEEDS)))
horizon, unbroken, lines = 0, True, {}
for depth in DEPTHS:
    rows = [load(f"H_d{depth}_{s}.json") for s in SEEDS]
    have = [r for r in rows if r is not None]
    n = sum(good(r) for r in rows)
    lines[depth] = n >= 3
    mean = sum(r["eval"]["target"] for r in have) / len(have) if have else float("nan")
    print(f"DEPTH {depth}: targets {fmt(rows, lambda r: r['eval']['target'])} (mean {mean:.3f}); "
          f"shuffled {fmt(rows, lambda r: r['shuffled']['target'])}; frozen {fmt(rows, lambda r: r['frozen']['target'])}")
    print(f"    contexts {fmt(rows, lambda r: r['eval']['context'])}; fillers "
          f"{fmt(rows, lambda r: r['eval'].get('filler', float('nan')))}; training targets "
          f"{fmt(rows, lambda r: r['training']['target'])}")
    print(f"    memories per target (max) {' '.join('-' if r is None else str(max(r['memories_per_target'].values())) for r in rows)}"
          f"; in use {' '.join('-' if r is None else str(r['in_use']) for r in rows)}; context splits "
          f"{' '.join('-' if r is None else str(r['stats'].get('context_splits', 0)) for r in rows)}"
          f"; seeds meeting the lines {n}/4{'' if len(have) == 4 else f' ({4 - len(have)} missing)'}")
    if unbroken and lines[depth]:
        horizon = depth
    else:
        unbroken = False
o1 = [load(f"O1_d2_{s}.json") for s in SEEDS]
print(f"no-history learner, DEPTH 2: targets {fmt(o1, lambda r: r['eval']['target'])}; contexts "
      f"{fmt(o1, lambda r: r['eval']['context'])}; fillers {fmt(o1, lambda r: r['eval'].get('filler', float('nan')))}")
o1_ok = all(r is not None and r["eval"]["target"] <= 0.40 for r in o1)
h1 = lines.get(2, False) and o1_ok
print(f"    H1 Michael's case (DEPTH 2): targets >= 0.85 with both nulls <= 0.40 on >= 3/4 seeds: "
      f"{'yes' if lines.get(2) else 'no'}; the no-history learner <= 0.40 on every seed: {'yes' if o1_ok else 'no'}: "
      f"{'HOLDS' if h1 else 'DOES NOT HOLD'}")
print(f"    H2 the horizon (every DEPTH up to it meets the lines): {horizon if horizon else 'none (DEPTH 1 fails)'}")
