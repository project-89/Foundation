"""Is the filing's "in use" flag a cache of the slot's own key trace? (DESIGN 11.104; a check, no claim.)
At every learning search of a context-world run (the fully physical options), compare filing.in_use with "the slot's
key trace has grown past its birth size" (keys.birth_trace), and count mismatches.
usage: python3 check_in_use.py SEED PER_COMBINATION"""
import sys

import numpy as np

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate, keys  # noqa: E402
from lm_core.organism.organism import Organism  # noqa: E402
from lm_core.organism.worlds import make_context_world  # noqa: E402

CORE = {"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": True,
        "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace",
        "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional",
        "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0,
        "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384,
        "bank_source": "slots", "context_weight": 5.0, "context_split_bar": -0.3, "context_consistency": 0.0,
        "context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit",
        "split_recency": "unit", "split_records": False, "split_inherit": False, "merge": False,
        "context_rule": "leaky"}
seed, per = int(sys.argv[1]), int(sys.argv[2])
checks = {"searches": 0, "mismatch": 0, "min_margin": np.inf}
original = Organism._route


def checked(self, *a, **k):
    out = original(self, *a, **k)
    body, f = self.body, self.filing
    trace = body.key_weight.reshape(body.registers, -1).max(axis=1)
    grown = trace > keys.birth_trace(body.width) + 1e-9
    checks["searches"] += 1
    checks["mismatch"] += int(np.sum(grown != f.in_use))
    if f.in_use.any():
        checks["min_margin"] = min(checks["min_margin"], float((trace[f.in_use] - keys.birth_trace(body.width)).min()))
    return out


Organism._route = checked
world = make_context_world(seed, width=64)
org = gate.make_organism(CORE, world, seed)
rng = np.random.default_rng([seed, 318])
order = [(c, t) for c in (0, 1) for t in (2, 3) for _ in range(per)]
rng.shuffle(order)
for c, t in order:
    n, m = world.present(c, rng, 1)
    org.learn_from_reward(n[0], m[0], lambda a, c=c: world.reward(c, a))
    n, m = world.present(t, rng, 1)
    org.learn_from_reward(n[0], m[0], lambda a, c=c, t=t: world.reward_after(c, t, a))
print(f"seed {seed}: {checks['searches']} searches, {checks['mismatch']} mismatches (slot x search), in use "
      f"{int(org.filing.in_use.sum())}, smallest grown margin among slots in use {checks['min_margin']:.4f}, "
      f"splits {org.filing.stats.get('context_splits', 0)}")
