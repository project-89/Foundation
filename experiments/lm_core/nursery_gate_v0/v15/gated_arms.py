"""Arms with the physically ARBITRATED read (d160-): one free settle of the whole body in which the dense memory store
is muted by register activity (gated_read.gated_langevin2) and the rule organ stays on.

Why: d156/d155 - the fully physical read with an ungated store loses revision (R5 0/4) and pressure retention; d158
located the stale answer in the dense store alone (registers without the organs revise correctly). The canon's
two-system read is exclusive arbitration (a familiar cue is answered by its register with the organ disengaged; the
no-arbitration arm lost retention, two_system/DESIGN.md section 5). Here arbitration is done by the body: the store's
drive is scaled by gamma = 1 / (1 + (A / a0)^2), A the strongest register's power; with GT_GRAD the exact gradient of
the gated energy also acts on the winning register (+ 4 A gamma^2 / a0^2 E_T w_k), so register and store arbitrate in
one energy. No register is chosen, quenched or disconnected; no digital familiarity test. The chaining hop is not here
(still the controller's).

Read twins train exactly as their parent (respond is called inside training only when a learner is frozen, which no
suite does; the parent's read runs first so every random stream is consumed identically, and the settle draws its own
noise from a counter-seeded generator), so suite scores are paired comparisons of the read paths."""
import os
import sys
from dataclasses import replace
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import learner_v015 as LV  # noqa: E402
from learner_v015 import NurseryV015U3  # noqa: E402
import substrate_arms as SA  # noqa: E402
import gated_read as GR2  # noqa: E402


def _gated_read(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
    base = np.asarray(NurseryV015U3.respond(self, org, cue_idx, cue, mask, world, reps=reps, rng=rng))
    C, M = np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0)
    if C.shape[0] != base.shape[0] or org.T is None:
        return base
    self._gt_count = getattr(self, '_gt_count', 0) + 1
    r = np.random.default_rng([4246, self._gt_count])
    Tr = getattr(self, 'T_rule', None)
    o = replace(org, body=replace(org.body, lam=self.GT_LAM))
    B, N, n = self.reps, org.N, C.shape[0]
    fin = GR2.gated_langevin2(LV.init_state(r, n * B, N), o, r, org.phys.query_steps, np.repeat(C, B, 0),
                              np.repeat(M, B, 0), self.GT_G * org.T, None if Tr is None else self.GT_R * Tr, self.GT_A0,
                              self._regs(org), grad=self.GT_GRAD)
    out = LV.mouth_scores(fin, world.action_codes).reshape(n, B, -1).mean(1).argmax(1)
    self.gt_calls = getattr(self, 'gt_calls', 0) + int(n)
    self.gt_agree = getattr(self, 'gt_agree', 0) + int((out == base).sum())
    return out


class GatedReadTwinU3(NurseryV015U3):
    """Read twin of U3: U3's training exactly, answers by the arbitrated physical read."""
    GT_G, GT_R, GT_LAM, GT_A0, GT_GRAD = 1.0, 2.0, 3.0, 2.5, False
    respond = _gated_read


class CLSGatedReadU3(SA.OnlineSlowStore2TReplayU3):
    """The CLS store (local two-timescale write + interleaved replay) with the arbitrated physical read."""
    GT_G, GT_R, GT_LAM, GT_A0, GT_GRAD = 1.0, 2.0, 3.0, 2.5, False
    respond = _gated_read


def _two_phase(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
    """Exclusive arbitration done by the body (gated_read.two_phase_read): settle with the dense store off; presentations
    no register engages (pooled winning-register power below TP_THETA, the novelty sensor's threshold) are answered by a
    second settle with every register disconnected and the store on (TP_G T + TP_R T_rule)."""
    base = np.asarray(NurseryV015U3.respond(self, org, cue_idx, cue, mask, world, reps=reps, rng=rng))
    C, M = np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0)
    if C.shape[0] != base.shape[0] or org.T is None:
        return base
    self._tp_count = getattr(self, '_tp_count', 0) + 1
    out, frac, _ = GR2.two_phase_read(org, self, C, M, world.action_codes, np.random.default_rng([4247, self._tp_count]),
                                      self.TP_THETA, self.TP_G, r=self.TP_R)
    self.tp_calls = getattr(self, 'tp_calls', 0) + int(C.shape[0])
    self.tp_agree = getattr(self, 'tp_agree', 0) + int((out == base).sum())
    self.tp_phase2 = getattr(self, 'tp_phase2', 0) + int(round(frac * C.shape[0]))
    return out


class TwoPhaseTwinU3(NurseryV015U3):
    """Read twin of U3: U3's training exactly, answers by exclusive arbitration done by the body."""
    TP_THETA, TP_G, TP_R = 1.55, 0.25, 2.0
    respond = _two_phase


class CLSTwoPhaseU3(SA.OnlineSlowStore2TReplayU3):
    """The CLS store (local two-timescale write + interleaved replay) with the body's exclusive arbitration."""
    TP_THETA, TP_G, TP_R = 1.55, 0.25, 2.0
    respond = _two_phase


