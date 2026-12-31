"""CB-003N. Unfiltered full-block wall trajectories at two Euclidean periods.

Each repeat and kick gets its own release seed. Only the support pair
shares that seed. Rejection sampling can desynchronize the draws once
their couplings differ. Raw keys use {load}_{repeat}_{pushIndex}_{field}.
"""
from itertools import combinations

import numpy as np

import interacting_engine as engine
from interacting_clr import R
from load_paths import A, COUNTS, DEG, L, N, SIZE, STEP, WALL, _advance
from matched_paths import _digest, _launch, _loops
import reliable_paths as prior
from reliable_paths import BATCHES, REPS, warmup
from thickness import active, beta, weights

PERIODS, REPEATS, LOADS = (8,16), 4, ('on','off')
SHIFTS = (-.06,-.02,0.,.02,.06)
BLOCK, LIMIT = 16, 8


def seeds(period, batch, i):
    """T=8 repeats J's warmup. T=16 uses fresh full-size warm links."""
    t = PERIODS.index(period)
    assert 0 <= batch < BATCHES and 0 <= i < REPS
    key = prior.seeds(batch,i)[0] if t==0 else 89150000+1000*batch+100*i
    base = 89160000+10000*t+1000*batch+100*i
    return key, [[base+5*r+p for p in range(len(SHIFTS))] for r in range(REPEATS)]


def _pair(lib, warm, period, seed):
    # Deep-copy into the C-backed arrays. Keep at most one pair alongside warm.
    pair = [engine.Chain(lib,L,N,seed,hot=False,T=period) for _ in LOADS]
    for c in pair:
        for dst,src in zip(c._links,warm._links,strict=True):
            np.copyto(dst,src)
    for a,b in combinations([warm,*pair],2):
        assert not any(np.shares_memory(x,y) for x in a._links for y in b._links)
    return pair


def _path(chain, state, j):
    source, loops, before, proposals, after = [], [], [], [], []
    for _ in range(LIMIT):
        b = beta(state)
        before.append(state)
        source.append(b)
        samples = [_loops(chain.step(b[:N],b[N:])) for _ in range(BLOCK)]
        loops.extend(samples)
        raw, state = _advance(state,np.mean(samples,axis=0),None,j)
        proposals.append(raw)
        after.append(state)
        if not active(state):
            break
    return dict(pre=np.array(before), beta=np.array(source), plaq=np.array(loops),
                proposal=np.array(proposals), post=np.array(after))


def sample(lib, period, batch, i, k, j, expected_hash):
    """Fork both support settings from one warmup for each repeat and kick."""
    key, releases = seeds(period,batch,i)
    center = _launch(k,0.)
    warm = engine.Chain(lib,L,N,key,hot=bool(i%2),T=period)
    b = beta(center)
    p = np.array([_loops(warm.step(b[:N],b[N:])) for _ in range(warmup(i))])
    hashes, launch = [_digest(warm)], []
    if period==8:
        assert hashes[0].tobytes().hex()==expected_hash
    row = dict(case=np.array([N,L,period,batch,i,key]), j=np.array(j), warm_K=center,
               warm_beta=b, warm_plaq=p, release_seeds=np.array(releases))
    for r,group in enumerate(releases):
        for a,(shift,seed) in enumerate(zip(SHIFTS,group,strict=True)):
            pair = _pair(lib,warm,period,seed)
            for load,c in zip(LOADS,pair,strict=True):
                hashes.append(_digest(c))
                launch.append(_loops(c.measure()))
                assert (hashes[-1]==hashes[0]).all() and (launch[-1]==p[-1]).all()
                path = _path(c,_launch(center,shift),j if load=='on' else 0.)
                row.update({f'{load}_{r}_{a}_{f}':v for f,v in path.items()})
    row.update(launch_sha256=np.stack(hashes),launch_plaq=np.stack(launch))
    return row


