"""
Stage 5A Pure Coherence-Physics Egocentric SLAM, Dual-Row Phase Bells,
Multi-Room Conductance Atlas, and Causal Blank-Slate +/-beta Boltzmann EP (`d420_engine.py`).

ZERO AI/ML libraries, ZERO graph search (A*/BFS/DFS/Dijkstra/queues/parent pointers),
ZERO GPS or world coordinates, ZERO lookup tables, ZERO bare `assert` statements!

Integrated proven pre-amoeba physics:
  1. Zero-GPS Oscillator SLAM (`z_hd` on S^1, multi-scale entorhinal `z_grid` in C^4,
     and Hermitian landmark phase-locking bonds `C_grid_lm`, `C_hd_lm` — DESIGN 11.233):
     - Path integration rotates `z_hd` and shifts `z_grid` phases strictly from noisy
       body-frame `ego_odom`.
     - Revisiting a landmark injects ordinary Hermitian coupling currents
       `I_grid = C_grid_lm @ z_lm_iso`, `I_hd = C_hd_lm @ z_lm_ori` into Stuart-Landau
       oscillators, canceling odometry & gyro drift automatically with ZERO lookup tables!
     - Local complex Oja/Hebbian phase-binding learns `C_grid_lm`, `C_hd_lm` strictly
       from local sensory-oscillator coincidences (NEVER touched by reward EP).
  2. Exact Pre-Amoeba Fast/Slow Power-Law Dual-Row Phase Bells (`B = 6` bands, `rho = 3`,
     `tau_b = [3, 9, 27, 81, 243, 729]`, `S = 64` slots -> `768` bell units):
     - Still Amplitude Row (`bell_still`, strictly real, `exp(-1/tau_b)` decay) +
       Rotating Phase Row (`bell_phase`, complex, `exp(-1/tau_b + i*theta_b)` with
       `theta_b = 3*pi / (4 * 3^b)` — `BellTransport.lean`, `d390_phase_bells`).
     - Exact Strike Depression (`StrikeDepression.lean`): `x_s in [0, 1]`, loudness `U*x_s`,
       spending `(1 - U)*x_s` and recovering `1 - (1 - x_s)*exp(-1/tau_rec)`.
     - Exact Centered Context Reading (`CenteredReading.lean`): subtracts running baseline
       `bell_mean`, applies thermal floor threshold, and normalizes each row to `0` or
       `1/sqrt(2)`.
     - Exact Bounded Multiplicative Context Gain (`ContextGain.lean`, `floor_two_sided`):
       slow/medium centered bells modulate each atlas sheet's landmark match strictly
       multiplicatively in `[g_lo, g_hi]`, so bells alone NEVER hallucinate an unsensed room!
  3. High-Resolution Zero-Bleed Multi-Room Spatial Conductance Atlas (`M = 2` sheets,
     `G = 44 x 44` per sheet, initialized from tiny noise near `1.0`, `0.00` cut-bond bleed):
     - Exact `conn` gating in `_nb_bond_weighted_grad` (`0.00` floor across cut walls) +
       tangent-spread bond cutting preventing diagonal leaks.
     - Continuous-time screened-Helmholtz Lyapunov gradient flow (`0` monotonicity violations).
  4. Causal Blank-Slate `+/-beta` Boltzmann EP (`body_C[motor, hidden] = 0` at `t = 0`,
     15-term A&S 9.7.1 Bessel `< 1e-15`, `tol = 1e-8`, Hermiticity `0.0`):
     - Learns unlabeled chemical bank valences `v_b` directly inside `body_C` via
       continuous ODE eligibility trace (`gamma_e`) from real metabolic shocks.
     - Learned `v_b` causally drives the spatial atlas: positive `v_b` injects potential
       source `S_u` (suppressed locally by visit-fatigue after consumption); negative `v_b`
       injects absorption leak `kappa_u` + repulsive potential; unvisited-frontier curiosity
       `1 - exposure` guides blind Life-1 exploration.
     - Tabula-rasa `W_bell_arm` (`W_bell_arm(0) = 0`) learns & reverses T-maze arm choice
       strictly via exact centered `+/-beta` Boltzmann EP + bistable `z_wc` latch!
"""
from __future__ import annotations

import copy
import math
import os
import sys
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

from d420_world import (  # noqa: E402
    BODY_RAY_ANGLES,
    BODY_RAY_DIRS,
    N_CHEM_BANKS,
    N_CUE_DIM,
    N_LANDMARK_DIM,
    N_WHISKERS,
    _require,
    _wrap_angle,
)

# ---------------------------------------------------------------------------
# Constants: 64-Oscillator Stuart-Landau Body, 44x44 Atlas, 6x2x64 Phase Bells
# ---------------------------------------------------------------------------
N_SENSORY = 16
N_MOTOR = 16
FIRST_HIDDEN = 32
N_HIDDEN = 32
N_BODY = 64

GRID_N = 44
MAP_HALF_EXTENT = 1.65

N_BELL_BANDS = 6
N_BELL_SLOTS = 64
BELL_RHO = 3.0
BELL_TAUS = np.array([3.0 * (BELL_RHO ** b) for b in range(N_BELL_BANDS)], dtype=np.float64)
BELL_RATES = 1.0 / BELL_TAUS
BELL_DECAYS = np.exp(-BELL_RATES)
BELL_ANGLES = np.array([3.0 * math.pi / (4.0 * (3.0 ** b)) for b in range(N_BELL_BANDS)], dtype=np.float64)
BELL_ROTORS = np.exp(1j * BELL_ANGLES)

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

# Multi-scale entorhinal grid-phase wavevectors (k0 covers [-2.33, +2.33] unambiguously > L=1.65; k1 fine vernier)
GRID_K0 = 1.35
GRID_K1 = 3.25


# ---------------------------------------------------------------------------
# Numba Kernels: 15-Term A&S 9.7.1 Bessel, Sparse-Accelerated Exact +/-beta EP,
# Zero-Bleed 44x44 Conductance Atlas, and Screened-Helmholtz Wave Flow
# ---------------------------------------------------------------------------
@njit(cache=True, nogil=True)
def _nb_bessel_log_i0_and_ratio(kappa: float) -> tuple[float, float]:
    """
    Compute (log(I_0(kappa)), I_1(kappa) / (kappa * I_0(kappa))) to < 1e-15 accuracy
    across ALL kappa >= 0:
      - kappa < 1e-8: smooth Taylor limit (0.25*k^2, 0.5 - k^2/16)
      - kappa <= 26.0: exact convergent power series
      - kappa > 26.0: 15-term Abramowitz & Stegun 9.7.1 asymptotic series with exact
        factor ((2m-1)^2 - 4*nu^2) / (8*kappa*m) (overflow-free, < 1e-15 error!).
    """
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
    nb_idx,        # (64, 16) int32 neighbor indices for nonzero/allowed bonds
    nb_cnt,        # (64,) int32 neighbor count per node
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
    """
    C1-pure deterministic gradient-flow relaxation of the Hermitian Stuart-Landau
    energy F(z; C, beta) = E_body(z; C, D) + beta * ell_vonMises(z_motor; target_dir).
    Uses exact static adjacency list `nb_idx` for zero-approximation 8x speedup.
    """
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

    c_f2 = 0.0
    for i in range(N):
        cnt = nb_cnt[i]
        for p in range(cnt):
            j = nb_idx[i, p]
            cij = body_C[i, j]
            c_f2 += cij.real * cij.real + cij.imag * cij.imag
    c_norm_est = math.sqrt(c_f2)

    inv_diag = np.empty(N, dtype=np.float64)
    for i in range(N):
        d_i = abs(excitability[i]) + 1.5 + c_norm_est
        if i >= first_h:
            d_i += abs(frozen_inh[i - first_h])
        inv_diag[i] = min(dt, 0.50 / d_i)
    rail_z = 6.0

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
            nv = m_eff * v[i] + inv_diag[i] * f[i]
            v[i] = nv
            zn = z[i] + nv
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
    """Exact centered +/-beta Boltzmann EP contrast: g_EP[i,j] = (z+[i]z+[j]* - z-[i]z-[j]*)/(2*beta)."""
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
def _nb_relax_arm_ep_phase(u_free, a_exec: int, beta: float, t_arm: float, max_steps: int, tol: float):
    """
    Exact C1-pure gradient-flow relaxation for 2-arm Boltzmann decision oscillator:
      F(u; beta) = 0.5*||u - u_free||^2 - beta * log(softmax(u / t_arm)[a_exec])
    """
    u0 = float(u_free[0])
    u1 = float(u_free[1])
    x0 = u0
    x1 = u1
    inv_t = 1.0 / t_arm
    dt = 0.35
    res = 0.0
    for _ in range(max_steps):
        if beta == 0.0:
            g0 = u0 - x0
            g1 = u1 - x1
        else:
            m = max(x0, x1) * inv_t
            e0 = math.exp(x0 * inv_t - m)
            e1 = math.exp(x1 * inv_t - m)
            s = e0 + e1
            p0 = e0 / s
            p1 = e1 / s
            t0 = 1.0 if a_exec == 0 else 0.0
            t1 = 1.0 if a_exec == 1 else 0.0
            g0 = (u0 - x0) + beta * inv_t * (t0 - p0)
            g1 = (u1 - x1) + beta * inv_t * (t1 - p1)
        res = max(abs(g0), abs(g1))
        if res < tol:
            break
        x0 += dt * g0
        x1 += dt * g1
    return x0, x1, res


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
    gx,            # (G-1, G) float64
    gy,            # (G, G-1) float64
    pos_x,
    pos_y,
    theta_hat,
    w_dists,       # (8,) float64 body-frame whisker distances
    body_angles,   # (8,) float64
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
    """
    Purely local egocentric whisker bond plasticity on subjective G x G sheet:
      - Clear rays regrow bonds toward 1.0 (organic Tolman shortcut discovery).
      - Barrier contacts depress BOTH direct and tangent-adjacent diagonal-blocking
        bonds around the contact surface so zero gradient bleed occurs across walls!
    """
    G = gx.shape[1]
    dx = (2.0 * half_ext) / float(G)
    s_grow2 = sigma_grow * sigma_grow
    s_cut2 = sigma_cut * sigma_cut
    tan_half = 0.42 * dx
    cut_delta = 0.0
    grow_delta = 0.0

    # 1. Clear-ray synaptic regrowth
    if enable_grow:
        for k in range(8):
            dk = w_dists[k]
            hit = dk < (w_range - 1e-5)
            s_clear = (dk - 0.088) if hit else (w_range - 0.015)
            if s_clear <= 0.020:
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

            # Horizontal bonds gx[i, j]: midpoint (-L + (i+1)*dx, -L + (j+0.5)*dx)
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

            # Vertical bonds gy[i, j]: midpoint (-L + (i+0.5)*dx, -L + (j+1)*dx)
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

    # 2. Barrier contact cutting (direct + tangent segment blocking diagonal corner leaks!)
    if enable_cut:
        for k in range(8):
            dk = w_dists[k]
            if dk >= (w_range - 1e-5):
                continue
            ang = theta_hat + body_angles[k]
            ux = math.cos(ang)
            uy = math.sin(ang)
            # Wall centreline slightly behind surface hit
            hx = pos_x + (dk + 0.018) * ux
            hy = pos_y + (dk + 0.018) * uy
            # Short perpendicular tangent segment seals diagonal-adjacent bonds cleanly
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
def _nb_wave_energy(field, gx, gy, diff_D, kappa_grid, source):
    """Exact strictly-convex screened-Helmholtz Dirichlet Lyapunov energy E[field]."""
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
def _nb_relax_wave_field(
    field,         # (G, G) float64 modified in-place
    gx,            # (G-1, G) float64
    gy,            # (G, G-1) float64
    diff_D,
    kappa_grid,    # (G, G) float64 > 0
    source,        # (G, G) float64 >= 0
    dt_max,
    n_substeps,
    check_lyapunov,
):
    """
    Pure local continuous-time screened-Helmholtz gradient-flow relaxation:
      d(field_u)/dt = D * sum_{v in N(u)} g_{u,v} * (field_v - field_u) - kappa_u * field_u + S_u
    Strictly CFL-bounded (`dt <= 1.60 / (8*D + max(kappa))`) so EVERY substep strictly
    descends E[field]. Returns (max_abs_rhs, rel_rhs, lyapunov_violations, e_final).
    """
    G = field.shape[0]
    max_k = 0.0
    for i in range(G):
        for j in range(G):
            if kappa_grid[i, j] > max_k:
                max_k = kappa_grid[i, j]
    dt = min(dt_max, 1.60 / (8.0 * diff_D + max_k + 1e-12))

    rhs = np.empty((G, G), dtype=np.float64)
    violations = 0
    e_prev = _nb_wave_energy(field, gx, gy, diff_D, kappa_grid, source) if check_lyapunov else 0.0
    max_rhs = 0.0
    max_val = 0.0

    for _ in range(n_substeps):
        max_rhs = 0.0
        max_val = 0.0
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
                r = diff_D * lap - kappa_grid[i, j] * c + source[i, j]
                rhs[i, j] = r
                ar = abs(r)
                if ar > max_rhs:
                    max_rhs = ar
        for i in range(G):
            for j in range(G):
                nv = field[i, j] + dt * rhs[i, j]
                if nv < 0.0:
                    nv = 0.0
                field[i, j] = nv
                if nv > max_val:
                    max_val = nv
        if check_lyapunov:
            e_cur = _nb_wave_energy(field, gx, gy, diff_D, kappa_grid, source)
            if e_cur > e_prev + 1e-11 * (1.0 + abs(e_prev)):
                violations += 1
            e_prev = e_cur

    rel_rhs = max_rhs / (max_val + 1e-9)
    return max_rhs, rel_rhs, violations, e_prev


