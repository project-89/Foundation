"""CB-003R. Reconstruct live and partner motion, including the intervention work."""
from itertools import product

import numpy as np

from average_paths import A, BLOCK, COUNTS, DEG, N, R, WALL, weights
from filter_ledger import DT
from interior_design import H, TREATMENTS
from interior_paths import KICKS, REPEATS, stem


def storage(k,s):
    return .5*np.sum((k-s)**2,axis=-1)


def ledger(row):
    """One intact world. Each prefix is stored once, then five continuations."""
    names = [stem(r,k,a) for r,k,a in product(REPEATS,KICKS,('prefix',*TREATMENTS))]
    def get(field):
        return np.stack([row[n+'_'+field] for n in names])
    pre,post,slow = get('pre'),get('post'),get('slow')
    blocks = get('plaq').reshape(*pre.shape[:2],BLOCK,len(DEG)).mean(axis=2)
    j = float(row['j'])
    weight = weights(N)
    source_error = float(abs(get('beta')-(pre*weight)@A/COUNTS).max())
    alignment = np.maximum(blocks,0.)@A.T
    driver = alignment.copy()
    driver[...,WALL] += j
    k,s = pre.copy(),slow[:,:-1].copy()
    zeros = np.zeros(len(names))
    weighted = align_work = cost = rate = dissipation = loss = correction = zeros
    flow_in = flow_out = zeros
    impulse = np.zeros_like(k)
    def total(x):
        return x.sum(axis=(1,2))
    for _ in range(32):
        mob = R(k)
        f = driver*mob - 2*k/DEG
        lag = k-s
        u = f-lag
        change = DT*u
        k,s = k+change,s+DT*lag
        assert k.min()>0 and k.max()<6
        impulse += DT*f
        rate = rate+total(change*f)
        dissipation = dissipation+DT*total(u*u)
        loss = loss+DT*total(lag*lag)
        correction = correction-.5*DT**2*total((u-lag)**2)
        weighted = weighted+total(weight*change*f/mob)
        align_work = align_work+total(weight*change*alignment)
        cost = cost+total(weight*change*2*(k-change)/(DEG*mob))
        signed = 10*j*change[...,WALL].sum(axis=2)
        flow_in = flow_in+np.maximum(signed,0.).sum(axis=1)
        flow_out = flow_out+np.maximum(-signed,0.).sum(axis=1)
    state_error = float(max(abs(k-post).max(),abs(k-get('proposal')).max(),
                            abs(s-slow[:,1:]).max()))
    net = 10*j*(post[:,-1,WALL]-pre[:,0,WALL]).sum(axis=1)
    beginning = storage(pre[:,0],slow[:,0])
    final = storage(post[:,-1],slow[:,-1])
    # Combine segment accounts without assuming zero initial lag after a fork.
    jump = beginning.reshape(4,6)[:,1:]-final.reshape(4,6)[:,0:1]
    expected = np.array([0.,H**2/2,H**2/2,H**2/2,H**2/2])
    change = final-beginning
    lag_change = (post-slow[:,1:])-(pre-slow[:,:-1])
    deviations = [rate-dissipation-loss-correction-change,weighted-align_work-net+cost,
                  net-flow_in+flow_out,2*(post-pre)-impulse-lag_change]
    residual = float(max(abs(e).max() for e in deviations))
    accounts = dict(rate_work=rate,dissipation=dissipation,partner_loss=loss,
                    correction=correction,storage_change=change,weighted=weighted,
                    align_work=align_work,cost=cost,source_in=flow_in,source_out=flow_out,
                    source_net=net,initial_storage=beginning,final_storage=final,
                    wall_impulse8=impulse[:,:8,WALL].sum(axis=1).mean(axis=1),
                    wall_lag8=(post[:,7,WALL]-slow[:,8,WALL]).mean(axis=1))
    assert np.isfinite(list(accounts.values())).all()
    return dict(names=names,accounts={key:value.tolist() for key,value in accounts.items()},
                jump=jump.tolist(),jump_error=float(abs(jump-expected).max()),
                source_error=source_error,state_error=state_error,residual=residual,
                min_motion=float(abs(post-pre).max(axis=1).min()),
                min_block=float(blocks.min()))
