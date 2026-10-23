"""Nursery organism v0.5 body: amplitude-phase (Stuart-Landau) oscillators on a Hermitian coupling energy.

v0.4's diagnostics showed that in a phase-only substrate every module takes part in every read, so gating
the write cannot protect memories. Engineered read+write gating did retain A through learning B. v0.5 gives
every oscillator an AMPLITUDE, so a module that is not engaged can be quiet: it is then read weakly
(read gating) and written weakly (write gating), because EP's pair moments E[w w^H] scale with amplitude.

State: complex w_k = a_k exp(i theta_k), batch shape (B, N). Energy (a gradient system, so EP stays legal):
    H(w) = sum_k V_k(|w_k|) - 1/2 Re sum_{k,j} C_kj conj(w_k) w_j + H_inh(w) + H_drive(w)
    V_k(a) = -(mu_k/2) a^2 - (g_k/4) a^4 + (s_k/6) a^6     Landau potential. g = -1, s = 0 is the standard
                                                           supercritical Stuart-Landau cubic; g > 0, s > 0 is
                                                           subcritical (bistable: a quiet and an engaged state)
    H_inh  = lam * sum_{m<m'} A_m A_m',  A_m = sum_{k in module m} |w_k|^2   (inhibition between modules)
    H_drive = -sum_k Re(conj(w_k) u_k)                      (EAR clamp on P; EP nudge on L)
Overdamped Langevin (Wirtinger gradient): dw_k = -2 dH/dconj(w_k) dt + sqrt(2 T dt) (xi_x + i xi_y), giving
    dw_k/dt = (mu_k + g_k |w_k|^2 - s_k |w_k|^4) w_k + sum_j C_kj w_j - 2 lam (sum_{m' != m(k)} A_m') w_k + u_k
whose stationary law is the Gibbs measure exp(-H/T). A real C and frozen unit amplitudes recover the v0.2-v0.4
phase dynamics (checked in smoke_test.py).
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

WIDTH = int(os.environ.get("NURSERY_WIDTH", "16"))   # sites per visible layer (DESIGN 11.51 stage 2); 16 = the W1 body
N_P = WIDTH
N_L = WIDTH
P = slice(0, N_P)
L = slice(N_P, N_P + N_L)
VERSION = "nursery-organism-v0.5"


@dataclass(frozen=True)
class Physics:
    dt: float = 0.01
    T: float = 0.05              # temperature (v0.2-v0.4 used beta = 20)
    clamp_strength: float = 6.0
    entry_cap: float = 6.0
    ep_burn_in: int = 600
    ep_samples: int = 64
    ep_stride: int = 4
    query_steps: int = 800
    amp_max: float = 6.0         # numerical guard only: |w| is clipped here (never reached in normal operation)


@dataclass(frozen=True)
class Body:
    n_hidden: int = 32
    modules: int = 4
    hermitian: bool = True
    direct_pl: bool = False
    mu_io: float = 1.0           # P and L units: supercritical, amplitude about 1 (always engaged)
    mu_h: float = -0.2           # hidden units: quiet unless driven
    g_h: float = -1.0            # hidden quartic coefficient (-1 = supercritical cubic; > 0 with s6_h > 0 = subcritical)
    s6_h: float = 0.0            # hidden sextic saturation (needed when g_h > 0)
    lam: float = 0.0             # inhibition between modules
    init_ph: float = 1.0         # random P-H projection std (the v0.4 finding: hidden units need a real input)
    init_scale: float = 0.0      # all other bonds touching H start at 0 (silent readout)
    intra_init: float = 0.0      # intra-module seed (v0.4: rigid modules store one pattern)
    gaussian: bool = False       # GAUSSIAN TWIN (Gate §5 comparison arm): every unit gets V = (kappa/2)|w|^2 only
    kappa: float = 1.0           # (no Landau quartic/sextic, no bistability); use with lam = 0 for a Gaussian law

    @property
    def n(self) -> int:
        return N_P + N_L + self.n_hidden

    @property
    def hidden(self) -> slice:
        return slice(N_P + N_L, self.n)

    def module_index(self) -> np.ndarray:
        idx = np.full(self.n, -1)
        size = self.n_hidden // self.modules
        for m in range(self.modules):
            idx[N_P + N_L + m * size:N_P + N_L + (m + 1) * size] = m
        return idx


def mu_g_vectors(body: Body):
    """Per-unit (mu, g, s): P and L are supercritical cubic Stuart-Landau units (g = -1, s = 0)."""
    if body.gaussian:  # V = (kappa/2)|w|^2  <=>  mu = -kappa, g = s = 0: a linear Gaussian field, no oscillator physics
        return np.full(body.n, -body.kappa), np.zeros(body.n), np.zeros(body.n)
    mu = np.full(body.n, body.mu_io)
    g = np.full(body.n, -1.0)
    s = np.zeros(body.n)
    mu[body.hidden] = body.mu_h
    g[body.hidden] = body.g_h
    s[body.hidden] = body.s6_h
    return mu, g, s


def drift(w, C, mu, g, s, lam, modidx, n_mod):
    """-2 dH/dconj(w) for the energy above (excluding drive)."""
    a2 = np.real(w * np.conj(w))
    f = (mu + g * a2 - s * a2 * a2) * w + w @ C.T
    if lam:
        A = np.stack([a2[:, modidx == m].sum(axis=1) for m in range(n_mod)], axis=1)   # (B, n_mod)
        others = A.sum(axis=1, keepdims=True) - A                                          # sum over m' != m
        inh = np.zeros_like(a2)
        for m in range(n_mod):
            inh[:, modidx == m] = others[:, m:m + 1]
        f = f - 2.0 * lam * inh * w
    return f


def energy(w, C, mu, g, s, lam, modidx, n_mod):
    a2 = np.real(w * np.conj(w))
    H = np.sum(-(mu / 2) * a2 - (g / 4) * a2 ** 2 + (s / 6) * a2 ** 3, axis=-1)
    H = H - 0.5 * np.real(np.sum(np.conj(w) * (w @ C.T), axis=-1))
    if lam:
        A = np.stack([a2[..., modidx == m].sum(axis=-1) for m in range(n_mod)], axis=-1)
        H = H + lam * 0.5 * (A.sum(axis=-1) ** 2 - (A ** 2).sum(axis=-1))
    return H


def langevin(w0, org, rng, steps, cue=None, cue_mask=None, target=None, nudge=0.0, burn_in=None, samples=0,
             stride=1, mu_extra=None):
    """Batched Euler-Maruyama in complex coordinates. cue (B,16) drives P with u = clamp * exp(i cue) where
    cue_mask is True; target (B,16) with signed nudge drives L with u = (nudge/16) exp(i target)."""
    b, phys, C = org.body, org.phys, org.C
    mu, g, s = mu_g_vectors(b)
    if mu_extra is not None:          # transient per-unit excitability change (e.g. a mismatch reset / quench)
        mu = mu + mu_extra
    modidx = b.module_index()
    w = np.array(w0, dtype=np.complex128, copy=True)
    B, N = w.shape
    scale = math.sqrt(2.0 * phys.T * phys.dt)
    out = []
    burn = steps if burn_in is None else burn_in
    drive = np.zeros((B, N), dtype=np.complex128)
    if cue is not None:
        drive[:, P] = phys.clamp_strength * np.where(cue_mask, np.exp(1j * cue), 0.0)
    if target is not None and nudge != 0.0:
        drive[:, L] = (nudge / float(N_L)) * np.exp(1j * target)
    for step in range(1, steps + 1):
        f = drift(w, C, mu, g, s, b.lam, modidx, b.modules) + drive
        w = w + phys.dt * f + scale * (rng.standard_normal((B, N)) + 1j * rng.standard_normal((B, N)))
        a = np.abs(w)
        over = a > phys.amp_max
        if over.any():
            w = np.where(over, w * (phys.amp_max / np.maximum(a, 1e-300)), w)
        if samples and step > burn and (step - burn) % stride == 0:
            out.append(w.copy())
    return w, (np.asarray(out) if out else np.empty((0, B, N), dtype=np.complex128))


def decode(w_L: np.ndarray, codes: np.ndarray) -> np.ndarray:
    """MOUTH (unchanged): best-matching output code from the output PHASES, global-phase invariant."""
    th = np.angle(w_L)
    scores = np.abs(np.mean(np.exp(1j * (th[:, None, :] - codes[None, :, :])), axis=2))
    return np.argmax(scores, axis=1)


def pair_moments(samples: np.ndarray) -> np.ndarray:
    """M_kj = E[w_k conj(w_j)] over samples and batch (amplitude-weighted; Hermitian; zero diagonal)."""
    N = samples.shape[-1]
    w = samples.reshape(-1, N)
    M = (w.T @ np.conj(w)) / w.shape[0]
    np.fill_diagonal(M, 0.0)
    return M


def build_structure(body: Body, rng: np.random.Generator):
    N, H = body.n, body.hidden
    mask = np.ones((N, N), dtype=bool)
    np.fill_diagonal(mask, False)
    h = np.arange(N_P + N_L, N)
    size = body.n_hidden // body.modules
    mod = body.module_index()
    for a in h:
        for b in h:
            if a != b and mod[a] != mod[b]:
                mask[a, b] = False
    if not body.direct_pl:
        mask[P, L] = False
        mask[L, P] = False
    re = rng.standard_normal((N, N))
    im = rng.standard_normal((N, N)) if body.hermitian else np.zeros((N, N))
    U = (re + 1j * im) / (math.sqrt(2.0) if body.hermitian else 1.0)
    U = np.triu(U, 1)
    U = U + np.conj(U.T)
    scale = np.zeros((N, N))
    touch = np.zeros((N, N), dtype=bool)
    touch[H, :] = True
    touch[:, H] = True
    scale[touch] = body.init_scale
    scale[P, H] = body.init_ph
    scale[H, P] = body.init_ph
    C = np.where(mask & touch, scale * U, 0.0).astype(np.complex128)
    if body.intra_init:
        for m in range(body.modules):
            idx = h[m * size:(m + 1) * size]
            C[np.ix_(idx, idx)] += body.intra_init
        np.fill_diagonal(C, 0.0)
    return mask, C


def project(C, mask, hermitian, cap):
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


def init_state(rng, B, N):
    """Random start: unit-scale complex Gaussian (the dynamics sets amplitudes within a few time units)."""
    return 0.5 * (rng.standard_normal((B, N)) + 1j * rng.standard_normal((B, N)))


@dataclass
class Organism:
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
        w0 = init_state(rng, cue.shape[0], self.N)
        final, _ = langevin(w0, self, rng, steps or self.phys.query_steps, cue, mask)
        return final

    def rest(self, reps, rng, steps=None):
        w0 = init_state(rng, reps, self.N)
        final, _ = langevin(w0, self, rng, steps or self.phys.query_steps)
        return final

    def checkpoint_bytes(self) -> bytes:
        enc = lambda a, dt: base64.b64encode(np.ascontiguousarray(a, dtype=dt).tobytes()).decode()
        state = {"version": VERSION, "body": asdict(self.body), "phys": asdict(self.phys),
                 "C_re": enc(np.real(self.C), "<f8"), "C_im": enc(np.imag(self.C), "<f8"),
                 "mask": enc(self.mask, "|b1"), "rng": self.rng.bit_generator.state}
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
