"""CB-003X. Independent reconstruction of carryover schedules, arms, ledgers, and 7 Holm tests."""
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np
from scipy.stats import binomtest

from average_paths import SIZE, WALL
from interior_design import HIGH, I
from observer_audit import SLOT, geometry_u
from strength_audit import BUDGET, FORKS, allocation
from surprise_audit import TOL, WALLS, WRITE, X, check, copies, totals as recovery

ARMS = ('sham', 'single', 'sparse', 'w_f6', 'dense', 'dense_half',
        'dense_distance', 'dense_plan', 'dense_live')
PRIMARY_PACING = (
    'dense.mse.sparse',
    'dense.mse.w_f6',
    'dense.mse.dense_distance',
    'dense_half.mse.single',
)
TESTS = (
    ('dense', 'sparse', 'mse', -1),
    ('dense', 'w_f6', 'mse', -1),
    ('dense', 'dense_distance', 'mse', -1),
    ('dense_half', 'single', 'mse', -1),
    ('dense_half', 'w_f6', 'mse', -1),
    ('dense', 'sparse', 'walls', 1),
    ('dense_live', 'dense_plan', 'mse', -1),
)


def rebuild_schedules(step):
    """Independently solve Q = I - H^T H carryover optimization for sparse and dense."""
    dim = 2 * SIZE
    s_lin = step[:dim, :dim]
    proj = np.eye(dim)
    proj[SIZE + I, :] = 0.0
    proj[SIZE + I, I] = 1.0
    e_h = np.zeros(dim)
    e_h[SIZE + I] = HIGH

    def solve(times, budget):
        m = len(times)
        h_mat = np.zeros((9 * m, m))
        g_win = np.zeros(m)
        for k in range(m):
            z = np.zeros(dim)
            w = []
            for d in range(20):
                if d in times:
                    idx = times.index(d)
                    h_mat[9 * idx:9 * (idx + 1), k] = (z[SIZE:2 * SIZE] - z[:SIZE])[I]
                    z = proj @ z + (e_h if idx == k else 0.0)
                z = s_lin @ z
                if d + 1 >= 12:
                    w.append(float(z[WALL].mean()))
            g_win[k] = float(np.mean(w))
        q = np.eye(m) - h_mat.T @ h_mat
        y = np.linalg.solve(q, g_win)
        x = np.sqrt(2.0 * budget / float(g_win @ y)) * y
        l_pre = (h_mat @ x).reshape(m, 9)
        fuels = 0.5 * (x ** 2 - np.sum(l_pre ** 2, axis=1))
        jumps = np.linalg.norm(x[:, None] * HIGH[None, :] - l_pre, axis=1)
        return fuels, jumps

    sp_fuels, sp_jumps = solve((0, 4, 6), BUDGET)
    dn_fuels, dn_jumps = solve(tuple(range(11)), BUDGET)
    dh_fuels, _ = solve(tuple(range(11)), BUDGET / 2.0)
    sp_dist = float(sp_jumps.sum())
    dd_jumps = sp_dist * (dn_jumps / float(dn_jumps.sum()))
    return dict(sparse=dict(zip((0, 4, 6), sp_fuels, strict=True)),
                dense=dn_fuels, dense_half=dh_fuels,
                dense_distance=dd_jumps, sparse_dist=sp_dist)


def rollout_pick(z, d, fuels, opp_dir, axes, step):
    """Independent 64-direction window rollout for updates d..19."""
    lag = z[SLOT] - z[WRITE]
    rad = float(np.sqrt(lag @ lag + 2.0 * fuels[d]))
    cand = np.tile(z, (len(axes), 1))
    cand[:, SLOT] = cand[:, WRITE] + rad * axes
    win = []
    for t in range(d, 20):
        cand = cand @ step.T
        nxt = t + 1
        if nxt <= 10:
            lg = cand[:, SLOT] - cand[:, WRITE]
            rt = np.sqrt(np.sum(lg * lg, axis=1) + 2.0 * fuels[nxt])
            cand[:, SLOT] = cand[:, WRITE] + rt[:, None] * opp_dir[None, :]
        if nxt >= 12:
            win.append(cand[:, WALLS])
    err = np.stack(win, axis=1)
    loss = abs(err).max(axis=(1, 2)) + np.mean(err * err, axis=(1, 2)) / 0.02
    return int(np.argmin(loss))


