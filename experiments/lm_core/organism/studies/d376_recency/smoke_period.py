"""Smoke test of recency_period (working tree): d369's world, FS4RXOST + recency_period 6, a short training; each slot's
usual gap (presentations) by the cue it serves, against the expected 2 x (DEPTH + 1) for targets."""
import json, os, sys, time
import numpy as np
H = "/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/studies/d369_history"
sys.path[:0] = [H]
import history_world as hw  # noqa
from lm_core.organism import gate, keys  # noqa
from lm_core.organism.organism import PRESENTATION_TU  # noqa
seed, depth, per_combo = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
O = "/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/studies"
extra = json.load(open(f"{O}/d368_fresh/decision_d367.json"))["extra"]
base = {"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit",
        "split_records": False, "split_inherit": False, "merge": False}
cfg = dict(hw.CORE, **base, **extra, registers=64, bank=384, recency_period=6)
K, T = 8, 2
world, fillers = hw.make_history_world(seed, K, depth, T, width=64)
org = gate.make_organism(cfg, world, seed, 0)
rng = np.random.default_rng([seed, 326])
combos = [(c, t) for c in range(K) for t in range(K, K + T)]
order = [cb for cb in combos for _ in range(per_combo)]; rng.shuffle(order)
t0 = time.time(); ok = 0
for c, t in order:
    n, m = world.present(c, rng, 1); org.learn_from_reward(n[0], m[0], lambda a, c=c: world.reward(c, a))
    for f in fillers:
        n, m = world.present(f, rng, 1); org.learn_from_reward(n[0], m[0], lambda a, f=f: world.reward(f, a))
    n, m = world.present(t, rng, 1); ok += org.learn_from_reward(n[0], m[0], lambda a, c=c, t=t: world.reward_after(c, t, a))[1]
b = org.body
print(f"seed {seed} depth {depth}: {len(order)} trials in {time.time()-t0:.0f}s, target acc {ok/len(order):.2f}")
cues = list(range(K)) + list(range(K, K + T)) + fillers
pat = {q: keys.cue_pattern(world.cue_codes[q], np.ones(64, bool)) for q in cues}
km = np.array([keys.all_key_matches(b.C, b, pat[q]) for q in cues])     # (cues, registers)
rows = {"context": [], "target": [], "filler": []}
for r in np.flatnonzero(org.filing.in_use):
    q = cues[int(np.argmax(km[:, r]))]
    kind = "context" if q < K else ("target" if q < K + T else "filler")
    if not np.isnan(b.cue_heard_t[r]):
        rows[kind].append(b.cue_period[r] / PRESENTATION_TU)
for k, v in rows.items():
    if v:
        v = np.array(v)
        print(f"  {k:8s} slots {len(v):2d}: usual gap {np.median(v):6.1f} presentations (range {v.min():.1f}-{v.max():.1f}); window 6x = {6*np.median(v):.0f}")
print(f"  expected for targets: {2*(depth+1)} presentations (window {12*(depth+1)}); contexts {K*(depth+1)}; fillers {depth+1}")
