"""CB-003T. Independently reconstruct the timed interventions and decisions."""
from itertools import combinations, product
import json
from pathlib import Path
import sys

import numpy as np
from scipy.stats import binomtest

from surprise_audit import OTHER, TOL, WALLS, WRITE, X, check, copies, geometry

DELAYS = (0,1,2,4)
DIRECTIONS = ('up','down')


def timeline(raw, name, initial, partner, delay, axis, reference):
    """Join all parts on the shock clock. The first post row is update 1."""
    copies(raw, name+'_tail', name+'_2', 1)
    live, slow = initial, partner
    trace = {}
    for d,stop in zip(DELAYS,(1,2,4,20),strict=True):
        part = {k:raw[f'{name}_{d}_{k}'] for k in ('pre','post','slow','plaq')}
        n = stop-d
        assert part['pre'].shape==part['post'].shape==(n,21)
        assert part['slow'].shape==(n+1,21) and part['plaq'].shape==(16*n,21)
        assert np.array_equal(part['pre'][0],live)
        assert np.array_equal(part['pre'][1:],part['post'][:-1])
        reset = part['slow'][0]
        if d==delay:
            assert np.array_equal(reset[OTHER],slow[OTHER])
            delta,old = reset-live,slow-live
            np.testing.assert_allclose(delta[WRITE],.04*axis,rtol=0,atol=2e-15)
            assert abs(delta@delta-old@old-(.04**2-old[WRITE]@old[WRITE]))<2e-14
            # The gauge block and unaffected coordinates still match the untreated copy.
            assert np.array_equal(part['plaq'][:16],reference[d]['plaq'][:16])
            assert np.array_equal(part['post'][0,OTHER],reference[d]['post'][0,OTHER])
            assert np.array_equal(part['slow'][1,OTHER],reference[d]['slow'][1,OTHER])
        else:
            assert np.array_equal(reset,slow)
            if delay is not None and d<delay:
                assert all(np.array_equal(part[k],reference[d][k]) for k in part)
        live,slow = part['post'][-1],part['slow'][-1]
        trace[d] = part
    y = np.vstack([part['post'] for part in trace.values()])
    return trace,y[11:20,WALLS]


def fork(raw, rep, shock, inside, gain, broad):
    name = f'{rep}_{shock}'
    before = raw[f'{rep}_settle_post'][-1]
    live, slow = before.copy(),raw[f'{rep}_settle_slow'][-1].copy()
    for state in (live,slow):
        state[WALLS] += -.02 if shock=='minus' else .02
    sham,late = timeline(raw,name+'_sham',live,slow,None,None,None)
    tails, chosen = {'sham':late}, {}
    for d in DELAYS:
        k = sham[d]['pre'][0]
        signals = {f'fixed{d}':live[WALLS].mean()-X}
        if d:
            signals[f'wall{d}'] = k[WALLS].mean()-X
            signals[f'interior{d}'] = gain @ (k[inside]-before[inside])
        arms = {}
        for sign,axis in zip(DIRECTIONS,(broad,-broad),strict=True):
            _, arms[sign] = timeline(raw,f'{name}_d{d}_{sign}',live,slow,d,axis,sham)
        for policy,x in signals.items():
            chosen[policy] = 'up' if x<0 else 'down'
            tails[policy] = arms[chosen[policy]]
    return chosen,tails


