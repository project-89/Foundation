"""CB-003Z. Derive P-only steady-trickle, shock, and parity-decoupled skew schedules."""
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import sys

import numpy as np

from average_paths import N, PUSH, SIZE, WALL
from handoff_model import carryover_schedule as y_carryover_schedule
from handoff_model import ramp_loads, wall_drop_linear
from interior_design import HIGH, I
from matched_balance import anchors
from moving_calibration import DIGEST
from observer_model import DATA as OBSERVER_DATA, read as read_observer
from strength_paths import design as ref_starts
from thickness_study import encode

HERE = Path(__file__).resolve().parent
DATA = HERE / 'inputs/steady-003z.json'

HORIZON = 40
RAMP_STEPS = 8
PHASE1_LEN = 16
SHOCK_STEP = 16
SHOCK_DELTA = -PUSH  # -0.02 lag-preserving wall translation (identical to CB-003S..X)
WIN_START = 21
WIN_END = 40
TERM_START = 36
TERM_END = 40
TARGET_GRAD = 0.040  # exact 2 * corridor_half_width

PHASE1_TIMES = tuple(range(PHASE1_LEN))
PHASE2_TIMES = tuple(range(PHASE1_LEN, HORIZON))
ALL_TIMES = tuple(range(HORIZON))
MAINT_SPARSE_TIMES = (17, 19, 21)
GRAD_SPARSE_TIMES = (9, 12, 14)

WALL_ARR = np.array(WALL, dtype=int)


def _sector_operators(step):
    dim = 2 * SIZE
    s_lin = step[:dim, :dim]
    b_load = step[:dim, -1]
    reset_proj = np.eye(dim)
    reset_proj[SIZE + I, :] = 0.0
    reset_proj[SIZE + I, I] = 1.0
    return dim, s_lin, b_load, reset_proj


def _solve_sphere_ls(g_mat, w0, q_mat, c_vec, rhs_val):
    """Minimize ||w0 + G x||^2 subject to 0.5 x^T Q x - c^T x = rhs_val (strictly positive Q).

    Completes the square: x = x_c + Q^{-1/2} y, ||y||^2 = R^2 = 2 rhs_val + c^T Q^{-1} c.
    Solves the resulting secular trust-region sphere problem to machine precision.
    """
    evals_q, evecs_q = np.linalg.eigh(q_mat)
    assert evals_q.min() > 0.5
    q_inv_sqrt = evecs_q @ np.diag(1.0 / np.sqrt(evals_q)) @ evecs_q.T
    x_c = np.linalg.solve(q_mat, c_vec)
    r_sq = 2.0 * rhs_val + float(c_vec @ x_c)
    assert r_sq > 0.0
    r_rad = float(np.sqrt(r_sq))

    w_c = w0 + g_mat @ x_c
    g_y = g_mat @ q_inv_sqrt
    a_mat = g_y.T @ g_y
    b_vec = -g_y.T @ w_c

    eig_a, u_a = np.linalg.eigh(a_mat)
    bt = u_a.T @ b_vec
    lam_min = float(eig_a[0])

    # Evaluate y(lam) = sum_i (bt_i / (eig_i + lam)) u_i for lam > -lam_min.
    # For our problem ||y(0)|| > r_rad or < r_rad; solve exact boundary root ||y(lam)|| = r_rad.
    def norm_sq(lam):
        return float(np.sum((bt / (eig_a + lam)) ** 2))

    # Find bracket on (-lam_min, +inf) where norm_sq(lam) == r_sq.
    # Since norm_sq(lam) -> +inf as lam -> -lam_min^+ (when bt[0] != 0) and -> 0 as lam -> +inf,
    # check hard-case guard first.
    assert abs(bt[0]) > 1e-14, 'Hard-case degeneracy encountered on sphere boundary'
    eps = 1e-12 * max(1.0, abs(lam_min))
    lo = -lam_min + eps
    while norm_sq(lo) < r_sq:
        eps *= 0.1
        lo = -lam_min + eps
    hi = max(1.0, abs(lam_min) + 1.0)
    while norm_sq(hi) > r_sq:
        hi *= 2.0
    for _ in range(120):
        mid = 0.5 * (lo + hi)
        if norm_sq(mid) > r_sq:
            lo = mid
        else:
            hi = mid
    lam = 0.5 * (lo + hi)
    y_opt = u_a @ (bt / (eig_a + lam))
    # Verify exact boundary constraint.
    np.testing.assert_allclose(float(y_opt @ y_opt), r_sq, rtol=1e-13, atol=1e-15)
    x_opt = x_c + q_inv_sqrt @ y_opt
    res = w0 + g_mat @ x_opt
    mse = float(np.mean(res ** 2))
    return x_opt, mse


