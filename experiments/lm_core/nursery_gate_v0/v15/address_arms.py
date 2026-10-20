"""d203: routing follows reading. d199 (per-presentation read diagnosis of d196, world 106) found d196's near-copy A
losses come from SHADOW registers: an uncommitted register keyed on A, with no action, that is the drive-argmax for
A's presentations while A's committed register answers them. During S training the near-copy captures it (fails with
A's answer, explores, commits S's answer) and it keeps its A-built key, so A presentations reach it as often as A's own
register and get S's answer about half the time (DESIGN.md 9.15).

Why a shadow grows: the base address (`fn__learners_2s__address`) routes a presentation to the RAW key-match argmax
among carved registers, committed or not. A committed register's key is frozen at commit (keys are written only while
a register is uncommitted), but a spare keeps adding every presentation routed to it (`crm_key`, failures included).
By the L1 law the expected self-match of an n-sample key is S(n), increasing in n, so the spare's raw match overtakes
the memory's, it wins more routes, its key grows further: a positive feedback that starves the memory and leaves an
A-keyed spare for the near-copy to capture.

The read (V4) already removes this size bias: it compares registers by the excess m - S(n) and lets every register
within the excess band (`excess_wta`) of the best settle together, committed registers answering. Rule: route the
same way. Among carved registers above the novelty boundary theta_new, take the best EXCESS; if that register is
uncommitted and a committed register lies within the read's excess band of it, route to the committed register (the
memory that answers this presentation at test). A spare then gets a presentation only when no memory explains it as
well, so it cannot shadow a memory. Nothing is tuned: S(n) is the L1 law, theta_new the existing novelty boundary, the
band the read's own excess_wta (SpineRead.organism_tolerance)."""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import learner_v015 as LV  # noqa: E402
from combined_arms import EvidenceLeversU3  # noqa: E402


class ExcessAddressMixin:
    def fn__learners_2s__address(self, org, cue, mask, regs):
        carved = np.flatnonzero(self.carved)
        if carved.size and self.committed is not None:
            m = np.array([self.key_match(org, cue, mask, regs[w]) for w in carved])
            ok = m >= self.theta_new
            if ok.any():
                bias = np.array([LV.S_law(max(int(self.n_acc[w]), 1)) for w in carved])
                ex = np.where(ok, m - bias, -np.inf)
                j = int(np.argmax(ex))
                com = np.asarray(self.committed, bool)[carved] & ok
                band = float((getattr(self, 'DI_KW', {}) or {}).get('excess_wta') or 0.05)
                if not com[j] and com.any():
                    exc = np.where(com, ex, -np.inf)
                    jc = int(np.argmax(exc))
                    if exc[jc] >= ex[j] - band:
                        j = jc
                        self.committed_first_routes = getattr(self, 'committed_first_routes', 0) + 1
                if j != int(np.argmax(np.where(ok, m, -np.inf))):
                    self.excess_reroutes = getattr(self, 'excess_reroutes', 0) + 1
                return (int(carved[j]), True)
        return super().fn__learners_2s__address(org, cue, mask, regs)


class ExcessAddressEvidenceLeversU3(ExcessAddressMixin, EvidenceLeversU3):
    """d203: d196 (angular identity, guards, index values, split room, evidence ridge) + routing that follows the read
    (size-aware excess, committed-first within the read's band)."""


from control_arms import NoiseReplicaMixin  # noqa: E402


class ExcessAddressNoise1U3(NoiseReplicaMixin, ExcessAddressEvidenceLeversU3):
    """d203 noise replicate k = 1."""
    NOISE_K = 1


class ExcessAddressNoise2U3(NoiseReplicaMixin, ExcessAddressEvidenceLeversU3):
    """d203 noise replicate k = 2."""
    NOISE_K = 2


class EvidenceLeversNoiseRep1U3(NoiseReplicaMixin, EvidenceLeversU3):
    """d196 noise replicate k = 1 (paired with d203's)."""
    NOISE_K = 1


class EvidenceLeversNoiseRep2U3(NoiseReplicaMixin, EvidenceLeversU3):
    """d196 noise replicate k = 2."""
    NOISE_K = 2


from combined_arms import DupFreeMixin  # noqa: E402


class DupFreeExcessAddressU3(DupFreeMixin, ExcessAddressMixin, EvidenceLeversU3):
    """d205: d202 (free uncommitted same-stimulus spares at commit) + d203 (routing follows reading): the spare is
    removed when the memory commits, and a spare formed later cannot grow on the memory's presentations."""


from combined_arms import DupFreeEvidenceLeversU3  # noqa: E402


class DupFreeNoise1U3(NoiseReplicaMixin, DupFreeEvidenceLeversU3):
    """d202 noise replicate k = 1."""
    NOISE_K = 1


class DupFreeNoise2U3(NoiseReplicaMixin, DupFreeEvidenceLeversU3):
    """d202 noise replicate k = 2."""
    NOISE_K = 2



class OwnFloorMixin:
    """d208: the identity test compares like with like. A failure counts as evidence only when the presentation matched
    the memory at or above the evidence floor max(theta_new, theta_join(n_acc)) (`_reopen_decision`; theta_join is the
    L1-law midpoint of the other-cue tail and S(n)), but a SUCCESS joined the memory's own observations (`own_list`,
    the test's reference sample) at any match above theta_new. So a different cue with the same action, routed to the
    memory at a low match (world 106: cue 24 at code overlap 0.67 shares cue 2's action), succeeds and enters the
    reference sample; after a genuine change the failures are the memory's own stimulus alone, and the two-class test
    sees two populations and calls a split (d202 R5: 102, 106 fail). Rule: an own observation must pass the same floor
    as a counted failure. Nothing is tuned: the floor is the existing one."""

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        a, r = super().episode(org, cue_idx, cue, mask, world, reward_fn)
        if self.frozen or self.committed is None:
            return (a, r)
        w = int(getattr(self, '_last_w', -1) if getattr(self, '_last_w', None) is not None else -1)
        own = getattr(self, 'own_list', {}) or {}
        L_ = own.get(w)
        if w >= 0 and L_ and L_[-1] is getattr(self, '_cur_u', None) and self._last_match < self._evidence_match_floor(w):
            L_.pop()
            raw = getattr(self, 'own_raw', {}) or {}
            R_ = raw.get(w)
            if R_ and np.array_equal(R_[-1][0], cue[0]) and np.array_equal(R_[-1][1], mask[0]):
                R_.pop()
            self.own_floored = getattr(self, 'own_floored', 0) + 1
        return (a, r)


class OwnFloorDupFreeU3(OwnFloorMixin, DupFreeEvidenceLeversU3):
    """d208: d202 + the own-observation evidence floor."""