def verify_arm(raw, rep, shock_name, arm, anchor, broad, axes, powers, step, sched, ledger_rec=None):
    """Independently verify every decision, storage jump, distance, and window path."""
    base = f'{rep}_{shock_name}_{arm}'
    live = raw[f'{rep}_settle_post'][-1].copy()
    slow = raw[f'{rep}_settle_slow'][-1].copy()
    shift = -0.02 if shock_name == 'minus' else 0.02
    live[WALLS] += shift
    slow[WALLS] += shift

    pre, post = raw[base + '_pre'], raw[base + '_post']
    slow_in, slow_out = raw[base + '_slow_in'], raw[base + '_slow_out']
    indices, amounts = raw[base + '_indices'], raw[base + '_amounts']
    assert len(post) == 20 and pre.shape == slow_in.shape == slow_out.shape == (20, SIZE)
    np.testing.assert_array_equal(pre, np.vstack([live, post[:-1]]))
    np.testing.assert_array_equal(raw[base + '_plaq'][:16], raw[f'{rep}_{shock_name}_sham_plaq'][:16])

    j = float(raw['j'])
    opp_axis = broad if live[WALLS].mean() < X else -broad
    opp_idx = int(np.argmax(axes @ opp_axis))
    opp_dir = axes[opp_idx]

    w_rem = BUDGET
    w_stage = 0
    planned = None
    total_jump = 0.0
    total_dist = 0.0
    cur_k, cur_s = live, slow

    for d in range(20):
        written = slow_in[d]
        old = cur_s - cur_k
        new = written - cur_k
        jump = float((new @ new - old @ old) / 2.0)
        dist = float(np.linalg.norm(written - cur_s))
        total_jump += jump
        total_dist += dist

        if d <= 10:
            st = np.r_[cur_k - anchor, cur_s - anchor, 1.0, j]
            if arm == 'sham':
                exp_idx, exp_fuel, exp_s = -1, 0.0, cur_s
            elif arm == 'single':
                if d == 0:
                    exp_idx, exp_fuel = opp_idx, BUDGET
                    exp_s = cur_s.copy()
                    exp_s[WRITE] = cur_k[WRITE] + np.sqrt(old[WRITE] @ old[WRITE] + 2.0 * BUDGET) * opp_dir
                else:
                    exp_idx, exp_fuel, exp_s = -1, 0.0, cur_s
            elif arm == 'sparse':
                if d in sched['sparse']:
                    exp_idx, exp_fuel = opp_idx, float(sched['sparse'][d])
                    exp_s = cur_s.copy()
                    exp_s[WRITE] = cur_k[WRITE] + np.sqrt(old[WRITE] @ old[WRITE] + 2.0 * exp_fuel) * opp_dir
                else:
                    exp_idx, exp_fuel, exp_s = -1, 0.0, cur_s
            elif arm == 'w_f6':
                if d in (0, 4, 6):
                    proj = powers[12 - d][WALLS]
                    exp_fuel = float(allocation('adaptive', w_stage, w_rem, proj, st, None))
                    w_rem -= exp_fuel
                    w_stage += 1
                    rad = float(np.sqrt(old[WRITE] @ old[WRITE] + 2.0 * exp_fuel))
                    if d == 0:
                        exp_idx = opp_idx
                    else:
                        cand = np.tile(st, (len(axes), 1))
                        cand[:, SLOT] = st[WRITE] + rad * axes
                        left, right = (cand @ proj.T).T
                        loss = np.maximum(abs(left), abs(right)) + (left ** 2 + right ** 2) / 0.04
                        exp_idx = int(np.argmin(loss))
                    exp_s = cur_s.copy()
                    exp_s[WRITE] = cur_k[WRITE] + rad * axes[exp_idx]
                else:
                    exp_idx, exp_fuel, exp_s = -1, 0.0, cur_s
            elif arm in ('dense', 'dense_half'):
                exp_fuel = float(sched[arm][d])
                exp_idx = opp_idx
                exp_s = cur_s.copy()
                exp_s[WRITE] = cur_k[WRITE] + np.sqrt(old[WRITE] @ old[WRITE] + 2.0 * exp_fuel) * opp_dir
            elif arm == 'dense_distance':
                amp = float(sched['dense_distance'][d])
                exp_idx = opp_idx
                exp_s = cur_s.copy()
                exp_s[WRITE] = cur_s[WRITE] + amp * opp_dir
                exp_fuel = float(old[WRITE] @ (amp * opp_dir) + 0.5 * amp * amp)
            elif arm == 'dense_plan':
                exp_fuel = float(sched['dense'][d])
                if d == 0:
                    exp_idx = opp_idx
                    exp_s = cur_s.copy()
                    exp_s[WRITE] = cur_k[WRITE] + np.sqrt(old[WRITE] @ old[WRITE] + 2.0 * exp_fuel) * opp_dir
                    zp = np.r_[cur_k - anchor, exp_s - anchor, 1.0, j]
                    planned = {0: opp_idx}
                    for t in range(1, 11):
                        zp = step @ zp
                        pk = rollout_pick(zp, t, sched['dense'], opp_dir, axes, step)
                        planned[t] = pk
                        lg = zp[SLOT] - zp[WRITE]
                        zp[SLOT] = zp[WRITE] + np.sqrt(lg @ lg + 2.0 * sched['dense'][t]) * axes[pk]
                else:
                    exp_idx = planned[d]
                    exp_s = cur_s.copy()
                    exp_s[WRITE] = cur_k[WRITE] + np.sqrt(old[WRITE] @ old[WRITE] + 2.0 * exp_fuel) * axes[exp_idx]
            elif arm == 'dense_live':
                exp_fuel = float(sched['dense'][d])
                exp_idx = opp_idx if d == 0 else rollout_pick(st, d, sched['dense'], opp_dir, axes, step)
                exp_s = cur_s.copy()
                exp_s[WRITE] = cur_k[WRITE] + np.sqrt(old[WRITE] @ old[WRITE] + 2.0 * exp_fuel) * axes[exp_idx]
            else:
                raise AssertionError(arm)

            assert int(indices[d]) == exp_idx
            np.testing.assert_allclose(amounts[d], exp_fuel, atol=1e-15, rtol=0)
            np.testing.assert_allclose(jump, exp_fuel, atol=1e-14, rtol=0)
            np.testing.assert_allclose(written, exp_s, atol=1e-15, rtol=0)
        else:
            np.testing.assert_array_equal(written, cur_s)
            assert abs(jump) == 0.0 and dist == 0.0

        cur_k, cur_s = post[d], slow_out[d]

    if arm == 'sham':
        assert abs(total_jump) == 0.0 and total_dist == 0.0
    elif arm == 'dense_half':
        np.testing.assert_allclose(total_jump, BUDGET / 2.0, atol=1e-14, rtol=0)
    elif arm == 'dense_distance':
        np.testing.assert_allclose(total_dist, sched['sparse_dist'], atol=1e-14, rtol=0)
    else:
        np.testing.assert_allclose(total_jump, BUDGET, atol=1e-14, rtol=0)

    if ledger_rec is not None:
        item = ledger_rec['paths'][base]
        np.testing.assert_allclose(total_jump, item['write'], atol=1e-14, rtol=0)
        np.testing.assert_allclose(total_dist, item['reset_distance'], atol=1e-14, rtol=0)
    return post[11:20, WALLS]


