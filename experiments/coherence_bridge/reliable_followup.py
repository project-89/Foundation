"""Post-lock CB-003J diagnostics. No changes to the locked decisions."""
import json
from pathlib import Path
import sys

import numpy as np

from reliable_paths import BLOCKS, PUSH, WALL, DEG, A, R, ARMS
from reliable_verdict import TOL, POINTS
from reliable_study import encode, read

HERE = Path(__file__).resolve().parent
OUT = HERE/'receipts/cb-003j'
FIG = HERE/'reliable-003j.html'


def rate_parts(row, arm, block):
    """Evaluate the initial raw mean rate on quarters before Euler integration."""
    x = row[f'b{block}_{arm}_pre'][0,WALL]
    assert x[0] == x[1]
    p = row[f'b{block}_{arm}_plaq'][:block].reshape(-1,4,A.shape[1]).mean(axis=1)
    assert p.min() > 0   # linear alignment, no clipping in these sub-blocks
    means = (p @ A.T)[:,WALL].mean(axis=1)
    values = R(x[0])*(means+float(row['j'])) - 2*x[0]/DEG[0]
    full = R(x[0])*((A @ p.mean(axis=0))[WALL].mean()+float(row['j'])) - 2*x[0]/DEG[0]
    np.testing.assert_allclose(full,values.mean(),atol=1e-14,rtol=0)
    return values


def rate_spread(records):
    """Equal weight per world. Quarters of one record are not independent."""
    diagnostics = {}
    for arm in ARMS:
        short = np.stack([rate_parts(r,arm,4) for r in records])[:,0]
        q = np.stack([rate_parts(r,arm,16) for r in records])
        within = float(q.var(axis=1).mean())
        pooled = float(q.var())
        long = q.mean(axis=1)
        np.testing.assert_allclose(pooled,within+long.var(),atol=1e-15,rtol=0)
        diagnostics[arm] = dict(short_sd=float(short.std()),long_sd=float(long.std()),
                                long_first_quarter_sd=float(q[:,0].std()),
                                long_pooled_variance=pooled,within_variance=within,
                                long_between_variance=float(long.var()))
    return diagnostics


def schedule(worlds, result, index, x):
    traces, complete = [], []
    for w in worlds:
        s = w['schedules'][index]
        arms = s['arms']
        errors = [[float(v-x) for v in a['wall_mean']] for a in arms]
        if not any(a['lost'] for a in arms):
            complete.append([e[-1] for e in errors])
        traces.append(dict(batch=w['batch'],rep=w['rep'],warm=w['warmup'],hot=w['hot'],
                           shared=w['shared'],lost=[a['lost'] for a in arms],
                           values=[[round(v/PUSH,6) for v in e] for e in errors],
                           endpoint=[None if a['lost'] else e[-1] for a,e in zip(arms,errors)]))
    bounds = None
    if complete:
        e = np.array(complete)
        f = np.abs(e[:,[0,2]]) >= TOL
        total_sq = float(np.square(e[:,[0,2]]).sum())
        n = int(f.any(axis=1).sum())
        assert total_sq+1e-14 >= TOL**2*int(f.sum()) >= TOL**2*n
        bounds = dict(intact=len(e),missed_copies=int(f.sum()),missed_pairs=n,
                      sum_sq=total_sq,miss_budget=total_sq/TOL**2)
        # The previous MatchedKick.return_identity, applied per trial.
        mid = np.abs(e[:,0]+e[:,2])/2
        gap = np.abs(e[:,2]-e[:,0])/2
        far = np.abs(e[:,[0,2]]).max(axis=1)
        np.testing.assert_allclose(mid+gap,far,atol=1e-14,rtol=0)
        missed = far >= TOL
        parts = dict(gap_only=int(((gap>=TOL)&(mid<TOL)).sum()),
                     midpoint_only=int(((mid>=TOL)&(gap<TOL)).sum()),
                     both=int(((mid>=TOL)&(gap>=TOL)).sum()),
                     combined=int((missed&(gap<TOL)&(mid<TOL)).sum()))
        assert sum(parts.values()) == n
        bounds.update(miss_types=parts, closer=int((gap<TOL).sum()),
                      max_abs_gain=float(gap.max()/PUSH), mean_abs_gain=float(gap.mean()/PUSH),
                      mean_abs_midpoint=float(mid.mean()/PUSH),
                      missed_with_quiet_center=int((missed&(np.abs(e[:,1])<TOL)).sum()))
        if len(complete) == len(worlds):
            signed = (e[:,0]+e[:,2])/2
            groups = np.array([w['batch'] for w in worlds])
            fitted = np.array([signed[groups==g].mean() for g in groups])
            between = float(fitted.var())
            within = float(((signed-fitted)**2).mean())
            np.testing.assert_allclose(within+between,signed.var(),atol=1e-15,rtol=0)
            bounds['signed_midpoint'] = dict(within_variance=within, between_variance=between,
                                             mean=float(signed.mean()))
    points=[]
    for u in range(1,33):
        joint = sum(all(len(a['wall_mean'])>u and abs(a['wall_mean'][u]-x)<TOL
                        for a in (w['schedules'][index]['arms'][0],w['schedules'][index]['arms'][2]))
                    for w in worlds)
        points.append(joint)
        if u in POINTS:
            assert joint == result['checkpoints'][str(u)]['counts']['both']
    totals = result['checkpoints']['32']['counts']
    marked = [r['both'] for r in result['individual']]
    for trace,hit in zip(traces,marked,strict=True):
        trace['joint'] = hit
        assert hit == all(trace['endpoint'][i] is not None and abs(trace['endpoint'][i]) < TOL
                          for i in [0,2])
    return bounds,dict(block=result['block'],counts=totals,points=points,traces=traces)


def compute(out):
    summary = json.loads((out/'summary.json').read_bytes())
    x = summary['calibration'][0]['x']
    worlds = summary['worlds']
    raw = [read(out/f'world-{w["batch"]}-{w["rep"]}.npz') for w in worlds]
    bounds,panels = zip(*(schedule(worlds,r,i,x) for i,r in
                          enumerate(summary['result']['schedules'])))
    assert [v['block'] for v in panels]==list(BLOCKS)
    return dict(initial_rate=rate_spread(raw),bounds=bounds),dict(
        panels=panels,x=x,h=PUSH,comparison=summary['result']['paired'])


if __name__=='__main__':
    details, view = compute(OUT)
    if len(sys.argv)==1:
        sys.stdout.buffer.write(encode(details))
    else:
        marker='const data='
        head,rest=FIG.read_text().split(marker,1)
        old,tail=rest.split(';',1)
        text=json.dumps(view,allow_nan=False,separators=(',',':'))
        if sys.argv[1]=='write':
            FIG.write_text(head+marker+text+';'+tail)
        elif sys.argv[1]=='verify':
            assert old==text
            print('Displayed trial outcomes, trajectories and counts reproduced.')
        else:
            raise SystemExit('Use write, verify or no argument.')
