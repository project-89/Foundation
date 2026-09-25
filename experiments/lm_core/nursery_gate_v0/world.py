"""World W0, milestone 1: learning to predict consequences from noisy cues.

The organism never receives an answer label for an action. Each episode it is shown a noisy,
partially masked cue, responds, and the world then reveals what followed (an outcome pattern
on the output slot). Truth (the cue->outcome rule) lives only here, never in organism state.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

N_OUTCOMES = 4
CUES_PER_SET = 6


@dataclass(frozen=True)
class World:
    cue_codes: np.ndarray        # (12, 16): set A = 0..5, set B = 6..11
    outcome_codes: np.ndarray    # (4, 16) on the output slot
    rule: dict                   # cue index -> outcome index
    kappa: float = 4.0           # von Mises cue noise concentration
    mask_frac: float = 1.0 / 3.0 # fraction of sensory sites unclamped per presentation

    def cues(self, which: str) -> list[int]:
        return list(range(0, 6)) if which == "A" else list(range(6, 12))

    def present(self, cue: int, rng: np.random.Generator, n: int = 1):
        code = self.cue_codes[cue]
        noisy = (code[None, :] + rng.vonmises(0.0, self.kappa, size=(n, 16)) + np.pi) % (2 * np.pi) - np.pi
        mask = np.ones((n, 16), dtype=bool)
        k = int(round(self.mask_frac * 16))
        for row in range(n):
            mask[row, rng.choice(16, size=k, replace=False)] = False
        return noisy, mask

    def consequence(self, cue: int) -> np.ndarray:
        return self.outcome_codes[self.rule[cue]]


def make_world(seed: int) -> World:
    rng = np.random.default_rng([20260925, seed])
    cue_codes = rng.uniform(-np.pi, np.pi, size=(12, 16))
    outcome_codes = rng.uniform(-np.pi, np.pi, size=(N_OUTCOMES, 16))
    rule = {c: c % N_OUTCOMES for c in range(0, 6)}                       # A uses all 4 outcomes
    rule.update({c: (3 * (c - 6) + 1) % N_OUTCOMES for c in range(6, 12)}) # B: a different map
    return World(cue_codes=cue_codes, outcome_codes=outcome_codes, rule=rule)
