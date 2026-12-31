"""CB-003U. Reconstruct pulse choices, stopped-path forecasts and recovery independently."""
from itertools import combinations, product
import json
from pathlib import Path
import sys

import numpy as np
from scipy.stats import binomtest

from surprise_audit import OTHER, TOL, WALLS, WRITE, X, check, copies, geometry, totals as recovery

HERE = Path(__file__).resolve().parent
COUNTS = dict(sham=0, single=1, broad=3, plan=3, refresh=3, adaptive=3, coast4=1, coast8=2)
ESTIMATES = ('stale','fresh','learned')
SLOT = slice(22,31)  # S coordinates 1…9 in the concatenated state


def geometry_u():
    model = json.loads((HERE/'inputs/observer-003u.json').read_bytes())
    anchor,_,_,broad = geometry()
    step,axes = np.array(model['step']),np.array(model['directions'])
    assert step.shape==(44,44) and axes.shape==(64,9)
    np.testing.assert_allclose(np.linalg.norm(axes,axis=1),1.,atol=1e-14,rtol=0)
    powers = [np.eye(44)]
    for _ in range(12):
        powers.append(step@powers[-1])
    return anchor,broad,axes,powers


def reset(state,axis,count=3):
    trial = state.copy()
    lag = state[SLOT]-state[WRITE]
    trial[SLOT] = state[WRITE]+np.sqrt(lag@lag+.04**2/count)*axis
    return trial


def direction(state,axes,projection,bias):
    # Compare full candidate trajectories with the actuator in the proposed state.
    trials = np.tile(state,(len(axes),1))
    lag = state[SLOT]-state[WRITE]
    trials[:,SLOT] = state[WRITE]+np.sqrt(lag@lag+.04**2/3)*axes
    left,right = (trials@projection.T+bias).T
    loss = np.maximum(abs(left),abs(right))+(left**2+right**2)/.04
    return axes[loss.argmin()]


def fork(raw,rep,shock,anchor,broad,axes,powers,ledger=None):
    name = f'{rep}_{shock}'
    k,s = (raw[f'{rep}_settle_{f}'][-1].copy() for f in ('post','slow'))
    for a in (k,s):
        a[WALLS] += -.02 if shock=='minus' else .02
    first = broad if k[WALLS].mean()<X else -broad
    tails,indices,truth = {},{},[]
    estimates = {key:[] for key in ESTIMATES}
    for policy,count in COUNTS.items():
        base = f'{name}_{policy}'
        copies(raw,base+'_tail',base+'_0',1)
        live,slow = k,s
        actual,model = None,None
        residual = np.zeros(2)
        blocks = []
        jumps = np.zeros(3)
        directions = []
        for n,d in enumerate((0,4,8)):
            tag = f'{base}_{d}'
            pre,post,partner = (raw[tag+'_'+f] for f in ('pre','post','slow'))
            assert len(post)==(4,4,12)[n]
            assert np.array_equal(pre,np.vstack([live,post[:-1]]))
            state = np.r_[live-anchor,slow-anchor,1.,float(raw['j'])]
            written = partner[0]
            if n<count:
                axis = first
                if n and policy!='broad':
                    project = powers[12-d][WALLS]
                    residual += live[WALLS]-X-(powers[4]@actual)[WALLS]
                    bias = (3-n)*residual/(n+1)
                    if policy=='adaptive':
                        truth.append(float(raw[f'{name}_coast{d}_8_post'][3,WALLS].mean()-X))
                        fresh = project@state
                        prior = (powers[16-d]@actual)[WALLS]
                        for key,v in zip(ESTIMATES,(prior,fresh,fresh+bias),strict=True):
                            estimates[key].append(float(v.mean()))
                    if policy=='plan':
                        model = powers[4]@model
                        axis = direction(model,axes,project,0.)
                    else:
                        axis = direction(state,axes,project,0. if policy=='refresh' else bias)
                if policy=='plan':
                    model = reset(state if not n else model,axis)
                expected = reset(state,axis,1 if policy=='single' else 3)
                assert np.array_equal(written[OTHER],slow[OTHER])
                np.testing.assert_allclose(written[WRITE]-anchor[WRITE],expected[SLOT],atol=2e-14,rtol=0)
                old,new = slow-live,written-live
                jumps[n] = (new@new-old@old)/2
                directions.append(int((axes@new[WRITE]).argmax()))
                if not n or n==1 or policy=='adaptive':
                    control = 'sham' if not n else f'coast{d}'
                    ref = f'{name}_{control}_{d}'
                    assert np.array_equal(raw[tag+'_plaq'][:16],raw[ref+'_plaq'][:16])
                    assert np.array_equal(post[0,OTHER],raw[ref+'_post'][0,OTHER])
            else:
                assert np.array_equal(written,slow)
            actual = np.r_[live-anchor,written-anchor,1.,float(raw['j'])]
            live,slow = post[-1],partner[-1]
            blocks.append(post)
        assert abs(jumps.sum()-.0008*(1 if policy=='single' else count/3))<1e-14
        if count==3:
            indices[policy] = directions
        if ledger is not None:
            account = ledger['paths'][base]
            np.testing.assert_allclose(jumps,account['jumps'],rtol=0,atol=1e-14)
            assert abs(jumps.sum()-account['write'])<1e-14
        tails[policy] = np.vstack(blocks)[11:20,WALLS]
    # The stopped paths used for truth must match the adaptive path up to the decision.
    for d,previous in ((4,(0,)),(8,(0,4))):
        for offset,field in product(previous,('pre','slow','post','plaq')):
            suffix = f'_{offset}_{field}'
            assert np.array_equal(raw[name+'_adaptive'+suffix],raw[f'{name}_coast{d}'+suffix])
    return tails,indices,truth,estimates


