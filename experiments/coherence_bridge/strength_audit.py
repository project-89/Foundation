"""CB-003V. Rebuild allocations, steering, stays and adjusted tests from raw histories."""
from itertools import combinations, product
import json
from pathlib import Path
import sys

import numpy as np
from scipy.stats import binomtest

from observer_audit import SLOT, geometry_u
from surprise_audit import OTHER, TOL, WALLS, WRITE, X, check, copies, totals as recovery

ARMS = ('sham','single','equal','early','adaptive','swap')
FORKS = tuple(product('AB',('minus','plus')))
BUDGET = .0008
FIXED = dict(sham=(0,0,0),single=(1,0,0),equal=(1/3,1/3,1/3),early=(1/2,1/3,1/6))


def allocation(arm,i,remaining,projection,state,donor):
    if arm in FIXED:
        return BUDGET*FIXED[arm][i]
    if arm=='swap':
        return donor[i]
    assert arm=='adaptive'
    if i==2:
        return remaining
    # In units of h, assign each future decision weight 2.
    weight = 1 + np.max((projection@state/.01)**2)
    return remaining*weight/(weight+2*(2-i))


def path(raw,rep,shock,arm,anchor,broad,axes,powers,donor=None,ledger=None):
    base = f'{rep}_{shock}_{arm}'
    copies(raw,base+'_tail',base+'_0',1)
    live,slow = (raw[f'{rep}_settle_{f}'][-1].copy() for f in ('post','slow'))
    for v in (live,slow):
        v[WALLS] += -.02 if shock=='minus' else .02
    remaining = BUDGET if arm!='sham' else 0.
    amounts,indices,jumps,blocks = [],[],[],[]
    for i,d in enumerate((0,4,8)):
        tag = f'{base}_{d}'
        pre,post,partner = (raw[tag+'_'+f] for f in ('pre','post','slow'))
        assert len(post)==(4,4,12)[i] and len(partner)==len(post)+1
        np.testing.assert_array_equal(pre,np.vstack([live,post[:-1]]))
        state = np.r_[live-anchor,slow-anchor,1.,float(raw['j'])]
        projection = powers[12-d][WALLS]
        fuel = allocation(arm,i,remaining,projection,state,donor)
        remaining -= fuel
        amounts.append(fuel)
        written = partner[0]
        old,new = slow-live,written-live
        jumps.append((new@new-old@old)/2)
        if fuel==0:
            np.testing.assert_array_equal(written,slow)
            indices.append(-1)
        else:
            assert fuel>0
            radius = np.sqrt(old[WRITE]@old[WRITE]+2*fuel)
            if i==0:
                axis = broad if live[WALLS].mean()<X else -broad
                pick = int(np.argmax(axes@axis))
                ref = f'{rep}_{shock}_sham_0'
                np.testing.assert_array_equal(raw[tag+'_plaq'][:16],raw[ref+'_plaq'][:16])
                np.testing.assert_array_equal(post[0,OTHER],raw[ref+'_post'][0,OTHER])
            else:
                # Project every candidate directly, including all unwritten coordinates.
                trial = np.tile(state,(len(axes),1))
                trial[:,SLOT] = state[WRITE]+radius*axes
                left,right = (trial@projection.T).T
                loss = np.maximum(abs(left),abs(right))+(left**2+right**2)/.04
                pick = int(np.argmin(loss))
                axis = axes[pick]
            indices.append(pick)
            np.testing.assert_array_equal(written[OTHER],slow[OTHER])
            np.testing.assert_allclose(new[WRITE],radius*axis,rtol=0,atol=2e-14)
        blocks.append(post)
        live,slow = post[-1],partner[-1]
    assert abs(remaining)<1e-14
    np.testing.assert_array_equal(indices,raw[base+'_indices'])
    np.testing.assert_allclose(amounts,raw[base+'_amounts'],atol=1e-14,rtol=0)
    np.testing.assert_allclose(jumps,amounts,atol=1e-14,rtol=0)
    assert abs(sum(jumps)-(0. if arm=='sham' else BUDGET))<1e-14
    if ledger is not None:
        account = ledger['paths'][base]
        np.testing.assert_allclose(jumps,account['jumps'],atol=1e-14,rtol=0)
        assert abs(sum(jumps)-account['write'])<1e-14
    return amounts,indices,np.vstack(blocks)[11:20,WALLS]


