"""CB-003T. Match the disturbance, sampling clock and deadline across write times.

The first four updates use a single uninterrupted generator per trajectory.
All trajectories switch generators after four updates, copying only their
own current links. Rejection can desynchronize draws following a response.
"""
from itertools import product

import numpy as np

import interacting_engine as engine
from average_paths import (A, BLOCK, COUNTS, L, N, PUSH, REPEATS, SIZE, WALL,
                           _elastic, _loops, active, beta, warmup, weights)
from exchange_paths import PERIOD
from interior_paths import KICKS, OUTSIDE, STEPS, _copy, _segment, stem
from matched_paths import _digest
from surprise_design import RADII, SIGNS, write
from surprise_paths import (_check_copies, _check_segment, design as previous_design,
                            shock)

DELAYS = (0,1,2,4)
LENGTHS = (1,1,2,16)
ASSIGNMENTS = {'sham':(None,None)}
ASSIGNMENTS.update({f'd{d}_{sign}':(d,'large_'+sign) for d,sign in product(DELAYS,SIGNS)})
ARMS = tuple(ASSIGNMENTS)
FIELDS = ('pre','beta','plaq','proposal','post','slow')
assert STEPS==LENGTHS[-1] and PUSH==.02 and RADII['large']==.04
assert np.array_equal(np.cumsum((0,*LENGTHS)),[*DELAYS,20])


def design():
    starts, keys, previous = [], [], []
    for old in previous_design():
        b,i = old['batch'],old['rep']
        previous.extend([old['warm_seed'],*old['settle_seeds'],*old['gap_seeds'],*old['tail_seeds']])
        base = 89600000+1000*b+10*i
        settle,gap,tail = ([base+n,base+n+1] for n in (1,3,5))
        keys.extend([base,*settle,*gap,*tail])
        starts.append(dict(batch=b,rep=i,j=old['j'],warm_seed=base,
                           settle_seeds=settle,gap_seeds=gap,tail_seeds=tail))
    assert len(keys)==len(set(keys))==224 and set(keys).isdisjoint(previous)
    return starts


def _part(row,name,chain,k,s,j,length):
    if length==STEPS:
        return _segment(row,name,chain,k,s,j)
    pre,source,loops,proposals,post,slow = [],[],[],[],[],[s]
    for _ in range(length):
        b = beta(k)
        pre.append(k)
        source.append(b)
        samples = np.array([_loops(chain.step(b[:N],b[N:])) for _ in range(BLOCK)])
        loops.append(samples)
        raw,k,s = _elastic(k,s,samples.mean(axis=0),j)
        proposals.append(raw)
        post.append(k)
        slow.append(s)
        if not active(k):
            break
    arrays = (pre,source,np.concatenate(loops),proposals,post,slow)
    row.update({name+'_'+f:np.asarray(v) for f,v in zip(FIELDS,arrays,strict=True)})
    return k,s


def _path(row,base,lib,chain,tail_seed,k,s,j,arm):
    delay,assignment = ASSIGNMENTS[arm]
    links = []
    for d,length in zip(DELAYS,LENGTHS,strict=True):
        links.append(_digest(chain))
        if d==4:
            hashes,readings = [links[-1]],[]
            chain = _copy(lib,chain,tail_seed,hashes,readings)
            row[base+'_tail_sha256'] = np.stack(hashes)
            row[base+'_tail_plaq'] = np.stack(readings)
        if d==delay:
            s = write(k,s,assignment)
        k,s = _part(row,f'{base}_{d}',chain,k,s,j,length)
        if not active(k):
            break
    row[base+'_links'] = np.stack(links)


