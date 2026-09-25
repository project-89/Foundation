"""The ONE predict protocol shared by every energy-based arm.

Given a cue, the observed coords are held at their cue values and the arm's energy E is
sampled by plain Euler-Maruyama Langevin at the arm's temperature T (hidden and target coords
start uniform on the circle), n_chains independent chains per item. After n_burn steps, every
`thin` steps the protocol records, for EACH target coord t, the exact one-dimensional
conditional  p(phi_t | all other coords) ∝ exp(-E / T)  evaluated on a fine grid
(grid_per_bin midpoint points per bin) and summed into the n_bins bins. The prediction is the
average of these conditionals over chains and recorded steps (Rao-Blackwellised estimator of
the model's posterior predictive marginal; unbiased for the same quantity the histogram
estimates, with far lower Monte-Carlo variance).

    PREDICT_PROTOCOL: n_chains 16, n_burn 200, n_samp 200, thin 10  (20 records / chain,
                      320 conditionals / item), grid_per_bin 8, estimator 'rao_blackwell'.

The conditional needs only the arm's energy: `generic_cond_logp(energy_fn)` evaluates E with
phi_t replaced by each grid value (works for ANY energy-based arm); arms whose energy is
linear in e^{i phi_t} (all oscillator bodies) use the closed-form local field instead
(`oscillator_cond_logp`, mathematically identical, tested against the generic path).
estimator='histogram' (Laplace pseudo-count `laplace` per bin over the sampled target angles)
is kept as a cross-check only.

Predict-time sampling is never booked into any learning ledger.

Non-oscillator energy-based arms (e.g. the Gaussian twin) call `predict_energy_based` with
their own grad_fn and energy_fn (or cond_logp_fn). For real-valued states set
wrap_state=False and supply a cond_logp_fn that returns the WRAPPED conditional density of
the target angle on the grid (e.g. sum over windings).
"""

from __future__ import annotations

import numpy as np
from scipy.special import logsumexp

from .body import EnergyModel, params_M
from .metrics import to_bin, wrap

PREDICT_PROTOCOL = {
    "n_chains": 16,
    "n_burn": 200,
    "n_samp": 200,
    "thin": 10,
    "grid_per_bin": 8,
    "estimator": "rao_blackwell",   # or 'histogram' (cross-check only)
    "laplace": 0.5,                 # histogram estimator only
    "max_batch": 12000,             # chains per numpy batch (memory only)
}


def protocol(overrides: dict | None = None) -> dict:
    p = dict(PREDICT_PROTOCOL)
    if overrides:
        p.update(overrides)
    return p


def bin_grid(n_bins: int, grid_per_bin: int) -> np.ndarray:
    """Midpoint grid, bin-major: grid[k*gpb + r] lies in bin k."""
    n = n_bins * grid_per_bin
    return -np.pi + (np.arange(n) + 0.5) * (2.0 * np.pi / n)


def generic_cond_logp(energy_fn, T: float):
    """cond_logp(theta (B, n), t, grid (G,)) -> (B, G) unnormalised log p(phi_t = g | rest)."""
    def f(theta, t, grid):
        B = theta.shape[0]
        out = np.empty((B, len(grid)))
        th = theta.copy()
        for k, g in enumerate(grid):
            th[:, t] = g
            out[:, k] = -energy_fn(th) / T
        return out
    return f


def oscillator_cond_logp(params: dict, T: float):
    """Closed-form conditional for the oscillator energy of body.py:
    E = -Re(conj(H_t) e^{i phi_t}) - Re(conj(H2_t) e^{2 i phi_t}) + const(rest),
    H_t = sum_j conj(M_tj) z_j + h_t,  H2_t = sum_j J_tj z_j^2."""
    M = params_M(params)
    Mc = np.conj(M)
    h = params.get("h")
    J = params.get("J")

    def f(theta, t, grid):
        z = np.exp(1j * theta)
        H = z @ Mc[t]                        # sum_j conj(M_tj) z_j (M_tt = 0)
        if h is not None:
            H = H + h[t]
        e1 = np.exp(1j * grid)
        lp = (np.conj(H)[:, None] * e1[None, :]).real
        if J is not None:
            H2 = (z * z) @ J[t]
            lp = lp + (np.conj(H2)[:, None] * (e1 * e1)[None, :]).real
        return lp / T
    return f