class MostPhysical3U3(SA.PhysAddrU3b, CLSTwoPhaseU3):
    """Every substrate move that survived dev: addressing and novelty by the body's own competition (PhysAddrU3b), the
    CLS store, and the body's exclusive arbitration at read (the same novelty threshold decides familiarity in learning
    and in the read). Remaining named scaffolds: the replay source, the rule organ's write, revision/identity
    bookkeeping, consolidation policy, the chaining hop."""


def _drive_read(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
    """Exclusive arbitration by the body with familiarity from the registers' INPUT drive (gated_read.drive_gated_read):
    a presentation whose strongest register drive (the normalized current from the clamped sensory layer; U3's own key
    match, use_proto = False) reaches DR_THETA is answered by one free settle with the dense store off and the registers
    competing; the others by one settle with every register disconnected and the store on (DR_G T + DR_R T_rule). DR_GFAM:
    the store's gain in the familiar branch (0 = exclusive; d159d: 0.15 lets the store break near-copy and overload
    ties)."""
    base = np.asarray(NurseryV015U3.respond(self, org, cue_idx, cue, mask, world, reps=reps, rng=rng))
    C, M = np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0)
    if C.shape[0] != base.shape[0] or org.T is None:
        return base
    self._dr_count = getattr(self, '_dr_count', 0) + 1
    out, frac, _ = GR2.drive_gated_read(org, self, C, M, world.action_codes, np.random.default_rng([4248, self._dr_count]),
                                        self.DR_THETA, self.DR_G, r=self.DR_R, committed_only=self.DR_COMMITTED,
                                        g_fam=self.DR_GFAM)
    self.dr_calls = getattr(self, 'dr_calls', 0) + int(C.shape[0])
    self.dr_agree = getattr(self, 'dr_agree', 0) + int((out == base).sum())
    self.dr_novel = getattr(self, 'dr_novel', 0) + int(round(frac * C.shape[0]))
    return out


class DriveReadTwinU3(NurseryV015U3):
    """Read twin of U3 (d160): U3's training exactly; answers by exclusive arbitration with familiarity from the
    registers' input drive. theta = U3's own novelty threshold (theta_new 0.5); store 0.25 and rule organ 2 (d146) in
    the novel branch; store OFF in the familiar branch (DR_GFAM 0: any store vote there breaks revision, d158e: 0.05 ->
    R5 2/4, 0.15 -> 0/4). theta 0.55 = U3's own size-aware read threshold theta_join(n) for mature registers (the L1-law
    midpoint of the other-cue tail and S(n): 0.549 at n 8, 0.567 at n 96); d158d/d159c: pressure 0.707 vs 0.620 at 0.5
    (U3 0.693), capacity 0.826 vs 0.802, revision 3/4 either way."""
    DR_THETA, DR_G, DR_R, DR_COMMITTED, DR_GFAM = 0.55, 0.25, 2.0, False, 0.0
    respond = _drive_read


class CLSDriveReadU3(SA.OnlineSlowStore2TReplayU3):
    """The CLS store (local two-timescale write + interleaved replay) with the drive-arbitrated physical read (d161),
    the store off in the familiar branch, theta 0.55 (U3's theta_join for mature registers)."""
    DR_THETA, DR_G, DR_R, DR_COMMITTED, DR_GFAM = 0.55, 0.25, 2.0, False, 0.0
    respond = _drive_read



def _drive_index(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
    """The drive-gated exclusive read with the slow store's index and qualifying-only register competition
    (gated_read.drive_index_read, DI_KW). The parent's read runs first, so every random stream is consumed as the
    parent consumes it; the read draws its settle noise from a counter-seeded generator."""
    base = np.asarray(NurseryV015U3.respond(self, org, cue_idx, cue, mask, world, reps=reps, rng=rng))
    C, M = np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0)
    if C.shape[0] != base.shape[0] or org.T is None:
        return base
    self._di_count = getattr(self, '_di_count', 0) + 1
    out, br = GR2.drive_index_read(org, self, C, M, world.action_codes, np.random.default_rng([4249, self._di_count]),
                                   **self.DI_KW)
    n = int(C.shape[0])
    self.di_calls = getattr(self, 'di_calls', 0) + n
    self.di_agree = getattr(self, 'di_agree', 0) + int((out == base).sum())
    self.di_store = getattr(self, 'di_store', 0) + int(round(br["store"] * n))
    self.di_novel = getattr(self, 'di_novel', 0) + int(round(br["novel"] * n))
    self.di_hop = getattr(self, 'di_hop', 0) + int(round(br.get("hop", 0.0) * n))
    return out


# The physical read (DESIGN.md 8.4), chosen on U3's and the CLS arm's captured states and U3's end states (f 2/3):
DI_KW_V2 = dict(theta=0.5, g=0.25, r=2.0, r_fam=2.0, margin=0.02, index=True, committed_only=True, excess_wta=0.05,
                reg_count="own", index_veto="auth_key", veto_kappa=0.75)


