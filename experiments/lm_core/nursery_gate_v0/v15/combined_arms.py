"""d193/d194: the separation report's levers together (DESIGN.md 9.5): P1 the angular identity statistic (angular_arms), P2 the
near-band release guard and near-seen trace, P5 no untested reopen (separation_arms), on d190's index values (P4,
index_value_arms). Every threshold is derived: the identity tables from the W1 world model and rho0 (P1), the release
and near-seen bands from the L1 law (P95_OTHER and (1 + rho0)/2 S(n)), the index read from V4's margin.
d193a: P1 alone on d187b (angular_arms.AngularIdentityU3) is the ablation."""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from angular_arms import AngularIdentityU3  # noqa: E402
from separation_arms import NoUntestedReopenMixin, NearGuardMixin  # noqa: E402
from index_value_arms import IndexValuesMixin, _drive_index_values  # noqa: E402


class SeparationLeversU3(NoUntestedReopenMixin, NearGuardMixin, IndexValuesMixin, AngularIdentityU3):
    """d193: P1 + P2 + P4 + P5."""
    respond = _drive_index_values


class SplitRoomMixin:
    """P6 (room for splits): a split decided while every register is carved never takes effect, because
    `address__V014a` allocates a split target only from free registers (DESIGN.md 9.4: world 102's split had no
    register). After each episode, if some split has no target yet and no register is free, make room the way the
    eviction gate does for a newcomer: recycle the stalest uncommitted register idle for the stale window, else release
    a committed memory the store answers (CONSOL_OK, with P2's guard and contested set). Nothing is tuned: the stale
    window and the release test are the gate's own."""

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        a, r = super().episode(org, cue_idx, cue, mask, world, reward_fn)
        if not self.frozen and self.committed is not None:
            self._make_split_room(org)
        return (a, r)

    def _make_split_room(self, org):
        sp = getattr(self, 'splits', {}) or {}
        sr = getattr(self, 'split_reg', {}) or {}
        pending = any(bool(self.carved[int(w)]) and (int(w), j) not in sr for w, lst in sp.items() for j in range(len(lst)))
        if not pending or (~np.asarray(self.carved, bool)).any():
            return
        regs = self._regs(org)
        unc = np.flatnonzero(~np.asarray(self.committed, bool) & np.asarray(self.carved, bool))
        stale = unc[self.clock - self.last_use[unc] >= self._stale_k()] if unc.size else unc
        if stale.size:
            v = int(stale[np.argmin(self.last_use[stale])])
            self._free_register(org, v)
            self.split_room_recycles = getattr(self, 'split_room_recycles', 0) + 1
            return
        v = self._try_release(org, regs)
        if v is not None:
            self.split_room_releases = getattr(self, 'split_room_releases', 0) + 1


class SplitRoomLeversU3(SplitRoomMixin, SeparationLeversU3):
    """d194: d193 + room for pending splits (P6-room)."""


from store_evidence_arms import EvidenceRidgeMixin  # noqa: E402


class EvidenceLeversU3(EvidenceRidgeMixin, SplitRoomLeversU3):
    """d196: d194 + the slow store's ridge by evidence maximization (store_evidence_arms; offline on 8 captured
    capacity states: store-only 0.783 -> 0.834 on all cues, 0.826 -> 0.887 on store-held cues, 8/8)."""


from control_arms import NoiseReplicaMixin  # noqa: E402


class EvidenceLeversNoise1U3(NoiseReplicaMixin, EvidenceLeversU3):
    """d196 noise replicate k = 1 (control_arms.NoiseReplicaMixin)."""
    NOISE_K = 1


class EvidenceLeversNoise2U3(NoiseReplicaMixin, EvidenceLeversU3):
    """d196 noise replicate k = 2."""
    NOISE_K = 2



