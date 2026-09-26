"""Nursery organism v0.4 body (unchanged from v0.3 except the optional removal of direct sensory-output bonds).

v0.3 docstring follows.

Nursery organism v0.3: the v0.2 organism grown by a hidden population and Hermitian couplings.

What grows relative to v0.2 (see DESIGN.md):
  BODY      N = 16 sensory (P) + 16 output (L) + n_hidden (H) phase oscillators. The overdamped Langevin
            dynamics run on the Hermitian XY energy
                H(theta) = -1/2 sum_{k,j} Re( C_kj conj(z_k) z_j ),   z = exp(i theta),
            with C Hermitian (C_jk = conj(C_kj)) and zero diagonal. A REAL C reduces exactly to the v0.2
            energy -sum_{k<j} K_kj cos(theta_k - theta_j); a complex C adds an antisymmetric phase offset
            per bond, H_pair = -|C_kj| cos(theta_j - theta_k + arg C_kj), which keeps an energy and is
            EP-trainable (docs/DELTA_QUESTION_2026-07-08.md; Zeeman.lean zeemanEarPhaseEP).
  STRUCTURE a fixed structural adjacency (mask) says which bonds exist. 'dense' hidden bodies allow every
            bond; 'modular' bodies split H into modules, dense inside a module, a few links between modules,
            and seed each module with a positive intra-module coupling so it can lock into one
            meta-oscillator (the NPD seed).
  EAR/MOUTH unchanged from v0.2: soft Zeeman clamp on P, global-phase-invariant code match on L.
  RETENTION the complete physical state (C, mask, RNG) as exact bytes.

Operating point (dt, beta, clamp, cap, EP phase lengths, query length) is inherited unchanged from v0.2.
The drift is computed as Im(conj(z) * (z @ C^T)), algebraically identical to the v0.2 sine sum.
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import base64  # noqa: E402
import hashlib  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
from dataclasses import asdict, dataclass, field  # noqa: E402

import numpy as np  # noqa: E402

N_P = 16
N_L = 16
P = slice(0, 16)          # sensory (EAR) oscillators, as v0.2
L = slice(16, 32)         # output (MOUTH) oscillators, as v0.2
VERSION = "nursery-organism-v0.4"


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


@dataclass(frozen=True)
class Body:
    """Structural body plan. n_hidden=0 is the v0.2 body."""
    n_hidden: int = 0
    hermitian: bool = False
    modules: int = 0              # 0 = dense hidden population; m > 0 = m equal modules
    between_links: int = 2        # random bonds per pair of modules (modular bodies)
    init_scale: float = 0.1       # std of the random initial coupling on bonds touching H (dev pilot)
    intra_init: float = 1.0       # positive intra-module seed coupling (modular bodies)
    direct_pl: bool = True        # v0.4: False removes every direct sensory-output bond (memories must live in H)
    init_ph: float = -1.0         # v0.4: std of the initial P-H coupling (-1 = same as init_scale); a strong random
                                  # P-H projection makes hidden oscillators carry cue information from the start

    @property
    def n(self) -> int:
        return N_P + N_L + self.n_hidden

    @property
    def hidden(self) -> slice:
        return slice(N_P + N_L, self.n)

    def name(self) -> str:
        kind = "flat" if self.n_hidden == 0 else ("modular" if self.modules else "dense")
        return f"{kind}-{'herm' if self.hermitian else 'real'}" + ("" if self.direct_pl else "-nopl")


def wrap(x: np.ndarray) -> np.ndarray:
    return (x + np.pi) % (2.0 * np.pi) - np.pi


def drift(theta: np.ndarray, C: np.ndarray) -> np.ndarray:
    """-dH/dtheta for the Hermitian XY energy; theta (B, N). Real C gives sum_j K_kj sin(theta_j - theta_k)."""
    z = np.exp(1j * theta)
    return np.imag(np.conj(z) * (z @ C.T))


def energy(theta: np.ndarray, C: np.ndarray) -> np.ndarray:
    z = np.exp(1j * theta)
    return -0.5 * np.real(np.sum(np.conj(z) * (z @ C.T), axis=-1))


def langevin(theta0, C, rng, steps, phys: Physics, cue=None, cue_mask=None, target=None, nudge=0.0,
             burn_in=None, samples=0, stride=1):
    """Batched Euler-Maruyama, identical in form to v0.2. cue (B,16) clamps P where cue_mask is True;
    target (B,16) with signed nudge adds -nudge * d/dtheta_L [sum (1 - cos(theta_L - target))/16].
    Returns (final state, samples (S,B,N))."""
    theta = np.array(theta0, dtype=np.float64, copy=True)
    B, N = theta.shape
    scale = math.sqrt(2.0 * phys.dt / phys.beta)
    out = []
    burn = steps if burn_in is None else burn_in
    for step in range(1, steps + 1):
        f = drift(theta, C)
        if cue is not None:
            f[:, P] += phys.clamp_strength * np.where(cue_mask, np.sin(cue - theta[:, P]), 0.0)
        if target is not None and nudge != 0.0:
            f[:, L] -= nudge * np.sin(theta[:, L] - target) / 16.0
        theta = wrap(theta + phys.dt * f + scale * rng.standard_normal((B, N)))
        if samples and step > burn and (step - burn) % stride == 0:
            out.append(theta.copy())
    return theta, (np.asarray(out) if out else np.empty((0, B, N)))


def decode(theta_L: np.ndarray, codes: np.ndarray) -> np.ndarray:
    """MOUTH (unchanged): best-matching output code per row, global-phase invariant."""
    scores = np.abs(np.mean(np.exp(1j * (theta_L[:, None, :] - codes[None, :, :])), axis=2))
    return np.argmax(scores, axis=1)


def pair_moments(samples: np.ndarray) -> np.ndarray:
    """M_kj = E[z_k conj(z_j)] over samples and batch (Hermitian, zero diagonal).
    Re M is the v0.2 observable E[cos(theta_k - theta_j)]."""
    N = samples.shape[-1]
    z = np.exp(1j * samples.reshape(-1, N))
    M = (z.T @ np.conj(z)) / z.shape[0]
    np.fill_diagonal(M, 0.0)
    return M


def build_structure(body: Body, rng: np.random.Generator):
    """Structural adjacency (bool, symmetric, zero diagonal) and the initial Hermitian coupling."""
    N, H = body.n, body.hidden
    mask = np.ones((N, N), dtype=bool)
    np.fill_diagonal(mask, False)
    C = np.zeros((N, N), dtype=np.complex128)
    if body.n_hidden == 0:
        return mask, C
    if not body.direct_pl:
        mask[P, L] = False
        mask[L, P] = False
    h = np.arange(N_P + N_L, N)
    if body.modules:
        size = body.n_hidden // body.modules
        mod = {int(i): (int(i) - (N_P + N_L)) // size for i in h}
        for a in h:
            for b in h:
                if a != b and mod[int(a)] != mod[int(b)]:
                    mask[a, b] = False
        for m1 in range(body.modules):
            for m2 in range(m1 + 1, body.modules):
                A = h[m1 * size:(m1 + 1) * size]
                Bm = h[m2 * size:(m2 + 1) * size]
                for _ in range(body.between_links):
                    a, b = int(rng.choice(A)), int(rng.choice(Bm))
                    mask[a, b] = mask[b, a] = True
    # random initial coupling on every existing bond that touches the hidden population
    touch = np.zeros((N, N), dtype=bool)
    touch[H, :] = True
    touch[:, H] = True
    touch &= mask
    re = rng.standard_normal((N, N))
    im = rng.standard_normal((N, N)) if body.hermitian else np.zeros((N, N))
    U = (re + 1j * im) / (math.sqrt(2.0) if body.hermitian else 1.0)
    U = np.triu(U, 1)
    U = U + np.conj(U.T)
    scale = np.full((N, N), body.init_scale)
    if body.init_ph >= 0:
        scale[P, H] = body.init_ph
        scale[H, P] = body.init_ph
    C = np.where(touch, scale * U, 0.0)
    if body.modules:
        size = body.n_hidden // body.modules
        for m in range(body.modules):
            idx = h[m * size:(m + 1) * size]
            blk = np.ix_(idx, idx)
            C[blk] += body.intra_init
        np.fill_diagonal(C, 0.0)
    return mask, C.astype(np.complex128)


def project(C: np.ndarray, mask: np.ndarray, hermitian: bool, cap: float) -> np.ndarray:
    """Keep C a legal coupling: on-mask, Hermitian (real if not hermitian), zero diagonal, |C_kj| <= cap."""
    C = np.where(mask, C, 0.0)
    if not hermitian:
        C = np.real(C).astype(np.complex128)
    C = 0.5 * (C + np.conj(C.T))
    mag = np.abs(C)
    over = mag > cap
    if np.any(over):
        C = np.where(over, C * (cap / np.maximum(mag, 1e-300)), C)
    np.fill_diagonal(C, 0.0)
    return C


@dataclass
class Organism:
    """Physical state = body plan + structural mask + Hermitian coupling C + RNG state. Nothing else persists."""
    body: Body = field(default_factory=Body)
    phys: Physics = field(default_factory=Physics)
    C: np.ndarray = None
    mask: np.ndarray = None
    rng: np.random.Generator = field(default_factory=lambda: np.random.default_rng(0))

    @staticmethod
    def grow(body: Body, structure_seed, rng_seed, phys: Physics | None = None) -> "Organism":
        mask, C = build_structure(body, np.random.default_rng(structure_seed))
        return Organism(body=body, phys=phys or Physics(), C=C, mask=mask, rng=np.random.default_rng(rng_seed))

    @property
    def N(self) -> int:
        return self.body.n

    def settle(self, cue, mask, steps=None, reps=1, rng=None):
        rng = self.rng if rng is None else rng
        cue = np.repeat(np.atleast_2d(cue), reps, axis=0)
        mask = np.repeat(np.atleast_2d(mask), reps, axis=0)
        theta0 = wrap(rng.standard_normal((cue.shape[0], self.N)))
        final, _ = langevin(theta0, self.C, rng, steps or self.phys.query_steps, self.phys, cue, mask)
        return final

    def rest(self, reps, rng, steps=None):
        """Unclamped settle (no cue): the substrate's resting organisation."""
        theta0 = wrap(rng.standard_normal((reps, self.N)))
        final, _ = langevin(theta0, self.C, rng, steps or self.phys.query_steps, self.phys)
        return final

    # --- RETENTION -------------------------------------------------------------------------
    def checkpoint_bytes(self) -> bytes:
        enc = lambda a, dt: base64.b64encode(np.ascontiguousarray(a, dtype=dt).tobytes()).decode()
        state = {
            "version": VERSION,
            "body": asdict(self.body),
            "phys": asdict(self.phys),
            "C_re": enc(np.real(self.C), "<f8"),
            "C_im": enc(np.imag(self.C), "<f8"),
            "mask": enc(self.mask, "|b1"),
            "rng": self.rng.bit_generator.state,
        }
        return json.dumps(state, sort_keys=True, separators=(",", ":")).encode()

    @staticmethod
    def from_checkpoint(raw: bytes) -> "Organism":
        s = json.loads(raw)
        body = Body(**s["body"])
        N = body.n
        dec = lambda t, dt: np.frombuffer(base64.b64decode(t), dtype=dt).reshape(N, N).copy()
        rng = np.random.default_rng()
        rng.bit_generator.state = s["rng"]
        C = dec(s["C_re"], "<f8") + 1j * dec(s["C_im"], "<f8")
        return Organism(body=body, phys=Physics(**s["phys"]), C=C, mask=dec(s["mask"], "|b1").astype(bool), rng=rng)

    def checkpoint_sha256(self) -> str:
        return hashlib.sha256(self.checkpoint_bytes()).hexdigest()
