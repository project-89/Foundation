"""LEARNING slot for organism v0.5 (amplitude substrate). Episodes are unchanged.

EPAmp: centered-EP contrast on the amplitude-phase energy (organism.py). The coupling enters the energy
linearly, -1/2 Re sum C_kj conj(w_k) w_j, so the EP estimator is the contrast of the AMPLITUDE-WEIGHTED pair
moments M_kj = E[w_k conj(w_j)]:
    Delta C = eta (M_toward - M_away) / (2 nu) - eta * decay * C          (decay 0 by default in v0.5)
followed by project() (mask, Hermitian, cap). No engineered write or read gate: a quiet unit (small |w|) is
written weakly (its moments are small) and read weakly (its field on L is small).
Optional mismatch gate: write only when the organism's own free-phase answer differs from the observed
consequence (ContinualAssociationControls.lean mismatch_opens).
Formal status: the finite-ensemble EP identity (FiniteTempEP.finiteTempEP) covers any parameter that enters
the energy differentiably, and C does so linearly here. The continuum caveat of the 2026-09-22 review applies,
as for v0.2-v0.4. EP has not been formalized for the Stuart-Landau sector.
"""

from __future__ import annotations

import numpy as np

from organism import L, Organism, decode, init_state, langevin, pair_moments, project

STEPS = 856


class EPAmp:
    name = "EP-amp"
    native = True

    def __init__(self, eta=0.05, nu=1.0, decay=0.0, reps=4, mismatch=False, shuffle=False, frozen=False,
                 learn_io=False, eta_rf=0.0, reset=False, max_resets=3, commit=0.15, quench=4.0):
        self.eta, self.nu, self.decay, self.reps = eta, nu, decay, reps
        # MISMATCH RESET (adaptive-resonance search): on a wrong free-phase answer from a COMMITTED module (mean
        # |C| of its H-L bonds >= commit), that module is transiently quenched (mu -= quench for this episode)
        # and the organism re-settles, up to max_resets times; learning then writes whichever module engages.
        self.reset, self.max_resets, self.commit, self.quench = reset, max_resets, commit, quench
        self.eta_rf = eta_rf      # RECRUITMENT: Oja-normalized competitive Hebbian on P-H receptive fields
        self.learn_io = learn_io  # False: P-P and L-L bonds are not plastic (only bonds touching H learn)
        self.mismatch, self.shuffle, self.frozen = mismatch, shuffle, frozen
        self.log = []

    def episode(self, org: Organism, cue_idx: int, cue, mask, consequence, world):
        if self.frozen:
            return
        if self.shuffle:
            consequence = world.outcome_codes[org.rng.integers(len(world.outcome_codes))]
        B = self.reps
        cue_b, mask_b = np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0)
        tgt = np.repeat(consequence[None, :], B, axis=0)
        codes = world.outcome_codes
        truth = int(decode(np.exp(1j * consequence[None, :]), codes)[0])
        b = org.body
        modidx = b.module_index()
        mu_extra = np.zeros(org.N)
        resets = 0
        while True:
            free, _ = langevin(init_state(org.rng, B, org.N), org, org.rng, STEPS, cue_b, mask_b, mu_extra=mu_extra)
            pred = int(np.bincount(decode(free[:, L], codes), minlength=len(codes)).argmax())
            amps = np.abs(free[:, b.hidden]).reshape(B, b.modules, -1).mean(axis=(0, 2))
            win = int(np.argmax(amps))
            size = b.n_hidden // b.modules
            hm = slice(32 + win * size, 32 + (win + 1) * size)
            committed = float(np.abs(org.C[hm, L]).mean()) >= self.commit
            if not (self.reset and pred != truth and committed and resets < self.max_resets):
                break
            mu_extra[modidx == win] -= self.quench
            resets += 1
        seed = int(org.rng.integers(2**63))
        self.log.append((int(cue_idx), int(pred != truth), win, resets))
        if self.eta_rf:
            self.recruit(org, free, win)
        if self.mismatch and pred == truth:
            return
        phys = org.phys
        _, s_to = langevin(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, tgt, +self.nu,
                           phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=mu_extra)
        _, s_aw = langevin(free, org, np.random.default_rng(seed), STEPS, cue_b, mask_b, tgt, -self.nu,
                           phys.ep_burn_in, phys.ep_samples, phys.ep_stride, mu_extra=mu_extra)
        contrast = (pair_moments(s_to) - pair_moments(s_aw)) / (2.0 * self.nu)
        if not org.body.hermitian:
            contrast = np.real(contrast)
        C = org.C
        upd = self.eta * contrast - self.eta * self.decay * C
        if not self.learn_io:
            upd[0:16, 0:16] = 0.0
            upd[16:32, 16:32] = 0.0
        org.C = project(C + upd, org.mask, org.body.hermitian, phys.entry_cap)

    def recruit(self, org, free, win=None):
        """Competitive recruitment on P-H receptive fields, free (cue-clamped) phase: a Hebbian step
        dC_hp = eta_rf <w_h conj(w_p)> / <|w_p|^2>, then synaptic scaling: each hidden unit's P-H row is renormalized
        to the initial receptive-field norm (4 * init_ph). The step is activity-gated, so quiet units barely turn;
        with winner-take-all between modules, the engaged module's receptive fields rotate toward the cue it wins."""
        H = org.body.hidden
        wh, wp = free[:, H], free[:, 0:16]
        hebb = (wh.T @ np.conj(wp)) / free.shape[0]
        pp = np.mean(np.abs(wp) ** 2)
        C = org.C.copy()
        step = self.eta_rf * hebb / pp
        if win is not None:  # only the ENGAGED module consolidates (competitive learning; quiet modules untouched)
            size = org.body.n_hidden // org.body.modules
            keep = np.zeros((org.body.n_hidden, 1))
            keep[win * size:(win + 1) * size] = 1.0
            step = step * keep
        rows = C[H, 0:16] + step
        target = 4.0 * org.body.init_ph
        norms = np.linalg.norm(rows, axis=1, keepdims=True)
        moved = np.abs(step).sum(axis=1, keepdims=True) > 0
        rows = np.where(moved, rows * (target / np.maximum(norms, 1e-12)), rows)
        C[H, 0:16] = rows
        C[0:16, H] = np.conj(rows).T
        org.C = project(C, org.mask, org.body.hermitian, org.phys.entry_cap)

    def respond(self, org: Organism, cue_idx, cue, mask, world, reps=1, rng=None):
        return decode(org.settle(cue, mask, reps=reps, rng=rng)[:, L], world.outcome_codes)
