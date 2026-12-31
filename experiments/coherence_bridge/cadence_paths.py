"""CB-003X. Nine matched post-shock trajectories per history on fresh starts."""
import numpy as np

import interacting_engine as engine
from average_paths import (A, BLOCK, COUNTS, L, N, REPEATS, SIZE, _elastic,
                           _loops, active, beta, warmup, weights)
from cadence_control import (ARMS, DENSE_DIST_JUMPS, SPARSE_NOMINAL_DISTANCE,
                             Controller)
from cadence_model import DENSE_TIMES
from clock_paths import design as previous_design
from exchange_paths import PERIOD
from interior_paths import KICKS, OUTSIDE, _copy, _segment, stem
from matched_paths import _digest
from observer_control import BUDGET
from surprise_paths import _check_copies, _check_segment, shock

HORIZON = 20


def design():
    """Fresh 32 preparations disjoint from all prior CB-003P..W seeds."""
    starts, keys, previous = [], [], []
    for old in previous_design():
        b, i = old['batch'], old['rep']
        previous.extend([old['warm_seed'], *old['settle_seeds'],
                         *old['gap_seeds'], *old['tail_seeds']])
        base = 90000000 + 1000 * b + 10 * i
        settle = [base + 1, base + 2]
        shock_seeds = [base + 3, base + 4]
        keys.extend([base, *settle, *shock_seeds])
        starts.append(dict(batch=b, rep=i, j=old['j'], warm_seed=base,
                           settle_seeds=settle, shock_seeds=shock_seeds))
    assert len(keys) == len(set(keys)) == 160 and set(keys).isdisjoint(previous)
    return starts


def _run_arm(row, base, chain, k0, s0, j, arm):
    """Evolve one 20-update post-shock trajectory for a single causal arm."""
    ctrl = Controller(arm, k0, j)
    k, s = k0.copy(), s0.copy()
    source, loops, before, proposals, after = [], [], [], [], []
    slow_in, slow_out, indices, amounts, links = [], [], [], [], []
    for d in range(HORIZON):
        if d in DENSE_TIMES:
            links.append(_digest(chain))
            s_write, idx, fuel = ctrl.step(d, k, s)
            indices.append(idx)
            amounts.append(fuel)
        else:
            s_write = s
        b = beta(k)
        source.append(b)
        before.append(k.copy())
        slow_in.append(s_write.copy())
        samples = np.array([_loops(chain.step(b[:N], b[N:])) for _ in range(BLOCK)])
        loops.append(samples)
        raw_k, k_next, s_next = _elastic(k, s_write, samples.mean(axis=0), j)
        proposals.append(raw_k)
        after.append(k_next)
        slow_out.append(s_next)
        k, s = k_next, s_next
        if not active(k):
            break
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


def sample(lib, start, k):
    """Build one complete fresh preparation with 2 repeats x 2 shocks x 9 arms."""
    b, i, key = start['batch'], start['rep'], start['warm_seed']
    j = start['j']
    warm = engine.Chain(lib, L, N, key, hot=bool(i % 2), T=PERIOD)
    src = beta(k)
    p = np.array([_loops(warm.step(src[:N], src[N:])) for _ in range(warmup(i))])
    row = dict(case=np.array([N, L, PERIOD, b, i, key]), j=np.array(j), warm_K=k,
               warm_beta=src, warm_plaq=p, settle_seeds=np.array(start['settle_seeds']),
               shock_seeds=np.array(start['shock_seeds']))
    hashes, launches = [_digest(warm)], []
    for r, rep in enumerate(REPEATS):
        parent = _copy(lib, warm, start['settle_seeds'][r], hashes, launches)
        k0, s0 = _segment(row, rep + '_settle', parent, k.copy(), k.copy(), j)
        np.testing.assert_array_equal(_digest(warm), hashes[0])
        if not active(k0):
            continue
        settled, readings = [_digest(parent)], []
        for kick in KICKS:
            k_sh, s_sh = shock(k0, s0, kick)
            for arm in ARMS:
                child = _copy(lib, parent, start['shock_seeds'][r], settled, readings)
                _run_arm(row, stem(rep, kick, arm), child, k_sh, s_sh, j, arm)
            np.testing.assert_array_equal(_digest(parent), settled[0])
        row[rep + '_shock_sha256'] = np.stack(settled)
        row[rep + '_shock_plaq'] = np.stack(readings)
    row.update(launch_sha256=np.stack(hashes), launch_plaq=np.stack(launches))
    return row


