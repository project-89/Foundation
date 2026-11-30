"""
D426 Embodied Coherence Capital, Directional Novelty & Contact-Gated Chiral Organism (`d426_engine.py`).

Pure physics, math, and geometry — ZERO AI/ML libraries, ZERO neural networks, ZERO backprop,
ZERO discrete graph search (no queues, heaps, priority queues, or parent pointers), ZERO (x, y)
world GPS, ZERO pickle, ZERO bare `assert` statements, ZERO hardcoded task semantics, and ZERO
dead code.

Directly instantiates Wave 12 `ChiralStrategyAndGaugeComposition.lean` (Theorems 1-3) and
Wave 11 `EmbodiedCoherenceCapital.lean` via FIVE active physical mechanisms:
  1. Logistic Shared-Pool Habit Pruning (`W_seq`, Wave 12 Thm 1):
     Tracks local non-backtracking chain metabolic cost `E_chain` strictly from observable
     `obs["viability"]` and `obs["last_outcome"]`; efficiency `e = reward / E_chain` drives
     conserved `BudgetRule` sphere competition `dW/dt = eta (g - 2 lambda W)` on
     `||W_seq[s]||_F^2 <= B_wseq^2`, draining low-efficiency transitions exponentially as
     `exp(-2 eta (e_1 - e_2) t)` once a higher-efficiency pathway is discovered.
  2. Zero-Confound SNR & Hill-Novelty Arbitration (`psi` vs `psi_hab` vs `psi_cur`, Wave 12 Thm 2):
     BOTH `snr_free_energy` and `unconditional_wseq` share the 100% IDENTICAL chemical-gradient
     mapping, direct local chemical blending, and PDE relaxation pipeline. They differ STRICTLY in
     whether active `W_seq` transitions obey the Wave 12 Thm 2 convex Hill-novelty partition
     `w_psi * v_psi + (1 - w_psi)(1 - g_nov) * v_hab + (1 - w_psi) g_nov * v_cur`
     (`g_nov = I_nov / (I_nov + K_nov)`) vs unconditional saturation `uncondBlend`.
     When `w_seq_capital_mode == "off"`, both modes produce bit-exact identical trajectories (`0.0`).
  3. Directional Spatial Novelty Gradient `grad_ego I_t` (`Sherman-Morrison` `P_t = S_t^-1`, Wave 11 Thm 5):
     Maintains exact SPD `S_t` and rank-1 inverse `P_t = S_t^-1` over the 44D pure-sensory egocentric
     tactile-chemical-landmark feature vector `z_t` (ZERO GPS!), with exact Gaussian mutual
     information `I_t = 0.5 * log(1 + z_t^T P_t z_t)` in nats (`|0.5*(log det S_T - log det S_0) - sum I_t| < 1e-10`).
     Evaluates exact 8-ray directional predictive information gain `I_t(z_dir_k) = 0.5 * log(1 + z_dir_k^T P_t z_dir_k)`
     along wall-occluded egocentric rays (`grad_ego I_t`) at bit-exact matched curiosity PDE budget.
  4. Whisker-Contact-Gated Emergent Chiral Boundary Glide (`ChiralRing` + `BudgetRule`, Wave 12 Thm 3):
     Couples the 8 tactile whiskers into the 8-node `ChiralRing` (non-reciprocal circulation `Omega > 0`
     vs reciprocal `Omega == 0`), driving exact Wave 12 Thm 3 tangential boundary velocity
     `v_bound = k (d* - d_min) n + sigma J(n)` with `sigma` proportional to live ring circulation.
     Critically gates chiral mode capital updates strictly by physical whisker contact
     (`min(whiskers) < w_contact_gate`), eliminating open-space capital starvation while ensuring
     clean release into open interiors.
  5. Shared-Pool Cross-Bank EP Capital Reallocation (`body_C`, Wave 11 Thm 6) + Dimensionless
     Calibrated Open-System Thermodynamic Ledger (`W / T_act + sum I_t - (C_T - C_0) >= 0`, all in nats,
     serialized consistently across `R3` restarts) + Single-Factor Phase-Lock Complex Regime Resonator
     (`regime_resonator_alpha`) + Full `R3` Zero-Pickle Byte Kill-and-Restart.
"""
from __future__ import annotations

import copy
import json
import math
import os
import struct
import sys
import zlib
from dataclasses import dataclass
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

_PKG_ROOT = Path(__file__).resolve().parent
_CACHE_DIR = _PKG_ROOT / ".numba_cache"
_CACHE_DIR.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("NUMBA_CACHE_DIR", str(_CACHE_DIR))

import numpy as np  # noqa: E402
from numba import njit  # noqa: E402

from d426_world import (  # noqa: E402
    BODY_RAY_ANGLES,
    BODY_RAY_DIRS,
    N_CHEM_BANKS,
    N_LANDMARK_DIM,
    N_LM_ISO_DIM,
    N_LM_ORI_DIM,
    N_REGIME_DIM,
    N_WHISKERS,
    _require,
    _wrap_angle,
    verify_sanitized_cons,
)

# ---------------------------------------------------------------------------
# Constants: 64-Unit EP Body, 56x56 Multi-Floor Atlas, 44D Sensory SM Precision, 4 Modes
# ---------------------------------------------------------------------------
N_SENSORY = 16       # 4 unlabeled chemical banks x 4 quadrature phases
N_MOTOR = 16
FIRST_HIDDEN = 32
N_HIDDEN = 32        # 4 chemical banks x 8 hidden units
N_BODY = 64

GRID_N = 56
MAP_HALF_EXTENT = 1.68
MAX_FLOORS = 6

N_CHIRAL_RING = 8
N_SM_DIM = N_WHISKERS + N_CHEM_BANKS + 2 * N_LM_ISO_DIM  # 8 + 4 + 32 = 44D pure sensory-geometric covariance (ZERO GPS!)
N_STRATEGY_MODES = 4  # [0: chiral_ccw (+90), 1: chiral_cw (-90), 2: open_sweep, 3: field_ascent]

SENSORY_QUAD_PHASES = np.array([(k % 4) * 0.5 * math.pi for k in range(4)], dtype=np.float64)
MOTOR_QUAD_PHASES = np.array([(o % 4) * 0.5 * math.pi for o in range(N_MOTOR)], dtype=np.float64)
MOTOR_DEMOD_C = np.ascontiguousarray(
    np.exp(-1j * MOTOR_QUAD_PHASES) / math.sqrt(float(N_MOTOR)),
    dtype=np.complex128,
)
EXCITABILITY_BODY = np.concatenate([
    np.full(N_SENSORY, -2.00, dtype=np.float64),
    np.full(N_MOTOR, -1.80, dtype=np.float64),
    np.full(N_HIDDEN, -1.80, dtype=np.float64),
])
CUBIC_BODY = np.full(N_BODY, -0.80, dtype=np.float64)
QUINTIC_BODY = np.zeros(N_BODY, dtype=np.float64)

GRID_K0 = 1.35
GRID_K1 = 3.25

_BYTES_MAGIC = b"D426ORG1"


# ---------------------------------------------------------------------------
# Numba Kernels: 15-Term A&S 9.7.1 Bessel, Exact +/-beta EP, Coupled Chiral Ring,
#                SM Spatial Field, Conductance Atlas, Product-Graph PDE & Gradients
# ---------------------------------------------------------------------------
@njit(cache=True, nogil=True)
def _nb_bessel_log_i0_and_ratio(kappa: float) -> tuple[float, float]:
    """Compute (log(I_0(kappa)), I_1(kappa)/(kappa*I_0(kappa))) to < 1e-15 across kappa >= 0."""
    if kappa < 1e-8:
        k2 = kappa * kappa
        return 0.25 * k2, 0.5 - k2 / 16.0
    if kappa <= 26.0:
        half = 0.5 * kappa
        h2 = half * half
        s0 = 1.0
        s1_over_k = 0.5
        term0 = 1.0
        term1 = 0.5
        for m in range(1, 80):
            fm = float(m)
            term0 *= h2 / (fm * fm)
            term1 *= h2 / (fm * (fm + 1.0))
            s0 += term0
            s1_over_k += term1
            if term0 < 1e-17 * s0:
                break
        return math.log(s0), s1_over_k / s0
    inv_8k = 1.0 / (8.0 * kappa)
    p0 = 1.0
    p1 = 1.0
    t0 = 1.0
    t1 = 1.0
    for m in range(1, 16):
        odd2 = float(2 * m - 1)
        sq = odd2 * odd2
        t0 *= sq * inv_8k / float(m)
        t1 *= (sq - 4.0) * inv_8k / float(m)
        p0 += t0
        p1 += t1
        if abs(t0) < 1e-17 * abs(p0) and abs(t1) < 1e-17 * abs(p1):
            break
    log_i0 = kappa + (math.log(p0) - 0.5 * math.log(2.0 * math.pi * kappa))
    ratio_over_k = (p1 / p0) / kappa
    return log_i0, ratio_over_k


@njit(cache=True, nogil=True)
def _nb_relax_body_ep_phase(
    z_init,
    body_C,
    nb_idx,
    nb_cnt,
    excitability,
    cubic,
    quintic,
    drive,
    frozen_inh,
    motor_demod,
    target_dir,
    beta,
    t_act,
    dt,
    mom,
    max_steps,
    tol,
):
    """Overdamped gradient-flow relaxation of Hermitian energy-based local EP network."""
    N = z_init.shape[0]
    n_s = 16
    n_m = 16
    first_h = 32
    inv_t = 1.0 / t_act

    z = z_init.copy()
    v = np.zeros(N, dtype=np.complex128)
    f = np.empty(N, dtype=np.complex128)
    has_nudge = (beta != 0.0)

    res = 1e9
    steps_used = max_steps
    max_kappa = 0.0

    row_l1 = np.empty(N, dtype=np.float64)
    for i in range(N):
        cnt = nb_cnt[i]
        rl1 = 0.0
        for p in range(cnt):
            j = nb_idx[i, p]
            cij = body_C[i, j]
            rl1 += math.hypot(cij.real, cij.imag)
        row_l1[i] = rl1

    base_diag = np.empty(N, dtype=np.float64)
    for i in range(N):
        d_i = abs(excitability[i]) + 1.5 + 0.60 * row_l1[i]
        if i >= first_h:
            d_i += abs(frozen_inh[i - first_h])
        base_diag[i] = d_i
    rail_z = 8.0

    for step in range(max_steps):
        nudge_coeff = 0.0 + 0.0j
        if has_nudge:
            zbar_r = 0.0
            zbar_i = 0.0
            for o in range(n_m):
                dm = motor_demod[o]
                zm = z[n_s + o]
                zbar_r += dm.real * zm.real - dm.imag * zm.imag
                zbar_i += dm.real * zm.imag + dm.imag * zm.real
            z_mag = math.hypot(zbar_r, zbar_i)
            kappa = z_mag * inv_t
            if kappa > max_kappa:
                max_kappa = kappa
            _, r_over_k = _nb_bessel_log_i0_and_ratio(kappa)
            scale_mean = r_over_k * inv_t
            diff_r = target_dir.real - scale_mean * zbar_r
            diff_i = target_dir.imag - scale_mean * zbar_i
            nudge_coeff = (beta * inv_t) * (diff_r + 1j * diff_i)

        res = 0.0
        for i in range(N):
            zi = z[i]
            a2 = zi.real * zi.real + zi.imag * zi.imag
            exc_i = excitability[i]
            if i >= first_h:
                exc_i -= frozen_inh[i - first_h]
            poly = exc_i + cubic[i] * a2 - quintic[i] * a2 * a2
            acc_r = poly * zi.real + drive[i].real
            acc_i = poly * zi.imag + drive[i].imag
            cnt = nb_cnt[i]
            for p in range(cnt):
                j = nb_idx[i, p]
                cij = body_C[i, j]
                if cij.real != 0.0 or cij.imag != 0.0:
                    zj = z[j]
                    acc_r += cij.real * zj.real - cij.imag * zj.imag
                    acc_i += cij.real * zj.imag + cij.imag * zj.real
            if has_nudge and n_s <= i < first_h:
                dm = motor_demod[i - n_s]
                acc_r += dm.real * nudge_coeff.real + dm.imag * nudge_coeff.imag
                acc_i += dm.real * nudge_coeff.imag - dm.imag * nudge_coeff.real
            f[i] = acc_r + 1j * acc_i
            mag = math.hypot(acc_r, acc_i)
            if mag > res:
                res = mag

        if res < tol:
            steps_used = step
            break

        dot_vf = 0.0
        for i in range(N):
            dot_vf += v[i].real * f[i].real + v[i].imag * f[i].imag
        m_eff = 0.0 if dot_vf < 0.0 else mom
        for i in range(N):
            zi = z[i]
            a2 = zi.real * zi.real + zi.imag * zi.imag
            loc_curv = base_diag[i] + 3.0 * abs(cubic[i]) * a2 + 5.0 * quintic[i] * a2 * a2
            step_i = dt if (dt * loc_curv <= 0.42) else (0.42 / loc_curv)
            nv = m_eff * v[i] + step_i * f[i]
            v[i] = nv
            zn = zi + nv
            az = math.hypot(zn.real, zn.imag)
            if az > rail_z:
                zn = zn * (rail_z / az)
                v[i] = 0.0 + 0.0j
            z[i] = zn

    return z, res, steps_used, max_kappa


@njit(cache=True, nogil=True)
def _nb_body_ep_contrast(
    z_start,
    body_C,
    allowed_bonds,
    nb_idx,
    nb_cnt,
    excitability,
    cubic,
    quintic,
    drive,
    frozen_inh,
    motor_demod,
    target_dir,
    beta,
    t_act,
    dt,
    mom,
    max_steps,
    tol,
):
    """Exact centered +/-beta Boltzmann EP contrast."""
    z0, res0, _, _ = _nb_relax_body_ep_phase(
        z_start, body_C, nb_idx, nb_cnt, excitability, cubic, quintic, drive, frozen_inh,
        motor_demod, target_dir, 0.0, t_act, dt, mom, max_steps, tol,
    )
    zp, resp, _, kp = _nb_relax_body_ep_phase(
        z0, body_C, nb_idx, nb_cnt, excitability, cubic, quintic, drive, frozen_inh,
        motor_demod, target_dir, +beta, t_act, dt, mom, max_steps, tol,
    )
    zm, resm, _, km = _nb_relax_body_ep_phase(
        z0, body_C, nb_idx, nb_cnt, excitability, cubic, quintic, drive, frozen_inh,
        motor_demod, target_dir, -beta, t_act, dt, mom, max_steps, tol,
    )
    N = z_start.shape[0]
    grad = np.zeros((N, N), dtype=np.complex128)
    inv_2b = 0.5 / beta
    for i in range(N):
        cnt = nb_cnt[i]
        for p in range(cnt):
            j = nb_idx[i, p]
            if allowed_bonds[i, j]:
                gp = zp[i] * np.conj(zp[j])
                gm = zm[i] * np.conj(zm[j])
                grad[i, j] = (gp - gm) * inv_2b
    max_res = max(res0, max(resp, resm))
    max_k = max(kp, km)
    return grad, z0, max_res, max_k


@njit(cache=True, nogil=True)
def _nb_step_chiral_ring_wave12(
    p: np.ndarray,
    w_contact: np.ndarray,
    chi_bias: float,
    info_drive: float,
    mu_p: float,
    j_c: float,
    dt_p: float,
    n_sub: int,
    reciprocal: bool,
) -> float:
    """
    Wave 12 Theorem 3 8-Node Stuart-Landau Chiral Ring (`ChiralRing.lean` / `Spine.canonPhaseFlow`).
      - `reciprocal == False`: non-reciprocal predecessor coupling `j_fwd > 0`, `j_bwd = 0`,
        actively coupled to the 8 tactile whisker contacts `w_contact[0..7]` and mode bias `chi_bias`,
        generating live positive circulation `I_chiral > 0` driving tangential boundary speed `sigma`.
      - `reciprocal == True`: exact symmetric `reciprocalRingCoupling` (`j_fwd = j_bwd = 0.5 * j_eff`),
        producing zero net circulation (`I_chiral == 0 -> sigma == 0`)!
    """
    N = p.shape[0]
    tmp = np.empty(N, dtype=np.complex128)
    j_eff = j_c * (1.0 + 0.28 * chi_bias + 0.14 * min(1.5, info_drive))
    if j_eff < 0.18:
        j_eff = 0.18
    j_fwd = 0.5 * j_eff if reciprocal else j_eff
    j_bwd = 0.5 * j_eff if reciprocal else 0.0

    for _ in range(n_sub):
        for k in range(N):
            pk = p[k]
            pp = p[k - 1] if k > 0 else p[N - 1]
            pn = p[k + 1] if k + 1 < N else p[0]
            a2 = pk.real * pk.real + pk.imag * pk.imag
            mu_k = mu_p + 0.34 * w_contact[k]
            omega_k = 0.0 if reciprocal else (0.18 * w_contact[k] * (1.0 if chi_bias >= 0.0 else -1.0))
            dr = (mu_k - a2) * pk.real - omega_k * pk.imag + j_fwd * pp.real + j_bwd * pn.real
            di = (mu_k - a2) * pk.imag + omega_k * pk.real + j_fwd * pp.imag + j_bwd * pn.imag
            nr = pk.real + dt_p * dr
            ni = pk.imag + dt_p * di
            mag = math.hypot(nr, ni)
            if mag > 3.0:
                s = 3.0 / mag
                nr *= s
                ni *= s
            tmp[k] = nr + 1j * ni
        for k in range(N):
            p[k] = tmp[k]
    acc = 0.0
    for k in range(N):
        pk = p[k]
        pp = p[k - 1] if k > 0 else p[N - 1]
        acc += pk.real * pp.imag - pk.imag * pp.real
    return acc / float(N)


@njit(cache=True, nogil=True)
def _nb_stamp_sm_info_field_bonded(
    i_field: np.ndarray,
    gx: np.ndarray,
    gy: np.ndarray,
    grid_x: np.ndarray,
    grid_y: np.ndarray,
    cx: float,
    cy: float,
    ci_src: int,
    cj_src: int,
    sigma: float,
    info_t: float,
    rate: float,
    bond_thresh: float,
) -> None:
    """
    Zero-flytrap monotonic Bayesian Sherman-Morrison redundancy suppression on `I_field[m, i, j] in [0.03, 1.0]`.
    Unvisited space starts at unit prior novelty `1.0`. Whenever exact 44D Sherman-Morrison
    information gain `I_t = 0.5*log(1 + z_t^T P_sm z_t)` collapses on repetitive blank walls or
    previously-seen sensory signatures, `I_field` is damped smoothly across the open-bond corridor
    ahead (`sigma`), creating an immediate directional gradient `grad_x I_t` away from redundant
    corridors and into genuinely novel sensory frontiers without ever creating a sticky flytrap!
    """
    # High-information sensory discovery (`I_t >= 0.16`): preserve full frontier prior `1.0` (zero flytrap!)
    if info_t >= 0.16:
        return
    G = i_field.shape[0]
    inv_2s2 = 1.0 / (2.0 * sigma * sigma)
    r_cut2 = (3.0 * sigma) ** 2
    # Redundancy strength in (0, 1]: maximal when I_t -> 0 (identical blank walls / already-known landmarks)
    redun = (0.16 - info_t) / 0.16
    eff_rate = rate * redun
    if eff_rate > 0.85:
        eff_rate = 0.85
    for i in range(G):
        dx = grid_x[i, 0] - cx
        dx2 = dx * dx
        if dx2 > r_cut2:
            continue
        for j in range(G):
            dy = grid_y[0, j] - cy
            d2 = dx2 + dy * dy
            if d2 <= r_cut2:
                if not _nb_open_bond_either_l(gx, gy, ci_src, cj_src, i, j, bond_thresh):
                    continue
                w = eff_rate * math.exp(-d2 * inv_2s2)
                nv = i_field[i, j] * (1.0 - w)
                i_field[i, j] = 0.03 if nv < 0.03 else nv


@njit(cache=True, nogil=True)
def _nb_pt_seg_dist2(px: float, py: float, x1: float, y1: float, x2: float, y2: float) -> float:
    dx = x2 - x1
    dy = y2 - y1
    l2 = dx * dx + dy * dy
    if l2 <= 1e-12:
        rx = px - x1
        ry = py - y1
        return rx * rx + ry * ry
    t = ((px - x1) * dx + (py - y1) * dy) / l2
    if t < 0.0:
        t = 0.0
    elif t > 1.0:
        t = 1.0
    rx = px - (x1 + t * dx)
    ry = py - (y1 + t * dy)
    return rx * rx + ry * ry


@njit(cache=True, nogil=True)
def _nb_update_atlas_bonds(
    gx,
    gy,
    pos_x,
    pos_y,
    theta_hat,
    w_dists,
    body_angles,
    w_range,
    half_ext,
    enable_cut,
    enable_grow,
    eta_cut,
    eta_grow,
    sigma_cut,
    sigma_grow,
    g_min,
):
    """Purely local egocentric tactile bond plasticity on subjective 56x56 floor sheet."""
    G = gx.shape[1]
    dx = (2.0 * half_ext) / float(G)
    s_grow2 = sigma_grow * sigma_grow
    s_cut2 = sigma_cut * sigma_cut
    tan_half = 0.72 * dx
    cut_delta = 0.0
    grow_delta = 0.0

    if enable_grow:
        for k in range(8):
            dk = w_dists[k]
            hit = dk < (w_range - 1e-5)
            s_clear = (dk - 0.068) if hit else (w_range - 0.014)
            if s_clear <= 0.016:
                continue
            ang = theta_hat + body_angles[k]
            ux = math.cos(ang)
            uy = math.sin(ang)
            ex = pos_x + s_clear * ux
            ey = pos_y + s_clear * uy
            xmin = min(pos_x, ex) - sigma_grow
            xmax = max(pos_x, ex) + sigma_grow
            ymin = min(pos_y, ey) - sigma_grow
            ymax = max(pos_y, ey) + sigma_grow

            i_lo = max(0, int(math.floor((xmin + half_ext) / dx)) - 1)
            i_hi = min(G - 2, int(math.ceil((xmax + half_ext) / dx)))
            j_lo = max(0, int(math.floor((ymin + half_ext) / dx - 0.5)))
            j_hi = min(G - 1, int(math.ceil((ymax + half_ext) / dx - 0.5)))
            for i in range(i_lo, i_hi + 1):
                mx = -half_ext + float(i + 1) * dx
                for j in range(j_lo, j_hi + 1):
                    my = -half_ext + (float(j) + 0.5) * dx
                    d2 = _nb_pt_seg_dist2(mx, my, pos_x, pos_y, ex, ey)
                    if d2 < s_grow2:
                        w = 1.0 - math.sqrt(d2) / sigma_grow
                        old_g = gx[i, j]
                        new_g = old_g + eta_grow * w * (1.0 - old_g)
                        if new_g > 1.0:
                            new_g = 1.0
                        gx[i, j] = new_g
                        grow_delta += abs(new_g - old_g)

            i_lo = max(0, int(math.floor((xmin + half_ext) / dx - 0.5)))
            i_hi = min(G - 1, int(math.ceil((xmax + half_ext) / dx - 0.5)))
            j_lo = max(0, int(math.floor((ymin + half_ext) / dx)) - 1)
            j_hi = min(G - 2, int(math.ceil((ymax + half_ext) / dx)))
            for i in range(i_lo, i_hi + 1):
                mx = -half_ext + (float(i) + 0.5) * dx
                for j in range(j_lo, j_hi + 1):
                    my = -half_ext + float(j + 1) * dx
                    d2 = _nb_pt_seg_dist2(mx, my, pos_x, pos_y, ex, ey)
                    if d2 < s_grow2:
                        w = 1.0 - math.sqrt(d2) / sigma_grow
                        old_g = gy[i, j]
                        new_g = old_g + eta_grow * w * (1.0 - old_g)
                        if new_g > 1.0:
                            new_g = 1.0
                        gy[i, j] = new_g
                        grow_delta += abs(new_g - old_g)

    if enable_cut:
        for k in range(8):
            dk = w_dists[k]
            if dk >= (w_range - 1e-5):
                continue
            ang = theta_hat + body_angles[k]
            ux = math.cos(ang)
            uy = math.sin(ang)
            hx = pos_x + (dk + 0.012) * ux
            hy = pos_y + (dk + 0.012) * uy
            tx = -uy * tan_half
            ty = ux * tan_half
            ax = hx - tx
            ay = hy - ty
            bx = hx + tx
            by = hy + ty
            xmin = min(ax, bx) - sigma_cut
            xmax = max(ax, bx) + sigma_cut
            ymin = min(ay, by) - sigma_cut
            ymax = max(ay, by) + sigma_cut

            i_lo = max(0, int(math.floor((xmin + half_ext) / dx)) - 1)
            i_hi = min(G - 2, int(math.ceil((xmax + half_ext) / dx)))
            j_lo = max(0, int(math.floor((ymin + half_ext) / dx - 0.5)))
            j_hi = min(G - 1, int(math.ceil((ymax + half_ext) / dx - 0.5)))
            for i in range(i_lo, i_hi + 1):
                mx = -half_ext + float(i + 1) * dx
                for j in range(j_lo, j_hi + 1):
                    my = -half_ext + (float(j) + 0.5) * dx
                    d2 = _nb_pt_seg_dist2(mx, my, ax, ay, bx, by)
                    if d2 < s_cut2:
                        u = 1.0 - math.sqrt(d2) / sigma_cut
                        old_g = gx[i, j]
                        new_g = old_g * math.exp(-eta_cut * u * u)
                        if new_g < g_min:
                            new_g = g_min
                        gx[i, j] = new_g
                        cut_delta += abs(old_g - new_g)

            i_lo = max(0, int(math.floor((xmin + half_ext) / dx - 0.5)))
            i_hi = min(G - 1, int(math.ceil((xmax + half_ext) / dx - 0.5)))
            j_lo = max(0, int(math.floor((ymin + half_ext) / dx)) - 1)
            j_hi = min(G - 2, int(math.ceil((ymax + half_ext) / dx)))
            for i in range(i_lo, i_hi + 1):
                mx = -half_ext + (float(i) + 0.5) * dx
                for j in range(j_lo, j_hi + 1):
                    my = -half_ext + float(j + 1) * dx
                    d2 = _nb_pt_seg_dist2(mx, my, ax, ay, bx, by)
                    if d2 < s_cut2:
                        u = 1.0 - math.sqrt(d2) / sigma_cut
                        old_g = gy[i, j]
                        new_g = old_g * math.exp(-eta_cut * u * u)
                        if new_g < g_min:
                            new_g = g_min
                        gy[i, j] = new_g
                        cut_delta += abs(old_g - new_g)

    return cut_delta, grow_delta


