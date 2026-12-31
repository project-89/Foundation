"""After CB-003S. What could perfect selection at the existing time rescue?

Keep each history, pass threshold and time window fixed. A hindsight
chooser may see all outcomes and select once per history. These are
finite-archive upper bounds, never implementable policies or new tests.
"""
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np

from interior_score import X, AT, TOL
from surprise_design import TREATMENTS, WALL
from surprise_followup import FORKS, HERE, OUT
from thickness_study import encode, manifest


def feasible(inside, columns):
    # world, arm, history, check. One arm for an entire history.
    subset = inside[:,columns]
    success = subset.all(axis=-1).any(axis=1).all(axis=1)
    # Independent enumeration per history, with one common pass requirement.
    for world,yes in zip(subset,success,strict=True):
        possible = [set(np.flatnonzero(history.all(axis=1))) for history in world.transpose(1,0,2)]
        assert bool(yes)==all(possible)
    return dict(stayed=int(success.sum()),first=int(subset[:,:,:,0].any(axis=1).all(axis=1).sum()),
                by_start=success.tolist())


def derive():
    assert manifest(OUT)==(OUT/'SHA256SUMS').read_text()
    r = json.loads((OUT/'summary.json').read_bytes())['result']
    trajectories = []
    for b,i in product(range(4),range(8)):
        with np.load(OUT/f'world-{b}-{i}.npz',allow_pickle=False) as f:
            trajectories.append([[f[f'{rep}_{kick}_{a}_post'][AT:,WALL]
                                  for rep,kick in FORKS] for a in TREATMENTS])
    y = np.array(trajectories)
    assert y.shape==(32,7,4,9,2)
    large = [TREATMENTS.index('large_'+d) for d in ('up','down')]
    sets = dict(large=large,large_or_none=[0,*large],any=list(range(len(TREATMENTS))))
    indexes = np.array([[TREATMENTS.index('large_'+sign) for sign in s['chosen']['wall']]
                        for s in r['starts']])
    results = {}
    for name,ok in [('walls',(abs(y-X)<TOL).all(axis=-1)),('mean',abs(y.mean(axis=-1)-X)<TOL)]:
        chosen = ok[np.arange(32)[:,None],indexes,np.arange(4)[None,:]]
        check = chosen.all(axis=1)
        jointly = check.all(axis=1)
        assert int(jointly.sum())==r['policies']['large_wall'][name]
        choices = {k:feasible(ok,cols) for k,cols in sets.items()}
        assert np.all(~jointly | np.array(choices['large']['by_start']))
        first_miss = ~check[:,0]
        late_miss = check[:,0]&~jointly
        results[name] = dict(large_wall=dict(instant=check.sum(axis=0).tolist(),
                            first_miss=int(first_miss.sum()),subsequent_only=int(late_miss.sum()),
                            failed_by_history=(~chosen.all(axis=-1)).sum(axis=0).tolist(),
                            stayed=int(jointly.sum())),hindsight=choices)
    return results


if __name__=='__main__':
    path = HERE/'receipts/limits-003s.json'
    blob = encode(derive())
    if sys.argv[1:]==['create']:
        with path.open('xb') as f:
            f.write(blob)
    assert path.read_bytes()==blob
    print('Rebuilt the fixed-time hindsight bounds and first misses from every saved continuation.')
