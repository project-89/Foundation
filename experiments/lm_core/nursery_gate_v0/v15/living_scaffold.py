"""The minimal scaffold's mechanisms on the living substrate (DESIGN 11): one continuous trajectory, never reset.

LivingScaffold     a presentation is a free gap then a clamp window, starting from wherever the substrate is; the EP
                   write uses two further windows of the same trajectory, the clamp still on, with the L nudge +nu then
                   -nu (sequential centered EP: no cloned states, no shared noise). Engagement is the excitability
                   quench only (no coupling gate). Routing is still the prototype table. Evaluation is experience too:
                   it advances the same trajectory (with its own noise stream), without writes.
ResonanceScaffold  no prototype table: the cue is clamped with every register excitable, inhibition between modules
                   lets the most strongly driven register win (the W1 RewardSegEP winner rule, without its vigilance
                   search and CRM key formation), and that winner is engaged for the read. The label never routes.
"""

from __future__ import annotations

import os
import sys
from collections import Counter
from dataclasses import dataclass, field

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from living_substrate import LivingSubstrate  # noqa: E402
from minimal_scaffold import MinimalScaffold  # noqa: E402
from w1.organism_w1 import N_L, N_P, pair_moments  # noqa: E402


@dataclass
class LivingScaffold(MinimalScaffold):
    window: int = 800            # steps per clamp window (as phys.query_steps): (window - record) to follow, then record
    record: int = 200            # recorded steps at the end of a window, every 4 steps (50 samples)
    gap: int = 100               # free steps before each presentation
    hard_gate: bool = False
    engaged: Counter = field(default_factory=Counter)

    def __post_init__(self):
        super().__post_init__()
        self.sub = LivingSubstrate.start(self.organism, 1, rng=self.organism.rng)

    def _window(self, reg, cue, mask, target=None, nudge=0.0, rng=None):
        """Clamp (and nudge) from the current state; reg None = every register excitable."""
        mu = None if reg is None else self.engage(reg)
        self.sub.run(self.window - self.record, cue, mask, target, nudge, mu_extra=mu, rng=rng)
        rec = self.sub.run(self.record, cue, mask, target, nudge, mu_extra=mu, rng=rng, record_every=4)
        return self.sub.w.copy(), rec

    def _settle(self, reg, cue, mask, target=None, nudge=0.0, rng=None):
        self.engaged[reg] += 1
        self.sub.run(self.gap, rng=rng)
        return self._window(reg, cue, mask, target, nudge, rng)

    def _contrast(self, cue, mask, target, reg):
        _, s_to = self._window(reg, cue, mask, target, +self.nu)
        _, s_aw = self._window(reg, cue, mask, target, -self.nu)
        return (pair_moments(s_to) - pair_moments(s_aw)) / (2.0 * self.nu), None


@dataclass
class ResonanceScaffold(LivingScaffold):
    def find_or_assign_register(self, cue, mask, learn: bool = True, rng=None) -> int:
        self._absorbed = None
        self.sub.run(self.gap, rng=rng)
        _, rec = self._window(None, np.atleast_2d(cue), np.atleast_2d(mask), rng=rng)
        act = np.abs(rec[:, 0, N_P + N_L:]).reshape(len(rec), self.n_registers, -1).mean(axis=(0, 2))
        return int(np.argmax(act))

    def _settle(self, reg, cue, mask, target=None, nudge=0.0, rng=None):
        """The competition window already followed the gap; the engaged read continues the same trajectory."""
        self.engaged[reg] += 1
        return self._window(reg, cue, mask, target, nudge, rng)
