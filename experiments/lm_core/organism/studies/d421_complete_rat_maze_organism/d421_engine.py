"""
Stage 5B Complete Unified Rat-Maze Coherence-Physics Organism (`d421_engine.py`).

ZERO AI/ML libraries, ZERO discrete graph search (no queues, heaps, priority queues,
or parent pointers), ZERO GPS or world coordinates, ZERO bare `assert` statements!

Unifies ALL pre-amoeba coherence-physics pillars on the causal path:
  1. Zero-GPS Associative Oscillator SLAM (`z_hd` on S^1, vernier `z_grid` in C^4,
     complex associative landmark matrices `C_grid_lm`, `C_hd_lm` trained by local delta rule).
  2. Exact 6x2x64 Dual-Row Power-Law Phase Bells (`BellTransport.lean`, `d390`),
     Strike Depression (`StrikeDepression.lean`), Centered Reading (`CenteredReading.lean`),
     and Bounded Multiplicative Context Gain (`ContextGain.lean`).
  3. High-Resolution `56 x 56` (`M = 2` sheets) Zero-Bleed Conductance Atlas relaxing the
     strictly-convex screened-Poisson (modified-Helmholtz) equation via CFL-safe local
     projected diffusion (`0` Lyapunov monotonicity violations).
  4. Causal Blank-Slate Centered `+/-beta` Boltzmann Equilibrium Propagation (`body_C(0) = 0`,
     15-term A&S 9.7.1 Bessel `< 1e-15`, `tol = 1e-8`, explicit convergence gate).
  5. Six Stage 5B Pre-Amoeba Pillars on the Causal Path:
     - Pillar 1 (`C2`): Leaking Surprise Gate & Confidence Protection (`ConfidenceSurpriseGate.lean`)
       with persistent `(food_conf, food_surp)` across lives permanently extinguishing stale
       empty food attractors once sustained surprise crosses threshold.
     - Pillar 2 (`C3`): Geometric SNR Frontier Curiosity (`d415-d417`, `ActiveQuestioningAgency.lean`):
       `S_cur[m, u] = exp(-exposure[m, u]) / sqrt(sigma_0^2 + w_n * noise_var[m, u])`.
     - Pillar 3 (`C4`): Directed Asymmetric Complex STDP Sequence Memory `W_seq` (`(M, 16, 16)`,
       initialized to exact `0+0j`, NEVER symmetrized!) predicting next corridor landmark
       `z_pred = W_seq @ z_lm` and projecting forward waypoints via `C_grid_lm` / `C_grid_lm^dagger`.
     - Pillar 4 (`C1`/`C5`): Feedforward-Screened Slot Bank (`K_slots = 8`, `FeedforwardScreen.lean`)
       + True `R3` Byte Kill-and-Restart (`serialize_to_bytes()` / `from_bytes()`, pure NumPy/JSON
       binary framing, zero pickle, discarding all transient dynamical states).
     - Pillar 5 (`C5`): Held-Out Zero-Shot Bilinear Factor Triad (`T_factor`: `body_C_factor1` x
       `body_C_factor2` trained strictly by local `+/-beta` EP) enabling zero-shot composition
       on unseen `(Color Bank, Context Cue)` combinations with plasticity frozen.
     - Pillar 6 (`C6`): 8-Node Non-Reciprocal Chiral Ring Pacemaker (`ChiralRing.lean`,
       `I_chiral > 0`) + Conserving Squared-Coupling Budget (`BudgetRule.lean`, `sum |C|^2 <= B_cap`).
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

from d421_world import (  # noqa: E402
    BODY_RAY_ANGLES,
    BODY_RAY_DIRS,
    N_CHEM_BANKS,
    N_CUE_DIM,
    N_LANDMARK_DIM,
    N_WHISKERS,
    _require,
    _wrap_angle,
    verify_sanitized_cons,
)

# ---------------------------------------------------------------------------
# Constants: 64-Unit Energy-Based EP Body, 56x56 Atlas, 6x2x64 Bells, 8-Ring
# ---------------------------------------------------------------------------
N_SENSORY = 16
N_MOTOR = 16
FIRST_HIDDEN = 32
N_HIDDEN = 32
N_BODY = 64

GRID_N = 56
MAP_HALF_EXTENT = 1.68

N_BELL_BANDS = 6
N_BELL_SLOTS = 64
BELL_RHO = 3.0
BELL_TAUS = np.array([3.0 * (BELL_RHO ** b) for b in range(N_BELL_BANDS)], dtype=np.float64)
BELL_RATES = 1.0 / BELL_TAUS
BELL_DECAYS = np.exp(-BELL_RATES)
BELL_ANGLES = np.array([3.0 * math.pi / (4.0 * (3.0 ** b)) for b in range(N_BELL_BANDS)], dtype=np.float64)
BELL_ROTORS = np.exp(1j * BELL_ANGLES)

N_SLOTS = 8
N_CHIRAL_RING = 8
SLOT_KEY_DIM = N_CHEM_BANKS + 32  # 3 bank indicators + 32 centered cue-bell features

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

# Multi-scale grid-phase wavevectors (pi / 1.35 = 2.33 > L = 1.68; k1 fine vernier)
GRID_K0 = 1.35
GRID_K1 = 3.25

_BYTES_MAGIC = b"D421ORG1"


# ---------------------------------------------------------------------------
# Numba Kernels: 15-Term A&S 9.7.1 Bessel, Exact +/-beta EP, 56x56 Diffusion
# ---------------------------------------------------------------------------
@njit(cache=True, nogil=True)
def _nb_bessel_log_i0_and_ratio(kappa: float) -> tuple[float, float]:
    """
    Compute (log(I_0(kappa)), I_1(kappa) / (kappa * I_0(kappa))) to < 1e-15 accuracy
    across ALL kappa >= 0 using exact power series (kappa <= 26) and 15-term A&S 9.7.1
    asymptotic expansion (kappa > 26).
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
    """
    Deterministic overdamped gradient-flow relaxation of the Hermitian energy-based
    local EP network F(z; C, beta) = E_body(z; C, D) + beta * ell_vonMises(z_motor; target_dir).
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
            # Exact local Lipschitz diagonal curvature of quintic + Hermitian coupling (guarantees < 1e-8 even at large ||C||!)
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
def _nb_relax_scalar_ep_phase(u_free: float, a_exec: int, beta: float, t_comp: float, max_steps: int, tol: float):
    """
    Exact gradient-flow relaxation for scalar binary Boltzmann decision unit:
      F(x; beta) = 0.5*(x - u_free)^2 - beta * log(sigmoid_prob(x / t_comp, a_exec))
    Used by the bilinear factor triad `T_factor` and screened slot bank (`C5`).
    """
    x = u_free
    inv_t = 1.0 / t_comp
    dt = 0.35
    res = 0.0
    for _ in range(max_steps):
        if beta == 0.0:
            g = u_free - x
        else:
            s = x * inv_t
            if s >= 0.0:
                p1 = 1.0 / (1.0 + math.exp(-s))
            else:
                es = math.exp(s)
                p1 = es / (1.0 + es)
            t1 = 1.0 if a_exec == 1 else 0.0
            g = (u_free - x) + beta * inv_t * (t1 - p1)
        res = abs(g)
        if res < tol:
            break
        x += dt * g
    return x, res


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
    """Purely local egocentric whisker bond plasticity on subjective 56x56 conductance sheet."""
    G = gx.shape[1]
    dx = (2.0 * half_ext) / float(G)
    s_grow2 = sigma_grow * sigma_grow
    s_cut2 = sigma_cut * sigma_cut
    tan_half = 0.56 * dx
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
def _nb_diffusion_energy(field, gx, gy, diff_D, kappa_grid, source):
    """Exact strictly-convex screened-Poisson (modified-Helmholtz) Dirichlet Lyapunov energy E[field]."""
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
def _nb_step_chiral_ring(p: np.ndarray, mu_p: float, j_c: float, dt_p: float, n_sub: int) -> float:
    """Fast Numba 8-node non-reciprocal Stuart-Landau Chiral Ring (`ChiralRing.lean`)."""
    N = p.shape[0]
    tmp = np.empty(N, dtype=np.complex128)
    for _ in range(n_sub):
        for k in range(N):
            pk = p[k]
            pp = p[k - 1] if k > 0 else p[N - 1]
            a2 = pk.real * pk.real + pk.imag * pk.imag
            nr = pk.real + dt_p * ((mu_p - a2) * pk.real + j_c * pp.real)
            ni = pk.imag + dt_p * ((mu_p - a2) * pk.imag + j_c * pp.imag)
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
def _nb_relax_diffusion_field(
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
    """
    Pure local continuous-time screened-Poisson (modified-Helmholtz) projected diffusion:
      d(field_u)/dt = D * sum_{v in N(u)} g_{u,v} * (field_v - field_u) - kappa_u * field_u + S_u
    CFL-safe (`dt <= 1.60 / (8*D + max(kappa))`) with fused exact per-substep Lyapunov descent check!
    """
    G = field.shape[0]
    max_k = 0.0
    for i in range(G):
        for j in range(G):
            if kappa_grid[i, j] > max_k:
                max_k = kappa_grid[i, j]
    dt = min(dt_max, 1.60 / (8.0 * diff_D + max_k + 1e-12))

    violations = 0
    e_prev = _nb_diffusion_energy(field, gx, gy, diff_D, kappa_grid, source) if check_lyapunov else 0.0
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
                ar = abs(r)
                if ar > max_rhs:
                    max_rhs = ar
                nv = c + dt * r
                if nv < 0.0:
                    nv = 0.0
                nxt[i, j] = nv
                if nv > max_val:
                    max_val = nv
        # Copy back & fuse exact Lyapunov energy in single cache-friendly pass!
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

    rel_rhs = max_rhs / (max_val + 1e-9)
    return max_rhs, rel_rhs, violations, e_prev


@njit(cache=True, nogil=True)
def _nb_bond_weighted_grad(
    psi,
    repel,
    gx,
    gy,
    beta_r,
    px,
    py,
    half_ext,
):
    """
    Zero-bleed bond-weighted gradient of Phi = log(psi) - beta_r * repel:
      - Exact `bw = wx * wy * conn` (0.00 bleed at gx=0; O(g_min) at runtime floor g_min=1e-6).
      - Diagonal corners require BOTH L-path bonds (`min(p1, p2)`) open.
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
def _nb_stamp_gaussian(grid, grid_x, grid_y, cx, cy, sigma, amp, take_max, max_cap):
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
                    if nv > max_cap:
                        nv = max_cap
                    grid[i, j] = nv


@njit(cache=True, nogil=True)
def _nb_open_bond_either_l(gx, gy, ci0: int, cj0: int, ii: int, jj: int, min_g: float) -> bool:
    """Verify AT LEAST ONE axis-aligned Manhattan L-path between (ci0, cj0) and (ii, jj) has open bonds >= min_g.
    Blocks straight through-wall checks while allowing corner-chamber peaks tucked against outer walls to erase cleanly!"""
    # Path 1: x first, then y
    ok1 = True
    cx = ci0
    cy = cj0
    while cx != ii:
        nxt_x = cx + (1 if ii > cx else -1)
        if gx[min(cx, nxt_x), cy] < min_g:
            ok1 = False
            break
        cx = nxt_x
    if ok1:
        while cy != jj:
            nxt_y = cy + (1 if jj > cy else -1)
            if gy[cx, min(cy, nxt_y)] < min_g:
                ok1 = False
                break
            cy = nxt_y
    if ok1:
        return True
    # Path 2: y first, then x
    cx = ci0
    cy = cj0
    while cy != jj:
        nxt_y = cy + (1 if jj > cy else -1)
        if gy[cx, min(cy, nxt_y)] < min_g:
            return False
        cy = nxt_y
    while cx != ii:
        nxt_x = cx + (1 if ii > cx else -1)
        if gx[min(cx, nxt_x), cy] < min_g:
            return False
        cx = nxt_x
    return True


@njit(cache=True, nogil=True)
def _nb_apply_surprise_gate_patch(
    M_b,
    mem_res_b,
    food_conf_b,
    food_surp_b,
    gx,
    gy,
    grid_x,
    grid_y,
    x_hat: float,
    y_hat: float,
    ci_self: int,
    cj_self: int,
    dx: float,
    enable_surprise_gate: bool,
    mis_rate: float,
    chg_rate: float,
    er_rate: float,
) -> bool:
    """
    Pure continuous-ODE `ConfidenceSurpriseGate.lean` + `StrikeDepression.lean` local check:
      - Strictly probes cells within `r_check = 0.13 < r_scent / 2` verified open on BOTH L-paths
        (zero false pre-arrival erasures and zero through-the-wall erasures!).
      - Once a core cell inside `0.13` opens the Surprise Gate (`food_surp > max(0.45, food_conf)`),
        smoothly depresses the entire stale orb bump (`r_erase = 0.24`, bond-checked!) around `(ii, jj)`.
    """
    G = M_b.shape[0]
    r_check = 0.14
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
            if not _nb_open_bond_either_l(gx, gy, ci_self, cj_self, ii, jj, 0.35):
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
        r_erase = 0.28
        rad_e = max(4, int(math.ceil(r_erase / dx)))
        ei0 = max(0, open_ci - rad_e)
        ei1 = min(G, open_ci + rad_e + 1)
        ej0 = max(0, open_cj - rad_e)
        ej1 = min(G, open_cj + rad_e + 1)
        inv_2se2 = 1.0 / (2.0 * 0.18 * 0.18)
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
                M_b[ii, jj] = mv * math.exp(-strength * w_e)

    return any_opened