def world(raw, saved, anchor, broad, axes, powers, step, sched, ledger_rec=None):
    copies(raw, 'launch', 'warm', 2)
    for r in 'AB':
        copies(raw, r + '_shock', r + '_settle', 2 * len(ARMS))
        for field in ('pre', 'slow'):
            np.testing.assert_array_equal(raw[f'{r}_settle_{field}'][0], anchor)
    assert [saved['batch'], saved['rep']] == raw['case'][3:5].tolist()
    policies = {}
    for arm in ARMS:
        walls = np.stack([verify_arm(raw, r, k, arm, anchor, broad, axes, powers, step, sched, ledger_rec)
                          for r, k in FORKS])
        assert walls.shape == (4, 9, 2)
        mid = abs(walls.mean(axis=2) - X)
        peak = abs(walls - X).max(axis=(0, 2))
        half_gap = (walls[:, :, 0] - walls[:, :, 1]) / 2.0
        rec = dict(walls=int(peak.max() < TOL), mean=int(mid.max() < TOL),
                   mse=float(np.mean((walls - X) ** 2)),
                   center_mse=float(np.mean((walls.mean(axis=2) - X) ** 2)),
                   gap_mse=float(np.mean(half_gap ** 2)),
                   peak=float(peak.max()), peak_mean=float(mid.max()),
                   first_mse=float(np.mean((walls[:, 0] - X) ** 2)),
                   paths_held=int((abs(walls - X).max(axis=(1, 2)) < TOL).sum()),
                   centers_held=int((mid.max(axis=1) < TOL).sum()),
                   instant=(peak < TOL).tolist(),
                   by_update=(np.maximum.accumulate(peak) < TOL).tolist(),
                   endpoint=(mid[:, -1] < TOL).reshape(2, 2).tolist())
        check(rec, saved['policies'][arm])
        policies[arm] = rec
    return dict(policies=policies)


