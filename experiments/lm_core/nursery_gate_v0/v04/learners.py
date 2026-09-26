"""LEARNING slot for organism v0.4. Episodes are unchanged: (noisy cue, mask, observed consequence), never an
answer label for an action.

EPShared   v0.3's native learner, unchanged: centered-EP contrast of E[z z^H] on every bond the body allows.

GatedEP    v0.4's native learner: the same EP contrast, written only through a WRITE GATE, following the
           mechanisms harvested from the last month (docs/reviews/mechanism_harvest_2026-09-26):
  ADDRESS  the organism picks ONE hidden module per episode from its own physics: the module whose members
           receive the best-matched sensory field in the free (cue-clamped) phase,
               score_m = mean_{k in m, chains} |sum_{i in P} C_ki z_i| / (||C_k,P|| + eps).
           This is normalized competitive selection: a random receptive field first, then reinforced by the
           module's own learning. (Retention needs a segregated write direction: RetentionPlasticity.lean
           segregated_escape; ContinualAssociationControls.lean B_preserves_A_fresh_law.)
  MISMATCH the write happens only if the organism's own answer in the free phase (MOUTH decode, majority over
           chains) differs from the observed consequence (mismatch_opens / matched_success_no_permission).
  SCOPE    only bonds between the addressed module and P, L or itself are written. The weight decay is scoped
           the same way. Shared P-P, L-L and other-module bonds are never touched.
  CLR      optional recruitment channel on the same scoped bonds: the per-bond Coherence Learning Rule on
           bond magnitudes (CLR.lean clrDrift_eq_neg_grad_vonMisesPotential). The bond's effective alignment
           c = <cos(theta_j - theta_i + arg C_ij)> is taken over the consequence-nudged samples, and
               |C| <- |C| + eta_c (c R0(|C|) - 2|C|/r),   with the phase offset arg C unchanged.
           For a real bond this is exactly the CLR per-bond law. For a Hermitian bond it is the same law on
           the bond's own energy -|C| cos(theta_j - theta_i + arg C) (a declared, gauge-covariant extension).
  ADDRESS MODES  "native" (above); "oracle_segregated" (DIAGNOSTIC ONLY: cue // 3, so A uses modules 0-1 and
           B uses 2-3, giving the ceiling of perfect addressing); "none" (all hidden modules, i.e. no address).
"""

from __future__ import annotations

import numpy as np

from organism import L, P, Organism, decode, langevin, pair_moments, project, wrap

STEPS = 856  # 600 burn-in + 64 samples x stride 4, inherited


def r0(K: np.ndarray) -> np.ndarray:
    """R0(K) = I1(K)/I0(K) by power series (K <= 6 in this organism; 40 terms is far past convergence)."""
    K = np.asarray(K, dtype=np.float64)
    x = (K / 2.0) ** 2
    term0 = np.ones_like(K)
    term1 = K / 2.0
    s0, s1 = term0.copy(), term1.copy()
    for k in range(1, 40):
        term0 = term0 * x / (k * k)
        term1 = term1 * x / (k * (k + 1))
        s0 += term0
        s1 += term1
    return s1 / s0


class EPShared:
    name = "EP-shared"
    native = True

    def __init__(self, eta=0.05, nu=0.1, decay=0.01, reps=4, shuffle=False, frozen=False):
        self.eta, self.nu, self.decay, self.reps = eta, nu, decay, reps
        self.shuffle, self.frozen = shuffle, frozen
        self.log = []

    def _phases(self, org, cue, mask, consequence):
        B, phys, C = self.reps, org.phys, org.C
        cue_b, mask_b = np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0)
        tgt = np.repeat(consequence[None, :], B, axis=0)
        theta0 = wrap(org.rng.standard_normal((B, org.N)))
        free, _ = langevin(theta0, C, org.rng, STEPS, phys, cue_b, mask_b)
        seed = int(org.rng.integers(2**63))  # common random numbers for the two nudged phases
        return free, cue_b, mask_b, tgt, seed

    def _nudged(self, org, free, cue_b, mask_b, tgt, seed):
        phys, C = org.phys, org.C
        _, s_to = langevin(free, C, np.random.default_rng(seed), STEPS, phys, cue_b, mask_b,
                           tgt, +self.nu, phys.ep_burn_in, phys.ep_samples, phys.ep_stride)
        _, s_aw = langevin(free, C, np.random.default_rng(seed), STEPS, phys, cue_b, mask_b,
                           tgt, -self.nu, phys.ep_burn_in, phys.ep_samples, phys.ep_stride)
        return s_to, s_aw

    def contrast(self, org, s_to, s_aw):
        c = (pair_moments(s_to) - pair_moments(s_aw)) / (2.0 * self.nu)
        return c if org.body.hermitian else np.real(c)

    def episode(self, org: Organism, cue_idx: int, cue, mask, consequence, world):
        if self.frozen:
            return
        if self.shuffle:  # control: consequence unrelated to the cue
            consequence = world.outcome_codes[org.rng.integers(len(world.outcome_codes))]
        free, cue_b, mask_b, tgt, seed = self._phases(org, cue, mask, consequence)
        s_to, s_aw = self._nudged(org, free, cue_b, mask_b, tgt, seed)
        C = org.C
        org.C = project(C + self.eta * self.contrast(org, s_to, s_aw) - self.eta * self.decay * C, org.mask,
                        org.body.hermitian, org.phys.entry_cap)

    def respond(self, org: Organism, cue_idx, cue, mask, world, reps=1, rng=None):
        return decode(org.settle(cue, mask, reps=reps, rng=rng)[:, L], world.outcome_codes)


