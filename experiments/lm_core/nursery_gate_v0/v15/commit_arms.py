"""d175: the read's commit bit replaced by a physical commit state.

The physical read (DI_KW_V4, gated_arms.DriveIndexHopTwinU3) lets only committed registers answer in its first read, and
the commit bit is controller state. Here the read sees, instead of the bit, a register's PHYSICAL commit state
(probe_d175_commit_phys, DESIGN.md 8.7): a carved register qualifies when its output current along its best action code
reaches COMMIT_ACT, with at least half its output power along that code.
  - The learning rule writes a register's output bonds only on rewarded successes, toward the taken action's code, and
    halves them on a failure. Its output current along the best code grows 0.11 / 0.20 / 0.29 / 0.35 / 0.39 after 1-5
    rewarded writes and saturates at the commit point (committed registers: median 0.380, 98% of the current along one
    code).
  - COMMIT_ACT = 0.380 / sqrt 2: half the saturated output power. One failure (amplitude x 0.5, a quarter of the power)
    takes a saturated register below it.
  - The alignment condition excludes the registers written by observation (chain phase A'): their output lies along the
    revealed consequence patterns (at most 0.47 of the current along an action code).
Learning is unchanged (the learner still keeps and uses its bit), so the twin trains exactly as U3 and the scores are a
paired comparison of the read's qualification rule."""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from learner_v015 import NurseryV015U3, L, STEPS, decode, init_state, mouth_scores, organ_off, settle_gated  # noqa: E402
from learner_v015 import pair_moments, project  # noqa: E402
import gated_read as GR2  # noqa: E402
from gated_arms import IndexKeysMixin, DI_KW_V4  # noqa: E402

LIDX = np.arange(16, 32)
ACT_SAT = 0.380
COMMIT_ACT = ACT_SAT * 2 ** -0.5
ALIGN_MIN = 2 ** -0.5


def phys_committed(org, lr, codes, act_min=COMMIT_ACT, align_min=ALIGN_MIN):
    """A carved register whose output current along its best action code (|c_a^H v| / 4, v = C[L, units],
    c_a = exp(i code_a)) reaches act_min, with at least align_min of its largest output current (sigma_max v) along that
    code. Same rule as probe_d175_commit_phys.phys_committed."""
    regs = lr._regs(org)
    carved = np.asarray(lr.carved, bool)
    c = np.exp(1j * np.asarray(codes))
    out = np.zeros(carved.size, bool)
    for w in np.flatnonzero(carved):
        v = org.C[np.ix_(LIDX, np.atleast_1d(regs[w]))]
        sig = np.linalg.svd(v, compute_uv=False)[0]
        act = (np.linalg.norm(np.conj(c) @ v, axis=1) / 4.0).max()
        out[w] = act >= act_min and act >= align_min * sig
    return out


