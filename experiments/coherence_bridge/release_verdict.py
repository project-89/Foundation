"""CB-003H. Static and finite-horizon decisions are deliberately separate."""
import numpy as np

from branch_balance import I, PUSH, W
from release_paths import ARMS, CHECKPOINTS


def stats(sample):
    # Independent chains, four per initialization. No independence across sweeps.
    values = np.asarray(sample)
    return float(values.mean()), float(np.sqrt(sum(np.var(values[t::2], ddof=1)
                                                 for t in range(2))/16))


def contrast(groups, center, step):
    means = [[h['wall_mean'][str(step)] for h in g['histories']] for g in groups]
    if any(x is None for col in means for x in col):
        return dict(complete=False)
    m, c, p = [stats(col) for col in means]
    gain = (p[0]-m[0])/(2*PUSH)
    err = float(np.hypot(m[1], p[1])/(2*PUSH))
    if step == 0 or abs(gain-1.) < 1e-12:  # Never classify roundoff as a response.
        gain = 1.
        if step == 0:
            err = 0.
    lo, hi = gain-2*err, gain+2*err
    quiet = abs(c[0]-center) < PUSH
    recover = quiet and lo > -1 and hi < 1 and max(abs(p[0]-center), abs(m[0]-center)) < PUSH
    diverge = quiet and lo > 1 and p[0] > center+PUSH and m[0] < center-PUSH
    return dict(complete=True, means=[m[0],c[0],p[0]], scales=[m[1],c[1],p[1]],
                gain=gain, band=[lo,hi], center_drift=c[0]-center,
                recovery=bool(recover), divergence=bool(diverge))


def classify(training, check, groups, gates, direct):
    plan = training['plan']
    out = dict(near=[], bracket=None, static_pair=False, living_pair=False)
    if not plan:
        return out
    for i, side in [(0,'left'), (3,'right')]:
        subset = [groups[arm] for arm in ARMS[i:i+3]]
        out[side] = {str(t):contrast(subset, plan[i+1]['x'], t) for t in CHECKPOINTS}
    if not all(gates.values()) or 'failure' in check:
        return out
    both = list(zip(training['grid'],check['grid']))
    if check['consistent']:
        # Use the check ensemble's full split bands. Require the training
        # estimates to corroborate the same signs and screen independently.
        def transverse(a, b):
            return a['odd'] > 0 and b['odd_range'][0] > 0
        negative = [i for i,(a,b) in enumerate(both)
                    if a['even'] < 0 and b['even_range'][1] < 0]
        positive = [i for i,(a,b) in enumerate(both)
                    if a['even'] > 0 and b['even_range'][0] > 0]
        if negative and positive and max(negative) < min(positive):
            first, last = max(negative), min(positive)
            if all(transverse(a,b) for a,b in both[first:last+1]):
                out['bracket'] = [both[i][0]['x'] for i in (first,last)]
        out['near'] = [b['x'] for i,(a,b) in enumerate(both) if i in positive
                       and transverse(a,b) and .99 <= a['b'] < 1
                       and b['b_range'][0] >= .99 and b['b_range'][1] < 1]

    # A static pair needs both positions at the same source to work on
    # held-out data, including the launch directions on the actual profiles.
    for i, side, sign in [(0,'left',-1), (3,'right',1)]:
        u,c,v = check['positions'][i:i+3]
        drives = [r['at_release']['wall_drive'] for r in (u,c,v)]
        half_span = np.linalg.norm((np.array(v['K'])-u['K'])[I])/2
        ok = all(r['at_release']['interior_distance'] < .5*half_span
                 and r['at_release']['overlap'] >= .4 and r['at_release']['interior_residual'] < .001
                 and r['at_release']['odd'] > 0 and sign*r['at_release']['even'] > 0
                 and r['odd_range'][0] > 0 and min(sign*z for z in r['even_range']) > 0
                 and sign*p['even'] > 0 and p['odd'] > 0
                 for r,p in zip((u,c,v), plan[i:i+3]))
        holds = c['j_range'][0] <= plan[i+1]['j'] <= c['j_range'][1]
        initial = sign*drives[0] > 0 and sign*drives[2] < 0
        out[side+'_check'] = dict(shape=bool(ok), source=bool(holds), drives=drives,
                                  half_span=float(half_span), initial=bool(initial),
                                  passed=bool(ok and holds and initial))
    out['direct_pair'] = all(d['ok'] and d['sign'] == expected
                             for d,expected in zip(direct,('negative','positive'),strict=True))
    out['static_pair'] = bool(out['direct_pair'] and out['bracket'] and out['left_check']['passed']
                              and out['right_check']['passed'])
    out['living_pair'] = bool(out['static_pair'] and out['left']['64'].get('divergence')
                              and out['right']['64'].get('recovery'))
    return out
