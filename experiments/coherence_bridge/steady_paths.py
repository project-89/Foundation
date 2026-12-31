"""CB-003Z. Thirteen matched zero-support trickle, shock, and gradient branches per repeat."""
import numpy as np

import interacting_engine as engine
from average_paths import (A, BLOCK, COUNTS, L, N, REPEATS, SIZE, WALL,
                           _elastic, _loops, active, beta, warmup, weights)
from exchange_paths import PERIOD
from handoff_paths import design as previous_design
from interior_design import I
from interior_paths import OUTSIDE, _copy, _segment
from matched_paths import _digest
from steady_control import (BRANCH_KEYS, BRANCH_SPEC, Controller,
                            expected_constraints, loads_for)
from steady_model import HORIZON, PHASE1_LEN, SHOCK_DELTA, SHOCK_STEP, WALL_ARR
from surprise_paths import _check_copies, _check_segment

PHASE1_TRICKLE_GROUP = ('coast', 'maint_sparse', 'trickle_distance', 'trickle_shock', 'coast_shock')


def design():
    """Fresh 32 preparations disjoint from CB-003Y (and verified disjoint from P..Y)."""
    starts, keys, previous = [], [], []
    for old in previous_design():
        b, i = old['batch'], old['rep']
        previous.extend([old['warm_seed'], *old['settle_seeds'], *old['handoff_seeds']])
        base = 90200000 + 1000 * b + 10 * i
        settle = [base + 1, base + 2]
        branch_seeds = [base + 3, base + 4]
        keys.extend([base, *settle, *branch_seeds])
        starts.append(dict(batch=b, rep=i, j=old['j'], warm_seed=base,
                           settle_seeds=settle, branch_seeds=branch_seeds))
    assert len(keys) == len(set(keys)) == 160 and set(keys).isdisjoint(previous)
    return starts


def _shock_vec():
    v = np.zeros(SIZE, dtype=np.float64)
    v[WALL_ARR] = SHOCK_DELTA
    return v


def _run_branch(row, base, chain, k0, s0, j0, batch, branch_key):
    """Evolve one branch over HORIZON updates, stopping cleanly at detachment or domain exit."""
    spec = BRANCH_SPEC[branch_key]
    loads = loads_for(branch_key, j0)
    ctrl = Controller(branch_key, batch)
    k, s = k0.copy(), s0.copy()

    source, loops, before, proposals, after = [], [], [], [], []
    slow_in, slow_out, links, used_loads = [], [], [], []
    even_fuels, odd_fuels, even_dists, odd_dists = [], [], [], []
    lower_detach = 0
    upper_viol = 0
    shock_applied = 0
    shock_exit = 0
    trigger_coords = np.zeros(SIZE, dtype=np.int8)

    for d in range(HORIZON):
        if spec['shock'] and d == SHOCK_STEP:
            k = k.copy()
            s = s.copy()
            k[WALL_ARR] += SHOCK_DELTA
            s[WALL_ARR] += SHOCK_DELTA
            shock_applied = 1
            if not active(k):
                lower_detach = int(k.min() <= 0.08)
                upper_viol = int(k.max() >= 6.0)
                shock_exit = 1
                trigger_coords = ((k <= 0.08) | (k >= 6.0)).astype(np.int8)
                break

        links.append(_digest(chain))
        s_write, fe, fo, de, do = ctrl.step(d, k, s)
        even_fuels.append(fe)
        odd_fuels.append(fo)
        even_dists.append(de)
        odd_dists.append(do)

        j_d = float(loads[d])
        used_loads.append(j_d)
        b = beta(k)
        source.append(b)
        before.append(k.copy())
        slow_in.append(s_write.copy())
        samples = np.array([_loops(chain.step(b[:N], b[N:])) for _ in range(BLOCK)])
        loops.append(samples)
        raw_k, k_next, s_next = _elastic(k, s_write, samples.mean(axis=0), j_d)
        proposals.append(raw_k)
        after.append(k_next)
        slow_out.append(s_next)
        k, s = k_next, s_next
        if not active(k):
            lower_detach = int(k.min() <= 0.08)
            upper_viol = int(k.max() >= 6.0 or raw_k.max() >= 6.0)
            trigger_coords = ((raw_k <= 0.08) | (raw_k >= 6.0)).astype(np.int8)
            break

    row[base + '_load'] = np.array(used_loads, dtype=np.float64)
    row[base + '_beta'] = np.array(source, dtype=np.float64)
    row[base + '_plaq'] = np.concatenate(loops)
    row[base + '_pre'] = np.array(before, dtype=np.float64)
    row[base + '_proposal'] = np.array(proposals, dtype=np.float64)
    row[base + '_post'] = np.array(after, dtype=np.float64)
    row[base + '_slow_in'] = np.array(slow_in, dtype=np.float64)
    row[base + '_slow_out'] = np.array(slow_out, dtype=np.float64)
    row[base + '_even_fuels'] = np.array(even_fuels, dtype=np.float64)
    row[base + '_odd_fuels'] = np.array(odd_fuels, dtype=np.float64)
    row[base + '_even_dists'] = np.array(even_dists, dtype=np.float64)
    row[base + '_odd_dists'] = np.array(odd_dists, dtype=np.float64)
    row[base + '_links'] = np.stack(links)
    row[base + '_shock_info'] = np.array([shock_applied, SHOCK_STEP, SHOCK_DELTA], dtype=np.float64)
    row[base + '_exit_info'] = np.array([len(after), lower_detach, upper_viol, shock_exit], dtype=np.int64)
    row[base + '_exit_coords'] = trigger_coords


