"""CB-003H. Independent releases with every coupling free to evolve.

The plan is an ARMS-ordered list of dicts with arm, initial K and constant
wall load j. Each call to sample starts new links. Save its numeric arrays
with np.savez_compressed, then pass the eight reloaded dicts in replica order
to inspect_group. No gauge engine is needed for replay of the CLR updates.
"""
import numpy as np

import interacting_engine as engine
from interacting_clr import R
from load_paths import (A, BLOCK, BOX, BURN, COUNTS, DEG, L, N, REPS, SIZE, STEP, T,
                        TAIL, WALL, _advance)
from thickness import active, beta, weights

ARMS = ('left_minus', 'left_center', 'left_plus', 'right_minus', 'right_center',
        'right_plus', 'left_zero', 'right_zero')
SEEDS = tuple(tuple(89081000+100*index+i for i in range(REPS)) for index in range(len(ARMS)))
LIMIT = 112
CHECKPOINTS = (0, 1, 8, 16, 32, 64, LIMIT)


def _start(index, plan):
    assert tuple(r['arm'] for r in plan) == ARMS
    k, j = np.array(plan[index]['K'], dtype=float), float(plan[index]['j'])
    assert k.shape == (SIZE,) and active(k) and np.isfinite(j)
    return k, j


def sample(lib, index, i, plan):
    """Record K, beta and plaq per sweep, and pre, proposal and post per update."""
    k, j = _start(index, plan)
    seed = SEEDS[index][i]
    chain = engine.Chain(lib, L, N, seed, hot=bool(i%2), T=T)
    ks, betas, p, before, proposals, after = [], [], [], [], [], []
    for u in range(LIMIT):
        b = beta(k)
        for _ in range(BLOCK+(BURN if u == 0 else 0)):
            h, v, *_ = chain.step(b[:N], b[N:])
            ks.append(k)
            betas.append(b)
            p.append(np.r_[h.mean(axis=0), v.mean(axis=0)])
        before.append(k)
        raw, k = _advance(k, np.mean(p[-BLOCK:], axis=0), None, j)
        proposals.append(raw)
        after.append(k)
        if not active(k):
            break
    return dict(case=np.array([*BOX, index, i, seed]), j=np.array(j), K=np.array(ks),
                beta=np.array(betas), plaq=np.array(p), pre=np.array(before),
                proposal=np.array(proposals), post=np.array(after))


def _replay(index, i, row, initial, j):
    """Check sources and reconstruct all block proposals independently in parallel."""
    np.testing.assert_array_equal(row['case'], [*BOX, index, i, SEEDS[index][i]])
    np.testing.assert_array_equal(row['j'], j)
    assert all(np.isfinite(a).all() for a in row.values())
    pre, raw, post = (row[key] for key in ('pre', 'proposal', 'post'))
    t = len(post)
    assert 0 < t <= LIMIT and pre.shape == raw.shape == post.shape == (t, SIZE)
    assert row['K'].shape == row['beta'].shape == row['plaq'].shape == (BURN+BLOCK*t, SIZE)
    np.testing.assert_array_equal(pre, np.vstack((initial, post[:-1])))
    assert active(pre)
    repeats = np.full(t, BLOCK)
    repeats[0] += BURN
    np.testing.assert_array_equal(row['K'], np.repeat(pre, repeats, axis=0))
    source = (row['K']*weights(N)) @ A/COUNTS
    source_error = float(abs(row['beta']-source).max())
    assert source_error < 1e-10

    blocks = row['plaq'][BURN:].reshape(t, BLOCK, SIZE).mean(axis=1)
    alignment = np.maximum(blocks, 0.) @ A.T
    alignment[:, WALL] += j
    proposed = pre.copy()
    for _ in range(32):
        rate = alignment*R(proposed)-2*proposed/DEG
        proposed = np.maximum(proposed+STEP/32*rate, 0.)
        assert proposed.max() < 6.
    expected = np.where(proposed < .08, 0., proposed)
    dead = expected[:, :N] <= .08
    expected[:, N:][dead[:, :-1] | dead[:, 1:]] = 0.
    error = float(max(abs(proposed-raw).max(), abs(expected-post).max()))
    assert error < 1e-11

    # Only direct crossings count. Removing incident edges is a consequence.
    failed = np.flatnonzero(raw[-1] <= .08)
    lost = not active(post[-1])
    assert lost == bool(len(failed)) and (lost or t == LIMIT)
    alive = np.vstack((initial, post[:-1] if lost else post))
    means = {str(u): float(alive[u, WALL].mean()) if u < len(alive) else None
             for u in CHECKPOINTS}
    motion = abs(raw-pre)
    return dict(rep=i, seed=SEEDS[index][i], hot=bool(i%2), updates=t, lost=lost,
                wall_first=bool(lost and set(failed) <= set(WALL)),
                initial_crossings=failed.tolist(), proposal=raw[-1].tolist() if lost else None,
                clipped_blocks=int(np.any(blocks <= 0, axis=1).sum()),
                min_motion=float(motion.max(axis=0).min()),
                min_tail_motion=None if lost else float(motion[-TAIL:].max(axis=0).min()),
                wall_mean=means, tail_mean=None if lost else float(post[-TAIL:, WALL].mean()),
                max_error=error, source_error=source_error)


def inspect_group(index, rows, plan):
    """Return JSON-ready totals and histories. Update zero is the release state.

    wall_mean uses string checkpoint keys and is null from first loss onward.
    Only completers have a last-24 mean and minimum tail motion. Motion is the
    smallest across coordinates of each one's largest absolute raw step.
    """
    initial, j = _start(index, plan)
    assert len(rows) == REPS
    histories = [_replay(index, i, r, initial, j) for i, r in enumerate(rows)]
    updates = sum(h['updates'] for h in histories)
    return dict(arm=ARMS[index], j=j, updates=updates, sweeps=BURN*REPS+BLOCK*updates,
                losses=sum(h['lost'] for h in histories),
                wall_first=sum(h['wall_first'] for h in histories),
                clipped_blocks=sum(h['clipped_blocks'] for h in histories),
                max_error=max(h['max_error'] for h in histories),
                source_error=max(h['source_error'] for h in histories), histories=histories)
