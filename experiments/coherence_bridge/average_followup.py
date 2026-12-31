"""CB-003L. Descriptive diagnostics after lock. No changes to the decisions."""
import json
from pathlib import Path
import sys

import numpy as np

from average_paths import A, ARMS, BLOCK, DEG, LIMIT, MODES, PUSH, R, REPEATS, STEP, WALL
from reliable_verdict import TOL
from thickness_study import encode

HERE = Path(__file__).resolve().parent
OUT = HERE/'receipts/cb-003l'
FIG = HERE/'average-003l.html'
MASKS = np.array([[1,8,9,16],[2,7,10,15],[3,6,11,14],[4,5,12,13]])-1


def mask_rates(f, prefix):
    """Counterfactual ordinary initial rates on exactly the same full blocks."""
    k = f[prefix+'pre'][:,WALL]
    p = f[prefix+'plaq'].reshape(LIMIT,BLOCK,-1)
    groups = p[:,MASKS].mean(axis=2)
    full = p.mean(axis=1)
    np.testing.assert_allclose(groups.mean(axis=1),full,atol=1e-14,rtol=0)

    def rate(samples):
        c = np.maximum(samples,0.) @ A[WALL].T+float(f['j'])
        return (c*R(k[:,None,:])-2*k[:,None,:]/DEG[WALL]).mean(axis=-1)

    masked, actual = rate(groups), rate(full[:,None,:])
    clipped = (groups<=0).any(axis=(1,2))
    error = masked.mean(axis=1)-actual[:,0]
    np.testing.assert_allclose(error[~clipped],0.,atol=1e-14,rtol=0)
    return (masked-actual)**2, clipped, actual**2


def history(f, prefix):
    """Check the two wall coordinates against the integrated and decaying sums."""
    first = f[prefix+'pre'][0,WALL]
    p = f[prefix+'plaq'].reshape(LIMIT,BLOCK,-1).mean(axis=1)
    c = np.maximum(p,0.) @ A[WALL].T+float(f['j'])
    dt = STEP/32
    ordinary, recent = np.zeros(2), np.zeros(2)
    fast, slow = [], []
    for block in c:
        for _ in range(32):
            k = first+(ordinary+recent)/2
            assert np.all(k>.0)
            impulse = dt*(block*R(k)-2*k/DEG[WALL])
            ordinary = ordinary+impulse
            recent = (1-2*dt)*recent+impulse
        fast.append(first+(ordinary+recent)/2)
        slow.append(first+(ordinary-recent)/2)
    error = max(abs(f[prefix+'post'][:,WALL]-fast).max(),
                abs(f[prefix+'slow'][1:,WALL]-slow).max())
    assert error<1e-11
    return np.array([ordinary.mean(),recent.mean()]), float(error)


def inputs(out, worlds):
    deviations, clipped, rates, shifts = [], [], [], []
    maximum = 0.
    for w in worlds:
        with np.load(out/f"world-{w['batch']}-{w['rep']}.npz",allow_pickle=False) as f:
            for r in REPEATS:
                forces = []
                for arm in ARMS:
                    sq, flag, level = mask_rates(f,f'full_{r}_{arm}_')
                    deviations.append(sq)
                    clipped.append(flag)
                    rates.append(level)
                    force, error = history(f,f'elastic_{r}_{arm}_')
                    maximum = max(maximum,error)
                    forces.append(force)
                shifts.append((forces[2]-forces[0])/(2*PUSH))
    ordinary,recent = np.mean(shifts,axis=0)
    return dict(mask_rms=float(np.sqrt(np.mean(deviations))), full_rate_rms=float(np.sqrt(np.mean(rates))),
                blocks=int(np.size(clipped)), clipped=int(np.sum(clipped)), history_error=maximum,
                integrated=float(ordinary), recent=float(recent),
                signed_gap=float(1+(ordinary+recent)/2))


