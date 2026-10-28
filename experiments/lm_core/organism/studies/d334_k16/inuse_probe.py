"""d334 diagnosis (development): where the "in use" flag first parts from the slots' own key traces (in_use_cache_mismatch,
DESIGN 11.104's audit). Replays context_world_k.py's training exactly and, after every presentation, compares the flag
with "the key trace has grown past its birth size"; at the first disagreement prints the slot(s), both readings, the
slot's confidence, row and last use, and the filing events of that trial, then keeps going and reports each new
disagreement (a slot newly mismatched) until N pairs.
usage: python3 inuse_probe.py SEED K PER_COMBO N EXTRA_JSON"""
import json
import sys

import numpy as np

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate, keys  # noqa: E402
from lm_core.organism.worlds import make_context_world_k  # noqa: E402
sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../d326_context_scale")]
from context_world_k import CORE  # noqa: E402

seed, K, per_combo, N = (int(x) for x in sys.argv[1:5])
extra = json.loads(sys.argv[5])
world = make_context_world_k(seed, K, 2, width=64)
org = gate.make_organism(dict(CORE, **extra), world, seed)
body, f = org.body, org.filing
rng = np.random.default_rng([seed, 326])
combos = [(c, K + t) for c in range(K) for t in range(2)]
order = [cb for cb in combos for _ in range(per_combo)]
rng.shuffle(order)
birth = keys.birth_trace(body.width) + 1e-9


def grown():
    return body.key_weight.reshape(body.registers, -1).max(axis=1) > birth


known = set()
for i, (c, t) in enumerate(order[:N]):
    for cue, rew in ((c, lambda a, c=c: world.reward(c, a)), (t, lambda a, c=c, t=t: world.reward_after(c, t, a))):
        before = dict(f.stats)
        in_use_before = f.in_use.copy()
        noisy, mask = world.present(cue, rng, 1)
        action, ok = org.learn_from_reward(noisy[0], mask[0], rew)
        g = grown()
        bad = set(int(m) for m in np.flatnonzero(g != f.in_use))
        new = bad - known
        if new:
            ev = {k: v - before.get(k, 0) for k, v in f.stats.items() if v != before.get(k, 0)
                  and k not in ("in_use_checked", "outcome_lit")}
            print(f"pair {i} cue {cue} (context {c}, target {t}) winner {int(org.current_register)} ok {ok} events {ev}")
            for m in sorted(new):
                print(f"   slot {m}: in use {bool(f.in_use[m])} (before {bool(in_use_before[m])}), key trace grown "
                      f"{bool(g[m])} (max {body.key_weight.reshape(body.registers, -1)[m].max():.4f} vs birth "
                      f"{birth:.4f}), presentations {f.presentations[m]}, |W| {np.linalg.norm(body.ctx_w[m]):.2f}")
            sys.stdout.flush()
        known = bad
print("done", N, "pairs; mismatched now:", sorted(known))