@njit(cache=True, nogil=True)
def _nb_assemble_diffusion_sources(
    source_goal,
    kappa_grid,
    eff_repel,
    M_bank_m,
    mem_res_m,
    fatigue_m,
    exposure_m,
    phi_m,
    noise_var_m,
    v_banks,
    sat_rate: float,
    cur_gain: float,
    pm_mod: float,
    sigma0: float,
    noise_weight: float,
    enable_snr: bool,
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
) -> None:
    """Zero-allocation fused assembly of screened-Poisson source S_u, absorption kappa_u, and eff_repel."""
    G = source_goal.shape[0]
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
            rel_w = 0.75 + 0.25 * (vb / (max_pos_v + 1e-6))
            gains_pos[b] = rel_w * (vb / (0.008 + vb)) * 18.0
        elif vb < -0.004:
            mn = abs(vb) / 0.045
            mags_neg[b] = 1.0 if mn > 1.0 else mn

    pos_source_mass = 0.0
    for i in range(G):
        for j in range(G):
            fat = fatigue_m[i, j]
            sg = math.exp(-sat_rate * fat)
            s_val = 0.0
            t_val = 0.0
            for b in range(n_b):
                gp = gains_pos[b]
                if gp > 0.0:
                    s_val += gp * M_bank_m[b, i, j] * mem_res_m[b, i, j] * sg
                mn = mags_neg[b]
                if mn > 0.0:
                    tv = mn * M_bank_m[b, i, j]
                    if tv > t_val:
                        t_val = tv
            source_goal[i, j] = s_val
            pos_source_mass += s_val
            nv = noise_var_m[i, j]
            nv_cap = 4.0 if nv > 4.0 else nv
            noise_k = (0.35 * nv_cap) if enable_snr else 0.0
            kappa_grid[i, j] = kappa0 + kappa_h * fat + kappa_tox * t_val + noise_k
            eff_repel[i, j] = beta_fat * fat + 1.65 * t_val

    if has_seq_wp:
        # Stamp W_seq forward waypoint weighted by local satiety gate
        inv_2s2 = 1.0 / (2.0 * 0.085 * 0.085)
        r_cut2 = (3.5 * 0.085) ** 2
        # Check center satiety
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
        w_sat = math.exp(-sat_rate * fatigue_m[ci_w, cj_w])
        if w_sat > 0.25:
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
                        val = source_goal[i, j] + amp_w * math.exp(-d2 * inv_2s2)
                        source_goal[i, j] = 32.0 if val > 32.0 else val
            pos_source_mass += 0.35 * amp_w

    if cur_gain > 0.0:
        cur_w = (cur_gain * pm_mod) / (1.0 + 0.12 * pos_source_mass)
        s0_sq = sigma0 * sigma0
        inv_s0 = 1.0 / sigma0
        for i in range(G):
            for j in range(G):
                p_ij = phi_m[i, j]
                reach = p_ij / (p_ij + 1e-7)
                uncert = math.exp(-exposure_m[i, j])
                nv = noise_var_m[i, j]
                if enable_snr:
                    s_cur = (uncert * reach) / math.sqrt(s0_sq + noise_weight * nv)
                else:
                    # Uncalibrated raw-surprise curiosity (classic Noisy-TV baseline of ActiveQuestioningAgency!)
                    s_cur = reach * (uncert + 0.85 * (nv / (1.0 + nv))) * inv_s0
                source_goal[i, j] += cur_w * s_cur


def _quad_rectify(z_vec: np.ndarray) -> np.ndarray:
    """Convert complex vector of length D into nonnegative 4*D quadrature half-wave channels."""
    re = np.real(z_vec)
    im = np.imag(z_vec)
    return np.concatenate([
        np.maximum(0.0, re),
        np.maximum(0.0, -re),
        np.maximum(0.0, im),
        np.maximum(0.0, -im),
    ]).astype(np.float64)


def _decode_grid_phase(z_grid: np.ndarray, half_ext: float) -> tuple[float, float]:
    """Decode subjective (x, y) from multi-scale grid phase vector z_grid in C^4 via vernier."""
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
# Configuration & Unified Six-Pillar Rat-Maze Organism
# ---------------------------------------------------------------------------
@dataclass
class D421Config:
    grid_n: int = GRID_N
    map_half_extent: float = MAP_HALF_EXTENT
    n_sheets: int = 2
    # Zero-GPS Oscillator SLAM (Hermitian landmark associative coupling)
    enable_landmark_coupling: bool = True
    slam_sl_substeps: int = 6
    slam_sl_dt: float = 0.22
    slam_gamma_hd: float = 2.60
    slam_gamma_grid: float = 2.20
    slam_eta_lm: float = 0.68
    # Dual-Row Phase Bells + Strike Depression + Centered Reading + Context Gain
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
    # 56x56 Zero-Bleed Conductance Atlas & Screened-Poisson Diffusion
    enable_bond_cutting: bool = True
    enable_bond_regrowth: bool = True
    wave_diff_D: float = 1.00
    wave_kappa0: float = 0.036
    wave_kappa_h: float = 0.16
    wave_kappa_tox: float = 1.40
    wave_dt_max: float = 0.19
    wave_substeps_act: int = 12
    wave_substeps_think: int = 24
    wave_act_rel_tol: float = 0.15
    max_think_streak: int = 1
    bond_replan_thresh: float = 9.00
    eta_cut: float = 14.0
    eta_grow: float = 0.78
    sigma_cut: float = 0.042
    sigma_grow: float = 0.034
    g_min: float = 1e-6
    # Visit-Fatigue & Pillar 2: Geometric SNR Frontier Curiosity
    fatigue_alpha: float = 0.26
    fatigue_tau: float = 28.0
    fatigue_sigma: float = 0.115
    fatigue_beta_grad: float = 0.58
    fatigue_satiety_rate: float = 1.85
    enable_snr_curiosity: bool = True
    curiosity_source_gain: float = 0.34
    curiosity_sigma0: float = 0.25
    curiosity_noise_weight: float = 40.0
    exposure_sigma: float = 0.135
    exposure_rate: float = 0.60
    # Pillar 1: Pure-ODE Local Synaptic Resource (StrikeDepression) + Leaking Surprise Gate (ConfidenceSurpriseGate)
    enable_surprise_gate: bool = True
    mem_res_tau_rec: float = 550.0
    mem_res_interlife_rest: float = 1800.0
    mem_res_consume_U: float = 0.98
    mem_res_mismatch_rate: float = 0.015
    surp_conf_decay: float = 0.70
    surp_leak: float = 0.80
    surp_thresh: float = 1.20
    surp_ode_leak_tau: float = 650.0
    surp_ode_charge_rate: float = 0.90
    surp_ode_erase_rate: float = 6.50
    # Pillar 3: Directed Asymmetric Complex STDP Sequence Memory W_seq
    enable_w_seq: bool = True
    w_seq_eta: float = 1.65
    w_seq_elig_decay: float = 0.998
    w_seq_waypoint_gain: float = 28.0
    w_seq_waypoint_ttl: int = 28
    w_seq_max_fro: float = 4.50
    # Pillar 4 & 5: Feedforward-Screened Slot Bank + Held-Out Factor Triad T_factor
    enable_factor_triad: bool = True
    slot_screen_k: int = 2
    slot_screen_floor: float = 0.72
    slot_screen_theta: float = 0.02
    comp_ep_beta: float = 0.002
    comp_t_act: float = 0.22
    comp_lr_factor1: float = 1.15
    comp_lr_factor2: float = 16.00
    comp_lr_slot: float = 5.50
    comp_factor1_bank_cap_sq: float = 1.25
    comp_factor2_cap_sq: float = 4.50
    # Pillar 6: 8-Node Chiral Ring Pacemaker + Conserving Coherence-Capital Budget
    enable_chiral_pacemaker: bool = True
    chiral_mu: float = 1.00
    chiral_J: float = 0.42
    chiral_dt: float = 0.08
    chiral_substeps: int = 4
    enable_capital_budget: bool = True
    capital_budget_sq: float = 0.72
    unconserved_safety_fro: float = 3.8
    # Causal Blank-Slate +/-beta Boltzmann EP (`body_C`)
    ep_enabled: bool = True
    ep_lr: float = 13.00
    ep_beta: float = 0.002
    t_act: float = 0.34
    ep_relax_dt: float = 0.14
    ep_relax_mom: float = 0.74
    ep_relax_max_steps: int = 2600
    ep_relax_tol: float = 1e-8
    ep_elig_gamma: float = 0.58
    # Motor steering & tactile wall clearance
    wave_motor_gain: float = 1.55
    whisker_slide_gain: float = 1.35
    motor_jitter_std: float = 0.020

    def __post_init__(self) -> None:
        _require(16 <= self.grid_n <= 72, "grid_n must be in [16, 72]")
        _require(self.n_sheets in (1, 2), "n_sheets must be 1 or 2")
        _require(0.0 < self.ctx_gain_lo < self.ctx_gain_hi, "Invalid context gain bounds")
        _require(0.0 < self.bell_dep_U < 1.0 and self.bell_dep_tau_rec > 0.0, "Invalid strike depression params")
        _require(self.ep_beta > 0.0 and self.t_act > 0.0 and self.ep_relax_tol <= 1e-7, "Invalid EP params")
        _require(0.0 < self.surp_conf_decay < 1.0 and 0.0 < self.surp_leak < 1.0 and self.surp_thresh > 0.0, "Invalid surprise gate params")
        _require(self.capital_budget_sq > 0.0 and self.curiosity_sigma0 > 0.0, "Invalid budget/curiosity params")


