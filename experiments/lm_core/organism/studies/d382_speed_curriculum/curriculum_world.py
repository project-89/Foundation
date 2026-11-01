"""d382 / DESIGN 11.168: the curriculum. The same organism first learns DEPTH 8 (PER1 pairs per combination, on the
DEPTH 32 world's first seven fillers, which are DEPTH 8's own: make_history_world_long takes them from one stream;
its own shuffle and noise-free cue stream default_rng([seed, 382])), then d369's history_world.main runs its DEPTH 32
training and evaluation on it unchanged (the long world, as probe_trace2 installs it).
usage: python3 curriculum_world.py SEED K DEPTH OUT PER_COMBO EXTRA_JSON PER1"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ("d378_long", "d369_history", "d326_context_scale"):
    sys.path.insert(0, os.path.join(HERE, "..", d))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "../../../..")))
os.chdir(os.path.join(HERE, "..", "d378_long"))
import history_world_long  # noqa: E402,F401  (installs the long world in history_world)
import history_world as hw  # noqa: E402
from lm_core.organism import gate  # noqa: E402

DEPTH1 = 8
PER1 = int(sys.argv[7])
_make = gate.make_organism
made = []


def make(config, world, seed, tag):
    org = _make(config, world, seed, tag)
    made.append(org)
    if len(made) > 1:                                   # evaluation copies: as built
        return org
    K, T = 8, 2
    fillers = sorted(world.sets["filler"])[:DEPTH1 - 1]
    rng = np.random.default_rng([seed, 382])
    combos = [(c, t) for c in range(K) for t in range(K, K + T)]
    order = [x for x in combos for _ in range(PER1)]
    rng.shuffle(order)
    wins = 0
    for c, t in order:
        org.oracle_class = None
        noisy, mask = world.present(c, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
        for f in fillers:
            noisy, mask = world.present(f, rng, 1)
            org.learn_from_reward(noisy[0], mask[0], lambda a, f=f: world.reward(f, a))
        org.oracle_class = c % 4
        noisy, mask = world.present(t, rng, 1)
        wins += int(org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))[1])
    print(f"curriculum: DEPTH {DEPTH1}, {len(order)} trials, targets {wins / len(order):.3f}", flush=True)
    return org


gate.make_organism = make
hw.main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], int(sys.argv[5]), json.loads(sys.argv[6]))
