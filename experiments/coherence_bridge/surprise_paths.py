"""CB-003S. Opposite late shocks from each identical settled state.

Each repeat has a fresh generator for settling, another seed shared across
the two shock responses, and a third shared across all continuations.
Rejection sampling can desynchronize subsequent draws. Only links are
copied between generators. Both live K and slow S follow the same shock.
"""
import numpy as np

import interacting_engine as engine
from average_paths import (A, BLOCK, COUNTS, L, N, PUSH, REPEATS, SIZE, WALL,
                           _elastic, _loops, active, beta, warmup, weights)
from exchange_paths import PERIOD
from interior_paths import (KICKS, OUTSIDE, STEPS, _copy, _segment,
                            design as previous_design, stem)
from matched_paths import _digest
from surprise_design import TREATMENTS, write

GAP = 4
assert STEPS == 16 and PUSH == .02


def design():
    starts, keys, previous = [], [], []
    for old in previous_design():
        b,i = old['batch'],old['rep']
        previous.extend([old['warm_seed'],*np.ravel(old['prefix_seeds']),
                         *np.ravel(old['tail_seeds'])])
        base = 89500000+1000*b+10*i
        settle,gap,tail = ([base+n,base+n+1] for n in (1,3,5))
        keys.extend([base,*settle,*gap,*tail])
        starts.append(dict(batch=b,rep=i,j=old['j'],warm_seed=base,
                           settle_seeds=settle,gap_seeds=gap,tail_seeds=tail))
    assert len(keys)==len(set(keys))==224 and set(keys).isdisjoint(previous)
    return starts


def shock(k,s,kick):
    """The settled wall values may differ. Translate both, leaving lag intact."""
    assert kick in KICKS
    live,slow = k.copy(),s.copy()
    shift = -PUSH if kick=='minus' else PUSH
    live[WALL] += shift
    slow[WALL] += shift
    np.testing.assert_allclose(live-slow,k-s,atol=1e-15,rtol=0)
    return live,slow


def _gap(row,name,chain,k,s,j):
    """Four full living updates with no intervention between shock and readout."""
    pre,source,loops,proposals,post,slow = [],[],[],[],[],[s]
    for _ in range(GAP):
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
    arrays = dict(pre=pre,beta=source,plaq=np.concatenate(loops),
                  proposal=proposals,post=post,slow=slow)
    row.update({f'{name}_{key}':np.asarray(value) for key,value in arrays.items()})
    return k,s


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
            live,slow = _gap(row,stem(rep,kick,'gap'),chain,*shock(k0,s0,kick),j)
            np.testing.assert_array_equal(_digest(parent),settled[0])
            if not active(live):
                continue
            digests,loops = [_digest(chain)],[]
            for arm in TREATMENTS:
                child = _copy(lib,chain,start['tail_seeds'][r],digests,loops)
                partner = write(live.copy(),slow.copy(),arm)
                np.testing.assert_array_equal(partner[OUTSIDE],slow[OUTSIDE])
                _segment(row,stem(rep,kick,arm),child,live.copy(),partner,j)
                np.testing.assert_array_equal(_digest(chain),digests[0])
            row[stem(rep,kick,'fork_sha256')] = np.stack(digests)
            row[stem(rep,kick,'fork_plaq')] = np.stack(loops)
        row[rep+'_shock_sha256'] = np.stack(settled)
        row[rep+'_shock_plaq'] = np.stack(readings)
    row.update(launch_sha256=np.stack(hashes),launch_plaq=np.stack(launches))
    return row


def _check_copies(row,name,n,measurement):
    hashes,loops = row[name+'_sha256'],row[name+'_plaq']
    assert hashes.shape==(n+1,32) and (hashes==hashes[0]).all()
    assert loops.shape==(n,SIZE) and (loops==measurement).all()


def _check_segment(row,name,k,s,exits,limit=STEPS):
    pre,source,p,raw,post,slow = (row[f'{name}_{f}'] for f in
                                 ('pre','beta','plaq','proposal','post','slow'))
    n = len(pre)
    assert 0<n<=limit and pre.shape==source.shape==raw.shape==post.shape==(n,SIZE)
    assert p.shape==(n*BLOCK,SIZE) and slow.shape==(n+1,SIZE) and active(pre)
    np.testing.assert_array_equal(pre,np.vstack([k,post[:-1]]))
    np.testing.assert_array_equal(slow[0],s)
    if not active(post[-1]):
        exits.append(name)
    else:
        assert n==limit
    return n


def inspect_world(row,start,k):
    """Validate both forks, equal budgets and the common first post-write block."""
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
            gap = stem(rep,kick,'gap')
            updates += _check_segment(row,gap,*shock(k0,s0,kick),exits,GAP)
            live,slow = row[gap+'_post'][-1],row[gap+'_slow'][-1]
            if not active(live):
                continue
            _check_copies(row,stem(rep,kick,'fork'),len(TREATMENTS),row[gap+'_plaq'][-1])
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
                launch_sha256=row['launch_sha256'][0].tobytes().hex(),updates=updates,
                sweeps=warmup(i)+BLOCK*updates,complete=not exits,exits=exits,
                forks=forks,first_blocks=forks)