def world(raw,saved,anchor,*args,ledger=None):
    copies(raw,'launch','warm',2)
    for r in 'AB':
        copies(raw,r+'_shock',r+'_settle',2*len(ARMS))
        for field in ('pre','slow'):
            np.testing.assert_array_equal(raw[f'{r}_settle_{field}'][0],anchor)
    assert [saved['batch'],saved['rep']]==raw['case'][3:5].tolist()
    schedules,policies = {},{}
    for arm in ARMS:
        tails = []
        for n,(r,k) in enumerate(FORKS):
            # Use only reconstructed amounts from the opposite release with the same shock.
            donor = schedules['B' if r=='A' else 'A',k] if arm=='swap' else None
            amounts,indices,late = path(raw,r,k,arm,anchor,*args,donor=donor,ledger=ledger)
            if arm=='adaptive':
                schedules[r,k] = amounts
            np.testing.assert_allclose(amounts,saved['amounts'][arm][n],atol=1e-14,rtol=0)
            assert indices==saved['indices'][arm][n]
            tails.append(late)
        walls = np.stack(tails)
        assert walls.shape==(4,9,2)
        mid = abs(walls.mean(axis=2)-X)
        peak = abs(walls-X).max(axis=(0,2))
        rec = dict(walls=int(peak.max()<TOL),mean=int(mid.max()<TOL),
                   mse=float(np.mean((walls-X)**2)),peak=float(peak.max()),peak_mean=float(mid.max()),
                   first_mse=float(np.mean((walls[:,0]-X)**2)),instant=(peak<TOL).tolist(),
                   by_update=(np.maximum.accumulate(peak)<TOL).tolist(),
                   endpoint=(mid[:,-1]<TOL).reshape(2,2).tolist())
        check(rec,saved['policies'][arm])
        policies[arm] = rec
    return dict(policies=policies)


def totals(rows,result):
    assert len(rows)==32 and set(result['policies'])==set(ARMS)
    recovery([r['policies'] for r in rows],result['policies'])
    for name,summary in result['policies'].items():
        for key in ('first_mse','peak','peak_mean'):
            mean = np.mean([r['policies'][name][key] for r in rows])
            np.testing.assert_allclose(mean,summary[key],rtol=1e-14,atol=0)
        for key in ('instant','by_update'):
            assert np.sum([r['policies'][name][key] for r in rows],axis=0).tolist()==summary[key]


def family(rows,tests):
    delta,raw = {},{}
    for control in ('equal','early','swap','single'):
        for field,sign in [('mse',-1),('walls',1)]:
            key = f'adaptive.{field}.{control}'
            delta[key] = np.array([sign*(r['policies']['adaptive'][field]-r['policies'][control][field])
                                   for r in rows])
    assert tests.keys()==delta.keys()
    for key,v in delta.items():
        w,l = np.count_nonzero(v>0),np.count_nonzero(v<0)
        check(dict(wins=w,losses=l,ties=32-w-l),tests[key])
        raw[key] = binomtest(w,w+l).pvalue if w+l else 1.
    # Independently evaluate all closed Bonferroni intersections.
    adjusted = dict.fromkeys(delta,0.)
    for size in range(1,len(raw)+1):
        for subset in combinations(raw,size):
            p = min(1.,size*min(raw[k] for k in subset))
            for k in subset:
                adjusted[k] = max(adjusted[k],p)
    for key,v in delta.items():
        t,adj = tests[key],adjusted[key]
        np.testing.assert_allclose([raw[key],adj,v.mean()],[t['p'],t['adjusted'],t['mean_change']],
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
    print('Rebuilt 768 paths, own and swapped allocations, steering, recovery and eight Holm tests.')


if __name__=='__main__':
    audit(Path(sys.argv[1]))
