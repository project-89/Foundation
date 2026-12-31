"""CB-003L. Equal-work feedback from the same microscopic launch.

NPZ keys {mode}_{repeat}_{arm}_{field} hold pre, beta, plaq (every sweep),
proposal and post. Thin also stores mask (one-based positions per block).
Elastic also stores slow (auxiliary profile at launch and after every block).
The launch fields and seed matrices are shared across the archive.
"""
from itertools import product

import numpy as np

import interacting_engine as engine
from interacting_clr import R
from load_paths import A, BOX, COUNTS, DEG, L, N, SIZE, STEP, T, WALL, _advance
from matched_paths import ARMS, _launch, _loops
import reliable_paths as prior
from reliable_paths import BATCHES, LIMIT, PUSH, REPS, warmup
from thickness import active, beta, weights

MODES = ('thin', 'full', 'elastic')
REPEATS = ('A', 'B')
SCHEDULES = tuple(product(MODES, REPEATS))
BLOCK = 16


def seeds(batch, i):
    """A prior warm seed, then 18 new chain seeds and 6 new PCG64 seeds."""
    key = prior.seeds(batch,i)[0]
    base = 89130000+1000*batch+32*i
    groups = [[base+3*s+a for a in range(3)] for s in range(8)]
    return key, groups[:6], groups[6:]


def _masks(seed):
    rng = np.random.Generator(np.random.PCG64(seed))
    i = rng.integers(1,5,size=LIMIT)
    return np.stack([i,9-i,8+i,17-i],axis=1)


def _elastic(k, slow, p, j):
    """Simultaneous Euler exchange with no imposed center or fixed reference."""
    c = A @ np.maximum(p,0.)
    c[WALL] += j
    for _ in range(32):
        delta = k-slow
        rate = c*R(k)-2*k/DEG-delta
        k, slow = np.maximum(k+STEP/32*rate,0.), slow+STEP/32*delta
    post = np.where(k < .08,0.,k)
    post[N:][(post[:N-1] <= .08) | (post[1:N] <= .08)] = 0.
    return k, post, slow


def _path(chain, state, j, mode, mask_seed):
    masks = _masks(mask_seed) if mode=='thin' else None
    slow = [state.copy()] if mode=='elastic' else None
    source, loops, before, proposals, after = [], [], [], [], []
    for u in range(LIMIT):
        b = beta(state)
        source.append(b)
        before.append(state)
        samples = np.array([_loops(chain.step(b[:N],b[N:])) for _ in range(BLOCK)])
        loops.append(samples)
        mean = (samples if masks is None else samples[masks[u]-1]).mean(axis=0)
        if slow is None:
            raw, state = _advance(state,mean,None,j)
        else:
            raw, state, nxt = _elastic(state,slow[-1],mean,j)
            slow.append(nxt)
        proposals.append(raw)
        after.append(state)
        if not active(state):
            break
    path = dict(beta=np.array(source), plaq=np.concatenate(loops), pre=np.array(before),
                proposal=np.array(proposals), post=np.array(after))
    if masks is not None:
        path['mask'] = masks[:len(before)]
    if slow is not None:
        path['slow'] = np.array(slow)
    return path


def sample(lib, batch, i, k, j, expected_hash):
    """Rebuild the warm baseline once, then evolve every launched coordinate."""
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
            seed = masks[s][a] if mode=='thin' else None
            path = _path(copies[3*s+a],state,j,mode,seed)
            row.update({f'{mode}_{rep}_{arm}_{field}':v for field,v in path.items()})
    return row


def _inspect(row, mode, rep, arm, initial, j, mask_seed):
    """Recover all proposals and slow-state transfers from the raw sweep rows."""
    prefix = f'{mode}_{rep}_{arm}_'
    pre, source, p, raw, post = (row[prefix+f] for f in
                                  ('pre','beta','plaq','proposal','post'))
    t = len(pre)
    assert 0 < t <= LIMIT and pre.shape == raw.shape == post.shape == source.shape == (t,SIZE)
    assert p.shape == (t*BLOCK,SIZE) and active(pre)
    np.testing.assert_array_equal(pre,np.vstack((initial,post[:-1])))
    source_error = float(abs(source-(pre*weights(N)) @ A/COUNTS).max())
    assert source_error < 1e-10
    samples = p.reshape(t,BLOCK,SIZE)
    if mode=='thin':
        choices = np.array([[1,8,9,16],[2,7,10,15],[3,6,11,14],[4,5,12,13]])
        rng = np.random.Generator(np.random.PCG64(mask_seed))
        selected = choices[rng.integers(4,size=t)]
        np.testing.assert_array_equal(row[prefix+'mask'],selected)
        samples = samples[np.arange(t)[:,None],selected-1]
    blocks = samples.mean(axis=1)
    c = np.maximum(blocks,0.) @ A.T
    c[:,WALL] += j
    proposed = pre.copy()
    if mode=='elastic':
        slow = row[prefix+'slow']
        assert slow.shape==(t+1,SIZE)
        np.testing.assert_array_equal(slow[0],initial)
        aux = slow[:-1].copy()
    dt = STEP/32
    for _ in range(32):
        rate = c*R(proposed)-2*proposed/DEG
        if mode=='elastic':
            rate += aux-proposed
            aux = (1-dt)*aux+dt*proposed
        proposed = np.maximum(proposed+dt*rate,0.)
        assert proposed.max() < 6.
    expected = np.where(proposed < .08,0.,proposed)
    dead = expected[:,:N] <= .08
    expected[:,N:][dead[:,:-1] | dead[:,1:]] = 0.
    error = float(max(abs(proposed-raw).max(),abs(expected-post).max()))
    if mode=='elastic':
        error = max(error,float(abs(aux-slow[1:]).max()))
    assert error < 1e-11
    failed = np.flatnonzero(raw[-1] <= .08)
    lost = not active(post[-1])
    assert lost == bool(len(failed)) and (lost or t == LIMIT)
    walls = (pre if lost else np.vstack((pre,post[-1])))[:,WALL]
    return dict(arm=arm, updates=t, lost=lost, initial_crossings=failed.tolist(),
                wall_first=bool(lost and set(failed) <= set(WALL)),
                wall_mean=walls.mean(axis=1).tolist(), walls=walls.tolist(),
                clipped_blocks=int(np.any(blocks <= 0,axis=1).sum()),
                min_motion=float(abs(raw-pre).max(axis=0).min()),
                max_error=error, source_error=source_error)


def inspect_world(row, batch, i, k, j, expected_hash):
    """Check warm and launch equality, then replay isolated branches."""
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
    for s,(mode,rep) in enumerate(SCHEDULES):
        arms = [_inspect(row,mode,rep,arm,_launch(k,(a-1)*PUSH),j,
                         masks[s][a] if mode=='thin' else None)
                for a,arm in enumerate(ARMS)]
        schedules.append(dict(name=mode,repeat=rep,block=BLOCK,arms=arms))
        sweeps += BLOCK*sum(a['updates'] for a in arms)
    return dict(batch=batch, rep=i, hot=bool(i%2), warmup=warmup(i), warm_seed=key,
                release_seeds=releases, mask_seeds=masks, launch_sha256=digest,
                alignment=alignment, sweeps=sweeps, schedules=schedules)
