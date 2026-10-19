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
