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


class PhysAddrPhysReadU3(PhysReadTwinU3L2, PhysAddrU3):
    """Both moves: physical addressing in training (PhysAddrU3) and the free physical read (PhysReadTwinU3L2)."""
