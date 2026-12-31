"""CB-003V exploratory response of the deadline forecast to three lag vectors.

Condition on the issued lengths. Holding their sum of squares fixed is an
analytic comparison, not a theorem about reachable states under fixed fuel.
The realized lag before a later reset can depend on earlier decisions.
"""
import sys
import numpy as np

from observer_control import I, POWER, SIZE, WALL, state
from strength_control import BUDGET
from strength_followup import FORKS, HERE, OUT, encode, manifest

ACTIVE = ('equal','early','adaptive','swap')


def response():
    # R sets S[I] to K[I]. Adding w afterwards is exactly a lag reset.
    p = POWER[4]
    reset = np.eye(len(p))
    reset[SIZE+I] = reset[I]
    terms = []
    target = p[WALL]
    for _ in range(3):
        terms.append(target[:,SIZE+I])
        before = target@reset
        target = before@p
    return before,np.stack(terms[::-1])


def analyze(out=OUT):
    assert manifest(out)==(out/'SHA256SUMS').read_text()
    base,response_rows = response()
    middle = response_rows.mean(axis=1)
    half_gap = (response_rows[:,0]-response_rows[:,1])/2
    results = {}
    paths = {a:[] for a in ACTIVE}
    for path in sorted(out.glob('world-*.npz')):
        with np.load(path,allow_pickle=False) as f:
            raw = dict(f)
        for r,k in FORKS:
            slow = raw[f'{r}_{k}_sham_0_slow'][0]
            for a in ACTIVE:
                tag = f'{r}_{k}_{a}'
                z = state(raw[tag+'_0_pre'][0],slow,float(raw['j']))
                vectors = np.stack([(raw[f'{tag}_{d}_slow'][0]-raw[f'{tag}_{d}_pre'][0])[I]
                                    for d in (0,4,8)])
                projected = base@z+np.einsum('twi,ti->w',response_rows,vectors)
                # Independent forward expansion with recorded vectors, no refit.
                step = z.copy()
                for w in vectors:
                    step[SIZE+I] = step[I]+w
                    step = POWER[4]@step
                np.testing.assert_allclose(projected,step[WALL],atol=1e-15,rtol=0)
                paths[a].append(vectors)
    for mode,rows in [('midpoint',middle),('half_gap',half_gap)]:
        g = np.linalg.norm(rows,axis=1)
        norm = np.linalg.norm(g)
        shares = (g/norm)**2
        np.testing.assert_allclose(g@np.sqrt(shares),norm,rtol=1e-14)
        stats = {}
        for a in ACTIVE:
            vectors = np.stack(paths[a])
            lengths = np.linalg.norm(vectors,axis=-1)
            total = np.linalg.norm(lengths,axis=-1)
            potential = lengths@g
            ceiling = total*norm
            contribution = abs(np.einsum('ti,hti->h',rows,vectors))
            assert np.all(contribution<=potential+1e-15) and np.all(potential<=ceiling+1e-15)
            stats[a] = dict(radius_norm_mean=float(total.mean()),
                            best_at_lengths=float(potential.mean()),
                            best_at_norm=float(ceiling.mean()),
                            mean_fraction=float(np.mean(potential/ceiling)),
                            used_absolute_mean=float(contribution.mean()))
        results[mode] = dict(gain=g.tolist(),ideal_squared_shares=shares.tolist(),
                             zero_old_lag_ceiling=float(norm*np.sqrt(2*BUDGET)),
                             policies=stats)
    return results


if __name__=='__main__':
    blob = encode(analyze())
    path = HERE/'receipts/response-003v.json'
    if sys.argv[1:]==['create']:
        with path.open('xb') as f:
            f.write(blob)
    assert path.read_bytes()==blob
    print('Checked the three reset response matrices against forward forecasts on 512 paths.')
