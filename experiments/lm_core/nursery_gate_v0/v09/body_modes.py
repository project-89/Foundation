"""Dev body modes that SEPARATE the two effects of a stiffer EAR clamp (v0.9 Review 0e900cf2, P2-5).

W1's clamp is an additive complex drive u = kappa e^{i cue} on each observed sensory unit. In polar form w = a e^{i th}
it has a TANGENTIAL part kappa sin(cue - th) (pins the phase) and a RADIAL part kappa cos(cue - th) (pumps the
amplitude). Clamp x16 raises both. Here, on top of W1's own clamp:
  "phase"  adds (m - 1) kappa of TANGENTIAL force only: phase stiffness as clamp x m, amplitude left at W1's level.
           Applied as an EXACT ROTATION w_P <- w_P exp(i dt F_t / |w_P|) after each Euler step (angular velocity =
           tangential force / amplitude): an Euler tangential force inflates |w| at second order (dt F)^2, which the
           first C6 run showed (phase16 amplitude rose to the ceiling).
  "amp"    adds (m - 1) kappa of RADIAL force only: amplitude raised as clamp x m, phase stiffness left at W1's
(their sum is exactly the extra drive of clamp x m). Set per organism: org.body_mode in {"phase", "amp"},
org.frame_nudge = True additionally rotates every EP nudge target into the output's CURRENT global frame (per chain,
phi = arg sum_j w0_Lj conj(e^{i target_j}) from the state the nudged phase starts from), so the nudge loss becomes the
mouth's global-phase-invariant loss (LinearResponseCapital: a readout tracks behaviour only when its loss IS the
behavioural loss). Works with or without a body_mode;
org.body_mult = m. Organisms without a body_mode run the ORIGINAL organism_w1.langevin (exact regression).
install() rebinds every module-level reference to the original langevin (call it in each worker)."""
import math
import sys

import numpy as np

import organism_w1 as ow

_ORIG = ow.langevin


def langevin(w0, org, rng, steps, cue=None, cue_mask=None, target=None, nudge=0.0, burn_in=None, samples=0,
             stride=1, mu_extra=None):
    kind = getattr(org, "body_mode", None)
    frame = getattr(org, "frame_nudge", False) and target is not None and nudge != 0.0
    if frame:
        z0 = np.asarray(w0)[:, ow.L]
        phi = np.angle(np.sum(z0 * np.exp(-1j * np.asarray(target)), axis=1, keepdims=True))
        target = np.asarray(target) + phi
    if (kind is None and not frame) or cue is None:
        return _ORIG(w0, org, rng, steps, cue, cue_mask, target, nudge, burn_in, samples, stride, mu_extra)
    if kind is None:
        return _ORIG(w0, org, rng, steps, cue, cue_mask, target, nudge, burn_in, samples, stride, mu_extra)
    b, phys, C = org.body, org.phys, org.C
    mu, g, s = ow.v05.mu_g_vectors(b)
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
    e_P = np.where(cue_mask, np.exp(1j * cue), 0.0)
    drive[:, ow.P] = phys.clamp_strength * e_P
    if target is not None and nudge != 0.0:
        drive[:, ow.L] = (nudge / 16.0) * np.exp(1j * target)
    k_extra = (org.body_mult - 1) * phys.clamp_strength
    T = org.T
    for step in range(1, steps + 1):
        f = ow.fast_drift(w, C, mu, g, s, b.lam, onehot) + drive
        wp = w[:, ow.P]
        wh = wp / np.maximum(np.abs(wp), 1e-12)
        proj = np.conj(wh) * e_P
        if kind == "phase":
            ang = phys.dt * k_extra * np.imag(proj) / np.maximum(np.abs(wp), 1e-12)
        else:
            f[:, ow.P] += k_extra * wh * np.real(proj)
        if T is not None:
            dL, dP = ow.triad_drift(w, T)
            f[:, ow.L] += dL
            f[:, ow.P] += dP
        w = w + phys.dt * f + scale * (rng.standard_normal((B, N)) + 1j * rng.standard_normal((B, N)))
        if kind == "phase":
            w[:, ow.P] = w[:, ow.P] * np.exp(1j * ang)
        a = np.abs(w)
        over = a > phys.amp_max
        if over.any():
            w = np.where(over, w * (phys.amp_max / np.maximum(a, 1e-300)), w)
        if samples and step > burn and (step - burn) % stride == 0:
            out.append(w.copy())
    return w, (np.asarray(out) if out else np.empty((0, B, N), dtype=np.complex128))


def install():
    for mod in list(sys.modules.values()):
        if mod is not None and getattr(mod, "langevin", None) is _ORIG:
            setattr(mod, "langevin", langevin)
