"""d329's preregistered choice rule (DESIGN 11.109), applied once to the calibration's results; writes chosen.json.

An arm QUALIFIES on development if
  world, seeds 105-112: targets >= 0.85 on at least 6 of 8 (C1's line); P/Q >= 0.95 on every seed (C3's line);
      SHUFFLED and FROZEN targets <= 0.70 on every seed and mean targets - mean nulls >= 0.25 (C2's lines);
  Gate, seeds 101-104: R1-R4 on every seed; R5 on at least 3 of 4; A after B >= 0.98 and the chain's single hops in
      life >= 0.85 on every seed (C4's lines on four seeds); every control <= 0.55 on every seed (C5's line).
Among the qualifiers the one with the higher mean targets on 105-112 is chosen (within 0.01: the first in arms.txt).
If no arm qualifies, chosen.json says so and d330 does not run. Seed 370 (d325's spent fresh seed) is reported only.
usage: python3 choose_d329.py RESULTS_DIR ARMS_FILE"""
import json
import os
import sys

import numpy as np

sys.path[:0] = [os.path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402

rdir, arms_file = sys.argv[1], sys.argv[2]
arms = []
for line in open(arms_file):
    if line.strip():
        name, extra = line.rstrip("\n").split("|", 1)
        arms.append((name, json.loads("{" + extra + "}")))
DEV, GATE_SEEDS = [105, 106, 107, 108, 109, 110, 111, 112], [101, 102, 103, 104]
CTRL_KEYS = ("frozen_A", "frozen_B", "shuffled_A", "shuffled_B", "frozen_new_rule")
summary = []
for name, extra in arms:
    W = {s: json.load(open(os.path.join(rdir, "world", f"{name}_{s}.json"))) for s in DEV + [370]}
    t = np.array([W[s]["eval"]["target"] for s in DEV])
    pq = np.array([W[s]["eval"]["context"] for s in DEV])
    nulls = np.array([[W[s]["shuffled"]["target"], W[s]["frozen"]["target"]] for s in DEV])
    R = {}
    for s in GATE_SEEDS:
        for part in ("life", "controls"):
            R[(part, s)] = json.load(open(os.path.join(rdir, "gate", f"{name}_R64_W64_{part}_{s}.json")))
    rungs = {s: gate.seed_rungs(R, s) for s in GATE_SEEDS}
    count = lambda k: sum(bool(rungs[s].get(k, False)) for s in GATE_SEEDS)
    ab = min(R[("life", s)]["A_after_B"] for s in GATE_SEEDS)
    hop = min(R[("life", s)]["chain_in_life_hop"] for s in GATE_SEEDS)
    ctrl = max(R[("controls", s)][k] for s in GATE_SEEDS for k in CTRL_KEYS)
    lines = {
        "C1 targets >= 0.85 on >= 6/8": int(np.sum(t >= 0.85)) >= 6,
        "C2 nulls <= 0.70, difference >= 0.25": bool(np.all(nulls <= 0.70)) and t.mean() - nulls.mean() >= 0.25,
        "C3 P/Q >= 0.95 on every seed": bool(np.all(pq >= 0.95)),
        "C4 R1-R4 4/4, R5 >= 3/4, A after B >= 0.98, hops >= 0.85":
            all(count(k) == 4 for k in ("R1", "R2", "R3", "R4")) and count("R5") >= 3 and ab >= 0.98 and hop >= 0.85,
        "C5 controls <= 0.55": ctrl <= 0.55,
    }
    print(f"== {name} {extra}")
    print("| seed | targets | P/Q | SHUFFLED | FROZEN | splits | X/Y memories |")
    print("|---|---|---|---|---|---|---|")
    for s in DEV + [370]:
        r = W[s]
        print(f"| {s}{' (spent fresh seed, reported only)' if s == 370 else ''} | {r['eval']['target']:.3f} | "
              f"{r['eval']['context']:.3f} | {r['shuffled']['target']:.3f} | {r['frozen']['target']:.3f} | {r['splits']} | "
              f"{len(set(r['registers']['2']) | set(r['registers']['3']))} |")
    print(f"targets mean {t.mean():.3f} (>= 0.85 on {int(np.sum(t >= 0.85))}/8), P/Q min {pq.min():.3f}, nulls max "
          f"{nulls.max():.3f}; Gate R1-R5 {[count(k) for k in ('R1', 'R2', 'R3', 'R4', 'R5')]}/4, A after B min {ab:.3f}, "
          f"hops min {hop:.3f}, largest control {ctrl:.3f}")
    for k, v in lines.items():
        print(f"  {k}: {'yes' if v else 'NO'}")
    summary.append((name, extra, all(lines.values()), float(t.mean())))
qual = [a for a in summary if a[2]]
if not qual:
    choice = {"chosen": None, "reason": "no arm qualifies on development; d330 does not run"}
else:
    best = qual[0]
    for a in qual[1:]:
        if a[3] > best[3] + 0.01:
            best = a
    choice = {"chosen": best[0], "extra": best[1], "mean_targets": best[3],
              "qualifiers": [a[0] for a in qual]}
json.dump(choice, open(os.path.join(rdir, "..", "chosen.json"), "w"), indent=1)
print("CHOICE:", json.dumps(choice))
