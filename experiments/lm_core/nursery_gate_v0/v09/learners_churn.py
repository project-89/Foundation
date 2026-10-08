"""v0.9 dev (D6): register-churn levers on the v0.8 candidate (dev seeds only; see DESIGN.md D6).

Diagnosis (D2/D5 + this file's header): with more cues than registers, recycling the least-recently-used UNCOMMITTED
register is the textbook worst case for a cyclic access pattern larger than the cache: every register is evicted just
before its cue returns, so nothing reaches commit_streak (A24 fixed16: ~1,000 recycles in 2,304 episodes). Separately,
single-presentation addressing has an irreducible false-novel floor (A2/A4/A6), and every false-novel decision carves.

Every lever acts ONLY on the novel branch of the address decision (familiar presentations are untouched) and, when it
declines to carve, routes the presentation to the existing no-register path (organ answers with the hidden layer
quenched; the presentation is archived with reg -1 when rewarded, exactly v0.7's all-committed path):
  none        v0.8 candidate (regression: identical to D5 fixed16)
  staleonly   EVICTION GUARD: recycle only an uncommitted register idle for >= stale_k episodes; otherwise no register
  strike2     TWO STRIKES: a novel-read presentation carves only if it matches (raw masked-cue cosine >= theta_pend) a
              pending entry, i.e. an earlier novel-read presentation that FAILED; otherwise it goes to the organ and,
              if it fails, joins the pending buffer (FIFO, pend_cap)
  organfirst  ORGAN FIRST: a novel-read presentation goes to the organ when the organ's own settle (registers quenched)
              is confident (>= tau_conf) and the cue matches no pending failure; a confident organ answer that FAILS
              joins the pending buffer, so the cue carves on its next novel-read presentation
theta_pend 0.475 was set from W1 noise statistics before any organism run (dev seeds 101-104, single noisy
presentation vs a buffer of 8 other-cue presentations: ~20% total error at the best threshold). The pending buffer
stores raw cue phasors (literal; counted as learner bytes in any registered version). Instrumentation (never used for
decisions): the true cue of each pending entry and of each pending match."""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from learners_v09 import TwoSystemV09  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "w1"))
from learners_w1 import STEPS  # noqa: E402
from organism_w1 import L, init_state, langevin  # noqa: E402


def _phasor(cue, mask):
    u = np.where(mask[0], np.exp(1j * cue[0]), 0.0)
    return u / max(np.linalg.norm(u), 1e-12)


class ChurnV09(TwoSystemV09):
    def __init__(self, *a, churn="none", stale_k=48, theta_pend=0.475, pend_cap=32, **k):
        super().__init__(*a, n_alive0=None, grow=False, **k)
        self.churn, self.stale_k, self.theta_pend, self.pend_cap = churn, stale_k, theta_pend, pend_cap
        self.pending = []                      # (phasor, true cue -- instrumentation only)
        self.n_deferred, self.n_refused_evict, self.n_pend_carve, self.n_pend_carve_true = 0, 0, 0, 0
        self.n_organ_conf_defer = 0
        self._defer, self._cue_idx, self._world = False, -1, None

    # ---- churn levers on the novel branch ----------------------------------------------------------------
    def _pending_match(self, cue, mask):
        if not self.pending:
            return None
        u = _phasor(cue, mask)
        s = np.array([abs(np.vdot(p, u)) for p, _ in self.pending])
        j = int(s.argmax())
        return j if s[j] >= self.theta_pend else None

    def _organ_conf(self, org, cue, mask, regs):
        if org.T is None or self._world is None:
            return 0.0
        q = np.zeros(org.N)
        q[org.body.hidden] -= self.quench
        B = self.reps
        cue_b, mask_b = np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0)
        free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=q)
        codes = self._world.action_codes
        th = np.angle(free[:, L])
        return float(np.abs(np.mean(np.exp(1j * (th[:, None, :] - codes[None, :, :])), axis=2)).max(axis=1).mean())

    def _carve_from_pending(self, j):
        self.n_pend_carve += 1
        self.n_pend_carve_true += int(self.pending[j][1] == self._cue_idx)
        del self.pending[j]

    def address(self, org, cue, mask, regs):
        if self.churn == "none":
            return super().address(org, cue, mask, regs)
        carved = np.flatnonzero(self.carved & self.alive)
        self._last_match, self._matches = 0.0, {}
        if carved.size:
            m = np.array([self.key_match(org, cue, mask, regs[w]) for w in carved])
            self._last_match = float(m.max())
            self._matches = {int(w): float(x) for w, x in zip(carved, m)}
            if m.max() >= self.theta_new:
                return int(carved[int(m.argmax())]), True
        # ---- novel-read presentation ----
        if self.churn in ("strike2", "organfirst"):
            j = self._pending_match(cue, mask)
            if j is None:
                if self.churn == "strike2":
                    self._defer = True
                    return -1, False
                if self._organ_conf(org, cue, mask, regs) >= self.tau_conf:
                    self._defer = True
                    self.n_organ_conf_defer += 1
                    return -1, False
            else:
                self._carve_from_pending(j)
        free = np.flatnonzero(~self.carved & self.alive)
        if free.size:
            return int(free[0]), False
        unc = np.flatnonzero(~self.committed & self.alive)
        if self.churn == "staleonly" and unc.size:
            stale = unc[self.clock - self.last_use[unc] >= self.stale_k]
            if not stale.size:
                self.n_refused_evict += 1
                self._defer = True
                return -1, False
            unc = stale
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

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        self._defer, self._cue_idx, self._world = False, int(cue_idx), world
        a, r = super().episode(org, cue_idx, cue, mask, world, reward_fn)
        if self._defer:
            self.n_deferred += 1
            if not r and self.churn in ("strike2", "organfirst"):
                self.pending.append((_phasor(cue, mask), int(cue_idx)))
                if len(self.pending) > self.pend_cap:
                    self.pending.pop(0)
        return a, r

    def churn_summary(self):
        return {"churn": self.churn, "recycled": int(self.recycled), "carved": int(self.carved.sum()),
                "committed": int(self.committed.sum()), "deferred": self.n_deferred,
                "refused_evict": self.n_refused_evict, "pend_carve": self.n_pend_carve,
                "pend_carve_true": self.n_pend_carve_true, "organ_conf_defer": self.n_organ_conf_defer,
                "protected_failures": int(self.protected_failures), "archive_reg_minus1":
                    int(sum(e["reg"] == -1 for e in self.archive)), "archive": len(self.archive)}
