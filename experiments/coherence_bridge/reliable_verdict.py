"""CB-003J. Score individual copies before averaging over warmed states."""
from math import comb
import numpy as np

from reliable_paths import BATCHES, BLOCKS, LIMIT, PUSH, REPS

POINTS = (1, 4, 8, 16, 24, LIMIT)
TOL = PUSH-1e-12


def score(schedule, x, t):
    """One world. Lost paths are misses and never supply a numerical endpoint."""
    hits, walls, err, held = [], [], [], []
    for a in schedule['arms']:
        means = a['wall_mean']
        alive = len(means) > t
        error = means[t]-x if alive else None
        err.append(error)
        hits.append(alive and abs(error) < TOL)
        walls.append(alive and max(abs(y-x) for y in a['walls'][t]) < TOL)
        held.append(alive and t == LIMIT and all(abs(y-x) < TOL for y in means[24:LIMIT+1]))
    return dict(errors=err, hits=hits, both=hits[0] and hits[2], all_three=all(hits),
                four_walls=walls[0] and walls[2], held=held[0] and held[2] if t==LIMIT else None)


def counts(rows):
    n = len(rows)
    m,c,p = (sum(r['hits'][a] for r in rows) for a in range(3))
    return dict(n=n, minus=m, center=c, plus=p, pushed=m+p,
                both=sum(r['both'] for r in rows), all_three=sum(r['all_three'] for r in rows),
                four_walls=sum(r['four_walls'] for r in rows),
                held=sum(r['held'] for r in rows) if rows[0]['held'] is not None else None)


def moments(err):
    mean = float(err.mean())
    mse = float((err**2).mean())
    spread = float(np.std(err))
    np.testing.assert_allclose(mse,mean**2+spread**2,atol=1e-14,rtol=0)
    return dict(bias=mean, spread=spread, mse=mse, rms=float(np.sqrt(mse)))


def stats(rows):
    totals = counts(rows)
    if any(None in r['errors'] for r in rows):
        return dict(counts=totals, errors=None)
    m,c,p = np.array([r['errors'] for r in rows]).T
    push_sq = (m*m+p*p)/2
    error = dict(minus=moments(m), center=moments(c), plus=moments(p),
                 rms_pushed=float(np.sqrt(push_sq.mean())),
                 excess=float((push_sq-c*c).mean()/PUSH**2),
                 gain=float((p-m).mean()/(2*PUSH)))
    return dict(counts=totals, errors=error)


def paired(short, long):
    """One predeclared directional comparison, conditional on the warm starts."""
    improved = sum(b['both'] and not a['both'] for a,b in zip(short,long,strict=True))
    worse = sum(a['both'] and not b['both'] for a,b in zip(short,long,strict=True))
    n = improved+worse
    tail = sum(comb(n,i) for i in range(improved,n+1))/2**n
    return dict(improved=improved, worse=worse, ties=len(short)-n, p_one_sided=tail)


def evaluate(worlds, x, checks, calibration):
    assert [(w['batch'],w['rep']) for w in worlds] == [(b,i) for b in range(BATCHES)
                                                       for i in range(REPS)]
    schedules, endpoints = [], []
    for idx,block in enumerate(BLOCKS):
        samples = [w['schedules'][idx] for w in worlds]
        assert all(s['block'] == block for s in samples)
        rows = {str(t):[score(s,x,t) for s in samples] for t in POINTS}
        end = rows[str(LIMIT)]
        endpoints.append(end)
        breakdown = {}
        for tag,values in [('batch',range(BATCHES)), ('hot',[False,True]),
                           ('shared',[False,True]), ('warmup',[128,384])]:
            breakdown[tag] = {str(v):stats([r for w,r in zip(worlds,end,strict=True) if w[tag]==v])
                              for v in values}
        main = counts(end)
        by_batch = [z['counts']['both'] for z in breakdown['batch'].values()]
        losses = [sum(s['arms'][a]['lost'] for s in samples) for a in range(3)]
        target = (min(main['minus'], main['plus']) >= 26 and main['both'] >= 24
                  and min(by_batch) >= 4 and not sum(losses))
        schedules.append(dict(block=block, checkpoints={k:stats(v) for k,v in rows.items()},
                              individual=end, breakdown=breakdown, losses=losses,
                              met_target=target))
    compare = paired(*endpoints)
    valid = all(checks.values())
    supported = valid and all(c['passed'] for c in calibration)
    return dict(valid=valid, support=supported, schedules=schedules, paired=compare,
                reliable=[bool(supported and r['met_target']) for r in schedules],
                improved=bool(supported and compare['p_one_sided'] <= .05))
