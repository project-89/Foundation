"""CB-003R. One vote per preparation, for both response and recovery."""
from itertools import product

import numpy as np

from average_verdict import adjust
from exchange_verdict import contrast
from interior_design import H, I, reference
from interior_paths import KICKS, REPEATS, STEPS, TREATMENTS, WALL, stem
from matched_balance import CENTERS
from reliable_verdict import TOL

X = CENTERS[1]
AT = 7  # post[t=16+8]
POLICIES = ('sham','correct','opposite','weak')


def strategy(error):
    # Use the pre-write measurement only. A tie selects the down arm.
    up = error < 0
    return dict(sham='sham',correct='up' if up else 'down',
                opposite='down' if up else 'up',weak='weak_up' if up else 'weak_down')


def stayed(walls):
    """Axes repeat, kick, late observation, wall. Each repeat must pass."""
    assert walls.shape==(2,2,9,2)
    means = walls.mean(axis=-1)
    end = abs(means[:,:,-1]-X)<TOL
    return dict(mean=int((abs(means-X)<TOL).all()),walls=int((abs(walls-X)<TOL).all()),
                peak=float(abs(walls-X).max()),peak_mean=float(abs(means-X).max()),
                by_update=np.logical_and.accumulate((abs(walls-X)<TOL).all(axis=(0,1,3))).tolist(),
                endpoint=end.tolist())


def world_score(raw):
    forks = list(product(REPEATS,KICKS))
    def get(part,field):
        return np.stack([raw[stem(r,k,part)+'_'+field] for r,k in forks])
    live = get('prefix','post')[:,-1]
    slow = get('prefix','slow')[:,-1]
    lag = np.linalg.norm((live-slow)[:,I],axis=1)
    radius = np.hypot(lag,H)
    readings = {a:get(a,'post')[:,:,WALL] for a in TREATMENTS}
    choices = [strategy(err) for err in live[:,WALL].mean(axis=1)-X]
    policies = {}
    for name in POLICIES:
        late = [readings[c[name]][i,AT:] for i,c in enumerate(choices)]
        policies[name] = stayed(np.stack(late).reshape(2,2,STEPS-AT,2))
    diff = np.stack([(readings[a]-readings[b])/2
                     for a,b in [('up','down'),('weak_up','weak_down')]],axis=-1)
    # Fork × block × wall × pattern. Aggregate repeats and kicks within start.
    assert diff.shape==(4,STEPS,2,2) and (diff[:,0]==0.).all()
    curves = diff.mean(axis=(0,2))
    # Keep the component responses for both walls and all four prefixes.
    return dict(batch=int(raw['case'][3]),rep=int(raw['case'][4]),
                strong=float(curves[AT,0]),weak=float(curves[AT,1]),
                curves=curves.tolist(),response_by_fork=diff[:,AT].tolist(),
                prior_lag=lag.tolist(),radius=radius.tolist(),
                chosen=[c['correct'] for c in choices],policies=policies)


def panel(rows):
    result = {k:sum(r[k] for r in rows) for k in ('mean','walls')}
    result['peak'] = float(np.mean([r['peak'] for r in rows]))
    result['peak_mean'] = float(np.mean([r['peak_mean'] for r in rows]))
    result['by_update'] = np.sum([r['by_update'] for r in rows],axis=0).tolist()
    assert result['by_update'][-1]==result['walls']<=result['mean']
    end = np.array([r['endpoint'] for r in rows])
    result['per_sign'] = end.sum(axis=0).tolist()
    joint = end.all(axis=-1)
    result['joint'] = joint.sum(axis=0).tolist()
    batches = joint.reshape(4,8,2).sum(axis=1)
    result['batch_joint'] = batches.tolist()
    result['legacy_target'] = bool(result['mean']>=24 and end.sum(axis=0).min()>=26
                                    and joint.sum(axis=0).min()>=24 and batches.min()>=4)
    return result


def paired(change):
    # Reuse the Q two-sided exact sign routine with positive changes favorable.
    t = contrast([{'held':x} for x in change],[{'held':0} for _ in change],'held')
    return dict(t,mean_change=float(np.mean(change)))


def evaluate(rows):
    assert [(r['batch'],r['rep']) for r in rows]==[(b,i) for b in range(4) for i in range(8)]
    policies = {p:panel([r['policies'][p] for r in rows]) for p in POLICIES}
    tests = dict(response=paired([r['strong'] for r in rows]),
                 over_weak=paired([r['strong']-r['weak'] for r in rows]),
                 over_reverse=paired([r['strong']+r['weak'] for r in rows]))
    for name in ('sham','weak','opposite'):
        tests['vs_'+name] = paired([r['policies']['correct']['walls']-r['policies'][name]['walls']
                                   for r in rows])
    adjust(list(tests.values()))
    for t in tests.values():
        t['gain'] = t['adjusted']<=.05 and t['wins']>t['losses'] and t['mean_change']>0
    response = all(tests[k]['gain'] for k in ('response','over_weak','over_reverse'))
    improvement = all(tests['vs_'+k]['gain'] for k in ('sham','weak','opposite'))
    radius = np.array([r['radius'] for r in rows])
    measured = np.mean([r['curves'] for r in rows],axis=0)
    predicted = reference()*radius.mean()
    return dict(starts=rows,policies=policies,tests=tests,measured=measured.tolist(),
                predicted=predicted.tolist(),response_pass=response,improvement_pass=improvement,
                passed=response and improvement and policies['correct']['legacy_target'])