def carryover_window(step, times, horizon, w_start, w_end, direction, wall_mode):
    """Exact homogeneous carryover optimization for a general window and mode."""
    m = len(times)
    dim, s_lin, _, reset_proj = _sector_operators(step)
    e_dir = np.zeros(dim)
    e_dir[SIZE + I] = direction

    h_mat = np.zeros((9 * m, m))
    g_win = np.zeros(m)
    for k in range(m):
        z = np.zeros(dim)
        vals = []
        for d in range(horizon):
            if d in times:
                ji = times.index(d)
                h_mat[9 * ji:9 * (ji + 1), k] = (z[SIZE:2 * SIZE] - z[:SIZE])[I]
                z = reset_proj @ z + (e_dir if ji == k else 0.0)
            z = s_lin @ z
            if w_start <= d + 1 <= w_end:
                vals.append(float(z[WALL].mean()) if wall_mode == 'mean' else float(z[0] - z[10]))
        g_win[k] = float(np.mean(vals))

    q_mat = np.eye(m) - h_mat.T @ h_mat
    np.testing.assert_allclose(q_mat, q_mat.T, atol=1e-15, rtol=0)
    eig_min = float(np.linalg.eigvalsh(q_mat).min())
    assert eig_min > 0.9
    y = np.linalg.solve(q_mat, g_win)
    quad_y = float(g_win @ y)
    assert quad_y > 0.0
    return dict(times=list(times), min_eig_Q=eig_min, g_win=g_win, q_mat=q_mat,
                y=y, quad_y=quad_y, h_mat=h_mat)


def scale_carryover(co, budget, direction):
    x = np.sqrt(2.0 * budget / co['quad_y']) * co['y']
    m = len(co['times'])
    l_pre = (co['h_mat'] @ x).reshape(m, 9)
    fuels = 0.5 * (x ** 2 - np.sum(l_pre ** 2, axis=1))
    assert np.all(fuels > 0.0), f'Non-positive fuel: {fuels.min()}'
    np.testing.assert_allclose(fuels.sum(), budget, rtol=1e-13, atol=1e-17)
    jumps = x[:, None] * direction[None, :] - l_pre
    jump_norms = np.linalg.norm(jumps, axis=1)
    resp = float(co['g_win'] @ x)
    np.testing.assert_allclose(resp, float(np.sqrt(2.0 * budget * co['quad_y'])), rtol=1e-13, atol=1e-15)
    return dict(
        times=co['times'],
        min_eig_Q=co['min_eig_Q'],
        g_win=co['g_win'].tolist(),
        x_opt=x.tolist(),
        fuels=fuels.tolist(),
        shares=(fuels / budget).tolist(),
        jump_norms=jump_norms.tolist(),
        nominal_distance=float(jump_norms.sum()),
        response_window=resp,
    )


