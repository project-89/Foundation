"""CB-003R. Fork one elastic trajectory per repeat and kick at update 16.

Keys {repeat}_{kick}_{part}_{field} record the prefix once and each
continuation separately. Branches share the links and fresh RNG seed
of their fork only. Rejection can desynchronize later gauge draws.
"""
from itertools import product

import numpy as np

import interacting_engine as engine
from average_paths import (A, BLOCK, COUNTS, L, N, PUSH, REPEATS, SIZE, WALL,
                           _elastic, _launch, _loops, active, beta, warmup, weights)
from exchange_paths import PERIOD
from interior_design import TREATMENTS, write
from matched_paths import _digest
from moving_study import design as previous_design

KICKS = ('minus','plus')
STEPS = 16
OUTSIDE = [*WALL,*range(N,SIZE)]


def stem(rep, kick, part):
    return f'{rep}_{kick}_{part}'


def design():
    """Reuse the four loads and preparation strata only."""
    starts, keys, previous = [], [], []
    for old in previous_design():
        b,i = old['batch'],old['rep']
        previous.extend([old['warm_seed'],*old['release_seeds'][0],*old['release_seeds'][1]])
        base = 89400000+1000*b+10*i
        prefix = [[base+1+2*r+a for a in range(2)] for r in range(2)]
        tail = [[base+5+2*r+a for a in range(2)] for r in range(2)]
        keys.extend([base,*prefix[0],*prefix[1],*tail[0],*tail[1]])
        starts.append(dict(batch=b,rep=i,j=old['j'],warm_seed=base,
                           prefix_seeds=prefix,tail_seeds=tail))
    assert len(keys)==len(set(keys))==288 and set(keys).isdisjoint(previous)
    return starts


def _copy(lib, parent, seed, hashes, launches):
    """Keep the child's allocated C buffers and generator. Copy only the links."""
    child = engine.Chain(lib,L,N,seed,hot=False,T=PERIOD)
    for dst,src in zip(child._links,parent._links,strict=True):
        assert not np.shares_memory(dst,src)
        np.copyto(dst,src)
    hashes.append(_digest(child))
    launches.append(_loops(child.measure()))
    np.testing.assert_array_equal(hashes[-1],hashes[0])
    return child


def _segment(row, name, chain, k, s, j):
    pre, source, loops, proposals, post, slow = [], [], [], [], [], [s]
    for _ in range(STEPS):
        b = beta(k)
        source.append(b)
        pre.append(k)
        samples = np.array([_loops(chain.step(b[:N],b[N:])) for _ in range(BLOCK)])
        loops.append(samples)
        raw,k,s = _elastic(k,s,samples.mean(axis=0),j)
        proposals.append(raw)
        post.append(k)
        slow.append(s)
        if not active(k):
            break
    arrays = dict(pre=np.array(pre),beta=np.array(source),plaq=np.concatenate(loops),
                  proposal=np.array(proposals),post=np.array(post),slow=np.array(slow))
    row.update({f'{name}_{field}':value for field,value in arrays.items()})
    return k,s


def sample(lib, start, k):
    b,i,key = start['batch'],start['rep'],start['warm_seed']
    j = start['j']
    warm = engine.Chain(lib,L,N,key,hot=bool(i%2),T=PERIOD)
    src = beta(k)
    p = np.array([_loops(warm.step(src[:N],src[N:])) for _ in range(warmup(i))])
    row = dict(case=np.array([N,L,PERIOD,b,i,key]),j=np.array(j),warm_K=k,
               warm_beta=src,warm_plaq=p,prefix_seeds=np.array(start['prefix_seeds']),
               tail_seeds=np.array(start['tail_seeds']))
    hashes,launches = [_digest(warm)],[]
    for r,rep in enumerate(REPEATS):
        for a,kick in enumerate(KICKS):
            chain = _copy(lib,warm,start['prefix_seeds'][r][a],hashes,launches)
            initial = _launch(k,(2*a-1)*PUSH)
            live,slow = _segment(row,stem(rep,kick,'prefix'),chain,initial,initial.copy(),j)
            np.testing.assert_array_equal(_digest(warm),hashes[0])
            if not active(live):
                continue
            digests,readings = [_digest(chain)],[]
            for arm in TREATMENTS:
                child = _copy(lib,chain,start['tail_seeds'][r][a],digests,readings)
                partner = write(live.copy(),slow.copy(),arm)
                np.testing.assert_array_equal(partner[OUTSIDE],slow[OUTSIDE])
                _segment(row,stem(rep,kick,arm),child,live.copy(),partner,j)
                np.testing.assert_array_equal(_digest(chain),digests[0])
            row[stem(rep,kick,'fork_sha256')] = np.stack(digests)
            row[stem(rep,kick,'fork_plaq')] = np.stack(readings)
    row.update(launch_sha256=np.stack(hashes),launch_plaq=np.stack(launches))
    return row


