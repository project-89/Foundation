"""Substrate arms of NurseryV015U3 (dev, d133-, 2026-10-16): move controller jobs onto the physics one at a time.

Michael 2026-10-16: "The more we can have on the substrate and physics the better." d129 (DESIGN.md section 6) showed
the controller's digital records answer better than the physics on every memory suite. Each arm here moves one job:

  NurseryV015U3EP   the slow store is written by the substrate only. U3's sleep ends with a ridge least-squares refit
                    of org.T from the exemplar archive (sleep__V014t), which replaced the EP-written T at 24 of 24
                    capacity sleeps (d132 research). Here the refit is off: T keeps what EP triple-moment replay wrote.
                    Training differs from U3, so compare suite results directly.
  PhysReadTwinU3    the READ is one free physical settle: no register is chosen, none is quenched or disconnected; the
                    registers compete through the body's own inhibition (lam), with the slow store on or off. Training
                    is exactly U3's (respond is called inside an episode only when the learner is frozen, which no suite
                    does; the twin runs U3's read first so every random stream is consumed identically, and draws its
                    own settle noise from a private counter-seeded generator), so suite scores are a paired comparison
                    of read paths on identical learner states, as for the notebook twin (twin_notebook.py).
"""
import contextlib
import os
import sys
from dataclasses import replace
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import learner_v015 as LV  # noqa: E402
from learner_v015 import NurseryV015U3  # noqa: E402
import organism_w1 as _ow  # noqa: E402  (importable once learner_v015 has set the body paths)
_IU, _JU = _ow.IU, _ow.JU


class NurseryV015U3EP(NurseryV015U3):
    """U3 without the sleep's least-squares refit of the slow store (sleep__V014t minus the refit)."""

    def sleep(self, org, world):
        r = self.sleep__V014s(org, world)
        self._sleep_epoch = getattr(self, '_sleep_epoch', 0) + 1
        return r


class PhysReadTwinU3(NurseryV015U3):
    """Answers from one free settle of the whole body (see the module docstring). PR_* select the variant."""
    PR_LAM = 1.0
    PR_CLAMP = 96.0
    PR_ORGAN = True
    PR_QUIET = False

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        base = np.asarray(super().respond(org, cue_idx, cue, mask, world, reps=reps, rng=rng))
        C, M = np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0)
        if C.shape[0] != base.shape[0]:
            return base
        self._pr_calls = getattr(self, '_pr_calls', 0) + 1
        r = np.random.default_rng([4242, self._pr_calls])
        o = replace(org, body=replace(org.body, lam=self.PR_LAM), phys=replace(org.phys, clamp_strength=self.PR_CLAMP))
        B, N, n = self.reps, org.N, C.shape[0]
        w0 = LV.init_state(r, n * B, N)
        if self.PR_QUIET:
            w0[:, org.body.hidden] = 0.0
        ctx = contextlib.nullcontext() if self.PR_ORGAN else LV.organ_off(o)
        with ctx:
            fin, _ = LV.settle_raw(w0, o, r, org.phys.query_steps, np.repeat(C, B, 0), np.repeat(M, B, 0))
        sc = LV.mouth_scores(fin, world.action_codes).reshape(n, B, -1).mean(1)
        out = sc.argmax(1)
        self.pr_calls = getattr(self, 'pr_calls', 0) + int(n)
        self.pr_agree = getattr(self, 'pr_agree', 0) + int((out == base).sum())
        return out


class PhysReadTwinU3L2(PhysReadTwinU3):
    PR_LAM = 2.0


class PhysReadTwinU3NoOrgan(PhysReadTwinU3):
    PR_ORGAN = False


