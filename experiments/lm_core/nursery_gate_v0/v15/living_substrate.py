"""Living substrate: the W1 organism run continuously, never reset between inputs.

The physics is w1.organism_w1.langevin's, step for step: Landau site potential (mu, g, s), Hermitian pair coupling C,
inhibition between modules (lam), the optional triadic organ T, and thermal noise sqrt(2 T dt). A continuous run only
carries the state across calls; an input is the organism's clamp drive on P held for a finite number of steps, and
releasing it leaves the sensory units free. The one optional departure is a detuning omega (dw_k += i omega_k w_k):
it makes the dynamics non-gradient, so there is no Gibbs law and EP's justification does not carry over. Off unless set.
"""

from __future__ import annotations

import math
import os
import sys
from dataclasses import dataclass

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from w1 import organism_w1 as ow  # noqa: E402
from w1.organism_w1 import L, P, Organism, init_state, langevin  # noqa: E402


def detuned_langevin(w0, org, rng, steps, omega, cue=None, cue_mask=None, target=None, nudge=0.0, record_every=0,
                     mu_extra=None):
    """w1.organism_w1.langevin plus i*omega*w in the drift; with omega = 0 it reproduces langevin bit for bit."""
    b, phys, C = org.body, org.phys, org.C
    mu, g, s = ow.v05.mu_g_vectors(b)
    if mu_extra is not None:
        mu = mu + mu_extra
    modidx = b.module_index()
    onehot = np.stack([(modidx == m).astype(float) for m in range(b.modules)], axis=1)
    w = np.array(w0, dtype=np.complex128, copy=True)
    B, N = w.shape
    scale = math.sqrt(2.0 * phys.T * phys.dt)
    drive = np.zeros((B, N), dtype=np.complex128)
    if cue is not None:
        drive[:, P] = phys.clamp_strength * np.where(cue_mask, np.exp(1j * cue), 0.0)
    if target is not None and nudge != 0.0:
        drive[:, L] = (nudge / 16.0) * np.exp(1j * target)
    out = []
    for step in range(1, steps + 1):
        f = ow.fast_drift(w, C, mu, g, s, b.lam, onehot) + drive + 1j * omega * w
        if org.T is not None:
            dL, dP = ow.triad_drift(w, org.T)
            f[:, L] += dL
            f[:, P] += dP
        w = w + phys.dt * f + scale * (rng.standard_normal((B, N)) + 1j * rng.standard_normal((B, N)))
        a = np.abs(w)
        over = a > phys.amp_max
        if over.any():
            w = np.where(over, w * (phys.amp_max / np.maximum(a, 1e-300)), w)
        if record_every and step % record_every == 0:
            out.append(w.copy())
    return w, (np.asarray(out) if out else np.empty((0, B, N), dtype=np.complex128))


@dataclass
class LivingSubstrate:
    organism: Organism
    w: np.ndarray                      # (B, N) the current state of B independent copies
    omega: np.ndarray | None = None    # (N,) detuning; None = the organism's own gradient dynamics

    @staticmethod
    def start(organism: Organism, batch: int = 1, rng=None, omega=None) -> "LivingSubstrate":
        return LivingSubstrate(organism, init_state(organism.rng if rng is None else rng, batch, organism.N), omega)

    def run(self, steps: int, cue=None, cue_mask=None, target=None, nudge=0.0, mu_extra=None, rng=None,
            record_every: int = 0) -> np.ndarray:
        """Advance `steps` steps from the current state. cue/cue_mask (B, 16): the clamp drive on P for exactly these
        steps (an input); target/nudge: the EP drive on L. Returns the states recorded every record_every steps."""
        org = self.organism
        rng = org.rng if rng is None else rng
        if steps <= 0:
            return np.empty((0,) + self.w.shape, dtype=np.complex128)
        if self.omega is None:
            self.w, rec = langevin(self.w, org, rng, steps, cue, cue_mask, target, nudge, burn_in=0,
                                   samples=int(bool(record_every)), stride=record_every or 1, mu_extra=mu_extra)
        else:
            self.w, rec = detuned_langevin(self.w, org, rng, steps, self.omega, cue, cue_mask, target, nudge,
                                           record_every, mu_extra)
        return rec

    def reset(self, rng=None):
        """A fresh random state (the control that removes all history)."""
        self.w = init_state(self.organism.rng if rng is None else rng, self.w.shape[0], self.organism.N)


def features(w: np.ndarray, units=slice(None), kind: str = "both", ref: str = "P") -> np.ndarray:
    """Global-phase-invariant features of states w (B, N) on `units`: amplitudes ("amp"), unit phasors relative to a
    reference mean field ("phase"), or amplitudes plus relative phasors ("both"). ref "P": the sensory mean field;
    "own": the mean field of `units` themselves (so a readout of H does not depend on the sensory state). The reference
    turns with any global rotation, so every feature is U(1) invariant."""
    ref = w[:, P].sum(axis=1, keepdims=True) if ref == "P" else w[:, units].sum(axis=1, keepdims=True)
    ref = ref / np.maximum(np.abs(ref), 1e-12)
    rel = (w * np.conj(ref))[:, units]
    amp = np.abs(w[:, units])
    if kind == "amp":
        return amp
    if kind == "phase":
        u = rel / np.maximum(np.abs(rel), 1e-12)
        return np.concatenate([u.real, u.imag], axis=1)
    return np.concatenate([amp, rel.real, rel.imag], axis=1)
