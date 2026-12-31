"""CB-003Y. Derive batch-scaled carryover schedules and executed-policy linear forecasts from P only."""
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import sys

import numpy as np

from average_paths import SIZE, WALL
from interior_design import HIGH, I
from matched_balance import anchors
from moving_calibration import DIGEST
from observer_model import DATA as OBSERVER_DATA, read
from strength_paths import design as ref_starts
from thickness_study import encode

HERE = Path(__file__).resolve().parent
DATA = HERE / 'inputs/handoff-003y.json'
DENSE_TIMES = tuple(range(16))
SPARSE_TIMES = (0, 1, 3)
SINGLE_TIMES = (0,)
RAMP_STEPS = 8
HORIZON = 20
COAST_HORIZON = 32


def carryover_schedule(step, times, budget):
    """Exact homogeneous carryover optimization with scale-aware float tolerance."""
    m = len(times)
    dim = 2 * SIZE
    s_lin = step[:dim, :dim]
    reset_proj = np.eye(dim)
    reset_proj[SIZE + I, :] = 0.0
    reset_proj[SIZE + I, I] = 1.0
    e_high = np.zeros(dim)
    e_high[SIZE + I] = HIGH

    h_mat = np.zeros((9 * m, m))
    g_win = np.zeros(m)
    g_12 = np.zeros(m)
    for k in range(m):
        z = np.zeros(dim)
        walls = []
        for d in range(HORIZON):
            if d in times:
                ji = times.index(d)
                h_mat[9 * ji:9 * (ji + 1), k] = (z[SIZE:2 * SIZE] - z[:SIZE])[I]
                z = reset_proj @ z + (e_high if ji == k else 0.0)
            z = s_lin @ z
            if d + 1 >= 12:
                walls.append(float(z[WALL].mean()))
        g_12[k] = walls[0]
        g_win[k] = float(np.mean(walls))

    q_mat = np.eye(m) - h_mat.T @ h_mat
    np.testing.assert_allclose(q_mat, q_mat.T, atol=1e-15, rtol=0)
    eig_min = float(np.linalg.eigvalsh(q_mat).min())
    assert eig_min > 0.9

    y = np.linalg.solve(q_mat, g_win)
    quad_y = float(g_win @ y)
    assert quad_y > 0.0
    x = np.sqrt(2.0 * budget / quad_y) * y
    l_pre = (h_mat @ x).reshape(m, 9)
    fuels = 0.5 * (x ** 2 - np.sum(l_pre ** 2, axis=1))
    assert np.all(fuels > 0.0)
    np.testing.assert_allclose(fuels.sum(), budget, rtol=1e-14, atol=1e-17)
    np.testing.assert_allclose(0.5 * float(x @ q_mat @ x), budget, rtol=1e-14, atol=1e-17)

    jumps = x[:, None] * HIGH[None, :] - l_pre
    jump_norms = np.linalg.norm(jumps, axis=1)
    resp_win = float(g_win @ x)
    ceiling = float(np.sqrt(2.0 * budget * quad_y))
    np.testing.assert_allclose(resp_win, ceiling, rtol=1e-14, atol=1e-15)

    return dict(times=list(times), min_eig_Q=eig_min, g_12=g_12.tolist(),
                g_win=g_win.tolist(), x_opt=x.tolist(), fuels=fuels.tolist(),
                shares=(fuels / budget).tolist(), jump_norms=jump_norms.tolist(),
                nominal_distance=float(jump_norms.sum()),
                response_12=float(g_12 @ x), response_window=resp_win)


def ramp_loads(j0, alpha, horizon=HORIZON):
    """8-update linear withdrawal ramp from j0 to (1 - alpha) * j0."""
    return np.array([
        j0 * (1.0 - alpha * ((d + 1) / RAMP_STEPS)) if d < RAMP_STEPS - 1 else j0 * (1.0 - alpha)
        for d in range(horizon)
    ], dtype=float)


def wall_drop_linear(step, j0, alpha, horizon=HORIZON):
    """Homogeneous linear wall drop when external load shifts by j(d) - j0."""
    z = np.zeros(2 * SIZE + 2)
    loads = ramp_loads(j0, alpha, horizon)
    walls = []
    for load in loads:
        z[-1] = load - j0
        z = step @ z
        walls.append(float(z[WALL].mean()))
    return np.array(walls)


