"""Dev body element (physics track D24): a PACEMAKER phase reference. A weak constant field eps * e^{i0} on every hidden
(register) unit, present in wake AND sleep (org.pacemaker_eps). Motivation (D23e): register keys store their cue only up
to a global phase (U(1) gauge); the charge-(1,-1,-1) triadic organ needs absolute phases; one absolute reference pins
the recall gauge. Organisms without pacemaker_eps run the ORIGINAL organism_w1.langevin (exact regression).
install() rebinds every module-level reference to the original langevin (call it in each worker)."""
import math
import sys
import numpy as np
import organism_w1 as ow

_ORIG = ow.langevin


def langevin(w0, org, rng, steps, cue=None, cue_mask=None, target=None, nudge=0.0, burn_in=None, samples=0,
             stride=1, mu_extra=None):
    eps = getattr(org, "pacemaker_eps", 0.0)
    if not eps:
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
    if cue is not None:
        drive[:, ow.P] = phys.clamp_strength * np.where(cue_mask, np.exp(1j * cue), 0.0)
    if target is not None and nudge != 0.0:
        drive[:, ow.L] = (nudge / 16.0) * np.exp(1j * target)
    drive[:, b.hidden] += eps                                   # the pacemaker: phase-0 reference field on hidden units
    T = org.T
    for step in range(1, steps + 1):
        f = ow.fast_drift(w, C, mu, g, s, b.lam, onehot) + drive
        if T is not None:
            dL, dP = ow.triad_drift(w, T)
            f[:, ow.L] += dL
            f[:, ow.P] += dP
        w = w + phys.dt * f + scale * (rng.standard_normal((B, N)) + 1j * rng.standard_normal((B, N)))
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