def sample(lib, start, k):
    """Build one fresh preparation: warmup -> 2 settles (A, B) -> 13 matched branches per repeat."""
    b, i, key = start['batch'], start['rep'], start['warm_seed']
    j0 = float(start['j'])
    warm = engine.Chain(lib, L, N, key, hot=bool(i % 2), T=PERIOD)
    src = beta(k)
    p = np.array([_loops(warm.step(src[:N], src[N:])) for _ in range(warmup(i))])
    row = dict(case=np.array([N, L, PERIOD, b, i, key]), j=np.array(j0), warm_K=k,
               warm_beta=src, warm_plaq=p, settle_seeds=np.array(start['settle_seeds']),
               branch_seeds=np.array(start['branch_seeds']))
    hashes, launches = [_digest(warm)], []
    for r, rep in enumerate(REPEATS):
        parent = _copy(lib, warm, start['settle_seeds'][r], hashes, launches)
        k0, s0 = _segment(row, rep + '_settle', parent, k.copy(), k.copy(), j0)
        np.testing.assert_array_equal(_digest(warm), hashes[0])
        if not active(k0):
            continue
        settled, readings = [_digest(parent)], []
        for branch_key in BRANCH_KEYS:
            child = _copy(lib, parent, start['branch_seeds'][r], settled, readings)
            _run_branch(row, f'{rep}_{branch_key}', child, k0, s0, j0, b, branch_key)
        np.testing.assert_array_equal(_digest(parent), settled[0])
        row[rep + '_branch_sha256'] = np.stack(settled)
        row[rep + '_branch_plaq'] = np.stack(readings)
    row.update(launch_sha256=np.stack(hashes), launch_plaq=np.stack(launches))
    return row


