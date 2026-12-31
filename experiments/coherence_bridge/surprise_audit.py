"""CB-003S. Reconstruct the operators, decisions and paired tests from raw arrays."""
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np
from scipy.stats import binomtest

HERE = Path(__file__).resolve().parent
X, TOL = .9575, .02-1e-12
WALLS, WRITE = [0, 10], slice(1, 10)
OTHER = [0, *range(10, 21)]
RADII = dict(large=.04, medium=.008, small=.0014)


def geometry():
    cal = json.loads((HERE/'inputs/response-003q.json').read_bytes())
    inside = cal['interior']
    assert inside == [i for i in range(21) if i not in WALLS]
    model = cal['pooled']
    dual = np.linalg.solve(np.array(model['D']).T, [.5, .5])
    gain = dual @ np.array(model['B'])
    broad = gain[:9]+gain[:9][::-1]
    return np.array(cal['anchor']), inside, gain, broad/np.linalg.norm(broad)


def copies(raw, event, parent, n):
    digests, loops = raw[event+'_sha256'], raw[event+'_plaq']
    assert digests.shape==(n+1,32) and (digests==digests[0]).all()
    assert loops.shape==(n,21) and (loops==raw[parent+'_plaq'][-1]).all()


def fork(raw, rep, shock, inside, gain, broad):
    before = raw[f'{rep}_settle_post'][-1]
    slow = raw[f'{rep}_settle_slow'][-1]
    get = lambda field: raw[f'{rep}_{shock}_{field}']
    for field, prior in [('pre', before), ('slow', slow)]:
        shifted = prior.copy()
        shifted[WALLS] += -.02 if shock=='minus' else .02
        np.testing.assert_array_equal(get('gap_'+field)[0], shifted)
    copies(raw, f'{rep}_{shock}_fork', f'{rep}_{shock}_gap', 7)
    k, s = get('gap_post')[-1], get('gap_slow')[-1]
    signals = dict(plan=before[WALLS].mean()-X, wall=k[WALLS].mean()-X,
                   interior=gain @ (k[inside]-before[inside]))
    chosen = {name:'up' if value<0 else 'down' for name,value in signals.items()}

    first, live, partner = get('sham_plaq')[:16], get('sham_post')[0], get('sham_slow')[1]
    np.testing.assert_array_equal(get('sham_pre')[0], k)
    np.testing.assert_array_equal(get('sham_slow')[0], s)
    tails = dict(sham=get('sham_post')[7:,WALLS])
    old = s[WRITE]-k[WRITE]
    for size, radius in RADII.items():
        for direction, sign in [('up',1), ('down',-1)]:
            arm = f'{size}_{direction}_'
            start = get(arm+'slow')[0]
            np.testing.assert_array_equal(get(arm+'pre')[0], k)
            np.testing.assert_array_equal(start[OTHER], s[OTHER])
            delta = start-k
            np.testing.assert_allclose(delta[WRITE], sign*radius*broad, rtol=0, atol=2e-15)
            jump = (delta @ delta - (s-k) @ (s-k))/2
            assert abs(jump - (radius**2-old@old)/2) < 1e-14
            np.testing.assert_array_equal(get(arm+'plaq')[:16], first)
            np.testing.assert_array_equal(get(arm+'post')[0,OTHER], live[OTHER])
            np.testing.assert_array_equal(get(arm+'slow')[1,OTHER], partner[OTHER])
        for policy, direction in chosen.items():
            tails[f'{size}_{policy}'] = get(f'{size}_{direction}_post')[7:,WALLS]
    return chosen, tails


def world(raw, saved, anchor, *projection):
    copies(raw, 'launch', 'warm', 2)
    for rep in 'AB':
        copies(raw, rep+'_shock', rep+'_settle', 2)
        for field in ('pre','slow'):
            np.testing.assert_array_equal(raw[f'{rep}_settle_{field}'][0], anchor)
    forks = [fork(raw, r, a, *projection) for r,a in product('AB',('minus','plus'))]
    assert saved['chosen']=={p:[choice[p] for choice,_ in forks] for p in forks[0][0]}
    row = {}
    for policy in forks[0][1]:
        walls = np.stack([t[policy] for _,t in forks])
        assert walls.shape==(4,9,2)
        means = abs(walls.mean(axis=2)-X)<TOL
        row[policy] = dict(walls=int(abs(walls-X).max()<TOL), mean=int(means.all()),
                           mse=float(np.mean((walls-X)**2)),
                           endpoint=means[:,-1].reshape(2,2).tolist())
        check(row[policy], saved['policies'][policy])
    return row


