"""
Stage 6B Generalized Multi-Floor Sequential Reasoning & Causal Chaining Mind (`d423_engine.py`).

Pure physics, math, and geometry — ZERO AI/ML libraries, ZERO neural networks, ZERO backprop,
ZERO discrete graph search (no queues, heaps, priority queues, or parent pointers), ZERO (x, y)
world GPS, ZERO pickle, ZERO bare `assert` statements, ZERO hardcoded environmental semantics
(the organism receives ONLY an anonymous unit-norm 8D complex `obs["regime_sig"]`!), and ZERO
dead-code pillar invariants (every invariant invokes the EXACT live runtime kernel/method!).

Directly realizes Wave 10 `CausalSequenceChaining.lean` Theorems 1-8:
  1. Dynamic Multi-Floor Fiber-Sheet Carving (`FeedforwardScreen` on anonymous `regime_sig`,
     up to `MAX_FLOORS = 6`): carves new floors on the fly whenever `max_s |<floor_sigs[s], r>|
     < floor_carve_thresh`, inheriting conservative exposure while keeping clean fresh walls
     `gx[s_new] = gy[s_new] ~= 1.0`. Matched init RNG across ALL paired ablation modes!
  2. Learned Symmetric Inter-Floor Portal Conductances (`gamma_portal[s1, s2, i, j]`):
     stamped locally at `(x_hat, y_hat)` upon observed regime transitions `s_prev -> s_new`
     (zero direct reward at portals, zero oracle locations).
  3. Coupled Multi-Floor Product-Graph Screened-Poisson PDE (`_nb_relax_product_graph_field`,
     Wave 10 Theorems 5-8): simultaneously relaxes all `n_carved` floors with intra-floor
     zero-bleed diffusion + inter-floor symmetric portal diffusion `gamma_portal`, CFL step
     strictly inside `2 / (2 D (4 + max_portal_deg) + kappa_max)`, and fused exact per-substep
     multi-floor Lyapunov energy descent verification (`0` violations across every substep!).
  4. Regime-Partitioned Directed Asymmetric Complex STDP Sequence Memory (`W_seq[s]`,
     Wave 10 Theorems 1 & 3): per-floor decaying forward eligibility traces `seq_elig[s]`
     consolidated simultaneously across all floors upon positive reward, PLUS local-only
     rank-1 surprise depression (`_depress_wseq_locally`) preserving unrelated transitions.
  5. Blank-Slate 64-Unit Centered `+/-beta` Boltzmann EP (`body_C(0) = 0`, 15-term A&S 9.7.1
     Bessel `< 1e-14`, `tol = 1e-8`) + Conserving Squared-Coupling Budget (`apply_square_budget_update`)
     + 8-Node Non-Reciprocal Chiral Ring Pacemaker (`_nb_step_chiral_ring`, `I_chiral > 0`)
     + Continuous-ODE Local Surprise Gate (`_nb_apply_surprise_gate_patch`)
     + Zero-(x,y)-GPS Hermitian Oscillator SLAM (`C_grid_lm`, `C_hd_lm`)
     + Full `R3` Zero-Pickle Multi-Floor Byte Kill-and-Restart (`serialize_to_bytes` / `from_bytes`).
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

from d423_world import (  # noqa: E402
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
# Constants: 64-Unit EP Body, 56x56 Multi-Floor Atlas (`MAX_FLOORS = 6`)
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

_BYTES_MAGIC = b"D423ORG1"


# ---------------------------------------------------------------------------
# Numba Kernels: 15-Term A&S 9.7.1 Bessel, Exact +/-beta EP, Product-Graph PDE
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
    """Purely local egocentric whisker bond plasticity on subjective 56x56 floor sheet."""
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
    """Exact strictly-convex single-floor Dirichlet energy (for self-reachability phi)."""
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
    """Single-floor CFL-safe projected diffusion (used for local self-reachability phi[m])."""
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
    """
    Exact strictly-convex K-floor Product-Graph Screened-Poisson Lyapunov energy (`Wave 10 Theorem 5`):
      E_prod(psi) = 0.5*D*sum_{s,nb} g[s]*(psi_s - psi_s')^2
                  + 0.5*D*sum_{s < s', u} gamma[s, s', u]*(psi[s, u] - psi[s', u])^2
                  + 0.5*sum_{s, u} kappa[s, u]*psi[s, u]^2 - sum_{s, u} S[s, u]*psi[s, u]
    """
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
    """
    Exact Coupled K-Floor Product-Graph Screened-Poisson PDE (`Wave 10 Theorems 5-8`):
      - Intra-floor zero-bleed conductance diffusion on EVERY carved floor `s < n_floors`
      - Symmetric inter-floor portal diffusion `D * sum_{s' != s} eff_gamma[s, s', u] * (psi[s', u] - psi[s, u])`
      - Exact CFL step strictly inside Wave 10 Theorem 5 bound:
          `dt <= 1.60 / (2 * D * (4 + max_portal_deg) + max_kappa)`
      - Fused per-substep exact multi-floor Lyapunov energy descent check (`E_cur <= E_prev + tol`)!
    """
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

    # Strictly inside Wave 10 Theorem 5's kernel-proved `2 / (2 D (d_max + 2 gamma_max) + kappa_max)`!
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
    """
    Zero-bleed bond-weighted gradient of Phi = log(psi + eps_log) - beta_r * repel.
    Preserves crisp uphill steering across deep multi-floor chains (psi >> eps_log)
    while honestly realizing Wave 10 Theorem 2's noise floor when psi << eps_log!
    """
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

    grad_x = 0.0
    grad_y = 0.0
    w_sum = 0.0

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
def _nb_stamp_gaussian_bonded(grid, gx, gy, grid_x, grid_y, cx, cy, ci0, cj0, sigma, amp, take_max, max_cap, min_g):
    """Zero-bleed Gaussian stamp: ONLY writes to grid cells connected by an open L-path (>= min_g)."""
    G = grid.shape[0]
    inv_2s2 = 1.0 / (2.0 * sigma * sigma)
    r_cut2 = (3.2 * sigma) ** 2
    for i in range(G):
        dx = grid_x[i, 0] - cx
        dx2 = dx * dx
        if dx2 > r_cut2:
            continue
        for j in range(G):
            dy = grid_y[0, j] - cy
            d2 = dx2 + dy * dy
            if d2 <= r_cut2:
                if (i != ci0 or j != cj0) and (not _nb_open_bond_either_l(gx, gy, ci0, cj0, i, j, min_g)):
                    continue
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
def _nb_stamp_portal_symmetric(
    gamma_portal,
    s_a: int,
    s_b: int,
    gx_a,
    gy_a,
    grid_x,
    grid_y,
    cx: float,
    cy: float,
    ci0: int,
    cj0: int,
    sigma: float,
    amp: float,
    gamma_max: float,
    min_g: float,
) -> float:
    """Stamp symmetric physical inter-floor portal conductance `gamma[s_a, s_b] == gamma[s_b, s_a]`."""
    if s_a == s_b:
        return 0.0
    G = gamma_portal.shape[2]
    inv_2s2 = 1.0 / (2.0 * sigma * sigma)
    r_cut2 = (3.0 * sigma) ** 2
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
                if (i != ci0 or j != cj0) and (not _nb_open_bond_either_l(gx_a, gy_a, ci0, cj0, i, j, min_g)):
                    continue
                val = amp * math.exp(-d2 * inv_2s2)
                cur = gamma_portal[s_a, s_b, i, j]
                nv = cur if cur > val else val
                if nv > gamma_max:
                    nv = gamma_max
                gamma_portal[s_a, s_b, i, j] = nv
                gamma_portal[s_b, s_a, i, j] = nv
                if nv > max_written:
                    max_written = nv
    return max_written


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
) -> tuple[bool, float, float]:
    """
    Exact runtime continuous-ODE Surprise Gate & Synaptic Resource Depression kernel:
      - Charges local `food_surp += chg_rate * mis * c_eff` when expected scent is absent
        and synaptic resource `mem_res > 0.65`.
      - When `food_surp > max(0.45, food_conf)`, opens the Surprise Gate and exponentially
        extinguishes the stale peak within `r_erase = 0.28` (`M_b *= exp(-strength * w_e)`).
      - Returns `(any_opened, open_cx, open_cy)` for local-only cross-floor & `W_seq` cleanup!
    """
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
        r_erase = 0.38
        rad_e = max(5, int(math.ceil(r_erase / dx)))
        ei0 = max(0, open_ci - rad_e)
        ei1 = min(G, open_ci + rad_e + 1)
        ej0 = max(0, open_cj - rad_e)
        ej1 = min(G, open_cj + rad_e + 1)
        inv_2se2 = 1.0 / (2.0 * 0.24 * 0.24)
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
                M_b[ii, jj] = 0.0 if nv < 1e-3 else nv
                food_surp_b[ii, jj] *= 0.10

    return any_opened, open_cx, open_cy


@njit(cache=True, nogil=True)
def _nb_assemble_product_sources(
    source_all,
    kappa_all,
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
    has_decoupled_portal: bool,
    decoupled_scale: float,
    decoupled_portal_map,
    has_seq_wp: bool,
    wp_x: float,
    wp_y: float,
    wp_gain: float,
    grid_x,
    grid_y,
) -> tuple[float, float]:
    """
    Zero-allocation fused multi-floor source & screening assembly across all `n_floors`:
      - Pure Product-Graph Value Field `source_all[0..n_floors-1]` (`Wave 10 Theorems 5-8` EXACT):
        contains STRICTLY ONLY EP-learned positive reward memories (+ optional `W_seq[m]` local
        repeater waypoint on `m`, + optional `decoupled_maxpeak` bridge on floor 0) — ZERO frontier
        curiosity contamination anywhere in `psi`!
      - Separate Local Single-Floor Frontier Exploration Field `source_cur_active` on floor `m`:
        drives systematic exploration ONLY when no learned value/portal/waypoint gradient arrives.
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
            rel_w = 0.72 + 0.28 * (vb / (max_pos_v + 1e-6))
            gains_pos[b] = rel_w * (vb / (0.008 + vb)) * 20.0
        elif vb < -0.004:
            mn = abs(vb) / 0.045
            mags_neg[b] = 1.0 if mn > 1.0 else mn

    pos_source_mass_active = 0.0
    kap_cur_base = 0.10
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
                    if gp > 0.0:
                        s_val += gp * M_bank[s, b, i, j] * mem_res[s, b, i, j] * sg
                    mn = mags_neg[b]
                    if mn > 0.0:
                        tv = mn * M_bank[s, b, i, j]
                        if tv > t_val:
                            t_val = tv
                if is_act and has_decoupled_portal and s == 0:
                    c_loc = decoupled_portal_map[i, j]
                    if c_loc > 1e-4:
                        s_val += decoupled_scale * c_loc * sg
                source_all[s, i, j] = s_val
                if is_act:
                    pos_source_mass_active += s_val
                    kappa_all[s, i, j] = kappa0 + kappa_h * fat + kappa_tox * t_val
                    kappa_cur_active[i, j] = kap_cur_base + kappa_h * fat + kappa_tox * t_val
                    eff_repel_active[i, j] = beta_fat * fat + 1.65 * t_val
                else:
                    kappa_all[s, i, j] = kappa0 + kappa_tox * t_val

    # Optional W_seq forward repeater waypoint on active floor ONLY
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
        if w_sat > 0.20:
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
                        val = source_all[m, i, j] + amp_w * math.exp(-d2 * inv_2s2)
                        source_all[m, i, j] = 36.0 if val > 36.0 else val
            pos_source_mass_active += 0.45 * amp_w

    # Measure local physical inward portal flux into active_floor from coupled upper floors!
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

    # Separate Local Single-Floor Frontier Exploration Source (NEVER contaminates multi-floor `psi`!)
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
# Configuration & Generalized Multi-Floor Sequential Mind
# ---------------------------------------------------------------------------
@dataclass
class D423Config:
    grid_n: int = GRID_N
    map_half_extent: float = MAP_HALF_EXTENT
    max_floors_allowed: int = MAX_FLOORS
    floor_carve_thresh: float = 0.78
    carve_exposure_inherit: float = 0.45
    # Multi-Floor Product-Graph Portal Coupling (Wave 10 Theorems 5-8)
    portal_coupling_mode: str = "full"  # "full" | "none" | "depth1_only" | "decoupled_maxpeak"
    gamma_portal_amp: float = 1.20
    gamma_portal_max: float = 1.25
    gamma_portal_sigma: float = 0.072
    decoupled_portal_gain: float = 88.0
    # Zero-(x,y)-GPS Oscillator SLAM (egocentric relative geometry + local landmark orientation)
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
    wave_kappa_tox: float = 1.40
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
    # Pure-ODE Local Synaptic Resource (`mem_res`) + Continuous-ODE Surprise Gate
    enable_surprise_gate: bool = True
    mem_res_tau_rec: float = 550.0
    mem_res_interlife_rest: float = 1800.0
    mem_res_consume_U: float = 0.98
    mem_res_mismatch_rate: float = 0.015
    surp_conf_decay: float = 0.70
    surp_ode_leak_tau: float = 650.0
    surp_ode_charge_rate: float = 0.72
    surp_ode_erase_rate: float = 18.0
    # Regime-Partitioned Directed Asymmetric Complex STDP Sequence Memory `W_seq` (Wave 10 Thms 1 & 3)
    w_seq_mode: str = "directed_partitioned"  # "directed_partitioned" | "symmetrized" | "terminal_only" | "off"
    w_seq_eta: float = 1.65
    w_seq_elig_decay: float = 0.996
    w_seq_step_decay: float = 0.94
    w_seq_waypoint_gain: float = 32.0
    w_seq_waypoint_ttl: int = 30
    w_seq_max_fro: float = 5.50
    # 8-Node Chiral Ring Pacemaker + Conserving Squared-Coupling Budget
    enable_chiral_pacemaker: bool = True
    chiral_mu: float = 1.00
    chiral_J: float = 0.42
    chiral_dt: float = 0.08
    chiral_substeps: int = 4
    enable_capital_budget: bool = True
    capital_budget_sq: float = 0.96
    # Causal Blank-Slate +/-beta Boltzmann EP (`body_C`)
    ep_enabled: bool = True
    ep_lr: float = 13.00
    ep_beta: float = 0.002
    t_act: float = 0.34
    ep_relax_dt: float = 0.14
    ep_relax_mom: float = 0.74
    ep_relax_max_steps: int = 2600
    ep_relax_tol: float = 1e-8
    ep_elig_gamma: float = 0.56
    # Motor steering & tactile wall clearance
    wave_motor_gain: float = 1.55
    whisker_slide_gain: float = 1.35
    motor_jitter_std: float = 0.018

    def __post_init__(self) -> None:
        _require(16 <= self.grid_n <= 72, "grid_n must be in [16, 72]")
        _require(1 <= self.max_floors_allowed <= MAX_FLOORS, f"max_floors_allowed must be in [1, {MAX_FLOORS}]")
        _require(
            self.portal_coupling_mode in ("full", "none", "depth1_only", "decoupled_maxpeak"),
            f"Invalid portal_coupling_mode: {self.portal_coupling_mode!r}",
        )
        _require(
            self.w_seq_mode in ("directed_partitioned", "symmetrized", "terminal_only", "off"),
            f"Invalid w_seq_mode: {self.w_seq_mode!r}",
        )
        _require(self.ep_beta > 0.0 and self.t_act > 0.0 and self.ep_relax_tol <= 1e-7, "Invalid EP params")
        _require(self.capital_budget_sq > 0.0, "Invalid capital_budget_sq")
        _require(self.grad_eps_log > 0.0, "grad_eps_log must be > 0")


class GeneralizedSequentialMind:
    """
    Stage 6B Unified Zero-(x,y)-GPS Generalized Multi-Floor Sequential Reasoning Mind.
    Always allocates identically sized `MAX_FLOORS` arrays and identical initial RNG
    across ALL ablation modes (strictly matched paired initialization!).
    """

    def __init__(self, seed: int, config: D423Config | None = None):
        self.seed = int(seed)
        self.cfg = copy.deepcopy(config) if config is not None else D423Config()
        self.cfg.__post_init__()
        self.rng = np.random.default_rng([20261129, 74301, self.seed])

        G = int(self.cfg.grid_n)
        M = MAX_FLOORS  # ALWAYS MAX_FLOORS for bit-identical init RNG across paired arms!
        L = float(self.cfg.map_half_extent)
        self.G = G
        self.M = M
        self.L = L
        self.dx = (2.0 * L) / float(G)
        xs = -L + (np.arange(G, dtype=np.float64) + 0.5) * self.dx
        self._grid_x, self._grid_y = np.meshgrid(xs, xs, indexing="ij")

        # 1. Dynamic Floor Carving State (anonymous 8D complex regime_sig -> carved floors)
        self.n_carved: int = 1
        self._floor0_anchored: bool = False
        self.floor_sigs: np.ndarray = np.zeros((M, N_REGIME_DIM), dtype=np.complex128)
        self.active_floor: int = 0
        self.floors_carved_count: int = 0
        self.regime_transitions_count: int = 0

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
        self.decoupled_portal_map = np.zeros((G, G), dtype=np.float64)

        self.psi = np.zeros((M, G, G), dtype=np.float64)
        self.psi_cur = np.full((M, G, G), 1e-4, dtype=np.float64)
        self.phi = np.full((M, G, G), 1e-4, dtype=np.float64)
        self.fatigue = np.zeros((M, G, G), dtype=np.float64)
        self.exposure = np.zeros((M, G, G), dtype=np.float64)
        self.M_bank = np.zeros((M, N_CHEM_BANKS, G, G), dtype=np.float64)
        self.mem_res = np.ones((M, N_CHEM_BANKS, G, G), dtype=np.float64)
        self.food_conf = np.zeros((M, N_CHEM_BANKS, G, G), dtype=np.float64)
        self.food_surp = np.zeros((M, N_CHEM_BANKS, G, G), dtype=np.float64)

        self._source_all = np.zeros((M, G, G), dtype=np.float64)
        self._kappa_all = np.zeros((M, G, G), dtype=np.float64)
        self._nxt_all = np.zeros((M, G, G), dtype=np.float64)
        self._source_cur = np.zeros((G, G), dtype=np.float64)
        self._kappa_cur = np.full((G, G), 0.14, dtype=np.float64)
        self._nxt_cur = np.zeros((G, G), dtype=np.float64)
        self._source_self = np.zeros((G, G), dtype=np.float64)
        self._nxt_phi = np.zeros((G, G), dtype=np.float64)
        self._kappa_phi_buf = np.full((G, G), 0.040, dtype=np.float64)
        self._eff_repel_buf = np.zeros((G, G), dtype=np.float64)

        # 4. Regime-Partitioned Directed Asymmetric Complex STDP Sequence Memory `W_seq`
        self.W_seq = np.zeros((M, N_LANDMARK_DIM, N_LANDMARK_DIM), dtype=np.complex128)
        self._seq_elig = np.zeros((M, N_LANDMARK_DIM, N_LANDMARK_DIM), dtype=np.complex128)
        self._seq_elig_shared = np.zeros((N_LANDMARK_DIM, N_LANDMARK_DIM), dtype=np.complex128)
        self._seq_lm_prev = np.zeros((M, N_LANDMARK_DIM), dtype=np.complex128)
        self._seq_lm_trace = np.zeros((M, N_LM_ISO_DIM), dtype=np.complex128)
        self._seq_has_prev = np.zeros(M, dtype=np.bool_)
        self._last_u_lm = np.zeros(N_LANDMARK_DIM, dtype=np.complex128)
        self._last_lm_amp: float = 0.0
        self._seq_waypoint_xy: tuple[float, float] | None = None
        self._seq_waypoint_ttl: int = 0
        self.w_seq_updates_count: int = 0
        self.w_seq_floor_updates: list[int] = [0] * M
        self.local_wseq_depressions: int = 0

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
        self._last_scents_max = np.zeros(N_CHEM_BANKS, dtype=np.float64)
        self._v_banks_cache = np.zeros(N_CHEM_BANKS, dtype=np.float64)
        self._v_banks_dirty: bool = True

        # 6. 8-Node Non-Reciprocal Chiral Ring Pacemaker (`ChiralRing.lean`)
        ks = np.arange(N_CHIRAL_RING, dtype=np.float64)
        self.chiral_p: np.ndarray = np.exp(-1j * (2.0 * math.pi / float(N_CHIRAL_RING)) * ks)
        self.last_chiral_current: float = 0.0
        self.min_chiral_current: float = 1e9
        self.chiral_ticks_measured: int = 0
        self.max_capital_sq_observed: float = 0.0

        # 7. Runtime Diagnostics & Organ Activation Counters
        self.step_count: int = 0
        self._life_tick: int = 0
        self.think_streak: int = 0
        self.last_mode: str = "think"
        self.last_wave_rel_res: float = 1.0
        self.last_portal_flux_in: float = 0.0
        self.portals_learned_count: int = 0
        self.product_graph_substeps: int = 0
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
        """Hermitian 64x64 coupling matrix with Motor <-> Hidden strictly 0.0+0.0j at t=0."""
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
    # Core Pure-Physics Laws (ALL invoked directly by live step/consequence!)
    # ------------------------------------------------------------------
    def apply_square_budget_update(
        self,
        mat: np.ndarray,
        gain: np.ndarray,
        lr: float,
        b_cap_sq: float,
    ) -> tuple[np.ndarray, float]:
        """Exact `BudgetRule.lean` squared-coupling conservation with KKT Lagrange price."""
        sq_cur = float(np.sum(np.abs(mat) ** 2))
        if sq_cur >= b_cap_sq - 1e-12 and sq_cur > 1e-12:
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
        if not self.cfg.enable_chiral_pacemaker:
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

    def _depress_wseq_locally(self, floor_idx: int, u_target: np.ndarray) -> bool:
        """
        Local-only rank-1 surprise depression on `W_seq[floor_idx]`:
        removes ONLY incoming sequence transitions targeting `u_target` while
        preserving 100% of all orthogonal transitions (`||P_perp W_seq||_F` unchanged!).
        """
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

    # ------------------------------------------------------------------
    # Full R3 Zero-Pickle Multi-Floor Byte Serialization
    # ------------------------------------------------------------------
    def _persisted_arrays_dict(self) -> dict[str, np.ndarray]:
        return {
            "floor_sigs": np.ascontiguousarray(self.floor_sigs, dtype=np.complex128),
            "gx": np.ascontiguousarray(self.gx, dtype=np.float64),
            "gy": np.ascontiguousarray(self.gy, dtype=np.float64),
            "gamma_portal": np.ascontiguousarray(self.gamma_portal, dtype=np.float64),
            "decoupled_portal_map": np.ascontiguousarray(self.decoupled_portal_map, dtype=np.float64),
            "M_bank": np.ascontiguousarray(self.M_bank, dtype=np.float64),
            "mem_res": np.ascontiguousarray(self.mem_res, dtype=np.float64),
            "food_conf": np.ascontiguousarray(self.food_conf, dtype=np.float64),
            "food_surp": np.ascontiguousarray(self.food_surp, dtype=np.float64),
            "exposure": np.ascontiguousarray(self.exposure, dtype=np.float64),
            "W_seq": np.ascontiguousarray(self.W_seq, dtype=np.complex128),
            "C_grid_lm": np.ascontiguousarray(self.C_grid_lm, dtype=np.complex128),
            "C_hd_lm": np.ascontiguousarray(self.C_hd_lm, dtype=np.complex128),
            "body_C": np.ascontiguousarray(self.body_C, dtype=np.complex128),
        }

    def serialize_to_bytes(self) -> bytes:
        """
        Serialize ALL learned multi-floor persistent parameters (`n_carved`, `floor_sigs`,
        `gx`, `gy`, `gamma_portal`, `decoupled_portal_map`, `M_bank`, `mem_res`, `food_conf`,
        `food_surp`, `exposure`, `W_seq`, `C_grid_lm`, `C_hd_lm`, `body_C`).
        Strictly discards ALL transient dynamical state (`z_hd`, `z_grid`, `z_body`, `psi`,
        `phi`, `fatigue`, `elig_ep`, `_seq_elig`, `chiral_p`, `active_floor`). ZERO pickle!
        """
        arrays = self._persisted_arrays_dict()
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
            "n_carved": int(self.n_carved),
            "floor0_anchored": bool(self._floor0_anchored),
            "max_capital_sq_observed": float(self.max_capital_sq_observed),
            "arrays": manifest_entries,
        }
        hdr_bytes = json.dumps(header, sort_keys=True, separators=(",", ":")).encode("utf-8")
        payload = _BYTES_MAGIC + struct.pack("<I", len(hdr_bytes)) + hdr_bytes + b"".join(chunks)
        return zlib.compress(payload, level=6)

    @classmethod
    def from_bytes(cls, blob: bytes, seed: int, config: D423Config | None = None) -> "GeneralizedSequentialMind":
        """Reconstruct organism from compressed multi-floor bytes onto a BRAND-NEW dynamical state!"""
        raw = zlib.decompress(blob)
        _require(raw[:8] == _BYTES_MAGIC, "Invalid D423 serialized organism magic header")
        hdr_len = int(struct.unpack("<I", raw[8:12])[0])
        header = json.loads(raw[12 : 12 + hdr_len].decode("utf-8"))
        data_start = 12 + hdr_len

        org = cls(seed, config)
        _require(int(header["G"]) == org.G and int(header["M"]) == org.M, "Serialized atlas shape mismatch")
        org.n_carved = int(header["n_carved"])
        org._floor0_anchored = bool(header["floor0_anchored"])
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

    def verify_byte_roundtrip_against(self, other: "GeneralizedSequentialMind") -> float:
        """Compute exact max absolute error across EVERY persisted array + n_carved."""
        _require(self.n_carved == other.n_carved, f"n_carved mismatch: {self.n_carved} vs {other.n_carved}")
        a1 = self._persisted_arrays_dict()
        a2 = other._persisted_arrays_dict()
        _require(set(a1.keys()) == set(a2.keys()), "Persisted array key mismatch")
        max_err = 0.0
        for k in sorted(a1.keys()):
            err = float(np.max(np.abs(a1[k] - a2[k])))
            if err > max_err:
                max_err = err
        return max_err

    # ------------------------------------------------------------------
    # Life Transitions & Readouts
    # ------------------------------------------------------------------
    def begin_new_life(self, *, clear_fatigue: bool = True) -> None:
        if clear_fatigue:
            self.fatigue.fill(0.0)
        rec_rest = math.exp(-float(self.cfg.mem_res_interlife_rest) / max(1.0, float(self.cfg.mem_res_tau_rec)))
        self.mem_res = 1.0 - (1.0 - self.mem_res) * rec_rest
        self.elig_ep.fill(0.0)
        self._seq_elig.fill(0.0)
        self._seq_elig_shared.fill(0.0)
        self._seq_lm_trace.fill(0.0)
        self._seq_has_prev.fill(False)
        self._seq_waypoint_xy = None
        self._seq_waypoint_ttl = 0
        self._life_tick = 0
        self.think_streak = 0
        self.last_wave_rel_res = 1.0
        self._last_executed = False
        self._last_scents_max.fill(0.0)
        # Re-seed PDE cleanly on life reset (psi=0.0 exact so zero-source sheets remain strictly 0!)
        self.psi.fill(0.0)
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
    # Subsystem 1: Dynamic Floor Carving (`FeedforwardScreen` on `regime_sig`)
    # ------------------------------------------------------------------
    def _resolve_active_floor_and_portals(self, regime_sig: np.ndarray) -> int:
        r_nrm = float(np.linalg.norm(regime_sig))
        r_u = (regime_sig / r_nrm) if r_nrm > 1e-12 else np.array([1.0] + [0.0] * (N_REGIME_DIM - 1), dtype=np.complex128)

        if not self._floor0_anchored:
            self.floor_sigs[0] = r_u
            self.n_carved = 1
            self.active_floor = 0
            self._floor0_anchored = True
            return 0

        s_prev = int(self.active_floor)
        best_s = 0
        best_ov = -1.0
        for s in range(self.n_carved):
            ov = float(abs(np.vdot(self.floor_sigs[s], r_u)))
            if ov > best_ov:
                best_ov = ov
                best_s = s

        if best_ov >= float(self.cfg.floor_carve_thresh):
            new_floor = best_s
        elif self.n_carved < int(self.cfg.max_floors_allowed):
            new_floor = int(self.n_carved)
            self.floor_sigs[new_floor] = r_u
            self.n_carved += 1
            self.floors_carved_count += 1
            # Inherit conservative exposure while keeping clean fresh walls gx[new_floor] ~= 1.0!
            self.exposure[new_floor] = np.maximum(
                self.exposure[new_floor],
                float(self.cfg.carve_exposure_inherit) * self.exposure[s_prev],
            )
            self.fatigue[new_floor].fill(0.0)
            self.psi[new_floor].fill(0.0)
            self.psi_cur[new_floor].fill(1e-4)
        else:
            new_floor = best_s

        if new_floor != s_prev:
            self.active_floor = new_floor
            self.regime_transitions_count += 1
            # Learn symmetric physical inter-floor portal conductance strictly locally at (x_hat, y_hat)!
            # Skip portal stamping on life tick 1 (respawn resets regime back to 0 at Start, not a transition!)
            if self._life_tick > 1:
                ci_s, cj_s = self._pos_to_cell(self.x_hat, self.y_hat)
                written = _nb_stamp_portal_symmetric(
                    self.gamma_portal,
                    s_prev,
                    new_floor,
                    self.gx[s_prev],
                    self.gy[s_prev],
                    self._grid_x,
                    self._grid_y,
                    self.x_hat,
                    self.y_hat,
                    ci_s,
                    cj_s,
                    float(self.cfg.gamma_portal_sigma),
                    float(self.cfg.gamma_portal_amp),
                    float(self.cfg.gamma_portal_max),
                    0.25,
                )
                if written > 1e-6:
                    self.portals_learned_count += 1
                # Also record static portal map for the `decoupled_maxpeak` ablation mode (`SQ3`)
                _nb_stamp_gaussian_bonded(
                    self.decoupled_portal_map,
                    self.gx[s_prev],
                    self.gy[s_prev],
                    self._grid_x,
                    self._grid_y,
                    self.x_hat,
                    self.y_hat,
                    ci_s,
                    cj_s,
                    0.062,
                    1.0,
                    True,
                    1.5,
                    0.25,
                )
            self.fatigue[new_floor].fill(0.0)
            self.last_wave_rel_res = 1.0
            self._seq_waypoint_xy = None
            self._seq_waypoint_ttl = 0

        return int(self.active_floor)

    def _build_effective_gamma_and_decoupled(self, v_banks: np.ndarray) -> tuple[bool, float]:
        """Populate `self._eff_gamma_buf` according to `portal_coupling_mode`."""
        K = int(self.n_carved)
        mode = str(self.cfg.portal_coupling_mode)
        self._eff_gamma_buf[:K, :K].fill(0.0)

        if mode == "full":
            if K > 1:
                self._eff_gamma_buf[:K, :K] = self.gamma_portal[:K, :K]
            return False, 0.0

        if mode == "none":
            return False, 0.0

        if mode == "depth1_only":
            # Only couple portals incident to a floor directly carrying positive learned reward memory!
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
            return False, 0.0

        # mode == "decoupled_maxpeak" (reproduces d422 Theorem-4 static bridge for SQ3!)
        if self.active_floor == 0 and K >= 2:
            v_upper_peak = 0.0
            for s in range(1, K):
                for b in range(N_CHEM_BANKS):
                    if v_banks[b] > 0.004:
                        pk = float(np.max(self.M_bank[s, b] * self.mem_res[s, b])) * float(v_banks[b])
                        if pk > v_upper_peak:
                            v_upper_peak = pk
            if v_upper_peak > 1e-4 and float(np.max(self.decoupled_portal_map)) > 0.05:
                return True, float(self.cfg.decoupled_portal_gain) * min(1.0, v_upper_peak / 0.008)
        return False, 0.0

    # ------------------------------------------------------------------
    # Subsystem 2: Zero-(x,y)-GPS Oscillator SLAM & Partitioned `W_seq`
    # ------------------------------------------------------------------
    def _update_slam_and_sequence(
        self,
        ego_odom: tuple[float, float, float],
        z_lm: np.ndarray,
    ) -> None:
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
        z_lm_norm = float(np.linalg.norm(z_lm))
        if z_lm_norm > 1e-9:
            self._last_u_lm = z_lm / z_lm_norm
        else:
            self._last_u_lm.fill(0.0 + 0.0j)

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

    def _update_sequence_memory_and_waypoint(self, z_lm: np.ndarray) -> None:
        """
        Regime-partitioned directed complex STDP eligibility + local forward repeater readout
        (`Wave 10 Theorems 1 & 3`). Pure continuous physics (fatigue-gated, zero discrete visited list!).
        """
        cfg = self.cfg
        m = int(self.active_floor)
        self._seq_elig *= float(cfg.w_seq_elig_decay)
        self._seq_elig_shared *= float(cfg.w_seq_elig_decay)

        if self._seq_waypoint_ttl > 0:
            self._seq_waypoint_ttl -= 1
            if self._seq_waypoint_ttl == 0:
                self._seq_waypoint_xy = None
        if self._seq_waypoint_xy is not None:
            if math.hypot(self._seq_waypoint_xy[0] - self.x_hat, self._seq_waypoint_xy[1] - self.y_hat) < 0.12:
                self._seq_waypoint_xy = None
                self._seq_waypoint_ttl = 0

        if cfg.w_seq_mode == "off":
            return

        z_iso = z_lm[0:N_LM_ISO_DIM]
        lm_amp = float(np.linalg.norm(z_iso))
        z_lm_norm = float(np.linalg.norm(z_lm))

        # 1. Record purely forward first-visit transitions into floor `m`'s partitioned eligibility trace
        #    using continuous complex familiarity trace + Widrow-Hoff dead-end overwrite (ZERO discrete lists!)
        if lm_amp > 0.48 and z_lm_norm > 1e-9:
            u_cur = z_lm / z_lm_norm
            u_cur_iso = z_iso / lm_amp
            fam_cur = float(abs(np.vdot(self._seq_lm_trace[m], u_cur_iso)))
            if self._seq_has_prev[m]:
                ov = float(abs(np.vdot(self._seq_lm_prev[m, 0:N_LM_ISO_DIM], u_cur[0:N_LM_ISO_DIM])))
                if ov < 0.45:
                    if fam_cur < 0.35:
                        prev_u = self._seq_lm_prev[m]
                        prev_out = self._seq_elig[m] @ prev_u
                        step_outer = np.outer(u_cur - 0.90 * prev_out, np.conj(prev_u))
                        self._seq_elig[m] = float(cfg.w_seq_step_decay) * self._seq_elig[m] + step_outer
                        prev_out_sh = self._seq_elig_shared @ prev_u
                        step_outer_sh = np.outer(u_cur - 0.90 * prev_out_sh, np.conj(prev_u))
                        self._seq_elig_shared = float(cfg.w_seq_step_decay) * self._seq_elig_shared + step_outer_sh
                        self._seq_lm_trace[m] = self._seq_lm_trace[m] + u_cur_iso
                    self._seq_lm_prev[m] = u_cur.copy()
            else:
                self._seq_lm_prev[m] = u_cur.copy()
                self._seq_has_prev[m] = True
                if fam_cur < 0.35:
                    self._seq_lm_trace[m] = self._seq_lm_trace[m] + u_cur_iso

        # 2. Local forward repeater readout from `W_seq[m]`
        if lm_amp > 0.34 and z_lm_norm > 1e-9 and float(np.linalg.norm(self.W_seq[m])) > 0.08:
            z_probe = z_lm / z_lm_norm
            z_pred = self.W_seq[m] @ z_probe
            p_iso = z_pred[0:N_LM_ISO_DIM]
            p_n = float(np.linalg.norm(p_iso))
            if p_n > 0.14:
                u_next = p_iso / p_n
                z_grid_next = self.C_grid_lm @ u_next
                fam_n = float(np.linalg.norm(z_grid_next)) / 2.0
                if fam_n > 0.42:
                    z_grid_next_u = z_grid_next / np.maximum(1e-9, np.abs(z_grid_next))
                    wx, wy = _decode_grid_phase(z_grid_next_u, self.L)
                    if math.hypot(wx - self.x_hat, wy - self.y_hat) > 0.13:
                        self._seq_waypoint_xy = (wx, wy)
                        self._seq_waypoint_ttl = int(cfg.w_seq_waypoint_ttl)

    # ------------------------------------------------------------------
    # Subsystem 3: Multi-Floor Colony Stamping & Continuous-ODE Surprise Gate
    # ------------------------------------------------------------------
    def _update_colony_maps_and_surprise(
        self,
        scents: np.ndarray,
        v_banks: np.ndarray,
        r_scent: float = 0.28,
    ) -> tuple[np.ndarray, np.ndarray]:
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
                        # Open-region cross-floor consistency: ONLY stamp onto another carved floor `s`
                        # if the organism ALREADY physically visited `(ci_o, cj_o)` on floor `s`
                        # (`exposure[s] > 0.30`, strictly bonded => ZERO leak behind any sealed door!).
                        for s_other in range(self.n_carved):
                            if s_other != m and float(self.exposure[s_other, ci_o, cj_o]) > 0.30:
                                _nb_stamp_gaussian_bonded(
                                    self.M_bank[s_other, b], self.gx[s_other], self.gy[s_other],
                                    self._grid_x, self._grid_y,
                                    ox_s, oy_s, ci_o, cj_o, 0.056, amp, True, 1.5, 0.30,
                                )
                        i0 = max(0, ci_o - 2)
                        i1 = min(self.G, ci_o + 3)
                        j0 = max(0, cj_o - 2)
                        j1 = min(self.G, cj_o + 3)
                        self.mem_res[m, b, i0:i1, j0:j1] = 1.0 - 0.35 * (1.0 - self.mem_res[m, b, i0:i1, j0:j1])
                        if float(v_banks[b]) > 0.003 or s_max > 0.40:
                            a = float(self.cfg.surp_conf_decay)
                            self.food_conf[m, b, i0:i1, j0:j1] = a * self.food_conf[m, b, i0:i1, j0:j1] + (1.0 - a)
                            self.food_surp[m, b, i0:i1, j0:j1] *= 0.20
            else:
                if float(v_banks[b]) > 0.004:
                    opened_gate, open_cx, open_cy = _nb_apply_surprise_gate_patch(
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
                        # Erase matching stale local peak on any other carved floor at the exact vanished spot
                        oc_i, oc_j = self._pos_to_cell(open_cx, open_cy)
                        rad_e = max(4, int(math.ceil(0.28 / self.dx)))
                        ei0, ei1 = max(0, oc_i - rad_e), min(self.G, oc_i + rad_e + 1)
                        ej0, ej1 = max(0, oc_j - rad_e), min(self.G, oc_j + rad_e + 1)
                        for s_other in range(self.n_carved):
                            if s_other != m:
                                self.M_bank[s_other, b, ei0:ei1, ej0:ej1] *= 0.0
                        # Clear stale pre-erasure PDE wave immediately and refresh ONLY active floor `m`'s
                        # frontier curiosity (NEVER erase other floors' open-region exposure memory!).
                        self.psi.fill(0.0)
                        self.exposure[m] *= 0.20
                        _nb_stamp_gaussian(
                            self.exposure[m], self._grid_x, self._grid_y,
                            self.x_hat, self.y_hat, 0.20, 2.8, False, 4.2,
                        )
                        # LOCAL-ONLY surprise depression on W_seq[m] (NEVER zero-fill entire matrix!)
                        if self._last_lm_amp > 0.14:
                            self._depress_wseq_locally(m, self._last_u_lm)
                        self._seq_waypoint_xy = None
                        self._seq_waypoint_ttl = 0
                        self.last_wave_rel_res = 1.0

        self._last_dom_bank = dom_bank if dom_smax > 0.12 else -1
        self._last_scents_max = s_max_cur.copy()
        return scent_ego_x, scent_ego_y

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
        regime_sig = np.asarray(obs["regime_sig"], dtype=np.complex128)

        # 0. Advance 8-Node Non-Reciprocal Chiral Ring Pacemaker (`ChiralRing.lean`)
        i_chiral = self._step_chiral_pacemaker()
        if self.cfg.enable_chiral_pacemaker:
            pm_phase = float(self.chiral_p[0].real) / max(1e-9, abs(self.chiral_p[0]))
            pm_curiosity_mod = min(1.35, max(0.0, i_chiral / 0.80)) * (1.0 + 0.12 * pm_phase)
        else:
            pm_curiosity_mod = 0.08
        cpg_drive = 0.12 + 0.88 * min(1.0, max(0.0, i_chiral / 0.50))

        # 1. Zero-(x,y)-GPS Oscillator SLAM -> Dynamic Floor Carving & Symmetric Portal Learning -> W_seq
        self._update_slam_and_sequence(ego_odom, z_lm)
        m = self._resolve_active_floor_and_portals(regime_sig)
        self._update_sequence_memory_and_waypoint(z_lm)

        # 2. Local Egocentric Whisker Bond Plasticity on Active Floor `m`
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

        # 3. Update Visit-Fatigue & Zero-Bleed Bonded Subjective Exposure on Active Floor `m`
        fat_decay = math.exp(-1.0 / max(1.0, float(self.cfg.fatigue_tau)))
        self.fatigue[m] *= fat_decay
        si, sj = self._pos_to_cell(self.x_hat, self.y_hat)
        _nb_stamp_gaussian_bonded(
            self.fatigue[m], self.gx[m], self.gy[m], self._grid_x, self._grid_y,
            self.x_hat, self.y_hat, si, sj, float(self.cfg.fatigue_sigma), float(self.cfg.fatigue_alpha), False, 4.0, 0.35,
        )
        _nb_stamp_gaussian_bonded(
            self.exposure[m], self.gx[m], self.gy[m], self._grid_x, self._grid_y,
            self.x_hat, self.y_hat, si, sj, float(self.cfg.exposure_sigma), float(self.cfg.exposure_rate), False, 4.2, 0.35,
        )

        # 4. Learned Bank Valences + Multi-Floor Colony Stamping + Pure-ODE Surprise Gate
        v_banks_eff = self.read_learned_bank_valences()
        scent_ego_x, scent_ego_y = self._update_colony_maps_and_surprise(scents, v_banks_eff)

        # 5. Assemble Effective Inter-Floor Portal Coupling Matrix `eff_gamma`
        has_decoupled, decoupled_scale = self._build_effective_gamma_and_decoupled(v_banks_eff)

        # 6. Relax Self-Reachability `phi[m]` & Coupled Multi-Floor Product-Graph PDE `psi[0:n_carved]`!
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

        has_wp = bool(self.cfg.w_seq_mode != "off" and self._seq_waypoint_xy is not None)
        wp_x = float(self._seq_waypoint_xy[0]) if has_wp else 0.0
        wp_y = float(self._seq_waypoint_xy[1]) if has_wp else 0.0

        _, portal_flux_in = _nb_assemble_product_sources(
            self._source_all,
            self._kappa_all,
            self._source_cur,
            self._kappa_cur,
            self._eff_repel_buf,
            self.M_bank,
            self.mem_res,
            self.fatigue,
            self.exposure,
            self.phi[m],
            self.psi,
            self._eff_gamma_buf,
            v_banks_eff,
            int(self.n_carved),
            m,
            float(self.cfg.fatigue_satiety_rate),
            float(self.cfg.curiosity_source_gain),
            float(pm_curiosity_mod),
            float(self.cfg.wave_kappa0),
            float(self.cfg.wave_kappa_h),
            float(self.cfg.wave_kappa_tox),
            float(self.cfg.fatigue_beta_grad),
            has_decoupled,
            float(decoupled_scale),
            self.decoupled_portal_map,
            has_wp,
            wp_x,
            wp_y,
            float(self.cfg.w_seq_waypoint_gain),
            self._grid_x,
            self._grid_y,
        )

        # On initial cold-start think ticks when multi-floor value sources exist, relax
        # `wave_substeps_multifloor_init` substeps so 2-floor and 3-floor waves equilibrate
        # cleanly across all portals BEFORE the organism takes its first movement step!
        if mode == "think" and self._life_tick <= 2 and self.n_carved >= 2:
            if float(np.max(self._source_all[:self.n_carved])) > 1e-6:
                n_sub = int(self.cfg.wave_substeps_multifloor_init)

        _, rel_res, viol_psi, _, _ = _nb_relax_product_graph_field(
            self.psi,
            self._nxt_all,
            self.gx,
            self.gy,
            self._eff_gamma_buf,
            float(self.cfg.wave_diff_D),
            self._kappa_all,
            self._source_all,
            int(self.n_carved),
            float(self.cfg.wave_dt_max),
            n_sub,
            True,
        )
        n_sub_cur = 36 if (mode == "think" and self._life_tick <= 2) else max(6, min(18, n_sub // 2))
        viol_cur, _ = _nb_relax_single_floor_field(
            self.psi_cur[m], self._nxt_cur, self.gx[m], self.gy[m], float(self.cfg.wave_diff_D),
            self._kappa_cur, self._source_cur, float(self.cfg.wave_dt_max), n_sub_cur, True,
        )
        self.last_portal_flux_in = float(portal_flux_in)
        self.product_graph_substeps += int(n_sub)
        self.lyapunov_violations += int(viol_psi + viol_phi + viol_cur)
        self.lyapunov_substeps_checked += int(n_sub + n_sub_phi + n_sub_cur)
        self.last_wave_rel_res = float(rel_res)

        # 7. Zero-Bleed Bond-Weighted Log-Potential Gradient (Pure Value `psi` vs Local Exploration `psi_cur`)
        #    Note: |Delta log(psi)| ~= sqrt(kappa0/D) ~= 0.17/cell; beta_r = 0.60 keeps fatigue
        #    strong enough to unstick any corner stall while letting `psi` steer cleanly through hubs!
        gx_v, gy_v = _nb_bond_weighted_grad(
            self.psi[m], self._eff_repel_buf, self.gx[m], self.gy[m], 0.60,
            self.x_hat, self.y_hat, self.L, float(self.cfg.grad_eps_log),
        )
        gv_mag = math.hypot(gx_v, gy_v)
        gx_c, gy_c = _nb_bond_weighted_grad(
            self.psi_cur[m], self._eff_repel_buf, self.gx[m], self.gy[m], 1.0,
            self.x_hat, self.y_hat, self.L, 1e-12,
        )
        gc_mag = math.hypot(gx_c, gy_c)

        psi_self = float(self.psi[m, si, sj])
        val_pres = psi_self / (psi_self + 10.0 * float(self.cfg.grad_eps_log))
        w_val = val_pres * min(1.0, gv_mag / 0.03)

        vx_u = (gx_v / gv_mag) if gv_mag > 1e-9 else 0.0
        vy_u = (gy_v / gv_mag) if gv_mag > 1e-9 else 0.0
        cx_u = (gx_c / gc_mag) if gc_mag > 1e-9 else 0.0
        cy_u = (gy_c / gc_mag) if gc_mag > 1e-9 else 0.0

        gx_w = w_val * vx_u + (1.0 - w_val) * cx_u
        gy_w = w_val * vy_u + (1.0 - w_val) * cy_u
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

        # 8. Tactile Whisker Clearance
        wx_clear = 0.0
        wy_clear = 0.0
        for k in range(N_WHISKERS):
            ck = max(0.0, min(1.0, 1.0 - float(w_dists[k]) / w_range))
            if ck > 0.36:
                push = ((ck - 0.36) / 0.64) ** 2
                wx_clear -= push * float(BODY_RAY_DIRS[k, 0])
                wy_clear -= push * float(BODY_RAY_DIRS[k, 1])

        if float(w_dists[0]) < 0.085:
            left_open = float(w_dists[1]) + float(w_dists[2]) + 0.5 * float(w_dists[3])
            right_open = float(w_dists[7]) + float(w_dists[6]) + 0.5 * float(w_dists[5])
            wy_clear += 1.05 if left_open >= right_open else -1.05
            if float(w_dists[1]) < 0.11 and float(w_dists[7]) < 0.11:
                k_open = int(np.argmax(w_dists))
                wx_clear += 1.20 * float(BODY_RAY_DIRS[k_open, 0])
                wy_clear += 1.20 * float(BODY_RAY_DIRS[k_open, 1])

        des_ego_x = float(self.cfg.wave_motor_gain) * wave_ego_x + float(self.cfg.whisker_slide_gain) * wx_clear
        des_ego_y = float(self.cfg.wave_motor_gain) * wave_ego_y + float(self.cfg.whisker_slide_gain) * wy_clear

        # 9. Couple into 64-Unit Energy-Based Local EP Network (`body_C`)
        drive = np.zeros(N_BODY, dtype=np.complex128)
        scent_any = False
        for b in range(N_CHEM_BANKS):
            sm = math.hypot(float(scent_ego_x[b]), float(scent_ego_y[b]))
            if sm > 1e-5:
                scent_any = True
                ang_b = math.atan2(float(scent_ego_y[b]), float(scent_ego_x[b]))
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
            "active_floor": int(self.active_floor),
            "n_carved": int(self.n_carved),
            "wave_rel_res": float(self.last_wave_rel_res),
            "chiral_current": float(self.last_chiral_current),
        }

    # ------------------------------------------------------------------
    # Subsystem 4: Strictly Sanitized Consequence -> Exact +/-beta EP & Partitioned W_seq
    # ------------------------------------------------------------------
    def observe_consequence(self, cons_sanitized: dict[str, Any]) -> None:
        verify_sanitized_cons(cons_sanitized)
        shock = float(cons_sanitized["outcome_shock"])
        m = int(self.active_floor)
        dom_b = int(self._last_dom_bank)

        # 1. Pure-ODE local synaptic resource spend upon consuming a positive reward
        if shock > 0.05 and dom_b >= 0:
            ci_c, cj_c = self._pos_to_cell(self.x_hat, self.y_hat)
            # Lock the rewarding peak crisply on the active floor (+ any floor that already visited here!)
            _nb_stamp_gaussian_bonded(
                self.M_bank[m, dom_b], self.gx[m], self.gy[m], self._grid_x, self._grid_y,
                self.x_hat, self.y_hat, ci_c, cj_c, 0.058, 1.25, True, 1.5, 0.30,
            )
            for s_other in range(self.n_carved):
                if s_other != m and float(self.exposure[s_other, ci_c, cj_c]) > 0.30:
                    _nb_stamp_gaussian_bonded(
                        self.M_bank[s_other, dom_b], self.gx[s_other], self.gy[s_other],
                        self._grid_x, self._grid_y,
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

        # 2. Reward-gated Consolidation on `W_seq` (`Wave 10 Theorems 1 & 3`)
        w_mode = str(self.cfg.w_seq_mode)
        if w_mode != "off" and shock > 0.15:
            scale_r = float(self.cfg.w_seq_eta) * min(0.8, shock)
            if w_mode == "terminal_only":
                # Reproduces the exact d422 Theorem-1 obstruction: flushes ONLY into active_floor!
                if float(np.linalg.norm(self._seq_elig_shared)) > 1e-9:
                    self.W_seq[m] = self.W_seq[m] + scale_r * self._seq_elig_shared
                    wf = float(np.linalg.norm(self.W_seq[m]))
                    if wf > float(self.cfg.w_seq_max_fro):
                        self.W_seq[m] *= float(self.cfg.w_seq_max_fro) / wf
                    self.w_seq_updates_count += 1
                    self.w_seq_floor_updates[m] += 1
            else:
                # Regime-partitioned consolidation into ALL floors with non-zero `seq_elig[s]`!
                for s in range(self.n_carved):
                    if float(np.linalg.norm(self._seq_elig[s])) > 1e-9:
                        self.W_seq[s] = self.W_seq[s] + scale_r * self._seq_elig[s]
                        if w_mode == "symmetrized":
                            orig_fro = float(np.linalg.norm(self.W_seq[s]))
                            w_sym = 0.5 * (self.W_seq[s] + np.conj(self.W_seq[s].T))
                            sym_fro = float(np.linalg.norm(w_sym))
                            if sym_fro > 1e-12:
                                self.W_seq[s] = w_sym * (orig_fro / sym_fro)
                            else:
                                self.W_seq[s] = w_sym
                        wf = float(np.linalg.norm(self.W_seq[s]))
                        if wf > float(self.cfg.w_seq_max_fro):
                            self.W_seq[s] *= float(self.cfg.w_seq_max_fro) / wf
                        self.w_seq_updates_count += 1
                        self.w_seq_floor_updates[s] += 1
            self._seq_elig.fill(0.0 + 0.0j)
            self._seq_elig_shared.fill(0.0 + 0.0j)

        if not self.cfg.ep_enabled:
            return

        # 3. Body EP Eligibility Accumulation & Hermitian Update under `BudgetRule.lean`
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

            if self.cfg.enable_capital_budget:
                mh_new = mh_cur.copy()
                b_per_bank = float(self.cfg.capital_budget_sq) / float(N_CHEM_BANKS)
                for b_idx in range(N_CHEM_BANKS):
                    h0 = b_idx * 8
                    h1 = (b_idx + 1) * 8
                    mh_new[:, h0:h1], _ = self.apply_square_budget_update(
                        mh_cur[:, h0:h1], g_mh[:, h0:h1], float(self.cfg.ep_lr), b_per_bank
                    )
            else:
                mh_new = mh_cur + float(self.cfg.ep_lr) * g_mh
                nf = float(np.linalg.norm(mh_new))
                if nf > 3.8:
                    mh_new *= 3.8 / nf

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


# ---------------------------------------------------------------------------
# Non-Vacuous Runtime-Exact Invariant Suite (ZERO Dead-Code Invariants!)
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


def run_ep_gradcheck(seed: int = 42301) -> dict[str, Any]:
    """Verify exact centered +/-beta Boltzmann EP contrast against central finite differences (`eps = 1e-6`)."""
    rng = np.random.default_rng([20261129, 84301, int(seed)])
    org = GeneralizedSequentialMind(seed)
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


def verify_all_pillar_invariants() -> dict[str, Any]:
    """
    NON-VACUOUS Stage 6B Runtime-Exact Pillar Invariant Suite (ZERO dead-code checks!):
    Every single check invokes the EXACT Numba/Python runtime kernel called inside `step()`
    or `observe_consequence()`:
      1. Non-Uniform Steep Far-Side Gradient Zero-Bleed (`_nb_bond_weighted_grad`).
      2. Wave 10 Theorems 5 & 6 Coupled 3-Floor (`K = 2`) Product-Graph PDE (`_nb_relax_product_graph_field`):
         0 Lyapunov violations, strict forward portal ascent `psi_0 < psi_1 < psi_2`, dead-end Floor 3 = 0.0,
         and `depth1_only` isolation!
      3. Wave 10 Theorem 7 Relocation Equilibrium (`_nb_relax_product_graph_field`):
         empty upper vault + open-lobby equal source => cross-floor portal flux <= 0 & direct open-goal ascent!
      4. Wave 10 Theorems 1 & 3 Regime-Partitioned vs Terminal-Only & Directed vs Symmetrized `W_seq`
         (via live `observe_consequence()`!).
      5. Live Continuous-ODE Surprise Gate (`_nb_apply_surprise_gate_patch`) + Local-Only `W_seq`
         Rank-1 Depression (`org._depress_wseq_locally`) preserving orthogonal transitions 100%!
      6. Matched Init RNG Across Paired Ablation Modes (exact 0.0 initial divergence!).
      7. Live 8-Node Chiral Ring Pacemaker (`org._step_chiral_pacemaker`) & Squared-Coupling Budget
         (`org.apply_square_budget_update`).
      8. Full `R3` Zero-Pickle Multi-Floor Byte Round-Trip (`serialize_to_bytes` / `from_bytes`)
         across 4 dynamically carved floors (`0.0` error across ALL persisted arrays + transient reset!).
    """
    cfg = D423Config()
    org = GeneralizedSequentialMind(42301, cfg)

    # 1. Non-Uniform Steep Far-Side Gradient Zero-Bleed (`_nb_bond_weighted_grad`)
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
             f"Non-uniform zero-bleed failed: open={gx_open}, zero={gx_zero}, atten={atten}")

    # 2. Wave 10 Theorems 5 & 6 Coupled 4-Floor (K=2 + Dead-End Floor 3) Product-Graph PDE
    K_t = 4
    G_p = 10
    psi_p = np.zeros((K_t, G_p, G_p), dtype=np.float64)
    nxt_p = np.zeros((K_t, G_p, G_p), dtype=np.float64)
    gx_p = np.ones((K_t, G_p - 1, G_p), dtype=np.float64)
    gy_p = np.ones((K_t, G_p, G_p - 1), dtype=np.float64)
    gam_p = np.zeros((K_t, K_t, G_p, G_p), dtype=np.float64)
    gam_p[0, 1, 2, 5] = gam_p[1, 0, 2, 5] = 1.0
    gam_p[1, 2, 5, 5] = gam_p[2, 1, 5, 5] = 1.0
    # Floor 3 is uncoupled dead-end (`S_3 = 0`, `gam[*, 3] = 0`)
    kap_p = np.full((K_t, G_p, G_p), 0.04, dtype=np.float64)
    src_p = np.zeros((K_t, G_p, G_p), dtype=np.float64)
    src_p[2, 8, 5] = 12.0  # Source STRICTLY on terminal Floor 2 ONLY (0 at portals!)
    _, _, viol_p, _, dt_p = _nb_relax_product_graph_field(
        psi_p, nxt_p, gx_p, gy_p, gam_p, 1.0, kap_p, src_p, K_t, 0.18, 90, True,
    )
    ok_t56 = bool(
        viol_p == 0
        and float(psi_p[0, 0, 5]) > 1e-4
        and float(psi_p[0, 2, 5]) < float(psi_p[1, 2, 5])
        and float(psi_p[1, 5, 5]) < float(psi_p[2, 5, 5])
        and float(np.max(psi_p[3])) == 0.0
    )
    _require(ok_t56, f"Wave 10 Thm 5-6 3-floor chain failed: viol={viol_p}, start={psi_p[0,0,5]}, p01=({psi_p[0,2,5]},{psi_p[1,2,5]}), p12=({psi_p[1,5,5]},{psi_p[2,5,5]}), f3={np.max(psi_p[3])}")

    # 3. Wave 10 Theorem 7 Relocation Self-Healing (Empty Vault + Equal Open Goal => Portal Flux <= 0!)
    psi_r = np.zeros((2, G_p, G_p), dtype=np.float64)
    nxt_r = np.zeros((2, G_p, G_p), dtype=np.float64)
    gx_r = np.ones((2, G_p - 1, G_p), dtype=np.float64)
    gy_r = np.ones((2, G_p, G_p - 1), dtype=np.float64)
    gx_r[0, 7, :] = 0.0  # Locked vault wall on Floor 0; open on Floor 1
    gam_r = np.zeros((2, 2, G_p, G_p), dtype=np.float64)
    gam_r[0, 1, 1, 5] = gam_r[1, 0, 1, 5] = 1.0
    kap_r = np.full((2, G_p, G_p), 0.05, dtype=np.float64)
    src_r = np.zeros((2, G_p, G_p), dtype=np.float64)
    src_r[0, 6, 5] = 10.0  # Relocated open goal on Floor 0 & Floor 1; Vault (8,5) is EMPTY!
    src_r[1, 6, 5] = 10.0
    _, _, viol_r, _, _ = _nb_relax_product_graph_field(
        psi_r, nxt_r, gx_r, gy_r, gam_r, 1.0, kap_r, src_r, 2, 0.18, 120, True,
    )
    reloc_portal_flux = float(gam_r[0, 1, 1, 5] * (psi_r[1, 1, 5] - psi_r[0, 1, 5]))
    reloc_direct_grad = float(psi_r[0, 5, 5] - psi_r[0, 3, 5])
    _require(viol_r == 0 and reloc_portal_flux <= 1e-12 and reloc_direct_grad > 0.1,
             f"Wave 10 Thm 7 relocation invariant failed: flux={reloc_portal_flux}, grad={reloc_direct_grad}")

    # 4. Wave 10 Theorems 1 & 3 Live W_seq Partitioned vs Terminal-Only & Directed vs Symmetrized
    u0 = np.zeros(N_LANDMARK_DIM, dtype=np.complex128); u0[0] = 1.0
    u1 = np.zeros(N_LANDMARK_DIM, dtype=np.complex128); u1[1] = 1.0
    u2 = np.zeros(N_LANDMARK_DIM, dtype=np.complex128); u2[2] = 1.0
    u3 = np.zeros(N_LANDMARK_DIM, dtype=np.complex128); u3[3] = 1.0

    def _run_wseq_probe(mode_s: str) -> GeneralizedSequentialMind:
        c_m = copy.deepcopy(cfg)
        c_m.w_seq_mode = mode_s
        c_m.ep_enabled = False
        o_m = GeneralizedSequentialMind(42301, c_m)
        o_m.n_carved = 2
        o_m.active_floor = 0
        o_m._update_sequence_memory_and_waypoint(u0)
        o_m._update_sequence_memory_and_waypoint(u1)
        o_m.active_floor = 1
        o_m._update_sequence_memory_and_waypoint(u2)
        o_m._update_sequence_memory_and_waypoint(u3)
        o_m.observe_consequence({"outcome_shock": 0.65, "starved": False})
        return o_m

    o_part = _run_wseq_probe("directed_partitioned")
    o_term = _run_wseq_probe("terminal_only")
    o_sym = _run_wseq_probe("symmetrized")
    f0_part = float(np.linalg.norm(o_part.W_seq[0]))
    f0_term = float(np.linalg.norm(o_term.W_seq[0]))
    asym_part = float(np.linalg.norm(o_part.W_seq[0] - np.conj(o_part.W_seq[0].T)))
    asym_sym = float(np.linalg.norm(o_sym.W_seq[0] - np.conj(o_sym.W_seq[0].T)))
    fro_sym_diff = abs(float(np.linalg.norm(o_sym.W_seq[0])) - f0_part)
    _require(
        f0_part > 0.5 and f0_term == 0.0 and asym_part > 0.5 and asym_sym < 1e-14 and fro_sym_diff < 1e-12,
        f"Wave 10 Thm 1/3 W_seq check failed: part={f0_part}, term={f0_term}, asym=({asym_part},{asym_sym}), fro_d={fro_sym_diff}",
    )

    # 5. Live Continuous-ODE Surprise Gate + Local-Only W_seq Rank-1 Depression
    org_sg = GeneralizedSequentialMind(42301, cfg)
    ci0, cj0 = org_sg._pos_to_cell(0.0, 0.0)
    org_sg.M_bank[0, 0, ci0, cj0] = 1.0
    org_sg.food_conf[0, 0, ci0, cj0] = 0.90
    org_sg.mem_res[0, 0, ci0, cj0] = 1.0
    opened_step = -1
    for step_k in range(1, 8):
        op, _, _ = _nb_apply_surprise_gate_patch(
            org_sg.M_bank[0, 0], org_sg.mem_res[0, 0], org_sg.food_conf[0, 0], org_sg.food_surp[0, 0],
            org_sg.gx[0], org_sg.gy[0], org_sg._grid_x, org_sg._grid_y,
            float(org_sg._grid_x[ci0, 0]), float(org_sg._grid_y[0, cj0]),
            ci0, cj0, org_sg.dx, True,
            float(cfg.mem_res_mismatch_rate), float(cfg.surp_ode_charge_rate), float(cfg.surp_ode_erase_rate),
        )
        if op and opened_step < 0:
            opened_step = step_k
    erased_val = float(org_sg.M_bank[0, 0, ci0, cj0])
    org_sg.W_seq[0] = np.outer(u1, np.conj(u0)) + np.outer(u3, np.conj(u2))
    org_sg._depress_wseq_locally(0, u1)
    bad_rem = float(np.linalg.norm(org_sg.W_seq[0] @ u0))
    keep_rem = float(np.linalg.norm(org_sg.W_seq[0] @ u2 - u3))
    _require(1 <= opened_step <= 4 and erased_val < 0.01 and bad_rem < 1e-12 and keep_rem < 1e-12,
             f"Surprise+LocalWSeq check failed: step={opened_step}, erased={erased_val}, bad={bad_rem}, keep={keep_rem}")

    # 6. Matched Init RNG Across Paired Ablation Modes
    init_ref = GeneralizedSequentialMind(42301, D423Config(portal_coupling_mode="full", w_seq_mode="directed_partitioned"))
    ref_draw = float(init_ref.rng.uniform())
    max_init_diff = 0.0
    for pcm, wsm, mf in (
        ("none", "directed_partitioned", MAX_FLOORS),
        ("depth1_only", "directed_partitioned", MAX_FLOORS),
        ("decoupled_maxpeak", "directed_partitioned", MAX_FLOORS),
        ("full", "symmetrized", MAX_FLOORS),
        ("full", "terminal_only", MAX_FLOORS),
        ("none", "off", 1),
    ):
        alt = GeneralizedSequentialMind(42301, D423Config(portal_coupling_mode=pcm, w_seq_mode=wsm, max_floors_allowed=mf))
        d_gx = float(np.max(np.abs(init_ref.gx - alt.gx)))
        d_gy = float(np.max(np.abs(init_ref.gy - alt.gy)))
        d_rng = abs(ref_draw - float(alt.rng.uniform()))
        max_init_diff = max(max_init_diff, d_gx, d_gy, d_rng)
    _require(max_init_diff == 0.0, f"Matched init RNG invariant violated: max_diff={max_init_diff}")

    # 7. Live Chiral Ring Pacemaker & Squared-Coupling Budget
    org_ch = GeneralizedSequentialMind(42301, cfg)
    currents = [org_ch._step_chiral_pacemaker() for _ in range(20)]
    cfg_frz = copy.deepcopy(cfg)
    cfg_frz.enable_chiral_pacemaker = False
    frz_cur = GeneralizedSequentialMind(42301, cfg_frz)._step_chiral_pacemaker()
    _require(min(currents) > 0.5 and frz_cur == 0.0, "ChiralRing check failed")

    rng_b = np.random.default_rng(42301)
    mat_b = rng_b.standard_normal((8, 8)) + 1j * rng_b.standard_normal((8, 8))
    b_cap = 1.25
    mat_b *= math.sqrt(b_cap / float(np.sum(np.abs(mat_b) ** 2)))
    max_cap_err = 0.0
    for _ in range(15):
        g_b = rng_b.standard_normal((8, 8)) + 1j * rng_b.standard_normal((8, 8))
        if float(np.real(np.sum(np.conj(mat_b) * g_b))) < 0.0:
            g_b = -g_b
        mat_b, lam_b = org.apply_square_budget_update(mat_b, g_b, 0.15, b_cap)
        _require(lam_b > 0.0, "Outward budget write must yield lambda > 0")
        max_cap_err = max(max_cap_err, abs(float(np.sum(np.abs(mat_b) ** 2)) - b_cap))
    _require(max_cap_err < 1e-12, f"BudgetRule check failed: {max_cap_err}")

    # 8. Full R3 Zero-Pickle Multi-Floor Byte Round-Trip across 4 Carved Floors
    org_ser = GeneralizedSequentialMind(42301, cfg)
    org_ser.n_carved = 4
    org_ser._floor0_anchored = True
    for s in range(4):
        org_ser.floor_sigs[s, s] = 1.0 + 0.0j
        org_ser.gx[s, 3 + s, 4] = 0.123 + 0.1 * s
        org_ser.M_bank[s, s % N_CHEM_BANKS, 10 + s, 12] = 0.85 - 0.1 * s
        org_ser.exposure[s, 5 + s, 6] = 1.5 + 0.2 * s
        org_ser.W_seq[s, s + 1, s] = 0.45 + 0.15j
    org_ser.gamma_portal[0, 1, 14, 15] = org_ser.gamma_portal[1, 0, 14, 15] = 1.15
    org_ser.gamma_portal[1, 2, 20, 21] = org_ser.gamma_portal[2, 1, 20, 21] = 1.05
    org_ser.body_C[16, 32] = 0.25 - 0.15j
    org_ser.body_C[32, 16] = 0.25 + 0.15j
    org_ser.z_hd = 0.6 + 0.8j
    org_ser.fatigue[0, 5, 5] = 2.5
    blob = org_ser.serialize_to_bytes()
    org_res = GeneralizedSequentialMind.from_bytes(blob, 42301, cfg)
    rt_err = org_ser.verify_byte_roundtrip_against(org_res)
    dyn_reset_ok = (
        abs(org_res.z_hd - (1.0 + 0.0j)) < 1e-12
        and float(np.max(org_res.fatigue)) == 0.0
        and org_res.active_floor == 0
    )
    _require(rt_err == 0.0 and dyn_reset_ok, f"R3 Multi-Floor Byte Round-Trip failed: err={rt_err}, dyn_ok={dyn_reset_ok}")

    return {
        "passed": True,
        "nonuniform_zero_bleed_exact_gx0": [float(gx_zero), float(gy_zero)],
        "nonuniform_zero_bleed_attenuation_x": float(f"{atten:.3e}"),
        "product_graph_3floor_lyap_viol": int(viol_p),
        "product_graph_3floor_dt": round(float(dt_p), 6),
        "product_graph_3floor_start_signal": round(float(psi_p[0, 0, 5]), 6),
        "product_graph_deadend_floor3_max": float(np.max(psi_p[3])),
        "relocation_thm7_portal_flux": float(f"{reloc_portal_flux:.3e}"),
        "relocation_thm7_direct_grad": round(float(reloc_direct_grad), 5),
        "wseq_thm1_partitioned_f0_fro": round(float(f0_part), 5),
        "wseq_thm1_terminal_f0_fro": float(f0_term),
        "wseq_thm3_directed_asym_fro": round(float(asym_part), 5),
        "wseq_thm3_symmetrized_asym_fro": float(f"{asym_sym:.3e}"),
        "runtime_surprise_gate_opens_at_step": int(opened_step),
        "runtime_surprise_gate_post_erasure_val": float(f"{erased_val:.3e}"),
        "local_wseq_depress_target_rem": float(f"{bad_rem:.3e}"),
        "local_wseq_depress_orth_err": float(f"{keep_rem:.3e}"),
        "matched_init_rng_max_diff": float(max_init_diff),
        "live_chiral_ring_min_current": round(float(min(currents)), 5),
        "live_chiral_ring_frozen_current": float(frz_cur),
        "live_budget_rule_max_sq_err": float(f"{max_cap_err:.3e}"),
        "r3_multifloor_byte_roundtrip_err": float(f"{rt_err:.3e}"),
        "r3_multifloor_byte_payload_bytes": int(len(blob)),
        "r3_multifloor_transient_reset": bool(dyn_reset_ok),
    }
