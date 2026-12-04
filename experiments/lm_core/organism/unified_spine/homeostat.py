"""
Smooth C^1 Continuous Differential C4 Homeostat & 2-Tick Temporal Persistence (`unified_spine/homeostat.py`).

Cures Cold Audit P1-1 & P0-2:
  - DELETES `d450`'s offline 2D Lloyd 3-means lookup table and `_nearest_cluster_3` hand-unrolled argmin!
  - Implements genuine smooth C^1 differential homeostatic equations `(dT/dt, dh_bar/dt)` driven by
    continuous oscillator activity fraction, entropy proxy, and strictly causal no-rewind cooling.
  - Preserves `d450` `TEMPORAL-1` 2-tick persistence onset filtering cleanly via continuous smooth traces.
"""
from __future__ import annotations

import numpy as np

from .config import UnifiedSpineConfig
from .state import UnifiedOrganismState


def smooth_sigmoid(x: np.ndarray | float) -> np.ndarray | float:
    """Numerically stable C^infty logistic sigmoid."""
    arr = np.asarray(x, dtype=np.float64)
    out = np.where(
        arr >= 0.0,
        1.0 / (1.0 + np.exp(-np.clip(arr, -60.0, 60.0))),
        np.exp(np.clip(arr, -60.0, 60.0)) / (1.0 + np.exp(np.clip(arr, -60.0, 60.0))),
    )
    return float(out) if np.ndim(x) == 0 else out


def smooth_clamp(x: float, lo: float, hi: float) -> float:
    """Smooth C^1 tanh-bounded mapping into (lo, hi) with unit slope at midpoint."""
    mid = 0.5 * (lo + hi)
    half = 0.5 * (hi - lo)
    return float(mid + half * np.tanh((x - mid) / max(half, 1e-9)))


def step_continuous_homeostat(
    state: UnifiedOrganismState,
    cfg: UnifiedSpineConfig,
    *,
    lit_fraction: float,
    coherence_peak: float,
    energy_proxy: float,
) -> dict[str, float]:
    """
    One smooth C^1 differential step of the C4 Homeostat (strictly causal, zero rewind, zero lookup table!):
      - `dT/dt = -alpha_T * (T - T_target)` where high coherence / settling cools `T` smoothly,
        and high uncertainty (`1 - coherence_peak`) warms `T` smoothly for exploration.
      - `dh_bar/dt = -alpha_h * (h_bar - h_bar_target)` where over-activation (`lit_fraction > target`)
        raises threshold `h_bar` smoothly to prevent runaway seizure, and silence lowers `h_bar`.
    """
    t_cur = float(state.T_hom[0])
    hb_cur = float(state.h_bar_hom[0])
    e_ema = float(state.hom_energy_ema[0])

    # Smooth causal EMA of energy proxy (no rewind!)
    e_new = 0.70 * e_ema + 0.30 * float(energy_proxy)
    e_rate = float(energy_proxy) - e_ema
    state.hom_energy_ema[0] = e_new

    # Smooth C^1 homeostatic targets (zero discrete if/else cluster table!)
    uncert = float(smooth_sigmoid(4.0 * (0.55 - coherence_peak)))
    cool_drive = float(smooth_sigmoid(3.0 * (-e_rate)))
    t_target_raw = cfg.hom_T_min + (cfg.hom_T_max - cfg.hom_T_min) * (0.65 * uncert + 0.35 * (1.0 - cool_drive))
    t_target = smooth_clamp(t_target_raw, cfg.hom_T_min, cfg.hom_T_max)

    over_act = float(lit_fraction) - cfg.hom_target_lit_frac
    hb_target_raw = cfg.hom_h_bar_init + 0.45 * np.tanh(3.0 * over_act) + 0.08 * (coherence_peak - 0.5)
    hb_target = smooth_clamp(hb_target_raw, cfg.hom_h_bar_min, cfg.hom_h_bar_max)

    # First-order smooth Euler relaxation (guaranteed bounded & C^1!)
    t_next = t_cur + cfg.hom_alpha_T * (t_target - t_cur)
    hb_next = hb_cur + cfg.hom_alpha_h * (hb_target - hb_cur)

    state.T_hom[0] = float(t_next)
    state.h_bar_hom[0] = float(hb_next)

    return {
        "T_hom": float(t_next),
        "h_bar_hom": float(hb_next),
        "hom_energy_ema": float(e_new),
        "lit_fraction": float(lit_fraction),
    }


def step_temporal_persistence_gate(
    state: UnifiedOrganismState,
    signal_strength: float,
    *,
    theta: float = 0.55,
    sharpness: float = 10.0,
) -> float:
    """
    Smooth C^1 2-tick temporal persistence onset gate (`d450` `TEMPORAL-1`):
      - Shifts continuous 2-tick trace `[prev, curr] <- [curr, signal_strength]`.
      - Fires strongly ONLY when BOTH consecutive ticks persist above `theta`:
          `g_persist = sigmoid(k*(s_{t-1} - theta)) * sigmoid(k*(s_t - theta))`
      - Rejects 1-tick transient impulses cleanly while passing genuine persistent signals!
    """
    prev = float(state.temp_onset_trace[1])
    curr = float(signal_strength)
    state.temp_onset_trace[0] = prev
    state.temp_onset_trace[1] = curr
    g0 = float(smooth_sigmoid(sharpness * (prev - theta)))
    g1 = float(smooth_sigmoid(sharpness * (curr - theta)))
    return float(g0 * g1)