def check(values, saved):
    for key,value in values.items():
        if key=='mse':
            np.testing.assert_allclose(value, saved[key], rtol=1e-14, atol=0)
        else:
            assert value==saved[key], key


def blind(raw, saved):
    """Optimize each repeat separately, with one sign for both shocks."""
    bounds = {}
    for size in RADII:
        err = np.stack([raw[f'{r}_{a}_{size}_{s}_post'][7:,WALLS]-X
                        for r,s,a in product('AB',('up','down'),('minus','plus'))])
        err = err.reshape(2,2,36)
        feasible = (abs(err)<TOL).all(axis=2).any(axis=1)
        best = np.mean(err**2,axis=2).min(axis=1)
        bounds[size] = dict(walls=int(feasible.all()),mse=float(best.mean()))
        check(bounds[size],saved[size])
    return bounds


def totals(rows, policies):
    for policy in rows[0]:
        records = [r[policy] for r in rows]
        end = np.array([r['endpoint'] for r in records])
        joint = end.all(axis=2)
        batches = joint.reshape(4,8,2).sum(axis=1)
        mean = sum(r['mean'] for r in records)
        hit = mean>=24 and end.sum(axis=0).min()>=26 and joint.sum(axis=0).min()>=24
        check(dict(mean=mean, walls=sum(r['walls'] for r in records),
                   mse=sum(r['mse'] for r in records)/32, per_sign=end.sum(axis=0).tolist(),
                   joint=joint.sum(axis=0).tolist(), batch_joint=batches.tolist(),
                   legacy_target=bool(hit and batches.min()>=4)), policies[policy])


def family(rows, tests):
    raw, changes = {}, {}
    for size, sensor, field, control in product(RADII, ('wall','interior'),
                                                 ('mse','walls'), ('plan','sham')):
        key = f'{size}_{sensor}.{field}.{control}'
        baseline = f'{size}_plan' if control=='plan' else 'sham'
        d = np.array([r[f'{size}_{sensor}'][field]-r[baseline][field] for r in rows])
        changes[key] = gain = d if field=='walls' else -d
        wins, losses = np.count_nonzero(gain>0), np.count_nonzero(gain<0)
        n = wins+losses
        raw[key] = binomtest(wins,n).pvalue if n else 1.
        check(dict(wins=wins,losses=losses,ties=32-n),tests[key])
    assert raw.keys()==tests.keys()
    # In the closed Bonferroni test, each distinct threshold q <= p gives
    # the largest subset containing the tested hypothesis with minimum q.
    for key,p in raw.items():
        adj = min(1.,max(q*sum(v>=q for v in raw.values()) for q in raw.values() if q<=p))
        t, gain = tests[key], changes[key]
        np.testing.assert_allclose([p,adj,gain.mean()],[t['p'],t['adjusted'],t['mean_change']],
                                   rtol=0,atol=1e-14)
        assert t['gain']==bool(adj<=.05 and np.sign(gain).sum()>0 and gain.mean()>0)


def audit(folder):
    result = json.loads((folder/'summary.json').read_bytes())['result']
    data = geometry()
    rows, bounds = [], []
    for (b,i), saved in zip(product(range(4),range(8)),result['starts'],strict=True):
        with np.load(folder/f'world-{b}-{i}.npz',allow_pickle=False) as archive:
            raw = dict(archive)
        rows.append(world(raw,saved,*data))
        bounds.append(blind(raw,saved['blind_bounds']))
    for size in RADII:
        check(dict(walls=sum(b[size]['walls'] for b in bounds),
                   mse=sum(b[size]['mse'] for b in bounds)/32),result['blind_bounds'][size])
    totals(rows,result['policies'])
    family(rows,result['tests'])
    for size,sensor in product(RADII,('wall','interior')):
        key = f'{size}_{sensor}'
        d = {f:all(result['tests'][f'{key}.{f}.{c}']['gain'] for c in ('plan','sham'))
             for f in ('mse','walls')}
        d['passed'] = all(d.values()) and result['policies'][key]['legacy_target']
        assert result['decisions'][key]==d
    assert result['passed']==result['decisions']['large_wall']['passed']
    print('Rebuilt 128 shocks, 896 assignments, choices, late errors, stays and 24 Holm tests.')


if __name__=='__main__':
    audit(Path(sys.argv[1]))