class PhysAddrU3(NurseryV015U3):
    """Training-time ADDRESSING by the body's own competition (d135).

    Per presentation, one free settle of the whole body with the cue clamped (organ off, the body's own lam = 1, no
    quench, no disconnection; noise from a private counter-seeded generator) gives every register's power
    A_m = sum_k |w_k|^2 (mean over the B replicas). The address is the physical winner: familiar iff the winner is
    carved and A_w >= PA_THETA; otherwise the cue is novel and the FREE register with the most power is recruited
    (U3: free[0] by decree); with no free register, U3's LRU recycle. Every address-time familiarity test (the
    eviction gate, the bookkeeping peeks) reads the same settle: inside address__TwoSystemV08 only, key_match is
    replaced by the scaled power theta_new * A_m / PA_THETA, which gives the same decisions as comparing A_m with
    PA_THETA and whose argmax is the physical winner. Key writes, identity tests, split routing and reads are U3's.
    PA_THETA = 2.91 is CALIBRATED, not derived: it matches the digital rule's familiar rate on trained cues (0.62) on
    the d132 probe states (capacity 101-102), where it gave fewer false-familiar novel cues (0.115 vs 0.188)."""
    PA_THETA = 2.91
    PA_ORGAN = False

    def _pa_power(self, org, cue, mask, regs):
        cue, mask = np.atleast_2d(cue), np.atleast_2d(mask)
        key = (cue.tobytes(), mask.tobytes(), len(regs))
        cache = getattr(self, '_pa_cache', None)
        if cache is not None and cache[0] == key:
            return cache[1]
        self._pa_count = getattr(self, '_pa_count', 0) + 1
        r = np.random.default_rng([777, self._pa_count])
        B, N = self.reps, org.N
        ctx = contextlib.nullcontext() if self.PA_ORGAN else LV.organ_off(org)
        with ctx:
            fin, _ = LV.settle_raw(LV.init_state(r, B, N), org, r, org.phys.query_steps, np.repeat(cue[:1], B, 0),
                                   np.repeat(mask[:1], B, 0))
        A = np.stack([(np.abs(fin[:, u]) ** 2).sum(1) for u in regs], axis=1).mean(0)
        self._pa_cache = (key, A)
        return A

    def address__TwoSystemV08(self, org, cue, mask, regs):
        A = self._pa_power(org, cue, mask, regs)
        mod = {int(u[0]): m for m, u in enumerate(regs)}
        scale = self.theta_new / self.PA_THETA
        outer = 'key_match' in self.__dict__
        if not outer:
            self.key_match = lambda org_, cue_, mask_, units: float(scale * A[mod[int(units[0])]])
        try:
            return NurseryV015U3.address__TwoSystemV08(self, org, cue, mask, regs)
        finally:
            if not outer:
                del self.key_match

    def fn__learners_2s__address(self, org, cue, mask, regs):
        A = self._pa_power(org, cue, mask, regs)
        w = int(np.argmax(A))
        if self.carved[w] and A[w] >= self.PA_THETA:
            self.pa_familiar = getattr(self, 'pa_familiar', 0) + 1
            return (w, True)
        free = np.flatnonzero(~self.carved)
        if free.size:
            self.pa_recruited = getattr(self, 'pa_recruited', 0) + 1
            return (int(free[int(np.argmax(A[free]))]), False)
        return NurseryV015U3.fn__learners_2s__address(self, org, cue, mask, regs)


class PhysAddrU3b(PhysAddrU3):
    """PhysAddrU3 with the LIKE-FOR-LIKE novelty threshold (d147). d135 calibrated PA_THETA = 2.91 by matching the
    digital rule's familiar RATE on trained cues at END states; on the d132 power-vs-key-match curve that threshold
    sits at key match ~0.65, far above the digital rule's theta_new = 0.5, so young registers (own match S(1)..S(6)
    ~ 0.50-0.65) were judged novel and churned. Here PA_THETA = A(key match 0.5) on the pooled curve (1.53; capacity
    states 1.66-1.68, similar14 states 1.34-1.42), rounded to 1.55."""
    PA_THETA = 1.55


