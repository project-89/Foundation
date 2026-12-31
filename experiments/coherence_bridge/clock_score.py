"""CB-003W. One vote per preparation including both signs and both releases."""
from itertools import product

import numpy as np

from average_verdict import adjust
from interior_score import X, TOL, paired, panel
from observer_score import window
from clock_control import FIXED, TIMES
from strength_paths import OTHER
from surprise_score import score
from timing_score import FORKS

CONTROLS = (*FIXED,'plan','swap')
ARMS = (*FIXED,'adaptive','plan','swap')


def choices(raw):
    # The swap observer gets only the other release's trigger at that instant.
    chosen = {key:[d]*4 for key,d in zip(FIXED,TIMES,strict=True)}
    for clock in ('adaptive','plan'):
        chosen[clock] = [int(raw[f'{r}_{k}_{clock}']) for r,k in FORKS]
    chosen['swap'] = [int(raw[f'{OTHER[r]}_{k}_adaptive']) for r,k in FORKS]
    return chosen


def selected(raw,times):
    # Each choice selects one entire fixed path, including all its later checks.
    return np.stack([window(raw,r,k,f'f{t}') for (r,k),t in zip(FORKS,times,strict=True)])


def world_score(raw):
    policies,chosen = {},choices(raw)
    for a,times in chosen.items():
        late = selected(raw,times)
        result = score(late.reshape(2,2,9,2))
        result['instant'] = (abs(late-X)<TOL).all(axis=(0,2)).tolist()
        result['first_mse'] = float(np.mean((late[:,0]-X)**2))
        policies[a] = result
    return dict(batch=int(raw['case'][3]),rep=int(raw['case'][4]),chosen=chosen,policies=policies)


def evaluate(rows):
    assert [(r['batch'],r['rep']) for r in rows]==list(product(range(4),range(8)))
    data = {k:[r['policies'][k] for r in rows] for k in ARMS}
    policies = {}
    for key,group in data.items():
        policies[key] = dict(panel(group),mse=float(np.mean([v['mse'] for v in group])),
                             first_mse=float(np.mean([v['first_mse'] for v in group])),
                             instant=np.sum([v['instant'] for v in group],axis=0).tolist())
    tests = {}
    for b,field in product(CONTROLS,('mse','walls')):
        sense = -1 if field=='mse' else 1
        tests[f'adaptive.{field}.{b}'] = paired(
            [sense*(x[field]-y[field]) for x,y in zip(data['adaptive'],data[b],strict=True)])
    adjust(list(tests.values()))
    for t in tests.values():
        t['gain'] = t['adjusted']<=.05 and t['wins']>t['losses'] and t['mean_change']>0
    passed = all(t['gain'] for t in tests.values()) and policies['adaptive']['legacy_target']
    return dict(starts=rows,policies=policies,tests=tests,passed=passed)
