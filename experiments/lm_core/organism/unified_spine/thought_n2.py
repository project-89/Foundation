"""
Live THOUGHT, Narrow N2 (`so(3)^16` RK4 `dt=0.20`), & `SO(12)_self` Reflexive Monologue (`unified_spine/thought_n2.py`).

Cures Cold Audit P1-1:
  - Replaces `d452`'s discrete Python `if bool(gate_open): self.h_outer = hs.copy()` latch with a
    **smooth $C^1$ self-clocked sigmoidal onset gate** coupling inner counterfactual rollout to outer
    committed thought (`h_outer <- unit((1 - g) h_outer + g h_inner)`).
  - Runs Wave-24 certified RK4 (`dt = 0.20`) on the `SO(3)^{16}` narrow `N2` geometric bank inside
    the SAME unified organism instance.
  - Runs `EXP-NEXT-18/21` `SO(12)_self` reflexive self-monitoring to drive the smooth voluntary
    speech gate `g_speak ∈ (0, 1)` (assert / ask / abstain confidence without a hard step cliff!).
"""
from __future__ import annotations

import numpy as np

from .config import UnifiedSpineConfig
from .homeostat import smooth_sigmoid
from .state import UnifiedOrganismState, unit_vec


def _skew3(w: np.ndarray) -> np.ndarray:
    """3x3 skew-symmetric matrix `hat(w) ∈ so(3)`."""
    return np.array(
        [
            [0.0, -w[2], w[1]],
            [w[2], 0.0, -w[0]],
            [-w[1], w[0], 0.0],
        ],
        dtype=np.float64,
    )


def _so3_polar(m: np.ndarray) -> np.ndarray:
    """Exact projection onto `SO(3)` (det = +1)."""
    u, _, vt = np.linalg.svd(m)
    r = u @ vt
    if float(np.linalg.det(r)) < 0.0:
        u[:, -1] *= -1.0
        r = u @ vt
    return r


def step_n2_so3_rk4(
    state: UnifiedOrganismState,
    cfg: UnifiedSpineConfig,
    target_rots: np.ndarray | None = None,
) -> dict[str, float]:
    """
    Wave-24 certified RK4 (`dt = 0.20`) Riemannian gradient flow on `SO(3)^{16}` toward strict
    minimum basin `target_rots` (defaults to `I_3^{16}`):
      `dR/dt = -0.5 * (R^T R_tgt - R_tgt^T R) @ R` projected along tangent `so(3)` via RK4.
    """
    n_m = cfg.n2_modes
    dt = float(cfg.n2_rk4_dt)
    tgts = (
        np.broadcast_to(np.eye(3, dtype=np.float64), (n_m, 3, 3))
        if target_rots is None
        else np.asarray(target_rots, dtype=np.float64)
    )

    def _rhs(r_mat: np.ndarray, t_mat: np.ndarray) -> np.ndarray:
        # Riemannian negative gradient of 0.5 * ||R - T||_F^2 = 3 - tr(T^T R)
        # Tangent vector at R: 0.5 * (T R^T - R T^T) R
        skew = 0.5 * (t_mat @ r_mat.T - r_mat @ t_mat.T)
        return skew @ r_mat

    err_before = 0.0
    err_after = 0.0
    max_orth_err = 0.0
    for k in range(n_m):
        rk = state.n2_so3[k].copy()
        tk = tgts[k]
        err_before += float(np.linalg.norm(rk - tk, ord="fro"))
        for _ in range(cfg.n2_rk4_steps):
            k1 = _rhs(rk, tk)
            k2 = _rhs(rk + 0.5 * dt * k1, tk)
            k3 = _rhs(rk + 0.5 * dt * k2, tk)
            k4 = _rhs(rk + dt * k3, tk)
            rk = _so3_polar(rk + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4))
        state.n2_so3[k] = rk
        err_after += float(np.linalg.norm(rk - tk, ord="fro"))
        oe = float(np.max(np.abs(rk.T @ rk - np.eye(3))))
        if oe > max_orth_err:
            max_orth_err = oe

    return {
        "n2_err_before": err_before / float(n_m),
        "n2_err_after": err_after / float(n_m),
        "n2_contraction_ratio": err_after / max(err_before, 1e-12),
        "n2_max_orth_err": max_orth_err,
    }


