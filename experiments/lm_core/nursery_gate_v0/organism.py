"""Nursery organism v0: one versioned oscillator organism grown against the Growth Gate.

Organs in this milestone (see README.md for contracts):
  BODY      32 phase oscillators (16 sensory P, 16 output L), overdamped Langevin on the
            Foundation Kuramoto energy H = -sum_{i<j} K_ij cos(theta_i - theta_j).
  EAR       soft Zeeman clamp of the sensory oscillators to a (noisy, partially masked) cue.
  MOUTH     phase-code readout of the output oscillators (codebook match, as the seed).
  RETENTION the coupling state itself, checkpointed as exact bytes (kill and restart safe).
  LEARNING  a swappable learner object (learners.py); this module only exposes the physics.

Operating point is inherited unchanged from the one native learner that worked
(nursery_ep_associative_commit_v1 / V4 freeze): dt 0.01, beta 20, clamp 6, cap 6,
856-step EP phases (600 burn-in, 64 samples, stride 4), 800-step queries.
"""

from __future__ import annotations

import base64
import hashlib
import json
import math
from dataclasses import dataclass, field

import numpy as np

N_OSC = 32
P = slice(0, 16)          # sensory (EAR) oscillators
L = slice(16, 32)         # output (MOUTH) oscillators
VERSION = "nursery-organism-v0.2"


@dataclass(frozen=True)
class Physics:
    dt: float = 0.01
    beta: float = 20.0
    clamp_strength: float = 6.0
    entry_cap: float = 6.0
    ep_burn_in: int = 600
    ep_samples: int = 64
    ep_stride: int = 4
    query_steps: int = 800


def wrap(x: np.ndarray) -> np.ndarray:
    return (x + np.pi) % (2.0 * np.pi) - np.pi


def drift(theta: np.ndarray, K: np.ndarray) -> np.ndarray:
    """-dH/dtheta for H = -sum_{i<j} K_ij cos(theta_i - theta_j); theta shape (B, N)."""
    diff = theta[:, None, :] - theta[:, :, None]          # [b, i, j] = theta_j - theta_i
    return (K[None, :, :] * np.sin(diff)).sum(axis=2)


def langevin(theta0: np.ndarray, K: np.ndarray, rng: np.random.Generator, steps: int, phys: Physics,
             cue: np.ndarray | None = None, cue_mask: np.ndarray | None = None,
             target: np.ndarray | None = None, nudge: float = 0.0,
             burn_in: int | None = None, samples: int = 0, stride: int = 1):
    """Batched Euler-Maruyama. cue (B,16) clamps P where cue_mask (B,16) is True.
    target (B,16) with signed nudge adds -nudge * d/dtheta_L [sum (1-cos(theta_L - target))/16].
    Returns (final state, samples array (S,B,N))."""
    theta = np.array(theta0, dtype=np.float64, copy=True)
    B = theta.shape[0]
    scale = math.sqrt(2.0 * phys.dt / phys.beta)
    out = []
    burn = steps if burn_in is None else burn_in
    for step in range(1, steps + 1):
        f = drift(theta, K)
        if cue is not None:
            f[:, P] += phys.clamp_strength * np.where(cue_mask, np.sin(cue - theta[:, P]), 0.0)
        if target is not None and nudge != 0.0:
            f[:, L] -= nudge * np.sin(theta[:, L] - target) / 16.0
        theta = wrap(theta + phys.dt * f + scale * rng.standard_normal((B, N_OSC)))
        if samples and step > burn and (step - burn) % stride == 0:
            out.append(theta.copy())
    return theta, (np.asarray(out) if out else np.empty((0, B, N_OSC)))


def decode(theta_L: np.ndarray, codes: np.ndarray) -> np.ndarray:
    """MOUTH: best-matching output code per row (global-phase invariant resultant)."""
    scores = np.abs(np.mean(np.exp(1j * (theta_L[:, None, :] - codes[None, :, :])), axis=2))
    return np.argmax(scores, axis=1)


@dataclass
class Organism:
    """Physical state = couplings K (+ optional addressed blocks) + RNG state. Nothing else persists."""
    phys: Physics = field(default_factory=Physics)
    K: np.ndarray = field(default_factory=lambda: np.zeros((N_OSC, N_OSC)))
    blocks: dict = field(default_factory=dict)        # oracle-addressed diagnostic arm only
    rng: np.random.Generator = field(default_factory=lambda: np.random.default_rng(0))

    def coupling_for(self, address=None) -> np.ndarray:
        if address is not None:
            return self.blocks.setdefault(address, np.zeros((N_OSC, N_OSC)))
        return self.K

    def settle(self, cue, mask, K=None, steps=None, reps=1, rng=None):
        """EAR clamps the cue, BODY settles; returns final states (reps*B, N).
        rng: optional explicit noise stream (evaluation uses a dedicated one so that compared
        conditions see identical dynamics noise); defaults to the organism's own stream."""
        K = self.K if K is None else K
        rng = self.rng if rng is None else rng
        cue = np.repeat(np.atleast_2d(cue), reps, axis=0)
        mask = np.repeat(np.atleast_2d(mask), reps, axis=0)
        theta0 = wrap(rng.standard_normal((cue.shape[0], N_OSC)))
        final, _ = langevin(theta0, K, rng, steps or self.phys.query_steps, self.phys, cue, mask)
        return final

    def respond(self, cue, mask, codes, K=None, reps=1):
        """Act/predict: settle with the cue clamped, read the output code (MOUTH)."""
        return decode(self.settle(cue, mask, K, reps=reps)[:, L], codes)

    # --- RETENTION: exact-byte checkpoint of the complete physical state -------------------
    def checkpoint_bytes(self) -> bytes:
        enc = lambda a: base64.b64encode(np.ascontiguousarray(a, dtype="<f8").tobytes()).decode()
        state = {
            "version": VERSION,
            "phys": self.phys.__dict__,
            "K": enc(self.K),
            "blocks": {json.dumps(k): enc(v) for k, v in sorted(self.blocks.items(), key=lambda kv: json.dumps(kv[0]))},
            "rng": self.rng.bit_generator.state,
        }
        return json.dumps(state, sort_keys=True, separators=(",", ":")).encode()

    @staticmethod
    def from_checkpoint(raw: bytes) -> "Organism":
        s = json.loads(raw)
        dec = lambda t: np.frombuffer(base64.b64decode(t), dtype="<f8").reshape(N_OSC, N_OSC).copy()
        rng = np.random.default_rng()
        rng.bit_generator.state = s["rng"]
        return Organism(phys=Physics(**s["phys"]), K=dec(s["K"]),
                        blocks={json.loads(k): dec(v) for k, v in s["blocks"].items()}, rng=rng)

    def checkpoint_sha256(self) -> str:
        return hashlib.sha256(self.checkpoint_bytes()).hexdigest()


def pair_observables(samples: np.ndarray) -> np.ndarray:
    """Mean cos(theta_i - theta_j) over samples and batch -> symmetric (N,N)."""
    z = np.exp(1j * samples.reshape(-1, N_OSC))
    C = np.real(z.conj().T @ z) / z.shape[0]      # E[cos(theta_i - theta_j)]
    np.fill_diagonal(C, 0.0)
    return C
