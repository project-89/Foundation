"""Physical filing (d237, DESIGN 11.19): the minimal scaffold's supervised writes with its FILING handed to the physics.

Filing = ROUTING (which register a presentation belongs to) + ISOLATION (what keeps the other registers out of the read
and the write). The minimal scaffold does both in software: a prototype table routes; an excitability quench of every
other register (soft, living) and, in hard, a coupling gate with no physical analogue isolate. Here routing is the W1
learner's addressing, ported in its rules from w1/learners_w1.RewardSegEP (search, crm_key, key_match):

ROUTING   The cue is clamped with every register excitable; inhibition between modules (the body's lam) lets the most
          strongly driven register win (largest mean hidden amplitude over the recorded samples). A CARVED winner whose
          key does not match the cue (key_match < vigilance 0.5) is quenched (mu -4) and the competition runs again, up
          to 8 resets; an uncarved winner is accepted. On acceptance the winner's P -> H key rows take the CRM update
          (normalized running mean of the settled hidden-sensory correlation, row norm 4 init_ph). With no accepting
          register the trial is read and nothing is written (W1). Evaluation routes by the competition alone, as W1's
          respond (no search, no key change). There is no commitment (the minimal scaffold writes every trial), so keys
          keep their running mean.
ISOLATION 'quench': after routing, the scaffold quenches every other register (mu -10) for the read and the EP windows,
          as soft and living do. 'compete': nothing but the body's inhibition between modules and the search's own
          quench of rejected winners; the read is the competition's own end state, as in W1.
Variants (test_minimal_scaffold.VARIANTS): sr-resQ, sr-resC (settle and read: every settle from a fresh state, antithetic
EP, as minimal_scaffold.py) and lv-resQ, lv-resC (the living substrate: one trajectory, never reset, sequential EP, as
living_scaffold.py). Who decides what, in lv-resC: the physics picks the register and keeps the others out; the
controller still computes the vigilance match from the weights, keeps the carved flags and key counts, masks each write
to the routed register's bonds (as W1 and the scaffold do), and supplies the supervised target.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from living_scaffold import LivingScaffold
from living_substrate import LivingSubstrate
from minimal_scaffold import MinimalScaffold
from w1.organism_w1 import N_L, N_P, L, P, decode, init_state, langevin, pair_moments, project

VIS = N_P + N_L                   # the visible units (32 in the W1 body; DESIGN 11.51 stage 2 widens them)
PU, LU = np.arange(0, N_P), np.arange(N_P, VIS)
SQ_P, SQ_L = float(np.sqrt(N_P)), float(np.sqrt(N_L))      # norms of a full unit pattern on P and on L (4 at 16)


class _W1Address:
    """Mixin: the W1 learner's addressing on a MinimalScaffold. Fields live on the dataclasses below."""

    def _setup_address(self):
        n = self.n_registers
        self.carved = np.zeros(n, dtype=bool)
        self.n_acc = np.zeros(n, dtype=int)
        self._mu_search = np.zeros(self.organism.N)
        self._accepted = True
        self._search_out = None
        self.addr_stats = {"searches": 0, "resets": 0, "no_accept": 0, "carved_events": 0}

    # ---- W1 rules (learners_w1.RewardSegEP) -----------------------------------------------------------------------
    def key_match(self, cue, mask, units):
        u = np.where(mask, np.exp(1j * cue), 0.0)
        K = self.organism.C[np.ix_(units, PU)]
        return float(np.mean(np.abs(K @ u) / (np.linalg.norm(K, axis=1) * np.linalg.norm(u) + 1e-12)))

    def _crm(self, samples, units, m):
        org = self.organism
        target = SQ_P * org.body.init_ph
        free = samples.reshape(-1, org.N)
        wh, wp = free[:, units], free[:, P]
        sample = (wh.T @ np.conj(wp)) / free.shape[0]
        sample = sample * (target / np.maximum(np.linalg.norm(sample, axis=1, keepdims=True), 1e-12))
        n = self.n_acc[m]
        rows = org.C[np.ix_(units, PU)]
        new = sample if n == 0 else (n * rows + sample) / (n + 1)
        new = new * (target / np.maximum(np.linalg.norm(new, axis=1, keepdims=True), 1e-12))
        C = org.C.copy()
        C[np.ix_(units, PU)] = new
        C[np.ix_(PU, units)] = np.conj(new).T
        org.C = project(C, org.mask, org.body.hermitian, org.phys.entry_cap)
        self.n_acc[m] = n + 1

    def _winner(self, rec):
        amp = np.abs(rec[..., VIS:]).reshape(-1, self.n_registers, (self.organism.N - VIS) // self.n_registers)
        return int(np.argmax(amp.mean(axis=(0, 2))))

    # ---- routing --------------------------------------------------------------------------------------------------
    def find_or_assign_register(self, cue, mask, learn: bool = True, rng=None) -> int:
        cue, mask = np.asarray(cue).ravel(), np.asarray(mask, dtype=bool).ravel()
        cue2, mask2 = cue[None, :], mask[None, :]
        regs = self._registers()
        mu = np.zeros(self.organism.N)
        resets = 0
        w, rec = self._compete(cue2, mask2, mu, rng, first=True)
        while True:
            win = self._winner(rec)
            if not learn or not self.carved[win] or self.key_match(cue, mask, regs[win]) >= self.vigilance:
                ok = True
                break
            if resets >= self.max_resets:
                ok = False
                break
            mu = mu.copy()
            mu[regs[win]] -= self.search_quench
            resets += 1
            w, rec = self._compete(cue2, mask2, mu, rng, first=False)
        self._mu_search, self._accepted, self._search_out = mu, ok, (w, rec)
        if learn:
            st = self.addr_stats
            st["searches"] += 1
            st["resets"] += resets
            st["no_accept"] += int(not ok)
            if ok:
                st["carved_events"] += int(not self.carved[win])
                self._crm(rec, regs[win], win)
                self.carved[win] = True
                self.next_register = int(self.carved.sum())
        return win

    def engage(self, register: int) -> np.ndarray:
        if self.isolation == "quench":
            return MinimalScaffold.engage(self, register)
        return self._mu_search.copy()

    def present(self, cue, cue_mask, register: int | None = None, learn: bool = True, rng=None):
        cue, cue_mask = np.atleast_2d(cue), np.atleast_2d(cue_mask)
        self._evaluating = not learn
        if register is None:
            reg = self.find_or_assign_register(cue[0], cue_mask[0], learn, rng)
            self._current_register = reg
            if self.isolation == "compete":
                w_final, samples = self._search_out
            else:
                w_final, samples = self._settle(reg, cue, cue_mask, rng=rng)
        else:
            reg = register
            self._current_register = reg
            w_final, samples = self._settle(reg, cue, cue_mask, rng=rng)
        self._observe(w_final, samples)
        return w_final, int(decode(w_final[:, L], self.codes)[0]), reg

    # ---- writes: nothing is written when no register accepted (W1) ---------------------------------------------------
    def reward(self, cue, cue_mask, target, success: bool):
        if self._accepted:
            super().reward(cue, cue_mask, target, success)

    def depress(self):
        if self._accepted:
            super().depress()

    def extra_routing(self) -> dict:
        st = dict(self.addr_stats)
        st["carved"] = int(self.carved.sum())
        st["mean_resets"] = st["resets"] / max(st["searches"], 1)
        st["no_accept_rate"] = st["no_accept"] / max(st["searches"], 1)
        return st


@dataclass
class SRAddress(_W1Address, MinimalScaffold):
    """Settle and read: every competition and every read is a fresh settle (init_state), as minimal_scaffold.py."""
    vigilance: float = 0.5
    max_resets: int = 8
    search_quench: float = 4.0
    isolation: str = "quench"
    hard_gate: bool = False

    def __post_init__(self):
        MinimalScaffold.__post_init__(self)
        self._setup_address()

    def _compete(self, cue, mask, mu, rng, first):
        org, phys = self.organism, self.organism.phys
        rng = org.rng if rng is None else rng
        return langevin(init_state(rng, cue.shape[0], org.N), org, rng, phys.query_steps, cue, mask,
                        burn_in=phys.ep_burn_in, samples=phys.ep_samples, stride=phys.ep_stride, mu_extra=mu)


@dataclass
class SRAddressQ(SRAddress):
    isolation: str = "quench"


@dataclass
class SRAddressC(SRAddress):
    isolation: str = "compete"


@dataclass
class LVAddress(_W1Address, LivingScaffold):
    """The living substrate: the competition follows a free gap; resets, reads and EP windows continue the trajectory."""
    vigilance: float = 0.5
    max_resets: int = 8
    search_quench: float = 4.0
    isolation: str = "quench"

    def __post_init__(self):
        LivingScaffold.__post_init__(self)
        self._setup_address()

    def _compete(self, cue, mask, mu, rng, first):
        if first:
            self.sub.run(self.gap, mu_extra=self._gap_mu(), rng=rng)
        self.sub.run(self.window - self.record, cue, mask, mu_extra=mu, rng=rng)
        rec = self.sub.run(self.record, cue, mask, mu_extra=mu, rng=rng, record_every=4)
        return self.sub.w.copy(), rec

    def _gap_mu(self):
        """The excitability offset during the free gap before a presentation: none (d252 adds the between-item clear)."""
        return None

    def _settle(self, reg, cue, mask, target=None, nudge=0.0, rng=None):
        """As ResonanceScaffold: the competition already followed the gap, so a read continues the same trajectory."""
        self.engaged[reg] += 1
        return self._window(reg, cue, mask, target, nudge, rng)


@dataclass
class LVAddressQ(LVAddress):
    isolation: str = "quench"


@dataclass
class LVAddressC(LVAddress):
    isolation: str = "compete"


# the calibrated vigilance (calibrate_vigilance.py, held-out seeds 201-208; artifacts/v014_dev/d237_filing/
# calibrate_vigilance.json: 0.40105): the midpoint of own-cue p05 for 1-presentation keys and other-cue p99 for
# 16-presentation keys. W1's 0.5 rejects a young key's own cue 54% of the time (duplicates); 0.401 rejects it 21% of
# the time and lets a different cue into a mature register 6.9% of the time.
VIGILANCE_CAL = 0.401


@dataclass
class SRAddressQcal(SRAddressQ):
    vigilance: float = VIGILANCE_CAL


@dataclass
class SRAddressCcal(SRAddressC):
    vigilance: float = VIGILANCE_CAL


@dataclass
class LVAddressQcal(LVAddressQ):
    vigilance: float = VIGILANCE_CAL


@dataclass
class LVAddressCcal(LVAddressC):
    vigilance: float = VIGILANCE_CAL


# d238 (DESIGN 11.20): the switch for filing. derive_filing_switch.py --keys crm (held-out seeds 201-208; rule declared in
# its docstring): with CRM keys on W1 birth keys, the competition-only read reaches the coupling gate's leak (<= 0.15) at
# lam 4 (leak 0.142, routing 0.927 vs 0.888 at lam 1; dt * kappa_loser 0.42 <= 0.5); lam >= 6 breaks the Euler step.
LAM_STAR = 4.0


class _StrongInhibition:
    """The body's inhibition between modules set to LAM_STAR for everything this scaffold's organism does."""

    def _set_lam(self):
        from dataclasses import replace
        self.organism.body = replace(self.organism.body, lam=LAM_STAR)


@dataclass
class SRAddressCL4(_StrongInhibition, SRAddressC):
    def __post_init__(self):
        SRAddressC.__post_init__(self)
        self._set_lam()


@dataclass
class SRAddressCcalL4(_StrongInhibition, SRAddressCcal):
    def __post_init__(self):
        SRAddressCcal.__post_init__(self)
        self._set_lam()


@dataclass
class LVAddressCL4(_StrongInhibition, LVAddressC):
    def __post_init__(self):
        LVAddressC.__post_init__(self)
        self._set_lam()


@dataclass
class LVAddressCcalL4(_StrongInhibition, LVAddressCcal):
    def __post_init__(self):
        LVAddressCcal.__post_init__(self)
        self._set_lam()


class _LockInEP:
    """THETA-CYCLED (lock-in) EP on the living substrate (DESIGN 11.21; OSCILLATORY_BIOLOGY.md Lesson 4). living_scaffold's
    sequential EP runs one +nu window and then one -nu window (800 steps each), so any slow drift of the trajectory
    between them enters the contrast as bias. Here the L nudge alternates sign every half-cycle of a slow rhythm, and the
    pair moments recorded in each half are accumulated with that half's sign: a chopper / lock-in, in which drift that is
    slow against the cycle cancels to first order. Biology: plasticity whose sign is locked to theta phase (Huerta & Lisman
    1995; Hölscher et al. 1997). Theory: oscillating-nudge EP (Laborieux & Zenke 2022). Budget as sequential EP: 4 cycles
    x 2 halves x 200 steps = 1600 nudged steps. Each half follows for 150 steps (1.5 relaxation times of L, mu_L = 1)
    and records 50 (every 4 steps: 12 samples, 48 per sign against sequential EP's 50)."""
    li_cycles = 4
    li_follow = 150
    li_record = 50

    def _contrast(self, cue, mask, target, reg):
        mu = self.engage(reg)
        acc = {+1: 0.0, -1: 0.0}
        for _ in range(self.li_cycles):
            for sign in (+1, -1):
                self.sub.run(self.li_follow, cue, mask, target, sign * self.nu, mu_extra=mu)
                rec = self.sub.run(self.li_record, cue, mask, target, sign * self.nu, mu_extra=mu, record_every=4)
                acc[sign] = acc[sign] + pair_moments(rec)
        return (acc[+1] - acc[-1]) / (self.li_cycles * 2.0 * self.nu), None


@dataclass
class LivingLockIn(_LockInEP, LivingScaffold):
    """living (prototype table, quench isolation) with lock-in EP."""


@dataclass
class LivingLong(LivingScaffold):
    """living with the lv-res arms' read timing (DESIGN 11.21). A read follows an extra full clamp window with the routed
    register engaged before the usual window, so the cue has held ~1700 steps when the read is taken, as in lv-resQ
    (competition window, then engaged read). The EP windows are unchanged. This tests carry-over from the previous
    presentation, the alternative to 11.11's EP explanation of living's deficit."""

    def _settle(self, reg, cue, mask, target=None, nudge=0.0, rng=None):
        self.engaged[reg] += 1
        self.sub.run(self.gap, rng=rng)
        self.sub.run(self.window, cue, mask, target, nudge, mu_extra=self.engage(reg), rng=rng)
        return self._window(reg, cue, mask, target, nudge, rng)


@dataclass
class LVAddressQcalLI(_LockInEP, LVAddressQcal):
    """lv-resQ-cal with lock-in EP."""


@dataclass
class LVAddressCcalL4LI(_LockInEP, LVAddressCcalL4):
    """lv-resC-cal-L4 with lock-in EP."""


# d241 (DESIGN 11.23): the write threshold and maturity, from calibrate_vigilance.json by the rule declared in 11.23
# before any d241 run: V_WRITE = the midpoint of own-cue p05 and other-cue p99 for 16-presentation keys (0.5833, 0.4960);
# N_MATURE = the least calibrated n whose own-cue p05 reaches V_WRITE (n = 8: 0.5508; n = 4: 0.4999).
V_WRITE = 0.540
N_MATURE = 8


class _MatchTracking:
    """MATCH TRACKING (DESIGN 11.23; ARTMAP's match tracking; OSCILLATORY_BIOLOGY.md Lesson 9). A failed read is either a
    revision (the same cue, its outcome changed) or a collision (a different cue filed into a register that holds
    another memory). The key match tells them apart once a key is mature. A failed read on a register that was MATURE
    before the trial (n_acc >= N_MATURE) and whose key, as it was before the trial, matches the cue below V_WRITE is a
    collision. The trial's key update is undone, that register is quenched, and the search runs again with the
    vigilance raised above its match. The correction is written wherever the new search accepts (a fresh register, or
    one whose key matches better), and that register takes the key update. If none accepts, nothing is written (W1's
    rule). A failed read on a young register, or on a mature one matching at V_WRITE or above, is corrected in place as
    before. Everything up to the trial's outcome (search, key update, read) is the base arm's, step for step, and
    evaluation is unchanged."""
    v_write = V_WRITE
    n_mature = N_MATURE
    mt_eps = 1e-3

    def find_or_assign_register(self, cue, mask, learn: bool = True, rng=None) -> int:
        if learn:
            self._undo = (self.organism.C.copy(), self.n_acc.copy(), self.carved.copy(),
                          self.addr_stats["carved_events"], np.asarray(cue).ravel(), np.asarray(mask, dtype=bool).ravel())
        return _W1Address.find_or_assign_register(self, cue, mask, learn, rng)

    def after_trial(self, reg, cue, mask, success):
        undo, self._undo = getattr(self, "_undo", None), None
        if undo is None or success or not self._accepted:
            return reg
        C0, n0, carved0, ce0, c, m = undo
        if not carved0[reg] or n0[reg] < self.n_mature:
            return reg
        regs = self._registers()
        u = np.where(m, np.exp(1j * c), 0.0)
        K = C0[np.ix_(regs[reg], PU)]
        match = float(np.mean(np.abs(K @ u) / (np.linalg.norm(K, axis=1) * np.linalg.norm(u) + 1e-12)))
        if match >= self.v_write:
            return reg
        st = self.addr_stats
        st["mt_events"] = st.get("mt_events", 0) + 1
        self.organism.C, self.n_acc, self.carved = C0, n0, carved0          # undo the trial's key update
        st["carved_events"] = ce0
        self.next_register = int(carved0.sum())
        mu = self._mu_search.copy()
        mu[regs[reg]] -= self.search_quench
        vig = max(self.vigilance, match + self.mt_eps)
        cue2, mask2 = c[None, :], m[None, :]
        resets = 0
        w, rec = self._compete(cue2, mask2, mu, None, first=False)
        while True:
            win = self._winner(rec)
            if not self.carved[win] or self.key_match(c, m, regs[win]) >= vig:
                ok = True
                break
            if resets >= self.max_resets:
                ok = False
                break
            mu = mu.copy()
            mu[regs[win]] -= self.search_quench
            resets += 1
            w, rec = self._compete(cue2, mask2, mu, None, first=False)
        st["resets"] += resets
        self._mu_search, self._accepted, self._search_out = mu, ok, (w, rec)
        if not ok:
            st["mt_no_accept"] = st.get("mt_no_accept", 0) + 1
            return reg
        st["carved_events"] += int(not self.carved[win])
        self._crm(rec, regs[win], win)
        self.carved[win] = True
        self.next_register = int(self.carved.sum())
        return win


class _MaturityVigilance:
    """MATURITY VIGILANCE (DESIGN 11.24; OSCILLATORY_BIOLOGY.md Lesson 12). A carved winner is accepted at the
    calibrated vigilance (0.401) while its key is young, and at V_WRITE once it is mature (n_acc >= N_MATURE), whatever
    the trial's outcome. A consolidated register is joined, keyed and written only by cues that match it strongly;
    weaker matches search on, to a fresh register or a better-matching one. Biology: the modification threshold rises
    with a synapse's history (BCM; metaplasticity). Otherwise the base arm's search, step for step; evaluation is
    unchanged."""
    v_write = V_WRITE
    n_mature = N_MATURE

    def find_or_assign_register(self, cue, mask, learn: bool = True, rng=None) -> int:
        if not learn:
            return _W1Address.find_or_assign_register(self, cue, mask, learn, rng)
        cue, mask = np.asarray(cue).ravel(), np.asarray(mask, dtype=bool).ravel()
        cue2, mask2 = cue[None, :], mask[None, :]
        regs = self._registers()
        mu = np.zeros(self.organism.N)
        resets = 0
        w, rec = self._compete(cue2, mask2, mu, rng, first=True)
        while True:
            win = self._winner(rec)
            vig = self.v_write if self.n_acc[win] >= self.n_mature else self.vigilance
            if not self.carved[win] or self.key_match(cue, mask, regs[win]) >= vig:
                ok = True
                break
            if resets >= self.max_resets:
                ok = False
                break
            mu = mu.copy()
            mu[regs[win]] -= self.search_quench
            resets += 1
            w, rec = self._compete(cue2, mask2, mu, rng, first=False)
        self._mu_search, self._accepted, self._search_out = mu, ok, (w, rec)
        st = self.addr_stats
        st["searches"] += 1
        st["resets"] += resets
        st["no_accept"] += int(not ok)
        if ok:
            st["carved_events"] += int(not self.carved[win])
            self._crm(rec, regs[win], win)
            self.carved[win] = True
            self.next_register = int(self.carved.sum())
        return win


@dataclass
class LVAddressCcalL4MV(_MaturityVigilance, LVAddressCcalL4):
    """lv-resC-cal-L4 with maturity vigilance."""


@dataclass
class SRAddressCcalL4MV(_MaturityVigilance, SRAddressCcalL4):
    """sr-resC-cal-L4 with maturity vigilance."""


# d243's secondary threshold (rule declared in DESIGN 11.24 before any d243 run): a mature register accepts only
# matches typical of its own cue, the 5th percentile of own-cue matches for 16-presentation keys (0.5833).
V_OWN = 0.583


@dataclass
class LVAddressCcalL4MV583(_MaturityVigilance, LVAddressCcalL4):
    """lv-resC-cal-L4 with maturity vigilance at V_OWN."""
    v_write = V_OWN


# d246 (DESIGN 11.27): the acceptance bar follows the register's own consolidation along the calibrated own-cue p05 curve
# (calibrate_vigilance.json; rule declared in 11.27 before any d246 run): a carved register with n_acc presentations
# accepts a cue iff its match reaches the 5th percentile of own-cue matches for keys of the largest calibrated n <= n_acc.
OWN_P05 = ((1, 0.306), (2, 0.413), (4, 0.500), (8, 0.551), (16, 0.583))


class _GradedVigilance(_MaturityVigilance):
    """GRADED VIGILANCE (DESIGN 11.27): a register accepts its own cue ~95% of the time at every age, so young keys stop
    filing duplicates (W1's flat 0.401 rejects a 1-presentation key's own cue 21% of the time), and the bar rises to the
    mature 0.583 as the key consolidates."""

    def find_or_assign_register(self, cue, mask, learn: bool = True, rng=None) -> int:
        if not learn:
            return _W1Address.find_or_assign_register(self, cue, mask, learn, rng)
        cue, mask = np.asarray(cue).ravel(), np.asarray(mask, dtype=bool).ravel()
        cue2, mask2 = cue[None, :], mask[None, :]
        regs = self._registers()
        mu = np.zeros(self.organism.N)
        resets = 0
        w, rec = self._compete(cue2, mask2, mu, rng, first=True)
        while True:
            win = self._winner(rec)
            vig = max(v for n, v in OWN_P05 if n <= max(int(self.n_acc[win]), 1))
            if not self.carved[win] or self.key_match(cue, mask, regs[win]) >= vig:
                ok = True
                break
            if resets >= self.max_resets:
                ok = False
                break
            mu = mu.copy()
            mu[regs[win]] -= self.search_quench
            resets += 1
            w, rec = self._compete(cue2, mask2, mu, rng, first=False)
        self._mu_search, self._accepted, self._search_out = mu, ok, (w, rec)
        st = self.addr_stats
        st["searches"] += 1
        st["resets"] += resets
        st["no_accept"] += int(not ok)
        if ok:
            st["carved_events"] += int(not self.carved[win])
            self._crm(rec, regs[win], win)
            self.carved[win] = True
            self.next_register = int(self.carved.sum())
        return win


@dataclass
class LVAddressCcalL4GV(_GradedVigilance, LVAddressCcalL4):
    """d246: lv-resC-cal-L4 with graded vigilance."""


class _RecallWindow:
    """d247 (DESIGN 11.28): ROUTE, THEN RECALL. Every competition (the learning search and evaluation routing) runs with
    the L <-> H couplings scaled by enc_f; the read is then a further clamp window of the same trajectory with the full
    couplings and the search's quench (rejected winners stay quenched), recording its last `record` steps. EP windows
    and supersede reads are unchanged (full couplings). enc_f = 1 is the twin (the extra recall window only); enc_f = 0
    is ENCODING MODE (Hasselmo's acetylcholine: recall feedback suppressed while the input picks the register;
    OSCILLATORY_BIOLOGY.md Lesson 3; derive_encoding_feedback.py: own -> home 0.922 -> 0.995)."""
    enc_f = 1.0

    def _compete(self, cue, mask, mu, rng, first):
        if self.enc_f == 1.0:
            return super()._compete(cue, mask, mu, rng, first)
        C = self.organism.C
        Lu, H = LU, np.arange(VIS, self.organism.N)
        Ce = C.copy()
        Ce[np.ix_(Lu, H)] *= self.enc_f
        Ce[np.ix_(H, Lu)] *= self.enc_f
        self.organism.C = Ce
        try:
            return super()._compete(cue, mask, mu, rng, first)
        finally:
            self.organism.C = C

    def find_or_assign_register(self, cue, mask, learn: bool = True, rng=None) -> int:
        win = super().find_or_assign_register(cue, mask, learn, rng)
        c2, m2 = np.atleast_2d(cue), np.atleast_2d(mask)
        mu = self._mu_search
        self.sub.run(self.window - self.record, c2, m2, mu_extra=mu, rng=rng)
        rec = self.sub.run(self.record, c2, m2, mu_extra=mu, rng=rng, record_every=4)
        self._search_out = (self.sub.w.copy(), rec)
        return win


@dataclass
class LVAddressCcalL4MV583R(_RecallWindow, LVAddressCcalL4MV583):
    """d247 twin: MV583 with the recall window, recall feedback on while routing (enc_f = 1)."""


@dataclass
class LVAddressCcalL4MV583E(_RecallWindow, LVAddressCcalL4MV583):
    """d247: MV583 in encoding mode (enc_f = 0 while routing) with the recall window."""
    enc_f = 0.0


class _FamiliarityFiling:
    """TWO-LEVEL FILING (DESIGN 11.30): familiar or new first, then which register. Level 1: the cue is FAMILIAR iff some
    carved register would accept it, i.e. its key match (the current its units receive; FamiliarityGate.lean) reaches
    that register's maturity vigilance (0.401 young, v_write mature). Level 2: a familiar cue's competitions run with
    every spare register quenched by branch_quench, and only a carved register that passes vigilance is accepted, so a
    rejected first winner can no longer hand the cue to a spare (the duplicates of 11.27). A new cue's competitions run
    with every carved register quenched, and a spare winner is accepted at once. A search that finds nothing within
    max_resets writes nothing (W1's rule), and so does a new cue when no spare is left. The branch quench acts in the
    competitions only: the read is the last competition's end state, as in the base arm, and the EP windows carry only
    the search's rejections. Biology: novelty decides between encoding a new trace and reactivating an old one (ART
    searches committed categories before an uncommitted one; hippocampal novelty and familiarity: Lisman & Grace 2005,
    Hasselmo 2006). Evaluation is unchanged."""
    branch_quench = 10.0      # MinimalScaffold.quench: the scaffold's declared excitability removal

    def _make_room(self):
        """A new cue found no spare register: here nothing is freed (d248)."""

    def _refile_search(self, cue, mask) -> int:
        """The evidence gate's refiling search (d250): the two-level search alone (no recall window), from the gate."""
        return _FamiliarityFiling.find_or_assign_register(self, cue, mask, True, None)

    def _vig(self, m: int) -> float:
        return self.v_write if self.n_acc[m] >= self.n_mature else self.vigilance

    def find_or_assign_register(self, cue, mask, learn: bool = True, rng=None) -> int:
        if not learn:
            return _W1Address.find_or_assign_register(self, cue, mask, learn, rng)
        cue, mask = np.asarray(cue).ravel(), np.asarray(mask, dtype=bool).ravel()
        cue2, mask2 = cue[None, :], mask[None, :]
        regs = self._registers()
        excl = getattr(self, "_exclude", ())                  # registers a refiling search may not use (d250)
        familiar = any(self.carved[m] and m not in excl and self.key_match(cue, mask, regs[m]) >= self._vig(m)
                       for m in range(self.n_registers))
        if not familiar and self.carved.all():
            self._make_room()
        open_branch = familiar or not self.carved.all()
        branch = np.zeros(self.organism.N)
        if open_branch:
            for m, units in enumerate(regs):
                if bool(self.carved[m]) != familiar or m in excl:   # familiar: quench the spares; new: the carved
                    branch[units] -= self.branch_quench
        mu = np.zeros(self.organism.N)
        resets = 0
        ok = False
        w, rec = self._compete(cue2, mask2, mu + branch, rng, first=True)
        win = self._winner(rec)
        while open_branch:
            if win in excl:
                ok = False
            elif familiar:
                ok = bool(self.carved[win]) and self.key_match(cue, mask, regs[win]) >= self._vig(win)
            else:
                ok = not self.carved[win]
            if ok or resets >= self.max_resets:
                break
            mu = mu.copy()
            mu[regs[win]] -= self.search_quench
            resets += 1
            w, rec = self._compete(cue2, mask2, mu + branch, rng, first=False)
            win = self._winner(rec)
        self._mu_search, self._accepted, self._search_out = mu, ok, (w, rec)
        st = self.addr_stats
        st["searches"] += 1
        st["familiar"] = st.get("familiar", 0) + int(familiar)
        st["resets"] += resets
        st["no_accept"] += int(not ok)
        if ok:
            st["carved_events"] += int(not self.carved[win])
            self._crm(rec, regs[win], win)
            self.carved[win] = True
            self.next_register = int(self.carved.sum())
        return win


@dataclass
class LVAddressCcalL4MV583F(_FamiliarityFiling, LVAddressCcalL4MV583):
    """d248: lv-resC-cal-L4-MV583 with two-level filing."""


@dataclass
class LVAddressCcalL4MV583FE(_RecallWindow, _FamiliarityFiling, LVAddressCcalL4MV583):
    """d248: lv-resC-cal-L4-MV583-E (encoding mode, recall window) with two-level filing."""
    enc_f = 0.0


# d249 (DESIGN 11.31): derive_merge_census.py (held-out seeds 201-208; registers labelled by the cues they accepted):
# the largest key overlap of two registers holding DIFFERENT cues whose answers agree is 0.759; rounded up to the next
# 0.05. (derive_merge.py's declared rule gave 0.85 on carving labels, which collisions had mixed: DESIGN 11.31.)
THETA_MERGE = 0.80


def key_overlap(C, a, b) -> float:
    """Mean over the two registers' unit pairs of |<K_i, K_j>| / (|K_i| |K_j|), K a unit's P -> H coupling row."""
    Ka, Kb = C[np.ix_(a, PU)], C[np.ix_(b, PU)]
    G = np.abs(Ka @ np.conj(Kb).T) / (np.linalg.norm(Ka, axis=1)[:, None] * np.linalg.norm(Kb, axis=1)[None, :] + 1e-12)
    return float(G.mean())


def bond_answer(C, units, codes) -> int:
    """MOUTH's reading of a register's output bonds C[L, u] (the unit with the larger output row)."""
    rows = C[np.ix_(LU, units)].T
    return int(decode(rows[int(np.argmax(np.linalg.norm(rows, axis=1)))][None, :], codes)[0])


class _DuplicateMerge:
    """DUPLICATE MERGING (DESIGN 11.31). Before each learning search, in the free gap between presentations, every pair
    of carved registers whose keys overlap at THETA_MERGE or more and whose output bonds read the same answer holds one
    memory, and is merged. The register with fewer presentations is freed: its couplings return to their birth values,
    and it is uncarved, a spare again. The survivor absorbs its presentations (n_acc) and its key: each survivor row
    becomes the presentation-weighted mean of its own unit-norm row and the freed register's rows phase-aligned to it,
    at the CRM row norm. The survivor's output bonds are kept. Merging repeats until no pair qualifies. Biology:
    consolidation in rest merges redundant traces and returns their cells to the pool. Otherwise the base arm, step for
    step; evaluation is unchanged."""
    theta_merge = THETA_MERGE

    def _merge_pair(self, s: int, d: int):
        org, regs = self.organism, self._registers()
        target = SQ_P * org.body.init_ph
        us, ud, P = regs[s], regs[d], PU
        Ks, Kd = org.C[np.ix_(us, P)], org.C[np.ix_(ud, P)]
        ns, nd = int(self.n_acc[s]), int(self.n_acc[d])
        new = np.empty_like(Ks)
        for i, r in enumerate(Ks):
            al = [k * np.exp(1j * np.angle(np.vdot(k, r))) for k in Kd]      # each freed row, phase-aligned to r
            kd = np.mean(al, axis=0)
            m = (ns * r / max(np.linalg.norm(r), 1e-12) + nd * kd / max(np.linalg.norm(kd), 1e-12)) / max(ns + nd, 1)
            new[i] = m * (target / max(np.linalg.norm(m), 1e-12))
        C = org.C.copy()
        C[np.ix_(us, P)] = new
        C[np.ix_(P, us)] = np.conj(new).T
        C[ud, :] = self.C0[ud, :]
        C[:, ud] = self.C0[:, ud]
        org.C = project(C, org.mask, org.body.hermitian, org.phys.entry_cap)
        self.n_acc[s] = ns + nd
        self.n_acc[d] = 0
        self.carved[d] = False
        self.next_register = int(self.carved.sum())
        self.addr_stats["merges"] = self.addr_stats.get("merges", 0) + 1

    def _consolidate(self):
        regs = self._registers()
        while True:
            carved = [m for m in range(self.n_registers) if self.carved[m]]
            C = self.organism.C
            ans = {m: bond_answer(C, regs[m], self.codes) for m in carved}
            best = None
            for i, v in enumerate(carved):
                for w in carved[i + 1:]:
                    if ans[v] != ans[w]:
                        continue
                    ov = key_overlap(C, regs[v], regs[w])
                    if ov >= self.theta_merge and (best is None or ov > best[0]):
                        best = (ov, v, w)
            if best is None:
                return
            _, v, w = best
            s, d = (v, w) if self.n_acc[v] >= self.n_acc[w] else (w, v)
            self._merge_pair(s, d)

    def find_or_assign_register(self, cue, mask, learn: bool = True, rng=None) -> int:
        if learn:
            self._consolidate()
        return super().find_or_assign_register(cue, mask, learn, rng)


@dataclass
class LVAddressCcalL4MV583FM(_DuplicateMerge, LVAddressCcalL4MV583F):
    """d249: two-level filing (d248 F) with duplicate merging."""


@dataclass
class LVAddressCcalL4MV583FEM(_DuplicateMerge, LVAddressCcalL4MV583FE):
    """d249: two-level filing in encoding mode (d248 FE) with duplicate merging."""


# the calibrated own-cue median key match by presentations (calibrate_vigilance.json, summary own_p50)
OWN_P50 = ((1, 0.492), (2, 0.580), (4, 0.647), (8, 0.678), (16, 0.700))
CORECOG_K = 2


class _CoRecognitionMerge(_DuplicateMerge):
    """DUPLICATE MERGING BY CO-RECOGNITION (DESIGN 11.31). derive_key_drift.py: two keys of one cue overlap only ~0.8
    (each is built from its own noisy presentations; EP writes do not drift them, 0.998), and different cues reach 0.75,
    so key overlap alone merges only the clearest pairs. A learning presentation is also evidence. When it is accepted
    by a register w, every other carved register v whose answer is w's is checked: if the presentation, before the
    search, matched BOTH keys at or above the calibrated own-cue MEDIAN for each key's age (OWN_P50; registers with >= 2
    presentations, where the median 0.58 clears other cues' p99 0.49), the pair co-recognized it. A pair that
    co-recognizes CORECOG_K presentations holds one cue and merges at the next consolidation, as does a pair at
    THETA_MERGE. A merge clears the freed register's counts. Physically: two engrams that respond as their own to the
    same inputs link (a Hebbian bond between them would carry the count). Otherwise as _DuplicateMerge."""
    corecog_k = CORECOG_K

    def _merge_pair(self, s: int, d: int):
        super()._merge_pair(s, d)
        self._corecog = {k: n for k, n in self._corecog.items() if d not in k}

    def _consolidate(self):
        self._corecog = getattr(self, "_corecog", {})
        regs = self._registers()
        for (v, w), k in sorted(list(self._corecog.items()), key=lambda kv: -kv[1]):
            if (v, w) in self._corecog and k >= self.corecog_k and self.carved[v] and self.carved[w]:
                C = self.organism.C
                if bond_answer(C, regs[v], self.codes) == bond_answer(C, regs[w], self.codes):
                    s, d = (v, w) if self.n_acc[v] >= self.n_acc[w] else (w, v)
                    self.addr_stats["corecog_merges"] = self.addr_stats.get("corecog_merges", 0) + 1
                    self._merge_pair(s, d)
        super()._consolidate()
        self._pre_C, self._pre_n = self.organism.C.copy(), self.n_acc.copy()     # the state the search starts from

    def _pre_match(self, m: int, c, mk) -> float:
        u = np.where(mk, np.exp(1j * c), 0.0)
        K = self._pre_C[np.ix_(self._registers()[m], PU)]
        return float(np.mean(np.abs(K @ u) / (np.linalg.norm(K, axis=1) * np.linalg.norm(u) + 1e-12)))

    def _p50(self, m: int) -> float:
        return max(v for n, v in OWN_P50 if n <= max(int(self._pre_n[m]), 1))

    def find_or_assign_register(self, cue, mask, learn: bool = True, rng=None) -> int:
        win = super().find_or_assign_register(cue, mask, learn, rng)      # consolidates first, then searches
        if not (learn and self._accepted and self._pre_n[win] >= 2):
            return win
        c, mk = np.asarray(cue).ravel(), np.asarray(mask, dtype=bool).ravel()
        if self._pre_match(win, c, mk) < self._p50(win):
            return win
        regs, C = self._registers(), self.organism.C
        aw = bond_answer(C, regs[win], self.codes)
        for v in range(self.n_registers):
            if v == win or not self.carved[v] or self._pre_n[v] < 2 or bond_answer(C, regs[v], self.codes) != aw:
                continue
            if self._pre_match(v, c, mk) >= self._p50(v):
                key = (min(v, win), max(v, win))
                self._corecog[key] = self._corecog.get(key, 0) + 1
        return win


STALE_FLOOR = 8      # learners_v014_dev.V014s.STALE_FLOOR


class _StaleEviction:
    """STALE EVICTION ON DEMAND (DESIGN 11.31; the canon's V014s rule, v09/learners_v014_dev.py:245-270). Every learning
    search ticks a clock, and each acceptance into a register it already held logs a recurrence interval (the clock
    since that register's last use). When a NEW cue finds no spare register, the stalest YOUNG register (n_acc <
    N_MATURE) unused for at least max(STALE_FLOOR, 2 x the median logged interval) is freed (couplings to their birth
    values, uncarved) and the new cue is filed there. Mature registers are never evicted, and with fewer than 8 logged
    intervals nothing is. Biology: a trace that is neither consolidated nor reinforced fades, and its cells return to
    the pool. Otherwise the base arm, step for step."""
    stale_floor = STALE_FLOOR

    def _stale_init(self):
        if not hasattr(self, "_clock"):
            self._clock, self._last_use, self._rec = 0, np.zeros(self.n_registers, dtype=int), []

    def _free(self, v: int):
        u = self._registers()[v]
        C = self.organism.C.copy()
        C[u, :] = self.C0[u, :]
        C[:, u] = self.C0[:, u]
        self.organism.C = C
        self.carved[v] = False
        self.n_acc[v] = 0
        self._last_use[v] = 0
        self.next_register = int(self.carved.sum())

    def _make_room(self):
        self._stale_init()
        if len(self._rec) < 8:
            return
        k = max(self.stale_floor, int(2 * np.median(self._rec)))
        young = [m for m in range(self.n_registers)
                 if self.carved[m] and self.n_acc[m] < self.n_mature and self._clock - self._last_use[m] >= k]
        if young:
            v = max(young, key=lambda m: (self._clock - self._last_use[m], -int(self.n_acc[m])))
            self.addr_stats["evictions"] = self.addr_stats.get("evictions", 0) + 1
            self._free(v)

    def _merge_pair(self, s: int, d: int):
        self._stale_init()
        last = max(self._last_use[s], self._last_use[d])
        super()._merge_pair(s, d)
        self._last_use[s], self._last_use[d] = last, 0

    def find_or_assign_register(self, cue, mask, learn: bool = True, rng=None) -> int:
        if not learn:
            return super().find_or_assign_register(cue, mask, learn, rng)
        self._stale_init()
        win = super().find_or_assign_register(cue, mask, learn, rng)
        self._clock += 1
        if self._accepted:
            if self._last_use[win] > 0:
                self._rec = (self._rec + [int(self._clock - self._last_use[win])])[-256:]
            self._last_use[win] = self._clock
        return win


@dataclass
class LVAddressCcalL4MV583FMS(_StaleEviction, _DuplicateMerge, LVAddressCcalL4MV583F):
    """d249: two-level filing (d248 F) with duplicate merging (key overlap) and stale eviction on demand."""


@dataclass
class LVAddressCcalL4MV583FEMS(_StaleEviction, _DuplicateMerge, LVAddressCcalL4MV583FE):
    """d249: FE with duplicate merging (key overlap) and stale eviction on demand."""


@dataclass
class LVAddressCcalL4MV583FS(_StaleEviction, LVAddressCcalL4MV583F):
    """d249: two-level filing (d248 F) with stale eviction on demand only."""


ALPHA_REVISE = 0.01      # EvidenceGatedRevision / v10 D39: the false-reopen budget (the convention)


class _EvidenceGate:
    """EVIDENCE-GATED REVISION (DESIGN 11.32; EvidenceGatedRevision.lean; v10 D39 with the referee's fixes 1 and 3, v10
    DESIGN P2-2). A register that was MATURE before the trial and reads the wrong answer is not rewritten at once:
    - If the presentation matched its key (as it was before the trial) below the calibrated own-cue MEDIAN for its age
      (OWN_P50), the cue does not look like the memory's own: a COLLISION. The trial's key update is undone, and the
      presentation is filed elsewhere by a two-level search that may not use this register; the correction goes there.
    - At or above the median it is EVIDENCE that the rule changed. A reset-CUSUM S adds min(log(1/eps), log(1/alpha)/2)
      (eps the register's Laplace failure rate over its routed own-looking trials since maturity, alpha = 0.01; the cap
      makes at least 2 failures necessary, the referee's fix 1), and any success resets S. At S >= log(1/alpha) the
      register is revised in place, as before, and S restarts. Below it, the key update is undone and nothing is written.
    Young registers are corrected as before; evaluation is unchanged. Biology: a consolidated memory is reopened
    (reconsolidated) only by repeated prediction error about its own cue; a one-off conflict is encoded apart."""
    alpha_revise = ALPHA_REVISE

    def find_or_assign_register(self, cue, mask, learn: bool = True, rng=None) -> int:
        if learn:
            for m in [m for m in getattr(self, "_eg_state", {}) if not self.carved[m]]:
                del self._eg_state[m]                       # a freed register's evidence goes with its memory
            self._eg_snap = (self.organism.C.copy(), self.n_acc.copy(), self.carved.copy())
        return super().find_or_assign_register(cue, mask, learn, rng)

    def _eg(self, m: int) -> dict:
        if not hasattr(self, "_eg_state"):
            self._eg_state = {}
        return self._eg_state.setdefault(m, {"S": 0.0, "trials": 0, "fails": 0})

    def _eg_undo(self, C0, n0, carved0):
        self.organism.C, self.n_acc, self.carved = C0.copy(), n0.copy(), carved0.copy()
        self.next_register = int(self.carved.sum())

    def after_trial(self, reg, cue, mask, success):
        snap, self._eg_snap = getattr(self, "_eg_snap", None), None
        if snap is None or not self._accepted:
            return super().after_trial(reg, cue, mask, success)
        C0, n0, carved0 = snap
        if not carved0[reg] or n0[reg] < self.n_mature:
            return super().after_trial(reg, cue, mask, success)
        g, st = self._eg(reg), self.addr_stats
        if success:
            g["S"], g["trials"] = 0.0, g["trials"] + 1
            return super().after_trial(reg, cue, mask, success)
        c, mk = np.asarray(cue).ravel(), np.asarray(mask, dtype=bool).ravel()
        u = np.where(mk, np.exp(1j * c), 0.0)
        K = C0[np.ix_(self._registers()[reg], PU)]
        match = float(np.mean(np.abs(K @ u) / (np.linalg.norm(K, axis=1) * np.linalg.norm(u) + 1e-12)))
        p50 = max(v for n, v in OWN_P50 if n <= max(int(n0[reg]), 1))
        if match >= p50:
            eps = (g["fails"] + 1.0) / (g["trials"] + 2.0)
            g["S"] += min(np.log(1.0 / eps), 0.5 * np.log(1.0 / self.alpha_revise))
            g["trials"], g["fails"] = g["trials"] + 1, g["fails"] + 1
            if g["S"] >= np.log(1.0 / self.alpha_revise) - 1e-9:
                g["S"] = 0.0
                st["eg_opened"] = st.get("eg_opened", 0) + 1
                return super().after_trial(reg, cue, mask, success)
            self._eg_undo(C0, n0, carved0)
            self._accepted = False
            st["eg_held"] = st.get("eg_held", 0) + 1
            return reg
        self._eg_undo(C0, n0, carved0)
        st["eg_refiled"] = st.get("eg_refiled", 0) + 1
        self._exclude = {int(reg)}
        try:
            new = self._refile_search(cue, mask)
        finally:
            self._exclude = ()
        if not self._accepted:
            st["eg_refile_none"] = st.get("eg_refile_none", 0) + 1
            return reg
        if hasattr(self, "_last_use"):
            self._last_use[new] = self._clock
        return new


@dataclass
class LVAddressCcalL4MV583FEMSG(_StaleEviction, _DuplicateMerge, _EvidenceGate, LVAddressCcalL4MV583FE):
    """d250: FEMS (d249) with evidence-gated revision of mature registers."""


class _EvidenceGate2(_EvidenceGate):
    """d251 (DESIGN 11.33): _EvidenceGate with the canon's reset-CUSUM restored, and identity used for placement only.
    Every remembered-action failure of a register that was mature before the trial adds min(log(1/eps), log(1/alpha)/2)
    to its S (eps its Laplace failure rate over its routed trials since maturity); a success resets S. The gate is open
    while S >= log(1/alpha), so it stays open for the rest of a failure run (opens_iff_run) and a success closes it. The
    identity test decides only where a failed presentation is written:
    - matching the register's pre-trial key at or above OWN_P50, it rewrites the register in place while the gate is
      open, and is held (key update undone, nothing written) while it is closed;
    - below OWN_P50, it is always filed elsewhere (key update undone; two-level search without this register) and never
      rewrites the register."""

    def after_trial(self, reg, cue, mask, success):
        base = super(_EvidenceGate, self).after_trial
        snap, self._eg_snap = getattr(self, "_eg_snap", None), None
        if snap is None or not self._accepted:
            return base(reg, cue, mask, success)
        C0, n0, carved0 = snap
        if not carved0[reg] or n0[reg] < self.n_mature:
            return base(reg, cue, mask, success)
        g, st = self._eg(reg), self.addr_stats
        if success:
            g["S"], g["trials"] = 0.0, g["trials"] + 1
            return base(reg, cue, mask, success)
        eps = (g["fails"] + 1.0) / (g["trials"] + 2.0)
        g["S"] += min(np.log(1.0 / eps), 0.5 * np.log(1.0 / self.alpha_revise))
        g["trials"], g["fails"] = g["trials"] + 1, g["fails"] + 1
        is_open = g["S"] >= np.log(1.0 / self.alpha_revise) - 1e-9
        c, mk = np.asarray(cue).ravel(), np.asarray(mask, dtype=bool).ravel()
        u = np.where(mk, np.exp(1j * c), 0.0)
        K = C0[np.ix_(self._registers()[reg], PU)]
        match = float(np.mean(np.abs(K @ u) / (np.linalg.norm(K, axis=1) * np.linalg.norm(u) + 1e-12)))
        if match >= max(v for n, v in OWN_P50 if n <= max(int(n0[reg]), 1)):
            if is_open:
                st["eg_opened"] = st.get("eg_opened", 0) + 1
                return base(reg, cue, mask, success)
            self._eg_undo(C0, n0, carved0)
            self._accepted = False
            st["eg_held"] = st.get("eg_held", 0) + 1
            return reg
        self._eg_undo(C0, n0, carved0)
        st["eg_refiled"] = st.get("eg_refiled", 0) + 1
        self._exclude = {int(reg)}
        try:
            new = self._refile_search(cue, mask)
        finally:
            self._exclude = ()
        if not self._accepted:
            st["eg_refile_none"] = st.get("eg_refile_none", 0) + 1
            return reg
        if hasattr(self, "_last_use"):
            self._last_use[new] = self._clock
        return new


@dataclass
class LVAddressCcalL4MV583FEMSG2(_StaleEviction, _DuplicateMerge, _EvidenceGate2, LVAddressCcalL4MV583FE):
    """d251: FEMS (d249) with the corrected evidence gate (_EvidenceGate2)."""


class _EvidenceGate3(_EvidenceGate2):
    """d251 (DESIGN 11.33): _EvidenceGate2 plus CONTRADICTION evidence. When a trial's read succeeds in register w, every
    other register v that was mature before the trial, answers differently from w, and matched the presentation at or
    above its own-cue median (OWN_P50: the input looks like v's own cue) has been contradicted: an input it claims was
    rewarded with another answer. That is a failure of v's remembered action, so v's reset-CUSUM takes the same
    increment as a routed failure. A contradicted register whose gate opens is RETIRED (couplings to their birth values,
    uncarved): it is not being routed, the register that won holds the cue now, and its slot returns to the pool. This
    is the evidence-gated form of the canon's revision-time retirement (_retire_stale, v15 DESIGN 4: registers holding
    the old action for the revised stimulus are retired). Otherwise as _EvidenceGate2."""

    def after_trial(self, reg, cue, mask, success):
        snap = getattr(self, "_eg_snap", None)
        out = super().after_trial(reg, cue, mask, success)
        if snap is None or not success or not self._accepted:
            return out
        C0, n0, carved0 = snap
        regs, C = self._registers(), self.organism.C
        c, mk = np.asarray(cue).ravel(), np.asarray(mask, dtype=bool).ravel()
        u = np.where(mk, np.exp(1j * c), 0.0)
        aw = bond_answer(C, regs[out], self.codes)
        h, st = np.log(1.0 / self.alpha_revise), self.addr_stats
        for v in range(self.n_registers):
            if v == out or not (carved0[v] and self.carved[v]) or n0[v] < self.n_mature:
                continue
            if bond_answer(C, regs[v], self.codes) == aw:
                continue
            K = C0[np.ix_(regs[v], PU)]
            match = float(np.mean(np.abs(K @ u) / (np.linalg.norm(K, axis=1) * np.linalg.norm(u) + 1e-12)))
            if match < max(x for n, x in OWN_P50 if n <= max(int(n0[v]), 1)):
                continue
            g = self._eg(v)
            eps = (g["fails"] + 1.0) / (g["trials"] + 2.0)
            g["S"] += min(np.log(1.0 / eps), 0.5 * h)
            g["trials"], g["fails"] = g["trials"] + 1, g["fails"] + 1
            st["eg_contradicted"] = st.get("eg_contradicted", 0) + 1
            if g["S"] >= h - 1e-9:
                st["eg_retired"] = st.get("eg_retired", 0) + 1
                self._eg_state.pop(v, None)
                if hasattr(self, "_free"):
                    self._free(v)
                else:
                    u_ = regs[v]
                    Cn = self.organism.C.copy()
                    Cn[u_, :] = self.C0[u_, :]
                    Cn[:, u_] = self.C0[:, u_]
                    self.organism.C = Cn
                    self.carved[v], self.n_acc[v] = False, 0
                    self.next_register = int(self.carved.sum())
        return out


@dataclass
class LVAddressCcalL4MV583FEMSG3(_StaleEviction, _DuplicateMerge, _EvidenceGate3, LVAddressCcalL4MV583FE):
    """d251: FEMS (d249) with the corrected evidence gate and contradiction evidence (_EvidenceGate3)."""


class _EvidenceGate4(_EvidenceGate2):
    """d251 (DESIGN 11.33): _EvidenceGate2 counting only failures OF THE REMEMBERED ACTION, as the canon states. A failed
    trial on a register that was mature before it is a CONFLICT only if the register's stored answer (MOUTH's reading of
    its output bonds before the trial) differs from the rewarded action (episode stores the trial's target). If they
    agree, the read failed while the memory holds the right answer: a read error, which is corrected as before (the
    correction reinforces the stored answer), adds a trial without a failure, and resets S (the world still rewards
    the remembered action). Conflicts follow _EvidenceGate2: every conflict adds evidence, and the identity test decides
    where the presentation is written. Successes reset S, as before. So eps counts conflicts, not read errors, and a
    stable memory that still misreads now and then is neither frozen nor slow to revise (probe_d250_revise.py, seed
    201: a register failing half its mature trials by misreading never reached the threshold in 10 revision trials)."""

    def after_trial(self, reg, cue, mask, success):
        snap = getattr(self, "_eg_snap", None)
        target = getattr(self, "_trial_target", None)
        if success or snap is None or target is None or not self._accepted:
            return super().after_trial(reg, cue, mask, success)
        C0, n0, carved0 = snap
        if not carved0[reg] or n0[reg] < self.n_mature:
            return super().after_trial(reg, cue, mask, success)
        regs = self._registers()
        stored = bond_answer(C0, regs[reg], self.codes)
        wanted = int(decode(np.exp(1j * np.asarray(target))[None, :], self.codes)[0])     # target: the code's phases
        if stored != wanted:
            return super().after_trial(reg, cue, mask, success)
        self._eg_snap = None
        g = self._eg(reg)
        g["S"], g["trials"] = 0.0, g["trials"] + 1
        self.addr_stats["eg_read_errors"] = self.addr_stats.get("eg_read_errors", 0) + 1
        return super(_EvidenceGate, self).after_trial(reg, cue, mask, success)


@dataclass
class LVAddressCcalL4MV583FEMSG4(_StaleEviction, _DuplicateMerge, _EvidenceGate4, LVAddressCcalL4MV583FE):
    """d251: FEMS (d249) with the evidence gate counting only failures of the remembered action (_EvidenceGate4)."""


# d253 (DESIGN 11.36): the clear's depth, by the rule declared before derive_clear.py part 2.
CLEAR_Q = 4.0


class _BetweenItemClear:
    """BETWEEN-ITEM CLEAR (DESIGN 11.36). During the free gap before every presentation, in learning and evaluation
    alike, every sensory (P) and hidden (H) unit's excitability is lowered by clear_q: one broadcast signal for two
    whole layers, timed by the presentation clock and addressed to no register. L is untouched. It erases the two
    carriers of the previous winner's incumbency that 11.35 measured:
    - the engaged register (LatchWindow.erased_iff: any quench above disc/(4s) removes the engaged state; at depth 4
      it is gone within the gap);
    - the sensory phase memory (P units are supercritical, so their phases forget only by diffusion, MemoryKernel; at
      depth > mu_io they are subcritical and the imprint decays with their amplitude).
    Biology: a between-item inhibitory reset; a stale assembly is not read (11.21). Otherwise the base arm, step for
    step."""
    clear_q = CLEAR_Q

    def _gap_mu(self):
        mu = np.zeros(self.organism.N)
        mu[P] -= self.clear_q
        mu[VIS:] -= self.clear_q
        return mu


@dataclass
class LVAddressCcalL4MV583FEMSGW(_BetweenItemClear, LVAddressCcalL4MV583FEMSG):
    """d253: FEMSG (d250) with the between-item clear."""


@dataclass
class LVAddressCcalL4MV583FEMSW(_BetweenItemClear, LVAddressCcalL4MV583FEMS):
    """d253: FEMS (d249) with the between-item clear."""


class _OracleKeyHygiene:
    """ORACLE KEY HYGIENE (DESIGN 11.37; a diagnostic, NEVER claimable: it reads the suite's true cue label). The key
    writer (CRM) skips a presentation whose cue is not the one that carved the register: the presentation is still
    accepted, counted and written (answers, the gate, merges and evictions are untouched); only the KEY stays pure.
    It measures what clean keys alone would buy."""

    def _carvers(self) -> dict:
        if not hasattr(self, "_carver_of"):
            self._carver_of = {}
        return self._carver_of

    def _crm(self, samples, units, m):
        cue, car = getattr(self, "_true_cue", None), self._carvers()
        if cue is not None and self.carved[m] and car.get(int(m)) not in (None, cue):
            self.n_acc[m] += 1
            self.addr_stats["oracle_skips"] = self.addr_stats.get("oracle_skips", 0) + 1
            return
        if cue is not None and not self.carved[m]:
            car[int(m)] = cue
        return super()._crm(samples, units, m)

    def _eg_undo(self, C0, n0, carved0):
        out = super()._eg_undo(C0, n0, carved0)
        car = self._carvers()
        for m in [k for k in car if not self.carved[k]]:
            car.pop(m)
        return out

    def _free(self, v):
        self._carvers().pop(int(v), None)
        return super()._free(v)

    def _merge_pair(self, s, d):
        self._carvers().pop(int(d), None)
        return super()._merge_pair(s, d)


@dataclass
class LVAddressCcalL4MV583FEMSGO(_OracleKeyHygiene, LVAddressCcalL4MV583FEMSG):
    """11.37 diagnostic: FEMSG with oracle key hygiene (never claimable)."""


class _KeyGate:
    """KEY PLASTICITY GATED BY THE REGISTER'S OWN DRIVE (DESIGN 11.38). A carved register's CRM key update is applied
    only when the presentation's match to its pre-update key (the register's input current, FamiliarityGate.lean)
    reaches a bar for the key's own consolidation n_key, the number of updates the key has taken: kg_bar 'p50' is the
    calibrated own-cue median OWN_P50, 'mid' the midpoint of OWN_P05 and OWN_P50. Carving always writes the key (n_key
    1). A skipped presentation is still accepted, counted (n_acc) and written, as in the 11.37 oracle; acceptance stays
    at the young bar, so duplicates are not made. Biology: BCM-like plasticity, an activity threshold that rises as the
    trace consolidates. Placed after _DuplicateMerge in the MRO, so its snapshot is taken where the evidence gate takes
    its own (after consolidation, before the search). Otherwise the base arm, step for step."""
    kg_bar = "p50"

    def _nkey(self) -> np.ndarray:
        if not hasattr(self, "_n_key"):
            self._n_key = np.zeros(self.n_registers, dtype=int)
        return self._n_key

    def _kg_threshold(self, n: int) -> float:
        n = max(int(n), 1)
        p50 = max(v for k, v in OWN_P50 if k <= n)
        if self.kg_bar == "p50":
            return p50
        return 0.5 * (max(v for k, v in OWN_P05 if k <= n) + p50)

    def find_or_assign_register(self, cue, mask, learn: bool = True, rng=None) -> int:
        nk = self._nkey()
        nk[~self.carved] = 0                             # freed by a merge or an eviction since the last search
        self._kg_cue = (np.asarray(cue).ravel(), np.asarray(mask, dtype=bool).ravel())
        self._kg_snap = nk.copy()
        return super().find_or_assign_register(cue, mask, learn, rng)

    def _crm(self, samples, units, m):
        nk = self._nkey()
        if not self.carved[m]:
            nk[m] = 1
            return super()._crm(samples, units, m)
        cue, mask = self._kg_cue
        if self.key_match(cue, mask, units) < self._kg_threshold(nk[m]):
            self.n_acc[m] += 1
            self.addr_stats["kg_skips"] = self.addr_stats.get("kg_skips", 0) + 1
            return
        nk[m] += 1
        return super()._crm(samples, units, m)

    def _eg_undo(self, C0, n0, carved0):
        out = super()._eg_undo(C0, n0, carved0)
        self._n_key = self._kg_snap.copy()
        return out


@dataclass
class FatigueSubstrate(LivingSubstrate):
    """The living substrate with ADAPTATION on the hidden units (DESIGN 11.41). Each hidden unit carries a slow variable
    a_i, da_i/dt = (|w_i|^2 - a_i) / tau_a: an engaged register tires and lets go, a quiet one recovers. Two forms:
    - mode 'mu' (excitability adaptation): mu_i -> mu_i - kappa a_i;
    - mode 'input' (short-term synaptic depression of the register's input): the unit's sensory couplings C[i, P] and
      their Hermitian partners C[P, i] are scaled by (1 - kappa a_i / a_ref), clipped at 0, so kappa is the fraction of
      the input lost at the saturated engaged power a_ref. The stored couplings are never changed; the scaling exists
      only inside the dynamics.
    Integrated in chunks (the chunk is a multiple of every recording stride, so recordings land on the same steps).
    frozen = True holds a_i fixed, so the dynamics are a gradient flow with fixed couplings: the regime where EP is exact
    (11.15). The organism's writes run in it. kappa 0 is LivingSubstrate, bit for bit."""
    kappa: float = 0.0
    tau_a: float = 10.0
    mode: str = "input"
    a_ref: float = 2.3
    chunk: int = 20
    a: np.ndarray | None = None
    frozen: bool = False

    def run(self, steps, cue=None, cue_mask=None, target=None, nudge=0.0, mu_extra=None, rng=None, record_every=0):
        if self.kappa == 0.0 or steps <= 0:
            return super().run(steps, cue, cue_mask, target, nudge, mu_extra, rng, record_every)
        org = self.organism
        H, Pu = np.arange(VIS, org.N), PU
        if self.a is None:
            self.a = np.zeros(len(H))
        recs, done = [], 0
        while done < steps:
            n = min(self.chunk, steps - done)
            C0, mu = org.C, mu_extra
            if self.mode == "mu":
                off = np.zeros(org.N)
                off[H] = -self.kappa * self.a
                mu = off if mu_extra is None else mu_extra + off
            else:
                f = np.clip(1.0 - self.kappa * self.a / self.a_ref, 0.0, 1.0)
                C = C0.copy()
                C[np.ix_(H, Pu)] *= f[:, None]
                C[np.ix_(Pu, H)] *= f[None, :]
                org.C = C
            try:
                rec = super().run(n, cue, cue_mask, target, nudge, mu, rng, record_every)
            finally:
                org.C = C0
            if record_every:
                recs.append(rec)
            if not self.frozen:
                self.a = self.a + (n * org.phys.dt / self.tau_a) * (np.abs(self.w[0, H]) ** 2 - self.a)
            done += n
        if record_every and recs:
            return np.concatenate(recs)
        return np.empty((0,) + self.w.shape, dtype=np.complex128)


class _SelfMoving:
    """THE SELF-MOVING ORGANISM (DESIGN 11.41; the 11.40 panel's convergent pair, in the canon's legal form).
    - ADAPTATION (FatigueSubstrate): engaged registers tire (kappa, tau_a), so a settled state lets go by itself.
    - THE RE-ENTRANT BEAT: after every presentation's recall window, the cue clamp is released and the sensory layer is
      driven by the output layer's own phases (relay_gain, all 16 sites; a DRIVE, since the body masks every P <-> L
      coupling) for relay_steps more steps of the same trajectory. The organism's answer is its output AFTER the beat.
      This is the canon's re-entrant beat (8.6, d172; StoreIndexRead.lean) made a continuous physical event: no
      decision, no second presentation by the harness.
    Learning stays exact: the EP windows run with adaptation frozen and without the relay (11.15's learning windows).
    relay_clamp (11.42): the cue clamp stays ON during the beat and the relay is ADDED to it, so each sensory site is
    driven by the sum of the cue's drive and L's own phase drive; a rival then takes over only if the relayed pattern
    drives it harder than the cue drives the incumbent.
    relay_cancel (11.43, the reafference principle): the relay carries L's pattern MINUS its motor content, the
    orthogonal projection onto the span of the action codes' phasors (the body's fixed motor vocabulary, MOUTH's codes,
    every global rotation included). A committed answer then re-enters nothing; a predicted state re-enters almost
    whole. A fixed linear filter on the re-entrant path: no threshold, no decision.
    relay_gate (11.46, the canon's condition restored): the beat runs only when the output pattern is FAMILIAR
    (_output_familiar); otherwise there is no beat and the read is the recall window's.
    relay_own (11.47, the canon's whole condition): the output pattern must also be the presented cue's own memory
    speaking, and familiarity is judged on what would re-enter (_output_own_familiar).
    11.49 (from 11.48's diagnostic): gate_strict (_output_own_strict: a mature routed register at its own-cue median,
    and the hop must lead to ANOTHER register), cancel_one (the efference copy of the command issued: only the
    nearest action code's component is cancelled), relay_route (_routed_beat: the re-entered pattern is routed as every
    input is, a competition window in encoding mode, then a recall window).
    With relay_steps 0 and kappa 0 the arm is its base arm, bit for bit."""
    fatigue_kappa = 0.0
    fatigue_tau = 10.0
    fatigue_mode = "mu"
    relay_gain = 0.0
    relay_steps = 0
    relay_chunk = 20
    relay_clamp = False
    relay_cancel = False
    relay_gate = False
    relay_own = False
    gate_strict = False
    cancel_one = False
    relay_route = False
    route_enc = None                  # the routed beat's competition coupling scale; None = the arm's own enc_f

    def __post_init__(self):
        super().__post_init__()
        s = self.sub
        self.sub = FatigueSubstrate(organism=s.organism, w=s.w, omega=s.omega, kappa=self.fatigue_kappa,
                                    tau_a=self.fatigue_tau, mode=self.fatigue_mode)

    def find_or_assign_register(self, cue, mask, learn: bool = True, rng=None) -> int:
        win = super().find_or_assign_register(cue, mask, learn, rng)
        if self.relay_steps > 0 and self.relay_gain > 0.0:
            so = getattr(self, "_search_out", None)
            self._pre_beat = None if so is None else so[0].copy()      # instrumentation only (11.43 diagnostic)
            if self.gate_strict:
                go = self._output_own_strict(learn, win)
            else:
                go = not self.relay_gate or (self._output_own_familiar(learn, win) if self.relay_own
                                             else self._output_familiar(learn))
            if go:
                if self.relay_route:
                    self._routed_beat(rng)
                else:
                    self._relay_beat(rng, cue, mask)
        return win

    def _reentry_residual(self):
        """L's pattern (unit phasors at the end of the recall window) minus its motor content: with cancel_one only the
        component along the command MOUTH reads (the nearest action code, every global rotation of it; the efference copy
        of the command issued), otherwise the projection on the span of all the action codes (11.43)."""
        d = np.exp(1j * np.angle(self.sub.w[0, L]))
        c = np.exp(1j * np.asarray(self.codes))
        if self.cancel_one:
            ck = c[int(np.argmax(np.abs(np.conj(c) @ d)))]
            return d - (np.vdot(ck, d) / np.vdot(ck, ck)) * ck
        Q = np.linalg.qr(c.T)[0]
        return d - (d @ np.conj(Q)) @ Q.T

    def _output_own_strict(self, learn, win) -> bool:
        """THE CANON'S CONDITION, TIGHTENED (11.49, from 11.48's diagnostic: true chained beats match their own register at
        >= 0.95, the stray fires at 0.63-0.71, and one was an echo). The beat runs iff
        - OWN: the routed register is MATURE and L drives it back through its answer couplings at its own-cue MEDIAN for
          its age (OWN_P50: 0.678 at 8 presentations, 0.700 at 16; the evidence gate's 'own-looking' bar), and
        - A HOP: the re-entering residual drives a mature register OTHER than the routed one at its acceptance bar
          (v_write), at the scale of a full 16-site cue.
        No new number; no random numbers. Logged: (learning?, fired?, own match, best re-entry match elsewhere)."""
        org, regs = self.organism, self._registers()
        Lu, P = LU, PU
        d = np.exp(1j * np.angle(self.sub.w[0, L]))
        A = org.C[np.ix_(regs[win], Lu)]
        own = float(np.mean(np.abs(A @ d) / (np.linalg.norm(A, axis=1) * SQ_L + 1e-12)))
        r = self._reentry_residual()
        best = 0.0
        for m in range(self.n_registers):
            if m != win and self.carved[m] and self.n_acc[m] >= self.n_mature:
                K = org.C[np.ix_(regs[m], P)]
                best = max(best, float(np.mean(np.abs(K @ r) / (np.linalg.norm(K, axis=1) * SQ_P + 1e-12))))
        n = int(self.n_acc[win])
        bar = max(v for k, v in OWN_P50 if k <= max(n, 1))
        fired = bool(self.carved[win]) and n >= self.n_mature and own >= bar and best >= self.v_write
        self.__dict__.setdefault("_beat_log", []).append((bool(learn), bool(fired), round(own, 4), round(best, 4)))
        return fired

    def _routed_beat(self, rng):
        """THE ROUTED BEAT (11.49). The re-entered pattern is routed as every input is. It is fixed at the beat's start
        (the cancelled residual of L's pattern at relay gain, on all 16 sites, the cue clamp released) and drives P like a
        cue through a competition window with the L <-> H couplings scaled by route_enc (default: the arm's encoding
        mode enc_f, as _RecallWindow's competitions; the cue's register loses its loop with L while the new input picks
        its register), then a recall window with the full couplings. The window lengths are a presentation's. The read
        is L after the recall window."""
        from dataclasses import replace
        org = self.organism
        phys = org.phys
        d = self.relay_gain * self._reentry_residual()
        drive, full = np.angle(d)[None, :], np.ones((1, N_P), dtype=bool)
        enc = self.enc_f if self.route_enc is None else self.route_enc
        org.phys = replace(phys, clamp_strength=np.abs(d)[None, :])
        try:
            C = org.C
            if enc != 1.0:
                Lu, H = LU, np.arange(VIS, org.N)
                Ce = C.copy()
                Ce[np.ix_(Lu, H)] *= enc
                Ce[np.ix_(H, Lu)] *= enc
                org.C = Ce
            try:
                self.sub.run(self.window, drive, full, mu_extra=self._mu_search, rng=rng)
            finally:
                org.C = C
            self.sub.run(self.window - self.record, drive, full, mu_extra=self._mu_search, rng=rng)
            rec = self.sub.run(self.record, drive, full, mu_extra=self._mu_search, rng=rng, record_every=4)
        finally:
            org.phys = phys
        self._search_out = (self.sub.w.copy(), rec)

    def _output_own_familiar(self, learn, win) -> bool:
        """THE CANON'S WHOLE CONDITION (11.47, from 11.46's diagnostic). The beat runs iff both hold:
        - OWN: L's pattern is the presented cue's own memory speaking. The routed register `win` is carved, and L drives
          it back through its answer couplings at its acceptance bar: FamiliarityGate's form on the L side,
          mean over its units of |C[u, L] e^{i theta_L}| / (|C[u, L]| 4) >= v_write. The canon's first beat ran with only
          the cue's own registers attached (famC); in one living trajectory every register stays connected, and 11.46
          found other registers' outputs intruding on L. This excludes them.
        - WHAT RE-ENTERS IS RECOGNIZED: the cancelled residual r of L's pattern (11.43's filter, the part of L outside the
          motor vocabulary) drives some MATURE register at its acceptance bar, at the scale of a full 16-site cue:
          mean over its units of |C[u, P] r| / (|C[u, P]| 4) >= v_write. A committed answer leaves r ~ 0 and is never
          recognized (11.46's answer-key coincidences); a stored outcome keeps ~0.87 of its norm.
        No new number; no random numbers. Each check is logged: (learning?, fired?, own match, re-entry match)."""
        org, regs = self.organism, self._registers()
        Lu, P = LU, PU
        d = np.exp(1j * np.angle(self.sub.w[0, L]))
        A = org.C[np.ix_(regs[win], Lu)]
        own = float(np.mean(np.abs(A @ d) / (np.linalg.norm(A, axis=1) * SQ_L + 1e-12)))
        Q = np.linalg.qr(np.exp(1j * np.asarray(self.codes)).T)[0]
        r = d - (d @ np.conj(Q)) @ Q.T
        best = 0.0
        for m in range(self.n_registers):
            if self.carved[m] and self.n_acc[m] >= self.n_mature:
                K = org.C[np.ix_(regs[m], P)]
                best = max(best, float(np.mean(np.abs(K @ r) / (np.linalg.norm(K, axis=1) * SQ_P + 1e-12))))
        fired = bool(self.carved[win]) and own >= self.v_write and best >= self.v_write
        self.__dict__.setdefault("_beat_log", []).append((bool(learn), bool(fired), round(own, 4), round(best, 4)))
        return fired

    def _output_familiar(self, learn) -> bool:
        """THE CANON'S CONDITION ON THE BEAT (11.46; StoreIndexRead.reentrantRead's famP, d172: 'its output pattern is
        re-entered ... when it drives a committed register to theta'). The output pattern p, L's phases at the end of
        the recall window, is familiar iff it reaches a MATURE register's acceptance bar: FamiliarityGate's keyMatch of p
        (all 16 sites) >= v_write, over carved registers with n_acc >= n_mature (FEMSG's consolidated memories stand for
        the canon's committed ones). A test on the weights and the state computed by the controller, as FEMSG's own
        familiarity test is (HARNESS in 11.39's ledger). It draws no random numbers, so an organism whose gate never
        fires lives its base arm's life bit for bit. Each check is logged: (learning?, fired?, best match)."""
        p = np.angle(self.sub.w[0, L])
        full = np.ones(N_P, dtype=bool)
        regs = self._registers()
        best = max((self.key_match(p, full, regs[m]) for m in range(self.n_registers)
                    if self.carved[m] and self.n_acc[m] >= self.n_mature), default=0.0)
        fired = best >= self.v_write
        self.__dict__.setdefault("_beat_log", []).append((bool(learn), bool(fired), round(float(best), 4)))
        return fired

    def _relay_beat(self, rng, cue=None, mask=None):
        from dataclasses import replace
        org = self.organism
        phys = org.phys
        full = np.ones((1, N_P), dtype=bool)
        recs = []
        if self.relay_cancel:
            Q = np.linalg.qr(np.exp(1j * np.asarray(self.codes)).T)[0]      # (16, n_actions) orthonormal motor basis
        if not (self.relay_clamp or self.relay_cancel):
            org.phys = replace(phys, clamp_strength=self.relay_gain)
        try:
            for _ in range(self.relay_steps // self.relay_chunk):
                drive = np.angle(self.sub.w[:, L])
                if self.relay_clamp or self.relay_cancel:
                    d = self.relay_gain * np.exp(1j * drive)
                    if self.relay_cancel:
                        d = d - (d @ np.conj(Q)) @ Q.T
                    if self.relay_clamp:
                        d = d + phys.clamp_strength * np.where(mask, np.exp(1j * cue), 0.0)
                    org.phys, drive = replace(phys, clamp_strength=np.abs(d)), np.angle(d)
                recs.append(self.sub.run(self.relay_chunk, drive, full, mu_extra=self._mu_search, rng=rng,
                                         record_every=4))
        finally:
            org.phys = phys
        self._search_out = (self.sub.w.copy(), np.concatenate(recs))

    def _contrast(self, cue, mask, target, reg):
        frozen = self.sub.frozen
        self.sub.frozen = True
        try:
            return super()._contrast(cue, mask, target, reg)
        finally:
            self.sub.frozen = frozen


@dataclass
class LVAddressCcalL4MV583FEMSGH(_SelfMoving, LVAddressCcalL4MV583FEMSG):
    """11.41 derivation arm: FEMSG with the self-moving hooks, both mechanisms off (relay_steps 0, kappa 0), so it is
    FEMSG bit for bit; derive_selfmoving.py switches them on in copies."""


@dataclass
class LVAddressCcalL4MV583FEMSGR(_SelfMoving, LVAddressCcalL4MV583FEMSG):
    """11.46: FEMSG with THE RECOGNIZED BEAT on from birth: 11.43's cancelled beat at its nearest-miss setting (cue clamp
    released, relay gain 8, 800 steps, no adaptation), run only when the output pattern is familiar (_output_familiar)."""
    relay_gain = 8.0
    relay_steps = 800
    relay_cancel = True
    relay_gate = True


@dataclass
class LVAddressCcalL4MV583FEMSGR2(_SelfMoving, LVAddressCcalL4MV583FEMSG):
    """11.47: FEMSGR with the canon's whole condition: the beat runs only when L's pattern is the routed register's own
    output AND its cancelled residual is recognized by a mature register (_output_own_familiar)."""
    relay_gain = 8.0
    relay_steps = 800
    relay_cancel = True
    relay_gate = True
    relay_own = True


@dataclass
class LVAddressCcalL4MV583FEMSGR3(_SelfMoving, LVAddressCcalL4MV583FEMSG):
    """11.49: the beat with 11.48's three fixes, on from birth: the tightened gate (_output_own_strict), the efference
    copy of the issued command only (cancel_one), and the re-entered pattern routed as an input (_routed_beat: encoding
    mode, then recall). Relay gain 8, no adaptation."""
    relay_gain = 8.0
    relay_steps = 800                 # only switches the beat on; the routed beat uses a presentation's windows
    relay_cancel = True
    relay_gate = True
    gate_strict = True
    cancel_one = True
    relay_route = True


@dataclass
class LVAddressCcalL4MV583FEMSGR3F(LVAddressCcalL4MV583FEMSGR3):
    """11.49 ablation: FEMSGR3 with the routed beat's competition at FULL couplings (no encoding mode), so the cue's
    register keeps its loop with L while the re-entered pattern competes."""
    route_enc = 1.0


class _RectInhibition:
    """The scaling study's inhibition (DESIGN 11.51): between registers, only LIT registers inhibit
    (living_substrate.RectInhSubstrate, at the derived strength LAM_STAR), and the field is held fixed during the EP
    windows. 11.51's mean field: the body's own inhibition (every register's power, however faint) keeps any register
    from lighting at 64 registers and more; this one lights the right register at 64-256."""

    def __post_init__(self):
        super().__post_init__()
        from dataclasses import replace
        from living_substrate import FastSubstrate
        self.organism.body = replace(self.organism.body, lam=0.0)
        s = self.sub
        self.sub = FastSubstrate(organism=s.organism, w=s.w, omega=s.omega, inh="rect", lam_rect=LAM_STAR, exp_inh=True)

    def _contrast(self, cue, mask, target, reg):
        sub = self.sub
        sub.field = sub.inh_field(sub.w)
        try:
            return super()._contrast(cue, mask, target, reg)
        finally:
            sub.field = None


@dataclass
class LVAddressCcalL4MV583FEMSGI(_RectInhibition, LVAddressCcalL4MV583FEMSG):
    """11.51: FEMSG with threshold-linear inhibition (only lit registers inhibit), for the scaling study (fast blocks)."""


class _FastBody:
    """The scaling study's twin of the standing organism (DESIGN 11.51): FEMSG's own dynamics (the body's inhibition)
    computed by blocks (living_substrate.FastSubstrate), equal to them up to floating-point summation order."""

    def __post_init__(self):
        super().__post_init__()
        from living_substrate import FastSubstrate
        s = self.sub
        self.sub = FastSubstrate(organism=s.organism, w=s.w, omega=s.omega, inh="body", exp_inh=True)


@dataclass
class LVAddressCcalL4MV583FEMSGF(_FastBody, LVAddressCcalL4MV583FEMSG):
    """11.51: FEMSG computed by blocks (the scaling study's as-built arm)."""


@dataclass
class LVAddressCcalL4MV583FEMSGIW(_RectInhibition, _BetweenItemClear, LVAddressCcalL4MV583FEMSG):
    """11.51 diagnostic: lit-only inhibition plus the between-item clear (11.36). Stage 1 found lit-only inhibition
    lets the previous item's register stay lit through the next presentation (nothing faint inhibits it, and the new
    cue's register cannot light against it); the clear erases it in the gap."""


# DESIGN 11.52, the fast large organism. The race-capacity diagnostic (IW, 64 registers, 24 cues, seed 101): with the
# race restricted to the k registers the cue drives hardest, recall is 0.94 / 0.95 / 0.85 / 0.65 / 0.54 at k = 1 / 2 /
# 4 / 8 / 16 and 0.28 with all 57 carved; the cue's own register wins 0.96 / 0.91 / 0.81 / 0.54 / 0.37 / 0.04.
SCREEN_K = 2        # contestants per race (11.53's setting; dev exploration varies it: ARM_EXTRA screen_k)
TIP_K = 4           # awake spare slots: the slack of the one working organism (16 registers, 12 cues)


class _ScreenFiling(_FamiliarityFiling):
    """SCREEN, THEN RACE (DESIGN 11.52). Every competition (the learning search, the evidence gate's refiling search,
    evaluation) is run by the screen_k eligible registers the cue drives hardest, ranked by the familiarity read (the
    current a register's units receive: key_match, FamiliarityGate.lean). Every other register is silent for the
    presentation: not simulated, held at zero (fast_kernel active sets), and so is every register the search rejects.
    Eligible: a familiar cue's carved registers, a new cue's spares, every register in evaluation. A rejected winner
    leaves the race and the next-ranked eligible register joins it, so a search walks down the ranked list (ART's
    order of search). The race set stays the active set for the recall window and the EP windows. Familiarity,
    vigilance, maturity, the write, merging, eviction and the evidence gate are FEMSG's. Biology: fast feedforward
    inhibition lets only the most strongly driven cells reach threshold (sparse activity), and the recurrent race runs
    among those few. Its physical form would be one broadcast threshold on input current; here the scaffold computes
    the ranking."""
    screen_k = SCREEN_K

    def _matches(self, cue, mask) -> np.ndarray:
        """key_match for every register at once."""
        u = np.where(mask, np.exp(1j * cue), 0.0)
        K = self.organism.C[VIS:, :N_P]
        r = np.abs(K @ u) / (np.linalg.norm(K, axis=1) * np.linalg.norm(u) + 1e-12)
        return r.reshape(self.n_registers, -1).mean(axis=1)

    def _awake(self) -> np.ndarray:
        return np.ones(self.n_registers, dtype=bool)

    def _spares(self, excl) -> list:
        return [m for m in np.flatnonzero(~self.carved & self._awake()) if m not in excl]

    def _rank(self, pool, M) -> list:
        return sorted(pool, key=lambda m: (-M[m], m))

    def _compete(self, cue, mask, mu, rng, first):
        race = getattr(self, "_race_set", None)
        self.sub.active = None if race is None else np.asarray(race, dtype=np.int64)
        return super()._compete(cue, mask, mu, rng, first)

    def _refile_search(self, cue, mask) -> int:
        return _ScreenFiling.find_or_assign_register(self, cue, mask, True, None)

    def find_or_assign_register(self, cue, mask, learn: bool = True, rng=None) -> int:
        cue, mask = np.asarray(cue).ravel(), np.asarray(mask, dtype=bool).ravel()
        cue2, mask2 = cue[None, :], mask[None, :]
        mu = np.zeros(self.organism.N)
        M = self._matches(cue, mask)
        if not learn:
            self._race_set = self._rank(np.flatnonzero(self._awake()), M)[:self.screen_k]
            w, rec = self._compete(cue2, mask2, mu, rng, first=True)
            self._mu_search, self._accepted, self._search_out = mu, True, (w, rec)
            return self._winner(rec)
        regs = self._registers()
        excl = set(int(m) for m in getattr(self, "_exclude", ()))
        carved = [m for m in np.flatnonzero(self.carved) if m not in excl]
        familiar = any(M[m] >= self._vig(m) for m in carved)
        if not familiar and not self._spares(excl):
            self._make_room()
            M = self._matches(cue, mask)                    # a freed register's key is back at its birth value
        spares = self._spares(excl)
        open_branch = familiar or bool(spares)
        if open_branch:
            pool = carved if familiar else spares
        else:                                               # nowhere to file it: the best-driven registers race, unfiled
            pool = [m for m in np.flatnonzero(self._awake()) if m not in excl]
        ranked = self._rank(pool, M)
        rejected, resets, ok = set(), 0, False
        self._race_set = ranked[:self.screen_k]
        w, rec = self._compete(cue2, mask2, mu, rng, first=True)
        win = self._winner(rec)
        while open_branch:
            if win in excl:
                ok = False
            elif familiar:
                ok = bool(self.carved[win]) and M[win] >= self._vig(win)
            else:
                ok = not self.carved[win]
            if ok or resets >= self.max_resets:
                break
            rejected.add(win)
            resets += 1
            self._race_set = [m for m in ranked if m not in rejected][:self.screen_k]
            if not self._race_set:
                break
            w, rec = self._compete(cue2, mask2, mu, rng, first=False)
            win = self._winner(rec)
        self._mu_search, self._accepted, self._search_out = mu, ok, (w, rec)
        st = self.addr_stats
        st["searches"] += 1
        st["familiar"] = st.get("familiar", 0) + int(familiar)
        st["resets"] += resets
        st["no_accept"] += int(not ok)
        if ok:
            st["carved_events"] += int(not self.carved[win])
            self._crm(rec, regs[win], win)
            self.carved[win] = True
            self.next_register = int(self.carved.sum())
        return win


class _GrowthTip(_ScreenFiling):
    """GROWTH BY CONSOLIDATION (DESIGN 11.52). Registers are DORMANT until grown: not simulated, never in a race, never
    carved. A TIP of tip_k awake registers that have not graduated is where new memories form: a new cue's search
    races the tip's spares, and when it has none, the stalest tip memory (carved, not graduated, unused for the V014s
    window max(8, 2 x the median recurrence)) is freed for it (11.31's eviction, extended to mature tip memories: a
    mature tip memory is one that has not graduated, i.e. not distinct). A tip memory GRADUATES when it is mature
    (N_MATURE accepted presentations) and its key overlaps every graduated memory's below THETA_MERGE (the merge rule's
    bar: no two registers holding different cues reached it in the census); graduated memories are never evicted. Each
    graduation wakes one dormant register into the tip: that is growth. A graduated memory freed by a merge returns
    to the reserve. v0.9's condition (v09 DESIGN: growth must be gated by a far stronger signal than one novel
    presentation): growth here follows a memory's consolidation, not a novel presentation, and a false-novel
    presentation can only churn the tip. TransactionalGrowthSemantics: a tip memory is an open transaction;
    graduation commits it, eviction aborts it with an exact restore (the birth couplings). Biology: adult-born
    neurons, a small pool of excitable young cells that take new memories and survive only if the memory is used."""
    tip_k = TIP_K

    def _tip_init(self):
        if getattr(self, "dormant", None) is None:
            self.dormant = np.ones(self.n_registers, dtype=bool)
            self.dormant[:self.tip_k] = False
            self.graduated = np.zeros(self.n_registers, dtype=bool)
            self.addr_stats.setdefault("graduations", 0)
            self.addr_stats.setdefault("grown", 0)

    def _awake(self) -> np.ndarray:
        self._tip_init()
        return ~self.dormant

    def _tend(self):
        """Before a learning search: freed graduates go back to the reserve, mature distinct tip memories graduate, and
        the tip is refilled from the reserve."""
        self._tip_init()
        freed = self.graduated & ~self.carved
        self.graduated[freed] = False
        self.dormant[freed] = True
        regs, C = self._registers(), self.organism.C
        grads = list(np.flatnonzero(self.graduated))
        for m in np.flatnonzero(self.carved & ~self.graduated):
            if self.n_acc[m] >= self.n_mature and all(key_overlap(C, regs[m], regs[g]) < THETA_MERGE for g in grads):
                self.graduated[m] = True
                grads.append(m)
                self.addr_stats["graduations"] += 1
        while int((~self.dormant & ~self.graduated).sum()) < self.tip_k and self.dormant.any():
            self.dormant[int(np.flatnonzero(self.dormant)[0])] = False
            self.addr_stats["grown"] += 1

    def _make_room(self):
        self._stale_init()
        if len(self._rec) < 8:
            return
        k = max(self.stale_floor, int(2 * np.median(self._rec)))
        tip = [m for m in range(self.n_registers)
               if self.carved[m] and not self.graduated[m] and self._clock - self._last_use[m] >= k]
        if tip:
            v = max(tip, key=lambda m: (self._clock - self._last_use[m], -int(self.n_acc[m])))
            self.addr_stats["evictions"] = self.addr_stats.get("evictions", 0) + 1
            self._free(v)

    def find_or_assign_register(self, cue, mask, learn: bool = True, rng=None) -> int:
        if learn:
            self._tend()
        return _ScreenFiling.find_or_assign_register(self, cue, mask, learn, rng)

    def extra_routing(self) -> dict:
        st = super().extra_routing()
        self._tip_init()
        st.update(awake=int((~self.dormant).sum()), graduated=int(self.graduated.sum()))
        return st


def project_rows(C, idx, mask, hermitian, cap):
    """project() on the rows and columns idx of C, in place. When only those entries changed since C was last
    projected, this equals project() on the whole matrix (the other entries are already masked, Hermitian and capped;
    a previously capped entry is not re-capped, a last-bit difference)."""
    idx = np.asarray(idx)
    row = np.where(mask[idx, :], C[idx, :], 0.0)
    col = np.where(mask[:, idx], C[:, idx], 0.0)
    if not hermitian:
        row, col = np.real(row).astype(np.complex128), np.real(col).astype(np.complex128)
    new = 0.5 * (row + np.conj(col.T))
    mag = np.abs(new)
    over = mag > cap
    if np.any(over):
        new = np.where(over, new * (cap / np.maximum(mag, 1e-300)), new)
    C[idx, :] = new
    C[:, idx] = np.conj(new.T)
    C[idx, idx] = 0.0


class LocalMoments:
    """An EP contrast on the units one register's write can touch (the visible layers, then the register's units)."""

    def __init__(self, sel, M):
        self.sel, self.M = sel, M

    def __mul__(self, a):
        return LocalMoments(self.sel, self.M * a)

    __rmul__ = __mul__


class _LocalBook:
    """LOCAL BOOKKEEPING (DESIGN 11.52, the fast large organism): the same computations on the rows and columns they
    touch, instead of the whole N x N coupling matrix per presentation:
    - the EP contrast's pair moments over the visible units and the routed register only (the write mask is that
      register's rows and columns against the visible layers and itself), the write and its projection on those rows
      and columns (project_rows);
    - the key update (_crm), the failure rule (depress) and the projection in place, on the register's rows and columns;
    - encoding mode (_RecallWindow, enc_f) as a scale on the substrate's L <-> H blocks instead of a copy of C;
    - the merge scan's key overlaps in one product (the same pair is chosen: the largest overlap, the first in order);
    - the observations (coherence, response, bonds) by reshaping instead of a loop over registers.
    Equal up to floating-point summation order; checked at the organism level (DESIGN 11.52)."""

    def _contrast(self, cue, mask, target, reg):
        _, s_to = self._window(reg, cue, mask, target, +self.nu)
        _, s_aw = self._window(reg, cue, mask, target, -self.nu)
        sel = np.concatenate([np.arange(VIS), self._registers()[reg]])

        def moments(s):
            w = s.reshape(-1, s.shape[-1])[:, sel]
            M = (w.T @ np.conj(w)) / w.shape[0]
            np.fill_diagonal(M, 0.0)
            return M

        return LocalMoments(sel, (moments(s_to) - moments(s_aw)) / (2.0 * self.nu)), None

    def _write(self, reg, dC, dT=None):
        if not isinstance(dC, LocalMoments):
            return super()._write(reg, dC, dT)
        assert dT is None
        org = self.organism
        u = self._registers()[reg]
        v, pu = np.arange(VIS), np.arange(VIS, VIS + len(u))
        C = org.C
        C[np.ix_(u, v)] += dC.M[np.ix_(pu, v)]
        C[np.ix_(v, u)] += dC.M[np.ix_(v, pu)]
        C[np.ix_(u, u)] += dC.M[np.ix_(pu, pu)]
        project_rows(C, u, org.mask, org.body.hermitian, org.phys.entry_cap)

    def depress(self):
        if not self._accepted:
            return
        org, u = self.organism, self._registers()[self._current_register]
        org.C[np.ix_(u, LU)] *= (1.0 - self.rho)
        org.C[np.ix_(LU, u)] *= (1.0 - self.rho)

    def _crm(self, samples, units, m):
        org = self.organism
        target = SQ_P * org.body.init_ph
        free = samples.reshape(-1, org.N)
        wh, wp = free[:, units], free[:, P]
        sample = (wh.T @ np.conj(wp)) / free.shape[0]
        sample = sample * (target / np.maximum(np.linalg.norm(sample, axis=1, keepdims=True), 1e-12))
        n = self.n_acc[m]
        rows = org.C[np.ix_(units, PU)]
        new = sample if n == 0 else (n * rows + sample) / (n + 1)
        new = new * (target / np.maximum(np.linalg.norm(new, axis=1, keepdims=True), 1e-12))
        C = org.C
        C[np.ix_(units, PU)] = new
        C[np.ix_(PU, units)] = np.conj(new).T
        project_rows(C, units, org.mask, org.body.hermitian, org.phys.entry_cap)
        self.n_acc[m] = n + 1

    def _compete(self, cue, mask, mu, rng, first):
        if getattr(self, "enc_f", 1.0) == 1.0 or not self.sub.kernel:
            return super()._compete(cue, mask, mu, rng, first)
        self.sub.lh_scale = self.enc_f
        try:
            return super(_RecallWindow, self)._compete(cue, mask, mu, rng, first)
        finally:
            self.sub.lh_scale = 1.0

    def _consolidate(self):
        regs = self._registers()
        while True:
            carved = np.flatnonzero(self.carved)
            if len(carved) < 2:
                return
            C = self.organism.C
            ans = np.array([bond_answer(C, regs[m], self.codes) for m in carved])
            size = len(regs[0])
            K = C[VIS:, :N_P].reshape(self.n_registers, size, -1)[carved].reshape(len(carved) * size, -1)
            nrm = np.linalg.norm(K, axis=1)
            G = np.abs(K @ np.conj(K).T) / (nrm[:, None] * nrm[None, :] + 1e-12)
            ov = G.reshape(len(carved), size, len(carved), size).mean(axis=(1, 3))
            ok = np.triu((ans[:, None] == ans[None, :]) & (ov >= self.theta_merge), k=1)
            if not ok.any():
                return
            i, j = np.unravel_index(int(np.argmax(np.where(ok, ov, -np.inf))), ov.shape)
            v, w = int(carved[i]), int(carved[j])
            s, d = (v, w) if self.n_acc[v] >= self.n_acc[w] else (w, v)
            self._merge_pair(s, d)

    def _observe(self, w_final, samples):
        N, R = self.organism.N, self.n_registers
        size = (N - VIS) // R
        z = np.exp(1j * np.angle(samples.reshape(-1, N)[:, VIS:]))
        self.last_coherence = np.abs(z.reshape(-1, R, size).mean(axis=2)).mean(axis=0)
        self.last_response = np.abs(np.atleast_2d(w_final)[:, VIS:]).reshape(-1, R, size).mean(axis=(0, 2))
        idx = VIS + np.arange(R)[:, None] * size + np.arange(size)[None, :]
        self.last_bonds = np.abs(self.organism.C[idx[:, :, None], idx[:, None, :]]).sum(axis=(1, 2))
        self._measure_leak(samples)


class _KernelSub:
    """First in an arm's bases: once every mixin has built the substrate (_RectInhibition replaces it), switch it to
    the compiled loop, which active sets need."""

    def __post_init__(self):
        super().__post_init__()
        self.sub.kernel = True


@dataclass
class LVAddressCcalL4MV583FEMSGIWS(_KernelSub, _RectInhibition, _LocalBook, _BetweenItemClear, _StaleEviction, _DuplicateMerge,
                                   _EvidenceGate, _RecallWindow, _ScreenFiling, LVAddressCcalL4MV583):
    """11.52: IW (FEMSG, lit-only inhibition, the between-item clear) with every race screened to screen_k. The bases
    are FEMSGIW's, in FEMSGIW's order, with _ScreenFiling where _FamiliarityFiling acts."""
    enc_f = 0.0


@dataclass
class LVAddressCcalL4MV583FEMSGIWSG(_KernelSub, _RectInhibition, _LocalBook, _BetweenItemClear, _StaleEviction, _DuplicateMerge,
                                    _EvidenceGate, _RecallWindow, _GrowthTip, LVAddressCcalL4MV583):
    """11.52: IWS with growth by consolidation (dormant reserve, a tip of tip_k, graduation wakes a register)."""
    enc_f = 0.0
    _make_room = _GrowthTip._make_room          # the tip's eviction, not _StaleEviction's (earlier in the bases)


class _ScreenedBeat(_SelfMoving):
    """THE UNIFIED ORGANISM (DESIGN 11.54 step 0): 11.49's routed beat on the screened organism (IWS).
    - The re-entered pattern is routed as every input is, so it is SCREENED too: the screen_k registers the relayed
      residual drives hardest (the familiarity read of what re-enters, _beat_matches) race in the beat's windows, as
      a cue's would. Without this the register the hop leads to would be silent (outside the cue's race set).
    - The presentation's race set is restored after the beat, so the EP windows run with the routed register active,
      as in IWS.
    - The substrate stays IWS's (compiled loop, lit-only inhibition). FEMSGR3 runs without adaptation (kappa 0), so
      _SelfMoving's FatigueSubstrate wrapper is not needed; the beat's encoding mode is the kernel's L <-> H scale.
    The gate (_output_own_strict), the efference-copy cancel (cancel_one) and the relay gain are FEMSGR3's. With the
    beat never firing, the arm is IWS bit for bit."""

    def __post_init__(self):
        assert self.fatigue_kappa == 0.0, "the screened beat runs without adaptation, as FEMSGR3"
        super(_SelfMoving, self).__post_init__()

    def _contrast(self, cue, mask, target, reg):
        return super(_SelfMoving, self)._contrast(cue, mask, target, reg)

    def _beat_matches(self, r) -> np.ndarray:
        """key_match of the relayed residual r (a complex drive on every sensory site) for every register."""
        K = self.organism.C[VIS:, :N_P]
        m = np.abs(K @ r) / (np.linalg.norm(K, axis=1) * np.linalg.norm(r) + 1e-12)
        return m.reshape(self.n_registers, -1).mean(axis=1)

    def _routed_beat(self, rng):
        from dataclasses import replace
        org, phys = self.organism, self.organism.phys
        d = self.relay_gain * self._reentry_residual()
        drive, full = np.angle(d)[None, :], np.ones((1, N_P), dtype=bool)
        enc = self.enc_f if self.route_enc is None else self.route_enc
        race0 = getattr(self, "_race_set", None)
        self._race_set = self._rank(np.flatnonzero(self._awake()), self._beat_matches(d))[:self.screen_k]
        self.sub.active = np.asarray(self._race_set, dtype=np.int64)
        org.phys = replace(phys, clamp_strength=np.abs(d)[None, :])
        try:
            self.sub.lh_scale = enc
            try:
                self.sub.run(self.window, drive, full, mu_extra=self._mu_search, rng=rng)
            finally:
                self.sub.lh_scale = 1.0
            self.sub.run(self.window - self.record, drive, full, mu_extra=self._mu_search, rng=rng)
            rec = self.sub.run(self.record, drive, full, mu_extra=self._mu_search, rng=rng, record_every=4)
        finally:
            org.phys = phys
            self._race_set = race0
            self.sub.active = None if race0 is None else np.asarray(race0, dtype=np.int64)
        self._search_out = (self.sub.w.copy(), rec)


@dataclass
class LVAddressCcalL4MV583FEMSGIWSR3(_ScreenedBeat, _KernelSub, _RectInhibition, _LocalBook, _BetweenItemClear,
                                     _StaleEviction, _DuplicateMerge, _EvidenceGate, _RecallWindow, _ScreenFiling,
                                     LVAddressCcalL4MV583):
    """11.54 step 0, the unified organism: IWS (screen then race, lit-only inhibition, the between-item clear) with
    FEMSGR3's routed beat (the tightened gate, the efference copy of the issued command, the re-entered pattern
    routed and screened as an input). Relay gain 8, no adaptation."""
    enc_f = 0.0
    relay_gain = 8.0
    relay_steps = 800                 # only switches the beat on; the routed beat uses a presentation's windows
    relay_cancel = True
    relay_gate = True
    gate_strict = True
    cancel_one = True
    relay_route = True


class _FFInhibition:
    """PHYSICAL SELECTION, first form (DESIGN 11.58; FeedforwardScreen.lean): feedforward inhibition in the substrate,
    every hidden unit decaying at ffi_gain x the summed register drive above ffi_floor (fast_kernel), with the clear
    at depth 8 (11.52 section 2). One global signal, addressed to no register: the race itself does the screening.
    In the EP windows the feedforward field is held fixed at its value when they start, added to the lit-only field
    (_RectInhibition), so EP stays exact (11.15)."""
    ffi_gain = 0.6                  # d277b (11.58): the best of the 4-seed grid, recall 0.918 [0.887-0.946]
    ffi_floor = 0.2
    clear_q = 8.0

    def __post_init__(self):
        super().__post_init__()
        self.sub.ffi_gain, self.sub.ffi_floor = self.ffi_gain, self.ffi_floor

    def _contrast(self, cue, mask, target, reg):
        sub = self.sub
        extra = sub.ffi_field(sub.w)
        g, base = sub.ffi_gain, sub.inh_field
        sub.ffi_gain = 0.0
        sub.inh_field = lambda w: base(w) + extra
        try:
            return super()._contrast(cue, mask, target, reg)
        finally:
            sub.ffi_gain = g
            del sub.inh_field


@dataclass
class LVAddressCcalL4MV583FEMSGIWF(_FFInhibition, _KernelSub, _RectInhibition, _LocalBook, _BetweenItemClear,
                                   _StaleEviction, _DuplicateMerge, _EvidenceGate, _RecallWindow, _FamiliarityFiling,
                                   LVAddressCcalL4MV583):
    """11.58: IW with physical selection: feedforward inhibition and the clear at depth 8, no screen (every race is the
    physics', over every register). IWS's bases with _FamiliarityFiling in _ScreenFiling's place."""
    enc_f = 0.0


@dataclass
class LVAddressCcalL4MV583FEMSGIWSR3off(LVAddressCcalL4MV583FEMSGIWSR3):
    """Step 0's equivalence check: the unified arm with the beat switched off must be IWS bit for bit."""
    relay_steps = 0


@dataclass
class LVAddressCcalL4MV583FEMSGK50(_StaleEviction, _DuplicateMerge, _KeyGate, _EvidenceGate, LVAddressCcalL4MV583FE):
    """11.38 candidate KG50: FEMSG with key plasticity gated at the own-cue median for the key's consolidation."""
    kg_bar = "p50"


@dataclass
class LVAddressCcalL4MV583FEMSGKGM(_StaleEviction, _DuplicateMerge, _KeyGate, _EvidenceGate, LVAddressCcalL4MV583FE):
    """11.38 candidate KGM: FEMSG with key plasticity gated at the midpoint of the own-cue p05 and median."""
    kg_bar = "mid"


@dataclass
class LVAddressCcalL4MV583FC(_CoRecognitionMerge, LVAddressCcalL4MV583F):
    """d249: two-level filing (d248 F) with duplicate merging by key overlap or co-recognition."""


@dataclass
class LVAddressCcalL4MV583FEC(_CoRecognitionMerge, LVAddressCcalL4MV583FE):
    """d249: two-level filing in encoding mode (d248 FE) with duplicate merging by key overlap or co-recognition."""


@dataclass
class LVAddressCcalL4MV583X(LVAddressCcalL4MV583):
    """d245 (DESIGN 11.26): lv-resC-cal-L4-MV583 with an EXHAUSTIVE search, as ART's: every register may be tried once
    (max_resets = n_registers - 1 = 15, against W1's 8), so a novel cue refused by every mature register still reaches a
    spare one."""
    max_resets: int = 15


class _ExcitableSpares:
    """EAGER SPARE REGISTERS (DESIGN 11.25; OSCILLATORY_BIOLOGY.md Lesson 1). Every uncarved register's hidden units carry
    an excitability offset +dmu_spare in all the dynamics the scaffold drives: competitions (search and evaluation),
    reads and EP windows. A register loses it when carved. A novel cue's competition then tends to be won by a spare
    register, which is accepted at once (no collision, no reset), while a mature register still wins its own cue.
    Biology: memories are allocated to the most excitable neurons (CREB; young granule cells). dmu_spare comes from
    derive_allocation_bias.py (held-out seeds, rule declared in its docstring)."""
    dmu_spare = 0.0

    def _spare_bias(self):
        mu = np.zeros(self.organism.N)
        for m, units in enumerate(self._registers()):
            if not self.carved[m]:
                mu[units] += self.dmu_spare
        return mu

    def _compete(self, cue, mask, mu, rng, first):
        return super()._compete(cue, mask, mu + self._spare_bias(), rng, first)

    def engage(self, register: int) -> np.ndarray:
        return super().engage(register) + self._spare_bias()


@dataclass
class LVAddressCcalL4MT(_MatchTracking, LVAddressCcalL4):
    """lv-resC-cal-L4 with match tracking."""


@dataclass
class SRAddressCcalL4MT(_MatchTracking, SRAddressCcalL4):
    """sr-resC-cal-L4 with match tracking."""


@dataclass
class LVAddressQcalMT(_MatchTracking, LVAddressQcal):
    """lv-resQ-cal with match tracking."""