def _drive_index_phys(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
    """gated_arms._drive_index with the read seeing the physical commit state instead of the learner's bit. The parent's
    read runs first with the bit (every random stream consumed as the parent consumes it); the bit is restored before
    returning, so learning never sees the physical state."""
    base = np.asarray(NurseryV015U3.respond(self, org, cue_idx, cue, mask, world, reps=reps, rng=rng))
    C, M = np.repeat(np.atleast_2d(cue), reps, 0), np.repeat(np.atleast_2d(mask), reps, 0)
    if C.shape[0] != base.shape[0] or org.T is None:
        return base
    self._di_count = getattr(self, '_di_count', 0) + 1
    bit = self.committed
    phys = phys_committed(org, self, world.action_codes, self.COMMIT_ACT)
    try:
        self.committed = phys
        out, br = GR2.drive_index_read(org, self, C, M, world.action_codes, np.random.default_rng([4249, self._di_count]),
                                       **self.DI_KW)
    finally:
        self.committed = bit
    n = int(C.shape[0])
    com_bit = np.asarray(self.carved, bool) & np.asarray(bit, bool)
    self.di_calls = getattr(self, 'di_calls', 0) + n
    self.di_agree = getattr(self, 'di_agree', 0) + int((out == base).sum())
    self.di_store = getattr(self, 'di_store', 0) + int(round(br["store"] * n))
    self.di_novel = getattr(self, 'di_novel', 0) + int(round(br["novel"] * n))
    self.di_hop = getattr(self, 'di_hop', 0) + int(round(br.get("hop", 0.0) * n))
    self.pc_extra = getattr(self, 'pc_extra', 0) + int((phys & ~com_bit).sum())     # qualify physically, not by the bit
    self.pc_missing = getattr(self, 'pc_missing', 0) + int((com_bit & ~phys).sum())  # committed, not physically
    return out


class PhysCommitHopTwinU3(IndexKeysMixin, NurseryV015U3):
    """Read twin of U3 (d176): DI_KW_V4 (the physical read with the re-entrant beat) with the physical commit state in
    place of the commit bit."""
    DI_KW = DI_KW_V4
    COMMIT_ACT = COMMIT_ACT
    respond = _drive_index_phys

def phys_committed_units(org, units, codes, act_min=COMMIT_ACT, align_min=ALIGN_MIN):
    """phys_committed for one register's units."""
    v = org.C[np.ix_(LIDX, np.atleast_1d(units))]
    sig = np.linalg.svd(v, compute_uv=False)[0]
    act = (np.linalg.norm(np.conj(np.exp(1j * np.asarray(codes))) @ v, axis=1) / 4.0).max()
    return bool(act >= act_min and act >= align_min * sig)


class PhysCommitLearnU3(IndexKeysMixin, NurseryV015U3):
    """d176: U3 with the physical commit state in the read (DI_KW_V4 with phys_committed in place of the bit, as
    PhysCommitHopTwinU3) AND a physical write floor in learning: a committed register whose output along its code is
    below COMMIT_ACT is still written on its successes. U3's write gate closes at commit, so a register committed by a
    revision or the authority path (one write after a depression) stays at 0.20-0.26, below the read's threshold, and the
    read-only twin loses those registers' cues (d175: near-copy S 0.836 vs 0.898). Training differs from U3's: compare
    against d166 / d173 (dev seeds) and d174 (fresh seeds).
    The method below is NurseryV015U3.episode__V010 (learner_v015.py) verbatim except the marked branch."""
    DI_KW = DI_KW_V4
    COMMIT_ACT = COMMIT_ACT
    PHYS_WRITE_FLOOR = True
    respond = _drive_index_phys

    def _floor_write(self, org, free, units, cue_b, mask_b, target, mu_extra):
        """d176's floor write: the learner's full write (write__V010j: the register's key, internal and output bonds).
        Moved out of the branch below unchanged (same calls, same order) so d177 can replace it."""
        with organ_off(org):
            self.write(org, free, units, cue_b, mask_b, target, +1.0, mu_extra)
        self.floor_writes = getattr(self, 'floor_writes', 0) + 1

    def episode__V010(self, org, cue_idx, cue, mask, world, reward_fn):
        if not hasattr(self, 'revising'):
            self.revising = {}
        regs = self._regs(org)
        if self.last_use is None:
            self.last_use = np.zeros(len(regs), dtype=int)
        self.clock += 1
        codes = world.action_codes
        B = self.reps
        cue_b, mask_b = (np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0))
        if self.frozen:
            a = int(np.bincount(self.respond(org, cue_idx, cue_b, mask_b, world, rng=org.rng), minlength=4).argmax())
            r = bool(reward_fn(a))
            self.log.append((int(cue_idx), a, int(r), -3, 0))
            return (a, r)
        full_before = self.committed is not None and not (~self.carved).any()
        w, familiar = self.address(org, cue, mask, regs)
        if self.FIX_RECURRENCE and full_before and familiar and w >= 0:
            self._note_recurrence(int(w))                    # once per episode, true interval (clock already advanced)
        self._instrument(cue_idx, w, familiar, cue, mask)
        if w < 0:
            q = np.zeros(org.N)
            q[org.body.hidden] -= self.quench
            free, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=q)
            a = int(np.bincount(decode(free[:, L], codes), minlength=4).argmax())
            r = bool(reward_fn(a))
            if r:
                self._archive(cue, mask, a, -1)
                self._proto_update(cue[0], mask[0], a)
            self.log.append((int(cue_idx), a, int(r), -1, int(self.committed.sum())))
            return (a, r)
        self.last_use[w] = self.clock
        mu_extra = self.engage(org, regs, w)
        if familiar or not self.arbitrate or org.T is None:
            ctx = organ_off(org) if familiar and self.arbitrate else __import__('contextlib').nullcontext()
            with ctx:
                free, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu_extra)
        else:
            free, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu_extra)
            th = np.angle(free[:, L])
            conf = float(np.abs(np.mean(np.exp(1j * (th[:, None, :] - codes[None, :, :])), axis=2)).max(axis=1).mean())
            if conf < self.tau_conf:
                with organ_off(org):
                    free, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu_extra)
                self.explored += 1
            else:
                self.proposed += 1
        scores = mouth_scores(free, codes).mean(axis=0)
        if self.supersede_enabled and w in self.revising:
            for f in self.revising[w]:
                scores[f] = -np.inf
            a = int(np.argmax(scores))
        elif self._eliminated(w):
            for f in self._eliminated(w):
                scores[f] = -np.inf
            a = int(np.argmax(scores))
        else:
            a = int(np.bincount(decode(free[:, L], codes), minlength=4).argmax())
        r = bool(reward_fn(a))
        if r and self.use_proto:
            self._proto_write(w, cue, mask, init=False)
        was_committed = bool(self.committed[w])
        if not was_committed:
            self.crm_key(org, free, regs[w], w)
            self.carved[w] = True
        if r:
            if self.supersede_enabled and w in self.revising:
                old = self.revising.pop(w)
                self.archive = [e for e in self.archive if not (e['reg'] == w and e['action'] != a)]
                self._archive(cue, mask, a, w)
                self.committed[w] = True
                self.streak[w] = self.commit_streak
                with organ_off(org):
                    self.write(org, free, regs[w], cue_b, mask_b, codes[a], +1.0, mu_extra)
                if self.REENGAGE_PROVISIONAL and w in getattr(self, 'provisional', set()):
                    self.provisional.discard(w)              # commit with read authority, no supersede clean-up
                    self.authority = getattr(self, 'authority', set()) | {w}
                    self.provisional_commits = getattr(self, 'provisional_commits', 0) + 1
                else:
                    if not (self.IDENTITY2_FULL and not self._may_retire(w)):
                        self._retire_prototypes(cue[0], mask[0], keep_action=a)
                    self.superseded = getattr(self, 'superseded', 0) + 1
            elif not was_committed:
                self._archive(cue, mask, a, w)
                self.streak[w] += 1
                if self.streak[w] >= self.commit_streak:
                    self.committed[w] = True
                else:
                    with organ_off(org):
                        self.write(org, free, regs[w], cue_b, mask_b, codes[a], +1.0, mu_extra)
            elif self.PHYS_WRITE_FLOOR and not phys_committed_units(org, regs[w], codes, self.COMMIT_ACT):
                # d176: a committed register below the physical commit threshold keeps its write gate open, so a
                # register committed by a revision (one write after a depression) climbs to the read's threshold
                self._floor_write(org, free, regs[w], cue_b, mask_b, codes[a], mu_extra)
            self._proto_update(cue[0], mask[0], a)
        else:
            decision = self._reopen_decision(org, w, a, cue, mask, was_committed, codes)
            if was_committed and decision == 'protect':
                self.protected_failures += 1
                self.log.append((int(cue_idx), a, int(r), 2, int(self.committed.sum())))
                return (a, r)
            if was_committed and decision == 'reinforce':
                self.log.append((int(cue_idx), a, int(r), 4, int(self.committed.sum())))
                return (a, r)
            if was_committed:
                self._maybe_demote(org, w)
                self.archive = [e for e in self.archive if not (e['reg'] == w and self._cue_cos(e['cue'], e['mask'], cue[0], mask[0]) >= self.theta_new)]
                if self.supersede_enabled:
                    self.revising[w] = {a}
            elif self.supersede_enabled and w in self.revising:
                self.revising[w].add(a)
            self.committed[w] = False
            self.streak[w] = 0
            self.depress(org, regs[w], free)
        self.log.append((int(cue_idx), a, int(r), 0 if familiar else 1, int(self.committed.sum())))
        return (a, r)