class DriveIdentityU3(NurseryV015U3):
    """Revision decided from RUNNING DRIVE STATISTICS a register can hold, not from stored observation sets (d148).

    U3's two-sided identity decision uses (a) a permutation two-class test over all pairwise overlaps of the stored
    success and failure observations (split if the failures form their own cluster), and (b) a near-copy test: the
    failures' mean match to the own centroid, against tables SIMULATED from the world generator at overlap 0.9.
    Here, with the register's key standing for the own centroid (the CRM key is the running mean of the same
    successes), only per-register running statistics are used:
      drive_s  each success's match to the centroid of the other successes (leave-one-out: the drive the key gave
               before the success was added), mean and sd;  drive_f  each failure's match to the success centroid.
      split    one-sided two-sample z test: failures drive the register LESS than successes (a different stimulus);
      changed  reject 'near-copy at overlap RHO0': mean drive_f above RHO0 * mean(drive_s) by z_alpha * sd / sqrt(k)
               (L1 law: a near-copy's expected match is the overlap times the same-stimulus match).
    Same alpha schedule and looks as U3; the decisions just change their statistic."""
    RHO0 = 0.9

    def _drive_stats(self, O, F):
        O, F = np.asarray(O), np.asarray(F)
        n = len(O)
        tot = O.sum(0)
        loo = []
        for i in range(n):
            c = tot - O[i]
            c = c / max(np.linalg.norm(c), 1e-12)
            loo.append(abs(np.vdot(c, O[i])))
        c = tot / max(np.linalg.norm(tot), 1e-12)
        df = np.abs(F @ c.conj())
        return np.array(loo), df

    def _two_class_p(self, O, F, rng):
        ds, df = self._drive_stats(O, F)
        sd = max(float(ds.std(ddof=1)) if len(ds) > 1 else 0.1, 1e-3)
        z = (df.mean() - ds.mean()) / (sd * np.sqrt(1.0 / len(df) + 1.0 / len(ds)))
        self.drive_split_checks = getattr(self, 'drive_split_checks', 0) + 1
        return float(_norm_cdf(z)), float(df.mean() - ds.mean())

    def _l1_stat(self, own, fails):
        ds, df = self._drive_stats(own, fails)
        self._drive_ctx = (float(ds.mean()), max(float(ds.std(ddof=1)) if len(ds) > 1 else 0.1, 1e-3))
        return float(df.mean())

    def _near_p(self, n, k, t):
        mu_s, sd = getattr(self, '_drive_ctx', (0.6, 0.1))
        z = (t - self.RHO0 * mu_s) / (sd / np.sqrt(max(int(k), 1)))
        self.drive_near_checks = getattr(self, 'drive_near_checks', 0) + 1
        return float(1.0 - _norm_cdf(z))


def gated_langevin(w0, org, rng, steps, cue, cue_mask, T_eff, a0, regs):
    """organism_w1.langevin (no nudge, no sampling) with the triad organ's drive scaled per replica by
    gamma = 1 / (1 + (A_max / a0)^2), A_max = the strongest register's power sum_k |w_k|^2 at that step: an engaged
    register mutes the slow organ, an unengaged body leaves it on (d152). Scaling only the organ's drive is not the
    exact gradient of a gated energy (that adds a force on the register units); the gradient form is owed if this
    survives."""
    b, phys, C = org.body, org.phys, org.C
    mu, g, s = _ow.v05.mu_g_vectors(b)
    modidx = b.module_index()
    onehot = np.stack([(modidx == m).astype(float) for m in range(b.modules)], axis=1)
    w = np.array(w0, dtype=np.complex128, copy=True)
    B, N = w.shape
    scale = np.sqrt(2.0 * phys.T * phys.dt)
    drive = np.zeros((B, N), dtype=np.complex128)
    drive[:, _ow.P] = phys.clamp_strength * np.where(cue_mask, np.exp(1j * cue), 0.0)
    R = np.stack([np.isin(np.arange(N), u).astype(float) for u in regs], axis=1)          # (N, n_regs)
    for _ in range(steps):
        f = _ow.fast_drift(w, C, mu, g, s, b.lam, onehot) + drive
        if T_eff is not None:
            dL, dP = _ow.triad_drift(w, T_eff)
            amax = ((np.abs(w) ** 2) @ R).max(axis=1)
            gam = (1.0 / (1.0 + (amax / a0) ** 2))[:, None]
            f[:, _ow.L] += gam * dL
            f[:, _ow.P] += gam * dP
        w = w + phys.dt * f + scale * (rng.standard_normal((B, N)) + 1j * rng.standard_normal((B, N)))
        a = np.abs(w)
        over = a > phys.amp_max
        if over.any():
            w = np.where(over, w * (phys.amp_max / np.maximum(a, 1e-300)), w)
    return w


def _norm_cdf(z):
    import math
    return 0.5 * (1.0 + math.erf(float(z) / math.sqrt(2.0)))


