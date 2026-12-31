"""CB-003M. Full and single-sweep drives with a persistent first-order rate filter.

Each {mode}_{repeat}_{arm}_ prefix holds the same arrays as CB-003L.
Filtered paths also store velocity at launch and after each block, plus
the count of positivity corrections per block. Only thin_filter has masks,
one uniform one-based position shared by all coordinates in each block.
"""
from itertools import product

import numpy as np

import average_paths as control
from average_paths import (A, ARMS, BATCHES, BLOCK, BOX, COUNTS, DEG, L, LIMIT, N,
                           PUSH, R, REPEATS, REPS, SIZE, STEP, T, WALL, _launch,
                           _loops, active, beta, engine, prior, warmup, weights)

MODES = ('full', 'elastic', 'thin_filter', 'full_filter')
SCHEDULES = tuple(product(MODES, REPEATS))


def seeds(batch, i):
    """Reuse the warm start only. Separate 24 chain seeds and 6 mask seeds."""
    key = prior.seeds(batch,i)[0]
    base = 89140000+1000*batch+32*i
    groups = [[base+3*s+a for a in range(3)] for s in range(10)]
    return key, groups[:8], groups[8:]


def _masks(seed):
    rng = np.random.Generator(np.random.PCG64(seed))
    return rng.integers(1,BLOCK+1,size=(LIMIT,1))


def _filtered(k, velocity, p, j):
    c = A @ np.maximum(p,0.)
    c[WALL] += j
    corrections = 0
    for _ in range(32):
        force = c*R(k)-2*k/DEG
        velocity = (127*velocity+force)/128
        step = k+STEP/32*velocity
        corrections += np.count_nonzero(step<0.)
        k = np.maximum(step,0.)
    post = np.where(k < .08,0.,k)
    post[N:][(post[:N-1] <= .08) | (post[1:N] <= .08)] = 0.
    return k, post, velocity, corrections


def _path(chain, state, j, mode, mask_seed):
    if mode in ('full','elastic'):
        return control._path(chain,state,j,mode,None)
    assert mode in ('thin_filter','full_filter')
    masks = _masks(mask_seed) if mode=='thin_filter' else None
    velocity, corrections = [np.zeros_like(state)], []
    source, loops, before, proposals, after = [], [], [], [], []
    for u in range(LIMIT):
        b = beta(state)
        source.append(b)
        before.append(state)
        samples = np.array([_loops(chain.step(b[:N],b[N:])) for _ in range(BLOCK)])
        loops.append(samples)
        mean = (samples if masks is None else samples[masks[u]-1]).mean(axis=0)
        raw, state, nxt, clipped = _filtered(state,velocity[-1],mean,j)
        proposals.append(raw)
        after.append(state)
        velocity.append(nxt)
        corrections.append(clipped)
        if not active(state):
            break
    path = dict(beta=np.array(source), plaq=np.concatenate(loops), pre=np.array(before),
                proposal=np.array(proposals), post=np.array(after),
                velocity=np.array(velocity), corrections=np.array(corrections))
    if masks is not None:
        path['mask'] = masks[:len(before)]
    return path


def sample(lib, batch, i, k, j, expected_hash):
    key, releases, masks = seeds(batch,i)
    center = _launch(k,0.)
    warm = engine.Chain(lib,L,N,key,hot=bool(i%2),T=T)
    b = beta(center)
    p = np.array([_loops(warm.step(b[:N],b[N:])) for _ in range(warmup(i))])
    copies, hashes = prior._fork(lib,warm,releases)
    assert hashes[0].tobytes().hex() == expected_hash
    launch = np.stack([_loops(c.measure()) for c in copies])
    assert (launch == p[-1]).all()
    row = dict(case=np.array([*BOX,batch,i,key]), j=np.array(j), warm_K=center,
               warm_beta=b, warm_plaq=p, launch_sha256=hashes, launch_plaq=launch,
               release_seeds=np.array(releases), mask_seeds=np.array(masks))
    for s,(mode,rep) in enumerate(SCHEDULES):
        for a,arm in enumerate(ARMS):
            state = _launch(center,(a-1)*PUSH)
            seed = masks[REPEATS.index(rep)][a] if mode=='thin_filter' else None
            path = _path(copies[3*s+a],state,j,mode,seed)
            row.update({f'{mode}_{rep}_{arm}_{field}':v for field,v in path.items()})
    return row


