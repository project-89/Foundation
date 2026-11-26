"""
SU(2) Quaternion Resonant Organism `v2.4-sym` Kernel (`su2_shared_twin_revision/`)
==================================================================================

Isolated inside `/Users/parzival/workspace/foundation-scratch/su2_shared_twin_revision/`.
Strictly read-only with respect to all git repositories and prior scratch directories
(`su2_organism_v2_1/`, `su2_pattern_sep/`, `su2_pattern_sep_ablation/`, `su2_pattern_sep_v2_3/`).

Extends `su2_organism_v23.py` with:
  1. Exact per-call `first_agree_step` histogram (`comp_first_agree_hist`, length `comp_steps + 1`)
     inside `_nb_step_competition_v24` (pure read-only observer; closes Opus's Test 4 censoring note).
  2. Mechanistic ablation knobs for shared-twin revision asymmetry:
       - `key_inertia_rate`: homeostatic key inertia `eff_lr = pos_key_lr / (1 + key_inertia_rate * reg_pos_trace[m])`
         so mature registers converge toward an equal-mass spherical centroid of their rewarded cues
         instead of forgetting older occupants.
       - `freeze_ema_after_commit`: freezes `reg_pos_match` once `reg_pos_trace >= commit_thresh` (ablation).
  3. Purely local physical bidirectional shared-basin splitting (`enable_sym_twin_split`):
       - Tracks two purely register-local rewarded-match envelope scalars after commitment:
         `reg_match_peak[m]` (upper envelope of rewarded matches) and `reg_match_floor[m]`
         (lower envelope / running minimum of committed rewarded matches).
       - A single-cue register exhibits narrow rewarded-match spread (`peak - floor` small, ~0.04-0.06),
         whereas a shared multi-cue basin exhibits wide spread (~0.16-0.22 when a second cue at ov=0.80
         joins with positive reward).
       - Under negative reward (`psep_reward == 0`) on a committed shared basin whose key sits near
         the spherical midpoint `k_mid` (via homeostatic key inertia), `-r_perp(c*)` points directly
         toward the absent partner twin `p` for EITHER older World-A or recent World-B revisions!
         Repelling along `-r_perp(c*)` rotates `k_m` onto the absent partner `p`, and tightening
         `reg_theta[m]` against the post-repulsion match evicts `c*` onto a free register while
         preserving `p` intact on `m`.
  4. 100% bit-exact parity:
       - With `enable_pattern_sep=False`: bit-identical (`np.array_equal`) to frozen `v2.1`.
       - With `key_inertia_rate=0.0, freeze_ema_after_commit=False, enable_sym_twin_split=False`:
         bit-identical (`np.array_equal`) to `su2_organism_v23.py` (`full_v2_2` and `v2.3-dg`).
"""

from __future__ import annotations

import math
import pickle
from dataclasses import dataclass
from typing import Callable

import numpy as np
from numba import njit


# =============================================================================
# Numba-Compiled Exact Quaternion Step Kernels
# =============================================================================

@njit(cache=True)
def _phi1(x: float) -> float:
    """Exact (1 - exp(-x)) / x with Taylor branch for small x >= 0."""
    if x < 1e-6:
        return 1.0 - 0.5 * x + (x * x) / 6.0
    return (1.0 - math.exp(-x)) / x


@njit(cache=True)
def _nb_relax_full_body(
    q_init: np.ndarray,
    Q: np.ndarray,
    drive: np.ndarray,
    mu_tot: np.ndarray,
    g_vec: np.ndarray,
    s_vec: np.ndarray,
    mouth_start: int,
    mouth_end: int,
    has_nudge: bool,
    is_pos: bool,
    beta: float,
    neg_scale: float,
    chosen_code: np.ndarray,
    dt: float,
    max_steps: int,
    tol: float,
    amp_max: float,
):
    """Exact local-exponential (ETD2 / integrating-factor) relaxation of the full body."""
    N = q_init.shape[0]
    W = mouth_start
    H0 = mouth_end
    q = q_init.copy()
    c_vec = np.empty((N, 4), dtype=np.float64)
    qm = np.empty((N, 4), dtype=np.float64)
    cm_vec = np.empty((N, 4), dtype=np.float64)
    d1_vec = np.empty(N, dtype=np.float64)
    hdt = 0.5 * dt
    res = 1e9
    steps_taken = 0

    for step in range(max_steps):
        res = 0.0
        for i in range(W):
            x0 = q[i, 0]; x1 = q[i, 1]; x2 = q[i, 2]; x3 = q[i, 3]
            rho = x0 * x0 + x1 * x1 + x2 * x2 + x3 * x3
            gn_full = mu_tot[i] + g_vec[i] * rho - s_vec[i] * rho * rho
            c0 = drive[i, 0]; c1 = drive[i, 1]; c2 = drive[i, 2]; c3 = drive[i, 3]
            for j in range(H0, N):
                a0 = Q[i, j, 0]; a1 = Q[i, j, 1]; a2 = Q[i, j, 2]; a3 = Q[i, j, 3]
                if a0 == 0.0 and a1 == 0.0 and a2 == 0.0 and a3 == 0.0:
                    continue
                b0 = q[j, 0]; b1 = q[j, 1]; b2 = q[j, 2]; b3 = q[j, 3]
                c0 += a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3
                c1 += a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2
                c2 += a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1
                c3 += a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0
            f0 = gn_full * x0 + c0; f1 = gn_full * x1 + c1; f2 = gn_full * x2 + c2; f3 = gn_full * x3 + c3
            if abs(f0) > res: res = abs(f0)
            if abs(f1) > res: res = abs(f1)
            if abs(f2) > res: res = abs(f2)
            if abs(f3) > res: res = abs(f3)
            if gn_full < 0.0:
                d1_vec[i] = -gn_full
                c_vec[i, 0] = c0; c_vec[i, 1] = c1; c_vec[i, 2] = c2; c_vec[i, 3] = c3
            else:
                d1_vec[i] = 0.0
                c_vec[i, 0] = f0; c_vec[i, 1] = f1; c_vec[i, 2] = f2; c_vec[i, 3] = f3

        for i in range(W, H0):
            x0 = q[i, 0]; x1 = q[i, 1]; x2 = q[i, 2]; x3 = q[i, 3]
            rho = x0 * x0 + x1 * x1 + x2 * x2 + x3 * x3
            gn_full = mu_tot[i] + g_vec[i] * rho - s_vec[i] * rho * rho
            c0 = drive[i, 0]; c1 = drive[i, 1]; c2 = drive[i, 2]; c3 = drive[i, 3]
            for j in range(H0, N):
                a0 = Q[i, j, 0]; a1 = Q[i, j, 1]; a2 = Q[i, j, 2]; a3 = Q[i, j, 3]
                if a0 == 0.0 and a1 == 0.0 and a2 == 0.0 and a3 == 0.0:
                    continue
                b0 = q[j, 0]; b1 = q[j, 1]; b2 = q[j, 2]; b3 = q[j, 3]
                c0 += a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3
                c1 += a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2
                c2 += a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1
                c3 += a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0
            if has_nudge:
                idx = i - W
                if is_pos:
                    c0 -= beta * (x0 - chosen_code[idx, 0])
                    c1 -= beta * (x1 - chosen_code[idx, 1])
                    c2 -= beta * (x2 - chosen_code[idx, 2])
                    c3 -= beta * (x3 - chosen_code[idx, 3])
                else:
                    bn = beta * neg_scale
                    c0 -= bn * chosen_code[idx, 0]
                    c1 -= bn * chosen_code[idx, 1]
                    c2 -= bn * chosen_code[idx, 2]
                    c3 -= bn * chosen_code[idx, 3]
            f0 = gn_full * x0 + c0; f1 = gn_full * x1 + c1; f2 = gn_full * x2 + c2; f3 = gn_full * x3 + c3
            if abs(f0) > res: res = abs(f0)
            if abs(f1) > res: res = abs(f1)
            if abs(f2) > res: res = abs(f2)
            if abs(f3) > res: res = abs(f3)
            if gn_full < 0.0:
                d1_vec[i] = -gn_full
                c_vec[i, 0] = c0; c_vec[i, 1] = c1; c_vec[i, 2] = c2; c_vec[i, 3] = c3
            else:
                d1_vec[i] = 0.0
                c_vec[i, 0] = f0; c_vec[i, 1] = f1; c_vec[i, 2] = f2; c_vec[i, 3] = f3

        for i in range(H0, N):
            x0 = q[i, 0]; x1 = q[i, 1]; x2 = q[i, 2]; x3 = q[i, 3]
            rho = x0 * x0 + x1 * x1 + x2 * x2 + x3 * x3
            gn_full = mu_tot[i] + g_vec[i] * rho - s_vec[i] * rho * rho
            c0 = drive[i, 0]; c1 = drive[i, 1]; c2 = drive[i, 2]; c3 = drive[i, 3]
            for j in range(H0):
                a0 = Q[i, j, 0]; a1 = Q[i, j, 1]; a2 = Q[i, j, 2]; a3 = Q[i, j, 3]
                if a0 == 0.0 and a1 == 0.0 and a2 == 0.0 and a3 == 0.0:
                    continue
                b0 = q[j, 0]; b1 = q[j, 1]; b2 = q[j, 2]; b3 = q[j, 3]
                c0 += a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3
                c1 += a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2
                c2 += a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1
                c3 += a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0
            f0 = gn_full * x0 + c0; f1 = gn_full * x1 + c1; f2 = gn_full * x2 + c2; f3 = gn_full * x3 + c3
            if abs(f0) > res: res = abs(f0)
            if abs(f1) > res: res = abs(f1)
            if abs(f2) > res: res = abs(f2)
            if abs(f3) > res: res = abs(f3)
            if gn_full < 0.0:
                d1_vec[i] = -gn_full
                c_vec[i, 0] = c0; c_vec[i, 1] = c1; c_vec[i, 2] = c2; c_vec[i, 3] = c3
            else:
                d1_vec[i] = 0.0
                c_vec[i, 0] = f0; c_vec[i, 1] = f1; c_vec[i, 2] = f2; c_vec[i, 3] = f3

        steps_taken = step + 1
        if res < tol:
            break

        for i in range(N):
            d = d1_vec[i]
            eh = math.exp(-d * hdt)
            ph = hdt * _phi1(d * hdt)
            qm[i, 0] = eh * q[i, 0] + ph * c_vec[i, 0]
            qm[i, 1] = eh * q[i, 1] + ph * c_vec[i, 1]
            qm[i, 2] = eh * q[i, 2] + ph * c_vec[i, 2]
            qm[i, 3] = eh * q[i, 3] + ph * c_vec[i, 3]

        for i in range(W):
            x0 = qm[i, 0]; x1 = qm[i, 1]; x2 = qm[i, 2]; x3 = qm[i, 3]
            rho = x0 * x0 + x1 * x1 + x2 * x2 + x3 * x3
            gn_m = mu_tot[i] + g_vec[i] * rho - s_vec[i] * rho * rho
            c0 = drive[i, 0]; c1 = drive[i, 1]; c2 = drive[i, 2]; c3 = drive[i, 3]
            for j in range(H0, N):
                a0 = Q[i, j, 0]; a1 = Q[i, j, 1]; a2 = Q[i, j, 2]; a3 = Q[i, j, 3]
                if a0 == 0.0 and a1 == 0.0 and a2 == 0.0 and a3 == 0.0:
                    continue
                b0 = qm[j, 0]; b1 = qm[j, 1]; b2 = qm[j, 2]; b3 = qm[j, 3]
                c0 += a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3
                c1 += a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2
                c2 += a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1
                c3 += a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0
            if gn_m < 0.0:
                dm = -gn_m; ef = math.exp(-dm * dt); pf = dt * _phi1(dm * dt)
                y0 = ef * q[i, 0] + pf * c0; y1 = ef * q[i, 1] + pf * c1; y2 = ef * q[i, 2] + pf * c2; y3 = ef * q[i, 3] + pf * c3
            else:
                y0 = q[i, 0] + dt * (gn_m * x0 + c0); y1 = q[i, 1] + dt * (gn_m * x1 + c1); y2 = q[i, 2] + dt * (gn_m * x2 + c2); y3 = q[i, 3] + dt * (gn_m * x3 + c3)
            nr = math.sqrt(y0 * y0 + y1 * y1 + y2 * y2 + y3 * y3)
            if nr > amp_max:
                sc = amp_max / nr; y0 *= sc; y1 *= sc; y2 *= sc; y3 *= sc
            cm_vec[i, 0] = y0; cm_vec[i, 1] = y1; cm_vec[i, 2] = y2; cm_vec[i, 3] = y3

        for i in range(W, H0):
            x0 = qm[i, 0]; x1 = qm[i, 1]; x2 = qm[i, 2]; x3 = qm[i, 3]
            rho = x0 * x0 + x1 * x1 + x2 * x2 + x3 * x3
            gn_m = mu_tot[i] + g_vec[i] * rho - s_vec[i] * rho * rho
            c0 = drive[i, 0]; c1 = drive[i, 1]; c2 = drive[i, 2]; c3 = drive[i, 3]
            for j in range(H0, N):
                a0 = Q[i, j, 0]; a1 = Q[i, j, 1]; a2 = Q[i, j, 2]; a3 = Q[i, j, 3]
                if a0 == 0.0 and a1 == 0.0 and a2 == 0.0 and a3 == 0.0:
                    continue
                b0 = qm[j, 0]; b1 = qm[j, 1]; b2 = qm[j, 2]; b3 = qm[j, 3]
                c0 += a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3
                c1 += a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2
                c2 += a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1
                c3 += a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0
            if has_nudge:
                idx = i - W
                if is_pos:
                    c0 -= beta * (x0 - chosen_code[idx, 0])
                    c1 -= beta * (x1 - chosen_code[idx, 1])
                    c2 -= beta * (x2 - chosen_code[idx, 2])
                    c3 -= beta * (x3 - chosen_code[idx, 3])
                else:
                    bn = beta * neg_scale
                    c0 -= bn * chosen_code[idx, 0]
                    c1 -= bn * chosen_code[idx, 1]
                    c2 -= bn * chosen_code[idx, 2]
                    c3 -= bn * chosen_code[idx, 3]
            if gn_m < 0.0:
                dm = -gn_m; ef = math.exp(-dm * dt); pf = dt * _phi1(dm * dt)
                y0 = ef * q[i, 0] + pf * c0; y1 = ef * q[i, 1] + pf * c1; y2 = ef * q[i, 2] + pf * c2; y3 = ef * q[i, 3] + pf * c3
            else:
                y0 = q[i, 0] + dt * (gn_m * x0 + c0); y1 = q[i, 1] + dt * (gn_m * x1 + c1); y2 = q[i, 2] + dt * (gn_m * x2 + c2); y3 = q[i, 3] + dt * (gn_m * x3 + c3)
            nr = math.sqrt(y0 * y0 + y1 * y1 + y2 * y2 + y3 * y3)
            if nr > amp_max:
                sc = amp_max / nr; y0 *= sc; y1 *= sc; y2 *= sc; y3 *= sc
            cm_vec[i, 0] = y0; cm_vec[i, 1] = y1; cm_vec[i, 2] = y2; cm_vec[i, 3] = y3

        for i in range(H0, N):
            x0 = qm[i, 0]; x1 = qm[i, 1]; x2 = qm[i, 2]; x3 = qm[i, 3]
            rho = x0 * x0 + x1 * x1 + x2 * x2 + x3 * x3
            gn_m = mu_tot[i] + g_vec[i] * rho - s_vec[i] * rho * rho
            c0 = drive[i, 0]; c1 = drive[i, 1]; c2 = drive[i, 2]; c3 = drive[i, 3]
            for j in range(H0):
                a0 = Q[i, j, 0]; a1 = Q[i, j, 1]; a2 = Q[i, j, 2]; a3 = Q[i, j, 3]
                if a0 == 0.0 and a1 == 0.0 and a2 == 0.0 and a3 == 0.0:
                    continue
                b0 = qm[j, 0]; b1 = qm[j, 1]; b2 = qm[j, 2]; b3 = qm[j, 3]
                c0 += a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3
                c1 += a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2
                c2 += a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1
                c3 += a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0
            if gn_m < 0.0:
                dm = -gn_m; ef = math.exp(-dm * dt); pf = dt * _phi1(dm * dt)
                y0 = ef * q[i, 0] + pf * c0; y1 = ef * q[i, 1] + pf * c1; y2 = ef * q[i, 2] + pf * c2; y3 = ef * q[i, 3] + pf * c3
            else:
                y0 = q[i, 0] + dt * (gn_m * x0 + c0); y1 = q[i, 1] + dt * (gn_m * x1 + c1); y2 = q[i, 2] + dt * (gn_m * x2 + c2); y3 = q[i, 3] + dt * (gn_m * x3 + c3)
            nr = math.sqrt(y0 * y0 + y1 * y1 + y2 * y2 + y3 * y3)
            if nr > amp_max:
                sc = amp_max / nr; y0 *= sc; y1 *= sc; y2 *= sc; y3 *= sc
            cm_vec[i, 0] = y0; cm_vec[i, 1] = y1; cm_vec[i, 2] = y2; cm_vec[i, 3] = y3

        for i in range(N):
            q[i, 0] = cm_vec[i, 0]; q[i, 1] = cm_vec[i, 1]; q[i, 2] = cm_vec[i, 2]; q[i, 3] = cm_vec[i, 3]
    return q, res, steps_taken