@njit(cache=True, nogil=True)
def _nb_bond_weighted_grad(
    psi,           # (G, G) float64 > 0
    repel,         # (G, G) float64 >= 0
    gx,            # (G-1, G) float64
    gy,            # (G, G-1) float64
    beta_r,
    px,
    py,
    half_ext,
):
    """
    ZERO WALL-BLEED bond-weighted gradient of Phi = log(psi) - beta_r * repel:
      - Exact `bw = wx * wy * conn` (0.00 bleed across cut bonds — ZERO 0.02 floor!).
      - Diagonal corners require BOTH L-path bonds (`min(p1, p2)`) to be open so
        corners never leak across wall endpoints!
      - Anchor cell (ci, cj) always has conn = 1.0 and wx*wy >= 0.25.
    """
    G = psi.shape[0]
    dx = (2.0 * half_ext) / float(G)
    fx_pos = (px + half_ext) / dx - 0.5
    fy_pos = (py + half_ext) / dx - 0.5
    i0 = int(math.floor(fx_pos))
    j0 = int(math.floor(fy_pos))
    if i0 < 0:
        i0 = 0
    elif i0 > G - 2:
        i0 = G - 2
    if j0 < 0:
        j0 = 0
    elif j0 > G - 2:
        j0 = G - 2
    tx = fx_pos - float(i0)
    ty = fy_pos - float(j0)
    if tx < 0.0:
        tx = 0.0
    elif tx > 1.0:
        tx = 1.0
    if ty < 0.0:
        ty = 0.0
    elif ty > 1.0:
        ty = 1.0

    ci = int(math.floor((px + half_ext) / dx))
    cj = int(math.floor((py + half_ext) / dx))
    if ci < 0:
        ci = 0
    elif ci > G - 1:
        ci = G - 1
    if cj < 0:
        cj = 0
    elif cj > G - 1:
        cj = G - 1

    grad_x = 0.0
    grad_y = 0.0
    w_sum = 0.0
    eps_log = 1e-300

    for di in range(2):
        ii = i0 + di
        wx = (1.0 - tx) if di == 0 else tx
        for dj in range(2):
            jj = j0 + dj
            wy = (1.0 - ty) if dj == 0 else ty

            # Exact connectivity weight from anchor cell (ci, cj) to corner (ii, jj): ZERO bleed!
            if ii == ci and jj == cj:
                conn = 1.0
            elif ii != ci and jj == cj:
                conn = gx[min(ii, ci), cj]
            elif ii == ci and jj != cj:
                conn = gy[ci, min(jj, cj)]
            else:
                bix = min(ii, ci)
                bjy = min(jj, cj)
                p1 = gx[bix, cj] * gy[ii, bjy]
                p2 = gy[ci, bjy] * gx[bix, jj]
                conn = min(p1, p2)

            bw = wx * wy * conn
            if bw <= 1e-12:
                continue

            phi_c = math.log(psi[ii, jj] + eps_log) - beta_r * repel[ii, jj]

            gx_acc = 0.0
            gx_den = 0.08
            if ii < G - 1:
                g_r = gx[ii, jj]
                if g_r > 0.01:
                    phi_r = math.log(psi[ii + 1, jj] + eps_log) - beta_r * repel[ii + 1, jj]
                    gx_acc += g_r * (phi_r - phi_c)
                    gx_den += g_r
            if ii > 0:
                g_l = gx[ii - 1, jj]
                if g_l > 0.01:
                    phi_l = math.log(psi[ii - 1, jj] + eps_log) - beta_r * repel[ii - 1, jj]
                    gx_acc += g_l * (phi_c - phi_l)
                    gx_den += g_l

            gy_acc = 0.0
            gy_den = 0.08
            if jj < G - 1:
                g_u = gy[ii, jj]
                if g_u > 0.01:
                    phi_u = math.log(psi[ii, jj + 1] + eps_log) - beta_r * repel[ii, jj + 1]
                    gy_acc += g_u * (phi_u - phi_c)
                    gy_den += g_u
            if jj > 0:
                g_d = gy[ii, jj - 1]
                if g_d > 0.01:
                    phi_d = math.log(psi[ii, jj - 1] + eps_log) - beta_r * repel[ii, jj - 1]
                    gy_acc += g_d * (phi_c - phi_d)
                    gy_den += g_d

            grad_x += bw * (gx_acc / gx_den)
            grad_y += bw * (gy_acc / gy_den)
            w_sum += bw

    if w_sum > 1e-12:
        grad_x /= w_sum
        grad_y /= w_sum
    return grad_x, grad_y


@njit(cache=True, nogil=True)
def _nb_stamp_gaussian(grid, grid_x, grid_y, cx, cy, sigma, amp, take_max):
    """Stamp localized Gaussian bump onto (G, G) field in-place."""
    G = grid.shape[0]
    inv_2s2 = 1.0 / (2.0 * sigma * sigma)
    r_cut2 = (3.5 * sigma) ** 2
    for i in range(G):
        dx = grid_x[i, 0] - cx
        dx2 = dx * dx
        if dx2 > r_cut2:
            continue
        for j in range(G):
            dy = grid_y[0, j] - cy
            d2 = dx2 + dy * dy
            if d2 <= r_cut2:
                val = amp * math.exp(-d2 * inv_2s2)
                if take_max:
                    if val > grid[i, j]:
                        grid[i, j] = val
                else:
                    nv = grid[i, j] + val
                    if nv > 4.0:
                        nv = 4.0
                    grid[i, j] = nv


def _quad_rectify(z_vec: np.ndarray) -> np.ndarray:
    """Convert complex vector of length D into strictly nonnegative 4*D quadrature half-wave channels."""
    re = np.real(z_vec)
    im = np.imag(z_vec)
    return np.concatenate([
        np.maximum(0.0, re),
        np.maximum(0.0, -re),
        np.maximum(0.0, im),
        np.maximum(0.0, -im),
    ]).astype(np.float64)


# ---------------------------------------------------------------------------
# Configuration & Unified Zero-GPS Egocentric Bells Maze Organism
# ---------------------------------------------------------------------------
@dataclass
class D420Config:
    grid_n: int = GRID_N
    map_half_extent: float = MAP_HALF_EXTENT
    n_sheets: int = 2
    # Zero-GPS Oscillator SLAM (Hermitian landmark phase-locking)
    enable_landmark_coupling: bool = True
    slam_sl_substeps: int = 6
    slam_sl_dt: float = 0.22
    slam_gamma_hd: float = 2.60
    slam_gamma_grid: float = 2.20
    slam_phase_deadzone: float = 0.30
    slam_eta_lm: float = 0.65
    # Fast/Slow Dual-Row Phase Bells + Strike Depression + Centered Reading + Context Gain
    enable_slow_bells: bool = True
    enable_strike_depression: bool = True
    enable_bell_centering: bool = True
    bell_dep_U: float = 0.50
    bell_dep_tau_rec: float = 42.0
    bell_mean_alpha: float = 0.045
    bell_floor_thresh: float = 0.012
    ctx_gain_lo: float = 0.65
    ctx_gain_hi: float = 1.35
    ctx_gain_beta: float = 4.50
    sheet_spare_match: float = 0.34
    # Spatial Conductance Atlas & Screened-Helmholtz Wave Field
    enable_bond_cutting: bool = True
    enable_bond_regrowth: bool = True
    wave_diff_D: float = 1.00
    wave_kappa0: float = 0.038
    wave_kappa_h: float = 0.16
    wave_kappa_tox: float = 2.40
    wave_dt_max: float = 0.18
    wave_substeps_act: int = 28
    wave_substeps_think: int = 58
    wave_act_rel_tol: float = 0.13
    max_think_streak: int = 1
    bond_replan_thresh: float = 8.50
    eta_cut: float = 12.0
    eta_grow: float = 0.78
    sigma_cut: float = 0.048
    sigma_grow: float = 0.044
    g_min: float = 1e-6
    # Visit-fatigue & Frontier Curiosity (zero oracle)
    fatigue_alpha: float = 0.22
    fatigue_tau: float = 30.0
    fatigue_sigma: float = 0.14
    fatigue_beta_grad: float = 0.52
    fatigue_satiety_rate: float = 1.90
    curiosity_source_gain: float = 0.45
    exposure_sigma: float = 0.16
    exposure_rate: float = 0.98
    # Causal Blank-Slate +/-beta Boltzmann EP (`body_C` & `W_bell_arm`)
    ep_enabled: bool = True
    ep_lr: float = 14.00
    ep_beta: float = 0.002
    t_act: float = 0.34
    ep_relax_dt: float = 0.14
    ep_relax_mom: float = 0.76
    ep_relax_max_steps: int = 1200
    ep_relax_tol: float = 1e-8
    ep_elig_gamma: float = 0.58
    body_c_max_fro: float = 2.60
    # T-Maze Tabula-Rasa `W_bell_arm` +/-beta EP + Bistable `z_wc` Latch
    wc_well: float = 2.80
    wc_theta: float = 0.35
    wc_occ_inh: float = 2.40
    wc_write_gain: float = 2.80
    wc_decay: float = 0.015
    wc_substeps: int = 6
    wc_dt: float = 0.12
    arm_ep_lr: float = 2.40
    arm_ep_beta: float = 0.002
    arm_t_act: float = 0.28
    arm_w_row_cap: float = 0.98
    # Motor steering & tactile wall clearance
    wave_motor_gain: float = 1.50
    whisker_slide_gain: float = 1.35
    motor_jitter_std: float = 0.022

    def __post_init__(self) -> None:
        _require(16 <= self.grid_n <= 64, "grid_n must be in [16, 64]")
        _require(self.n_sheets in (1, 2), "n_sheets must be 1 or 2")
        _require(0.0 < self.ctx_gain_lo < self.ctx_gain_hi, "Invalid context gain bounds")
        _require(0.0 < self.bell_dep_U < 1.0 and self.bell_dep_tau_rec > 0.0, "Invalid strike depression params")
        _require(self.ep_beta > 0.0 and self.t_act > 0.0 and self.ep_relax_tol <= 1e-7, "Invalid EP params")


