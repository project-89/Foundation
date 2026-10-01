"""Nursery organism v0.9 (dev): v0.8 + register recruitment (growth).

The body carries a larger hidden pool (registers = modules). Only `n_alive` registers are ALIVE; dormant registers
are never carved, never matched, and are quenched like every non-engaged register (engage() quenches all registers
but the engaged one; organ settles quench the whole hidden layer), so a dormant register is dynamically absent.
Addressing is v0.7's rule restricted to alive registers. When a novel cue finds no free alive register:
  grow=False  v0.7/v0.8 behaviour among the alive registers (recycle the least-recently-used uncommitted register,
              or answer from the organ when all are committed);
  grow=True   activate the next dormant register (recruitment) instead, until the pool is exhausted.
With n_alive0 = pool size and grow=False this is exactly v0.8 on the larger body (the matched-capacity control)."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "v08"))
from learners_v08 import TwoSystemV08  # noqa: E402


class TwoSystemV09(TwoSystemV08):
    def __init__(self, *a, n_alive0=None, grow=False, **k):
        super().__init__(*a, **k)
        self.n_alive0, self.grow = n_alive0, grow
        self.alive = None
        self.grown = 0

    def _regs(self, org):
        regs = super()._regs(org)
        if self.alive is None:
            n = len(regs) if self.n_alive0 is None else min(self.n_alive0, len(regs))
            self.alive = np.zeros(len(regs), dtype=bool)
            self.alive[:n] = True
        return regs

    def address(self, org, cue, mask, regs):
        carved = np.flatnonzero(self.carved & self.alive)
        self._last_match, self._matches = 0.0, {}
        if carved.size:
            m = np.array([self.key_match(org, cue, mask, regs[w]) for w in carved])
            self._last_match = float(m.max())
            self._matches = {int(w): float(x) for w, x in zip(carved, m)}
            if m.max() >= self.theta_new:
                return int(carved[int(m.argmax())]), True
        free = np.flatnonzero(~self.carved & self.alive)
        if free.size:
            return int(free[0]), False
        if self.grow and (~self.alive).any():                 # recruitment: a novel cue and no free alive register
            w = int(np.flatnonzero(~self.alive)[0])
            self.alive[w] = True
            self.grown += 1
            return w, False
        unc = np.flatnonzero(~self.committed & self.alive)
        if not unc.size:
            return -1, False
        w = int(unc[np.argmin(self.last_use[unc])])
        self.carved[w], self.streak[w], self.n_acc[w] = False, 0, 0
        C = org.C.copy()
        C[np.ix_(regs[w], np.arange(16, 32))] = 0.0
        C[np.ix_(np.arange(16, 32), regs[w])] = 0.0
        org.C = C
        self.recycled += 1
        return w, False
