"""After lock. How much of the forecast improvement needed the interior reading?

Replace selected components of the model state at the forecast origin.
Score on the original stopped copies. No refit, resampling or new actions.
"""
import json
import sys

import numpy as np

from observer_control import DIRECTIONS, POWER, SIZE, WALL, I, predict, radius, state
from observer_followup import OUT, HERE, FORKS, TOL, X
from thickness_study import encode, manifest


def probe(raw,r,k,d):
    prefix = f'{r}_{k}_adaptive_'
    prev = prefix+str(d-4)
    j = float(raw['j'])
    old = state(raw[prev+'_pre'][0],raw[prev+'_slow'][0],j)
    expected = POWER[4]@old
    observed = state(raw[prev+'_post'][-1],raw[prev+'_slow'][-1],j)
    idx = np.r_[WALL,SIZE+np.array(WALL)]
    walls = expected.copy()
    walls[idx] = observed[idx]
    inside = observed.copy()
    inside[idx] = expected[idx]
    remaining = 12-d
    forecasts = {key:float(predict(z,remaining).mean()) for key,z in
                 [('stale',expected),('walls',walls),('inside',inside),('fresh',observed)]}
    forecasts['hold'] = float(observed[WALL].mean())
    np.testing.assert_allclose(forecasts['walls']+forecasts['inside'],
                               forecasts['fresh']+forecasts['stale'],atol=1e-15,rtol=0)
    trial = np.tile(observed,(len(DIRECTIONS),1))
    trial[:,SIZE+I] = observed[I]+radius(observed)*DIRECTIONS
    projected = trial@POWER[remaining][WALL].T
    positions = projected.mean(axis=1)
    # These are conditional predictions for one more pulse and then no actions.
    metrics = dict(crosses=bool(positions.min()<=0<=positions.max()),
                   all_inside=bool((abs(projected).max(axis=1)<TOL).all()),
                   some_inside=bool((abs(projected).max(axis=1)<TOL).any()),
                   span=float(np.ptp(positions)))
    return forecasts,metrics


def derive():
    assert manifest(OUT)==(OUT/'SHA256SUMS').read_text()
    data = json.loads((OUT/'summary.json').read_bytes())
    parts = {d:[] for d in (4,8)}
    for w,s in zip(data['worlds'],data['result']['starts'],strict=True):
        with np.load(OUT/'world-{batch}-{rep}.npz'.format(**w),allow_pickle=False) as f:
            raw = dict(f)
        for i,(r,k) in enumerate(FORKS):
            for n,d in enumerate(parts):
                pred,metrics = probe(raw,r,k,d)
                truth = float(raw[f'{r}_{k}_coast{d}_8_post'][3,WALL].mean()-X)
                for key in ('stale','fresh'):
                    assert abs(pred[key]-s['predictions'][key][i][n])<1e-14
                parts[d].append(({k:(v-truth)**2 for k,v in pred.items()},metrics))
    results = {}
    for label,subset in [('4',parts[4]),('8',parts[8]),('pooled',parts[4]+parts[8])]:
        mse = {name:float(np.mean([v[name] for v,_ in subset])) for name in subset[0][0]}
        counts = {name:sum(v[name] for _,v in subset) for name in ('crosses','all_inside','some_inside')}
        results[label] = dict(n=len(subset),mse=mse,counts=counts,
                              mean_span=float(np.mean([v['span'] for _,v in subset])))
    return results


if __name__=='__main__':
    path = HERE/'receipts/sources-003u.json'
    blob = encode(derive())
    if sys.argv[1:]==['create']:
        with path.open('xb') as handle:
            handle.write(blob)
    assert path.read_bytes()==blob
    print('Checked wall and interior prediction updates on matched stopped branches.')