@njit(cache=True)
def _nb_step_competition_v24(
    q: np.ndarray,
    bells: np.ndarray,
    Q: np.ndarray,
    key_weight: np.ndarray,
    reg_theta: np.ndarray,
    can_carve: np.ndarray,
    drive_s: np.ndarray,
    true_mask: np.ndarray,
    noise_s: np.ndarray,
    noise_h: np.ndarray,
    width: int,
    first_hidden: int,
    n_reg: int,
    steps: int,
    dt: float,
    carve_keys: bool,
    birth_trace: float,
    key_len: float,
    maturation_barrier: float,
    selectivity_slope: float,
    use_driven_match: bool,
    use_local_amp_mask: bool,
    local_amp_thresh_sq: float,
    local_amp_rel_frac: float,
    local_amp_rel_floor_sq: float,
    use_explicit_true_mask: bool,
    ff_exclude_self: bool,
    lateral_strength: float,
    ff_gain: float,
    ff_floor: float,
    key_trace_rate: float,
    bell_gamma: float,
    bell_kappa: float,
    bell_carve_thresh_sq: float,
    theta_lit: float,
    hidden_a: float,
    hidden_b: float,
    hidden_c: float,
    sensory_mu: float,
    sensory_g: float,
    amp_max: float,
    log_step_diag: bool,
    diag_out: np.ndarray,
    first_agree_hist: np.ndarray,
):
    """
    Competition & bell-settled Hebbian carving kernel.
    Identical dynamics to `_nb_step_competition_v23`, plus exact per-call
    `first_agree_hist[first_agree_step] += 1` logging (pure read-only observer).
    """
    q_s_new = np.empty((width, 4), dtype=np.float64)
    q_h_new = np.empty((n_reg, 4), dtype=np.float64)
    rho_s = np.empty(width, dtype=np.float64)
    rho_h = np.empty(n_reg, dtype=np.float64)
    excess = np.empty(n_reg, dtype=np.float64)
    ff_contrib = np.empty(n_reg, dtype=np.float64)
    match_arr = np.empty(n_reg, dtype=np.float64)
    k_cur = np.empty((n_reg, 4), dtype=np.float64)
    site_active = np.empty(width, dtype=np.bool_)

    if not use_local_amp_mask:
        if use_explicit_true_mask:
            for s in range(width):
                site_active[s] = true_mask[s]
        else:
            for s in range(width):
                dsq = (
                    drive_s[s, 0] * drive_s[s, 0]
                    + drive_s[s, 1] * drive_s[s, 1]
                    + drive_s[s, 2] * drive_s[s, 2]
                    + drive_s[s, 3] * drive_s[s, 3]
                )
                site_active[s] = dsq > 1e-12

    first_agree_step = steps

    for step in range(steps):
        s_norm_sq = 0.0
        s_drv_norm_sq = 0.0
        max_rho_s = 0.0
        for s in range(width):
            x0 = q[s, 0]; x1 = q[s, 1]; x2 = q[s, 2]; x3 = q[s, 3]
            rho = x0 * x0 + x1 * x1 + x2 * x2 + x3 * x3
            rho_s[s] = rho
            s_norm_sq += rho
            if rho > max_rho_s:
                max_rho_s = rho

        if use_local_amp_mask:
            if local_amp_rel_frac > 0.0:
                eff_thresh_sq = (local_amp_rel_frac * local_amp_rel_frac) * max_rho_s
                if eff_thresh_sq < local_amp_rel_floor_sq:
                    eff_thresh_sq = local_amp_rel_floor_sq
            else:
                eff_thresh_sq = local_amp_thresh_sq
            for s in range(width):
                act = rho_s[s] > eff_thresh_sq
                site_active[s] = act
                if act:
                    s_drv_norm_sq += rho_s[s]
        else:
            for s in range(width):
                if site_active[s]:
                    s_drv_norm_sq += rho_s[s]

        if log_step_diag:
            vec_ok = True
            for s in range(width):
                eq = (site_active[s] == true_mask[s])
                diag_out[1] += 1
                if eq:
                    diag_out[0] += 1
                else:
                    vec_ok = False
                    if true_mask[s] and (not site_active[s]):
                        diag_out[7] += 1
                if step >= 10:
                    diag_out[6] += 1
                    if eq:
                        diag_out[5] += 1
            diag_out[3] += 1
            if vec_ok:
                diag_out[2] += 1
                if first_agree_step == steps:
                    first_agree_step = step

        for s in range(width):
            x0 = q[s, 0]; x1 = q[s, 1]; x2 = q[s, 2]; x3 = q[s, 3]
            rho = rho_s[s]
            gn = sensory_mu + sensory_g * rho
            p0 = gn * x0 + drive_s[s, 0]
            p1 = gn * x1 + drive_s[s, 1]
            p2 = gn * x2 + drive_s[s, 2]
            p3 = gn * x3 + drive_s[s, 3]
            for m in range(n_reg):
                hm = first_hidden + m
                a0 = Q[s, hm, 0]; a1 = Q[s, hm, 1]; a2 = Q[s, hm, 2]; a3 = Q[s, hm, 3]
                b0 = q[hm, 0]; b1 = q[hm, 1]; b2 = q[hm, 2]; b3 = q[hm, 3]
                p0 += a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3
                p1 += a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2
                p2 += a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1
                p3 += a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0
            q_s_new[s, 0] = x0 + dt * p0 + noise_s[step, s, 0]
            q_s_new[s, 1] = x1 + dt * p1 + noise_s[step, s, 1]
            q_s_new[s, 2] = x2 + dt * p2 + noise_s[step, s, 2]
            q_s_new[s, 3] = x3 + dt * p3 + noise_s[step, s, 3]

        total_ex = 0.0
        s_norm = math.sqrt(s_norm_sq) if s_norm_sq > 1e-12 else 1e-6
        has_active_drv = s_drv_norm_sq > 1e-12
        s_drv_norm = math.sqrt(s_drv_norm_sq) if has_active_drv else 1e-6
        denom_ff = key_len * s_norm
        inh_ff = 0.0
        for m in range(n_reg):
            hm = first_hidden + m
            x0 = q[hm, 0]; x1 = q[hm, 1]; x2 = q[hm, 2]; x3 = q[hm, 3]
            r2 = x0 * x0 + x1 * x1 + x2 * x2 + x3 * x3
            rho_h[m] = r2
            ex = r2 - theta_lit
            if ex < 0.0:
                ex = 0.0
            excess[m] = ex
            total_ex += ex

            k0 = 0.0; k1 = 0.0; k2 = 0.0; k3 = 0.0
            kd0 = 0.0; kd1 = 0.0; kd2 = 0.0; kd3 = 0.0
            k_drv_sq = 0.0
            for s in range(width):
                a0 = Q[hm, s, 0]; a1 = Q[hm, s, 1]; a2 = Q[hm, s, 2]; a3 = Q[hm, s, 3]
                b0 = q[s, 0]; b1 = q[s, 1]; b2 = q[s, 2]; b3 = q[s, 3]
                c0 = a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3
                c1 = a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2
                c2 = a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1
                c3 = a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0
                k0 += c0; k1 += c1; k2 += c2; k3 += c3
                if use_driven_match and site_active[s]:
                    kd0 += c0; kd1 += c1; kd2 += c2; kd3 += c3
                    k_drv_sq += a0 * a0 + a1 * a1 + a2 * a2 + a3 * a3
            k_cur[m, 0] = k0; k_cur[m, 1] = k1; k_cur[m, 2] = k2; k_cur[m, 3] = k3

            if use_driven_match:
                if has_active_drv and k_drv_sq > 1e-12:
                    k_drv_norm = math.sqrt(k_drv_sq)
                    match_m = math.sqrt(kd0 * kd0 + kd1 * kd1 + kd2 * kd2 + kd3 * kd3) / (k_drv_norm * s_drv_norm)
                else:
                    match_m = -1.0
            else:
                match_m = math.sqrt(k0 * k0 + k1 * k1 + k2 * k2 + k3 * k3) / denom_ff
            match_arr[m] = match_m

            ff_c = 0.0
            if ff_gain > 0.0 and match_m >= 0.0:
                if match_m >= reg_theta[m] and match_m > ff_floor:
                    ff_c = ff_gain * (match_m - ff_floor)
                    inh_ff += ff_c
            ff_contrib[m] = ff_c

        for m in range(n_reg):
            hm = first_hidden + m
            x0 = q[hm, 0]; x1 = q[hm, 1]; x2 = q[hm, 2]; x3 = q[hm, 3]
            kw = key_weight[m]
            mf = (kw - birth_trace) / (kw if kw > 1e-12 else 1e-12)
            if mf < 0.0: mf = 0.0
            if mf > 1.0: mf = 1.0
            sel_pen = 0.0
            if selectivity_slope > 0.0 and mf > 0.05 and match_arr[m] >= 0.0:
                deficit = reg_theta[m] - match_arr[m]
                if deficit > 0.0:
                    sel_pen = selectivity_slope * mf * deficit
            mu_m = -hidden_a - maturation_barrier * mf - sel_pen
            r2 = rho_h[m]
            gn = mu_m + hidden_b * r2 - hidden_c * r2 * r2
            dtg = dt * gn
            if dtg < -4.0: dtg = -4.0
            if dtg > 2.0: dtg = 2.0
            eg = math.exp(dtg)
            k0 = k_cur[m, 0]; k1 = k_cur[m, 1]; k2 = k_cur[m, 2]; k3 = k_cur[m, 3]
            inh_ff_m = (inh_ff - ff_contrib[m]) if ff_exclude_self else inh_ff
            inh = 2.0 * lateral_strength * (total_ex - excess[m]) + inh_ff_m
            einh = math.exp(-dt * inh)
            q_h_new[m, 0] = (x0 * eg + dt * k0) * einh + noise_h[step, m, 0]
            q_h_new[m, 1] = (x1 * eg + dt * k1) * einh + noise_h[step, m, 1]
            q_h_new[m, 2] = (x2 * eg + dt * k2) * einh + noise_h[step, m, 2]
            q_h_new[m, 3] = (x3 * eg + dt * k3) * einh + noise_h[step, m, 3]

        max_rho_new = 0.0
        for s in range(width):
            y0 = q_s_new[s, 0]; y1 = q_s_new[s, 1]; y2 = q_s_new[s, 2]; y3 = q_s_new[s, 3]
            nr = math.sqrt(y0 * y0 + y1 * y1 + y2 * y2 + y3 * y3)
            if nr > amp_max:
                sc = amp_max / nr
                y0 *= sc; y1 *= sc; y2 *= sc; y3 *= sc
            q[s, 0] = y0; q[s, 1] = y1; q[s, 2] = y2; q[s, 3] = y3
            r_new = y0 * y0 + y1 * y1 + y2 * y2 + y3 * y3
            rho_s[s] = r_new
            if r_new > max_rho_new:
                max_rho_new = r_new

        if use_local_amp_mask:
            if local_amp_rel_frac > 0.0:
                eff_thresh_sq = (local_amp_rel_frac * local_amp_rel_frac) * max_rho_new
                if eff_thresh_sq < local_amp_rel_floor_sq:
                    eff_thresh_sq = local_amp_rel_floor_sq
            else:
                eff_thresh_sq = local_amp_thresh_sq
            for s in range(width):
                site_active[s] = rho_s[s] > eff_thresh_sq

        for m in range(n_reg):
            hm = first_hidden + m
            y0 = q_h_new[m, 0]; y1 = q_h_new[m, 1]; y2 = q_h_new[m, 2]; y3 = q_h_new[m, 3]
            nr = math.sqrt(y0 * y0 + y1 * y1 + y2 * y2 + y3 * y3)
            if nr > amp_max:
                sc = amp_max / nr
                y0 *= sc; y1 *= sc; y2 *= sc; y3 *= sc
            q[hm, 0] = y0; q[hm, 1] = y1; q[hm, 2] = y2; q[hm, 3] = y3
            r2 = y0 * y0 + y1 * y1 + y2 * y2 + y3 * y3
            is_lit = 1.0 if r2 > theta_lit else 0.0

            b0 = bells[m, 0] + dt * (-bell_gamma * bells[m, 0] + bell_kappa * is_lit * (y0 - bells[m, 0]))
            b1 = bells[m, 1] + dt * (-bell_gamma * bells[m, 1] + bell_kappa * is_lit * (y1 - bells[m, 1]))
            b2 = bells[m, 2] + dt * (-bell_gamma * bells[m, 2] + bell_kappa * is_lit * (y2 - bells[m, 2]))
            b3 = bells[m, 3] + dt * (-bell_gamma * bells[m, 3] + bell_kappa * is_lit * (y3 - bells[m, 3]))
            bells[m, 0] = b0; bells[m, 1] = b1; bells[m, 2] = b2; bells[m, 3] = b3
            b_sq = b0 * b0 + b1 * b1 + b2 * b2 + b3 * b3

            if carve_keys and can_carve[m] and is_lit > 0.5 and b_sq > bell_carve_thresh_sq:
                scale_old = key_weight[m] / key_len
                rate_dt = dt * key_trace_rate
                norm_sq = 0.0
                for s in range(width):
                    t0 = scale_old * Q[hm, s, 0]
                    t1 = scale_old * Q[hm, s, 1]
                    t2 = scale_old * Q[hm, s, 2]
                    t3 = scale_old * Q[hm, s, 3]
                    if site_active[s]:
                        s0 = q[s, 0]; s1 = -q[s, 1]; s2 = -q[s, 2]; s3 = -q[s, 3]
                        t0 += rate_dt * (y0 * s0 - y1 * s1 - y2 * s2 - y3 * s3)
                        t1 += rate_dt * (y0 * s1 + y1 * s0 + y2 * s3 - y3 * s2)
                        t2 += rate_dt * (y0 * s2 - y1 * s3 + y2 * s0 + y3 * s1)
                        t3 += rate_dt * (y0 * s3 + y1 * s2 - y2 * s1 + y3 * s0)
                    Q[hm, s, 0] = t0; Q[hm, s, 1] = t1; Q[hm, s, 2] = t2; Q[hm, s, 3] = t3
                    norm_sq += t0 * t0 + t1 * t1 + t2 * t2 + t3 * t3
                new_w = math.sqrt(norm_sq)
                if new_w > 1e-12:
                    key_weight[m] = new_w
                    sc = key_len / new_w
                    for s in range(width):
                        k0 = Q[hm, s, 0] * sc; k1 = Q[hm, s, 1] * sc; k2 = Q[hm, s, 2] * sc; k3 = Q[hm, s, 3] * sc
                        Q[hm, s, 0] = k0; Q[hm, s, 1] = k1; Q[hm, s, 2] = k2; Q[hm, s, 3] = k3
                        Q[s, hm, 0] = k0; Q[s, hm, 1] = -k1; Q[s, hm, 2] = -k2; Q[s, hm, 3] = -k3

    if log_step_diag:
        diag_out[4] += first_agree_step
        if first_agree_step < first_agree_hist.shape[0]:
            first_agree_hist[first_agree_step] += 1
        else:
            first_agree_hist[first_agree_hist.shape[0] - 1] += 1


