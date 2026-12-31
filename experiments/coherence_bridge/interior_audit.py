"""CB-003R. Independent reconstruction from the saved arrays and Q calibration."""
from itertools import combinations, product
import json
from pathlib import Path
import sys

import numpy as np
from scipy.stats import binomtest

HERE = Path(__file__).resolve().parent
X, TOL = .9575, .02-1e-12
WALLS, INTERIOR = [0, 10], slice(1, 10)
OTHER = [0, *range(10, 21)]
ARMS = ('sham', 'up', 'down', 'weak_up', 'weak_down')
POLICIES = ('correct', 'opposite', 'weak', 'sham')


def directions():
    cal = json.loads((HERE/'inputs/response-003q.json').read_bytes())
    model = cal['pooled']
    # Dual vector for the wall mean. Orthogonalize the alternating control by QR.
    dual = np.linalg.solve(np.array(model['D']).T, [.5, .5])
    gain = dual @ np.array(model['B'])[:, :9]
    even = (gain+gain[::-1])/2
    q, r = np.linalg.qr(np.column_stack((even, (-1.)**np.arange(9))))
    strong, weak = (q*np.sign(r.diagonal())).T
    assert gain @ strong > 0 and abs(gain @ weak) < 1e-13
    return np.array(cal['anchor']), (None, strong, -strong, weak, -weak)


def fork(raw, stem, initial, axes):
    """Check an unchanged past and the common first gauge block after the write."""
    get = lambda key: raw[f'{stem}_{key}']
    np.testing.assert_array_equal(get('prefix_pre')[0], initial)
    np.testing.assert_array_equal(get('prefix_slow')[0], initial)
    k, s = get('prefix_post')[-1], get('prefix_slow')[-1]
    digest, loops = get('fork_sha256'), get('fork_plaq')
    assert digest.shape==(6,32) and (digest==digest[0]).all()
    assert loops.shape==(5,21) and (loops==get('prefix_plaq')[-1]).all()
    lag = (s-k)[INTERIOR]
    radius = np.hypot(np.linalg.norm(lag), .04)
    first = get('sham_plaq')[:16]
    live, partner = get('sham_post')[0], get('sham_slow')[1]
    tails, errors = [], []
    for arm, axis in zip(ARMS, axes, strict=True):
        np.testing.assert_array_equal(get(arm+'_pre')[0], k)
        slow, post = get(arm+'_slow'), get(arm+'_post')
        np.testing.assert_array_equal(slow[0,OTHER], s[OTHER])
        np.testing.assert_array_equal(get(arm+'_plaq')[:16], first)
        np.testing.assert_array_equal(post[0,OTHER], live[OTHER])
        np.testing.assert_array_equal(slow[1,OTHER], partner[OTHER])
        residual = slow[0]-k
        if axis is None:
            np.testing.assert_array_equal(slow[0], s)
        else:
            np.testing.assert_allclose(residual[INTERIOR], radius*axis, atol=2e-15, rtol=0)
            jump = (residual @ residual - (s-k) @ (s-k))/2
            errors.append(abs(jump-.04**2/2))
        tails.append(post[7:, WALLS])
    return np.stack(tails), k[WALLS].mean() < X, max(errors)


def scores(tails, below):
    # Axes are fork (repeat, kick), branch, late update, wall.
    assert tails.shape == (4,5,9,2)
    endpoint = tails[:,:,0].mean(axis=(0,2))
    strong, weak = (endpoint[1]-endpoint[2])/2, (endpoint[3]-endpoint[4])/2
    chooser = np.where(below, 1, 2)
    policies = {}
    for policy, pick in zip(POLICIES,(chooser, 3-chooser, chooser+2, 0),strict=True):
        positions = tails[np.arange(4),pick]
        policies[policy] = dict(mean=int(np.max(abs(positions.mean(axis=2)-X)) < TOL),
                                walls=int(np.max(abs(positions-X)) < TOL))
    return dict(strong=strong, weak=weak, policies=policies)


def family(rows, tests):
    """Check exact sign tests and compute Holm via closed Bonferroni intersections."""
    d, e = (np.array([r[k] for r in rows]) for k in ('strong','weak'))
    changes = dict(response=d, over_weak=d-e, over_reverse=d+e)
    for control in ('sham','weak','opposite'):
        changes['vs_'+control] = np.array([r['policies']['correct']['walls'] -
                                           r['policies'][control]['walls'] for r in rows])
    assert changes.keys()==tests.keys()
    raw = {}
    for name, delta in changes.items():
        wins, losses = np.count_nonzero(delta>0), np.count_nonzero(delta<0)
        n = wins+losses
        raw[name] = binomtest(wins,n).pvalue if n else 1.
        assert [tests[name][k] for k in ('wins','losses','ties')]==[wins,losses,32-n]
    adjusted = dict.fromkeys(raw,0.)
    for length in range(1,len(raw)+1):
        for subset in combinations(raw,length):
            p = min(1.,length*min(raw[name] for name in subset))
            for name in subset:
                adjusted[name] = max(adjusted[name],p)
    for name in raw:
        np.testing.assert_allclose([tests[name]['p'],tests[name]['adjusted']],
                                   [raw[name],adjusted[name]],atol=1e-14,rtol=0)


def audit(folder):
    result = json.loads((folder/'summary.json').read_bytes())['result']
    anchor, axes = directions()
    rows, jumps = [], []
    for batch, i in product(range(4),range(8)):
        with np.load(folder/f'world-{batch}-{i}.npz',allow_pickle=False) as raw:
            hashes = raw['launch_sha256']
            assert hashes.shape==(5,32) and (hashes==hashes[0]).all()
            np.testing.assert_array_equal(raw['warm_K'],anchor)
            forks = []
            for rep, kick in product('AB',('minus','plus')):
                start = anchor.copy()
                start[WALLS] += -.02 if kick=='minus' else .02
                forks.append(fork(raw,f'{rep}_{kick}',start,axes))
            tails, below, errors = zip(*forks)
            jumps.extend(errors)
            rows.append(scores(np.stack(tails),below))
    assert max(jumps)<1e-14
    for row, saved in zip(rows,result['starts'],strict=True):
        for key in ('strong','weak'):
            np.testing.assert_allclose(row[key],saved[key],atol=1e-14,rtol=0)
        for policy, record in row['policies'].items():
            for key,value in record.items():
                assert value==saved['policies'][policy][key]
    for policy in POLICIES:
        for key in ('mean','walls'):
            assert sum(row['policies'][policy][key] for row in rows)==result['policies'][policy][key]
    family(rows,result['tests'])
    print('Rebuilt 128 matched forks, write costs, first wall responses, sustained scores and six tests.')
    print('Maximum absolute write cost discrepancy', max(jumps))


if __name__=='__main__':
    audit(Path(sys.argv[1]))