def predict_energy_based(grad_fn, n_coords: int, cue, cue_mask, n_bins: int, T: float,
                         dt: float, rng, proto: dict | None = None, cond_logp_fn=None,
                         energy_fn=None, init_fn=None, wrap_state: bool = True) -> np.ndarray:
    """The shared predict protocol. Returns (m, n_target, n_bins) probabilities.

    grad_fn(theta (B, n_coords)) -> dE/dtheta. Coords 0..n_vis-1 are the visible coords.
    cond_logp_fn(theta, t, grid) -> (B, G) unnormalised log conditional of coord t on grid;
    if None it is built from energy_fn with generic_cond_logp.
    """
    pr = protocol(proto)
    cue = np.atleast_2d(np.asarray(cue, dtype=float))
    cue_mask = np.asarray(cue_mask, dtype=bool)
    m, n_vis = cue.shape
    obs = np.flatnonzero(cue_mask)
    tgt = np.flatnonzero(~cue_mask)
    n_t = len(tgt)
    nc = int(pr["n_chains"])
    n_burn, n_samp, thin = int(pr["n_burn"]), int(pr["n_samp"]), int(pr["thin"])
    rb = pr["estimator"] == "rao_blackwell"
    if rb and cond_logp_fn is None:
        if energy_fn is None:
            raise ValueError("rao_blackwell estimator needs cond_logp_fn or energy_fn")
        cond_logp_fn = generic_cond_logp(energy_fn, T)
    gpb = int(pr["grid_per_bin"])
    grid = bin_grid(n_bins, gpb)
    noise = np.sqrt(2.0 * T * dt) if T > 0 else 0.0
    items_per_batch = max(1, int(pr["max_batch"]) // nc)
    acc = np.zeros((m, n_t, n_bins))
    n_rec = 0
    hist_samples = [] if not rb else None
    for i0 in range(0, m, items_per_batch):
        i1 = min(m, i0 + items_per_batch)
        mb = i1 - i0
        B = mb * nc
        theta = (init_fn(B, rng) if init_fn is not None
                 else rng.uniform(-np.pi, np.pi, size=(B, n_coords)))
        theta[:, obs] = np.repeat(cue[i0:i1][:, obs], nc, axis=0)
        free = np.ones((B, n_coords))
        free[:, obs] = 0.0
        batch_samples = []
        n_rec = 0
        for step in range(n_burn + n_samp):
            g = grad_fn(theta)
            theta = theta + free * (-g * dt + noise * rng.standard_normal((B, n_coords)))
            if wrap_state and (step % 50 == 49):
                theta = wrap(theta)
            if step >= n_burn and (step - n_burn) % thin == thin - 1:
                n_rec += 1
                if rb:
                    for k, t in enumerate(tgt):
                        lp = cond_logp_fn(theta, t, grid)                  # (B, G)
                        lp = lp - logsumexp(lp, axis=1, keepdims=True)
                        pb = np.exp(lp).reshape(B, n_bins, gpb).sum(-1)    # (B, n_bins)
                        acc[i0:i1, k] += pb.reshape(mb, nc, n_bins).sum(1)
                else:
                    batch_samples.append(wrap(theta[:, tgt]).reshape(mb, nc, n_t))
        if not rb:
            hist_samples.append(np.stack(batch_samples, axis=2).reshape(mb, -1, n_t))
    if rb:
        probs = acc / (nc * n_rec)
        return probs / probs.sum(-1, keepdims=True)
    samples = np.concatenate(hist_samples, axis=0)
    return histogram_probs(samples, n_bins, float(pr["laplace"]))


def histogram_probs(samples: np.ndarray, n_bins: int, laplace: float = 0.5) -> np.ndarray:
    """(m, S, n_target) angle samples -> (m, n_target, n_bins) Laplace-smoothed probabilities."""
    m, S, n_t = samples.shape
    b = to_bin(samples, n_bins)
    flat = (np.arange(m)[:, None, None] * n_t + np.arange(n_t)[None, None, :]) * n_bins + b
    counts = np.bincount(flat.ravel(), minlength=m * n_t * n_bins).reshape(m, n_t, n_bins)
    return (counts + laplace) / (S + laplace * n_bins)


def predict_oscillator(params: dict, n_vis: int, cue, cue_mask, n_bins: int, rng, T: float,
                       dt: float, proto: dict | None = None, generic: bool = False) -> np.ndarray:
    """Predict protocol for any oscillator-body arm with parameters `params` (see body.py).

    generic=True uses the generic energy-grid conditional (slow; for cross-checks)."""
    model = EnergyModel(params)
    n_coords = params["K"].shape[0]
    cond = None if generic else oscillator_cond_logp(params, T)
    return predict_energy_based(model.grad, n_coords, cue, cue_mask, n_bins, T, dt, rng, proto,
                                cond_logp_fn=cond, energy_fn=model.energy)
