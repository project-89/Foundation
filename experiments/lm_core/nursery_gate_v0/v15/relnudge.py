"""d182: the phase-relative EP nudge. The organism's nudge drives each output toward the code's ABSOLUTE phase,
(nu/16) e^{i code_l} (organism_w1.langevin): the energy -(nu/16) Re sum_l conj(w_l) e^{i code_l}. The mouth reads the
outputs up to a global phase (decode is global-phase invariant). Here the nudge is the gradient of the phase-invariant
overlap, H_nudge = -(nu/16) |S|, S = sum_l w_l e^{-i code_l}: the force on output l is (nu/16) e^{i(code_l + arg S)},
the code rotated to the outputs' current global phase. It is an energy term, so the settle samples the Gibbs law of
H + H_nudge and the EP contrast estimates the gradient of the phase-invariant loss (FiniteTempEP's identity applies
unchanged). Equivalent to coupling the outputs through the code pattern to one free-phase reference oscillator.
DESIGN.md 8.9: with absolute targets, cues that share a register write bonds referenced to their own hidden phases
and interfere; with the relative target a shared register's writes add along its existing bond.
langevin_rel is organism_w1.langevin with only the L drive changed (recomputed every step when a target is given)."""
import math
import numpy as np
import organism_w1 as ow
v05 = ow.v05
P, L = ow.P, ow.L


def langevin_rel(w0, org, rng, steps, cue=None, cue_mask=None, target=None, nudge=0.0, burn_in=None, samples=0,
                 stride=1, mu_extra=None, alpha=0.0):
    """alpha: weight of the absolute nudge in the mixed energy -(nu/16)[alpha Re(conj S) + (1 - alpha) |S|]; 0 is the
    pure phase-relative nudge. The absolute part breaks the U(1) symmetry of the first writes."""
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
    rel = target is not None and nudge != 0.0
    if rel:
        code = np.exp(1j * np.asarray(target))            # (B, 16)
    T = org.T
    for step in range(1, steps + 1):
        if rel:
            S = np.sum(w[:, L] * np.conj(code), axis=1, keepdims=True)
            drive[:, L] = (nudge / 16.0) * code * (alpha + (1.0 - alpha) * np.exp(1j * np.angle(S)))
        f = ow.fast_drift(w, C, mu, g, s, b.lam, onehot) + drive
        if T is not None:
            dL, dP = ow.triad_drift(w, T)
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


def settle_gated_rel(*args, mu_extra=None, **kw):
    """learner_v015.settle_gated with langevin_rel (kw alpha passes through)."""
    gu = getattr(mu_extra, 'gate_units', None)
    if gu is None:
        return langevin_rel(*args, mu_extra=mu_extra, **kw)
    org = args[1]
    C0 = org.C; C = C0.copy(); C[gu, :] = 0.0; C[:, gu] = 0.0; org.C = C
    try:
        return langevin_rel(*args, mu_extra=np.asarray(mu_extra), **kw)
    finally:
        org.C = C0


def langevin_regref(w0, org, rng, steps, cue=None, cue_mask=None, target=None, nudge=0.0, burn_in=None, samples=0,
                    stride=1, mu_extra=None, ref_units=None, a_ref=1.85):
    """d182b: the REGISTER-REFERENCED nudge. The target enters as a temporary coupling between the engaged register's
    hidden units and the outputs along the code pattern: H_nudge = -(nu/16) Re sum_l conj(w_l) e^{i code_l} hbar,
    hbar = mean_{h in ref_units} w_h / a_ref. The force on output l is (nu/16) e^{i code_l} hbar (the code rotated to
    the register's own phase); the reciprocal force on each reference unit is (nu/16)/(a_ref |ref|) sum_l e^{-i code_l}
    w_l (negligible next to the cue drive, kept so the settle stays a gradient system and EP stays exact). A cue that
    drives the register at hidden phase phi then writes the bond increment e^{i(code_l + phi - phi)} = e^{i code_l}: every
    cue sharing the register writes the same direction, from the first write (no symmetry breaking, unlike the
    phase-relative nudge)."""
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
    ref = target is not None and nudge != 0.0 and ref_units is not None and len(ref_units)
    if ref:
        code = np.exp(1j * np.asarray(target))            # (B, 16)
        ru = np.asarray(ref_units)
        k = nudge / 16.0
    T = org.T
    for step in range(1, steps + 1):
        f = ow.fast_drift(w, C, mu, g, s, b.lam, onehot) + drive
        if ref:
            hbar = w[:, ru].mean(axis=1, keepdims=True) / a_ref
            f[:, L] += k * code * hbar
            f[:, ru] += (k / (a_ref * len(ru))) * np.sum(np.conj(code) * w[:, L], axis=1, keepdims=True)
        if T is not None:
            dL, dP = ow.triad_drift(w, T)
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


def settle_gated_regref(*args, mu_extra=None, **kw):
    """learner_v015.settle_gated with langevin_regref (kw ref_units, a_ref pass through)."""
    gu = getattr(mu_extra, 'gate_units', None)
    if gu is None:
        return langevin_regref(*args, mu_extra=mu_extra, **kw)
    org = args[1]
    C0 = org.C; C = C0.copy(); C[gu, :] = 0.0; C[:, gu] = 0.0; org.C = C
    try:
        return langevin_regref(*args, mu_extra=np.asarray(mu_extra), **kw)
    finally:
        org.C = C0
