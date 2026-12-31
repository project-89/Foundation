"""CB-003P. Matched full-average and elastic releases at T=16.

Only the two treatments of a given repeat and kick share a release key.
Their first gauge block is identical. Feedback and rejection sampling
can separate later blocks. Launch records are repeat, arm, then mode.
"""
from itertools import product

import numpy as np

import size_paths as prior
from corridor_paths import _pair
from filter_paths import (A, ARMS, BLOCK, COUNTS, L, LIMIT, N, PUSH, REPEATS, SIZE,
                          STEP, WALL, _inspect, _launch, _loops, _path, beta, engine,
                          warmup, weights)
from matched_paths import _digest

PERIOD = 16
MODES = ('full','elastic')


def seeds(batch, i):
    key = prior.seeds(PERIOD,batch,i)[0]
    base = 89200000+1000*batch+10*i
    return key, [[base+3*r+a for a in range(len(ARMS))] for r in range(len(REPEATS))]


def sample(lib, batch, i, k, j, expected_hash):
    key, releases = seeds(batch,i)
    center = _launch(k,0.)
    warm = engine.Chain(lib,L,N,key,hot=bool(i%2),T=PERIOD)
    b = beta(center)
    p = np.array([_loops(warm.step(b[:N],b[N:])) for _ in range(warmup(i))])
    hashes, launch = [_digest(warm)], []
    assert hashes[0].tobytes().hex()==expected_hash
    row = dict(case=np.array([N,L,PERIOD,batch,i,key]), j=np.array(j), warm_K=center,
               warm_beta=b, warm_plaq=p, release_seeds=np.array(releases))
    for rep,group in zip(REPEATS,releases,strict=True):
        for a,(arm,seed) in enumerate(zip(ARMS,group,strict=True)):
            copies = _pair(lib,warm,PERIOD,seed)
            for mode,c in zip(MODES,copies,strict=True):
                hashes.append(_digest(c))
                launch.append(_loops(c.measure()))
                assert (hashes[-1]==hashes[0]).all() and (launch[-1]==p[-1]).all()
                path = _path(c,_launch(center,(a-1)*PUSH),j,mode,None)
                row.update({f'{mode}_{rep}_{arm}_{field}':v for field,v in path.items()})
    row.update(launch_sha256=np.stack(hashes),launch_plaq=np.stack(launch))
    return row


def inspect_world(row, batch, i, k, j, expected_hash):
    key, releases = seeds(batch,i)
    assert all(np.isfinite(v).all() for v in row.values())
    np.testing.assert_array_equal(row['case'],[N,L,PERIOD,batch,i,key])
    np.testing.assert_array_equal(row['release_seeds'],releases)
    np.testing.assert_array_equal(row['j'],j)
    np.testing.assert_array_equal(row['warm_K'],k)
    np.testing.assert_allclose(row['warm_beta'],(k*weights(N)) @ A/COUNTS,atol=1e-10,rtol=0)
    count = len(MODES)*len(ARMS)*len(REPEATS)
    hashes, p = row['launch_sha256'],row['warm_plaq']
    assert hashes.shape==(count+1,32) and (hashes==hashes[0]).all()
    digest = hashes[0].tobytes().hex()
    assert digest==expected_hash
    assert p.shape==(warmup(i),SIZE) and row['launch_plaq'].shape==(count,SIZE)
    assert (row['launch_plaq']==p[-1]).all()
    alignment = float((A @ np.maximum(p[-1],0.))[WALL].mean())
    for rep,arm in product(REPEATS,ARMS):
        np.testing.assert_array_equal(row[f'full_{rep}_{arm}_plaq'][:BLOCK],
                                      row[f'elastic_{rep}_{arm}_plaq'][:BLOCK])
    schedules, sweeps = [], warmup(i)
    for mode,rep in product(MODES,REPEATS):
        arms = [_inspect(row,mode,rep,arm,_launch(k,(a-1)*PUSH),j,None)
                for a,arm in enumerate(ARMS)]
        schedules.append(dict(name=mode,repeat=rep,j=j,block=BLOCK,arms=arms))
        sweeps += BLOCK*sum(a['updates'] for a in arms)
    return dict(period=PERIOD,batch=batch,rep=i,hot=bool(i%2),warmup=warmup(i),
                warm_seed=key,release_seeds=releases,launch_sha256=digest,alignment=alignment,
                sweeps=sweeps,schedules=schedules)