def world(raw, saved, anchor, *projection):
    copies(raw,'launch','warm',2)
    for r in 'AB':
        copies(raw,r+'_shock',r+'_settle',18)
        for field in ('pre','slow'):
            assert np.array_equal(raw[f'{r}_settle_{field}'][0],anchor)
    histories = [fork(raw,r,k,*projection) for r,k in product('AB',('minus','plus'))]
    assert saved['chosen']=={key:[c[key] for c,_ in histories] for key in histories[0][0]}
    row = {}
    opposite = ('up','down')*2
    for policy in histories[0][1]:
        walls = np.stack([tails[policy] for _,tails in histories])
        assert walls.shape==(4,9,2)
        mean_error = abs(walls.mean(axis=-1)-X)
        worst = abs(walls-X).max(axis=(0,2))
        hits = sum(c.get(policy)==s for (c,_),s in zip(histories,opposite,strict=True))
        row[policy] = dict(walls=int(worst.max()<TOL),mean=int(mean_error.max()<TOL),
                           mse=float(np.mean((walls-X)**2)),peak=float(worst.max()),
                           peak_mean=float(mean_error.max()),opposed=hits,
                           first_mse=float(np.mean((walls[:,0]-X)**2)),
                           instant=(worst<TOL).tolist(),
                           by_update=(np.maximum.accumulate(worst)<TOL).tolist(),
                           endpoint=(mean_error[:,-1]<TOL).reshape(2,2).tolist())
        check(row[policy],saved['policies'][policy])
    return row


def totals(rows, policies):
    assert rows[0].keys()==policies.keys() and len(rows)==32
    for policy in policies:
        records = [row[policy] for row in rows]
        end = np.array([r['endpoint'] for r in records])
        joint = end.all(axis=-1)
        batches = joint.reshape(4,8,2).sum(axis=1)
        held = sum(r['mean'] for r in records)
        hit = held>=24 and end.sum(axis=0).min()>=26 and joint.sum(axis=0).min()>=24
        for f in ('first_mse','peak','peak_mean'):
            np.testing.assert_allclose(sum(r[f] for r in records)/32,policies[policy][f],rtol=1e-14,atol=0)
        check(dict(mean=held, walls=sum(r['walls'] for r in records),
                   mse=sum(r['mse'] for r in records)/32,
                   opposed=sum(r['opposed'] for r in records),
                   instant=np.sum([r['instant'] for r in records],axis=0).tolist(),
                   by_update=np.sum([r['by_update'] for r in records],axis=0).tolist(),
                   per_sign=end.sum(axis=0).tolist(),joint=joint.sum(axis=0).tolist(),
                   batch_joint=batches.tolist(),legacy_target=bool(hit and batches.min()>=4)),
              policies[policy])


def family(rows, tests):
    """Use the exact binomial test and all closed Bonferroni intersections."""
    raw,changes = {},{}
    for field,control in product(('mse','walls'),('fixed4','sham')):
        key = f'{field}.{control}'
        d = np.array([r['fixed0'][field]-r[control][field] for r in rows])
        changes[key] = gain = d if field=='walls' else -d
        wins,losses = np.count_nonzero(gain>0),np.count_nonzero(gain<0)
        n = wins+losses
        raw[key] = binomtest(wins,n).pvalue if n else 1.
        check(dict(wins=wins,losses=losses,ties=32-n),tests[key])
    assert raw.keys()==tests.keys()
    adjusted = dict.fromkeys(raw,0.)
    for size in range(1,len(raw)+1):
        for subset in combinations(raw,size):
            bound = min(1.,size*min(raw[k] for k in subset))
            for k in subset:
                adjusted[k] = max(adjusted[k],bound)
    for key,p in raw.items():
        t, gain, adj = tests[key],changes[key],adjusted[key]
        np.testing.assert_allclose([p,adj,gain.mean()],[t['p'],t['adjusted'],t['mean_change']],
                                   rtol=0,atol=1e-14)
        assert t['gain']==bool(adj<=.05 and np.sign(gain).sum()>0 and gain.mean()>0)


def audit(folder):
    result = json.loads((folder/'summary.json').read_bytes())['result']
    data = geometry()
    rows = []
    for (b,i),saved in zip(product(range(4),range(8)),result['starts'],strict=True):
        with np.load(folder/f'world-{b}-{i}.npz',allow_pickle=False) as archive:
            rows.append(world(dict(archive),saved,*data))
    totals(rows,result['policies'])
    family(rows,result['tests'])
    assert result['passed']==(result['policies']['fixed0']['legacy_target'] and
                              all(v['gain'] for v in result['tests'].values()))
    print('Rebuilt 128 shocks, 1,152 timed branches, choices, fixed checks and four Holm tests.')


if __name__=='__main__':
    audit(Path(sys.argv[1]))
