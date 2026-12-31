"""CB-003U. Each controller sees only its own shock and live observations.

All paths restart their generator at delay 4, carrying their own links.
The next reading at delay 8 does not restart the generator. Common seeds
match draws through each shared prefix. Rejection can separate later draws.
"""
from itertools import product

import numpy as np

import interacting_engine as engine
from average_paths import (A, BLOCK, COUNTS, L, N, REPEATS, SIZE, _elastic,
                           _loops, active, beta, warmup, weights)
from exchange_paths import PERIOD
from interior_paths import KICKS, OUTSIDE, _copy, _segment, stem
from matched_paths import _digest
from observer_control import ARMS, Controller
from surprise_paths import _check_copies, _check_segment, shock
from timing_paths import FIELDS, _part, design as previous_design

DELAYS = (0,4,8)
LENGTHS = (4,4,12)
assert np.array_equal(np.cumsum((0,*LENGTHS)),[*DELAYS,20])


def design():
    starts, keys, previous = [], [], []
    for old in previous_design():
        b,i = old['batch'],old['rep']
        previous.extend([old['warm_seed'],*old['settle_seeds'],*old['gap_seeds'],*old['tail_seeds']])
        base = 89700000+1000*b+10*i
        settle,gap,tail = ([base+n,base+n+1] for n in (1,3,5))
        keys.extend([base,*settle,*gap,*tail])
        starts.append(dict(batch=b,rep=i,j=old['j'],warm_seed=base,
                           settle_seeds=settle,gap_seeds=gap,tail_seeds=tail))
    assert len(keys)==len(set(keys))==224 and set(keys).isdisjoint(previous)
    return starts


def _path(row,base,lib,chain,tail_seed,k,s,j,arm):
    ctl = Controller(arm,k.copy(),s.copy(),j)
    links = []
    for d,length in zip(DELAYS,LENGTHS,strict=True):
        links.append(_digest(chain))
        if d==4:
            hashes,readings = [links[-1]],[]
            chain = _copy(lib,chain,tail_seed,hashes,readings)
            row[base+'_tail_sha256'] = np.stack(hashes)
            row[base+'_tail_plaq'] = np.stack(readings)
        s = ctl.step(d,k.copy(),s.copy())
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


def _matched(row,base,reference,d):
    """Exact common links, history, first observations and unaffected coordinates."""
    idx = DELAYS.index(d)
    np.testing.assert_array_equal(row[base+'_links'][:idx+1],row[reference+'_links'][:idx+1])
    for t in DELAYS[:idx]:
        for field in FIELDS:
            suffix = f'_{t}_{field}'
            np.testing.assert_array_equal(row[base+suffix],row[reference+suffix])
    a,b = f'{base}_{d}',f'{reference}_{d}'
    np.testing.assert_array_equal(row[a+'_pre'][0],row[b+'_pre'][0])
    np.testing.assert_array_equal(row[a+'_plaq'][:BLOCK],row[b+'_plaq'][:BLOCK])
    np.testing.assert_array_equal(row[a+'_post'][0,OUTSIDE],row[b+'_post'][0,OUTSIDE])
    np.testing.assert_array_equal(row[a+'_slow'][1,OUTSIDE],row[b+'_slow'][1,OUTSIDE])


def _inspect_path(row,rep,kick,arm,k,s,exits):
    base = stem(rep,kick,arm)
    j = float(row['j'])
    ctl = Controller(arm,k.copy(),s.copy(),j)
    links = row[base+'_links']
    np.testing.assert_array_equal(links[0],row[rep+'_shock_sha256'][0])
    updates = 0
    for idx,(d,length) in enumerate(zip(DELAYS,LENGTHS,strict=True)):
        name = f'{base}_{d}'
        if d==4:
            _check_copies(row,base+'_tail',1,row[base+'_0_plaq'][-1])
            np.testing.assert_array_equal(links[idx],row[base+'_tail_sha256'][0])
        partner = ctl.step(d,k.copy(),s.copy())
        np.testing.assert_array_equal(partner[OUTSIDE],s[OUTSIDE])
        if arm=='sham' or (arm=='single' and d>0) or (arm=='coast4' and d>=4) or (arm=='coast8' and d==8):
            np.testing.assert_array_equal(partner,s)
        elif d==0:
            _matched(row,base,stem(rep,kick,'sham'),d)
        elif d==4:
            _matched(row,base,stem(rep,kick,'coast4'),d)
        elif arm=='adaptive':
            _matched(row,base,stem(rep,kick,'coast8'),d)
        else:
            # These policies have distinct histories at 8. Their old slow state
            # with the recorded first block must give the same non-written outputs.
            samples = row[name+'_plaq'][:BLOCK]
            _,live,slow = _elastic(k,s,samples.mean(axis=0),j)
            np.testing.assert_array_equal(row[name+'_post'][0,OUTSIDE],live[OUTSIDE])
            np.testing.assert_array_equal(row[name+'_slow'][1,OUTSIDE],slow[OUTSIDE])
        updates += _check_segment(row,name,k,partner,exits,length)
        k,s = row[name+'_post'][-1],row[name+'_slow'][-1]
        if not active(k):
            break
    assert links.shape==(idx+1,32)
    return updates


def inspect_world(row,start,k):
    """Rebuild the choices from each prefix and verify both coast controls."""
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