class EvidenceLeversExclusiveU3(EvidenceLeversU3):
    """d197: a read twin of d196 (identical training) with an EXCLUSIVE excess winner-take-all (excess_wta 0): only the
    register with the best size-aware excess settles. d196's near-copy losses are partial (read mixing: an A presentation
    reaches a young near-copy register within the 0.05 band about half the time, since its excess is only
    -(1 - rho_c) S(n_S)), and SpineRead.protected_nearCopies_resolved with presentation noise leaves no positive band
    that resolves young near-copy registers: the derived band is 0."""
    DI_KW = dict(EvidenceLeversU3.DI_KW, excess_wta=0.0)



class EvidenceLeversNoOrganFamU3(EvidenceLeversU3):
    """d198: a read twin of d196 (identical training) with the rule organ OFF in the register branch (r_fam 0; knob
    R03, hand-set at 2). d197 (exclusive WTA) did not move d196's partial near-copy losses, so the read's competition
    among registers is not the cause. Hypothesis: T_rule, a smooth map rebuilt from prototypes, leans toward S's
    answers near A's inputs once S is well learned (d196 trains S in its own registers: split routes 17-58), and at
    gain 2 it flips A's register settle about half the time. Registers alone read A at about 0.91 (separation report).
    The novel branch keeps g T + r T_rule (G2's generalization path)."""
    DI_KW = dict(EvidenceLeversU3.DI_KW, r_fam=0.0)



import math  # noqa: E402


class RunSpendingMixin:
    """d200: a FAMILY-WISE identity budget per register. A near-copy can make a register face many failure runs (a world
    runs 11-27 identity tests), and every run spends the per-run schedule (3 x 0.002 + 0.044 = 0.05), so a false
    'changed' (an overwrite of the original) compounds across runs (d193: full overwrites of 0.84-0.86 pairs on 102/103).
    Run r of a register (counted at its first look, failure 3; reset when the register is repurposed) spends its looks
    at the schedule's levels times (6/pi^2)/r^2. By the Basel identity the multipliers sum to 1 over all runs
    (IdentitySpending.runBudget_hasSum), so the register's family-wise false-'changed' and false-split probability stays
    within the schedule's 0.05 however many runs a near-copy causes. Nothing is tuned: the schedule is the existing one
    and the run weights are the unique 1/r^2 normalisation."""

    def _run_multiplier(self, w):
        r = max(1, int((getattr(self, '_run_idx', {}) or {}).get(int(w), 1)))
        return (6.0 / math.pi ** 2) / (r * r)

    def _confirm_change(self, w):
        k = len(self._fails(w))
        if k == 3:
            self._run_idx = getattr(self, '_run_idx', {}) or {}
            self._run_idx[int(w)] = self._run_idx.get(int(w), 0) + 1
        m = self._run_multiplier(w)
        ae, al = self.ALPHA_EARLY, self.ALPHA_LATE
        self.ALPHA_EARLY, self.ALPHA_LATE = ae * m, al * m
        try:
            return super()._confirm_change(w)
        finally:
            del self.ALPHA_EARLY
            del self.ALPHA_LATE

    def _reset_register_state(self, w):
        super()._reset_register_state(w)
        getattr(self, '_run_idx', {}).pop(int(w), None)


class SpendingLeversU3(RunSpendingMixin, SeparationLeversU3):
    """d200: d193 (P1 angular + P2 + P4 + P5) with the family-wise run-indexed identity budget."""



from learner_v015 import project as _project  # noqa: E402


