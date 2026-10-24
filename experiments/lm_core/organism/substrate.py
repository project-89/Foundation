"""The living substrate (v15 living_substrate.FastSubstrate with the compiled kernel, as the organism uses it): one
continuous trajectory of the body, never reset between inputs. An input is the clamp drive on P held for a number of
steps; releasing it leaves the sensory units free.

Inhibition between registers is LIT-ONLY (DESIGN 11.51): unit k of register m decays at
2 LAM_STAR sum_{m' != m} max(A_m' - THETA_LIT, 0), A a register's power, integrated exactly over each step. With
ffi_gain > 0 every hidden unit also decays at ffi_gain x the summed register drive from the senses above ffi_floor
(feedforward inhibition, DESIGN 11.58). While `field` is set (the EP windows) the inhibition is held at it, so the
dynamics are a gradient flow with fixed couplings and EP stays exact (11.15).
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from . import kernel
from .body import Body

LAM_STAR = 4.0                 # d238 (11.20): the derived inhibition strength (dt * kappa_loser 0.42 <= 0.5)
THETA_LIT = 2 * 0.526 ** 2     # a register's power at the bistable threshold amplitude (both units at 0.526)


@dataclass
class Substrate:
    body: Body
    w: np.ndarray                      # (1, N) the current state
    active: np.ndarray | None = None   # the registers simulated (None = all); the others are silent
    lh_scale: float = 1.0              # the L <-> H couplings scaled (encoding mode)
    field: np.ndarray | None = None    # a frozen inhibition field (the EP windows); None = computed every step
    ffi_gain: float = 0.0              # feedforward inhibition gain (0 = off)
    ffi_floor: float = 0.4             # ... and the drive floor it counts from
    lam_rect: float = LAM_STAR
    theta: float = THETA_LIT

    def run(self, steps: int, cue=None, cue_mask=None, target=None, nudge=0.0, mu_extra=None, rng=None,
            record_every: int = 0, clamp=None) -> np.ndarray:
        """Advance `steps` steps from the current state (rng None: the body's generator). Returns the states recorded
        every record_every steps."""
        return kernel.run(self, steps, cue, cue_mask, target, nudge, mu_extra, rng, record_every, clamp)

    def _geometry(self):
        b = self.body
        return 2 * b.width, b.registers, (b.N - 2 * b.width) // b.registers

    def inh_field(self, w):
        """The lit-only inhibition the kernel applies to every hidden unit at state w, shape (B, hidden)."""
        v, R, size = self._geometry()
        A = np.real(w[:, v:] * np.conj(w[:, v:])).reshape(w.shape[0], R, size).sum(axis=2)
        fA = np.maximum(A - self.theta, 0.0)
        return np.repeat(2.0 * self.lam_rect * (fA.sum(axis=1, keepdims=True) - fA), size, axis=1)

    def ffi_field(self, w):
        """The feedforward inhibition the kernel applies to every hidden unit at state w: ffi_gain x the sum over
        registers of (the register's key match against the sensory state - ffi_floor)+, shape (B, hidden)."""
        v, R, size = self._geometry()
        p = self.body.width
        K = self.body.C[v:, :p]
        wp = w[:, :p]
        cur = np.abs(wp @ K.T) / (np.linalg.norm(K, axis=1)[None, :] * np.linalg.norm(wp, axis=1, keepdims=True)
                                  + 1e-12)
        M = cur.reshape(w.shape[0], R, size).mean(axis=2)
        tot = np.maximum(M - self.ffi_floor, 0.0).sum(axis=1, keepdims=True)
        return np.repeat(self.ffi_gain * tot, R * size, axis=1)