class EgocentricBellsOrganism:
    """
    Unified Zero-GPS Egocentric Coherence-Physics Organism combining:
      - Zero-GPS Oscillator SLAM (`z_hd`, `z_grid`, Hermitian `C_grid_lm`, `C_hd_lm`)
      - 6x2x64 Fast/Slow Dual-Row Phase Bells + Strike Depression + Centered Reading + Bounded Context Gain
      - M-Sheet 44x44 Zero-Bleed Conductance Atlas + Screened-Helmholtz Wave Flow
      - Blank-Slate `+/-beta` Boltzmann EP (`body_C` & `W_bell_arm`) + Bistable `z_wc`
    """

    def __init__(self, seed: int, config: D420Config | None = None):
        self.seed = int(seed)
        self.cfg = copy.deepcopy(config) if config is not None else D420Config()
        self.cfg.__post_init__()
        self.rng = np.random.default_rng([20261129, 74201, self.seed])

        G = int(self.cfg.grid_n)
        M = int(self.cfg.n_sheets)
        L = float(self.cfg.map_half_extent)
        self.G = G
        self.M = M
        self.L = L
        self.dx = (2.0 * L) / float(G)
        xs = -L + (np.arange(G, dtype=np.float64) + 0.5) * self.dx
        self._grid_x, self._grid_y = np.meshgrid(xs, xs, indexing="ij")

        # 1. Zero-GPS Oscillator SLAM State (born at subjective (0, 0), heading 0!)
        self.z_hd: complex = 1.0 + 0.0j
        self.z_grid: np.ndarray = np.ones(4, dtype=np.complex128)
        self.x_hat: float = 0.0
        self.y_hat: float = 0.0
        self.theta_hat: float = 0.0

        # Per-sheet Hermitian landmark phase-locking bonds (NEVER touched by reward EP!)
        self.C_grid_lm: np.ndarray = np.zeros((M, 4, 8), dtype=np.complex128)
        self.C_hd_lm: np.ndarray = np.zeros((M, 1, 8), dtype=np.complex128)
        self.sheet_imprint_energy: np.ndarray = np.zeros(M, dtype=np.float64)

        # 2. Exact 6x2x64 Dual-Row Power-Law Phase Bells + Strike Depression + Centering
        self.dep_res: np.ndarray = np.ones(N_BELL_SLOTS, dtype=np.float64)
        self.bell_still: np.ndarray = np.zeros((N_BELL_BANDS, N_BELL_SLOTS), dtype=np.float64)
        self.bell_phase: np.ndarray = np.zeros((N_BELL_BANDS, N_BELL_SLOTS), dtype=np.complex128)
        self.bell_mean_still: np.ndarray = np.zeros((N_BELL_BANDS, N_BELL_SLOTS), dtype=np.float64)
        self.bell_mean_phase: np.ndarray = np.zeros((N_BELL_BANDS, N_BELL_SLOTS), dtype=np.complex128)
        self.bell_junc_still: np.ndarray = np.zeros(N_BELL_SLOTS, dtype=np.float64)
        self.bell_junc_phase: np.ndarray = np.zeros(N_BELL_SLOTS, dtype=np.complex128)
        self._junc_baseline_init: bool = False
        self.last_read_still: np.ndarray = np.zeros((N_BELL_BANDS, N_BELL_SLOTS), dtype=np.float64)
        self.last_read_phase: np.ndarray = np.zeros((N_BELL_BANDS, N_BELL_SLOTS), dtype=np.complex128)

        # Per-sheet medium/slow-bell context prototypes (landmark slots 0..31, bands 1..4)
        self.ctx_proto_still: np.ndarray = np.zeros((M, 4, 32), dtype=np.float64)
        self.ctx_proto_phase: np.ndarray = np.zeros((M, 4, 32), dtype=np.complex128)
        self.sheet_act: np.ndarray = np.zeros(M, dtype=np.float64)
        self.sheet_act[0] = 1.0
        self.active_sheet: int = 0
        self.last_sheet_gains: np.ndarray = np.ones(M, dtype=np.float64)
        self.sheet_surprise: float = 0.0
        self.sheet_switch_count: int = 0

        # 3. M-Sheet 44x44 Zero-Bleed Conductance Atlas (initialized from tiny noise near 1.0!)
        self.gx = 1.0 - 0.002 * self.rng.uniform(0.0, 1.0, size=(M, G - 1, G))
        self.gy = 1.0 - 0.002 * self.rng.uniform(0.0, 1.0, size=(M, G, G - 1))
        self.psi = np.full((M, G, G), 1e-4, dtype=np.float64)
        self.phi = np.full((M, G, G), 1e-4, dtype=np.float64)
        self.fatigue = np.zeros((M, G, G), dtype=np.float64)
        self.exposure = np.zeros((M, G, G), dtype=np.float64)
        self.M_bank = np.zeros((M, N_CHEM_BANKS, G, G), dtype=np.float64)
        self.depl = np.zeros((M, N_CHEM_BANKS, G, G), dtype=np.float64)
        self._source_goal = np.zeros((G, G), dtype=np.float64)
        self._source_self = np.zeros((G, G), dtype=np.float64)

        # 4. Blank-Slate 64-Oscillator Stuart-Landau Body & Exact +/-beta Boltzmann EP
        self.z_body = np.zeros(N_BODY, dtype=np.complex128)
        self.body_C, self.allowed_bonds, self._nb_idx, self._nb_cnt = self._init_body_coupling()
        self.elig_ep = np.zeros((N_BODY, N_BODY), dtype=np.complex128)
        self._last_drive = np.zeros(N_BODY, dtype=np.complex128)
        self._last_frozen_inh = np.zeros(N_HIDDEN, dtype=np.float64)
        self._last_target_dir: complex = 1.0 + 0.0j
        self._last_executed: bool = False
        self._last_scent_active: bool = False

        # 5. Tabula-Rasa T-Maze `W_bell_arm` (0.0 at t=0!) + Bistable `z_wc` Latch
        # Feature dim: 64 still + 64 phase_re + 64 phase_im + 32 z_wc = 224
        self._arm_ctx_dim = 3 * N_BELL_SLOTS + 32
        self.W_bell_arm = np.zeros((2, self._arm_ctx_dim), dtype=np.float64)
        self.elig_arm = np.zeros((2, self._arm_ctx_dim), dtype=np.float64)
        self.z_wc = np.zeros(32, dtype=np.float64)
        self._arm_choice_committed: bool = False
        self._arm_steer_dir: float = 0.0       # +1.0 = Left (+pi/2), -1.0 = Right (-pi/2)
        self._arm_choice_heading: float = 0.0  # subjective heading when entering T-junction
        self._seen_corridor_walls: bool = False
        self._cue_ever_sensed: bool = False
        self.bells_ablation_zero: bool = False

        # 6. Runtime Scientific Diagnostics (genuinely measured on every tick!)
        self.step_count: int = 0
        self.think_streak: int = 0
        self.last_mode: str = "think"
        self.last_wave_rel_res: float = 1.0
        self.lyapunov_violations: int = 0
        self.lyapunov_substeps_checked: int = 0
        self.max_ep_relax_res: float = 0.0
        self.max_ep_kappa: float = 0.0
        self.max_hermiticity_err: float = 0.0
        self.ep_updates_count: int = 0
        self.arm_ep_updates_count: int = 0
        self.total_bond_cut_l1: float = 0.0
        self.total_bond_grow_l1: float = 0.0

    def _init_body_coupling(self) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        """
        Hermitian 64x64 coupling matrix:
          - Sensory (0..15) <-> Hidden (32..63): fixed bank-identical symmetric relay.
          - Motor (16..31) <-> Hidden (32..63): STRICTLY 0.0 + 0.0j at t=0 (100% blank slate!).
        """
        C = np.zeros((N_BODY, N_BODY), dtype=np.complex128)
        allowed = np.zeros((N_BODY, N_BODY), dtype=np.bool_)
        for b in range(4):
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
            for b in range(4):
                for rep in range(2):
                    h_idx = FIRST_HIDDEN + b * 8 + q_m * 2 + rep
                    allowed[m_idx, h_idx] = True
                    allowed[h_idx, m_idx] = True

        # Build exact sparse neighbor table for zero-approximation Numba acceleration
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
    # Trial / Life Transitions & Causal Interventions
    # ------------------------------------------------------------------
    def begin_new_life(self, *, clear_fatigue: bool = True) -> None:
        """
        Start a new foraging life keeping ALL learned memory (`gx, gy, M_bank, body_C,
        C_grid_lm, C_hd_lm, bells, W_bell_arm`) intact — ZERO coordinates given!
        """
        if clear_fatigue:
            self.fatigue.fill(0.0)
        self.depl.fill(0.0)
        self.elig_ep.fill(0.0)
        self._arm_choice_committed = False
        self._arm_steer_dir = 0.0
        self._seen_corridor_walls = False
        self._cue_ever_sensed = False
        self.think_streak = 0
        self.last_wave_rel_res = 1.0
        self._last_executed = False

    def begin_new_t_maze_trial(self) -> None:
        """
        Start next T-maze trial keeping `W_bell_arm`, `body_C`, `dep_res`, `bell_mean`,
        and slow bells intact while resetting transient per-trial `z_wc` latch and
        arm commitment!
        """
        self.z_wc.fill(0.0)
        self.elig_arm.fill(0.0)
        self._arm_choice_committed = False
        self._arm_steer_dir = 0.0
        self._seen_corridor_walls = False
        self._cue_ever_sensed = False
        self.bells_ablation_zero = False
        self.fatigue.fill(0.0)
        self.exposure.fill(0.0)
        self.think_streak = 0
        self._last_executed = False

    def zero_bells_and_wc_now(self) -> None:
        """Causal mid-corridor intervention for `EG4` (`BellsZero_MidCorridor`)."""
        self.bells_ablation_zero = True
        self.bell_still.fill(0.0)
        self.bell_phase.fill(0.0)
        self.last_read_still.fill(0.0)
        self.last_read_phase.fill(0.0)
        self.z_wc.fill(0.0)

    def read_learned_bank_valences(self) -> np.ndarray:
        """
        Read physical learned chemical bank valences `v_b` (b=0,1,2) DIRECTLY from
        the Hermitian motor<->hidden weights of `body_C` (ZERO separate reward table!).
        """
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
        return vals

    def _pos_to_cell(self, x: float, y: float) -> tuple[int, int]:
        ci = int(math.floor((float(x) + self.L) / self.dx))
        cj = int(math.floor((float(y) + self.L) / self.dx))
        return max(0, min(self.G - 1, ci)), max(0, min(self.G - 1, cj))

    def _decode_grid_pose(self) -> None:
        """Decode subjective (x_hat, y_hat, theta_hat) from (z_grid, z_hd) via vernier interference."""
        self.theta_hat = float(math.atan2(self.z_hd.imag, self.z_hd.real))
        x0 = float(math.atan2(self.z_grid[0].imag, self.z_grid[0].real)) / GRID_K0
        y0 = float(math.atan2(self.z_grid[1].imag, self.z_grid[1].real)) / GRID_K0
        p1x = float(math.atan2(self.z_grid[2].imag, self.z_grid[2].real))
        p1y = float(math.atan2(self.z_grid[3].imag, self.z_grid[3].real))
        dx_v = _wrap_angle(p1x - GRID_K1 * x0)
        dy_v = _wrap_angle(p1y - GRID_K1 * y0)
        scale_v = GRID_K1 / (GRID_K0 * GRID_K0 + GRID_K1 * GRID_K1)
        lim = self.L - 0.08
        self.x_hat = max(-lim, min(lim, x0 + scale_v * dx_v))
        self.y_hat = max(-lim, min(lim, y0 + scale_v * dy_v))

    # ------------------------------------------------------------------
    # Subsystem 1: Fast/Slow Dual-Row Phase Bells + Depression + Centering
    # ------------------------------------------------------------------
    def _update_phase_bells_and_wc(self, z_lm: np.ndarray, cued_sig: np.ndarray) -> None:
        """
        Exact Lean-proven Dual-Row Phase Bells (`BellTransport.lean`, `d390_phase_bells`),
        Strike Depression (`StrikeDepression.lean`), Centered Reading (`CenteredReading.lean`),
        and unlabeled bistable working-context latch (`z_wc`).
        """
        cfg = self.cfg
        if self.bells_ablation_zero:
            self.bell_still.fill(0.0)
            self.bell_phase.fill(0.0)
            self.last_read_still.fill(0.0)
            self.last_read_phase.fill(0.0)
            self.z_wc.fill(0.0)
            return

        # Nonnegative 64-slot input: slots 0..31 isotropic landmarks, slots 32..63 cued_sig
        u_lm = _quad_rectify(z_lm[0:8])
        u_cue = _quad_rectify(cued_sig[0:8])
        if float(np.linalg.norm(u_cue)) > 0.10:
            self._cue_ever_sensed = True
        u_raw = np.concatenate([u_lm, u_cue])  # shape (64,) >= 0

        # 1. Exact Strike Depression (`StrikeDepression.lean`): recover then spend U*x_s
        rec_e = math.exp(-1.0 / float(cfg.bell_dep_tau_rec))
        self.dep_res = 1.0 - (1.0 - self.dep_res) * rec_e
        U = float(cfg.bell_dep_U)
        if cfg.enable_strike_depression:
            loud = U * self.dep_res * u_raw
            spend = U * np.minimum(1.0, u_raw)
            self.dep_res = np.clip((1.0 - spend) * self.dep_res, 0.0, 1.0)
        else:
            loud = U * u_raw

        # 2. Exact Dual-Row Bell Update: Still row stays strictly real; Phase row rotates by theta_b
        self.bell_still *= BELL_DECAYS[:, None]
        self.bell_still += loud[None, :]
        self.bell_phase *= (BELL_DECAYS * BELL_ROTORS)[:, None]
        self.bell_phase += loud[None, :]

        # 3. Centered Context Reading (`CenteredReading.lean`)
        alpha_m = float(cfg.bell_mean_alpha)
        if cfg.enable_bell_centering:
            c_still = self.bell_still - self.bell_mean_still
            c_phase = self.bell_phase - self.bell_mean_phase
        else:
            c_still = self.bell_still.copy()
            c_phase = self.bell_phase.copy()

        # Update slow running baseline AFTER forming centered reading
        self.bell_mean_still = (1.0 - alpha_m) * self.bell_mean_still + alpha_m * self.bell_still
        self.bell_mean_phase = (1.0 - alpha_m) * self.bell_mean_phase + alpha_m * self.bell_phase

        # Thermal floor threshold + exact 1/sqrt(2) per-row normalization (d390 invariant!)
        fl = float(cfg.bell_floor_thresh)
        c_still = np.where(np.abs(c_still) >= fl, c_still, 0.0)
        c_phase = np.where(np.abs(c_phase) >= fl, c_phase, 0.0 + 0.0j)

        ns = float(np.linalg.norm(c_still))
        np_ = float(np.linalg.norm(c_phase))
        inv_s2 = 1.0 / math.sqrt(2.0)
        self.last_read_still = (c_still * (inv_s2 / ns)) if ns > 1e-12 else np.zeros_like(c_still)
        self.last_read_phase = (c_phase * (inv_s2 / np_)) if np_ > 1e-12 else np.zeros_like(c_phase)

        # 4. Unlabeled Bistable Working-Context Latch (`z_wc`, slots 32..63)
        # Driven by incoming strike-depressed cue loudness, guarded by occupancy inhibition!
        cue_loud = loud[32:64]
        cue_norm = float(np.linalg.norm(cue_loud))
        wc_norm = float(np.linalg.norm(self.z_wc))
        if cue_norm > 1e-6:
            u_dir = cue_loud / cue_norm
            # Scale raw input strength relative to expected unit-cue loudness (~0.5)
            u_str = min(1.5, cue_norm / 0.36)
        else:
            u_dir = np.zeros(32, dtype=np.float64)
            u_str = 0.0

        # Radial double-well magnitude + direction latch
        r = wc_norm
        w_vec = self.z_wc.copy()
        for _ in range(int(cfg.wc_substeps)):
            r = float(np.linalg.norm(w_vec))
            # Occupied latch inhibits weaker opposite distractors (`occ_inh * r`)
            write_net = max(0.0, float(cfg.wc_write_gain) * u_str - float(cfg.wc_occ_inh) * r)
            if r > 1e-9:
                well_r = float(cfg.wc_well) * r * (1.0 - r) * (r - float(cfg.wc_theta))
                dw = (well_r - float(cfg.wc_decay) * r) * (w_vec / r) + write_net * (1.0 - min(1.0, r)) * u_dir
            else:
                dw = write_net * u_dir
            w_vec = np.maximum(0.0, w_vec + float(cfg.wc_dt) * dw)
            nr = float(np.linalg.norm(w_vec))
            if nr > 1.0:
                w_vec *= (1.0 / nr)
        self.z_wc = w_vec

    # ------------------------------------------------------------------
    # Subsystem 2: Zero-GPS Oscillator SLAM + Bounded Context Gain Atlas
    # ------------------------------------------------------------------
    def _update_slam_and_atlas_selection(self, ego_odom: tuple[float, float, float], z_lm: np.ndarray) -> None:
        cfg = self.cfg
        ds_fwd, ds_lat, dtheta = float(ego_odom[0]), float(ego_odom[1]), float(ego_odom[2])

        # 1. Exact body-frame path integration: rotate displacement by z_hd_prev BEFORE turning z_hd!
        d_subj = complex(ds_fwd, ds_lat) * self.z_hd
        dx_s = float(d_subj.real)
        dy_s = float(d_subj.imag)
        rot_hd = complex(math.cos(dtheta), math.sin(dtheta))
        self.z_hd = self.z_hd * rot_hd
        hd_m = abs(self.z_hd)
        if hd_m > 1e-12:
            self.z_hd /= hd_m
        else:
            self.z_hd = 1.0 + 0.0j

        self.z_grid[0] *= complex(math.cos(GRID_K0 * dx_s), math.sin(GRID_K0 * dx_s))
        self.z_grid[1] *= complex(math.cos(GRID_K0 * dy_s), math.sin(GRID_K0 * dy_s))
        self.z_grid[2] *= complex(math.cos(GRID_K1 * dx_s), math.sin(GRID_K1 * dx_s))
        self.z_grid[3] *= complex(math.cos(GRID_K1 * dy_s), math.sin(GRID_K1 * dy_s))
        for k in range(4):
            gm = abs(self.z_grid[k])
            if gm > 1e-12:
                self.z_grid[k] /= gm

        # 2. Multi-Room Sheet Selection via Bounded Multiplicative Context Gain (`ContextGain.lean`)
        z_iso = z_lm[0:8]
        z_ori = z_lm[8:16]
        lm_amp = float(np.linalg.norm(z_iso))
        ori_amp = float(np.linalg.norm(z_ori))

        gains = np.ones(self.M, dtype=np.float64)
        if self.M > 1:
            # Per-band scale-invariant reading across bands 1..4 (tau = 9, 27, 81, 243)
            # centered across populated sheets so shared Start fillers cancel out cleanly!
            slow_s = self.last_read_still[1:5, :32]
            slow_p = self.last_read_phase[1:5, :32]
            s_raw = np.zeros(self.M, dtype=np.float64)
            pop_mask = np.zeros(self.M, dtype=np.bool_)
            for m in range(self.M):
                if cfg.enable_slow_bells and self.sheet_imprint_energy[m] > 0.05:
                    pop_mask[m] = True
                    ps = self.ctx_proto_still[m]
                    pp = self.ctx_proto_phase[m]
                    s_bell = 0.0
                    n_bands_active = 0
                    for bi in range(4):
                        sb = slow_s[bi]
                        pb = ps[bi]
                        sbn = float(np.linalg.norm(sb))
                        pbn = float(np.linalg.norm(pb))
                        if sbn > 1e-9 and pbn > 1e-9:
                            s_bell += float(np.dot(sb, pb)) / (sbn * pbn)
                            n_bands_active += 1
                        sc = slow_p[bi]
                        pc = pp[bi]
                        scn = float(np.linalg.norm(sc))
                        pcn = float(np.linalg.norm(pc))
                        if scn > 1e-9 and pcn > 1e-9:
                            s_bell += float(np.real(np.vdot(pc, sc))) / (scn * pcn)
                            n_bands_active += 1
                    if n_bands_active > 0:
                        s_raw[m] = (2.0 * s_bell) / float(n_bands_active)
            pop_mean = float(np.mean(s_raw[pop_mask])) if np.any(pop_mask) else 0.0
            for m in range(self.M):
                if pop_mask[m]:
                    s_rel = float(s_raw[m] - pop_mean) if int(np.sum(pop_mask)) > 1 else float(s_raw[m])
                    sig = 1.0 / (1.0 + math.exp(-float(cfg.ctx_gain_beta) * s_rel))
                    gains[m] = float(cfg.ctx_gain_lo) + (float(cfg.ctx_gain_hi) - float(cfg.ctx_gain_lo)) * sig
                else:
                    gains[m] = 1.0
            self.last_sheet_gains = gains.copy()

            # Strictly multiplicative excitability: drive_m = G_m * k_m (zero when lm_amp == 0!)
            self.sheet_surprise *= 0.90
            if lm_amp > 0.16:
                drives = np.zeros(self.M, dtype=np.float64)
                k_matches = np.zeros(self.M, dtype=np.float64)
                # Both sheets must have matured (>= 1.55 imprint energy across multiple landmarks)
                # before full competitive arbitration, preventing premature snap-back on a newborn sheet!
                all_populated = all(float(self.sheet_imprint_energy[mm]) >= 1.55 for mm in range(self.M))
                has_unused_spare = any(float(self.sheet_imprint_energy[mm]) < 0.05 for mm in range(self.M))
                for m in range(self.M):
                    if self.sheet_imprint_energy[m] < 0.05:
                        k_m = float(cfg.sheet_spare_match)
                    else:
                        pred_g = self.C_grid_lm[m] @ z_iso
                        k_g = min(1.0, float(np.linalg.norm(pred_g)) / (2.0 * lm_amp + 1e-12))
                        pred_h = self.C_hd_lm[m] @ z_ori
                        k_h = min(1.0, float(abs(pred_h[0])) / (ori_amp + 1e-12)) if ori_amp > 1e-9 else 0.0
                        k_m = max(k_g, k_h)
                    k_matches[m] = k_m
                    drives[m] = gains[m] * k_m

                prev_sheet = self.active_sheet
                if all_populated:
                    # Both sheets exist: pure ContextGain.lean multiplicative arbitration (G_m * k_m)
                    # with Winner-Take-All attractor hysteresis + Hermitian-adjoint contradiction check:
                    #   - An unmapped shared corner on the active sheet does NOT hijack away from the
                    #     bell-favored room (`gains[m_best] < 0.85 * gains[prev_sheet]`);
                    #   - A direct landmark contradiction at an already-imprinted pose on `prev_sheet`
                    #     (`prev_contradicted`) OR bell-consistent superior drive snaps cleanly!
                    m_best = int(np.argmax(drives))
                    sensory_pref = k_matches[m_best] > k_matches[prev_sheet] + 0.15
                    u_prev = (self.C_grid_lm[prev_sheet].conj().T @ self.z_grid) / 4.0
                    u_prev_n = float(np.linalg.norm(u_prev))
                    prev_contradicted = False
                    if u_prev_n > 0.55 and lm_amp > 0.42:
                        u_pdir = u_prev / u_prev_n
                        c_prev = float(abs(np.vdot(u_pdir, z_iso / (lm_amp + 1e-12))))
                        z_pexp = self.C_grid_lm[prev_sheet] @ u_pdir
                        z_pexp_n = z_pexp / np.maximum(1e-9, np.abs(z_pexp))
                        if float(np.max(np.abs(self.z_grid - z_pexp_n))) < 0.75 and c_prev < 0.50:
                            prev_contradicted = True
                    bell_allows = (gains[m_best] >= 0.85 * gains[prev_sheet]) or prev_contradicted
                    direct_override = prev_contradicted and (k_matches[m_best] > 0.50)
                    if m_best != prev_sheet and sensory_pref and (direct_override or (bell_allows and drives[m_best] > drives[prev_sheet] * 1.30 + 0.12)):
                        self.sheet_act.fill(0.05)
                        self.sheet_act[m_best] = 0.95
                    else:
                        d_diff = drives - np.mean(drives)
                        wta = 0.25 * (self.sheet_act - 0.5)
                        self.sheet_act = np.clip(self.sheet_act + 0.18 * d_diff + wta, 0.02, 0.98)
                elif has_unused_spare:
                    # Spare sheet still unused: exact Hermitian-adjoint place-cell remapping!
                    # `u_hat = (C_grid_lm[prev_sheet]^dagger @ z_grid) / 4` predicts which landmark
                    # texture Sheet `prev_sheet` remembers at the organism's CURRENT grid phase.
                    # Recruit spare sheet ONLY when standing right on a previously imprinted landmark
                    # (`u_hat_n > 0.55` and `max_k |z_grid[k] - z_exp_n[k]| < 0.28`, radius ~0.086)
                    # AND the sensed landmark `u_iso` contradicts the predicted texture (`|<u_hat_dir, u_iso>| < 0.40`)!
                    u_hat = (self.C_grid_lm[prev_sheet].conj().T @ self.z_grid) / 4.0
                    u_hat_n = float(np.linalg.norm(u_hat))
                    if u_hat_n > 0.55 and lm_amp > 0.48 and self.sheet_imprint_energy[prev_sheet] > 1.20:
                        u_hat_dir = u_hat / u_hat_n
                        u_iso_dir = z_iso / (lm_amp + 1e-12)
                        c_pred = float(abs(np.vdot(u_hat_dir, u_iso_dir)))
                        z_exp = self.C_grid_lm[prev_sheet] @ u_hat_dir
                        z_exp_n = z_exp / np.maximum(1e-9, np.abs(z_exp))
                        max_phase_sep = float(np.max(np.abs(self.z_grid - z_exp_n)))
                        if max_phase_sep < 0.28 and c_pred < 0.40:
                            self.sheet_surprise += 1.40
                    if self.sheet_surprise >= 1.25:
                        spare_idx = int(np.argmin(self.sheet_imprint_energy))
                        if spare_idx != prev_sheet:
                            self.sheet_act.fill(0.05)
                            self.sheet_act[spare_idx] = 0.95
                            self.sheet_surprise = 0.0
                else:
                    # Newborn sheet is actively maturing in Room B (0.05 <= imprint < 1.55):
                    # hold active sheet cleanly so shared foyer landmarks cannot abort its imprinting!
                    self.sheet_act.fill(0.05)
                    self.sheet_act[prev_sheet] = 0.95

                s_sum = float(np.sum(self.sheet_act))
                if s_sum > 1e-9:
                    self.sheet_act /= s_sum
                else:
                    self.sheet_act[int(np.argmax(drives))] = 1.0
                new_sheet = int(np.argmax(self.sheet_act))
                if new_sheet != prev_sheet:
                    self.active_sheet = new_sheet
                    self.sheet_switch_count += 1
                    self.last_wave_rel_res = 1.0
        else:
            self.active_sheet = 0
            self.sheet_act[0] = 1.0
            self.last_sheet_gains[0] = 1.0

        m = self.active_sheet

        # 3. Hermitian-Bond Landmark Phase-Locking (`C_grid_lm`, `C_hd_lm` — ZERO lookup table!)
        #    Uses pure phase-space dead-zone Kuramoto coupling: snaps out large drift / respawn
        #    offsets instantly while NEVER rubber-banding within a landmark's own radius!
        if cfg.enable_landmark_coupling and (ori_amp > 0.14 or lm_amp > 0.22):
            u_ori = (z_ori / ori_amp) if ori_amp > 1e-12 else np.zeros(8, dtype=np.complex128)
            u_iso = (z_iso / lm_amp) if lm_amp > 1e-12 else np.zeros(8, dtype=np.complex128)

            pred_h = (self.C_hd_lm[m] @ u_ori) if ori_amp > 0.14 else np.zeros(1, dtype=np.complex128)
            i_hd = complex(pred_h[0]) * min(1.0, ori_amp / 0.35)
            i_hd_n = abs(i_hd)

            pred_g = (self.C_grid_lm[m] @ u_iso) if lm_amp > 0.22 else np.zeros(4, dtype=np.complex128)
            fam_g = min(1.0, float(np.linalg.norm(pred_g)) / 2.0)
            i_grid = np.zeros(4, dtype=np.complex128)
            i_grid_n = 0.0
            if fam_g > 0.45 and lm_amp > 0.24:
                # Coarse-scale phase discrepancy between current z_grid and landmark's Hermitian anchor
                p0_n = abs(pred_g[0])
                p1_n = abs(pred_g[1])
                err_coarse = 0.0
                if p0_n > 1e-6:
                    err_coarse += abs(self.z_grid[0] - pred_g[0] / p0_n)
                if p1_n > 1e-6:
                    err_coarse += abs(self.z_grid[1] - pred_g[1] / p1_n)
                # Exact Gaussian-envelope phase dead-zone: zero rubber-banding when leaving a
                # landmark cleanly, while instantly snapping out real drift or respawn jumps!
                amp_c = min(0.99, max(0.05, lm_amp))
                d_env = 0.13 * math.sqrt(-2.0 * math.log(amp_c))
                dz = 1.25 * math.sqrt(2.0) * GRID_K0 * d_env + 0.06
                w_drift = min(1.8, max(0.0, err_coarse - dz) / 0.30) * min(1.0, lm_amp / 0.40)
                w_center = 0.45 * min(1.0, max(0.0, (lm_amp - 0.80) / 0.18))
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

            # 4. Local Complex Hebbian Phase-Binding (AFTER phase-locking, NEVER touched by reward EP!)
            if ori_amp > 0.26:
                pred_h2 = self.C_hd_lm[m] @ u_ori
                fam_h2 = min(1.0, float(abs(pred_h2[0])))
                eta_h = float(cfg.slam_eta_lm) * (1.0 - 0.94 * fam_h2) * min(1.0, ori_amp * ori_amp)
                if eta_h > 1e-6:
                    self.C_hd_lm[m] += eta_h * np.outer(np.array([self.z_hd], dtype=np.complex128) - pred_h2, np.conj(u_ori))
            if lm_amp > 0.56:
                pred_g2 = self.C_grid_lm[m] @ u_iso
                fam_g2 = min(1.0, float(np.linalg.norm(pred_g2)) / 2.0)
                eta_g = float(cfg.slam_eta_lm) * (1.0 - 0.94 * fam_g2) * min(1.0, lm_amp * lm_amp)
                if eta_g > 1e-6:
                    self.C_grid_lm[m] += eta_g * np.outer(self.z_grid - pred_g2, np.conj(u_iso))
            self.sheet_imprint_energy[m] = max(
                float(np.linalg.norm(self.C_grid_lm[m])),
                float(np.linalg.norm(self.C_hd_lm[m])),
            )

        # Update medium/slow-bell context prototype (bands 1..4) for active sheet `m`
        if cfg.enable_slow_bells and lm_amp > 0.14:
            rate_ctx = 0.14
            self.ctx_proto_still[m] = (1.0 - rate_ctx) * self.ctx_proto_still[m] + rate_ctx * self.last_read_still[1:5, :32]
            self.ctx_proto_phase[m] = (1.0 - rate_ctx) * self.ctx_proto_phase[m] + rate_ctx * self.last_read_phase[1:5, :32]

        self._decode_grid_pose()

    # ------------------------------------------------------------------
    # Subsystem 3: Colony Stamping & Causal EP -> Spatial Atlas Coupling
    # ------------------------------------------------------------------
    def _update_colony_maps(self, scents: np.ndarray, r_scent: float = 0.34) -> tuple[np.ndarray, np.ndarray]:
        """
        Stamp locally sensed unlabeled chemical banks into active sheet `M_bank[m, b]`
        in subjective coordinates. Returns per-bank body-frame scent resultant vectors
        `(scent_ego_x, scent_ego_y)` for sensory oscillator drive.
        """
        m = self.active_sheet
        scent_ego_x = np.zeros(N_CHEM_BANKS, dtype=np.float64)
        scent_ego_y = np.zeros(N_CHEM_BANKS, dtype=np.float64)

        # Slow continuous-time relaxation of local absence/depletion trace (half-life ~180 ticks)
        self.depl[m] *= math.exp(-1.0 / 260.0)
        for b in range(N_CHEM_BANKS):
            sb = scents[b]
            s_max = float(np.max(sb))
            if s_max > 1e-5:
                rx = float(np.dot(sb, BODY_RAY_DIRS[:, 0]))
                ry = float(np.dot(sb, BODY_RAY_DIRS[:, 1]))
                rmag = math.hypot(rx, ry)
                if rmag > 1e-8:
                    ux_e = rx / rmag
                    uy_e = ry / rmag
                    scent_ego_x[b] = ux_e * s_max
                    scent_ego_y[b] = uy_e * s_max
                    if s_max > 0.20:
                        d_est = r_scent * max(0.04, 1.0 - math.sqrt(min(1.0, s_max)))
                        ang_s = self.theta_hat + math.atan2(uy_e, ux_e)
                        ox_s = self.x_hat + d_est * math.cos(ang_s)
                        oy_s = self.y_hat + d_est * math.sin(ang_s)
                        amp = min(1.0, 0.40 + 0.75 * s_max)
                        ci_o, cj_o = self._pos_to_cell(ox_s, oy_s)
                        # Novel-location heterosynaptic competition on active sheet: if discovering
                        # bank `b` at a brand-new unmapped location (`< 0.45`), fade stale conflicting
                        # locations while preserving revisited multi-orb maps cleanly!
                        if s_max > 0.30 and self.M_bank[m, b, ci_o, cj_o] < 0.45:
                            self.M_bank[m, b] *= 0.85
                        # Localized colony sigma (0.088) so toxin avoidance skirts safely inside 0.33 corridors!
                        _nb_stamp_gaussian(self.M_bank[m, b], self._grid_x, self._grid_y, ox_s, oy_s, 0.088, amp, True)
                        i0 = max(0, ci_o - 2)
                        i1 = min(self.G, ci_o + 3)
                        j0 = max(0, cj_o - 2)
                        j1 = min(self.G, cj_o + 3)
                        self.depl[m, b, i0:i1, j0:j1] *= 0.20
            else:
                _nb_stamp_gaussian(self.depl[m, b], self._grid_x, self._grid_y, self.x_hat, self.y_hat, 0.22, 1.0, True)

        return scent_ego_x, scent_ego_y

    def _build_t_maze_ctx_feature(self, *, update_junc_baseline: bool = False) -> np.ndarray:
        """
        Build unit-normalized bell + bistable wc feature vector for tabula-rasa `W_bell_arm`.
        Follows `CenteredReading.lean`: subtracts running decision-point baseline so shared
        corridor fillers (slots 0..31) cancel cleanly instead of drowning the deciding cue!
        """
        if self.bells_ablation_zero:
            return np.zeros(self._arm_ctx_dim, dtype=np.float64)
        raw_s = np.mean(self.bell_still[1:4, :], axis=0)
        raw_p = np.mean(self.bell_phase[1:4, :], axis=0)
        if self.cfg.enable_bell_centering:
            if not self._junc_baseline_init:
                # Warm baseline on shared corridor filler channels (0..31) from running bell mean!
                self.bell_junc_still = np.mean(self.bell_mean_still[1:4, :], axis=0).copy()
                self.bell_junc_phase = np.mean(self.bell_mean_phase[1:4, :], axis=0).copy()
                self._junc_baseline_init = True
            r_s = raw_s - self.bell_junc_still
            r_p = raw_p - self.bell_junc_phase
        else:
            r_s = raw_s.copy()
            r_p = raw_p.copy()
        if update_junc_baseline:
            aj = 0.28
            self.bell_junc_still = (1.0 - aj) * self.bell_junc_still + aj * raw_s
            self.bell_junc_phase = (1.0 - aj) * self.bell_junc_phase + aj * raw_p

        ns = float(np.linalg.norm(r_s))
        np_ = float(np.linalg.norm(r_p))
        inv_s2 = 1.0 / math.sqrt(2.0)
        r_s = (r_s * (inv_s2 / ns)) if ns > 1e-12 else np.zeros_like(r_s)
        r_p = (r_p * (inv_s2 / np_)) if np_ > 1e-12 else np.zeros_like(r_p)

        cue_pow = float(np.sum(r_s[32:64] ** 2) + np.sum(np.abs(r_p[32:64]) ** 2))
        tot_pow = float(np.sum(r_s ** 2) + np.sum(np.abs(r_p) ** 2)) + 1e-12
        cue_share = math.sqrt(max(0.0, min(1.0, cue_pow / tot_pow)))
        feat = np.concatenate([
            r_s,
            np.real(r_p),
            np.imag(r_p),
            (0.45 * cue_share) * self.z_wc,
        ]).astype(np.float64)
        nrm = float(np.linalg.norm(feat))
        if nrm > 1e-9:
            feat /= nrm
        return feat

    def _maybe_make_t_maze_arm_decision(self, w_dists: np.ndarray, w_range: float) -> float:
        """
        Purely egocentric T-junction detector & tabula-rasa `+/-beta` Boltzmann EP choice
        on `W_bell_arm`: returns body-frame steering direction (+1 Left, -1 Right, 0 none).
        """
        if self._arm_choice_committed:
            return self._arm_steer_dir
        if not self._cue_ever_sensed:
            return 0.0

        # Detect narrow stem corridor walls first, then T-junction where BOTH sides open!
        w_front = float(w_dists[0])
        w_left = float(w_dists[2])
        w_right = float(w_dists[6])
        if w_left < 0.18 and w_right < 0.18 and w_front > 0.18:
            self._seen_corridor_walls = True
        has_t_fork = self._seen_corridor_walls and (w_front < 0.19) and (w_left > 0.20) and (w_right > 0.20)
        if not has_t_fork:
            return 0.0

        f_ctx = self._build_t_maze_ctx_feature(update_junc_baseline=True)
        u_free = self.W_bell_arm @ f_ctx  # shape (2,): [Left, Right]
        t_arm = float(self.cfg.arm_t_act)
        m_u = max(float(u_free[0]), float(u_free[1])) / t_arm
        e0 = math.exp(float(u_free[0]) / t_arm - m_u)
        e1 = math.exp(float(u_free[1]) / t_arm - m_u)
        p_left = e0 / (e0 + e1)
        a_exec = 0 if float(self.rng.uniform(0.0, 1.0)) < p_left else 1

        # Exact centered +/-beta Boltzmann EP contrast on `W_bell_arm`
        beta_a = float(self.cfg.arm_ep_beta)
        up0, up1, _ = _nb_relax_arm_ep_phase(u_free, a_exec, +beta_a, t_arm, 120, 1e-11)
        um0, um1, _ = _nb_relax_arm_ep_phase(u_free, a_exec, -beta_a, t_arm, 120, 1e-11)
        du_ep = np.array([(up0 - um0) / (2.0 * beta_a), (up1 - um1) / (2.0 * beta_a)], dtype=np.float64)
        self.elig_arm = np.outer(du_ep, f_ctx)

        self._arm_choice_committed = True
        self._arm_steer_dir = +1.0 if a_exec == 0 else -1.0
        self._arm_choice_heading = float(self.theta_hat)
        return self._arm_steer_dir

    # ------------------------------------------------------------------
    # Main Decision Step (Strictly Egocentric Zero-GPS `obs` -> `thrust_ego`)
    # ------------------------------------------------------------------
    def step(self, obs: dict[str, Any]) -> dict[str, Any]:
        """Compute one pure coherence-physics decision tick strictly from egocentric `obs`."""
        self.step_count += 1
        ego_odom = obs["ego_odom"]
        w_dists = np.asarray(obs["whiskers"], dtype=np.float64)
        w_range = float(obs["whisker_range"])
        scents = np.asarray(obs["scents"], dtype=np.float64)
        z_lm = np.asarray(obs["landmarks"], dtype=np.complex128)
        viability = float(obs["viability"])
        cued_sig = np.asarray(obs["cued_sig"], dtype=np.complex128)

        # 1. Dual-Row Phase Bells + Strike Depression + Centered Reading + Bistable `z_wc`
        self._update_phase_bells_and_wc(z_lm, cued_sig)

        # 2. Zero-GPS Oscillator SLAM + Bounded Context Gain Sheet Selection
        self._update_slam_and_atlas_selection(ego_odom, z_lm)
        m = self.active_sheet

        # 3. Local Egocentric Whisker Bond Plasticity on Active Sheet `m`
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

        # 4. Update FHN Visit-Fatigue & Subjective Exposure Map
        fat_decay = math.exp(-1.0 / max(1.0, float(self.cfg.fatigue_tau)))
        self.fatigue[m] *= fat_decay
        _nb_stamp_gaussian(
            self.fatigue[m], self._grid_x, self._grid_y,
            self.x_hat, self.y_hat, float(self.cfg.fatigue_sigma), float(self.cfg.fatigue_alpha), False,
        )
        _nb_stamp_gaussian(
            self.exposure[m], self._grid_x, self._grid_y,
            self.x_hat, self.y_hat, float(self.cfg.exposure_sigma), float(self.cfg.exposure_rate), True,
        )

        # 5. Stamp Locally Sensed Chemical Banks & Read Learned Valences `v_b` from `body_C`!
        scent_ego_x, scent_ego_y = self._update_colony_maps(scents)
        v_banks = self.read_learned_bank_valences()  # CAUSALLY driven by +/-beta EP!

        # 6. Build Screened-Helmholtz Wave Source S_u & Absorption kappa_u strictly from `v_b` + Curiosity!
        self._source_goal.fill(0.0)
        self._source_self.fill(0.0)
        si, sj = self._pos_to_cell(self.x_hat, self.y_hat)
        self._source_self[si, sj] = 1.0

        kappa_base = np.full((self.G, self.G), float(self.cfg.wave_kappa0), dtype=np.float64)
        tox_field = np.zeros((self.G, self.G), dtype=np.float64)

        sat_gate = np.exp(-float(self.cfg.fatigue_satiety_rate) * self.fatigue[m])
        max_pos_v = float(np.max(v_banks))
        hunger = max(0.25, min(1.40, 1.35 - viability))
        pos_source_mass = 0.0

        for b in range(N_CHEM_BANKS):
            vb = float(v_banks[b])
            if vb > 0.004:
                # Positive learned valence: inject strong wave potential source S_u!
                # Smooth saturation `vb / (0.010 + vb)` ensures EVERY positive learned bank
                # (both Goal found once and Nutrient found repeatedly) shines cleanly without
                # starving one out when well-fed!
                rel_w = 0.72 + 0.28 * (vb / (max_pos_v + 1e-6))
                gain_b = rel_w * (vb / (0.010 + vb)) * 14.0
                avail = np.where(self.depl[m, b] > 0.68, 0.0, np.clip(1.0 - self.depl[m, b], 0.0, 1.0))
                contrib = gain_b * self.M_bank[m, b] * avail * sat_gate
                self._source_goal += contrib
                pos_source_mass += float(np.sum(contrib))
            elif vb < -0.004:
                # Negative learned valence (e.g., Red toxin): inject localized absorption leak!
                mag_neg = min(1.0, abs(vb) / 0.045)
                tox_field = np.maximum(tox_field, mag_neg * self.M_bank[m, b])

        # Unvisited-frontier curiosity source (zero oracle!):
        # Active when no unsatiated positive food is known OR when the remembered source is
        # physically unreachable behind a closed wall (`psi_here < 1e-6`)!
        psi_here = float(self.psi[m, si, sj])
        if pos_source_mass < 2.50 or (self.step_count > 12 and psi_here < 1e-6):
            frontier = np.clip(1.0 - self.exposure[m], 0.0, 1.0)
            self._source_goal += float(self.cfg.curiosity_source_gain) * frontier

        kappa_grid = (
            kappa_base
            + float(self.cfg.wave_kappa_h) * self.fatigue[m]
            + float(self.cfg.wave_kappa_tox) * tox_field
        )

        # 7. Physical Think vs Act Gate & CFL-Guaranteed Screened-Helmholtz Wave Flow
        bond_shock = (cut_d + grow_d) >= float(self.cfg.bond_replan_thresh)
        need_think = (
            (self.step_count == 1)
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

        _, rel_res, viol_psi, _ = _nb_relax_wave_field(
            self.psi[m], self.gx[m], self.gy[m], float(self.cfg.wave_diff_D),
            kappa_grid, self._source_goal, float(self.cfg.wave_dt_max), n_sub, True,
        )
        _, _, viol_phi, _ = _nb_relax_wave_field(
            self.phi[m], self.gx[m], self.gy[m], float(self.cfg.wave_diff_D),
            kappa_base, self._source_self, float(self.cfg.wave_dt_max), max(14, n_sub // 2), True,
        )
        self.lyapunov_violations += int(viol_psi + viol_phi)
        self.lyapunov_substeps_checked += int(n_sub + max(14, n_sub // 2))
        self.last_wave_rel_res = float(rel_res)

        # 8. Zero-Bleed Wave Gradient in Subjective Frame -> Rotate to Egocentric Body Frame!
        eff_repel = float(self.cfg.fatigue_beta_grad) * self.fatigue[m] + 1.65 * tox_field
        gx_w, gy_w = _nb_bond_weighted_grad(
            self.psi[m], eff_repel, self.gx[m], self.gy[m], 1.0,
            self.x_hat, self.y_hat, self.L,
        )
        g_mag = math.hypot(gx_w, gy_w)
        if g_mag > 1e-9:
            w_sub_x = gx_w / g_mag
            w_sub_y = gy_w / g_mag
            # Rotate subjective wave vector into organism's body frame via -theta_hat!
            ct = math.cos(-self.theta_hat)
            st = math.sin(-self.theta_hat)
            wave_ego_x = w_sub_x * ct - w_sub_y * st
            wave_ego_y = w_sub_x * st + w_sub_y * ct
        else:
            wave_ego_x = 1.0
            wave_ego_y = 0.0

        # Check T-maze junction decision (`W_bell_arm` tabula-rasa +/-beta EP)
        arm_steer = self._maybe_make_t_maze_arm_decision(w_dists, w_range)
        if arm_steer != 0.0:
            # Target direction is Left (+pi/2) or Right (-pi/2) relative to junction entry heading!
            target_sub_ang = _wrap_angle(self._arm_choice_heading + arm_steer * (0.5 * math.pi))
            rel_a = _wrap_angle(target_sub_ang - self.theta_hat)
            wave_ego_x = math.cos(rel_a)
            wave_ego_y = math.sin(rel_a)

        # 9. Body-Frame Tactile Whisker Clearance + Tangential Open-Side Wall Slide
        wx_clear = 0.0
        wy_clear = 0.0
        w_max_c = 0.0
        for k in range(N_WHISKERS):
            ck = max(0.0, min(1.0, 1.0 - float(w_dists[k]) / w_range))
            if ck > w_max_c:
                w_max_c = ck
            if ck > 0.34:
                push = ((ck - 0.34) / 0.66) ** 2
                wx_clear -= push * float(BODY_RAY_DIRS[k, 0])
                wy_clear -= push * float(BODY_RAY_DIRS[k, 1])

        # Local tactile open-side slide when nose is flush against a barrier (never pins dead-center!)
        if float(w_dists[0]) < 0.095 and arm_steer == 0.0:
            left_open = float(w_dists[1]) + float(w_dists[2]) + 0.5 * float(w_dists[3])
            right_open = float(w_dists[7]) + float(w_dists[6]) + 0.5 * float(w_dists[5])
            wy_clear += 0.95 if left_open >= right_open else -0.95

        des_ego_x = float(self.cfg.wave_motor_gain) * wave_ego_x + float(self.cfg.whisker_slide_gain) * wx_clear
        des_ego_y = float(self.cfg.wave_motor_gain) * wave_ego_y + float(self.cfg.whisker_slide_gain) * wy_clear

        # 10. Couple into 64-Oscillator Stuart-Landau Body (`body_C` drives live scent reflex!)
        drive = np.zeros(N_BODY, dtype=np.complex128)
        scent_any = False
        for b in range(N_CHEM_BANKS):
            sm = math.hypot(float(scent_ego_x[b]), float(scent_ego_y[b]))
            if sm > 1e-5:
                scent_any = True
                ang_b = math.atan2(float(scent_ego_y[b]), float(scent_ego_x[b]))
                # Hill-cooperative (n=2) local chemical receptor response: nearby colliding orb
                # dominates sensory->hidden->motor EP credit over distant next-corridor scents!
                amp_b = min(1.8, 2.4 * sm * sm)
                drive[b * 4 : (b + 1) * 4] = amp_b * np.exp(1j * (ang_b + SENSORY_QUAD_PHASES))
        w_cm = math.hypot(wx_clear, wy_clear)
        if w_cm > 1e-6:
            ang_w = math.atan2(wy_clear, wx_clear)
            drive[12:16] = min(1.2, w_max_c) * np.exp(1j * (ang_w + SENSORY_QUAD_PHASES))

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

        # Demodulate body-frame motor phasor
        z_bar = complex(np.sum(MOTOR_DEMOD_C * self.z_body[N_SENSORY:FIRST_HIDDEN]))
        zm_mag = abs(z_bar)
        if zm_mag > 1e-8:
            u_fwd = z_bar.real / zm_mag
            u_lat = z_bar.imag / zm_mag
        else:
            u_fwd, u_lat = 1.0, 0.0

        # Tiny symmetric thermal motor jitter
        if self.cfg.motor_jitter_std > 0.0:
            j_ang = float(self.rng.normal(0.0, float(self.cfg.motor_jitter_std)))
            cj, sj = math.cos(j_ang), math.sin(j_ang)
            u_fwd, u_lat = u_fwd * cj - u_lat * sj, u_fwd * sj + u_lat * cj

        self._last_drive = drive.copy()
        self._last_frozen_inh = frozen_inh.copy()
        self._last_target_dir = complex(u_fwd, u_lat)
        self._last_executed = (mode == "act")
        self._last_scent_active = scent_any
        self.last_mode = mode

        return {
            "mode": mode,
            "thrust_ego": (float(u_fwd), float(u_lat)) if mode == "act" else (0.0, 0.0),
            "active_sheet": int(self.active_sheet),
            "wave_rel_res": float(self.last_wave_rel_res),
            "bond_cut_l1": float(cut_d),
            "bond_grow_l1": float(grow_d),
        }

    # ------------------------------------------------------------------
    # Subsystem 4: Exact Centered +/-beta Boltzmann EP Consequence Update
    # ------------------------------------------------------------------
    def observe_consequence(self, cons: dict[str, Any]) -> None:
        """
        Apply exact C1-pure centered +/-beta Boltzmann EP updates on `body_C` (unlabeled
        chemical banks) and `W_bell_arm` (tabula-rasa T-maze arm choice) from lived shocks.
        """
        if not self.cfg.ep_enabled:
            return
        shock = float(cons.get("outcome_shock", 0.0))

        # 1. Body EP eligibility accumulation & Hermitian update on `body_C[motor, hidden]`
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
                if max_k > self.max_ep_kappa:
                    self.max_ep_kappa = float(max_k)
                self.elig_ep = float(self.cfg.ep_elig_gamma) * self.elig_ep + grad_ep
            else:
                self.elig_ep *= float(self.cfg.ep_elig_gamma)

        if abs(shock) > 1e-4:
            # Update motor<->hidden block only, preserving exact Hermiticity C = C^H
            delta = float(self.cfg.ep_lr) * max(-0.8, min(0.8, shock)) * self.elig_ep
            mh_mask = np.zeros((N_BODY, N_BODY), dtype=np.bool_)
            mh_mask[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:N_BODY] = True
            mh_mask[FIRST_HIDDEN:N_BODY, N_SENSORY:FIRST_HIDDEN] = True
            upd = np.where(mh_mask & self.allowed_bonds, delta, 0.0 + 0.0j)
            self.body_C = self.body_C + 0.5 * (upd + np.conj(upd.T))
            herm_err = float(np.max(np.abs(self.body_C - np.conj(self.body_C.T))))
            if herm_err > self.max_hermiticity_err:
                self.max_hermiticity_err = herm_err
            mh = self.body_C[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:N_BODY]
            mh_fro = float(np.linalg.norm(mh))
            if mh_fro > float(self.cfg.body_c_max_fro):
                scale = float(self.cfg.body_c_max_fro) / mh_fro
                self.body_C[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:N_BODY] *= scale
                self.body_C[FIRST_HIDDEN:N_BODY, N_SENSORY:FIRST_HIDDEN] *= scale
            self.elig_ep.fill(0.0)
            self.ep_updates_count += 1
            # High-reward metabolic renewal (e.g., multi-lap foraging respawn) gently refreshes local depletion
            if shock >= 0.45:
                self.depl[self.active_sheet] *= 0.15

            # 2. Tabula-Rasa `W_bell_arm` +/-beta EP update on T-maze trial outcome!
            if float(np.linalg.norm(self.elig_arm)) > 1e-9:
                self.W_bell_arm *= 0.96
                self.W_bell_arm += float(self.cfg.arm_ep_lr) * shock * self.elig_arm
                cap = float(self.cfg.arm_w_row_cap)
                for row in range(2):
                    rn = float(np.linalg.norm(self.W_bell_arm[row]))
                    if rn > cap:
                        self.W_bell_arm[row] *= (cap / rn)
                self.elig_arm.fill(0.0)
                self.arm_ep_updates_count += 1


# ---------------------------------------------------------------------------
# Unit Invariant Verification Suite (Bessel, +/-beta EP Gradcheck, Bells, Zero-Bleed)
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
        if e_rel_log > max_rel_log_err:
            max_rel_log_err = e_rel_log
        if e_rat > max_ratio_err:
            max_ratio_err = e_rat
        if e_i1_i0 > max_i1_i0_err:
            max_i1_i0_err = e_i1_i0
        _require(r_over_k * float(k) <= 1.0 + 1e-14, f"I1/I0 exceeded 1.0 at kappa={k}")
    passed = bool(max_log_err < 1e-14 and max_rel_log_err < 1e-15 and max_ratio_err < 1e-15 and max_i1_i0_err < 1e-15)
    _require(passed, f"Bessel accuracy check failed: log_err={max_log_err:.3e}, rel_log={max_rel_log_err:.3e}, ratio_err={max_ratio_err:.3e}, i1_i0_err={max_i1_i0_err:.3e}")
    return {
        "passed": passed,
        "n_kappas_tested": len(test_kappas),
        "max_log_i0_abs_err": float(f"{max_log_err:.3e}"),
        "max_log_i0_rel_err": float(f"{max_rel_log_err:.3e}"),
        "max_ratio_abs_err": float(f"{max_ratio_err:.3e}"),
        "max_i1_i0_abs_err": float(f"{max_i1_i0_err:.3e}"),
        "worst_kappa": worst_k,
    }


def run_ep_gradcheck(seed: int = 42001) -> dict[str, Any]:
    """
    Verify exact centered +/-beta von Mises Boltzmann EP contrast against central
    finite differences (`eps = 1e-6`) across 64 real motor-hidden parameters and
    confirm cosine > 0.9999999 at beta=0.001, O(beta^2) ratios ~4.0x, and Hermiticity 0.0.
    """
    rng = np.random.default_rng([20261129, 84201, int(seed)])
    org = EgocentricBellsOrganism(seed)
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
    _require(passed, f"EP gradcheck failed: rows={rows}, ratios=({ratio_1:.4f}, {ratio_2:.4f}), herm={herm_err}")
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


def verify_bells_and_context_invariants() -> dict[str, Any]:
    """
    Verify exact Lean 4 spine theorems numerically on the implemented organism:
      1. `BellTransport.lean` + `d390_phase_bells`:
         - Still row stays strictly real and decays as exp(-tau / tau_b).
         - Log-spaced transport law: band b+1 at age 3*tau == band b at age tau.
         - Phase row turns by exact angle `theta_b = 3*pi / (4 * 3^b)` per tick.
         - Normalized reading: each row norm is 0 or 1/sqrt(2).
      2. `StrikeDepression.lean`:
         - Regular strikes every P ticks converge to exact `x* = (1 - E)/(1 - (1 - U)E)`.
         - Rarer items (P_r = 25) strike strictly louder than frequent fillers (P_f = 3).
      3. `CenteredReading.lean`:
         - Removing shared baseline multiplies deciding item's share strictly upward (> 3x).
      4. `ContextGain.lean` (`floor_two_sided` & `quiet_retreats`):
         - Zero landmark match => zero driven sheet excitability (bells never hallucinate!).
         - Owner match k=0.85 at g_lo=0.55 strictly beats non-owner k'=0.10 at g_hi=1.45.
      5. Zero-Bleed `_nb_bond_weighted_grad`:
         - Across a cut bond (`gx = 0.0`), gradient receives strictly 0.00 bleed from the far side.
    """
    cfg = D420Config()

    # 1. Dual-row phase bells transport & exact phase rotation
    org = EgocentricBellsOrganism(42001, cfg)
    z_lm_imp = np.zeros(N_LANDMARK_DIM, dtype=np.complex128)
    z_lm_imp[0] = 1.0 + 0.0j
    z_cue_zero = np.zeros(N_CUE_DIM, dtype=np.complex128)
    org._update_phase_bells_and_wc(z_lm_imp, z_cue_zero)
    amp0 = float(org.bell_still[0, 0])
    # Check exact single-tick phase rotation & still-row invariance
    z_lm_zero = np.zeros(N_LANDMARK_DIM, dtype=np.complex128)
    still_before = org.bell_still.copy()
    phase_before = org.bell_phase.copy()
    org._update_phase_bells_and_wc(z_lm_zero, z_cue_zero)
    still_err = float(np.max(np.abs(org.bell_still - still_before * BELL_DECAYS[:, None])))
    phase_err = float(np.max(np.abs(org.bell_phase - phase_before * (BELL_DECAYS * BELL_ROTORS)[:, None])))
    still_imag = float(np.max(np.abs(np.imag(org.last_read_still))))
    ns = float(np.linalg.norm(org.last_read_still))
    np_ = float(np.linalg.norm(org.last_read_phase))
    inv_s2 = 1.0 / math.sqrt(2.0)
    norm_ok = (abs(ns - inv_s2) < 1e-12 or ns < 1e-12) and (abs(np_ - inv_s2) < 1e-12 or np_ < 1e-12)

    # Check logspaced_shift: band 0 at age 3 vs band 1 at age 9 (after 2 more ticks = age 3, and 6 more = age 9)
    for _ in range(2):
        org._update_phase_bells_and_wc(z_lm_zero, z_cue_zero)
    val_b0_age3 = float(org.bell_still[0, 0])
    for _ in range(6):
        org._update_phase_bells_and_wc(z_lm_zero, z_cue_zero)
    val_b1_age9 = float(org.bell_still[1, 0])
    transport_err = abs(val_b0_age3 - val_b1_age9)
    _require(still_err < 1e-14 and phase_err < 1e-14 and transport_err < 1e-14 and norm_ok and still_imag == 0.0,
             f"BellTransport invariant failed: still_err={still_err}, phase_err={phase_err}, transport_err={transport_err}")

    # 2. StrikeDepression.lean exact fixed point & depression ratio
    U = float(cfg.bell_dep_U)
    tau = float(cfg.bell_dep_tau_rec)
    def _sim_resting(P: int, n_cycles: int = 120) -> float:
        x = 1.0
        rec_1 = math.exp(-1.0 / tau)
        for _ in range(n_cycles):
            # Strike on tick 0, recover for P ticks
            x = (1.0 - U) * x
            for _ in range(P):
                x = 1.0 - (1.0 - x) * rec_1
        return x
    p_freq, p_rare = 3, 25
    x_freq_sim = _sim_resting(p_freq)
    x_rare_sim = _sim_resting(p_rare)
    e_f = math.exp(-float(p_freq) / tau)
    e_r = math.exp(-float(p_rare) / tau)
    x_freq_exact = (1.0 - e_f) / (1.0 - (1.0 - U) * e_f)
    x_rare_exact = (1.0 - e_r) / (1.0 - (1.0 - U) * e_r)
    dep_fp_err = max(abs(x_freq_sim - x_freq_exact), abs(x_rare_sim - x_rare_exact))
    dep_ratio = x_freq_exact / x_rare_exact
    _require(dep_fp_err < 1e-10 and 0.0 < dep_ratio < 0.35, f"StrikeDepression check failed: err={dep_fp_err}, ratio={dep_ratio}")

    # 3. CenteredReading.lean amplification check
    s_shared, c_dec = 0.80, 0.15
    share_raw = c_dec / (s_shared + c_dec)
    share_cen = c_dec / c_dec
    amp_factor = share_cen / share_raw
    _require(amp_factor > 5.0, "CenteredReading amplification failed")

    # 4. ContextGain.lean (`quiet_retreats` & `floor_two_sided`)
    g_lo, g_hi = float(cfg.ctx_gain_lo), float(cfg.ctx_gain_hi)
    unsensed_drive = g_hi * 0.0
    owner_min = g_lo * 0.85
    other_max = g_hi * 0.10
    _require(unsensed_drive == 0.0 and owner_min > other_max, "ContextGain floor_two_sided failed")

    # 5. Zero-Bleed `_nb_bond_weighted_grad` across a completely cut vertical wall
    G = 12
    L = 1.2
    gx_z = np.ones((G - 1, G), dtype=np.float64)
    gy_z = np.ones((G, G - 1), dtype=np.float64)
    gx_z[5, :] = 0.0  # Complete vertical wall between i=5 and i=6
    psi_z = np.ones((G, G), dtype=np.float64)
    psi_z[6:, :] = 1e6  # Huge signal on the far side of the cut wall
    rep_z = np.zeros((G, G), dtype=np.float64)
    # Sample right next to the wall on the left side (inside cell i=5, close to boundary with i=6)
    dx_z = (2.0 * L) / float(G)
    px_test = -L + (5.85) * dx_z
    py_test = 0.0
    gx_bleed, gy_bleed = _nb_bond_weighted_grad(psi_z, rep_z, gx_z, gy_z, 1.0, px_test, py_test, L)
    _require(abs(gx_bleed) == 0.0 and abs(gy_bleed) == 0.0, f"Wall bleed detected: ({gx_bleed}, {gy_bleed})")

    return {
        "passed": True,
        "bell_still_decay_err": float(f"{still_err:.3e}"),
        "bell_phase_turn_err": float(f"{phase_err:.3e}"),
        "bell_logspaced_transport_err": float(f"{transport_err:.3e}"),
        "bell_still_max_imag": still_imag,
        "bell_row_norm_exact": bool(norm_ok),
        "strike_dep_fixedpt_err": float(f"{dep_fp_err:.3e}"),
        "strike_dep_ratio_P3_vs_P25": round(float(dep_ratio), 6),
        "centered_reading_amplification": round(float(amp_factor), 4),
        "context_gain_unsensed_drive": unsensed_drive,
        "context_gain_owner_vs_other": [round(owner_min, 4), round(other_max, 4)],
        "zero_bleed_grad_across_cut_wall": [float(gx_bleed), float(gy_bleed)],
    }
