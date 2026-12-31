"""Exploratory sensitivity to the common profile, outside the CB-003E lock.

Reweight the *same* control observations by the exact change of Wilson
exponent. Use the pooled empirical measure for all comparisons here.
"""
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigvalsh

from stiffness import A, B, MIRROR, REPS, TAIL, RECORD, target, active, direct_beta, COUNT

RUN = Path(__file__).resolve().parent/'receipts/cb-003e'


def analyze(box):
    L, T, f = box['L'], box['T'], box['fixed']
    if not box['living']['candidate']:
        return dict(L=L, T=T, status='NO_LIVING_CANDIDATE')
    cells = T*L**3//2
    profiles, samples = [], []
    for i in range(REPS):
        with np.load(RUN/f'L{L}-T{T}-live-{i}.npz', allow_pickle=False) as a:
            profiles.append(a['K'][-TAIL:].mean(axis=0))
        with np.load(RUN/f'L{L}-T{T}-control-{i}.npz', allow_pickle=False) as a:
            samples.append(a['plaq'][-RECORD:])
    profiles = np.stack(profiles)
    p = np.concatenate(samples)
    q = (p @ A.T)*B
    k = np.array(f['K'])

    def mirror(x):
        return (x+x[MIRROR])/2

    def diagnostic(delta):
        point = k+delta
        h = B*target(point)[1]
        assert active(point) and h.min() > 0
        # Compare independently calculated changes of the log weight.
        logw = cells*((q-q.mean(axis=0)) @ delta)
        direct = cells*((p-p.mean(axis=0)) @ (COUNT*(direct_beta(point)-direct_beta(k))))
        np.testing.assert_allclose(logw, direct, rtol=0, atol=1e-9)
        weights = np.exp(logw-logw.max())
        weights /= weights.sum()
        # Center at the tilted mean to obtain the empirical Gibbs covariance.
        centered = q-weights @ q
        matrix = cells*(centered.T*weights) @ centered
        matrix = (matrix+matrix[np.ix_(MIRROR, MIRROR)])/2
        b = eigvalsh(matrix, np.diag(h))[-1]
        return dict(b=float(b), weight_fraction=float(1/(len(weights)*(weights @ weights))),
                    max_abs_shift=float(abs(delta).max()))

    np.testing.assert_allclose(k, mirror(profiles.mean(axis=0)), rtol=0, atol=1e-13)
    omitted = [diagnostic(mirror(np.delete(profiles, i, axis=0).mean(axis=0))-k)
               for i in range(REPS)]
    correction = mirror(np.array(f['local_correction']))
    return dict(L=L, T=T, baseline=diagnostic(np.zeros_like(k)), omit_live=omitted,
                linearized_step=diagnostic(correction))


if __name__ == '__main__':
    locked = json.loads((RUN/'summary.json').read_bytes())
    print(json.dumps([analyze(b) for b in locked['boxes']], sort_keys=True,
                     indent=2, allow_nan=False))
