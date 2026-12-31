"""CB-003W. Rebuild the final clock from pre-write readings and fixed paths."""
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np
from scipy.stats import binomtest

from observer_audit import SLOT, geometry_u
from strength_audit import BUDGET, FORKS, allocation
from surprise_audit import OTHER, TOL, WALLS, WRITE, X, check, copies, totals as recovery

TIMES = (5,6,7,8)
POLICIES = ('f5','f6','f7','f8','adaptive','plan','swap')
LIMIT = {5:.016,6:.015,7:.014}


def trigger(readings):
    # The forced decision at 8 needs no new forecast.
    return next((t for t in (5,6,7) if readings[t]>=LIMIT[t]),8)


def path(raw,rep,shock,at,anchor,broad,axes,powers,ledger=None):
    name = f'{rep}_{shock}'
    base = f'{name}_f{at}'
    live,slow = (raw[f'{rep}_settle_{f}'][-1].copy() for f in ('post','slow'))
    for x in (live,slow):
        x[WALLS] += -.02 if shock=='minus' else .02
    remaining = BUDGET
    amounts,indices,jumps,blocks = [],[],[],[]
    readings = {}
    for d,length in ((0,4),(4,1),(5,1),(6,1),(7,1),(8,12)):
        tag = name+'_0' if not d else f'{base}_{d}'
        pre,post,partner = (raw[tag+'_'+f] for f in ('pre','post','slow'))
        assert len(post)==length and len(partner)==length+1
        np.testing.assert_array_equal(pre,np.vstack([live,post[:-1]]))
        state = np.r_[live-anchor,slow-anchor,1.,float(raw['j'])]
        projection = powers[12-d][WALLS]
        if d in LIMIT and d<=at:
            readings[d] = float(abs(projection@state).max())
        written = partner[0]
        if d in (0,4,at):
            fuel = allocation('adaptive',len(amounts),remaining,projection,state,None)
            assert fuel>0
            remaining -= fuel
            amounts.append(fuel)
            old,new = slow-live,written-live
            jumps.append((new@new-old@old)/2)
            radius = np.sqrt(old[WRITE]@old[WRITE]+2*fuel)
            if not d:
                axis = broad if live[WALLS].mean()<X else -broad
                pick = int(np.argmax(axes@axis))
            else:
                candidates = np.tile(state,(len(axes),1))
                candidates[:,SLOT] = state[WRITE]+radius*axes
                left,right = (candidates@projection.T).T
                loss = np.maximum(abs(left),abs(right))+(left**2+right**2)/.04
                pick = int(loss.argmin())
                axis = axes[pick]
            indices.append(pick)
            np.testing.assert_array_equal(written[OTHER],slow[OTHER])
            np.testing.assert_allclose(new[WRITE],radius*axis,rtol=0,atol=2e-14)
            if d==4:
                state[SLOT] = written[WRITE]-anchor[WRITE]
                planned = float(abs(projection@state).max())
        else:
            np.testing.assert_array_equal(written,slow)
        blocks.append(post)
        live,slow = post[-1],partner[-1]
    assert remaining==0 and abs(sum(jumps)-BUDGET)<1e-14
    np.testing.assert_array_equal(indices,raw[base+'_indices'])
    np.testing.assert_allclose(amounts,raw[base+'_amounts'],atol=1e-14,rtol=0)
    np.testing.assert_allclose(jumps,amounts,atol=1e-14,rtol=0)
    if ledger is not None:
        account = ledger['paths'][base]
        np.testing.assert_allclose(jumps,account['jumps'],atol=1e-14,rtol=0)
        assert abs(sum(jumps)-account['write'])<1e-14
    return np.vstack(blocks)[11:20,WALLS],readings,planned


def fork(raw,r,k,*data,ledger=None):
    name = f'{r}_{k}'
    copies(raw,name+'_tail',name+'_0',4)
    paths = {t:path(raw,r,k,t,*data,ledger=ledger) for t in TIMES}
    _,readings,planned = paths[8]
    for t in TIMES[:-1]:
        _,own,fixed = paths[t]
        assert fixed==planned and own=={d:e for d,e in readings.items() if d<=t}
        # Until the action, the latest branch has exactly the same observations.
        for d in range(4,t):
            for field in ('pre','post','slow','plaq'):
                np.testing.assert_array_equal(raw[f'{name}_f{t}_{d}_{field}'],
                                              raw[f'{name}_f8_{d}_{field}'])
        np.testing.assert_array_equal(raw[f'{name}_f{t}_{t}_plaq'][:16],
                                      raw[f'{name}_f8_{t}_plaq'][:16])
    picks = {f'f{t}':t for t in TIMES}
    picks['adaptive'] = trigger(readings)
    picks['plan'] = trigger(dict.fromkeys(LIMIT,planned))
    for policy in ('adaptive','plan'):
        assert picks[policy]==raw[name+'_'+policy]
    return picks,{t:paths[t][0] for t in TIMES}


