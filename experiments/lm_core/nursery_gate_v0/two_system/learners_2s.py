"""TwoSystemEP: the v0.7 two-system learner (DESIGN.md). Dev only until registered.

FAST   segregated registers with the W1 reward rule (inherited from ../w1/learners_w1.RewardSegEP).
ARCHIVE the organism's own rewarded episodes (literal observed cue, taken action, register), FIFO at n_arch. It is
       written only by surprising successes (a success of a not-yet-committed register), invalidated by a mismatch on a
       committed register, and NEVER read at action time.
SLOW   the triadic organ T. It is never written online; only sleep() writes it (replay + heterosynaptic pruning),
       under a cold-commit legality gate.
READ   exclusive familiarity arbitration. The organism settles with the organ disengaged. If the winning register is
       carved and its key matches the cue (cosine >= vigilance), the fast system answers. Otherwise it re-settles
       with every register quenched and the organ engaged, and the slow system answers.
"""

from __future__ import annotations

import contextlib
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(os.path.dirname(HERE), "w1"), os.path.dirname(HERE)]

from learners_w1 import STEPS, RewardSegEP  # noqa: E402
from organism_w1 import L, decode, init_state, langevin, pair_moments, project, project_T, triple_moments  # noqa: E402


@contextlib.contextmanager
def organ_off(org):
    """Engagement gate: the triadic organ takes no part in this settle (a per-retrieval control line)."""
    T = org.T
    org.T = None
    try:
        yield
    finally:
        org.T = T


