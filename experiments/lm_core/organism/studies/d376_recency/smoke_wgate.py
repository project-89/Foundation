"""Smoke of write_gate "successor" (working tree): d369's world at DEPTH 4, X1 + write_gate, 160 trials; the gate each
kind of item meets at its onset (1 - T[prev, home]) over the last 32 trials."""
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
cfg = dict(hw.CORE, **base, **extra, registers=64, bank=384, recency_period=6, write_gate="successor")
world, fillers = hw.make_history_world(105, 8, 4, 2, width=64)
org = gate.make_organism(cfg, world, 105, 0)
rng = np.random.default_rng([105, 326])
combos = [(c, t) for c in range(8) for t in range(8, 10)]
order = [cb for cb in combos for _ in range(10)]; rng.shuffle(order)
gates = {"context": [], "filler": [], "target": []}
t0 = time.time(); ok = 0
def present(q, kind, reward, i):
    n, m = world.present(q, rng, 1)
    prev = org._prev_home
    r = org.learn_from_reward(n[0], m[0], reward)
    if i >= len(order) - 32 and prev is not None:
        gates[kind].append(1.0 - org.body.succ[prev, org.current_register])
    return r
for i, (c, t) in enumerate(order):
    present(c, "context", lambda a, c=c: world.reward(c, a), i)
    for f in fillers:
        present(f, "filler", lambda a, f=f: world.reward(f, a), i)
    ok += present(t, "target", lambda a, c=c, t=t: world.reward_after(c, t, a), i)[1]
print(f"{len(order)} trials {time.time()-t0:.0f}s acc {ok/len(order):.2f}; in use {int(org.filing.in_use.sum())}; mean gate "
      + ", ".join(f"{k} {np.mean(v):.2f}" for k, v in gates.items()) + " (expected about 0.88, 0, 0.5)")