def _inspect_branch(row, rep, branch_key, k0, s0, j0, batch):
    """Verify causal decisions, shock boundary, wall isolation, parity storage, and detachment flags."""
    base = f'{rep}_{branch_key}'
    spec = BRANCH_SPEC[branch_key]
    expected_loads = loads_for(branch_key, j0)
    svec = _shock_vec()

    loads = row[base + '_load']
    pre, source, p, raw, post = (row[base + '_' + f] for f in
                                 ('pre', 'beta', 'plaq', 'proposal', 'post'))
    slow_in, slow_out = row[base + '_slow_in'], row[base + '_slow_out']
    even_fuels, odd_fuels = row[base + '_even_fuels'], row[base + '_odd_fuels']
    even_dists, odd_dists = row[base + '_even_dists'], row[base + '_odd_dists']
    links = row[base + '_links']
    shock_info = row[base + '_shock_info']
    exit_info, exit_coords = row[base + '_exit_info'], row[base + '_exit_coords']

    t = len(pre)
    assert 0 < t <= HORIZON
    assert loads.shape == (t,)
    np.testing.assert_array_equal(loads, expected_loads[:t])
    assert pre.shape == source.shape == raw.shape == post.shape == slow_in.shape == slow_out.shape == (t, SIZE)
    assert p.shape == (t * BLOCK, SIZE) and active(pre)
    assert len(even_fuels) == len(odd_fuels) == len(even_dists) == len(odd_dists) == len(links) == t
    assert float(abs(source - (pre * weights(N)) @ A / COUNTS).max()) < 1e-10
    np.testing.assert_array_equal(links[0], row[rep + '_branch_sha256'][0])

    # Shared block-0 plaquettes across all 13 branches.
    np.testing.assert_array_equal(p[:BLOCK], row[f'{rep}_full_support_plaq'][:BLOCK])

    # Within zero-support regime, identical j(0) -> identical first-step walls & slow partners.
    if spec['load_mode'] == 'off':
        sham_base = f'{rep}_sham'
        np.testing.assert_array_equal(post[0, OUTSIDE], row[sham_base + '_post'][0, OUTSIDE])
        np.testing.assert_array_equal(slow_out[0, OUTSIDE], row[sham_base + '_slow_out'][0, OUTSIDE])

    # Exact bit-for-bit Phase-1 prefix checks for matched arms.
    if branch_key in PHASE1_TRICKLE_GROUP:
        tr_base = f'{rep}_trickle'
        n_pre = min(t, len(row[tr_base + '_pre']), PHASE1_LEN)
        for fld in ('pre', 'post', 'slow_in', 'slow_out', 'links'):
            np.testing.assert_array_equal(row[base + '_' + fld][:n_pre], row[tr_base + '_' + fld][:n_pre])
        np.testing.assert_array_equal(p[:n_pre * BLOCK], row[tr_base + '_plaq'][:n_pre * BLOCK])
    elif branch_key == 'full_support_shock':
        fs_base = f'{rep}_full_support'
        n_pre = min(t, len(row[fs_base + '_pre']), PHASE1_LEN)
        for fld in ('pre', 'post', 'slow_in', 'slow_out', 'links'):
            np.testing.assert_array_equal(row[base + '_' + fld][:n_pre], row[fs_base + '_' + fld][:n_pre])
        np.testing.assert_array_equal(p[:n_pre * BLOCK], row[fs_base + '_plaq'][:n_pre * BLOCK])

    # Immediate post-kick wall isolation between trickle_shock and coast_shock at d=16 (t=17).
    if branch_key == 'coast_shock' and t > SHOCK_STEP and len(row[f'{rep}_trickle_shock_pre']) > SHOCK_STEP:
        ts_base = f'{rep}_trickle_shock'
        np.testing.assert_array_equal(links[SHOCK_STEP], row[ts_base + '_links'][SHOCK_STEP])
        np.testing.assert_array_equal(pre[SHOCK_STEP], row[ts_base + '_pre'][SHOCK_STEP])
        np.testing.assert_array_equal(p[SHOCK_STEP * BLOCK:(SHOCK_STEP + 1) * BLOCK],
                                      row[ts_base + '_plaq'][SHOCK_STEP * BLOCK:(SHOCK_STEP + 1) * BLOCK])
        np.testing.assert_array_equal(post[SHOCK_STEP, OUTSIDE], row[ts_base + '_post'][SHOCK_STEP, OUTSIDE])
        np.testing.assert_array_equal(slow_out[SHOCK_STEP, OUTSIDE], row[ts_base + '_slow_out'][SHOCK_STEP, OUTSIDE])

    ctrl = Controller(branch_key, batch)
    samples = p.reshape(t, BLOCK, SIZE)
    k_cur, s_cur = k0.copy(), s0.copy()
    shock_applied_exp = 0
    for d in range(t):
        if spec['shock'] and d == SHOCK_STEP:
            k_cur = k_cur + svec
            s_cur = s_cur + svec
            shock_applied_exp = 1
            np.testing.assert_allclose(k_cur - s_cur, post[d - 1] - slow_out[d - 1], atol=1e-15, rtol=0)
        np.testing.assert_array_equal(pre[d], k_cur)

        s_write, fe, fo, de, do = ctrl.step(d, k_cur, s_cur)
        np.testing.assert_allclose(even_fuels[d], fe, atol=1e-15, rtol=0)
        np.testing.assert_allclose(odd_fuels[d], fo, atol=1e-15, rtol=0)
        np.testing.assert_allclose(even_dists[d], de, atol=1e-15, rtol=0)
        np.testing.assert_allclose(odd_dists[d], do, atol=1e-15, rtol=0)
        np.testing.assert_array_equal(s_write, slow_in[d])
        np.testing.assert_array_equal(s_write[OUTSIDE], s_cur[OUTSIDE])

        # Exact pathwise Pythagorean storage identity.
        lag_old = s_cur[I] - k_cur[I]
        lag_new = s_write[I] - k_cur[I]
        d_e = 0.5 * (float(lag_new @ lag_new) - float(lag_old @ lag_old))
        np.testing.assert_allclose(d_e, fe + fo, atol=1e-14, rtol=0)

        # First-step wall isolation for any interior write at step d.
        j_d = float(loads[d])
        if fe != 0.0 or fo != 0.0 or de != 0.0 or do != 0.0:
            _, iso_k, iso_s = _elastic(k_cur, s_cur, samples[d].mean(axis=0), j_d)
            np.testing.assert_array_equal(post[d, OUTSIDE], iso_k[OUTSIDE])
            np.testing.assert_array_equal(slow_out[d, OUTSIDE], iso_s[OUTSIDE])

        raw_k, k_next, s_next = _elastic(k_cur, s_write, samples[d].mean(axis=0), j_d)
        np.testing.assert_array_equal(raw[d], raw_k)
        np.testing.assert_array_equal(post[d], k_next)
        np.testing.assert_array_equal(slow_out[d], s_next)
        k_cur, s_cur = k_next, s_next

    # Handle shock-triggered exit right after d=15 (rare boundary guard).
    intact_end = active(post[-1])
    if intact_end and t == SHOCK_STEP and spec['shock']:
        k_sh = k_cur + svec
        assert not active(k_sh)
        shock_applied_exp = 1
        exp_lower = int(k_sh.min() <= 0.08)
        exp_upper = int(k_sh.max() >= 6.0)
        assert exit_info.tolist() == [t, exp_lower, exp_upper, 1]
        np.testing.assert_array_equal(exit_coords, ((k_sh <= 0.08) | (k_sh >= 6.0)).astype(np.int8))
        intact_end = False
    elif intact_end:
        assert t == HORIZON
        assert exit_info.tolist() == [t, 0, 0, 0]
        assert int(exit_coords.sum()) == 0
    else:
        exp_lower = int(post[-1].min() <= 0.08)
        exp_upper = int(post[-1].max() >= 6.0 or raw[-1].max() >= 6.0)
        assert exit_info.tolist() == [t, exp_lower, exp_upper, 0]
        np.testing.assert_array_equal(exit_coords, ((raw[-1] <= 0.08) | (raw[-1] >= 6.0)).astype(np.int8))

    np.testing.assert_allclose(shock_info, [shock_applied_exp, SHOCK_STEP, SHOCK_DELTA], atol=1e-15, rtol=0)

    # Full-horizon exact storage/travel conservation checks.
    if t == HORIZON:
        c = expected_constraints(branch_key, batch)
        if c['even_budget'] is not None:
            np.testing.assert_allclose(float(even_fuels.sum()), c['even_budget'], atol=1e-14, rtol=0)
        if c['p1_budget'] is not None:
            np.testing.assert_allclose(float(even_fuels[:PHASE1_LEN].sum()), c['p1_budget'], atol=1e-14, rtol=0)
        if c['p2_dist'] is not None:
            np.testing.assert_allclose(float(even_dists[PHASE1_LEN:].sum()), c['p2_dist'], atol=1e-14, rtol=0)
        if c['odd_budget'] is not None:
            np.testing.assert_allclose(float(odd_fuels.sum()), c['odd_budget'], atol=1e-14, rtol=0)
        if c['odd_dist'] is not None:
            np.testing.assert_allclose(float(odd_dists.sum()), c['odd_dist'], atol=1e-14, rtol=0)

    return dict(updates=t, intact_40=bool(t == HORIZON and intact_end),
                lower_detach=int(exit_info[1]), upper_violation=int(exit_info[2]),
                shock_exit=int(exit_info[3]))