def _inspect(row, load, r, a, k, j):
    """Reconstruct the short horizon, retaining the first exit in the raw file."""
    pre, source, p, raw, post = (row[f'{load}_{r}_{a}_{f}'] for f in
                                  ('pre','beta','plaq','proposal','post'))
    t = len(pre)
    assert 0 < t <= LIMIT and pre.shape == raw.shape == post.shape == source.shape == (t,SIZE)
    assert p.shape == (t*BLOCK,SIZE) and active(pre)
    initial = _launch(k,SHIFTS[a])
    np.testing.assert_array_equal(pre,np.vstack((initial,post[:-1])))
    source_error = float(abs(source-(pre*weights(N)) @ A/COUNTS).max())
    assert source_error < 1e-10
    blocks = p.reshape(t,BLOCK,SIZE).mean(axis=1)
    c = np.maximum(blocks,0.) @ A.T
    c[:,WALL] += j
    first = (c[0]*R(initial)-2*initial/DEG)[WALL]
    proposed = pre.copy()
    for _ in range(32):
        rate = c*R(proposed)-2*proposed/DEG
        proposed = np.maximum(proposed+STEP/32*rate,0.)
        assert proposed.max() < 6.
    expected = np.where(proposed < .08,0.,proposed)
    dead = expected[:,:N] <= .08
    expected[:,N:][dead[:,:-1] | dead[:,1:]] = 0.
    error = float(max(abs(proposed-raw).max(),abs(expected-post).max()))
    assert error < 1e-11
    failed = np.flatnonzero(raw[-1] <= .08)
    lost = not active(post[-1])
    assert lost == bool(len(failed)) and (lost or t == LIMIT)
    walls = (pre if lost else np.vstack((pre,post[-1])))[:,WALL]
    return dict(arm=a, shift=SHIFTS[a], initial_rate=float(first.mean()), updates=t,
                lost=lost, initial_crossings=failed.tolist(),
                wall_first=bool(lost and set(failed) <= set(WALL)),
                wall_mean=walls.mean(axis=1).tolist(), walls=walls.tolist(),
                clipped_blocks=int(np.any(blocks <= 0,axis=1).sum()),
                min_motion=float(abs(raw-pre).max(axis=0).min()),
                max_error=error, source_error=source_error)


def inspect_world(row, period, batch, i, k, j, expected_hash):
    key, releases = seeds(period,batch,i)
    assert all(np.isfinite(v).all() for v in row.values())
    np.testing.assert_array_equal(row['case'],[N,L,period,batch,i,key])
    np.testing.assert_array_equal(row['release_seeds'],releases)
    np.testing.assert_array_equal(row['j'],j)
    np.testing.assert_array_equal(row['warm_K'],k)
    np.testing.assert_allclose(row['warm_beta'],(k*weights(N)) @ A/COUNTS,atol=1e-10,rtol=0)
    hashes, p = row['launch_sha256'], row['warm_plaq']
    count = len(LOADS)*REPEATS*len(SHIFTS)
    assert hashes.shape==(count+1,32) and (hashes==hashes[0]).all()
    digest = hashes[0].tobytes().hex()
    if period==8:
        assert digest==expected_hash
    assert p.shape==(warmup(i),SIZE) and row['launch_plaq'].shape==(count,SIZE)
    assert (row['launch_plaq']==p[-1]).all()
    alignment = float((A @ np.maximum(p[-1],0.))[WALL].mean())
    schedules, sweeps, rates = [], warmup(i), {}
    for load in LOADS:
        applied = j if load=='on' else 0.
        for r in range(REPEATS):
            arms = [_inspect(row,load,r,a,k,applied) for a in range(len(SHIFTS))]
            rates[load,r] = np.array([a['initial_rate'] for a in arms])
            schedules.append(dict(name=load,repeat=r,j=applied,block=BLOCK,arms=arms))
            sweeps += BLOCK*sum(a['updates'] for a in arms)
    # J enters the coupling drift, not the gauge law at the common start.
    direct = j*R(k[WALL[0]]+np.array(SHIFTS))
    error = 0.
    for r in range(REPEATS):
        for a in range(len(SHIFTS)):
            np.testing.assert_array_equal(row[f'on_{r}_{a}_plaq'][:BLOCK],
                                          row[f'off_{r}_{a}_plaq'][:BLOCK])
        error = max(error,float(abs(rates['on',r]-rates['off',r]-direct).max()))
    assert error < 1e-12
    return dict(period=period,batch=batch,rep=i,hot=bool(i%2),warmup=warmup(i),
                warm_seed=key,release_seeds=releases,launch_sha256=digest,alignment=alignment,
                sweeps=sweeps,schedules=schedules,max_rate_error=error)