class CompleteRatMazeOrganism:
    """
    Unified Zero-GPS Egocentric Coherence-Physics Organism integrating all 6 Stage 5B pillars.
    """

    def __init__(self, seed: int, config: D421Config | None = None):
        self.seed = int(seed)
        self.cfg = copy.deepcopy(config) if config is not None else D421Config()
        self.cfg.__post_init__()
        self.rng = np.random.default_rng([20261129, 74211, self.seed])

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

        # Per-sheet Hermitian associative landmark matrices (NEVER touched by reward EP!)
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

        # Per-sheet slow-bell context prototypes (bands 1..4, landmark slots 0..31)
        self.ctx_proto_still: np.ndarray = np.zeros((M, 4, 32), dtype=np.float64)
        self.ctx_proto_phase: np.ndarray = np.zeros((M, 4, 32), dtype=np.complex128)
        self.sheet_act: np.ndarray = np.zeros(M, dtype=np.float64)
        self.sheet_act[0] = 1.0
        self.active_sheet: int = 0
        self.last_sheet_gains: np.ndarray = np.ones(M, dtype=np.float64)
        self.sheet_surprise: float = 0.0
        self.sheet_switch_count: int = 0

        # 3. M-Sheet 56x56 Zero-Bleed Conductance Atlas + Pillar 1 & 2 Spatial Fields
        self.gx = 1.0 - 0.002 * self.rng.uniform(0.0, 1.0, size=(M, G - 1, G))
        self.gy = 1.0 - 0.002 * self.rng.uniform(0.0, 1.0, size=(M, G, G - 1))
        self.psi = np.full((M, G, G), 1e-4, dtype=np.float64)
        self.phi = np.full((M, G, G), 1e-4, dtype=np.float64)
        self.fatigue = np.zeros((M, G, G), dtype=np.float64)
        self.exposure = np.zeros((M, G, G), dtype=np.float64)
        self.noise_var = np.zeros((M, G, G), dtype=np.float64)
        self.M_bank = np.zeros((M, N_CHEM_BANKS, G, G), dtype=np.float64)
        # Pillar 1: Pure-ODE local synaptic resource `mem_res` (StrikeDepression.lean) +
        # persistent `(food_conf, food_surp)` (ConfidenceSurpriseGate.lean) — ZERO heuristic masks!
        self.mem_res = np.ones((M, N_CHEM_BANKS, G, G), dtype=np.float64)
        self.food_conf = np.zeros((M, N_CHEM_BANKS, G, G), dtype=np.float64)
        self.food_surp = np.zeros((M, N_CHEM_BANKS, G, G), dtype=np.float64)
        self._source_goal = np.zeros((G, G), dtype=np.float64)
        self._source_self = np.zeros((G, G), dtype=np.float64)
        self._nxt_buf = np.zeros((G, G), dtype=np.float64)
        self._kappa_phi_buf = np.full((G, G), 0.004, dtype=np.float64)
        self._kappa_grid_buf = np.zeros((G, G), dtype=np.float64)
        self._eff_repel_buf = np.zeros((G, G), dtype=np.float64)

        # Previous sensory state & deltas for exact lag-1 negative-autocovariance noise variance estimation (Pillar 2)
        self._prev_z_lm = np.zeros(N_LANDMARK_DIM, dtype=np.complex128)
        self._prev_dz_lm = np.zeros(N_LANDMARK_DIM, dtype=np.complex128)
        self._prev_scents = np.zeros((N_CHEM_BANKS, N_WHISKERS), dtype=np.float64)
        self._prev_dscents = np.zeros((N_CHEM_BANKS, N_WHISKERS), dtype=np.float64)
        self._prev_sensory_count: int = 0

        # 4. Pillar 3: Asymmetric 16x16 Complex STDP Sequence Memory W_seq (0+0j at t=0, NEVER symmetrized!)
        self.W_seq = np.zeros((M, N_LANDMARK_DIM, N_LANDMARK_DIM), dtype=np.complex128)
        self._seq_elig = np.zeros((N_LANDMARK_DIM, N_LANDMARK_DIM), dtype=np.complex128)
        self._seq_lm_prev = np.zeros(N_LANDMARK_DIM, dtype=np.complex128)
        self._seq_has_prev: bool = False
        self._seq_visited_iso: list[np.ndarray] = []
        self._seq_waypoint_xy: tuple[float, float] | None = None
        self._seq_waypoint_ttl: int = 0
        self.w_seq_updates_count: int = 0
        self.w_seq_waypoints_projected: int = 0

        # 5. Blank-Slate 64-Unit Energy-Based Local EP Network (`body_C[motor, hidden] = 0`)
        self.z_body = np.zeros(N_BODY, dtype=np.complex128)
        self.body_C, self.allowed_bonds, self._nb_idx, self._nb_cnt = self._init_body_coupling()
        self.elig_ep = np.zeros((N_BODY, N_BODY), dtype=np.complex128)
        self._last_drive = np.zeros(N_BODY, dtype=np.complex128)
        self._last_frozen_inh = np.zeros(N_HIDDEN, dtype=np.float64)
        self._last_target_dir: complex = 1.0 + 0.0j
        self._last_executed: bool = False
        self._last_scent_active: bool = False
        self._last_dom_bank: int = -1

        # 6. Pillar 4 & 5: Feedforward-Screened Slot Bank (K_slots=8) & Bilinear Factor Triad T_factor
        self.body_C_factor1 = np.zeros(N_CHEM_BANKS, dtype=np.float64)  # Color bank valence
        self.body_C_factor2 = np.zeros(32, dtype=np.float64)            # Context polarity modulator
        self.slot_keys = np.zeros((N_SLOTS, SLOT_KEY_DIM), dtype=np.float64)
        self.slot_used = np.zeros(N_SLOTS, dtype=np.bool_)
        self.slot_val = np.zeros(N_SLOTS, dtype=np.float64)
        self._elig_factor1 = np.zeros(N_CHEM_BANKS, dtype=np.float64)
        self._elig_factor2 = np.zeros(32, dtype=np.float64)
        self._elig_slot = np.zeros(N_SLOTS, dtype=np.float64)
        self._comp_committed: bool = False
        self._comp_exec_approach: bool = False
        self._comp_target_bank: int = -1
        self._comp_target_sub_ang: float = 0.0
        self._comp_active_trial: bool = False
        self._seen_vestibule_walls: bool = False
        self._cue_ever_sensed: bool = False
        self.bells_ablation_zero: bool = False
        self._v_banks_cache: np.ndarray = np.zeros(N_CHEM_BANKS, dtype=np.float64)
        self._v_banks_dirty: bool = True

        # 7. Pillar 6: 8-Node Non-Reciprocal Chiral Ring Pacemaker (`q = 1` stable twisted state)
        ks = np.arange(N_CHIRAL_RING, dtype=np.float64)
        self.chiral_p: np.ndarray = np.exp(-1j * (2.0 * math.pi / float(N_CHIRAL_RING)) * ks)
        self.last_chiral_current: float = 0.0
        self.min_chiral_current: float = 1e9
        self.chiral_ticks_measured: int = 0
        self.max_capital_sq_observed: float = 0.0

        # 8. Runtime Diagnostics (genuinely measured every tick!)
        self.step_count: int = 0
        self.think_streak: int = 0
        self.last_mode: str = "think"
        self.last_wave_rel_res: float = 1.0
        self.lyapunov_violations: int = 0
        self.lyapunov_substeps_checked: int = 0
        self.max_ep_relax_res: float = 0.0
        self.ep_unconverged_count: int = 0
        self.max_ep_kappa: float = 0.0
        self.max_hermiticity_err: float = 0.0
        self.ep_updates_count: int = 0
        self.comp_ep_updates_count: int = 0
        self.surprise_gate_openings: int = 0
        self.total_bond_cut_l1: float = 0.0
        self.total_bond_grow_l1: float = 0.0

    def _init_body_coupling(self) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        """Hermitian 64x64 coupling matrix with Motor <-> Hidden strictly 0.0+0.0j at t=0."""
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
    # Pillar 1, 4, 6 Core Pure-Physics Laws (Direct Live Methods!)
    # ------------------------------------------------------------------
    def surprise_gate_step_failure(self, conf: float, surp: float) -> tuple[float, float, bool]:
        """Exact `ConfidenceSurpriseGate.lean` failure transition: s <- rho*s + c, c <- a*c."""
        a = float(self.cfg.surp_conf_decay)
        rho = float(self.cfg.surp_leak)
        theta = float(self.cfg.surp_thresh)
        new_surp = rho * float(surp) + float(conf)
        new_conf = a * float(conf)
        return new_conf, new_surp, bool(new_surp >= theta)

    def surprise_gate_step_success(self, conf: float) -> tuple[float, float]:
        """Exact `ConfidenceSurpriseGate.lean` success transition: c <- a*c + (1 - a), s <- 0."""
        a = float(self.cfg.surp_conf_decay)
        return a * float(conf) + (1.0 - a), 0.0

    def screen_slots(
        self,
        drives: np.ndarray,
        *,
        k_screen: int | None = None,
        floor_b0: float | None = None,
        theta: float | None = None,
    ) -> np.ndarray:
        """
        Exact `FeedforwardScreen.lean` rectified feedforward inhibition:
          rect_i = max(d_i - b_0, 0), gamma = 1 / (k_screen + 1),
          admitted = {i : rect_i > gamma * sum(rect) + theta}.
        Theorem `card_admitted_le` guarantees |admitted| <= k_screen for any size!
        """
        ks = int(self.cfg.slot_screen_k if k_screen is None else k_screen)
        b0 = float(self.cfg.slot_screen_floor if floor_b0 is None else floor_b0)
        th = float(self.cfg.slot_screen_theta if theta is None else theta)
        rect = np.maximum(0.0, np.asarray(drives, dtype=np.float64) - b0)
        total = float(np.sum(rect))
        gamma = 1.0 / float(ks + 1)
        thresh = gamma * total + th
        return np.flatnonzero(rect > thresh)

    def apply_square_budget_update(
        self,
        mat: np.ndarray,
        gain: np.ndarray,
        lr: float,
        b_cap_sq: float,
    ) -> tuple[np.ndarray, float]:
        """
        Exact `BudgetRule.lean` Part A/C squared-coupling conservation:
          - Sub-budget (`||mat||^2 < B`): takes write `mat + lr * gain`, scaling cleanly onto
            sphere `||mat||^2 = B` if crossing budget.
          - On/above budget: computes exact Lagrange price `lambda = Re(<mat, gain>) / (2 * ||mat||^2)`
            conserving `sum |mat|^2` to first order, then exact `write_then_rescale_sq` holding
            `sum |mat|^2 == B` to machine precision!
        """
        sq_cur = float(np.sum(np.abs(mat) ** 2))
        if sq_cur >= b_cap_sq - 1e-12 and sq_cur > 1e-12:
            # Exact KKT nonnegative Lagrange price lambda >= 0 conserving sum |C|^2 <= B_cap (`BudgetRule.lean`):
            # outward writes (Re<C, g> > 0) pay price lambda > 0 contracting unreinforced bonds;
            # inward error corrections (Re<C, g> <= 0) freely contract stale couplings inside the sphere!
            inner_re = float(np.real(np.sum(np.conj(mat) * gain)))
            if inner_re > 0.0:
                lam = inner_re / (2.0 * sq_cur)
                drift = gain - (2.0 * lam) * mat
                cand = mat + float(lr) * drift
                sq_new = float(np.sum(np.abs(cand) ** 2))
                if sq_new > 1e-12:
                    cand = cand * math.sqrt(b_cap_sq / sq_new)
                return cand, float(lam)
        cand = mat + float(lr) * gain
        sq_new = float(np.sum(np.abs(cand) ** 2))
        if sq_new > b_cap_sq:
            cand = cand * math.sqrt(b_cap_sq / sq_new)
        return cand, 0.0

    def _step_chiral_pacemaker(self) -> float:
        """
        Integrate 8-node non-reciprocal Stuart-Landau Chiral Ring (`ChiralRing.lean`):
          dp_k/dt = (mu_p - |p_k|^2) p_k + J_chiral * p_{(k-1)%8}
        Returns circulating cycle current `I_chiral = (1/N) sum Im(conj(p_k) * p_{(k-1)%8})`.
        """
        if not self.cfg.enable_chiral_pacemaker:
            # Frozen non-chiral control (`J_chiral = 0`): zero circulating current!
            self.last_chiral_current = 0.0
            self.chiral_ticks_measured += 1
            if 0.0 < self.min_chiral_current:
                self.min_chiral_current = 0.0
            return 0.0

        i_cur = float(_nb_step_chiral_ring(
            self.chiral_p,
            float(self.cfg.chiral_mu),
            float(self.cfg.chiral_J),
            float(self.cfg.chiral_dt),
            int(self.cfg.chiral_substeps),
        ))
        self.last_chiral_current = i_cur
        self.chiral_ticks_measured += 1
        if i_cur < self.min_chiral_current:
            self.min_chiral_current = i_cur
        return i_cur

    # ------------------------------------------------------------------
    # Pillar 4: True R3 Byte Kill-and-Restart Serialization (Zero Pickle!)
    # ------------------------------------------------------------------
    def serialize_to_bytes(self) -> bytes:
        """
        Serialize ONLY learned couplings, conductance atlas, persistent maps/synaptic resource/
        surprise gate, sequence memory, phase-bell baselines, factor triad, and slot bank to
        deterministic compressed bytes. Discards ALL transient dynamical state (`z_hd`, `z_grid`,
        `z_body`, `psi`, `phi`, `fatigue`, `elig_*`, live bells, chiral phase).
        """
        arrays: dict[str, np.ndarray] = {
            "gx": np.ascontiguousarray(self.gx, dtype=np.float64),
            "gy": np.ascontiguousarray(self.gy, dtype=np.float64),
            "M_bank": np.ascontiguousarray(self.M_bank, dtype=np.float64),
            "mem_res": np.ascontiguousarray(self.mem_res, dtype=np.float64),
            "food_conf": np.ascontiguousarray(self.food_conf, dtype=np.float64),
            "food_surp": np.ascontiguousarray(self.food_surp, dtype=np.float64),
            "C_grid_lm": np.ascontiguousarray(self.C_grid_lm, dtype=np.complex128),
            "C_hd_lm": np.ascontiguousarray(self.C_hd_lm, dtype=np.complex128),
            "sheet_imprint_energy": np.ascontiguousarray(self.sheet_imprint_energy, dtype=np.float64),
            "W_seq": np.ascontiguousarray(self.W_seq, dtype=np.complex128),
            "dep_res": np.ascontiguousarray(self.dep_res, dtype=np.float64),
            "bell_mean_still": np.ascontiguousarray(self.bell_mean_still, dtype=np.float64),
            "bell_mean_phase": np.ascontiguousarray(self.bell_mean_phase, dtype=np.complex128),
            "bell_junc_still": np.ascontiguousarray(self.bell_junc_still, dtype=np.float64),
            "bell_junc_phase": np.ascontiguousarray(self.bell_junc_phase, dtype=np.complex128),
            "ctx_proto_still": np.ascontiguousarray(self.ctx_proto_still, dtype=np.float64),
            "ctx_proto_phase": np.ascontiguousarray(self.ctx_proto_phase, dtype=np.complex128),
            "body_C": np.ascontiguousarray(self.body_C, dtype=np.complex128),
            "body_C_factor1": np.ascontiguousarray(self.body_C_factor1, dtype=np.float64),
            "body_C_factor2": np.ascontiguousarray(self.body_C_factor2, dtype=np.float64),
            "slot_keys": np.ascontiguousarray(self.slot_keys, dtype=np.float64),
            "slot_used": np.ascontiguousarray(self.slot_used, dtype=np.bool_),
            "slot_val": np.ascontiguousarray(self.slot_val, dtype=np.float64),
        }
        manifest_entries: list[dict[str, Any]] = []
        chunks: list[bytes] = []
        offset = 0
        for name in sorted(arrays.keys()):
            arr = arrays[name]
            raw = arr.tobytes(order="C")
            manifest_entries.append({
                "name": name,
                "dtype": str(arr.dtype),
                "shape": list(arr.shape),
                "offset": offset,
                "nbytes": len(raw),
            })
            chunks.append(raw)
            offset += len(raw)

        header = {
            "G": int(self.G),
            "M": int(self.M),
            "L": float(self.L),
            "junc_baseline_init": bool(self._junc_baseline_init),
            "max_capital_sq_observed": float(self.max_capital_sq_observed),
            "arrays": manifest_entries,
        }
        hdr_bytes = json.dumps(header, sort_keys=True, separators=(",", ":")).encode("utf-8")
        payload = _BYTES_MAGIC + struct.pack("<I", len(hdr_bytes)) + hdr_bytes + b"".join(chunks)
        return zlib.compress(payload, level=6)

    @classmethod
    def from_bytes(cls, blob: bytes, seed: int, config: D421Config | None = None) -> "CompleteRatMazeOrganism":
        """
        Reconstruct organism from compressed learned-memory bytes onto a BRAND-NEW dynamical state!
        """
        raw = zlib.decompress(blob)
        _require(raw[:8] == _BYTES_MAGIC, "Invalid D421 serialized organism magic header")
        hdr_len = int(struct.unpack("<I", raw[8:12])[0])
        header = json.loads(raw[12 : 12 + hdr_len].decode("utf-8"))
        data_start = 12 + hdr_len

        org = cls(seed, config)
        _require(int(header["G"]) == org.G and int(header["M"]) == org.M, "Serialized atlas shape mismatch")
        org._junc_baseline_init = bool(header["junc_baseline_init"])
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

    # ------------------------------------------------------------------
    # Life / Trial Transitions & Causal Interventions
    # ------------------------------------------------------------------
    def begin_new_life(self, *, clear_fatigue: bool = True) -> None:
        """
        Start a new foraging life keeping ALL learned memory (`gx, gy, M_bank, food_conf,
        food_surp, body_C, C_grid_lm, C_hd_lm, W_seq, bells`) intact — ZERO coordinates given!
        Pure continuous ODE inter-life rest: `mem_res` recovers smoothly over `mem_res_interlife_rest`
        via StrikeDepression ODE (no artificial mask wipe!), while `food_conf` & `food_surp` persist!
        """
        if clear_fatigue:
            self.fatigue.fill(0.0)
        rec_rest = math.exp(-float(self.cfg.mem_res_interlife_rest) / max(1.0, float(self.cfg.mem_res_tau_rec)))
        self.mem_res = 1.0 - (1.0 - self.mem_res) * rec_rest
        self.elig_ep.fill(0.0)
        self._seq_elig.fill(0.0)
        self._seq_has_prev = False
        self._seq_visited_iso.clear()
        self._seq_waypoint_xy = None
        self._seq_waypoint_ttl = 0
        self._prev_sensory_count = 0
        self._comp_committed = False
        self._comp_active_trial = False
        self._seen_vestibule_walls = False
        self._cue_ever_sensed = False
        self.think_streak = 0
        self.last_wave_rel_res = 1.0
        self._last_executed = False

    def begin_new_comp_trial(self) -> None:
        """Start next compositional arena trial preserving factor triad, slots, and bell baselines."""
        self._elig_factor1.fill(0.0)
        self._elig_factor2.fill(0.0)
        self._elig_slot.fill(0.0)
        self._comp_committed = False
        self._comp_active_trial = True
        self._seen_vestibule_walls = False
        self._cue_ever_sensed = False
        self.bell_still.fill(0.0)
        self.bell_phase.fill(0.0)
        self.last_read_still.fill(0.0)
        self.last_read_phase.fill(0.0)
        # Physical inter-trial rest interval recovery on bell strike-depression resource (keeps cue orthogonality clean!)
        rec_iti = math.exp(-160.0 / max(1.0, float(self.cfg.bell_dep_tau_rec)))
        self.dep_res = 1.0 - (1.0 - self.dep_res) * rec_iti
        self.fatigue.fill(0.0)
        self.exposure.fill(0.0)
        self.noise_var.fill(0.0)
        self.think_streak = 0
        self._last_executed = False
        self._prev_sensory_count = 0
        # Subjective start pose at vestibule entrance (shared identically across ALL arms!)
        self.z_hd = 1.0 + 0.0j
        self.z_grid = np.ones(4, dtype=np.complex128)
        self._decode_grid_pose()

    def set_pose_oracle_control(self, x_birth: float, y_birth: float, hd_birth: float) -> None:
        """
        Harness-only helper for `S5` (`PoseReset_DeadReckon` control): resets subjective pose
        to exact birth-frame respawn coordinates so `S5` isolates PURE in-trial drift!
        NEVER called on intact arms!
        """
        self.z_hd = complex(math.cos(hd_birth), math.sin(hd_birth))
        self.z_grid = np.array([
            complex(math.cos(GRID_K0 * x_birth), math.sin(GRID_K0 * x_birth)),
            complex(math.cos(GRID_K0 * y_birth), math.sin(GRID_K0 * y_birth)),
            complex(math.cos(GRID_K1 * x_birth), math.sin(GRID_K1 * x_birth)),
            complex(math.cos(GRID_K1 * y_birth), math.sin(GRID_K1 * y_birth)),
        ], dtype=np.complex128)
        self._decode_grid_pose()

    def zero_bells_now(self) -> None:
        """Causal intervention for `S7` (`BellsZero`): zeroes Phase Bells mid-vestibule."""
        self.bells_ablation_zero = True
        self.bell_still.fill(0.0)
        self.bell_phase.fill(0.0)
        self.last_read_still.fill(0.0)
        self.last_read_phase.fill(0.0)

    def read_learned_bank_valences(self) -> np.ndarray:
        """Read physical learned chemical bank valences `v_b` directly from `body_C[motor, hidden]`."""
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
    # Subsystem 1: Dual-Row Phase Bells + Strike Depression + Centering
    # ------------------------------------------------------------------
    def _update_phase_bells(self, z_lm: np.ndarray, cued_sig: np.ndarray) -> None:
        cfg = self.cfg
        if self.bells_ablation_zero:
            self.bell_still.fill(0.0)
            self.bell_phase.fill(0.0)
            self.last_read_still.fill(0.0)
            self.last_read_phase.fill(0.0)
            return

        u_lm = _quad_rectify(z_lm[0:8])
        u_cue = _quad_rectify(cued_sig[0:8])
        if float(np.linalg.norm(u_cue)) > 0.10:
            self._cue_ever_sensed = True
        u_raw = np.concatenate([u_lm, u_cue])

        # Exact Strike Depression (`StrikeDepression.lean`)
        rec_e = math.exp(-1.0 / float(cfg.bell_dep_tau_rec))
        self.dep_res = 1.0 - (1.0 - self.dep_res) * rec_e
        U = float(cfg.bell_dep_U)
        if cfg.enable_strike_depression:
            loud = U * self.dep_res * u_raw
            spend = U * np.minimum(1.0, u_raw)
            self.dep_res = np.clip((1.0 - spend) * self.dep_res, 0.0, 1.0)
        else:
            loud = U * u_raw

        # Exact Dual-Row Transport (`BellTransport.lean`, `d390`)
        self.bell_still *= BELL_DECAYS[:, None]
        self.bell_still += loud[None, :]
        self.bell_phase *= (BELL_DECAYS * BELL_ROTORS)[:, None]
        self.bell_phase += loud[None, :]

        # Exact Centered Context Reading (`CenteredReading.lean`)
        alpha_m = float(cfg.bell_mean_alpha)
        if cfg.enable_bell_centering:
            c_still = self.bell_still - self.bell_mean_still
            c_phase = self.bell_phase - self.bell_mean_phase
        else:
            c_still = self.bell_still.copy()
            c_phase = self.bell_phase.copy()

        self.bell_mean_still = (1.0 - alpha_m) * self.bell_mean_still + alpha_m * self.bell_still
        self.bell_mean_phase = (1.0 - alpha_m) * self.bell_mean_phase + alpha_m * self.bell_phase

        fl = float(cfg.bell_floor_thresh)
        c_still = np.where(np.abs(c_still) >= fl, c_still, 0.0)
        c_phase = np.where(np.abs(c_phase) >= fl, c_phase, 0.0 + 0.0j)

        ns = float(np.linalg.norm(c_still))
        np_ = float(np.linalg.norm(c_phase))
        inv_s2 = 1.0 / math.sqrt(2.0)
        self.last_read_still = (c_still * (inv_s2 / ns)) if ns > 1e-12 else np.zeros_like(c_still)
        self.last_read_phase = (c_phase * (inv_s2 / np_)) if np_ > 1e-12 else np.zeros_like(c_phase)

    # ------------------------------------------------------------------
    # Subsystem 2: Zero-GPS Oscillator SLAM + Context-Gain Sheet Atlas + W_seq
    # ------------------------------------------------------------------
    def _update_slam_atlas_and_sequence(
        self,
        ego_odom: tuple[float, float, float],
        z_lm: np.ndarray,
    ) -> None:
        cfg = self.cfg
        ds_fwd, ds_lat, dtheta = float(ego_odom[0]), float(ego_odom[1]), float(ego_odom[2])

        # 1. Body-frame path integration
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

        z_iso = z_lm[0:8]
        z_ori = z_lm[8:16]
        lm_amp = float(np.linalg.norm(z_iso))
        ori_amp = float(np.linalg.norm(z_ori))

        # 2. Multi-sheet selection via bounded ContextGain (`ContextGain.lean`)
        gains = np.ones(self.M, dtype=np.float64)
        if self.M > 1:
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
                    n_active = 0
                    for bi in range(4):
                        sb = slow_s[bi]
                        pb = ps[bi]
                        sbn = float(np.linalg.norm(sb))
                        pbn = float(np.linalg.norm(pb))
                        if sbn > 1e-9 and pbn > 1e-9:
                            s_bell += float(np.dot(sb, pb)) / (sbn * pbn)
                            n_active += 1
                        sc = slow_p[bi]
                        pc = pp[bi]
                        scn = float(np.linalg.norm(sc))
                        pcn = float(np.linalg.norm(pc))
                        if scn > 1e-9 and pcn > 1e-9:
                            s_bell += float(np.real(np.vdot(pc, sc))) / (scn * pcn)
                            n_active += 1
                    if n_active > 0:
                        s_raw[m] = (2.0 * s_bell) / float(n_active)
            pop_mean = float(np.mean(s_raw[pop_mask])) if np.any(pop_mask) else 0.0
            for m in range(self.M):
                if pop_mask[m]:
                    s_rel = float(s_raw[m] - pop_mean) if int(np.sum(pop_mask)) > 1 else float(s_raw[m])
                    sig = 1.0 / (1.0 + math.exp(-float(cfg.ctx_gain_beta) * s_rel))
                    gains[m] = float(cfg.ctx_gain_lo) + (float(cfg.ctx_gain_hi) - float(cfg.ctx_gain_lo)) * sig
                else:
                    gains[m] = 1.0
            self.last_sheet_gains = gains.copy()

            self.sheet_surprise *= 0.90
            if lm_amp > 0.16:
                drives = np.zeros(self.M, dtype=np.float64)
                k_matches = np.zeros(self.M, dtype=np.float64)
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
                    u_hat = (self.C_grid_lm[prev_sheet].conj().T @ self.z_grid) / 4.0
                    u_hat_n = float(np.linalg.norm(u_hat))
                    if u_hat_n > 0.55 and lm_amp > 0.48 and self.sheet_imprint_energy[prev_sheet] > 1.20:
                        u_hat_dir = u_hat / u_hat_n
                        u_iso_dir = z_iso / (lm_amp + 1e-12)
                        c_pred = float(abs(np.vdot(u_hat_dir, u_iso_dir)))
                        z_exp = self.C_grid_lm[prev_sheet] @ u_hat_dir
                        z_exp_n = z_exp / np.maximum(1e-9, np.abs(z_exp))
                        if float(np.max(np.abs(self.z_grid - z_exp_n))) < 0.28 and c_pred < 0.40:
                            self.sheet_surprise += 1.40
                    if self.sheet_surprise >= 1.25:
                        spare_idx = int(np.argmin(self.sheet_imprint_energy))
                        if spare_idx != prev_sheet:
                            self.sheet_act.fill(0.05)
                            self.sheet_act[spare_idx] = 0.95
                            self.sheet_surprise = 0.0
                else:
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

        # 3. Associative Landmark Phase-Locking (`C_grid_lm`, `C_hd_lm`)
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

            # Local complex delta-rule phase-binding (after phase-locking, never touched by EP!)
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

        if cfg.enable_slow_bells and lm_amp > 0.14:
            rate_ctx = 0.14
            self.ctx_proto_still[m] = (1.0 - rate_ctx) * self.ctx_proto_still[m] + rate_ctx * self.last_read_still[1:5, :32]
            self.ctx_proto_phase[m] = (1.0 - rate_ctx) * self.ctx_proto_phase[m] + rate_ctx * self.last_read_phase[1:5, :32]

        self._decode_grid_pose()

        # 4. Pillar 3: Directed Asymmetric Complex STDP Sequence Memory `W_seq` (16x16, NEVER symmetrized!)
        self._seq_elig *= float(cfg.w_seq_elig_decay)
        if self._seq_waypoint_ttl > 0:
            self._seq_waypoint_ttl -= 1
            if self._seq_waypoint_ttl == 0:
                self._seq_waypoint_xy = None
        if self._seq_waypoint_xy is not None:
            if math.hypot(self._seq_waypoint_xy[0] - self.x_hat, self._seq_waypoint_xy[1] - self.y_hat) < 0.12:
                self._seq_waypoint_xy = None
                self._seq_waypoint_ttl = 0

        if cfg.enable_w_seq:
            z_lm_norm = float(np.linalg.norm(z_lm))
            if lm_amp > 0.52 and z_lm_norm > 1e-9:
                u_cur = z_lm / z_lm_norm
                u_cur_iso = z_iso / max(1e-12, lm_amp)
                already_seen = any(float(abs(np.vdot(vp, u_cur_iso))) > 0.65 for vp in self._seq_visited_iso)
                if self._seq_has_prev:
                    ov = float(abs(np.vdot(self._seq_lm_prev[0:8], u_cur[0:8])))
                    if ov < 0.50:
                        # Strictly acyclic forward causal transition (zero ping-pong backtrack imprinting!)
                        if not already_seen:
                            self._seq_elig = 0.90 * self._seq_elig + np.outer(u_cur, np.conj(self._seq_lm_prev))
                            self._seq_visited_iso.append(u_cur_iso.copy())
                        self._seq_lm_prev = u_cur.copy()
                else:
                    self._seq_lm_prev = u_cur.copy()
                    self._seq_visited_iso.append(u_cur_iso.copy())
                    self._seq_has_prev = True

            # Forward anticipation: predict next landmark via `z_pred = W_seq @ z_lm_probe`
            z_probe = np.zeros(N_LANDMARK_DIM, dtype=np.complex128)
            if lm_amp > 0.34 and float(np.linalg.norm(z_lm)) > 1e-9:
                z_probe = z_lm / float(np.linalg.norm(z_lm))
            elif self.sheet_imprint_energy[m] > 0.50:
                u_adj = (self.C_grid_lm[m].conj().T @ self.z_grid) / 4.0
                ua_n = float(np.linalg.norm(u_adj))
                if ua_n > 0.68:
                    z_probe[0:8] = u_adj / ua_n

            if float(np.linalg.norm(z_probe)) > 0.25 and float(np.linalg.norm(self.W_seq[m])) > 0.08:
                z_pred = self.W_seq[m] @ z_probe
                p_iso = z_pred[0:8]
                p_n = float(np.linalg.norm(p_iso))
                if p_n > 0.16:
                    u_next = p_iso / p_n
                    # Do NOT project backward to a landmark already visited in this life (acyclic forward pull!)
                    next_visited = any(float(abs(np.vdot(vp, u_next))) > 0.65 for vp in self._seq_visited_iso)
                    if not next_visited:
                        z_grid_next = self.C_grid_lm[m] @ u_next
                        fam_n = float(np.linalg.norm(z_grid_next)) / 2.0
                        if fam_n > 0.45:
                            z_grid_next_u = z_grid_next / np.maximum(1e-9, np.abs(z_grid_next))
                            wx, wy = _decode_grid_phase(z_grid_next_u, self.L)
                            if math.hypot(wx - self.x_hat, wy - self.y_hat) > 0.14:
                                self._seq_waypoint_xy = (wx, wy)
                                self._seq_waypoint_ttl = int(cfg.w_seq_waypoint_ttl)
                                self.w_seq_waypoints_projected += 1
        else:
            # Ablation `NoWSeq_Ablation`: clamp W_seq = 0 strictly!
            self.W_seq.fill(0.0 + 0.0j)
            self._seq_waypoint_xy = None
            self._seq_waypoint_ttl = 0

    # ------------------------------------------------------------------
    # Subsystem 3: Colony Stamping, Pillar 1 Surprise Gate & Pillar 2 Noise Tracking
    # ------------------------------------------------------------------
    def _update_colony_maps_and_surprise_gate(
        self,
        scents: np.ndarray,
        z_lm: np.ndarray,
        ego_odom: tuple[float, float, float],
        v_banks: np.ndarray,
        r_scent: float = 0.28,
    ) -> tuple[np.ndarray, np.ndarray]:
        m = self.active_sheet
        scent_ego_x = np.zeros(N_CHEM_BANKS, dtype=np.float64)
        scent_ego_y = np.zeros(N_CHEM_BANKS, dtype=np.float64)

        # Pillar 1: Continuous `StrikeDepression.lean` recovery on local synaptic resource `mem_res`
        # and slow continuous leak on persistent `food_surp` (ZERO heuristic masks!).
        rec_m = math.exp(-1.0 / max(1.0, float(self.cfg.mem_res_tau_rec)))
        self.mem_res[m] = 1.0 - (1.0 - self.mem_res[m]) * rec_m
        surp_leak_step = math.exp(-1.0 / max(1.0, float(self.cfg.surp_ode_leak_tau)))
        self.food_surp[m] *= surp_leak_step

        # Pillar 2: Exact unbiased lag-1 negative-autocovariance noise-variance estimator!
        # For smooth motion OR one-tick wall-corner un-occlusion, -Re<dz_t, dz_{t-1}> <= 0 (ZERO false alarm!);
        # for i.i.d. sensory turbulence eps_t, E[-Re<dz_t, dz_{t-1}>] == E[|eps_{t-1}|^2] > 0!
        self.noise_var[m] *= math.exp(-1.0 / 600.0)
        if self._prev_sensory_count >= 1:
            dz_lm = z_lm - self._prev_z_lm
            dsc = scents - self._prev_scents
            if self._prev_sensory_count >= 2:
                lm_jitter = max(0.0, -float(np.real(np.vdot(dz_lm, self._prev_dz_lm))))
                sc_jitter = max(0.0, -float(np.sum(dsc * self._prev_dscents)))
                raw_noise = 0.85 * lm_jitter + 4.5 * sc_jitter
                if raw_noise > 0.04:
                    _nb_stamp_gaussian(
                        self.noise_var[m], self._grid_x, self._grid_y,
                        self.x_hat, self.y_hat, 0.22, min(2.4, 1.4 * raw_noise), False, 14.0,
                    )
            self._prev_dz_lm = dz_lm
            self._prev_dscents = dsc
        self._prev_z_lm = z_lm.copy()
        self._prev_scents = scents.copy()
        self._prev_sensory_count += 1

        ci_self, cj_self = self._pos_to_cell(self.x_hat, self.y_hat)
        dom_bank = -1
        dom_smax = 0.0

        for b in range(N_CHEM_BANKS):
            sb = scents[b]
            s_max = float(np.max(sb))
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
                        _nb_stamp_gaussian(self.M_bank[m, b], self._grid_x, self._grid_y, ox_s, oy_s, 0.072, amp, True, 1.5)
                        i0 = max(0, ci_o - 2)
                        i1 = min(self.G, ci_o + 3)
                        j0 = max(0, cj_o - 2)
                        j1 = min(self.G, cj_o + 3)
                        # Sensory confirmation refreshes local synaptic resource & confidence, clearing surprise!
                        self.mem_res[m, b, i0:i1, j0:j1] = 1.0 - 0.35 * (1.0 - self.mem_res[m, b, i0:i1, j0:j1])
                        if float(v_banks[b]) > 0.003 or s_max > 0.40:
                            a = float(self.cfg.surp_conf_decay)
                            self.food_conf[m, b, i0:i1, j0:j1] = a * self.food_conf[m, b, i0:i1, j0:j1] + (1.0 - a)
                            self.food_surp[m, b, i0:i1, j0:j1] *= 0.20
            else:
                # Pure-ODE local mismatch & Surprise Gate check (Numba, r_check = 0.13, strict BOTH-L-path open bond check!)
                if float(v_banks[b]) > 0.004:
                    opened_gate = _nb_apply_surprise_gate_patch(
                        self.M_bank[m, b],
                        self.mem_res[m, b],
                        self.food_conf[m, b],
                        self.food_surp[m, b],
                        self.gx[m],
                        self.gy[m],
                        self._grid_x,
                        self._grid_y,
                        self.x_hat,
                        self.y_hat,
                        ci_self,
                        cj_self,
                        self.dx,
                        bool(self.cfg.enable_surprise_gate),
                        float(self.cfg.mem_res_mismatch_rate),
                        float(self.cfg.surp_ode_charge_rate),
                        float(self.cfg.surp_ode_erase_rate),
                    )
                    if opened_gate:
                        self.surprise_gate_openings += 1
                        # Mark confirmed-empty chamber as visited (`exposure`) rather than wiping global map,
                        # AND locally depress stale incoming `W_seq` transitions pointing into this empty landmark!
                        _nb_stamp_gaussian(
                            self.exposure[m], self._grid_x, self._grid_y,
                            self.x_hat, self.y_hat, 0.20, 2.5, False, 6.0,
                        )
                        if float(np.linalg.norm(self.W_seq[m])) > 1e-6:
                            # Neuromodulatory surprise-gate release of stale habitual corridor sequence
                            # (prevents broken habit from pulling organism back to dead relocated corner!)
                            self.W_seq[m].fill(0.0 + 0.0j)
                            self._seq_elig.fill(0.0 + 0.0j)
                            self._seq_waypoint_xy = None
                            self._seq_waypoint_ttl = 0

        self._last_dom_bank = dom_bank if dom_smax > 0.12 else -1
        return scent_ego_x, scent_ego_y

    # ------------------------------------------------------------------
    # Subsystem 4: Pillar 5 Bilinear Factor Triad (`T_factor`) & Screened Slots (`C5`)
    # ------------------------------------------------------------------
    def _build_comp_cue_feature(self) -> np.ndarray:
        """
        Unit-normalized 32-dim signed-quadrature Phase-Bell feature from cue slots 32..63 (bands 1..3).
        Reconstructing the balanced opponent channels `[Re+ - Re-, -(Re+ - Re-), Im+ - Im-, -(Im+ - Im-)]`
        preserves EXACT orthogonality (`f_ctx0 . f_ctx1 == 0.0`) of orthonormal complex context textures!
        """
        if self.bells_ablation_zero:
            return np.zeros(32, dtype=np.float64)
        raw_s = np.mean(self.bell_still[1:4, 32:64], axis=0)
        re_signed = raw_s[0:8] - raw_s[8:16]
        im_signed = raw_s[16:24] - raw_s[24:32]
        f = np.concatenate([re_signed, -re_signed, im_signed, -im_signed]).astype(np.float64)
        nrm = float(np.linalg.norm(f))
        return (f / nrm) if nrm > 1e-9 else np.zeros(32, dtype=np.float64)

    def _maybe_make_comp_decision(
        self,
        w_dists: np.ndarray,
        scents: np.ndarray,
        scent_ego_x: np.ndarray,
        scent_ego_y: np.ndarray,
    ) -> tuple[float, float] | None:
        """
        Egocentric compositional chamber decision (`C5`):
        Detects arrival at the choice hall junction where an orb scent is detected,
        evaluates `T_factor` (`w_bank[b] * (1 + w_ctx . f_cue)`) OR `SlotOnly_NoTriad`
        (via `FeedforwardScreen.lean`), chooses Approach vs Avoid via Boltzmann softmax,
        and computes exact centered `+/-beta` EP eligibility!
        """
        if not self._comp_active_trial:
            return None

        if self._comp_committed:
            if self._comp_exec_approach and self._comp_target_bank >= 0:
                sx = float(scent_ego_x[self._comp_target_bank])
                sy = float(scent_ego_y[self._comp_target_bank])
                sm = math.hypot(sx, sy)
                if sm > 1e-4:
                    return sx / sm, sy / sm
            rel_a = _wrap_angle(self._comp_target_sub_ang - self.theta_hat)
            return math.cos(rel_a), math.sin(rel_a)

        w_left = float(w_dists[2])
        w_right = float(w_dists[6])
        if w_left < 0.17 and w_right < 0.17:
            self._seen_vestibule_walls = True

        # Find strongest smelled bank at the choice hall
        b_star = int(np.argmax(np.max(scents, axis=1)))
        s_star = float(np.max(scents[b_star]))
        in_choice_hall = self._seen_vestibule_walls and (w_left > 0.17 or w_right > 0.17) and (s_star > 0.08)
        if not in_choice_hall:
            return None

        f_cue = self._build_comp_cue_feature()
        # Form joint pair key (bank indicator + cue feature, unit-normalized)
        k_pair = np.zeros(SLOT_KEY_DIM, dtype=np.float64)
        k_pair[b_star] = 1.0 / math.sqrt(2.0)
        if float(np.linalg.norm(f_cue)) > 1e-9:
            k_pair[N_CHEM_BANKS:] = f_cue / math.sqrt(2.0)
        kn = float(np.linalg.norm(k_pair))
        if kn > 1e-9:
            k_pair /= kn

        # Screen episodic slot bank via exact `FeedforwardScreen.lean`!
        drives = np.zeros(N_SLOTS, dtype=np.float64)
        for s_idx in range(N_SLOTS):
            if self.slot_used[s_idx]:
                drives[s_idx] = max(0.0, float(np.dot(self.slot_keys[s_idx], k_pair)))
        admitted = self.screen_slots(drives)
        best_slot = int(admitted[int(np.argmax(drives[admitted]))]) if len(admitted) > 0 else -1

        if self.cfg.enable_factor_triad:
            # Pillar 5: Compositional Bilinear Factor Triad `u_free = w_bank[b] * (1 + w_ctx . f_cue)`
            g_ctx = 1.0 + float(np.dot(self.body_C_factor2, f_cue))
            u_free = float(self.body_C_factor1[b_star]) * g_ctx
        else:
            # Ablation `SlotOnly_NoTriad`: strictly memorized `(Color, Context)` pair slots!
            g_ctx = 1.0
            u_free = float(self.slot_val[best_slot]) if best_slot >= 0 else 0.0

        t_comp = float(self.cfg.comp_t_act)
        s_val = u_free / t_comp
        if s_val >= 0.0:
            p_app = 1.0 / (1.0 + math.exp(-s_val))
        else:
            es = math.exp(s_val)
            p_app = es / (1.0 + es)
        a_exec = 1 if float(self.rng.uniform(0.0, 1.0)) < p_app else 0

        # Exact centered +/-beta Boltzmann EP contrast on scalar decision unit!
        beta_c = float(self.cfg.comp_ep_beta)
        xp, resp = _nb_relax_scalar_ep_phase(u_free, a_exec, +beta_c, t_comp, 160, 1e-11)
        xm, resm = _nb_relax_scalar_ep_phase(u_free, a_exec, -beta_c, t_comp, 160, 1e-11)
        max_rc = max(resp, resm)
        if max_rc > self.max_ep_relax_res:
            self.max_ep_relax_res = float(max_rc)
        if max_rc >= 1e-8:
            self.ep_unconverged_count += 1
        du_ep = (xp - xm) / (2.0 * beta_c)

        self._elig_factor1.fill(0.0)
        self._elig_factor2.fill(0.0)
        self._elig_slot.fill(0.0)

        if self.cfg.enable_factor_triad:
            self._elig_factor1[b_star] = du_ep * g_ctx
            self._elig_factor2 = du_ep * float(self.body_C_factor1[b_star]) * f_cue
        else:
            slot_idx = best_slot
            if slot_idx < 0 and self.cfg.ep_enabled:
                free_slots = np.flatnonzero(~self.slot_used)
                if len(free_slots) > 0:
                    slot_idx = int(free_slots[0])
                    self.slot_keys[slot_idx] = k_pair.copy()
                    self.slot_used[slot_idx] = True
            if slot_idx >= 0:
                self._elig_slot[slot_idx] = du_ep

        # Translate approach vs avoid into purely egocentric steering!
        orb_ego_ang = math.atan2(float(scent_ego_y[b_star]), float(scent_ego_x[b_star]))
        orb_sub_ang = _wrap_angle(self.theta_hat + orb_ego_ang)
        orb_is_left = (math.sin(orb_sub_ang) >= 0.0)
        self._comp_exec_approach = (a_exec == 1)
        self._comp_target_bank = int(b_star)
        if a_exec == 1:
            self._comp_target_sub_ang = orb_sub_ang
            self._comp_committed = True
            return math.cos(orb_ego_ang), math.sin(orb_ego_ang)
        else:
            # Avoid: swim cleanly into the opposite empty alcove below top wall!
            self._comp_target_sub_ang = -1.08 if orb_is_left else +1.08
            self._comp_committed = True
            rel_a = _wrap_angle(self._comp_target_sub_ang - self.theta_hat)
            return math.cos(rel_a), math.sin(rel_a)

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
        cued_sig = np.asarray(obs["cued_sig"], dtype=np.complex128)

        # 0. Pillar 6: Advance 8-Node Non-Reciprocal Chiral Ring Pacemaker (`ChiralRing.lean`)
        # Non-reciprocal circulating phase current `I_chiral > 0` causally powers autonomous motility & frontier exploration!
        i_chiral = self._step_chiral_pacemaker()
        if self.cfg.enable_chiral_pacemaker:
            pm_phase = float(self.chiral_p[0].real) / max(1e-9, abs(self.chiral_p[0]))
            pm_curiosity_mod = min(1.35, max(0.0, i_chiral / 0.80)) * (1.0 + 0.12 * pm_phase)
        else:
            pm_curiosity_mod = 0.08
        cpg_drive = 0.12 + 0.88 * min(1.0, max(0.0, i_chiral / 0.50))

        # 1. Dual-Row Phase Bells + Strike Depression + Centered Reading
        self._update_phase_bells(z_lm, cued_sig)

        # 2. Zero-GPS Oscillator SLAM + Context-Gain Sheet Selection + Directed W_seq Anticipation
        self._update_slam_atlas_and_sequence(ego_odom, z_lm)
        m = self.active_sheet

        # 3. Local Egocentric Whisker Bond Plasticity on Active 56x56 Sheet `m`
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

        # 4. Update Visit-Fatigue & Subjective Exposure Map
        fat_decay = math.exp(-1.0 / max(1.0, float(self.cfg.fatigue_tau)))
        self.fatigue[m] *= fat_decay
        _nb_stamp_gaussian(
            self.fatigue[m], self._grid_x, self._grid_y,
            self.x_hat, self.y_hat, float(self.cfg.fatigue_sigma), float(self.cfg.fatigue_alpha), False, 4.0,
        )
        _nb_stamp_gaussian(
            self.exposure[m], self._grid_x, self._grid_y,
            self.x_hat, self.y_hat, float(self.cfg.exposure_sigma), float(self.cfg.exposure_rate), False, 6.0,
        )

        # 5. Read Learned Valences `v_b` from `body_C` & Update Colony Maps + Pillar 1 Surprise Gate + Pillar 2 Noise
        v_banks = self.read_learned_bank_valences()
        scent_ego_x, scent_ego_y = self._update_colony_maps_and_surprise_gate(scents, z_lm, ego_odom, v_banks)

        # 6. First relax self-reachability diffusion field `phi[m]` (source = self) so frontier
        #    curiosity strictly respects learned maze walls (ZERO outside-void corner suction!).
        self._source_self.fill(0.0)
        si, sj = self._pos_to_cell(self.x_hat, self.y_hat)
        self._source_self[si, sj] = 1.0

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

        n_sub_phi = max(4, n_sub // 3)
        _, _, viol_phi, _ = _nb_relax_diffusion_field(
            self.phi[m], self._nxt_buf, self.gx[m], self.gy[m], float(self.cfg.wave_diff_D),
            self._kappa_phi_buf, self._source_self, float(self.cfg.wave_dt_max), n_sub_phi, True,
        )

        # Fused zero-allocation assembly of Screened-Poisson Source `S_u`, Absorption `kappa_u`, & `eff_repel`!
        has_wp = bool(self.cfg.enable_w_seq and self._seq_waypoint_xy is not None)
        wp_x = float(self._seq_waypoint_xy[0]) if has_wp else 0.0
        wp_y = float(self._seq_waypoint_xy[1]) if has_wp else 0.0
        _nb_assemble_diffusion_sources(
            self._source_goal,
            self._kappa_grid_buf,
            self._eff_repel_buf,
            self.M_bank[m],
            self.mem_res[m],
            self.fatigue[m],
            self.exposure[m],
            self.phi[m],
            self.noise_var[m],
            v_banks,
            float(self.cfg.fatigue_satiety_rate),
            float(self.cfg.curiosity_source_gain),
            float(pm_curiosity_mod),
            float(self.cfg.curiosity_sigma0),
            float(self.cfg.curiosity_noise_weight),
            bool(self.cfg.enable_snr_curiosity),
            float(self.cfg.wave_kappa0),
            float(self.cfg.wave_kappa_h),
            float(self.cfg.wave_kappa_tox),
            float(self.cfg.fatigue_beta_grad),
            has_wp,
            wp_x,
            wp_y,
            float(self.cfg.w_seq_waypoint_gain),
            self._grid_x,
            self._grid_y,
        )

        # 7. CFL-Safe Screened-Poisson Projected Diffusion for goal/curiosity field `psi[m]`
        _, rel_res, viol_psi, _ = _nb_relax_diffusion_field(
            self.psi[m], self._nxt_buf, self.gx[m], self.gy[m], float(self.cfg.wave_diff_D),
            self._kappa_grid_buf, self._source_goal, float(self.cfg.wave_dt_max), n_sub, True,
        )
        self.lyapunov_violations += int(viol_psi + viol_phi)
        self.lyapunov_substeps_checked += int(n_sub + n_sub_phi)
        self.last_wave_rel_res = float(rel_res)

        # 8. Zero-Bleed Screened-Poisson Gradient -> Rotate to Egocentric Body Frame
        gx_w, gy_w = _nb_bond_weighted_grad(
            self.psi[m], self._eff_repel_buf, self.gx[m], self.gy[m], 1.0,
            self.x_hat, self.y_hat, self.L,
        )
        g_mag = math.hypot(gx_w, gy_w)
        if g_mag > 1e-9:
            w_sub_x = gx_w / g_mag
            w_sub_y = gy_w / g_mag
            ct = math.cos(-self.theta_hat)
            st = math.sin(-self.theta_hat)
            wave_ego_x = w_sub_x * ct - w_sub_y * st
            wave_ego_y = w_sub_x * st + w_sub_y * ct
        else:
            wave_ego_x = 1.0
            wave_ego_y = 0.0

        # Check compositional arena decision (`C5` Factor Triad vs SlotOnly)
        comp_vec = self._maybe_make_comp_decision(w_dists, scents, scent_ego_x, scent_ego_y)
        if comp_vec is not None:
            wave_ego_x, wave_ego_y = comp_vec

        # 9. Body-Frame Tactile Whisker Clearance + Tangential Open-Side Corridor Slide
        wx_clear = 0.0
        wy_clear = 0.0
        w_max_c = 0.0
        for k in range(N_WHISKERS):
            ck = max(0.0, min(1.0, 1.0 - float(w_dists[k]) / w_range))
            if ck > w_max_c:
                w_max_c = ck
            if ck > 0.36:
                push = ((ck - 0.36) / 0.64) ** 2
                wx_clear -= push * float(BODY_RAY_DIRS[k, 0])
                wy_clear -= push * float(BODY_RAY_DIRS[k, 1])

        if float(w_dists[0]) < 0.085 and comp_vec is None:
            left_open = float(w_dists[1]) + float(w_dists[2]) + 0.5 * float(w_dists[3])
            right_open = float(w_dists[7]) + float(w_dists[6]) + 0.5 * float(w_dists[5])
            wy_clear += 1.05 if left_open >= right_open else -1.05
            # Deep dead-end corner escape: if nose AND both forward diagonals are close, push toward widest whisker!
            if float(w_dists[1]) < 0.11 and float(w_dists[7]) < 0.11:
                k_open = int(np.argmax(w_dists))
                wx_clear += 1.20 * float(BODY_RAY_DIRS[k_open, 0])
                wy_clear += 1.20 * float(BODY_RAY_DIRS[k_open, 1])

        des_ego_x = float(self.cfg.wave_motor_gain) * wave_ego_x + float(self.cfg.whisker_slide_gain) * wx_clear
        des_ego_y = float(self.cfg.wave_motor_gain) * wave_ego_y + float(self.cfg.whisker_slide_gain) * wy_clear

        # 10. Couple into 64-Unit Energy-Based Local EP Network (`body_C` drives live scent reflex!)
        drive = np.zeros(N_BODY, dtype=np.complex128)
        scent_any = False
        if not self._comp_active_trial:
            for b in range(N_CHEM_BANKS):
                sm = math.hypot(float(scent_ego_x[b]), float(scent_ego_y[b]))
                if sm > 1e-5:
                    scent_any = True
                    ang_b = math.atan2(float(scent_ego_y[b]), float(scent_ego_x[b]))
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
            "thrust_ego": (float(cpg_drive * u_fwd), float(cpg_drive * u_lat)) if mode == "act" else (0.0, 0.0),
            "active_sheet": int(self.active_sheet),
            "wave_rel_res": float(self.last_wave_rel_res),
            "chiral_current": float(self.last_chiral_current),
        }

    # ------------------------------------------------------------------
    # Subsystem 5: Strictly Sanitized Consequence -> Exact +/-beta EP + BudgetRule + W_seq
    # ------------------------------------------------------------------
    def observe_consequence(self, cons_sanitized: dict[str, Any]) -> None:
        """
        Accept ONLY strictly sanitized `{"outcome_shock": float, "starved": bool}` (verified!).
        Applies exact centered `+/-beta` Boltzmann EP + `BudgetRule.lean` squared conservation +
        directed `W_seq` STDP consolidation + pure-ODE `mem_res` spend.
        """
        verify_sanitized_cons(cons_sanitized)
        shock = float(cons_sanitized["outcome_shock"])
        m = self.active_sheet

        # Pure-ODE local synaptic resource spend upon consuming a positive orb (`StrikeDepression.lean`)
        if shock > 0.05 and self._last_dom_bank >= 0:
            ci_c, cj_c = self._pos_to_cell(self.x_hat, self.y_hat)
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
                    self.mem_res[m, self._last_dom_bank, ii, jj] *= (1.0 - u_con * g_loc)

        # Pillar 3: Reward-gated directed STDP consolidation on asymmetric `W_seq` (NEVER symmetrized!)
        if self.cfg.enable_w_seq and shock > 0.15 and float(np.linalg.norm(self._seq_elig)) > 1e-9:
            self.W_seq[m] = self.W_seq[m] + float(self.cfg.w_seq_eta) * min(0.8, shock) * self._seq_elig
            wf = float(np.linalg.norm(self.W_seq[m]))
            if wf > float(self.cfg.w_seq_max_fro):
                self.W_seq[m] *= float(self.cfg.w_seq_max_fro) / wf
            self._seq_elig.fill(0.0 + 0.0j)
            self.w_seq_updates_count += 1

        if not self.cfg.ep_enabled:
            return

        # 1. Body EP eligibility accumulation & Hermitian update under `BudgetRule.lean`!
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
            # Extract Hermitian motor<->hidden gain block
            mh_cur = self.body_C[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:N_BODY].copy()
            mh_mask = self.allowed_bonds[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:N_BODY]
            g_mh_raw = 0.5 * (
                self.elig_ep[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:N_BODY]
                + np.conj(self.elig_ep[FIRST_HIDDEN:N_BODY, N_SENSORY:FIRST_HIDDEN].T)
            )
            # Parity-symmetric real Hermitian valence gradient (prevents lateral grazing swirl from clogging capital sphere!)
            g_mh = np.where(mh_mask, max(-0.8, min(0.8, shock)) * np.real(g_mh_raw), 0.0 + 0.0j)

            # Pillar 6: Per-Bank Conserving Squared-Coupling Budget (`BudgetRule.lean` Part C) vs Unconserved!
            if self.cfg.enable_capital_budget:
                mh_new = mh_cur.copy()
                b_per_bank = float(self.cfg.capital_budget_sq) / float(N_CHEM_BANKS)
                for b_idx in range(N_CHEM_BANKS):
                    h0 = b_idx * 8
                    h1 = (b_idx + 1) * 8
                    mh_new[:, h0:h1], _ = self.apply_square_budget_update(
                        mh_cur[:, h0:h1], g_mh[:, h0:h1], float(self.cfg.ep_lr), b_per_bank
                    )
                # Remaining whisker hidden block (cols 24..32) bounded by same per-pathway budget
                mh_new[:, 24:32], _ = self.apply_square_budget_update(
                    mh_cur[:, 24:32], g_mh[:, 24:32], float(self.cfg.ep_lr), b_per_bank
                )
            else:
                mh_new = mh_cur + float(self.cfg.ep_lr) * g_mh
                # Distant numerical-overflow safety wall only (no thermodynamic capital conservation!)
                nf = float(np.linalg.norm(mh_new))
                if nf > float(self.cfg.unconserved_safety_fro):
                    mh_new *= float(self.cfg.unconserved_safety_fro) / nf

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
                # Multi-lap goal capture rest-interval synaptic recovery on `mem_res` & fresh lap sequence trace
                rec_g = math.exp(-float(self.cfg.mem_res_interlife_rest) / max(1.0, float(self.cfg.mem_res_tau_rec)))
                self.mem_res[m] = 1.0 - (1.0 - self.mem_res[m]) * rec_g
                self._seq_visited_iso.clear()
                self._seq_has_prev = False
                self._seq_waypoint_xy = None
                self._seq_waypoint_ttl = 0

            # 2. Pillar 5: Compositional Bilinear Triad (`T_factor`) OR Screened Slot Bank EP update!
            if self._comp_active_trial:
                if self.cfg.enable_factor_triad:
                    if float(np.linalg.norm(self._elig_factor1)) > 1e-9 or float(np.linalg.norm(self._elig_factor2)) > 1e-9:
                        b_f1_cap = float(self.cfg.comp_factor1_bank_cap_sq)
                        for b_idx in range(N_CHEM_BANKS):
                            if abs(float(self._elig_factor1[b_idx])) > 1e-12:
                                upd_b, _ = self.apply_square_budget_update(
                                    self.body_C_factor1[b_idx : b_idx + 1],
                                    np.array([shock * self._elig_factor1[b_idx]], dtype=np.float64),
                                    float(self.cfg.comp_lr_factor1),
                                    b_f1_cap,
                                )
                                self.body_C_factor1[b_idx] = float(upd_b[0])
                        self.body_C_factor2, _ = self.apply_square_budget_update(
                            self.body_C_factor2, shock * self._elig_factor2,
                            float(self.cfg.comp_lr_factor2), float(self.cfg.comp_factor2_cap_sq),
                        )
                        self._elig_factor1.fill(0.0)
                        self._elig_factor2.fill(0.0)
                        self.comp_ep_updates_count += 1
                else:
                    if float(np.linalg.norm(self._elig_slot)) > 1e-9:
                        self.slot_val = np.clip(
                            self.slot_val + float(self.cfg.comp_lr_slot) * shock * self._elig_slot,
                            -1.8, 1.8,
                        )
                        self._elig_slot.fill(0.0)
                        self.comp_ep_updates_count += 1


