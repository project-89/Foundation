"""Time training pairs (perf_counter) of the context world with F2; package root given (reference copy or worktree).
usage: timepairs.py PKG_ROOT SEED K PER_COMBO EXTRA.json [max_pairs] -> prints s/pair and a checksum of the curve"""
import json, sys, time, hashlib
import numpy as np
root = sys.argv[1]
sys.path[:0] = [root]
from lm_core.organism import gate
from lm_core.organism.worlds import make_context_world_k
import lm_core.organism.dynamics as D
assert D.__file__.startswith(root), D.__file__
seed, K, per_combo = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
extra = json.load(open(sys.argv[5]))
max_pairs = int(sys.argv[6]) if len(sys.argv) > 6 else None
R = int(sys.argv[7]) if len(sys.argv) > 7 else 64
CORE = {"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": True,
        "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace",
        "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional",
        "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0,
        "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0,
        "bank": 384, "bank_source": "slots", "context_weight": 5.0, "context_split_bar": -0.3}
world = make_context_world_k(seed, K, 2, width=64)
cfg = dict(CORE, **extra); cfg["registers"] = R; cfg["bank"] = 6 * R
org = gate.make_organism(cfg, world, seed)
# warm the kernel (cache load) outside the timing: one tiny run on a throwaway copy of the state
st, br = org.substrate.state.copy(), org.substrate.bank_state.copy()
el = org.substrate.elapsed; bm = getattr(org.substrate, "bank_mean", None)
rng_state = org.body.rng.bit_generator.state; brng_state = org.substrate.bank_rng.bit_generator.state
org.substrate.run(2)
org.substrate.state, org.substrate.bank_state, org.substrate.elapsed = st, br, el
if bm is not None: org.substrate.bank_mean = bm
org.body.rng.bit_generator.state = rng_state; org.substrate.bank_rng.bit_generator.state = brng_state
rng = np.random.default_rng([seed, 326])
combos = [(c, t) for c in range(K) for t in (K, K + 1)]
order = [combo for combo in combos for _ in range(per_combo)]
rng.shuffle(order)
if max_pairs: order = order[:max_pairs]
curve = []
t0 = time.perf_counter()
for c, t in order:
    noisy, mask = world.present(c, rng, 1)
    org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
    noisy, mask = world.present(t, rng, 1)
    curve.append(int(org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))[1]))
el = time.perf_counter() - t0
h = hashlib.sha1(org.body.C.tobytes() + org.substrate.state.tobytes()).hexdigest()[:12]
print(f"{root.rsplit('/',1)[-1]:>18s} R={R} K={K} pairs={len(order)} {el/len(order):.4f} s/pair  curve={sum(curve)}  C+state sha1={h}", flush=True)
