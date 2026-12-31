"""CB-003O. Original late-stay rule, conditional on the two preparation panels."""
import numpy as np

from average_verdict import MEASURES, REPEATS, WINDOW, adjust, late, paired, series
from reliable_verdict import LIMIT, PUSH, TOL
from size_design import INDEX
from size_paths import PERIODS, STEP


def histories(group, x):
    """Keep return, common bias, release variance and persistence separate."""
    error = np.array([[[a['wall_mean'] for a in s['arms']] for s in w['schedules']]
                      for w in group])-x
    assert error.shape==(32,2,3,LIMIT+1)
    low,center,high = error.transpose(2,0,1,3)
    mid = (low+high)/2
    gap = np.abs(high-low)/2
    far = np.maximum(abs(low),abs(high))
    np.testing.assert_allclose(abs(mid)+gap,far,atol=1e-14,rtol=0)
    fits = []
    for t in range(1,LIMIT+1):
        a = float((high[:,:,t]-low[:,:,t]).mean()/(2*PUSH))
        b = float(center[:,:,t].mean())
        q = float(np.mean((center[:,0,t]-center[:,1,t])**2)/2)
        # Descriptive finite-horizon quantities, with no stationarity assumption.
        fits.append(dict(update=t, a=a, b=b, Q=q, k=(1-a)/(STEP*t), D=q/(2*STEP*t),
                         midpoint=float(mid[:,:,t].mean()), half_gap=float(gap[:,:,t].mean()),
                         joint=int((far[:,:,t]<TOL).sum()),center=int((abs(center[:,:,t])<TOL).sum()),
                         joint_both=int((far[:,:,t]<TOL).all(axis=1).sum())))
    hit = far[:,:,WINDOW]<TOL
    by_repeat = hit.all(axis=2)
    passed = by_repeat.sum(axis=1)
    mid_peak = abs(mid[:,:,WINDOW]).max(axis=(1,2))
    gap_peak = gap[:,:,WINDOW].max(axis=(1,2))
    cost = far[:,:,WINDOW].max(axis=(1,2))
    # Each start gets one category across both releases and all nine checks.
    mid_only = mid_peak>=TOL
    gap_only = gap_peak>=TOL
    failure = cost>=TOL
    assert np.array_equal(failure,passed<2)
    misses = dict(mid=int((mid_only&~gap_only).sum()),gap=int((~mid_only&gap_only).sum()),
                  both=int((mid_only&gap_only).sum()),combined=int((failure&~mid_only&~gap_only).sum()))
    assert sum(misses.values())==int(failure.sum())
    center_ok = abs(center)<TOL
    return dict(series=fits, repeat_histogram=np.bincount(passed,minlength=3).tolist(),
                misses=misses, center_late=int(center_ok[:,:,WINDOW].all(axis=2).sum()),
                center_all=int(center_ok[:,:,1:].all(axis=2).sum()),
                held_by_update=hit.all(axis=1).cumprod(axis=1).sum(axis=0).tolist(),
                peak_cost=cost.tolist(),peak_mid=mid_peak.tolist(),peak_half_gap=gap_peak.tolist())


def evaluate(worlds,x,checks):
    assert [(w['period'],w['batch'],w['rep']) for w in worlds]==INDEX
    assert all([g['repeat'] for g in w['schedules']]==list(REPEATS) for w in worlds)
    groups = [[w for w in worlds if w['period']==t] for t in PERIODS]
    sizes = [dict(period=t,repeats=series(group,'full',x))
             for t,group in zip(PERIODS,groups,strict=True)]
    result = dict(eligible=all(checks.values()),sizes=sizes)
    if not result['eligible']:
        return result
    for box,group in zip(sizes,groups,strict=True):
        rows = [late(w,'full',x) for w in group]
        history = histories(group,x)
        box.update(starts=rows,history=history)
        box.update({f:sum(r[f] for r in rows) for f in ('held','wide')})
        box.update({f:sum(r[f] for r in rows)/len(rows)
                    for f in ('scatter','midpoint_sq','peak_gap','center_sq')})
        assert box['held']==history['repeat_histogram'][2]==history['held_by_update'][-1]
        box['target'] = box['held']>=24 and all(r['legacy_counts'] for r in box['repeats'].values())
    small,large = sizes
    tests = {f:paired([r[f] for r in large['starts']],[r[f] for r in small['starts']],f=='held')
             for f in MEASURES}
    adjust(list(tests.values()))
    for f,comparison in tests.items():
        better = large[f]>small[f] if f=='held' else large[f]<small[f]
        comparison['passed'] = better and comparison['adjusted']<=.05
    result.update(tests=tests,passed=large['target'] and tests['held']['passed'])
    return result
