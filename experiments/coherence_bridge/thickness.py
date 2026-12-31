"""CB-003F. Matched finite slabs, first exits, and static response diagnostics."""
from itertools import groupby
import numpy as np
from scipy.linalg import eigvalsh

from interacting_clr import R, alignment, projector
from slab_spectrum import V_SCALE

RHO = 100*V_SCALE
PRIMARY = tuple((n, 2, 8) for n in range(8, 15))
BOXES = PRIMARY+((11, 2, 16), (12, 2, 16), (11, 4, 8))
REPS, BURN, BLOCK, STEP, LIMIT, TAIL = 8, 64, 4, 1.5, 160, 32
WARM, RECORD = 128, 256
LEVELS = (.95, .85, .80, .75)


def mirror(n):
    return np.r_[np.arange(n)[::-1], n+np.arange(n-1)[::-1]]


def start(ref, n, i):
    """Match distance from the nearest outer surface. Extend the central plateau."""
    def crop(src, m):
        d = np.arange(m)
        return src[np.minimum(np.minimum(d, d[::-1]), (len(src)-1)//2)]
    low = i%4 < 2
    return np.r_[crop(ref[:12], n)+(-.36 if low else .06),
                 crop(ref[12:], n-1)+(-.02 if low else .02)]


def active(k):
    return bool(k.min() > .08 and k.max() < 6.)


def weights(n):
    return np.r_[np.full(n, 10.), np.full(n-1, 5*RHO)]


def beta(k):
    """Per individual H or V loop in the heatbath."""
    n = (len(k)+1)//2
    a = k[:n]/np.r_[13., np.full(n-2, 14.), 13.]
    return np.r_[12*a, RHO*k[n:]+2*(a[:-1]+a[1:])]


def gaps(data, n):
    def avg(x):
        return x.mean(axis=(0, 1))
    m = data.shape[1]//2
    parts = [data[i::2] for i in (0, 1)]
    dif = [avg(parts[0])-avg(parts[1]), *(avg(x[:, :m])-avg(x[:, m:]) for x in parts)]
    return np.array([[abs(y[:n]).max(), abs(y[n:]).max()] for y in dif])


def run_length(mask):
    return max((sum(1 for _ in group) for value, group in groupby(mask) if value), default=0)


def history(n, p, ks, calibration):
    """Replay the raw Euler proposals before thresholding and edge deletion."""
    a, deg = alignment(np.ones(2*n-1))
    t = len(ks)-1
    assert 0 < t <= LIMIT and p.shape == (BURN+BLOCK*t, 2*n-1)
    assert all(active(k) for k in ks[:-1]) and (not active(ks[-1]) or t == LIMIT)
    plaq = p[BURN:].reshape(t, BLOCK, -1).mean(axis=1)
    c = np.maximum(plaq, 0.) @ a.T
    raw = ks[:-1].copy()
    worst = 0.
    for _ in range(32):
        raw = np.maximum(raw+STEP/32*(c*R(raw)-2*raw/deg), 0.)
        worst = max(worst, float(raw.max()))
    expected = raw.copy()
    expected[expected < .08] = 0.
    v = expected[:, n:]
    v[(expected[:, :n-1] <= .08) | (expected[:, 1:n] <= .08)] = 0.
    err = float(abs(ks[1:]-expected).max())
    assert err < 1e-11 and worst < 6.
    failed = np.flatnonzero(raw[-1] <= .08)
    died = not active(ks[-1])
    assert bool(len(failed)) == died
    wall = bool(died and set(failed) <= {0, n-1})
    dmin = calibration['d_min']
    threshold = (13*dmin-1)/12
    traces = []
    for j in (0, n-1):
        hit = np.flatnonzero(raw[:, j] <= calibration['K_turn'])
        low = c[:, j] < dmin
        sufficient = np.maximum(plaq[:, j], 0.) < threshold
        assert np.all(~sufficient | low)
        traces.append(dict(turn=int(hit[0]+1) if len(hit) else None,
                           low_blocks=int(low.sum()), longest_low=run_length(low),
                           longest_forced=run_length(sufficient), last_alignment=float(c[-1, j]),
                           last_before=float(ks[-2, j]), proposal=float(raw[-1, j])))
    change = abs(np.diff(ks, axis=0))
    return dict(updates=t, lost=died, wall_first=wall, initial_crossings=failed.tolist(),
                clipped_blocks=int(np.any(plaq <= 0, axis=1).sum()), walls=traces,
                minimum_before=float(ks[:-1].min()), max_error=err,
                min_tail_motion=float(change[-TAIL:].max(axis=0).min()))


def living(box, paths, calibration):
    n, l, t = box
    rows = [history(n, p, k, calibration) for p, k in paths]
    assert len(rows) == REPS
    lost = sum(x['lost'] for x in rows)
    result = dict(N=n, L=l, T=t, histories=rows, losses=lost,
                  lower_losses=sum(rows[i]['lost'] for i in (0, 1, 4, 5)),
                  upper_losses=sum(rows[i]['lost'] for i in (2, 3, 6, 7)))
    if lost:
        all_wall = all(x['wall_first'] for x in rows)
        status = 'ALL_WALL_EXIT' if all_wall else ('MIXED' if lost < REPS else 'OTHER_EXIT')
        return dict(result, status=status)
    tail = np.stack([k[-TAIL:] for _, k in paths])
    loops = np.stack([p[-TAIL*BLOCK:] for p, _ in paths])
    mean = tail.mean(axis=(0, 1))
    k = (mean+mean[mirror(n)])/2
    delta = abs(tail[[0, 1, 4, 5]].mean(axis=(0, 1))-tail[[2, 3, 6, 7]].mean(axis=(0, 1)))
    kgap = np.vstack((gaps(tail, n), *[[y[:n].max(), y[n:].max()]
                                      for y in (delta, abs(mean-k))]))
    pgap = gaps(loops, n)
    ok = (all(x['min_tail_motion'] > 1e-9 and not x['clipped_blocks'] for x in rows)
          and np.all(kgap < [.03, .003]) and np.all(pgap < [.015, .0006]))
    return dict(result, status='CANDIDATE' if ok else 'DRIFT_OR_CLIPPING',
                candidate=k.tolist(), K_gaps=kgap.tolist(), P_gaps=pgap.tolist())


def landmarks(n, paths):
    """Pre-exit first passage interpolation of the wall mean in every replica."""
    found = {}
    for j, level in enumerate(LEVELS):
        at = []
        for _, k in paths:
            z = k[:-1]  # the thresholded dead endpoint is never interpolated
            h = (z[:, 0]+z[:, n-1])/2
            hit = np.flatnonzero((h[:-1] > level) & (h[1:] <= level))
            if not len(hit):
                break
            i = hit[0]
            alpha = (h[i]-level)/(h[i]-h[i+1])
            at.append(z[i]+alpha*(z[i+1]-z[i]))
        if len(at) == REPS:
            center = np.mean(at, axis=0)
            x = (center+center[mirror(n)])/2
            assert active(x) and abs(x[0]-level) < 1e-12
            found[f'path{j}'] = x
    return found


def covariance(p, ids, pool=False):
    """Independent replica covariance within each start and sweep."""
    groups = [ids] if pool else [ids[ids%2 == i] for i in (0, 1)]
    matrices = []
    for g in groups:
        if len(g):
            assert len(g) > 1
            q = p[g]-p[g].mean(axis=0)
            x = q.reshape(-1, p.shape[-1])
            matrices.append(x.T @ x/((len(g)-1)*p.shape[1]))
    return np.mean(matrices, axis=0)


def response(box, k, p, calibration):
    """Curvature remains defined when normalization by H ceases to be valid."""
    n, l, t = box
    size = 2*n-1
    assert p.shape == (REPS, RECORD, size) and active(k)
    cells = t*l**3//2
    ids = np.arange(REPS)
    rev = mirror(n)
    a, degree = alignment(k)
    b = weights(n)
    d = 2*k/(degree*R(k))
    h = b*2*(R(k)-k*R(k, 1))/(degree*R(k)**2)
    src = b[:, None]*a
    avg = p.mean(axis=(0, 1))
    alignment_error = a @ avg-d
    res = (alignment_error+alignment_error[rev])/2

    def reflect(x):
        return (x+x[np.ix_(rev, rev)])/2

    def sym(x):
        return (x+x.T)/2

    def top(x):
        return float(np.linalg.eigvalsh(x)[-1])

    s_raw = cells*src @ covariance(p, ids) @ src.T
    s = sym(reflect(s_raw))
    stiff = np.diag(h)-s
    mob = np.sqrt(R(k)/b)
    rate = stiff*np.outer(mob, mob)
    tangent = -rate+np.diag(res*R(k, 1))
    test = np.sqrt(cells)*(p @ src.T)
    error = float(abs(s_raw-covariance(test, ids)).max())
    pgap = gaps(p, n)
    dev = np.array([abs(alignment_error[:n]).max(), abs(alignment_error[n:]).max()])
    mixed = bool(np.all(pgap < [.015, .0006]) and avg.min() > 0)
    # Report stationary and transient profiles separately, regardless of size.
    row = dict(K=k.tolist(), mean_P=avg.tolist(), H=h.tolist(), S=s.tolist(),
               d_wall=float(d[0]), wall_alignment=float(d[0]+res[0]),
               wall_surplus=float(d[0]+res[0]-calibration['d_min']),
               wall_residual=float(res[0]), max_residual=dev.tolist(),
               bare_min=float(h.min()), wall_curvature=float(stiff[0, 0]),
               stiffness_min=float(np.linalg.eigvalsh(stiff)[0]),
               mobility_min=float(np.linalg.eigvalsh(rate)[0]),
               tangent_max=top(tangent), split_gaps=pgap.tolist(), splits_ok=mixed,
               source_error=error, positive_H=bool(h.min() > 0))
    if h.min() <= 0:
        return dict(row, steady=False, b=None)
    x = test/np.sqrt(h)
    m = reflect(covariance(x, ids))
    vals = np.linalg.eigvalsh(m)
    alt = eigvalsh(s, np.diag(h))
    parity = {}
    for label, sign in [('even', 1), ('odd', -1)]:
        basis = projector(n, sign)
        parity[label] = np.linalg.eigvalsh(basis.T @ m @ basis).tolist()
    eig_err = max(abs(vals-alt).max(), abs(vals-np.sort(parity['even']+parity['odd'])).max())
    correction = np.linalg.lstsq(stiff, b*res, rcond=None)[0]
    cond = float(np.linalg.cond(np.eye(size)-m))
    shift = np.array([abs(correction[:n]).max(), abs(correction[n:]).max()])
    steady = (mixed and np.all(dev < [.005, .0005]) and
              np.all(shift < [.03, .003]) and cond < 1e6)
    subs = [top(reflect(covariance(x, ids[j::2]))) for j in (0, 1)]
    subs += [top(reflect(covariance(z, ids))) for z in np.split(x, 2, axis=1)]
    subs += [top(reflect(covariance(x, ids, pool=True))), top(covariance(x, ids))]
    omitted = np.array([reflect(covariance(x, np.delete(ids, j))) for j in ids])
    jk = float(np.sqrt(.75*np.sum((omitted-m)**2)))
    held = []
    for fold in (0, 1):
        first = (ids%4//2 == fold)
        u = np.linalg.eigh(reflect(covariance(x, ids[first])))[1][:, -1]
        held.append(float(u @ reflect(covariance(x, ids[~first])) @ u))
    split = subs+[top(o) for o in omitted]
    return dict(row, steady=bool(steady), b=float(vals[-1]), parity=parity,
                eigen_error=float(eig_err), shift=shift.tolist(), condition=cond,
                split_values=split, held=held, matrix_scale=jk,
                high=max(split+[float(vals[-1]+2*jk)]), low=min(split+held+[float(vals[-1]-2*jk)]))


def decision(living, fixed):
    if living['status'] != 'CANDIDATE':
        return living['status']
    if not fixed['positive_H']:
        return 'NONPOSITIVE_BARE'
    if not fixed['steady']:
        return 'UNRESOLVED_EQUILIBRIUM'
    if fixed['high'] < .99:
        return 'BELOW_SCREEN'
    if fixed['low'] > 1:
        return 'NEGATIVE_CURVATURE'
    if fixed['low'] >= .99 and fixed['high'] < 1:
        return 'NEAR_THRESHOLD'
    return 'UNRESOLVED_MARGIN'