def sample(lib,start,k):
    b,i,key = start['batch'],start['rep'],start['warm_seed']
    j = start['j']
    warm = engine.Chain(lib,L,N,key,hot=bool(i%2),T=PERIOD)
    src = beta(k)
    p = np.array([_loops(warm.step(src[:N],src[N:])) for _ in range(warmup(i))])
    row = dict(case=np.array([N,L,PERIOD,b,i,key]),j=np.array(j),warm_K=k,
               warm_beta=src,warm_plaq=p,settle_seeds=np.array(start['settle_seeds']),
               gap_seeds=np.array(start['gap_seeds']),tail_seeds=np.array(start['tail_seeds']))
    hashes,launches = [_digest(warm)],[]
    for r,rep in enumerate(REPEATS):
        parent = _copy(lib,warm,start['settle_seeds'][r],hashes,launches)
        k0,s0 = _segment(row,rep+'_settle',parent,k.copy(),k.copy(),j)
        np.testing.assert_array_equal(_digest(warm),hashes[0])
        if not active(k0):
            continue
        settled,readings = [_digest(parent)],[]
        for kick,arm in product(KICKS,ARMS):
            chain = _copy(lib,parent,start['gap_seeds'][r],settled,readings)
            _path(row,stem(rep,kick,arm),lib,chain,start['tail_seeds'][r],
                  *shock(k0,s0,kick),j,arm)
            np.testing.assert_array_equal(_digest(parent),settled[0])
        row[rep+'_shock_sha256'] = np.stack(settled)
        row[rep+'_shock_plaq'] = np.stack(readings)
    row.update(launch_sha256=np.stack(hashes),launch_plaq=np.stack(launches))
    return row


def _inspect_path(row,rep,kick,arm,k,s,exits):
    base,sham = stem(rep,kick,arm),stem(rep,kick,'sham')
    delay,assignment = ASSIGNMENTS[arm]
    links = row[base+'_links']
    np.testing.assert_array_equal(links[0],row[rep+'_shock_sha256'][0])
    updates = 0
    for idx,(d,length) in enumerate(zip(DELAYS,LENGTHS,strict=True)):
        name,control = f'{base}_{d}',f'{sham}_{d}'
        if d==4:
            _check_copies(row,base+'_tail',1,row[base+'_2_plaq'][-1])
            np.testing.assert_array_equal(links[idx],row[base+'_tail_sha256'][0])
        if delay is not None and d<=delay:
            np.testing.assert_array_equal(links[idx],row[sham+'_links'][idx])
            if d<delay:
                for field in FIELDS:
                    np.testing.assert_array_equal(row[name+'_'+field],row[control+'_'+field])
            else:
                partner = write(k,s,assignment)
                np.testing.assert_array_equal(partner[OUTSIDE],s[OUTSIDE])
                s = partner
                np.testing.assert_array_equal(row[name+'_plaq'][:BLOCK],row[control+'_plaq'][:BLOCK])
                np.testing.assert_array_equal(row[name+'_post'][0,WALL],row[control+'_post'][0,WALL])
                np.testing.assert_array_equal(row[name+'_slow'][1,WALL],row[control+'_slow'][1,WALL])
        updates += _check_segment(row,name,k,s,exits,length)
        k,s = row[name+'_post'][-1],row[name+'_slow'][-1]
        if not active(k):
            break
    assert links.shape==(idx+1,32)
    return updates


def inspect_world(row,start,k):
    """Exact control prefixes, write timing and common first wall response."""
    b,i,key = start['batch'],start['rep'],start['warm_seed']
    assert all(np.isfinite(v).all() for v in row.values())
    np.testing.assert_array_equal(row['case'],[N,L,PERIOD,b,i,key])
    for field in ('j','settle_seeds','gap_seeds','tail_seeds'):
        np.testing.assert_array_equal(row[field],start[field])
    np.testing.assert_array_equal(row['warm_K'],k)
    np.testing.assert_allclose(row['warm_beta'],(k*weights(N)) @ A/COUNTS,atol=1e-10,rtol=0)
    assert row['warm_plaq'].shape==(warmup(i),SIZE)
    _check_copies(row,'launch',len(REPEATS),row['warm_plaq'][-1])
    updates,forks,exits = 0,0,[]
    for rep in REPEATS:
        settle = rep+'_settle'
        updates += _check_segment(row,settle,k,k,exits)
        k0,s0 = row[settle+'_post'][-1],row[settle+'_slow'][-1]
        if not active(k0):
            continue
        _check_copies(row,rep+'_shock',len(KICKS)*len(ARMS),row[settle+'_plaq'][-1])
        for kick in KICKS:
            for arm in ARMS:
                updates += _inspect_path(row,rep,kick,arm,*shock(k0,s0,kick),exits)
            forks += 1
    return dict(**start,period=PERIOD,hot=bool(i%2),warmup=warmup(i),
                launch_sha256=row['launch_sha256'][0].tobytes().hex(),updates=updates,
                sweeps=warmup(i)+BLOCK*updates,complete=not exits,exits=exits,
                forks=forks,first_blocks=forks)
