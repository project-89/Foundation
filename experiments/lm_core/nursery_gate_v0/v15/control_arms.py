"""d177c: a neutral trajectory perturbation, to size the capacity suite's sensitivity to any change in training.

d176/d177's floor writes change the training trajectory at one episode (capacity 103: episode 887, 105: episode 1190;
DESIGN.md 8.7), and capacity then falls 0.04-0.10. This control perturbs V4 (gated_arms.DriveIndexHopTwinU3) as
neutrally as possible: one extra draw from the organism's noise stream when the learner's clock reaches JOLT_AT. Nothing
is written; every later settle draws different noise. The spread of its capacity scores against V4's is the suite's
trajectory sensitivity.

d179n: noise replicates. The same jolt at the first training episode, drawing NOISE_K numbers: the world, the cue order
and the presentations are unchanged (their streams are the suite's own), and every settle of training draws different
organism noise. Replicates k = 1, 2 of V4 and of d178 (commit_arms.PhysCommitSupU3), with the original runs as k = 0,
give three noise realizations per arm and seed. Also for d182b (relnudge_arms.RegRefV4), d186
(alloc_arms.StreakProtectV4) and d187b (alloc_arms.TopUpWeakestRecycleU3)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gated_arms import DriveIndexHopTwinU3  # noqa: E402
from commit_arms import PhysCommitSupU3  # noqa: E402
from relnudge_arms import RegRefV4  # noqa: E402
from alloc_arms import StreakProtectV4, TopUpWeakestRecycleU3  # noqa: E402


class DriveIndexHopJoltU3(DriveIndexHopTwinU3):
    """V4 with one extra org.rng draw at clock JOLT_AT (once)."""
    JOLT_AT = 900

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        if not getattr(self, '_jolted', False) and int(getattr(self, 'clock', 0) or 0) >= self.JOLT_AT:
            org.rng.random()
            self._jolted = True
        return DriveIndexHopTwinU3.episode(self, org, cue_idx, cue, mask, world, reward_fn)


class NoiseReplicaMixin:
    """NOISE_K extra org.rng draws before the first training episode (once)."""
    NOISE_K = 1

    def episode(self, org, cue_idx, cue, mask, world, reward_fn):
        if not getattr(self, '_noise_drawn', False):
            org.rng.random(self.NOISE_K)
            self._noise_drawn = True
        return super().episode(org, cue_idx, cue, mask, world, reward_fn)


class DriveIndexHopNoise1U3(NoiseReplicaMixin, DriveIndexHopTwinU3):
    NOISE_K = 1


class DriveIndexHopNoise2U3(NoiseReplicaMixin, DriveIndexHopTwinU3):
    NOISE_K = 2


class PhysCommitSupNoise1U3(NoiseReplicaMixin, PhysCommitSupU3):
    NOISE_K = 1


class PhysCommitSupNoise2U3(NoiseReplicaMixin, PhysCommitSupU3):
    NOISE_K = 2


class RegRefNoise1V4(NoiseReplicaMixin, RegRefV4):
    NOISE_K = 1


class RegRefNoise2V4(NoiseReplicaMixin, RegRefV4):
    NOISE_K = 2


class StreakProtectNoise1V4(NoiseReplicaMixin, StreakProtectV4):
    NOISE_K = 1


class StreakProtectNoise2V4(NoiseReplicaMixin, StreakProtectV4):
    NOISE_K = 2


class TopUpWeakestRecycleNoise1U3(NoiseReplicaMixin, TopUpWeakestRecycleU3):
    NOISE_K = 1


class TopUpWeakestRecycleNoise2U3(NoiseReplicaMixin, TopUpWeakestRecycleU3):
    NOISE_K = 2