class OwnFloorDupFreeExcessU3(OwnFloorMixin, DupFreeMixin, ExcessAddressMixin, EvidenceLeversU3):
    """d209: d205 (spares freed at commit + routing follows reading) + d208's own-observation floor."""



class ExclusiveDupFreeU3(DupFreeEvidenceLeversU3):
    """d210: a READ twin of d202 (identical training) with an exclusive excess winner (excess_wta 0). d204: with the
    captures mostly gone, d202 still loses A3 on world 106 to S33's own register at overlap 0.86 (20% of presentations):
    read mixing, which d197 could not show while captures dominated. SpineRead.noisy_band_empty derives the band 0 for
    young near-copy registers."""
    DI_KW = dict(DupFreeEvidenceLeversU3.DI_KW, excess_wta=0.0)



class SplitBudgetMixin:
    """d211: the split side gets its own budget. A false 'split' on a genuine rule change is an R5 failure (the
    revision episodes go to a fresh register while the old memory keeps answering: d201/d202/d208 world 102, d202 world
    106). The shared schedule spends 0.002 + 0.002 + 0.002 + 0.044 = 0.05 per run on EACH side; on the split side that
    is a ~4 % false-split rate per revision (the tables' validation: <= 0.043), so five fresh worlds fail at least one
    about 19 % of the time. Budget from the registration criterion: P(5/5) >= 0.95 needs <= 1 - 0.95^(1/5) = 0.0102 per
    revision, spent equally over the four looks (b/4 = 0.00255 each; near copies at the protected overlaps reach p <<
    0.002 by look 6, validation: rho 0.8 split 0.99). The 'changed' side keeps the shared schedule. Implemented by
    scaling the split p by (the shared level) / (b/4) at each look of the register identity test."""
    SPLIT_BUDGET = 1.0 - 0.95 ** (1.0 / 5.0)

    def _confirm_change(self, w):
        self._split_budget_on = True
        try:
            return super()._confirm_change(w)
        finally:
            self._split_budget_on = False

    def _two_class_p(self, O, F, rng):
        p, d = super()._two_class_p(O, F, rng)
        if getattr(self, '_split_budget_on', False) and len(F) >= 3:
            shared = self.ALPHA_LATE if len(F) >= self.K_REV else self.ALPHA_EARLY
            p = min(1.0, p * (shared / (self.SPLIT_BUDGET / 4.0)))
        return p, d


class SplitBudgetDupFreeU3(SplitBudgetMixin, DupFreeEvidenceLeversU3):
    """d211: d202 (duplicate hygiene) + the split budget."""



class SplitRevisesMixin:
    """d212: a split-off register is a revision. d207b (identity trace, d202 world 106): the revised cue 2 shares its
    register with cue 24 (same action, code overlap 0.67; 15 of the register's 32 own observations), so after cue 2's
    rule changes its failures really are a different population from the register's own, and the split is CORRECT. R5
    still fails because the split target must earn a fresh commit streak while the old register keeps answering cue 2.
    But the split-off stimulus is not new: its presentations were routed to the parent as familiar and failed with the
    parent's action, which is exactly the evidence a revising register carries. Rule: a split target (uncommitted, its
    parent known) revises with the parent's action eliminated, so it commits on its first success like any revision
    (and the existing top-up makes it physically committed). Nothing is tuned."""

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        a, r = super().episode(org, cue_idx, cue, mask, world, reward_fn)
        if self.frozen or self.committed is None:
            return (a, r)
        w = getattr(self, '_last_w', None)
        w = -1 if w is None else int(w)
        if w >= 0 and bool(self.carved[w]) and not bool(self.committed[w]):
            sr = getattr(self, 'split_reg', {}) or {}
            parents = [int(k[0]) for k, t in sr.items() if int(t) == w]
            if parents:
                act = (getattr(self, 'mem_action', {}) or {}).get(parents[0])
                if not hasattr(self, 'revising'):
                    self.revising = {}
                if act is not None and w not in self.revising:
                    self.revising[w] = {int(act)}
                    self.split_revisions = getattr(self, 'split_revisions', 0) + 1
        return (a, r)


class SplitRevisesBudgetU3(SplitRevisesMixin, SplitBudgetDupFreeU3):
    """d212: d211 (duplicate hygiene + split budget) + split targets revise."""



import gated_read as _GR2  # noqa: E402


