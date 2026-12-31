"""Exploratory check after CB-003W. Did the warning precede wall feedback?

Re-evaluate the same saved paths with the first opportunity removed.
This choice was made after seeing the registered results. No new draws,
clock tuning, tests or mixing of observations across selected branches.
"""
import sys
import numpy as np

from average_paths import WALL, _elastic, beta
from clock_control import I, tick
from clock_followup import OUT, HERE, FIXED, FORKS, X, TOL, choices, selected, encode, manifest


def lag(raw,r,k):
    name = f'{r}_{k}'
    # The K-driven gauge block is unaffected by changing S at 4.
    base = name+'_f8_4'
    live = raw[base+'_pre'][0]
    original = raw[name+'_0_slow'][-1]
    after = raw[base+'_slow'][0]
    np.testing.assert_array_equal(live,raw[name+'_0_post'][-1])
    np.testing.assert_array_equal(beta(live),raw[base+'_beta'][0])
    samples = raw[base+'_plaq'].mean(axis=0)
    _,free,partner = _elastic(live,original,samples,float(raw['j']))
    _,issued,slow = _elastic(live,after,samples,float(raw['j']))
    np.testing.assert_array_equal(issued,raw[base+'_post'][0])
    np.testing.assert_array_equal(free[WALL],issued[WALL])
    np.testing.assert_array_equal(partner[WALL],slow[WALL])
    return float(np.linalg.norm((issued-free)[I]))


def delayed(raw,r,k):
    stop = None
    for d in (6,7,8):
        old = f'{r}_{k}_f8_{d-1}'
        stop = tick(stop,d,raw[old+'_post'][-1],raw[old+'_slow'][-1],float(raw['j']))
        if stop is not None:
            return stop


def derive():
    assert manifest(OUT)==(OUT/'SHA256SUMS').read_text()
    dates,passes,centers,change = [],[],[],[]
    for path in sorted(OUT.glob('world-*.npz')):
        with np.load(path,allow_pickle=False) as f:
            raw = dict(f)
        change.extend(lag(raw,r,k) for r,k in FORKS)
        picks = choices(raw)
        picks['wait'] = [delayed(raw,r,k) for r,k in FORKS]
        dates.append(picks)
        y = {a:selected(raw,s) for a,s in picks.items()}
        passes.append({a:abs(v-X).max(axis=(1,2))<TOL for a,v in y.items()})
        centers.append({a:abs(v.mean(axis=-1)-X).max(axis=1)<TOL for a,v in y.items()})
    def arrays(records):
        return {a:np.stack([v[a] for v in records]) for a in records[0]}
    dates,passes,centers = map(arrays,(dates,passes,centers))
    options = np.stack([passes[a] for a in FIXED]).sum(axis=0)
    live = dates['adaptive']
    masks = dict(plan_changed=live!=dates['plan'],sensitive=(options>0)&(options<4),
                 always=(options==4),never=(options==0))
    masks.update({a:live==t for t,a in enumerate(FIXED,5)})
    counts = {}
    for key,mask in masks.items():
        counts[key] = dict(n=int(mask.sum()),options=np.bincount(options[mask],minlength=5).tolist(),
                           live_dates=np.bincount(live[mask],minlength=9)[5:].tolist(),
                           held={a:int(p[mask].sum()) for a,p in passes.items()})
    wait = dates['wait']
    assert min(change)>0 and wait.min()>=6
    return dict(groups=counts,identical_wall_checks=len(change),min_interior_change=min(change),
                wait=dict(dates=np.bincount(wait.ravel(),minlength=9)[5:].tolist(),
                          walls=int(passes['wait'].all(axis=1).sum()),
                          center=int(centers['wait'].all(axis=1).sum()),
                          differs_f6=int((wait!=6).sum()),
                          outcomes_changed_f6=int((passes['wait']!=passes['f6']).sum()),
                          saved=int((passes['wait']&~passes['adaptive']).sum()),
                          lost=int((~passes['wait']&passes['adaptive']).sum())))


if __name__=='__main__':
    blob = encode(derive())
    path = HERE/'receipts/lag-003w.json'
    if sys.argv[1:]==['create']:
        with path.open('xb') as f:
            f.write(blob)
    assert path.read_bytes()==blob
    print('Checked immediate wall isolation, timing-sensitive histories and exploratory delay.')
