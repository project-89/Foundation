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
from w1.organism_w1 import N_L, N_P, L, P, Organism, init_state, langevin  # noqa: E402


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
        drive[:, L] = (nudge / float(N_L)) * np.exp(1j * target)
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


def coupling_blocks(C, n_vis_p, n_vis_l, n_reg, size):
    """The nonzero blocks of a body's coupling matrix (the mask allows sensory <-> hidden, output <-> hidden, bonds
    inside a register, and sensory-sensory / output-output, which no write ever fills; it forbids P <-> L and hidden
    pairs across registers). Returned as dense blocks for the block drift (scaling study, DESIGN 11.51 stage 2)."""
    p, l = n_vis_p, n_vis_l
    v = p + l
    H = slice(v, C.shape[0])
    idx = v + np.arange(n_reg)[:, None] * size + np.arange(size)[None, :]          # (n_reg, size) unit indices
    intra = C[idx[:, :, None], idx[:, None, :]]
    return {"PP": C[:p, :p], "PH": C[:p, H], "LL": C[p:v, p:v], "LH": C[p:v, H], "HP": C[H, :p], "HL": C[H, p:v],
            "intra": intra, "p": p, "l": l, "size": size, "n_reg": n_reg}


def block_coupling(w, K):
    """w @ C.T for a block-structured C (coupling_blocks), with the cross-register hidden blocks skipped. Equal to the
    dense product up to floating-point summation order when those blocks are zero (the body's mask)."""
    p, l = K["p"], K["l"]
    v = p + l
    wP, wL, wH = w[:, :p], w[:, p:v], w[:, v:]
    out = np.empty_like(w)
    out[:, :p] = wP @ K["PP"].T + wH @ K["PH"].T
    out[:, p:v] = wL @ K["LL"].T + wH @ K["LH"].T
    B = w.shape[0]
    intra = np.einsum("mij,bmj->bmi", K["intra"], wH.reshape(B, K["n_reg"], K["size"])).reshape(B, -1)
    out[:, v:] = wP @ K["HP"].T + wL @ K["HL"].T + intra
    return out


@dataclass
class FastSubstrate(LivingSubstrate):
    """The living substrate's dynamics computed by blocks (the scaling study, DESIGN 11.51): the coupling product by
    block_coupling (cross-register hidden blocks skipped; the mask makes them zero) and the inhibition between registers
    from register powers by reshaping (no N x n_registers matrix). Equal to langevin up to floating-point summation
    order (checked). inh = "body": the body's own inhibition, 2 lam (others' summed power) w; inh = "rect": only lit
    registers inhibit, 2 lam_rect (sum of max(A - theta, 0) over the others) w, the body's lam then 0, held at `field`
    while that is set (the EP windows, where a fixed field keeps the dynamics a gradient flow)."""
    inh: str = "body"
    lam_rect: float = 4.0
    theta: float = 2 * 0.526 ** 2
    field: np.ndarray | None = None
    exp_inh: bool = False             # integrate the inhibition's decay exactly (w * exp(-dt field)): stable at any size
    kernel: bool = os.environ.get("NURSERY_KERNEL", "0") == "1"   # the compiled step loop (fast_kernel.py; DESIGN
    #                                   11.52): the same dynamics, summed in another order (check_fast_kernel.py)
    active: np.ndarray | None = None  # with kernel: the registers simulated (None = all); the others are silent
    lh_scale: float = 1.0             # with kernel: the L <-> H couplings scaled (encoding mode without copying C)
    ffi_gain: float = 0.0             # with kernel: FEEDFORWARD INHIBITION (DESIGN 11.58; FeedforwardScreen.lean): every
    ffi_floor: float = 0.4            # hidden unit decays at ffi_gain x the summed register drive above ffi_floor

    def _geometry(self):
        b = self.organism.body
        return N_P + N_L, b.modules, b.n_hidden // b.modules

    def inh_field(self, w):
        v, R, size = self._geometry()
        b = self.organism.body
        A = np.real(w[:, v:] * np.conj(w[:, v:])).reshape(w.shape[0], R, size).sum(axis=2)
        if self.inh == "rect":
            fA = np.maximum(A - self.theta, 0.0)
            return np.repeat(2.0 * self.lam_rect * (fA.sum(axis=1, keepdims=True) - fA), size, axis=1)
        return np.repeat(2.0 * b.lam * (A.sum(axis=1, keepdims=True) - A), size, axis=1)

    def ffi_field(self, w):
        """The feedforward inhibition the kernel applies to every hidden unit at state w (DESIGN 11.58): ffi_gain x the
        sum over registers of (the register's key match against the sensory state - ffi_floor)+, shape (B, hidden)."""
        v, R, size = self._geometry()
        K = self.organism.C[v:, :N_P]
        wp = w[:, :N_P]
        cur = np.abs(wp @ K.T) / (np.linalg.norm(K, axis=1)[None, :] * np.linalg.norm(wp, axis=1, keepdims=True)
                                  + 1e-12)
        M = cur.reshape(w.shape[0], R, size).mean(axis=2)
        tot = np.maximum(M - self.ffi_floor, 0.0).sum(axis=1, keepdims=True)
        return np.repeat(self.ffi_gain * tot, R * size, axis=1)

    def run(self, steps: int, cue=None, cue_mask=None, target=None, nudge=0.0, mu_extra=None, rng=None,
            record_every: int = 0) -> np.ndarray:
        if self.kernel:
            import fast_kernel
            return fast_kernel.run(self, steps, cue, cue_mask, target, nudge, mu_extra, rng, record_every)
        assert self.active is None and self.lh_scale == 1.0 and self.ffi_gain == 0.0, \
            "active sets, lh_scale and feedforward inhibition need the compiled kernel"
        org = self.organism
        rng = org.rng if rng is None else rng
        if steps <= 0:
            return np.empty((0,) + self.w.shape, dtype=np.complex128)
        b, phys = org.body, org.phys
        assert self.omega is None and org.T is None and (self.inh == "body" or b.lam == 0.0)
        v, R, size = self._geometry()
        K = coupling_blocks(org.C, N_P, N_L, R, size)
        mu, g, s = ow.v05.mu_g_vectors(b)
        if mu_extra is not None:
            mu = mu + mu_extra
        w = np.array(self.w, dtype=np.complex128, copy=True)
        B, N = w.shape
        scale = math.sqrt(2.0 * phys.T * phys.dt)
        drive = np.zeros((B, N), dtype=np.complex128)
        if cue is not None:
            drive[:, P] = phys.clamp_strength * np.where(cue_mask, np.exp(1j * cue), 0.0)
        if target is not None and nudge != 0.0:
            drive[:, L] = (nudge / float(N_L)) * np.exp(1j * target)
        lam_on = self.inh == "rect" or b.lam != 0.0
        out = []
        for step in range(1, steps + 1):
            a2 = np.real(w * np.conj(w))
            f = (mu + g * a2 - s * a2 * a2) * w + block_coupling(w, K) + drive
            field = None
            if lam_on:
                field = self.field if self.field is not None else self.inh_field(w)
                if not self.exp_inh:
                    f[:, v:] -= field * w[:, v:]
            w = w + phys.dt * f
            if field is not None and self.exp_inh:
                # the inhibition is a linear decay at rate field (given the powers): integrated exactly over the step.
                # explicit Euler goes unstable once dt * field > 2, which a large organism reaches (DESIGN 11.51)
                w[:, v:] *= np.exp(-phys.dt * field)
            w = w + scale * (rng.standard_normal((B, N)) + 1j * rng.standard_normal((B, N)))
            a = np.abs(w)
            over = a > phys.amp_max
            if over.any():
                w = np.where(over, w * (phys.amp_max / np.maximum(a, 1e-300)), w)
            if record_every and step % record_every == 0:
                out.append(w.copy())
        self.w = w
        return np.asarray(out) if out else np.empty((0, B, N), dtype=np.complex128)