class PhysCommitLearnU3b(PhysCommitLearnU3):
    """d177: d176 with the write floor (1) on the register's OUTPUT bonds only and (2) on the authority path too.
    d176's floor never reached the registers it was built for. A supersede writes only until the register's own settle
    says the new action (learner_v015.py:1954; 0.20-0.26 along the new code) and grants the register authority; from
    then on its episodes go through _authority_episode (learner_v015.py:530, dispatched at 1930), which writes nothing on
    a success. Bandit 107: the revised register (authority, 0.220) stayed below COMMIT_ACT, the physical read left it out
    and the cue fell back to the old rule (R5 new 0.000; floor_writes 0, training identical to d174's). Where d176's
    floor did fire (capacity 103/105, similar14 107; on streak-committed registers below COMMIT_ACT mid-training, per the
    lockstep in DESIGN 8.7) capacity fell 0.04-0.06. Here the floor writes only the bonds a failure's depression scales
    (depress__RewardSegEP: units x L): the same EP contrast toward the taken action's code, masked to the output block.
    The learner's full write moves the key about 25x less than the outputs, so this differs little from d176's floor
    (capacity 103: identical results)."""

    def _floor_write(self, org, free, units, cue_b, mask_b, target, mu_extra):
        """write__V010j (its pending output clear, then write__TwoSystemEP's EP contrast toward target) with the update
        masked to the register's output bonds; organ off, as every register write."""
        with organ_off(org):
            if getattr(self, '_clear_next', None) is not None:
                self._clear_outputs(org, self._clear_next)
                self._clear_next = None
            phys = org.phys
            tgt = np.repeat(target[None, :], cue_b.shape[0], axis=0)
            seed = int(org.rng.integers(2 ** 63))
            _, s_to = settle_gated(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, tgt, +self.nu, phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=mu_extra)
            _, s_aw = settle_gated(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, tgt, -self.nu, phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=mu_extra)
            contrast = (pair_moments(s_to) - pair_moments(s_aw)) / (2.0 * self.nu)
            W = np.zeros((org.N, org.N), dtype=bool)
            W[np.ix_(units, LIDX)] = True
            W[np.ix_(LIDX, units)] = True
            org.C = project(np.where(W, org.C + self.eta * contrast, org.C), org.mask, org.body.hermitian, phys.entry_cap)
        self.floor_writes = getattr(self, 'floor_writes', 0) + 1

    def _authority_episode(self, org, cue_idx, cue, mask, world, reward_fn, w, t):
        """NurseryV015U3._authority_episode (_authority_episode__V010w, learner_v015.py:530) verbatim except the marked
        branch: a success on an authority register below COMMIT_ACT gets the floor write."""
        regs = self._regs(org)
        codes = world.action_codes
        B = self.reps
        cue_b, mask_b = (np.repeat(cue, B, 0), np.repeat(mask, B, 0))
        self.clock += 1
        self.last_use[w] = self.clock
        mu = self.engage(org, regs, w)
        with organ_off(org):
            free, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu)
        a = int(np.bincount(decode(free[:, L], codes), minlength=4).argmax())
        r = bool(reward_fn(a))
        if r:
            self._proto_update(cue[0], mask[0], a)
            if self.PHYS_WRITE_FLOOR and not phys_committed_units(org, regs[w], codes, self.COMMIT_ACT):
                # d177: an authority register below the physical commit threshold is written on its successes
                self._floor_write(org, free, regs[w], cue_b, mask_b, codes[a], mu)
                self.floor_auth = getattr(self, 'floor_auth', 0) + 1
        elif a != t:
            n = 0
            self._sup_target = t
            while n < self.SUPERSEDE_BUDGET and self._register_says(org, cue_b, mask_b, regs, w, codes) != t:
                with organ_off(org):
                    f2, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu)
                    self.write(org, f2, regs[w], cue_b, mask_b, codes[t], +1.0, mu)
                n += 1
            self.recall_fixes = getattr(self, 'recall_fixes', 0) + 1
        elif self._last_match < self._evidence_match_floor(w):
            self.protected_failures += 1
        else:
            eps = self._run_eps(w)
            self.cus[w] = self.cus.get(w, 0.0) + np.log(1.0 / max(eps, 1e-06))
            if self.cus[w] >= np.log(1.0 / self.ALPHA) and self._confirm_change(w):
                self.cus[w] = 0.0
                self.cusum_reopens = getattr(self, 'cusum_reopens', 0) + 1
                self._maybe_demote(org, w)
                self.archive = [e for e in self.archive if not (e['reg'] == w and e['action'] == t)]
                self.committed[w] = False
                self.streak[w] = 0
                self.revising[w] = {a}
                self.authority.discard(w)
                self.auth_action.pop(w, None)
                self.depress(org, regs[w], free)
            else:
                self.protected_failures += 1
        self._last_w = w
        self.log.append((int(cue_idx), a, int(r), 3, int(self.committed.sum())))
        return (a, r)


