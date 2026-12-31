"""CB-003V. No transfer between releases except current storage amounts in swap.

Keep both settled copies. At each reading produce both adaptive amounts before
passing the other release's current amount to each matched comparison path.
"""
from itertools import product

import numpy as np

import interacting_engine as engine
from average_paths import (A, BLOCK, COUNTS, L, N, REPEATS, SIZE, _elastic,
                           _loops, active, beta, warmup, weights)
from exchange_paths import PERIOD
from interior_paths import KICKS, OUTSIDE, _copy, _segment, stem
from matched_paths import _digest
from observer_paths import DELAYS, LENGTHS, _matched, design as previous_design
from strength_control import ARMS, BUDGET, act
from surprise_paths import _check_copies, _check_segment, shock
from timing_paths import _part

OTHER = {'A':'B','B':'A'}


def design():
    starts, keys, previous = [], [], []
    for old in previous_design():
        b,i = old['batch'],old['rep']
        previous.extend([old['warm_seed'],*old['settle_seeds'],*old['gap_seeds'],*old['tail_seeds']])
        base = 89800000+1000*b+10*i
        settle,gap,tail = ([base+n,base+n+1] for n in (1,3,5))
        keys.extend([base,*settle,*gap,*tail])
        starts.append(dict(batch=b,rep=i,j=old['j'],warm_seed=base,
                           settle_seeds=settle,gap_seeds=gap,tail_seeds=tail))
    assert len(keys)==len(set(keys))==224 and set(keys).isdisjoint(previous)
    return starts


def _paths(row,lib,start,parents,kick):
    """Each shock has its own copies of the two settled lattices."""
    current,remaining = {},{}
    for rep,arm in product(REPEATS,ARMS):
        r = REPEATS.index(rep)
        parent,k,s,hashes,readings = parents[rep]
        chain = _copy(lib,parent,start['gap_seeds'][r],hashes,readings)
        name = stem(rep,kick,arm)
        current[name] = (chain,*shock(k,s,kick))
        remaining[name] = BUDGET
        row[name+'_links'],row[name+'_indices'],row[name+'_amounts'] = [],[],[]
    for d,length in zip(DELAYS,LENGTHS,strict=True):
        # Both schedules are decided before either path advances.
        actions = {}
        for arm,rep in product(ARMS,REPEATS):
            name = stem(rep,kick,arm)
            chain,k,s = current[name]
            donor = actions[stem(OTHER[rep],kick,'adaptive')][2] if arm=='swap' else None
            actions[name] = act(arm,d,k,s,start['j'],remaining[name],donor)
        for name,(changed,idx,fuel) in actions.items():
            chain,k,_ = current[name]
            links = _digest(chain)
            row[name+'_links'].append(links)
            row[name+'_indices'].append(idx)
            row[name+'_amounts'].append(fuel)
            remaining[name] -= fuel
            if d==4:
                hashes,readings = [links],[]
                r = REPEATS.index(name.split('_')[0])
                chain = _copy(lib,chain,start['tail_seeds'][r],hashes,readings)
                row[name+'_tail_sha256'] = np.stack(hashes)
                row[name+'_tail_plaq'] = np.stack(readings)
            k,s = _part(row,f'{name}_{d}',chain,k,changed,start['j'],length)
            current[name] = chain,k,s
        if any(not active(k) for _,k,_ in current.values()):
            break
    for name in current:
        for field in ('links','indices','amounts'):
            key = name+'_'+field
            row[key] = np.stack(row[key])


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
    parents = {}
    for r,rep in enumerate(REPEATS):
        parent = _copy(lib,warm,start['settle_seeds'][r],hashes,launches)
        k0,s0 = _segment(row,rep+'_settle',parent,k.copy(),k.copy(),j)
        np.testing.assert_array_equal(_digest(warm),hashes[0])
        parents[rep] = (parent,k0,s0,[_digest(parent)],[])
    if all(active(v[1]) for v in parents.values()):
        for kick in KICKS:
            _paths(row,lib,start,parents,kick)
        for rep,(parent,_,_,settled,readings) in parents.items():
            np.testing.assert_array_equal(_digest(parent),settled[0])
            row[rep+'_shock_sha256'] = np.stack(settled)
            row[rep+'_shock_plaq'] = np.stack(readings)
    row.update(launch_sha256=np.stack(hashes),launch_plaq=np.stack(launches))
    return row


def _inspect_path(row,rep,kick,arm,k,s,exits):
    base = stem(rep,kick,arm)
    j = float(row['j'])
    links = row[base+'_links']
    np.testing.assert_array_equal(links[0],row[rep+'_shock_sha256'][0])
    amounts = row[base+'_amounts']
    remaining,updates = BUDGET,0
    for i,(d,length) in enumerate(zip(DELAYS,LENGTHS,strict=True)):
        if i==len(links):
            break
        name = f'{base}_{d}'
        if d==4:
            _check_copies(row,base+'_tail',1,row[base+'_0_plaq'][-1])
            np.testing.assert_array_equal(links[i],row[base+'_tail_sha256'][0])
        donor = row[stem(OTHER[rep],kick,'adaptive')+'_amounts'][i] if arm=='swap' else None
        partner,idx,fuel = act(arm,d,k,s,j,remaining,donor)
        assert amounts[i]==fuel and idx==row[base+'_indices'][i]
        remaining -= fuel
        np.testing.assert_array_equal(partner[OUTSIDE],s[OUTSIDE])
        if fuel==0:
            np.testing.assert_array_equal(partner,s)
        elif d==0:
            _matched(row,base,stem(rep,kick,'sham'),d)
        else:
            samples = row[name+'_plaq'][:BLOCK]
            _,live,slow = _elastic(k,s,samples.mean(axis=0),j)
            np.testing.assert_array_equal(row[name+'_post'][0,OUTSIDE],live[OUTSIDE])
            np.testing.assert_array_equal(row[name+'_slow'][1,OUTSIDE],slow[OUTSIDE])
        updates += _check_segment(row,name,k,partner,exits,length)
        k,s = row[name+'_post'][-1],row[name+'_slow'][-1]
    if len(links)==3:
        assert abs(remaining-(BUDGET if arm=='sham' else 0.))<1e-16
    return updates


def inspect_world(row,start,k):
    """Rebuild the choices from each prefix and verify the exchanged storage amounts."""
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
        if rep+"_shock_sha256" not in row:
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