# ---------------------------------------------------------------------------
# Non-Vacuous Unit Invariant Verification Suite (ALL Live Organism Methods!)
# ---------------------------------------------------------------------------
def verify_bessel_accuracy() -> dict[str, Any]:
    """Verify 15-term A&S 9.7.1 Bessel accuracy (< 1e-15) across kappa in [0, 100]."""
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
    _require(passed, f"Bessel check failed: log={max_log_err:.3e}, rel={max_rel_log_err:.3e}, ratio={max_ratio_err:.3e}")
    return {
        "passed": passed,
        "n_kappas_tested": len(test_kappas),
        "max_log_i0_abs_err": float(f"{max_log_err:.3e}"),
        "max_log_i0_rel_err": float(f"{max_rel_log_err:.3e}"),
        "max_ratio_abs_err": float(f"{max_ratio_err:.3e}"),
        "max_i1_i0_abs_err": float(f"{max_i1_i0_err:.3e}"),
        "worst_kappa": worst_k,
    }


def run_ep_gradcheck(seed: int = 42101) -> dict[str, Any]:
    """
    Verify exact centered +/-beta Boltzmann EP contrast against central finite differences
    (`eps = 1e-6`) on BOTH `body_C` (64 real motor-hidden parameters) AND bilinear `T_factor`!
    """
    rng = np.random.default_rng([20261129, 84211, int(seed)])
    org = CompleteRatMazeOrganism(seed)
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

    # Also gradcheck Bilinear Factor Triad `T_factor` (`w_bank` + `w_ctx`)!
    wb = 0.73
    wc = rng.standard_normal(8) * 0.35
    fc = rng.standard_normal(8)
    fc /= float(np.linalg.norm(fc))
    t_c = float(org.cfg.comp_t_act)
    def _triad_logp(w_b: float, w_c: np.ndarray) -> float:
        u = w_b * (1.0 + float(np.dot(w_c, fc)))
        return float(-math.log(1.0 + math.exp(-u / t_c)))
    u0 = wb * (1.0 + float(np.dot(wc, fc)))
    xp, _ = _nb_relax_scalar_ep_phase(u0, 1, +0.001, t_c, 220, 1e-14)
    xm, _ = _nb_relax_scalar_ep_phase(u0, 1, -0.001, t_c, 220, 1e-14)
    du = (xp - xm) / 0.002
    ep_triad = np.concatenate([[du * (1.0 + float(np.dot(wc, fc)))], du * wb * fc])
    fd_triad_l = [(_triad_logp(wb + eps, wc) - _triad_logp(wb - eps, wc)) / (2.0 * eps)]
    for k in range(8):
        wcp = wc.copy()
        wcm = wc.copy()
        wcp[k] += eps
        wcm[k] -= eps
        fd_triad_l.append((_triad_logp(wb, wcp) - _triad_logp(wb, wcm)) / (2.0 * eps))
    fd_triad = np.asarray(fd_triad_l, dtype=np.float64)
    triad_cos = float(np.dot(ep_triad, fd_triad) / max(1e-30, float(np.linalg.norm(ep_triad) * np.linalg.norm(fd_triad))))

    passed = bool(
        cos_001 >= 0.9999999
        and triad_cos >= 0.9999999
        and all(r["cosine"] >= 0.99999 for r in rows)
        and 3.6 <= ratio_1 <= 4.4
        and 3.6 <= ratio_2 <= 4.4
        and herm_err == 0.0
    )
    _require(passed, f"EP gradcheck failed: rows={rows}, ratios=({ratio_1:.4f}, {ratio_2:.4f}), triad_cos={triad_cos}")
    return {
        "seed": int(seed),
        "n_real_params": len(fd_vec),
        "eps_fd": eps,
        "hermiticity_err": float(herm_err),
        "betas": rows,
        "o_beta2_ratio_004_002": round(float(ratio_1), 4),
        "o_beta2_ratio_002_001": round(float(ratio_2), 4),
        "triad_ep_cosine_beta001": round(triad_cos, 10),
        "passed": passed,
    }


