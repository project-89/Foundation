"""CB-003N. Descriptive propagation check and measured trajectories after locking."""
from pathlib import Path
import json
import sys

import numpy as np

from corridor_metrics import CELLS, RADIUS, TOL, cell
from corridor_paths import A, BLOCK, DEG, LIMIT, LOADS, PERIODS, R, REPEATS, SHIFTS, SIZE, STEP, WALL
from matched_balance import anchors
from thickness_study import encode

HERE = Path(__file__).resolve().parent
OUT = HERE/'receipts/cb-003n'
FIG = HERE/'corridor-003n.html'


def describe(worlds, load, panel):
    center = float(anchors()[1][0])
    paths = np.array([[[a['wall_mean'] for a in g['arms']]
                      for g in w['schedules'] if g['name']==load] for w in worlds])-center
    assert paths.shape==(32,REPEATS,5,LIMIT+1)
    y = paths[:,:,2,:]
    series = panel['series']
    # The first and second half need not have the same fluctuations or be independent.
    # Demean over repeats within each start. Never subtract a grand mean here.
    delta = y-y.mean(axis=1,keepdims=True)
    def moment(x):
        return float(x.sum()/(len(worlds)*(REPEATS-1)))
    x4,x8 = delta[:,:,4],delta[:,:,8]
    a = series['4']['small']['a']
    residual = x8-a*x4
    q4,q8 = moment(x4*x4),moment(x8*x8)
    w,c = moment(residual**2),moment(x4*residual)
    excess = q8-(1+a*a)*q4
    np.testing.assert_allclose([q4,q8,excess,w-q4+2*a*c],
                               [series['4']['small']['Q'],series['8']['small']['Q'],
                                panel['propagation_error']['Q'],excess],atol=1e-15,rtol=0)
    assert c*c <= q4*w+1e-18
    terms = dict(Q4=q4,Q8=q8,W=w,C=c,W_minus_Q4=w-q4,cross_term=2*a*c,excess=excess)
    if q4*w>0:
        terms['correlation'] = c/np.sqrt(q4*w)

    # The empirical error includes the squared target offset, even with perfectly
    # reproducible starts. Between-start scatter includes release noise at finite n.
    last = series['8']
    bias_sq = float(y[:,:,-1].mean()**2)
    mse = float(np.mean(y[:,:,-1]**2))
    np.testing.assert_allclose(mse,bias_sq+last['center_total_var'],atol=1e-15,rtol=0)
    pairs = paths[:,:,[1,3],5:]
    midpoint = pairs.mean(axis=2)
    half_gap = abs(pairs[:,:,0]-pairs[:,:,1])/2
    np.testing.assert_allclose(abs(midpoint)+half_gap,abs(pairs).max(axis=2),atol=1e-15,rtol=0)
    mid_fail = (abs(midpoint)>=TOL).any(axis=2)
    gap_fail = (half_gap>=TOL).any(axis=2)
    failed = (abs(pairs)>=TOL).any(axis=(2,3))
    assert int(failed.sum())+panel['held']==128
    reasons = dict(mid_only=int((mid_fail&~gap_fail).sum()),gap_only=int((~mid_fail&gap_fail).sum()),
                   both=int((mid_fail&gap_fail).sum()),combination=int((failed&~mid_fail&~gap_fail).sum()))
    assert sum(reasons.values())==int(failed.sum())
    traces = dict(mean=[list(SHIFTS)],sd=[[0.]*len(SHIFTS)],small=[1.],large=[1.])
    for u in range(1,LIMIT+1):
        row = series[str(u)]
        traces['mean'].append(row['means'])
        traces['sd'].append(np.sqrt(row['variances']).tolist())
        for size in ('small','large'):
            traces[size].append(row[size]['a'])
    return dict(halves=terms,errors=dict(bias_squared=bias_sq,mse=mse),pair_misses=reasons,
                chart=traces)


def slope_ledger(out, t, cells):
    """Descriptive signed contributions to the observed rate secant.

    Take paired +/- arms in their locked repeat order. This is an accounting
    identity. The paths, including all alignments, depend on the intervention.
    """
    rows = []
    for b in range(4):
        for i in range(8):
            with np.load(out/f'world-{t}-{b}-{i}.npz',allow_pickle=False) as f:
                # Axes: load, repeat, magnitude, sign, block, wall.
                def get(field):
                    return np.array([f[f'{load}_{r}_{arm}_{field}'] for load in LOADS
                                     for r in range(REPEATS) for arm in (1,3,0,4)])
                def reshape(x):
                    return x[:, :, WALL].reshape(2,REPEATS,2,2,LIMIT,2)
                x = reshape(get('pre'))
                final = reshape(get('post'))
                p = get('plaq').reshape(-1,LIMIT,BLOCK,SIZE).mean(axis=2)
                c = reshape(np.maximum(p,0.) @ A.T)
                j = np.array([float(f['j']),0.])[:,None,None,None,None,None]
            # Integrate the four rate terms at every recorded wall substep.
            h2 = np.array([.04,.12])[None,None,:,None,None]
            def avg(v):
                return (v[:,:,:,1]+v[:,:,:,0])/2
            def diff(v):
                return (v[:,:,:,1]-v[:,:,:,0])/h2
            terms = []
            for _ in range(32):
                r = R(x)
                terms.append(np.stack((2*diff(x)/DEG[WALL],-avg(c)*diff(r),
                                       -avg(r)*diff(c),-j[:,:,:,0]*diff(r)),axis=-1))
                x = x+STEP/32*((c+j)*r-2*x/DEG[WALL])
            np.testing.assert_allclose(x,final,rtol=0,atol=1e-11)
            rows.append(np.mean(terms,axis=(0,2,5)))  # load, magnitude, block, component
    data = np.mean(rows,axis=0)
    for idx,load in enumerate(LOADS):
        panel = cells[cell(t,load)]
        panels = {}
        for mag,name in enumerate(('small','large')):
            by_block = data[idx,mag]
            prefix = by_block.cumsum(axis=0)/np.arange(1,LIMIT+1)[:,None]
            observed = [panel['series'][str(u)][name]['k'] for u in range(1,LIMIT+1)]
            error = float(np.abs(prefix.sum(axis=1)-observed).max())
            assert error<1e-12
            panels[name] = dict(zip(('degree','response','alignment','direct_support'),
                                    prefix[-1].tolist(),strict=True))
            panels[name].update(max_error=error)
        yield cell(t,load),panels


def compute(out):
    s = json.loads((out/'summary.json').read_bytes())
    assert s['result']['eligible']
    cells = s['result']['cells']
    result = {}
    for t,load in CELLS:
        name = cell(t,load)
        result[name] = describe([w for w in s['worlds'] if w['period']==t],load,cells[name])
    for t in PERIODS:
        for k,ledger in slope_ledger(out,t,cells):
            result[k]['slope_ledger'] = ledger
    return result


def chart(detail):
    data = dict(radius=RADIUS,shifts=SHIFTS,series={k:v['chart'] for k,v in detail.items()})
    return json.dumps(data,allow_nan=False,separators=(',',':'))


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
            print('Verified measured trajectories, paired misses and variance partition.')