class IndexKeysMixin:
    """Keeps, for every consolidated memory, the released (or demoted) register's own sensory -> register coupling rows
    and its n_acc at that moment (index_keys_phys[k]), as capture_eval.CaptureU3L does: the store's index units carry
    physical keys (gated_read.index_claims_phys). Bookkeeping only (no random draws, nothing the learner reads)."""

    def _keep_index_keys(self, before, K, n0):
        new = set(getattr(self, 'consol', {}) or {}) - before
        if new:
            self.index_keys_phys = getattr(self, 'index_keys_phys', {})
            for k in new:
                self.index_keys_phys[k] = (K, n0)

    def _release__V014r(self, org, regs, v, ex, t):
        before = set(getattr(self, 'consol', {}) or {})
        K, n0 = np.array(org.C[np.ix_(regs[int(v)], np.arange(16))], copy=True), int(self.n_acc[int(v)])
        NurseryV015U3._release__V014r(self, org, regs, v, ex, t)
        self._keep_index_keys(before, K, n0)

    def _demote(self, org, w):
        before = set(getattr(self, 'consol', {}) or {})
        regs = self._regs(org)
        K, n0 = np.array(org.C[np.ix_(regs[int(w)], np.arange(16))], copy=True), int(self.n_acc[int(w)])
        NurseryV015U3._demote(self, org, w)
        self._keep_index_keys(before, K, n0)


# The physical read with PHYSICAL index keys and no authority (DESIGN.md 8.5): every routing decision on currents through
# couplings, d170 (U3 at the Lean f): revision 3/4 as U3, capacity 0.887-0.892, near-copy A kept 0.698-0.707 / S 0.89.
DI_KW_V3 = dict(theta=0.5, g=0.25, r=2.0, r_fam=2.0, margin=0.05, index=True, committed_only=True, excess_wta=0.05,
                reg_count="own", index_keys="phys")


class DriveIndexTwinU3(NurseryV015U3):
    """Read twin of U3 (d168): U3's training exactly; the read routes on physical currents only (DESIGN.md 8.4).
    familiar   a committed register's input current reaches theta_new (0.5); of those, only the registers whose
               biased current (drive - S(n), n the successes since the register's last rewrite) is within 0.05 of
               the best take part (the others disconnected): one free settle, dense store off, rule organ 2 T_rule
    store      the slow store's INDEX (one key per consolidated memory, read as a coupling current, bias S(n_ex))
               claims a presentation when its excess beats every committed register's by 0.02, unless an authority
               register (one the identity controller just rewrote) whose key overlaps the index key by 0.75 or more
               is driven to theta: the dense store answers alone
    novel      registers disconnected, 0.25 T + 2 T_rule
    Captured states (f 2/3): revision R5 3/4 as U3 (U3's own seed 102 fails), pressure 0.694 vs 0.693; end states:
    capacity 0.898 vs 0.875, near-copy A / S 0.781 / 0.875 vs 0.792 / 0.797, G2 held-out 0.911 vs 0.802."""
    DI_KW = DI_KW_V2
    respond = _drive_index


class CLSDriveIndexU3(SA.OnlineSlowStore2TReplayU3):
    """The CLS store (local two-timescale write + interleaved replay) with DriveIndexTwinU3's read (d169). Captured
    states (f 2/3): revision 4/4, new 0.98 / 0.94 / 0.99 / 0.85 vs the CLS arm's routed read 0.71 / 0.87 / 1.0 / 0.71
    (d161's drive read: 2/4); pressure 0.645 vs 0.670."""
    DI_KW = DI_KW_V2
    respond = _drive_index


class DriveIndexPhysTwinU3(IndexKeysMixin, NurseryV015U3):
    """Read twin of U3 (d171) with DI_KW_V3: the store's index through the released registers' own keys, no authority
    in the read."""
    DI_KW = DI_KW_V3
    respond = _drive_index


class CLSDriveIndexPhysU3(IndexKeysMixin, SA.OnlineSlowStore2TReplayU3):
    """The CLS store with DriveIndexPhysTwinU3's read (not yet run; it needs a CLS baseline at the Lean f)."""
    DI_KW = DI_KW_V3
    respond = _drive_index


# The physical read with the RE-ENTRANT BEAT (DESIGN.md 8.6, d172): DI_KW_V3 plus the physical form of U3's chaining
# hop (gated_read.reentrant_hop). d171: without it the chain suite falls to chance (chained 0.23 vs U3 0.98).
DI_KW_V4 = dict(DI_KW_V3, hop="q")


class DriveIndexHopTwinU3(IndexKeysMixin, NurseryV015U3):
    """Read twin of U3 (d173) with DI_KW_V4: a presentation the read sends to the novel branch that drives a carved
    register to theta gets a first beat with the dense store off and those registers attached; the output layer's
    settled pattern is re-entered on the sensory layer and read again when it drives a committed register to theta
    (U3's hop: the controller engages the best carved register and tests the output pattern against its prototypes)."""
    DI_KW = DI_KW_V4
    respond = _drive_index
