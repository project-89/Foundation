"""d370's claims (DESIGN 11.140; FRESH seeds 491-498): d369 again at DEPTH 2 and DEPTH 4. Written before the run:
  F1 Michael's case (DEPTH 2): the targets reach 0.85 on at least 6 of 8 seeds; SHUFFLED and FROZEN are at most 0.40 on
     every seed; the no-history learner is at most 0.40 on every seed;
  F2 four back (DEPTH 4): the targets reach 0.85 on at least 6 of 8 seeds; SHUFFLED and FROZEN are at most 0.40 on
     every seed.
A missing run counts as a miss.
usage: python3 judge_d370.py RESULTS_DIR"""
import json
import os
import sys

d = sys.argv[1]
SEEDS = tuple(range(491, 499))


def load(name):
    p = os.path.join(d, name)
    return json.load(open(p)) if os.path.exists(p) else None


def fmt(rows, f):
    return " ".join("  -  " if r is None else f"{f(r):.2f}" for r in rows)


print("== d370, d367's organism (FS4RXOST), K = 8, FRESH seeds " + " ".join(map(str, SEEDS)))
holds = {}
for depth in (2, 4):
    rows = [load(f"H_d{depth}_{s}.json") for s in SEEDS]
    have = [r for r in rows if r is not None]
    n = sum(r is not None and r["eval"]["target"] >= 0.85 for r in rows)
    nulls = len(have) == len(SEEDS) and all(r["shuffled"]["target"] <= 0.40 and r["frozen"]["target"] <= 0.40
                                            for r in have)
    mean = sum(r["eval"]["target"] for r in have) / len(have) if have else float("nan")
    print(f"DEPTH {depth}: targets {fmt(rows, lambda r: r['eval']['target'])} (mean {mean:.3f}); "
          f"shuffled {fmt(rows, lambda r: r['shuffled']['target'])}; frozen {fmt(rows, lambda r: r['frozen']['target'])}")
    print(f"    contexts {fmt(rows, lambda r: r['eval']['context'])}; fillers "
          f"{fmt(rows, lambda r: r['eval'].get('filler', float('nan')))}; training targets "
          f"{fmt(rows, lambda r: r['training']['target'])}")
    print(f"    memories per target (max) {' '.join('-' if r is None else str(max(r['memories_per_target'].values())) for r in rows)}"
          f"; in use {' '.join('-' if r is None else str(r['in_use']) for r in rows)}; context splits "
          f"{' '.join('-' if r is None else str(r['stats'].get('context_splits', 0)) for r in rows)}"
          f"{'' if len(have) == len(SEEDS) else f'; {len(SEEDS) - len(have)} missing'}")
    print(f"    targets >= 0.85 on {n}/8 (need 6); both nulls <= 0.40 on every seed: {'yes' if nulls else 'no'}")
    holds[depth] = n >= 6 and nulls
o1 = [load(f"O1_d2_{s}.json") for s in SEEDS]
o1_ok = all(r is not None and r["eval"]["target"] <= 0.40 for r in o1)
print(f"no-history learner, DEPTH 2: targets {fmt(o1, lambda r: r['eval']['target'])}; contexts "
      f"{fmt(o1, lambda r: r['eval']['context'])}; fillers {fmt(o1, lambda r: r['eval'].get('filler', float('nan')))}")
print(f"    at most 0.40 on every seed: {'yes' if o1_ok else 'no'}")
f1, f2 = holds[2] and o1_ok, holds[4]
print(f"F1 Michael's case (DEPTH 2): {'HOLDS' if f1 else 'DOES NOT HOLD'}")
print(f"F2 four back (DEPTH 4): {'HOLDS' if f2 else 'DOES NOT HOLD'}")
print("ALL CLAIMS HOLD" if f1 and f2 else "NOT ALL CLAIMS HOLD")