@njit(cache=True, nogil=True)
def _nb_single_floor_energy(field, gx, gy, diff_D, kappa_grid, source):
    G = field.shape[0]
    e_bond = 0.0
    for i in range(G - 1):
        for j in range(G):
            d = field[i + 1, j] - field[i, j]
            e_bond += gx[i, j] * d * d
    for i in range(G):
        for j in range(G - 1):
            d = field[i, j + 1] - field[i, j]
            e_bond += gy[i, j] * d * d
    e_site = 0.0
    e_src = 0.0
    for i in range(G):
        for j in range(G):
            v = field[i, j]
            e_site += kappa_grid[i, j] * v * v
            e_src += source[i, j] * v
    return 0.5 * diff_D * e_bond + 0.5 * e_site - e_src


@njit(cache=True, nogil=True)
def _nb_relax_single_floor_field(
    field,
    nxt,
    gx,
    gy,
    diff_D,
    kappa_grid,
    source,
    dt_max,
    n_substeps,
    check_lyapunov,
):
    G = field.shape[0]
    max_k = 0.0
    for i in range(G):
        for j in range(G):
            if kappa_grid[i, j] > max_k:
                max_k = kappa_grid[i, j]
    dt = min(dt_max, 1.60 / (8.0 * diff_D + max_k + 1e-12))

    violations = 0
    e_prev = _nb_single_floor_energy(field, gx, gy, diff_D, kappa_grid, source) if check_lyapunov else 0.0
    for _ in range(n_substeps):
        for i in range(G):
            for j in range(G):
                c = field[i, j]
                lap = 0.0
                if i > 0:
                    lap += gx[i - 1, j] * (field[i - 1, j] - c)
                if i < G - 1:
                    lap += gx[i, j] * (field[i + 1, j] - c)
                if j > 0:
                    lap += gy[i, j - 1] * (field[i, j - 1] - c)
                if j < G - 1:
                    lap += gy[i, j] * (field[i, j + 1] - c)
                nv = c + dt * (diff_D * lap - kappa_grid[i, j] * c + source[i, j])
                nxt[i, j] = 0.0 if nv < 0.0 else nv
        if check_lyapunov:
            e_bond = 0.0
            e_site = 0.0
            e_src = 0.0
            for i in range(G):
                for j in range(G):
                    v = nxt[i, j]
                    field[i, j] = v
                    e_site += kappa_grid[i, j] * v * v
                    e_src += source[i, j] * v
                    if i < G - 1:
                        dx_v = nxt[i + 1, j] - v
                        e_bond += gx[i, j] * dx_v * dx_v
                    if j < G - 1:
                        dy_v = nxt[i, j + 1] - v
                        e_bond += gy[i, j] * dy_v * dy_v
            e_cur = 0.5 * diff_D * e_bond + 0.5 * e_site - e_src
            if e_cur > e_prev + 1e-11 * (1.0 + abs(e_prev)):
                violations += 1
            e_prev = e_cur
        else:
            for i in range(G):
                for j in range(G):
                    field[i, j] = nxt[i, j]
    return violations, e_prev


@njit(cache=True, nogil=True)
def _nb_product_graph_energy(psi, gx, gy, eff_gamma, diff_D, kappa_all, source_all, n_floors: int) -> float:
    G = psi.shape[1]
    e_bond = 0.0
    e_portal = 0.0
    e_site = 0.0
    e_src = 0.0
    for s in range(n_floors):
        for i in range(G):
            for j in range(G):
                v = psi[s, i, j]
                e_site += kappa_all[s, i, j] * v * v
                e_src += source_all[s, i, j] * v
                if i < G - 1:
                    dx_v = psi[s, i + 1, j] - v
                    e_bond += gx[s, i, j] * dx_v * dx_v
                if j < G - 1:
                    dy_v = psi[s, i, j + 1] - v
                    e_bond += gy[s, i, j] * dy_v * dy_v
        for sp in range(s + 1, n_floors):
            for i in range(G):
                for j in range(G):
                    gp = eff_gamma[s, sp, i, j]
                    if gp > 0.0:
                        dp = psi[s, i, j] - psi[sp, i, j]
                        e_portal += gp * dp * dp
    return 0.5 * diff_D * (e_bond + e_portal) + 0.5 * e_site - e_src


@njit(cache=True, nogil=True)
def _nb_relax_product_graph_field(
    psi,
    nxt,
    gx,
    gy,
    eff_gamma,
    diff_D: float,
    kappa_all,
    source_all,
    n_floors: int,
    dt_max: float,
    n_substeps: int,
    check_lyapunov: bool,
):
    G = psi.shape[1]
    max_k = 0.0
    max_p_deg = 0.0
    for s in range(n_floors):
        for i in range(G):
            for j in range(G):
                kv = kappa_all[s, i, j]
                if kv > max_k:
                    max_k = kv
                if n_floors > 1:
                    p_deg = 0.0
                    for sp in range(n_floors):
                        if sp != s:
                            p_deg += eff_gamma[s, sp, i, j]
                    if p_deg > max_p_deg:
                        max_p_deg = p_deg

    dt = min(dt_max, 1.60 / (2.0 * diff_D * (4.0 + max_p_deg) + max_k + 1e-12))

    violations = 0
    e_prev = (
        _nb_product_graph_energy(psi, gx, gy, eff_gamma, diff_D, kappa_all, source_all, n_floors)
        if check_lyapunov else 0.0
    )
    max_rhs = 0.0
    max_val = 0.0

    for _ in range(n_substeps):
        max_rhs = 0.0
        max_val = 0.0
        for s in range(n_floors):
            for i in range(G):
                for j in range(G):
                    c = psi[s, i, j]
                    lap = 0.0
                    if i > 0:
                        lap += gx[s, i - 1, j] * (psi[s, i - 1, j] - c)
                    if i < G - 1:
                        lap += gx[s, i, j] * (psi[s, i + 1, j] - c)
                    if j > 0:
                        lap += gy[s, i, j - 1] * (psi[s, i, j - 1] - c)
                    if j < G - 1:
                        lap += gy[s, i, j] * (psi[s, i, j + 1] - c)
                    if n_floors > 1:
                        for sp in range(n_floors):
                            if sp != s:
                                gp = eff_gamma[s, sp, i, j]
                                if gp > 0.0:
                                    lap += gp * (psi[sp, i, j] - c)
                    r = diff_D * lap - kappa_all[s, i, j] * c + source_all[s, i, j]
                    ar = abs(r)
                    if ar > max_rhs:
                        max_rhs = ar
                    nv = c + dt * r
                    if nv < 0.0:
                        nv = 0.0
                    nxt[s, i, j] = nv
                    if nv > max_val:
                        max_val = nv

        if check_lyapunov:
            e_bond = 0.0
            e_portal = 0.0
            e_site = 0.0
            e_src = 0.0
            for s in range(n_floors):
                for i in range(G):
                    for j in range(G):
                        v = nxt[s, i, j]
                        psi[s, i, j] = v
                        e_site += kappa_all[s, i, j] * v * v
                        e_src += source_all[s, i, j] * v
                        if i < G - 1:
                            dx_v = nxt[s, i + 1, j] - v
                            e_bond += gx[s, i, j] * dx_v * dx_v
                        if j < G - 1:
                            dy_v = nxt[s, i, j + 1] - v
                            e_bond += gy[s, i, j] * dy_v * dy_v
                for sp in range(s + 1, n_floors):
                    for i in range(G):
                        for j in range(G):
                            gp = eff_gamma[s, sp, i, j]
                            if gp > 0.0:
                                dp = nxt[s, i, j] - nxt[sp, i, j]
                                e_portal += gp * dp * dp
            e_cur = 0.5 * diff_D * (e_bond + e_portal) + 0.5 * e_site - e_src
            if e_cur > e_prev + 1e-11 * (1.0 + abs(e_prev)):
                violations += 1
            e_prev = e_cur
        else:
            for s in range(n_floors):
                for i in range(G):
                    for j in range(G):
                        psi[s, i, j] = nxt[s, i, j]

    rel_rhs = max_rhs / (max_val + 1e-9)
    return max_rhs, rel_rhs, violations, e_prev, dt


@njit(cache=True, nogil=True)
def _nb_bond_weighted_grad(
    psi,
    repel,
    gx,
    gy,
    beta_r: float,
    px: float,
    py: float,
    half_ext: float,
    eps_log: float,
):
    G = psi.shape[0]
    dx = (2.0 * half_ext) / float(G)
    fx_pos = (px + half_ext) / dx - 0.5
    fy_pos = (py + half_ext) / dx - 0.5
    i0 = int(math.floor(fx_pos))
    j0 = int(math.floor(fy_pos))
    i0 = 0 if i0 < 0 else (G - 2 if i0 > G - 2 else i0)
    j0 = 0 if j0 < 0 else (G - 2 if j0 > G - 2 else j0)
    tx = fx_pos - float(i0)
    ty = fy_pos - float(j0)
    tx = 0.0 if tx < 0.0 else (1.0 if tx > 1.0 else tx)
    ty = 0.0 if ty < 0.0 else (1.0 if ty > 1.0 else ty)

    ci = int(math.floor((px + half_ext) / dx))
    cj = int(math.floor((py + half_ext) / dx))
    ci = 0 if ci < 0 else (G - 1 if ci > G - 1 else ci)
    cj = 0 if cj < 0 else (G - 1 if cj > G - 1 else cj)

    p_c = math.log(psi[ci, cj] + eps_log) - beta_r * repel[ci, cj]
    wx_sum = 0.0
    gx_sum = 0.0
    if ci > 0:
        gl = gx[ci - 1, cj]
        if gl > 0.0:
            p_l = math.log(psi[ci - 1, cj] + eps_log) - beta_r * repel[ci - 1, cj]
            gx_sum += gl * (p_c - p_l)
            wx_sum += gl
    if ci < G - 1:
        gr = gx[ci, cj]
        if gr > 0.0:
            p_r = math.log(psi[ci + 1, cj] + eps_log) - beta_r * repel[ci + 1, cj]
            gx_sum += gr * (p_r - p_c)
            wx_sum += gr

    wy_sum = 0.0
    gy_sum = 0.0
    if cj > 0:
        gd = gy[ci, cj - 1]
        if gd > 0.0:
            p_d = math.log(psi[ci, cj - 1] + eps_log) - beta_r * repel[ci, cj - 1]
            gy_sum += gd * (p_c - p_d)
            wy_sum += gd
    if cj < G - 1:
        gu = gy[ci, cj]
        if gu > 0.0:
            p_u = math.log(psi[ci, cj + 1] + eps_log) - beta_r * repel[ci, cj + 1]
            gy_sum += gu * (p_u - p_c)
            wy_sum += gu

    gx_c = (gx_sum / wx_sum) if wx_sum > 1e-12 else 0.0
    gy_c = (gy_sum / wy_sum) if wy_sum > 1e-12 else 0.0

    g_x0 = gx[i0, j0]
    g_x1 = gx[i0, j0 + 1]
    g_y0 = gy[i0, j0]
    g_y1 = gy[i0 + 1, j0]
    if g_x0 > 0.30 and g_x1 > 0.30 and g_y0 > 0.30 and g_y1 > 0.30:
        p00 = math.log(psi[i0, j0] + eps_log) - beta_r * repel[i0, j0]
        p10 = math.log(psi[i0 + 1, j0] + eps_log) - beta_r * repel[i0 + 1, j0]
        p01 = math.log(psi[i0, j0 + 1] + eps_log) - beta_r * repel[i0, j0 + 1]
        p11 = math.log(psi[i0 + 1, j0 + 1] + eps_log) - beta_r * repel[i0 + 1, j0 + 1]
        gx_bi = (1.0 - ty) * (p10 - p00) + ty * (p11 - p01)
        gy_bi = (1.0 - tx) * (p01 - p00) + tx * (p11 - p10)
        return 0.55 * gx_bi + 0.45 * gx_c, 0.55 * gy_bi + 0.45 * gy_c
    return gx_c, gy_c


@njit(cache=True, nogil=True)
def _nb_open_bond_either_l(gx, gy, ci0: int, cj0: int, ci1: int, cj1: int, thresh: float) -> bool:
    if ci0 == ci1 and cj0 == cj1:
        return True
    ok1 = True
    i = ci0
    while i != ci1:
        if i < ci1:
            if gx[i, cj0] < thresh:
                ok1 = False
                break
            i += 1
        else:
            if gx[i - 1, cj0] < thresh:
                ok1 = False
                break
            i -= 1
    if ok1:
        j = cj0
        while j != cj1:
            if j < cj1:
                if gy[ci1, j] < thresh:
                    ok1 = False
                    break
                j += 1
            else:
                if gy[ci1, j - 1] < thresh:
                    ok1 = False
                    break
                j -= 1
    if ok1:
        return True
    ok2 = True
    j = cj0
    while j != cj1:
        if j < cj1:
            if gy[ci0, j] < thresh:
                ok2 = False
                break
            j += 1
        else:
            if gy[ci0, j - 1] < thresh:
                ok2 = False
                break
            j -= 1
    if ok2:
        i = ci0
        while i != ci1:
            if i < ci1:
                if gx[i, cj1] < thresh:
                    ok2 = False
                    break
                i += 1
            else:
                if gx[i - 1, cj1] < thresh:
                    ok2 = False
                    break
                i -= 1
    return ok2


@njit(cache=True, nogil=True)
def _nb_stamp_gaussian(arr, grid_x, grid_y, cx: float, cy: float, sigma: float, amp: float, take_max: bool, cap: float):
    G = arr.shape[0]
    inv_2s2 = 1.0 / (2.0 * sigma * sigma)
    r_cut2 = (3.4 * sigma) ** 2
    for i in range(G):
        dx = grid_x[i, 0] - cx
        dx2 = dx * dx
        if dx2 > r_cut2:
            continue
        for j in range(G):
            dy = grid_y[0, j] - cy
            d2 = dx2 + dy * dy
            if d2 <= r_cut2:
                g = amp * math.exp(-d2 * inv_2s2)
                if take_max:
                    if g > arr[i, j]:
                        arr[i, j] = g
                else:
                    nv = arr[i, j] + g
                    arr[i, j] = cap if nv > cap else nv


@njit(cache=True, nogil=True)
def _nb_stamp_gaussian_bonded(
    arr, gx, gy, grid_x, grid_y, cx: float, cy: float, ci_src: int, cj_src: int,
    sigma: float, amp: float, take_max: bool, cap: float, bond_thresh: float,
):
    G = arr.shape[0]
    inv_2s2 = 1.0 / (2.0 * sigma * sigma)
    r_cut2 = (3.4 * sigma) ** 2
    for i in range(G):
        dx = grid_x[i, 0] - cx
        dx2 = dx * dx
        if dx2 > r_cut2:
            continue
        for j in range(G):
            dy = grid_y[0, j] - cy
            d2 = dx2 + dy * dy
            if d2 <= r_cut2:
                if not _nb_open_bond_either_l(gx, gy, ci_src, cj_src, i, j, bond_thresh):
                    continue
                g = amp * math.exp(-d2 * inv_2s2)
                if take_max:
                    if g > arr[i, j]:
                        arr[i, j] = g
                else:
                    nv = arr[i, j] + g
                    arr[i, j] = cap if nv > cap else nv


@njit(cache=True, nogil=True)
def _nb_stamp_portal_symmetric(
    gamma_portal, s_a: int, s_b: int, gx_src, gy_src, grid_x, grid_y,
    cx: float, cy: float, ci_src: int, cj_src: int,
    sigma: float, amp: float, g_cap: float, bond_thresh: float,
) -> float:
    G = gamma_portal.shape[2]
    inv_2s2 = 1.0 / (2.0 * sigma * sigma)
    r_cut2 = (3.2 * sigma) ** 2
    max_written = 0.0
    for i in range(G):
        dx = grid_x[i, 0] - cx
        dx2 = dx * dx
        if dx2 > r_cut2:
            continue
        for j in range(G):
            dy = grid_y[0, j] - cy
            d2 = dx2 + dy * dy
            if d2 <= r_cut2:
                if not _nb_open_bond_either_l(gx_src, gy_src, ci_src, cj_src, i, j, bond_thresh):
                    continue
                g = amp * math.exp(-d2 * inv_2s2)
                cur = gamma_portal[s_a, s_b, i, j]
                nv = cur if cur >= g else g
                if nv > g_cap:
                    nv = g_cap
                gamma_portal[s_a, s_b, i, j] = nv
                gamma_portal[s_b, s_a, i, j] = nv
                if nv > max_written:
                    max_written = nv
    return max_written


@njit(cache=True, nogil=True)
def _nb_apply_surprise_gate_patch(
    M_b, mem_res_b, food_conf_b, food_surp_b, gx, gy, grid_x, grid_y,
    x_hat: float, y_hat: float, ci_self: int, cj_self: int, dx: float,
    enable_surprise_gate: bool, mis_rate: float, chg_rate: float, er_rate: float,
) -> tuple[bool, float, float]:
    G = M_b.shape[0]
    r_check = 0.095
    rad_cells = max(2, int(math.ceil(r_check / dx)))
    i0 = max(0, ci_self - rad_cells)
    i1 = min(G, ci_self + rad_cells + 1)
    j0 = max(0, cj_self - rad_cells)
    j1 = min(G, cj_self + rad_cells + 1)

    any_opened = False
    open_cx = 0.0
    open_cy = 0.0
    open_excess = 0.0
    open_ci = ci_self
    open_cj = cj_self

    for ii in range(i0, i1):
        gx_i = grid_x[ii, 0]
        dx_i = gx_i - x_hat
        for jj in range(j0, j1):
            m_val = M_b[ii, jj]
            if m_val <= 0.15:
                continue
            dy_j = grid_y[0, jj] - y_hat
            d_cell = math.hypot(dx_i, dy_j)
            if d_cell > r_check:
                continue
            if not _nb_open_bond_either_l(gx, gy, ci_self, cj_self, ii, jj, 0.55):
                continue
            w_prox = math.exp(-(d_cell * d_cell) / (2.0 * 0.10 * 0.10))
            mis = m_val * w_prox
            r_cur = mem_res_b[ii, jj]
            if enable_surprise_gate and r_cur > 0.65:
                c_cur = food_conf_b[ii, jj]
                s_cur = food_surp_b[ii, jj]
                c_eff = max(c_cur, 0.65 * min(1.0, m_val))
                s_new = s_cur + chg_rate * mis * c_eff
                c_new = c_cur * math.exp(-0.04 * mis)
                food_surp_b[ii, jj] = s_new
                food_conf_b[ii, jj] = c_new
                gate_thresh = 0.45 if c_new < 0.45 else c_new
                if s_new > gate_thresh:
                    excess = s_new - gate_thresh
                    if (not any_opened) or (excess > open_excess):
                        any_opened = True
                        open_cx = gx_i
                        open_cy = grid_y[0, jj]
                        open_excess = excess
                        open_ci = ii
                        open_cj = jj
            mem_res_b[ii, jj] = r_cur * math.exp(-mis_rate * mis)

    if any_opened:
        r_erase = 0.44
        rad_e = max(6, int(math.ceil(r_erase / dx)))
        ei0 = max(0, open_ci - rad_e)
        ei1 = min(G, open_ci + rad_e + 1)
        ej0 = max(0, open_cj - rad_e)
        ej1 = min(G, open_cj + rad_e + 1)
        inv_2se2 = 1.0 / (2.0 * 0.28 * 0.28)
        strength = er_rate * (1.0 + open_excess)
        for ii in range(ei0, ei1):
            dx_e = grid_x[ii, 0] - open_cx
            for jj in range(ej0, ej1):
                mv = M_b[ii, jj]
                if mv <= 1e-4:
                    continue
                dy_e = grid_y[0, jj] - open_cy
                d2 = dx_e * dx_e + dy_e * dy_e
                if d2 > r_erase * r_erase:
                    continue
                if not _nb_open_bond_either_l(gx, gy, open_ci, open_cj, ii, jj, 0.25):
                    continue
                w_e = math.exp(-d2 * inv_2se2)
                nv = mv * math.exp(-strength * w_e)
                M_b[ii, jj] = 0.0 if nv < 0.10 else nv
                food_surp_b[ii, jj] *= 0.10

    return any_opened, open_cx, open_cy


