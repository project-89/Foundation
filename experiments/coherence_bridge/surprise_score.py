"""CB-003S. Compare causal selectors with a prior commitment and no intervention."""
from itertools import product

import numpy as np

from average_verdict import adjust
from interior_design import I
from interior_paths import KICKS, REPEATS, WALL, stem
from interior_score import AT, X, paired, panel, stayed
from surprise_design import INSIDE, RADII, SENSORS, SIGNS, measure, plan, sign


def score(walls):
    return dict(stayed(walls),mse=float(np.mean((walls-X)**2)))


def blind_bound(arms):
    """Hindsight extrema, separately per metric. Neither is a deployable policy."""
    # One sign per repeat must cover both surprises. Enumerate all four possibilities.
    candidates = [score(np.stack([arms[a][0],arms[b][1]])) for a,b in product(SIGNS,repeat=2)]
    return dict(walls=max(v['walls'] for v in candidates),mse=min(v['mse'] for v in candidates))


def world_score(raw):
    forks = list(product(REPEATS,KICKS))
    before = np.stack([raw[r+'_settle_post'][-1] for r,_ in forks])
    live = np.stack([raw[stem(r,k,'gap_post')][-1] for r,k in forks])
    slow = np.stack([raw[stem(r,k,'gap_slow')][-1] for r,k in forks])
    observed = [measure(y[WALL],x[INSIDE],y[INSIDE]) for x,y in zip(before,live,strict=True)]
    chosen = {sensor:[sign(p[sensor]) for p in observed] for sensor in SENSORS}
    chosen['plan'] = [plan(x[WALL]) for x in before]
    assert chosen['plan'][::2] == chosen['plan'][1::2]

    def late(arm):
        return np.stack([raw[stem(r,k,arm)+'_post'][AT:,WALL] for r,k in forks]).reshape(2,2,9,2)
    policies = dict(sham=score(late('sham')))
    bounds = {}
    for size in RADII:
        arms = {s:late(f'{size}_{s}') for s in SIGNS}
        bounds[size] = blind_bound(arms)
        for rule,picks in chosen.items():
            mask = (np.array(picks).reshape(2,2,1,1)=='up')
            positions = np.where(mask,arms['up'],arms['down'])
            policies[f'{size}_{rule}'] = score(positions)
    lag = np.linalg.norm((slow-live)[:,I],axis=1)
    return dict(batch=int(raw['case'][3]),rep=int(raw['case'][4]),prior_lag=lag.tolist(),
                before=before[::2,WALL].tolist(),signals=observed,chosen=chosen,
                policies=policies,blind_bounds=bounds)


def evaluate(rows):
    assert [(r['batch'],r['rep']) for r in rows]==list(product(range(4),range(8)))
    data = {k:[r['policies'][k] for r in rows] for k in rows[0]['policies']}
    policies = {k:dict(panel(v),mse=float(np.mean([p['mse'] for p in v]))) for k,v in data.items()}
    tests, decisions, bounds = {}, {}, {}
    for a in RADII:
        b = [r['blind_bounds'][a] for r in rows]
        bounds[a] = dict(walls=sum(v['walls'] for v in b),mse=float(np.mean([v['mse'] for v in b])))
        assert bounds[a]['walls'] >= policies[a+'_plan']['walls']
        assert bounds[a]['mse'] <= policies[a+'_plan']['mse']
        for sensor,field,control in product(SENSORS,('mse','walls'),('plan','sham')):
            key = f'{a}_{sensor}'
            other = 'sham' if control=='sham' else a+'_plan'
            direction = -1 if field=='mse' else 1
            tests[f'{key}.{field}.{control}'] = paired(
                [direction*(v[field]-c[field]) for v,c in zip(data[key],data[other],strict=True)])
    adjust(list(tests.values()))
    for test in tests.values():
        test['gain'] = test['adjusted']<=.05 and test['wins']>test['losses'] and test['mean_change']>0
    for size,sensor in product(RADII,SENSORS):
        key = f'{size}_{sensor}'
        d = {field:all(tests[f'{key}.{field}.{c}']['gain'] for c in ('plan','sham'))
             for field in ('mse','walls')}
        d['passed'] = d['mse'] and d['walls'] and policies[key]['legacy_target']
        decisions[key] = d
    return dict(starts=rows,policies=policies,blind_bounds=bounds,tests=tests,decisions=decisions,
                passed=decisions['large_wall']['passed'])