class PhysCommitSupU3(IndexKeysMixin, NurseryV015U3):
    """d178: the physical commit state in the read (as PhysCommitHopTwinU3) and in the supersede, with no write floor.
    A supersede (_surprise_grant, episode__V010b after a revision, the authority path's recall fix) writes until the
    register's own settle says the target (_register_says, learner_v015.py:547/1358/1954; SUPERSEDE_BUDGET 8) and then
    grants authority, leaving the register at 0.20-0.26 along the new code: bandit 107's revised register (0.220) and
    bandit 104's register 6 (0.208), which no later success reaches. Here a register that says the target but is below
    the physical commit state does not count as saying it, so the supersede keeps writing until the register is
    physically committed (usually one or two more writes). Streak commits are U3's, so registers committed by the
    ordinary streak below COMMIT_ACT (capacity, DESIGN 8.7) are left to the read, not written."""
    DI_KW = DI_KW_V4
    COMMIT_ACT = COMMIT_ACT
    respond = _drive_index_phys

    def _register_says(self, org, cue_b, mask_b, regs, w, codes):
        a = NurseryV015U3._register_says(self, org, cue_b, mask_b, regs, w, codes)
        t = getattr(self, '_sup_target', None)
        if t is not None and a == t and not phys_committed_units(org, regs[w], codes, self.COMMIT_ACT):
            self.sup_extra = getattr(self, 'sup_extra', 0) + 1
            return -1
        return a


