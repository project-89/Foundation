"""CB-003Q. Independent check using P warmups and the released Q arrays only."""
import json
from itertools import combinations
from pathlib import Path
import sys

import numpy as np
from scipy.stats import binomtest

from interacting_clr import R
from slab_spectrum import V_SCALE

HERE = Path(__file__).resolve().parent
FILES = [f'world-{b}-{i}.npz' for b in range(4) for i in range(8)]
W = [0, 10]
I = [i for i in range(21) if i not in W]
X, TOL = .9575, .02-1e-12


def tangent():
    warm = []
    for name in FILES:
        with np.load(HERE/'receipts/cb-003p'/name) as src:
            k = src['warm_K']
            warm.append(src['warm_plaq'][64:])
    p = np.vstack(warm)
    h, v = p[:, :11], p[:, 11:]
    links = np.pad(v, ((0, 0), (1, 1)))
    horiz = (12*h + links[:, :-1] + links[:, 1:]) / ([13]+[14]*9+[13])
    y = np.vstack((np.c_[horiz, v], np.c_[horiz[:, ::-1], v[:, ::-1]]))
    assert y.shape == (12288, 21) and np.all(k[W] == X)
    c = np.cov(y.T, ddof=0)[W]*64*([10]*11+[500*V_SCALE]*10)
    stiff = np.eye(2)*(1-X*R(X, 1)/R(X))/(3*R(X))-c[:, W]
    assert np.linalg.eigvalsh(stiff).min() > 0
    return k, stiff, c[:, I], y[:, W].mean(axis=0)-X/(3*R(X))


def panel(out, mode, calibration):
    k, stiff, cross, bias = calibration
    profiles, partners, loads = [], [], []
    for name in FILES:
        with np.load(out/name) as src:
            def read(field):
                return np.array([[src[f'{mode}_{rep}_{arm}_{field}']
                                  for arm in ('minus', 'center', 'plus')] for rep in 'AB'])
            profiles.append(read('post'))
            if mode == 'elastic':
                partners.append(read('slow')[:, :, 16:25, W])
            loads.append(src['j'].item())
            np.testing.assert_array_equal(src['warm_K'], k)
    post = np.array(profiles)
    origin, observed = post[:, :, :, 15:24], post[:, :, :, 23:32, W]
    assert observed.shape == (32, 2, 3, 9, 2)
    wall = origin[..., W]
    offset = np.array(loads)[:, None, None, None, None] + bias
    own = offset + (origin[..., I]-k[I]) @ cross.T
    targets = {name:X + np.linalg.solve(stiff, rhs.reshape(-1, 2).T).T.reshape(rhs.shape)
               for name, rhs in [('own', own), ('constant', offset)]}
    targets['swap'] = targets['own'][:, ::-1]
    forecast = {'persist':wall}
    for name, target in targets.items():
        live = wall.copy()
        slow = np.array(partners) if partners else None
        for _ in range(256):
            change = R(X)*((target-live) @ stiff.T)
            if slow is not None:
                lag = live-slow
                slow += 3/64*lag
                change -= lag
            live += 3/64*change
        forecast[name] = live

    result = {('forecast', name):((guess-observed)**2).mean(axis=(1, 2, 3, 4))
              for name, guess in forecast.items()}
    for name, target in dict(targets, fixed=X).items():
        error = observed-target
        result['relation', name] = (error[:, :, 1]**2).mean(axis=(1, 2, 3))
        pushed = error[:, :, ::2]
        result['held', name, 'walls'] = (abs(pushed) < TOL).all(axis=(1, 2, 3, 4))
        signs = (abs(pushed.mean(axis=-1)) < TOL).all(axis=(1, 3))
        result['held', name, 'mean'] = signs.all(axis=1)
        result['held', name, 'minus'], result['held', name, 'plus'] = signs.T
    low, high = (observed[:, :, idx].mean(axis=-1) for idx in (0, 2))
    mid = (low+high)/2
    replication = dict(held=result['held', 'fixed', 'mean'].astype(int),
                       scatter=np.mean((mid[:, 0]-mid[:, 1])**2, axis=1)/(2*.02**2),
                       peak_gap=abs(high-low).max(axis=2).mean(axis=1)/.04)
    return result, replication


def family(changes, saved):
    """Exact two-sided tests with Holm expressed as closed Bonferroni tests."""
    assert changes.keys() == saved.keys()
    raw = {}
    for key, change in changes.items():
        wins, losses = (int(np.count_nonzero(sign*change > 0)) for sign in (1, -1))
        n = wins+losses
        raw[key] = binomtest(wins, n).pvalue if n else 1.
        assert [saved[key][f] for f in ('wins', 'losses', 'ties')] == [wins, losses, 32-n]
    adjusted = dict.fromkeys(raw, 0.)
    for length in range(1, len(raw)+1):
        for subset in combinations(raw, length):
            p = min(1., length*min(raw[f] for f in subset))
            for f in subset:
                adjusted[f] = max(adjusted[f], p)
    for f in raw:
        np.testing.assert_allclose([raw[f], adjusted[f]], [saved[f]['p'], saved[f]['adjusted']],
                                   atol=1e-14, rtol=0)


def audit(out, summary):
    tracking, result = summary['tracking'], summary['result']
    calibration = tangent()
    replication, changes = {}, {}
    for mode in ('full', 'elastic'):
        rows, baseline = panel(out, mode, calibration)
        replication[mode] = baseline
        for f, values in baseline.items():
            actual = [r[f] for r in result['modes'][mode]['starts']]
            np.testing.assert_allclose(values, actual, atol=1e-13, rtol=0)
        for key, values in rows.items():
            totals = tracking['modes'][mode]
            actual = totals['starts']
            for part in key:
                actual = [r[part] for r in actual]
                totals = totals[part]
            np.testing.assert_allclose(values, actual, atol=1e-14, rtol=0)
            category, name = key[:2]
            total = values.sum() if category == 'held' else values.mean()
            np.testing.assert_allclose(total, totals, atol=1e-14, rtol=0)
            if category != 'held' and name != 'own':
                changes[f'{mode}.{category}.{name}'] = values-rows[category, 'own']
    family(changes, tracking['tests'])
    family({f:(replication['elastic'][f]-replication['full'][f])*(1 if f=='held' else -1)
            for f in replication['full']}, result['tests'])
    print('Rebuilt the forecasts, unpushed errors, sustained scores and both Holm families.')


if __name__ == '__main__':
    path = Path(sys.argv[1])
    audit(path, json.loads((path/'summary.json').read_bytes()))
