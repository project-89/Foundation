"""CB-003Y. Twelve matched post-settlement support-handoff branches per repeat on fresh starts."""
import numpy as np

import interacting_engine as engine
from average_paths import (A, BLOCK, COUNTS, L, N, REPEATS, SIZE, _elastic,
                           _loops, active, beta, warmup, weights)
from cadence_paths import design as previous_design
from exchange_paths import PERIOD
from handoff_control import (BRANCH_KEYS, BRANCH_SPEC, Controller,
                             expected_budget, expected_distance, loads_for)
from handoff_model import DENSE_TIMES
from interior_paths import OUTSIDE, _copy, _segment
from matched_paths import _digest
from surprise_paths import _check_copies, _check_segment


def design():
    """Fresh 32 preparations disjoint from all prior CB-003P..X seeds."""
    starts, keys, previous = [], [], []
    for old in previous_design():
        b, i = old['batch'], old['rep']
        previous.extend([old['warm_seed'], *old['settle_seeds'], *old['shock_seeds']])
        base = 90100000 + 1000 * b + 10 * i
        settle = [base + 1, base + 2]
        handoff_seeds = [base + 3, base + 4]
        keys.extend([base, *settle, *handoff_seeds])
        starts.append(dict(batch=b, rep=i, j=old['j'], warm_seed=base,
                           settle_seeds=settle, handoff_seeds=handoff_seeds))
    assert len(keys) == len(set(keys)) == 160 and set(keys).isdisjoint(previous)
    return starts


def _run_branch(row, base, chain, k0, s0, j0, batch, branch_key):
    """Evolve one branch cleanly through its horizon, stopping at physical detachment or domain exit."""
    spec = BRANCH_SPEC[branch_key]
    horizon = spec['horizon']
    loads = loads_for(branch_key, j0)
    ctrl = Controller(branch_key, batch)
    k, s = k0.copy(), s0.copy()

    source, loops, before, proposals, after = [], [], [], [], []
    slow_in, slow_out, indices, amounts, links, used_loads = [], [], [], [], [], []
    lower_detach = 0
    upper_viol = 0
    trigger_coords = np.zeros(SIZE, dtype=np.int8)

    for d in range(horizon):
        if d in DENSE_TIMES:
            links.append(_digest(chain))
            s_write, idx, fuel = ctrl.step(d, k, s)
            indices.append(idx)
            amounts.append(fuel)
        else:
            s_write = s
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
    row[base + '_beta'] = np.array(source)
    row[base + '_plaq'] = np.concatenate(loops)
    row[base + '_pre'] = np.array(before)
    row[base + '_proposal'] = np.array(proposals)
    row[base + '_post'] = np.array(after)
    row[base + '_slow_in'] = np.array(slow_in)
    row[base + '_slow_out'] = np.array(slow_out)
    row[base + '_indices'] = np.array(indices, dtype=np.int64)
    row[base + '_amounts'] = np.array(amounts, dtype=np.float64)
    row[base + '_links'] = np.stack(links)
    row[base + '_exit_info'] = np.array([len(after), lower_detach, upper_viol], dtype=np.int64)
    row[base + '_exit_coords'] = trigger_coords


def sample(lib, start, k):
    """Build one fresh preparation: warmup -> 2 settles (A, B) -> 12 matched branches per repeat."""
    b, i, key = start['batch'], start['rep'], start['warm_seed']
    j0 = float(start['j'])
    warm = engine.Chain(lib, L, N, key, hot=bool(i % 2), T=PERIOD)
    src = beta(k)
    p = np.array([_loops(warm.step(src[:N], src[N:])) for _ in range(warmup(i))])
    row = dict(case=np.array([N, L, PERIOD, b, i, key]), j=np.array(j0), warm_K=k,
               warm_beta=src, warm_plaq=p, settle_seeds=np.array(start['settle_seeds']),
               handoff_seeds=np.array(start['handoff_seeds']))
    hashes, launches = [_digest(warm)], []
    for r, rep in enumerate(REPEATS):
        parent = _copy(lib, warm, start['settle_seeds'][r], hashes, launches)
        k0, s0 = _segment(row, rep + '_settle', parent, k.copy(), k.copy(), j0)
        np.testing.assert_array_equal(_digest(warm), hashes[0])
        if not active(k0):
            continue
        settled, readings = [_digest(parent)], []
        for branch_key in BRANCH_KEYS:
            child = _copy(lib, parent, start['handoff_seeds'][r], settled, readings)
            _run_branch(row, f'{rep}_{branch_key}', child, k0, s0, j0, b, branch_key)
        np.testing.assert_array_equal(_digest(parent), settled[0])
        row[rep + '_handoff_sha256'] = np.stack(settled)
        row[rep + '_handoff_plaq'] = np.stack(readings)
    row.update(launch_sha256=np.stack(hashes), launch_plaq=np.stack(launches))
    return row


