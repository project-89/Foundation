"""CB-003U. Score predictions on stopped copies and recovery on untouched policy paths."""
from itertools import product

import numpy as np

from average_verdict import adjust
from interior_paths import WALL, stem
from interior_score import X, TOL, paired, panel
from observer_control import Controller
from observer_paths import ARMS, DELAYS
from surprise_score import score
from timing_score import FORKS, FIRST, LAST

PREDICTORS = ('stale','fresh','learned')
FORECAST_PAIRS = (('fresh','stale'),('learned','fresh'),('learned','stale'))
STEERING_PAIRS = (('adaptive','plan'),('adaptive','refresh'),('broad','single'))


def window(raw,r,k,a):
    return raw[stem(r,k,a)+'_8_post'][FIRST-8-1:LAST-8,WALL]


def decisions(raw,r,k,a):
    prefix = stem(r,k,a)
    live = raw[prefix+'_0_pre'][0]
    # The untreated initial partner already includes the external shock.
    old = raw[stem(r,k,'sham')+'_0_slow'][0]
    ctl = Controller(a,live,old,float(raw['j']))
    for d in DELAYS:
        part = f'{prefix}_{d}'
        new = ctl.step(d,raw[part+'_pre'][0],old)
        np.testing.assert_array_equal(new,raw[part+'_slow'][0])
        old = raw[part+'_slow'][-1]
    return ctl


def world_score(raw):
    policies,indices = {},{}
    for a in ARMS:
        late = np.stack([window(raw,r,k,a) for r,k in FORKS])
        result = score(late.reshape(2,2,9,2))
        result['instant'] = (abs(late-X)<TOL).all(axis=(0,2)).tolist()
        result['first_mse'] = float(np.mean((late[:,0]-X)**2))
        policies[a] = result
        if a not in ('coast4','coast8','single','sham'):
            controllers = [decisions(raw,r,k,a) for r,k in FORKS]
            indices[a] = [[c.indices[d] for d in DELAYS] for c in controllers]
            if a=='adaptive':
                adaptive = controllers
    # Each target is observed on the branch that stops at that decision.
    actual = np.array([[window(raw,r,k,f'coast{d}')[0].mean()-X for d in (4,8)] for r,k in FORKS])
    predictions,forecast = {},{}
    for key in PREDICTORS:
        est = np.array([[c.forecasts[d][key].mean() for d in (4,8)] for c in adaptive])
        predictions[key] = est.tolist()
        forecast[key] = float(np.mean((est-actual)**2))
    return dict(batch=int(raw['case'][3]),rep=int(raw['case'][4]),indices=indices,
                truth=actual.tolist(),predictions=predictions,policies=policies,forecast=forecast)


def evaluate(rows):
    assert [(r['batch'],r['rep']) for r in rows]==list(product(range(4),range(8)))
    data = {k:[r['policies'][k] for r in rows] for k in ARMS}
    policies = {}
    for key,group in data.items():
        policies[key] = dict(panel(group),mse=float(np.mean([v['mse'] for v in group])),
                             first_mse=float(np.mean([v['first_mse'] for v in group])),
                             instant=np.sum([v['instant'] for v in group],axis=0).tolist())
    forecast = {k:float(np.mean([v['forecast'][k] for v in rows])) for k in PREDICTORS}
    tests = {}
    for a,b in FORECAST_PAIRS:
        tests[f'{a}.{b}'] = paired([v['forecast'][b]-v['forecast'][a] for v in rows])
    for (a,b),field in product(STEERING_PAIRS,('mse','walls')):
        sense = -1 if field=='mse' else 1
        tests[f'{a}.{field}.{b}'] = paired(
            [sense*(x[field]-y[field]) for x,y in zip(data[a],data[b],strict=True)])
    adjust(list(tests.values()))
    for test in tests.values():
        test['gain'] = test['adjusted']<=.05 and test['wins']>test['losses'] and test['mean_change']>0
    learning = all(t['gain'] for k,t in tests.items() if k.startswith('learned.'))
    steering = all(t['gain'] for k,t in tests.items() if k.startswith('adaptive.'))
    passed = learning and steering and policies['adaptive']['legacy_target']
    return dict(starts=rows,policies=policies,forecast=forecast,tests=tests,
                learning=learning,steering=steering,passed=passed)
