"""CB-003T. Move delivery time while keeping the initial measurement and deadline fixed."""
from itertools import product

import numpy as np

from average_verdict import adjust
from interior_paths import KICKS, REPEATS, WALL, stem
from interior_score import X, TOL, paired, panel
from surprise_design import INSIDE, measure, sign
from surprise_score import score
from timing_paths import DELAYS

FORKS = list(product(REPEATS,KICKS))
FIRST = 12
LAST = 20
CONTROLS = ('fixed4','sham')


def decisions(raw,r,k):
    before = raw[r+'_settle_post'][-1]
    signals = {}
    for d in DELAYS:
        at = raw[stem(r,k,'sham')+f'_{d}_pre'][0]
        signals[d] = measure(at[WALL],before[INSIDE],at[INSIDE])
    assert signals[0]['interior']==0.
    picked = {f'fixed{d}':sign(signals[0]['wall']) for d in DELAYS}
    for d in DELAYS[1:]:
        for sensor in ('wall','interior'):
            picked[f'{sensor}{d}'] = sign(signals[d][sensor])
    return picked,signals


def arm(policy,polarity):
    return 'sham' if policy=='sham' else f'd{policy[-1]}_{polarity}'


def window(raw,r,k,a):
    # The last segment always starts at post-shock 4 regardless of treatment.
    return raw[stem(r,k,a)+'_4_post'][FIRST-4-1:LAST-4,WALL]


def world_score(raw):
    picks,signals = zip(*(decisions(raw,r,k) for r,k in FORKS))
    chosen = {p:[v[p] for v in picks] for p in picks[0]}
    assert all(chosen[f'fixed{d}']==chosen['fixed0'] for d in DELAYS)
    policies = {}
    for policy in ('sham',*chosen):
        late = np.stack([window(raw,r,k,arm(policy,v.get(policy)))
                         for (r,k),v in zip(FORKS,picks,strict=True)])
        result = score(late.reshape(2,2,9,2))
        result['instant'] = (abs(late-X)<TOL).all(axis=(0,2)).tolist()
        result['first_mse'] = float(np.mean((late[:,0]-X)**2))
        result['opposed'] = sum(v.get(policy)==s for v,s in zip(picks,('up','down')*2,strict=True))
        policies[policy] = result
    return dict(batch=int(raw['case'][3]),rep=int(raw['case'][4]),signals=signals,
                chosen=chosen,policies=policies)


def evaluate(rows):
    assert [(r['batch'],r['rep']) for r in rows]==list(product(range(4),range(8)))
    data = {k:[r['policies'][k] for r in rows] for k in rows[0]['policies']}
    policies = {}
    for key,group in data.items():
        policies[key] = dict(panel(group),mse=float(np.mean([v['mse'] for v in group])),
                             first_mse=float(np.mean([v['first_mse'] for v in group])),
                             instant=np.sum([v['instant'] for v in group],axis=0).tolist(),
                             opposed=sum(v['opposed'] for v in group))
    tests = {}
    for field,control in product(('mse','walls'),CONTROLS):
        sense = -1 if field=='mse' else 1
        tests[f'{field}.{control}'] = paired(
            [sense*(x[field]-y[field]) for x,y in zip(data['fixed0'],data[control],strict=True)])
    adjust(list(tests.values()))
    for test in tests.values():
        test['gain'] = test['adjusted']<=.05 and test['wins']>test['losses'] and test['mean_change']>0
    passed = all(t['gain'] for t in tests.values()) and policies['fixed0']['legacy_target']
    return dict(starts=rows,policies=policies,tests=tests,passed=passed)