def verify_strongest_sparse(step):
    """Exhaustively verify (0, 1, 3) maximizes homogeneous 3-write window lift over d=0..18."""
    dim = 2 * SIZE
    s_lin = step[:dim, :dim]
    reset_proj = np.eye(dim)
    reset_proj[SIZE + I, :] = 0.0
    reset_proj[SIZE + I, I] = 1.0
    e_h = np.zeros(dim)
    e_h[SIZE + I] = HIGH

    best_score, best_times = -1.0, None
    # Precompute unconstrained single-impulse response; carryover needs exact per-triple Q.
    for triple in combinations(range(19), 3):
        h_mat = np.zeros((27, 3))
        g_win = np.zeros(3)
        for k in range(3):
            z = np.zeros(dim)
            w = []
            for d in range(HORIZON):
                if d in triple:
                    ji = triple.index(d)
                    h_mat[9 * ji:9 * (ji + 1), k] = (z[SIZE:2 * SIZE] - z[:SIZE])[I]
                    z = reset_proj @ z + (e_h if ji == k else 0.0)
                z = s_lin @ z
                if d + 1 >= 12:
                    w.append(float(z[WALL].mean()))
            g_win[k] = float(np.mean(w))
        q = np.eye(3) - h_mat.T @ h_mat
        y = np.linalg.solve(q, g_win)
        score = float(g_win @ y)
        if score > best_score:
            best_score, best_times = score, triple
    assert best_times == SPARSE_TIMES, f'Expected {SPARSE_TIMES}, got {best_times}'
    return best_times, best_score


def executed_linear_forecast(step, j0, alpha, mode, fuels_or_jumps, times, horizon=HORIZON):
    """Propagate actual withdrawal ramp + executed radius/additive resets in the P linear model.

    Starts at equilibrium perturbation z = 0 (const = 0, relative to settled anchor at load j0),
    applying load shift dj(d) = j(d) - j0 and the exact inherited-lag reset rule at each write.
    """
    z = np.zeros(2 * SIZE + 2)
    loads = ramp_loads(j0, alpha, horizon)
    write_map = dict(zip(times, fuels_or_jumps, strict=True))
    walls, fuels_realized, dists = [], [], []
    for d in range(horizon):
        if d in write_map:
            lag = (z[SIZE:2 * SIZE] - z[:SIZE])[I]
            if mode == 'distance':
                amp = float(write_map[d])
                jump = amp * HIGH
                z[SIZE + I] = z[SIZE + I] + jump
                fuels_realized.append(float(lag @ jump + 0.5 * amp * amp))
                dists.append(amp)
            else:
                fuel = float(write_map[d])
                rad = float(np.sqrt(lag @ lag + 2.0 * fuel))
                s_new = z[I] + rad * HIGH
                dists.append(float(np.linalg.norm(s_new - z[SIZE + I])))
                z[SIZE + I] = s_new
                fuels_realized.append(fuel)
        z[-1] = loads[d] - j0
        z = step @ z
        walls.append(float(z[WALL].mean()))
    w = np.array(walls)
    return dict(
        walls=w.tolist(),
        mean_12_20=float(w[11:20].mean()),
        t16=float(w[15]),
        t20=float(w[19]),
        t32=float(w[31]) if horizon >= 32 else None,
        coast_drop_16_20=float(w[19] - w[15]),
        total_storage=float(sum(fuels_realized)),
        total_distance=float(sum(dists)),
    )


