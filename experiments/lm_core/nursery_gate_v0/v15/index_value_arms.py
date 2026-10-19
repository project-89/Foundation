"""d190: the slow store's index units carry the released register's OUTPUT bonds as well as its key (index values).

Why (DESIGN.md 5.10, 7.18, 8.2): the near-copy originals the read loses are answered by the SLOW STORE. V4's index
(gated_arms.IndexKeysMixin, gated_read.index_claims_phys) routes such a presentation correctly to the original's
consolidated memory, but the answer then comes from the dense triad store T, a smooth map of the archive: once a
near-copy (overlap 0.8-0.85) with another action is learned next to the original, T answers the original with the
near-copy's action (probe_d119_U3_*: reads with index match about 0.70 still give the S action). The notebook twin
(d129) reads the consolidated memory's own action from the controller's records and keeps A at 0.93.

The physical form of that record is the released register's own output couplings. IndexKeysMixin already copies the
register's sensory -> register rows into the memory's index unit at release (and demotion); IndexValuesMixin copies the
register's full coupling rows (key rows to P, output rows to L, its internal block) in the same bookkeeping step. In
the read, a presentation the index claims (V4's rule unchanged: size-aware excess beating every committed register's
by the margin) is answered by ONE settle with that index unit attached exactly as a register would be (dense store off,
rule organ r_fam T_rule, every other register disconnected): the index unit is a slow register. Consolidated memories
without recorded rows (none are expected) keep V4's dense-store answer.

Pairing: the d187b read (commit_arms._drive_index_phys) runs first and unchanged, consuming every random stream as
d187b does; only the claimed presentations are then re-answered, from a counter-seeded generator. Training is d187b's
exactly (the mixin only records rows), so suite differences are the read's alone.

Accounting (substrate vision): the copy at release is a controller step of the same class as the index-key copy
(ledger "index key copy"); the read itself is currents and one settle. The index bank grows by one unit (two hidden
units with key and output rows) per consolidated memory, as V4's index keys already do; iv_units records its size."""
import os
import sys
from dataclasses import replace
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import learner_v015 as LV  # noqa: E402
import gated_read as GR2  # noqa: E402
P, L = slice(0, 16), slice(16, 32)               # sensory and output units (v05/organism.py)
from commit_arms import phys_committed, _drive_index_phys  # noqa: E402
from alloc_arms import TopUpWeakestRecycleU3  # noqa: E402
from learner_v015 import NurseryV015U3  # noqa: E402


class IndexValuesMixin:
    """Records, for every consolidated memory created by a release or a demotion, the register's full coupling rows
    (C[units, :]) and its unit indices at that moment (index_rows_phys[k]). Bookkeeping only: no random draws, nothing
    the learner reads."""

    def _keep_index_rows(self, before, R, units):
        new = set(getattr(self, 'consol', {}) or {}) - before
        if new:
            self.index_rows_phys = getattr(self, 'index_rows_phys', {})
            for k in new:
                self.index_rows_phys[k] = (R, np.asarray(units, dtype=int))

    def _release__V014r(self, org, regs, v, ex, t):
        before = set(getattr(self, 'consol', {}) or {})
        u = np.atleast_1d(regs[int(v)])
        R = np.array(org.C[u, :], copy=True)
        super()._release__V014r(org, regs, v, ex, t)
        self._keep_index_rows(before, R, u)

    def _demote(self, org, w):
        before = set(getattr(self, 'consol', {}) or {})
        u = np.atleast_1d(self._regs(org)[int(w)])
        R = np.array(org.C[u, :], copy=True)
        super()._demote(org, w)
        self._keep_index_rows(before, R, u)


def index_claims_phys_k(org, lr, C, M):
    """gated_read.index_claims_phys, also returning the claiming memory's consol key (None where nothing claims)."""
    n = C.shape[0]
    e_out, k_out = np.full(n, -np.inf), [None] * n
    cons = getattr(lr, "consol", {}) or {}
    phys = getattr(lr, "index_keys_phys", {}) or {}
    if not cons:
        return e_out, k_out
    U = np.where(M, np.exp(1j * C), 0.0)
    nu = np.linalg.norm(U, axis=1)[:, None]
    Uo = np.stack([LV.unit_obs(C[i], M[i]) for i in range(n)])
    cur, bias, ncs, keys = [], [], [], []
    for k, d in cons.items():
        if k in phys:
            K, n0 = phys[k]
            cur.append((np.abs(U @ K.T) / (np.linalg.norm(K, axis=1)[None, :] * nu + 1e-12)).mean(axis=1))
            bias.append(LV.S_law(max(int(n0), 1)))
        elif d.get("centroid") is not None:
            cur.append(np.abs(Uo @ np.asarray(d["centroid"]).conj()))
            bias.append(LV.S_law(len(d["ex"])))
        else:
            continue
        ncs.append(d.get("nc", []) or [])
        keys.append(k)
    if not cur:
        return e_out, k_out
    cur = np.stack(cur, axis=1)
    best = cur.argmax(1)
    s_rev = LV.S_law(lr.K_REV)
    for i in range(n):
        j = int(best[i])
        m = float(cur[i, j])
        if m < lr.theta_new:
            continue
        e = m - bias[j]
        if any(abs(np.vdot(c, Uo[i])) - s_rev > e for c in ncs[j]):
            continue
        e_out[i], k_out[i] = e, keys[j]
    return e_out, k_out


