"""CB-003G. Inverse continuation at equal outer K and independent static tests."""
import numpy as np

from interacting_clr import R, alignment
from thickness import covariance, mirror, response, weights

BOX = (11, 2, 8)
N, L, T = BOX
V = L**3*T//2
W = np.array([0, N-1])
I = np.delete(np.arange(2*N-1), W)
REV = mirror(N)
B = weights(N)
E, O = np.array([[1., 1.], [1., -1.]])/np.sqrt(2)
IDS = np.arange(8)


def reflect(s):
    return (s+s[np.ix_(REV, REV)])/2


def reduce_block(d):
    """Minimize the quadratic form over all but the two outer horizontal K."""
    g = d[np.ix_(I, I)]
    floor = float(np.linalg.eigvalsh(g)[0])
    if floor <= 0:
        return dict(interior=floor)
    c = d[np.ix_(W, I)]
    lift = np.zeros((len(B), 2))
    lift[W] = np.eye(2)
    lift[I] = -np.linalg.solve(g, c.T)
    reduced = d[np.ix_(W, W)] + c @ lift[I]
    np.testing.assert_allclose(reduced, lift.T @ d @ lift, atol=1e-10, rtol=0)
    return dict(interior=floor, even=float(E @ reduced @ E), odd=float(O @ reduced @ O),
                fixed_interior=float(E @ d[np.ix_(W, W)] @ E))


def envelope(rows, field):
    values = np.array([r[field] for r in rows])
    # Full matrix first, eight omissions last. This is a sensitivity measure.
    j = np.sqrt(.75*np.sum((values[-8:]-values[0])**2))
    return [float(min(values.min(), values[0]-2*j)), float(max(values.max(), values[0]+2*j))]


def diagnose(node, p, turn):
    k = np.array(node['K'])
    x, j = node['x'], node['j']
    np.testing.assert_allclose(k, k[REV], atol=1e-13, rtol=0)
    np.testing.assert_allclose(k[W], x, atol=1e-13, rtol=0)
    # Use only the source-independent parts of the CB-003F estimator.
    base = response(BOX, k, p, turn)
    h, s = np.array(base['H']), np.array(base['S'])
    a, degree = alignment(k)
    raw = a @ p.mean(axis=(0, 1)) - 2*k/(degree*R(k))
    control_j = -float(raw[W].mean())
    raw[W] += j
    r = (raw+raw[REV])/2
    dev = [float(abs(z).max()) for z in (raw[:N], raw[N:])]
    d = np.diag(h)-s
    q = p @ (B[:, None]*a).T
    matrices = [d]
    for group, values in [(IDS[::2], q), (IDS[1::2], q),
                          (IDS, q[:, :128]), (IDS, q[:, 128:]),
                          *((np.delete(IDS, i), q) for i in IDS)]:
        matrices.append(np.diag(h)-V*reflect(covariance(values, group)))
    parts = [reduce_block(m) for m in matrices]
    row = {f:base[f] for f in ('K','H','S','mean_P','split_gaps','splits_ok','positive_H',
                               'stiffness_min','mobility_min','source_error','b')}
    for key in ('parity','low','high','held','split_values','eigen_error'):
        if key in base:
            row[key] = base[key]
    row.update(x=x, j=j, control_j=control_j, residual=raw.tolist(), max_residual=dev,
               trace_ok=None if 'pair' in node else node['ok'], blocks=parts, ok=False, sign='unresolved')
    if not base['positive_H'] or any('even' not in u for u in parts):
        return row
    # A source can absorb the wall mismatch. Invert the regular interior
    # problem only, including when the full matrix is nearly singular.
    delta = np.linalg.solve(d[np.ix_(I, I)], (B*r)[I])
    shift = [float(abs(delta[I < N]).max()), float(abs(delta[I >= N]).max())]
    corrected_j = control_j + float((d[np.ix_(W, I)] @ delta).mean())/10
    even, odd = (envelope(parts, f) for f in ('even', 'odd'))
    ok = (node['ok'] and base['splits_ok'] and dev[0] < .005 and dev[1] < .0005
          and abs(j-control_j) < .003 and shift[0] < .03 and shift[1] < .003
          and abs(corrected_j-j) < .004)
    sign = 'unresolved'
    if ok and odd[0] > 0:
        if even[1] < 0:
            sign = 'negative'
        elif even[0] > 0:
            sign = 'positive'
    row.update(ok=bool(ok), shift=shift, corrected_j=corrected_j, even=even, odd=odd,
               slope=parts[0]['even']/10, sign=sign)
    return row


def prediction(rows):
    """One independent interpolation probe, without repeated refinement."""
    candidates = []
    for i, (u, v) in enumerate(zip(rows, rows[1:])):
        if not all(r['ok'] and r['odd'][0] > 0 for r in (u, v)):
            continue
        if u['slope'] < 0 <= v['slope']:
            candidates.append(i)
    if len(candidates) != 1:
        return None
    i, = candidates
    u, v = rows[i:i+2]
    t = -u['slope']/(v['slope']-u['slope'])
    def mix(key):
        return (1-t)*np.array(u[key])+t*np.array(v[key])
    return dict(x=float(mix('x')), j=float(mix('control_j')), K=mix('K').tolist(),
                ok=True, pair=[i, i+1])


def decision(rows, probe):
    """Slope bracket, separate load minimum and static near-mode screen."""
    pairs = []
    for i, u in enumerate(rows):
        for l, v in enumerate(rows[i+1:], i+1):
            if u['sign'] == 'negative' and v['sign'] == 'positive' and all(
                    r['ok'] and r['odd'][0] > 0 for r in rows[i:l+1]):
                pairs.append((v['x']-u['x'], i, l))
    bracket = None
    if pairs:
        _, left, right = min(pairs)
        bracket = [rows[left]['x'], rows[right]['x']]
    audited = rows+([probe] if probe else [])
    near = [r['x'] for r in audited if r['ok'] and r['sign']=='positive'
            and r['low'] >= .99 and r['high'] < 1]
    out = dict(bracket=bracket, near=near, load_minimum=False, consistent=False)
    if len(rows) == 8 and all(r['ok'] for r in rows):
        # Predeclared 0.84, 0.90, 1.02 comparison. Check independently
        # measured loads against integration of the covariance-based slope.
        x = np.array([r['x'] for r in rows])
        j = np.array([r['control_j'] for r in rows])
        pred = np.array([0.]+[float(np.trapezoid([r['slope'] for r in rows[:i+1]], x[:i+1]))
                              for i in range(1, len(rows))])
        err = float(np.max(np.abs(j-j[0]-pred)))
        out.update(load_minimum=bool(j[3] < min(j[0], j[-1])),
                   load_error=err, integrated_change=pred.tolist(), consistent=err < .003)
    out['turn_candidate'] = bool(bracket and out['load_minimum'] and out['consistent'])
    return out
