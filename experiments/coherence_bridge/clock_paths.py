"""CB-003W. One common first pulse and four matched continuations per shock.

The latest branch is the untreated prefix until the last possible decision.
Record both clocks while generating the paths, before seeing the deadline.
"""
import numpy as np

import interacting_engine as engine
from average_paths import (A, BLOCK, COUNTS, L, N, REPEATS, SIZE, _elastic,
                           _loops, active, beta, warmup, weights)
from clock_control import FIXED, TIMES, finish, initial, scheduled, second, tick, urgency
from exchange_paths import PERIOD
from interior_paths import KICKS, OUTSIDE, _copy, _segment
from matched_paths import _digest
from strength_paths import design as previous_design
from surprise_paths import _check_copies, _check_segment, shock
from timing_paths import FIELDS, _part

DELAYS = (4,*TIMES)
LENGTHS = (1,1,1,1,12)


def design():
    starts,keys,previous = [],[],[]
    for old in previous_design():
        b,i = old['batch'],old['rep']
        previous.extend([old['warm_seed'],*old['settle_seeds'],*old['gap_seeds'],*old['tail_seeds']])
        base = 89900000+1000*b+10*i
        settle,gap,tail = ([base+n,base+n+1] for n in (1,3,5))
        keys.extend([base,*settle,*gap,*tail])
        starts.append(dict(batch=b,rep=i,j=old['j'],warm_seed=base,
                           settle_seeds=settle,gap_seeds=gap,tail_seeds=tail))
    assert len(keys)==len(set(keys))==224 and set(keys).isdisjoint(previous)
    return starts


def _fork(row,name,lib,parent,seed,k,s,j):
    changed,first_idx,first = initial(k,s,j)
    k,s = _part(row,name+'_0',parent,k,changed,j,4)
    if not active(k):
        return
    partner,idx,amount,last = second(k,s,j,first)
    # Plan fixes only the time, just after the second write at d=4.
    row[name+'_plan'] = np.array(scheduled(urgency(4,k,partner,j)))
    hashes,measurements = [_digest(parent)],[]
    paths = {}
    for due in TIMES:
        child = _copy(lib,parent,seed,hashes,measurements)
        paths[due] = (child,k.copy(),partner.copy())
        row[f'{name}_f{due}_links'] = []
    row[name+'_tail_sha256'] = np.stack(hashes)
    row[name+'_tail_plaq'] = np.stack(measurements)
    stop = None
    for d,length in zip(DELAYS,LENGTHS,strict=True):
        if d in TIMES and stop is None:
            _,live,slow = paths[8]
            stop = tick(None,d,live,slow,j)
            if stop is not None:
                row[name+'_adaptive'] = np.array(stop)
        for due,(child,live,slow) in paths.items():
            base = f'{name}_f{due}'
            row[base+'_links'].append(_digest(child))
            if d==due:
                slow,pick = finish(d,live,slow,j,last)
                row[base+'_indices'] = np.array([first_idx,idx,pick])
                row[base+'_amounts'] = np.array([first,amount,last])
            live,slow = _part(row,f'{base}_{d}',child,live,slow,j,length)
            paths[due] = child,live,slow
        if any(not active(v[1]) for v in paths.values()):
            break
    for due in TIMES:
        key = f'{name}_f{due}_links'
        row[key] = np.stack(row[key])
    np.testing.assert_array_equal(_digest(parent),hashes[0])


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
        for kick in KICKS:
            chain = _copy(lib,parent,start['gap_seeds'][r],settled,readings)
            _fork(row,f'{rep}_{kick}',lib,chain,start['tail_seeds'][r],*shock(k0,s0,kick),j)
            np.testing.assert_array_equal(_digest(parent),settled[0])
        row[rep+'_shock_sha256'] = np.stack(settled)
        row[rep+'_shock_plaq'] = np.stack(readings)
    row.update(launch_sha256=np.stack(hashes),launch_plaq=np.stack(launches))
    return row


def _isolated(row,tag,k,s,j):
    samples = row[tag+'_plaq'][:BLOCK]
    _,live,slow = _elastic(k,s,samples.mean(axis=0),j)
    np.testing.assert_array_equal(row[tag+'_post'][0,OUTSIDE],live[OUTSIDE])
    np.testing.assert_array_equal(row[tag+'_slow'][1,OUTSIDE],slow[OUTSIDE])


def _inspect(row,name,k,s,j,exits):
    changed,first_idx,first = initial(k,s,j)
    tag = name+'_0'
    updates = _check_segment(row,tag,k,changed,exits,4)
    _isolated(row,tag,k,s,j)
    k0,s0 = row[tag+'_post'][-1],row[tag+'_slow'][-1]
    if not active(k0):
        return updates
    _check_copies(row,name+'_tail',len(TIMES),row[tag+'_plaq'][-1])
    partner,second_idx,amount,last = second(k0,s0,j,first)
    assert row[name+'_plan']==scheduled(urgency(4,k0,partner,j))
    stop = None
    for due in TIMES:
        base,ref = f'{name}_f{due}',name+'_f8'
        links = row[base+'_links']
        np.testing.assert_array_equal(links[0],row[name+'_tail_sha256'][0])
        live,slow = k0,partner
        for i,(d,length) in enumerate(zip(DELAYS,LENGTHS,strict=True)):
            if i==len(links):
                break
            tag = f'{base}_{d}'
            if d<=due:
                np.testing.assert_array_equal(links[i],row[ref+'_links'][i])
            if d<due:
                for f in FIELDS:
                    np.testing.assert_array_equal(row[tag+'_'+f],row[f'{ref}_{d}_{f}'])
            if d==4:
                _isolated(row,tag,k0,s0,j)
            if due==8 and d in TIMES:
                stop = tick(stop,d,live,slow,j)
            if d==due:
                _isolated(row,tag,live,slow,j)
                np.testing.assert_array_equal(row[tag+'_plaq'][:BLOCK],row[f'{ref}_{d}_plaq'][:BLOCK])
                slow,pick = finish(d,live,slow,j,last)
                np.testing.assert_array_equal(row[base+'_indices'],[first_idx,second_idx,pick])
                np.testing.assert_array_equal(row[base+'_amounts'],[first,amount,last])
            updates += _check_segment(row,tag,live,slow,exits,length)
            live,slow = row[tag+'_post'][-1],row[tag+'_slow'][-1]
    if stop is not None:
        assert row[name+'_adaptive']==stop
    return updates


def inspect_world(row,start,k):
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
        _check_copies(row,rep+'_shock',len(KICKS),row[settle+'_plaq'][-1])
        for kick in KICKS:
            updates += _inspect(row,f'{rep}_{kick}',*shock(k0,s0,kick),float(row['j']),exits)
            forks += 1
    assert exits or updates==304
    return dict(**start,period=PERIOD,hot=bool(i%2),warmup=warmup(i),
                launch_sha256=row['launch_sha256'][0].tobytes().hex(),updates=updates,
                sweeps=warmup(i)+BLOCK*updates,complete=not exits,exits=exits,forks=forks)