class PhysAddrPhysReadU3(PhysReadTwinU3L2, PhysAddrU3):
    """Both moves: physical addressing in training (PhysAddrU3) and the free physical read (PhysReadTwinU3L2)."""


class OnlineSlowStoreU3(NurseryV015U3):
    """The slow store learns ONLINE from every rewarded presentation by the local delta rule (d138); sleep no longer
    writes it (no EP replay into T, no least-squares refit; T_rule, the rule organ, is unchanged).

    d137 probe (U3 end states): the slow store's gap to the controller's records is information, not capacity. Fitted on
    every labelled presentation the controller holds instead of its <= 8-exemplar items, the slow store alone reads
    0.912 vs 0.787 (capacity 101); one pass of the delta rule over the same presentations reads 0.839, and the full
    physical read with it 0.906 (with the current T 0.880). The delta rule is local: for the clamped cue's pair products
    x (unit phasors at observed sites) and the rewarded action's code y on L, T += eta (y - T x) conj(x) - output error
    at L times the input pair product, the clamped-limit form of an EP contrast on T. Each presentation is used once,
    as it happens; nothing is stored for it. T_lin is the learned map; org.T = T_lin projected (entry cap t_cap) and
    row-capped (T_ROW_CAP, the organ's saturation), as every T write in this learner."""
    OT_ETA = 0.01

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        a, r = NurseryV015U3.episode(self, org, cue_idx, cue, mask, world, reward_fn)
        if r and not self.frozen and org.T is not None:
            self._online_T(org, cue, mask, int(a), world.action_codes)
        return a, r

    def _online_T(self, org, cue, mask, a, codes):
        c, m = np.atleast_2d(cue)[0], np.atleast_2d(mask)[0]
        w = np.where(m, np.exp(1j * c), 0.0)
        x = w[_IU] * w[_JU]
        T = getattr(self, '_T_lin', None)
        if T is None:
            T = np.zeros((codes.shape[1], len(_IU)), complex)
        T = T + self.OT_ETA * np.outer(np.exp(1j * codes[a]) - T @ x, x.conj())
        self._T_lin = T
        org.T = self._cap_T_rows(_ow.project_T(T, org.t_cap, org.t_scope))
        self.ot_updates = getattr(self, 'ot_updates', 0) + 1

    def sleep(self, org, world):
        r = self.sleep__V014s(org, world)
        self._sleep_epoch = getattr(self, '_sleep_epoch', 0) + 1
        return r

    def _sleep_ep_replay(self, org, world):
        return


class OnlineSlowStore2TU3(OnlineSlowStoreU3):
    """The online slow store with TWO-TIMESCALE synapses (d149): a fast weight learns by the delta rule (OT_ETA) and the
    organ uses a slow weight that tracks the fast weight's running average, S += (T - S) / tau with tau = the update
    count (Polyak averaging) capped at OT_TAU_MAX (None: no cap). d145 (5 U3 states, one pass over every labelled
    presentation): slow store alone 0.923 vs plain one-pass delta rule 0.835 and least squares 0.924; free physical
    read 0.929 vs 0.880 and 0.941. The cap trades precision for adaptability when a rule changes."""
    OT_TAU_MAX = None

    def _online_T(self, org, cue, mask, a, codes):
        c, m = np.atleast_2d(cue)[0], np.atleast_2d(mask)[0]
        w = np.where(m, np.exp(1j * c), 0.0)
        x = w[_IU] * w[_JU]
        T = getattr(self, '_T_lin', None)
        if T is None:
            T = np.zeros((codes.shape[1], len(_IU)), complex)
        T = T + self.OT_ETA * np.outer(np.exp(1j * codes[a]) - T @ x, x.conj())
        self._T_lin = T
        self.ot_updates = getattr(self, 'ot_updates', 0) + 1
        tau = self.ot_updates if self.OT_TAU_MAX is None else min(self.ot_updates, self.OT_TAU_MAX)
        S = getattr(self, '_T_slow', None)
        S = T.copy() if S is None else S + (T - S) / tau
        self._T_slow = S
        org.T = self._cap_T_rows(_ow.project_T(S, org.t_cap, org.t_scope))


class OnlineSlowStore2TPhysReadU3(OnlineSlowStore2TU3):
    """OnlineSlowStore2TU3 with the hybrid physical read (lam 3, slow-store gain 0.5)."""
    PR_LAM, PR_CLAMP, PR_ORGAN, PR_QUIET, PR_GAIN = 3.0, 96.0, True, False, 0.5
    respond = None  # set below


