"""Nursery organism v0.6: the v0.5 amplitude-phase body plus an optional TRIADIC BINDING ORGAN.

Everything in v0.5 is unchanged and imported from ../v05/organism.py (Stuart-Landau units, Hermitian pairwise C,
inhibition between registers, EAR clamp on P, EP nudge on L). v0.6 adds one energy term:

    H_T(w) = - Re sum_{i in L} sum_{j<k in P} T_ijk conj(w_i) w_j w_k

Why this term (canon, read before writing it):
  * GaugeRooting.lean: the U(1) substrate is an abelian-GROUP calculator; phases compose by SUM, never by product
    (no_substrate_bond_phasor_product). A pairwise coupling moves one node's phase toward another's (plus an offset);
    it cannot place the SUM of two input phases on an output. T does exactly that: at a locked optimum
    theta_i = theta_j + theta_k + arg T_ijk. Phase addition is the group operation the substrate natively computes.
  * intake NURSERY_GENERALIZED_LEARNING_SHARED_CAUSAL_MODES_2026-08-26.md proposes a triadic mixer for conjunctive or
    relational structure ("A and B imply M"). That proposal's T sin(theta_j + theta_k - 2 theta_i) is charge-0
    (half-angle output); this organ is the charge-1 form, whose output is the full sum. It is not invariant under a
    global U(1) rotation, which is harmless here because the EAR clamp on P fixes the frame whenever the organ is
    driven. Declared, not derived.
The dynamics stay a gradient system (overdamped Langevin on H + H_T, Wirtinger gradient), so the stationary law is
Gibbs and EP remains legal: T enters H linearly, and its EP estimator is the contrast of the triple moment
X_ijk = E[w_i conj(w_j) conj(w_k)] (d(-H)/d conj(T_ijk) = X_ijk / 2).
Drift contributions:  L_i += sum_{j<k} T_ijk w_j w_k;   P_j += sum_{i,k} conj(S_ijk) w_i conj(w_k)
(S = T symmetrized over j,k). The Landau quartic on L and P bounds H below for bounded T (|T_ijk| <= t_cap).
"""

from __future__ import annotations

import base64
import hashlib
import importlib.util
import json
import math
import os
import sys
from dataclasses import asdict, dataclass, field

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("organism_v05_for_w1", os.path.join(os.path.dirname(HERE), "v05", "organism.py"))
v05 = importlib.util.module_from_spec(_spec)
sys.modules["organism_v05_for_w1"] = v05
_spec.loader.exec_module(v05)

P, L = v05.P, v05.L
N_P, N_L = v05.N_P, v05.N_L
Physics, Body = v05.Physics, v05.Body
decode, pair_moments, project, init_state = v05.decode, v05.pair_moments, v05.project, v05.init_state
VERSION = "nursery-organism-v0.6"
IU, JU = np.triu_indices(N_P, 1)          # the 120 unordered sensory pairs j < k


CROSS = (IU < 8) & (JU >= 8)            # pairs that bind the two sensory slots (half 1 x half 2): 64 of 120
E_I = np.eye(N_P)[IU]                     # (120, 16) one-hot incidence of the pair's first site
E_J = np.eye(N_P)[JU]                     # (120, 16) ... and of its second site


def triad_drift(w, T):
    """(dL, dP): the triadic drift on L and P for batch w (B, N). T is (16, 120) over pairs (IU, JU)."""
    wP, wL = w[:, P], w[:, L]
    pairs = wP[:, IU] * wP[:, JU]                       # (B, 120)
    dL = pairs @ T.T                                    # (B, 16)
    g = wL @ np.conj(T)                                 # (B, 120) = sum_i conj(T_i,pair) w_i
    dP = (g * np.conj(wP[:, JU])) @ E_I + (g * np.conj(wP[:, IU])) @ E_J
    return dL, dP


def fast_drift(w, C, mu, g, s, lam, onehot):
    """v05.drift with the between-register inhibition as matrix products (onehot: (N, n_mod) module membership,
    all-zero rows for P and L). Equal to v05.drift up to floating-point summation order."""
    a2 = np.real(w * np.conj(w))
    f = (mu + g * a2 - s * a2 * a2) * w + w @ C.T
    if lam:
        A = a2 @ onehot
        f = f - 2.0 * lam * (((A.sum(axis=1, keepdims=True) - A) @ onehot.T) * w)
    return f


def triple_moments(samples):
    """X[i, pair] = E[w_i conj(w_j) conj(w_k)] over samples and batch; (16, 120)."""
    w = samples.reshape(-1, samples.shape[-1])
    wP, wL = w[:, P], w[:, L]
    pairs = np.conj(wP[:, IU] * wP[:, JU])
    return (wL.T @ pairs) / w.shape[0]