def step_smooth_thought_and_self_monologue(
    state: UnifiedOrganismState,
    cfg: UnifiedSpineConfig,
    *,
    cue_vec: np.ndarray,
    recalled_vec: np.ndarray,
    peak_coherence: float,
    runner_up_margin: float,
    phase_coherence: float,
) -> dict[str, float]:
    """
    Smooth $C^1$ self-clocked multi-step inner monologue (`THOUGHT` + `SO(12)_self`):
      1. Evolves `h_thought_inner` for `thought_rollout_steps` under the shared `SO(D)` wire
         operator `R_tok` pulled smoothly toward the recalled episode vector `recalled_vec` and
         online Centered EP association `W_ep`.
      2. Computes continuous onset confidence from `(peak_coherence, runner_up_margin, phase_coherence)`
         and smoothly blends into `h_thought_outer` via C^1 logistic gate `g_onset` (NO `if gate_open:`!).
      3. Evolves the `SO(12)_self` reflexive self-monitoring vector on `S^{11}` via a skew-symmetric
         generator driven by `(peak_coherence, runner_up_margin, phase_coherence, T_hom)` and updates
         the continuous voluntary speech gate `g_speak ∈ (0, 1)`!
    """
    cue = unit_vec(cue_vec)
    rec = unit_vec(recalled_vec)

    h_in = unit_vec(0.55 * state.h_thought_inner + 0.45 * cue)
    step_consistencies: list[float] = []
    for _ in range(cfg.thought_rollout_steps):
        # Smooth transport via shared SO(D) wire + live Centered EP pull + recalled anchor pull
        ep_pull = state.W_ep @ h_in
        h_next = unit_vec(0.45 * (state.R_tok @ h_in) + 0.40 * rec + 0.15 * ep_pull)
        step_consistencies.append(float(np.dot(h_next, rec)))
        h_in = h_next

    state.h_thought_inner[:] = h_in
    monologue_consensus = float(np.mean(step_consistencies))

    # Smooth C^1 self-clocked onset gate (ZERO discrete if/else latch!)
    drive = 0.45 * peak_coherence + 0.35 * runner_up_margin + 0.20 * phase_coherence
    g_onset = float(smooth_sigmoid(cfg.thought_onset_sharpness * (drive - cfg.thought_onset_theta)))
    state.h_thought_outer[:] = unit_vec((1.0 - g_onset) * state.h_thought_outer + g_onset * h_in)

    # Evolve SO(12)_self reflexive self-monitoring vector via Cayley orthogonal rotation on S^11
    d_s = cfg.d_self
    skew_s = np.zeros((d_s, d_s), dtype=np.float64)
    # Encode 4 continuous epistemic observables into 4 independent 2x2 skew planes of so(12)
    angles = [
        0.35 * (peak_coherence - 0.5),
        0.45 * (runner_up_margin - 0.12),
        0.30 * (phase_coherence - 0.3),
        0.25 * (monologue_consensus - 0.5),
        0.20 * (float(state.T_hom[0]) - cfg.hom_T_init),
        0.20 * (float(state.q_clause[0])),
    ]
    for idx, ang in enumerate(angles[: d_s // 2]):
        i0 = 2 * idx
        skew_s[i0, i0 + 1] = -ang
        skew_s[i0 + 1, i0] = ang
    eye_s = np.eye(d_s, dtype=np.float64)
    # Exact Cayley orthogonal map Q_self = (I - 0.5 A)^{-1} (I + 0.5 A) ∈ SO(12)
    q_self = np.linalg.solve(eye_s - 0.5 * skew_s, eye_s + 0.5 * skew_s)
    state.s_self[:] = unit_vec(q_self @ state.s_self)

    # Smooth voluntary speech confidence combining C0 coherence, runner-up contrast, phase & monologue
    # Notice this strictly beats a 1-number MaxCosine threshold because ambiguous collisions have
    # high peak_coherence but NEAR-ZERO runner_up_margin!
    speak_logit = (
        6.5 * (peak_coherence - 0.40)
        + 7.5 * (runner_up_margin - 0.06)
        + 2.5 * (phase_coherence - 0.15)
        + 1.5 * (monologue_consensus - 0.40)
    )
    g_speak_new = float(smooth_sigmoid(speak_logit))
    # Smooth leaky update of voluntary speech gate oscillator
    state.g_speak[0] = 0.25 * float(state.g_speak[0]) + 0.75 * g_speak_new

    return {
        "g_onset": g_onset,
        "monologue_consensus": monologue_consensus,
        "g_speak": float(state.g_speak[0]),
        "s_self_norm": float(np.linalg.norm(state.s_self)),
    }
