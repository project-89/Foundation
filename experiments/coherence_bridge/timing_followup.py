"""CB-003T descriptive timing, work and finite-archive reachability checks.

The registered comparisons are entirely in timing_score.py. Perfect
hindsight takes one complete continuation for each shock in each release.
"""
from pathlib import Path
import json
import sys

import numpy as np

from interior_design import reference
from interior_score import X, TOL
from thickness_study import encode, manifest
from timing_score import FORKS, FIRST, arm, stem, window
from timing_paths import ARMS, DELAYS

HERE = Path(__file__).resolve().parent
OUT = HERE/'receipts/cb-003t'


def attainable(paths):
    # Dimensions: start, history, choice, update, wall. One choice must
    # cover both walls across the whole window before combining histories.
    choices = {}
    for key,e in [('walls',abs(paths-X).max(axis=-1)),('mean',abs(paths.mean(axis=-1)-X))]:
        keep = (e.max(axis=-1)<TOL).any(axis=-1).all(axis=-1)
        first = (e[...,0]<TOL).any(axis=-1).all(axis=-1)
        assert (first | ~keep).all()
        choices[key] = dict(first=int(first.sum()),stayed=int(keep.sum()),
                            by_start=keep.tolist())
    return choices


def geometry(y,registered):
    e = y-X
    mid = e.mean(axis=-1)
    half = (e[...,1]-e[...,0])/2
    np.testing.assert_allclose(abs(e).max(axis=-1),abs(mid)+abs(half),atol=1e-15,rtol=0)
    held = (abs(mid)+abs(half)<TOL).all(axis=(1,2))
    center = (abs(mid)<TOL).all(axis=(1,2))
    good = (abs(e)<TOL).all(axis=(1,3))
    assert int(held.sum())==registered['walls'] and int(center.sum())==registered['mean']
    assert good.sum(axis=0).tolist()==registered['instant']
    np.testing.assert_allclose(np.mean(mid**2)+np.mean(half**2),registered['mse'],atol=1e-17,rtol=0)
    return dict(midpoint_mse=float(np.mean(mid**2)),half_gap_mse=float(np.mean(half**2)),
                first_misses=int((~good[:,0]).sum()),later_only=int((good[:,0]&~held).sum()),
                mean_misses=int((~center).sum()),wall_only=int((center&~held).sum()),
                spread_veto=int((abs(half)>=TOL).any(axis=(1,2)).sum()),
                rmse_by_update=np.sqrt(np.mean(e**2,axis=(0,1,3))).tolist())


def diagnostics(paths,result):
    assert paths.shape==(32,4,9,9,2)
    starts = result['starts']
    chosen = {}
    details = {}
    for p,reg in result['policies'].items():
        picks = np.array([[ARMS.index(arm(p,row['chosen'].get(p,[None]*4)[i]))
                           for i in range(4)] for row in starts])
        y = paths[np.arange(32)[:,None],np.arange(4)[None,:],picks]
        chosen[p] = y
        details[p] = geometry(y,reg)
    same_sign = np.stack([chosen[f'fixed{d}'] for d in DELAYS],axis=2)
    ceilings = dict(timing=attainable(same_sign),any=attainable(paths))
    for field in ('walls','mean'):
        assert max(result['policies'][f'fixed{d}'][field] for d in DELAYS) <= (
            ceilings['timing'][field]['stayed']) <= ceilings['any'][field]['stayed']
    response = {}
    for d in DELAYS:
        # Half of the positive-minus-negative response, independent of the selector.
        delta = (paths[:,:,ARMS.index(f'd{d}_up')]-paths[:,:,ARMS.index(f'd{d}_down')])/2
        response[d] = dict(first=float(delta[:,:,0].mean()),
                           linear_reference=float(.04*reference()[FIRST-d-1,0]),
                           by_update=delta.mean(axis=(0,1,3)).tolist())
    return dict(geometry=details,ceilings=ceilings,signed_response=response)


def work(worlds,starts,policies):
    summary = {}
    for policy in policies:
        records = []
        for w,s in zip(worlds,starts,strict=True):
            for i,(rep,kick) in enumerate(FORKS):
                action = arm(policy,s['chosen'].get(policy,[None]*4)[i])
                records.append(w['ledger']['paths'][stem(rep,kick,action)])
        summary[policy] = {key:float(np.mean([v[key] for v in records])) for key in records[0]}
        summary[policy].update(shock_abs=float(np.mean([abs(v['shock_transfer']) for v in records])),
                               min_input=min(v['write'] for v in records),
                               max_input=max(v['write'] for v in records))
    return summary


def compute():
    assert manifest(OUT)==(OUT/'SHA256SUMS').read_text()
    data = json.loads((OUT/'summary.json').read_bytes())
    result = data['result']
    paths = []
    for w in data['worlds']:
        with np.load(OUT/'world-{batch}-{rep}.npz'.format(**w),allow_pickle=False) as raw:
            paths.append([[window(raw,r,k,a) for a in ARMS] for r,k in FORKS])
    ledgers = [w['ledger'] for w in data['worlds']]
    checks = {k:max(v[k] for v in ledgers) for k in ('residual','jump_error','state_error','source_error')}
    checks.update({k:min(v[k] for v in ledgers) for k in ('min_motion','min_block')})
    return dict(**diagnostics(np.array(paths),result),checks=checks,policies=result['policies'],
                work=work(data['worlds'],result['starts'],result['policies']))


if __name__=='__main__':
    details = compute()
    model = {'policies':details['policies'],'geometry':details['geometry']}
    view = (HERE/'timing_view.html.in').read_text().replace(
        '/*DATA*/null',json.dumps(model,sort_keys=True,separators=(',',':')))
    for path,blob in [(HERE/'receipts/followup-003t.json',encode(details)),(HERE/'timing-003t.html',view.encode())]:
        if sys.argv[1:]==['create']:
            with path.open('xb') as handle:
                handle.write(blob)
        assert path.read_bytes()==blob
    print('Rebuilt timing bounds, geometry, work accounts and chart.')
