"""11.195 (d388) quick functional smoke on the vocabulary world; from 11.181's (development; training only, no evaluation): the long world at DEPTH D, N trials,
the given extra; prints the target rate and the new counters every 40 trials. usage: quick_smoke.py SEED DEPTH N EXTRA"""
import json, os, sys, time
import numpy as np
ST = "/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/studies"
sys.path[:0] = [os.path.join(ST, "d388_vocab"), os.path.join(ST, "d378_long"), os.path.join(ST, "d369_history"), os.path.abspath(ST + "/../../..")]
import history_world_vocab as hwv  # noqa
import history_world as hw  # noqa
from lm_core.organism import gate  # noqa
seed, depth, n, extra = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), json.loads(sys.argv[4])
world, fillers = hwv.make_history_world_vocab(seed, 8, depth, 2, width=64)
from context_world_k import CORE  # noqa
org = gate.make_organism(dict(CORE, **extra), world, seed, 0)
rng = np.random.default_rng([seed, 326])
combos = [(c, t) for c in range(8) for t in range(8, 10)]
order = [combos[i] for i in rng.integers(len(combos), size=n)]
keys = ("family_up", "family_down", "family_fail", "family_unsure", "guard_family", "guard_spare", "guard_waits", "guard_unlit",
        "sibling_failures", "recruits_new", "recruits_existing", "recruit_none", "born_race", "born_novelty",
        "born_recruit", "born_split", "carved_events")
t0, right = time.time(), []
for i, (c, t) in enumerate(order):
    org.oracle_class = None
    x, m = world.present(c, rng, 1); org.learn_from_reward(x[0], m[0], lambda a, c=c: world.reward(c, a))
    for f in fillers:
        x, m = world.present(f, rng, 1); org.learn_from_reward(x[0], m[0], lambda a, f=f: world.reward(f, a))
    org.oracle_class = c % 4
    x, m = world.present(t, rng, 1)
    right.append(int(org.learn_from_reward(x[0], m[0], lambda a, c=c, t=t: world.reward_after(c, t, a))[1]))
    if (i + 1) % 40 == 0:
        st = org.filing.stats
        print(f"trial {i + 1}: targets {np.mean(right[-40:]):.2f} in use {int(org.filing.in_use.sum())} "
              + " ".join(f"{k}={st[k]}" for k in keys if k in st) + f" ({time.time() - t0:.0f}s)", flush=True)