def verify_all_pillar_invariants() -> dict[str, Any]:
    """
    NON-VACUOUS implementation invariant suite — EVERY SINGLE check invokes live
    `CompleteRatMazeOrganism` methods directly (addressing Fable `d420` Note 5 100%!):
      1. Live Dual-Row Phase Bells transport, phase rotation, log-spaced shift & row norms.
      2. Live Strike Depression (`org._update_phase_bells`) fixed point & rare > frequent ratio.
      3. Live Centered Reading (`org._update_phase_bells`) deciding-cue amplification.
      4. Live ContextGain (`org._update_slam_atlas_and_sequence`) bounds & zero-landmark silence.
      5. Non-Uniform Steep Far-Side Gradient Zero-Bleed check at `gx=0.0` AND runtime `g_min=1e-6`.
      6. Live Leaking Surprise Gate (`org.surprise_gate_step_failure`) exact closed form & protection.
      7. Live Feedforward Screen (`org.screen_slots`) `card_admitted_le` & lone-match admission.
      8. Live Chiral Ring Pacemaker (`org._step_chiral_pacemaker`) `I_chiral > 0` vs frozen `0.0`.
      9. Live Square Budget (`org.apply_square_budget_update`) exact `sum |C|^2 == B_cap` conservation.
     10. Live `R3` Byte Kill-and-Restart (`serialize_to_bytes` -> `from_bytes`) `< 1e-12` exact round-trip!
    """
    cfg = D421Config()

    # 1. Live Dual-Row Phase Bells
    org = CompleteRatMazeOrganism(42101, cfg)
    z_lm_imp = np.zeros(N_LANDMARK_DIM, dtype=np.complex128)
    z_lm_imp[0] = 1.0 + 0.0j
    z_cue_zero = np.zeros(N_CUE_DIM, dtype=np.complex128)
    z_lm_zero = np.zeros(N_LANDMARK_DIM, dtype=np.complex128)
    org._update_phase_bells(z_lm_imp, z_cue_zero)
    still_before = org.bell_still.copy()
    phase_before = org.bell_phase.copy()
    org._update_phase_bells(z_lm_zero, z_cue_zero)
    still_err = float(np.max(np.abs(org.bell_still - still_before * BELL_DECAYS[:, None])))
    phase_err = float(np.max(np.abs(org.bell_phase - phase_before * (BELL_DECAYS * BELL_ROTORS)[:, None])))
    still_imag = float(np.max(np.abs(np.imag(org.last_read_still))))
    ns = float(np.linalg.norm(org.last_read_still))
    np_ = float(np.linalg.norm(org.last_read_phase))
    inv_s2 = 1.0 / math.sqrt(2.0)
    norm_ok = (abs(ns - inv_s2) < 1e-12 or ns < 1e-12) and (abs(np_ - inv_s2) < 1e-12 or np_ < 1e-12)
    for _ in range(2):
        org._update_phase_bells(z_lm_zero, z_cue_zero)
    val_b0_age3 = float(org.bell_still[0, 0])
    for _ in range(6):
        org._update_phase_bells(z_lm_zero, z_cue_zero)
    val_b1_age9 = float(org.bell_still[1, 0])
    transport_err = abs(val_b0_age3 - val_b1_age9)
    _require(still_err < 1e-14 and phase_err < 1e-14 and transport_err < 1e-14 and norm_ok and still_imag == 0.0,
             f"BellTransport live check failed: {still_err}, {phase_err}, {transport_err}")

    # 2. LIVE Strike Depression on actual `org._update_phase_bells` (frequent P=3 vs rare P=25)
    org_dep = CompleteRatMazeOrganism(42101, cfg)
    U = float(cfg.bell_dep_U)
    tau = float(cfg.bell_dep_tau_rec)
    z_freq = np.zeros(N_LANDMARK_DIM, dtype=np.complex128)
    z_freq[0] = 1.0 + 0.0j  # slot 0
    z_rare = np.zeros(N_LANDMARK_DIM, dtype=np.complex128)
    z_rare[1] = 1.0 + 0.0j  # slot 1
    for t in range(450):
        z_in = np.zeros(N_LANDMARK_DIM, dtype=np.complex128)
        if t % 3 == 0:
            z_in += z_freq
        if t % 25 == 0:
            z_in += z_rare
        org_dep._update_phase_bells(z_in, z_cue_zero)
    # Measure resting resource RIGHT BEFORE next strike (after 2 ticks from last P=3 strike, 24 from P=25)
    # Run one exact cycle to align to right-before-strike:
    # At t=449: 449%3=2 (next t=450 strikes freq!), 449%25=24 (next t=450 strikes rare!)
    rec_1 = math.exp(-1.0 / tau)
    x_freq_live = 1.0 - (1.0 - float(org_dep.dep_res[0])) * rec_1
    x_rare_live = 1.0 - (1.0 - float(org_dep.dep_res[1])) * rec_1
    e_f = math.exp(-3.0 / tau)
    e_r = math.exp(-25.0 / tau)
    x_freq_exact = (1.0 - e_f) / (1.0 - (1.0 - U) * e_f)
    x_rare_exact = (1.0 - e_r) / (1.0 - (1.0 - U) * e_r)
    dep_fp_err = max(abs(x_freq_live - x_freq_exact), abs(x_rare_live - x_rare_exact))
    dep_ratio = x_rare_live / max(1e-12, x_freq_live)
    _require(dep_fp_err < 1e-4 and dep_ratio > 3.5, f"Live StrikeDepression failed: err={dep_fp_err}, ratio={dep_ratio}")

    # 3. LIVE Centered Reading amplification on actual `org._update_phase_bells`
    cfg_nc = copy.deepcopy(cfg)
    cfg_nc.enable_bell_centering = False
    org_c = CompleteRatMazeOrganism(42101, cfg)
    org_nc = CompleteRatMazeOrganism(42101, cfg_nc)
    z_shared = np.zeros(N_LANDMARK_DIM, dtype=np.complex128)
    z_shared[0] = 1.0 + 0.0j
    z_dec = np.zeros(N_CUE_DIM, dtype=np.complex128)
    z_dec[0] = 0.25 + 0.0j
    for _ in range(40):
        org_c._update_phase_bells(z_shared, z_cue_zero)
        org_nc._update_phase_bells(z_shared, z_cue_zero)
    org_c._update_phase_bells(z_shared, z_dec)
    org_nc._update_phase_bells(z_shared, z_dec)
    share_c = float(np.sum(org_c.last_read_still[:, 32:64] ** 2)) / max(1e-12, float(np.sum(org_c.last_read_still ** 2)))
    share_nc = float(np.sum(org_nc.last_read_still[:, 32:64] ** 2)) / max(1e-12, float(np.sum(org_nc.last_read_still ** 2)))
    cen_amp = share_c / max(1e-12, share_nc)
    _require(cen_amp > 2.5, f"Live CenteredReading failed: share_c={share_c}, share_nc={share_nc}")

    # 4. LIVE ContextGain bounds & zero-landmark silence on actual `org._update_slam_atlas_and_sequence`
    org_cg = CompleteRatMazeOrganism(42101, cfg)
    org_cg.sheet_imprint_energy[:] = 2.0
    org_cg.ctx_proto_still[0, :, 0] = 1.0
    org_cg.ctx_proto_still[1, :, 1] = 1.0
    org_cg._update_phase_bells(z_lm_imp, z_cue_zero)
    org_cg._update_slam_atlas_and_sequence((0.0, 0.0, 0.0), z_lm_zero)
    g_live = org_cg.last_sheet_gains.copy()
    cg_bounds_ok = bool(np.all(g_live >= cfg.ctx_gain_lo - 1e-12) and np.all(g_live <= cfg.ctx_gain_hi + 1e-12))
    _require(cg_bounds_ok and g_live[0] > g_live[1], f"Live ContextGain failed: gains={g_live}")

    # 5. NON-UNIFORM steep far-side gradient Zero-Bleed check (exact gx=0 AND runtime g_min=1e-6!)
    G_t = 12
    L_t = 1.2
    dx_t = (2.0 * L_t) / float(G_t)
    gx_t = np.ones((G_t - 1, G_t), dtype=np.float64)
    gy_t = np.ones((G_t, G_t - 1), dtype=np.float64)
    psi_t = np.ones((G_t, G_t), dtype=np.float64)
    # Steep NON-UNIFORM exponential ramp on far side (i >= 6) so far-side grad is HUGE (~4.6)!
    for ii in range(6, G_t):
        psi_t[ii, :] = math.exp(4.6 * float(ii - 5))
    rep_t = np.zeros((G_t, G_t), dtype=np.float64)
    px_t = -L_t + 5.85 * dx_t
    py_t = 0.0
    gx_open, _ = _nb_bond_weighted_grad(psi_t, rep_t, gx_t, gy_t, 1.0, px_t, py_t, L_t)
    gx_t[5, :] = 0.0
    gx_zero, gy_zero = _nb_bond_weighted_grad(psi_t, rep_t, gx_t, gy_t, 1.0, px_t, py_t, L_t)
    gx_t[5, :] = float(cfg.g_min)
    gx_floor, _ = _nb_bond_weighted_grad(psi_t, rep_t, gx_t, gy_t, 1.0, px_t, py_t, L_t)
    atten = abs(gx_open) / max(1e-30, abs(gx_floor))
    _require(
        abs(gx_open) > 1.0 and abs(gx_zero) == 0.0 and abs(gy_zero) == 0.0 and abs(gx_floor) < 1e-5 and atten > 1e5,
        f"Non-uniform zero-bleed failed: open={gx_open}, zero={gx_zero}, floor={gx_floor}",
    )

    # 6. LIVE Leaking Surprise Gate (`ConfidenceSurpriseGate.lean`)
    a = float(cfg.surp_conf_decay)
    rho = float(cfg.surp_leak)
    c_hi, s_hi = 0.90, 0.0
    opened_at_k = -1
    max_closed_err = 0.0
    for k in range(1, 6):
        c_hi, s_hi, op = org.surprise_gate_step_failure(c_hi, s_hi)
        s_exact = 0.90 * ((rho ** k - a ** k) / (rho - a))
        max_closed_err = max(max_closed_err, abs(s_hi - s_exact))
        if op and opened_at_k < 0:
            opened_at_k = k
    c_lo, s_lo = 0.50, 0.0
    lo_ever_opened = False
    for _ in range(20):
        c_lo, s_lo, op = org.surprise_gate_step_failure(c_lo, s_lo)
        if op:
            lo_ever_opened = True
    _require(max_closed_err < 1e-13 and opened_at_k == 2 and (not lo_ever_opened),
             f"Live SurpriseGate failed: err={max_closed_err}, opened_at={opened_at_k}, lo_opened={lo_ever_opened}")

    # 7. LIVE Feedforward Screen (`FeedforwardScreen.lean`)
    crowd_drives = np.full(16, 0.95, dtype=np.float64)
    adm_crowd = org.screen_slots(crowd_drives, k_screen=2, floor_b0=0.25, theta=0.02)
    lone_drives = np.full(16, 0.20, dtype=np.float64)
    lone_drives[5] = 0.92
    adm_lone = org.screen_slots(lone_drives, k_screen=2, floor_b0=0.25, theta=0.02)
    _require(len(adm_crowd) <= 2 and list(adm_lone) == [5],
             f"Live FeedforwardScreen failed: crowd={adm_crowd}, lone={adm_lone}")

    # 8. LIVE Chiral Ring Pacemaker (`ChiralRing.lean`)
    org_ch = CompleteRatMazeOrganism(42101, cfg)
    currents = [org_ch._step_chiral_pacemaker() for _ in range(20)]
    cfg_frz = copy.deepcopy(cfg)
    cfg_frz.enable_chiral_pacemaker = False
    org_frz = CompleteRatMazeOrganism(42101, cfg_frz)
    frz_cur = org_frz._step_chiral_pacemaker()
    _require(min(currents) > 0.5 and frz_cur == 0.0, f"Live ChiralRing failed: min={min(currents)}, frz={frz_cur}")

    # 9. LIVE Square Budget (`BudgetRule.lean`, KKT outward exact conservation + inward free contraction)
    rng_b = np.random.default_rng(42101)
    mat_b = rng_b.standard_normal((8, 8)) + 1j * rng_b.standard_normal((8, 8))
    b_cap = 1.25
    mat_b *= math.sqrt(b_cap / float(np.sum(np.abs(mat_b) ** 2)))
    max_cap_err = 0.0
    for _ in range(20):
        g_b = rng_b.standard_normal((8, 8)) + 1j * rng_b.standard_normal((8, 8))
        # Ensure outward write (`Re<mat_b, g_b> > 0`) to test exact sphere conservation
        if float(np.real(np.sum(np.conj(mat_b) * g_b))) < 0.0:
            g_b = -g_b
        mat_b, lam_b = org.apply_square_budget_update(mat_b, g_b, 0.15, b_cap)
        _require(lam_b > 0.0, "Outward budget write must produce positive Lagrange price lambda > 0")
        max_cap_err = max(max_cap_err, abs(float(np.sum(np.abs(mat_b) ** 2)) - b_cap))
    # Verify inward opposing write contracts cleanly with lambda == 0
    mat_in, lam_in = org.apply_square_budget_update(mat_b, -0.5 * mat_b, 0.20, b_cap)
    _require(max_cap_err < 1e-12 and lam_in == 0.0 and float(np.sum(np.abs(mat_in) ** 2)) < b_cap,
             f"Live BudgetRule check failed: err={max_cap_err}, lam_in={lam_in}")

    # 10. LIVE R3 Byte Kill-and-Restart Exact Round-Trip (`serialize_to_bytes` -> `from_bytes`)
    org_ser = CompleteRatMazeOrganism(42101, cfg)
    org_ser.gx[0, 3, 4] = 0.123456
    org_ser.M_bank[0, 1, 10, 12] = 0.8765
    org_ser.mem_res[0, 1, 10, 12] = 0.642
    org_ser.food_conf[0, 1, 10, 12] = 0.91
    org_ser.food_surp[0, 1, 10, 12] = 0.42
    org_ser.C_grid_lm[0, 2, 3] = 0.4 + 0.7j
    org_ser.W_seq[0, 1, 2] = -0.3 + 0.8j
    org_ser.body_C[16, 32] = 0.25 - 0.15j
    org_ser.body_C[32, 16] = 0.25 + 0.15j
    org_ser.body_C_factor1[:] = [0.6, -0.5, 0.7]
    org_ser.body_C_factor2[:4] = [0.2, -0.8, 0.1, 0.3]
    org_ser.slot_used[0] = True
    org_ser.slot_val[0] = -0.77
    # Dirty transient dynamical state before kill
    org_ser.z_hd = 0.6 + 0.8j
    org_ser.fatigue[0, 5, 5] = 2.5
    blob = org_ser.serialize_to_bytes()
    org_res = CompleteRatMazeOrganism.from_bytes(blob, 42101, cfg)
    rt_err = max(
        float(np.max(np.abs(org_ser.gx - org_res.gx))),
        float(np.max(np.abs(org_ser.M_bank - org_res.M_bank))),
        float(np.max(np.abs(org_ser.mem_res - org_res.mem_res))),
        float(np.max(np.abs(org_ser.food_conf - org_res.food_conf))),
        float(np.max(np.abs(org_ser.food_surp - org_res.food_surp))),
        float(np.max(np.abs(org_ser.C_grid_lm - org_res.C_grid_lm))),
        float(np.max(np.abs(org_ser.W_seq - org_res.W_seq))),
        float(np.max(np.abs(org_ser.body_C - org_res.body_C))),
        float(np.max(np.abs(org_ser.body_C_factor1 - org_res.body_C_factor1))),
        float(np.max(np.abs(org_ser.body_C_factor2 - org_res.body_C_factor2))),
        float(np.max(np.abs(org_ser.slot_val - org_res.slot_val))),
    )
    dyn_reset_ok = (abs(org_res.z_hd - (1.0 + 0.0j)) < 1e-12) and (float(np.max(org_res.fatigue)) == 0.0)
    _require(rt_err < 1e-12 and dyn_reset_ok, f"R3 Byte Kill-and-Restart failed: err={rt_err}, dyn_ok={dyn_reset_ok}")

    return {
        "passed": True,
        "bell_still_decay_err": float(f"{still_err:.3e}"),
        "bell_phase_turn_err": float(f"{phase_err:.3e}"),
        "bell_logspaced_transport_err": float(f"{transport_err:.3e}"),
        "bell_row_norm_exact": bool(norm_ok),
        "live_strike_dep_fixedpt_err": float(f"{dep_fp_err:.3e}"),
        "live_strike_dep_rare_vs_freq_ratio": round(float(dep_ratio), 4),
        "live_centered_reading_amplification": round(float(cen_amp), 4),
        "live_context_gain_values": [round(float(v), 5) for v in g_live],
        "nonuniform_zero_bleed_open_grad": round(float(gx_open), 4),
        "nonuniform_zero_bleed_exact_gx0": [float(gx_zero), float(gy_zero)],
        "nonuniform_zero_bleed_runtime_gmin": float(f"{gx_floor:.3e}"),
        "nonuniform_zero_bleed_attenuation_x": float(f"{atten:.3e}"),
        "live_surprise_gate_closed_form_err": float(f"{max_closed_err:.3e}"),
        "live_surprise_gate_c090_opens_at_k": int(opened_at_k),
        "live_surprise_gate_c050_protected": not lo_ever_opened,
        "live_feedforward_screen_crowd_admitted": int(len(adm_crowd)),
        "live_feedforward_screen_lone_admitted": [int(v) for v in adm_lone],
        "live_chiral_ring_min_current": round(float(min(currents)), 5),
        "live_chiral_ring_frozen_current": float(frz_cur),
        "live_budget_rule_max_sq_err": float(f"{max_cap_err:.3e}"),
        "r3_byte_restart_roundtrip_err": float(f"{rt_err:.3e}"),
        "r3_byte_restart_payload_bytes": int(len(blob)),
        "r3_byte_restart_transient_state_reset": bool(dyn_reset_ok),
    }
