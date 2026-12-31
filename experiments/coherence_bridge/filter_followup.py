"""CB-003M post-lock descriptive work, trajectories and finite-horizon delays."""
from pathlib import Path
import json
import sys

import numpy as np

from average_followup import traces
from filter_paths import MODES, REPEATS, PUSH
from filter_ledger import DT
from reliable_verdict import TOL
from thickness_study import encode

HERE = Path(__file__).resolve().parent
OUT = HERE/'receipts/cb-003m'
FIG = HERE/'filter-003m.html'


def inputs():
    """Prescribed unit drives only. Never feed an auxiliary trajectory back."""
    q = 127/128
    n = np.arange(1,33)*32
    r = q**32
    # Each column response comes from one unit block, then zero input.
    # Directly integrate one impulse. Every prefix gives the corresponding age.
    v, x = 0., 0.
    response = []
    for block in range(512):
        for _ in range(32):
            v = (127*v+int(block==0))/128
            x += DT*v
        response.append(x/(32*DT))
    factors = 1-(127/32)*(1-r)*r**np.arange(512)
    np.testing.assert_allclose(response,factors,atol=2e-14,rtol=0)
    assert np.all(np.cumsum(1-factors**2)<=127/16)
    ratios = {str(t):float(np.mean(factors[:t]**2)) for t in (1,4,8,16,32,128,512)}
    return dict(steady=(1-q**n).tolist(), alternating=((1-q**n)/255).tolist(),
                independent_block_variance_ratio=ratios,
                block_gain=(1-q**32)/(1+q**32), dc_displacement=1-127*(1-q**1024)/1024)


def summarize(worlds, mode, x):
    groups = [{(g['name'],g['repeat']):g for g in w['schedules']} for w in worlds]
    arms = [[[a for a in g[mode,r]['arms']] for r in REPEATS] for g in groups]
    paths = [a['ledger'] for row in arms for triplet in row for a in triplet]
    means = {k:sum(p[k] for p in paths)/len(paths) for k in paths[0]}
    assert len(paths)==192
    transfers = np.array([p['support'] for p in paths])
    out = dict(mean=means, max_residual=max(p['max_residual'] for p in paths),
               support_min=float(transfers.min()), support_max=float(transfers.max()))
    np.testing.assert_allclose(means['rate_work'],sum(means[k] for k in
                               ('dissipation','storage','loss','correction')),rtol=0,atol=1e-10)
    if not mode.endswith('_filter'):
        return out
    assert all(0<p['norm_out']<p['norm_in'] and 0<=p['rate_work']<=DT*p['norm_in']
               for p in paths)
    out['norm_ratio'] = means['norm_out']/means['norm_in']
    # Terminal velocity multiplied by 127 dt equals the entire remaining
    # displacement for zero subsequent ordinary input and no clipping.
    def values(field):
        return np.array([[[a['ledger'][field] for a in triplet] for triplet in row] for row in arms])
    terminal = np.array([[[a['wall_mean'][-1] for a in triplet] for triplet in row] for row in arms])
    initial = np.array([[[a['wall_mean'][0] for a in triplet] for triplet in row] for row in arms])
    pending = values('pending_wall')
    np.testing.assert_allclose(terminal-initial+pending,values('integrated_wall'),rtol=0,atol=1e-10)
    # This algebraic diagnostic cannot count as an observed late return.
    def both(arr):
        return (abs(arr[:,:,::2]-x)<TOL).all(axis=(1,2))
    before, after = both(terminal), both(terminal+pending)
    delayed = pending[:,:,::2]/PUSH
    integrated_mid = values('integrated_wall')[:,:,::2].mean(axis=2)/PUSH
    observed_mid = (terminal[:,:,::2].mean(axis=2)-x)/PUSH
    np.testing.assert_allclose(integrated_mid,observed_mid+delayed.mean(axis=2),atol=1e-10,rtol=0)
    out.update(terminal_both=int(before.sum()), zero_future_both=int(after.sum()),
               lost_if_zero=int((before&~after).sum()), gained_if_zero=int((~before&after).sum()),
               integrated_mid_rms=float(np.sqrt(np.mean(integrated_mid**2))),
               integrated_mid_scatter=float(np.sqrt(np.mean(np.diff(integrated_mid,axis=1)**2)/2)),
               pending_rms=float(np.sqrt(np.mean(delayed**2))),
               pending_mid_rms=float(np.sqrt(np.mean(delayed.mean(axis=2)**2))),
               pending_gap=float((delayed[:,:,1]-delayed[:,:,0]).mean()/2))
    return out


def compute(out):
    s = json.loads((out/'summary.json').read_bytes())
    r = s['result']
    assert r['eligible']
    x = json.loads((HERE/'inputs/starts-003k.json').read_bytes())['x']
    panels, work = {}, {}
    for m in MODES:
        panels[m] = traces(s['worlds'],m,x,r['modes'][m])
        work[m] = summarize(s['worlds'],m,x)
        if m.endswith('_filter'):
            assert work[m]['terminal_both']==panels[m]['series']['joint'][-1]
    for w in s['worlds']:
        loads = [[a['ledger']['launch_transfer'] for a in g['arms']] for g in w['schedules']]
        assert all(a==loads[0] for a in loads)
    return dict(modes=panels,work=work,response=inputs())


if __name__=='__main__':
    detail = compute(OUT)
    if len(sys.argv)==1:
        sys.stdout.buffer.write(encode(detail))
    else:
        head, rest = FIG.read_text().split('const data=',1)
        old, tail = rest.split(';',1)
        text = json.dumps(detail['modes'],allow_nan=False,separators=(',',':'))
        if sys.argv[1]=='write':
            FIG.write_text(head+'const data='+text+';'+tail)
        else:
            assert sys.argv[1]=='verify' and text==old
            print('Verified matched recovery chart and trajectory summaries.')
