"""LEARNING slot for world W1 (action-contingent consequences, no answer labels).

RewardSegEP keeps the v0.5 SegregatedEP ADDRESSING unchanged (v05/learners.py: universal-vigilance search over
registers, CRM running-mean keys, quench-and-resettle) and replaces the consequence-clamp write with the Gate's
action-contingent rule (GATE_SCOPED_v0.md §2; NullBroadcast.lean:107,135):

  ACT     the organism settles on the cue; MOUTH decodes the majority action over the episode's reps.
  REWARD  the world answers success or failure for (cue, taken action). The correct action is never shown.
  WRITE   on SUCCESS, one symmetric EP contrast toward the taken action's code, dC = eta (M(+nu) - M(-nu)) / (2 nu),
          on the bonds of the resonant register (P-H, H-L, H-H inside it); with a binding organ, T gets the same
          contrast of the triple moment (organism_w1.triple_moments) at rate eta_T. The reward is a scalar gating a
          SYMMETRIC contrast, which NullBroadcast permits; it never multiplies an antisymmetric trace.
          On FAILURE, the resonant register's output bonds (H-L) are DEPRESSED multiplicatively, C_hl <- (1 - rho) C_hl.
          Why not the draft's "away" nudge (s = -1 on the same contrast): MOUTH is global-phase invariant, and a
          sign-flipped symmetric contrast pushes every output site toward code(a) + pi, which is the SAME code
          rotated, so "away" reinforced the failed action (dev pilot 2026-09-27, seed 101: training success 0.02-0.20,
          one constant action). Depression weakens the failed action's drive without rotating it; it is a local,
          bond-symmetric rescaling gated by the reward scalar. With a binding organ, each T synapse also loses the
          component that SUPPORTED the failed output: with X = the free-state triple moment it just produced,
          T_ip <- T_ip - rho_T * max(0, Re(T_ip conj(Xhat_ip))) Xhat_ip (local anti-Hebbian depression; it removes
          support, never adds the rotated code). T's potentiation happens only on success.
          rho_T DEFAULTS TO 0 (off): in dev (seed 101) T depression made R5 flip cleanly but moved the other rules by
          0.29-0.49 and collapsed G1 (0.85 -> 0.03-0.30) and A-after-B (0.56 -> 0.09-0.34). A shared carrier cannot be
          depressed selectively (RetentionPlasticity.lean); the code is kept only to document the rejected variant.
  PRUNE   after each T write, HETEROSYNAPTIC DEPRESSION: every T entry of output i is soft-thresholded by
          kappa_T * mean_p |T_ip| (an L1 proximal step whose size scales with that output's mean synaptic strength),
          so a triad survives only if it grows faster than the output's typical synapse. Why (dev, seed 101,
          supervised isolation, recorded in artifacts/dev_w1/README.md): without it, Hebbian accumulation over 10 of
          16 factor combinations leaves off-structure triads whose residual equals minus the held-out complement, so
          held-out G2 fell BELOW chance (0.01-0.03), the same anti-generalization as nearest-neighbour recall; with it,
          the learned T decodes every held-out combination correctly in the noise-free drive.
  GATE    the Growth Gate V1 revision rule and ContinualAssociationControls mismatch_opens: a success closes the
          write gate of a COMMITTED register (no write); a failure (mismatch) re-opens it (the register is
          un-committed and its output bonds are depressed). A carved register commits after commit_streak
          consecutive successes. This replaces v0.5's hold-on-noise-error, which by construction could never revise.

observe() is the W0 consequence-clamp write (always toward the revealed pattern, s = +1), used only by R6 phase A'
("cue x -> consequence pattern o revealed on the output slot").
"""

from __future__ import annotations

import numpy as np

from organism_w1 import L, decode, init_state, langevin, pair_moments, project, project_T, triple_moments

STEPS = 856


