"""After lock. Resolve a memory write into direct carry and subsequent K history."""
from itertools import product
from pathlib import Path
import json
import sys

import numpy as np

from average_paths import A, BLOCK, DEG, R, WALL
from filter_ledger import DT
from interior_design import HIGH, LOW, I, H, TREATMENTS
from interior_paths import REPEATS, KICKS, STEPS, stem
from interior_score import POLICIES, AT
from thickness_study import encode

HERE = Path(__file__).resolve().parent
OUT = HERE/'receipts/cb-003r'
DATA = HERE/'receipts/followup-003r.json'
FIG = HERE/'interior-003r.html'
DIRECT = (1-DT)**(32*np.arange(STEPS+1))


def channels(raw):
    """Use every internal live K substep, keeping the fork term separate."""
    branches = list(product(REPEATS,KICKS,TREATMENTS[1:]))
    def read(field):
        return np.stack([raw[stem(r,k,a)+'_'+field] for r,k,a in branches])
    pre,slow = read('pre'),read('slow')
    p = read('plaq').reshape(len(pre),STEPS,BLOCK,-1).mean(axis=2)
    drive = p@A.T
    drive[...,WALL] += float(raw['j'])
    # All observations gave intact, positive blocks as required by the gates.
    assert p.min()>0
    k,s = pre.copy(),slow[:,:-1].copy()
    block = np.zeros_like(k)
    for _ in range(32):
        block = (1-DT)*block+DT*k
        lag = k-s
        k,s = k+DT*(drive*R(k)-2*k/DEG-lag),s+DT*lag
    np.testing.assert_allclose(k,read('post'),atol=1e-12,rtol=0)
    # Accumulate the slow component caused by the recorded sequence of K.
    history = np.zeros_like(slow)
    for t in range(STEPS):
        history[:,t+1] = DIRECT[1]*history[:,t]+block[:,t]
    error = float(abs(history+DIRECT[None,:,None]*slow[:,0:1]-slow).max())
    assert error < 1e-12
    live = np.concatenate([pre[:,:1],k],axis=1)
    def split(x):
        a = x.reshape(4,2,2,STEPS+1,-1)
        return (a[:,:,0]-a[:,:,1])/2
    def project(x):
        return np.einsum('bpni,pi->bpn',split(x)[...,I],np.stack([HIGH,LOW]))
    radius = project(slow)[:,:,0:1]
    result = {}
    for key,vals in [('slow',slow),('live',live),('history',history)]:
        result[key] = project(vals)/radius
    np.testing.assert_allclose(result['slow']-result['history'],
                               np.broadcast_to(DIRECT,result['slow'].shape),atol=1e-11,rtol=0)
    result['walls'] = split(live)[...,WALL].mean(axis=-1)
    return error,result


def describe(out):
    summary = json.loads((out/'summary.json').read_bytes())
    r = summary['result']
    assert all(summary['checks'].values())
    parts,errors,impulses,lags,work,natural = [],[],[],[],[],[]
    for w,row in zip(summary['worlds'],r['starts'],strict=True):
        b,i = row['batch'],row['rep']
        with np.load(out/f'world-{b}-{i}.npz',allow_pickle=False) as f:
            raw = dict(f)
        error,values = channels(raw)
        errors.append(error)
        parts.append(values)
        for rep,kick in product(REPEATS,KICKS):
            name = stem(rep,kick,'prefix')
            old = raw[name+'_slow'][-1,I]-raw[name+'_post'][-1,I]
            natural.append(abs(old@HIGH))
        record = w['ledger']
        assert record['names']==[stem(r,k,a) for r,k,a in
                                 product(REPEATS,KICKS,('prefix',*TREATMENTS))]
        a = {k:np.array(v).reshape(4,6) for k,v in record['accounts'].items()}
        for key,group in [('wall_impulse8',impulses),('wall_lag8',lags)]:
            # Skip the prefix and sham before taking the two signed contrasts.
            _,_,up,down,weak_up,weak_down = a[key].T
            group.append(np.column_stack((up-down,weak_up-weak_down))/4)
        jumps = np.array(record['jump'])
        total = {k:v[:,0:1]+v[:,1:] for k,v in a.items()
                 if k not in ('initial_storage','wall_impulse8','wall_lag8','final_storage')}
        total.update(added=jumps,terminal=a['final_storage'][:,1:])
        np.testing.assert_allclose(total['rate_work']+jumps,total['terminal']+total['dissipation']+
                                   total['partner_loss']+total['correction'],atol=1e-12,rtol=0)
        work.append(total)
    # Report descriptive averages only. No extra hypothesis tests.
    curves = {k:np.stack([part[k] for part in parts]).mean(axis=1) for k in parts[0]}
    impulse,lag = [np.stack(x).mean(axis=1) for x in (impulses,lags)]
    np.testing.assert_allclose(impulse+lag,curves['walls'][:,:,AT+1],atol=1e-12,rtol=0)
    np.testing.assert_allclose(curves['walls'].mean(axis=0)[:,1:].T,r['measured'],atol=1e-13,rtol=0)
    budgets = {arm:{k:float(np.stack([w[k] for w in work])[:,:,j].mean())
                    for k in work[0]} for j,arm in enumerate(TREATMENTS)}
    radius = np.array([row['radius'] for row in r['starts']])
    prior = np.array([row['prior_lag'] for row in r['starts']])
    def stats(x):
        return dict(mean=float(np.mean(x)),median=float(np.median(x)),peak=float(np.max(x)))
    checks = {k:max(w['ledger'][k] for w in summary['worlds'])
              for k in ('residual','state_error','source_error','jump_error')}
    checks.update(history_error=max(errors),min_motion=min(w['ledger']['min_motion']
                                                          for w in summary['worlds']))
    return dict(direct=DIRECT.tolist(),prior_norm=stats(prior),absolute_projection=stats(natural),
                radius=stats(radius),checks=checks,accounts=budgets,
                impulse=impulse.mean(axis=0).tolist(),lag=lag.mean(axis=0).tolist(),
                measured={k:v.mean(axis=0).tolist() for k,v in curves.items()},
                predicted=np.vstack((np.zeros(2),r['predicted'])).T.tolist(),
                starts=curves['walls'][:,:,AT+1].tolist(),
                chosen_up=sum(row['chosen'].count('up') for row in r['starts']),
                policies={key:r['policies'][key] for key in POLICIES})


if __name__=='__main__':
    d = describe(OUT)
    html = (HERE/'interior_view.html.in').read_text().replace('/*DATA*/null',
             json.dumps(d,allow_nan=False,separators=(',',':')))
    if sys.argv[1:]==['create']:
        with DATA.open('xb') as f:
            f.write(encode(d))
        with FIG.open('xb') as f:
            f.write(html.encode())
    assert DATA.read_bytes()==encode(d) and FIG.read_bytes()==html.encode()
    print('Rebuilt the memory split, wall contrast, work balances and figure.')