def _inspect_arm(row, rep, kick, arm, k_sh, s_sh, j, exits):
    """Verify causal decisions, shared first block, wall isolation, and state evolution."""
    base = stem(rep, kick, arm)
    pre, source, p, raw, post = (row[base + '_' + f] for f in
                                 ('pre', 'beta', 'plaq', 'proposal', 'post'))
    slow_in, slow_out = row[base + '_slow_in'], row[base + '_slow_out']
    indices, amounts, links = (row[base + '_' + f] for f in ('indices', 'amounts', 'links'))
    t = len(pre)
    assert 0 < t <= HORIZON
    assert pre.shape == source.shape == raw.shape == post.shape == slow_in.shape == slow_out.shape == (t, SIZE)
    assert p.shape == (t * BLOCK, SIZE) and active(pre)
    np.testing.assert_array_equal(pre, np.vstack((k_sh, post[:-1])))
    assert float(abs(source - (pre * weights(N)) @ A / COUNTS).max()) < 1e-10
    np.testing.assert_array_equal(links[0], row[rep + '_shock_sha256'][0])
    n_check = min(t, len(DENSE_TIMES))
    assert len(indices) == len(amounts) == len(links) == n_check

    # Every arm starts from identical post-shock k_sh and links, so block 0 must match sham bit-for-bit.
    sham_base = stem(rep, kick, 'sham')
    np.testing.assert_array_equal(p[:BLOCK], row[sham_base + '_plaq'][:BLOCK])

    ctrl = Controller(arm, k_sh, j)
    samples = p.reshape(t, BLOCK, SIZE)
    k_cur, s_cur = k_sh.copy(), s_sh.copy()
    total_dist = 0.0
    for d in range(t):
        if d in DENSE_TIMES:
            s_write, idx, fuel = ctrl.step(d, k_cur, s_cur)
            assert int(indices[d]) == idx
            np.testing.assert_allclose(amounts[d], fuel, atol=1e-16, rtol=0)
            np.testing.assert_array_equal(s_write, slow_in[d])
            np.testing.assert_array_equal(s_write[OUTSIDE], s_cur[OUTSIDE])
            total_dist += float(np.linalg.norm(s_write - s_cur))
            if idx != -1:
                _, iso_k, iso_s = _elastic(k_cur, s_cur, samples[d].mean(axis=0), j)
                np.testing.assert_array_equal(post[d, OUTSIDE], iso_k[OUTSIDE])
                np.testing.assert_array_equal(slow_out[d, OUTSIDE], iso_s[OUTSIDE])
        else:
            np.testing.assert_array_equal(s_cur, slow_in[d])
            s_write = s_cur
        raw_k, k_next, s_next = _elastic(k_cur, s_write, samples[d].mean(axis=0), j)
        np.testing.assert_array_equal(raw[d], raw_k)
        np.testing.assert_array_equal(post[d], k_next)
        np.testing.assert_array_equal(slow_out[d], s_next)
        k_cur, s_cur = k_next, s_next

    if not active(post[-1]):
        exits.append(base)
    else:
        assert t == HORIZON
        if arm == 'sham':
            assert abs(float(amounts.sum())) == 0.0 and total_dist == 0.0
        elif arm == 'dense_half':
            assert abs(float(amounts.sum()) - BUDGET / 2.0) < 1e-16
        elif arm == 'dense_distance':
            assert abs(total_dist - SPARSE_NOMINAL_DISTANCE) < 1e-14
            np.testing.assert_allclose(
                [np.linalg.norm(slow_in[d] - (s_sh if d == 0 else slow_out[d - 1]))
                 for d in DENSE_TIMES],
                DENSE_DIST_JUMPS, atol=1e-15, rtol=0)
        else:
            assert abs(float(amounts.sum()) - BUDGET) < 1e-15
    return t


def inspect_world(row, start, k):
    """Verify full trajectory integrity across both repeats, shocks, and all nine arms."""
    b, i, key = start['batch'], start['rep'], start['warm_seed']
    assert all(np.isfinite(v).all() for v in row.values())
    np.testing.assert_array_equal(row['case'], [N, L, PERIOD, b, i, key])
    for field in ('j', 'settle_seeds', 'shock_seeds'):
        np.testing.assert_array_equal(row[field], start[field])
    np.testing.assert_array_equal(row['warm_K'], k)
    np.testing.assert_allclose(row['warm_beta'], (k * weights(N)) @ A / COUNTS, atol=1e-10, rtol=0)
    assert row['warm_plaq'].shape == (warmup(i), SIZE)
    _check_copies(row, 'launch', len(REPEATS), row['warm_plaq'][-1])
    updates, forks, exits = 0, 0, []
    for rep in REPEATS:
        settle = rep + '_settle'
        updates += _check_segment(row, settle, k, k, exits)
        k0, s0 = row[settle + '_post'][-1], row[settle + '_slow'][-1]
        if not active(k0):
            continue
        _check_copies(row, rep + '_shock', len(KICKS) * len(ARMS), row[settle + '_plaq'][-1])
        for kick in KICKS:
            k_sh, s_sh = shock(k0, s0, kick)
            for arm in ARMS:
                updates += _inspect_arm(row, rep, kick, arm, k_sh, s_sh, float(row['j']), exits)
            forks += 1
    assert exits or updates == 2 * 16 + 4 * len(ARMS) * HORIZON
    return dict(**start, period=PERIOD, hot=bool(i % 2), warmup=warmup(i),
                launch_sha256=row['launch_sha256'][0].tobytes().hex(), updates=updates,
                sweeps=warmup(i) + BLOCK * updates, complete=not exits, exits=exits, forks=forks)
