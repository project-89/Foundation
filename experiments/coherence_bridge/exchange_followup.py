"""CB-003P after lock. Describe the contributions to observed peak error."""
from pathlib import Path
import json
import sys

import numpy as np

from exchange_paths import MODES, PUSH
from filter_ledger import DT
from matched_balance import anchors
from reliable_verdict import TOL
from size_followup import describe
from thickness_study import encode

HERE = Path(__file__).resolve().parent
OUT = HERE/'receipts/cb-003p'
FIG = HERE/'exchange-003p.html'


def peak_balance(group, x, panel, result):
    """Each start contributes once. Use the earliest array index to break ties."""
    paths = np.array([[[a['wall_mean'] for a in s['arms']]
                      for s in w['schedules']] for w in group])
    low,_,high = ((paths[:,:,:,24:]-x)/PUSH).transpose(2,0,1,3).reshape(3,32,18)
    mid,gap = abs(low+high)/2,abs(high-low)/2
    far = np.maximum(abs(low),abs(high))
    np.testing.assert_allclose(far,mid+gap,atol=1e-14,rtol=0)
    np.testing.assert_allclose((low**2+high**2)/2,mid**2+gap**2,atol=1e-14,rtol=0)
    row = np.arange(32),np.argmax(far,axis=1)
    np.testing.assert_allclose(far[row]*PUSH,panel['history']['peak_cost'],atol=1e-14,rtol=0)
    terms = dict(mid=float(mid[row].mean()),gap=float(gap[row].mean()),
                 peak=float(far[row].mean()),mid_sq=float((mid[row]**2).mean()),
                 gap_sq=float((gap[row]**2).mean()),cross=float((2*mid[row]*gap[row]).mean()),
                 peak_sq=float((far[row]**2).mean()),
                 mean_pushed_sq=float(((low**2+high**2)/2).mean()),
                 mean_mid_sq=float((mid**2).mean()),mean_gap_sq=float((gap**2).mean()))
    np.testing.assert_allclose(terms['mid_sq']+terms['gap_sq']+terms['cross'],terms['peak_sq'],
                               atol=1e-14,rtol=0)
    np.testing.assert_allclose(terms['mean_mid_sq'],panel['midpoint_sq'],atol=1e-14,rtol=0)
    result['peak_balance'] = terms
    return far


def wall_check(group, x, result):
    """Stricter diagnostic. Evaluate each physical edge instead of their mean."""
    walls = np.array([[[a['walls'][24:] for a in g['arms']] for g in w['schedules']]
                      for w in group])-x
    assert walls.shape==(32,2,3,9,2)
    avg = walls.mean(axis=-1)
    half = abs(walls[...,0]-walls[...,1])/2
    np.testing.assert_allclose(abs(walls).max(axis=-1),abs(avg)+half,atol=1e-14,rtol=0)
    inside = (abs(walls)<TOL).all(axis=(3,4))
    pair = inside[:,:,::2].all(axis=2)
    all_walls = pair.all(axis=1)
    means = (abs(avg[:,:,::2])<TOL).all(axis=(1,2,3))
    assert np.all(~all_walls|means) and int(means.sum())==result['events']['held']
    result['edges'] = dict(both_repeats=int(all_walls.sum()),each_repeat=pair.sum(axis=0).tolist(),
                           mean_only=int((means&~all_walls).sum()),center=int(inside[:,:,1].sum()),
                           ever_below=(avg<=-TOL).any(axis=(1,3)).sum(axis=0).tolist(),
                           ever_above=(avg>=TOL).any(axis=(1,3)).sum(axis=0).tolist())
    result['curve']['edges'] = (abs(walls[:,:,::2])<TOL).all(
        axis=(1,2,4)).cumprod(axis=1).sum(axis=0).tolist()
    assert result['curve']['edges'][-1]==result['edges']['both_repeats']


def compute(out):
    s = json.loads((out/'summary.json').read_bytes())
    assert s['result']['eligible']
    x = float(anchors()[1][0])
    detail, peaks = {}, []
    for mode in MODES:
        group = [dict(schedules=[g for g in w['schedules'] if g['name']==mode])
                 for w in s['worlds']]
        panel = s['result']['modes'][mode]
        result = describe(panel,group,x)
        wall_check(group,x,result)
        peaks.append(peak_balance(group,x,panel,result))
        accounts = [a['ledger'] for w in group for g in w['schedules'] for a in g['arms']]
        work = result['work']
        for key in ('storage','loss','correction','integrated_wall','lag_wall'):
            work[key] = float(np.mean([a[key] for a in accounts]))
        work['min_passivity_margin'] = min(
            a['rate_work']-a['storage']-DT*a['norm_in']/2 for a in accounts)
        assert work['min_passivity_margin']>=-1e-12
        np.testing.assert_allclose(work['rate_work'],sum(work[key] for key in
                                   ('storage','dissipation','loss','correction')),atol=1e-12,rtol=0)
        result['curve']['memory'] = [100*v['a'] for v in panel['history']['series']]
        detail[mode] = result
    assert detail['full']['work']['launch']==detail['elastic']['work']['launch']
    for result in detail.values():
        work = result['work']
        work['max_abs_launch'] = max(map(abs,work.pop('launch')))

    # Check changes at the two outcomes' own limiting times. Both use the
    # same start, repeat and update at each evaluated point.
    control,elastic = peaks
    row = np.arange(32)
    delta = elastic-control
    lower = delta[row,control.argmax(axis=1)]
    upper = delta[row,elastic.argmax(axis=1)]
    change = elastic.max(axis=1)-control.max(axis=1)
    assert (lower<=change+1e-14).all() and (change<=upper+1e-14).all()
    return dict(modes=detail,peak_change=dict(at_control=float(lower.mean()),
                observed=float(change.mean()),at_elastic=float(upper.mean()),
                smaller=int((change<0).sum()),larger=int((change>0).sum())))


def chart(detail):
    return json.dumps({k:v['curve'] for k,v in detail['modes'].items()},
                      allow_nan=False,separators=(',',':'))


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
            print('Verified paired release curves, work and limiting errors.')