def totals(rows, result):
    assert len(rows) == 32 and set(result['policies']) == set(ARMS)
    recovery([r['policies'] for r in rows], result['policies'])
    for name, summary in result['policies'].items():
        for key in ('first_mse', 'center_mse', 'gap_mse', 'peak', 'peak_mean'):
            mean = np.mean([r['policies'][name][key] for r in rows])
            np.testing.assert_allclose(mean, summary[key], rtol=1e-14, atol=0)
        for key in ('paths_held', 'centers_held'):
            assert int(sum(r['policies'][name][key] for r in rows)) == summary[key]
        for key in ('instant', 'by_update'):
            assert np.sum([r['policies'][name][key] for r in rows], axis=0).tolist() == summary[key]
        assert summary['both_wall_bar'] == (summary['walls'] >= 24)


def family(rows, tests):
    delta, raw = {}, {}
    for a, b, field, sign in TESTS:
        key = f'{a}.{field}.{b}'
        delta[key] = np.array([sign * (r['policies'][a][field] - r['policies'][b][field])
                               for r in rows])
    assert tests.keys() == delta.keys()
    for key, v in delta.items():
        w, l = np.count_nonzero(v > 0), np.count_nonzero(v < 0)
        check(dict(wins=w, losses=l, ties=32 - w - l), tests[key])
        raw[key] = binomtest(w, w + l).pvalue if w + l else 1.0
    for key, p in raw.items():
        adj = min(1.0, max(q * sum(v >= q for v in raw.values()) for q in raw.values() if q <= p))
        t, v = tests[key], delta[key]
        np.testing.assert_allclose([p, adj, v.mean()], [t['p'], t['adjusted'], t['mean_change']],
                                   atol=1e-14, rtol=0)
        assert t['gain'] == bool(adj <= 0.05 and np.sign(v).sum() > 0 and v.mean() > 0)


def load_reference():
    anchor, broad, axes, powers = geometry_u()
    step = powers[1]
    sched = rebuild_schedules(step)
    return anchor, broad, axes, powers, step, sched


def audit(folder):
    summary = json.loads((folder / 'summary.json').read_bytes())
    result = summary['result']
    if result is None:
        assert not all(summary['checks'].values())
        print('Verified withheld verdict: at least one integrity gate failed.')
        return
    ref = load_reference()
    rows = []
    for (b, i), saved in zip(product(range(4), range(8)), result['starts'], strict=True):
        with np.load(folder / f'world-{b}-{i}.npz', allow_pickle=False) as f:
            rows.append(world(dict(f), saved, *ref, ledger_rec=summary['worlds'][8 * b + i]['ledger']))
    totals(rows, result)
    family(rows, result['tests'])
    pacing = all(result['tests'][k]['gain'] for k in PRIMARY_PACING) and result['policies']['dense']['legacy_target']
    full = (all(v['gain'] for v in result['tests'].values())
            and result['policies']['dense']['legacy_target']
            and result['policies']['dense']['both_wall_bar'])
    assert result['pacing_passed'] == pacing and result['passed'] == full
    print('Rebuilt 1,152 paths, carryover schedules, distance lock, ledgers, and 7 Holm tests.')


if __name__ == '__main__':
    audit(Path(sys.argv[1]))