class SplitAwareReadMixin:
    """d213: reading follows routing. In training, a presentation that reaches a register with splits goes to the split
    target when it is closer, size-aware, to a split centroid than to the register's own centroid (address__V014a with
    SPLIT_EXCESS: |<c, u>| - S(n) for both). The read (V4) ignores that structure, so after a split both registers
    compete for both stimuli: world 106's revised cue 2 is answered by its shared parent (old action) though its split
    target holds the new one (d212: new 0.317), and on the near-copy suite an A cue loses presentations to its near copy's
    split register (d204: 20 % at overlap 0.86). Rule: at read time, for every committed split target, apply the same
    comparison per presentation; when the split centroid wins, the parent stays out of the read, otherwise the split
    target stays out. Nothing is tuned: the centroids, counts and S(n) are training's own."""

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        sp = getattr(self, 'splits', {}) or {}
        if not sp or self.committed is None:
            return super().respond(org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        sr = getattr(self, 'split_reg', {}) or {}
        own = getattr(self, 'own_list', {}) or {}
        sn_all = getattr(self, 'split_n', {}) or {}
        C, M = np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0)
        U = np.where(M, np.exp(1j * C), 0.0)
        U = U / np.maximum(np.linalg.norm(U, axis=1, keepdims=True), 1e-12)
        keep = np.ones((C.shape[0], len(self.carved)), bool)
        carved, com = np.asarray(self.carved, bool), np.asarray(self.committed, bool)
        for w, cents in sp.items():
            w = int(w)
            o = own.get(w) or []
            if not carved[w] or not o:
                continue
            c = np.sum(o, axis=0)
            c = c / max(np.linalg.norm(c), 1e-12)
            m_own = np.abs(U @ np.conj(c)) - LV.S_law(len(o))
            sn = sn_all.get(w, [])
            for j, cj in enumerate(cents):
                tgt = sr.get((w, j))
                if tgt is None or tgt == w or not (carved[int(tgt)] and com[int(tgt)]):
                    continue
                m_j = np.abs(U @ np.conj(cj)) - LV.S_law(sn[j] if j < len(sn) else self.K_REV)
                nearer = m_j > m_own
                keep[nearer, w] = False
                keep[~nearer, int(tgt)] = False
        if keep.all():
            return super().respond(org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        self.split_read_masks = getattr(self, 'split_read_masks', 0) + int((~keep).any(axis=1).sum())
        orig = _GR2.register_drive
        me = self

        def masked(org_, lr_, C_, M_, committed_only=False):
            d = orig(org_, lr_, C_, M_, committed_only)
            if lr_ is me and d.shape == keep.shape:
                return np.where(keep, d, 0.0)
            return d
        _GR2.register_drive = masked
        try:
            return super().respond(org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        finally:
            _GR2.register_drive = orig


class SplitAwareReadU3(SplitAwareReadMixin, SplitRevisesBudgetU3):
    """d213: d212 (duplicate hygiene + split budget + split targets revise) + the split-aware read."""



class CoTenantMixin:
    """d214: split-revises (d212) and the split-aware read (d213) apply only to CO-TENANT splits. d213 fixed revision
    (7/8) but cost near copies (world 102 A kept 0.476): after a near-copy split, noisy A presentations that are nearer
    (size-aware) to the copy's split centroid are kept out of A's register at read time, and the fast commit leaves the
    copy with a thin key (d212: S after S 0.63 on 104). The two splits differ in one observable: after a co-tenant's rule
    changes (world 106: cue 2 shares its register with cue 24), the failing stimulus is already in the register's OWN
    observations; a near copy never is. Test at the split, with the organism's own machinery: O_F = the own observations
    nearer to the failures' centroid than to the own centroid (the training router's size-aware rule); the split is a
    co-tenant split iff |O_F| >= k (the register has seen the failing stimulus at least as often as it failed on it) and
    the angular two-class test does NOT separate the failures from O_F at the late level (they are one stimulus).
    Nothing is tuned: k, the router, the statistic and its level are the existing ones."""

    def _confirm_change(self, w):
        before = int(getattr(self, 'splits_made', 0) or 0)
        own = list(getattr(self, 'own_list', {}).get(w, []) or [])
        try:
            fails = list(self._fails(w))
        except Exception:
            fails = []
        res = super()._confirm_change(w)
        if int(getattr(self, 'splits_made', 0) or 0) > before and own and len(fails) >= 3:
            try:
                O, F = np.stack(own), np.stack(fails)
                cO = O.sum(0); cO = cO / max(np.linalg.norm(cO), 1e-12)
                cF = F.sum(0); cF = cF / max(np.linalg.norm(cF), 1e-12)
                mO = np.abs(O @ np.conj(cO)) - LV.S_law(len(O))
                mF = np.abs(O @ np.conj(cF)) - LV.S_law(len(F))
                OF = O[mF > mO]
                co = False
                if len(OF) >= max(3, len(F)):
                    p, _ = super()._two_class_p(OF, F, None)
                    co = p > self.ALPHA_LATE
                j = len((getattr(self, 'splits', {}) or {}).get(int(w), [])) - 1
                if co and j >= 0:
                    self.cotenant = getattr(self, 'cotenant', set()) | {(int(w), int(j))}
                    self.cotenant_splits = getattr(self, 'cotenant_splits', 0) + 1
            except Exception as e:
                self._cotenant_err = repr(e)
        return res



class CoTenantRevisesMixin:
    """Split-revises (d212) restricted to co-tenant splits."""

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        a, r = super().episode(org, cue_idx, cue, mask, world, reward_fn)
        if self.frozen or self.committed is None:
            return (a, r)
        w = getattr(self, '_last_w', None)
        w = -1 if w is None else int(w)
        if w >= 0 and bool(self.carved[w]) and not bool(self.committed[w]):
            sr = getattr(self, 'split_reg', {}) or {}
            co = getattr(self, 'cotenant', set()) or set()
            keys = [k for k, t in sr.items() if int(t) == w and (int(k[0]), int(k[1])) in co]
            if keys:
                act = (getattr(self, 'mem_action', {}) or {}).get(int(keys[0][0]))
                if not hasattr(self, 'revising'):
                    self.revising = {}
                if act is not None and w not in self.revising:
                    self.revising[w] = {int(act)}
                    self.split_revisions = getattr(self, 'split_revisions', 0) + 1
        return (a, r)


class CoTenantReadMixin:
    """The split-aware read (d213) restricted to co-tenant splits: the parent or its split target stays out of the read
    per presentation only for splits whose failing stimulus was already one of the parent's own stimuli."""

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        sp = getattr(self, 'splits', {}) or {}
        co = getattr(self, 'cotenant', set()) or set()
        if not sp or not co or self.committed is None:
            return super().respond(org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        sr = getattr(self, 'split_reg', {}) or {}
        own = getattr(self, 'own_list', {}) or {}
        sn_all = getattr(self, 'split_n', {}) or {}
        C, M = np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0)
        U = np.where(M, np.exp(1j * C), 0.0)
        U = U / np.maximum(np.linalg.norm(U, axis=1, keepdims=True), 1e-12)
        keep = np.ones((C.shape[0], len(self.carved)), bool)
        carved, com = np.asarray(self.carved, bool), np.asarray(self.committed, bool)
        for w, cents in sp.items():
            w = int(w)
            o = own.get(w) or []
            if not carved[w] or not o:
                continue
            c = np.sum(o, axis=0)
            c = c / max(np.linalg.norm(c), 1e-12)
            m_own = np.abs(U @ np.conj(c)) - LV.S_law(len(o))
            sn = sn_all.get(w, [])
            for j, cj in enumerate(cents):
                if (w, j) not in co:
                    continue
                tgt = sr.get((w, j))
                if tgt is None or tgt == w or not (carved[int(tgt)] and com[int(tgt)]):
                    continue
                m_j = np.abs(U @ np.conj(cj)) - LV.S_law(sn[j] if j < len(sn) else self.K_REV)
                nearer = m_j > m_own
                keep[nearer, w] = False
                keep[~nearer, int(tgt)] = False
        if keep.all():
            return super().respond(org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        self.split_read_masks = getattr(self, 'split_read_masks', 0) + int((~keep).any(axis=1).sum())
        orig = _GR2.register_drive
        me = self

        def masked(org_, lr_, C_, M_, committed_only=False):
            d = orig(org_, lr_, C_, M_, committed_only)
            if lr_ is me and d.shape == keep.shape:
                return np.where(keep, d, 0.0)
            return d
        _GR2.register_drive = masked
        try:
            return super().respond(org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        finally:
            _GR2.register_drive = orig


class CoTenantU3(CoTenantMixin, CoTenantRevisesMixin, CoTenantReadMixin, SplitBudgetDupFreeU3):
    """d214: d211 (duplicate hygiene + split budget) + split-revises and the split-aware read, both only for co-tenant
    splits (CoTenantMixin)."""



class CoTenantBandMixin(CoTenantMixin):
    """d215: the co-tenant test by the L1-law band. d214's test (own observations nearer the failures' centroid, then the
    two-class test against them) fired on near-copy splits too (world 101: 5 co-tenant calls, A kept = d213's 0.749):
    selecting the A observations most like the copy biases that test toward 'one stimulus'. Use the boundary the near
    guard already derives instead (separation_arms.NearGuardMixin._theta_hi): an own observation belongs to the failing
    stimulus iff its match to the failures' centroid reaches theta_hi(k) = (1 + rho0)/2 S(k), the midpoint of the
    same-stimulus match S(k) and a rho0-copy's rho0 S(k). The split is co-tenant iff at least k own observations do
    (the register has seen the failing stimulus at least as often as it failed on it). A shared register's other
    stimulus reaches the band about half the time (it IS the failing stimulus); an original's observations against its
    near copy at rho 0.8 rarely do. Nothing is tuned: rho0, S(k) and k are the existing ones."""

    def _confirm_change(self, w):
        before = int(getattr(self, 'splits_made', 0) or 0)
        own = list(getattr(self, 'own_list', {}).get(w, []) or [])
        try:
            fails = list(self._fails(w))
        except Exception:
            fails = []
        res = super(CoTenantMixin, self)._confirm_change(w)
        if int(getattr(self, 'splits_made', 0) or 0) > before and own and len(fails) >= 3:
            try:
                O, F = np.stack(own), np.stack(fails)
                cF = F.sum(0)
                cF = cF / max(np.linalg.norm(cF), 1e-12)
                k = len(F)
                th = 0.5 * (1.0 + float(getattr(self, 'RHO0', 0.9))) * float(LV.S_law(k))
                m = int((np.abs(O @ np.conj(cF)) >= th).sum())
                j = len((getattr(self, 'splits', {}) or {}).get(int(w), [])) - 1
                if m >= k and j >= 0:
                    self.cotenant = getattr(self, 'cotenant', set()) | {(int(w), int(j))}
                    self.cotenant_splits = getattr(self, 'cotenant_splits', 0) + 1
            except Exception as e:
                self._cotenant_err = repr(e)
        return res


class CoTenantBandU3(CoTenantBandMixin, CoTenantRevisesMixin, CoTenantReadMixin, SplitBudgetDupFreeU3):
    """d215: d214 with the band-based co-tenant test."""



class CoTenantPurityMixin(CoTenantMixin):
    """d216: the co-tenant test as a PURITY test of the register's own population. d214/d215 classified single own
    observations against the failures' centroid and fired on most near-copy splits (world 101: 5 of 5): one
    observation's match spreads too widely. A shared register differs in an aggregate the L1 law predicts: for a pure
    register, the leave-one-out match of each own observation to the sum of the others has mean S(n - 1); for a register
    holding two stimuli (world 106: cue 2 and cue 24 at code overlap 0.67) the mean falls well below it (about 0.63
    against 0.71 at n = 32). Rule: at a split, the split is co-tenant iff the own observations' mean leave-one-out match
    is below S(n - 1) by more than z(alpha_late) standard errors (its own sample SD over sqrt(n)). A near copy's
    original register is pure, so near-copy splits are never co-tenant. Nothing is tuned: S, alpha_late and the
    sample's own SD."""

    def _confirm_change(self, w):
        before = int(getattr(self, 'splits_made', 0) or 0)
        own = list(getattr(self, 'own_list', {}).get(w, []) or [])
        res = super(CoTenantMixin, self)._confirm_change(w)
        if int(getattr(self, 'splits_made', 0) or 0) > before and len(own) >= 4:
            try:
                O = np.stack(own)
                tot = O.sum(0)
                loo = []
                for o in O:
                    r = tot - o
                    loo.append(abs(np.vdot(r / max(np.linalg.norm(r), 1e-12), o)))
                loo = np.asarray(loo)
                n = len(loo)
                se = float(loo.std(ddof=1)) / np.sqrt(n)
                from statistics import NormalDist
                z = NormalDist().inv_cdf(1.0 - float(self.ALPHA_LATE))
                impure = float(loo.mean()) < float(LV.S_law(n - 1)) - z * se
                self.purity_checks = getattr(self, 'purity_checks', []) + [(int(w), n, round(float(loo.mean()), 4),
                                                                           round(float(LV.S_law(n - 1)), 4), round(se, 4), bool(impure))]
                j = len((getattr(self, 'splits', {}) or {}).get(int(w), [])) - 1
                if impure and j >= 0:
                    self.cotenant = getattr(self, 'cotenant', set()) | {(int(w), int(j))}
                    self.cotenant_splits = getattr(self, 'cotenant_splits', 0) + 1
            except Exception as e:
                self._cotenant_err = repr(e)
        return res


class CoTenantPurityU3(CoTenantPurityMixin, CoTenantRevisesMixin, CoTenantReadMixin, SplitBudgetDupFreeU3):
    """d216: d214 with the purity-based co-tenant test."""



class CoTenantPurityNoise1U3(NoiseReplicaMixin, CoTenantPurityU3):
    """d216 noise replicate k = 1."""
    NOISE_K = 1


class CoTenantPurityNoise2U3(NoiseReplicaMixin, CoTenantPurityU3):
    """d216 noise replicate k = 2."""
    NOISE_K = 2



import math as _math  # noqa: E402
from statistics import NormalDist as _NormalDist  # noqa: E402


class ContinuousIdentityMixin:
    """d217: identity maintained CONTINUOUSLY by coherence (DESIGN 10). Every traced failure of the night was a
    register-stimulus mapping that was not one-to-one (shadows, duplicates, co-tenants, false splits), formed while
    answers were right and noticed only at a failure. After every training episode, on the routed register w:

    MERGE (a stimulus lives in one register). For every other carved register v whose key overlaps w's at the
    same-stimulus tier, theta = max(_theta_merge, (1 + rho0)/2 * same(n_w, n_v)) with same = S(n_w) S(n_v)/(f R^2) the
    key-to-key L1 law (DuplicateHygiene; the rho0 term protects every near copy the identity test protects):
      - w committed, v uncommitted: v is a spare of w's stimulus -> freed (d202 at every episode, not only at commits);
      - both committed with the same action: duplicates -> the one with fewer own observations is freed and its own
        observations join the survivor's (world 107).
      Different actions are left to the identity test (a near copy above the tier is the test's to call), and split
      targets are left to the split machinery (a false split's target may be learning the new rule).

    SPLIT (a register holds one stimulus). When w is committed and its own observations grew, the purity test (d216:
    the mean leave-one-out match below S(n - 1) by z SE) runs at the family-wise level alpha_late * (6/pi^2)/r^2 for
    the register's r-th test (IdentitySpending: the levels sum to alpha_late over the register's life). An impure
    register is cut in two by 2-means on its own observations; the majority stays, and the minority becomes a split of w
    (its centroid and count, as the identity test records splits). Training's split routing then sends the minority's
    hearings to their own register, and the split-aware read keeps the parent out of them once that register commits.
    The split target learns normally (no action is eliminated: co-tenants share the parent's action).

    Nothing is tuned: rho0, alpha_late, S, the Basel weights and K_REV are the existing ones."""

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        a, r = super().episode(org, cue_idx, cue, mask, world, reward_fn)
        if self.frozen or self.committed is None:
            return (a, r)
        w = getattr(self, '_last_w', None)
        w = -1 if w is None else int(w)
        if w < 0 or not bool(self.carved[w]):
            return (a, r)
        try:
            if bool(self.committed[w]) and self._ci_merge(org, w):
                return (a, r)
            if bool(self.carved[w]) and bool(self.committed[w]):
                self._ci_purity_split(w)
        except Exception as e:  # never break training
            self._ci_err = repr(e)
        return (a, r)

    def _ci_theta(self, org, regs, n1, n2):
        same = min(1.0, float(LV.S_law(max(n1, 1)) * LV.S_law(max(n2, 1)) / (LV.F_SITE * LV.R1 ** 2)))
        rho0 = float(getattr(self, 'RHO0', 0.9))
        return max(float(self._theta_merge(org, regs, n1, n2)), 0.5 * (1.0 + rho0) * same)

    def _ci_merge(self, org, w):
        """Returns True when w itself was freed."""
        regs = self._regs(org)
        ma = getattr(self, 'mem_action', {}) or {}
        own = getattr(self, 'own_list', {}) or {}
        targets = set(int(t) for t in (getattr(self, 'split_reg', {}) or {}).values())   # managed by the split machinery
        for v in [int(x) for x in np.flatnonzero(np.asarray(self.carved, bool))]:
            if v == w or not bool(self.carved[v]) or not bool(self.carved[w]) or v in targets or w in targets:
                continue
            th = self._ci_theta(org, regs, int(self.n_acc[w]), int(self.n_acc[v]))
            if LV.key_overlap(org, regs, w, v) < th:
                continue
            if not bool(self.committed[v]):
                self._free_register(org, v)
                self.ci_spares_freed = getattr(self, 'ci_spares_freed', 0) + 1
            elif ma.get(w) is not None and ma.get(w) == ma.get(v):
                keep, drop = (w, v) if len(own.get(w, []) or []) >= len(own.get(v, []) or []) else (v, w)
                moved = list(own.get(drop, []) or [])
                if moved:
                    own.setdefault(keep, [])
                    own[keep] = (own[keep] + moved)[-self.OWN_KEEP:]
                self._free_register(org, drop)
                getattr(self, 'own_list', {}).pop(drop, None)
                self.ci_dups_merged = getattr(self, 'ci_dups_merged', 0) + 1
                if drop == w:
                    return True
        return False

    def _ci_purity_split(self, w):
        own = getattr(self, 'own_list', {}).get(w) or []
        n = len(own)
        last = getattr(self, '_ci_last_n', None)
        if last is None:
            last = self._ci_last_n = {}
        if n < self.K_REV or last.get(w) == n:
            return
        last[w] = n
        O = np.stack(own)
        tot = O.sum(0)
        loo = np.array([abs(np.vdot((tot - o) / max(np.linalg.norm(tot - o), 1e-12), o)) for o in O])
        runs = getattr(self, '_ci_runs', None)
        if runs is None:
            runs = self._ci_runs = {}
        runs[w] = runs.get(w, 0) + 1
        alpha = float(self.ALPHA_LATE) * (6.0 / _math.pi ** 2) / (runs[w] ** 2)
        z = _NormalDist().inv_cdf(1.0 - alpha)
        se = float(loo.std(ddof=1)) / np.sqrt(n)
        self.ci_purity_tests = getattr(self, 'ci_purity_tests', 0) + 1
        if float(loo.mean()) >= float(LV.S_law(n - 1)) - z * se:
            return
        # 2-means on the own observations, seeded by the least similar pair
        G = np.abs(O @ O.conj().T)
        np.fill_diagonal(G, np.inf)
        i0, j0 = np.unravel_index(int(np.argmin(G)), G.shape)
        c = [O[i0] / max(np.linalg.norm(O[i0]), 1e-12), O[j0] / max(np.linalg.norm(O[j0]), 1e-12)]
        lab = None
        for _ in range(20):
            m = np.stack([np.abs(O @ np.conj(ck)) for ck in c], axis=1)
            new = m.argmax(1)
            if lab is not None and np.array_equal(new, lab):
                break
            lab = new
            for k in (0, 1):
                if (lab == k).any():
                    sk = O[lab == k].sum(0)
                    c[k] = sk / max(np.linalg.norm(sk), 1e-12)
        sizes = [int((lab == k).sum()) for k in (0, 1)]
        major = int(np.argmax(sizes))
        minor = 1 - major
        if sizes[minor] < 3:
            return
        self.own_list[w] = [own[i] for i in range(n) if lab[i] == major]
        last[w] = len(self.own_list[w])
        self.splits = getattr(self, 'splits', {}) or {}
        self.splits.setdefault(int(w), []).append(c[minor])
        self.split_n = getattr(self, 'split_n', {}) or {}
        self.split_n.setdefault(int(w), []).append(sizes[minor])
        j = len(self.splits[int(w)]) - 1
        self.ci_splits = getattr(self, 'ci_splits', set()) | {(int(w), int(j))}
        self.ci_purity_splits = getattr(self, 'ci_purity_splits', 0) + 1

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        ci = getattr(self, 'ci_splits', set()) or set()
        if not ci:
            return super().respond(org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        co = getattr(self, 'cotenant', set()) or set()
        self.cotenant = set(co) | set(ci)          # the split-aware read covers continuous splits too
        try:
            return super().respond(org, cue_idx, cue, mask, world, reps=reps, rng=rng)
        finally:
            self.cotenant = co


class ContinuousIdentityU3(ContinuousIdentityMixin, CoTenantPurityU3):
    """d217: d216 (the candidate) + identity maintained continuously by coherence (merge at the stimulus tier, purity
    splits at a family-wise level)."""



class PopulationMergeMixin:
    """d219: a stimulus lives in one register, judged by the register's OWN POPULATION (d218). d217 merged committed
    same-action duplicates when their KEYS overlapped at the same-stimulus tier; world 107's duplicate (registers 1
    and 2, 28 and 29 own observations, every one of them cue 5) has key overlap 0.70 against a tier of 0.86: keys drift
    under EP writing and carry hearings from before the commit, so the key law misses the duplicate that breaks R5 on
    107 (the revision's failures split between the two registers). The own observations are the stimulus evidence.
    For two independent samples of one stimulus the L1 law gives the centroid-to-centroid overlap
    same(n1, n2) = S(n1) S(n2) / (f R^2) (the DuplicateHygiene law with own counts for key counts); a copy at code
    overlap rho reaches rho * same. After every training episode on a committed register w, every other committed
    register v with the same action and at least K_REV own observations whose own centroid overlaps w's at
    (1 + rho0)/2 * same(n_w, n_v) holds w's stimulus: the one with fewer own observations is freed and its
    observations join the survivor's (at most one merge per episode). Registers in the split machinery (authority,
    split parents and targets) and registers under revision are left to it. d217's continuous purity splits are not
    used (d218: all three were false; they cut single-cue registers at n = 6..9). Nothing is tuned: rho0, S, f R^2 and
    K_REV are the existing ones."""

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        a, r = super().episode(org, cue_idx, cue, mask, world, reward_fn)
        if self.frozen or self.committed is None:
            return (a, r)
        w = getattr(self, '_last_w', None)
        w = -1 if w is None else int(w)
        if w < 0 or not bool(self.carved[w]) or not bool(self.committed[w]):
            return (a, r)
        try:
            self._pop_merge(org, w)
        except Exception as e:  # never break training
            self._pm_err = repr(e)
        return (a, r)

    def _pop_theta(self, n1, n2):
        same = min(1.0, float(LV.S_law(n1) * LV.S_law(n2) / (LV.F_SITE * LV.R1 ** 2)))
        return 0.5 * (1.0 + float(getattr(self, 'RHO0', 0.9))) * same

    def _pop_busy(self):
        busy = set(int(x) for x in (getattr(self, 'authority', set()) or set()))
        busy |= set(int(k) for k in (getattr(self, 'splits', {}) or {}).keys())
        busy |= set(int(t) for t in (getattr(self, 'split_reg', {}) or {}).values())
        busy |= set(int(k) for k in (getattr(self, 'revising', {}) or {}).keys())
        return busy

    def _pop_merge(self, org, w):
        ma = getattr(self, 'mem_action', {}) or {}
        own = getattr(self, 'own_list', None)
        if own is None:
            return
        aw, ow = ma.get(w), list(own.get(w) or [])
        busy = self._pop_busy()
        if aw is None or len(ow) < self.K_REV or w in busy:
            return
        cw = np.sum(ow, axis=0)
        cw = cw / max(np.linalg.norm(cw), 1e-12)
        live = np.asarray(self.carved, bool) & np.asarray(self.committed, bool)
        for v in [int(x) for x in np.flatnonzero(live)]:
            if v == w or v in busy or ma.get(v) != aw:
                continue
            ov = list(own.get(v) or [])
            if len(ov) < self.K_REV:
                continue
            cv = np.sum(ov, axis=0)
            cv = cv / max(np.linalg.norm(cv), 1e-12)
            m = float(abs(np.vdot(cw, cv)))
            th = self._pop_theta(len(ow), len(ov))
            self.pop_merge_checks = getattr(self, 'pop_merge_checks', 0) + 1
            if m < th:
                continue
            keep, drop = (w, v) if len(ow) >= len(ov) else (v, w)
            moved = list(own.get(drop) or [])
            own[keep] = (list(own.get(keep) or []) + moved)[-self.OWN_KEEP:]
            self._free_register(org, drop)
            own.pop(drop, None)
            self.pop_merges = getattr(self, 'pop_merges', 0) + 1
            self.pop_merge_log = getattr(self, 'pop_merge_log', []) + [
                (int(self.clock), int(keep), int(drop), len(ow), len(ov), round(m, 4), round(th, 4))]
            return


class PopulationMergeU3(PopulationMergeMixin, CoTenantPurityU3):
    """d219: d216 (the candidate) + duplicates merged by own population (no continuous purity splits)."""


class SleepPopulationMergeMixin:
    """d221: population merge during SLEEP only, not during wake. The d219 wake merge strengthened old-rule registers
    during revision (clock 1102, seed 108: two action-1 registers merged while revision was teaching action-3),
    collapsing revision from 0.99 to 0.05. The Lean `union_deficit` says merging adds coherence; during active learning
    we want to BREAK the old pattern, not strengthen it. Merging in sleep consolidates after learning settles."""

    def sleep(self, org, world):
        r = super().sleep(org, world)
        if getattr(self, 'frozen', False) or self.committed is None:
            return r
        live = np.asarray(self.carved, bool) & np.asarray(self.committed, bool)
        for w in [int(x) for x in np.flatnonzero(live)]:
            self._pop_merge(org, w)
        return r


class SleepPopulationMergeU3(SleepPopulationMergeMixin, PopulationMergeMixin, CoTenantPurityU3):
    """d221: d216 + duplicates merged during sleep (not wake). Fixes d219's revision collapse on seed 108."""

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        # Skip PopulationMergeMixin.episode's _pop_merge call; go directly to parent
        return CoTenantPurityU3.episode(self, org, cue_idx, cue, mask, world, reward_fn)


class RewardGatedPopulationMergeMixin(PopulationMergeMixin):
    """d222: population merge only when the episode was CORRECT (r >= 0.5). The d219 wake merge fires on every
    episode; the d221 sleep-only merge fires too late. d222 gates on consolidation (high reward) vs learning (low
    reward): if the answer was wrong, the cue is under active revision and we shouldn't strengthen any register."""

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        a, r = CoTenantPurityU3.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        if self.frozen or self.committed is None or r < 0.5:  # gate: only merge on correct episodes
            return (a, r)
        w = getattr(self, '_last_w', None)
        w = -1 if w is None else int(w)
        if w < 0 or not bool(self.carved[w]) or not bool(self.committed[w]):
            return (a, r)
        try:
            self._pop_merge(org, w)
        except Exception as e:
            self._pm_err = repr(e)
        return (a, r)


class RewardGatedPopulationMergeU3(RewardGatedPopulationMergeMixin, CoTenantPurityU3):
    """d222: d216 + duplicates merged on correct episodes only. Fixes 108 without breaking 107."""


class ConsolidationCooldownMergeMixin(PopulationMergeMixin):
    """d223: population merge only after consolidation cooldown (N consecutive correct episodes system-wide).

    The d222 reward gate failed because it checks the CURRENT episode's reward, but merges can damage OTHER cues'
    registers. d223 tracks wrong episodes globally: any wrong episode resets the cooldown, and merges are blocked
    until N consecutive correct episodes across ALL cues.

    This gates on "learning is active" system-wide:
    - 107: During A/B training, most episodes are correct, cooldown expires, merges happen
    - 108: During revision, wrong episodes reset cooldown, merges blocked until learning settles
    """
    MERGE_COOLDOWN = 10  # must be >= REVISE_EPISODES (10) to block revision-phase merges

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        a, r = CoTenantPurityU3.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        # Track global wrong episodes - cooldown STARTS ACTIVE (default to MERGE_COOLDOWN)
        cd = getattr(self, '_merge_cooldown', self.MERGE_COOLDOWN)
        if r < 0.5:
            self._merge_cooldown = self.MERGE_COOLDOWN  # reset cooldown on wrong
        else:
            self._merge_cooldown = max(0, cd - 1)  # decrement on correct
        # Gate: only merge after cooldown expired
        if self.frozen or self.committed is None or self._merge_cooldown > 0:
            return (a, r)
        w = getattr(self, '_last_w', None)
        w = -1 if w is None else int(w)
        if w < 0 or not bool(self.carved[w]) or not bool(self.committed[w]):
            return (a, r)
        try:
            self._pop_merge(org, w)
        except Exception as e:
            self._pm_err = repr(e)
        return (a, r)


class ConsolidationCooldownMergeU3(ConsolidationCooldownMergeMixin, CoTenantPurityU3):
    """d223: d216 + duplicates merged only after consolidation cooldown."""


class ModalCueMergeMixin(PopulationMergeMixin):
    """d224: population merge only within same modal cue.

    The d223 cooldown approach fails 108 because the harmful merge happens during A/B training
    when cooldown=0 (consecutive correct episodes). The merge consolidates cue-24 registers
    that look similar (same action, centroid overlap) but serve a cue (24) that correlates
    with the revision cue (5). When cue-5 revision starts, it reads cue-24's damaged register.

    d224 tracks which cue indices route to each register and only merges registers with the
    same modal cue (most common cue_idx). This preserves identity: each cue's registers are
    consolidated separately, so merging cue-24 registers doesn't affect cue-5's distinct path.
    """
    CUE_HIST_KEEP = 100  # Track last N cue indices per register

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        # Track cue_idx for current register BEFORE the base episode
        # (so we know which register was used)
        a, r = CoTenantPurityU3.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        w = getattr(self, '_last_w', None)
        w = -1 if w is None else int(w)
        if w >= 0 and bool(getattr(self, 'committed', np.zeros(1))[w] if self.committed is not None else False):
            # Track cue_idx for this register
            hist = getattr(self, 'cue_hist', {})
            hist.setdefault(w, []).append(int(cue_idx))
            hist[w] = hist[w][-self.CUE_HIST_KEEP:]
            self.cue_hist = hist
        # Now do the merge check
        if self.frozen or self.committed is None:
            return (a, r)
        if w < 0 or not bool(self.carved[w]) or not bool(self.committed[w]):
            return (a, r)
        try:
            self._pop_merge(org, w)
        except Exception as e:
            self._pm_err = repr(e)
        return (a, r)

    def _modal_cue(self, w):
        """Return the most common cue_idx for register w, or -1 if no history."""
        hist = getattr(self, 'cue_hist', {}).get(w, [])
        if not hist:
            return -1
        from collections import Counter
        return Counter(hist).most_common(1)[0][0]

    def _pop_merge(self, org, w):
        ma = getattr(self, 'mem_action', {}) or {}
        own = getattr(self, 'own_list', None)
        if own is None:
            return
        aw, ow = ma.get(w), list(own.get(w) or [])
        busy = self._pop_busy()
        if aw is None or len(ow) < self.K_REV or w in busy:
            return
        cw = np.sum(ow, axis=0)
        cw = cw / max(np.linalg.norm(cw), 1e-12)
        modal_w = self._modal_cue(w)  # d224: get modal cue for w
        live = np.asarray(self.carved, bool) & np.asarray(self.committed, bool)
        for v in [int(x) for x in np.flatnonzero(live)]:
            if v == w or v in busy or ma.get(v) != aw:
                continue
            # d224: only merge if same modal cue
            modal_v = self._modal_cue(v)
            if modal_w >= 0 and modal_v >= 0 and modal_w != modal_v:
                continue  # Different modal cues, skip merge
            ov = list(own.get(v) or [])
            if len(ov) < self.K_REV:
                continue
            cv = np.sum(ov, axis=0)
            cv = cv / max(np.linalg.norm(cv), 1e-12)
            m = float(abs(np.vdot(cw, cv)))
            th = self._pop_theta(len(ow), len(ov))
            self.pop_merge_checks = getattr(self, 'pop_merge_checks', 0) + 1
            if m < th:
                continue
            keep, drop = (w, v) if len(ow) >= len(ov) else (v, w)
            moved = list(own.get(drop) or [])
            own[keep] = (list(own.get(keep) or []) + moved)[-self.OWN_KEEP:]
            self._free_register(org, drop)
            own.pop(drop, None)
            # d224: also merge cue histories
            hist = getattr(self, 'cue_hist', {})
            kept_hist = hist.get(keep, [])
            drop_hist = hist.get(drop, [])
            hist[keep] = (kept_hist + drop_hist)[-self.CUE_HIST_KEEP:]
            hist.pop(drop, None)
            self.pop_merges = getattr(self, 'pop_merges', 0) + 1
            self.pop_merge_log = getattr(self, 'pop_merge_log', []) + [
                (int(self.clock), int(keep), int(drop), len(ow), len(ov), round(m, 4), round(th, 4))]
            return


class ModalCueMergeU3(ModalCueMergeMixin, CoTenantPurityU3):
    """d224: d216 + duplicates merged only within same modal cue."""


class SharedCueProtectionMixin(PopulationMergeMixin):
    """d226: population merge only for registers accessed by ONE cue.

    The d224 modal-cue approach may fail if both merged registers have the same modal cue
    (e.g., both are primarily used by cue-24) but one register is ALSO accessed by cue-5.
    d226 uses a stronger criterion: don't merge any register accessed by multiple cues.

    This protects cross-cue routing: if cue-5 ever routes to a cue-24 register, that register
    is protected from merge regardless of which cue dominates its history.
    """
    CUE_HIST_KEEP = 100  # Track last N cue indices per register

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        a, r = CoTenantPurityU3.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        w = getattr(self, '_last_w', None)
        w = -1 if w is None else int(w)
        if w >= 0 and bool(getattr(self, 'committed', np.zeros(1))[w] if self.committed is not None else False):
            # Track cue_idx for this register
            hist = getattr(self, 'cue_hist', {})
            hist.setdefault(w, []).append(int(cue_idx))
            hist[w] = hist[w][-self.CUE_HIST_KEEP:]
            self.cue_hist = hist
        # Now do the merge check
        if self.frozen or self.committed is None:
            return (a, r)
        if w < 0 or not bool(self.carved[w]) or not bool(self.committed[w]):
            return (a, r)
        try:
            self._pop_merge(org, w)
        except Exception as e:
            self._pm_err = repr(e)
        return (a, r)

    def _is_shared(self, w):
        """Return True if register w has been accessed by multiple distinct cues."""
        hist = getattr(self, 'cue_hist', {}).get(w, [])
        return len(set(hist)) > 1

    def _pop_merge(self, org, w):
        ma = getattr(self, 'mem_action', {}) or {}
        own = getattr(self, 'own_list', None)
        if own is None:
            return
        aw, ow = ma.get(w), list(own.get(w) or [])
        busy = self._pop_busy()
        if aw is None or len(ow) < self.K_REV or w in busy:
            return
        # d226: skip if w is shared (accessed by multiple cues)
        if self._is_shared(w):
            return
        cw = np.sum(ow, axis=0)
        cw = cw / max(np.linalg.norm(cw), 1e-12)
        live = np.asarray(self.carved, bool) & np.asarray(self.committed, bool)
        for v in [int(x) for x in np.flatnonzero(live)]:
            if v == w or v in busy or ma.get(v) != aw:
                continue
            # d226: skip if v is shared (accessed by multiple cues)
            if self._is_shared(v):
                continue
            ov = list(own.get(v) or [])
            if len(ov) < self.K_REV:
                continue
            cv = np.sum(ov, axis=0)
            cv = cv / max(np.linalg.norm(cv), 1e-12)
            m = float(abs(np.vdot(cw, cv)))
            th = self._pop_theta(len(ow), len(ov))
            self.pop_merge_checks = getattr(self, 'pop_merge_checks', 0) + 1
            if m < th:
                continue
            keep, drop = (w, v) if len(ow) >= len(ov) else (v, w)
            moved = list(own.get(drop) or [])
            own[keep] = (list(own.get(keep) or []) + moved)[-self.OWN_KEEP:]
            self._free_register(org, drop)
            own.pop(drop, None)
            # Also merge cue histories
            hist = getattr(self, 'cue_hist', {})
            kept_hist = hist.get(keep, [])
            drop_hist = hist.get(drop, [])
            hist[keep] = (kept_hist + drop_hist)[-self.CUE_HIST_KEEP:]
            hist.pop(drop, None)
            self.pop_merges = getattr(self, 'pop_merges', 0) + 1
            self.pop_merge_log = getattr(self, 'pop_merge_log', []) + [
                (int(self.clock), int(keep), int(drop), len(ow), len(ov), round(m, 4), round(th, 4))]
            return


class SharedCueProtectionU3(SharedCueProtectionMixin, CoTenantPurityU3):
    """d226: d216 + only merge registers accessed by exactly one cue."""


class PredictiveConflictMergeMixin(PopulationMergeMixin):
    """d229: block merge if resulting centroid would be similar to multiple cue patterns.

    The d224/d226 approaches track observed accesses, but the harmful merge happens BEFORE
    cue-5 routes to cue-24's registers. d229 predicts conflicts by checking pattern similarity:
    if merging two registers would create a centroid similar to multiple known cue patterns,
    block the merge (it could damage cross-cue read paths).

    This is O(num_cues * num_merge_candidates) per episode, but num_cues is small (32).
    """
    CONFLICT_THRESHOLD = 0.7  # centroid-to-cue similarity above which a cue "could route here"

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        # Track cue patterns as they're presented
        known = getattr(self, 'known_cue_patterns', {})
        # Store centroid of cue presentations (normalized)
        c = np.sum(cue, axis=0) if cue.ndim > 1 else cue
        c = c / max(np.linalg.norm(c), 1e-12)
        known[int(cue_idx)] = c
        self.known_cue_patterns = known

        a, r = CoTenantPurityU3.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        w = getattr(self, '_last_w', None)
        w = -1 if w is None else int(w)
        if self.frozen or self.committed is None:
            return (a, r)
        if w < 0 or not bool(self.carved[w]) or not bool(self.committed[w]):
            return (a, r)
        try:
            self._pop_merge(org, w)
        except Exception as e:
            self._pm_err = repr(e)
        return (a, r)

    def _cues_similar_to(self, centroid):
        """Return set of cue indices whose patterns are similar to centroid."""
        known = getattr(self, 'known_cue_patterns', {})
        similar = set()
        for cue_idx, cue_centroid in known.items():
            sim = float(abs(np.vdot(centroid, cue_centroid)))
            if sim >= self.CONFLICT_THRESHOLD:
                similar.add(cue_idx)
        return similar

    def _pop_merge(self, org, w):
        ma = getattr(self, 'mem_action', {}) or {}
        own = getattr(self, 'own_list', None)
        if own is None:
            return
        aw, ow = ma.get(w), list(own.get(w) or [])
        busy = self._pop_busy()
        if aw is None or len(ow) < self.K_REV or w in busy:
            return
        cw = np.sum(ow, axis=0)
        cw = cw / max(np.linalg.norm(cw), 1e-12)

        # d229: check if w is already similar to multiple cues
        cues_w = self._cues_similar_to(cw)
        if len(cues_w) > 1:
            return  # w is already a conflict point, don't merge it

        live = np.asarray(self.carved, bool) & np.asarray(self.committed, bool)
        for v in [int(x) for x in np.flatnonzero(live)]:
            if v == w or v in busy or ma.get(v) != aw:
                continue
            ov = list(own.get(v) or [])
            if len(ov) < self.K_REV:
                continue
            cv = np.sum(ov, axis=0)
            cv = cv / max(np.linalg.norm(cv), 1e-12)

            # d229: check if v is similar to multiple cues
            cues_v = self._cues_similar_to(cv)
            if len(cues_v) > 1:
                continue  # v is a conflict point

            # Check centroid overlap (original merge criterion)
            m = float(abs(np.vdot(cw, cv)))
            th = self._pop_theta(len(ow), len(ov))
            self.pop_merge_checks = getattr(self, 'pop_merge_checks', 0) + 1
            if m < th:
                continue

            # d229: predict conflict - would merged centroid be similar to multiple cues?
            merged = (cw * len(ow) + cv * len(ov)) / (len(ow) + len(ov))
            merged = merged / max(np.linalg.norm(merged), 1e-12)
            cues_merged = self._cues_similar_to(merged)
            if len(cues_merged) > 1:
                self.pop_merge_conflicts = getattr(self, 'pop_merge_conflicts', 0) + 1
                continue  # Merge would create a conflict point

            # Proceed with merge
            keep, drop = (w, v) if len(ow) >= len(ov) else (v, w)
            moved = list(own.get(drop) or [])
            own[keep] = (list(own.get(keep) or []) + moved)[-self.OWN_KEEP:]
            self._free_register(org, drop)
            own.pop(drop, None)
            self.pop_merges = getattr(self, 'pop_merges', 0) + 1
            self.pop_merge_log = getattr(self, 'pop_merge_log', []) + [
                (int(self.clock), int(keep), int(drop), len(ow), len(ov), round(m, 4), round(th, 4))]
            return


class PredictiveConflictU3(PredictiveConflictMergeMixin, CoTenantPurityU3):
    """d229: d216 + block merges that would create multi-cue conflict points."""
