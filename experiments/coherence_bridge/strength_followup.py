"""CB-003V. Describe actual allocations, work and the geometry of missed checks.

The paired counts use preparations. Pulse summaries use linked histories
and do not supply additional significance tests.
"""
import json
from pathlib import Path
import sys

import numpy as np

from interior_score import X, TOL
from observer_followup import diagnose
from observer_score import window
from strength_control import ARMS, BUDGET
from strength_score import CONTROLS, FORKS
from thickness_study import encode, manifest

HERE = Path(__file__).resolve().parent
OUT = HERE/'receipts/cb-003v'


def breakdown(y,policy):
    metrics = diagnose(y,policy)
    # A start can fail on one path while the other three stay in range.
    peak = abs(y-X).max(axis=(2,3))
    passes = peak<TOL
    counts = np.bincount(passes.sum(axis=1),minlength=5)
    assert counts[-1]==policy['walls']
    mid = abs(y.mean(axis=-1)-X)
    gap = abs(y[...,0]-y[...,1])/2
    first = abs(y[:,:,0]-X).max(axis=-1)
    metrics.update(paths_held=int(passes.sum()),held_histogram=counts.tolist(),
                   first_center_miss=int((mid[:,:,0].max(axis=1)>=TOL).sum()),
                   first_wall_miss=int((first>=TOL).sum()),
                   max_excess=float(np.max(peak-TOL)),
                   first_center_mse=float(np.mean(mid[:,:,0]**2)),
                   first_gap_mse=float(np.mean(gap[:,:,0]**2)))
    return metrics


def summarize(out=OUT):
    assert manifest(out)==(out/'SHA256SUMS').read_text()
    data = json.loads((out/'summary.json').read_bytes())
    assert all(data['checks'].values())
    result,worlds = data['result'],data['worlds']
    policies = result['policies']
    trajectories,amounts = [],[]
    for w in worlds:
        with np.load(out/'world-{batch}-{rep}.npz'.format(**w),allow_pickle=False) as f:
            raw = dict(f)
        trajectories.append([[window(raw,r,k,a) for r,k in FORKS] for a in ARMS])
        amounts.append([[raw[f'{r}_{k}_{a}_amounts'] for r,k in FORKS] for a in ARMS])
    ys = dict(zip(ARMS,np.stack(trajectories).transpose(1,0,2,3,4),strict=True))
    shares = dict(zip(ARMS,np.stack(amounts).transpose(1,0,2,3)/BUDGET,strict=True))
    np.testing.assert_array_equal(shares['adaptive'][:,[2,3,0,1]],shares['swap'])
    metrics,allocations,work = {},{},{}
    for a in ARMS:
        metrics[a] = breakdown(ys[a],policies[a])
        u = shares[a].reshape(-1,3)
        np.testing.assert_allclose(u.sum(axis=1),0. if a=='sham' else 1.,atol=1e-14,rtol=0)
        allocations[a] = dict(mean=u.mean(axis=0).tolist(),min=u.min(axis=0).tolist(),
                              max=u.max(axis=0).tolist(),q10=np.quantile(u,.1,axis=0).tolist(),
                              q90=np.quantile(u,.9,axis=0).tolist())
        parts = [w['ledger']['paths'][f'{r}_{k}_{a}'] for w in worlds for r,k in FORKS]
        work[a] = {f:float(np.mean([p[f] for p in parts])) for f in
                   ('rate_work','weighted','source_net','terminal','reset_distance','write')}
        work[a]['shock_abs'] = float(np.mean([abs(p['shock_transfer']) for p in parts]))
    paired = {}
    for a in CONTROLS:
        x,y = ys['adaptive'],ys[a]
        shift = abs(shares['adaptive']-shares[a])
        diff = abs(x-y)
        good = lambda z: abs(z-X).max(axis=(1,2,3))<TOL
        wins = good(x)&~good(y)
        losses = ~good(x)&good(y)
        t = result['tests'][f'adaptive.walls.{a}']
        assert int(wins.sum())==t['wins'] and int(losses.sum())==t['losses']
        paired[a] = dict(mean_abs_share_change=shift.mean(axis=(0,1)).tolist(),
                         mean_reallocated=float(.5*shift.sum(axis=-1).mean()),
                         first_abs_wall_change=float(diff[:,:,0].mean()),
                         largest_abs_wall_change=float(diff.max()),
                         common_stays=int((good(x)&good(y)).sum()),
                         common_misses=int((~good(x)&~good(y)).sum()))
    own = shares['adaptive'].reshape(-1,3)
    usage = dict(above_equal_first=int((own[:,0]>1/3).sum()),
                 above_equal_second=int((own[:,1]>own[:,2]).sum()),
                 above_half_first=int((own[:,0]>.5).sum()))
    checks = {k:max(w['ledger'][k] for w in worlds) for k in
              ('residual','jump_error','state_error','source_error')}
    checks.update({k:min(w['ledger'][k] for w in worlds) for k in ('min_motion','min_block')})
    return dict(policies=policies,metrics=metrics,allocations=allocations,
                paired=paired,usage=usage,work=work,checks=checks)


def render(data):
    plot = {k:data[k] for k in ('policies','allocations')}
    return (HERE/'strength_view.html.in').read_text().replace(
        '/*DATA*/null',json.dumps(plot,sort_keys=True,separators=(',',':')))


if __name__=='__main__':
    data = summarize()
    for file,blob in [('receipts/followup-003v.json',encode(data)),('strength-003v.html',render(data).encode())]:
        path = HERE/file
        if sys.argv[1:]==['create']:
            with path.open('xb') as handle:
                handle.write(blob)
        assert path.read_bytes()==blob
    print('Rebuilt schedule differences, missed checks, work and recovery figure.')
