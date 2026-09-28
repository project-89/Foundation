"""TwoSystemEP: the v0.7 two-system learner (DESIGN.md). Dev only until registered.

FAST   segregated registers with the W1 reward rule (inherited from ../w1/learners_w1.RewardSegEP).
ARCHIVE the organism's own rewarded episodes (literal observed cue, taken action, register), FIFO at n_arch. It is
       written only by surprising successes (a success of a not-yet-committed register), invalidated by a mismatch on a
       committed register, and NEVER read at action time.
SLOW   the triadic organ T. It is never written online; only sleep() writes it (replay + heterosynaptic pruning),
       under a cold-commit legality gate.
ADDRESS nearest-key selection (the canon's untrained cosine rule, CONTEXT_INFERENCE / FASTSLOW_SCALING): the
       carved register whose CRM key best matches the observed cue is the address when that match is >= theta_new;
       otherwise the cue is NOVEL and gets a free register (or the least-recently-used uncommitted one is recycled).
       The addressed register is engaged by quenching every other register. Dev probe 2 set theta_new = 0.5 (own-cue
       match 5th percentile 0.56-0.58; other cues 95th percentile 0.43; factor combos sharing a half, median 0.36).
       It replaced v0.5's quench-and-resettle vigilance search: at vigilance 0.7 that search rejected about half of
       each cue's own noisy presentations, carved all 16 registers for 6 cues, and blocked 80-100% of episodes
       (dev probe 1).
READ   exclusive familiarity arbitration. A familiar cue (match >= theta_new) is answered by its register with the
       organ disengaged. A novel cue is answered by the organ with every register quenched.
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

    def __init__(self, n_arch=128, s_replay=96, replay="own", arbitrate=True, held=128, theta_new=0.5, tau_conf=0.85,
                 **kw):
        kw.setdefault("vigilance", theta_new)
        super().__init__(**kw)
        self.n_arch, self.s_replay, self.replay, self.arbitrate, self.held = n_arch, s_replay, replay, arbitrate, held
        self.theta_new = theta_new
        self.last_use, self.clock, self.recycled = None, 0, 0
        self.tau_conf, self.proposed, self.explored = tau_conf, 0, 0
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

    # ---- addressing ------------------------------------------------------------------------------------------
    def address(self, org, cue, mask, regs):
        """(register, familiar) for one presentation; register -1 when nothing may be engaged."""
        carved = np.flatnonzero(self.carved)
        if carved.size:
            m = np.array([self.key_match(org, cue, mask, regs[w]) for w in carved])
            if m.max() >= self.theta_new:
                return int(carved[int(m.argmax())]), True
        free = np.flatnonzero(~self.carved)
        if free.size:
            return int(free[0]), False
        unc = np.flatnonzero(~self.committed)
        if not unc.size:
            return -1, False
        w = int(unc[np.argmin(self.last_use[unc])])          # recycle the least-recently-used uncommitted register
        self.carved[w], self.streak[w], self.n_acc[w] = False, 0, 0
        C = org.C.copy()
        C[np.ix_(regs[w], np.arange(16, 32))] = 0.0
        C[np.ix_(np.arange(16, 32), regs[w])] = 0.0
        org.C = C
        self.recycled += 1
        return w, False

    def engage(self, org, regs, w):
        q = np.zeros(org.N)
        for m, units in enumerate(regs):
            if m != w:
                q[units] -= self.quench
        return q

    # ---- one waking episode ------------------------------------------------------------------------------
    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        regs = self._regs(org)
        if self.last_use is None:
            self.last_use = np.zeros(len(regs), dtype=int)
        self.clock += 1
        codes = world.action_codes
        B = self.reps
        cue_b, mask_b = np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0)
        if self.frozen:
            a = int(np.bincount(self.respond(org, cue_idx, cue_b, mask_b, world, rng=org.rng), minlength=4).argmax())
            r = bool(reward_fn(a))
            self.log.append((int(cue_idx), a, int(r), -3, 0))
            return a, r
        w, familiar = self.address(org, cue, mask, regs)
        if w < 0:                                               # every register committed and the cue is novel
            q = np.zeros(org.N)
            q[org.body.hidden] -= self.quench
            free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=q)
            a = int(np.bincount(decode(free[:, L], codes), minlength=4).argmax())
            r = bool(reward_fn(a))
            if r:
                self._archive(cue, mask, a, -1)
            self.log.append((int(cue_idx), a, int(r), -1, int(self.committed.sum())))
            return a, r
        self.last_use[w] = self.clock
        mu_extra = self.engage(org, regs, w)
        if familiar or not self.arbitrate or org.T is None:
            ctx = organ_off(org) if (familiar and self.arbitrate) else contextlib.nullcontext()
            with ctx:
                free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu_extra)
        else:                                                   # novel: the slow system proposes (w is fresh, silent) ...
            free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu_extra)
            th = np.angle(free[:, L])
            conf = float(np.abs(np.mean(np.exp(1j * (th[:, None, :] - codes[None, :, :])), axis=2)).max(axis=1).mean())
            if conf < self.tau_conf:                            # ... only when it is confident; otherwise explore
                with organ_off(org):                            # (dev probe 4: organ confidence on trained cues has
                    free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b,
                                       mu_extra=mu_extra)       #  median 0.96, on novel random cues 0.72-0.74)
                self.explored += 1
            else:
                self.proposed += 1
        a = int(np.bincount(decode(free[:, L], codes), minlength=4).argmax())
        r = bool(reward_fn(a))
        was_committed = bool(self.committed[w])
        if not was_committed:
            self.crm_key(org, free, regs[w], w)
            self.carved[w] = True
        if r:
            if not was_committed:
                self._archive(cue, mask, a, w)
                self.streak[w] += 1
                if self.streak[w] >= self.commit_streak:
                    self.committed[w] = True
                else:
                    with organ_off(org):
                        self.write(org, free, regs[w], cue_b, mask_b, codes[a], +1.0, mu_extra)
        else:
            if was_committed:                                    # an established rule failed: reconsolidation boundary
                self.archive = [e for e in self.archive
                                if not (e["reg"] == w and self._cue_cos(e["cue"], e["mask"], cue[0], mask[0]) >= self.theta_new)]
            self.committed[w] = False
            self.streak[w] = 0
            self.depress(org, regs[w], free)
        self.log.append((int(cue_idx), a, int(r), 0 if familiar else 1, int(self.committed.sum())))
        return a, r

    def _archive(self, cue, mask, a, w):
        self.archive.append({"cue": cue[0].copy(), "mask": mask[0].copy(), "action": int(a), "reg": int(w)})
        if len(self.archive) > self.n_arch:
            self.archive.pop(0)

    def observe(self, org, cue_idx, cue, mask, consequence, world):
        with organ_off(org):
            super().observe(org, cue_idx, cue, mask, consequence, world)

    # ---- read with exclusive arbitration -------------------------------------------------------------------
    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        codes = world.action_codes
        rng = org.rng if rng is None else rng
        cue_r = np.repeat(np.atleast_2d(cue), reps, axis=0)
        mask_r = np.repeat(np.atleast_2d(mask), reps, axis=0)
        if not self.arbitrate or self.committed is None:
            return decode(org.settle(cue_r, mask_r, rng=rng)[:, L], codes)
        regs = self._regs(org)
        carved = np.flatnonzero(self.carved)
        n = cue_r.shape[0]
        addr = np.full(n, -1)
        if carved.size:
            for i in range(n):
                m = np.array([self.key_match(org, cue_r[i:i + 1], mask_r[i:i + 1], regs[w]) for w in carved])
                if m.max() >= self.theta_new:
                    addr[i] = carved[int(m.argmax())]
        out = np.zeros(n, dtype=int)
        w0 = init_state(rng, n, org.N)                           # one draw for the whole batch: row-order independent
        for w in np.unique(addr):
            rows = np.flatnonzero(addr == w)
            if w >= 0:
                with organ_off(org):
                    fin, _ = langevin(w0[rows], org, rng, org.phys.query_steps, cue_r[rows], mask_r[rows],
                                      mu_extra=self.engage(org, regs, w))
            else:
                q = np.zeros(org.N)
                q[org.body.hidden] -= self.quench
                fin, _ = langevin(w0[rows], org, rng, org.phys.query_steps, cue_r[rows], mask_r[rows], mu_extra=q)
            out[rows] = decode(fin[:, L], codes)
        return out

    # ---- sleep: interleaved replay into the organ, pruning, cold commit -----------------------------------
    def slow_accuracy(self, org, codes):
        if not self.archive or org.T is None:
            return 0.0
        if len(self.archive) <= self.held:                     # protect ALL experience (dev probe 3: protecting only the
            sample = self.archive                              # oldest entries froze the organ on A and rejected B)
        else:
            idx = np.random.default_rng([778, len(self.archive)]).choice(len(self.archive), self.held, replace=False)
            sample = [self.archive[i] for i in sorted(idx)]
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
        by_reg = {}
        for e in self.archive:
            by_reg.setdefault(e["reg"], []).append(e)
        addrs = sorted(by_reg)
        for _ in range(self.s_replay):                          # balanced over the organism's own addresses (dev probe 4:
            bucket = by_reg[addrs[int(srng.integers(len(addrs)))]]   # uneven per-cue counts left an anti-generalizing
            e = bucket[int(srng.integers(len(bucket)))]         # residue; equal per-address weight restores cancellation)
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
        s.update({"archive": len(self.archive), "sleeps": len(self.sleep_log), "recycled": self.recycled,
                  "proposed": self.proposed, "explored": self.explored,
                  "sleep_accepted": int(sum(x[0] for x in self.sleep_log))})
        return s