def extract():
    obs_bytes = OBSERVER_DATA.read_bytes()
    obs_sha = sha256(obs_bytes).hexdigest()
    anchor, step, _ = read()
    np.testing.assert_array_equal(anchor, anchors()[1])

    best_sparse, _ = verify_strongest_sparse(step)
    assert best_sparse == SPARSE_TIMES

    # Extract the 4 calibrated batch loads from the locked calibration chain.
    batch_j = []
    for b in range(4):
        vals = {row['j'] for row in ref_starts() if row['batch'] == b}
        assert len(vals) == 1
        batch_j.append(float(next(iter(vals))))
    j_mean = float(np.mean(batch_j))

    # Reference full-withdrawal drop at j_mean determines exact reference budget B_ref.
    w_drop_ref = wall_drop_linear(step, j_mean, 1.0, HORIZON)
    target_full = -float(w_drop_ref[11:20].mean())

    # Solve unit-budget dense(0..15) first, then scale exactly to cancel target_full.
    unit_dense = carryover_schedule(step, DENSE_TIMES, 1.0)
    b_ref = float((target_full / unit_dense['response_window']) ** 2)

    dense_ref = carryover_schedule(step, DENSE_TIMES, b_ref)
    sparse_ref = carryover_schedule(step, SPARSE_TIMES, b_ref)
    single_ref = carryover_schedule(step, SINGLE_TIMES, b_ref)
    np.testing.assert_allclose(dense_ref['response_window'], target_full, atol=1e-15, rtol=0)
    assert min(dense_ref['fuels']) > 0.0 and min(sparse_ref['fuels']) > 0.0

    # Nominal distance arm: proportions from dense_ref jump norms, locked to sparse_ref nominal travel.
    dn_norms = np.array(dense_ref['jump_norms'])
    a_dist_ref = sparse_ref['nominal_distance'] * (dn_norms / dn_norms.sum())
    np.testing.assert_allclose(a_dist_ref.sum(), sparse_ref['nominal_distance'], atol=1e-15, rtol=0)

    # Executed-policy linear forecasts per regime (evaluated at j_mean and per batch).
    regimes = {}
    for reg_name, alpha in (('half_off', 0.5), ('full_off', 1.0)):
        c_mean = alpha
        b_mean = b_ref * (c_mean ** 2)
        dn_f = b_mean * np.array(dense_ref['shares'])
        sp_f = b_mean * np.array(sparse_ref['shares'])
        dd_j = c_mean * a_dist_ref
        exec_mean = dict(
            sham=executed_linear_forecast(step, j_mean, alpha, 'radius', (), (),
                                          COAST_HORIZON if alpha == 1.0 else HORIZON),
            single=executed_linear_forecast(step, j_mean, alpha, 'radius', (b_mean,), SINGLE_TIMES, HORIZON),
            sparse=executed_linear_forecast(step, j_mean, alpha, 'radius', sp_f, SPARSE_TIMES, HORIZON),
            dense=executed_linear_forecast(step, j_mean, alpha, 'radius', dn_f, DENSE_TIMES,
                                           COAST_HORIZON if alpha == 1.0 else HORIZON),
            dense_distance=executed_linear_forecast(step, j_mean, alpha, 'distance', dd_j, DENSE_TIMES, HORIZON),
        )
        if alpha == 1.0:
            # Dose-response 6th arm under identical full_off withdrawal: half-withdrawal budget (0.25 * B_full).
            dh_f = (0.25 * b_mean) * np.array(dense_ref['shares'])
            exec_mean['dense_half'] = executed_linear_forecast(
                step, j_mean, alpha, 'radius', dh_f, DENSE_TIMES, HORIZON)

        batches = []
        for b_idx, jb in enumerate(batch_j):
            cb = alpha * (jb / j_mean)
            bb = b_ref * (cb ** 2)
            batches.append(dict(
                batch=b_idx, j=jb, scale=cb, budget=bb,
                nominal_distance=float(cb * sparse_ref['nominal_distance']),
                dense_fuels=(bb * np.array(dense_ref['shares'])).tolist(),
                sparse_fuels=(bb * np.array(sparse_ref['shares'])).tolist(),
                distance_jumps=(cb * a_dist_ref).tolist(),
                dense_half_fuels=((0.25 * bb) * np.array(dense_ref['shares'])).tolist() if alpha == 1.0 else None,
            ))
        regimes[reg_name] = dict(alpha=alpha, ref_budget=b_mean,
                                 ref_nominal_distance=float(c_mean * sparse_ref['nominal_distance']),
                                 executed_at_j_mean=exec_mean, batches=batches)

    return dict(
        source_manifest=DIGEST,
        observer_model_sha256=obs_sha,
        batch_j=batch_j,
        j_mean=j_mean,
        ramp_steps=RAMP_STEPS,
        horizon=HORIZON,
        coast_horizon=COAST_HORIZON,
        dense_times=list(DENSE_TIMES),
        sparse_times=list(SPARSE_TIMES),
        single_times=list(SINGLE_TIMES),
        b_ref_full=b_ref,
        target_full_drop=target_full,
        dense_ref=dense_ref,
        sparse_ref=sparse_ref,
        single_ref=single_ref,
        distance_jumps_ref=a_dist_ref.tolist(),
        regimes=regimes,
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
    print('Rebuilt P-only CB-003Y handoff schedules and executed forecasts.', sha256(blob).hexdigest())
    print(f"b_ref_full={d['b_ref_full']:.8f}, sparse(0,1,3) lift={d['sparse_ref']['response_window']:.6f}, "
          f"dist={d['sparse_ref']['nominal_distance']:.6f}")
    for reg in ('half_off', 'full_off'):
        ex = d['regimes'][reg]['executed_at_j_mean']
        print(f"  [{reg}] B={d['regimes'][reg]['ref_budget']:.6f}: " +
              ' | '.join(f"{k}={v['mean_12_20']:+.5f}" for k, v in ex.items()))
