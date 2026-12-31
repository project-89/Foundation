"""CB-003Y. Independent reconstruction of batch-scaled carryover schedules, loads, ledgers, and 4 Holm tests."""
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np
from scipy.stats import binomtest

from average_paths import SIZE, WALL, active
from interior_design import HIGH, I
from observer_audit import geometry_u
from strength_paths import design as ref_starts
from surprise_audit import TOL, WALLS, WRITE, X, check, copies

BRANCHES = (
    ('full_support', 'full_support', 'sham', 0.0, 32),
    ('half_off_sham', 'half_off', 'sham', 0.5, 20),
    ('half_off_single', 'half_off', 'single', 0.5, 20),
    ('half_off_sparse', 'half_off', 'sparse', 0.5, 20),
    ('half_off_dense', 'half_off', 'dense', 0.5, 20),
    ('half_off_dense_distance', 'half_off', 'dense_distance', 0.5, 20),
    ('full_off_sham', 'full_off', 'sham', 1.0, 32),
    ('full_off_single', 'full_off', 'single', 1.0, 20),
    ('full_off_sparse', 'full_off', 'sparse', 1.0, 20),
    ('full_off_dense', 'full_off', 'dense', 1.0, 32),
    ('full_off_dense_distance', 'full_off', 'dense_distance', 1.0, 20),
    ('full_off_dense_half', 'full_off', 'dense_half', 1.0, 20),
)

TESTS = (
    ('half_off.dense.walls.sham', 'half_off_dense', 'half_off_sham', 'walls'),
    ('half_off.dense.sf_mse.sparse', 'half_off_dense', 'half_off_sparse', 'sf_mse'),
    ('full_off.dense.walls.sham', 'full_off_dense', 'full_off_sham', 'walls'),
    ('full_off.dense.sf_mse.sparse', 'full_off_dense', 'full_off_sparse', 'sf_mse'),
)


def ramp_seq(j0, alpha, horizon):
    return np.array([
        j0 * (1.0 - alpha * ((d + 1) / 8.0)) if d < 7 else j0 * (1.0 - alpha)
        for d in range(horizon)
    ], dtype=float)


def rebuild_schedules(step):
    """Independently solve P-only carryover schedules and batch-scaled budgets."""
    dim = 2 * SIZE
    s_lin = step[:dim, :dim]
    proj = np.eye(dim)
    proj[SIZE + I, :] = 0.0
    proj[SIZE + I, I] = 1.0
    e_h = np.zeros(dim)
    e_h[SIZE + I] = HIGH

    batch_j = [float(next(iter({r['j'] for r in ref_starts() if r['batch'] == b}))) for b in range(4)]
    j_mean = float(np.mean(batch_j))

    # Full-off linear ramp drop at j_mean
    z = np.zeros(dim + 2)
    drops = []
    for ld in ramp_seq(j_mean, 1.0, 20):
        z[-1] = ld - j_mean
        z = step @ z
        drops.append(float(z[WALL].mean()))
    target = -float(np.mean(drops[11:20]))

    def solve(times, budget):
        m = len(times)
        h_mat = np.zeros((9 * m, m))
        g_win = np.zeros(m)
        for k in range(m):
            zz = np.zeros(dim)
            w = []
            for d in range(20):
                if d in times:
                    ji = times.index(d)
                    h_mat[9 * ji:9 * (ji + 1), k] = (zz[SIZE:2 * SIZE] - zz[:SIZE])[I]
                    zz = proj @ zz + (e_h if ji == k else 0.0)
                zz = s_lin @ zz
                if d + 1 >= 12:
                    w.append(float(zz[WALL].mean()))
            g_win[k] = float(np.mean(w))
        q = np.eye(m) - h_mat.T @ h_mat
        y = np.linalg.solve(q, g_win)
        x = np.sqrt(2.0 * budget / float(g_win @ y)) * y
        l_pre = (h_mat @ x).reshape(m, 9)
        fuels = 0.5 * (x ** 2 - np.sum(l_pre ** 2, axis=1))
        jumps = np.linalg.norm(x[:, None] * HIGH[None, :] - l_pre, axis=1)
        return fuels, jumps, float(g_win @ x)

    _, _, unit_resp = solve(tuple(range(16)), 1.0)
    b_ref = (target / unit_resp) ** 2
    dn_f, dn_j, _ = solve(tuple(range(16)), b_ref)
    sp_f, sp_j, _ = solve((0, 1, 3), b_ref)
    sp_dist = float(sp_j.sum())
    dd_j = sp_dist * (dn_j / float(dn_j.sum()))
    return dict(batch_j=batch_j, j_mean=j_mean, b_ref=b_ref,
                dense_shares=dn_f / b_ref, sparse_shares=sp_f / b_ref,
                sparse_dist_ref=sp_dist, dist_jumps_ref=dd_j)