class OnlineSlowStore2TReplayU3(OnlineSlowStore2TU3):
    """Complementary learning systems with a LOCAL write (d150): the slow store learns online from every rewarded
    presentation (two-timescale delta rule, slow weight a moving average with OT_TAU_MAX) AND, in each sleep, from an
    interleaved replay of the controller's exemplar items (the same set U3's least-squares refit used: the archive,
    committed registers' own examples, consolidated memories' examples), OT_REPLAY_PASSES shuffled passes through the
    same local rule. d140 showed an online-only store forgets under sequential learning (R3 stress A kept -0.06 vs U3
    0.694; bandit A after B 0.796/0.629 vs 0.989/0.976): catastrophic interference, which U3's refit avoided by
    re-fitting from stored exemplars every sleep. The WRITE is local; the replay SOURCE stays a named scaffold (a
    physical source - registers reactivating their memories - needs a phase reference, the canon's pacemaker problem)."""
    OT_TAU_MAX = 600
    OT_REPLAY_PASSES = 2

    def sleep(self, org, world):
        r = self.sleep__V014s(org, world)
        self._sleep_epoch = getattr(self, '_sleep_epoch', 0) + 1
        if self.frozen or org.T is None:
            return r
        items = self._ls_items()
        if not items:
            return r
        rng = np.random.default_rng([4244, self._sleep_epoch])
        codes = world.action_codes
        for _ in range(self.OT_REPLAY_PASSES):
            for i in rng.permutation(len(items)):
                c, m, a = items[i]
                self._online_T(org, np.atleast_2d(c), np.atleast_2d(m), int(a), codes)
        self.ot_replays = getattr(self, 'ot_replays', 0) + self.OT_REPLAY_PASSES * len(items)
        return r


class CLSStoreSlowOnlineU3(OnlineSlowStore2TReplayU3):
    """CLS store schedule (d154a): the slow store learns SLOWLY online (eta 0.003) and mostly from interleaved sleep
    replay (4 passes). d151 (CLS store + U3 routing) kept capacity 0.925 but lost near-copy retention (similar14 A kept
    0.641 vs 0.729): the tau-600 moving average leans to recent data (S learned after A) and 2 replay passes do not
    rebalance it; ridge least squares weights every exemplar equally."""
    OT_ETA = 0.003
    OT_REPLAY_PASSES = 4


class CLSStoreLongAvgU3(OnlineSlowStore2TReplayU3):
    """CLS store schedule (d154b): online eta 0.01, slow weight a longer moving average (tau 1500), 4 replay passes."""
    OT_TAU_MAX = 1500
    OT_REPLAY_PASSES = 4


class OnlineSlowStore2TReplayPhysReadU3(OnlineSlowStore2TReplayU3):
    """OnlineSlowStore2TReplayU3 with the hybrid physical read (lam 3, slow-store gain 0.5)."""
    PR_LAM, PR_CLAMP, PR_ORGAN, PR_QUIET, PR_GAIN = 3.0, 96.0, True, False, 0.5
    respond = None  # set below


class OnlineSlowStorePhysReadU3(OnlineSlowStoreU3):
    """OnlineSlowStoreU3 with the free physical read at the d137 balance (lam 3, slow-store gain 0.5)."""
    PR_LAM, PR_CLAMP, PR_ORGAN, PR_QUIET, PR_GAIN = 3.0, 96.0, True, False, 0.5
    respond = None  # set below


