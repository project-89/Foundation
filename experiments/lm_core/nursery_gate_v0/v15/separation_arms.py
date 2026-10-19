"""d192: keep a near-copy's original in its register (separation report P2 + P5, on d190's index values = P4).

Why (research_night/separation, 2026-10-19; DESIGN.md 9.5): R4's loss is RELOCATION. A's memory leaves its register while
B (its near-copies) is learned, through (1) eviction-gate releases, which pick the least recently used committed
register and so an A register (A cues are not presented during B); (2) demotion after an undecided identity decision;
(3) a positive 'changed' on copies above 0.9 overlap; (4) a reopen with no identity test when the register has fewer
than 3 own observations (`_confirm_change__V014h`: `len(own) < 3 -> True`). Across 177 runs, kept falls about
0.07-0.08 per relocation event, and the notebook twin, with the same training, relocates nothing it loses. Registers
alone already read A at about the drive-argmax limit (0.91) while both memories stay in registers.

Two guards, every threshold from the L1 law (L1Law.lean, SpineRead.lean) and the protected overlap rho0:
  NEAR-BAND RELEASE GUARD (P2). A presentation is "related" to register v when its match to v's own centroid lies
  above P95_OTHER (the 95 % tail of unrelated-cue matches, the lower edge of theta_join) and "not v's own stimulus"
  when it lies below theta_hi(n) = (1 + rho0)/2 * S(n), the midpoint of the same-stimulus match S(n) and the protected
  near-copy match rho0 S(n) (SpineRead.sNear). (i) The gate never releases a register whose own centroid the newcomer
  matches at P95_OTHER or more (the shipped NEAR_RELEASE_GUARD used theta_new = 0.5 and never fired, DESIGN 5.10).
  (ii) After every episode, each committed register the presentation drives in the near band [P95_OTHER, theta_hi(n))
  (other than the register that just answered correctly) gets near_seen[v] = clock. `_contested__V014p` already
  protects a register near-seen within twice the stale window; nothing in v15 wrote near_seen.
  NO UNTESTED REOPEN (P5). A committed register with fewer than 3 own observations is protected on a failure instead
  of reopening (it has no evidence for an identity test, and `_demote` cannot keep a backup below 3 examples).

Accounting: both are controller rules on currents the read already measures (key matches); the guard changes which
memory the gate releases, not how memories are read. The arm keeps d190's read (index values)."""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from learner_v015 import P95_OTHER, S_law  # noqa: E402
from index_value_arms import IndexValueReadU3  # noqa: E402


class NoUntestedReopenMixin:
    """P5: with fewer than 3 own observations a failure is protected instead of reopening the register untested."""

    def _confirm_change(self, w):
        own = getattr(self, 'own_list', {}).get(w, [])
        if len(own) < 3:
            self.untested_protects = getattr(self, 'untested_protects', 0) + 1
            return False
        return super()._confirm_change(w)


class NearGuardMixin:
    """P2: the near-band release guard (gate) and the near-seen trace (contested set)."""
    RHO0 = 0.9                                         # the identity guard's protected overlap (identity_tables.py)

    def _theta_hi(self, n):
        return 0.5 * (1.0 + self.RHO0) * float(S_law(max(int(n), 1)))

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        a, r = super().episode(org, cue_idx, cue, mask, world, reward_fn)
        if not self.frozen and self.committed is not None:
            self._mark_near(org, cue, mask, r)
        return (a, r)

    def _mark_near(self, org, cue, mask, r):
        regs = self._regs(org)
        w_eng = int(getattr(self, '_last_w', -1))
        own = getattr(self, 'own_list', {}) or {}
        ns = getattr(self, 'near_seen', {}) or {}
        for v in np.flatnonzero(self.carved & self.committed):
            v = int(v)
            if v == w_eng and r:
                continue
            m = float(self.key_match(org, cue, mask, regs[v]))
            n = len(own.get(v, []) or []) or int(self.n_acc[v])
            if P95_OTHER <= m < self._theta_hi(n):
                ns[v] = int(self.clock)
                self.near_marks = getattr(self, 'near_marks', 0) + 1
        self.near_seen = ns

    def _evict_gate(self, org, cue, mask, regs):
        from learner_v015 import unit_obs
        self._gate_u = unit_obs(cue[0], mask[0])       # the newcomer, for the release guard
        try:
            return super()._evict_gate(org, cue, mask, regs)
        finally:
            self._gate_u = None

    def _try_release(self, org, regs):
        """`_try_release__V014i` with the guard at P95_OTHER (and always on)."""
        ep = getattr(self, '_sleep_epoch', 0)
        cache = getattr(self, '_rel_cache', {})
        contested = self._contested()
        cands = sorted((int(v) for v in np.flatnonzero(self.carved & self.committed) if int(v) not in contested),
                       key=lambda v: self.last_use[v])
        tried = 0
        for v in cands:
            if tried >= self.RELEASE_TRIES:
                break
            if cache.get(v) == ep:
                continue
            t = getattr(self, 'mem_action', {}).get(v)
            ex = [e for e in getattr(self, 'own_raw', {}).get(v, []) if e[2] == t]
            if t is None or len(ex) < self.PROT_KEEP:
                continue
            gu = getattr(self, '_gate_u', None)
            own_v = getattr(self, 'own_list', {}).get(v)
            if gu is not None and own_v:
                cv = np.sum(own_v, axis=0)
                if abs(np.vdot(cv / max(np.linalg.norm(cv), 1e-12), gu)) >= P95_OTHER:
                    self.near_release_guarded = getattr(self, 'near_release_guarded', 0) + 1
                    continue                           # the newcomer is related to this memory: keep it a register
            tried += 1
            if int((self._organ_answers(org, ex) == t).sum()) >= self.CONSOL_OK:
                self._release(org, regs, v, ex, t)
                return v
            cache[v] = ep
        self._rel_cache = cache
        self.release_refused = getattr(self, 'release_refused', 0) + 1
        self.contested_kept = getattr(self, 'contested_kept', 0) + int(bool(contested))
        return None


class NearGuardIndexValueU3(NoUntestedReopenMixin, NearGuardMixin, IndexValueReadU3):
    """d192: d190 (index values, P4) + the near-band release guard and near-seen trace (P2) + no untested reopen (P5)."""