def verify_branch(raw, rep, bspec, batch, sched, ledger_rec=None):
    bkey, regime, arm, alpha, horizon = bspec
    base = f'{rep}_{bkey}'
    j0 = float(raw['j'])
    live = raw[f'{rep}_settle_post'][-1].copy()
    slow = raw[f'{rep}_settle_slow'][-1].copy()

    loads = raw[base + '_load']
    pre, post, prop = raw[base + '_pre'], raw[base + '_post'], raw[base + '_proposal']
    slow_in, slow_out = raw[base + '_slow_in'], raw[base + '_slow_out']
    indices, amounts = raw[base + '_indices'], raw[base + '_amounts']
    t = len(post)
    assert 0 < t <= horizon
    np.testing.assert_array_equal(loads, ramp_seq(j0, alpha, horizon)[:t])
    np.testing.assert_array_equal(pre, np.vstack([live, post[:-1]]))
    np.testing.assert_array_equal(raw[base + '_plaq'][:16], raw[f'{rep}_full_support_plaq'][:16])
    if regime == 'full_off' and t > 7:
        assert (loads[7:] == 0.0).all()

    scale = alpha * (j0 / sched['j_mean'])
    budget = sched['b_ref'] * (scale ** 2)
    nom_dist = scale * sched['sparse_dist_ref']
    if arm == 'sham':
        smap = {}
    elif arm == 'single':
        smap = {0: budget}
    elif arm == 'sparse':
        smap = dict(zip((0, 1, 3), budget * sched['sparse_shares'], strict=True))
    elif arm == 'dense':
        smap = dict(zip(range(16), budget * sched['dense_shares'], strict=True))
    elif arm == 'dense_half':
        smap = dict(zip(range(16), (0.25 * budget) * sched['dense_shares'], strict=True))
    elif arm == 'dense_distance':
        smap = dict(zip(range(16), scale * sched['dist_jumps_ref'], strict=True))
    else:
        raise AssertionError(arm)

    total_jump = 0.0
    total_dist = 0.0
    cur_k, cur_s = live, slow
    for d in range(t):
        written = slow_in[d]
        old = cur_s - cur_k
        new = written - cur_k
        jump = float((new @ new - old @ old) / 2.0)
        dist = float(np.linalg.norm(written - cur_s))
        total_jump += jump
        total_dist += dist
        if d < 16:
            if d in smap:
                exp_idx = 0
                if arm == 'dense_distance':
                    amp = float(smap[d])
                    exp_s = cur_s.copy()
                    exp_s[WRITE] = cur_s[WRITE] + amp * HIGH
                    exp_fuel = float(old[WRITE] @ (amp * HIGH) + 0.5 * amp * amp)
                else:
                    exp_fuel = float(smap[d])
                    exp_s = cur_s.copy()
                    exp_s[WRITE] = cur_k[WRITE] + np.sqrt(old[WRITE] @ old[WRITE] + 2.0 * exp_fuel) * HIGH
            else:
                exp_idx, exp_fuel, exp_s = -1, 0.0, cur_s
            assert int(indices[d]) == exp_idx
            np.testing.assert_allclose(amounts[d], exp_fuel, atol=1e-14, rtol=0)
            np.testing.assert_allclose(jump, exp_fuel, atol=1e-14, rtol=0)
            np.testing.assert_allclose(written, exp_s, atol=1e-14, rtol=0)
        else:
            np.testing.assert_array_equal(written, cur_s)
            assert abs(jump) == 0.0 and dist == 0.0
        cur_k, cur_s = post[d], slow_out[d]

    if t >= 16:
        if arm == 'sham':
            assert abs(total_jump) == 0.0 and total_dist == 0.0
        elif arm == 'dense_half':
            np.testing.assert_allclose(total_jump, 0.25 * budget, atol=1e-14, rtol=0)
        elif arm == 'dense_distance':
            np.testing.assert_allclose(total_dist, nom_dist, atol=1e-14, rtol=0)
        else:
            np.testing.assert_allclose(total_jump, budget, atol=1e-14, rtol=0)

    if ledger_rec is not None:
        item = ledger_rec['paths'][base]
        np.testing.assert_allclose(total_jump, item['write'], atol=1e-14, rtol=0)
        np.testing.assert_allclose(total_dist, item['reset_distance'], atol=1e-14, rtol=0)
    ok_20 = bool(t >= 20 and active(post[19]))
    ok_end = bool(t == horizon and active(post[-1]))
    win20 = post[11:20, WALLS] if ok_20 else None
    win32 = post[11:32, WALLS] if (horizon == 32 and ok_end) else None
    return ok_20, ok_end, win20, win32


