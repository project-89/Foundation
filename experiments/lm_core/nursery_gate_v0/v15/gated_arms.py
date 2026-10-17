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
