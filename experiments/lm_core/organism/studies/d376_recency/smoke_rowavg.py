"""Smoke of row_average (working tree): d369's world at DEPTH 4, X1 + row_average 0.02, a short training; the rows'
write counts and the steps they reached."""
import json, sys, time
import numpy as np
H = "/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/studies/d369_history"
sys.path[:0] = [H]
import history_world as hw  # noqa
from lm_core.organism import gate  # noqa
O = "/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/studies"
extra = json.load(open(f"{O}/d368_fresh/decision_d367.json"))["extra"]
base = {"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit",
        "split_records": False, "split_inherit": False, "merge": False}
cfg = dict(hw.CORE, **base, **extra, registers=64, bank=384, recency_period=6, row_average=0.02)
world, fillers = hw.make_history_world(105, 8, 4, 2, width=64)
org = gate.make_organism(cfg, world, 105, 0)
rng = np.random.default_rng([105, 326])
combos = [(c, t) for c in range(8) for t in range(8, 10)]
order = [cb for cb in combos for _ in range(8)]; rng.shuffle(order)
t0 = time.time(); ok = 0
for c, t in order:
    n, m = world.present(c, rng, 1); org.learn_from_reward(n[0], m[0], lambda a, c=c: world.reward(c, a))
    for f in fillers:
        n, m = world.present(f, rng, 1); org.learn_from_reward(n[0], m[0], lambda a, f=f: world.reward(f, a))
    n, m = world.present(t, rng, 1); ok += org.learn_from_reward(n[0], m[0], lambda a, c=c, t=t: world.reward_after(c, t, a))[1]
w = org.body.row_writes[org.filing.in_use]
print(f"{len(order)} trials {time.time()-t0:.0f}s acc {ok/len(order):.2f}; in use {int(org.filing.in_use.sum())}; row writes "
      f"median {np.median(w):.0f} max {w.max():.0f}; step reached at the median {max(0.02, 1/(np.median(w)+2)):.3f}")
