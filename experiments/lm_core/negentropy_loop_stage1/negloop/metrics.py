"""Metrics shared by every arm (identical scoring for all arms).

  to_bin(x, n_bins)            bin = floor((x + pi) / (2 pi) * n_bins) mod n_bins, x wrapped first
  predictive_info_bits(probs, true_targets, prior_probs)
      mean over items and target coords of  log2 p(bin_true) - log2 prior(bin_true),
      after flooring EVERY probability (model and prior) at 1e-4 and renormalising.
  empirical_prior(stream, target_idx, n_bins)  Laplace-smoothed marginal bin distribution of the
      target coords over the TRAIN stream (the prior every arm is scored against).
  circular_error(probs, true_targets)  |wrap(circular mean of predictive - true)|, radians.
  bayes_ceiling(world, cue, cue_mask, true_targets, prior)  info of the exact posterior predictive.
  exact_kl_bits(model_energy_fn, world, ...)  KL(world || model marginal) in bits by grid
      quadrature (tiny configs only: n_vis + n_hid <= 4).
"""

from __future__ import annotations

import numpy as np
from scipy.special import logsumexp

TWO_PI = 2.0 * np.pi
PROB_FLOOR = 1e-4


def wrap(x):
    return (np.asarray(x, dtype=float) + np.pi) % TWO_PI - np.pi


def to_bin(x, n_bins: int = 16) -> np.ndarray:
    """Uniform bins on the circle: floor((x + pi) / (2 pi) * n_bins) mod n_bins."""
    xw = wrap(x)
    b = np.floor((xw + np.pi) / TWO_PI * n_bins).astype(np.int64)
    return np.mod(b, n_bins)


def bin_edges(n_bins: int = 16) -> np.ndarray:
    return -np.pi + TWO_PI * np.arange(n_bins + 1) / n_bins


def bin_centers(n_bins: int = 16) -> np.ndarray:
    e = bin_edges(n_bins)
    return 0.5 * (e[:-1] + e[1:])


def floor_renorm(p, floor: float = PROB_FLOOR) -> np.ndarray:
    p = np.maximum(np.asarray(p, dtype=float), floor)
    return p / p.sum(-1, keepdims=True)


def predictive_info_items(probs, true_targets, prior_probs) -> np.ndarray:
    """Per-(item, target coord) information in bits, shape (m, n_target)."""
    probs = floor_renorm(probs)
    m, n_t, n_bins = probs.shape
    prior = floor_renorm(np.broadcast_to(np.asarray(prior_probs, dtype=float), (n_t, n_bins)))
    b = to_bin(np.asarray(true_targets).reshape(m, n_t), n_bins)
    p_true = np.take_along_axis(probs, b[:, :, None], axis=2)[:, :, 0]
    q_true = prior[np.arange(n_t)[None, :], b]
    return np.log2(p_true) - np.log2(q_true)


def predictive_info_bits(probs, true_targets, prior_probs) -> float:
    """Mean predictive information in bits per target coordinate (see module doc)."""
    return float(np.mean(predictive_info_items(probs, true_targets, prior_probs)))


def info_summary(probs, true_targets, prior_probs) -> dict:
    """Mean, standard error (over items), and per-coordinate means."""
    it = predictive_info_items(probs, true_targets, prior_probs)
    per_item = it.mean(1)
    return {
        "bits": float(per_item.mean()),
        "se": float(per_item.std(ddof=1) / np.sqrt(len(per_item))) if len(per_item) > 1 else float("nan"),
        "per_coord": [float(v) for v in it.mean(0)],
        "n_items": int(len(per_item)),
    }


def paired_info_diff(probs_a, probs_b, true_targets, prior_probs) -> dict:
    """Paired difference (a - b) in bits with SE over items (same test items)."""
    a = predictive_info_items(probs_a, true_targets, prior_probs).mean(1)
    b = predictive_info_items(probs_b, true_targets, prior_probs).mean(1)
    d = a - b
    return {"diff": float(d.mean()), "se": float(d.std(ddof=1) / np.sqrt(len(d)))}


def empirical_prior(stream, target_idx, n_bins: int = 16, alpha: float = 1.0) -> np.ndarray:
    """Laplace-smoothed marginal bin distribution of each target coord over a stream.

    Returns (n_target, n_bins).
    """
    s = np.asarray(stream)
    tgt = np.asarray(target_idx)
    b = to_bin(s[:, tgt], n_bins)
    out = np.zeros((len(tgt), n_bins))
    for k in range(len(tgt)):
        out[k] = np.bincount(b[:, k], minlength=n_bins) + alpha
    return out / out.sum(1, keepdims=True)


def circular_error(probs, true_targets) -> float:
    """Mean absolute circular error (radians) of the predictive circular mean (bin centres)."""
    probs = np.asarray(probs, dtype=float)
    n_bins = probs.shape[-1]
    c = np.exp(1j * bin_centers(n_bins))
    mean_ang = np.angle(np.sum(probs * c, axis=-1))
    err = np.abs(wrap(mean_ang - np.asarray(true_targets)))
    return float(np.mean(err))


def log_score_bits(probs, true_targets) -> float:
    """Mean log2 p(bin_true) after the common floor (a proper score; higher is better)."""
    probs = floor_renorm(probs)
    m, n_t, n_bins = probs.shape
    b = to_bin(np.asarray(true_targets).reshape(m, n_t), n_bins)
    return float(np.mean(np.log2(np.take_along_axis(probs, b[:, :, None], axis=2))))


def bayes_ceiling(world, cue, cue_mask, true_targets, prior_probs, n_bins: int = 16) -> dict:
    """Information of the exact posterior predictive of the generating world."""
    probs = world.bayes_predict(cue, cue_mask, n_bins)
    return info_summary(probs, true_targets, prior_probs)


# ---------------------------------------------------------------------------
# Exact KL(world || model marginal) by grid quadrature (sanity instrument)
# ---------------------------------------------------------------------------


def torus_grid(n_dim: int, G: int) -> np.ndarray:
    th = -np.pi + TWO_PI * np.arange(G) / G
    mesh = np.meshgrid(*([th] * n_dim), indexing="ij")
    return np.stack([m.ravel() for m in mesh], axis=1)


def exact_kl_bits(model_energy_fn, world, T: float = 1.0, grid: int = 24, n_hid: int = 0,
                  n_vis: int | None = None) -> float:
    """KL(world || model visible marginal) in bits, by uniform-grid quadrature on the torus.

    model_energy_fn(phi) -> E, phi of shape (M, n_vis + n_hid) (visible coords first);
    the model is p(v) ∝ ∫ exp(-E(v, h) / T) dh. world must provide log_density(x) for clean
    visible patterns. For smooth periodic integrands the uniform grid is spectrally accurate.
    Intended for n_vis + n_hid <= 4 (grid 24-32 per coordinate).
    """
    if n_vis is None:
        n_vis = world.n_vis
    n = n_vis + n_hid
    if n > 4:
        raise ValueError("exact_kl_bits is a tiny-config instrument (n_vis + n_hid <= 4)")
    X = torus_grid(n, grid)
    logw = -model_energy_fn(X) / T
    if n_hid > 0:
        logw = logsumexp(logw.reshape((grid ** n_vis, grid ** n_hid)), axis=1)
    logp = logw - logsumexp(logw)
    V = torus_grid(n_vis, grid)
    logq_raw = world.log_density(V)
    logq = logq_raw - logsumexp(logq_raw)
    q = np.exp(logq)
    return float(np.sum(q * (logq - logp)) / np.log(2.0))
