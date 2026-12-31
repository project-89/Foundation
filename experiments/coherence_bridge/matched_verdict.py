"""CB-003I. Pair first, then estimate across independent triplets."""
import numpy as np

from interacting_clr import R
from matched_paths import ARMS, A, WALL, BLOCK, DEG, LIMIT, REPS, PUSH

PRIMARY = 32
CHECKPOINTS = (0, 1, 4, 8, 16, PRIMARY, 48, LIMIT)


def describe(values):
    a = np.array(values)
    assert a.shape == (REPS,)
    mean = float(a.mean())
    scale = float(np.sqrt(sum(x.var(ddof=1) for x in (a[::2], a[1::2]))/(2*REPS)))
    return dict(mean=mean, scale=scale, band=[mean-2*scale, mean+2*scale])


def initial(row, history, x, load):
    """Compare instantaneous secants at fixed positions before Euler integration."""
    d = DEG[0]
    a = history['alignment']
    y = x+np.array([-PUSH, 0., PUSH])
    rr = R(y)
    old = rr*(a+load)-2*y/d
    fresh = np.array([(A @ np.maximum(row[arm+'_plaq'][:BLOCK].mean(axis=0),0.))[WALL].mean()
                      for arm in ARMS])
    first = rr*(fresh+load)-2*y/d
    rate = (rr[2]-rr[0])/(2*PUSH)*(a+load)-2/d
    correction = (rr[2]*(fresh[2]-a)-rr[0]*(fresh[0]-a))/(2*PUSH)
    np.testing.assert_allclose([rate, rate+correction], [(z[2]-z[0])/(2*PUSH)
                                                        for z in (old, first)], atol=1e-13, rtol=0)
    # Bound the derivative on every cubic piece, up to floating-point error.
    candidates = np.r_[y, R.x, R.derivative(2).roots(extrapolate=False)]
    M = float(R(candidates[(candidates>=y[0]) & (candidates<=y[2])],1).max())
    margin = 2/d-M*(a+load)
    inward = bool(old[2] < old[1] < old[0])
    sufficient = bool(M >= 0 and a+load >= 0 and margin > 0)
    assert not sufficient or inward
    return dict(before=float(rate), correction=float(correction), after=float(rate+correction),
                inward=inward, sufficient=sufficient, max_slope=M, margin=float(margin))


def contrast(histories, x, step):
    if any(len(a['wall_mean']) <= step for t in histories for a in t['arms']):
        return dict(complete=False)
    m,c,p = np.array([[a['wall_mean'][step] for a in t['arms']] for t in histories]).T
    means = [float(z.mean()) for z in (m,c,p)]
    lo,center,hi = means
    drift, midpoint = center-x, (hi+lo)/2-center
    distance = max(abs(hi-x), abs(lo-x))
    np.testing.assert_allclose(distance, abs(drift+midpoint)+abs(hi-lo)/2, atol=1e-14,rtol=0)
    down,up = (c-m)/PUSH, (p-c)/PUSH
    if step == 0:
        np.testing.assert_allclose([down,up], 1., atol=1e-12, rtol=0)
        down = up = np.ones_like(p)
    gain = describe((down+up)/2)
    left, right = gain['band']
    # Rounding at exact equality cannot trigger a verdict.
    eps = 1e-12
    relative_in = left > -1+eps and right < 1-eps and max(abs(down.mean()),abs(up.mean())) < 1-eps
    relative_out = left > 1+eps and min(down.mean(),up.mean()) > 1+eps
    quiet = abs(drift) < PUSH-eps
    independent_var = sum(describe(v)['scale']**2 for v in (p,m))/(2*PUSH)**2
    return dict(complete=True, means=means, gain=gain, down=describe(down), up=describe(up),
                drift=describe(c-x), midpoint_bias=midpoint, distance=distance,
                independent_scale=float(np.sqrt(independent_var)), quiet=quiet,
                relative_in=bool(relative_in), relative_out=bool(relative_out),
                recovery=bool(quiet and relative_in and distance < PUSH-eps),
                divergence=bool(quiet and relative_out and lo < x-PUSH-eps and hi > x+PUSH+eps))


def summarize_side(triplets, x):
    assert [r['rep'] for r in triplets] == list(range(REPS))
    paths = [a for r in triplets for a in r['arms']]
    losses = {name:[a['updates'] for a in paths[i::3] if a['lost']]
              for i,name in enumerate(ARMS)}
    rates = {f:describe([t['initial'][f] for t in triplets]) for f in ('before','correction','after')}
    counts = {f:sum(t['initial'][f] for t in triplets) for f in ('inward','sufficient')}
    return dict(x=x, losses=losses, wall_first=sum(a['wall_first'] for a in paths),
                rates=rates, counts=counts, triplets=triplets,
                checks=all(a['min_motion'] > 1e-9 and not a['clipped_blocks']
                           and a['source_error'] < 1e-10 and a['max_error'] < 1e-11 for a in paths),
                checkpoints={str(t):contrast(triplets,x,t) for t in CHECKPOINTS})


def decide(checks, tests, sides):
    valid = all(checks.values())
    static = valid and all(test['passed'] for test in tests)
    a,b = [side['checkpoints'][str(PRIMARY)] for side in sides]
    pattern = a.get('divergence',False) and b.get('recovery',False)
    return dict(valid=valid, static_pair=static, release_pattern=pattern,
                living_pair=static and pattern)