def traces(worlds, name, x, locked):
    schedules = [{(s['name'],s['repeat']):s for s in w['schedules']} for w in worlds]
    raw = np.array([[[a['wall_mean'][1:] for a in g[name,r]['arms']] for r in REPEATS]
                    for g in schedules])
    assert raw.shape==(32,2,3,LIMIT)
    lo, center, hi = (raw-x).transpose(2,0,1,3)
    mid, gain = (lo+hi)/2, (hi-lo)/2
    far = np.maximum(abs(lo),abs(hi))
    np.testing.assert_allclose(abs(mid)+abs(gain),far,atol=1e-14,rtol=0)
    held = (far[:,:,23:]<TOL).all(axis=(1,2))
    wide = (abs(gain[:,:,23:])>=TOL).any(axis=(1,2))
    np.testing.assert_array_equal(held,[s['held'] for s in locked['starts']])
    np.testing.assert_array_equal(wide,[s['wide'] for s in locked['starts']])
    served = (far<TOL).all(axis=1)
    # A state may have both kinds of misses. Use disjoint classes, gap first.
    mid_miss = (abs(mid[:,:,23:])>=TOL).any(axis=(1,2))
    groups = np.select([held,wide,mid_miss],['held','wide','drift'],default='combined')
    late = {k:int(np.sum(groups==k)) for k in ['held','wide','drift','combined']}
    means = dict(
        joint=served.sum(axis=0).tolist(),
        midpoint=np.sqrt(np.mean(mid**2,axis=(0,1))).tolist(),
        scatter=np.sqrt(np.mean((mid[:,0]-mid[:,1])**2,axis=0)/2).tolist(),
        center=np.sqrt(np.mean(center**2,axis=(0,1))).tolist(),
        signed=gain.mean(axis=(0,1)).tolist(),
        gap_sd=gain.std(axis=(0,1)).tolist(),
        gap=np.sqrt(np.mean(gain**2,axis=(0,1))).tolist())
    for field in means:
        if field!='joint':
            means[field]=[a/PUSH for a in means[field]]
    for field,key in [('midpoint','midpoint_sq'),('scatter','scatter'),('center','center_sq')]:
        np.testing.assert_allclose(np.mean(np.square(means[field][23:])),locked[key],atol=1e-14,rtol=0)
    np.testing.assert_allclose(np.square(means['gap']),
                               np.square(means['signed'])+np.square(means['gap_sd']),atol=1e-14,rtol=0)
    return dict(series=means, failures=late, classes=groups.tolist())


def compute(out):
    s = json.loads((out/'summary.json').read_bytes())
    r = s['result']
    assert r['eligible']
    x = json.loads((HERE/'inputs/starts-003k.json').read_bytes())['x']
    detail = inputs(out,s['worlds'])
    panels = {m:traces(s['worlds'],m,x,r['modes'][m]) for m in MODES}
    np.testing.assert_allclose(detail['signed_gap'],panels['elastic']['series']['signed'][-1],atol=1e-11,rtol=0)
    change = {}
    for treatment,comparison in r['comparisons'].items():
        base = comparison['base']
        before, after = [np.array([a['scatter'] for a in r['modes'][m]['starts']])
                         for m in (base,treatment)]
        delta = before-after
        change[treatment] = dict(mean_reduction=float(delta.mean()),
                                 mean_win=float(delta[delta>0].mean()) if any(delta>0) else None,
                                 mean_loss=float(-delta[delta<0].mean()) if any(delta<0) else None)
    return dict(fixed_blocks=detail,modes=panels,scatter_change=change),panels


if __name__=='__main__':
    report, panels = compute(OUT)
    if len(sys.argv)==1:
        sys.stdout.buffer.write(encode(report))
    else:
        head, rest = FIG.read_text().split('const data=',1)
        old, tail = rest.split(';',1)
        text = json.dumps(panels,allow_nan=False,separators=(',',':'))
        if sys.argv[1]=='write':
            FIG.write_text(head+'const data='+text+';'+tail)
        else:
            assert sys.argv[1]=='verify' and text==old
            print('Verified traces and late classifications from all three modes.')