def inspect_world(row, start, k):
    """Verify full integrity across settles and all 13 branches x 2 repeats."""
    b, i, key = start['batch'], start['rep'], start['warm_seed']
    j0 = float(start['j'])
    assert all(np.isfinite(v).all() for v in row.values())
    np.testing.assert_array_equal(row['case'], [N, L, PERIOD, b, i, key])
    for field in ('j', 'settle_seeds', 'branch_seeds'):
        np.testing.assert_array_equal(row[field], start[field])
    np.testing.assert_array_equal(row['warm_K'], k)
    np.testing.assert_allclose(row['warm_beta'], (k * weights(N)) @ A / COUNTS, atol=1e-10, rtol=0)
    assert row['warm_plaq'].shape == (warmup(i), SIZE)
    _check_copies(row, 'launch', len(REPEATS), row['warm_plaq'][-1])

    updates = 0
    settle_exits = []
    upper_violations = []
    lower_detachments = []
    full_support_exits = []
    branches = {}

    for rep in REPEATS:
        settle = rep + '_settle'
        updates += _check_segment(row, settle, k, k, settle_exits)
        k0, s0 = row[settle + '_post'][-1], row[settle + '_slow'][-1]
        if not active(k0):
            continue
        _check_copies(row, rep + '_branch', len(BRANCH_KEYS), row[settle + '_plaq'][-1])
        for branch_key in BRANCH_KEYS:
            info = _inspect_branch(row, rep, branch_key, k0, s0, j0, b)
            updates += info['updates']
            name = f'{rep}_{branch_key}'
            branches[name] = info
            if info['upper_violation']:
                upper_violations.append(name)
            if info['lower_detach']:
                lower_detachments.append(name)
            if branch_key == 'full_support' and not info['intact_40']:
                full_support_exits.append(name)

    return dict(**start, period=PERIOD, hot=bool(i % 2), warmup=warmup(i),
                launch_sha256=row['launch_sha256'][0].tobytes().hex(),
                updates=updates, sweeps=warmup(i) + BLOCK * updates,
                settle_complete=not settle_exits,
                full_support_complete=not full_support_exits,
                upper_ok=not upper_violations,
                lower_detachments=lower_detachments,
                branches=branches)