class TwoSystemEP(RewardSegEP):
    name = "EP-two-system"

    def __init__(self, n_arch=128, s_replay=96, replay="own", arbitrate=True, held=32, **kw):
        kw.setdefault("vigilance", 0.7)
        super().__init__(**kw)
        self.n_arch, self.s_replay, self.replay, self.arbitrate, self.held = n_arch, s_replay, replay, arbitrate, held
        self.archive = []                     # dicts: cue (16,), mask (16,), action, reg
        self.sleep_log = []                   # (accepted, before, after, n_archive)

    # ---- fast write without any online organ write -------------------------------------------------------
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

    def _cue_cos(self, a_cue, a_mask, b_cue, b_mask):
        u = np.where(a_mask, np.exp(1j * a_cue), 0.0)
        v = np.where(b_mask, np.exp(1j * b_cue), 0.0)
        return float(np.abs(np.vdot(u, v)) / (np.linalg.norm(u) * np.linalg.norm(v) + 1e-12))

    # ---- one waking episode ------------------------------------------------------------------------------
    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        regs = self._regs(org)
        codes = world.action_codes
        if self.frozen:
            a = int(np.bincount(self.respond(org, cue_idx, np.repeat(cue, self.reps, axis=0),
                                             np.repeat(mask, self.reps, axis=0), world, rng=org.rng), minlength=4).argmax())
            r = bool(reward_fn(a))
            self.log.append((int(cue_idx), a, int(r), -3, 0))
            return a, r
        with organ_off(org):
            free, w, mu_extra, resets, cue_b, mask_b = self.search(org, cue, mask, regs)
        if mu_extra is None:                                    # no accepting register: act, write nothing
            a = int(np.bincount(decode(free[:, L], codes), minlength=4).argmax())
            r = bool(reward_fn(a))
            self.log.append((int(cue_idx), a, int(r), -1, int(self.committed.sum())))
            return a, r
        novel = not self.carved[w]
        if novel and org.T is not None and self.arbitrate:      # a new cue: the slow system proposes the action
            q = mu_extra.copy()
            for m, units in enumerate(regs):
                if m != w:
                    q[units] -= self.quench
            free, _ = langevin(init_state(org.rng, cue_b.shape[0], org.N), org, org.rng, STEPS, cue_b, mask_b,
                               mu_extra=q)
            mu_extra = q
        a = int(np.bincount(decode(free[:, L], codes), minlength=4).argmax())
        r = bool(reward_fn(a))
        was_committed = bool(self.committed[w])
        if not self.committed[w]:
            self.crm_key(org, free, regs[w], w)
            self.carved[w] = True
        if r:
            if not was_committed:
                self.archive.append({"cue": cue[0].copy(), "mask": mask[0].copy(), "action": a, "reg": w})
                if len(self.archive) > self.n_arch:
                    self.archive.pop(0)
                self.streak[w] += 1
                if self.streak[w] >= self.commit_streak:
                    self.committed[w] = True
                else:
                    self.write(org, free, regs[w], cue_b, mask_b, codes[a], +1.0, mu_extra)
        else:
            if was_committed:                                    # an established rule failed: reconsolidation boundary
                self.archive = [e for e in self.archive
                                if not (e["reg"] == w and self._cue_cos(e["cue"], e["mask"], cue[0], mask[0]) >= self.vigilance)]
            self.committed[w] = False
            self.streak[w] = 0
            self.depress(org, regs[w], free)
        self.log.append((int(cue_idx), a, int(r), resets, int(self.committed.sum())))
        return a, r

    def observe(self, org, cue_idx, cue, mask, consequence, world):
        with organ_off(org):
            super().observe(org, cue_idx, cue, mask, consequence, world)

    # ---- read with exclusive arbitration -------------------------------------------------------------------
    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        codes = world.action_codes
        if not self.arbitrate or self.committed is None:
            return decode(org.settle(cue, mask, reps=reps, rng=rng)[:, L], codes)
        regs = self._regs(org)
        with organ_off(org):
            fast = org.settle(cue, mask, reps=reps, rng=rng)
        cue_r = np.repeat(np.atleast_2d(cue), reps, axis=0)
        mask_r = np.repeat(np.atleast_2d(mask), reps, axis=0)
        b = org.body
        amps = np.abs(fast[:, b.hidden]).reshape(fast.shape[0], b.modules, -1).mean(axis=2)
        win = amps.argmax(axis=1)
        familiar = np.array([bool(self.carved[wi]) and
                             self.key_match(org, cue_r[i:i + 1], mask_r[i:i + 1], regs[wi]) >= self.vigilance
                             for i, wi in enumerate(win)])
        out = decode(fast[:, L], codes)
        nov = np.flatnonzero(~familiar)
        if nov.size and org.T is not None:
            q = np.zeros(org.N)
            q[b.hidden] -= self.quench
            w0 = init_state(rng if rng is not None else org.rng, nov.size, org.N)
            slow, _ = langevin(w0, org, rng if rng is not None else org.rng, org.phys.query_steps,
                               cue_r[nov], mask_r[nov], mu_extra=q)
            out[nov] = decode(slow[:, L], codes)
        return out

    # ---- sleep: interleaved replay into the organ, pruning, cold commit -----------------------------------
    def slow_accuracy(self, org, codes):
        if not self.archive or org.T is None:
            return 0.0
        sample = self.archive[:self.held]
        q = np.zeros(org.N)
        q[org.body.hidden] -= self.quench
        cue = np.stack([e["cue"] for e in sample])
        mask = np.stack([e["mask"] for e in sample])
        rng = np.random.default_rng([777, len(sample)])
        w, _ = langevin(init_state(rng, len(sample), org.N), org, rng, org.phys.query_steps, cue, mask, mu_extra=q)
        return float(np.mean(decode(w[:, L], codes) == np.array([e["action"] for e in sample])))

    def sleep(self, org, world):
        if self.frozen or self.replay == "none" or org.T is None or not self.archive:
            return
        codes = world.action_codes
        before = self.slow_accuracy(org, codes)
        T0 = org.T.copy()
        srng = np.random.default_rng(int(org.rng.integers(2**63)))
        q = np.zeros(org.N)
        q[org.body.hidden] -= self.quench
        phys = org.phys
        B = self.reps
        for _ in range(self.s_replay):
            e = self.archive[int(srng.integers(len(self.archive)))]
            act = e["action"] if self.replay == "own" else int(srng.integers(4))
            cue_b = np.repeat(e["cue"][None, :], B, axis=0)
            mask_b = np.repeat(e["mask"][None, :], B, axis=0)
            tgt = np.repeat(codes[act][None, :], B, axis=0)
            free, _ = langevin(init_state(srng, B, org.N), org, srng, STEPS, cue_b, mask_b, mu_extra=q)
            seed = int(srng.integers(2**63))
            _, s_to = langevin(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, tgt, +self.nu,
                               phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=q)
            _, s_aw = langevin(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, tgt, -self.nu,
                               phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=q)
            dT = (triple_moments(s_to) - triple_moments(s_aw)) / (2.0 * self.nu)
            Tn = org.T + self.eta_T * dT
            thr = self.kappa_T * np.abs(org.T).mean(axis=1, keepdims=True)
            mag = np.abs(Tn)
            Tn = np.where(mag > thr, Tn * (1.0 - thr / np.maximum(mag, 1e-300)), 0.0)
            org.T = project_T(Tn, org.t_cap, org.t_scope)
        after = self.slow_accuracy(org, codes)
        accepted = after >= before
        if not accepted:
            org.T = T0                                           # exact restore (the .restored branch)
        self.sleep_log.append((bool(accepted), before, after, len(self.archive)))

    def state(self):
        s = super().state()
        s.update({"archive": len(self.archive), "sleeps": len(self.sleep_log),
                  "sleep_accepted": int(sum(x[0] for x in self.sleep_log))})
        return s
