"""ResonanceScaffold at birth: is the competition winner a function of the cue (repeatable across presentations)?"""
import sys, os
V15 = "/Users/parzival/workspace/foundation-v08/experiments/lm_core/nursery_gate_v0/v15"
sys.path[:0] = [V15, os.path.dirname(V15)]
import numpy as np
from collections import Counter
from living_scaffold import ResonanceScaffold
from minimal_scaffold import W1_BODY
from w1.organism_w1 import Body, Organism
from world1 import make_bandit_world
for seed in (101, 102):
    w = make_bandit_world(seed)
    sc = ResonanceScaffold(organism=Organism.grow(Body(**W1_BODY), [seed, 101], [seed, 202, 0]), codes=w.action_codes, hard_gate=False)
    rng = np.random.default_rng([seed, 7])
    for noisy in (False, True):
        wins = {}
        for c in w.cues("A")[:4]:
            if noisy:
                x, m = w.present(c, rng, 8)
            else:
                x, m = np.repeat(w.cue_codes[c][None], 8, 0), np.ones((8, 16), bool)
            wins[c] = Counter(sc.find_or_assign_register(x[k], m[k]) for k in range(8))
        print(seed, "noisy" if noisy else "exact", {c: dict(v) for c, v in wins.items()})
