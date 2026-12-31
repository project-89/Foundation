"""Post hoc, CB-003T. How much of the best delivery time is repeatable?

Choose a single delay using the largest wall error across BOTH shocks of
one release. Freeze it for both shocks of the other release from the same
preparation. Each direction of transfer is reported separately. This cannot
supply a joint two-release success count or an independent validation study.
"""
import json
from pathlib import Path
import sys

import numpy as np

from timing_followup import HERE, OUT, DELAYS, FORKS, TOL, X, window
from thickness_study import encode, manifest


def bounds(peak):
    # Start × delay × release × sign, peak already includes the entire window.
    ok = peak<TOL
    return dict(one_per_start=int(ok.all(axis=(2,3)).any(axis=1).sum()),
                one_per_release=int(ok.all(axis=3).any(axis=1).all(axis=1).sum()),
                one_per_history=int(ok.any(axis=1).all(axis=(1,2)).sum()),
                passing_delay_histogram=np.bincount(ok.sum(axis=1).ravel(),minlength=5).tolist())


def transfer(worst,source,dest):
    train,test = worst[:,:,source],worst[:,:,dest]
    # DELAYS is ascending, so exact ties use the earlier delivery.
    selected = np.argmin(train,axis=1)
    observed = test[np.arange(len(test)),selected]
    counts = (test<TOL).sum(axis=0)
    return dict(source='AB'[source],destination='AB'[dest],
                choices=np.array(DELAYS)[selected].tolist(),
                choice_counts=np.bincount(selected,minlength=4).tolist(),
                passed=(observed<TOL).tolist(),hits=int((observed<TOL).sum()),
                fixed=counts.tolist(),uniform_expected=float(counts.mean()),
                hindsight=int((test.min(axis=1)<TOL).sum()),
                mean_peak=float(observed.mean()),fixed_mean_peak=test.mean(axis=0).tolist())


def analyze():
    assert manifest(OUT)==(OUT/'SHA256SUMS').read_text()
    data = json.loads((OUT/'summary.json').read_bytes())
    paths = []
    for w,s in zip(data['worlds'],data['result']['starts'],strict=True):
        with np.load(OUT/'world-{batch}-{rep}.npz'.format(**w),allow_pickle=False) as f:
            picks = s['chosen']['fixed0']
            paths.append([[window(f,r,k,f'd{d}_{p}') for (r,k),p in zip(FORKS,picks,strict=True)]
                          for d in DELAYS])
    paths = np.array(paths).reshape(32,4,2,2,9,2)
    peak = abs(paths-X).max(axis=(4,5))
    mean_peak = abs(paths.mean(axis=5)-X).max(axis=4)
    bound = dict(walls=bounds(peak),mean=bounds(mean_peak))
    saved = json.loads((HERE/'receipts/followup-003t.json').read_bytes())['ceilings']['timing']
    for key,loss in [('walls',peak),('mean',mean_peak)]:
        assert bound[key]['one_per_history']==saved[key]['stayed']
        for i,d in enumerate(DELAYS):
            assert int((loss[:,i]<TOL).all(axis=(1,2)).sum())==data['result']['policies'][f'fixed{d}'][key]
    worst = peak.max(axis=3)
    return dict(delays=DELAYS,bounds=bound,forward=transfer(worst,0,1),reverse=transfer(worst,1,0))


if __name__=='__main__':
    path = HERE/'receipts/transfer-003t.json'
    blob = encode(analyze())
    if sys.argv[1:]==['create']:
        with path.open('xb') as handle:
            handle.write(blob)
    assert path.read_bytes()==blob
    print('Rebuilt post hoc timing bounds and separate cross-release comparisons.')