def find_strongest_maint_sparse(step, j0, phase1_fuels, b_maint):
    """Exhaustively optimize executed Phase-2 wall MSE(21..40) over all 1,771 3-write triples in 16..38."""
    dim, s_lin, b_load, reset_proj = _sector_operators(step)
    loads = ramp_loads(j0, 1.0, HORIZON)
    e_high = np.zeros(dim)
    e_high[SIZE + I] = HIGH

    # Propagate exact Phase-1 state z_16 (end of d=15, before d=16).
    z16 = np.zeros(dim + 2)
    for d in range(PHASE1_LEN):
        lag = (z16[SIZE:2 * SIZE] - z16[:SIZE])[I]
        lag_e = 0.5 * (lag + lag[::-1])
        rad = float(np.sqrt(float(lag_e @ lag_e) + 2.0 * float(phase1_fuels[d])))
        z16[SIZE + I] = z16[I] + rad * HIGH
        z16[-1] = loads[d] - j0
        z16 = step @ z16
    z16_lin = z16[:dim].copy()

    best = (float('inf'), None, None, None)
    runner_up = (float('inf'), None)
    n_checked = 0
    for triple in combinations(range(PHASE1_LEN, HORIZON - 1), 3):
        n_checked += 1
        # Affine baseline (x = 0, i.e., reset interior lag to 0 at triple times under j = 0).
        z = z16_lin.copy()
        l0 = np.zeros((3, 9))
        w0 = []
        for d in range(PHASE1_LEN, HORIZON):
            if d in triple:
                ji = triple.index(d)
                l0[ji] = (z[SIZE:2 * SIZE] - z[:SIZE])[I]
                z = reset_proj @ z
            z = s_lin @ z + (-j0) * b_load
            if WIN_START <= d + 1 <= WIN_END:
                w0.append(float(z[WALL].mean()))
        w0 = np.array(w0)
        l0_flat = l0.reshape(27)

        # Homogeneous linear sensitivity G (20 x 3) and H (27 x 3).
        g_mat = np.zeros((WIN_END - WIN_START + 1, 3))
        h_mat = np.zeros((27, 3))
        for k in range(3):
            z = np.zeros(dim)
            wk = []
            for d in range(PHASE1_LEN, HORIZON):
                if d in triple:
                    ji = triple.index(d)
                    h_mat[9 * ji:9 * (ji + 1), k] = (z[SIZE:2 * SIZE] - z[:SIZE])[I]
                    z = reset_proj @ z + (e_high if ji == k else 0.0)
                z = s_lin @ z
                if WIN_START <= d + 1 <= WIN_END:
                    wk.append(float(z[WALL].mean()))
            g_mat[:, k] = wk

        q_mat = np.eye(3) - h_mat.T @ h_mat
        c_vec = h_mat.T @ l0_flat
        d0 = 0.5 * float(l0_flat @ l0_flat)
        x_opt, mse = _solve_sphere_ls(g_mat, w0, q_mat, c_vec, b_maint + d0)
        l_pre = (l0_flat + h_mat @ x_opt).reshape(3, 9)
        fuels = 0.5 * (x_opt ** 2 - np.sum(l_pre ** 2, axis=1))
        if np.all(x_opt > 0.0) and np.all(fuels > 0.0):
            if mse < best[0]:
                runner_up = (best[0], best[1])
                best = (mse, triple, x_opt, fuels)
            elif mse < runner_up[0]:
                runner_up = (mse, triple)

    assert n_checked == 1771
    mse_best, tr_best, x_best, f_best = best
    assert tr_best == MAINT_SPARSE_TIMES, f'Expected {MAINT_SPARSE_TIMES}, got {tr_best}'
    np.testing.assert_allclose(f_best.sum(), b_maint, rtol=1e-12, atol=1e-16)
    return dict(
        times=list(tr_best),
        x_opt=x_best.tolist(),
        fuels=f_best.tolist(),
        shares=(f_best / b_maint).tolist(),
        mse_21_40=float(mse_best),
        runner_up_times=list(runner_up[1]),
        runner_up_mse_21_40=float(runner_up[0]),
        triples_checked=n_checked,
    )