@dataclass
class RectInhSubstrate(LivingSubstrate):
    """THRESHOLD-LINEAR INHIBITION, 'only lit memories inhibit' (the scaling study, DESIGN 11.51). The body's
    inhibition between registers (lam, a gradient term) must be 0; in its place unit k of register m feels
    2 lam_rect (sum over m' != m of max(A_m' - theta, 0)) w_k, with A a register's power and theta its power at the
    bistable threshold amplitude (both units at 0.526). Faintly driven registers then load nobody, and a lit register
    suppresses every other. Biology: inhibitory interneurons recruited by strongly active cells. With theta = 0 it is
    the body's own inhibition (checked). It is not a gradient term, so while `field` is set (the EP windows) the
    field is held fixed, which is one: EP stays exact there (11.15's learning windows, as for adaptation)."""
    lam_rect: float = 4.0
    theta: float = 2 * 0.526 ** 2
    field: np.ndarray | None = None

    def onehot(self):
        b = self.organism.body
        modidx = b.module_index()
        return np.stack([(modidx == m).astype(float) for m in range(b.modules)], axis=1)

    def inh_field(self, w, onehot):
        A = np.real(w * np.conj(w)) @ onehot
        fA = np.maximum(A - self.theta, 0.0)
        return 2.0 * self.lam_rect * ((fA.sum(axis=1, keepdims=True) - fA) @ onehot.T)

    def run(self, steps: int, cue=None, cue_mask=None, target=None, nudge=0.0, mu_extra=None, rng=None,
            record_every: int = 0) -> np.ndarray:
        org = self.organism
        rng = org.rng if rng is None else rng
        if steps <= 0:
            return np.empty((0,) + self.w.shape, dtype=np.complex128)
        b, phys, C = org.body, org.phys, org.C
        assert self.omega is None and org.T is None and b.lam == 0.0
        mu, g, s = ow.v05.mu_g_vectors(b)
        if mu_extra is not None:
            mu = mu + mu_extra
        onehot = self.onehot()
        w = np.array(self.w, dtype=np.complex128, copy=True)
        B, N = w.shape
        scale = math.sqrt(2.0 * phys.T * phys.dt)
        drive = np.zeros((B, N), dtype=np.complex128)
        if cue is not None:
            drive[:, P] = phys.clamp_strength * np.where(cue_mask, np.exp(1j * cue), 0.0)
        if target is not None and nudge != 0.0:
            drive[:, L] = (nudge / float(N_L)) * np.exp(1j * target)
        out = []
        for step in range(1, steps + 1):
            field = self.field if self.field is not None else self.inh_field(w, onehot)
            f = ow.fast_drift(w, C, mu, g, s, 0.0, onehot) - field * w + drive
            w = w + phys.dt * f + scale * (rng.standard_normal((B, N)) + 1j * rng.standard_normal((B, N)))
            a = np.abs(w)
            over = a > phys.amp_max
            if over.any():
                w = np.where(over, w * (phys.amp_max / np.maximum(a, 1e-300)), w)
            if record_every and step % record_every == 0:
                out.append(w.copy())
        self.w = w
        return np.asarray(out) if out else np.empty((0, B, N), dtype=np.complex128)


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
