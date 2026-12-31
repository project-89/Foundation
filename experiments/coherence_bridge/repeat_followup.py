"""CB-003K. Descriptive accounting after the lock. No new tests or decisions."""
import json
from pathlib import Path
import sys

import numpy as np

from reliable_verdict import PUSH, TOL, score
from repeat_verdict import PAIRS, POINTS
from thickness_study import encode

HERE = Path(__file__).resolve().parent
OUT = HERE/'receipts/cb-003k'
FIG = HERE/'repeat-003k.html'


def partition(row):
    """Signed products in DriftPartition.lean. Keep negative estimates."""
    left, right = np.array(PAIRS).T
    first, second = np.array(row['a']), np.array(row['b'])
    a, b, c, d = first[left], second[left], first[right], second[right]
    total = (a*a+b*b+c*c+d*d)/4
    within = ((a-b)**2+(c-d)**2)/4
    matched = (a-c)*(b-d)/2
    shared = (a*d+c*b)/2
    same = 2*within
    swapped = ((a-d)**2+(c-b)**2)/2
    np.testing.assert_allclose(total, within+matched+shared, rtol=0, atol=1e-15)
    np.testing.assert_allclose(swapped-same, 2*matched, rtol=0, atol=1e-15)
    np.testing.assert_allclose([total.mean(), within.mean(), matched.mean(), (matched+shared).mean()],
                               [row['observed_mse'], row['noise_mse'], row['contrast_cross']/2,
                                row['cross_mse']], rtol=0, atol=1e-15)
    return dict(observed=float(total.mean()), release=float(within.mean()),
                matched=float(matched.mean()), shared=float(shared.mean()),
                same_rmse=float(np.sqrt(same.mean())), swapped_rmse=float(np.sqrt(swapped.mean())),
                opposite=int(sum(first*second<0)), ties=int(sum(first*second==0)))


def recover(worlds, x, result):
    """Repeat joint and sustained returns on the same named starts."""
    hits, batches = {}, {}
    for name in ('A','B'):
        rows = [score(next(s for s in w['schedules'] if s['name']==name), x, 32) for w in worlds]
        lo, _, hi = np.array([r['errors'] for r in rows]).T
        mid, gap = np.abs(lo+hi)/2, np.abs(lo-hi)/2
        np.testing.assert_allclose(mid+gap, np.maximum(abs(lo),abs(hi)), rtol=0, atol=1e-15)
        joint = np.array([r['both'] for r in rows])
        held = np.array([r['held'] for r in rows])
        np.testing.assert_array_equal(joint, mid+gap<TOL)
        counts = result['recovery'][name]['32']['counts']
        assert joint.sum()==counts['both'] and held.sum()==counts['held']
        batches[name] = [int(sum(joint[i] for i,w in enumerate(worlds) if w['batch']==b))
                         for b in range(4)]
        hits[name] = dict(joint=joint, held=held, closer=gap<TOL,
                          gap_only=(gap>=TOL)&(mid<TOL), midpoint_only=(mid>=TOL)&(gap<TOL),
                          both_out=(mid>=TOL)&(gap>=TOL), combined=(mid<TOL)&(gap<TOL)&~joint)
        assert sum(int(hits[name][k].sum()) for k in ('joint','gap_only','midpoint_only',
                                                       'both_out','combined')) == len(worlds)
    comparison = dict(batch_joint=batches)
    for metric in hits['A']:
        a, b = hits['A'][metric], hits['B'][metric]
        comparison[metric] = dict(A=int(sum(a)), B=int(sum(b)), both=int(sum(a&b)),
                                  changed=int(sum(a^b)), neither=int(sum(~(a|b))))
    return comparison


def recenter(worlds, x):
    """Best possible additive corrections to recorded paths, using hindsight.

    Shape is start × release × late update × pushed arm. A single launch
    offset must cover every value for that start. The time profile can vary
    with update but must work on both releases. The final bound lets each
    release have its own correction at every update. No dynamics are rerun.
    """
    paths = []
    for w in worlds:
        by_name = {s['name']:s['arms'] for s in w['schedules']}
        paths.append([[by_name[name][i]['wall_mean'][24:33] for i in (0,2)]
                      for name in ('A','B')])
    err = np.array(paths).transpose(0,1,3,2)-x
    assert err.shape==(32,2,9,2)

    def possible(axes):
        lo, hi = (f(err,axis=axes,keepdims=True) for f in (np.min,np.max))
        width = hi-lo < 2*TOL
        centered = np.abs(err-(lo+hi)/2) < TOL
        np.testing.assert_array_equal(width,centered.all(axis=axes,keepdims=True))
        return width.all(axis=(1,2,3))

    actual = (np.abs(err)<TOL).all(axis=(1,2,3))
    fixed, timed, separate = (possible(axes) for axes in [(1,2,3),(1,3),(3,)])
    assert np.all((actual<=fixed)&(fixed<=timed)&(timed<=separate))
    each = (np.ptp(err,axis=3)<2*TOL).all(axis=2)
    np.testing.assert_array_equal(separate,each.all(axis=1))
    return dict(actual=int(actual.sum()), common_constant=int(fixed.sum()),
                common_by_time=int(timed.sum()), separate_by_time=int(separate.sum()),
                separate_by_time_A=int(each[:,0].sum()), separate_by_time_B=int(each[:,1].sum()))


def compute(directory):
    s = json.loads((directory/'summary.json').read_bytes())
    result = s['result']
    assert result['eligible']
    x = json.loads((HERE/'inputs/starts-003k.json').read_bytes())['x']
    parts, panels = {}, {}
    for u in POINTS:
        row = result['series'][str(u)]
        parts[str(u)] = partition(row)
        panels[str(u)] = {k:row[k] for k in ('a','b','drive','same_order','same_sign',
                                              'drive_order','drive_sign')}
    recovery = recover(s['main']['worlds'],x,result)
    bounds = recenter(s['main']['worlds'],x)
    assert bounds['actual']==recovery['held']['both']
    return (dict(mse=parts, recovery=recovery, hindsight=bounds),
            dict(h=PUSH, pairs=PAIRS, series=panels, adjusted=result['holm_p'], bounds=bounds))


if __name__=='__main__':
    details, view = compute(OUT)
    if len(sys.argv)==1:
        sys.stdout.buffer.write(encode(details))
    else:
        head, rest = FIG.read_text().split('const data=',1)
        old, tail = rest.split(';',1)
        text = json.dumps(view,allow_nan=False,separators=(',',':'))
        if sys.argv[1]=='write':
            FIG.write_text(head+'const data='+text+';'+tail)
        else:
            assert sys.argv[1]=='verify' and text==old
            print('Reproduced all figure inputs from the locked summary.')