def world(raw,saved,anchor,*args,ledger=None):
    copies(raw,'launch','warm',2)
    for r in 'AB':
        copies(raw,r+'_shock',r+'_settle',2)
        for field in ('pre','slow'):
            np.testing.assert_array_equal(raw[f'{r}_settle_{field}'][0],anchor)
    assert [saved['batch'],saved['rep']]==raw['case'][3:5].tolist()
    forks = {(r,k):fork(raw,r,k,anchor,*args,ledger=ledger) for r,k in FORKS}
    for r,k in FORKS:
        other = 'B' if r=='A' else 'A'
        forks[r,k][0]['swap'] = forks[other,k][0]['adaptive']
    policies = {}
    for policy in POLICIES:
        clocks = [forks[key][0][policy] for key in FORKS]
        assert clocks==saved['chosen'][policy]
        walls = np.stack([forks[key][1][t] for key,t in zip(FORKS,clocks,strict=True)])
        assert walls.shape==(4,9,2)
        mid = abs(walls.mean(axis=2)-X)
        peak = abs(walls-X).max(axis=(0,2))
        rec = dict(walls=int(peak.max()<TOL),mean=int(mid.max()<TOL),
                   mse=float(np.mean((walls-X)**2)),peak=float(peak.max()),peak_mean=float(mid.max()),
                   first_mse=float(np.mean((walls[:,0]-X)**2)),instant=(peak<TOL).tolist(),
                   by_update=(np.maximum.accumulate(peak)<TOL).tolist(),
                   endpoint=(mid[:,-1]<TOL).reshape(2,2).tolist())
        check(rec,saved['policies'][policy])
        policies[policy] = rec
    return dict(policies=policies)


def totals(rows,result):
    assert len(rows)==32 and set(result['policies'])==set(POLICIES)
    recovery([r['policies'] for r in rows],result['policies'])
    for name,summary in result['policies'].items():
        for key in ('first_mse','peak','peak_mean'):
            mean = np.mean([r['policies'][name][key] for r in rows])
            np.testing.assert_allclose(mean,summary[key],rtol=1e-14,atol=0)
        for key in ('instant','by_update'):
            assert np.sum([r['policies'][name][key] for r in rows],axis=0).tolist()==summary[key]


def family(rows,tests):
    delta,raw = {},{}
    for control in ('f5','f6','f7','f8','plan','swap'):
        for field,sign in [('mse',-1),('walls',1)]:
            key = f'adaptive.{field}.{control}'
            delta[key] = np.array([sign*(r['policies']['adaptive'][field]-r['policies'][control][field])
                                   for r in rows])
    assert tests.keys()==delta.keys()
    for key,v in delta.items():
        w,l = np.count_nonzero(v>0),np.count_nonzero(v<0)
        check(dict(wins=w,losses=l,ties=32-w-l),tests[key])
        raw[key] = binomtest(w,w+l).pvalue if w+l else 1.
    # Maximum closed Bonferroni value for each potential minimum p.
    for key,p in raw.items():
        adj = min(1.,max(q*sum(v>=q for v in raw.values()) for q in raw.values() if q<=p))
        t,v = tests[key],delta[key]
        np.testing.assert_allclose([p,adj,v.mean()],[t['p'],t['adjusted'],t['mean_change']],
                                   atol=1e-14,rtol=0)
        assert t['gain']==bool(adj<=.05 and np.sign(v).sum()>0 and v.mean()>0)


def audit(folder):
    summary = json.loads((folder/'summary.json').read_bytes())
    result = summary['result']
    data = geometry_u()
    rows = []
    for (b,i),saved in zip(product(range(4),range(8)),result['starts'],strict=True):
        with np.load(folder/f'world-{b}-{i}.npz',allow_pickle=False) as f:
            rows.append(world(dict(f),saved,*data,ledger=summary['worlds'][8*b+i]['ledger']))
    totals(rows,result)
    family(rows,result['tests'])
    assert result['passed']==(all(v['gain'] for v in result['tests'].values()) and
                              result['policies']['adaptive']['legacy_target'])
    print('Rebuilt 512 branches, causal clocks, matched storage, recovery and twelve Holm tests.')


if __name__=='__main__':
    audit(Path(sys.argv[1]))
