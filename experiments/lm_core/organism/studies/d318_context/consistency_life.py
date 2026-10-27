"""d318 calibration (DESIGN 11.98; no claim): the bias-corrected consistency of each memory's success contexts at the
end of a Gate life (cues in random order), to set the consistency mapping against the context world's (0.71-1.00).
usage: python3 consistency_life.py SEED W"""
import sys

import numpy as np

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402
from lm_core.organism.organism import OUTCOME_CONTEXT_RATE, Organism  # noqa: E402
from context_world import CORE  # noqa: E402

seed, w = int(sys.argv[1]), float(sys.argv[2])
LAST = [None]
_learn = Organism.learn_from_reward


def learn(self, *a, **k):
    LAST[0] = self
    return _learn(self, *a, **k)


Organism.learn_from_reward = learn
gate.part_life(seed, dict(CORE, context_weight=w, context_split_bar=-0.3))
org = LAST[0]
n = org.body.context_success_n
size = np.linalg.norm(org.body.context_success, axis=1) / np.maximum(1 - (1 - OUTCOME_CONTEXT_RATE) ** n, 1e-12)
used = np.flatnonzero(org.filing.in_use & (n > 0))
print(f"seed {seed}: {len(used)} memories with successes; consistency deciles "
      f"{np.percentile(size[used], [10, 25, 50, 75, 90]).round(3).tolist()}; successes median {np.median(n[used]):.0f}")