def _inspect_branch(row, rep, branch_key, k0, s0, j0, batch):
    """Verify causal decisions, variable loads, shared block 0, wall isolation, and detachment flags."""
    base = f'{rep}_{branch_key}'
    spec = BRANCH_SPEC[branch_key]
    horizon = spec['horizon']
    expected_loads = loads_for(branch_key, j0)

    loads = row[base + '_load']
    pre, source, p, raw, post = (row[base + '_' + f] for f in
                                 ('pre', 'beta', 'plaq', 'proposal', 'post'))
    slow_in, slow_out = row[base + '_slow_in'], row[base + '_slow_out']
    indices, amounts, links = (row[base + '_' + f] for f in ('indices', 'amounts', 'links'))
    exit_info, exit_coords = row[base + '_exit_info'], row[base + '_exit_coords']

    t = len(pre)
    assert 0 < t <= horizon
    assert loads.shape == (t,)
    np.testing.assert_array_equal(loads, expected_loads[:t])
    assert pre.shape == source.shape == raw.shape == post.shape == slow_in.shape == slow_out.shape == (t, SIZE)
    assert p.shape == (t * BLOCK, SIZE) and active(pre)
    np.testing.assert_array_equal(pre, np.vstack((k0, post[:-1])))
    assert float(abs(source - (pre * weights(N)) @ A / COUNTS).max()) < 1e-10
    np.testing.assert_array_equal(links[0], row[rep + '_handoff_sha256'][0])
    n_check = min(t, len(DENSE_TIMES))
    assert len(indices) == len(amounts) == len(links) == n_check

    # Every branch starts from identical settled k0 and links -> identical block-0 plaquettes.
    np.testing.assert_array_equal(p[:BLOCK], row[f'{rep}_full_support_plaq'][:BLOCK])

    # Within each regime, every arm shares identical j(0) -> identical first-step walls & slow partners.
    if spec['regime'] in ('half_off', 'full_off'):
        sham_base = f"{rep}_{spec['regime']}_sham"
        np.testing.assert_array_equal(post[0, OUTSIDE], row[sham_base + '_post'][0, OUTSIDE])
        np.testing.assert_array_equal(slow_out[0, OUTSIDE], row[sham_base + '_slow_out'][0, OUTSIDE])

    ctrl = Controller(branch_key, batch)
    samples = p.reshape(t, BLOCK, SIZE)
    k_cur, s_cur = k0.copy(), s0.copy()
    total_dist = 0.0
    for d in range(t):
        j_d = float(loads[d])
        if d in DENSE_TIMES:
            s_write, idx, fuel = ctrl.step(d, k_cur, s_cur)
            assert int(indices[d]) == idx
            np.testing.assert_allclose(amounts[d], fuel, atol=1e-15, rtol=0)
            np.testing.assert_array_equal(s_write, slow_in[d])
            np.testing.assert_array_equal(s_write[OUTSIDE], s_cur[OUTSIDE])
            total_dist += float(np.linalg.norm(s_write - s_cur))
            if idx != -1:
                _, iso_k, iso_s = _elastic(k_cur, s_cur, samples[d].mean(axis=0), j_d)
                np.testing.assert_array_equal(post[d, OUTSIDE], iso_k[OUTSIDE])
                np.testing.assert_array_equal(slow_out[d, OUTSIDE], iso_s[OUTSIDE])
        else:
            np.testing.assert_array_equal(s_cur, slow_in[d])
            s_write = s_cur
        raw_k, k_next, s_next = _elastic(k_cur, s_write, samples[d].mean(axis=0), j_d)
        np.testing.assert_array_equal(raw[d], raw_k)
        np.testing.assert_array_equal(post[d], k_next)
        np.testing.assert_array_equal(slow_out[d], s_next)
        k_cur, s_cur = k_next, s_next

    intact_end = active(post[-1])
    if intact_end:
        assert t == horizon
        assert exit_info.tolist() == [t, 0, 0]
        assert int(exit_coords.sum()) == 0
    else:
        exp_lower = int(post[-1].min() <= 0.08)
        exp_upper = int(post[-1].max() >= 6.0 or raw[-1].max() >= 6.0)
        assert exit_info.tolist() == [t, exp_lower, exp_upper]
        np.testing.assert_array_equal(exit_coords, ((raw[-1] <= 0.08) | (raw[-1] >= 6.0)).astype(np.int8))

    # Full-schedule budget/distance constraints must hold whenever all 16 write opportunities occurred.
    if t >= len(DENSE_TIMES):
        b_exp = expected_budget(branch_key, batch)
        d_exp = expected_distance(branch_key, batch)
        if b_exp is not None:
            np.testing.assert_allclose(float(amounts.sum()), b_exp, atol=1e-14, rtol=0)
        if d_exp is not None:
            np.testing.assert_allclose(total_dist, d_exp, atol=1e-14, rtol=0)

    return dict(updates=t, intact_20=bool(t >= 20 and active(post[19])),
                intact_end=bool(intact_end), lower_detach=int(exit_info[1]),
                upper_violation=int(exit_info[2]))


def inspect_world(row, start, k):
    """Verify full integrity across settles and all 12 branches x 2 repeats."""
    b, i, key = start['batch'], start['rep'], start['warm_seed']
    j0 = float(start['j'])
    assert all(np.isfinite(v).all() for v in row.values())
    np.testing.assert_array_equal(row['case'], [N, L, PERIOD, b, i, key])
    for field in ('j', 'settle_seeds', 'handoff_seeds'):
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
        _check_copies(row, rep + '_handoff', len(BRANCH_KEYS), row[settle + '_plaq'][-1])
        for branch_key in BRANCH_KEYS:
            info = _inspect_branch(row, rep, branch_key, k0, s0, j0, b)
            updates += info['updates']
            name = f'{rep}_{branch_key}'
            branches[name] = info
            if info['upper_violation']:
                upper_violations.append(name)
            if info['lower_detach']:
                lower_detachments.append(name)
            if branch_key == 'full_support' and not info['intact_end']:
                full_support_exits.append(name)

    return dict(**start, period=PERIOD, hot=bool(i % 2), warmup=warmup(i),
                launch_sha256=row['launch_sha256'][0].tobytes().hex(),
                updates=updates, sweeps=warmup(i) + BLOCK * updates,
                settle_complete=not settle_exits,
                full_support_complete=not full_support_exits,
                upper_ok=not upper_violations,
                lower_detachments=lower_detachments,
                branches=branches)
