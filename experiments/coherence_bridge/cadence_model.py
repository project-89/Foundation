"""CB-003X. Derive carryover-corrected sparse and dense pacing schedules from P only."""
from hashlib import sha256
import json
from pathlib import Path
import sys

import numpy as np

from average_paths import SIZE, WALL
from interior_design import HIGH, I
from moving_calibration import DIGEST
from observer_control import BUDGET
from observer_model import DATA as OBSERVER_DATA, read
from thickness_study import encode

HERE = Path(__file__).resolve().parent
DATA = HERE/'inputs/cadence-003x.json'
SPARSE_TIMES = (0, 4, 6)
DENSE_TIMES = tuple(range(11))


def carryover_schedule(step, times, budget=BUDGET):
    """Exact homogeneous linear optimization over post-reset HIGH amplitudes.

    With R setting S[I]=K[I] before adding x_k * HIGH, pre-reset interior lags
    are linear L_pre = H x, total lag storage is (1/2) x^T Q x with Q = I - H^T H,
    and mean window wall response over updates 12..20 is g^T x.
    """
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
        for d in range(20):
            if d in times:
                j_idx = times.index(d)
                h_mat[9 * j_idx:9 * (j_idx + 1), k] = (z[SIZE:2 * SIZE] - z[:SIZE])[I]
                z = reset_proj @ z + (e_high if j_idx == k else 0.0)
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
    assert quad_y > 0
    x = np.sqrt(2.0 * budget / quad_y) * y
    l_pre = (h_mat @ x).reshape(m, 9)
    fuels = 0.5 * (x**2 - np.sum(l_pre**2, axis=1))
    assert np.all(fuels > 0)
    np.testing.assert_allclose(fuels.sum(), budget, atol=1e-17, rtol=0)
    np.testing.assert_allclose(0.5 * float(x @ q_mat @ x), budget, atol=1e-17, rtol=0)

    jumps = x[:, None] * HIGH[None, :] - l_pre
    jump_norms = np.linalg.norm(jumps, axis=1)
    resp_win = float(g_win @ x)
    ceiling = float(np.sqrt(2.0 * budget * quad_y))
    np.testing.assert_allclose(resp_win, ceiling, atol=1e-15, rtol=0)

    return dict(times=list(times), min_eig_Q=eig_min, g_12=g_12.tolist(),
                g_win=g_win.tolist(), x_opt=x.tolist(), fuels=fuels.tolist(),
                shares=(fuels / budget).tolist(), jump_norms=jump_norms.tolist(),
                nominal_distance=float(jump_norms.sum()),
                response_12=float(g_12 @ x), response_window=resp_win)


def distance_arm_response(step, jumps):
    """Exact homogeneous linear response and storage of additive HIGH jumps."""
    z = np.zeros(2 * SIZE)
    s_lin = step[:2 * SIZE, :2 * SIZE]
    walls, fuels = [], []
    for d in range(20):
        if d < len(jumps):
            lag_pre = (z[SIZE:2 * SIZE] - z[:SIZE])[I]
            z[SIZE + I] = z[SIZE + I] + jumps[d] * HIGH
            lag_post = (z[SIZE:2 * SIZE] - z[:SIZE])[I]
            fuels.append(0.5 * float(lag_post @ lag_post - lag_pre @ lag_pre))
        z = s_lin @ z
        if d + 1 >= 12:
            walls.append(float(z[WALL].mean()))
    return dict(jumps=jumps.tolist(), total_distance=float(jumps.sum()),
                nominal_storage=float(sum(fuels)), storage_fraction=float(sum(fuels) / BUDGET),
                response_12=walls[0], response_window=float(np.mean(walls)))


def extract():
    obs_bytes = OBSERVER_DATA.read_bytes()
    obs_sha = sha256(obs_bytes).hexdigest()
    _, step, _ = read()
    single = carryover_schedule(step, (0,))
    sparse = carryover_schedule(step, SPARSE_TIMES)
    dense = carryover_schedule(step, DENSE_TIMES)
    dense_half = carryover_schedule(step, DENSE_TIMES, BUDGET / 2.0)

    dn_norms = np.array(dense['jump_norms'])
    a_dist = sparse['nominal_distance'] * (dn_norms / dn_norms.sum())
    dense_distance = distance_arm_response(step, a_dist)
    np.testing.assert_allclose(dense_distance['total_distance'], sparse['nominal_distance'],
                               atol=1e-15, rtol=0)
    assert dense_distance['response_window'] < sparse['response_window']
    assert dense_half['response_window'] > sparse['response_window']
    assert dense['response_window'] > dense_half['response_window']

    return dict(source_manifest=DIGEST, observer_model_sha256=obs_sha, budget=BUDGET,
                single=single, sparse=sparse, dense=dense, dense_half=dense_half,
                dense_distance=dense_distance)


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
    print('Rebuilt P-only carryover schedules and distance-matched reference.',
          sha256(blob).hexdigest())