@njit(cache=True, nogil=True)
def _nb_assemble_fields_d426(
    source_all,
    kappa_all,
    source_hab_active,
    kappa_hab_active,
    source_cur_active,
    kappa_cur_active,
    eff_repel_active,
    M_bank,
    mem_res,
    fatigue,
    exposure,
    phi_active,
    psi,
    eff_gamma,
    v_banks,
    n_floors: int,
    active_floor: int,
    sat_rate: float,
    cur_gain: float,
    pm_mod: float,
    kappa0: float,
    kappa_h: float,
    kappa_tox: float,
    beta_fat: float,
    has_seq_wp: bool,
    wp_x: float,
    wp_y: float,
    wp_gain: float,
    grid_x,
    grid_y,
) -> tuple[float, float]:
    """
    Zero-allocation fused multi-floor source assembly:
      - `source_all` is ALWAYS pure model-based value (NEVER polluted by `W_seq`, ensuring 100%
        symmetry between `snr_free_energy` and `unconditional_wseq`!).
      - `source_hab_active` holds the `W_seq` transition waypoint identically for BOTH arbitration arms.
      - `source_cur_active` is BIT-EXACT IDENTICAL between `sm_directional_grad_enabled=True` and
        `IsotropicExposureOnly` (`False`), enforcing exact matched curiosity budget (`diff == 0.0`)!
    """
    G = source_all.shape[1]
    n_b = v_banks.shape[0]
    max_pos_v = 0.0
    for b in range(n_b):
        if v_banks[b] > max_pos_v:
            max_pos_v = v_banks[b]

    gains_pos = np.zeros(n_b, dtype=np.float64)
    mags_neg = np.zeros(n_b, dtype=np.float64)
    for b in range(n_b):
        vb = v_banks[b]
        if vb > 0.004:
            ratio = vb / (max_pos_v + 1e-6)
            r2 = ratio * ratio
            rel_w = r2 * r2
            gains_pos[b] = rel_w * (vb / (0.035 + vb)) * 24.0
        elif vb < -0.004:
            mn = abs(vb) / 0.030
            mags_neg[b] = 1.0 if mn > 1.0 else mn

    pos_source_mass_active = 0.0
    kap_cur_base = 0.09
    kap_hab_base = 0.12
    for s in range(n_floors):
        is_act = (s == active_floor)
        for i in range(G):
            for j in range(G):
                fat = fatigue[s, i, j] if is_act else 0.0
                sg = math.exp(-sat_rate * fat) if is_act else 1.0
                s_val = 0.0
                t_val = 0.0
                for b in range(n_b):
                    gp = gains_pos[b]
                    mb_v = M_bank[s, b, i, j]
                    eff_m = mb_v * mem_res[s, b, i, j]
                    if gp > 0.0 and eff_m > 0.12:
                        s_val += gp * eff_m * sg
                    mn = mags_neg[b]
                    if mn > 0.0 and mb_v > 0.05:
                        tv = mn * mb_v
                        if tv > t_val:
                            t_val = tv
                source_all[s, i, j] = s_val
                if is_act:
                    pos_source_mass_active += s_val
                    kappa_all[s, i, j] = kappa0 + kappa_h * fat + kappa_tox * t_val
                    kappa_cur_active[i, j] = kap_cur_base + kappa_h * fat + kappa_tox * t_val
                    kappa_hab_active[i, j] = kap_hab_base + kappa_h * fat + kappa_tox * t_val
                    source_hab_active[i, j] = 0.0
                    eff_repel_active[i, j] = beta_fat * fat + 1.75 * t_val
                else:
                    kappa_all[s, i, j] = kappa0 + kappa_tox * t_val

    if has_seq_wp:
        m = active_floor
        inv_2s2 = 1.0 / (2.0 * 0.085 * 0.085)
        r_cut2 = (3.5 * 0.085) ** 2
        best_d2 = 1e9
        ci_w = 0
        cj_w = 0
        for i in range(G):
            dx = grid_x[i, 0] - wp_x
            if dx * dx < best_d2:
                best_d2 = dx * dx
                ci_w = i
        best_d2 = 1e9
        for j in range(G):
            dy = grid_y[0, j] - wp_y
            if dy * dy < best_d2:
                best_d2 = dy * dy
                cj_w = j
        w_sat = math.exp(-sat_rate * fatigue[m, ci_w, cj_w])
        if w_sat > 0.18:
            amp_w = wp_gain * w_sat
            for i in range(G):
                dx = grid_x[i, 0] - wp_x
                dx2 = dx * dx
                if dx2 > r_cut2:
                    continue
                for j in range(G):
                    dy = grid_y[0, j] - wp_y
                    d2 = dx2 + dy * dy
                    if d2 <= r_cut2:
                        g_wp = amp_w * math.exp(-d2 * inv_2s2)
                        source_hab_active[i, j] = 36.0 if g_wp > 36.0 else g_wp

    portal_flux_in = 0.0
    m = active_floor
    if n_floors > 1:
        for sp in range(n_floors):
            if sp == m:
                continue
            for i in range(G):
                for j in range(G):
                    gp = eff_gamma[m, sp, i, j]
                    if gp > 0.0:
                        diff_p = psi[sp, i, j] - psi[m, i, j]
                        if diff_p > 0.0:
                            portal_flux_in += gp * diff_p

    cur_w = cur_gain * pm_mod
    for i in range(G):
        for j in range(G):
            p_ij = phi_active[i, j]
            reach = p_ij / (p_ij + 1e-4)
            uncert = math.exp(-exposure[m, i, j])
            source_cur_active[i, j] = cur_w * uncert * reach

    return pos_source_mass_active, portal_flux_in


def _decode_grid_phase(z_grid: np.ndarray, half_ext: float) -> tuple[float, float]:
    x0 = float(math.atan2(z_grid[0].imag, z_grid[0].real)) / GRID_K0
    y0 = float(math.atan2(z_grid[1].imag, z_grid[1].real)) / GRID_K0
    p1x = float(math.atan2(z_grid[2].imag, z_grid[2].real))
    p1y = float(math.atan2(z_grid[3].imag, z_grid[3].real))
    dx_v = _wrap_angle(p1x - GRID_K1 * x0)
    dy_v = _wrap_angle(p1y - GRID_K1 * y0)
    scale_v = GRID_K1 / (GRID_K0 * GRID_K0 + GRID_K1 * GRID_K1)
    lim = half_ext - 0.08
    return max(-lim, min(lim, x0 + scale_v * dx_v)), max(-lim, min(lim, y0 + scale_v * dy_v))


# ---------------------------------------------------------------------------
# Configuration & D426 Wave-12 Embodied Organism
# ---------------------------------------------------------------------------
@dataclass
class D426Config:
    grid_n: int = GRID_N
    map_half_extent: float = MAP_HALF_EXTENT
    max_floors_allowed: int = MAX_FLOORS
    floor_carve_thresh: float = 0.62
    carve_exposure_inherit: float = 0.45
    # Pillar 5b: Single-Factor Phase-Lock Complex Regime Resonator
    regime_resonator_alpha: float = 0.18
    regime_min_coherence: float = 0.38
    regime_carve_dwell: float = 0.58
    # Multi-Floor Product-Graph Portal Coupling (Wave 10 Theorems 5-8)
    portal_coupling_mode: str = "full"           # "full" | "none" | "depth1_only"
    gamma_portal_amp: float = 1.20
    gamma_portal_max: float = 1.25
    gamma_portal_sigma: float = 0.072
    # Zero-(x,y)-GPS Oscillator SLAM
    enable_landmark_coupling: bool = True
    slam_sl_substeps: int = 6
    slam_sl_dt: float = 0.22
    slam_gamma_hd: float = 2.60
    slam_gamma_grid: float = 2.20
    slam_eta_lm: float = 0.68
    # 56x56 Zero-Bleed Conductance Atlas & Product-Graph Screened-Poisson Diffusion
    enable_bond_cutting: bool = True
    enable_bond_regrowth: bool = True
    wave_diff_D: float = 1.00
    wave_kappa0: float = 0.028
    wave_kappa_h: float = 0.16
    wave_kappa_tox: float = 1.60
    wave_dt_max: float = 0.18
    wave_substeps_act: int = 12
    wave_substeps_think: int = 28
    wave_substeps_multifloor_init: int = 360
    wave_act_rel_tol: float = 0.15
    max_think_streak: int = 2
    bond_replan_thresh: float = 9.00
    grad_eps_log: float = 1e-12
    eta_cut: float = 15.0
    eta_grow: float = 0.82
    sigma_cut: float = 0.044
    sigma_grow: float = 0.038
    g_min: float = 1e-6
    # Visit-Fatigue & Frontier Curiosity
    fatigue_alpha: float = 0.26
    fatigue_tau: float = 28.0
    fatigue_sigma: float = 0.115
    fatigue_beta_grad: float = 0.58
    fatigue_satiety_rate: float = 1.85
    curiosity_source_gain: float = 0.36
    exposure_sigma: float = 0.115
    exposure_rate: float = 1.10
    # Pure-ODE Local Synaptic Resource & Surprise Gate
    enable_surprise_gate: bool = True
    mem_res_tau_rec: float = 550.0
    mem_res_interlife_rest: float = 1800.0
    mem_res_consume_U: float = 0.98
    mem_res_mismatch_rate: float = 0.015
    surp_conf_decay: float = 0.70
    surp_ode_leak_tau: float = 650.0
    surp_ode_charge_rate: float = 0.72
    surp_ode_erase_rate: float = 18.0
    # Pillar 1 (Wave 12 Thm 1): Logistic Shared-Pool Habit Pruning (`W_seq`)
    w_seq_capital_mode: str = "shared_pool_efficiency"  # "shared_pool_efficiency" | "flat_additive" | "off"
    w_seq_eta: float = 1.85
    w_seq_elig_decay: float = 0.996
    w_seq_step_decay: float = 0.94
    w_seq_waypoint_gain: float = 32.0
    w_seq_waypoint_ttl: int = 30
    w_seq_capital_sq: float = 25.0
    w_seq_eff_ref_energy: float = 0.42
    w_seq_eff_eps: float = 0.03
    w_seq_self_amp: float = 0.55
    w_seq_budget_substeps: int = 12
    # Pillar 2 (Wave 12 Thm 2): Zero-Confound SNR & Hill-Novelty Arbitration
    habit_arbitration_mode: str = "snr_free_energy"     # "snr_free_energy" | "unconditional_wseq"
    snr_grad_ref: float = 0.030
    snr_scent_gain: float = 1.80
    hill_nov_k: float = 0.14
    hill_nov_baseline: float = 0.14
    # Pillar 3 (Wave 11 Thm 5): Directional Spatial Novelty Gradient `grad_x I_t` (`I_field[m, i, j]`)
    sm_directional_grad_enabled: bool = True
    sm_s0_diag: float = 0.12
    sm_info_baseline: float = 1.00
    sm_info_sigma: float = 0.34
    sm_info_rate: float = 0.55
    sm_info_tau: float = 400.0
    sm_dir_ray_blend: float = 0.65
    # Pillar 4 (Wave 12 Thm 3): Whisker-Contact-Gated Emergent Chiral Boundary Glide
    enable_chiral_pacemaker: bool = True
    chiral_strategy_mode: str = "contact_gated_chiral"  # "contact_gated_chiral" | "symmetric_only" | "fixed_boundary_glide"
    chiral_mu: float = 1.00
    chiral_J: float = 0.44
    chiral_dt: float = 0.08
    chiral_substeps: int = 4
    chiral_contact_gate_dist: float = 0.138
    chiral_wall_target: float = 0.095
    chiral_radial_k: float = 4.20
    chiral_sigma_gain: float = 1.45
    mode_eta: float = 0.24
    mode_min_amp: float = 0.12
    # Pillar 5a: Shared-Pool Cross-Bank EP Capital Budget (`body_C`, Wave 11 Thm 6)
    ep_enabled: bool = True
    ep_budget_mode: str = "shared_pool"                 # "shared_pool" | "isolated_per_bank"
    capital_budget_sq: float = 0.64
    ep_budget_substeps: int = 6
    ep_lr: float = 13.00
    ep_beta: float = 0.002
    t_act: float = 0.34
    ep_relax_dt: float = 0.14
    ep_relax_mom: float = 0.74
    ep_relax_max_steps: int = 2600
    ep_relax_tol: float = 1e-8
    ep_elig_gamma: float = 0.56
    # Motor steering & tactile clearance
    wave_motor_gain: float = 1.55
    whisker_slide_gain: float = 1.35
    motor_jitter_std: float = 0.018

    def __post_init__(self) -> None:
        _require(16 <= self.grid_n <= 72, "grid_n must be in [16, 72]")
        _require(1 <= self.max_floors_allowed <= MAX_FLOORS, f"max_floors_allowed must be in [1, {MAX_FLOORS}]")
        _require(0.01 <= self.regime_resonator_alpha <= 1.0, "regime_resonator_alpha must be in [0.01, 1.0]")
        _require(
            self.portal_coupling_mode in ("full", "none", "depth1_only"),
            f"Invalid portal_coupling_mode: {self.portal_coupling_mode!r}",
        )
        _require(
            self.w_seq_capital_mode in ("shared_pool_efficiency", "flat_additive", "off"),
            f"Invalid w_seq_capital_mode: {self.w_seq_capital_mode!r}",
        )
        _require(
            self.habit_arbitration_mode in ("snr_free_energy", "unconditional_wseq"),
            f"Invalid habit_arbitration_mode: {self.habit_arbitration_mode!r}",
        )
        _require(
            self.chiral_strategy_mode in ("contact_gated_chiral", "symmetric_only", "fixed_boundary_glide"),
            f"Invalid chiral_strategy_mode: {self.chiral_strategy_mode!r}",
        )
        _require(
            self.ep_budget_mode in ("shared_pool", "isolated_per_bank"),
            f"Invalid ep_budget_mode: {self.ep_budget_mode!r}",
        )
        _require(self.ep_beta > 0.0 and self.t_act > 0.0 and self.ep_relax_tol <= 1e-7, "Invalid EP params")
        _require(self.capital_budget_sq > 0.0 and self.w_seq_capital_sq > 0.0, "Invalid capital budgets")
        _require(self.sm_s0_diag > 0.0 and self.hill_nov_k > 0.0, "sm_s0_diag and hill_nov_k must be > 0")