def world(raw,saved,anchor,*args,ledger=None):
    copies(raw,'launch','warm',2)
    for r in 'AB':
        copies(raw,r+'_shock',r+'_settle',16)
        for field in ('pre','slow'):
            assert np.array_equal(raw[f'{r}_settle_{field}'][0],anchor)
    histories = [fork(raw,r,k,anchor,*args,ledger=ledger) for r,k in product('AB',('minus','plus'))]
    paths,choices,truth,estimates = zip(*histories)
    assert {p:[c[p] for c in choices] for p in choices[0]}==saved['indices']
    np.testing.assert_array_equal(truth,saved['truth'])
    forecast = {}
    for k in ESTIMATES:
        pred = np.array([v[k] for v in estimates])
        np.testing.assert_allclose(pred,saved['predictions'][k],rtol=0,atol=2e-14)
        forecast[k] = float(np.mean((pred-truth)**2))
        np.testing.assert_allclose(forecast[k],saved['forecast'][k],atol=1e-16,rtol=1e-10)
    policies = {}
    for key in COUNTS:
        walls = np.stack([p[key] for p in paths])
        assert walls.shape==(4,9,2)
        mid = abs(walls.mean(axis=2)-X)
        peak = abs(walls-X).max(axis=(0,2))
        rec = dict(walls=int(peak.max()<TOL),mean=int(mid.max()<TOL),
                   mse=float(np.mean((walls-X)**2)),peak=float(peak.max()),peak_mean=float(mid.max()),
                   first_mse=float(np.mean((walls[:,0]-X)**2)),instant=(peak<TOL).tolist(),
                   by_update=(np.maximum.accumulate(peak)<TOL).tolist(),
                   endpoint=(mid[:,-1]<TOL).reshape(2,2).tolist())
        check(rec,saved['policies'][key])
        policies[key] = rec
    return dict(policies=policies,forecast=forecast)


def totals(rows,result):
    assert len(rows)==32 and result['policies'].keys()==COUNTS.keys()
    recovery([r['policies'] for r in rows],result['policies'])
    for name,summary in result['policies'].items():
        for key in ('first_mse','peak','peak_mean'):
            mean = np.mean([r['policies'][name][key] for r in rows])
            np.testing.assert_allclose(mean,summary[key],rtol=1e-14,atol=0)
        for key in ('instant','by_update'):
            assert np.sum([r['policies'][name][key] for r in rows],axis=0).tolist()==summary[key]
    for k in ESTIMATES:
        v = np.mean([r['forecast'][k] for r in rows])
        np.testing.assert_allclose(v,result['forecast'][k],atol=1e-16,rtol=1e-10)


def family(rows,tests):
    delta = {}
    for a,b in (('fresh','stale'),('learned','fresh'),('learned','stale')):
        delta[f'{a}.{b}'] = np.array([r['forecast'][b]-r['forecast'][a] for r in rows])
    for a,b in (('adaptive','plan'),('adaptive','refresh'),('broad','single')):
        for field,sign in [('mse',-1),('walls',1)]:
            delta[f'{a}.{field}.{b}'] = np.array([
                sign*(r['policies'][a][field]-r['policies'][b][field]) for r in rows])
    assert tests.keys()==delta.keys()
    raw = {}
    for key,v in delta.items():
        w,l = np.count_nonzero(v>0),np.count_nonzero(v<0)
        check(dict(wins=w,losses=l,ties=32-w-l),tests[key])
        raw[key] = binomtest(w,w+l).pvalue if w+l else 1.
    # Independently evaluate all closed Bonferroni tests in the Holm family.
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
    for key,prefix in [('learning','learned.'),('steering','adaptive.')]:
        assert result[key]==all(v['gain'] for k,v in result['tests'].items() if k.startswith(prefix))
    assert result['passed']==(result['learning'] and result['steering'] and result['policies']['adaptive']['legacy_target'])
    print('Rebuilt 1,024 paths, matched storage, stopped-path forecasts, recovery and nine Holm tests.')


if __name__=='__main__':
    audit(Path(sys.argv[1]))
