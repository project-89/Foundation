"""CB-003I. Calibrate one load, then test it on disjoint direct controls."""
from hashlib import sha256
import json
from pathlib import Path

import numpy as np

from branch_balance import A, B, DEG, Ensemble, I, N, V, W, limits
from interacting_clr import R
from thickness import covariance, gaps
from thickness_study import encode
from wall_load import reflect, reduce_block

HERE = Path(__file__).resolve().parent
DATA = 'inputs/anchors-003i.json'
WARM = 128
COUNTS = ((8, 512), (16, 768))
CENTERS = (.85, .9575)


def anchors():
    blob = (HERE/DATA).read_bytes()
    assert sha256(blob).hexdigest() == '178940afe157b19dc8535360c60106c418a17b2588a72a876e1c9e2cf4a0c849'
    return [np.array(r['K']) for r in json.loads(blob)['profiles']]


def check_anchors():
    """Rebuild the design input from the prior run, outside the locked study."""
    from release_study import anchor, bank
    src = 'receipts/cb-003h/summary.json'
    path = HERE/src
    models = [Ensemble(anchor(), bank(path.parent, i)) for i in range(2)]
    rows = []
    for x in CENTERS:
        fits = [m.solve(x) for m in models]
        rows.append(dict(x=x, K=np.mean([r['K'] for r in fits], axis=0).tolist(),
                         loads=[r['j'] for r in fits]))
    assert encode(dict(source=src, sha256=sha256(path.read_bytes()).hexdigest(),
                       profiles=rows)) == (HERE/DATA).read_bytes()


def control(k, p):
    """Wall load at the exact, unrebalanced profile. Each chain enters once."""
    r = A @ p.mean((0, 1)) - 2*k/(DEG*R(k))
    split = gaps(p, N)
    return dict(x=float(k[0]), j=-float(r[W].mean()), residual=r.tolist(),
                gaps=split.tolist(), mixed=bool(np.all(split < [.015, .0006])
                                              and p.mean((0, 1)).min() > 0))


def design(ks, data):
    centers = [control(k, p) for k,p in zip(ks,data,strict=True)]
    return dict(centers=centers, load=sum(r['j'] for r in centers)/2)


def validate(side, k, p, j, push):
    """Held-out checks of direct signs and relaxed force brackets."""
    count, length = COUNTS[1]
    assert p.shape == (count, length, len(B)) and k[0] == k[N-1] == CENTERS[side]
    xs = k[0]+np.array([-push, 0., push])
    ids = np.arange(count)
    h = 2*B*(R(k)-k*R(k,1))/(DEG*R(k)**2)
    q = p @ (B[:, None]*A).T

    def fit(which, times, omit=None):
        data = p[which, times]
        curve = Ensemble(k, data)
        if omit is not None:
            # Keep equal mass on hot and cold starts when leaving out a chain.
            curve.prior = np.repeat(np.where(which%2 == omit%2, 8/7, 1.), length)
        rows = curve.trace(xs)
        # A separate direct estimator centers across replicas at each sweep.
        # Keep the ORIGINAL replica indices so the two starts stay distinct.
        mat = np.diag(h)-V*reflect(covariance(q[:, times], which))
        direct = reduce_block(mat)
        if direct['interior'] <= 0:
            from branch_balance import BalanceError
            raise BalanceError('nonpositive direct interior')
        rows[1].update(direct_even=direct['even'], direct_odd=direct['odd'])
        return rows

    full = fit(ids, slice(None))
    splits = {}
    for i in range(2):
        splits[f'start{i}'] = fit(ids[i::2], slice(None))
        splits[f'half{i}'] = fit(ids, slice(i*length//2, (i+1)*length//2))
    for i in ids:
        splits[f'omit{i}'] = fit(np.delete(ids,i), slice(None), i)

    for field in ('j', 'even', 'odd'):
        for row, band in zip(full, limits(full,splits,field), strict=True):
            row[field+'_range'] = band.tolist()
    c = full[1]
    for field in ('direct_even', 'direct_odd'):
        c[field+'_range'] = limits([c], {s:[v[1]] for s,v in splits.items()},field)[0].tolist()
    test = control(k,p)
    raw = np.array(test['residual'])
    raw[W] += j
    test.update(horizontal=float(abs(raw[:N]).max()), vertical=float(abs(raw[N:]).max()),
                distance=float(np.linalg.norm((k-np.array(c['K']))[I])))
    # Positive (negative) side must bracket the load with rising (falling) j.
    sign = 2*side-1
    low, high = (full[0], full[2]) if side else (full[2], full[0])
    spacing = min(np.linalg.norm((np.array(r['K'])-np.array(c['K']))[I])
                  for r in (low,high))
    test['spacing'] = float(spacing)
    test['checks'] = dict(
        raw=bool(test['mixed'] and test['horizontal'] < .005 and test['vertical'] < .0005
                 and abs(test['j']-j) < .003 and test['distance'] < spacing/2),
        direct=bool(c['direct_odd_range'][0] > 0
                    and min(sign*y for y in c['direct_even_range']) > 0),
        relaxed=bool(all(r['odd_range'][0] > 0 and min(sign*y for y in r['even_range']) > 0
                         for r in full)),
        compatible=bool(c['j_range'][0] <= j <= c['j_range'][1]),
        bracket=bool(low['j_range'][1] < j < high['j_range'][0]))
    test.update(rows=full, passed=all(test['checks'].values()))
    return test


if __name__ == '__main__':
    check_anchors()
    print('Both starting profiles reproduced from the archived chains.')