def world(raw, saved, anchor, sched, ledger_rec=None):
    copies(raw, 'launch', 'warm', 2)
    batch = int(raw['case'][3])
    for r in 'AB':
        copies(raw, r + '_handoff', r + '_settle', len(BRANCHES))
        for field in ('pre', 'slow'):
            np.testing.assert_array_equal(raw[f'{r}_settle_{field}'][0], anchor)
    assert [saved['batch'], saved['rep']] == raw['case'][3:5].tolist()
    out = {}
    for bspec in BRANCHES:
        bkey, _, _, _, horizon = bspec
        res = [verify_branch(raw, r, bspec, batch, sched, ledger_rec) for r in 'AB']
        intact_repeats = sum(int(x[0]) for x in res)
        intact = int(intact_repeats == 2)
        if intact:
            late = np.stack([x[2] for x in res])
            err = late - X
            mid = late.mean(axis=2) - X
            peak = float(abs(err).max())
            peak_mean = float(abs(mid).max())
            rec = dict(intact_repeats=2, intact=1, walls=int(peak < TOL), mean=int(peak_mean < TOL),
                       mse=float(np.mean(err ** 2)), first_mse=float(np.mean(err[:, 0, :] ** 2)),
                       center_mse=float(np.mean(mid ** 2)),
                       gap_mse=float(np.mean(((late[:, :, 0] - late[:, :, 1]) / 2.0) ** 2)),
                       peak=peak, peak_mean=peak_mean, mean_signed=float(mid.mean()),
                       end_signed=float(mid[:, -1].mean()))
        else:
            rec = dict(intact_repeats=intact_repeats, intact=0, walls=0, mean=0,
                       mse=None, first_mse=None, center_mse=None, gap_mse=None,
                       peak=None, peak_mean=None, mean_signed=None, end_signed=None)
        if horizon == 32:
            ok32 = all(x[1] for x in res)
            rec['intact_32'] = int(ok32)
            rec['walls_32'] = int(ok32 and all(float(abs(x[3] - X).max()) < TOL for x in res))
            rec['mean_32'] = int(ok32 and all(float(abs(x[3].mean(axis=1) - X).max()) < TOL for x in res))
        for k, v in rec.items():
            if v is None:
                assert saved['branches'][bkey][k] is None
            else:
                check({k: v}, {k: saved['branches'][bkey][k]})
        out[bkey] = rec
    return dict(batch=batch, branches=out)


