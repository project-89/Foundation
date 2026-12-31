"""CB-003P. Sustained recovery and the price of elastic exchange at T=16."""
from math import comb

import numpy as np

from average_verdict import MEASURES, REPEATS, adjust, late, series
from exchange_paths import LIMIT, MODES, PUSH, STEP
from size_verdict import histories


def contrast(after, before, field):
    """Two-sided exact sign test, counting each matched preparation once."""
    direction = 1 if field=='held' else -1
    changes = [direction*(a[field]-b[field]) for a,b in zip(after,before,strict=True)]
    wins = sum(v>0 for v in changes)
    losses = sum(v<0 for v in changes)
    n = wins+losses
    tail = sum(comb(n,i) for i in range(min(wins,losses)+1))/2**n
    return dict(wins=wins,losses=losses,ties=len(changes)-n,p=min(1.,2*tail))


def split(group, history, mode):
    """Reconstruct the endpoint change from the drive and final K-S lag."""
    def field(name):
        return np.array([[[a['ledger'][name] for a in g['arms']]
                          for g in w['schedules']] for w in group])
    ordinary = field('integrated_wall')
    lag = field('lag_wall')
    divisor = 2 if mode=='elastic' else 1
    time = LIMIT*STEP
    def closing(a):
        return float((a[:,:,0]-a[:,:,2]).mean()/(2*PUSH*time*divisor))
    native, residual = closing(ordinary),closing(lag)
    k = history['series'][-1]['k']
    np.testing.assert_allclose(native+residual,k,atol=1e-12,rtol=0)
    return dict(drive_term=native,lag_term=residual,
                integrated_contrast=float((ordinary[:,:,2]-ordinary[:,:,0]).mean()),
                lag_contrast=float((lag[:,:,2]-lag[:,:,0]).mean()))


def evaluate(worlds,x,checks):
    assert [(w['batch'],w['rep']) for w in worlds]==[(b,i) for b in range(4) for i in range(8)]
    assert all([(g['name'],g['repeat']) for g in w['schedules']]==
               [(m,r) for m in MODES for r in REPEATS] for w in worlds)
    modes = {m:dict(repeats=series(worlds,m,x)) for m in MODES}
    result = dict(eligible=all(checks.values()),modes=modes)
    if not result['eligible']:
        return result
    for m,mode in modes.items():
        group = [dict(schedules=[g for g in w['schedules'] if g['name']==m]) for w in worlds]
        rows = [late(w,m,x) for w in worlds]
        history = histories(group,x)
        mode.update(starts=rows,history=history,split=split(group,history,m))
        mode.update({f:sum(r[f] for r in rows) for f in ('held','wide')})
        mode.update({f:sum(r[f] for r in rows)/len(rows)
                     for f in ('scatter','midpoint_sq','peak_gap','center_sq')})
        assert mode['held']==history['repeat_histogram'][2]==history['held_by_update'][-1]
        mode['target'] = mode['held']>=24 and all(r['legacy_counts'] for r in mode['repeats'].values())
    before,after = modes['full'],modes['elastic']
    tests = {f:contrast(after['starts'],before['starts'],f) for f in MEASURES}
    adjust(list(tests.values()))
    for f,test in tests.items():
        favorable = after[f]>before[f] if f=='held' else after[f]<before[f]
        test['gain'] = favorable and test['wins']>test['losses'] and test['adjusted']<=.05
    result.update(tests=tests,passed=after['target'] and tests['held']['gain'])
    return result