class GatedEP(EPShared):
    name = "EP-gated"

    def __init__(self, address="native", mismatch=True, clr=False, eta_clr=0.02, r_clr=6.0, write_ll=False, **kw):
        super().__init__(**kw)
        self.address, self.mismatch, self.clr, self.write_ll = address, mismatch, clr, write_ll
        self.eta_clr, self.r_clr = eta_clr, r_clr

    @staticmethod
    def modules(org):
        b = org.body
        size = b.n_hidden // b.modules
        return [np.arange(32 + m * size, 32 + (m + 1) * size) for m in range(b.modules)]

    def pick_module(self, org, free, cue_idx):
        mods = self.modules(org)
        if self.address == "oracle_segregated":
            return int(cue_idx // 3) % len(mods)
        z = np.exp(1j * free)
        H = org.body.hidden
        F = np.abs(z[:, P] @ org.C[H, P].T)                        # (chains, n_hidden) field from P
        norm = np.linalg.norm(org.C[H, P], axis=1) + 1e-12
        s = (F / norm).mean(axis=0)
        return int(np.argmax([s[m - 32].mean() for m in mods]))

    def write_mask(self, org, m):
        mods = self.modules(org)
        W = np.zeros_like(org.mask)
        if self.address == "none":
            hid = np.concatenate(mods)
        else:
            hid = mods[m]
        for grp in (np.arange(0, 16), np.arange(16, 32), hid):
            W[np.ix_(hid, grp)] = True
            W[np.ix_(grp, hid)] = True
        if self.write_ll:  # outcome codes are shared by every task, so the L-L attractor store is written by all
            W[16:32, 16:32] = True
        return W & org.mask

    def clr_step(self, org, s_to, W):
        z = np.exp(1j * s_to.reshape(-1, org.N))
        M = (np.conj(z).T @ z) / z.shape[0]                         # M_ij = E[conj(z_i) z_j]
        C = org.C
        K = np.abs(C)
        unit = np.where(K > 1e-12, C / np.maximum(K, 1e-300), 0.0)
        align = np.real(M * unit)                                    # E[cos(theta_j - theta_i + arg C_ij)]
        dK = self.eta_clr * (align * r0(K) - 2.0 * K / self.r_clr)
        dK = np.where(W & (K > 1e-12), dK, 0.0)
        dK = 0.5 * (dK + dK.T)
        return C + dK * unit

    def episode(self, org: Organism, cue_idx: int, cue, mask, consequence, world):
        if self.frozen:
            return
        if self.shuffle:
            consequence = world.outcome_codes[org.rng.integers(len(world.outcome_codes))]
        free, cue_b, mask_b, tgt, seed = self._phases(org, cue, mask, consequence)
        m = self.pick_module(org, free, cue_idx)
        codes = world.outcome_codes
        guess = decode(free[:, L], codes)
        pred = int(np.bincount(guess, minlength=len(codes)).argmax())
        truth = int(decode(consequence[None, :], codes)[0])
        wrote = (pred != truth) or not self.mismatch
        self.log.append((int(cue_idx), m, int(wrote)))
        if not wrote:
            return
        s_to, s_aw = self._nudged(org, free, cue_b, mask_b, tgt, seed)
        W = self.write_mask(org, m)
        C = org.C
        C_new = np.where(W, C + self.eta * self.contrast(org, s_to, s_aw) - self.eta * self.decay * C, C)
        if self.clr:
            org.C = C_new
            C_new = self.clr_step(org, s_to, W)
        org.C = project(C_new, org.mask, org.body.hermitian, org.phys.entry_cap)
