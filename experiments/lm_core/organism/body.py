"""The body: Stuart-Landau oscillators on a Hermitian coupling matrix C (flattened from v15's w1/organism_w1.py and
v05/organism.py, only what the organism uses).

Units, in this order: the sensory layer P (width sites), the output layer L ("the mouth", width sites), then R memory
registers of UNITS hidden oscillators each. Every unit is a complex amplitude w_k with the Landau drift
    (mu_k + g_k |w_k|^2 - s_k |w_k|^4) w_k + sum_j C_kj w_j + drive_k
P and L are supercritical (mu 1, g -1, s 0: amplitude about 1, always engaged); hidden units are bistable (mu -0.2,
g 1, s 1: quiet unless driven). The mask allows P <-> H, L <-> H and bonds inside a register; it forbids P <-> L and
hidden bonds across registers. At birth only the P <-> H "keys" are nonzero (random, std INIT_PH).
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

UNITS = 2               # hidden oscillators per register (the W1 body: 32 hidden units in 16 modules)
MU_IO = 1.0             # P and L excitability: supercritical, always engaged
MU_H = -0.2             # hidden excitability: quiet unless driven
G_H = 1.0               # hidden quartic (> 0 with S6_H > 0: subcritical, bistable)
S6_H = 1.0              # hidden sextic saturation
INIT_PH = 0.3           # std of the random P <-> H couplings at birth (the keys); every other bond starts at 0
DT = 0.01               # Euler-Maruyama step
TEMP = 0.05             # temperature: noise sqrt(2 TEMP DT) per step and component
CLAMP = 6.0             # strength of the cue clamp on P
ENTRY_CAP = 6.0         # |C_ij| cap applied by every projection
AMP_MAX = 6.0           # numerical guard: |w| is clipped here (never reached in normal operation)


@dataclass
class Body:
    """The grown body: its size, its couplings C (the long-term memory), the coupling mask and the dynamics' rng."""
    width: int
    registers: int
    C: np.ndarray
    mask: np.ndarray
    rng: np.random.Generator

    @property
    def N(self) -> int:
        return 2 * self.width + UNITS * self.registers

    @staticmethod
    def grow(width: int, registers: int, structure_seed, rng_seed) -> "Body":
        """v05.build_structure on the W1 body (direct_pl False, hermitian, init_scale 0, intra_init 0), then the
        dynamics' generator: Organism.grow(Body(...), structure_seed, rng_seed, triad=False)."""
        rng = np.random.default_rng(structure_seed)
        vis = 2 * width
        N = vis + UNITS * registers
        P, L, H = slice(0, width), slice(width, vis), slice(vis, N)
        mask = np.ones((N, N), dtype=bool)
        np.fill_diagonal(mask, False)
        mod = np.arange(UNITS * registers) // UNITS
        mask[H, H] &= mod[:, None] == mod[None, :]           # no hidden bonds across registers
        mask[P, L] = False
        mask[L, P] = False
        re = rng.standard_normal((N, N))
        im = rng.standard_normal((N, N))
        U = (re + 1j * im) / math.sqrt(2.0)
        U = np.triu(U, 1)
        U = U + np.conj(U.T)
        scale = np.zeros((N, N))
        touch = np.zeros((N, N), dtype=bool)
        touch[H, :] = True
        touch[:, H] = True
        scale[P, H] = INIT_PH
        scale[H, P] = INIT_PH
        C = np.where(mask & touch, scale * U, 0.0).astype(np.complex128)
        return Body(width=width, registers=registers, C=C, mask=mask, rng=np.random.default_rng(rng_seed))

    def mu_g_s(self):
        """Per-unit Landau coefficients (v05.mu_g_vectors)."""
        n, vis = self.N, 2 * self.width
        mu, g, s = np.full(n, MU_IO), np.full(n, -1.0), np.zeros(n)
        mu[vis:], g[vis:], s[vis:] = MU_H, G_H, S6_H
        return mu, g, s


def init_state(rng, B, N):
    """Random start: unit-scale complex Gaussian."""
    return 0.5 * (rng.standard_normal((B, N)) + 1j * rng.standard_normal((B, N)))


def project(C, mask, cap=ENTRY_CAP):
    """Masked, Hermitian, |C_ij| <= cap, zero diagonal (v05.project, hermitian)."""
    C = np.where(mask, C, 0.0)
    C = 0.5 * (C + np.conj(C.T))
    mag = np.abs(C)
    over = mag > cap
    if np.any(over):
        C = np.where(over, C * (cap / np.maximum(mag, 1e-300)), C)
    np.fill_diagonal(C, 0.0)
    return C


def project_rows(C, idx, mask, cap=ENTRY_CAP):
    """project() on the rows and columns idx of C, in place (v15 physical_filing.project_rows, hermitian). When only
    those entries changed since C was last projected this equals project() on the whole matrix, except that a
    previously capped entry is not re-capped (a last-bit difference)."""
    idx = np.asarray(idx)
    row = np.where(mask[idx, :], C[idx, :], 0.0)
    col = np.where(mask[:, idx], C[:, idx], 0.0)
    new = 0.5 * (row + np.conj(col.T))
    mag = np.abs(new)
    over = mag > cap
    if np.any(over):
        new = np.where(over, new * (cap / np.maximum(mag, 1e-300)), new)
    C[idx, :] = new
    C[:, idx] = np.conj(new.T)
    C[idx, idx] = 0.0


def decode(w_L, codes):
    """MOUTH: the best-matching action code from the output PHASES, global-phase invariant."""
    th = np.angle(w_L)
    scores = np.abs(np.mean(np.exp(1j * (th[:, None, :] - codes[None, :, :])), axis=2))
    return np.argmax(scores, axis=1)


def pair_moments(samples, units):
    """M_kj = E[w_k conj(w_j)] over the recorded samples, on `units` only (zero diagonal)."""
    w = samples.reshape(-1, samples.shape[-1])[:, units]
    M = (w.T @ np.conj(w)) / w.shape[0]
    np.fill_diagonal(M, 0.0)
    return M