def _inspect(row, mode, rep, arm, initial, j, mask_seed):
    if mode in ('full','elastic'):
        a = control._inspect(row,mode,rep,arm,initial,j,None)
        return dict(a,positivity_corrections=0)
    prefix = f'{mode}_{rep}_{arm}_'
    pre, source, p, raw, post, speed = (row[prefix+f] for f in
                                         ('pre','beta','plaq','proposal','post','velocity'))
    t = len(pre)
    assert 0 < t <= LIMIT and pre.shape == raw.shape == post.shape == source.shape == (t,SIZE)
    assert p.shape == (t*BLOCK,SIZE) and active(pre)
    assert speed.shape == (t+1,SIZE) and not speed[0].any()
    np.testing.assert_array_equal(pre,np.vstack((initial,post[:-1])))
    source_error = float(abs(source-(pre*weights(N)) @ A/COUNTS).max())
    assert source_error < 1e-10
    samples = p.reshape(t,BLOCK,SIZE)
    if mode=='thin_filter':
        rng = np.random.Generator(np.random.PCG64(mask_seed))
        selected = 1+rng.integers(BLOCK,size=t)[:,None]
        np.testing.assert_array_equal(row[prefix+'mask'],selected)
        samples = samples[np.arange(t)[:,None],selected-1]
    blocks = samples.mean(axis=1)
    c = np.maximum(blocks,0.) @ A.T
    c[:,WALL] += j
    # Reconstruct every block from its own recorded input state. The outgoing
    # velocity must match the next block's input, including at a first exit.
    proposed, moving = pre.copy(), speed[:-1].copy()
    corrections = np.zeros(t,dtype=int)
    for _ in range(32):
        moving += (c*R(proposed)-2*proposed/DEG-moving)/128
        proposed += STEP/32*moving
        corrections += np.count_nonzero(proposed<0.,axis=1)
        np.maximum(proposed,0.,out=proposed)
        assert proposed.max() < 6.
    np.testing.assert_array_equal(row[prefix+'corrections'],corrections)
    expected = np.where(proposed < .08,0.,proposed)
    dead = expected[:,:N] <= .08
    expected[:,N:][dead[:,:-1] | dead[:,1:]] = 0.
    error = float(max(abs(proposed-raw).max(),abs(expected-post).max(),
                      abs(moving-speed[1:]).max()))
    assert error < 1e-11
    failed = np.flatnonzero(raw[-1] <= .08)
    lost = not active(post[-1])
    assert lost == bool(len(failed)) and (lost or t == LIMIT)
    walls = (pre if lost else np.vstack((pre,post[-1])))[:,WALL]
    return dict(arm=arm, updates=t, lost=lost, initial_crossings=failed.tolist(),
                wall_first=bool(lost and set(failed) <= set(WALL)),
                wall_mean=walls.mean(axis=1).tolist(), walls=walls.tolist(),
                clipped_blocks=int(np.any(blocks <= 0,axis=1).sum()),
                positivity_corrections=int(corrections.sum()),
                min_motion=float(abs(raw-pre).max(axis=0).min()),
                max_error=error, source_error=source_error)


def inspect_world(row, batch, i, k, j, expected_hash):
    key, releases, masks = seeds(batch,i)
    assert all(np.isfinite(v).all() for v in row.values())
    np.testing.assert_array_equal(row['case'],[*BOX,batch,i,key])
    np.testing.assert_array_equal(row['release_seeds'],releases)
    np.testing.assert_array_equal(row['mask_seeds'],masks)
    np.testing.assert_array_equal(row['j'],j)
    np.testing.assert_array_equal(row['warm_K'],k)
    np.testing.assert_allclose(row['warm_beta'],(k*weights(N)) @ A/COUNTS,atol=1e-10,rtol=0)
    count = 3*len(releases)
    hashes, p = row['launch_sha256'], row['warm_plaq']
    assert hashes.shape == (count+1,32) and (hashes == hashes[0]).all()
    digest = hashes[0].tobytes().hex()
    assert digest == expected_hash
    assert p.shape == (warmup(i),SIZE) and row['launch_plaq'].shape == (count,SIZE)
    assert (row['launch_plaq'] == p[-1]).all()
    alignment = float((A @ np.maximum(p[-1],0.))[WALL].mean())
    schedules, sweeps = [], warmup(i)
    for mode,rep in SCHEDULES:
        arms = [_inspect(row,mode,rep,arm,_launch(k,(a-1)*PUSH),j,
                         masks[REPEATS.index(rep)][a] if mode=='thin_filter' else None)
                for a,arm in enumerate(ARMS)]
        schedules.append(dict(name=mode,repeat=rep,block=BLOCK,arms=arms))
        sweeps += BLOCK*sum(a['updates'] for a in arms)
    return dict(batch=batch, rep=i, hot=bool(i%2), warmup=warmup(i), warm_seed=key,
                release_seeds=releases, mask_seeds=masks, launch_sha256=digest,
                alignment=alignment, sweeps=sweeps, schedules=schedules)
