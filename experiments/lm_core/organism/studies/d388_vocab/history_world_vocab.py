"""d388 (DESIGN 11.195): the history world with a small filler VOCABULARY. The same world and evaluation as
history_world.py (context, DEPTH - 1 shared fillers, target; K context cues, T targets), except that the DEPTH - 1
filler positions are filled from V items (HISTORY_VOCAB, default 16) that recur: one fixed sequence per seed, drawn with
no immediate repeat, the same on every trial (the shared middle), each depth using its first DEPTH - 1 positions. So a
deep trial needs about V + K + T homes instead of DEPTH - 1 + K + T (the 64-item world needs 256 registers at 64 back),
and recurring items with ambiguous successors are closer to a real sequence. Imported after the other history worlds,
it installs this one in history_world in their place.
usage: python3 history_world_vocab.py SEED K DEPTH OUT.json PER_COMBO EXTRA_JSON [TARGETS]"""
import json
import os
import sys
from dataclasses import replace

import numpy as np

sys.path[:0] = [os.path.abspath(__file__ + "/../../d369_history"), os.path.abspath(__file__ + "/../../d378_long")]
import history_world as hw  # noqa: E402
import history_world_long  # noqa: E402,F401  (installs the 31-item world first; replaced below)
from lm_core.organism.worlds import N_ACTIONS, make_context_world_k  # noqa: E402

VOCAB = int(os.environ.get("HISTORY_VOCAB", "16"))
MAX_POSITIONS = 255


def make_history_world_vocab(seed, K, depth, T=2, width=64):
    """d369's make_history_world with DEPTH - 1 filler positions drawn from a vocabulary of VOCAB items (indices K + T
    ...; set "filler" = the items). Returns (world, the filler sequence, with repeats)."""
    world = make_context_world_k(seed, K, T, width=width)
    if depth == 1:
        return world, []
    if depth - 1 > MAX_POSITIONS:
        raise ValueError(f"DEPTH at most {MAX_POSITIONS + 1}")
    rng = np.random.default_rng([20261104, 388, seed, K, T, VOCAB])
    codes = rng.uniform(-np.pi, np.pi, size=(VOCAB, width))
    acts = rng.permutation(np.arange(VOCAB) % N_ACTIONS)
    items = list(range(K + T, K + T + VOCAB))
    seq = [int(rng.integers(VOCAB))]
    while len(seq) < MAX_POSITIONS:                          # no immediate repeat
        nxt = int(rng.integers(VOCAB - 1))
        seq.append(nxt if nxt < seq[-1] else nxt + 1)
    fillers = [items[i] for i in seq[: depth - 1]]
    rule = dict(world.rule)
    rule.update({f: int(a) for f, a in zip(items, acts)})
    world = replace(world, cue_codes=np.concatenate([world.cue_codes, codes]), rule=rule,
                    sets=dict(world.sets, filler=items))
    return world, fillers


hw.make_history_world = make_history_world_vocab

if __name__ == "__main__":
    hw.main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], int(sys.argv[5]), json.loads(sys.argv[6]),
            int(sys.argv[7]) if len(sys.argv) > 7 else 2)