class PhysSelectU3(NurseryV015U3):
    """Training-time SELECTION by the body's own competition, with the familiar/novel decision kept digital (d143).

    d135: PhysAddrU3 (novelty by an absolute module-power threshold calibrated on END states) collapsed in learning:
    capacity 0.640 vs U3 0.874. Registers never committed on two seeds (3 and 6 committed; 1191 and 908 recycles) and
    duplicated on the others (16 and 14 committed for 7 and 6 distinct cues): young registers settle below the
    end-state threshold and are judged novel. Here U3 decides familiar vs novel exactly as before (max key match over
    carved registers >= theta_new: the registers' input drive), and for a familiar cue the address is the physical
    winner among the carved registers of one free settle (organ off, the body's lam), not the digital argmax."""
    PA_ORGAN = False
    _pa_power = PhysAddrU3._pa_power

    def fn__learners_2s__address(self, org, cue, mask, regs):
        carved = np.flatnonzero(self.carved)
        if carved.size:
            m = np.array([self.key_match(org, cue, mask, regs[w]) for w in carved])
            if m.max() >= self.theta_new:
                A = self._pa_power(org, cue, mask, regs)
                w = int(carved[int(np.argmax(A[carved]))])
                self.ps_select = getattr(self, 'ps_select', 0) + 1
                self.ps_agree = getattr(self, 'ps_agree', 0) + int(w == int(carved[int(m.argmax())]))
                return (w, True)
        return NurseryV015U3.fn__learners_2s__address(self, org, cue, mask, regs)


class MostPhysicalU3(PhysSelectU3, OnlineSlowStoreU3):
    """Every substrate move that survived dev so far: physical selection in training (PhysSelectU3; d135 showed
    physical NOVELTY fails in learning), the online slow store, and the free physical read for familiar cues."""
    PR_LAM, PR_CLAMP, PR_ORGAN, PR_QUIET, PR_GAIN = 3.0, 96.0, True, False, 0.5
    respond = None  # set below


def _phys_read(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
    """The free physical read with a slow-store gain (PR_GAIN), after the inherited read (kept for stream pairing)."""
    base = np.asarray(NurseryV015U3.respond(self, org, cue_idx, cue, mask, world, reps=reps, rng=rng))
    C, M = np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0)
    if C.shape[0] != base.shape[0]:
        return base
    self._pr_calls = getattr(self, '_pr_calls', 0) + 1
    r = np.random.default_rng([4242, self._pr_calls])
    gT = None if org.T is None else org.T * self.PR_GAIN
    o = replace(org, T=gT, body=replace(org.body, lam=self.PR_LAM), phys=replace(org.phys, clamp_strength=self.PR_CLAMP))
    B, N, n = self.reps, org.N, C.shape[0]
    w0 = LV.init_state(r, n * B, N)
    if self.PR_QUIET:
        w0[:, org.body.hidden] = 0.0
    ctx = contextlib.nullcontext() if self.PR_ORGAN else LV.organ_off(o)
    with ctx:
        fin, _ = LV.settle_raw(w0, o, r, org.phys.query_steps, np.repeat(C, B, 0), np.repeat(M, B, 0))
    out = LV.mouth_scores(fin, world.action_codes).reshape(n, B, -1).mean(1).argmax(1)
    self.pr_calls = getattr(self, 'pr_calls', 0) + int(n)
    self.pr_agree = getattr(self, 'pr_agree', 0) + int((out == base).sum())
    return out


def _phys_read2(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
    """The free physical read for FAMILIAR cues only; U3's own read for the rest (d139/d140).

    d139: a single free settle drives only the dense memory store, which memorises training pairs and anti-generalizes
    on held-out combinations (G2 0.00-0.03), and it skips the controller's hop (chaining). U3 reads unfamiliar cues
    through the rule organ T_rule and the hop. So: rows familiar by U3's prototype familiarity test (the same test as
    respond__V010's cue_fam: max |<P_unit, u>| >= theta_fam; a remaining digital scaffold, CLS arbitration) are answered
    by the free physical settle (registers compete, dense store at gain PR_GAIN, inhibition PR_LAM); the others keep
    U3's answer (rule organ, hop)."""
    base = np.asarray(NurseryV015U3.respond(self, org, cue_idx, cue, mask, world, reps=reps, rng=rng))
    C, M = np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0)
    if C.shape[0] != base.shape[0] or self.P_unit is None:
        return base
    U = np.stack([LV.unit_obs(C[i], M[i]) for i in range(C.shape[0])])
    fam = np.abs(U @ self.P_unit.conj().T).max(axis=1) >= self.theta_fam
    self.pr_fam = getattr(self, 'pr_fam', 0) + int(fam.sum())
    self.pr_calls = getattr(self, 'pr_calls', 0) + int(fam.size)
    if not fam.any():
        return base
    rows = np.flatnonzero(fam)
    self._pr_count = getattr(self, '_pr_count', 0) + 1
    r = np.random.default_rng([4243, self._pr_count])
    gT = None if org.T is None else org.T * self.PR_GAIN
    o = replace(org, T=gT, body=replace(org.body, lam=self.PR_LAM), phys=replace(org.phys, clamp_strength=self.PR_CLAMP))
    B, N, n = self.reps, org.N, rows.size
    w0 = LV.init_state(r, n * B, N)
    ctx = contextlib.nullcontext() if self.PR_ORGAN else LV.organ_off(o)
    with ctx:
        fin, _ = LV.settle_raw(w0, o, r, org.phys.query_steps, np.repeat(C[rows], B, 0), np.repeat(M[rows], B, 0))
    out = base.copy()
    out[rows] = LV.mouth_scores(fin, world.action_codes).reshape(n, B, -1).mean(1).argmax(1)
    self.pr_agree = getattr(self, 'pr_agree', 0) + int((out[rows] == base[rows]).sum())
    return out