class CommitRekeyMixin:
    """d201: a register's key is the evidence that earned its action. d199 (per-presentation read diagnosis of d196,
    world 106): A cues lose because an UNCOMMITTED DUPLICATE register keyed on A (left over from A training, no action)
    is captured by A's near-copy during S training. It fails with A's answer, explores, commits S's answer, and keeps a
    key accumulated mostly from A's presentations (crm_key averages every presentation routed to the register, failed
    ones included), so A presentations drive it as much as A's own register and get S's answer about half the time.
    Rule: when a FORMING register commits (its commit_streak successes in a row), its key is reset to the normalized
    mean of that streak's samples (the correlation samples crm_key computed on those successful presentations) and
    n_acc to the streak length. A REVISING register commits on its first success and keeps its key (revising the same
    stimulus must not shrink its key to one sample). Nothing is tuned: the streak is the commit rule's own evidence."""

    def crm_key(self, org, free, units, m):
        target = 4.0 * org.body.init_ph
        wh, wp = free[:, units], free[:, 0:16]
        sample = wh.T @ np.conj(wp) / free.shape[0]
        sample = sample * (target / np.maximum(np.linalg.norm(sample, axis=1, keepdims=True), 1e-12))
        self._pending_sample = (int(m), sample)
        return super().crm_key(org, free, units, m)

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        before = None if self.committed is None else np.asarray(self.committed, bool).copy()
        rev_before = set(int(k) for k in (getattr(self, 'revising', {}) or {}))
        self._pending_sample = None
        a, r = super().episode(org, cue_idx, cue, mask, world, reward_fn)
        if self.frozen or before is None:
            return (a, r)
        ss = getattr(self, '_streak_samples', None)
        if ss is None:
            ss = self._streak_samples = {}
        ps = self._pending_sample
        if ps is not None:
            m, sample = ps
            if r:
                ss.setdefault(m, []).append(sample)
            else:
                ss.pop(m, None)
        now = np.asarray(self.committed, bool)
        for w in np.flatnonzero(now & ~before):
            w = int(w)
            samples = ss.pop(w, [])
            if w in rev_before or len(samples) < self.commit_streak - 1:
                continue
            target = 4.0 * org.body.init_ph
            new = np.mean(samples, axis=0)
            new = new * (target / np.maximum(np.linalg.norm(new, axis=1, keepdims=True), 1e-12))
            units = self._regs(org)[w]
            C = org.C.copy()
            C[np.ix_(units, np.arange(0, 16))] = new
            C[np.ix_(np.arange(0, 16), units)] = np.conj(new).T
            org.C = _project(C, org.mask, org.body.hermitian, org.phys.entry_cap)
            self.n_acc[w] = len(samples)
            self.commit_rekeys = getattr(self, 'commit_rekeys', 0) + 1
        return (a, r)


class _RekeyResetMixin:
    def _reset_register_state(self, w):
        super()._reset_register_state(w)
        (getattr(self, '_streak_samples', None) or {}).pop(int(w), None)


class RekeyEvidenceLeversU3(_RekeyResetMixin, CommitRekeyMixin, EvidenceLeversU3):
    """d201: d196 + commit-time re-keying from the committing streak's samples."""



from learner_v015 import key_overlap as _key_overlap  # noqa: E402


class DupFreeMixin:
    """d202: duplicate hygiene at the source (d199). When a register commits, every UNCOMMITTED carved register whose
    key overlaps it at or above the existing same-stimulus merge boundary `_theta_merge` (the midpoint of the L1-law
    same-stimulus key overlap and the largest overlap among committed registers with different actions, i.e. the
    near-copies the world has shown) is freed: it is a spare duplicate of the committed stimulus, and a near-copy would
    otherwise capture it with the original's key. MERGE_AT_COMMIT already frees committed duplicates of the same
    action; this extends it to uncommitted spares. Nothing is tuned."""

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        before = None if self.committed is None else np.asarray(self.committed, bool).copy()
        a, r = super().episode(org, cue_idx, cue, mask, world, reward_fn)
        if self.frozen or before is None:
            return (a, r)
        now = np.asarray(self.committed, bool)
        new = np.flatnonzero(now & ~before)
        if new.size:
            regs = self._regs(org)
            carved = np.asarray(self.carved, bool)
            for w in new:
                w = int(w)
                for v in np.flatnonzero(carved & ~now):
                    v = int(v)
                    if v == w:
                        continue
                    th = self._theta_merge(org, regs, int(self.n_acc[w]), int(self.n_acc[v]))
                    if _key_overlap(org, regs, w, v) >= th:
                        self._free_register(org, v)
                        self.dup_freed = getattr(self, 'dup_freed', 0) + 1
                        carved = np.asarray(self.carved, bool)
        return (a, r)


class DupFreeEvidenceLeversU3(DupFreeMixin, EvidenceLeversU3):
    """d202: d196 + freeing uncommitted duplicates of a committing register's stimulus."""