def _check_segment(row, name, k, s, exits):
    pre,source,p,raw,post,slow = (row[f'{name}_{f}'] for f in
                                 ('pre','beta','plaq','proposal','post','slow'))
    n = len(pre)
    assert 0 < n <= STEPS and pre.shape==source.shape==raw.shape==post.shape==(n,SIZE)
    assert p.shape==(n*BLOCK,SIZE) and slow.shape==(n+1,SIZE) and active(pre)
    np.testing.assert_array_equal(pre,np.vstack([k,post[:-1]]))
    np.testing.assert_array_equal(slow[0],s)
    if not active(post[-1]):
        exits.append(name)
    else:
        assert n==STEPS
    return n


def inspect_world(row, start, k):
    """Check the common past and first-step controls before scoring any response."""
    b,i,key = start['batch'],start['rep'],start['warm_seed']
    assert all(np.isfinite(v).all() for v in row.values())
    np.testing.assert_array_equal(row['case'],[N,L,PERIOD,b,i,key])
    for field in ('j','prefix_seeds','tail_seeds'):
        np.testing.assert_array_equal(row[field],start[field])
    np.testing.assert_array_equal(row['warm_K'],k)
    np.testing.assert_allclose(row['warm_beta'],(k*weights(N)) @ A/COUNTS,atol=1e-10,rtol=0)
    hashes,p = row['launch_sha256'],row['warm_plaq']
    assert hashes.shape==(5,32) and (hashes==hashes[0]).all()
    assert p.shape==(warmup(i),SIZE) and row['launch_plaq'].shape==(4,SIZE)
    assert (row['launch_plaq']==p[-1]).all()
    updates, forks, exits = 0, 0, []
    for rep,kick in product(REPEATS,KICKS):
        base = stem(rep,kick,'prefix')
        initial = _launch(k, -PUSH if kick=='minus' else PUSH)
        updates += _check_segment(row,base,initial,initial,exits)
        live,slow = row[base+'_post'][-1],row[base+'_slow'][-1]
        if not active(live):
            continue
        digests = row[stem(rep,kick,'fork_sha256')]
        launch = row[stem(rep,kick,'fork_plaq')]
        assert digests.shape==(len(TREATMENTS)+1,32) and (digests==digests[0]).all()
        assert launch.shape==(len(TREATMENTS),SIZE) and (launch==row[base+'_plaq'][-1]).all()
        sham = stem(rep,kick,'sham')
        for arm in TREATMENTS:
            name = stem(rep,kick,arm)
            partner = write(live.copy(),slow.copy(),arm)
            np.testing.assert_array_equal(partner[OUTSIDE],slow[OUTSIDE])
            if arm=='sham':
                np.testing.assert_array_equal(partner,slow)
            updates += _check_segment(row,name,live,partner,exits)
            np.testing.assert_array_equal(row[name+'_plaq'][:BLOCK],row[sham+'_plaq'][:BLOCK])
            np.testing.assert_array_equal(row[name+'_post'][0,WALL],row[sham+'_post'][0,WALL])
            np.testing.assert_array_equal(row[name+'_slow'][1,WALL],row[sham+'_slow'][1,WALL])
        forks += 1
    return dict(**start,period=PERIOD,hot=bool(i%2),warmup=warmup(i),
                launch_sha256=hashes[0].tobytes().hex(),updates=updates,
                sweeps=warmup(i)+BLOCK*updates,complete=not exits,exits=exits,
                forks=forks,first_blocks=forks)
