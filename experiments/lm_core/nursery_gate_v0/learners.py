"""The LEARNING slot. Every candidate sees the same episode: (noisy cue, mask, observed consequence).

Native candidates change only the organism's couplings via local statistics. The scaffold is a
digital learner, explicitly non-native, kept as a reference for what the task supports.
"""

from __future__ import annotations

import numpy as np

from organism import L, N_OSC, Organism, langevin, pair_observables, wrap

STEPS = 856  # 600 burn-in + 64 samples x stride 4, the seed's proven EP phase length


class EPShared:
    """Centered EP (coherence contrast) on ONE shared coupling matrix: the honest native arm.

    Delta K = eta * (<cos>_toward - <cos>_away) / (2 nu) - eta * decay * K   (F1 sign; symmetric)
    """
    name = "L-EP-shared"
    native = True

    def __init__(self, eta=0.05, nu=0.1, decay=0.01, reps=4, oracle=False, shuffle=False):
        self.eta, self.nu, self.decay, self.reps = eta, nu, decay, reps
        self.oracle, self.shuffle = oracle, shuffle

    def coupling(self, org: Organism, cue: int | None):
        return org.coupling_for(cue if self.oracle else None)

    def episode(self, org: Organism, cue_idx: int, cue, mask, consequence, world):
        if self.shuffle:  # control: consequence unrelated to the cue
            consequence = world.outcome_codes[org.rng.integers(len(world.outcome_codes))]
        K = self.coupling(org, cue_idx)
        B = self.reps
        cue_b, mask_b = np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0)
        tgt = np.repeat(consequence[None, :], B, axis=0)
        phys = org.phys
        theta0 = wrap(org.rng.standard_normal((B, N_OSC)))
        free, _ = langevin(theta0, K, org.rng, STEPS, phys, cue_b, mask_b)
        seed = int(org.rng.integers(2**63))  # common random numbers for the two nudged phases
        _, s_to = langevin(free, K, np.random.default_rng(seed), STEPS, phys, cue_b, mask_b,
                           tgt, +self.nu, phys.ep_burn_in, phys.ep_samples, phys.ep_stride)
        _, s_aw = langevin(free, K, np.random.default_rng(seed), STEPS, phys, cue_b, mask_b,
                           tgt, -self.nu, phys.ep_burn_in, phys.ep_samples, phys.ep_stride)
        contrast = (pair_observables(s_to) - pair_observables(s_aw)) / (2.0 * self.nu)
        K += self.eta * contrast - self.eta * self.decay * K
        np.clip(K, -phys.entry_cap, phys.entry_cap, out=K)
        np.fill_diagonal(K, 0.0)
        K[:] = 0.5 * (K + K.T)

    def respond(self, org: Organism, cue_idx, cue, mask, world, reps=1, rng=None):
        from organism import decode
        K = self.coupling(org, cue_idx)
        return decode(org.settle(cue, mask, K, reps=reps, rng=rng)[:, L], world.outcome_codes)


class EPOracle(EPShared):
    """DIAGNOSTIC ONLY: one coupling block per true cue identity (the seed's oracle addressing)."""
    name = "L-EP-oracle(diagnostic)"

    def __init__(self, **kw):
        super().__init__(oracle=True, **kw)


class EPShuffled(EPShared):
    name = "control:outcome-shuffled"

    def __init__(self, **kw):
        super().__init__(shuffle=True, **kw)


class Frozen(EPShared):
    name = "control:plasticity-frozen"

    def episode(self, *a, **k):
        return None


class Scaffold:
    """Digital online softmax classifier on (cos, sin) of the clamped cue sites. NOT native."""
    name = "L-scaffold(digital)"
    native = False

    def __init__(self, lr=0.2, n_out=4):
        self.W = np.zeros((n_out, 33))
        self.lr = lr

    @staticmethod
    def feats(cue, mask):
        c = np.where(mask, np.cos(cue), 0.0)
        s = np.where(mask, np.sin(cue), 0.0)
        return np.concatenate([c, s, np.ones((cue.shape[0], 1))], axis=1)

    def episode(self, org, cue_idx, cue, mask, consequence, world):
        y = int(np.argmin(np.abs(world.outcome_codes - consequence[None, :]).sum(axis=1)))
        x = self.feats(cue, mask)[0]
        z = self.W @ x
        p = np.exp(z - z.max()); p /= p.sum()
        p[y] -= 1.0
        self.W -= self.lr * np.outer(p, x)

    def respond(self, org, cue_idx, cue, mask, world, reps=1, rng=None):
        x = self.feats(np.repeat(cue, reps, 0), np.repeat(mask, reps, 0))
        return np.argmax(x @ self.W.T, axis=1)