def _phys_read_both(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
    """The FULLY physical read (d155/d156): one free settle of the whole body for every cue - registers compete through
    inhibition (PB_LAM), no register choice, no quench or disconnection, no digital familiarity (CLS) gate - with BOTH
    triad organs acting as the single tensor PB_G * T (dense memory store) + PB_R * T_rule (rule organ). d146 (8 U3
    states): g 0.25, r 2 matches or beats U3's routed and gated read on capacity, similar14, G1 and G2 (the rule organ
    is empty in lookup worlds). No hop: chaining still needs the controller's hop. U3's own read runs first only for
    the agreement counters (reads do not affect training)."""
    base = np.asarray(NurseryV015U3.respond(self, org, cue_idx, cue, mask, world, reps=reps, rng=rng))
    C, M = np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0)
    if C.shape[0] != base.shape[0] or org.T is None:
        return base
    self._pb_count = getattr(self, '_pb_count', 0) + 1
    r = np.random.default_rng([4245, self._pb_count])
    Tr = getattr(self, 'T_rule', None)
    Te = self.PB_G * org.T + (0.0 if Tr is None else self.PB_R * Tr)
    o = replace(org, T=Te, body=replace(org.body, lam=self.PB_LAM))
    B, N, n = self.reps, org.N, C.shape[0]
    fin, _ = LV.settle_raw(LV.init_state(r, n * B, N), o, r, org.phys.query_steps, np.repeat(C, B, 0), np.repeat(M, B, 0))
    out = LV.mouth_scores(fin, world.action_codes).reshape(n, B, -1).mean(1).argmax(1)
    self.pb_calls = getattr(self, 'pb_calls', 0) + int(n)
    self.pb_agree = getattr(self, 'pb_agree', 0) + int((out == base).sum())
    return out


class BothReadTwinU3(NurseryV015U3):
    """Read twin of U3 (d156): U3's training exactly, answers by the fully physical read (_phys_read_both)."""
    PB_G, PB_R, PB_LAM = 0.25, 2.0, 3.0
    respond = _phys_read_both


class CLSBothReadU3(OnlineSlowStore2TReplayU3):
    """Candidate design (d155): the CLS store (local two-timescale write + interleaved replay) and the fully physical
    read (_phys_read_both, g 0.25, r 2, lam 3)."""
    PB_G, PB_R, PB_LAM = 0.25, 2.0, 3.0
    respond = _phys_read_both


class MostPhysical2U3(PhysAddrU3b, CLSBothReadU3):
    """Every substrate move that survived dev (d157): addressing by the body's own competition with the like-for-like
    novelty threshold (PhysAddrU3b; d147 capacity 0.853 vs U3 0.874, recycles 112-185 vs 261-508), the CLS store (local
    two-timescale write + interleaved replay; d151 capacity 0.925) and the fully physical read (both organs, no register
    choice, no digital CLS gate; d146). Remaining named scaffolds: the replay source, the rule organ's write, the
    revision/identity bookkeeping, consolidation policy, the chaining hop."""


OnlineSlowStorePhysReadU3.respond = _phys_read2
MostPhysicalU3.respond = _phys_read2
OnlineSlowStore2TPhysReadU3.respond = _phys_read2
OnlineSlowStore2TReplayPhysReadU3.respond = _phys_read2
