"""d386 (DESIGN 11.187): d378's long world made longer. The same world and evaluation as history_world.py (context,
DEPTH - 1 shared fillers, target; K context cues, T targets), with a filler pool of MAX_FILLERS = 63 items drawn from
their own stream, so DEPTH runs to 64. Every depth uses the same 63 items (the first DEPTH - 1). Imported after
history_world_long (which installs the 31-item world), it installs this one in history_world in its place.
usage: python3 history_world_long64.py SEED K DEPTH OUT.json PER_COMBO EXTRA_JSON [TARGETS]"""
import json
import os
import sys
from dataclasses import replace

import numpy as np

sys.path[:0] = [os.path.abspath(__file__ + "/../../d369_history"), os.path.abspath(__file__ + "/../../d378_long")]
import history_world as hw  # noqa: E402
import history_world_long  # noqa: E402,F401  (installs the 31-item world first; replaced below)
from lm_core.organism.worlds import N_ACTIONS, make_context_world_k  # noqa: E402

MAX_FILLERS = 63


def make_history_world_long64(seed, K, depth, T=2, width=64):
    """d369's make_history_world with a 63-item filler pool from its own stream (indices K + T ...; set "filler")."""
    world = make_context_world_k(seed, K, T, width=width)
    if depth == 1:
        return world, []
    if depth - 1 > MAX_FILLERS:
        raise ValueError(f"DEPTH at most {MAX_FILLERS + 1}")
    rng = np.random.default_rng([20261103, 386, seed, K, T])
    codes = rng.uniform(-np.pi, np.pi, size=(MAX_FILLERS, width))[: depth - 1]
    acts = rng.permutation(np.arange(MAX_FILLERS) % N_ACTIONS)[: depth - 1]
    fillers = list(range(K + T, K + T + depth - 1))
    rule = dict(world.rule)
    rule.update({f: int(a) for f, a in zip(fillers, acts)})
    world = replace(world, cue_codes=np.concatenate([world.cue_codes, codes]), rule=rule,
                    sets=dict(world.sets, filler=fillers))
    return world, fillers


hw.make_history_world = make_history_world_long64

if __name__ == "__main__":
    hw.main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], int(sys.argv[5]), json.loads(sys.argv[6]),
            int(sys.argv[7]) if len(sys.argv) > 7 else 2)