def verify_strongest_grad_sparse(step, skew):
    """Exhaustively verify (9, 12, 14) uniquely maximizes homogeneous 3-write SKEW gap over t=21..40."""
    dim, s_lin, _, reset_proj = _sector_operators(step)
    e_skew = np.zeros(dim)
    e_skew[SIZE + I] = skew
    idx_w = list(range(WIN_START - 1, WIN_END))
    n_w = len(idx_w)

    s_pow = [np.eye(dim)]
    for _ in range(HORIZON):
        s_pow.append(s_lin @ s_pow[-1])

    w_lag = np.zeros((HORIZON, 9))
    for tr in range(HORIZON):
        acc = np.zeros(9)
        for d in idx_w:
            if d >= tr:
                acc += (s_pow[d - tr + 1][0, :] - s_pow[d - tr + 1][10, :])[SIZE + I]
        w_lag[tr] = acc / n_w

    free_traj = np.zeros((HORIZON, HORIZON, dim))
    for k in range(HORIZON - 1):
        z = e_skew.copy()
        for d in range(k, HORIZON):
            z = s_lin @ z
            free_traj[k, d] = z
    g_free = np.array([float((free_traj[k, idx_w, 0] - free_traj[k, idx_w, 10]).mean()) for k in range(HORIZON)])

    best_sc, best_tr = -1.0, None
    n_checked = 0
    for t0 in range(HORIZON - 3):
        for t1 in range(t0 + 1, HORIZON - 2):
            z0_pre_t1 = free_traj[t0, t1 - 1]
            lag01 = (z0_pre_t1[SIZE:2 * SIZE] - z0_pre_t1[:SIZE])[I]
            z0_after_t1 = np.zeros((HORIZON, dim))
            z = reset_proj @ z0_pre_t1
            for d in range(t1, HORIZON):
                z = s_lin @ z
                z0_after_t1[d] = z
            g0_after_t1 = g_free[t0] - float(w_lag[t1] @ lag01)
            l01_sq = float(lag01 @ lag01)
            for t2 in range(t1 + 1, HORIZON - 1):
                n_checked += 1
                z0_pre_t2 = z0_after_t1[t2 - 1]
                lag02 = (z0_pre_t2[SIZE:2 * SIZE] - z0_pre_t2[:SIZE])[I]
                z1_pre_t2 = free_traj[t1, t2 - 1]
                lag12 = (z1_pre_t2[SIZE:2 * SIZE] - z1_pre_t2[:SIZE])[I]

                g0 = g0_after_t1 - float(w_lag[t2] @ lag02)
                g1 = g_free[t1] - float(w_lag[t2] @ lag12)
                g2 = g_free[t2]
                q00 = 1.0 - l01_sq - float(lag02 @ lag02)
                q01 = -float(lag02 @ lag12)
                q11 = 1.0 - float(lag12 @ lag12)
                det = q00 * q11 - q01 * q01
                sc = (q11 * g0 * g0 - 2.0 * q01 * g0 * g1 + q00 * g1 * g1) / det + g2 * g2
                if sc > best_sc:
                    best_sc, best_tr = sc, (t0, t1, t2)

    assert n_checked == 9139
    assert best_tr == GRAD_SPARSE_TIMES, f'Expected {GRAD_SPARSE_TIMES}, got {best_tr}'
    co = carryover_window(step, best_tr, HORIZON, WIN_START, WIN_END, skew, 'diff')
    np.testing.assert_allclose(co['quad_y'], best_sc, rtol=1e-13, atol=1e-15)
    return co, n_checked


def executed_linear_forecast(step, skew, j0, loads, even_vals, odd_vals,
                             even_mode='radius', odd_mode='radius', odd_sign=0.0,
                             shock=False):
    """Exact homogeneous relative-to-settled-load forecast using the parity-decoupled reset."""
    dim = 2 * SIZE
    z = np.zeros(dim + 2)
    wall_mean, wall_diff, wall_sq, int_diff = [], [], [], []
    even_fuels, odd_fuels, even_dists, odd_dists, step_dists = [], [], [], [], []
    k_prof = []

    for d in range(HORIZON):
        if shock and d == SHOCK_STEP:
            z[WALL_ARR] += SHOCK_DELTA
            z[SIZE + WALL_ARR] += SHOCK_DELTA

        lag = (z[SIZE:2 * SIZE] - z[:SIZE])[I]
        lag_e = 0.5 * (lag + lag[::-1])
        lag_o = 0.5 * (lag - lag[::-1])
        new_e, new_o = lag_e.copy(), lag_o.copy()
        fe_real, fo_real = 0.0, 0.0

        ev = float(even_vals[d])
        if ev != 0.0:
            if even_mode == 'distance_phase2' and d >= PHASE1_LEN:
                jump_e = ev * HIGH
                new_e = lag_e + jump_e
                fe_real = float(lag_e @ jump_e + 0.5 * ev * ev)
            else:
                rad_e = float(np.sqrt(float(lag_e @ lag_e) + 2.0 * ev))
                new_e = rad_e * HIGH
                fe_real = ev

        ov = float(odd_vals[d])
        if ov != 0.0:
            if odd_mode == 'distance':
                jump_o = float(odd_sign) * ov * skew
                new_o = lag_o + jump_o
                fo_real = float(lag_o @ jump_o + 0.5 * ov * ov)
            else:
                rad_o = float(np.sqrt(float(lag_o @ lag_o) + 2.0 * ov))
                new_o = float(odd_sign) * rad_o * skew
                fo_real = ov

        de = float(np.linalg.norm(new_e - lag_e))
        do = float(np.linalg.norm(new_o - lag_o))
        even_dists.append(de)
        odd_dists.append(do)
        step_dists.append(float(np.hypot(de, do)))
        even_fuels.append(fe_real)
        odd_fuels.append(fo_real)

        z[SIZE + I] = z[I] + new_e + new_o
        z[-1] = float(loads[d]) - j0
        z = step @ z
        k_cur = z[:SIZE].copy()
        k_prof.append(k_cur[:N].tolist())
        wall_mean.append(float(k_cur[WALL].mean()))
        wall_diff.append(float(k_cur[0] - k_cur[10]))
        wall_sq.append(float(0.5 * (k_cur[0] ** 2 + k_cur[10] ** 2)))
        int_diff.append(float(k_cur[1] - k_cur[9]))

    wm = np.array(wall_mean)
    wd = np.array(wall_diff)
    wsq = np.array(wall_sq)
    idiff = np.array(int_diff)
    win = slice(WIN_START - 1, WIN_END)
    term = slice(TERM_START - 1, TERM_END)
    return dict(
        wall_mean=wall_mean,
        wall_diff=wall_diff,
        int_diff=int_diff,
        mean_21_40=float(wm[win].mean()),
        mse_mid_21_40=float(np.mean(wm[win] ** 2)),
        mse_wall_21_40=float(np.mean(wsq[win])),
        mse_21_40=float(np.mean(wm[win] ** 2)),
        t17=float(wm[16]),
        t21=float(wm[20]),
        t40=float(wm[39]),
        term_mean_36_40=float(wm[term].mean()),
        wall_diff_21_40=float(wd[win].mean()),
        wall_diff_std_21_40=float(wd[win].std()),
        wall_diff_t21=float(wd[20]),
        wall_diff_t40=float(wd[39]),
        wall_diff_term_36_40=float(wd[term].mean()),
        int_diff_21_40=float(idiff[win].mean()),
        int_diff_t21=float(idiff[20]),
        int_diff_t40=float(idiff[39]),
        int_diff_term_36_40=float(idiff[term].mean()),
        total_even_storage=float(sum(even_fuels)),
        phase2_even_storage=float(sum(even_fuels[PHASE1_LEN:])),
        total_odd_storage=float(sum(odd_fuels)),
        total_even_distance=float(sum(even_dists)),
        phase2_even_distance=float(sum(even_dists[PHASE1_LEN:])),
        total_odd_distance=float(sum(odd_dists)),
        total_euclidean_distance=float(sum(step_dists)),
        even_step_distances=even_dists,
        odd_step_distances=odd_dists,
        mean_k_21_40=np.mean(k_prof[WIN_START - 1:WIN_END], axis=0).tolist(),
        mean_k_36_40=np.mean(k_prof[TERM_START - 1:TERM_END], axis=0).tolist(),
    )


