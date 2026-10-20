"""Minimal scaffold V2: split a register after repeated failed trials (reward-driven identity).

V1 plus one routing rule: when a register fails `confusion_threshold` trials in a row, the presentation that failed gets
a fresh register of its own (a new prototype; every other prototype stays) and the correction is written there. Only
trial outcomes count; corrective writes do not, and the label never routes. This is reward-driven identity, which
DESIGN 10 argues against (identity is coherence); it is kept as the measured comparison (DESIGN 11).
"""

from __future__ import annotations

import os
import sys
from dataclasses import dataclass, field

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from minimal_scaffold import W1_BODY, MinimalScaffold, episode  # noqa: E402,F401
from w1.organism_w1 import Body, Organism  # noqa: E402


@dataclass
class MinimalScaffoldV2(MinimalScaffold):
    confusion_threshold: int = 3
    confusion: dict = field(default_factory=dict)
    splits: int = 0

    def after_trial(self, reg: int, cue: np.ndarray, mask: np.ndarray, success: bool) -> int:
        if success:
            self.confusion[reg] = 0
            return reg
        self.confusion[reg] = self.confusion.get(reg, 0) + 1
        if self.confusion[reg] < self.confusion_threshold:
            return reg
        self.confusion[reg] = 0
        self.splits += 1
        if self._absorbed is not None and self._absorbed[0].register == reg:   # the failing presentation leaves
            p, x, m = self._absorbed                                           # the prototype that absorbed it
            p.S = p.S - np.where(m, np.exp(1j * x), 0.0)
        return self._allocate(np.asarray(cue).ravel(), np.asarray(mask, dtype=bool).ravel())


def build_v2(structure_seed, rng_seed, codes, triad: bool = False, **body_kwargs) -> MinimalScaffoldV2:
    organism = Organism.grow(Body(**{**W1_BODY, **body_kwargs}), structure_seed, rng_seed, triad=triad)
    return MinimalScaffoldV2(organism=organism, codes=np.asarray(codes))