# =============================================================================
# Quaternion Algebra Utilities
# =============================================================================

def q_conj(q: np.ndarray) -> np.ndarray:
    out = q.copy()
    out[..., 1:] = -out[..., 1:]
    return out


def q_norm_sq(q: np.ndarray) -> np.ndarray:
    return np.sum(q * q, axis=-1)


def q_norm(q: np.ndarray) -> np.ndarray:
    return np.sqrt(np.maximum(q_norm_sq(q), 0.0))


def q_normalize(q: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    n = np.sqrt(np.maximum(q_norm_sq(q), eps * eps))[..., None]
    return q / n


def q_mul(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    a0, a1, a2, a3 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    b0, b1, b2, b3 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    return np.stack([
        a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3,
        a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2,
        a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1,
        a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0,
    ], axis=-1)


def q_matvec(Q: np.ndarray, q: np.ndarray) -> np.ndarray:
    Q0 = Q[..., 0].T; Q1 = Q[..., 1].T; Q2 = Q[..., 2].T; Q3 = Q[..., 3].T
    q0, q1, q2, q3 = q[..., 0], q[..., 1], q[..., 2], q[..., 3]
    r0 = q0 @ Q0 - q1 @ Q1 - q2 @ Q2 - q3 @ Q3
    r1 = q1 @ Q0 + q0 @ Q1 + q3 @ Q2 - q2 @ Q3
    r2 = q2 @ Q0 - q3 @ Q1 + q0 @ Q2 + q1 @ Q3
    r3 = q3 @ Q0 + q2 @ Q1 - q1 @ Q2 + q0 @ Q3
    return np.stack([r0, r1, r2, r3], axis=-1)


def q_outer_conj(p: np.ndarray, q: np.ndarray) -> np.ndarray:
    if p.ndim == 2:
        p = p[None, :, :]
        q = q[None, :, :]
    p0, p1, p2, p3 = p[..., 0], p[..., 1], p[..., 2], p[..., 3]
    q0, q1, q2, q3 = q[..., 0], q[..., 1], q[..., 2], q[..., 3]
    r0 = p0.T @ q0 + p1.T @ q1 + p2.T @ q2 + p3.T @ q3
    r1 = -p0.T @ q1 + p1.T @ q0 - p2.T @ q3 + p3.T @ q2
    r2 = -p0.T @ q2 + p1.T @ q3 + p2.T @ q0 - p3.T @ q1
    r3 = -p0.T @ q3 - p1.T @ q2 + p2.T @ q1 + p3.T @ q0
    return np.stack([r0, r1, r2, r3], axis=-1)


def symmetrize_hermitian_quat(Q: np.ndarray, zero_diag: bool = True) -> np.ndarray:
    Qt_conj = q_conj(np.swapaxes(Q, 0, 1))
    H = 0.5 * (Q + Qt_conj)
    if zero_diag:
        idx = np.arange(H.shape[0])
        H[idx, idx, :] = 0.0
    return H


def random_unit_quat(rng: np.random.Generator, shape: tuple[int, ...]) -> np.ndarray:
    return q_normalize(rng.standard_normal(size=shape + (4,)))


def make_orthogonal_quat_codes(n_codes: int, width: int, rng: np.random.Generator) -> np.ndarray:
    dim = 4 * width
    assert n_codes <= dim, f"Cannot orthogonalize {n_codes} codes in R^{dim}"
    M = rng.standard_normal((dim, n_codes))
    Q_orth, _ = np.linalg.qr(M)
    codes = Q_orth.T.reshape(n_codes, width, 4)
    return codes * math.sqrt(float(width))


# =============================================================================
# Strict Binary Reward Oracle
# =============================================================================

class BinaryRewardOracle:
    """Opaque binary reward oracle. Adaptation routines ONLY receive scalar `reward in {0, 1}`."""

    def __init__(
        self,
        rule: dict[int, int] | np.ndarray,
        random_null: bool = False,
        chance_prob: float = 0.25,
        rng: np.random.Generator | None = None,
    ):
        if isinstance(rule, dict):
            self._rule = {int(k): int(v) for k, v in rule.items()}
        else:
            self._rule = {int(i): int(v) for i, v in enumerate(rule)}
        self._random_null = random_null
        self._chance_prob = float(chance_prob)
        self._rng = rng
        self.n_queries = 0
        self.n_rewards = 0

    def query(self, cue_id: int, chosen_action: int) -> int:
        self.n_queries += 1
        if self._random_null:
            assert self._rng is not None
            r = int(self._rng.random() < self._chance_prob)
        else:
            r = int(int(chosen_action) == self._rule[int(cue_id)])
        self.n_rewards += r
        return r


# =============================================================================
# Physical Constants
# =============================================================================

HIDDEN_A = 0.2
HIDDEN_B = 1.0
HIDDEN_C = 1.0
R_THRESH = math.sqrt((1.0 - math.sqrt(0.2)) / 2.0)   # ~0.525731
THETA_LIT = R_THRESH * R_THRESH                       # ~0.276393

IO_MU_V21 = 1.0
SENSORY_MU_DAMPED = -0.35
IO_G = -1.0
IO_S = 0.0

TRANS_MU = -0.35
TRANS_G = -1.0
TRANS_S = 0.0

ENTRY_CAP = 6.0
AMP_MAX = 6.0
CLAMP_STRENGTH = 6.0
INIT_KEY_SCALE = 0.30

BELL_GAMMA = 1.5
BELL_KAPPA = 3.5
BELL_CARVE_THRESH_SQ = 0.16
BELL_WRITE_THRESH_SQ = 0.09

PROD_RECALL_DT = 0.04
PROD_RECALL_MAX_STEPS = 400
PROD_RECALL_TOL = 1e-5
PROD_EP_MAX_STEPS = 250
PROD_EP_TOL = 1e-5


# =============================================================================
# SU(2) Quaternion Organism `v2.4` Class
# =============================================================================

@dataclass
class Response:
    action: int
    winner: int
    bell_winner: int
    bell_power_disagree: bool
    winner_power: float
    bell_power: float
    bell_amp: float
    beat_fired: bool
    hop1_winner: int
    recall_res: float
    mouth_state: np.ndarray
    register_powers: np.ndarray
    bell_powers: np.ndarray


class SU2OrganismV24:
    """
    Quaternion Resonant Organism `v2.4`:
      - Bit-exact `v2.1` baseline mode (`enable_pattern_sep=False`)
      - Bit-exact `v2.2` and `v2.3-dg` modes (when v2.4 symmetry flags are off)
      - Purely local physical bidirectional shared-basin symmetry (`v2.4-sym`):
          * Homeostatic key inertia (`key_inertia_rate > 0`):
              `eff_pos_lr = pos_key_lr / (1.0 + key_inertia_rate * reg_pos_trace[m])`
          * Local rewarded-match envelope (`reg_match_peak`, `reg_match_floor`)
          * Shared-basin surprise split (`enable_sym_twin_split=True`):
              When a committed register with wide rewarded-match spread
              (`reg_match_peak[m] - reg_match_floor[m] >= shared_spread_thresh`)
              experiences a negative reward (`psep_reward == 0`), it repels `k_m`
              by `sym_repel_lr` along `-r_perp(c*)` (which from the spherical centroid
              points directly toward the absent partner `p`), then tightens `reg_theta[m]`
              using the post-repulsion match and `reg_match_peak[m] - self_margin`
              so `c*` is evicted onto a free register while `p` stays intact on `m`!
    """

    def __init__(
        self,
        action_codes: np.ndarray,
        width: int = 16,
        n_registers: int = 24,
        seed: int = 101,
        struct_tag: int = 1,
        sensory_mu: float = SENSORY_MU_DAMPED,
        lateral_strength: float = 18.0,
        ff_gain: float = 16.0,
        ff_floor: float = 0.55,
        maturation_barrier: float = 2.4,
        key_trace_rate: float = 2.0,
        ep_lr: float = 0.14,
        ep_beta: float = 0.05,
        neg_scale: float = 1.0 / 3.0,
        mouth_temp: float = 0.18,
        enable_beat: bool = True,
        beat_threshold: float = 0.62,
        dt: float = 0.04,
        gap_steps: int = 45,
        comp_steps: int = 75,
        bell_gamma: float = BELL_GAMMA,
        bell_kappa: float = BELL_KAPPA,
        bell_carve_thresh_sq: float = BELL_CARVE_THRESH_SQ,
        bell_write_thresh_sq: float = BELL_WRITE_THRESH_SQ,
        # Pattern-separation config (defaults = locked v2.2)
        enable_pattern_sep: bool = True,
        use_driven_match: bool = True,
        use_local_amp_mask: bool = False,
        local_amp_thresh: float = 1.15,
        local_amp_rel_frac: float = 0.0,
        local_amp_rel_floor: float = 0.50,
        use_explicit_true_mask: bool = False,
        ff_exclude_self: bool = True,
        carve_only_uncommitted: bool = True,
        commit_thresh: float = 3.0,
        selectivity_slope: float = 400.0,
        adapt_theta: bool = True,
        mismatch_gap: float = 0.045,
        self_margin: float = 0.065,
        theta_step_margin: float = 0.065,
        repel_lr: float = 0.08,
        pos_key_lr: float = 0.22,
        mismatch_ep_scale: float = 0.05,
        pos_match_ema_alpha: float = 0.25,
        fixed_committed_theta: float | None = None,
        fixed_commit_kw_mult: float = 220.0,
        log_amp_diag: bool = False,
        # v2.4 bidirectional shared-twin symmetry knobs (default OFF for exact v2.3 parity)
        key_inertia_rate: float = 0.0,
        key_quench_trace: float = 0.0,
        freeze_ema_after_commit: bool = False,
        enable_sym_twin_split: bool = False,
        shared_spread_thresh: float = 0.07,
        sym_repel_lr: float = 0.35,
        sym_theta_margin: float = 0.05,
        sym_self_margin: float = 0.10,
        sym_ep_damp: float = 1.0,
        ema_envelope_start_trace: float = 6.0,
    ):
        self.width = int(width)
        self.n_registers = int(n_registers)
        self.seed = int(seed)
        self.struct_tag = int(struct_tag)

        self.sensory_mu = float(sensory_mu)
        self.lateral_strength = float(lateral_strength)
        self.ff_gain = float(ff_gain)
        self.ff_floor = float(ff_floor)
        self.maturation_barrier = float(maturation_barrier)
        self.key_trace_rate = float(key_trace_rate)
        self.ep_lr = float(ep_lr)
        self.ep_beta = float(ep_beta)
        self.neg_scale = float(neg_scale)
        self.mouth_temp = float(mouth_temp)
        self.enable_beat = bool(enable_beat)
        self.beat_threshold = float(beat_threshold)
        self.dt = float(dt)
        self.gap_steps = int(gap_steps)
        self.comp_steps = int(comp_steps)

        self.bell_gamma = float(bell_gamma)
        self.bell_kappa = float(bell_kappa)
        self.bell_carve_thresh_sq = float(bell_carve_thresh_sq)
        self.bell_write_thresh_sq = float(bell_write_thresh_sq)

        self.enable_pattern_sep = bool(enable_pattern_sep)
        self.use_driven_match = bool(use_driven_match) and self.enable_pattern_sep
        self.use_local_amp_mask = bool(use_local_amp_mask) and self.enable_pattern_sep
        self.local_amp_thresh = float(local_amp_thresh)
        self.local_amp_thresh_sq = float(local_amp_thresh * local_amp_thresh)
        self.local_amp_rel_frac = float(local_amp_rel_frac) if self.use_local_amp_mask else 0.0
        self.local_amp_rel_floor = float(local_amp_rel_floor)
        self.local_amp_rel_floor_sq = float(local_amp_rel_floor * local_amp_rel_floor)
        self.use_explicit_true_mask = bool(use_explicit_true_mask) and (not self.use_local_amp_mask)
        self.ff_exclude_self = bool(ff_exclude_self) and self.enable_pattern_sep
        self.carve_only_uncommitted = bool(carve_only_uncommitted) and self.enable_pattern_sep
        self.commit_thresh = float(commit_thresh)
        self.selectivity_slope = float(selectivity_slope) if self.enable_pattern_sep else 0.0
        self.adapt_theta = bool(adapt_theta) and self.enable_pattern_sep
        self.mismatch_gap = float(mismatch_gap)
        self.self_margin = float(self_margin)
        self.theta_step_margin = float(theta_step_margin)
        self.repel_lr = float(repel_lr) if self.enable_pattern_sep else 0.0
        self.pos_key_lr = float(pos_key_lr) if self.enable_pattern_sep else 0.0
        self.mismatch_ep_scale = float(mismatch_ep_scale) if self.enable_pattern_sep else 1.0
        self.pos_match_ema_alpha = float(pos_match_ema_alpha)
        self.fixed_committed_theta = (
            float(fixed_committed_theta)
            if (fixed_committed_theta is not None and self.enable_pattern_sep)
            else None
        )
        self.fixed_commit_kw_mult = float(fixed_commit_kw_mult)
        self.log_amp_diag = bool(log_amp_diag)

        # v2.4 symmetry params
        self.key_inertia_rate = float(key_inertia_rate) if self.enable_pattern_sep else 0.0
        self.key_quench_trace = float(key_quench_trace) if self.enable_pattern_sep else 0.0
        self.freeze_ema_after_commit = bool(freeze_ema_after_commit) and self.enable_pattern_sep
        self.enable_sym_twin_split = bool(enable_sym_twin_split) and self.enable_pattern_sep
        self.shared_spread_thresh = float(shared_spread_thresh)
        self.sym_repel_lr = float(sym_repel_lr)
        self.sym_theta_margin = float(sym_theta_margin)
        self.sym_self_margin = float(sym_self_margin)
        self.sym_ep_damp = float(sym_ep_damp)
        self.ema_envelope_start_trace = float(ema_envelope_start_trace)

        self.action_codes = np.asarray(action_codes, dtype=np.float64).copy()
        assert self.action_codes.shape[1:] == (self.width, 4)

        self.struct_rng = np.random.default_rng([20261125, self.struct_tag, seed])
        self.rng = np.random.default_rng([20261125, 2, self.struct_tag, seed])

        self.sensory = slice(0, self.width)
        self.mouth = slice(self.width, 2 * self.width)
        self.first_hidden = 2 * self.width
        self.hidden = slice(self.first_hidden, self.first_hidden + self.n_registers)
        self.n_units = self.first_hidden + self.n_registers

        self.mu = np.zeros(self.n_units, dtype=np.float64)
        self.g = np.zeros(self.n_units, dtype=np.float64)
        self.s = np.zeros(self.n_units, dtype=np.float64)
        self.mu[self.sensory] = self.sensory_mu
        self.g[self.sensory] = IO_G
        self.s[self.sensory] = IO_S
        self.mu[self.mouth] = TRANS_MU
        self.g[self.mouth] = TRANS_G
        self.s[self.mouth] = TRANS_S
        self.mu[self.hidden] = -HIDDEN_A
        self.g[self.hidden] = HIDDEN_B
        self.s[self.hidden] = HIDDEN_C

        self.modules: list[np.ndarray] = [
            np.array([self.first_hidden + m], dtype=np.int64) for m in range(self.n_registers)
        ]

        self.allowed_bonds = np.zeros((self.n_units, self.n_units), dtype=bool)
        self.allowed_bonds[self.hidden, self.sensory] = True
        self.allowed_bonds[self.sensory, self.hidden] = True
        self.allowed_bonds[self.mouth, self.hidden] = True
        self.allowed_bonds[self.hidden, self.mouth] = True

        self.Q = np.zeros((self.n_units, self.n_units, 4), dtype=np.float64)
        self.key_len = math.sqrt(float(self.width)) * INIT_KEY_SCALE
        raw_keys = self.struct_rng.standard_normal((self.n_registers, self.width, 4))
        norms = np.sqrt(np.maximum(np.sum(raw_keys * raw_keys, axis=(1, 2), keepdims=True), 1e-12))
        birth_keys = raw_keys * (self.key_len / norms)
        self.Q[self.hidden, self.sensory, :] = birth_keys
        self.Q[self.sensory, self.hidden, :] = q_conj(np.swapaxes(birth_keys, 0, 1))

        self.birth_trace = float(self.key_len)
        self.key_weight = np.full(self.n_registers, self.birth_trace, dtype=np.float64)

        self.reg_pos_trace = np.zeros(self.n_registers, dtype=np.float64)
        self.reg_pos_match = np.zeros(self.n_registers, dtype=np.float64)
        self.reg_theta = np.full(self.n_registers, self.ff_floor, dtype=np.float64)
        # Purely local rewarded-match envelope per register (used only when enable_sym_twin_split=True;
        # tracked as a passive local observable otherwise)
        self.reg_match_peak = np.zeros(self.n_registers, dtype=np.float64)
        self.reg_match_floor = np.ones(self.n_registers, dtype=np.float64)

        self.enforce_coupling_rules()

        self.q = 0.05 * self.rng.standard_normal((self.n_units, 4))
        self.bells = np.zeros((self.n_registers, 4), dtype=np.float64)

        self.beat_log: list[dict] = []
        self.recall_res_log: list[float] = []
        self.ep_pos_res_log: list[float] = []
        self.ep_neg_res_log: list[float] = []
        self.bell_power_disagree_count: int = 0
        self.total_settles: int = 0

        # Plasticity counters (pure observers)
        self.theta_tighten_events: int = 0
        self.repel_events: int = 0
        self.mismatch_ep_damp_events: int = 0
        self.sym_split_events: int = 0

        # SF1 per-step, per-site, settle-time, and exact first_agree_step histogram diagnostics
        self.comp_diag = np.zeros(8, dtype=np.int64)
        self.comp_first_agree_hist = np.zeros(self.comp_steps + 1, dtype=np.int64)
        self.comp_diag_calls: int = 0
        self.settle_vec_exact_matches: int = 0
        self.settle_vec_total_checks: int = 0
        self.settle_site_matches: int = 0
        self.settle_site_total_checks: int = 0
        self.settle_false_neg_sites: int = 0
        self.settle_false_pos_sites: int = 0
        self.min_driven_amp_global: float = float("inf")
        self.max_undriven_amp_global: float = 0.0
        self.min_driven_amp_sum: float = 0.0
        self.max_undriven_amp_sum: float = 0.0
        self.amp_range_calls: int = 0

        self.last_trial_info: dict = {}

    def enforce_coupling_rules(self) -> None:
        self.Q *= self.allowed_bonds[:, :, None]
        self.Q = symmetrize_hermitian_quat(self.Q, zero_diag=True)
        nrm = q_norm(self.Q)
        over = nrm > ENTRY_CAP
        if np.any(over):
            self.Q[over] *= (ENTRY_CAP / nrm[over])[:, None]

    def hidden_effective_mu(self, matches: np.ndarray | None = None) -> np.ndarray:
        mat_frac = np.clip((self.key_weight - self.birth_trace) / np.maximum(self.key_weight, 1e-12), 0.0, 1.0)
        mu_h = -HIDDEN_A - self.maturation_barrier * mat_frac
        if self.selectivity_slope > 0.0 and matches is not None:
            valid = matches >= 0.0
            deficit = np.where(valid, np.maximum(self.reg_theta - matches, 0.0), 0.0)
            active_mat = np.where(mat_frac > 0.05, mat_frac, 0.0)
            mu_h = mu_h - self.selectivity_slope * active_mat * deficit
        return mu_h

    def key_matches(self, pattern: np.ndarray, mask: np.ndarray | None = None) -> np.ndarray:
        pat = pattern if mask is None else np.where(mask[:, None], pattern, 0.0)
        pat_norm = float(np.sqrt(np.sum(pat * pat)))
        if pat_norm < 1e-12:
            return np.zeros(self.n_registers, dtype=np.float64)
        keys = self.Q[self.hidden, self.sensory, :]
        cur = q_matvec(keys, pat)
        cur_norm = q_norm(cur)
        key_norms = np.sqrt(np.maximum(np.sum(keys * keys, axis=(1, 2)), 1e-12))
        return cur_norm / (key_norms * pat_norm)

    def key_matches_driven(self, q_s: np.ndarray, active_sites: np.ndarray) -> np.ndarray:
        pat = np.where(active_sites[:, None], q_s, 0.0)
        pat_norm = float(np.sqrt(np.sum(pat * pat)))
        if pat_norm < 1e-12:
            return np.full(self.n_registers, -1.0, dtype=np.float64)
        keys = self.Q[self.hidden, self.sensory, :]
        cur = q_matvec(keys, pat)
        cur_norm = q_norm(cur)
        keys_drv = np.where(active_sites[None, :, None], keys, 0.0)
        k_drv_norms = np.sqrt(np.maximum(np.sum(keys_drv * keys_drv, axis=(1, 2)), 1e-12))
        return cur_norm / (k_drv_norms * pat_norm)

    def _active_sensory_sites(
        self,
        q_s: np.ndarray,
        drive_s: np.ndarray,
        true_mask: np.ndarray | None = None,
    ) -> np.ndarray:
        rho_s = q_norm_sq(q_s)
        if self.use_local_amp_mask:
            if self.local_amp_rel_frac > 0.0:
                max_rho = float(np.max(rho_s))
                eff_sq = max((self.local_amp_rel_frac ** 2) * max_rho, self.local_amp_rel_floor_sq)
            else:
                eff_sq = self.local_amp_thresh_sq
            active = rho_s > eff_sq
        elif self.use_explicit_true_mask and true_mask is not None:
            active = np.asarray(true_mask, dtype=bool)
        else:
            active = np.sum(drive_s * drive_s, axis=-1) > 1e-12

        if self.log_amp_diag or self.use_local_amp_mask:
            gt = np.asarray(true_mask, dtype=bool) if true_mask is not None else (np.sum(drive_s * drive_s, axis=-1) > 1e-12)
            self.settle_vec_total_checks += 1
            if bool(np.array_equal(active, gt)):
                self.settle_vec_exact_matches += 1
            eq = (active == gt)
            self.settle_site_matches += int(np.sum(eq))
            self.settle_site_total_checks += int(self.width)
            self.settle_false_neg_sites += int(np.sum(gt & (~active)))
            self.settle_false_pos_sites += int(np.sum((~gt) & active))

            amps = np.sqrt(np.maximum(rho_s, 0.0))
            if np.any(gt) and np.any(~gt):
                mn_d = float(np.min(amps[gt]))
                mx_u = float(np.max(amps[~gt]))
                if mn_d < self.min_driven_amp_global:
                    self.min_driven_amp_global = mn_d
                if mx_u > self.max_undriven_amp_global:
                    self.max_undriven_amp_global = mx_u
                self.min_driven_amp_sum += mn_d
                self.max_undriven_amp_sum += mx_u
                self.amp_range_calls += 1
        return active

    def amp_diag_summary(self) -> dict:
        c_site_tot = int(self.comp_diag[1])
        c_vec_tot = int(self.comp_diag[3])
        c_post_tot = int(self.comp_diag[6])
        hist = self.comp_first_agree_hist.astype(np.int64)
        n_hist = int(np.sum(hist))
        censor_bin = int(self.comp_steps)
        n_censored = int(hist[censor_bin]) if n_hist > 0 else 0
        n_uncensored = n_hist - n_censored
        f_censored = float(n_censored / n_hist) if n_hist > 0 else None
        if n_uncensored > 0:
            unc_steps = np.repeat(np.arange(censor_bin, dtype=np.int64), hist[:censor_bin])
            unc_mean = float(np.mean(unc_steps))
            unc_median = float(np.median(unc_steps))
            unc_q25 = float(np.percentile(unc_steps, 25))
            unc_q75 = float(np.percentile(unc_steps, 75))
        else:
            unc_mean = unc_median = unc_q25 = unc_q75 = None
        return {
            "settle_vec_exact_matches": int(self.settle_vec_exact_matches),
            "settle_vec_total_checks": int(self.settle_vec_total_checks),
            "settle_vec_agreement_rate": float(self.settle_vec_exact_matches / self.settle_vec_total_checks)
            if self.settle_vec_total_checks > 0 else None,
            "settle_site_matches": int(self.settle_site_matches),
            "settle_site_total_checks": int(self.settle_site_total_checks),
            "settle_site_agreement_rate": float(self.settle_site_matches / self.settle_site_total_checks)
            if self.settle_site_total_checks > 0 else None,
            "settle_false_neg_sites": int(self.settle_false_neg_sites),
            "settle_false_pos_sites": int(self.settle_false_pos_sites),
            "comp_step_site_agreement_rate": float(self.comp_diag[0] / c_site_tot) if c_site_tot > 0 else None,
            "comp_step_vec_agreement_rate": float(self.comp_diag[2] / c_vec_tot) if c_vec_tot > 0 else None,
            "comp_post10_site_agreement_rate": float(self.comp_diag[5] / c_post_tot) if c_post_tot > 0 else None,
            "comp_mean_first_vec_agree_step": float(self.comp_diag[4] / self.comp_diag_calls) if self.comp_diag_calls > 0 else None,
            "comp_step_false_neg_sites": int(self.comp_diag[7]),
            "first_agree_hist": [int(x) for x in hist],
            "first_agree_n_calls": n_hist,
            "first_agree_n_censored": n_censored,
            "first_agree_censoring_frac": f_censored,
            "first_agree_uncensored_mean": unc_mean,
            "first_agree_uncensored_median": unc_median,
            "first_agree_uncensored_iqr": [unc_q25, unc_q75] if unc_q25 is not None else None,
            "min_driven_amp_global": float(self.min_driven_amp_global) if self.amp_range_calls > 0 else None,
            "max_undriven_amp_global": float(self.max_undriven_amp_global) if self.amp_range_calls > 0 else None,
            "mean_min_driven_amp": float(self.min_driven_amp_sum / self.amp_range_calls) if self.amp_range_calls > 0 else None,
            "mean_max_undriven_amp": float(self.max_undriven_amp_sum / self.amp_range_calls) if self.amp_range_calls > 0 else None,
            "amp_range_calls": int(self.amp_range_calls),
        }

    def _carved_mask(self) -> np.ndarray:
        return self.key_weight > (self.birth_trace * 1.15)

    def _sync_fixed_theta(self) -> None:
        if self.fixed_committed_theta is not None:
            mature = self.key_weight >= (self.birth_trace * self.fixed_commit_kw_mult)
            self.reg_theta = np.where(mature, self.fixed_committed_theta, self.ff_floor)

    def _update_bells(self, dt: float) -> None:
        q_h = self.q[self.hidden]
        p_h = q_norm_sq(q_h)
        lit = (p_h > THETA_LIT).astype(np.float64)[:, None]
        db = -self.bell_gamma * self.bells + self.bell_kappa * lit * (q_h - self.bells)
        self.bells += dt * db

    def run_gap(self, steps: int | None = None) -> None:
        n_st = self.gap_steps if steps is None else int(steps)
        dt = self.dt
        damp = math.exp(-3.5 * dt)
        for _ in range(n_st):
            self.q *= damp
            self._update_bells(dt)

    def _step_competition(
        self,
        cue: np.ndarray,
        mask: np.ndarray,
        steps: int | None = None,
        carve_keys: bool = False,
        noise_sd: float = 0.015,
        rng: np.random.Generator | None = None,
        drive_s_override: np.ndarray | None = None,
    ) -> None:
        n_st = self.comp_steps if steps is None else int(steps)
        r = self.rng if rng is None else rng
        dt = self.dt
        if drive_s_override is not None:
            drive_s = np.ascontiguousarray(drive_s_override, dtype=np.float64)
        else:
            drive_s = np.ascontiguousarray(np.where(mask[:, None], CLAMP_STRENGTH * cue, 0.0), dtype=np.float64)
        true_mask_arr = np.ascontiguousarray(mask, dtype=np.bool_)
        scale = noise_sd * math.sqrt(dt)
        if noise_sd > 0.0:
            noise_s = np.ascontiguousarray(scale * r.standard_normal((n_st, self.width, 4)), dtype=np.float64)
            noise_h = np.ascontiguousarray(scale * r.standard_normal((n_st, self.n_registers, 4)), dtype=np.float64)
        else:
            noise_s = np.zeros((n_st, self.width, 4), dtype=np.float64)
            noise_h = np.zeros((n_st, self.n_registers, 4), dtype=np.float64)

        self._sync_fixed_theta()

        if self.carve_only_uncommitted:
            if self.fixed_committed_theta is not None:
                can_carve = np.ascontiguousarray(
                    self.key_weight < (self.birth_trace * self.fixed_commit_kw_mult), dtype=np.bool_
                )
            else:
                can_carve = np.ascontiguousarray(self.reg_pos_trace < self.commit_thresh, dtype=np.bool_)
        else:
            can_carve = np.ones(self.n_registers, dtype=np.bool_)

        if self.log_amp_diag:
            self.comp_diag_calls += 1

        _nb_step_competition_v24(
            self.q, self.bells, self.Q, self.key_weight, self.reg_theta, can_carve,
            drive_s, true_mask_arr, noise_s, noise_h,
            self.width, self.first_hidden, self.n_registers,
            n_st, dt, carve_keys,
            self.birth_trace, self.key_len, self.maturation_barrier,
            self.selectivity_slope, self.use_driven_match,
            self.use_local_amp_mask, self.local_amp_thresh_sq,
            self.local_amp_rel_frac, self.local_amp_rel_floor_sq,
            self.use_explicit_true_mask,
            self.ff_exclude_self,
            self.lateral_strength, self.ff_gain, self.ff_floor, self.key_trace_rate,
            self.bell_gamma, self.bell_kappa, self.bell_carve_thresh_sq, THETA_LIT,
            HIDDEN_A, HIDDEN_B, HIDDEN_C, self.sensory_mu, IO_G, AMP_MAX,
            self.log_amp_diag, self.comp_diag, self.comp_first_agree_hist,
        )

    def _compute_frozen_inh(self, q_ref: np.ndarray, active_sites: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        rho = q_norm_sq(q_ref)
        powers = np.array([float(np.sum(rho[m])) for m in self.modules], dtype=np.float64)
        excess = np.maximum(powers - THETA_LIT, 0.0)
        total_ex = float(np.sum(excess))
        frozen = np.zeros(self.n_units, dtype=np.float64)
        q_s = q_ref[self.sensory]
        if self.use_driven_match:
            ms = self.key_matches_driven(q_s, active_sites)
        else:
            ms = self.key_matches(q_s) if float(np.sum(q_s * q_s)) > 1e-12 else np.zeros(self.n_registers)
        inh_ff = 0.0
        ff_c = np.zeros(self.n_registers, dtype=np.float64)
        if self.ff_gain > 0.0 and float(np.sum(q_s * q_s)) > 1e-12:
            if not self.enable_pattern_sep:
                inh_ff = float(self.ff_gain * np.sum(np.maximum(ms - self.ff_floor, 0.0)))
            else:
                active_ff = (ms >= 0.0) & (ms >= self.reg_theta) & (ms > self.ff_floor)
                ff_c = np.where(active_ff, self.ff_gain * np.maximum(ms - self.ff_floor, 0.0), 0.0)
                inh_ff = float(np.sum(ff_c))
        for a, m_idx in enumerate(self.modules):
            inh_val = 2.0 * self.lateral_strength * (total_ex - excess[a])
            if a < self.n_registers:
                inh_val += (inh_ff - float(ff_c[a])) if self.ff_exclude_self else inh_ff
            frozen[m_idx] = inh_val
        return frozen, ms

    def _relax_full_body(
        self,
        q_init: np.ndarray,
        drive: np.ndarray,
        frozen_inh: np.ndarray,
        mu_eff: np.ndarray,
        chosen_code: np.ndarray | None = None,
        reward: int | None = None,
        beta: float = 0.0,
        dt: float = PROD_RECALL_DT,
        max_steps: int = PROD_RECALL_MAX_STEPS,
        tol: float = PROD_RECALL_TOL,
    ) -> tuple[np.ndarray, float]:
        has_nudge = bool(beta != 0.0 and chosen_code is not None and reward is not None)
        is_pos = bool(reward == 1) if has_nudge else True
        cc = (
            np.ascontiguousarray(chosen_code, dtype=np.float64)
            if has_nudge
            else np.zeros((self.width, 4), dtype=np.float64)
        )
        mu_tot = np.ascontiguousarray(mu_eff - frozen_inh, dtype=np.float64)
        q_out, res, _ = _nb_relax_full_body(
            np.ascontiguousarray(q_init, dtype=np.float64),
            np.ascontiguousarray(self.Q, dtype=np.float64),
            np.ascontiguousarray(drive, dtype=np.float64),
            mu_tot,
            self.g,
            self.s,
            self.width,
            2 * self.width,
            has_nudge,
            is_pos,
            float(beta),
            self.neg_scale,
            cc,
            float(dt),
            int(max_steps),
            float(tol),
            AMP_MAX,
        )
        return q_out, float(res)

    def mouth_energies(self, q_mouth: np.ndarray, codebook: np.ndarray | None = None) -> np.ndarray:
        codes = self.action_codes if codebook is None else codebook
        diff = q_mouth[None, :, :] - codes
        return 0.5 * np.sum(diff * diff, axis=(1, 2)) / float(self.width)

    def sample_mouth_action(
        self,
        q_mouth: np.ndarray,
        codebook: np.ndarray | None = None,
        temp: float | None = None,
        rng: np.random.Generator | None = None,
    ) -> int:
        e = self.mouth_energies(q_mouth, codebook)
        T = self.mouth_temp if temp is None else temp
        r = self.rng if rng is None else rng
        logits = -(e - float(np.min(e))) / max(T, 1e-6)
        probs = np.exp(logits)
        probs /= float(np.sum(probs))
        return int(r.choice(len(probs), p=probs))

    def greedy_mouth_action(self, q_mouth: np.ndarray, codebook: np.ndarray | None = None) -> int:
        return int(np.argmin(self.mouth_energies(q_mouth, codebook)))

    def _single_hop_settle(
        self,
        cue: np.ndarray,
        mask: np.ndarray,
        carve_keys: bool = False,
        rng: np.random.Generator | None = None,
        drive_s_override: np.ndarray | None = None,
    ) -> tuple[int, int, np.ndarray, np.ndarray, np.ndarray, float, np.ndarray]:
        r = self.rng if rng is None else rng
        self.run_gap()
        self.q[self.hidden] += 0.02 * r.standard_normal((self.n_registers, 4))
        self.q[self.mouth] += 0.02 * r.standard_normal((self.width, 4))
        self._step_competition(
            cue, mask, carve_keys=carve_keys, noise_sd=0.015, rng=r,
            drive_s_override=drive_s_override,
        )
        q_after_comp = self.q.copy()

        drive = np.zeros((self.n_units, 4), dtype=np.float64)
        if drive_s_override is not None:
            drive[self.sensory] = drive_s_override
        else:
            drive[self.sensory] = np.where(mask[:, None], CLAMP_STRENGTH * cue, 0.0)
        active_sites = self._active_sensory_sites(self.q[self.sensory], drive[self.sensory], true_mask=mask)

        frozen_inh, ms = self._compute_frozen_inh(self.q, active_sites)
        mu_eff = self.mu.copy()
        mu_eff[self.hidden] = self.hidden_effective_mu(ms if self.enable_pattern_sep else None)

        q_eq, res = self._relax_full_body(
            self.q, drive, frozen_inh, mu_eff,
            beta=0.0, dt=PROD_RECALL_DT, max_steps=PROD_RECALL_MAX_STEPS, tol=PROD_RECALL_TOL,
        )
        self.q = q_eq
        self.recall_res_log.append(res)
        for _ in range(15):
            self._update_bells(self.dt)

        if carve_keys:
            self._sync_fixed_theta()

        p_h = q_norm_sq(self.q[self.hidden])
        b_pow = q_norm_sq(self.bells)
        power_winner = int(np.argmax(p_h))
        bell_winner = int(np.argmax(b_pow)) if float(np.max(b_pow)) > 1e-6 else power_winner
        self.total_settles += 1
        if power_winner != bell_winner:
            self.bell_power_disagree_count += 1
        return power_winner, bell_winner, q_eq, frozen_inh, mu_eff, res, q_after_comp

    def respond(
        self,
        cue: np.ndarray,
        mask: np.ndarray | None = None,
        codebook: np.ndarray | None = None,
        allow_beat: bool | None = None,
        rng: np.random.Generator | None = None,
        eval_tag: str = "",
        reset_state: bool = False,
        drive_s_override: np.ndarray | None = None,
    ) -> Response:
        if mask is None:
            mask = np.ones(self.width, dtype=bool)
        r = self.rng if rng is None else rng
        if reset_state:
            self.q[:] = 0.0
            self.bells[:] = 0.0

        winner1, bell_w1, q_eq, _, _, res, _ = self._single_hop_settle(
            cue, mask, carve_keys=False, rng=r, drive_s_override=drive_s_override,
        )
        p_h = q_norm_sq(q_eq[self.hidden])
        b_p = q_norm_sq(self.bells)
        w_pow = float(p_h[winner1])
        bell_pow = float(b_p[winner1])
        bell_amp = float(math.sqrt(max(bell_pow, 0.0)))

        use_beat = self.enable_beat if allow_beat is None else allow_beat
        beat_fired = False
        final_winner = winner1
        final_bell_winner = bell_w1
        if use_beat:
            q_m = q_eq[self.mouth]
            m_matches = self.key_matches(q_m)
            carved = self._carved_mask()
            m_matches = np.where(carved, m_matches, 0.0)
            m_matches[winner1] = 0.0
            best_other = int(np.argmax(m_matches))
            best_val = float(m_matches[best_other])
            if best_val >= self.beat_threshold:
                beat_fired = True
                hop2_cue = q_normalize(q_m)
                full_mask = np.ones(self.width, dtype=bool)
                final_winner, final_bell_winner, q_eq, _, _, res, _ = self._single_hop_settle(
                    hop2_cue, full_mask, carve_keys=False, rng=r
                )
                p_h = q_norm_sq(q_eq[self.hidden])
                b_p = q_norm_sq(self.bells)
                w_pow = float(p_h[final_winner])
                bell_pow = float(b_p[final_winner])
                bell_amp = float(math.sqrt(max(bell_pow, 0.0)))
            self.beat_log.append({
                "tag": eval_tag,
                "fired": beat_fired,
                "best_match": best_val,
                "hop1": winner1,
                "hop2": final_winner,
            })

        action = self.greedy_mouth_action(q_eq[self.mouth], codebook)
        return Response(
            action=action,
            winner=final_winner,
            bell_winner=final_bell_winner,
            bell_power_disagree=bool(final_winner != final_bell_winner),
            winner_power=w_pow,
            bell_power=bell_pow,
            bell_amp=bell_amp,
            beat_fired=beat_fired,
            hop1_winner=winner1,
            recall_res=res,
            mouth_state=q_eq[self.mouth].copy(),
            register_powers=p_h.copy(),
            bell_powers=b_p.copy(),
        )

    def learn_from_reward(
        self,
        cue: np.ndarray,
        mask: np.ndarray,
        oracle_fn: Callable[[int], int],
        codebook: np.ndarray | None = None,
        temp: float | None = None,
        psep_reward_override: int | None = None,
        drive_s_override: np.ndarray | None = None,
    ) -> tuple[int, int, int]:
        """STRICT BINARY REWARD-ONLY EPISODIC LEARNING."""
        codes = self.action_codes if codebook is None else codebook
        winner, _, q0, frozen_inh, mu_eff, _, _ = self._single_hop_settle(
            cue, mask, carve_keys=True, rng=self.rng, drive_s_override=drive_s_override,
        )
        chosen = self.sample_mouth_action(q0[self.mouth], codes, temp=temp, rng=self.rng)
        reward = int(oracle_fn(chosen))
        psep_reward = reward if psep_reward_override is None else int(psep_reward_override)

        bell_gate = (q_norm_sq(self.bells) > self.bell_write_thresh_sq) & (q_norm_sq(q0[self.hidden]) > THETA_LIT)
        lit_h = bell_gate.astype(np.float64)
        lit_indices = np.where(bell_gate)[0]

        drive = np.zeros((self.n_units, 4), dtype=np.float64)
        if drive_s_override is not None:
            drive[self.sensory] = drive_s_override
        else:
            drive[self.sensory] = np.where(mask[:, None], CLAMP_STRENGTH * cue, 0.0)
        chosen_code = codes[chosen]

        if reward == 1 or self.neg_scale > 0.0:
            qp, res_p = self._relax_full_body(
                q0, drive, frozen_inh, mu_eff,
                chosen_code=chosen_code, reward=reward, beta=+self.ep_beta,
                dt=PROD_RECALL_DT, max_steps=PROD_EP_MAX_STEPS, tol=PROD_EP_TOL,
            )
            qm, res_m = self._relax_full_body(
                q0, drive, frozen_inh, mu_eff,
                chosen_code=chosen_code, reward=reward, beta=-self.ep_beta,
                dt=PROD_RECALL_DT, max_steps=PROD_EP_MAX_STEPS, tol=PROD_EP_TOL,
            )
            self.ep_pos_res_log.append(res_p)
            self.ep_neg_res_log.append(res_m)
            dQ_mh = (
                q_outer_conj(qp[self.mouth], qp[self.hidden])
                - q_outer_conj(qm[self.mouth], qm[self.hidden])
            ) / (2.0 * self.ep_beta)
        else:
            dQ_mh = np.zeros((self.width, self.n_registers, 4), dtype=np.float64)

        ep_scale_per_reg = np.ones(self.n_registers, dtype=np.float64)
        trial_match = None
        trial_gap = None
        if self.enable_pattern_sep and len(lit_indices) > 0:
            need_psep_block = (self.fixed_committed_theta is None) or (self.pos_key_lr > 0.0)
            if need_psep_block:
                q_s = q0[self.sensory]
                q_s_conj = q_conj(q_s)
                active_sites = self._active_sensory_sites(q_s, drive[self.sensory], true_mask=mask)
                if self.use_driven_match:
                    ms_eval = self.key_matches_driven(q_s, active_sites)
                else:
                    ms_eval = self.key_matches(q_s)

                for m in lit_indices:
                    hm = self.first_hidden + m
                    k_m = self.Q[hm, self.sensory, :].copy()
                    q_m = q0[hm]
                    match_m = float(ms_eval[m])
                    if match_m < 0.0:
                        continue
                    x_m = np.zeros_like(k_m)
                    x_m[active_sites] = q_mul(np.broadcast_to(q_m, (self.width, 4)), q_s_conj)[active_sites]
                    x_norm = float(np.sqrt(np.sum(x_m * x_m)))
                    k_drv_sq = float(np.sum(k_m[active_sites] * k_m[active_sites]))
                    is_committed = self.reg_pos_trace[m] >= self.commit_thresh

                    if int(m) == winner:
                        trial_match = match_m
                        trial_gap = float(self.reg_pos_match[m] - match_m) if is_committed else None

                    if psep_reward == 1:
                        if self.fixed_committed_theta is None:
                            if self.reg_pos_trace[m] == 0.0:
                                self.reg_pos_match[m] = match_m
                                self.reg_match_peak[m] = match_m
                                self.reg_match_floor[m] = match_m
                            else:
                                if not (self.freeze_ema_after_commit and is_committed):
                                    a = self.pos_match_ema_alpha
                                    self.reg_pos_match[m] = (1.0 - a) * self.reg_pos_match[m] + a * match_m
                                # Track purely local smoothed EMA envelope after initial lock-in
                                # (using reg_pos_match[m] rather than raw single-trial match_m removes
                                # 1-trial noise outliers so single-cue spread stays ~0.02-0.04 while
                                # shared two-cue basins exhibit spread ~0.12-0.18).
                                cur_ema = self.reg_pos_match[m]
                                if self.reg_pos_trace[m] >= self.ema_envelope_start_trace:
                                    if cur_ema > self.reg_match_peak[m]:
                                        self.reg_match_peak[m] = cur_ema
                                    if cur_ema < self.reg_match_floor[m]:
                                        self.reg_match_floor[m] = cur_ema
                                else:
                                    self.reg_match_peak[m] = cur_ema
                                    self.reg_match_floor[m] = cur_ema
                            self.reg_pos_trace[m] += 1.0
                            if self.adapt_theta:
                                safe_cap = max(self.ff_floor, self.reg_pos_match[m] - self.self_margin)
                                if self.reg_theta[m] > safe_cap:
                                    self.reg_theta[m] = safe_cap

                        if self.pos_key_lr > 0.0 and x_norm > 1e-12 and k_drv_sq > 1e-12:
                            n_prev = max(self.reg_pos_trace[m] - (1.0 if self.fixed_committed_theta is None else 0.0), 0.0)
                            if self.key_quench_trace > 0.0 and n_prev >= self.key_quench_trace:
                                eff_pos_lr = 0.0
                            elif self.key_inertia_rate > 0.0:
                                eff_pos_lr = self.pos_key_lr / (1.0 + self.key_inertia_rate * n_prev)
                            else:
                                eff_pos_lr = self.pos_key_lr
                            if eff_pos_lr > 0.0:
                                proj = float(np.sum(x_m[active_sites] * k_m[active_sites])) / k_drv_sq
                                r_perp = np.zeros_like(k_m)
                                r_perp[active_sites] = x_m[active_sites] - proj * k_m[active_sites]
                                k_new = k_m + (eff_pos_lr * self.key_len / x_norm) * r_perp
                                kn = float(np.sqrt(np.sum(k_new * k_new)))
                                if kn > 1e-12:
                                    k_new *= (self.key_len / kn)
                                    self.Q[hm, self.sensory, :] = k_new
                                    self.Q[self.sensory, hm, :] = q_conj(k_new)
                    else:
                        if self.fixed_committed_theta is None and is_committed and x_norm > 1e-12 and k_drv_sq > 1e-12:
                            gap = self.reg_pos_match[m] - match_m
                            spread = float(self.reg_match_peak[m] - self.reg_match_floor[m])
                            is_shared_basin = bool(
                                self.enable_sym_twin_split
                                and (self.reg_pos_trace[m] >= self.ema_envelope_start_trace + 2.0)
                                and (spread >= self.shared_spread_thresh)
                            )

                            if is_shared_basin:
                                # Purely local bidirectional shared-basin split:
                                # From the equal-mass spherical midpoint k_mid, -r_perp(c*) points
                                # directly toward the absent partner p for EITHER World-A or World-B!
                                proj = float(np.sum(x_m[active_sites] * k_m[active_sites])) / k_drv_sq
                                r_perp = np.zeros_like(k_m)
                                r_perp[active_sites] = x_m[active_sites] - proj * k_m[active_sites]
                                k_new = k_m - (self.sym_repel_lr * self.key_len / x_norm) * r_perp
                                kn = float(np.sqrt(np.sum(k_new * k_new)))
                                post_match = match_m
                                if kn > 1e-12:
                                    k_new *= (self.key_len / kn)
                                    self.Q[hm, self.sensory, :] = k_new
                                    self.Q[self.sensory, hm, :] = q_conj(k_new)
                                    self.repel_events += 1
                                    if self.use_driven_match:
                                        post_match = float(self.key_matches_driven(q_s, active_sites)[m])
                                    else:
                                        post_match = float(self.key_matches(q_s)[m])

                                if self.adapt_theta:
                                    safe_cap = max(self.ff_floor, self.reg_match_peak[m] - self.sym_self_margin)
                                    target_theta = min(post_match + self.sym_theta_margin, safe_cap)
                                    if target_theta > self.reg_theta[m]:
                                        self.reg_theta[m] = target_theta
                                        self.theta_tighten_events += 1

                                if self.sym_ep_damp < 1.0:
                                    ep_scale_per_reg[m] = self.sym_ep_damp
                                    self.mismatch_ep_damp_events += 1

                                self.sym_split_events += 1

                            elif gap > self.mismatch_gap:
                                if self.adapt_theta:
                                    safe_cap = max(self.ff_floor, self.reg_pos_match[m] - self.self_margin)
                                    target_theta = min(match_m + self.theta_step_margin, safe_cap)
                                    if target_theta > self.reg_theta[m]:
                                        self.reg_theta[m] = target_theta
                                        self.theta_tighten_events += 1

                                if self.repel_lr > 0.0:
                                    proj = float(np.sum(x_m[active_sites] * k_m[active_sites])) / k_drv_sq
                                    r_perp = np.zeros_like(k_m)
                                    r_perp[active_sites] = x_m[active_sites] - proj * k_m[active_sites]
                                    k_new = k_m - (self.repel_lr * self.key_len / x_norm) * r_perp
                                    kn = float(np.sqrt(np.sum(k_new * k_new)))
                                    if kn > 1e-12:
                                        k_new *= (self.key_len / kn)
                                        self.Q[hm, self.sensory, :] = k_new
                                        self.Q[self.sensory, hm, :] = q_conj(k_new)
                                        self.repel_events += 1

                                if self.mismatch_ep_scale < 1.0:
                                    ep_scale_per_reg[m] = self.mismatch_ep_scale
                                    self.mismatch_ep_damp_events += 1

        self.last_trial_info = {
            "winner": int(winner),
            "chosen": int(chosen),
            "reward": int(reward),
            "psep_reward": int(psep_reward),
            "match": trial_match,
            "gap": trial_gap,
        }

        if reward == 1 or self.neg_scale > 0.0:
            dQ_mh *= (lit_h * ep_scale_per_reg)[None, :, None]
            self.Q[self.mouth, self.hidden, :] += self.ep_lr * dQ_mh
            self.Q[self.hidden, self.mouth, :] = q_conj(np.swapaxes(self.Q[self.mouth, self.hidden, :], 0, 1))

        self.enforce_coupling_rules()
        return chosen, reward, winner

    def kill_and_restart(self, seed_key: int | list[int]) -> "SU2OrganismV24":
        reborn: SU2OrganismV24 = pickle.loads(pickle.dumps(self))
        rrng = np.random.default_rng(seed_key)
        reborn.q = 0.25 * rrng.standard_normal(reborn.q.shape)
        reborn.bells = np.zeros_like(reborn.bells)
        return reborn


# =============================================================================
# World Builders & SF1 Input-Stress Drive Helper
# =============================================================================

@dataclass
class QuatWorld:
    cue_codes: np.ndarray
    action_codes: np.ndarray
    rule: dict[int, int]
    sets: dict[str, list[int]]
    noise_sd: float = 0.22
    mask_frac: float = 0.25
    near_dup_pairs: list[tuple[int, int]] | None = None
    diff_action_pairs: list[tuple[int, int]] | None = None
    same_action_pairs: list[tuple[int, int]] | None = None

    @property
    def width(self) -> int:
        return self.cue_codes.shape[1]

    def cues(self, which: str) -> list[int]:
        return list(self.sets[which])

    def present(self, cue_id: int, rng: np.random.Generator, n: int = 1) -> tuple[np.ndarray, np.ndarray]:
        base = self.cue_codes[cue_id]
        noisy = q_normalize(base[None, :, :] + self.noise_sd * rng.standard_normal((n, self.width, 4)))
        mask = np.ones((n, self.width), dtype=bool)
        n_hide = int(round(self.mask_frac * self.width))
        if n_hide > 0:
            for row in range(n):
                mask[row, rng.choice(self.width, size=n_hide, replace=False)] = False
        return noisy, mask

    def revise(self, cue_id: int, new_action: int) -> "QuatWorld":
        new_rule = dict(self.rule)
        new_rule[int(cue_id)] = int(new_action)
        return QuatWorld(
            cue_codes=self.cue_codes,
            action_codes=self.action_codes,
            rule=new_rule,
            sets=self.sets,
            noise_sd=self.noise_sd,
            mask_frac=self.mask_frac,
            near_dup_pairs=self.near_dup_pairs,
            diff_action_pairs=self.diff_action_pairs,
            same_action_pairs=self.same_action_pairs,
        )


def make_sf1_drive(
    cue: np.ndarray,
    mask: np.ndarray,
    input_mode: str,
    amp_rng: np.random.Generator | None = None,
) -> np.ndarray:
    w = cue.shape[0]
    if input_mode == "nominal_1x":
        return np.where(mask[:, None], CLAMP_STRENGTH * cue, 0.0)
    if input_mode == "graded_u025_100":
        assert amp_rng is not None
        scales = amp_rng.uniform(0.25, 1.0, size=(w, 1))
        return np.where(mask[:, None], (CLAMP_STRENGTH * scales) * cue, 0.0)
    if input_mode == "masked_noise_035":
        assert amp_rng is not None
        bg_noise = 0.35 * amp_rng.standard_normal((w, 4))
        return np.where(mask[:, None], CLAMP_STRENGTH * cue, bg_noise)
    if input_mode == "gain_05x":
        return np.where(mask[:, None], (0.5 * CLAMP_STRENGTH) * cue, 0.0)
    if input_mode == "gain_20x":
        return np.where(mask[:, None], (2.0 * CLAMP_STRENGTH) * cue, 0.0)
    raise ValueError(f"Unknown SF1 input_mode: {input_mode}")


def _make_near_duplicate(u: np.ndarray, overlap: float, rng: np.random.Generator) -> np.ndarray:
    z = rng.standard_normal(u.shape)
    proj = np.sum(z * u, axis=-1, keepdims=True) * u
    t = q_normalize(z - proj)
    perp = math.sqrt(max(1.0 - overlap * overlap, 0.0))
    return overlap * u + perp * t


def make_stress_world(seed: int, width: int = 16, overlap: float = 0.80) -> QuatWorld:
    """Exact Opus 5.5 Q2-Stress world builder (bit-exact RNG stream to v2.1 / v2.2 / v2.3)."""
    rng = np.random.default_rng([20261125, 20, seed, width])
    action_codes = make_orthogonal_quat_codes(4, width, rng)
    cues = np.zeros((24, width, 4), dtype=np.float64)

    for k in range(4):
        cues[k] = random_unit_quat(rng, (width,))
        cues[12 + k] = _make_near_duplicate(cues[k], overlap, rng)

    for k in (4, 6):
        cues[k] = random_unit_quat(rng, (width,))
        cues[k + 1] = _make_near_duplicate(cues[k], overlap, rng)

    for k in range(8, 12):
        cues[k] = random_unit_quat(rng, (width,))

    for k in (16, 18):
        cues[k] = random_unit_quat(rng, (width,))
        cues[k + 1] = _make_near_duplicate(cues[k], overlap, rng)

    for k in range(20, 24):
        cues[k] = random_unit_quat(rng, (width,))

    pairs = [(0, 12), (1, 13), (2, 14), (3, 15), (4, 5), (6, 7), (16, 17), (18, 19)]

    rule: dict[int, int] = {}
    act_a_base = rng.permutation(np.arange(12) % 4).tolist()
    act_b_base = rng.permutation(np.arange(12) % 4).tolist()
    for i in range(12):
        rule[i] = int(act_a_base[i])
        rule[12 + i] = int(act_b_base[i])

    for u_id, v_id in pairs:
        if rule[u_id] == rule[v_id]:
            rule[v_id] = int((rule[u_id] + 1 + int(rng.integers(3))) % 4)

    for u_id, v_id in pairs:
        ov = float(np.mean(np.sum(cues[u_id] * cues[v_id], axis=-1)))
        assert abs(ov - overlap) < 1e-6, f"Overlap mismatch: {ov}"
        assert rule[u_id] != rule[v_id], f"Near-dup pair {(u_id, v_id)} shares action!"

    sets = {"A": list(range(0, 12)), "B": list(range(12, 24))}
    return QuatWorld(
        cue_codes=cues,
        action_codes=action_codes,
        rule=rule,
        sets=sets,
        near_dup_pairs=pairs,
        diff_action_pairs=pairs,
        same_action_pairs=[],
    )


def make_sep_vs_gen_world(seed: int, width: int = 16, overlap: float = 0.80) -> QuatWorld:
    """
    Opus 5.5 Open #4 World — Separation vs. Generalization Discriminator:
      - 4 DIFFERENT-action pairs: (0, 12), (1, 13) [cross A-B], (4, 5) [within A], (16, 17) [within B]
      - 4 SAME-action pairs:      (2, 14), (3, 15) [cross A-B], (6, 7) [within A], (18, 19) [within B]
    """
    rng = np.random.default_rng([20261125, 40, seed, width])
    action_codes = make_orthogonal_quat_codes(4, width, rng)
    cues = np.zeros((24, width, 4), dtype=np.float64)

    for k in range(4):
        cues[k] = random_unit_quat(rng, (width,))
        cues[12 + k] = _make_near_duplicate(cues[k], overlap, rng)

    for k in (4, 6):
        cues[k] = random_unit_quat(rng, (width,))
        cues[k + 1] = _make_near_duplicate(cues[k], overlap, rng)

    for k in range(8, 12):
        cues[k] = random_unit_quat(rng, (width,))

    for k in (16, 18):
        cues[k] = random_unit_quat(rng, (width,))
        cues[k + 1] = _make_near_duplicate(cues[k], overlap, rng)

    for k in range(20, 24):
        cues[k] = random_unit_quat(rng, (width,))

    diff_pairs = [(0, 12), (1, 13), (4, 5), (16, 17)]
    same_pairs = [(2, 14), (3, 15), (6, 7), (18, 19)]
    all_pairs = [(0, 12), (1, 13), (2, 14), (3, 15), (4, 5), (6, 7), (16, 17), (18, 19)]

    rule: dict[int, int] = {}
    act_a_base = rng.permutation(np.arange(12) % 4).tolist()
    act_b_base = rng.permutation(np.arange(12) % 4).tolist()
    for i in range(12):
        rule[i] = int(act_a_base[i])
        rule[12 + i] = int(act_b_base[i])

    for u_id, v_id in diff_pairs:
        if rule[u_id] == rule[v_id]:
            rule[v_id] = int((rule[u_id] + 1 + int(rng.integers(3))) % 4)
    for u_id, v_id in same_pairs:
        rule[v_id] = int(rule[u_id])

    for u_id, v_id in diff_pairs:
        ov = float(np.mean(np.sum(cues[u_id] * cues[v_id], axis=-1)))
        assert abs(ov - overlap) < 1e-6
        assert rule[u_id] != rule[v_id]
    for u_id, v_id in same_pairs:
        ov = float(np.mean(np.sum(cues[u_id] * cues[v_id], axis=-1)))
        assert abs(ov - overlap) < 1e-6
        assert rule[u_id] == rule[v_id]

    sets = {"A": list(range(0, 12)), "B": list(range(12, 24))}
    return QuatWorld(
        cue_codes=cues,
        action_codes=action_codes,
        rule=rule,
        sets=sets,
        near_dup_pairs=all_pairs,
        diff_action_pairs=diff_pairs,
        same_action_pairs=same_pairs,
    )
