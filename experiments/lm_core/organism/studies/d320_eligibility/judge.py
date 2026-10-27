"""Judge stage 2's claims C1-C5 (DESIGN 11.99's claims, unchanged) on one set of seeds.

usage: python3 judge.py WORLD_DIR WORLD_ARM GATE_DIR GATE_ARM SEEDS(comma-separated)
  WORLD_DIR/WORLD_ARM_SEED.json   the context world runs (d318 context_world.py output)
  GATE_DIR/{GATE_ARM,ctx0}_R64_W64_{life,controls}_SEED.json   the Gate's life and controls, context on and off

C1 targets >= 0.85 on at least 6 of 8 seeds.
C2 SHUFFLED and FROZEN targets <= 0.70 on every seed, and mean targets - mean nulls >= 0.25.
C3 P and Q (the context cues) >= 0.95 on every seed.
C4 context on: R1-R4 pass on every seed; R5 on at least 7 of 8 and on no fewer seeds than context off minus one;
   A after B >= 0.98 on every seed; the chain's single hops in life >= 0.85 on every seed.
C5 every control (frozen_A/B, shuffled_A/B, frozen_new_rule) <= 0.55 on every seed, context on.
"""
import json
import os
import sys

import numpy as np

sys.path[:0] = [os.path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402

wdir, warm, gdir, garm, seeds = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], [int(s) for s in sys.argv[5].split(",")]
n = len(seeds)
W = {s: json.load(open(os.path.join(wdir, f"{warm}_{s}.json"))) for s in seeds}


def gate_records(name):
    R = {}
    for s in seeds:
        for part in ("life", "controls"):
            f = os.path.join(gdir, f"{name}_R64_W64_{part}_{s}.json")
            if os.path.exists(f):
                R[(part, s)] = json.load(open(f))
    return R


on, off = gate_records(garm), gate_records("ctx0")
rungs_on = {s: gate.seed_rungs(on, s) for s in seeds}
rungs_off = {s: gate.seed_rungs(off, s) for s in seeds}

print("| seed | targets | P/Q | SHUFFLED | FROZEN | splits | crossings (max per memory) | X/Y memories |")
print("|---|---|---|---|---|---|---|---|")
for s in seeds:
    r = W[s]
    per = {}
    for _, m, _ in r.get("crossings", []):
        per[m] = per.get(m, 0) + 1
    print(f"| {s} | {r['eval']['target']:.3f} | {r['eval']['context']:.3f} | {r['shuffled']['target']:.3f} | "
          f"{r['frozen']['target']:.3f} | {r['splits']} | {len(r.get('crossings', []))} ({max(per.values()) if per else 0}) | "
          f"{len(r['registers']['2']) + len(r['registers']['3'])} |")

targets = np.array([W[s]["eval"]["target"] for s in seeds])
nulls = np.array([[W[s]["shuffled"]["target"], W[s]["frozen"]["target"]] for s in seeds])
ctx = np.array([W[s]["eval"]["context"] for s in seeds])
c1 = int(np.sum(targets >= 0.85)) >= 6
c2 = bool(np.all(nulls <= 0.70)) and targets.mean() - nulls.mean() >= 0.25
c3 = bool(np.all(ctx >= 0.95))
rung = lambda rr, k: sum(bool(rr[s].get(k, False)) for s in seeds)
r14 = all(rung(rungs_on, k) == n for k in ("R1", "R2", "R3", "R4"))
r5_on, r5_off = rung(rungs_on, "R5"), rung(rungs_off, "R5")
ab = [on[("life", s)]["A_after_B"] for s in seeds]
hop = [on[("life", s)]["chain_in_life_hop"] for s in seeds]
c4 = r14 and r5_on >= 7 and r5_on >= r5_off - 1 and min(ab) >= 0.98 and min(hop) >= 0.85
ctrl_keys = ("frozen_A", "frozen_B", "shuffled_A", "shuffled_B", "frozen_new_rule")
ctrl = max(on[("controls", s)][k] for s in seeds for k in ctrl_keys)
c5 = ctrl <= 0.55
print()
print(f"C1 targets >= 0.85 on {int(np.sum(targets >= 0.85))}/{n} (need 6); mean {targets.mean():.3f} -> {'PASSES' if c1 else 'FAILS'}")
print(f"C2 nulls max {nulls.max():.3f} (line 0.70); mean targets {targets.mean():.3f} - mean nulls {nulls.mean():.3f} = "
      f"{targets.mean() - nulls.mean():.3f} (line 0.25) -> {'PASSES' if c2 else 'FAILS'}")
print(f"C3 P/Q min {ctx.min():.3f} (line 0.95) -> {'PASSES' if c3 else 'FAILS'}")
print(f"C4 context on R1-R4 {[rung(rungs_on, k) for k in ('R1', 'R2', 'R3', 'R4')]}/{n}, R5 {r5_on}/{n} (off {r5_off}/{n}), "
      f"A after B min {min(ab):.3f}, hops min {min(hop):.3f} -> {'PASSES' if c4 else 'FAILS'}")
print(f"C5 largest control (context on) {ctrl:.3f} (line 0.55) -> {'PASSES' if c5 else 'FAILS'}")
print(f"context off: R1-R5 {[rung(rungs_off, k) for k in ('R1', 'R2', 'R3', 'R4', 'R5')]}/{n}")
print("ALL CLAIMS HOLD" if all((c1, c2, c3, c4, c5)) else "NOT ALL CLAIMS HOLD")
