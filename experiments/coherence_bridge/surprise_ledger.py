"""CB-003S. Check every living step and account separately for both imposed jumps."""
from itertools import product

import numpy as np

from average_paths import A, BLOCK, COUNTS, DEG, N, R, WALL, weights
from filter_ledger import DT
from interior_design import I
from surprise_design import RADII, TREATMENTS
from interior_paths import KICKS, REPEATS, stem


def storage(k,s):
    return .5*np.sum((k-s)**2,axis=-1)


def segments(row,names):
    """R exchange account vectorized over segments of equal length."""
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
    change = final-beginning
    lag_change = (post-slow[:,1:])-(pre-slow[:,:-1])
    deviations = [rate-dissipation-loss-correction-change,weighted-align_work-net+cost,
                  net-flow_in+flow_out,2*(post-pre)-impulse-lag_change]
    residual = float(max(abs(e).max() for e in deviations))
    accounts = dict(rate_work=rate,dissipation=dissipation,partner_loss=loss,
                    correction=correction,storage_change=change,weighted=weighted,
                    align_work=align_work,cost=cost,source_in=flow_in,source_out=flow_out,
                    source_net=net,initial_storage=beginning,final_storage=final)
    assert np.isfinite(list(accounts.values())).all()
    return dict(accounts={name:{key:float(x) for key,x in zip(accounts,values,strict=True)}
                          for name,values in zip(names,zip(*accounts.values()),strict=True)},
                source_error=source_error,state_error=state_error,residual=residual,
                min_motion=float(abs(post-pre).max(axis=1).min()),
                min_block=float(blocks.min()))


def ledger(row):
    forks = list(product(REPEATS,KICKS))
    gaps = [stem(r,k,'gap') for r,k in forks]
    tails = [stem(r,k,a) for r,k in forks for a in TREATMENTS]
    short = segments(row,gaps)
    long = segments(row,[r+'_settle' for r in REPEATS]+tails)
    accounts = short['accounts'] | long['accounts']
    residual = max(short['residual'],long['residual'])
    jump_error = 0.
    for r,kick in forks:
        parent = r+'_settle'
        gap = stem(r,kick,'gap')
        base = accounts[parent]
        history = accounts[gap]
        shock = row[gap+'_pre'][0]-row[parent+'_post'][-1]
        history['shock_transfer'] = 10*float(row['j'])*float(shock[WALL].sum())
        jump_error = max(jump_error,abs(history['initial_storage']-base['final_storage']))
        old = (row[gap+'_slow'][-1]-row[gap+'_post'][-1])[I]
        for a in TREATMENTS:
            name = stem(r,kick,a)
            tail = accounts[name]
            jump = tail['initial_storage']-history['final_storage']
            expected = 0. if a=='sham' else (RADII[a.split('_')[0]]**2-float(old@old))/2
            jump_error = max(jump_error,abs(jump-expected))
            tail['write'] = jump
            tail['reset_distance'] = float(np.linalg.norm(row[name+'_slow'][0]-row[gap+'_slow'][-1]))
            def total(field):
                return base[field]+history[field]+tail[field]
            balance = (total('rate_work')+jump-total('dissipation')-total('partner_loss')
                       -total('correction')-tail['final_storage'])
            source = 10*float(row['j'])*float((row[name+'_post'][-1]-row['warm_K'])[WALL].sum())
            residual = max(residual,abs(balance),abs(total('source_net')+history['shock_transfer']-source))
    return dict(accounts=accounts,jump_error=jump_error,residual=residual,
                min_block=min(short['min_block'],long['min_block']),
                min_motion=min(short['min_motion'],long['min_motion']),
                source_error=max(short['source_error'],long['source_error']),
                state_error=max(short['state_error'],long['state_error']))
