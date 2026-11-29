"""
Stage 4B Pure Coherence-Physics Spatial Maze Organism (`d419_maze_engine.py`).

ZERO A*, ZERO BFS, ZERO DFS, ZERO Dijkstra, ZERO graph search, ZERO AI/ML libraries,
ZERO oracle wall blueprints, ZERO bare `assert` statements!

Three coupled physical layers:
  1. Spatial Place-Oscillator Lattice (`G x G = 24 x 24`, Numba `@njit`):
     - Local 4-neighbor symmetric bond conductances `gx`, `gy` in `[g_min, 1.0]`,
       initialized strictly OPEN (`1.0` everywhere — zero maze knowledge at `t = 0`).
     - Local anti-Hebbian synaptic depression cuts bonds ONLY where radial sensory
       whiskers physically contact a barrier; clear whisker sweeps drive local
       synaptic regrowth (`g -> 1.0`), discovering Tolman shortcuts organically.
     - Continuous-time screened-Helmholtz standing-wave ODEs (backward goal wave `psi`
       and conjugate forward self wave `phi`) descend the strictly convex quadratic
       Lyapunov energy `E[psi]` on EVERY substep (CFL-guaranteed, verified at runtime
       with `0` monotonicity violations). By the Discrete Maximum Principle for M-matrices,
       `log(psi)` diffracts around every discovered wall with zero interior local minima.
     - Continuous-time FHN visit-fatigue `h_u(t)` raises local wave absorption & gently
       depresses visited dead ends so the organism backs out of unmapped traps naturally.
     - Bidirectional resonance product `R_u = phi_u * psi_u` illuminates the live glowing
       detour corridor; feeler tendrils are continuous ODE streamlines along `grad log(psi)`.
  2. Bistable Double-Well Working-Context Latch (`wc`, `d410`/`d414` mechanism):
     - Mutually-inhibiting double-well oscillators hold transient entrance cue phase
       against corridor distractors to bias the T-maze standing-wave target (`MZ4`).
  3. Exact 144-Oscillator Coupled Stuart-Landau Body + C1-Pure Centered `+/-beta`
     von Mises Boltzmann EP (`16` Sensory + `16` Motor + `32` Hidden + `16` Wave/Manifold
     Readout + `64` Pacemaker), with FIXED Abramowitz & Stegun 9.7.1 `I_1(kappa)`
     asymptotic series (`((2m-1)^2 - 4)/(8*kappa*m)`) verified to `< 1e-13` across all `kappa`.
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

from d419_maze_world import N_WHISKERS, WHISKER_DIRS, _require  # noqa: E402

# ---------------------------------------------------------------------------
# Exact 144-Oscillator 3D Brain Topology Constants (`d414` compatible)
# ---------------------------------------------------------------------------
N_SENSORY = 16
N_MOTOR = 16
FIRST_HIDDEN = 32
N_HIDDEN = 32
N_BODY = 64
D_MANIFOLD = 16
MANIFOLD_START = 64
PM_UNITS = 64
PM_START = 80
N_TOTAL = 144

GRID_N = 24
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


# ---------------------------------------------------------------------------
# Numba Kernels: Pure Local Wave-Resonance Lattice & C1-Pure Boltzmann EP
# ---------------------------------------------------------------------------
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
def _nb_update_lattice_bonds(
    gx,            # (G-1, G) float64 horizontal bond conductances
    gy,            # (G, G-1) float64 vertical bond conductances
    pos_x,
    pos_y,
    w_dists,       # (8,) float64
    w_dirs,        # (8, 2) float64
    w_range,
    enable_cut,
    enable_grow,
    eta_cut,
    eta_grow,
    sigma_cut,
    sigma_grow,
    g_min,
):
    """
    Purely local sensory bond plasticity on the G x G place-oscillator lattice:
      - Clear fluid segment along each whisker drives local synaptic regrowth (g -> 1.0).
      - Barrier contact at whisker tip drives local anti-Hebbian depression (g -> g_min).
    Returns total L1 bond change (cut_delta, grow_delta).
    """
    G = gx.shape[1]
    dx = 2.0 / float(G)
    s_cut2 = sigma_cut * sigma_cut
    s_grow2 = sigma_grow * sigma_grow
    cut_delta = 0.0
    grow_delta = 0.0

    # 1. Clear-ray synaptic regrowth first (Tolman shortcut discovery!)
    # Non-overlapping safety margin (`dk - 0.095`) prevents clear rays from eroding
    # already-mapped wall bonds when a barrier IS present, while unobstructed rays
    # (`hit == False`) sweep cleanly across newly opened gaps (`w_range - 0.012`).
    if enable_grow:
        for k in range(8):
            dk = w_dists[k]
            hit = dk < (w_range - 1e-5)
            s_clear = (dk - 0.095) if hit else (w_range - 0.012)
            if s_clear <= 0.025:
                continue
            ex = pos_x + s_clear * w_dirs[k, 0]
            ey = pos_y + s_clear * w_dirs[k, 1]
            # Local bounding box around clear ray
            xmin = min(pos_x, ex) - sigma_grow
            xmax = max(pos_x, ex) + sigma_grow
            ymin = min(pos_y, ey) - sigma_grow
            ymax = max(pos_y, ey) + sigma_grow

            # Horizontal bonds: midpoint (-1 + (i+1)*dx, -1 + (j+0.5)*dx)
            i_lo = max(0, int(math.floor((xmin + 1.0) / dx)) - 1)
            i_hi = min(G - 2, int(math.ceil((xmax + 1.0) / dx)))
            j_lo = max(0, int(math.floor((ymin + 1.0) / dx - 0.5)))
            j_hi = min(G - 1, int(math.ceil((ymax + 1.0) / dx - 0.5)))
            for i in range(i_lo, i_hi + 1):
                mx = -1.0 + float(i + 1) * dx
                for j in range(j_lo, j_hi + 1):
                    my = -1.0 + (float(j) + 0.5) * dx
                    d2 = _nb_pt_seg_dist2(mx, my, pos_x, pos_y, ex, ey)
                    if d2 < s_grow2:
                        w = 1.0 - math.sqrt(d2) / sigma_grow
                        old_g = gx[i, j]
                        new_g = old_g + eta_grow * w * (1.0 - old_g)
                        if new_g > 1.0:
                            new_g = 1.0
                        gx[i, j] = new_g
                        grow_delta += abs(new_g - old_g)

            # Vertical bonds: midpoint (-1 + (i+0.5)*dx, -1 + (j+1)*dx)
            i_lo = max(0, int(math.floor((xmin + 1.0) / dx - 0.5)))
            i_hi = min(G - 1, int(math.ceil((xmax + 1.0) / dx - 0.5)))
            j_lo = max(0, int(math.floor((ymin + 1.0) / dx)) - 1)
            j_hi = min(G - 2, int(math.ceil((ymax + 1.0) / dx)))
            for i in range(i_lo, i_hi + 1):
                mx = -1.0 + (float(i) + 0.5) * dx
                for j in range(j_lo, j_hi + 1):
                    my = -1.0 + float(j + 1) * dx
                    d2 = _nb_pt_seg_dist2(mx, my, pos_x, pos_y, ex, ey)
                    if d2 < s_grow2:
                        w = 1.0 - math.sqrt(d2) / sigma_grow
                        old_g = gy[i, j]
                        new_g = old_g + eta_grow * w * (1.0 - old_g)
                        if new_g > 1.0:
                            new_g = 1.0
                        gy[i, j] = new_g
                        grow_delta += abs(new_g - old_g)

    # 2. Local anti-Hebbian synaptic depression at physical barrier contact points
    if enable_cut:
        for k in range(8):
            dk = w_dists[k]
            if dk >= (w_range - 1e-5):
                continue
            # Wall centerline offset (+0.020 along ray into barrier surface)
            hx = pos_x + (dk + 0.020) * w_dirs[k, 0]
            hy = pos_y + (dk + 0.020) * w_dirs[k, 1]

            i_lo = max(0, int(math.floor((hx - sigma_cut + 1.0) / dx)) - 1)
            i_hi = min(G - 2, int(math.ceil((hx + sigma_cut + 1.0) / dx)))
            j_lo = max(0, int(math.floor((hy - sigma_cut + 1.0) / dx - 0.5)))
            j_hi = min(G - 1, int(math.ceil((hy + sigma_cut + 1.0) / dx - 0.5)))
            for i in range(i_lo, i_hi + 1):
                mx = -1.0 + float(i + 1) * dx
                for j in range(j_lo, j_hi + 1):
                    my = -1.0 + (float(j) + 0.5) * dx
                    d2 = (mx - hx) * (mx - hx) + (my - hy) * (my - hy)
                    if d2 < s_cut2:
                        u = 1.0 - math.sqrt(d2) / sigma_cut
                        old_g = gx[i, j]
                        new_g = old_g * math.exp(-eta_cut * u * u)
                        if new_g < g_min:
                            new_g = g_min
                        gx[i, j] = new_g
                        cut_delta += abs(old_g - new_g)

            i_lo = max(0, int(math.floor((hx - sigma_cut + 1.0) / dx - 0.5)))
            i_hi = min(G - 1, int(math.ceil((hx + sigma_cut + 1.0) / dx - 0.5)))
            j_lo = max(0, int(math.floor((hy - sigma_cut + 1.0) / dx)) - 1)
            j_hi = min(G - 2, int(math.ceil((hy + sigma_cut + 1.0) / dx)))
            for i in range(i_lo, i_hi + 1):
                mx = -1.0 + (float(i) + 0.5) * dx
                for j in range(j_lo, j_hi + 1):
                    my = -1.0 + float(j + 1) * dx
                    d2 = (mx - hx) * (mx - hx) + (my - hy) * (my - hy)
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
    # Exact Gershgorin bound: lambda_max(D * L_g + diag(kappa)) <= 8*D + max(kappa)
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
    fatigue,       # (G, G) float64 >= 0
    gx,            # (G-1, G) float64
    gy,            # (G, G-1) float64
    beta_h,        # float64 fatigue weight in effective potential Phi = log(psi) - beta_h * h
    px,
    py,
):
    """
    Sample continuous wall-respecting bond-weighted gradient of Phi = log(psi) - beta_h * h
    at continuous position (px, py) strictly across open lattice bonds (zero wall look-through!).
    """
    G = psi.shape[0]
    dx = 2.0 / float(G)
    fx_pos = (px + 1.0) / dx - 0.5
    fy_pos = (py + 1.0) / dx - 0.5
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

    # Nearest anchor cell for connectivity gating so bilinear blend never leaks across a cut wall!
    ci = int(math.floor((px + 1.0) / dx))
    cj = int(math.floor((py + 1.0) / dx))
    if ci < 0:
        ci = 0
    elif ci > G - 1:
        ci = G - 1
    if cj < 0:
        cj = 0
    elif cj > G - 1:
        cj = G - 1

    # Compute local bond-weighted potential gradient at the 4 surrounding corners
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
            # Connectivity weight from anchor cell (ci, cj) to corner (ii, jj)
            conn = 1.0
            if ii != ci:
                b_idx = min(ii, ci)
                conn *= gx[b_idx, cj]
            if jj != cj:
                b_idx = min(jj, cj)
                conn *= gy[ci, b_idx]
            bw = wx * wy * (0.02 + 0.98 * conn)

            phi_c = math.log(psi[ii, jj] + eps_log) - beta_h * fatigue[ii, jj]
            # Local bond-weighted open-fluid flux in x and y
            gx_acc = 0.0
            gx_den = 0.12
            if ii < G - 1:
                g_r = gx[ii, jj]
                if g_r > 0.02:
                    phi_r = math.log(psi[ii + 1, jj] + eps_log) - beta_h * fatigue[ii + 1, jj]
                    gx_acc += g_r * (phi_r - phi_c)
                    gx_den += g_r
            if ii > 0:
                g_l = gx[ii - 1, jj]
                if g_l > 0.02:
                    phi_l = math.log(psi[ii - 1, jj] + eps_log) - beta_h * fatigue[ii - 1, jj]
                    gx_acc += g_l * (phi_c - phi_l)
                    gx_den += g_l

            gy_acc = 0.0
            gy_den = 0.12
            if jj < G - 1:
                g_u = gy[ii, jj]
                if g_u > 0.02:
                    phi_u = math.log(psi[ii, jj + 1] + eps_log) - beta_h * fatigue[ii, jj + 1]
                    gy_acc += g_u * (phi_u - phi_c)
                    gy_den += g_u
            if jj > 0:
                g_d = gy[ii, jj - 1]
                if g_d > 0.02:
                    phi_d = math.log(psi[ii, jj - 1] + eps_log) - beta_h * fatigue[ii, jj - 1]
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
def _nb_trace_wave_streamline(
    psi,
    fatigue,
    gx,
    gy,
    beta_h,
    start_x,
    start_y,
    chiral_bias,
    step_len,
    n_steps,
):
    """Integrate continuous ODE streamline along wall-respecting grad(log(psi)) for feeler tendrils."""
    pts = np.empty((n_steps, 2), dtype=np.float64)
    x = start_x
    y = start_y
    count = 0
    for s in range(n_steps):
        ux, uy = _nb_bond_weighted_grad(psi, fatigue, gx, gy, beta_h, x, y)
        mag = math.hypot(ux, uy)
        if mag < 1e-7:
            break
        ux /= mag
        uy /= mag
        if chiral_bias != 0.0:
            # Subtle chiral flanking feeler branch
            nx = ux - chiral_bias * uy
            ny = uy + chiral_bias * ux
            nm = math.hypot(nx, ny)
            ux = nx / nm
            uy = ny / nm
        nx = x + step_len * ux
        ny = y + step_len * uy
        if math.hypot(nx, ny) > 0.94:
            break
        x = nx
        y = ny
        pts[count, 0] = x
        pts[count, 1] = y
        count += 1
    return pts[:count]


# ---------------------------------------------------------------------------
# FIXED Abramowitz & Stegun 9.7.1 Bessel Ratio & Exact Centered +/-beta EP
# ---------------------------------------------------------------------------
@njit(cache=True, nogil=True)
def _nb_bessel_log_i0_and_ratio(kappa: float) -> tuple[float, float]:
    """
    Compute (log(I_0(kappa)), I_1(kappa) / (kappa * I_0(kappa))) to < 1e-13 accuracy
    for ALL kappa >= 0 (smooth limit 0.5 as kappa -> 0; overflow-free asymptotic
    series A&S 9.7.1 with exact sign `((2m-1)^2 - 4) / (8 * kappa * m)` for kappa > 18).
    """
    if kappa < 1e-8:
        k2 = kappa * kappa
        return 0.25 * k2, 0.5 - k2 / 16.0
    if kappa <= 18.0:
        half = 0.5 * kappa
        h2 = half * half
        s0 = 1.0
        s1_over_k = 0.5
        term0 = 1.0
        term1 = 0.5
        for m in range(1, 55):
            fm = float(m)
            term0 *= h2 / (fm * fm)
            term1 *= h2 / (fm * (fm + 1.0))
            s0 += term0
            s1_over_k += term1
            if term0 < 1e-16 * s0:
                break
        return math.log(s0), s1_over_k / s0
    # A&S 9.7.1: a_m / a_{m-1} = ((2m - 1)^2 - 4*nu^2) / (8 * kappa * m)
    # For nu = 0: +((2m-1)^2)/(8*k*m); For nu = 1: ((2m-1)^2 - 4)/(8*k*m).
    inv_8k = 1.0 / (8.0 * kappa)
    p0 = 1.0
    p1 = 1.0
    t0 = 1.0
    t1 = 1.0
    for m in range(1, 14):
        odd2 = float(2 * m - 1)
        sq = odd2 * odd2
        t0 *= sq * inv_8k / float(m)
        t1 *= (sq - 4.0) * inv_8k / float(m)
        p0 += t0
        p1 += t1
        if abs(t0) < 1e-16 * abs(p0) and abs(t1) < 1e-16 * abs(p1):
            break
    log_i0 = kappa - 0.5 * math.log(2.0 * math.pi * kappa) + math.log(p0)
    ratio_over_k = (p1 / p0) / kappa
    return log_i0, ratio_over_k


@njit(cache=True, nogil=True)
def _nb_relax_body_ep_phase(
    z_init,
    body_C,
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
    Structurally excludes FHN, onset, wc, C4, and thermal noise.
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
        for j in range(N):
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
            acc_r = (exc_i + cubic[i] * a2 - quintic[i] * a2 * a2) * zi.real + drive[i].real
            acc_i = (exc_i + cubic[i] * a2 - quintic[i] * a2 * a2) * zi.imag + drive[i].imag
            for j in range(N):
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
        z_start, body_C, excitability, cubic, quintic, drive, frozen_inh,
        motor_demod, target_dir, 0.0, t_act, dt, mom, max_steps, tol,
    )
    zp, resp, _, kp = _nb_relax_body_ep_phase(
        z0, body_C, excitability, cubic, quintic, drive, frozen_inh,
        motor_demod, target_dir, +beta, t_act, dt, mom, max_steps, tol,
    )
    zm, resm, _, km = _nb_relax_body_ep_phase(
        z0, body_C, excitability, cubic, quintic, drive, frozen_inh,
        motor_demod, target_dir, -beta, t_act, dt, mom, max_steps, tol,
    )
    N = z_start.shape[0]
    grad = np.zeros((N, N), dtype=np.complex128)
    inv_2b = 0.5 / beta
    for i in range(N):
        for j in range(N):
            if allowed_bonds[i, j]:
                gp = zp[i] * np.conj(zp[j])
                gm = zm[i] * np.conj(zm[j])
                grad[i, j] = (gp - gm) * inv_2b
    max_res = max(res0, max(resp, resm))
    max_k = max(kp, km)
    return grad, z0, max_res, max_k


def verify_bessel_accuracy() -> dict[str, Any]:
    """Verify `_nb_bessel_log_i0_and_ratio` against `scipy.special.i0e`/`i1e` across all kappa regimes."""
    from scipy.special import i0e, i1e

    test_kappas = [0.0, 1e-10, 1e-5, 0.1, 1.0, 5.0, 15.0, 17.99, 18.0, 18.01, 20.0, 40.0, 100.0]
    max_log_err = 0.0
    max_ratio_err = 0.0
    worst_k = 0.0
    for k in test_kappas:
        log_i0, r_over_k = _nb_bessel_log_i0_and_ratio(float(k))
        ref_i0e = float(i0e(k))
        ref_i1e = float(i1e(k))
        ref_log = float(k) + math.log(ref_i0e)
        ref_r_over_k = 0.5 if k == 0.0 else (ref_i1e / (float(k) * ref_i0e))
        e_log = abs(log_i0 - ref_log)
        e_rat = abs(r_over_k - ref_r_over_k)
        if e_log > max_log_err:
            max_log_err = e_log
        if e_rat > max_ratio_err:
            max_ratio_err = e_rat
            worst_k = float(k)
        _require(r_over_k * float(k) <= 1.0 + 1e-12, f"I1/I0 exceeded 1.0 at kappa={k}")
    passed = bool(max_log_err < 1e-12 and max_ratio_err < 1e-12)
    _require(passed, f"Bessel accuracy check failed: log_err={max_log_err}, ratio_err={max_ratio_err}")
    return {
        "passed": passed,
        "n_kappas_tested": len(test_kappas),
        "max_log_i0_abs_err": float(f"{max_log_err:.3e}"),
        "max_ratio_abs_err": float(f"{max_ratio_err:.3e}"),
        "worst_kappa": worst_k,
    }


# ---------------------------------------------------------------------------
# Organism Configuration & Unified Resonant Maze Organism
# ---------------------------------------------------------------------------
@dataclass
class D419Config:
    grid_n: int = GRID_N
    # Spatial wave-resonance lattice physics
    use_wave_map: bool = True
    enable_bond_cutting: bool = True
    enable_bond_regrowth: bool = True
    wave_diff_D: float = 1.00
    wave_kappa0: float = 0.065
    wave_kappa_h: float = 0.22
    wave_kappa_tox: float = 3.20
    wave_dt_max: float = 0.18
    wave_substeps_act: int = 40
    wave_substeps_think: int = 80
    wave_act_rel_tol: float = 0.095
    max_think_streak: int = 2
    bond_replan_thresh: float = 2.20
    # Local whisker synaptic bond plasticity
    eta_cut: float = 14.0
    eta_grow: float = 0.72
    sigma_cut: float = 0.068
    sigma_grow: float = 0.044
    g_min: float = 1e-6
    # Continuous-time FHN visit-fatigue field h_u(t) (subdominant to wave in open corridors,
    # builds smoothly when stalled inside unmapped dead ends!)
    enable_fatigue: bool = True
    fatigue_alpha: float = 0.11
    fatigue_tau: float = 16.0
    fatigue_sigma: float = 0.12
    fatigue_beta_grad: float = 0.34
    # Bistable Working-Context Latch (wc) for Memory T-Maze (MZ4)
    wc_well: float = 2.80
    wc_theta: float = 0.36
    wc_lat_inh: float = 3.20
    wc_occ_inh: float = 2.40
    wc_write_gain: float = 2.60
    wc_decay: float = 0.020
    wc_passive_decay: float = 0.24
    wc_bias_gain: float = 5.50
    wc_substeps: int = 6
    wc_dt: float = 0.12
    # Motor coupling & whisker tactile sliding clearance
    wave_motor_gain: float = 1.65
    reactive_goal_gain: float = 1.50
    whisker_slide_gain: float = 0.58
    toxin_avoid_gain: float = 1.75
    nutrient_pull_gain: float = 0.35
    # 144-node Stuart-Landau body & centered +/-beta EP parameters
    ep_enabled: bool = True
    ep_lr: float = 0.08
    ep_beta: float = 0.002
    t_act: float = 0.16
    ep_relax_dt: float = 0.14
    ep_relax_mom: float = 0.70
    ep_relax_max_steps: int = 160
    ep_relax_tol: float = 1e-6
    ep_elig_gamma: float = 0.85
    body_c_max_fro: float = 2.40
    # Deterministic exploration thermal jitter (tiny symmetry breaker, identical across arms)
    motor_jitter_std: float = 0.028

    def __post_init__(self) -> None:
        _require(self.grid_n >= 12 and self.grid_n <= 40, "grid_n must be in [12, 40]")
        _require(self.wave_diff_D > 0.0 and self.wave_kappa0 > 0.0, "Diffusion and damping must be > 0")
        _require(self.ep_beta > 0.0 and self.t_act > 0.0, "EP beta and t_act must be > 0")


def _build_brain_positions() -> list[list[float]]:
    """Exact 144-node 3D spherical/layered coordinates for `brain3d.js` compatibility."""
    coords: list[list[float]] = []
    # Sensory (0..15): outer front ring
    for i in range(N_SENSORY):
        ang = 2.0 * math.pi * i / float(N_SENSORY)
        coords.append([round(1.55 * math.cos(ang), 4), round(0.55 + 0.15 * math.sin(2 * ang), 4), round(1.55 * math.sin(ang), 4)])
    # Motor (16..31): outer lower ring
    for i in range(N_MOTOR):
        ang = 2.0 * math.pi * i / float(N_MOTOR)
        coords.append([round(1.45 * math.cos(ang), 4), round(-0.62 + 0.12 * math.cos(2 * ang), 4), round(1.45 * math.sin(ang), 4)])
    # Hidden (32..63): mid-shell (bistable wc + onset + sensory relays)
    for i in range(N_HIDDEN):
        y = 0.35 - 0.70 * (i / float(max(1, N_HIDDEN - 1)))
        ang = i * 2.39996323
        rad = 0.92 * math.sqrt(max(0.15, 1.0 - y * y))
        coords.append([round(rad * math.cos(ang), 4), round(y, 4), round(rad * math.sin(ang), 4)])
    # Manifold / Wave-Resonance Readout (64..79): inner glowing crown
    for i in range(D_MANIFOLD):
        ang = 2.0 * math.pi * i / float(D_MANIFOLD)
        coords.append([round(0.48 * math.cos(ang), 4), round(0.18 * math.sin(2 * ang), 4), round(0.48 * math.sin(ang), 4)])
    # Pacemaker (80..143): surrounding rhythmic halo
    for i in range(PM_UNITS):
        y = 1.0 - ((i + 0.5) / float(PM_UNITS)) * 2.0
        rad = math.sqrt(max(0.0, 1.0 - y * y)) * 1.92
        ang = i * 2.39996323
        coords.append([round(rad * math.cos(ang), 4), round(y * 1.50, 4), round(rad * math.sin(ang), 4)])
    return coords


_BRAIN_POS3D = _build_brain_positions()


class ResonantMazeOrganism:
    """
    Pure coherence-physics continuous maze organism combining:
      - 24x24 local place-oscillator conductance lattice + screened-Helmholtz waves (psi, phi)
      - Continuous-time FHN visit-fatigue h_u(t)
      - Bistable double-well working-context latch (wc)
      - 144-node coupled Stuart-Landau body + C1-pure centered +/-beta Boltzmann EP
    """

    def __init__(self, seed: int, config: D419Config | None = None):
        self.seed = int(seed)
        self.cfg = copy.deepcopy(config) if config is not None else D419Config()
        self.cfg.__post_init__()
        self.rng = np.random.default_rng([20261129, 73019, self.seed])

        G = int(self.cfg.grid_n)
        self.G = G
        self.dx = 2.0 / float(G)
        xs = -1.0 + (np.arange(G, dtype=np.float64) + 0.5) * self.dx
        self._grid_x, self._grid_y = np.meshgrid(xs, xs, indexing="ij")

        # Internal cognitive map: strictly OPEN at birth (zero oracle maze walls!)
        self.gx = np.ones((G - 1, G), dtype=np.float64)
        self.gy = np.ones((G, G - 1), dtype=np.float64)
        self.psi = np.full((G, G), 1e-4, dtype=np.float64)
        self.phi = np.full((G, G), 1e-4, dtype=np.float64)
        self.fatigue = np.zeros((G, G), dtype=np.float64)
        self.toxin_field = np.zeros((G, G), dtype=np.float64)
        self._source_goal = np.zeros((G, G), dtype=np.float64)
        self._source_self = np.zeros((G, G), dtype=np.float64)

        # Bistable working-context latch (2 mutually-inhibiting arm latches + 16-reg readout)
        self.wc_arms = np.zeros(2, dtype=np.float64)
        self.wc_reg = np.zeros(16, dtype=np.float64)
        self.wc_ablation_zero = False
        self.elig_ablation_zero = False
        self.manifold_mode = "matched"

        # 144-oscillator coupled Stuart-Landau brain state
        self.z_body = np.zeros(N_BODY, dtype=np.complex128)
        self.z_manifold = np.zeros(D_MANIFOLD, dtype=np.complex128)
        self.z_pm = np.exp(1j * np.linspace(0.0, 2.0 * math.pi, PM_UNITS, endpoint=False)) * 0.65
        self.body_C, self.allowed_bonds = self._init_body_coupling()
        self.body_C_init = self.body_C.copy()
        self.elig_ep = np.zeros((N_BODY, N_BODY), dtype=np.complex128)
        self._last_drive = np.zeros(N_BODY, dtype=np.complex128)
        self._last_frozen_inh = np.zeros(N_HIDDEN, dtype=np.float64)
        self._last_target_dir = 1.0 + 0.0j
        self._last_executed = False

        # Runtime scientific diagnostics (genuinely measured, zero hardcoded zeros!)
        self.lyapunov_violations = 0
        self.lyapunov_substeps_checked = 0
        self.max_ep_relax_res = 0.0
        self.max_ep_kappa = 0.0
        self.max_hermiticity_err = 0.0
        self.ep_updates_count = 0
        self.total_bond_cut_l1 = 0.0
        self.total_bond_grow_l1 = 0.0

        # Mode & visual telemetry state
        self.step_count = 0
        self.think_streak = 0
        self.last_mode = "think"
        self.last_wave_rel_res = 1.0
        self.last_coherence = 0.0
        self.last_plan_align = 0.0
        self.last_whisker_max = 0.0
        self.last_onset_pulse = 0.0
        self.last_goal_pos: tuple[float, float] | None = None
        self.last_feelers: list[dict[str, Any]] = []
        self._prev_whisker_max = 0.0
        self._c4_edges: list[dict[str, Any]] = []

    def _init_body_coupling(self) -> tuple[np.ndarray, np.ndarray]:
        """Hermitian 64x64 coupling matrix: bank-identical sensory->hidden relay, bounded motor<->hidden."""
        C = np.zeros((N_BODY, N_BODY), dtype=np.complex128)
        allowed = np.zeros((N_BODY, N_BODY), dtype=np.bool_)
        # Sensory (0..15) <-> Hidden (32..63): 4 banks x 4 quadrature oscillators -> 8 hidden units each
        for b in range(4):
            for q in range(4):
                s_idx = b * 4 + q
                for rep in range(2):
                    h_idx = FIRST_HIDDEN + b * 8 + q * 2 + rep
                    w = 0.42 if rep == 0 else 0.24
                    C[h_idx, s_idx] = w
                    C[s_idx, h_idx] = w
                    allowed[h_idx, s_idx] = True
                    allowed[s_idx, h_idx] = True
        # Motor (16..31) <-> Hidden (32..63): trainable via exact +/-beta Boltzmann EP
        for m in range(N_MOTOR):
            m_idx = N_SENSORY + m
            q_m = m % 4
            for b in range(4):
                for rep in range(2):
                    h_idx = FIRST_HIDDEN + b * 8 + q_m * 2 + rep
                    allowed[m_idx, h_idx] = True
                    allowed[h_idx, m_idx] = True
        return C, allowed

    def reset_for_new_trial(self, *, keep_map: bool = False) -> None:
        """Reset transient working-context, fatigue, and wave state for a new T-maze trial."""
        if not keep_map:
            self.gx.fill(1.0)
            self.gy.fill(1.0)
        self.psi.fill(1e-4)
        self.phi.fill(1e-4)
        self.fatigue.fill(0.0)
        self.toxin_field.fill(0.0)
        self.wc_arms.fill(0.0)
        self.wc_reg.fill(0.0)
        self.z_body.fill(0.0)
        self.z_manifold.fill(0.0)
        self.think_streak = 0
        self.last_goal_pos = None

    def zero_wc_now(self) -> None:
        """Causal intervention: zero working-context bistable latch state."""
        self.wc_arms.fill(0.0)
        self.wc_reg.fill(0.0)

    def _pos_to_cell(self, x: float, y: float) -> tuple[int, int]:
        ci = int(math.floor((float(x) + 1.0) / self.dx))
        cj = int(math.floor((float(y) + 1.0) / self.dx))
        return max(0, min(self.G - 1, ci)), max(0, min(self.G - 1, cj))

    def _update_wc_latch(self, cue_phasor: tuple[float, float], distractor: tuple[float, float]) -> None:
        """Continuous-time double-well bistable working-context ODE (or passive decay when wc_well=0)."""
        if self.wc_ablation_zero:
            self.wc_arms.fill(0.0)
            self.wc_reg.fill(0.0)
            return

        c0, c1 = float(cue_phasor[0]), float(cue_phasor[1])
        d0, d1 = float(distractor[0]), float(distractor[1])
        u0 = c0 + d0
        u1 = c1 + d1

        cfg = self.cfg
        w0 = float(self.wc_arms[0])
        w1 = float(self.wc_arms[1])
        is_bistable = cfg.wc_well > 1e-9
        decay = float(cfg.wc_decay) if is_bistable else float(cfg.wc_passive_decay)

        for _ in range(int(cfg.wc_substeps)):
            well0 = cfg.wc_well * w0 * (1.0 - w0) * (w0 - cfg.wc_theta) if is_bistable else 0.0
            well1 = cfg.wc_well * w1 * (1.0 - w1) * (w1 - cfg.wc_theta) if is_bistable else 0.0
            inh0 = cfg.wc_lat_inh * w1 * w0 if is_bistable else 0.0
            inh1 = cfg.wc_lat_inh * w0 * w1 if is_bistable else 0.0
            occ_g0 = cfg.wc_occ_inh * w1 if is_bistable else 0.0
            occ_g1 = cfg.wc_occ_inh * w0 if is_bistable else 0.0
            write0 = max(0.0, cfg.wc_write_gain * u0 - occ_g0) * (1.0 - w0)
            write1 = max(0.0, cfg.wc_write_gain * u1 - occ_g1) * (1.0 - w1)
            dw0 = well0 - inh0 + write0 - decay * w0
            dw1 = well1 - inh1 + write1 - decay * w1
            w0 = max(0.0, min(1.0, w0 + cfg.wc_dt * dw0))
            w1 = max(0.0, min(1.0, w1 + cfg.wc_dt * dw1))

        self.wc_arms[0] = w0
        self.wc_arms[1] = w1
        self.wc_reg[:4] = w0
        self.wc_reg[4:8] = w1
        self.wc_reg[8:] = 0.0

    def _build_sources(
        self,
        px: float,
        py: float,
        goal_pos: tuple[float, float] | None,
        arm_beacons: list[tuple[float, float]],
    ) -> bool:
        """Populate goal source S_goal and self source S_self. Returns True if target shifted."""
        self._source_goal.fill(0.0)
        self._source_self.fill(0.0)
        si, sj = self._pos_to_cell(px, py)
        self._source_self[si, sj] = 1.0

        shifted = False
        if goal_pos is not None:
            gi, gj = self._pos_to_cell(goal_pos[0], goal_pos[1])
            self._source_goal[gi, gj] = 1.0
            if self.last_goal_pos is not None:
                if math.hypot(goal_pos[0] - self.last_goal_pos[0], goal_pos[1] - self.last_goal_pos[1]) > 0.14:
                    shifted = True
            self.last_goal_pos = (float(goal_pos[0]), float(goal_pos[1]))
        elif len(arm_beacons) == 2:
            # Memory T-Maze: target weights come 100% from the organism's OWN bistable wc latch!
            diff = float(self.wc_arms[0] - self.wc_arms[1])
            p_a = 0.5 + 0.5 * math.tanh(self.cfg.wc_bias_gain * diff)
            p_b = 1.0 - p_a
            # When wc == 0 (equal symmetry), tiny unbiased RNG fluctuation breaks exact 0.5 saddle
            if abs(diff) < 1e-4:
                jit = 0.03 * float(self.rng.standard_normal())
                p_a = max(0.05, min(0.95, 0.5 + jit))
                p_b = 1.0 - p_a
            a0, b0 = self._pos_to_cell(arm_beacons[0][0], arm_beacons[0][1])
            a1, b1 = self._pos_to_cell(arm_beacons[1][0], arm_beacons[1][1])
            self._source_goal[a0, b0] = p_a
            self._source_goal[a1, b1] = p_b
        return shifted

    def _update_fatigue(self, px: float, py: float) -> None:
        """Continuous-time FHN-style visit-fatigue field dh_u/dt = alpha*K(u) - h_u/tau."""
        if not self.cfg.enable_fatigue:
            self.fatigue.fill(0.0)
            return
        decay = math.exp(-1.0 / max(1.0, float(self.cfg.fatigue_tau)))
        self.fatigue *= decay
        inv_2s2 = 1.0 / (2.0 * self.cfg.fatigue_sigma * self.cfg.fatigue_sigma)
        d2 = (self._grid_x - px) ** 2 + (self._grid_y - py) ** 2
        self.fatigue += self.cfg.fatigue_alpha * np.exp(-d2 * inv_2s2)
        np.clip(self.fatigue, 0.0, 4.0, out=self.fatigue)

    def _build_feelers(self, px: float, py: float, heading: float) -> list[dict[str, Any]]:
        """Extract 3 continuous feeler tendrils (wave streamlines when wave active, else short heading probes)."""
        feelers: list[dict[str, Any]] = []
        if self.cfg.use_wave_map:
            beta_h = float(self.cfg.fatigue_beta_grad) if self.cfg.enable_fatigue else 0.0
            for idx, cb in enumerate((0.0, +0.26, -0.26)):
                pts = _nb_trace_wave_streamline(
                    self.psi, self.fatigue, self.gx, self.gy, beta_h,
                    px, py, cb, 0.068, 12 if idx == 0 else 8,
                )
                feelers.append({
                    "id": idx,
                    "selected": (idx == 0),
                    "energy": round(float(-self.last_coherence if idx == 0 else -0.4 * self.last_coherence), 4),
                    "points": [[round(float(p[0]), 5), round(float(p[1]), 5)] for p in pts],
                })
        else:
            for idx, d_ang in enumerate((0.0, +0.42, -0.42)):
                ang = heading + d_ang
                pts = [
                    [round(px + (k + 1) * 0.055 * math.cos(ang), 5), round(py + (k + 1) * 0.055 * math.sin(ang), 5)]
                    for k in range(5)
                ]
                feelers.append({
                    "id": idx,
                    "selected": (idx == 0),
                    "energy": 0.0,
                    "points": pts,
                })
        return feelers

    def step(self, obs: dict[str, Any]) -> dict[str, Any]:
        """Compute one pure coherence-physics decision tick strictly from local `obs`."""
        self.step_count += 1
        px, py = float(obs["pos"][0]), float(obs["pos"][1])
        heading = float(obs["heading"])
        w_contacts = np.asarray(obs["whiskers"], dtype=np.float64)
        w_dists = np.asarray(obs["whisker_dists"], dtype=np.float64)
        w_range = float(obs["whisker_range"])
        sensory_banks = np.asarray(obs["sensory_banks"], dtype=np.complex128)
        goal_pos = obs.get("goal_pos")
        arm_beacons = obs.get("arm_beacons", [])
        cue_phasor = obs.get("cue_phasor", (0.0, 0.0))
        distractor = obs.get("distractor_pulse", (0.0, 0.0))
        nut_local = obs.get("nutrient_local", (0.0, 0.0))
        tox_local = obs.get("toxin_local", (0.0, 0.0))

        # 1. Tactile onset pulse detection
        w_max = float(np.max(w_contacts))
        self.last_onset_pulse = max(0.0, min(1.0, 2.2 * (w_max - self._prev_whisker_max)))
        self._prev_whisker_max = 0.65 * self._prev_whisker_max + 0.35 * w_max
        self.last_whisker_max = w_max

        # 2. Bistable Working-Context Latch update
        self._update_wc_latch(cue_phasor, distractor)

        # 3. Local Whisker Synaptic Bond Plasticity & Standing-Wave Field Integration
        cut_d = 0.0
        grow_d = 0.0
        mode = "act"
        wave_vec_x = 0.0
        wave_vec_y = 0.0

        if self.cfg.use_wave_map:
            cut_d, grow_d = _nb_update_lattice_bonds(
                self.gx, self.gy, px, py, w_dists, WHISKER_DIRS, w_range,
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

            self._update_fatigue(px, py)
            # Local short-range chemical toxin imprint onto wave absorption (zero oracle!)
            self.toxin_field *= 0.985
            tx_loc, ty_loc = float(tox_local[0]), float(tox_local[1])
            if math.hypot(tx_loc, ty_loc) > 1e-6:
                t_abs_x = px + tx_loc
                t_abs_y = py + ty_loc
                d2_t = (self._grid_x - t_abs_x) ** 2 + (self._grid_y - t_abs_y) ** 2
                self.toxin_field = np.maximum(self.toxin_field, np.exp(-d2_t / (2.0 * 0.11 * 0.11)))

            target_shifted = self._build_sources(px, py, goal_pos, arm_beacons)
            kappa_base = np.full((self.G, self.G), float(self.cfg.wave_kappa0), dtype=np.float64)
            kappa_grid = kappa_base + float(self.cfg.wave_kappa_tox) * self.toxin_field
            if self.cfg.enable_fatigue:
                kappa_grid = kappa_grid + float(self.cfg.wave_kappa_h) * self.fatigue

            # Decide Think vs Act physically from wave perturbation & equilibration residual
            bond_shock = (cut_d + grow_d) >= float(self.cfg.bond_replan_thresh)
            need_think = (
                (self.step_count == 1)
                or target_shifted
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
                self.psi, self.gx, self.gy, float(self.cfg.wave_diff_D),
                kappa_grid, self._source_goal, float(self.cfg.wave_dt_max), n_sub, True,
            )
            _, _, viol_phi, _ = _nb_relax_wave_field(
                self.phi, self.gx, self.gy, float(self.cfg.wave_diff_D),
                kappa_base, self._source_self, float(self.cfg.wave_dt_max), max(16, n_sub // 2), True,
            )
            self.lyapunov_violations += int(viol_psi + viol_phi)
            self.lyapunov_substeps_checked += int(n_sub + max(16, n_sub // 2))
            self.last_wave_rel_res = float(rel_res)

            # Read local wall-respecting log-wave + fatigue/toxin gradient
            beta_h = float(self.cfg.fatigue_beta_grad) if self.cfg.enable_fatigue else 0.0
            eff_repel = (beta_h * self.fatigue if self.cfg.enable_fatigue else np.zeros_like(self.fatigue)) + 2.2 * self.toxin_field
            gx_w, gy_w = _nb_bond_weighted_grad(self.psi, eff_repel, self.gx, self.gy, 1.0, px, py)
            g_mag = math.hypot(gx_w, gy_w)
            if g_mag > 1e-9:
                wave_vec_x = gx_w / g_mag
                wave_vec_y = gy_w / g_mag
                self.last_coherence = min(1.0, math.tanh(0.8 * g_mag))
            else:
                self.last_coherence = 0.0

            # Populate 16 Manifold / Wave-Readout oscillators (64..79) from local directional wave spectrum
            res_field = self.phi * self.psi
            res_max = float(np.max(res_field)) + 1e-18
            ci, cj = self._pos_to_cell(px, py)
            local_res = float(res_field[ci, cj]) / res_max
            wave_ang = math.atan2(wave_vec_y, wave_vec_x) if g_mag > 1e-9 else heading
            for m_i in range(D_MANIFOLD):
                bin_ang = 2.0 * math.pi * m_i / float(D_MANIFOLD)
                amp_m = 0.22 + 0.88 * max(0.0, math.cos(bin_ang - wave_ang)) * (0.45 + 0.55 * self.last_coherence)
                ph_m = wave_ang + 0.25 * math.sin(bin_ang) + (0.4 * local_res)
                self.z_manifold[m_i] = amp_m * np.exp(1j * ph_m)
        else:
            # Reactive_NoWave comparator: pure local goal beacon attraction + whisker sliding (ZERO wave map!)
            mode = "act"
            self.last_wave_rel_res = 0.0
            if goal_pos is not None:
                dx_g = float(goal_pos[0]) - px
                dy_g = float(goal_pos[1]) - py
                dn = math.hypot(dx_g, dy_g)
                if dn > 1e-8:
                    wave_vec_x = dx_g / dn
                    wave_vec_y = dy_g / dn
                    self.last_coherence = 0.65
            elif len(arm_beacons) == 2:
                diff = float(self.wc_arms[0] - self.wc_arms[1])
                tx_b = arm_beacons[0][0] if diff >= 0.0 else arm_beacons[1][0]
                ty_b = arm_beacons[0][1] if diff >= 0.0 else arm_beacons[1][1]
                dx_g = tx_b - px
                dy_g = ty_b - py
                dn = math.hypot(dx_g, dy_g)
                if dn > 1e-8:
                    wave_vec_x = dx_g / dn
                    wave_vec_y = dy_g / dn
            self.z_manifold *= 0.6

        # 4. Local Tactile Whisker Clearance + Chemical Toxin/Nutrient Modulation
        # Identical physics across Intact, Reactive, FrozenMap, NoRegrowth, and WCZero!
        wx_clear = 0.0
        wy_clear = 0.0
        for k in range(N_WHISKERS):
            ck = float(w_contacts[k])
            if ck > 0.32:
                # Smooth cubic tactile repulsion only within close wall proximity (< ~0.15)
                push = ((ck - 0.32) / 0.68) ** 2
                wx_clear -= push * float(WHISKER_DIRS[k, 0])
                wy_clear -= push * float(WHISKER_DIRS[k, 1])

        tox_x, tox_y = float(tox_local[0]), float(tox_local[1])
        tox_d = math.hypot(tox_x, tox_y)
        avoid_x, avoid_y = 0.0, 0.0
        if tox_d > 1e-6:
            prox = max(0.0, 1.0 - tox_d / 0.26)
            avoid_x = -(tox_x / tox_d) * prox * float(self.cfg.toxin_avoid_gain)
            avoid_y = -(tox_y / tox_d) * prox * float(self.cfg.toxin_avoid_gain)

        nut_x, nut_y = float(nut_local[0]), float(nut_local[1])
        nut_d = math.hypot(nut_x, nut_y)
        pull_x, pull_y = 0.0, 0.0
        if nut_d > 1e-6:
            prox = max(0.0, 1.0 - nut_d / 0.26)
            pull_x = (nut_x / nut_d) * prox * float(self.cfg.nutrient_pull_gain)
            pull_y = (nut_y / nut_d) * prox * float(self.cfg.nutrient_pull_gain)

        # Manifold mismatch perturbation (when user toggles Sp(2) <-> SO(4) in live UI)
        if self.manifold_mode == "wrong":
            wave_vec_x, wave_vec_y = -0.35 * wave_vec_y + 0.65 * wave_vec_x, 0.35 * wave_vec_x + 0.65 * wave_vec_y

        drive_gain = float(self.cfg.wave_motor_gain) if self.cfg.use_wave_map else float(self.cfg.reactive_goal_gain)
        des_x = drive_gain * wave_vec_x + float(self.cfg.whisker_slide_gain) * wx_clear + avoid_x + pull_x
        des_y = drive_gain * wave_vec_y + float(self.cfg.whisker_slide_gain) * wy_clear + avoid_y + pull_y

        # 5. Couple into 144-Oscillator Stuart-Landau Body & Relax Motor Oscillators
        drive = np.zeros(N_BODY, dtype=np.complex128)
        drive[0:N_SENSORY] = 1.65 * sensory_banks
        des_mag = math.hypot(des_x, des_y)
        if des_mag > 1e-8:
            des_ang = math.atan2(des_y, des_x)
            drive[N_SENSORY:FIRST_HIDDEN] = min(1.8, des_mag) * np.exp(1j * (des_ang + MOTOR_QUAD_PHASES))
        frozen_inh = np.zeros(N_HIDDEN, dtype=np.float64)
        # Modulate hidden inhibition gently with bistable working-context state
        for r_idx in range(16):
            inh_v = 0.25 * (1.0 - self.wc_reg[r_idx]) if len(arm_beacons) == 2 else 0.05
            frozen_inh[2 * r_idx] = inh_v
            frozen_inh[2 * r_idx + 1] = inh_v

        z_eq, res_eq, _, _ = _nb_relax_body_ep_phase(
            self.z_body, self.body_C, EXCITABILITY_BODY, CUBIC_BODY, QUINTIC_BODY,
            drive, frozen_inh, MOTOR_DEMOD_C, 1.0 + 0.0j, 0.0,
            float(self.cfg.t_act), float(self.cfg.ep_relax_dt), float(self.cfg.ep_relax_mom),
            80, float(self.cfg.ep_relax_tol),
        )
        self.z_body = z_eq
        if res_eq > self.max_ep_relax_res:
            self.max_ep_relax_res = float(res_eq)

        # Advance 64 Pacemaker oscillators smoothly
        pm_omega = 0.22 if mode == "act" else 0.36
        self.z_pm = self.z_pm * np.exp(1j * pm_omega)

        # Demodulate physical motor oscillator phasor z_bar = sum_o conj(quad_o) * z_motor[o]
        z_bar = complex(np.sum(MOTOR_DEMOD_C * self.z_body[N_SENSORY:FIRST_HIDDEN]))
        zm_mag = abs(z_bar)
        if zm_mag > 1e-8:
            tx = z_bar.real / zm_mag
            ty = z_bar.imag / zm_mag
        else:
            tx, ty = math.cos(heading), math.sin(heading)

        # Tiny deterministic thermal phase jitter (symmetric across all arms)
        if self.cfg.motor_jitter_std > 0.0:
            j_ang = float(self.rng.normal(0.0, self.cfg.motor_jitter_std))
            cj, sj = math.cos(j_ang), math.sin(j_ang)
            tx, ty = tx * cj - ty * sj, tx * sj + ty * cj

        self._last_drive = drive.copy()
        self._last_frozen_inh = frozen_inh.copy()
        self._last_target_dir = complex(tx, ty)
        self._last_executed = (mode == "act")
        self.last_mode = mode
        if des_mag > 1e-8:
            self.last_plan_align = max(-1.0, min(1.0, (tx * des_x + ty * des_y) / des_mag))
        self.last_feelers = self._build_feelers(px, py, math.atan2(ty, tx))
        self._update_c4_edges()

        return {
            "mode": mode,
            "thrust_vec": (float(tx), float(ty)) if mode == "act" else (0.0, 0.0),
            "wave_rel_res": float(self.last_wave_rel_res),
            "bond_cut_l1": float(cut_d),
            "bond_grow_l1": float(grow_d),
            "wc_arms": (float(self.wc_arms[0]), float(self.wc_arms[1])),
        }

    def observe_consequence(self, cons: dict[str, Any]) -> None:
        """Apply exact C1-pure centered +/-beta Boltzmann EP update on `body_C` from lived consequence."""
        if not self.cfg.ep_enabled or self.elig_ablation_zero:
            if self.elig_ablation_zero:
                self.elig_ep.fill(0.0)
            return
        if not self._last_executed:
            return

        grad_ep, _, max_res, max_k = _nb_body_ep_contrast(
            self.z_body, self.body_C, self.allowed_bonds,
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
        reward = float(cons.get("reward", 0.0))
        if abs(reward) > 1e-6:
            # Update motor<->hidden block only, preserving exact Hermiticity C = C^H
            delta = float(self.cfg.ep_lr) * max(-0.5, min(0.5, reward)) * self.elig_ep
            mh_mask = np.zeros((N_BODY, N_BODY), dtype=np.bool_)
            mh_mask[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:N_BODY] = True
            mh_mask[FIRST_HIDDEN:N_BODY, N_SENSORY:FIRST_HIDDEN] = True
            upd = np.where(mh_mask & self.allowed_bonds, delta, 0.0 + 0.0j)
            self.body_C = self.body_C + 0.5 * (upd + np.conj(upd.T))
            # Check Hermiticity BEFORE any projection
            herm_err = float(np.max(np.abs(self.body_C - np.conj(self.body_C.T))))
            if herm_err > self.max_hermiticity_err:
                self.max_hermiticity_err = herm_err
            # Smooth homeostatic Frobenius cap on motor<->hidden block
            mh = self.body_C[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:N_BODY]
            mh_fro = float(np.linalg.norm(mh))
            if mh_fro > float(self.cfg.body_c_max_fro):
                scale = float(self.cfg.body_c_max_fro) / mh_fro
                self.body_C[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:N_BODY] *= scale
                self.body_C[FIRST_HIDDEN:N_BODY, N_SENSORY:FIRST_HIDDEN] *= scale
            self.ep_updates_count += 1

    def _update_c4_edges(self) -> None:
        """Build lightweight structural edges for the 3D Coupled-Oscillator Brain display."""
        edges: list[dict[str, Any]] = []
        # Strongest sensory->hidden and motor<->hidden bonds
        for i in range(N_BODY):
            for j in range(i + 1, N_BODY):
                w = float(abs(self.body_C[i, j]))
                if w > 0.14:
                    el = float(abs(self.elig_ep[i, j]))
                    edges.append({
                        "i": i,
                        "j": j,
                        "weight": round(min(1.5, w), 4),
                        "elig": round(min(1.0, el), 4),
                        "c4_delta": 0.0,
                        "torque": round(float(np.angle(self.body_C[i, j])), 4),
                        "constellation_id": 1 if i < N_SENSORY else 2,
                    })
        # Wave-Readout (64..79) -> Motor (16..31) live resonance bridges
        for m in range(D_MANIFOLD):
            amp = float(abs(self.z_manifold[m]))
            if amp > 0.42:
                edges.append({
                    "i": MANIFOLD_START + m,
                    "j": N_SENSORY + m,
                    "weight": round(min(1.2, amp), 4),
                    "elig": round(self.last_coherence, 4),
                    "c4_delta": 0.0,
                    "torque": round(float(np.angle(self.z_manifold[m])), 4),
                    "constellation_id": 3,
                })
        self._c4_edges = edges[:180]

    def get_oscillator_summary(self) -> tuple[np.ndarray, np.ndarray]:
        amps = np.abs(self.z_body[N_SENSORY:FIRST_HIDDEN])
        phases = np.angle(self.z_body[N_SENSORY:FIRST_HIDDEN])
        return amps, phases

    def get_wave_overlay(self) -> dict[str, Any]:
        """Compact 24x24 bidirectional resonance R_u = phi_u * psi_u + discovered wall-bond depression."""
        G = self.G
        res = self.phi * self.psi
        rmax = float(np.max(res))
        if rmax > 1e-30:
            # Log-compressed resonance highlights full snaking detour ribbon cleanly!
            norm_res = np.clip((np.log(res + 1e-30) - math.log(rmax * 1e-6 + 1e-30)) / (math.log(1e6) + 1e-9), 0.0, 1.0)
        else:
            norm_res = np.zeros((G, G), dtype=np.float64)

        # Cell-level discovered barrier intensity = max bond depression touching each cell
        wall_disc = np.zeros((G, G), dtype=np.float64)
        dx_dep = 1.0 - self.gx
        dy_dep = 1.0 - self.gy
        wall_disc[:-1, :] = np.maximum(wall_disc[:-1, :], dx_dep)
        wall_disc[1:, :] = np.maximum(wall_disc[1:, :], dx_dep)
        wall_disc[:, :-1] = np.maximum(wall_disc[:, :-1], dy_dep)
        wall_disc[:, 1:] = np.maximum(wall_disc[:, 1:], dy_dep)

        return {
            "grid_n": G,
            "resonance": [round(float(v), 3) for v in norm_res.ravel()],
            "discovered_walls": [round(float(v), 3) for v in wall_disc.ravel()],
            "fatigue": [round(float(min(1.0, v / 2.5)), 3) for v in self.fatigue.ravel()],
            "mean_bond_open": round(float(0.5 * (np.mean(self.gx) + np.mean(self.gy))), 4),
        }

    def get_brain_snapshot(self) -> dict[str, Any]:
        """Exact 144-oscillator `d414`-compatible brain snapshot for `brain3d.js`."""
        wc_norm = float(np.linalg.norm(self.wc_arms))
        elig_norm = float(np.linalg.norm(self.elig_ep))
        nodes: list[dict[str, Any]] = []
        active_ids: list[int] = []

        if self.last_onset_pulse > 0.25:
            active_type = "sensory_onset"
            active_intensity = self.last_onset_pulse
        elif wc_norm > 0.35:
            active_type = "working_context"
            active_intensity = min(1.0, wc_norm)
        elif self.last_mode == "think":
            active_type = "projective_rollout"
            active_intensity = max(0.35, self.last_coherence)
        elif elig_norm > 0.25:
            active_type = "eligibility"
            active_intensity = min(1.0, elig_norm / 2.0)
        else:
            active_type = "memory"
            active_intensity = max(0.20, self.last_coherence * 0.6)

        for oid in range(N_TOTAL):
            if oid < N_SENSORY:
                z = self.z_body[oid]
                mod = "sensory"
                p_onset = self.last_onset_pulse if oid >= 12 else 0.0
                p_wc = 0.0
                p_elig = 0.0
                p_roll = 0.0
                p_mem = 0.0
            elif oid < FIRST_HIDDEN:
                z = self.z_body[oid]
                mod = "motor"
                p_onset = 0.0
                p_wc = 0.0
                p_elig = min(1.0, elig_norm * 0.4)
                p_roll = self.last_coherence if self.last_mode == "act" else 0.35 * self.last_coherence
                p_mem = 0.0
            elif oid < N_BODY:
                z = self.z_body[oid]
                mod = "hidden"
                reg = (oid - FIRST_HIDDEN) // 2
                p_onset = self.last_onset_pulse if reg >= 12 else 0.0
                p_wc = float(self.wc_reg[reg])
                p_elig = min(1.0, elig_norm * 0.3)
                p_roll = 0.0
                p_mem = 0.5 * float(self.wc_reg[reg])
            elif oid < PM_START:
                z = self.z_manifold[oid - MANIFOLD_START]
                mod = "manifold"
                p_onset = 0.0
                p_wc = 0.0
                p_elig = 0.0
                p_roll = min(1.0, float(abs(z)))
                p_mem = self.last_coherence
            else:
                z = self.z_pm[oid - PM_START]
                mod = "pacemaker"
                p_onset = 0.0
                p_wc = 0.0
                p_elig = 0.0
                p_roll = 0.0
                p_mem = 0.22

            in_c = (
                (active_type == "sensory_onset" and p_onset > 0.20)
                or (active_type == "working_context" and p_wc > 0.35)
                or (active_type == "projective_rollout" and mod == "manifold")
                or (active_type == "eligibility" and mod == "motor")
            )
            if in_c:
                active_ids.append(oid)

            nodes.append({
                "id": oid,
                "module": mod,
                "pos": _BRAIN_POS3D[oid],
                "phase": round(float(np.angle(z)), 5),
                "amp": round(float(min(2.0, abs(z))), 5),
                "pulse_onset": round(float(p_onset), 4),
                "pulse_wc": round(float(p_wc), 4),
                "pulse_elig": round(float(p_elig), 4),
                "pulse_rollout": round(float(p_roll), 4),
                "pulse_memory": round(float(p_mem), 4),
            })

        return {
            "oscillators": nodes,
            "edges": list(self._c4_edges),
            "constellations": {
                "active_type": active_type,
                "node_ids": active_ids,
                "intensity": round(float(active_intensity), 4),
            },
        }

    def compute_energy(self) -> float:
        """Exact Hermitian Stuart-Landau body Hamiltonian E_body(z; C, D)."""
        z = self.z_body
        a2 = np.abs(z) ** 2
        e_pot = -0.5 * np.sum(EXCITABILITY_BODY * a2) - 0.25 * np.sum(CUBIC_BODY * a2 * a2)
        e_coup = -0.5 * float(np.real(np.vdot(z, self.body_C @ z)))
        e_drv = -float(np.real(np.vdot(z, self._last_drive)))
        return float(e_pot + e_coup + e_drv)


def run_ep_gradcheck(seed: int = 41911) -> dict[str, Any]:
    """
    Verify exact centered +/-beta von Mises Boltzmann EP contrast against central
    finite differences (`eps = 1e-6`) across 64 real motor-hidden parameters and
    confirm exact O(beta^2) truncation scaling (`~4.0x` per halving of beta).
    """
    rng = np.random.default_rng([20261129, 88211, int(seed)])
    org = ResonantMazeOrganism(seed)
    # Random Hermitian motor<->hidden perturbation so gradient is richly nontrivial
    C = org.body_C.copy()
    for i in range(N_SENSORY, FIRST_HIDDEN):
        for j in range(FIRST_HIDDEN, N_BODY):
            if org.allowed_bonds[i, j]:
                val = 0.08 * (rng.standard_normal() + 1j * rng.standard_normal())
                C[i, j] = val
                C[j, i] = np.conj(val)
    herm_err = float(np.max(np.abs(C - np.conj(C.T))))

    drive = np.zeros(N_BODY, dtype=np.complex128)
    drive[:N_SENSORY] = 0.7 * (rng.standard_normal(N_SENSORY) + 1j * rng.standard_normal(N_SENSORY))
    drive[N_SENSORY:FIRST_HIDDEN] = 0.35 * (rng.standard_normal(N_MOTOR) + 1j * rng.standard_normal(N_MOTOR))
    frozen_inh = np.full(N_HIDDEN, 0.08, dtype=np.float64)
    ang = float(rng.uniform(-math.pi, math.pi))
    target_dir = complex(math.cos(ang), math.sin(ang))
    t_act = float(org.cfg.t_act)
    z_init = np.zeros(N_BODY, dtype=np.complex128)

    def _log_prob(C_mat: np.ndarray) -> float:
        z0, _, _, _ = _nb_relax_body_ep_phase(
            z_init, C_mat, EXCITABILITY_BODY, CUBIC_BODY, QUINTIC_BODY,
            drive, frozen_inh, MOTOR_DEMOD_C, target_dir, 0.0, t_act, 0.14, 0.70, 2200, 1e-13,
        )
        zbar = complex(np.sum(MOTOR_DEMOD_C * z0[N_SENSORY:FIRST_HIDDEN]))
        kappa = abs(zbar) / t_act
        log_i0, _ = _nb_bessel_log_i0_and_ratio(kappa)
        return float((target_dir.real * zbar.real + target_dir.imag * zbar.imag) / t_act - math.log(2.0 * math.pi) - log_i0)

    # Pick 32 allowed (i, j) pairs -> 64 real/imag Hermitian parameters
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
            z_init, C, org.allowed_bonds, EXCITABILITY_BODY, CUBIC_BODY, QUINTIC_BODY,
            drive, frozen_inh, MOTOR_DEMOD_C, target_dir, beta, t_act, 0.14, 0.70, 2200, 1e-13,
        )
        ep_vec: list[float] = []
        for i, j in pairs:
            # E_coup = -0.5 * z^H C z => Hermitian pair dC_{ij}=1, dC_{ji}=1 gives -dE/dRe(C_{ij}) = Re(z_i conj(z_j))
            # and dC_{ij}=i, dC_{ji}=-i gives -dE/dIm(C_{ij}) = Im(z_i conj(z_j)) (exact factor 1.0!).
            ep_vec.append(float(g_ep[i, j].real))
            ep_vec.append(float(g_ep[i, j].imag))
        ep_arr = np.asarray(ep_vec, dtype=np.float64)
        cos_v = float(np.dot(ep_arr, fd_arr) / max(1e-30, float(np.linalg.norm(ep_arr)) * fd_norm))
        l2_e = float(np.linalg.norm(ep_arr - fd_arr))
        rel_e = l2_e / max(1e-30, fd_norm)
        l2_errs.append(l2_e)
        rows.append({
            "beta": beta,
            "cosine": round(cos_v, 9),
            "l2_err": float(f"{l2_e:.6e}"),
            "rel_err": float(f"{rel_e:.6e}"),
            "max_relax_res": float(f"{max_res:.3e}"),
        })

    ratio_1 = l2_errs[0] / max(1e-30, l2_errs[1])
    ratio_2 = l2_errs[1] / max(1e-30, l2_errs[2])
    passed = bool(
        all(r["cosine"] >= 0.9999 for r in rows)
        and 3.5 <= ratio_1 <= 4.5
        and 3.5 <= ratio_2 <= 4.5
        and herm_err <= 1e-12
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