def langevin(w0, org, rng, steps, cue=None, cue_mask=None, target=None, nudge=0.0, burn_in=None, samples=0,
             stride=1, mu_extra=None):
    """v05.langevin with the triadic drift added (vectorized inhibition); equal to v05.langevin to floating-point
    summation order when org.T is None (checked in smoke_w1.py)."""
    b, phys, C = org.body, org.phys, org.C
    mu, g, s = v05.mu_g_vectors(b)
    if mu_extra is not None:
        mu = mu + mu_extra
    modidx = b.module_index()
    onehot = np.stack([(modidx == m).astype(float) for m in range(b.modules)], axis=1)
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
    T = org.T
    for step in range(1, steps + 1):
        f = fast_drift(w, C, mu, g, s, b.lam, onehot) + drive
        if T is not None:
            dL, dP = triad_drift(w, T)
            f[:, L] += dL
            f[:, P] += dP
        w = w + phys.dt * f + scale * (rng.standard_normal((B, N)) + 1j * rng.standard_normal((B, N)))
        a = np.abs(w)
        over = a > phys.amp_max
        if over.any():
            w = np.where(over, w * (phys.amp_max / np.maximum(a, 1e-300)), w)
        if samples and step > burn and (step - burn) % stride == 0:
            out.append(w.copy())
    return w, (np.asarray(out) if out else np.empty((0, B, N), dtype=np.complex128))


def project_T(T, cap, scope="all"):
    """Cap |T_ijk| at cap; with scope "cross" only the 64 cross-slot pairs may be nonzero (a declared body plan:
    the organ binds the two sensory slots, sites 0-7 and 8-15, to each other, never a slot to itself)."""
    mag = np.abs(T)
    T = np.where(mag > cap, T * (cap / np.maximum(mag, 1e-300)), T)
    return T if scope == "all" else np.where(CROSS[None, :], T, 0.0)


@dataclass
class Organism:
    body: Body = field(default_factory=Body)
    phys: Physics = field(default_factory=Physics)
    C: np.ndarray = None
    mask: np.ndarray = None
    rng: np.random.Generator = field(default_factory=lambda: np.random.default_rng(0))
    T: np.ndarray | None = None          # (16, 120) complex, or None (no binding organ)
    t_cap: float = 0.5
    t_scope: str = "all"                 # "all" pairs of P, or "cross" (slot 1 x slot 2 only)

    @staticmethod
    def grow(body: Body, structure_seed, rng_seed, triad: bool = False, t_cap: float = 0.5, t_scope: str = "all",
             phys: Physics | None = None) -> "Organism":
        mask, C = v05.build_structure(body, np.random.default_rng(structure_seed))
        T = np.zeros((N_L, len(IU)), dtype=np.complex128) if triad else None
        return Organism(body=body, phys=phys or Physics(), C=C, mask=mask, rng=np.random.default_rng(rng_seed),
                        T=T, t_cap=t_cap, t_scope=t_scope)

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
                 "mask": enc(self.mask, "|b1"), "rng": self.rng.bit_generator.state, "t_cap": self.t_cap, "t_scope": self.t_scope,
                 "T_re": None if self.T is None else enc(np.real(self.T), "<f8"),
                 "T_im": None if self.T is None else enc(np.imag(self.T), "<f8")}
        return json.dumps(state, sort_keys=True, separators=(",", ":")).encode()

    @staticmethod
    def from_checkpoint(raw: bytes) -> "Organism":
        s = json.loads(raw)
        body = Body(**s["body"])
        N = body.n
        dec = lambda t, dt, shape: np.frombuffer(base64.b64decode(t), dtype=dt).reshape(shape).copy()
        rng = np.random.default_rng()
        rng.bit_generator.state = s["rng"]
        def cplx(re, im, shape):   # assign parts directly: re + 1j*im would flip the sign of zero imaginary parts
            z = np.empty(shape, dtype=np.complex128)
            z.real, z.imag = dec(re, "<f8", shape), dec(im, "<f8", shape)
            return z
        C = cplx(s["C_re"], s["C_im"], (N, N))
        T = None if s["T_re"] is None else cplx(s["T_re"], s["T_im"], (N_L, len(IU)))
        return Organism(body=body, phys=Physics(**s["phys"]), C=C, mask=dec(s["mask"], "|b1", (N, N)).astype(bool),
                        rng=rng, T=T, t_cap=s["t_cap"], t_scope=s["t_scope"])

    def checkpoint_sha256(self) -> str:
        return hashlib.sha256(self.checkpoint_bytes()).hexdigest()