def extract():
    obs_bytes = OBSERVER_DATA.read_bytes()
    obs_sha = sha256(obs_bytes).hexdigest()
    anchor, step, directions = read_observer()
    np.testing.assert_array_equal(anchor, anchors()[1])
    skew = directions[16]
    assert abs(float(HIGH @ skew)) < 1e-14
    assert float(np.abs(skew + skew[::-1]).max()) < 1e-14

    batch_j = []
    for b in range(4):
        vals = {row['j'] for row in ref_starts() if row['batch'] == b}
        assert len(vals) == 1
        batch_j.append(float(next(iter(vals))))
    j_mean = float(np.mean(batch_j))

    dim, s_lin, b_load, reset_proj = _sector_operators(step)
    e_high = np.zeros(dim)
    e_high[SIZE + I] = HIGH
    e_skew = np.zeros(dim)
    e_skew[SIZE + I] = skew

    # 1. Exact steady-state fixed points (I - T P) z_* = T e_v x_* - j b_load.
    m_mat = np.eye(dim) - s_lin @ reset_proj
    z_from_high = np.linalg.solve(m_mat, s_lin @ e_high)
    z_from_skew = np.linalg.solve(m_mat, s_lin @ e_skew)
    z_from_drop = np.linalg.solve(m_mat, (-j_mean) * b_load)

    x_ss_high = float(-z_from_drop[WALL].mean() / z_from_high[WALL].mean())
    z_ss_high = x_ss_high * z_from_high + z_from_drop
    lag_ss_high = (z_ss_high[SIZE:2 * SIZE] - z_ss_high[:SIZE])[I]
    b_ss_high = float(0.5 * (x_ss_high ** 2 - float(lag_ss_high @ lag_ss_high)))
    b_maint_ref = float((HORIZON - PHASE1_LEN) * b_ss_high)
    assert b_ss_high > 0.0

    x_ss_skew = float(TARGET_GRAD / (z_from_skew[0] - z_from_skew[10]))
    z_ss_skew = x_ss_skew * z_from_skew
    lag_ss_skew = (z_ss_skew[SIZE:2 * SIZE] - z_ss_skew[:SIZE])[I]
    b_ss_skew = float(0.5 * (x_ss_skew ** 2 - float(lag_ss_skew @ lag_ss_skew)))
    b_skew_maint = float((HORIZON - PHASE1_LEN) * b_ss_skew)
    assert b_ss_skew > 0.0

    # 2. Frozen CB-003Y Phase-1 fuel schedule (d=0..15) at j_mean.
    w_drop_20 = wall_drop_linear(step, j_mean, 1.0, 20)
    target_full_20 = -float(w_drop_20[11:20].mean())
    unit_dense_16 = y_carryover_schedule(step, PHASE1_TIMES, 1.0)
    b_ramp_ref = float((target_full_20 / unit_dense_16['response_window']) ** 2)
    dense_16_ref = y_carryover_schedule(step, PHASE1_TIMES, b_ramp_ref)
    phase1_fuels_ref = list(dense_16_ref['fuels'])

    # 3. Exhaustive executed MSE-optimal 3-write Phase-2 maintenance competitor in d=16..38.
    maint_sparse_ref = find_strongest_maint_sparse(step, j_mean, phase1_fuels_ref, b_maint_ref)

    # Compute exact trickle and maint_sparse executed forecasts at j_mean for nominal Phase-2 travel.
    loads_off_ref = ramp_loads(j_mean, 1.0, HORIZON)
    loads_on_ref = np.full(HORIZON, j_mean)
    zero_sched = [0.0] * HORIZON
    trickle_fuels_ref = phase1_fuels_ref + [b_ss_high] * (HORIZON - PHASE1_LEN)
    coast_fuels_ref = phase1_fuels_ref + [0.0] * (HORIZON - PHASE1_LEN)
    maint_sparse_fuels_ref = list(coast_fuels_ref)
    for ti, fi in zip(maint_sparse_ref['times'], maint_sparse_ref['fuels'], strict=True):
        maint_sparse_fuels_ref[ti] = float(fi)

    ex_trickle_ref = executed_linear_forecast(step, skew, j_mean, loads_off_ref, trickle_fuels_ref, zero_sched)
    ex_msparse_ref = executed_linear_forecast(step, skew, j_mean, loads_off_ref, maint_sparse_fuels_ref, zero_sched)
    np.testing.assert_allclose(ex_msparse_ref['mse_21_40'], maint_sparse_ref['mse_21_40'], rtol=1e-12, atol=1e-16)

    p2_trickle_dists = np.array(ex_trickle_ref['even_step_distances'][PHASE1_LEN:])
    maint_p2_nom_dist_ref = float(ex_msparse_ref['phase2_even_distance'])
    p2_dist_jumps_ref = (maint_p2_nom_dist_ref * (p2_trickle_dists / p2_trickle_dists.sum())).tolist()
    np.testing.assert_allclose(sum(p2_dist_jumps_ref), maint_p2_nom_dist_ref, rtol=1e-13, atol=1e-15)

    # 4. Zero-parameter two-phase SKEW schedule targeting mean(K_L - K_R, t=21..40) == TARGET_GRAD.
    co_skew_ramp = carryover_window(step, PHASE1_TIMES, 20, 16, 20, skew, 'diff')
    unit_skew_ramp = scale_carryover(co_skew_ramp, 1.0, skew)
    unit_skew_shares = np.array(unit_skew_ramp['fuels'])
    lo, hi = 0.0, 0.5
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        odd_try = (mid * unit_skew_shares).tolist() + [b_ss_skew] * (HORIZON - PHASE1_LEN)
        ex_try = executed_linear_forecast(step, skew, j_mean, loads_off_ref, trickle_fuels_ref,
                                          odd_try, odd_sign=1.0)
        if ex_try['wall_diff_21_40'] < TARGET_GRAD:
            lo = mid
        else:
            hi = mid
    b_skew_ramp = float(0.5 * (lo + hi))
    grad_dense_fuels = (b_skew_ramp * unit_skew_shares).tolist() + [b_ss_skew] * (HORIZON - PHASE1_LEN)
    b_skew_total = float(sum(grad_dense_fuels))

    ex_grad_plus_ref = executed_linear_forecast(step, skew, j_mean, loads_off_ref, trickle_fuels_ref,
                                                grad_dense_fuels, odd_sign=1.0)
    np.testing.assert_allclose(ex_grad_plus_ref['wall_diff_21_40'], TARGET_GRAD, atol=1e-14, rtol=0)

    # 5. Exhaustive strongest 3-write SKEW competitor in d=0..38 at identical b_skew_total.
    co_grad_sparse, grad_triples_checked = verify_strongest_grad_sparse(step, skew)
    grad_sparse_co = scale_carryover(co_grad_sparse, b_skew_total, skew)
    grad_sparse_fuels = [0.0] * HORIZON
    for ti, fi in zip(grad_sparse_co['times'], grad_sparse_co['fuels'], strict=True):
        grad_sparse_fuels[ti] = float(fi)
    ex_grad_sparse_ref = executed_linear_forecast(step, skew, j_mean, loads_off_ref, trickle_fuels_ref,
                                                  grad_sparse_fuels, odd_sign=1.0)
    grad_nom_dist = float(ex_grad_sparse_ref['total_odd_distance'])
    np.testing.assert_allclose(grad_nom_dist, grad_sparse_co['nominal_distance'], rtol=1e-13, atol=1e-15)

    dense_odd_dists = np.array(ex_grad_plus_ref['odd_step_distances'])
    grad_dist_jumps = (grad_nom_dist * (dense_odd_dists / dense_odd_dists.sum())).tolist()
    np.testing.assert_allclose(sum(grad_dist_jumps), grad_nom_dist, rtol=1e-13, atol=1e-15)

    def build_forecasts(jb, scale):
        b_scale = scale ** 2
        ld_on = np.full(HORIZON, jb)
        ld_off = ramp_loads(jb, 1.0, HORIZON)
        p1 = [b_scale * f for f in phase1_fuels_ref]
        tr = p1 + [b_scale * b_ss_high] * (HORIZON - PHASE1_LEN)
        co = p1 + [0.0] * (HORIZON - PHASE1_LEN)
        ms = list(co)
        for ti, fi in zip(maint_sparse_ref['times'], maint_sparse_ref['fuels'], strict=True):
            ms[ti] = b_scale * float(fi)
        td = p1 + [scale * jv for jv in p2_dist_jumps_ref]
        return dict(
            full_support=executed_linear_forecast(step, skew, jb, ld_on, zero_sched, zero_sched),
            full_support_shock=executed_linear_forecast(step, skew, jb, ld_on, zero_sched, zero_sched, shock=True),
            sham=executed_linear_forecast(step, skew, jb, ld_off, zero_sched, zero_sched),
            coast=executed_linear_forecast(step, skew, jb, ld_off, co, zero_sched),
            trickle=executed_linear_forecast(step, skew, jb, ld_off, tr, zero_sched),
            maint_sparse=executed_linear_forecast(step, skew, jb, ld_off, ms, zero_sched),
            trickle_distance=executed_linear_forecast(step, skew, jb, ld_off, td, zero_sched,
                                                      even_mode='distance_phase2'),
            trickle_shock=executed_linear_forecast(step, skew, jb, ld_off, tr, zero_sched, shock=True),
            coast_shock=executed_linear_forecast(step, skew, jb, ld_off, co, zero_sched, shock=True),
            grad_plus=executed_linear_forecast(step, skew, jb, ld_off, tr, grad_dense_fuels, odd_sign=1.0),
            grad_minus=executed_linear_forecast(step, skew, jb, ld_off, tr, grad_dense_fuels, odd_sign=-1.0),
            grad_sparse=executed_linear_forecast(step, skew, jb, ld_off, tr, grad_sparse_fuels, odd_sign=1.0),
            grad_distance=executed_linear_forecast(step, skew, jb, ld_off, tr, grad_dist_jumps,
                                                   odd_mode='distance', odd_sign=1.0),
        )

    exec_at_j_mean = build_forecasts(j_mean, 1.0)
    batches = []
    for b_idx, jb in enumerate(batch_j):
        scale = float(jb / j_mean)
        b_scale = scale ** 2
        p1 = [b_scale * f for f in phase1_fuels_ref]
        tr = p1 + [b_scale * b_ss_high] * (HORIZON - PHASE1_LEN)
        co = p1 + [0.0] * (HORIZON - PHASE1_LEN)
        ms = list(co)
        for ti, fi in zip(maint_sparse_ref['times'], maint_sparse_ref['fuels'], strict=True):
            ms[ti] = b_scale * float(fi)
        td_p2 = [scale * jv for jv in p2_dist_jumps_ref]
        batches.append(dict(
            batch=b_idx,
            j=jb,
            scale=scale,
            b_ramp=float(b_scale * b_ramp_ref),
            b_ss_high=float(b_scale * b_ss_high),
            b_maint=float(b_scale * b_maint_ref),
            b_trickle_total=float(b_scale * (b_ramp_ref + b_maint_ref)),
            maint_p2_nominal_distance=float(scale * maint_p2_nom_dist_ref),
            phase1_fuels=p1,
            trickle_fuels=tr,
            coast_fuels=co,
            maint_sparse_fuels=ms,
            trickle_distance_p2_jumps=td_p2,
            forecasts=build_forecasts(jb, scale),
        ))

    return dict(
        source_manifest=DIGEST,
        observer_model_sha256=obs_sha,
        batch_j=batch_j,
        j_mean=j_mean,
        horizon=HORIZON,
        ramp_steps=RAMP_STEPS,
        phase1_len=PHASE1_LEN,
        shock_step=SHOCK_STEP,
        shock_delta=SHOCK_DELTA,
        win_start=WIN_START,
        win_end=WIN_END,
        term_start=TERM_START,
        term_end=TERM_END,
        target_grad=TARGET_GRAD,
        x_ss_high=x_ss_high,
        b_ss_high=b_ss_high,
        b_ramp_ref=b_ramp_ref,
        b_maint_ref=b_maint_ref,
        maint_p2_nom_dist_ref=maint_p2_nom_dist_ref,
        x_ss_skew=x_ss_skew,
        b_ss_skew=b_ss_skew,
        b_skew_ramp=b_skew_ramp,
        b_skew_maint=b_skew_maint,
        b_skew_total=b_skew_total,
        grad_nom_dist=grad_nom_dist,
        phase1_shares=dense_16_ref['shares'],
        maint_sparse_ref=maint_sparse_ref,
        grad_sparse_ref=dict(**grad_sparse_co, triples_checked=grad_triples_checked),
        grad_dense_fuels=grad_dense_fuels,
        grad_sparse_fuels=grad_sparse_fuels,
        grad_distance_jumps=grad_dist_jumps,
        p2_dist_jumps_ref=p2_dist_jumps_ref,
        executed_at_j_mean=exec_at_j_mean,
        batches=batches,
    )