def output_ep_write(lr, org, free, units, cue_b, mask_b, target, mu_extra):
    """write__TwoSystemEP's EP contrast toward target, masked to the register's output bonds (units x L): the bonds a
    failure's depression scales. Organ off, as every register write. (PhysCommitLearnU3b._floor_write without its
    pending output clear, which a finished episode never has: episode__V010j resets _clear_next.)"""
    with organ_off(org):
        phys = org.phys
        tgt = np.repeat(target[None, :], cue_b.shape[0], axis=0)
        seed = int(org.rng.integers(2 ** 63))
        _, s_to = settle_gated(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, tgt, +lr.nu, phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=mu_extra)
        _, s_aw = settle_gated(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, tgt, -lr.nu, phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=mu_extra)
        contrast = (pair_moments(s_to) - pair_moments(s_aw)) / (2.0 * lr.nu)
        W = np.zeros((org.N, org.N), dtype=bool)
        W[np.ix_(units, LIDX)] = True
        W[np.ix_(LIDX, units)] = True
        org.C = project(np.where(W, org.C + lr.eta * contrast, org.C), org.mask, org.body.hermitian, phys.entry_cap)


class PhysCommitTopUpU3(IndexKeysMixin, NurseryV015U3):
    """d180: the physical commit state in the read (as PhysCommitHopTwinU3) and a top-up at the END of a supersede.
    d178 made the supersede loop itself write until the register is physically committed. On capacity 108 (lockstep,
    DESIGN 8.7) that pre-empted the reliable rewrite that follows every supersede (_reliable_rewrite__V010v: write, with a
    key re-carve, until every evidence presentation says the target): V4's register ended at 0.321 after 0 + 3 writes and
    3 key re-carves, d178's at 0.297 after 2 + 0 writes and none, and capacity fell on seeds 107/108. Here training is
    U3's through the whole episode; afterwards, if the episode superseded, surprise-granted or recall-fixed a register
    (counters superseded, surprise_supersedes, recall_fixes) and that register is committed but below the physical commit
    state, it gets output-only EP writes toward its authority code until it is physically committed (TOPUP_BUDGET).
    Keys, n_acc and every other bond are untouched; when the register already qualifies nothing differs from V4 but the
    read."""
    DI_KW = DI_KW_V4
    COMMIT_ACT = COMMIT_ACT
    respond = _drive_index_phys
    TOPUP_BUDGET = 8
    _TOPUP_EVENTS = ('superseded', 'surprise_supersedes', 'recall_fixes')

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        before = [getattr(self, k, 0) for k in self._TOPUP_EVENTS]
        a, r = super().episode(org, cue_idx, cue, mask, world, reward_fn)
        if not self.frozen and [getattr(self, k, 0) for k in self._TOPUP_EVENTS] != before:
            w = int(getattr(self, '_last_w', -1))
            if w >= 0 and self.committed is not None and bool(self.committed[w]):
                self._top_up(org, w, cue, mask, world.action_codes, a)
        return (a, r)

    def _top_up(self, org, w, cue, mask, codes, a):
        regs = self._regs(org)
        t = getattr(self, 'auth_action', {}).get(w, getattr(self, 'mem_action', {}).get(w, a))
        B = self.reps
        cue_b, mask_b = (np.repeat(cue, B, 0), np.repeat(mask, B, 0))
        mu = self.engage(org, regs, w)
        n = 0
        while n < self.TOPUP_BUDGET and not phys_committed_units(org, regs[w], codes, self.COMMIT_ACT):
            with organ_off(org):
                free, _ = settle_gated(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu)
            output_ep_write(self, org, free, regs[w], cue_b, mask_b, codes[t], mu)
            n += 1
        self.topup_checks = getattr(self, 'topup_checks', 0) + 1
        if n:
            self.topups = getattr(self, 'topups', 0) + 1
            self.topup_writes = getattr(self, 'topup_writes', 0) + n
            self.topup_capped = getattr(self, 'topup_capped', 0) + int(n >= self.TOPUP_BUDGET and not phys_committed_units(org, regs[w], codes, self.COMMIT_ACT))