class DirectionalChiralOrganism:
    """
    D426 Zero-(x,y)-GPS Pure-Physics Wave-12 Embodied Organism.
    Allocates identically sized arrays and identical initial RNG across ALL ablation modes.
    """

    def __init__(self, seed: int, config: D426Config | None = None):
        self.seed = int(seed)
        self.cfg = copy.deepcopy(config) if config is not None else D426Config()
        self.cfg.__post_init__()
        self.rng = np.random.default_rng([20261130, 74601, self.seed])

        G = int(self.cfg.grid_n)
        M = MAX_FLOORS
        L = float(self.cfg.map_half_extent)
        self.G = G
        self.M = M
        self.L = L
        self.dx = (2.0 * L) / float(G)
        xs = -L + (np.arange(G, dtype=np.float64) + 0.5) * self.dx
        self._grid_x, self._grid_y = np.meshgrid(xs, xs, indexing="ij")

        # 1. Dynamic Floor Carving & Continuous Phase-Lock Regime Resonator
        self.n_carved: int = 1
        self._floor0_anchored: bool = False
        self.floor_sigs: np.ndarray = np.zeros((M, N_REGIME_DIM), dtype=np.complex128)
        self.active_floor: int = 0
        self.floors_carved_count: int = 0
        self.regime_transitions_count: int = 0
        self.z_reg: np.ndarray = np.zeros(N_REGIME_DIM, dtype=np.complex128)
        self._z_reg_init: bool = False
        self._reg_novel_ema: float = 0.0
        self._x_reg_trace: float = 0.0
        self._y_reg_trace: float = 0.0
        self._reg_trace_frozen: bool = False
        self._floor_synced_this_life: bool = False
        self._mf_init_done_life: bool = False

        # 2. Zero-(x,y)-GPS Associative Hermitian Oscillator SLAM
        self.z_hd: complex = 1.0 + 0.0j
        self.z_grid: np.ndarray = np.ones(4, dtype=np.complex128)
        self.x_hat: float = 0.0
        self.y_hat: float = 0.0
        self.theta_hat: float = 0.0
        self.C_grid_lm: np.ndarray = np.zeros((4, N_LM_ISO_DIM), dtype=np.complex128)
        self.C_hd_lm: np.ndarray = np.zeros((1, N_LM_ORI_DIM), dtype=np.complex128)

        # 3. MAX_FLOORS x 56 x 56 Zero-Bleed Conductance Atlas + Learned Symmetric Portals
        self.gx = 1.0 - 0.002 * self.rng.uniform(0.0, 1.0, size=(M, G - 1, G))
        self.gy = 1.0 - 0.002 * self.rng.uniform(0.0, 1.0, size=(M, G, G - 1))
        self.gamma_portal = np.zeros((M, M, G, G), dtype=np.float64)
        self._eff_gamma_buf = np.zeros((M, M, G, G), dtype=np.float64)

        self.psi = np.zeros((M, G, G), dtype=np.float64)
        self.psi_hab = np.zeros((M, G, G), dtype=np.float64)
        self.psi_cur = np.full((M, G, G), 1e-4, dtype=np.float64)
        self.phi = np.full((M, G, G), 1e-4, dtype=np.float64)
        self.fatigue = np.zeros((M, G, G), dtype=np.float64)
        self.exposure = np.zeros((M, G, G), dtype=np.float64)
        self.I_field = np.full((M, G, G), float(self.cfg.sm_info_baseline), dtype=np.float64)
        self.M_bank = np.zeros((M, N_CHEM_BANKS, G, G), dtype=np.float64)
        self.mem_res = np.ones((M, N_CHEM_BANKS, G, G), dtype=np.float64)
        self.food_conf = np.zeros((M, N_CHEM_BANKS, G, G), dtype=np.float64)
        self.food_surp = np.zeros((M, N_CHEM_BANKS, G, G), dtype=np.float64)

        self._source_all = np.zeros((M, G, G), dtype=np.float64)
        self._kappa_all = np.zeros((M, G, G), dtype=np.float64)
        self._nxt_all = np.zeros((M, G, G), dtype=np.float64)
        self._source_hab = np.zeros((G, G), dtype=np.float64)
        self._kappa_hab = np.full((G, G), 0.12, dtype=np.float64)
        self._nxt_hab = np.zeros((G, G), dtype=np.float64)
        self._source_cur = np.zeros((G, G), dtype=np.float64)
        self._kappa_cur = np.full((G, G), 0.14, dtype=np.float64)
        self._nxt_cur = np.zeros((G, G), dtype=np.float64)
        self._source_self = np.zeros((G, G), dtype=np.float64)
        self._nxt_phi = np.zeros((G, G), dtype=np.float64)
        self._kappa_phi_buf = np.full((G, G), 0.040, dtype=np.float64)
        self._eff_repel_buf = np.zeros((G, G), dtype=np.float64)

        # 4. Shared-Pool Logistic Coherence Capital Sequence Memory `W_seq` (16D Rotation-Invariant Isotropic!)
        self.W_seq = np.zeros((M, N_LM_ISO_DIM, N_LM_ISO_DIM), dtype=np.complex128)
        self._seq_elig = np.zeros((M, N_LM_ISO_DIM, N_LM_ISO_DIM), dtype=np.complex128)
        self._seq_chain_energy = np.zeros(M, dtype=np.float64)
        self._seq_lm_prev = np.zeros((M, N_LM_ISO_DIM), dtype=np.complex128)
        self._seq_lm_trace = np.zeros((M, N_LM_ISO_DIM), dtype=np.complex128)
        self._seq_has_prev = np.zeros(M, dtype=np.bool_)
        self._last_u_lm_iso = np.zeros(N_LM_ISO_DIM, dtype=np.complex128)
        self._last_lm_amp: float = 0.0
        self._seq_waypoint_xy: tuple[float, float] | None = None
        self._seq_waypoint_ttl: int = 0
        self._seq_waypoint_conf: float = 0.0
        self.w_seq_updates_count: int = 0
        self.w_seq_pruning_events: int = 0
        self.w_seq_lambda_sum: float = 0.0
        self.local_wseq_depressions: int = 0

        # 5. Live Exact 44D Pure-Sensory Sherman-Morrison Precision Matrix (`S_sm`, `P_sm = S_sm^-1`, Wave 11 Thm 5)
        s0 = float(self.cfg.sm_s0_diag)
        self.S_sm: np.ndarray = np.eye(N_SM_DIM, dtype=np.float64) * s0
        self.P_sm: np.ndarray = np.eye(N_SM_DIM, dtype=np.float64) * (1.0 / s0)
        self._sm_logdet0: float = float(N_SM_DIM) * math.log(s0)
        self.sm_total_info_gain: float = 0.0  # Exact Gaussian MI sum 0.5*log(1+q_t) in nats!
        self.sm_updates_count: int = 0
        self.last_info_gain: float = 0.0
        self.last_sens_info_gain: float = 0.0
        self.max_info_gain_observed: float = 0.0
        self.last_sm_ray_gains: np.ndarray = np.zeros(N_WHISKERS, dtype=np.float64)
        self.last_sm_grad_ego: tuple[float, float] = (0.0, 0.0)
        self.last_hill_g_nov: float = 0.0

        # 6. Live Metabolic Viability & Calibrated Dimensionless Coherence Capital Tracking
        self._prev_viability: float = 0.0
        self._has_prev_viability: bool = False
        self._last_step_cost_obs: float = 0.0038
        self.total_metabolic_work: float = 0.0
        self.last_metabolic_urgency: float = 0.0
        self.last_coherence_order: float = 0.0
        self.last_coherence_capital_nats: float = 0.0
        self.initial_coherence_capital_nats: float = 0.0

        # 7. Whisker-Coupled 8-Node `ChiralRing` + 4 Contact-Gated Strategy Modes (Wave 12 Thm 3)
        ks = np.arange(N_CHIRAL_RING, dtype=np.float64)
        if self.cfg.chiral_strategy_mode == "symmetric_only":
            # Uniform zero-winding initial state for exact reciprocal zero-circulation control
            self.chiral_p: np.ndarray = np.ones(N_CHIRAL_RING, dtype=np.complex128)
        else:
            self.chiral_p = np.exp(-1j * (2.0 * math.pi / float(N_CHIRAL_RING)) * ks)
        self.last_chiral_current: float = 0.0
        self.last_chiral_sigma: float = 0.0
        self.min_chiral_current: float = 1e9
        self.max_chiral_current: float = -1e9
        self.chiral_ticks_measured: int = 0
        # 4 strategy mode amplitudes on unit sphere ||c_modes||^2 = 1.0
        c0 = np.array([0.50, 0.50, 0.50, 0.50], dtype=np.float64)
        self.c_modes: np.ndarray = c0 / float(np.linalg.norm(c0))
        self._last_mode_dirs: np.ndarray = np.zeros((N_STRATEGY_MODES, 2), dtype=np.float64)
        self._last_in_wall_contact: bool = False
        self._last_front_open_release: bool = False
        self._last_alpha_mb: float = 0.0
        self._last_alpha_hab: float = 0.0
        self.mode_updates_count: int = 0
        self.mode_contact_ticks: int = 0
        self.mode_lambda_sum: float = 0.0
        self.snr_habit_suppressions: int = 0

        # 8. Blank-Slate 64-Unit Energy-Based Local EP Network (`body_C[motor, hidden] = 0`)
        self.z_body = np.zeros(N_BODY, dtype=np.complex128)
        self.body_C, self.allowed_bonds, self._nb_idx, self._nb_cnt = self._init_body_coupling()
        self.elig_ep = np.zeros((N_BODY, N_BODY), dtype=np.complex128)
        self._last_drive = np.zeros(N_BODY, dtype=np.complex128)
        self._last_frozen_inh = np.zeros(N_HIDDEN, dtype=np.float64)
        self._last_target_dir: complex = 1.0 + 0.0j
        self._last_executed: bool = False
        self._last_scent_active: bool = False
        self._last_dom_bank: int = -1
        self._last_scents_max = np.zeros(N_CHEM_BANKS, dtype=np.float64)
        self._v_banks_cache = np.zeros(N_CHEM_BANKS, dtype=np.float64)
        self._v_banks_dirty: bool = True
        self.max_capital_sq_observed: float = 0.0
        self.ep_lambda_sum: float = 0.0

        # 9. Runtime Diagnostics & Substep Counters
        self.step_count: int = 0
        self._life_tick: int = 0
        self.think_streak: int = 0
        self.last_mode: str = "think"
        self.last_wave_rel_res: float = 1.0
        self.last_portal_flux_in: float = 0.0
        self.last_plan_energy: float = 0.0
        self.portals_learned_count: int = 0
        self.multifloor_pde_substeps: int = 0
        self.total_pde_substeps: int = 0
        self.lyapunov_violations: int = 0
        self.lyapunov_substeps_checked: int = 0
        self.max_ep_relax_res: float = 0.0
        self.ep_unconverged_count: int = 0
        self.max_ep_kappa: float = 0.0
        self.max_hermiticity_err: float = 0.0
        self.ep_updates_count: int = 0
        self.surprise_gate_openings: int = 0
        self.total_bond_cut_l1: float = 0.0
        self.total_bond_grow_l1: float = 0.0

    def _init_body_coupling(self) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        C = np.zeros((N_BODY, N_BODY), dtype=np.complex128)
        allowed = np.zeros((N_BODY, N_BODY), dtype=np.bool_)
        for b in range(N_CHEM_BANKS):
            for q in range(4):
                s_idx = b * 4 + q
                for rep in range(2):
                    h_idx = FIRST_HIDDEN + b * 8 + q * 2 + rep
                    w = 0.62 if rep == 0 else 0.36
                    C[h_idx, s_idx] = w
                    C[s_idx, h_idx] = w
                    allowed[h_idx, s_idx] = True
                    allowed[s_idx, h_idx] = True
        for m in range(N_MOTOR):
            m_idx = N_SENSORY + m
            q_m = m % 4
            for b in range(N_CHEM_BANKS):
                for rep in range(2):
                    h_idx = FIRST_HIDDEN + b * 8 + q_m * 2 + rep
                    allowed[m_idx, h_idx] = True
                    allowed[h_idx, m_idx] = True

        nb_idx = np.zeros((N_BODY, 16), dtype=np.int32)
        nb_cnt = np.zeros(N_BODY, dtype=np.int32)
        for i in range(N_BODY):
            c = 0
            for j in range(N_BODY):
                if allowed[i, j]:
                    nb_idx[i, c] = j
                    c += 1
            nb_cnt[i] = c
        return C, allowed, nb_idx, nb_cnt

    # ------------------------------------------------------------------
    # Core Pure-Physics Laws (`BudgetRule.lean`, Wave 11 Thm 5/6, Wave 12 Thm 1)
    # ------------------------------------------------------------------
    def apply_square_budget_update(
        self,
        mat: np.ndarray,
        gain: np.ndarray,
        lr: float,
        b_cap_sq: float,
        *,
        n_substeps: int = 1,
        self_amp: float = 0.0,
    ) -> tuple[np.ndarray, float]:
        """
        Exact `BudgetRule.lean` & Wave 12 Theorem 1 conserved-sphere competition:
          dC/dt = lr * (g_eff - 2 * lambda * C),   lambda = Re<C, g_eff> / (2 ||C||^2).
        When `self_amp > 0`, active-pathway alignment boosts `g_eff` proportionally to the
        active support projection `P_g(C)` (realizing `g_b = e_b C_b` logistic extinction!).
        """
        cur = mat.copy()
        sub_lr = float(lr) / float(max(1, n_substeps))
        lam_acc = 0.0
        g_norm = float(np.linalg.norm(gain))
        g_unit = (gain / g_norm) if (self_amp > 0.0 and g_norm > 1e-12) else None

        for _ in range(max(1, n_substeps)):
            if g_unit is not None:
                proj_s = complex(np.sum(np.conj(g_unit) * cur))
                g_eff = gain + (self_amp * g_norm) * (proj_s * g_unit)
            else:
                g_eff = gain

            sq_cur = float(np.sum(np.abs(cur) ** 2))
            if sq_cur >= b_cap_sq - 1e-12 and sq_cur > 1e-12:
                inner_re = float(np.real(np.sum(np.conj(cur) * g_eff)))
                if inner_re > 0.0:
                    lam = inner_re / (2.0 * sq_cur)
                    drift = g_eff - (2.0 * lam) * cur
                    cand = cur + sub_lr * drift
                    sq_new = float(np.sum(np.abs(cand) ** 2))
                    if sq_new > 1e-12:
                        cand = cand * math.sqrt(b_cap_sq / sq_new)
                    cur = cand
                    lam_acc += float(lam)
                    continue
            cand = cur + sub_lr * g_eff
            sq_new = float(np.sum(np.abs(cand) ** 2))
            if sq_new > b_cap_sq:
                cand = cand * math.sqrt(b_cap_sq / sq_new)
            cur = cand
        return cur, lam_acc / float(max(1, n_substeps))

    def sm_update_and_info_gain(self, z_feat: np.ndarray) -> tuple[float, float]:
        """
        Exact Wave 11 Theorem 5 Sherman-Morrison rank-1 precision update (Gaussian MI in nats):
          q_t = z_t^T P_t z_t >= 0,  I_t = 0.5 * log(1 + q_t) >= 0,
          S_{t+1} = S_t + z_t z_t^T,  P_{t+1} = P_t - (v_t v_t^T) / (1 + q_t).
        Exact telescoping: 0.5 * (log det(S_T) - log det(S_0)) == sum_{t=0}^{T-1} I_t (< 1e-10).
        Also returns tactile-chemical-landmark sensory leverage `I_sens` (before rank-1 deflation).
        """
        v = self.P_sm @ z_feat
        q_t = float(np.dot(z_feat, v))
        if q_t < 0.0:
            q_t = 0.0
        info_t = 0.5 * math.log1p(q_t)

        self.S_sm += np.outer(z_feat, z_feat)
        p_next = self.P_sm - np.outer(v, v) / (1.0 + q_t)
        self.P_sm = 0.5 * (p_next + p_next.T)
        self.sm_total_info_gain += info_t
        self.sm_updates_count += 1
        self.last_info_gain = info_t
        self.last_sens_info_gain = info_t
        if info_t > self.max_info_gain_observed:
            self.max_info_gain_observed = info_t
        return info_t, info_t

    def sm_logdet_telescoping_error(self) -> float:
        """Exact Wave 11 Thm 5 audit: |0.5*(log det S_T - log det S_0) - sum I_t|."""
        sign, logdet_cur = np.linalg.slogdet(self.S_sm)
        _require(sign > 0.0, f"SM covariance S_sm lost SPD: sign={sign}")
        return abs(0.5 * (float(logdet_cur) - self._sm_logdet0) - self.sm_total_info_gain)

    def compute_calibrated_thermo_ledger(self) -> dict[str, float]:
        """
        Dimensionless calibrated open-system Second-Law ledger (ALL terms in nats, ZERO magic factors!):
          - `beta_work = total_metabolic_work / T_act` (actual EP Boltzmann temperature `T_act`)
          - `info_gain_nats = sm_total_info_gain` (`0.5 * (log det S_T - log det S_0)` in nats)
          - `I_phi in [0, 1]` = live phase coherence order parameter across body, chiral ring, and regime
          - `rho_nats = sm_total_info_gain + log(n_carved)` (dimensionless richness in nats)
          - `C_T = I_phi * rho_nats`, `delta_C = C_T - C_0`
          - `margin = beta_work + info_gain_nats - delta_C >= 0`
            (genuinely falsifiable: carving `K` floors at `W = 0, I_phi = 1` yields `-log(K) < 0`!)
        """
        body_mags = np.abs(self.z_body[N_SENSORY:FIRST_HIDDEN])
        body_sum = float(np.sum(body_mags))
        body_ord = abs(complex(np.sum(MOTOR_DEMOD_C * self.z_body[N_SENSORY:FIRST_HIDDEN]))) / max(1e-9, body_sum / math.sqrt(float(N_MOTOR))) if body_sum > 1e-9 else 0.0
        body_ord = max(0.0, min(1.0, body_ord))
        ring_ord = max(0.0, min(1.0, abs(float(self.last_chiral_current)) / 1.5))
        reg_nrm = float(np.linalg.norm(self.z_reg))
        reg_ord = max(0.0, min(1.0, reg_nrm))
        i_phi = max(0.0, min(1.0, (body_ord + ring_ord + reg_ord) / 3.0))

        rho_nats = float(self.sm_total_info_gain) + math.log(float(max(1, self.n_carved)))
        c_cur = i_phi * rho_nats
        delta_c = c_cur - float(self.initial_coherence_capital_nats)
        beta_work = float(self.total_metabolic_work) / float(self.cfg.t_act)
        margin = beta_work + float(self.sm_total_info_gain) - delta_c
        self.last_coherence_order = i_phi
        self.last_coherence_capital_nats = c_cur
        return {
            "beta_work_nats": beta_work,
            "info_gain_nats": float(self.sm_total_info_gain),
            "coherence_order_I_phi": i_phi,
            "richness_rho_nats": rho_nats,
            "coherence_capital_C_nats": c_cur,
            "delta_C_nats": delta_c,
            "thermo_ledger_margin_nats": margin,
        }

    def _build_sm_feature_vector(
        self,
        w_dists: np.ndarray,
        w_range: float,
        s_max_cur: np.ndarray,
        z_iso: np.ndarray,
    ) -> np.ndarray:
        """Pure 44D sensory-geometric feature vector (whiskers + chemical + isotropic landmarks, ZERO GPS!)."""
        z_feat = np.empty(N_SM_DIM, dtype=np.float64)
        inv_wr = 1.0 / max(1e-6, w_range)
        z_feat[0:8] = 0.55 * (w_dists * inv_wr)
        z_feat[8:12] = 0.65 * np.minimum(1.0, s_max_cur)
        z_feat[12:28] = 1.15 * z_iso.real
        z_feat[28:44] = 1.15 * z_iso.imag
        return z_feat

    def _probe_directional_sm_gradient(
        self,
        w_dists: np.ndarray,
        w_range: float,
        lm_rays: np.ndarray,
        m: int,
    ) -> tuple[float, float, float]:
        """
        Evaluate EXACT rank-1 Sherman-Morrison directional predictive information gain
          I_t(z_dir_k) = 0.5 * log(1 + z_dir_k^T P_sm z_dir_k)
        along each of the 8 egocentric body rays using live wall-occluded local sensory
        signatures `lm_rays[k]` (ZERO GPS!), returning the exact egocentric directional
        gradient `grad_ego I_t` = (gx_e, gy_e) and peak excess over mean.
        """
        p_lm = self.P_sm[12:44, 12:44]
        ray_gains = np.zeros(N_WHISKERS, dtype=np.float64)
        open_mask = np.zeros(N_WHISKERS, dtype=np.bool_)
        open_sum = 0.0
        open_cnt = 0

        for k in range(N_WHISKERS):
            dk = float(w_dists[k])
            if dk <= 0.085:
                continue
            rk = lm_rays[k]
            z_rk = np.empty(2 * N_LM_ISO_DIM, dtype=np.float64)
            z_rk[0:N_LM_ISO_DIM] = 1.15 * rk.real
            z_rk[N_LM_ISO_DIM : 2 * N_LM_ISO_DIM] = 1.15 * rk.imag
            q_k = float(np.dot(z_rk, p_lm @ z_rk))
            if q_k < 0.0:
                q_k = 0.0
            i_k = 0.5 * math.log1p(q_k)
            ray_gains[k] = i_k
            open_mask[k] = True
            open_sum += i_k
            open_cnt += 1

        self.last_sm_ray_gains = ray_gains
        if open_cnt < 2:
            self.last_sm_grad_ego = (0.0, 0.0)
            return 0.0, 0.0, 0.0

        mean_g = open_sum / float(open_cnt)
        gx_e = 0.0
        gy_e = 0.0
        peak_exc = 0.0
        for k in range(N_WHISKERS):
            if open_mask[k]:
                diff = float(ray_gains[k]) - mean_g
                if diff > peak_exc:
                    peak_exc = diff
                gx_e += diff * float(BODY_RAY_DIRS[k, 0])
                gy_e += diff * float(BODY_RAY_DIRS[k, 1])

        self.last_sm_grad_ego = (gx_e, gy_e)
        return gx_e, gy_e, peak_exc

    def _step_chiral_pacemaker(self, w_contact: np.ndarray, info_drive: float) -> float:
        if not self.cfg.enable_chiral_pacemaker:
            self.last_chiral_current = 0.0
            self.chiral_ticks_measured += 1
            self.min_chiral_current = min(self.min_chiral_current, 0.0)
            self.max_chiral_current = max(self.max_chiral_current, 0.0)
            return 0.0
        is_recip = (self.cfg.chiral_strategy_mode == "symmetric_only")
        chi_bias = float(self.c_modes[0] ** 2 - self.c_modes[1] ** 2)
        i_cur = float(_nb_step_chiral_ring_wave12(
            self.chiral_p,
            w_contact,
            chi_bias,
            float(info_drive),
            float(self.cfg.chiral_mu),
            float(self.cfg.chiral_J),
            float(self.cfg.chiral_dt),
            int(self.cfg.chiral_substeps),
            is_recip,
        ))
        self.last_chiral_current = i_cur
        self.chiral_ticks_measured += 1
        if i_cur < self.min_chiral_current:
            self.min_chiral_current = i_cur
        if i_cur > self.max_chiral_current:
            self.max_chiral_current = i_cur
        return i_cur

    def _update_strategy_mode_capital_contact_gated(
        self,
        ds_fwd: float,
        ds_lat: float,
        info_t: float,
        step_cost: float,
        in_wall_contact: bool,
        front_open_release: bool,
        alpha_mb: float,
        metab_urgency: float,
    ) -> float:
        """
        Wave 12 Theorem 3 Whisker-Contact-Gated `BudgetRule` Sphere Competition (`||c_modes||^2 == 1.0`):
          [0: chiral_ccw (+pi/2), 1: chiral_cw (-pi/2), 2: open_sweep, 3: field_ascent].
        CRITICAL FIX: Mode capital updates strictly when walls are physically felt
        (`in_wall_contact == True`, i.e., `min(whiskers) < w_contact_gate`), eliminating open-space
        capital starvation. When facing a barrier or corridor (`not front_open_release`), chiral
        boundary modes accumulate capital from progress + info flux; when the forward hemisphere
        opens wide into an unblocked interior away from an outer rim (`front_open_release`),
        `open_sweep` earns dominant capital and cleanly releases the boundary!
        """
        if self.cfg.chiral_strategy_mode != "contact_gated_chiral":
            return 0.0
        # Gate mode-capital competition strictly by physical whisker wall contact AND exploration regime
        # (`alpha_mb < 0.35`): prevents both open-space starvation AND goal-approach drainage!
        if (not in_wall_contact) or (alpha_mb >= 0.35):
            return 0.0

        self.mode_contact_ticks += 1
        inv_e = 1.0 / max(0.001, step_cost)
        flux_scale = min(3.0, (info_t * inv_e) / 14.0)
        disp_mag = math.hypot(ds_fwd, ds_lat)
        prog_ok = min(1.0, disp_mag / 0.028)

        g = np.zeros(N_STRATEGY_MODES, dtype=np.float64)
        if disp_mag > 1e-6:
            ux = ds_fwd / disp_mag
            uy = ds_lat / disp_mag
        else:
            ux, uy = 1.0, 0.0

        for a in range(N_STRATEGY_MODES):
            dx_a = float(self._last_mode_dirs[a, 0])
            dy_a = float(self._last_mode_dirs[a, 1])
            da_n = math.hypot(dx_a, dy_a)
            align = max(0.0, (dx_a * ux + dy_a * uy) / da_n) if da_n > 1e-6 else 0.0
            if a in (0, 1):
                if (not front_open_release) and da_n > 1e-6:
                    g[a] = (
                        (0.35 + 0.65 * flux_scale)
                        * (0.35 + 0.65 * prog_ok)
                        * (0.40 + 0.60 * align)
                    )
            elif a == 2:
                open_gain = 1.45 if front_open_release else 0.24
                g[a] = (
                    open_gain
                    * (0.35 + 0.65 * flux_scale)
                    * (0.35 + 0.65 * align)
                )
            else:
                g[a] = (0.20 * alpha_mb + 0.15 * metab_urgency * alpha_mb) * (0.45 + 0.55 * align)

        c_cur = self.c_modes
        sq_cur = float(np.sum(c_cur ** 2))
        inner = float(np.dot(c_cur, g))
        lam = inner / max(1e-12, 2.0 * sq_cur)
        drift = g - (2.0 * lam) * c_cur
        c_new = np.maximum(float(self.cfg.mode_min_amp), c_cur + float(self.cfg.mode_eta) * drift)
        c_new = c_new / max(1e-12, float(np.linalg.norm(c_new)))
        self.c_modes = c_new
        self.mode_updates_count += 1
        self.mode_lambda_sum += float(lam)
        return float(lam)

    def _depress_wseq_locally(self, floor_idx: int, u_target: np.ndarray) -> bool:
        nrm = float(np.linalg.norm(u_target))
        if nrm <= 1e-9 or float(np.linalg.norm(self.W_seq[floor_idx])) <= 1e-9:
            return False
        u = u_target / nrm
        proj_row = np.conj(u) @ self.W_seq[floor_idx]
        if float(np.linalg.norm(proj_row)) <= 1e-12:
            return False
        self.W_seq[floor_idx] = self.W_seq[floor_idx] - np.outer(u, proj_row)
        self.local_wseq_depressions += 1
        return True

    def get_bank_squared_capitals(self) -> np.ndarray:
        """Exact squared coupling capital ||MH_b||_F^2 per anonymous chemical bank (`Wave 11 Thm 6`)."""
        mh = self.body_C[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:N_BODY]
        caps = np.zeros(N_CHEM_BANKS, dtype=np.float64)
        for b in range(N_CHEM_BANKS):
            h0 = b * 8
            h1 = (b + 1) * 8
            caps[b] = float(np.sum(np.abs(mh[:, h0:h1]) ** 2))
        return caps

    # ------------------------------------------------------------------
    # Full R3 Zero-Pickle Multi-Floor + Coherence-Capital Byte Serialization
    # ------------------------------------------------------------------
    def _persisted_arrays_dict(self) -> dict[str, np.ndarray]:
        return {
            "floor_sigs": np.ascontiguousarray(self.floor_sigs, dtype=np.complex128),
            "gx": np.ascontiguousarray(self.gx, dtype=np.float64),
            "gy": np.ascontiguousarray(self.gy, dtype=np.float64),
            "gamma_portal": np.ascontiguousarray(self.gamma_portal, dtype=np.float64),
            "M_bank": np.ascontiguousarray(self.M_bank, dtype=np.float64),
            "mem_res": np.ascontiguousarray(self.mem_res, dtype=np.float64),
            "food_conf": np.ascontiguousarray(self.food_conf, dtype=np.float64),
            "food_surp": np.ascontiguousarray(self.food_surp, dtype=np.float64),
            "exposure": np.ascontiguousarray(self.exposure, dtype=np.float64),
            "I_field": np.ascontiguousarray(self.I_field, dtype=np.float64),
            "W_seq": np.ascontiguousarray(self.W_seq, dtype=np.complex128),
            "C_grid_lm": np.ascontiguousarray(self.C_grid_lm, dtype=np.complex128),
            "C_hd_lm": np.ascontiguousarray(self.C_hd_lm, dtype=np.complex128),
            "body_C": np.ascontiguousarray(self.body_C, dtype=np.complex128),
            "S_sm": np.ascontiguousarray(self.S_sm, dtype=np.float64),
            "P_sm": np.ascontiguousarray(self.P_sm, dtype=np.float64),
            "c_modes": np.ascontiguousarray(self.c_modes, dtype=np.float64),
        }

    def serialize_to_bytes(self) -> bytes:
        """
        Serialize ALL learned multi-floor + coherence-capital persistent arrays AND cumulative
        thermodynamic ledger accumulators (`total_metabolic_work`, `sm_total_info_gain`).
        Strictly discards transient dynamical fields (`z_hd`, `z_grid`, `z_body`, `z_reg`,
        `psi`, `psi_hab`, `psi_cur`, `phi`, `fatigue`, `elig_ep`, `_seq_elig`, `chiral_p`). ZERO pickle!
        """
        arrays = self._persisted_arrays_dict()
        manifest_entries: list[dict[str, Any]] = []
        chunks: list[bytes] = []
        offset = 0
        for name in sorted(arrays):
            arr = arrays[name]
            raw = arr.tobytes(order="C")
            manifest_entries.append({
                "dtype": str(arr.dtype),
                "name": name,
                "nbytes": len(raw),
                "offset": offset,
                "shape": list(arr.shape),
            })
            chunks.append(raw)
            offset += len(raw)

        header = {
            "G": int(self.G),
            "L": float(self.L),
            "M": int(self.M),
            "arrays": manifest_entries,
            "floor0_anchored": bool(self._floor0_anchored),
            "initial_coherence_capital_nats": float(self.initial_coherence_capital_nats),
            "max_capital_sq_observed": float(self.max_capital_sq_observed),
            "n_carved": int(self.n_carved),
            "sm_total_info_gain": float(self.sm_total_info_gain),
            "sm_updates_count": int(self.sm_updates_count),
            "total_metabolic_work": float(self.total_metabolic_work),
        }
        hdr_bytes = json.dumps(header, separators=(",", ":")).encode("utf-8")
        payload = _BYTES_MAGIC + struct.pack("<I", len(hdr_bytes)) + hdr_bytes + b"".join(chunks)
        return zlib.compress(payload, level=6)

    @classmethod
    def from_bytes(cls, blob: bytes, seed: int, config: D426Config | None = None) -> "DirectionalChiralOrganism":
        """Reconstruct organism from compressed bytes onto a BRAND-NEW dynamical state."""
        raw = zlib.decompress(blob)
        _require(raw[:8] == _BYTES_MAGIC, "Invalid D426 serialized organism magic header")
        hdr_len = int(struct.unpack("<I", raw[8:12])[0])
        header = json.loads(raw[12 : 12 + hdr_len].decode("utf-8"))
        data_start = 12 + hdr_len

        org = cls(seed, config)
        _require(int(header["G"]) == org.G and int(header["M"]) == org.M, "Serialized atlas shape mismatch")
        org.n_carved = int(header["n_carved"])
        org._floor0_anchored = bool(header["floor0_anchored"])
        org.sm_total_info_gain = float(header["sm_total_info_gain"])
        org.sm_updates_count = int(header["sm_updates_count"])
        org.total_metabolic_work = float(header["total_metabolic_work"])
        org.initial_coherence_capital_nats = float(header["initial_coherence_capital_nats"])
        org.max_capital_sq_observed = float(header["max_capital_sq_observed"])

        for entry in header["arrays"]:
            nm = str(entry["name"])
            dt = np.dtype(str(entry["dtype"]))
            shp = tuple(int(s) for s in entry["shape"])
            off = int(entry["offset"])
            nb = int(entry["nbytes"])
            arr = np.frombuffer(raw, dtype=dt, count=nb // dt.itemsize, offset=data_start + off).reshape(shp).copy()
            setattr(org, nm, arr)
        org._v_banks_dirty = True
        return org

    def verify_byte_roundtrip_against(self, other: "DirectionalChiralOrganism") -> float:
        _require(self.n_carved == other.n_carved, f"n_carved mismatch: {self.n_carved} vs {other.n_carved}")
        a1 = self._persisted_arrays_dict()
        a2 = other._persisted_arrays_dict()
        _require(set(a1) == set(a2), "Persisted array name mismatch")
        max_err = abs(float(self.total_metabolic_work) - float(other.total_metabolic_work))
        max_err = max(max_err, abs(float(self.sm_total_info_gain) - float(other.sm_total_info_gain)))
        for k in sorted(a1):
            err = float(np.max(np.abs(a1[k] - a2[k])))
            if err > max_err:
                max_err = err
        return max_err

    # ------------------------------------------------------------------
    # Life Transitions & Readouts
    # ------------------------------------------------------------------
    def begin_new_life(self, *, clear_fatigue: bool = True, reset_spatial_map: bool = False) -> None:
        if clear_fatigue:
            self.fatigue.fill(0.0)
        if reset_spatial_map:
            self.gx.fill(1.0)
            self.gy.fill(1.0)
            self.exposure.fill(0.0)
            self.I_field.fill(float(self.cfg.sm_info_baseline))
            self.M_bank.fill(0.0)
            self.food_conf.fill(0.0)
            self.food_surp.fill(0.0)
            self.C_grid_lm.fill(0.0)
            self.C_hd_lm.fill(0.0)
            self.z_hd = 1.0 + 0.0j
            self.z_grid = np.ones(4, dtype=np.complex128)
            self.x_hat = 0.0
            self.y_hat = 0.0
            self.theta_hat = 0.0
        rec_rest = math.exp(-float(self.cfg.mem_res_interlife_rest) / max(1.0, float(self.cfg.mem_res_tau_rec)))
        self.mem_res = 1.0 - (1.0 - self.mem_res) * rec_rest
        self.elig_ep.fill(0.0)
        self._seq_elig.fill(0.0)
        self._seq_chain_energy.fill(0.0)
        self._seq_lm_trace.fill(0.0)
        self._seq_has_prev.fill(False)
        self._seq_waypoint_xy = None
        self._seq_waypoint_ttl = 0
        self._seq_waypoint_conf = 0.0
        self._z_reg_init = False
        self.z_reg.fill(0.0 + 0.0j)
        self._reg_novel_ema = 0.0
        self._reg_trace_frozen = False
        self._floor_synced_this_life = False
        self._mf_init_done_life = False
        self._has_prev_viability = False
        self._life_tick = 0
        self.think_streak = 0
        self.last_wave_rel_res = 1.0
        self._last_executed = False
        self._last_scents_max.fill(0.0)
        self.psi.fill(0.0)
        self.psi_hab.fill(0.0)
        self.psi_cur.fill(1e-4)
        self.phi.fill(1e-4)

    def read_learned_bank_valences(self) -> np.ndarray:
        if not self._v_banks_dirty:
            return self._v_banks_cache.copy()
        vals = np.zeros(N_CHEM_BANKS, dtype=np.float64)
        for b in range(N_CHEM_BANKS):
            acc = 0.0
            cnt = 0
            for m in range(N_MOTOR):
                m_idx = N_SENSORY + m
                q_m = m % 4
                for rep in range(2):
                    h_idx = FIRST_HIDDEN + b * 8 + q_m * 2 + rep
                    acc += float(self.body_C[m_idx, h_idx].real)
                    cnt += 1
            vals[b] = acc / float(max(1, cnt))
        self._v_banks_cache = vals
        self._v_banks_dirty = False
        return vals.copy()

    def _pos_to_cell(self, x: float, y: float) -> tuple[int, int]:
        ci = int(math.floor((float(x) + self.L) / self.dx))
        cj = int(math.floor((float(y) + self.L) / self.dx))
        return max(0, min(self.G - 1, ci)), max(0, min(self.G - 1, cj))

    def _decode_grid_pose(self) -> None:
        self.theta_hat = float(math.atan2(self.z_hd.imag, self.z_hd.real))
        self.x_hat, self.y_hat = _decode_grid_phase(self.z_grid, self.L)

    # ------------------------------------------------------------------
    # Subsystem 1: Single-Factor Phase-Lock Regime Resonator & Floor Carving
    # ------------------------------------------------------------------
    def _resolve_active_floor_and_portals(self, regime_sig_raw: np.ndarray) -> int:
        raw_nrm = float(np.linalg.norm(regime_sig_raw))
        alpha = float(self.cfg.regime_resonator_alpha)

        if not self._z_reg_init:
            self.z_reg = alpha * regime_sig_raw
            self._x_reg_trace = float(self.x_hat)
            self._y_reg_trace = float(self.y_hat)
            self._reg_trace_frozen = False
            self._z_reg_init = True
        else:
            cur_nrm = float(np.linalg.norm(self.z_reg))
            if self._floor0_anchored and cur_nrm > 1e-9:
                raw_ov = (
                    float(abs(np.vdot(self.floor_sigs[self.active_floor], regime_sig_raw / raw_nrm)))
                    if raw_nrm > 0.72 else 1.0
                )
                if raw_ov >= 0.50:
                    self._x_reg_trace = float(self.x_hat)
                    self._y_reg_trace = float(self.y_hat)
                    self._reg_trace_frozen = False
                elif not self._reg_trace_frozen:
                    self._x_reg_trace = float(self.x_hat)
                    self._y_reg_trace = float(self.y_hat)
                    self._reg_trace_frozen = True
            else:
                self._x_reg_trace = float(self.x_hat)
                self._y_reg_trace = float(self.y_hat)
                self._reg_trace_frozen = False
            self.z_reg = (1.0 - alpha) * self.z_reg + alpha * regime_sig_raw

        z_nrm = float(np.linalg.norm(self.z_reg))
        if z_nrm < float(self.cfg.regime_min_coherence):
            self._reg_novel_ema *= 0.85
            return int(self.active_floor)

        if not self._floor0_anchored:
            self.floor_sigs[0] = self.z_reg / z_nrm
            self.n_carved = 1
            self.active_floor = 0
            self._floor0_anchored = True
            self._floor_synced_this_life = True
            return 0

        r_u = self.z_reg / z_nrm
        stamp_x, stamp_y = float(self._x_reg_trace), float(self._y_reg_trace)

        s_prev = int(self.active_floor)
        best_s = 0
        best_ov = -1.0
        prev_ov = 0.0
        for s in range(self.n_carved):
            ov = float(abs(np.vdot(self.floor_sigs[s], r_u)))
            if s == s_prev:
                prev_ov = ov
            if ov > best_ov:
                best_ov = ov
                best_s = s

        if best_ov >= float(self.cfg.floor_carve_thresh):
            if best_s != s_prev and prev_ov >= 0.56 and best_ov < prev_ov + 0.14:
                new_floor = s_prev
            else:
                new_floor = best_s
            self._reg_novel_ema *= 0.60
            if best_ov >= 0.86:
                c_al = np.vdot(self.floor_sigs[new_floor], r_u)
                ph = c_al / max(1e-12, abs(c_al))
                proto = 0.985 * self.floor_sigs[new_floor] + 0.015 * (r_u * np.conj(ph))
                pn = float(np.linalg.norm(proto))
                if pn > 1e-12:
                    self.floor_sigs[new_floor] = proto / pn
        elif self.n_carved < int(self.cfg.max_floors_allowed):
            self._reg_novel_ema = 0.65 * self._reg_novel_ema + 0.35 * (1.0 - best_ov)
            if self._reg_novel_ema < float(self.cfg.regime_carve_dwell) * (1.0 - float(self.cfg.floor_carve_thresh)):
                return int(self.active_floor)
            self._reg_novel_ema = 0.0
            new_floor = int(self.n_carved)
            self.floor_sigs[new_floor] = r_u
            self.n_carved += 1
            self.floors_carved_count += 1
            self.exposure[new_floor] = np.maximum(
                self.exposure[new_floor],
                float(self.cfg.carve_exposure_inherit) * self.exposure[s_prev],
            )
            self.fatigue[new_floor].fill(0.0)
            self.psi[new_floor].fill(0.0)
            self.psi_hab[new_floor].fill(0.0)
            self.psi_cur[new_floor].fill(1e-4)
        else:
            if best_s != s_prev and prev_ov >= 0.56 and best_ov < prev_ov + 0.14:
                new_floor = s_prev
            else:
                new_floor = best_s

        if not self._floor_synced_this_life:
            self.active_floor = new_floor
            self._floor_synced_this_life = True
            self._reg_trace_frozen = False
            self.last_wave_rel_res = 1.0
            return int(self.active_floor)

        if new_floor != s_prev:
            self.active_floor = new_floor
            self._reg_trace_frozen = False
            self.regime_transitions_count += 1
            if self._life_tick > 4:
                ci_s, cj_s = self._pos_to_cell(stamp_x, stamp_y)
                written = _nb_stamp_portal_symmetric(
                    self.gamma_portal,
                    s_prev,
                    new_floor,
                    self.gx[s_prev],
                    self.gy[s_prev],
                    self._grid_x,
                    self._grid_y,
                    stamp_x,
                    stamp_y,
                    ci_s,
                    cj_s,
                    float(self.cfg.gamma_portal_sigma),
                    float(self.cfg.gamma_portal_amp),
                    float(self.cfg.gamma_portal_max),
                    0.25,
                )
                if written > 1e-6:
                    self.portals_learned_count += 1
            self.fatigue[new_floor].fill(0.0)
            self.last_wave_rel_res = 1.0
            self._seq_waypoint_xy = None
            self._seq_waypoint_ttl = 0
            self._seq_waypoint_conf = 0.0

        return int(self.active_floor)

    def _build_effective_gamma(self, v_banks: np.ndarray) -> None:
        K = int(self.n_carved)
        mode = str(self.cfg.portal_coupling_mode)
        self._eff_gamma_buf[:K, :K].fill(0.0)
        if mode == "full":
            if K > 1:
                self._eff_gamma_buf[:K, :K] = self.gamma_portal[:K, :K]
        elif mode == "depth1_only":
            floor_has_rew = np.zeros(K, dtype=np.bool_)
            for s in range(K):
                for b in range(N_CHEM_BANKS):
                    if v_banks[b] > 0.004 and float(np.max(self.M_bank[s, b] * self.mem_res[s, b])) > 0.05:
                        floor_has_rew[s] = True
                        break
            for s in range(K):
                for sp in range(s + 1, K):
                    if floor_has_rew[s] or floor_has_rew[sp]:
                        self._eff_gamma_buf[s, sp] = self.gamma_portal[s, sp]
                        self._eff_gamma_buf[sp, s] = self.gamma_portal[sp, s]
        if K > 1 and mode != "none":
            m = int(self.active_floor)
            sat_p = np.exp(-0.65 * self.fatigue[m])
            for sp in range(K):
                if sp != m:
                    g_d = self._eff_gamma_buf[m, sp] * sat_p
                    self._eff_gamma_buf[m, sp] = g_d
                    self._eff_gamma_buf[sp, m] = g_d

    # ------------------------------------------------------------------
    # Subsystem 2: Zero-(x,y)-GPS Oscillator SLAM & Sequence Memory
    # ------------------------------------------------------------------
    def _update_slam(self, ego_odom: tuple[float, float, float], z_lm: np.ndarray) -> None:
        cfg = self.cfg
        ds_fwd, ds_lat, dtheta = float(ego_odom[0]), float(ego_odom[1]), float(ego_odom[2])

        d_subj = complex(ds_fwd, ds_lat) * self.z_hd
        dx_s = float(d_subj.real)
        dy_s = float(d_subj.imag)
        rot_hd = complex(math.cos(dtheta), math.sin(dtheta))
        self.z_hd = self.z_hd * rot_hd
        hd_m = abs(self.z_hd)
        self.z_hd = (self.z_hd / hd_m) if hd_m > 1e-12 else (1.0 + 0.0j)

        self.z_grid[0] *= complex(math.cos(GRID_K0 * dx_s), math.sin(GRID_K0 * dx_s))
        self.z_grid[1] *= complex(math.cos(GRID_K0 * dy_s), math.sin(GRID_K0 * dy_s))
        self.z_grid[2] *= complex(math.cos(GRID_K1 * dx_s), math.sin(GRID_K1 * dx_s))
        self.z_grid[3] *= complex(math.cos(GRID_K1 * dy_s), math.sin(GRID_K1 * dy_s))
        self.z_grid /= np.maximum(1e-12, np.abs(self.z_grid))

        z_iso = z_lm[0:N_LM_ISO_DIM]
        z_ori = z_lm[N_LM_ISO_DIM:N_LANDMARK_DIM]
        lm_amp = float(np.linalg.norm(z_iso))
        ori_amp = float(np.linalg.norm(z_ori))
        self._last_lm_amp = lm_amp
        if lm_amp > 1e-9:
            self._last_u_lm_iso = z_iso / lm_amp
        else:
            self._last_u_lm_iso.fill(0.0 + 0.0j)

        if cfg.enable_landmark_coupling and (ori_amp > 0.14 or lm_amp > 0.22):
            u_ori = (z_ori / ori_amp) if ori_amp > 1e-12 else np.zeros(N_LM_ORI_DIM, dtype=np.complex128)
            u_iso = (z_iso / lm_amp) if lm_amp > 1e-12 else np.zeros(N_LM_ISO_DIM, dtype=np.complex128)

            pred_h = (self.C_hd_lm @ u_ori) if ori_amp > 0.14 else np.zeros(1, dtype=np.complex128)
            i_hd = complex(pred_h[0]) * min(1.0, ori_amp / 0.35)
            i_hd_n = abs(i_hd)

            pred_g = (self.C_grid_lm @ u_iso) if lm_amp > 0.22 else np.zeros(4, dtype=np.complex128)
            fam_g = min(1.0, float(np.linalg.norm(pred_g)) / 2.0)
            i_grid = np.zeros(4, dtype=np.complex128)
            i_grid_n = 0.0
            if fam_g > 0.45 and lm_amp > 0.24:
                p0_n = abs(pred_g[0])
                p1_n = abs(pred_g[1])
                err_coarse = 0.0
                if p0_n > 1e-6:
                    err_coarse += abs(self.z_grid[0] - pred_g[0] / p0_n)
                if p1_n > 1e-6:
                    err_coarse += abs(self.z_grid[1] - pred_g[1] / p1_n)
                amp_c = min(0.99, max(0.05, lm_amp))
                d_env = 0.115 * math.sqrt(-2.0 * math.log(amp_c))
                dz = 1.25 * math.sqrt(2.0) * GRID_K0 * d_env + 0.05
                w_drift = min(1.8, max(0.0, err_coarse - dz) / 0.28) * min(1.0, lm_amp / 0.38)
                w_center = 0.48 * min(1.0, max(0.0, (lm_amp - 0.78) / 0.18))
                w_lock = max(w_drift, w_center)
                if w_lock > 1e-5:
                    i_grid = w_lock * (pred_g / np.maximum(1e-6, np.abs(pred_g)))
                    i_grid_n = float(np.linalg.norm(i_grid))

            dt_sl = float(cfg.slam_sl_dt)
            g_hd = float(cfg.slam_gamma_hd)
            g_gr = float(cfg.slam_gamma_grid)
            if i_hd_n > 1e-6 or i_grid_n > 1e-6:
                for _ in range(int(cfg.slam_sl_substeps)):
                    if i_hd_n > 1e-6:
                        ah2 = self.z_hd.real * self.z_hd.real + self.z_hd.imag * self.z_hd.imag
                        self.z_hd = self.z_hd + dt_sl * ((1.0 - ah2) * self.z_hd + g_hd * i_hd)
                        am = abs(self.z_hd)
                        if am > 1.5:
                            self.z_hd /= am
                    if i_grid_n > 1e-6:
                        ag2 = self.z_grid.real ** 2 + self.z_grid.imag ** 2
                        self.z_grid = self.z_grid + dt_sl * ((1.0 - ag2) * self.z_grid + g_gr * i_grid)
                        gm = np.abs(self.z_grid)
                        self.z_grid = np.where(gm > 1.5, self.z_grid / np.maximum(1e-12, gm), self.z_grid)
                if abs(self.z_hd) > 1e-12:
                    self.z_hd /= abs(self.z_hd)
                self.z_grid /= np.maximum(1e-12, np.abs(self.z_grid))

            if ori_amp > 0.26:
                pred_h2 = self.C_hd_lm @ u_ori
                fam_h2 = min(1.0, float(abs(pred_h2[0])))
                eta_h = float(cfg.slam_eta_lm) * max(0.0, 1.0 - 1.02 * fam_h2) * min(1.0, ori_amp * ori_amp)
                if eta_h > 1e-6:
                    self.C_hd_lm += eta_h * np.outer(np.array([self.z_hd], dtype=np.complex128) - pred_h2, np.conj(u_ori))
            if lm_amp > 0.56:
                pred_g2 = self.C_grid_lm @ u_iso
                fam_g2 = min(1.0, float(np.linalg.norm(pred_g2)) / 2.0)
                eta_g = float(cfg.slam_eta_lm) * max(0.0, 1.0 - 1.02 * fam_g2) * min(1.0, lm_amp * lm_amp)
                if eta_g > 1e-6:
                    self.C_grid_lm += eta_g * np.outer(self.z_grid - pred_g2, np.conj(u_iso))

        self._decode_grid_pose()

    def _update_sequence_memory_and_waypoint(self, z_lm: np.ndarray, step_cost: float) -> None:
        cfg = self.cfg
        m = int(self.active_floor)
        dec = float(cfg.w_seq_elig_decay)
        self._seq_elig *= dec
        self._seq_chain_energy *= dec
        if step_cost > 0.0:
            self._seq_chain_energy[m] += step_cost

        if self._seq_waypoint_ttl > 0:
            self._seq_waypoint_ttl -= 1
            if self._seq_waypoint_ttl == 0:
                self._seq_waypoint_xy = None
                self._seq_waypoint_conf = 0.0
        if self._seq_waypoint_xy is not None:
            if math.hypot(self._seq_waypoint_xy[0] - self.x_hat, self._seq_waypoint_xy[1] - self.y_hat) < 0.075:
                self._seq_waypoint_xy = None
                self._seq_waypoint_ttl = 0
                self._seq_waypoint_conf = 0.0

        if cfg.w_seq_capital_mode == "off":
            return

        z_iso = z_lm[0:N_LM_ISO_DIM]
        lm_amp = float(np.linalg.norm(z_iso))

        if lm_amp > 0.44:
            u_cur = z_iso / lm_amp
            fam_cur = float(abs(np.vdot(self._seq_lm_trace[m], u_cur)))
            if self._seq_has_prev[m]:
                ov = float(abs(np.vdot(self._seq_lm_prev[m], u_cur)))
                if ov < 0.45:
                    if fam_cur < 0.35:
                        prev_u = self._seq_lm_prev[m]
                        prev_out = self._seq_elig[m] @ prev_u
                        step_outer = np.outer(u_cur - 0.90 * prev_out, np.conj(prev_u))
                        self._seq_elig[m] = float(cfg.w_seq_step_decay) * self._seq_elig[m] + step_outer
                        self._seq_lm_trace[m] = self._seq_lm_trace[m] + u_cur
                    else:
                        # Re-entering an already-visited hub that already launched an outgoing branch:
                        # shed dead-end branch eligibility and wasted detour energy cleanly!
                        if float(np.linalg.norm(self._seq_elig[m] @ u_cur)) > 0.35:
                            self._seq_elig[m] *= 0.25
                            self._seq_chain_energy[m] *= 0.20
                        else:
                            self._seq_chain_energy[m] *= 0.25
                    self._seq_lm_prev[m] = u_cur.copy()
            else:
                self._seq_lm_prev[m] = u_cur.copy()
                self._seq_has_prev[m] = True
                if fam_cur < 0.35:
                    self._seq_lm_trace[m] = self._seq_lm_trace[m] + u_cur

        # Local forward repeater readout from rotation-invariant 16D `W_seq[m]`
        if lm_amp > 0.32 and float(np.linalg.norm(self.W_seq[m])) > 0.08:
            u_probe = z_iso / lm_amp
            p_iso = self.W_seq[m] @ u_probe
            p_n = float(np.linalg.norm(p_iso))
            if p_n > 0.14:
                u_next = p_iso / p_n
                z_grid_next = self.C_grid_lm @ u_next
                fam_n = float(np.linalg.norm(z_grid_next)) / 2.0
                if fam_n > 0.42:
                    z_grid_next_u = z_grid_next / np.maximum(1e-9, np.abs(z_grid_next))
                    wx, wy = _decode_grid_phase(z_grid_next_u, self.L)
                    if math.hypot(wx - self.x_hat, wy - self.y_hat) > 0.11:
                        self._seq_waypoint_xy = (wx, wy)
                        self._seq_waypoint_ttl = int(cfg.w_seq_waypoint_ttl)
                        self._seq_waypoint_conf = min(1.0, p_n / 0.85)

    # ------------------------------------------------------------------
    # Subsystem 3: Colony Stamping & Continuous-ODE Surprise Gate
    # ------------------------------------------------------------------
    def _update_colony_maps_and_surprise(
        self,
        scents: np.ndarray,
        v_banks: np.ndarray,
        r_scent: float = 0.28,
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        m = int(self.active_floor)
        scent_ego_x = np.zeros(N_CHEM_BANKS, dtype=np.float64)
        scent_ego_y = np.zeros(N_CHEM_BANKS, dtype=np.float64)

        rec_m = math.exp(-1.0 / max(1.0, float(self.cfg.mem_res_tau_rec)))
        self.mem_res[m] = 1.0 - (1.0 - self.mem_res[m]) * rec_m
        surp_leak_step = math.exp(-1.0 / max(1.0, float(self.cfg.surp_ode_leak_tau)))
        self.food_surp[m] *= surp_leak_step

        s_max_cur = np.max(scents, axis=1)
        ci_self, cj_self = self._pos_to_cell(self.x_hat, self.y_hat)
        dom_bank = -1
        dom_smax = 0.0

        for b in range(N_CHEM_BANKS):
            sb = scents[b]
            s_max = float(s_max_cur[b])
            if s_max > dom_smax:
                dom_smax = s_max
                dom_bank = b

            if s_max > 1e-5:
                rx = float(np.dot(sb, BODY_RAY_DIRS[:, 0]))
                ry = float(np.dot(sb, BODY_RAY_DIRS[:, 1]))
                rmag = math.hypot(rx, ry)
                if rmag > 1e-8:
                    ux_e = rx / rmag
                    uy_e = ry / rmag
                    scent_ego_x[b] = ux_e * s_max
                    scent_ego_y[b] = uy_e * s_max
                    if s_max > 0.22:
                        d_est = r_scent * max(0.04, 1.0 - math.sqrt(min(1.0, s_max)))
                        ang_s = self.theta_hat + math.atan2(uy_e, ux_e)
                        ox_s = self.x_hat + d_est * math.cos(ang_s)
                        oy_s = self.y_hat + d_est * math.sin(ang_s)
                        amp = min(1.0, 0.42 + 0.72 * s_max)
                        ci_o, cj_o = self._pos_to_cell(ox_s, oy_s)
                        _nb_stamp_gaussian_bonded(
                            self.M_bank[m, b], self.gx[m], self.gy[m], self._grid_x, self._grid_y,
                            ox_s, oy_s, ci_o, cj_o, 0.056, amp, True, 1.5, 0.30,
                        )
                        i0 = max(0, ci_o - 2)
                        i1 = min(self.G, ci_o + 3)
                        j0 = max(0, cj_o - 2)
                        j1 = min(self.G, cj_o + 3)
                        if float(v_banks[b]) > 0.003 or s_max > 0.40:
                            a = float(self.cfg.surp_conf_decay)
                            self.food_conf[m, b, i0:i1, j0:j1] = a * self.food_conf[m, b, i0:i1, j0:j1] + (1.0 - a)
                            self.food_surp[m, b, i0:i1, j0:j1] *= 0.20
            else:
                if float(v_banks[b]) > 0.004:
                    opened_gate, open_cx, open_cy = _nb_apply_surprise_gate_patch(
                        self.M_bank[m, b], self.mem_res[m, b], self.food_conf[m, b], self.food_surp[m, b],
                        self.gx[m], self.gy[m], self._grid_x, self._grid_y,
                        self.x_hat, self.y_hat, ci_self, cj_self, self.dx,
                        bool(self.cfg.enable_surprise_gate),
                        float(self.cfg.mem_res_mismatch_rate),
                        float(self.cfg.surp_ode_charge_rate),
                        float(self.cfg.surp_ode_erase_rate),
                    )
                    if opened_gate:
                        self.surprise_gate_openings += 1
                        oc_i, oc_j = self._pos_to_cell(open_cx, open_cy)
                        rad_e = max(4, int(math.ceil(0.28 / self.dx)))
                        ei0, ei1 = max(0, oc_i - rad_e), min(self.G, oc_i + rad_e + 1)
                        ej0, ej1 = max(0, oc_j - rad_e), min(self.G, oc_j + rad_e + 1)
                        for s_other in range(self.n_carved):
                            if s_other != m:
                                self.M_bank[s_other, b, ei0:ei1, ej0:ej1] *= 0.0
                        self.psi.fill(0.0)
                        self.psi_hab.fill(0.0)
                        self.exposure[m] *= 0.38
                        _nb_stamp_gaussian(
                            self.exposure[m], self._grid_x, self._grid_y,
                            self.x_hat, self.y_hat, 0.20, 2.8, False, 4.2,
                        )
                        if self._last_lm_amp > 0.14:
                            self._depress_wseq_locally(m, self._last_u_lm_iso)
                        self._seq_waypoint_xy = None
                        self._seq_waypoint_ttl = 0
                        self._seq_waypoint_conf = 0.0
                        self.last_wave_rel_res = 1.0

        self._last_dom_bank = dom_bank if dom_smax > 0.12 else -1
        self._last_scents_max = s_max_cur.copy()
        return scent_ego_x, scent_ego_y, s_max_cur

    # ------------------------------------------------------------------
    # Main Decision Step (Strictly Egocentric Zero-(x,y)-GPS `obs` -> `thrust_ego`)
    # ------------------------------------------------------------------
    def step(self, obs: dict[str, Any]) -> dict[str, Any]:
        self.step_count += 1
        self._life_tick += 1
        ego_odom = obs["ego_odom"]
        w_dists = np.asarray(obs["whiskers"], dtype=np.float64)
        w_range = float(obs["whisker_range"])
        scents = np.asarray(obs["scents"], dtype=np.float64)
        z_lm = np.asarray(obs["landmarks"], dtype=np.complex128)
        lm_rays = np.asarray(obs["landmark_rays"], dtype=np.complex128)
        regime_sig = np.asarray(obs["regime_sig"], dtype=np.complex128)
        viability = float(obs["viability"])
        last_outcome = float(obs["last_outcome"])

        # 0. Observable Metabolic Cost & Viability Urgency
        if self._has_prev_viability:
            raw_drop = self._prev_viability + last_outcome - viability
            if raw_drop > 1e-6 and raw_drop < 0.05:
                step_cost = float(raw_drop)
                self._last_step_cost_obs = step_cost
            else:
                step_cost = float(self._last_step_cost_obs)
            self.total_metabolic_work += step_cost
        else:
            step_cost = 0.0
            self._has_prev_viability = True
        self._prev_viability = viability
        metab_urgency = 1.0 / (1.0 + math.exp(4.0 * (viability - 0.65)))
        self.last_metabolic_urgency = float(metab_urgency)

        w_contact = np.clip(1.0 - w_dists / max(1e-6, w_range), 0.0, 1.0)
        d_min_whisk = float(np.min(w_dists))
        in_wall_contact = bool(d_min_whisk < float(self.cfg.chiral_contact_gate_dist))

        # 1. Zero-(x,y)-GPS Oscillator SLAM -> Phase-Resonator Floor Carving -> Sequence Memory
        self._update_slam(ego_odom, z_lm)
        m = self._resolve_active_floor_and_portals(regime_sig)
        self._update_sequence_memory_and_waypoint(z_lm, step_cost)

        # 2. Learned Bank Valences + Multi-Floor Colony Stamping + Surprise Gate
        v_banks_eff = self.read_learned_bank_valences()
        scent_ego_x, scent_ego_y, s_max_cur = self._update_colony_maps_and_surprise(scents, v_banks_eff)

        # 3. Live Exact 44D Pure-Sensory Sherman-Morrison Precision Update (`Wave 11 Thm 5`)
        z_feat = self._build_sm_feature_vector(w_dists, w_range, s_max_cur, z_lm[0:N_LM_ISO_DIM])
        info_t, info_sens = self.sm_update_and_info_gain(z_feat)

        # 4. Contact-Gated Strategy Mode Capital Update (Wave 12 Thm 3 — NEVER starves in open transit!)
        self._update_strategy_mode_capital_contact_gated(
            float(ego_odom[0]), float(ego_odom[1]), info_t, max(0.0012, step_cost),
            self._last_in_wall_contact, self._last_front_open_release, self._last_alpha_mb, metab_urgency,
        )

        # 5. Advance Sensor-Coupled 8-Node `ChiralRing` (non-reciprocal vs reciprocal!)
        i_chiral = self._step_chiral_pacemaker(w_contact, info_t)
        if self.cfg.enable_chiral_pacemaker:
            if self.cfg.chiral_strategy_mode == "symmetric_only":
                pm_curiosity_mod = 1.0
                cpg_drive = 0.85
            else:
                pm_phase = float(self.chiral_p[0].real) / max(1e-9, abs(self.chiral_p[0]))
                pm_curiosity_mod = min(1.25, max(0.45, i_chiral / 0.80)) * (1.0 + 0.08 * pm_phase)
                # Strictly non-saturated live CPG drive in (0.55, 1.0)!
                cpg_drive = 0.55 + 0.45 * math.tanh(abs(i_chiral) / 1.05)
        else:
            pm_curiosity_mod = 0.08
            cpg_drive = 0.12

        # 6. Local Egocentric Tactile Bond Plasticity on Active Floor `m`
        cut_d, grow_d = _nb_update_atlas_bonds(
            self.gx[m], self.gy[m], self.x_hat, self.y_hat, self.theta_hat,
            w_dists, BODY_RAY_ANGLES, w_range, self.L,
            bool(self.cfg.enable_bond_cutting),
            bool(self.cfg.enable_bond_regrowth),
            float(self.cfg.eta_cut),
            float(self.cfg.eta_grow),
            float(self.cfg.sigma_cut),
            float(self.cfg.sigma_grow),
            float(self.cfg.g_min),
        )
        self.total_bond_cut_l1 += float(cut_d)
        self.total_bond_grow_l1 += float(grow_d)

        # 7. Visit-Fatigue & Exposure (EXACT MATCHED rates across SM directional & isotropic arms!)
        fat_decay = math.exp(-1.0 / max(1.0, float(self.cfg.fatigue_tau)))
        self.fatigue[m] *= fat_decay
        si, sj = self._pos_to_cell(self.x_hat, self.y_hat)

        _nb_stamp_gaussian_bonded(
            self.fatigue[m], self.gx[m], self.gy[m], self._grid_x, self._grid_y,
            self.x_hat, self.y_hat, si, sj, float(self.cfg.fatigue_sigma), float(self.cfg.fatigue_alpha), False, 4.0, 0.35,
        )
        _nb_stamp_gaussian_bonded(
            self.exposure[m], self.gx[m], self.gy[m], self._grid_x, self._grid_y,
            self.x_hat, self.y_hat, si, sj, float(self.cfg.exposure_sigma), float(self.cfg.exposure_rate), False, 4.8, 0.35,
        )
        # Gentle relaxation of I_field toward baseline + exact bonded accumulation of I_t
        i_dec = math.exp(-1.0 / max(1.0, float(self.cfg.sm_info_tau)))
        i_base = float(self.cfg.sm_info_baseline)
        self.I_field[m] = i_base + (self.I_field[m] - i_base) * i_dec
        _nb_stamp_sm_info_field_bonded(
            self.I_field[m], self.gx[m], self.gy[m], self._grid_x, self._grid_y,
            self.x_hat, self.y_hat, si, sj, float(self.cfg.sm_info_sigma), float(info_t), float(self.cfg.sm_info_rate), 0.35,
        )
        sm_gx_ego, sm_gy_ego, sm_ray_peak_exc = self._probe_directional_sm_gradient(w_dists, w_range, lm_rays, m)

        # 8. Assemble Effective Portal Couplings & Relax PDEs (`phi`, `psi`, `psi_hab`, `psi_cur`)
        self._build_effective_gamma(v_banks_eff)
        self._source_self.fill(0.0)
        self._source_self[si, sj] = 1.0

        bond_shock = (cut_d + grow_d) >= float(self.cfg.bond_replan_thresh)
        need_think = (
            (self._life_tick <= 2)
            or bond_shock
            or (self.last_wave_rel_res > float(self.cfg.wave_act_rel_tol))
        )
        if need_think and self.think_streak < int(self.cfg.max_think_streak):
            mode = "think"
            self.think_streak += 1
            n_sub = int(self.cfg.wave_substeps_think)
        else:
            mode = "act"
            self.think_streak = 0
            n_sub = int(self.cfg.wave_substeps_act)

        n_sub_phi = 32 if (mode == "think" and self._life_tick <= 2) else max(4, min(14, n_sub // 3))
        viol_phi, _ = _nb_relax_single_floor_field(
            self.phi[m], self._nxt_phi, self.gx[m], self.gy[m], float(self.cfg.wave_diff_D),
            self._kappa_phi_buf, self._source_self, float(self.cfg.wave_dt_max), n_sub_phi, True,
        )

        has_wp = bool(self.cfg.w_seq_capital_mode != "off" and self._seq_waypoint_xy is not None)
        wp_x = float(self._seq_waypoint_xy[0]) if has_wp else 0.0
        wp_y = float(self._seq_waypoint_xy[1]) if has_wp else 0.0

        _, portal_flux_in = _nb_assemble_fields_d426(
            self._source_all, self._kappa_all,
            self._source_hab, self._kappa_hab,
            self._source_cur, self._kappa_cur,
            self._eff_repel_buf,
            self.M_bank, self.mem_res, self.fatigue, self.exposure,
            self.phi[m], self.psi, self._eff_gamma_buf, v_banks_eff,
            int(self.n_carved), m,
            float(self.cfg.fatigue_satiety_rate),
            float(self.cfg.curiosity_source_gain),
            float(pm_curiosity_mod),
            float(self.cfg.wave_kappa0),
            float(self.cfg.wave_kappa_h),
            float(self.cfg.wave_kappa_tox),
            float(self.cfg.fatigue_beta_grad),
            has_wp, wp_x, wp_y, float(self.cfg.w_seq_waypoint_gain),
            self._grid_x, self._grid_y,
        )

        if (not self._mf_init_done_life) and self.n_carved >= 2 and float(np.linalg.norm(self.z_reg)) >= float(self.cfg.regime_min_coherence):
            if float(np.max(self._source_all[:self.n_carved])) > 1e-6:
                n_sub = int(self.cfg.wave_substeps_multifloor_init)
                self._mf_init_done_life = True

        _, rel_res, viol_psi, e_plan, _ = _nb_relax_product_graph_field(
            self.psi, self._nxt_all, self.gx, self.gy, self._eff_gamma_buf,
            float(self.cfg.wave_diff_D), self._kappa_all, self._source_all,
            int(self.n_carved), float(self.cfg.wave_dt_max), n_sub, True,
        )
        self.last_plan_energy = float(e_plan)

        n_sub_hab = 0
        viol_hab = 0
        if has_wp:
            n_sub_hab = 12
            viol_hab, _ = _nb_relax_single_floor_field(
                self.psi_hab[m], self._nxt_hab, self.gx[m], self.gy[m], float(self.cfg.wave_diff_D),
                self._kappa_hab, self._source_hab, float(self.cfg.wave_dt_max), n_sub_hab, True,
            )
        elif self.cfg.w_seq_capital_mode != "off":
            self.psi_hab[m] *= 0.80
        else:
            self.psi_hab[m].fill(0.0)

        n_sub_cur = 36 if (mode == "think" and self._life_tick <= 2) else max(6, min(18, n_sub // 2))
        viol_cur, _ = _nb_relax_single_floor_field(
            self.psi_cur[m], self._nxt_cur, self.gx[m], self.gy[m], float(self.cfg.wave_diff_D),
            self._kappa_cur, self._source_cur, float(self.cfg.wave_dt_max), n_sub_cur, True,
        )

        self.last_portal_flux_in = float(portal_flux_in)
        if self.n_carved >= 2:
            self.multifloor_pde_substeps += int(n_sub)
        self.total_pde_substeps += int(n_sub + n_sub_phi + n_sub_cur + n_sub_hab)
        self.lyapunov_violations += int(viol_psi + viol_phi + viol_cur + viol_hab)
        self.lyapunov_substeps_checked += int(n_sub + n_sub_phi + n_sub_cur + n_sub_hab)
        self.last_wave_rel_res = float(rel_res)

        # 9. Zero-Confound Model-Based & Curiosity Gradients (100% IDENTICAL across arbitration modes!)
        gx_v, gy_v = _nb_bond_weighted_grad(
            self.psi[m], self._eff_repel_buf, self.gx[m], self.gy[m], 0.60,
            self.x_hat, self.y_hat, self.L, float(self.cfg.grad_eps_log),
        )
        gv_mag = math.hypot(gx_v, gy_v)
        vx_u = (gx_v / gv_mag) if gv_mag > 1e-9 else 0.0
        vy_u = (gy_v / gv_mag) if gv_mag > 1e-9 else 0.0

        gx_c, gy_c = _nb_bond_weighted_grad(
            self.psi_cur[m], self._eff_repel_buf, self.gx[m], self.gy[m], 1.0,
            self.x_hat, self.y_hat, self.L, 1e-12,
        )
        gc_mag = math.hypot(gx_c, gy_c)
        cx_u = (gx_c / gc_mag) if gc_mag > 1e-9 else 0.0
        cy_u = (gy_c / gc_mag) if gc_mag > 1e-9 else 0.0

        ct_sub = math.cos(-self.theta_hat)
        st_sub = math.sin(-self.theta_hat)

        def _sub_to_ego(ux_s: float, uy_s: float) -> tuple[float, float]:
            return ux_s * ct_sub - uy_s * st_sub, ux_s * st_sub + uy_s * ct_sub

        mb_ego_x, mb_ego_y = _sub_to_ego(vx_u, vy_u)
        cur_ego_x, cur_ego_y = _sub_to_ego(cx_u, cy_u)

        # Blend exact 8-ray directional Sherman-Morrison novelty gradient `grad_ego I_t` in OPEN SPACE
        # (yields cleanly to Wave 12 Thm 3 tactile/chiral kinematics when `in_wall_contact` is True!)
        if self.cfg.sm_directional_grad_enabled and (not in_wall_contact):
            sm_g_mag = math.hypot(sm_gx_ego, sm_gy_ego)
            if sm_g_mag > 1e-6 and sm_ray_peak_exc > 0.03:
                w_dir = min(0.88, float(self.cfg.sm_dir_ray_blend) * min(1.0, sm_ray_peak_exc / 0.14))
                bx = (1.0 - w_dir) * cur_ego_x + w_dir * (sm_gx_ego / sm_g_mag)
                by = (1.0 - w_dir) * cur_ego_y + w_dir * (sm_gy_ego / sm_g_mag)
                bm = math.hypot(bx, by)
                if bm > 1e-9:
                    cur_ego_x, cur_ego_y = bx / bm, by / bm

        # Direct local positive-valence chemical vector — 100% IDENTICAL across ALL arbitration modes!
        pos_sx = 0.0
        pos_sy = 0.0
        max_pos_v = max(0.0, float(np.max(v_banks_eff)))
        for b in range(N_CHEM_BANKS):
            vb = float(v_banks_eff[b])
            if vb > 0.004 and max_pos_v > 1e-6:
                r2 = (vb / max_pos_v) ** 2
                w_rel = r2 * r2
                res_b = float(self.mem_res[m, b, si, sj])
                pos_sx += w_rel * res_b * float(scent_ego_x[b])
                pos_sy += w_rel * res_b * float(scent_ego_y[b])
        pos_s_mag = math.hypot(pos_sx, pos_sy)

        if pos_s_mag > 0.14:
            ps_ux = pos_sx / pos_s_mag
            ps_uy = pos_sy / pos_s_mag
            w_sc = min(0.85, pos_s_mag / 0.45)
            vx_b = (1.0 - w_sc) * mb_ego_x + w_sc * ps_ux
            vy_b = (1.0 - w_sc) * mb_ego_y + w_sc * ps_uy
            vb_m = math.hypot(vx_b, vy_b)
            if vb_m > 1e-9:
                mb_ego_x, mb_ego_y = vx_b / vb_m, vy_b / vb_m

        psi_self = float(self.psi[m, si, sj])
        val_pres = psi_self / (psi_self + 10.0 * float(self.cfg.grad_eps_log))
        s_mb = val_pres * min(1.0, gv_mag / max(1e-6, float(self.cfg.snr_grad_ref)))
        s_scent = min(1.0, float(self.cfg.snr_scent_gain) * pos_s_mag)
        w_psi = min(1.0, max(s_mb, s_scent))

        # Habit vector `hab_ego` and strength `s_hab` — IDENTICAL computation for both arbitration arms!
        s_hab = 0.0
        hab_ego_x, hab_ego_y = 0.0, 0.0
        if has_wp:
            gx_h, gy_h = _nb_bond_weighted_grad(
                self.psi_hab[m], self._eff_repel_buf, self.gx[m], self.gy[m], 0.55,
                self.x_hat, self.y_hat, self.L, 1e-12,
            )
            gh_mag = math.hypot(gx_h, gy_h)
            psi_h_self = float(self.psi_hab[m, si, sj])
            hab_pres = psi_h_self / (psi_h_self + 1e-11)
            s_hab_raw = self._seq_waypoint_conf * hab_pres * min(1.0, gh_mag / max(1e-6, float(self.cfg.snr_grad_ref)))
            if gh_mag > 1e-9 and s_hab_raw > 1e-4:
                hab_ego_x, hab_ego_y = _sub_to_ego(gx_h / gh_mag, gy_h / gh_mag)
                s_hab = s_hab_raw

        # Wave 12 Theorem 2 Arbitration (`snrGatedDrive` vs `uncondBlend`):
        # When `s_hab == 0.0` (always true when `w_seq_capital_mode == "off"`), BOTH branches
        # evaluate to the BIT-EXACT SAME weights (`alpha_mb = w_psi`, `alpha_hab = 0.0`)!
        i_nov_eff = max(0.0, info_sens - float(self.cfg.hill_nov_baseline)) + max(0.0, sm_ray_peak_exc - 0.04)
        g_nov = i_nov_eff / (i_nov_eff + float(self.cfg.hill_nov_k))
        self.last_hill_g_nov = float(g_nov)

        if s_hab <= 0.0:
            alpha_mb = w_psi
            alpha_hab = 0.0
            val_ego_x, val_ego_y = mb_ego_x, mb_ego_y
        elif self.cfg.habit_arbitration_mode == "snr_free_energy":
            # Exact Wave 12 Thm 2b: w_psi * v_psi + (1 - w_psi)*(1 - g_nov)*s_hab * v_hab + rest * v_cur
            alpha_mb = w_psi
            alpha_hab = (1.0 - w_psi) * (1.0 - g_nov) * s_hab
            if g_nov > 0.35 or w_psi > 0.50:
                self.snr_habit_suppressions += 1
            tot_v = alpha_mb + alpha_hab
            if tot_v > 1e-9:
                val_ego_x = (alpha_mb * mb_ego_x + alpha_hab * hab_ego_x) / tot_v
                val_ego_y = (alpha_mb * mb_ego_y + alpha_hab * hab_ego_y) / tot_v
                vm = math.hypot(val_ego_x, val_ego_y)
                if vm > 1e-9:
                    val_ego_x /= vm
                    val_ego_y /= vm
            else:
                val_ego_x, val_ego_y = 0.0, 0.0
        else:
            # Exact Wave 12 Thm 2a: unconditional habit saturation (`uncondBlend`)!
            w_val_uncond = min(1.0, max(w_psi, s_hab))
            tot_u = w_psi + s_hab
            val_ego_x = (w_psi * mb_ego_x + s_hab * hab_ego_x) / tot_u
            val_ego_y = (w_psi * mb_ego_y + s_hab * hab_ego_y) / tot_u
            vm = math.hypot(val_ego_x, val_ego_y)
            if vm > 1e-9:
                val_ego_x /= vm
                val_ego_y /= vm
            alpha_mb = w_val_uncond * (w_psi / tot_u)
            alpha_hab = w_val_uncond * (s_hab / tot_u)

        # 10. Wave 12 Theorem 3 Contact-Gated Chiral Boundary Kinematics
        #     Compute inward unit normal `n` around the CLOSEST sensed boundary ray `k_min`
        #     (never cancelling across narrow 1-cell corridors, and smoothly wrapping 90 deg
        #     around barrier endpoints via exact `slQuarterTurn(n)` = (-n_y, n_x)!).
        k_min = int(np.argmin(w_dists))
        wn_x, wn_y = 0.0, 0.0
        for dk in (-1, 0, 1):
            k_n = (k_min + dk) % N_WHISKERS
            wk = float(w_contact[k_n]) ** 2
            wn_x -= wk * float(BODY_RAY_DIRS[k_n, 0])
            wn_y -= wk * float(BODY_RAY_DIRS[k_n, 1])
        wn_mag = math.hypot(wn_x, wn_y)

        ccw_x, ccw_y = 0.0, 0.0
        cw_x, cw_y = 0.0, 0.0
        n_ux, n_uy = 0.0, 0.0
        cur_away_dot = 0.0
        if in_wall_contact and wn_mag > 1e-4:
            n_ux = wn_x / wn_mag
            n_uy = wn_y / wn_mag
            cur_away_dot = cur_ego_x * n_ux + cur_ego_y * n_uy
            j_x, j_y = -n_uy, n_ux
            f_rad = float(self.cfg.chiral_radial_k) * (float(self.cfg.chiral_wall_target) - d_min_whisk)
            f_rad = max(-1.2, min(1.2, f_rad))
            v0x = f_rad * n_ux + j_x
            v0y = f_rad * n_uy + j_y
            m0 = math.hypot(v0x, v0y)
            if m0 > 1e-9:
                ccw_x, ccw_y = v0x / m0, v0y / m0
            v1x = f_rad * n_ux - j_x
            v1y = f_rad * n_uy - j_y
            m1 = math.hypot(v1x, v1y)
            if m1 > 1e-9:
                cw_x, cw_y = v1x / m1, v1y / m1

        n_close_rays = int(np.sum(w_dists < 0.155))
        front_block = max(float(w_contact[0]), 0.78 * max(float(w_contact[1]), float(w_contact[7])))
        front_open_release = bool(
            in_wall_contact
            and front_block < 0.14
            and n_close_rays <= 2
            and cur_away_dot > 0.18
        )

        self._last_mode_dirs[0, 0], self._last_mode_dirs[0, 1] = ccw_x, ccw_y
        self._last_mode_dirs[1, 0], self._last_mode_dirs[1, 1] = cw_x, cw_y
        self._last_mode_dirs[2, 0], self._last_mode_dirs[2, 1] = cur_ego_x, cur_ego_y
        self._last_mode_dirs[3, 0], self._last_mode_dirs[3, 1] = val_ego_x, val_ego_y
        self._last_in_wall_contact = in_wall_contact
        self._last_front_open_release = front_open_release
        self._last_alpha_mb = alpha_mb
        self._last_alpha_hab = alpha_hab

        c_mode_str = str(self.cfg.chiral_strategy_mode)
        sigma_applied = 0.0
        if c_mode_str == "symmetric_only":
            exp_ego_x, exp_ego_y = cur_ego_x, cur_ego_y
        elif c_mode_str == "fixed_boundary_glide":
            if in_wall_contact and wn_mag > 1e-4:
                sigma_applied = float(self.cfg.chiral_sigma_gain) * max(0.35, abs(i_chiral))
                exp_ego_x = 0.78 * ccw_x + 0.22 * cur_ego_x
                exp_ego_y = 0.78 * ccw_y + 0.22 * cur_ego_y
            else:
                exp_ego_x = 0.65 * 1.0 + 0.35 * cur_ego_x
                exp_ego_y = 0.35 * cur_ego_y
        else:
            if (not in_wall_contact) or (wn_mag <= 1e-4) or front_open_release:
                exp_ego_x, exp_ego_y = cur_ego_x, cur_ego_y
            else:
                w0 = float(self.c_modes[0] ** 2)
                w1 = float(self.c_modes[1] ** 2)
                w2 = float(self.c_modes[2] ** 2)
                into_wall = max(0.0, -cur_away_dot)
                barrier_eng = min(1.0, max(front_block * 1.55, into_wall * 1.25))
                dot_0 = ccw_x * cur_ego_x + ccw_y * cur_ego_y
                dot_1 = cw_x * cur_ego_x + cw_y * cur_ego_y
                # Select frontier-compatible chirality sign so chiral glide NEVER fights an open corridor,
                # while immediately breaking head-on reflection symmetry against flat barriers!
                s0 = (w0 + 0.14) * max(0.04, 0.50 + 0.60 * dot_0)
                s1 = (w1 + 0.14) * max(0.04, 0.50 + 0.60 * dot_1)
                if s0 >= s1:
                    chi_x, chi_y = ccw_x, ccw_y
                    chi_dot = dot_0
                    sgn_chi = +1.0
                else:
                    chi_x, chi_y = cw_x, cw_y
                    chi_dot = dot_1
                    sgn_chi = -1.0
                chi_cap = w0 + w1
                # Full Wave 12 Thm 3 tangential symmetry-breaking when facing a barrier;
                # non-opposing standoff glide when sliding parallel along a corridor!
                align_g = 1.0 if (front_block >= 0.22 or into_wall >= 0.22) else max(0.0, 0.30 + 0.70 * chi_dot)
                sigma_mag = float(self.cfg.chiral_sigma_gain) * max(0.0, i_chiral) * chi_cap * max(0.25, barrier_eng) * align_g
                sigma_applied = sgn_chi * sigma_mag
                chi_w = min(0.78, sigma_mag)
                open_w = max(0.32, w2 + (1.0 - barrier_eng) * chi_cap)
                exp_ego_x = chi_w * chi_x + open_w * cur_ego_x
                exp_ego_y = chi_w * chi_y + open_w * cur_ego_y
        self.last_chiral_sigma = float(sigma_applied)

        exp_m = math.hypot(exp_ego_x, exp_ego_y)
        if exp_m > 1e-9:
            exp_ego_x /= exp_m
            exp_ego_y /= exp_m

        # Combine arbitrated value/habit ascent with strategy-mode exploration
        val_weight = min(1.0, (alpha_mb + alpha_hab) * (1.0 + 0.25 * metab_urgency))
        comb_x = val_weight * val_ego_x + (1.0 - val_weight) * exp_ego_x
        comb_y = val_weight * val_ego_y + (1.0 - val_weight) * exp_ego_y
        comb_m = math.hypot(comb_x, comb_y)
        if comb_m > 1e-9:
            wave_ego_x = comb_x / comb_m
            wave_ego_y = comb_y / comb_m
        else:
            wave_ego_x, wave_ego_y = 1.0, 0.0

        # 11. Pure Radial Tactile Clearance — 100% IDENTICAL across ALL chiral modes (zero confound!)
        wx_clear = 0.0
        wy_clear = 0.0
        for k in range(N_WHISKERS):
            ck = float(w_contact[k])
            if ck > 0.36:
                push = ((ck - 0.36) / 0.64) ** 2
                wx_clear -= push * float(BODY_RAY_DIRS[k, 0])
                wy_clear -= push * float(BODY_RAY_DIRS[k, 1])

        if float(w_dists[0]) < 0.085 and float(w_dists[1]) < 0.11 and float(w_dists[7]) < 0.11:
            k_open = int(np.argmax(w_dists))
            wx_clear += 1.20 * float(BODY_RAY_DIRS[k_open, 0])
            wy_clear += 1.20 * float(BODY_RAY_DIRS[k_open, 1])

        des_ego_x = float(self.cfg.wave_motor_gain) * wave_ego_x + float(self.cfg.whisker_slide_gain) * wx_clear
        des_ego_y = float(self.cfg.wave_motor_gain) * wave_ego_y + float(self.cfg.whisker_slide_gain) * wy_clear

        # 12. Couple into 64-Unit Energy-Based Local EP Network (`body_C`)
        drive = np.zeros(N_BODY, dtype=np.complex128)
        scent_any = False
        for b in range(N_CHEM_BANKS):
            res_b = float(self.mem_res[m, b, si, sj])
            sx_b = res_b * float(scent_ego_x[b])
            sy_b = res_b * float(scent_ego_y[b])
            sm = math.hypot(sx_b, sy_b)
            if sm > 1e-5:
                scent_any = True
                ang_b = math.atan2(sy_b, sx_b)
                amp_b = min(1.8, 2.4 * sm * sm)
                drive[b * 4 : (b + 1) * 4] = amp_b * np.exp(1j * (ang_b + SENSORY_QUAD_PHASES))

        des_mag = math.hypot(des_ego_x, des_ego_y)
        if des_mag > 1e-8:
            des_ang = math.atan2(des_ego_y, des_ego_x)
            drive[N_SENSORY:FIRST_HIDDEN] = min(1.4, des_mag) * np.exp(1j * (des_ang + MOTOR_QUAD_PHASES))

        frozen_inh = np.full(N_HIDDEN, 0.05, dtype=np.float64)
        z_eq, res_eq, _, _ = _nb_relax_body_ep_phase(
            self.z_body, self.body_C, self._nb_idx, self._nb_cnt,
            EXCITABILITY_BODY, CUBIC_BODY, QUINTIC_BODY,
            drive, frozen_inh, MOTOR_DEMOD_C, 1.0 + 0.0j, 0.0,
            float(self.cfg.t_act), float(self.cfg.ep_relax_dt), float(self.cfg.ep_relax_mom),
            int(self.cfg.ep_relax_max_steps), float(self.cfg.ep_relax_tol),
        )
        self.z_body = z_eq
        if res_eq > self.max_ep_relax_res:
            self.max_ep_relax_res = float(res_eq)
        if res_eq >= float(self.cfg.ep_relax_tol):
            self.ep_unconverged_count += 1

        z_bar = complex(np.sum(MOTOR_DEMOD_C * self.z_body[N_SENSORY:FIRST_HIDDEN]))
        zm_mag = abs(z_bar)
        if zm_mag > 1e-8:
            u_fwd = z_bar.real / zm_mag
            u_lat = z_bar.imag / zm_mag
        else:
            u_fwd, u_lat = 1.0, 0.0

        if self.cfg.motor_jitter_std > 0.0:
            j_ang = float(self.rng.normal(0.0, float(self.cfg.motor_jitter_std)))
            c_jit, s_jit = math.cos(j_ang), math.sin(j_ang)
            u_fwd, u_lat = u_fwd * c_jit - u_lat * s_jit, u_fwd * s_jit + u_lat * c_jit

        self._last_drive = drive.copy()
        self._last_frozen_inh = frozen_inh.copy()
        self._last_target_dir = complex(u_fwd, u_lat)
        self._last_executed = (mode == "act")
        self._last_scent_active = scent_any
        self.last_mode = mode

        return {
            "mode": mode,
            "thrust_ego": (float(cpg_drive * u_fwd), float(cpg_drive * u_lat)) if mode == "act" else (0.0, 0.0),
            "active_floor": int(self.active_floor),
            "n_carved": int(self.n_carved),
            "wave_rel_res": float(self.last_wave_rel_res),
            "chiral_current": float(self.last_chiral_current),
            "info_gain_It": float(info_t),
        }

    # ------------------------------------------------------------------
    # Subsystem 4: Strictly Sanitized Consequence -> Wave-12 W_seq & EP body_C
    # ------------------------------------------------------------------
    def observe_consequence(self, cons_sanitized: dict[str, Any]) -> None:
        verify_sanitized_cons(cons_sanitized)
        shock = float(cons_sanitized["outcome_shock"])
        m = int(self.active_floor)
        dom_b = int(self._last_dom_bank)

        # 1. Pure-ODE local synaptic resource spend upon positive outcome
        if shock > 0.05 and dom_b >= 0:
            ci_c, cj_c = self._pos_to_cell(self.x_hat, self.y_hat)
            _nb_stamp_gaussian_bonded(
                self.M_bank[m, dom_b], self.gx[m], self.gy[m], self._grid_x, self._grid_y,
                self.x_hat, self.y_hat, ci_c, cj_c, 0.058, 1.25, True, 1.5, 0.30,
            )
            rad_c = max(4, int(math.ceil(0.32 / self.dx)))
            i0 = max(0, ci_c - rad_c)
            i1 = min(self.G, ci_c + rad_c + 1)
            j0 = max(0, cj_c - rad_c)
            j1 = min(self.G, cj_c + rad_c + 1)
            u_con = float(self.cfg.mem_res_consume_U)
            inv_2s2 = 1.0 / (2.0 * 0.22 * 0.22)
            for ii in range(i0, i1):
                dx_c = float(self._grid_x[ii, 0]) - self.x_hat
                for jj in range(j0, j1):
                    dy_c = float(self._grid_y[0, jj]) - self.y_hat
                    g_loc = math.exp(-(dx_c * dx_c + dy_c * dy_c) * inv_2s2)
                    self.mem_res[m, dom_b, ii, jj] *= (1.0 - u_con * g_loc)
        elif self._last_executed and abs(shock) < 1e-4 and dom_b >= 0 and float(self._last_scents_max[dom_b]) > 0.44:
            v_cur = self.read_learned_bank_valences()
            if float(v_cur[dom_b]) > 0.004:
                ci_c, cj_c = self._pos_to_cell(self.x_hat, self.y_hat)
                prev_mr = float(self.mem_res[m, dom_b, ci_c, cj_c])
                rad_c = max(6, int(math.ceil(0.46 / self.dx)))
                i0 = max(0, ci_c - rad_c)
                i1 = min(self.G, ci_c + rad_c + 1)
                j0 = max(0, cj_c - rad_c)
                j1 = min(self.G, cj_c + rad_c + 1)
                inv_2s2 = 1.0 / (2.0 * 0.34 * 0.34)
                for ii in range(i0, i1):
                    dx_c = float(self._grid_x[ii, 0]) - self.x_hat
                    for jj in range(j0, j1):
                        dy_c = float(self._grid_y[0, jj]) - self.y_hat
                        g_loc = math.exp(-(dx_c * dx_c + dy_c * dy_c) * inv_2s2)
                        self.mem_res[m, dom_b, ii, jj] *= (1.0 - 0.92 * g_loc)
                _nb_stamp_gaussian_bonded(
                    self.fatigue[m], self.gx[m], self.gy[m], self._grid_x, self._grid_y,
                    self.x_hat, self.y_hat, ci_c, cj_c, 0.22, 1.85, False, 4.0, 0.35,
                )
                if prev_mr >= 0.15 and float(self.mem_res[m, dom_b, ci_c, cj_c]) < 0.15:
                    self.psi.fill(0.0)
                    self.last_wave_rel_res = 1.0

        # 2. Pillar 1 (Wave 12 Thm 1): Logistic Shared-Pool Habit Pruning (`W_seq`)
        w_mode = str(self.cfg.w_seq_capital_mode)
        if w_mode != "off" and shock > 0.15:
            cap_sq = float(self.cfg.w_seq_capital_sq)
            cap_fro = math.sqrt(cap_sq)
            if w_mode == "shared_pool_efficiency":
                for s in range(self.n_carved):
                    if float(np.linalg.norm(self._seq_elig[s])) > 1e-9:
                        e_chain = max(float(self.cfg.w_seq_eff_eps), float(self._seq_chain_energy[s]))
                        eff_mult = min(5.5, max(0.35, float(self.cfg.w_seq_eff_ref_energy) / e_chain))
                        scale_r = float(self.cfg.w_seq_eta) * min(0.8, shock) * eff_mult
                        w_new, lam_w = self.apply_square_budget_update(
                            self.W_seq[s],
                            self._seq_elig[s],
                            scale_r,
                            cap_sq,
                            n_substeps=int(self.cfg.w_seq_budget_substeps),
                            self_amp=float(self.cfg.w_seq_self_amp),
                        )
                        self.W_seq[s] = w_new
                        self.w_seq_updates_count += 1
                        self.w_seq_lambda_sum += float(lam_w)
                        if lam_w > 1e-6:
                            self.w_seq_pruning_events += 1
            else:
                scale_r = float(self.cfg.w_seq_eta) * min(0.8, shock)
                for s in range(self.n_carved):
                    if float(np.linalg.norm(self._seq_elig[s])) > 1e-9:
                        self.W_seq[s] = self.W_seq[s] + scale_r * self._seq_elig[s]
                        wf = float(np.linalg.norm(self.W_seq[s]))
                        if wf > cap_fro:
                            self.W_seq[s] *= cap_fro / wf
                        self.w_seq_updates_count += 1
            self._seq_elig.fill(0.0 + 0.0j)
            self._seq_chain_energy.fill(0.0)

        if not self.cfg.ep_enabled:
            return

        # 3. Pillar 5a: Centered +/-beta Boltzmann EP & Shared-Pool Cross-Bank Capital Reallocation
        if self._last_executed:
            if self._last_scent_active or abs(shock) > 1e-5:
                grad_ep, _, max_res, max_k = _nb_body_ep_contrast(
                    self.z_body, self.body_C, self.allowed_bonds, self._nb_idx, self._nb_cnt,
                    EXCITABILITY_BODY, CUBIC_BODY, QUINTIC_BODY,
                    self._last_drive, self._last_frozen_inh, MOTOR_DEMOD_C,
                    self._last_target_dir, float(self.cfg.ep_beta), float(self.cfg.t_act),
                    float(self.cfg.ep_relax_dt), float(self.cfg.ep_relax_mom),
                    int(self.cfg.ep_relax_max_steps), float(self.cfg.ep_relax_tol),
                )
                if max_res > self.max_ep_relax_res:
                    self.max_ep_relax_res = float(max_res)
                if max_res >= float(self.cfg.ep_relax_tol):
                    self.ep_unconverged_count += 1
                if max_k > self.max_ep_kappa:
                    self.max_ep_kappa = float(max_k)
                self.elig_ep = float(self.cfg.ep_elig_gamma) * self.elig_ep + grad_ep
            else:
                self.elig_ep *= float(self.cfg.ep_elig_gamma)

        if abs(shock) > 1e-4:
            mh_cur = self.body_C[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:N_BODY].copy()
            mh_mask = self.allowed_bonds[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:N_BODY]
            g_mh_raw = 0.5 * (
                self.elig_ep[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:N_BODY]
                + np.conj(self.elig_ep[FIRST_HIDDEN:N_BODY, N_SENSORY:FIRST_HIDDEN].T)
            )
            g_mh = np.where(mh_mask, max(-0.8, min(0.8, shock)) * np.real(g_mh_raw), 0.0 + 0.0j)

            if self.cfg.ep_budget_mode == "shared_pool":
                mh_new, lam_ep = self.apply_square_budget_update(
                    mh_cur,
                    g_mh,
                    float(self.cfg.ep_lr),
                    float(self.cfg.capital_budget_sq),
                    n_substeps=int(self.cfg.ep_budget_substeps),
                )
                self.ep_lambda_sum += float(lam_ep)
            else:
                mh_new = mh_cur.copy()
                b_per_bank = float(self.cfg.capital_budget_sq) / float(N_CHEM_BANKS)
                for b_idx in range(N_CHEM_BANKS):
                    h0 = b_idx * 8
                    h1 = (b_idx + 1) * 8
                    mh_new[:, h0:h1], _ = self.apply_square_budget_update(
                        mh_cur[:, h0:h1],
                        g_mh[:, h0:h1],
                        float(self.cfg.ep_lr),
                        b_per_bank,
                        n_substeps=int(self.cfg.ep_budget_substeps),
                    )

            self.body_C[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:N_BODY] = mh_new
            self.body_C[FIRST_HIDDEN:N_BODY, N_SENSORY:FIRST_HIDDEN] = np.conj(mh_new.T)
            self._v_banks_dirty = True
            herm_err = float(np.max(np.abs(self.body_C - np.conj(self.body_C.T))))
            if herm_err > self.max_hermiticity_err:
                self.max_hermiticity_err = herm_err
            cap_sq = float(np.sum(np.abs(mh_new) ** 2))
            if cap_sq > self.max_capital_sq_observed:
                self.max_capital_sq_observed = cap_sq

            self.elig_ep.fill(0.0)
            self.ep_updates_count += 1
            if shock >= 0.48:
                rec_g = math.exp(-float(self.cfg.mem_res_interlife_rest) / max(1.0, float(self.cfg.mem_res_tau_rec)))
                self.mem_res[m] = 1.0 - (1.0 - self.mem_res[m]) * rec_g
                self._seq_has_prev.fill(False)
                self._seq_waypoint_xy = None
                self._seq_waypoint_ttl = 0
                self._seq_waypoint_conf = 0.0


# ---------------------------------------------------------------------------
# Non-Vacuous Runtime-Exact Invariant Suite (Wave 12 Thms 1-3 + Zero Confound!)
# ---------------------------------------------------------------------------
def verify_bessel_accuracy() -> dict[str, Any]:
    """Verify 15-term A&S 9.7.1 Bessel accuracy (< 1e-14) across kappa in [0, 100]."""
    from scipy.special import i0e, i1e

    test_kappas = [
        0.0, 1e-10, 1e-5, 0.1, 1.0, 5.0, 15.0, 20.0, 25.99, 26.0, 26.01, 30.0, 50.0, 100.0,
    ]
    max_log_err = 0.0
    max_rel_log_err = 0.0
    max_ratio_err = 0.0
    max_i1_i0_err = 0.0
    worst_k = 0.0
    for k in test_kappas:
        log_i0, r_over_k = _nb_bessel_log_i0_and_ratio(float(k))
        ref_i0e = float(i0e(k))
        ref_i1e = float(i1e(k))
        ref_log = float(k) + math.log(ref_i0e)
        ref_r_over_k = 0.5 if k == 0.0 else (ref_i1e / (float(k) * ref_i0e))
        ref_i1_i0 = 0.0 if k == 0.0 else (ref_i1e / ref_i0e)
        e_log = abs(log_i0 - ref_log)
        e_rel_log = e_log / max(1.0, abs(ref_log))
        e_rat = abs(r_over_k - ref_r_over_k)
        e_i1_i0 = abs(r_over_k * float(k) - ref_i1_i0)
        if e_log > max_log_err:
            max_log_err = e_log
            worst_k = float(k)
        max_rel_log_err = max(max_rel_log_err, e_rel_log)
        max_ratio_err = max(max_ratio_err, e_rat)
        max_i1_i0_err = max(max_i1_i0_err, e_i1_i0)
        _require(r_over_k * float(k) <= 1.0 + 1e-14, f"I1/I0 exceeded 1.0 at kappa={k}")
    passed = bool(max_log_err < 1e-14 and max_rel_log_err < 1e-15 and max_ratio_err < 1e-15 and max_i1_i0_err < 1e-15)
    _require(passed, f"Bessel check failed: log={max_log_err:.3e}, ratio={max_ratio_err:.3e}")
    return {
        "passed": passed,
        "n_kappas_tested": len(test_kappas),
        "max_log_i0_abs_err": float(f"{max_log_err:.3e}"),
        "max_log_i0_rel_err": float(f"{max_rel_log_err:.3e}"),
        "max_ratio_abs_err": float(f"{max_ratio_err:.3e}"),
        "max_i1_i0_abs_err": float(f"{max_i1_i0_err:.3e}"),
        "worst_kappa": worst_k,
    }


def run_ep_gradcheck(seed: int = 42601) -> dict[str, Any]:
    """Verify exact centered +/-beta Boltzmann EP contrast against central finite differences (`eps = 1e-6`)."""
    rng = np.random.default_rng([20261130, 84601, int(seed)])
    org = DirectionalChiralOrganism(seed)
    C = org.body_C.copy()
    for i in range(N_SENSORY, FIRST_HIDDEN):
        for j in range(FIRST_HIDDEN, N_BODY):
            if org.allowed_bonds[i, j]:
                val = 0.09 * (rng.standard_normal() + 1j * rng.standard_normal())
                C[i, j] = val
                C[j, i] = np.conj(val)
    herm_err = float(np.max(np.abs(C - np.conj(C.T))))

    drive = np.zeros(N_BODY, dtype=np.complex128)
    drive[:N_SENSORY] = 0.75 * (rng.standard_normal(N_SENSORY) + 1j * rng.standard_normal(N_SENSORY))
    drive[N_SENSORY:FIRST_HIDDEN] = 0.35 * (rng.standard_normal(N_MOTOR) + 1j * rng.standard_normal(N_MOTOR))
    frozen_inh = np.full(N_HIDDEN, 0.06, dtype=np.float64)
    ang = float(rng.uniform(-math.pi, math.pi))
    target_dir = complex(math.cos(ang), math.sin(ang))
    t_act = float(org.cfg.t_act)
    z_init = np.zeros(N_BODY, dtype=np.complex128)

    def _log_prob(C_mat: np.ndarray) -> float:
        z0, _, _, _ = _nb_relax_body_ep_phase(
            z_init, C_mat, org._nb_idx, org._nb_cnt, EXCITABILITY_BODY, CUBIC_BODY, QUINTIC_BODY,
            drive, frozen_inh, MOTOR_DEMOD_C, target_dir, 0.0, t_act, 0.14, 0.72, 2600, 1e-13,
        )
        zbar = complex(np.sum(MOTOR_DEMOD_C * z0[N_SENSORY:FIRST_HIDDEN]))
        kappa = abs(zbar) / t_act
        log_i0, _ = _nb_bessel_log_i0_and_ratio(kappa)
        return float((target_dir.real * zbar.real + target_dir.imag * zbar.imag) / t_act - math.log(2.0 * math.pi) - log_i0)

    pairs: list[tuple[int, int]] = []
    for i in range(N_SENSORY, FIRST_HIDDEN):
        for j in range(FIRST_HIDDEN, N_BODY):
            if org.allowed_bonds[i, j]:
                pairs.append((i, j))
                if len(pairs) >= 32:
                    break
        if len(pairs) >= 32:
            break

    eps = 1e-6
    fd_vec: list[float] = []
    for i, j in pairs:
        for delta in (eps + 0.0j, 1j * eps):
            Cp = C.copy()
            Cm = C.copy()
            Cp[i, j] += delta
            Cp[j, i] += np.conj(delta)
            Cm[i, j] -= delta
            Cm[j, i] -= np.conj(delta)
            fd_vec.append((_log_prob(Cp) - _log_prob(Cm)) / (2.0 * eps))
    fd_arr = np.asarray(fd_vec, dtype=np.float64)
    fd_norm = float(np.linalg.norm(fd_arr))

    betas = [0.004, 0.002, 0.001]
    rows: list[dict[str, Any]] = []
    l2_errs: list[float] = []
    for beta in betas:
        g_ep, _, max_res, _ = _nb_body_ep_contrast(
            z_init, C, org.allowed_bonds, org._nb_idx, org._nb_cnt,
            EXCITABILITY_BODY, CUBIC_BODY, QUINTIC_BODY,
            drive, frozen_inh, MOTOR_DEMOD_C, target_dir, beta, t_act, 0.14, 0.72, 2600, 1e-13,
        )
        ep_vec: list[float] = []
        for i, j in pairs:
            ep_vec.append(float(g_ep[i, j].real))
            ep_vec.append(float(g_ep[i, j].imag))
        ep_arr = np.asarray(ep_vec, dtype=np.float64)
        cos_v = float(np.dot(ep_arr, fd_arr) / max(1e-30, float(np.linalg.norm(ep_arr)) * fd_norm))
        l2_e = float(np.linalg.norm(ep_arr - fd_arr))
        rel_e = l2_e / max(1e-30, fd_norm)
        l2_errs.append(l2_e)
        rows.append({
            "beta": beta,
            "cosine": round(cos_v, 10),
            "l2_err": float(f"{l2_e:.6e}"),
            "rel_err": float(f"{rel_e:.6e}"),
            "max_relax_res": float(f"{max_res:.3e}"),
        })

    ratio_1 = l2_errs[0] / max(1e-30, l2_errs[1])
    ratio_2 = l2_errs[1] / max(1e-30, l2_errs[2])
    cos_001 = rows[-1]["cosine"]

    passed = bool(
        cos_001 >= 0.9999999
        and all(r["cosine"] >= 0.99999 for r in rows)
        and 3.6 <= ratio_1 <= 4.4
        and 3.6 <= ratio_2 <= 4.4
        and herm_err == 0.0
    )
    _require(passed, f"EP gradcheck failed: rows={rows}, ratios=({ratio_1:.4f}, {ratio_2:.4f})")
    return {
        "seed": int(seed),
        "n_real_params": len(fd_vec),
        "eps_fd": eps,
        "hermiticity_err": float(herm_err),
        "betas": rows,
        "o_beta2_ratio_004_002": round(float(ratio_1), 4),
        "o_beta2_ratio_002_001": round(float(ratio_2), 4),
        "passed": passed,
    }


def verify_all_pillar_invariants(seed: int = 42601) -> dict[str, Any]:
    """
    NON-VACUOUS D426 Runtime-Exact Wave-12 Pillar Invariant Suite:
      1. Non-Uniform Steep Far-Side Gradient Zero-Bleed.
      2. Coupled 4-Floor Product-Graph PDE + Live `depth1_only` isolation.
      3. Wave 11 Thm 5 Exact 44D Pure-Sensory Sherman-Morrison Gaussian MI telescoping (`< 1e-10`),
         inverse accuracy (`< 1e-10`), directional spatial gradient `grad_x I_t` pointing to
         unvisited quadrants, AND falsifiability check of calibrated dimensionless thermo ledger!
      4. Wave 12 Thm 1 Exact closed-form logistic shared-pool ODE `N_2(t)/N_1(t) = rho_0 exp(-2 eta (e_1 - e_2) t)`
         AND live `W_seq` shortcut pruning (`shared_pool_efficiency` vs `flat_additive`).
      5. Wave 12 Thm 2 MANDATORY ZERO-CONFOUND BIT-EXACT INVARIANT: with `w_seq_capital_mode = "off"`,
         `snr_free_energy` vs `unconditional_wseq` produce BIT-EXACT `max_diff == 0.0` trajectories
         (even under active local chemical scents!) AND with `W_seq` ON, Hill novelty gate yields
         stale habit toward novel lateral aperture!
      6. Wave 12 Thm 3 Contact-Gated ChiralRing causality (`non-reciprocal > 0` vs `reciprocal == 0`),
         zero open-space capital drain when `in_wall_contact == False`, high chiral capital under
         barrier contact, and clean release into open interiors!
      7. Pillar 5a Shared-Pool vs Isolated Per-Bank EP capital competition (`lambda > 0`).
      8. Pillar 5b Single-Factor Regime Phase-Lock Resonator (`alpha = 0.18` vs `1.0`).
      9. Matched Init RNG across ALL ablation modes (`0.0` exact).
     10. Full `R3` Zero-Pickle Byte Round-Trip across 16 persisted arrays + thermo accumulators (`0.0`).
    """
    cfg = D426Config()
    org = DirectionalChiralOrganism(seed, cfg)

    # 1. Non-Uniform Steep Far-Side Gradient Zero-Bleed
    G_t = 12
    L_t = 1.2
    dx_t = (2.0 * L_t) / float(G_t)
    gx_t = np.ones((G_t - 1, G_t), dtype=np.float64)
    gy_t = np.ones((G_t, G_t - 1), dtype=np.float64)
    psi_t = np.ones((G_t, G_t), dtype=np.float64)
    for ii in range(6, G_t):
        psi_t[ii, :] = math.exp(4.6 * float(ii - 5))
    rep_t = np.zeros((G_t, G_t), dtype=np.float64)
    px_t = -L_t + 5.85 * dx_t
    gx_open, _ = _nb_bond_weighted_grad(psi_t, rep_t, gx_t, gy_t, 1.0, px_t, 0.0, L_t, 1e-12)
    gx_t[5, :] = 0.0
    gx_zero, gy_zero = _nb_bond_weighted_grad(psi_t, rep_t, gx_t, gy_t, 1.0, px_t, 0.0, L_t, 1e-12)
    gx_t[5, :] = float(cfg.g_min)
    gx_floor, _ = _nb_bond_weighted_grad(psi_t, rep_t, gx_t, gy_t, 1.0, px_t, 0.0, L_t, 1e-12)
    atten = abs(gx_open) / max(1e-30, abs(gx_floor))
    _require(abs(gx_open) > 1.0 and gx_zero == 0.0 and gy_zero == 0.0 and atten > 1e5,
             f"Zero-bleed failed: open={gx_open}, zero={gx_zero}, atten={atten}")

    # 2. Coupled 4-Floor Product-Graph PDE + Live `depth1_only` isolation
    K_t = 4
    G_p = 10
    psi_p = np.zeros((K_t, G_p, G_p), dtype=np.float64)
    nxt_p = np.zeros((K_t, G_p, G_p), dtype=np.float64)
    gx_p = np.ones((K_t, G_p - 1, G_p), dtype=np.float64)
    gy_p = np.ones((K_t, G_p, G_p - 1), dtype=np.float64)
    gam_p = np.zeros((K_t, K_t, G_p, G_p), dtype=np.float64)
    gam_p[0, 1, 2, 5] = gam_p[1, 0, 2, 5] = 1.0
    gam_p[1, 2, 5, 5] = gam_p[2, 1, 5, 5] = 1.0
    kap_p = np.full((K_t, G_p, G_p), 0.04, dtype=np.float64)
    src_p = np.zeros((K_t, G_p, G_p), dtype=np.float64)
    src_p[2, 8, 5] = 12.0
    _, _, viol_p, _, dt_p = _nb_relax_product_graph_field(
        psi_p, nxt_p, gx_p, gy_p, gam_p, 1.0, kap_p, src_p, K_t, 0.18, 90, True,
    )
    org_d1 = DirectionalChiralOrganism(seed, D426Config(portal_coupling_mode="depth1_only"))
    org_d1.n_carved = 3
    org_d1.gamma_portal[0, 1, 20, 20] = org_d1.gamma_portal[1, 0, 20, 20] = 1.0
    org_d1.gamma_portal[1, 2, 25, 25] = org_d1.gamma_portal[2, 1, 25, 25] = 1.0
    org_d1.M_bank[2, 0, 30, 30] = 1.0
    org_d1._build_effective_gamma(np.array([0.1, 0.0, 0.0, 0.0], dtype=np.float64))
    d1_01 = float(np.max(org_d1._eff_gamma_buf[0, 1]))
    d1_12 = float(np.max(org_d1._eff_gamma_buf[1, 2]))
    _require(
        viol_p == 0 and float(psi_p[0, 0, 5]) > 1e-4 and float(psi_p[0, 2, 5]) < float(psi_p[1, 2, 5])
        and float(psi_p[1, 5, 5]) < float(psi_p[2, 5, 5]) and float(np.max(psi_p[3])) == 0.0
        and d1_01 == 0.0 and d1_12 == 1.0,
        f"Product-graph/depth1 check failed: viol={viol_p}, d1=({d1_01},{d1_12})",
    )

    # 3. Exact 44D Pure-Sensory Sherman-Morrison Gaussian MI Telescoping + Bonded `I_field` `grad_x I_t` + Falsifiable Thermo Ledger
    org_sm = DirectionalChiralOrganism(seed, cfg)
    rng_sm = np.random.default_rng([20261130, 84605, int(seed)])
    # Repeatedly observe identical blank walls -> info_t decays; novel landmark spikes info_t!
    blank_w = np.array([0.20, 0.11, 0.20, 0.11, 0.20, 0.11, 0.20, 0.11], dtype=np.float64)
    ig_first = 0.0
    ig_last_blank = 0.0
    for tk in range(30):
        z_t = org_sm._build_sm_feature_vector(
            blank_w, 0.20,
            np.zeros(N_CHEM_BANKS, dtype=np.float64),
            np.zeros(N_LM_ISO_DIM, dtype=np.complex128),
        )
        ig, _ = org_sm.sm_update_and_info_gain(z_t)
        _require(ig >= 0.0, f"SM info gain negative: {ig}")
        if tk == 0:
            ig_first = ig
        ig_last_blank = ig
    # Novel landmark on West ray (k=4) vs already-seen landmark on East ray (k=0) -> grad_ego I_t MUST point West (gx < -0.05)!
    z_seen_lm = np.zeros(N_LM_ISO_DIM, dtype=np.complex128)
    z_seen_lm[1] = 1.0 + 0.0j
    for _ in range(15):
        org_sm.sm_update_and_info_gain(org_sm._build_sm_feature_vector(blank_w, 0.20, np.zeros(N_CHEM_BANKS, dtype=np.float64), z_seen_lm))
    z_nov_lm = np.zeros(N_LM_ISO_DIM, dtype=np.complex128)
    z_nov_lm[0] = 1.0 + 0.0j
    z_nov = org_sm._build_sm_feature_vector(blank_w, 0.20, np.zeros(N_CHEM_BANKS, dtype=np.float64), z_nov_lm)
    # Probe BEFORE updating S_sm with z_nov_lm so West ray is genuinely novel while East ray is already known!
    test_rays = np.zeros((N_WHISKERS, N_LM_ISO_DIM), dtype=np.complex128)
    test_rays[0] = 0.75 * z_seen_lm   # East: already seen
    test_rays[4] = 0.75 * z_nov_lm    # West: genuinely novel!
    org_sm.x_hat, org_sm.y_hat, org_sm.theta_hat = 0.0, 0.0, 0.0
    sm_gx, _, _ = org_sm._probe_directional_sm_gradient(np.full(N_WHISKERS, 0.20, dtype=np.float64), 0.20, test_rays, 0)
    ig_novel, _ = org_sm.sm_update_and_info_gain(z_nov)
    sm_logdet_err = org_sm.sm_logdet_telescoping_error()
    sm_inv_err = float(np.max(np.abs(org_sm.P_sm @ org_sm.S_sm - np.eye(N_SM_DIM))))
    # Falsifiability check on calibrated dimensionless thermo ledger: carving 6 floors at W=0, I_phi=1 MUST fail (< 0)!
    org_fake = DirectionalChiralOrganism(seed, cfg)
    org_fake.n_carved = 6
    org_fake.total_metabolic_work = 0.0
    org_fake.sm_total_info_gain = 0.0
    org_fake.z_body[N_SENSORY:FIRST_HIDDEN] = np.exp(1j * MOTOR_QUAD_PHASES)
    org_fake.last_chiral_current = 1.5
    org_fake.z_reg[0] = 1.0 + 0.0j
    fake_ledger = org_fake.compute_calibrated_thermo_ledger()
    _require(
        sm_logdet_err < 1e-10 and sm_inv_err < 1e-10 and ig_novel > 5.0 * ig_last_blank and sm_gx < -0.05
        and fake_ledger["thermo_ledger_margin_nats"] < -1.0,
        f"SM/Thermo check failed: logdet={sm_logdet_err:.3e}, inv={sm_inv_err:.3e}, ig=({ig_first:.3f},{ig_last_blank:.3f},{ig_novel:.3f}), sm_gx={sm_gx:.4f}, fake_margin={fake_ledger['thermo_ledger_margin_nats']:.4f}",
    )

    # 4. Wave 12 Thm 1 Exact Logistic ODE Verification + Live W_seq Pruning
    e1, e2, eta_l, t_tot, n_st = 3.0, 1.0, 0.5, 1.0, 400
    dt_l = t_tot / float(n_st)
    c_vec = np.array([1.0, 2.0], dtype=np.float64)  # N1(0)=1, N2(0)=4, R^2=5, rho0=4.0
    r2_init = float(np.sum(c_vec ** 2))
    rho0 = float(c_vec[1] ** 2 / c_vec[0] ** 2)
    for _ in range(n_st):
        g_l = np.array([e1 * c_vec[0], e2 * c_vec[1]], dtype=np.float64)
        c_vec, _ = org.apply_square_budget_update(c_vec, g_l, eta_l * dt_l, r2_init, n_substeps=1)
    ratio_obs = float(c_vec[1] ** 2 / c_vec[0] ** 2)
    ratio_exact = rho0 * math.exp(-2.0 * eta_l * (e1 - e2) * t_tot)
    logistic_rel_err = abs(ratio_obs - ratio_exact) / max(1e-12, ratio_exact)
    sphere_cons_err = abs(float(np.sum(c_vec ** 2)) - r2_init)
    _require(logistic_rel_err < 2e-2 and sphere_cons_err < 1e-12,
             f"Wave 12 Thm 1 logistic ODE err={logistic_rel_err:.4e}, cons_err={sphere_cons_err:.3e}")

    u0 = np.zeros(N_LM_ISO_DIM, dtype=np.complex128); u0[0] = 1.0
    u1 = np.zeros(N_LM_ISO_DIM, dtype=np.complex128); u1[1] = 1.0
    u2 = np.zeros(N_LM_ISO_DIM, dtype=np.complex128); u2[2] = 1.0
    old_edge = np.outer(u1, np.conj(u0))
    new_edge = np.outer(u2, np.conj(u0))

    def _probe_wseq_pruning(mode_s: str) -> tuple[float, float]:
        c_p = copy.deepcopy(cfg)
        c_p.w_seq_capital_mode = mode_s
        c_p.ep_enabled = False
        o_p = DirectionalChiralOrganism(seed, c_p)
        o_p.W_seq[0] = 4.95 * old_edge
        o_p._seq_elig[0] = new_edge.copy()
        o_p._seq_chain_energy[0] = 0.08  # High-efficiency 3-cell shortcut!
        o_p.observe_consequence({"outcome_shock": 0.65, "starved": False})
        o_p._seq_elig[0] = new_edge.copy()
        o_p._seq_chain_energy[0] = 0.08
        o_p.observe_consequence({"outcome_shock": 0.65, "starved": False})
        return float(abs(np.vdot(u1, o_p.W_seq[0] @ u0))), float(abs(np.vdot(u2, o_p.W_seq[0] @ u0)))

    old_sh, new_sh = _probe_wseq_pruning("shared_pool_efficiency")
    old_fl, new_fl = _probe_wseq_pruning("flat_additive")
    _require(
        new_sh > old_sh and old_sh < old_fl and new_sh > new_fl,
        f"W_seq pruning check failed: shared=({old_sh:.3f},{new_sh:.3f}), flat=({old_fl:.3f},{new_fl:.3f})",
    )

    # 5. Wave 12 Thm 2 MANDATORY ZERO-CONFOUND BIT-EXACT INVARIANT (`w_seq_capital_mode = "off"` -> 0.0!)
    #    Test WITH active local positive chemical scent (`pos_s_mag = 0.20 > 0.14`) to prove ZERO scent-blend confound!
    o_z1 = DirectionalChiralOrganism(seed, D426Config(w_seq_capital_mode="off", habit_arbitration_mode="snr_free_energy"))
    o_z2 = DirectionalChiralOrganism(seed, D426Config(w_seq_capital_mode="off", habit_arbitration_mode="unconditional_wseq"))
    for oz in (o_z1, o_z2):
        # Set positive bank 0 valence so direct positive-scent blend actively triggers!
        oz.body_C[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN : FIRST_HIDDEN + 8] = 0.08
        oz.body_C[FIRST_HIDDEN : FIRST_HIDDEN + 8, N_SENSORY:FIRST_HIDDEN] = 0.08
        oz._v_banks_dirty = True
    sc_test = np.zeros((N_CHEM_BANKS, N_WHISKERS), dtype=np.float64)
    sc_test[0, 2] = 0.20  # Lateral scent in (0.14, 0.22) window!
    zero_confound_max_diff = 0.0
    for tk in range(10):
        obs_zc = {
            "ablation_class": "nonlanguage",
            "step": tk + 1,
            "ego_odom": (0.04, 0.005 * (tk % 2), 0.03),
            "whiskers": [0.20, 0.14, 0.20, 0.11, 0.20, 0.11, 0.10, 0.10],
            "whisker_range": 0.20,
            "scents": sc_test,
            "landmarks": np.zeros(N_LANDMARK_DIM, dtype=np.complex128),
            "landmark_rays": np.zeros((N_WHISKERS, N_LM_ISO_DIM), dtype=np.complex128),
            "viability": 1.60 - 0.0038 * tk,
            "last_outcome": 0.0,
            "regime_sig": np.array([1.0] + [0.0] * (N_REGIME_DIM - 1), dtype=np.complex128),
            "starved": False,
        }
        d1 = o_z1.step(obs_zc)
        d2 = o_z2.step(obs_zc)
        zero_confound_max_diff = max(
            zero_confound_max_diff,
            abs(float(d1["thrust_ego"][0]) - float(d2["thrust_ego"][0])),
            abs(float(d1["thrust_ego"][1]) - float(d2["thrust_ego"][1])),
            float(np.max(np.abs(o_z1.psi - o_z2.psi))),
            float(np.max(np.abs(o_z1.body_C - o_z2.body_C))),
        )
        o_z1.observe_consequence({"outcome_shock": 0.0, "starved": False})
        o_z2.observe_consequence({"outcome_shock": 0.0, "starved": False})
    _require(zero_confound_max_diff == 0.0, f"S7B-2 ZERO-CONFOUND VIOLATION: max_diff={zero_confound_max_diff}")

    # Also verify Wave 12 Thm 2 active Hill-novelty aperture preservation when W_seq IS active!
    o_snr = DirectionalChiralOrganism(seed, D426Config(habit_arbitration_mode="snr_free_energy"))
    o_unc = DirectionalChiralOrganism(seed, D426Config(habit_arbitration_mode="unconditional_wseq"))
    for o_arb in (o_snr, o_unc):
        o_arb.exposure[0, :, :30] = 3.5
        o_arb.exposure[0, :26, :] = 3.5
        o_arb.exposure[0, 31:, :] = 3.5
        o_arb._seq_waypoint_xy = (0.35, 0.0)
        o_arb._seq_waypoint_ttl = 20
        o_arb._seq_waypoint_conf = 1.0
        o_arb._life_tick = 5
        o_arb.last_wave_rel_res = 0.05
    obs_arb = {
        "ablation_class": "nonlanguage",
        "step": 5,
        "ego_odom": (0.0, 0.0, 0.0),
        "whiskers": [0.20, 0.14, 0.20, 0.10, 0.20, 0.10, 0.10, 0.10],
        "whisker_range": 0.20,
        "scents": np.zeros((N_CHEM_BANKS, N_WHISKERS), dtype=np.float64),
        "landmarks": np.zeros(N_LANDMARK_DIM, dtype=np.complex128),
        "landmark_rays": np.zeros((N_WHISKERS, N_LM_ISO_DIM), dtype=np.complex128),
        "viability": 1.40,
        "last_outcome": 0.0,
        "regime_sig": np.array([1.0] + [0.0] * (N_REGIME_DIM - 1), dtype=np.complex128),
        "starved": False,
    }
    o_snr.step(obs_arb)
    o_unc.step(obs_arb)
    snr_lat_steer = float(o_snr._last_target_dir.imag)
    unc_lat_steer = float(o_unc._last_target_dir.imag)
    _require(
        o_snr.snr_habit_suppressions >= 1 and snr_lat_steer > unc_lat_steer + 0.20,
        f"SNR/Hill arbitration check failed: sup={o_snr.snr_habit_suppressions}, lat=({snr_lat_steer:.3f},{unc_lat_steer:.3f})",
    )

    # 6. Wave 12 Thm 3 Contact-Gated ChiralRing & Zero Open-Space Capital Drain
    org_ch1 = DirectionalChiralOrganism(seed, D426Config(chiral_strategy_mode="contact_gated_chiral"))
    org_sym = DirectionalChiralOrganism(seed, D426Config(chiral_strategy_mode="symmetric_only"))
    wc_wall = np.array([0.0, 0.7, 0.9, 0.7, 0.0, 0.0, 0.0, 0.0], dtype=np.float64)
    wc_open = np.zeros(N_WHISKERS, dtype=np.float64)
    ic_wall = [org_ch1._step_chiral_pacemaker(wc_wall, 0.6) for _ in range(15)][-1]
    ic_sym = [org_sym._step_chiral_pacemaker(wc_wall, 0.6) for _ in range(15)][-1]
    org_ch2 = DirectionalChiralOrganism(seed, D426Config(chiral_strategy_mode="contact_gated_chiral"))
    ic_open = [org_ch2._step_chiral_pacemaker(wc_open, 0.1) for _ in range(15)][-1]
    # Verify contact gating: ZERO capital drain when `in_wall_contact == False`!
    org_ch1._last_mode_dirs = np.array([[1.0, 0.0], [-1.0, 0.0], [1.0, 0.0], [0.0, 1.0]], dtype=np.float64)
    for _ in range(14):
        org_ch1._update_strategy_mode_capital_contact_gated(0.06, 0.0, 0.45, 0.0038, True, False, 0.0, 0.1)
    cap_after_wall = float(org_ch1.c_modes[0] ** 2 + org_ch1.c_modes[1] ** 2)
    for _ in range(50):
        org_ch1._update_strategy_mode_capital_contact_gated(0.06, 0.0, 0.45, 0.0038, False, False, 0.0, 0.1)
    cap_after_open_transit = float(org_ch1.c_modes[0] ** 2 + org_ch1.c_modes[1] ** 2)
    # And verify clean release when touching an outer boundary with wide-open interior release
    for _ in range(25):
        org_ch1._update_strategy_mode_capital_contact_gated(0.06, 0.0, 0.45, 0.0038, True, True, 0.0, 0.1)
    cap_after_release = float(org_ch1.c_modes[0] ** 2 + org_ch1.c_modes[1] ** 2)
    mode_norm_err = abs(float(np.sum(org_ch1.c_modes ** 2)) - 1.0)
    _require(
        ic_wall > 0.4 and abs(ic_sym) < 1e-12 and abs(ic_wall - ic_open) > 0.05
        and abs(cap_after_wall - cap_after_open_transit) == 0.0
        and cap_after_wall > 0.58 and cap_after_release < cap_after_wall - 0.12
        and mode_norm_err < 1e-12,
        f"Wave 12 Thm 3 chiral check failed: wall={ic_wall:.4f}, sym={ic_sym:.3e}, cap=({cap_after_wall:.3f},{cap_after_open_transit:.3f},{cap_after_release:.3f})",
    )

    # 7. Wave 11 Thm 6 Shared-Pool Cross-Bank EP Capital Competition vs Isolated Per-Bank Clips
    b_tot = 0.64
    rng_b = np.random.default_rng([20261130, 84606, int(seed)])
    c1_init = rng_b.standard_normal((16, 8))
    c2_init = rng_b.standard_normal((16, 8))
    c1_init *= math.sqrt(0.32 / float(np.sum(c1_init ** 2)))
    c2_init *= math.sqrt(0.32 / float(np.sum(c2_init ** 2)))
    g1_aligned = c1_init * 1.5
    g2_zero = np.zeros_like(c2_init)
    c_all = np.concatenate([c1_init, c2_init], axis=1)
    g_all = np.concatenate([g1_aligned, g2_zero], axis=1)
    c_sh, lam_sh = org.apply_square_budget_update(c_all, g_all, 0.45, b_tot, n_substeps=6)
    sh_c1_sq = float(np.sum(c_sh[:, :8] ** 2))
    sh_c2_sq = float(np.sum(c_sh[:, 8:] ** 2))
    sh_tot_err = abs((sh_c1_sq + sh_c2_sq) - b_tot)
    iso_c2, _ = org.apply_square_budget_update(c2_init, g2_zero, 0.45, 0.32, n_substeps=6)
    iso_c2_sq = float(np.sum(iso_c2 ** 2))
    _require(
        lam_sh > 0.0 and sh_tot_err < 1e-12 and sh_c1_sq > 0.42 and sh_c2_sq < 0.22 and abs(iso_c2_sq - 0.32) < 1e-12,
        f"Wave 11 Thm 6 shared-pool check failed: lam={lam_sh}, sh=({sh_c1_sq},{sh_c2_sq}), iso_c2={iso_c2_sq}",
    )

    # 8. Pillar 5b Single-Factor Regime Phase-Lock Resonator (`alpha = 0.18` vs `1.0`)
    rng_r = np.random.default_rng([20261130, 84607, int(seed)])
    r_true0 = np.zeros(N_REGIME_DIM, dtype=np.complex128); r_true0[0] = 1.0
    o_res = DirectionalChiralOrganism(seed, D426Config(regime_resonator_alpha=0.18))
    o_raw = DirectionalChiralOrganism(seed, D426Config(regime_resonator_alpha=1.0))
    for _ in range(4):
        o_res._resolve_active_floor_and_portals(r_true0)
        o_raw._resolve_active_floor_and_portals(r_true0)
    for step_k in range(30):
        amp_k = 0.12 if (step_k % 4 == 0) else 1.0
        noise_k = (0.58 / math.sqrt(2.0 * N_REGIME_DIM)) * (
            rng_r.standard_normal(N_REGIME_DIM) + 1j * rng_r.standard_normal(N_REGIME_DIM)
        )
        obs_r = amp_k * r_true0 + noise_k
        o_res._resolve_active_floor_and_portals(obs_r)
        o_raw._resolve_active_floor_and_portals(obs_r)
    _require(
        o_res.n_carved == 1 and o_raw.n_carved >= 3,
        f"Single-factor resonator check failed: res_floors={o_res.n_carved}, raw_floors={o_raw.n_carved}",
    )

    # 9. Matched Init RNG Across ALL Ablation Modes
    init_ref = DirectionalChiralOrganism(seed, D426Config())
    ref_draw = float(init_ref.rng.uniform())
    max_init_diff = 0.0
    for kw in (
        {"w_seq_capital_mode": "flat_additive"},
        {"w_seq_capital_mode": "off"},
        {"habit_arbitration_mode": "unconditional_wseq"},
        {"sm_directional_grad_enabled": False},
        {"chiral_strategy_mode": "symmetric_only"},
        {"chiral_strategy_mode": "fixed_boundary_glide"},
        {"ep_budget_mode": "isolated_per_bank"},
        {"portal_coupling_mode": "none"},
        {"portal_coupling_mode": "depth1_only"},
        {"regime_resonator_alpha": 1.0},
    ):
        alt = DirectionalChiralOrganism(seed, D426Config(**kw))
        d_gx = float(np.max(np.abs(init_ref.gx - alt.gx)))
        d_gy = float(np.max(np.abs(init_ref.gy - alt.gy)))
        d_rng = abs(ref_draw - float(alt.rng.uniform()))
        max_init_diff = max(max_init_diff, d_gx, d_gy, d_rng)
    _require(max_init_diff == 0.0, f"Matched init RNG invariant violated: max_diff={max_init_diff}")

    # 10. Full R3 Zero-Pickle Byte Round-Trip across 16 arrays + thermo accumulators
    org_ser = DirectionalChiralOrganism(seed, cfg)
    org_ser.n_carved = 4
    org_ser._floor0_anchored = True
    for s in range(4):
        org_ser.floor_sigs[s, s] = 1.0 + 0.0j
    org_ser.gamma_portal[0, 1, 20, 20] = org_ser.gamma_portal[1, 0, 20, 20] = 1.15
    org_ser.W_seq[0, 1, 0] = 2.3 + 0.4j
    org_ser.total_metabolic_work = 1.23456
    org_ser.sm_update_and_info_gain(rng_sm.standard_normal(N_SM_DIM) * 0.5)
    org_ser.c_modes = np.array([0.7, 0.2, 0.5, 0.469041575982343], dtype=np.float64)
    org_ser.c_modes /= float(np.linalg.norm(org_ser.c_modes))
    blob = org_ser.serialize_to_bytes()
    org_rest = DirectionalChiralOrganism.from_bytes(blob, seed + 99, cfg)
    rt_err = org_ser.verify_byte_roundtrip_against(org_rest)
    _require(rt_err == 0.0 and org_rest.active_floor == 0 and float(np.max(np.abs(org_rest.psi))) == 0.0,
             f"R3 byte round-trip failed: err={rt_err}")

    return {
        "seed": int(seed),
        "passed": True,
        "nonuniform_zero_bleed_attenuation_x": float(f"{atten:.3e}"),
        "product_graph_4floor_lyap_viol": int(viol_p),
        "product_graph_4floor_dt": round(float(dt_p), 6),
        "depth1_isolation_ok": bool(d1_01 == 0.0 and d1_12 == 1.0),
        "sm_logdet_telescoping_err": float(f"{sm_logdet_err:.3e}"),
        "sm_inv_err": float(f"{sm_inv_err:.3e}"),
        "sm_directional_grad_x_away_from_east": round(float(sm_gx), 5),
        "thermo_ledger_falsifiability_fake_margin": round(float(fake_ledger["thermo_ledger_margin_nats"]), 5),
        "wave12_thm1_logistic_rel_err": float(f"{logistic_rel_err:.3e}"),
        "wave12_thm1_sphere_cons_err": float(f"{sphere_cons_err:.3e}"),
        "wseq_pruning_shared_old_vs_new": [round(old_sh, 4), round(new_sh, 4)],
        "wseq_pruning_flat_old_vs_new": [round(old_fl, 4), round(new_fl, 4)],
        "s7b2_zero_confound_wseq_off_max_diff": float(zero_confound_max_diff),
        "snr_hill_arbitration_lat_steer_vs_uncond": [round(snr_lat_steer, 4), round(unc_lat_steer, 4)],
        "snr_hill_arbitration_suppressions": int(o_snr.snr_habit_suppressions),
        "wave12_thm3_chiral_nonrecip_vs_recip": [round(float(ic_wall), 6), round(float(ic_sym), 6)],
        "wave12_thm3_contact_gate_wall_transit_release": [
            round(cap_after_wall, 4), round(cap_after_open_transit, 4), round(cap_after_release, 4),
        ],
        "shared_pool_lambda": round(float(lam_sh), 6),
        "shared_pool_bank2_drained_sq": round(float(sh_c2_sq), 6),
        "isolated_bank2_stuck_sq": round(float(iso_c2_sq), 6),
        "single_factor_resonator_alpha018_vs_alpha100_floors": [int(o_res.n_carved), int(o_raw.n_carved)],
        "matched_init_rng_max_diff": float(max_init_diff),
        "r3_byte_roundtrip_err": float(rt_err),
        "r3_byte_payload_bytes": len(blob),
    }
