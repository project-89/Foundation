"""CB-003W. When could timing actually change a recovery?

Descriptive only. A history is a release/sign path within one start.
The registered sign tests retain exactly one vote per preparation.
"""
import json
from pathlib import Path
import sys

import numpy as np

from clock_score import ARMS, CONTROLS, FIXED, FORKS, TIMES, choices, selected
from interior_score import TOL, X
from strength_followup import breakdown
from strength_limits import bound
from thickness_study import encode, manifest

HERE = Path(__file__).resolve().parent
OUT = HERE/'receipts/cb-003w'


def opportunity(ys,center):
    """Compare whole fixed paths without selecting individual observations."""
    if center:
        ys = {a:y.mean(axis=-1,keepdims=True) for a,y in ys.items()}
    fixed = np.stack([ys[a] for a in FIXED],axis=1)
    passed = {a:abs(y-X).max(axis=(2,3))<TOL for a,y in ys.items()}
    options = np.stack([passed[a] for a in FIXED],axis=-1).sum(axis=-1)
    n = np.bincount(options.ravel(),minlength=5)
    changeable = (options>0)&(options<4)
    answer = bound(fixed)
    assert int(n[0])==answer['no_saved_success']
    wins = {a:int((changeable&good).sum()) for a,good in passed.items()}
    for a,good in passed.items():
        assert wins[a]+n[4]==good.sum()
    return dict(**answer,options=n.tolist(),changeable=int(changeable.sum()),wins=wins)


def summarize():
    assert manifest(OUT)==(OUT/'SHA256SUMS').read_text()
    data = json.loads((OUT/'summary.json').read_bytes())
    assert all(data['checks'].values())
    result,worlds = data['result'],data['worlds']
    policies = result['policies']
    paths,dates = [],[]
    for w,s in zip(worlds,result['starts'],strict=True):
        with np.load(OUT/'world-{batch}-{rep}.npz'.format(**w),allow_pickle=False) as f:
            raw = dict(f)
        chosen = choices(raw)
        assert chosen==s['chosen']
        paths.append([selected(raw,chosen[a]) for a in ARMS])
        dates.append([chosen[a] for a in ARMS])
    ys = dict(zip(ARMS,np.stack(paths).transpose(1,0,2,3,4),strict=True))
    clocks = dict(zip(ARMS,np.stack(dates).transpose(1,0,2),strict=True))
    live = clocks['adaptive']
    np.testing.assert_array_equal(live[:,[2,3,0,1]],clocks['swap'])
    metrics,counts,work = {},{},{}
    for a in ARMS:
        metrics[a] = breakdown(ys[a],policies[a])
        counts[a] = [int((clocks[a]==d).sum()) for d in TIMES]
        parts = [world['ledger']['paths'][f'{r}_{k}_f{d}']
                 for world,ts in zip(worlds,clocks[a],strict=True)
                 for (r,k),d in zip(FORKS,ts,strict=True)]
        work[a] = {f:float(np.mean([p[f] for p in parts])) for f in
                   ('rate_work','weighted','source_net','terminal','reset_distance','write')}
        work[a]['shock_abs'] = float(np.mean([abs(p['shock_transfer']) for p in parts]))
        work[a]['mean_inputs'] = np.mean([p['jumps'] for p in parts],axis=0).tolist()
    paired = {}
    active = ys['adaptive']
    good = abs(active-X).max(axis=(2,3))<TOL
    for a in CONTROLS:
        same = clocks[a]==live
        y = ys[a]
        np.testing.assert_array_equal(active[same],y[same])
        other = abs(y-X).max(axis=(2,3))<TOL
        paired[a] = dict(changed=int((~same).sum()),changed_starts=int((~same).any(axis=1).sum()),
                         earlier=int((live<clocks[a]).sum()),later=int((live>clocks[a]).sum()),
                         saved=int((good&~other).sum()),lost=int((other&~good).sum()),
                         both_fail=int((~good&~other).sum()))
    checks = {k:max(w['ledger'][k] for w in worlds) for k in
              ('residual','jump_error','state_error','source_error')}
    checks.update({k:min(w['ledger'][k] for w in worlds) for k in ('min_motion','min_block')})
    return dict(policies=policies,metrics=metrics,counts=counts,paired=paired,work=work,checks=checks,
                walls=opportunity(ys,False),center=opportunity(ys,True))


def render(data):
    plot = {k:data[k] for k in ('policies','counts','walls','center')}
    return (HERE/'clock_view.html.in').read_text().replace(
        '/*DATA*/null',json.dumps(plot,sort_keys=True,separators=(',',':')))


if __name__=='__main__':
    data = summarize()
    for file,blob in [('receipts/followup-003w.json',encode(data)),('clock-003w.html',render(data).encode())]:
        path = HERE/file
        if sys.argv[1:]==['create']:
            with path.open('xb') as handle:
                handle.write(blob)
        assert path.read_bytes()==blob
    print('Rebuilt clock counts, switched outcomes, hindsight and figure.')
