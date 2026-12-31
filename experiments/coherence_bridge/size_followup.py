"""CB-003O descriptive breakdown. No further hypothesis tests or selection."""
from pathlib import Path
import json
import sys

import numpy as np

from matched_balance import anchors
from reliable_verdict import LIMIT, PUSH, TOL
from thickness_study import encode

HERE = Path(__file__).resolve().parent
OUT = HERE/'receipts/cb-003o'
FIG = HERE/'size-003o.html'


def shared_shifts(errors):
    """Best possible constant or time-varying translation of recorded rows.

    Input axes are start, repeat, sign and time. Each start's permissible
    shift at one time is an open interval. The right limits at all lower
    endpoints suffice (CommonShift.lean). Retain maximal intersections of
    covered starts across times. A subset can never do better later.
    """
    lo = errors.max(axis=(1,2))-TOL
    hi = errors.min(axis=(1,2))+TOL

    def groups(lower,upper):
        return {frozenset(np.flatnonzero((lower<=v)&(v<upper))) for v in lower}

    constant = max(map(len,groups(lo.max(axis=1),hi.min(axis=1))))
    possible = {frozenset(range(len(errors)))}
    pointwise = []
    for lower,upper in zip(lo.T,hi.T,strict=True):
        sets = groups(lower,upper)
        pointwise.append(max(map(len,sets)))
        options = {a & b for a in possible for b in sets}
        possible = set()
        for group in sorted(options,key=len,reverse=True):
            if not any(group<=previous for previous in possible):
                possible.add(group)
    optimal = sorted(max(possible,key=lambda g:(len(g),sorted(g))))
    if optimal:
        shift = (lo[optimal].max(axis=0)+hi[optimal].min(axis=0))/2
        assert (abs(errors[optimal]-shift)<TOL).all()
    assert constant<=len(optimal)<=min(pointwise)
    return dict(constant=constant,time_varying=len(optimal),pointwise=pointwise)


def translation_bounds(errors):
    """All choices here have access to future data. No trajectory changes."""
    grouped = [shared_shifts(part) for part in np.split(errors,4)]
    return dict(global_panel=shared_shifts(errors),
                batch_constant=[v['constant'] for v in grouped],
                batch_varying=[v['time_varying'] for v in grouped],
                start_constant=int((np.ptp(errors,axis=(1,2,3))<2*TOL).sum()),
                start_varying=int((np.ptp(errors,axis=(1,2))<2*TOL).all(axis=1).sum()),
                repeat_varying=int((np.ptp(errors,axis=2)<2*TOL).all(axis=(1,2)).sum()))


def describe(box, worlds, x):
    """Separate late dropouts, repeat disagreements and terminal recoveries."""
    hist = box['history']
    paths = np.array([[[a['wall_mean'] for a in g['arms']] for g in w['schedules']]
                      for w in worlds])-x
    assert paths.shape==(32,2,3,LIMIT+1)
    low,center,high = paths.transpose(2,0,1,3)
    far = np.maximum(abs(low),abs(high))
    at = (far<TOL).all(axis=1)
    stays = np.logical_and.accumulate(at[:,24:],axis=1)
    np.testing.assert_array_equal(stays.sum(axis=0),hist['held_by_update'])
    end,begin,held = at[:,-1],at[:,24],stays[:,-1]
    assert not (held&~(begin&end)).any()
    lost = int((begin&~held).sum())
    back = int((~held&end).sum())
    low_miss = (abs(low[:,:,24:])>=TOL).any(axis=(1,2))
    high_miss = (abs(high[:,:,24:])>=TOL).any(axis=(1,2))
    assert np.array_equal(low_miss|high_miss,~held)
    misses = dict(minus_only=int((low_miss&~high_miss).sum()),
                  plus_only=int((high_miss&~low_miss).sum()),both=int((low_miss&high_miss).sum()))
    holds = [v['endpoint']['counts']['held'] for v in box['repeats'].values()]
    assert sum(holds)==2*box['held']+hist['repeat_histogram'][1]
    # A snapshot treats re-entry as success. Cumulative stay is absorbing.
    curve = dict(snapshot=at[:,24:].sum(axis=0).tolist(),stayed=hist['held_by_update'],
                 pushed=[row['joint_both'] for row in hist['series']],
                 wandering=[float(np.sqrt(row['Q'])) for row in hist['series']],
                 gap=[row['half_gap'] for row in hist['series']])
    assert curve['snapshot']==curve['pushed'][23:]
    spread = np.sqrt(center[:,:,1:].var(axis=1,ddof=1).mean(axis=0))
    np.testing.assert_allclose(spread,curve['wandering'],atol=1e-15,rtol=0)
    peak = np.array(hist['peak_cost'])
    assert np.array_equal(peak<TOL,held)
    both_peaks = np.array(hist['peak_mid'])+np.array(hist['peak_half_gap'])
    # Counting separate maxima as simultaneous overstates some failures.
    overcount = int((held&(both_peaks>=TOL)).sum())
    result = dict(begin=int(begin.sum()),escaped=lost, later_inside=back, final=int(end.sum()),
                  held=int(held.sum()),direction_misses=misses,
                  median_peak=float(np.median(peak)/PUSH), false_misses_separate_peaks=overcount)
    ledgers = [a['ledger'] for w in worlds for g in w['schedules'] for a in g['arms']]
    assert len(ledgers)==192
    work = {k:float(np.mean([p[k] for p in ledgers])) for k in
            ('support','source_in','source_out','switch_work','weighted','rate_work','dissipation')}
    work['max_residual'] = max(p['max_residual'] for p in ledgers)
    work['launch'] = [p['launch_transfer'] for p in ledgers]
    for w in worlds:
        expected = np.array([-1.,0.,1.])*20*w['schedules'][0]['j']*PUSH
        for g in w['schedules']:
            transfers = [a['ledger']['launch_transfer'] for a in g['arms']]
            np.testing.assert_allclose(transfers,expected,rtol=0,atol=1e-15)
    np.testing.assert_allclose(work['support'],work['source_in']-work['source_out'],atol=1e-12)
    bounds = translation_bounds(paths[:,:,::2,24:])
    assert bounds['repeat_varying']==32-box['wide']
    return dict(events=result,work=work,curve=curve,translations=bounds)


def compute(out):
    s = json.loads((out/'summary.json').read_bytes())
    assert s['result']['eligible']
    x = float(anchors()[1][0])
    results = {}
    for box in s['result']['sizes']:
        period = box['period']
        group = [w for w in s['worlds'] if w['period']==period]
        results[str(period)] = describe(box,group,x)
    assert results['8']['work']['launch']==results['16']['work']['launch']
    for v in results.values():
        v['work']['max_abs_launch'] = max(map(abs,v['work'].pop('launch')))
    return results


def chart(detail):
    return json.dumps({k:v['curve'] for k,v in detail.items()},allow_nan=False,separators=(',',':'))


if __name__=='__main__':
    detail = compute(OUT)
    if len(sys.argv)==1:
        sys.stdout.buffer.write(encode(detail))
    else:
        head, rest = FIG.read_text().split('const data=',1)
        old, tail = rest.split(';',1)
        text = chart(detail)
        if sys.argv[1]=='write':
            FIG.write_text(head+'const data='+text+';'+tail)
        else:
            assert sys.argv[1]=='verify' and text==old
            print('Verified all chart series from repeated release histories.')
