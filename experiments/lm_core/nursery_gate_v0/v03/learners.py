"""LEARNING slot for organism v0.3. Every candidate sees the same episode as v0.2:
(noisy cue, mask, observed consequence), never an answer label for an action.

EP-shared (native), generalised to Hermitian couplings and hidden oscillators:
    Delta C = eta * (M_toward - M_away) / (2 nu) - eta * decay * C,     M_kj = E[z_k conj(z_j)]
then projected back to a legal coupling (structural mask, Hermitian / real, zero diagonal, |C_kj| <= cap).
For a REAL body the update keeps Re(M), which is exactly the v0.2 rule (F1 sign). For a Hermitian body the
complex contrast is the EP gradient of both bond magnitude and bond phase offset: with
H_pair = -Re(C_kj conj(z_k) z_j), -dH/dRe C_kj = Re(conj(z_k) z_j) and -dH/dIm C_kj = -Im(conj(z_k) z_j),
so (Delta Re, Delta Im) is the contrast of conj(conj(z_k) z_j) = z_k conj(z_j). Hidden oscillators are free in
all three phases, as in a Boltzmann machine with hidden units.
"""

from __future__ import annotations

import numpy as np

from organism import L, Organism, decode, langevin, pair_moments, project, wrap

STEPS = 856  # 600 burn-in + 64 samples x stride 4, inherited from v0.2


class EPShared:
    name = "EP-shared"
    native = True

    def __init__(self, eta=0.05, nu=0.1, decay=0.01, reps=4, shuffle=False, frozen=False):
        self.eta, self.nu, self.decay, self.reps = eta, nu, decay, reps
        self.shuffle, self.frozen = shuffle, frozen

    def episode(self, org: Organism, cue_idx: int, cue, mask, consequence, world):
        if self.frozen:
            return
        if self.shuffle:  # control: consequence unrelated to the cue
            consequence = world.outcome_codes[org.rng.integers(len(world.outcome_codes))]
        B, phys, C = self.reps, org.phys, org.C
        cue_b, mask_b = np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0)
        tgt = np.repeat(consequence[None, :], B, axis=0)
        theta0 = wrap(org.rng.standard_normal((B, org.N)))
        free, _ = langevin(theta0, C, org.rng, STEPS, phys, cue_b, mask_b)
        seed = int(org.rng.integers(2**63))  # common random numbers for the two nudged phases
        _, s_to = langevin(free, C, np.random.default_rng(seed), STEPS, phys, cue_b, mask_b,
                           tgt, +self.nu, phys.ep_burn_in, phys.ep_samples, phys.ep_stride)
        _, s_aw = langevin(free, C, np.random.default_rng(seed), STEPS, phys, cue_b, mask_b,
                           tgt, -self.nu, phys.ep_burn_in, phys.ep_samples, phys.ep_stride)
        contrast = (pair_moments(s_to) - pair_moments(s_aw)) / (2.0 * self.nu)
        if not org.body.hermitian:
            contrast = np.real(contrast)
        org.C = project(C + self.eta * contrast - self.eta * self.decay * C, org.mask,
                        org.body.hermitian, phys.entry_cap)

    def respond(self, org: Organism, cue_idx, cue, mask, world, reps=1, rng=None):
        return decode(org.settle(cue, mask, reps=reps, rng=rng)[:, L], world.outcome_codes)
