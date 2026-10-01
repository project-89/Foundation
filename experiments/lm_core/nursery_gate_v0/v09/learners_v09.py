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


class StructuralGrowthV09(TwoSystemV09):
    """v0.9 D5: TRUE structural growth. The organism is exactly the base body until it recruits; recruitment APPENDS a
    new module (size = n_hidden / modules units) to the organism. The new units are wired as build_structure wires a
    hidden module: bonds to every P and L unit and within the module, none to other hidden modules. Bond values are a
    Hermitian Gaussian (as build_structure) drawn from a DEDICATED stream [spawn_seed, k] (org.rng is not touched).
    Scale: init_ph to P, init_scale elsewhere. The body becomes n_hidden + size, modules + 1, so mu/g/s, inhibition
    (lam) and the module index all include the new module. Until the first spawn the arm is bit-identical to fixed16.
    Recruitment fires where TwoSystemV09 would activate a dormant register: a novel cue finds no free register."""

    def __init__(self, *a, max_modules=32, spawn_seed=(2026, 9), **k):
        super().__init__(*a, n_alive0=None, grow=False, **k)
        self.max_modules, self.spawn_seed = max_modules, tuple(spawn_seed)

    def _spawn(self, org, regs):
        import dataclasses, math
        b = org.body
        size = b.n_hidden // b.modules
        N0 = org.N; N1 = N0 + size
        rng = np.random.default_rng([*self.spawn_seed, self.grown])
        new = np.arange(N0, N1)
        cols = np.concatenate([np.arange(32), new])                  # P (0-15), L (16-31), own module
        mask = np.zeros((N1, N1), dtype=bool); mask[:N0, :N0] = org.mask
        C = np.zeros((N1, N1), dtype=np.complex128); C[:N0, :N0] = org.C
        for a in new:
            for c in cols:
                if a != c:
                    mask[a, c] = mask[c, a] = True
        re = rng.standard_normal((size, len(cols)))
        im = rng.standard_normal((size, len(cols))) if b.hermitian else np.zeros((size, len(cols)))
        U = (re + 1j * im) / (math.sqrt(2.0) if b.hermitian else 1.0)
        scale = np.full(len(cols), b.init_scale); scale[:16] = b.init_ph
        for i, a in enumerate(new):
            for j, c in enumerate(cols):
                if a == c or (c in new and c < a):
                    continue
                v = scale[j] * U[i, j]
                C[a, c] = v
                C[c, a] = np.conj(v)
        org.C, org.mask = C, mask
        org.body = dataclasses.replace(b, n_hidden=b.n_hidden + size, modules=b.modules + 1)
        for name, val in (("committed", False), ("carved", False), ("streak", 0), ("n_acc", 0), ("last_use", 0), ("alive", True)):
            arr = getattr(self, name)
            setattr(self, name, np.append(arr, np.array([val], dtype=arr.dtype)))
        regs.append(new)                                              # the caller's register list sees the new module
        self.grown += 1
        return len(regs) - 1

    def address(self, org, cue, mask, regs):
        carved = np.flatnonzero(self.carved)
        free = np.flatnonzero(~self.carved)
        if not free.size and org.body.modules < self.max_modules:
            m = [self.key_match(org, cue, mask, regs[w]) for w in carved] if carved.size else [0.0]
            if max(m) < self.theta_new:                               # novel and no free register: GROW
                self._last_match = float(max(m))
                self._matches = {int(w): float(x) for w, x in zip(carved, m)} if carved.size else {}
                return self._spawn(org, regs), False
        return super().address(org, cue, mask, regs)
