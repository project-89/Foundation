"""CB-003L. Matched changes in recovery, midpoint scatter and late spread."""
from math import comb

import numpy as np

from reliable_verdict import LIMIT, PUSH, TOL, score, stats

MODES = ('thin', 'full', 'elastic')
REPEATS = ('A', 'B')
WINDOW = slice(24, LIMIT+1)
MEASURES = ('held', 'scatter', 'peak_gap')


def paired(after, before, higher):
    """One directional comparison on independent starts. Discard exact ties."""
    wins = sum(a>b if higher else a<b for a,b in zip(after,before,strict=True))
    losses = sum(a<b if higher else a>b for a,b in zip(after,before,strict=True))
    n = wins+losses
    return dict(wins=wins, losses=losses, ties=len(after)-n,
                p=sum(comb(n,k) for k in range(wins,n+1))/2**n)


def adjust(tests):
    """Holm step-down over both comparisons and all three endpoints."""
    bound = 0.
    for i, test in enumerate(sorted(tests,key=lambda t:t['p'])):
        bound = max(bound, min(1.,(len(tests)-i)*test['p']))
        test['adjusted'] = bound


def series(worlds, mode, x):
    copies = {}
    for repeat in REPEATS:
        schedules = [next(s for s in w['schedules'] if (s['name'],s['repeat'])==(mode,repeat))
                     for w in worlds]
        records = [score(s,x,LIMIT) for s in schedules]
        counts = stats(records)
        batches = [sum(r['both'] for w,r in zip(worlds,records,strict=True) if w['batch']==b)
                   for b in range(4)]
        c = counts['counts']
        copies[repeat] = dict(endpoint=counts, batch_joint=batches,
                              legacy_counts=min(c['minus'],c['plus'])>=26 and c['both']>=24
                              and min(batches)>=4)
    return copies


def late(world, mode, x):
    groups = {(g['name'],g['repeat']):g for g in world['schedules']}
    # Errors in kick units. Do the strict threshold comparison before scaling.
    err = np.array([[a['wall_mean'][WINDOW] for a in groups[mode,r]['arms']]
                    for r in REPEATS])-x
    assert err.shape==(2,3,9)
    low, center, high = err.transpose(1,0,2)
    mid, gap = (low+high)/2, np.abs(low-high)/2
    far = np.maximum(abs(low),abs(high))
    np.testing.assert_allclose(abs(mid)+gap,far,atol=1e-14,rtol=0)
    held = (far<TOL).all(axis=1)
    assert held.tolist()==[score(groups[mode,r],x,LIMIT)['held'] for r in REPEATS]
    return dict(batch=world['batch'], rep=world['rep'], held=int(held.all()),
                scatter=float(np.mean((mid[0]-mid[1])**2)/(2*PUSH**2)),
                midpoint_sq=float(np.mean(mid**2)/PUSH**2),
                peak_gap=float(gap.max(axis=1).mean()/PUSH),
                wide=int(np.any(gap>=TOL)), center_sq=float(np.mean(center**2)/PUSH**2))


def evaluate(worlds, x, checks):
    assert [(w['batch'],w['rep']) for w in worlds]==[(b,i) for b in range(4) for i in range(8)]
    eligible = all(checks.values())
    modes = {m:dict(repeats=series(worlds,m,x)) for m in MODES}
    result = dict(eligible=eligible, modes=modes, comparisons={})
    if not eligible:
        return result
    for name, mode in modes.items():
        rows = [late(w,name,x) for w in worlds]
        mode['starts'] = rows
        mode.update({f:sum(r[f] for r in rows) for f in ('held','wide')})
        mode.update({f:sum(r[f] for r in rows)/len(rows)
                     for f in ('scatter','midpoint_sq','peak_gap','center_sq')})
        mode['target'] = mode['held']>=24 and all(t['legacy_counts'] for t in mode['repeats'].values())
    family = []
    for base, treatment in zip(MODES[:-1],MODES[1:],strict=True):
        before, after = modes[base], modes[treatment]
        tests = {}
        for f in MEASURES:
            tests[f] = paired([r[f] for r in after['starts']], [r[f] for r in before['starts']],
                              higher=f=='held')
            family.append(tests[f])
        improved = (after['held']>before['held'] and after['wide']<before['wide'] and
                    all(after[f]<before[f] for f in ('scatter','midpoint_sq','peak_gap')))
        result['comparisons'][treatment] = dict(base=base, tests=tests, directions=improved)
    adjust(family)
    for comp in result['comparisons'].values():
        comp['passed'] = comp['directions'] and all(t['adjusted']<=.05 for t in comp['tests'].values())
    return result
