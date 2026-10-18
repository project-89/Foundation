"""d182 / d182b: V4 (gated_arms.DriveIndexHopTwinU3) with a different EP nudge in every register write toward an
ACTION code: the episode writes, the supersede and recall-fix loops, the reliable rewrite and the surprise grant all
call write__TwoSystemEP. Writes toward any other target keep the absolute nudge: observation writes clamp a
consequence pattern (chain phase A'), which the re-entrant hop puts back on the sensory layer, where the clamp fixes
the frame. The slow store's sleep replay is unchanged. Everything else is V4's, so training differs from V4 in every
register write; the read is V4's (the bit).
- RelNudgeV4 (d182): the phase-relative nudge (relnudge.langevin_rel). Removes shared-register interference but the
  first writes break a U(1) symmetry: single-cue registers reach 0.256 after 5 writes vs 0.364 (d182_alpha.py).
- RegRefV4 (d182b): the register-referenced nudge (relnudge.langevin_regref) on the register's first hidden unit: the
  target enters as a temporary coupling between that unit and the outputs along the code. A register's two hidden
  units keep a fixed relative phase across cues (keys carved from the same samples), so every cue's write lands on the
  same bond direction: single-cue growth 0.109 / 0.206 / 0.279 / 0.333 / 0.378 after 1-5 writes (absolute 0.104 /
  0.194 / 0.254 / 0.321 / 0.364) and a register shared by two cues grows the same (0.412 after 6 vs 0.271)."""
import functools
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from learner_v015 import STEPS, pair_moments, project, settle_gated  # noqa: E402
from gated_arms import DriveIndexHopTwinU3  # noqa: E402
from relnudge import settle_gated_rel, settle_gated_regref  # noqa: E402


class _NudgeV4(DriveIndexHopTwinU3):
    COUNTER = 'rel_writes'

    def _action_settle(self, units):
        raise NotImplementedError

    def write__TwoSystemEP(self, org, free, units, cue_b, mask_b, target, s, mu_extra):
        codes = getattr(self, '_codes', None)
        is_action = codes is not None and any(np.allclose(target, c) for c in np.asarray(codes))
        settle = self._action_settle(units) if is_action else settle_gated
        if is_action:
            setattr(self, self.COUNTER, getattr(self, self.COUNTER, 0) + 1)
        phys = org.phys
        tgt = np.repeat(target[None, :], cue_b.shape[0], axis=0)
        seed = int(org.rng.integers(2 ** 63))
        _, s_to = settle(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, tgt, +self.nu, phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=mu_extra)
        _, s_aw = settle(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, tgt, -self.nu, phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=mu_extra)
        contrast = (pair_moments(s_to) - pair_moments(s_aw)) / (2.0 * self.nu)
        W = np.zeros((org.N, org.N), dtype=bool)
        W[np.ix_(units, np.arange(0, 32))] = True
        W[np.ix_(np.arange(0, 32), units)] = True
        W[np.ix_(units, units)] = True
        org.C = project(np.where(W, org.C + s * self.eta * contrast, org.C), org.mask, org.body.hermitian, phys.entry_cap)


class RelNudgeV4(_NudgeV4):
    def _action_settle(self, units):
        return settle_gated_rel


class RegRefV4(_NudgeV4):
    def _action_settle(self, units):
        return functools.partial(settle_gated_regref, ref_units=np.atleast_1d(units)[:1])
