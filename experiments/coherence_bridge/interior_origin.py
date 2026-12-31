"""CB-003R after lock. What part of the natural lag survives in the stored state?

Rebuild the partner just before the write directly from the measured path.
No new draws, formal claims, tuning or statistical tests.
"""
import json
from itertools import product
from pathlib import Path
import sys

import numpy as np

from average_paths import DEG, R
from interior_design import I, HIGH
from interior_paths import KICKS, REPEATS, stem
from thickness_study import encode

HERE = Path(__file__).resolve().parent
OUT = HERE/'receipts/cb-003r'
DST = HERE/'receipts/origin-003r.json'


def history(raw):
    # Internal horizontal layer alignment. There are no load terms here.
    def read(field):
        return np.array([raw[stem(r,k,'prefix')+'_'+field] for r,k in product(REPEATS,KICKS)])
    p = read('plaq').reshape(4,16,16,21).mean(axis=2)
    assert p.min()>0
    c = (12*p[:,:,1:10]+p[:,:,11:20]+p[:,:,12:21])/14
    k = read('pre')[:,:,I]
    slow = read('slow')[:,:,I]
    # Rebuild the observed path from the initial profile and measured loop
    # blocks alone. Keep the recorded partners solely for comparison.
    initial = k[:,0].copy()
    live = initial.copy()
    partner = initial.copy()
    for t in range(16):
        np.testing.assert_allclose(live,k[:,t],atol=1e-12,rtol=0)
        np.testing.assert_allclose(partner,slow[:,t],atol=1e-12,rtol=0)
        for _ in range(32):
            lag = live-partner
            live,partner = (live+(3/64)*(c[:,t]*R(live)-2*live/DEG[I]-lag),
                            partner+(3/64)*lag)
    np.testing.assert_allclose(partner,slow[:,-1],atol=1e-12,rtol=0)
    # For an additional unrolling check use the exact saved block inputs.
    s = slow[:,:-1].copy()
    seen = []
    step = 3/64
    for _ in range(32):
        seen.append(k)
        diff = k-s
        k,s = k+step*(c*R(k)-2*k/DEG[I]-diff),s+step*diff
    np.testing.assert_allclose(k,read('post')[:,:,I],atol=1e-12,rtol=0)
    traj = np.stack(seen,axis=2).reshape(4,512,9)
    # Unroll the EMA without feeding partner values into the sum.
    q = 1-step
    coeff = step*q**np.arange(511,-1,-1)
    reconstructed = q**512*slow[:,0]+np.einsum('t,nti->ni',coeff,traj)
    err = float(np.max(abs(reconstructed-slow[:,-1])))
    assert err<1e-12
    # An alternative identity uses only the sequence of live increments.
    dk = np.diff(np.concatenate((traj,k[:,-1:]),axis=1),axis=1)
    residual = -np.einsum('t,nti->ni',q**np.arange(511,-1,-1),dk)
    np.testing.assert_allclose(residual,slow[:,-1]-k[:,-1],atol=1e-12,rtol=0)
    return err,residual


def describe():
    summary = json.loads((OUT/'summary.json').read_bytes())
    result = summary['result']
    errors,profiles,signs = [],[],[]
    for w,row in zip(summary['worlds'],result['starts'],strict=True):
        with np.load(OUT/'world-{batch}-{rep}.npz'.format(**w),allow_pickle=False) as file:
            err,resid = history(file)
        errors.append(err)
        profiles.extend(resid)
        np.testing.assert_allclose(np.linalg.norm(resid,axis=1),row['prior_lag'],atol=1e-12,rtol=0)
        signs.extend(a==b for a,b in zip(row['chosen'],['up','down']*2,strict=True))
    response = np.array([s['response_by_fork'] for s in result['starts']])[:,:,:,0]
    start_mean = response.mean(axis=(1,2))
    np.testing.assert_allclose(start_mean,[s['strong'] for s in result['starts']],atol=1e-15,rtol=0)
    return dict(forks=len(signs),sign_agreement=sum(signs),max_history_error=max(errors),
                kernel_carry_per_update=(61/64)**32,
                norm_median=float(np.median(np.linalg.norm(profiles,axis=1))),
                projected_median=float(np.median(abs(profiles@HIGH))),
                direction_by_fork=int((response.mean(axis=2)>0).sum()),
                both_walls_by_fork=int((response>0).all(axis=2).sum()),
                min_start_mean=float(start_mean.min()),max_start_mean=float(start_mean.max()),
                batch_means=start_mean.reshape(4,8).mean(axis=1).tolist())


if __name__=='__main__':
    blob = encode(describe())
    if sys.argv[1:]==['create']:
        with DST.open('xb') as f:
            f.write(blob)
    assert blob==DST.read_bytes()
    print('Reconstructed all pre-write interior partners from recorded live paths.')