def read_model():
    data = json.loads(DATA.read_bytes())
    assert data['source_manifest'] == DIGEST
    assert data['observer_model_sha256'] == sha256(OBSERVER_DATA.read_bytes()).hexdigest()
    return data


if __name__ == '__main__':
    blob = encode(extract())
    if sys.argv[1:] == ['create']:
        with DATA.open('xb') as handle:
            handle.write(blob)
    assert DATA.read_bytes() == blob
    d = json.loads(blob)
    print('Rebuilt P-only CB-003Z steady/shock/gradient schedules.', sha256(blob).hexdigest())
    print(f"  x_ss_high={d['x_ss_high']:.12f}, b_ss_high={d['b_ss_high']:.12f}, B_maint={d['b_maint_ref']:.12f}")
    print(f"  x_ss_skew={d['x_ss_skew']:.12f}, b_ss_skew={d['b_ss_skew']:.12f}, B_skew_ramp={d['b_skew_ramp']:.12f}, B_skew_tot={d['b_skew_total']:.12f}")
    print(f"  maint_sparse={d['maint_sparse_ref']['times']} shares={[round(s, 12) for s in d['maint_sparse_ref']['shares']]} "
          f"MSE={d['maint_sparse_ref']['mse_21_40']*1e6:.3f}e-6 dist={d['maint_p2_nom_dist_ref']:.12f}")
    print(f"  grad_sparse={d['grad_sparse_ref']['times']} shares={[round(s, 12) for s in d['grad_sparse_ref']['shares']]} "
          f"gap={d['executed_at_j_mean']['grad_sparse']['wall_diff_21_40']:.7f} dist={d['grad_nom_dist']:.12f}")
    for arm, fc in d['executed_at_j_mean'].items():
        print(f"  {arm:19s}: mean={fc['mean_21_40']:+.6f} mid_mse={fc['mse_mid_21_40']*1e6:8.2f}e-6 "
              f"wall_mse={fc['mse_wall_21_40']*1e6:8.2f}e-6 t40={fc['t40']:+.6f} "
              f"gap={fc['wall_diff_21_40']:+.6f} int_gap={fc['int_diff_21_40']:+.5f}")