def family_and_verdicts(rows, result):
    raw_p = {}
    votes = {}
    for key, a_key, b_key, mode in TESTS:
        t = result['tests'][key]
        if mode == 'walls':
            d = np.array([r['branches'][a_key]['walls'] - r['branches'][b_key]['walls'] for r in rows])
            w, l = int(np.count_nonzero(d > 0)), int(np.count_nonzero(d < 0))
            check(dict(wins=w, losses=l, ties=32 - w - l), t)
            p = float(binomtest(w, w + l).pvalue) if (w + l) else 1.0
            np.testing.assert_allclose([p, d.mean()], [t['p'], t['mean_change']], atol=1e-14, rtol=0)
            votes[key] = (w, l, float(d.mean()), True)
        else:
            w = l = ties = 0
            cd = []
            for r in rows:
                a, b = r['branches'][a_key], r['branches'][b_key]
                if a['intact_repeats'] != b['intact_repeats']:
                    if a['intact_repeats'] > b['intact_repeats']:
                        w += 1
                    else:
                        l += 1
                elif a['intact_repeats'] == 2:
                    diff = b['mse'] - a['mse']
                    cd.append(diff)
                    if diff > 0:
                        w += 1
                    elif diff < 0:
                        l += 1
                    else:
                        ties += 1
                else:
                    ties += 1
            check(dict(wins=w, losses=l, ties=ties, complete_pairs=len(cd)), t)
            p = float(binomtest(w, w + l).pvalue) if (w + l) else 1.0
            np.testing.assert_allclose(p, t['p'], atol=1e-14, rtol=0)
            if cd:
                np.testing.assert_allclose(float(np.mean(cd)), t['complete_mean_change'], atol=1e-14, rtol=0)
                fav = float(np.mean(cd)) > 0
            else:
                assert t['complete_mean_change'] is None
                fav = True
            votes[key] = (w, l, fav, False)
        raw_p[key] = p

    for key, p in raw_p.items():
        adj = min(1.0, max(q * sum(v >= q for v in raw_p.values()) for q in raw_p.values() if q <= p))
        t = result['tests'][key]
        np.testing.assert_allclose(adj, t['adjusted'], atol=1e-14, rtol=0)
        w, l, fav, is_walls = votes[key]
        expected_gain = bool(adj <= 0.05 and w > l and (fav > 0 if is_walls else fav))
        assert t['gain'] == expected_gain

    # Check independent regime verdicts.
    v = result['verdicts']
    for reg, bkey, wk, pk, needs_zero in (
        ('half_off', 'half_off_dense', 'half_off.dense.walls.sham', 'half_off.dense.sf_mse.sparse', False),
        ('full_off', 'full_off_dense', 'full_off.dense.walls.sham', 'full_off.dense.sf_mse.sparse', True),
    ):
        bsum = result['branches'][bkey]
        intact_ok = sum(r['branches'][bkey]['intact'] for r in rows) == 32
        walls_tot = sum(r['branches'][bkey]['walls'] for r in rows)
        by_batch = [sum(r['branches'][bkey]['walls'] for r in rows if r['batch'] == b) for b in range(4)]
        assert bsum['walls'] == walls_tot and bsum['by_batch_walls'] == by_batch
        sub_ok = bool(intact_ok and walls_tot >= 24 and min(by_batch) >= 4
                      and result['tests'][wk]['gain']
                      and (v['zero_tail_verified'] if needs_zero else True))
        assert v[f'{reg}_substitution_passed'] == sub_ok
        assert v[f'{reg}_pacing_passed'] == result['tests'][pk]['gain']


def load_reference():
    anchor, _, _, powers = geometry_u()
    step = powers[1]
    return anchor, rebuild_schedules(step)


def audit(folder):
    summary = json.loads((folder / 'summary.json').read_bytes())
    result = summary['result']
    if result is None:
        assert not all(summary['checks'].values())
        print('Verified withheld verdict: at least one integrity gate failed.')
        return
    anchor, sched = load_reference()
    rows = []
    for (b, i), saved in zip(product(range(4), range(8)), result['starts'], strict=True):
        with np.load(folder / f'world-{b}-{i}.npz', allow_pickle=False) as f:
            rows.append(world(dict(f), saved, anchor, sched, ledger_rec=summary['worlds'][8 * b + i]['ledger']))
    family_and_verdicts(rows, result)
    print('Rebuilt 768 handoff branches, batch-scaled budgets, storage/distance checks, zero-support tail, and 4 Holm tests.')


if __name__ == '__main__':
    audit(Path(sys.argv[1]))