class RewardSegEP:
    name = "EP-reward-segregated"
    native = True

    def __init__(self, eta=0.05, nu=1.0, reps=4, eta_T=0.002, kappa_T=0.04, rho=0.5, rho_T=0.0, commit_streak=6,
                 vigilance=0.5, max_resets=8, quench=4.0, frozen=False):
        self.eta, self.nu, self.reps, self.eta_T, self.kappa_T, self.rho = eta, nu, reps, eta_T, kappa_T, rho
        self.rho_T = rho_T
        self.commit_streak, self.vigilance, self.max_resets, self.quench = commit_streak, vigilance, max_resets, quench
        self.frozen = frozen
        self.committed = self.carved = self.streak = self.n_acc = None
        self.log = []

    # ---- addressing (ported unchanged from v05 SegregatedEP) -------------------------------------------------
    def _regs(self, org):
        b = org.body
        size = b.n_hidden // b.modules
        if self.committed is None:
            self.committed = np.zeros(b.modules, dtype=bool)
            self.carved = np.zeros(b.modules, dtype=bool)
            self.streak = np.zeros(b.modules, dtype=int)
            self.n_acc = np.zeros(b.modules, dtype=int)
        return [np.arange(32 + m * size, 32 + (m + 1) * size) for m in range(b.modules)]

    def _winner(self, org, free):
        b = org.body
        return int(np.argmax(np.abs(free[:, b.hidden]).reshape(free.shape[0], b.modules, -1).mean(axis=(0, 2))))

    def key_match(self, org, cue, mask, units):
        u = np.where(mask[0], np.exp(1j * cue[0]), 0.0)
        K = org.C[np.ix_(units, np.arange(0, 16))]
        return float(np.mean(np.abs(K @ u) / (np.linalg.norm(K, axis=1) * np.linalg.norm(u) + 1e-12)))

    def crm_key(self, org, free, units, m):
        target = 4.0 * org.body.init_ph
        wh, wp = free[:, units], free[:, 0:16]
        sample = (wh.T @ np.conj(wp)) / free.shape[0]
        sample = sample * (target / np.maximum(np.linalg.norm(sample, axis=1, keepdims=True), 1e-12))
        n = self.n_acc[m]
        rows = org.C[np.ix_(units, np.arange(0, 16))]
        new = sample if n == 0 else (n * rows + sample) / (n + 1)
        new = new * (target / np.maximum(np.linalg.norm(new, axis=1, keepdims=True), 1e-12))
        C = org.C.copy()
        C[np.ix_(units, np.arange(0, 16))] = new
        C[np.ix_(np.arange(0, 16), units)] = np.conj(new).T
        org.C = project(C, org.mask, org.body.hermitian, org.phys.entry_cap)
        self.n_acc[m] = n + 1

    def search(self, org, cue, mask, regs):
        B = self.reps
        cue_b, mask_b = np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0)
        mu_extra = np.zeros(org.N)
        resets = 0
        free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b)
        while True:
            w = self._winner(org, free)
            if not self.carved[w] or self.key_match(org, cue, mask, regs[w]) >= self.vigilance:
                return free, w, mu_extra, resets, cue_b, mask_b
            if resets >= self.max_resets:
                return free, w, None, resets, cue_b, mask_b      # no accepting register: act, but nothing may be written
            mu_extra[regs[w]] -= self.quench
            resets += 1
            free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu_extra)

    # ---- the gated symmetric write -------------------------------------------------------------------------
    def depress(self, org, units, free):
        C = org.C.copy()
        C[np.ix_(units, np.arange(16, 32))] *= (1.0 - self.rho)
        C[np.ix_(np.arange(16, 32), units)] *= (1.0 - self.rho)
        org.C = C
        if org.T is not None and self.rho_T:
            X = triple_moments(free)
            Xh = X / np.maximum(np.abs(X), 1e-12)
            support = np.maximum(0.0, np.real(org.T * np.conj(Xh)))
            org.T = org.T - self.rho_T * support * Xh

    def write(self, org, free, units, cue_b, mask_b, target, s, mu_extra):
        phys = org.phys
        tgt = np.repeat(target[None, :], cue_b.shape[0], axis=0)
        seed = int(org.rng.integers(2**63))
        _, s_to = langevin(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, tgt, +self.nu,
                           phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=mu_extra)
        _, s_aw = langevin(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, tgt, -self.nu,
                           phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=mu_extra)
        contrast = (pair_moments(s_to) - pair_moments(s_aw)) / (2.0 * self.nu)
        W = np.zeros((org.N, org.N), dtype=bool)
        W[np.ix_(units, np.arange(0, 32))] = True
        W[np.ix_(np.arange(0, 32), units)] = True
        W[np.ix_(units, units)] = True
        org.C = project(np.where(W, org.C + s * self.eta * contrast, org.C), org.mask, org.body.hermitian,
                        phys.entry_cap)
        if org.T is not None:
            dT = (triple_moments(s_to) - triple_moments(s_aw)) / (2.0 * self.nu)
            Tn = org.T + s * self.eta_T * dT
            thr = self.kappa_T * np.abs(org.T).mean(axis=1, keepdims=True)
            mag = np.abs(Tn)
            Tn = np.where(mag > thr, Tn * (1.0 - thr / np.maximum(mag, 1e-300)), 0.0)
            org.T = project_T(Tn, org.t_cap, org.t_scope)

    # ---- episodes ------------------------------------------------------------------------------------------
    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        regs = self._regs(org)
        codes = world.action_codes
        if self.frozen:
            free = org.settle(cue, mask, reps=self.reps)
            a = int(np.bincount(decode(free[:, L], codes), minlength=4).argmax())
            r = bool(reward_fn(a))
            self.log.append((int(cue_idx), a, int(r), -3, 0))
            return a, r
        free, w, mu_extra, resets, cue_b, mask_b = self.search(org, cue, mask, regs)
        a = int(np.bincount(decode(free[:, L], codes), minlength=4).argmax())
        r = bool(reward_fn(a))
        if mu_extra is None:
            self.log.append((int(cue_idx), a, int(r), -1, int(self.committed.sum())))
            return a, r
        if not self.committed[w]:
            self.crm_key(org, free, regs[w], w)
            self.carved[w] = True
        if r:
            if not self.committed[w]:
                self.streak[w] += 1
                if self.streak[w] >= self.commit_streak:
                    self.committed[w] = True
                    self.log.append((int(cue_idx), a, 1, resets, int(self.committed.sum())))
                    return a, r
            else:
                self.log.append((int(cue_idx), a, 1, resets, int(self.committed.sum())))
                return a, r                               # success closes a committed register's write gate
            self.write(org, free, regs[w], cue_b, mask_b, codes[a], +1.0, mu_extra)
        else:
            self.committed[w] = False                      # mismatch opens
            self.streak[w] = 0
            self.depress(org, regs[w], free)
        self.log.append((int(cue_idx), a, int(r), resets, int(self.committed.sum())))
        return a, r

    def observe(self, org, cue_idx, cue, mask, consequence, world):
        """R6 phase A': the revealed consequence pattern is clamped on L as the EP target (W0's write)."""
        if self.frozen:
            return
        regs = self._regs(org)
        free, w, mu_extra, resets, cue_b, mask_b = self.search(org, cue, mask, regs)
        if mu_extra is None:
            return
        if not self.committed[w]:
            self.crm_key(org, free, regs[w], w)
            self.carved[w] = True
        self.write(org, free, regs[w], cue_b, mask_b, consequence, +1.0, mu_extra)
        self.log.append((int(cue_idx), -1, -1, resets, int(self.committed.sum())))

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        return decode(org.settle(cue, mask, reps=reps, rng=rng)[:, L], world.action_codes)

    def state(self):
        f = lambda a: None if a is None else [int(x) for x in a]
        return {"committed": f(self.committed), "carved": f(self.carved), "streak": f(self.streak),
                "n_acc": f(self.n_acc)}