def store_claims(org, lr, C, M, kw):
    """The V4 store claim (gated_read.drive_index_read with index_keys 'phys', no veto), with the claiming memory."""
    drv = GR2.register_drive(org, lr, C, M)
    com = (np.asarray(lr.carved, bool) & np.asarray(lr.committed, bool)) if lr.committed is not None else np.zeros(drv.shape[1], bool)
    if kw.get("reg_count", "acc") == "own":
        own = getattr(lr, "own_list", {}) or {}
        cnt = np.array([len(own.get(w, []) or []) or int(lr.n_acc[w]) for w in range(drv.shape[1])])
    else:
        cnt = np.asarray(lr.n_acc, dtype=int)
    bias = np.array([LV.S_law(max(int(x), 1)) for x in cnt])
    n = C.shape[0]
    e_r = np.where(com[None, :], drv - bias[None, :], -np.inf).max(1) if com.any() else np.full(n, -np.inf)
    e_c, k_c = index_claims_phys_k(org, lr, C, M)
    claim = np.isfinite(e_c) & (e_c > e_r + kw.get("margin", 0.02))
    return claim, k_c


def load_index_unit(org, lr, k, slot=0):
    """A copy of org with memory k's index unit standing in register `slot`'s units: its recorded rows to P and L and its
    internal block (Hermitian: the columns are the conjugate rows)."""
    R, uv = lr.index_rows_phys[k]
    ut = np.atleast_1d(lr._regs(org)[slot])
    R2 = np.zeros_like(R)
    R2[:, P] = R[:, P]
    R2[:, L] = R[:, L]
    R2[:, ut] = R[:, uv]
    Cl = np.array(org.C, copy=True)
    Cl[ut, :] = R2
    Cl[:, ut] = R2.conj().T
    return replace(org, C=Cl)


def _drive_index_values(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
    out = np.asarray(_drive_index_phys(self, org, cue_idx, cue, mask, world, reps=reps, rng=rng))
    C, M = np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0)
    rows_db = getattr(self, 'index_rows_phys', {}) or {}
    if C.shape[0] != out.shape[0] or org.T is None or not rows_db:
        return out
    bit = self.committed
    try:
        self.committed = phys_committed(org, self, world.action_codes, self.COMMIT_ACT)
        claim, k_c = store_claims(org, self, C, M, self.DI_KW)
    finally:
        self.committed = bit
    groups = {}
    for i in np.flatnonzero(claim):
        if k_c[i] in rows_db:
            groups.setdefault(k_c[i], []).append(int(i))
    if not groups:
        return out
    self._iv_count = getattr(self, '_iv_count', 0) + 1
    r = np.random.default_rng([4250, self._iv_count])
    Tr = getattr(self, 'T_rule', None)
    Tr = np.zeros_like(org.T) if Tr is None else Tr
    new = out.copy()
    for k, rr in groups.items():
        rr = np.array(rr)
        new[rr] = GR2._settle_rows(load_index_unit(org, self, k, slot=0), self, r, rr, C, M, world.action_codes,
                                   self.DI_KW.get("r_fam", 2.0) * Tr, 3.0, connected=(0,))
    n = int(sum(len(v) for v in groups.values()))
    self.iv_claims = getattr(self, 'iv_claims', 0) + n
    self.iv_changed = getattr(self, 'iv_changed', 0) + int((new != out).sum())
    self.iv_units = max(int(getattr(self, 'iv_units', 0) or 0), len(rows_db))
    return new


class IndexValueReadU3(IndexValuesMixin, TopUpWeakestRecycleU3):
    """d190: d187b (TopUpWeakestRecycleU3) with index values: a presentation the slow store's index claims is answered
    by the claiming memory's index unit (the released register's own key and output rows) instead of the dense store."""
    respond = _drive_index_values


class EarlyDemoteMixin:
    """d191: an UNDECIDED identity look at any failure k >= 3 demotes the register's memory to the slow store and revises
    the register at once; U3 waits for its last look (k = K_REV = 6) to do so.

    Why (DESIGN.md 5.2, 8.9 R5): with the protected overlap rho0 = 0.9 one failed presentation carries d' ~ 1.1 of
    same-vs-near-copy evidence, so a confirmed 'changed' at alpha 0.044 with power 0.95 needs ~9 failures: no statistic
    makes R5's 10-episode flip reliable while behaviour waits for the identity decision (measured: confirmed by look 6
    ~0.6; seed 102's designed 4 % false split at look 6 never routes). Decoupling does: the old memory is kept exactly
    (with index values, IndexValuesMixin) and the register is free to learn the new action now. Reads arbitrate by the
    size-aware excess: for the SAME stimulus the fresh register wins the tie (the store must beat it by the margin;
    L1Law.excessRead_unbiased), for a near-copy's original the index wins by (1 - rho_c) S(n) ~ 0.136 > margin
    (SpineRead.storeClaim_nearCopy_iff). The split and positive-'changed' tests keep their designed per-look levels;
    the decision continues on the linked evidence as after U3's late demotion."""

    def _confirm_change(self, w):
        nn, ns = len(getattr(self, 'near_checks', []) or []), getattr(self, 'splits_made', 0)
        r = NurseryV015U3._confirm_change(self, w)
        if r or not self.IDENTITY2:
            return r
        nc = getattr(self, 'near_checks', []) or []
        if len(nc) > nn and getattr(self, 'splits_made', 0) == ns and not nc[-1][4]:   # an early look, undecided
            self.misroute_defers = getattr(self, 'misroute_defers', 0) - 1
            self.early_demotes = getattr(self, 'early_demotes', 0) + 1
            self._reopen_demote = int(w)
            return True
        return r


class EarlyDemoteIndexValueU3(EarlyDemoteMixin, IndexValueReadU3):
    """d191: d190 (index values) + early demotion of undecided identity looks."""


class EarlyDemoteU3(EarlyDemoteMixin, TopUpWeakestRecycleU3):
    """d191b: d187b + early demotion, without index values (the demoted memory is answered by the dense store)."""
