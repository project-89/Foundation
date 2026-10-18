"""d177c: a neutral trajectory perturbation, to size the capacity suite's sensitivity to any change in training.

d176/d177's floor writes change the training trajectory at one episode (capacity 103: episode 887, 105: episode 1190;
DESIGN.md 8.7), and capacity then falls 0.04-0.10. This control perturbs V4 (gated_arms.DriveIndexHopTwinU3) as
neutrally as possible: one extra draw from the organism's noise stream when the learner's clock reaches JOLT_AT. Nothing
is written; every later settle draws different noise. The spread of its capacity scores against V4's is the suite's
trajectory sensitivity."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gated_arms import DriveIndexHopTwinU3  # noqa: E402


class DriveIndexHopJoltU3(DriveIndexHopTwinU3):
    """V4 with one extra org.rng draw at clock JOLT_AT (once)."""
    JOLT_AT = 900

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        if not getattr(self, '_jolted', False) and int(getattr(self, 'clock', 0) or 0) >= self.JOLT_AT:
            org.rng.random()
            self._jolted = True
        return DriveIndexHopTwinU3.episode(self, org, cue_idx, cue, mask, world, reward_fn)
