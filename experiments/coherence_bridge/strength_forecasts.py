"""Exploratory CB-003V inspection. What could the final reading tell the generator?

Every scored prediction starts immediately after the last scheduled reset.
Only the chosen action has an observed outcome. Alternatives use the U affine
model and do not estimate the realized noise on different paths.
"""
import sys
import numpy as np

from interior_score import X, TOL
from observer_control import DIRECTIONS, I, POWER, SIZE, WALL, state
from strength_control import BUDGET
from strength_followup import FORKS, HERE, OUT, encode, manifest, window


def inspect(raw,r,kick,arm):
    name = f'{r}_{kick}_{arm}'
    j = float(raw['j'])
    k = raw[name+'_8_pre'][0]
    slow = raw[name+'_4_slow'][-1]
    final = raw[name+'_8_slow'][0]
    z = state(k,final,j)
    projection = POWER[4][WALL]
    predicted = projection@z
    seen = window(raw,r,kick,arm)[0]-X
    axis = raw[name+'_indices'][-1]
    fuel = raw[name+'_amounts'][-1]
    lag = (k-slow)[I]
    radius = np.sqrt(lag@lag+2*fuel)
    candidates = np.tile(z,(len(DIRECTIONS),1))
    candidates[:,SIZE+I] = z[I]+radius*DIRECTIONS
    options = candidates@projection.T
    np.testing.assert_allclose(options[axis],predicted,atol=1e-15,rtol=0)
    costs = abs(options).max(axis=1)+np.mean(options**2,axis=1)/.02
    assert axis==costs.argmin()
    # Compare actual first-check error to the spread of possible predictions.
    high = int(abs(seen).argmax())
    miss = bool(abs(seen[high])>=TOL)
    return dict(miss=miss,warned=bool(abs(predicted).max()>=TOL),
                predicted_peak=float(abs(predicted).max()),actual_peak=float(abs(seen).max()),
                center_out=bool(abs(seen.mean())>=TOL),
                same_side=bool(seen[high]*(1 if kick=='plus' else -1)>0),
                all_inside=bool(abs(options).max()<TOL),
                none_inside=bool(abs(options).max(axis=1).min()>=TOL),
                predicted_span=float(np.ptp(options[:,high])),
                abs_error=float(abs(seen[high]-predicted[high])),
                outside_envelope=bool(seen[high]<options[:,high].min() or
                                      seen[high]>options[:,high].max()),
                first_share=float(raw[name+'_amounts'][0]/BUDGET))


def group(records):
    means = ('first_share','predicted_peak','actual_peak','predicted_span','abs_error')
    counts = ('warned','center_out','same_side','all_inside','none_inside','outside_envelope')
    return dict(n=len(records),counts={k:sum(v[k] for v in records) for k in counts},
                means={k:float(np.mean([v[k] for v in records])) for k in means} if records else {})


def derive():
    assert manifest(OUT)==(OUT/'SHA256SUMS').read_text()
    rows = {a:[] for a in ('adaptive','equal','early','swap')}
    for path in sorted(OUT.glob('world-*.npz')):
        with np.load(path,allow_pickle=False) as f:
            raw = dict(f)
        for a in rows:
            rows[a].extend(inspect(raw,r,k,a) for r,k in FORKS)
    return {a:{name:group([x for x in v if x['miss']==miss]) for name,miss in
                [('missed',True),('inside',False)]} for a,v in rows.items()}


if __name__=='__main__':
    blob = encode(derive())
    path = HERE/'receipts/forecasts-003v.json'
    if sys.argv[1:]==['create']:
        with path.open('xb') as f:
            f.write(blob)
    assert path.read_bytes()==blob
    print('Checked last forecasts, alternative model projections and first-check misses.')
