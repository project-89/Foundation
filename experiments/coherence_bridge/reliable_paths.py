"""CB-003J. Paired schedules on a single warmed microscopic state.

One archive holds an entire world. The two schedules share the warm state
only. A shared seed inside a triplet synchronizes the initial generators,
but rejection can change how many random draws each copy consumes.
"""
from itertools import combinations

import numpy as np

import interacting_engine as engine
from interacting_clr import R
from load_paths import A, BOX, COUNTS, DEG, L, N, SIZE, STEP, T, WALL, _advance
from matched_paths import ARMS, _digest, _launch, _loops
from thickness import active, beta, weights

BATCHES, REPS, BLOCKS, LIMIT, PUSH = 4, 8, (4, 16), 32, .02


def seeds(batch, i):
    """One warm stream plus either one or three new streams per schedule."""
    assert 0 <= batch < BATCHES and 0 <= i < REPS
    warm = 89110000+1000*batch+10*i
    releases = [[warm+1+3*s+(0 if i < 4 else a) for a in range(3)]
                for s in range(len(BLOCKS))]
    return warm, releases


def warmup(i):
    return 128 if (i//2)%2 == 0 else 384


def _fork(lib, warm, releases):
    copies = []
    for seed in (seed for group in releases for seed in group):
        chain = engine.Chain(lib, L, N, seed, hot=False, T=T)
        # Copy into the arrays whose storage the C slab already points to.
        for dst, src in zip(chain._links, warm._links, strict=True):
            np.copyto(dst, src)
        copies.append(chain)
    for a, b in combinations([warm, *copies], 2):
        assert not any(np.shares_memory(x,y) for x in a._links for y in b._links)
    hashes = np.stack([_digest(c) for c in [warm, *copies]])
    assert (hashes == hashes[0]).all()
    return copies, hashes


def _path(chain, state, j, block):
    source, loops, before, proposals, after = [], [], [], [], []
    for _ in range(LIMIT):
        b = beta(state)
        source.append(b)
        before.append(state)
        samples = [_loops(chain.step(b[:N], b[N:])) for _ in range(block)]
        loops.extend(samples)
        raw, state = _advance(state, np.mean(samples, axis=0), None, j)
        proposals.append(raw)
        after.append(state)
        if not active(state):
            break
    return dict(beta=np.array(source), plaq=np.array(loops), pre=np.array(before),
                proposal=np.array(proposals), post=np.array(after))


def sample(lib, batch, i, k, j):
    """Warm one fixed baseline, then evolve all couplings of each copy."""
    key, releases = seeds(batch,i)
    center = _launch(k,0.)
    warm = engine.Chain(lib, L, N, key, hot=bool(i%2), T=T)
    b = beta(center)
    p = np.array([_loops(warm.step(b[:N], b[N:])) for _ in range(warmup(i))])
    copies, hashes = _fork(lib,warm,releases)
    launch = np.stack([_loops(c.measure()) for c in copies])
    assert (launch == p[-1]).all()
    row = dict(case=np.array([*BOX,batch,i,key]), j=np.array(j), warm_K=center,
               warm_beta=b, warm_plaq=p, launch_sha256=hashes, launch_plaq=launch,
               release_seeds=np.array(releases))
    for s,block in enumerate(BLOCKS):
        for a,arm in enumerate(ARMS):
            state = _launch(center,(a-1)*PUSH)
            path = _path(copies[3*s+a],state,j,block)
            row.update({f'b{block}_{arm}_{f}':v for f,v in path.items()})
    return row


def _inspect(row, block, arm, initial, j):
    """Reconstruct source, Euler trajectory and disconnection from raw loops."""
    pre, source, p, raw, post = (row[f'b{block}_{arm}_{f}'] for f in
                                  ('pre','beta','plaq','proposal','post'))
    t = len(pre)
    assert 0 < t <= LIMIT and pre.shape == raw.shape == post.shape == source.shape == (t,SIZE)
    assert p.shape == (t*block,SIZE) and active(pre)
    np.testing.assert_array_equal(pre,np.vstack((initial,post[:-1])))
    source_error = float(abs(source-(pre*weights(N)) @ A/COUNTS).max())
    assert source_error < 1e-10
    blocks = p.reshape(t,block,SIZE).mean(axis=1)
    c = np.maximum(blocks,0.) @ A.T
    c[:,WALL] += j
    proposed = pre.copy()
    for _ in range(32):
        rate = c*R(proposed)-2*proposed/DEG
        proposed = np.maximum(proposed+STEP/32*rate,0.)
        assert proposed.max() < 6.
    expected = np.where(proposed < .08,0.,proposed)
    dead = expected[:,:N] <= .08
    expected[:,N:][dead[:,:-1] | dead[:,1:]] = 0.
    error = float(max(abs(proposed-raw).max(), abs(expected-post).max()))
    assert error < 1e-11
    failed = np.flatnonzero(raw[-1] <= .08)
    lost = not active(post[-1])
    assert lost == bool(len(failed)) and (lost or t == LIMIT)
    # Keep the failed step in the raw file. The last reported observation
    # for this copy is the last intact state, even for a loss at LIMIT.
    walls = (pre if lost else np.vstack((pre,post[-1])))[:,WALL]
    return dict(arm=arm, updates=t, lost=lost, initial_crossings=failed.tolist(),
                wall_first=bool(lost and set(failed) <= set(WALL)),
                wall_mean=walls.mean(axis=1).tolist(), walls=walls.tolist(),
                clipped_blocks=int(np.any(blocks <= 0,axis=1).sum()),
                min_motion=float(abs(raw-pre).max(axis=0).min()),
                max_error=error, source_error=source_error)


def inspect_world(row, batch, i, k, j):
    """Recompute both schedules in BLOCKS order, including partial trajectories."""
    key, releases = seeds(batch,i)
    assert all(np.isfinite(v).all() for v in row.values())
    np.testing.assert_array_equal(row['case'],[*BOX,batch,i,key])
    np.testing.assert_array_equal(row['release_seeds'],releases)
    np.testing.assert_array_equal(row['j'],j)
    np.testing.assert_array_equal(row['warm_K'],k)
    np.testing.assert_allclose(row['warm_beta'],(k*weights(N)) @ A/COUNTS,atol=1e-10,rtol=0)
    hashes, p = row['launch_sha256'], row['warm_plaq']
    assert hashes.shape == (7,32) and (hashes == hashes[0]).all()
    assert p.shape == (warmup(i),SIZE) and row['launch_plaq'].shape == (6,SIZE)
    assert (row['launch_plaq'] == p[-1]).all()
    schedules, sweeps = [],warmup(i)
    for block in BLOCKS:
        arms = [_inspect(row,block,arm,_launch(k,shift),j)
                for arm,shift in zip(ARMS,(-PUSH,0.,PUSH),strict=True)]
        schedules.append(dict(block=block,arms=arms))
        sweeps += block*sum(a['updates'] for a in arms)
    return dict(batch=batch, rep=i, hot=bool(i%2), warmup=warmup(i), shared=i<4,
                warm_seed=key, release_seeds=releases, launch_sha256=hashes[0].tobytes().hex(),
                sweeps=sweeps, schedules=schedules)
