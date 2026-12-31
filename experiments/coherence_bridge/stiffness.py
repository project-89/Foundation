"""CB-003E. Matched Wilson weights, living histories and static stiffness.
All observations are the 23 full-orientation means on the open slab.
"""
import numpy as np
from scipy.linalg import eigvalsh
from interacting_clr import R, alignment, update, projector
from slab_spectrum import V_SCALE

BOXES = ((2, 8), (2, 16), (4, 8))
N, D, REPS = 12, 23, 8
RHO = 100*V_SCALE
COUNT = np.r_[np.full(N, 10.), np.full(N-1, 5.)]
B = COUNT*np.r_[np.ones(N), np.full(N-1, RHO)]
A, DEGREE = alignment(np.ones(D))
MIRROR = np.r_[np.arange(N)[::-1], N+np.arange(N-1)[::-1]]
OFFSET = np.r_[np.full(N, .06), np.full(N-1, .02)]
BURN, BLOCK, STEP, UPDATES, TAIL = 64, 4, 1.5, 96, 32
EQUIL, RECORD = 128, 256
PLUS_MINUS = .5
THRESHOLD = .99


def beta(k):
    """Per individual loop, after summing its contributions to all CLR inputs."""
    return (A.T @ (B*k))/COUNT


def direct_beta(k):
    """Independent scalar formula for all surviving layers."""
    a = k[:N]/np.r_[13., np.full(N-2, 14.), 13.]
    return np.r_[12*a, RHO*k[N:]+2*(a[:-1]+a[1:])]


def target(k):
    r = R(k)
    return 2*k/(DEGREE*r), 2*(r-k*R(k, 1))/(DEGREE*r**2)


def start(k0, rep):
    return k0 + (-1 if rep%4 < 2 else 1)*OFFSET


def active(k):
    return bool(np.min(k) > .08 and np.max(k) < 6.)


def split_max(a):
    """Max gaps by link start and time half over every H and V coordinate."""
    m = a.shape[1]//2
    cold, hot = a[::2], a[1::2]
    def avg(x):
        return x.mean(axis=(0, 1))
    dif = [avg(cold)-avg(hot), *(avg(g[:, :m])-avg(g[:, m:]) for g in (cold, hot))]
    return np.array([[abs(d[:N]).max(), abs(d[N:]).max()] for d in dif])


def live(rows, k0):
    """Replay the update and define a candidate independently of static samples."""
    histories, inputs, errors, exits, clip = [], [], [], [], False
    for i, (p, ks) in enumerate(rows):
        k = start(k0, i)
        n = len(ks)-1
        assert 1 <= n <= UPDATES and p.shape == (BURN+n*BLOCK, D)
        np.testing.assert_array_equal(k, ks[0])
        blocks = p[BURN:].reshape(n, BLOCK, D).mean(axis=1)
        for j, observed in enumerate(blocks):
            assert active(k)
            clip |= bool(observed.min() <= 0)
            k = update(k, observed, STEP)
            errors.append(float(abs(k-ks[j+1]).max()))
        assert n == UPDATES or not active(k)
        histories.append(ks)
        inputs.append(blocks)
        exits.append(None if active(k) else n)
    result = dict(exit_update=exits, clipped=clip, max_update_error=max(errors),
                  minimum_K=[float(x.min()) for x in histories],
                  final=[x[-1].tolist() for x in histories],
                  max_change=float(max(abs(x[-1]-x[0]).max() for x in histories)))
    # Losing a layer invalidates the common fixed-graph experiment. Diagnose
    # the initial profile instead, without selecting surviving replicas.
    if any(e is not None for e in exits):
        return k0, dict(result, status='ACTIVE_GRAPH_LOST', candidate=False)
    hist = np.stack(histories)
    tail = hist[:, -TAIL:]
    p = np.stack(inputs)[:, -TAIL:]
    k = tail.mean(axis=(0, 1))
    center = (k+k[MIRROR])/2  # only the common control uses mirror symmetry
    lower, upper = tail[[0, 1, 4, 5]], tail[[2, 3, 6, 7]]
    delta = abs(lower.mean(axis=(0, 1))-upper.mean(axis=(0, 1)))
    offset = abs(k-center)
    gaps = np.vstack((split_max(tail), [delta[:N].max(), delta[N:].max()],
                      [offset[:N].max(), offset[N:].max()]))
    step = abs(np.diff(tail, axis=1)).max(axis=1)
    moved = bool(step.min() > 1e-9)
    quality = (moved and not clip and np.all(gaps < [.03, .003])
               and np.all(split_max(p) < [.015, .0006]))
    result.update(min_tail_slope=float(target(tail)[1].min()), tail_mean=k.tolist(), K_gaps=gaps.tolist(), P_gaps=split_max(p).tolist(),
                  all_coordinates_moved=moved, min_target_slope=float(target(center)[1].min()),
                  mirror_gap=float(abs(k-k[MIRROR]).max()))
    if target(center)[1].min() <= 0:
        return k0, dict(result, status='NONPOSITIVE_COST_CURVATURE', candidate=False)
    status = 'SETTLED' if quality else 'LIVING_DRIFT_OR_CLIPPING'
    return center, dict(result, status=status, candidate=True)


def covariance(samples, ids, pooled=False):
    """At each sweep, independent replicas supply the degrees of freedom."""
    groups = [ids] if pooled else [ids[ids%2 == i] for i in (0, 1)]
    pieces = []
    for g in groups:
        if not len(g):
            continue
        assert len(g) >= 2
        x = samples[g]-samples[g].mean(axis=0)
        flat = x.reshape(-1, D)
        pieces.append(flat.T @ flat/((len(g)-1)*samples.shape[1]))
    return np.mean(pieces, axis=0)


def reflect(x):
    return (x+x[np.ix_(MIRROR, MIRROR)])/2


def radius(x):
    return float(np.linalg.eigvalsh(x)[-1])


def principal(x):
    vals, vec = np.linalg.eigh(x)
    u = vec[:, -1]
    if u[abs(u).argmax()] < 0:
        u = -u
    return vals, u


def direction(k, cells, p):
    """Plan a new two-sided test along the leading fitted direction."""
    h = B*target(k)[1]
    q = (p @ A.T)*B
    z = q*np.sqrt(cells/h)
    m = reflect(covariance(z, np.arange(REPS)))
    _, u = principal(m)
    dk = u/np.sqrt(h*cells)
    # Both probes must stay on the active graph.
    amp = min(PLUS_MINUS, float(.4*np.min(np.minimum(k-.08, 6.-k)/np.maximum(abs(dk), 1e-15))))
    return amp, dk


def shift_check(k, cells, p, plus, minus):
    amp, dk = direction(k, cells, p)
    def obs(a):
        return (a @ A.T) @ (B*dk*cells)
    y, y1, y2 = (obs(a) for a in (p, plus, minus))
    groups = [y1.mean(axis=1), y2.mean(axis=1)]
    direct = (groups[0].mean()-groups[1].mean())/(2*amp)
    se = np.sqrt(sum(x.var(ddof=1)/REPS for x in groups))/(2*amp)
    centered = y-y.mean()
    def tilt(s):
        return np.average(centered, weights=np.exp(s*amp*centered))
    prediction = (tilt(1)-tilt(-1))/(2*amp)
    err = abs(direct-prediction)
    gaps = np.vstack([split_max(a) for a in (plus, minus)])
    return dict(amplitude=amp, delta_K=(amp*dk).tolist(), slope=float(direct),
                chain_scale=float(se), reweighted=float(prediction), error=float(err),
                split_max=gaps.max(axis=0).tolist(),
                consistent=bool(err < .08+4*se and np.all(gaps < [.015, .0006])))


def evaluate(k, cells, p):
    """Full static susceptibility, gate for a near-equilibrium interpretation."""
    assert p.shape == (REPS, RECORD, D)
    d, dp = target(k)
    h = B*dp
    assert active(k) and h.min() > 0
    ids = np.arange(REPS)
    avg = p.mean(axis=(0, 1))
    residual = A @ avg-d
    q = (p @ A.T)*B
    chi = cells*covariance(p, ids)
    s = reflect((B[:, None]*A) @ chi @ (A.T*B))
    z = q*np.sqrt(cells/h)
    unsym = covariance(z, ids)
    m = reflect(unsym)
    vals, u = principal(m)
    alt = eigvalsh(s, np.diag(h))
    modes = {}
    for name, parity in [('even', 1), ('odd', -1)]:
        w = projector(N, parity)
        modes[name] = np.linalg.eigvalsh(w.T @ m @ w).tolist()
    cross = []
    for fold in (0, 1):
        train = ids[ids%4//2 == fold]
        test = ids[ids%4//2 != fold]
        _, v = principal(reflect(covariance(z, train)))
        cross.append(float(v @ reflect(covariance(z, test)) @ v))
    split = dict(cold=radius(reflect(covariance(z, ids[::2]))),
                 hot=radius(reflect(covariance(z, ids[1::2]))),
                 early=radius(reflect(covariance(z[:, :RECORD//2], ids))),
                 late=radius(reflect(covariance(z[:, RECORD//2:], ids))),
                 pooled=radius(reflect(covariance(z, ids, True))),
                 unprojected=radius(unsym))
    loo = np.array([reflect(covariance(z, np.delete(ids, j))) for j in ids])
    # The jackknife is a sensitivity scale, not a confidence interval.
    jk = float(np.sqrt((1-2/REPS)*np.sum((loo-m)**2)))
    values = [float(vals[-1]), *split.values(), *(radius(x) for x in loo)]
    sensitivity = max(values+[float(vals[-1]+2*jk)])
    # Compute the ordinary local CLR tangent, retaining the residual term.
    mobility = R(k)/B
    static = np.diag(h)-s
    sym_residual = (residual+residual[MIRROR])/2
    jac = -(mobility[:, None]*static)+np.diag(R(k, 1)*sym_residual)
    growth = np.linalg.eigvals(jac)
    correction = np.linalg.lstsq(static, B*sym_residual, rcond=None)[0]
    cond = float(np.linalg.cond(np.eye(D)-m))
    scale = np.array([abs(correction[:N]).max(), abs(correction[N:]).max()])
    gaps = split_max(p)
    dev = np.array([abs(residual[:N]).max(), abs(residual[N:]).max()])
    steady = bool(np.all(gaps < [.015, .0006]) and np.all(dev < [.005, .0005])
                  and np.all(scale < [.03, .003]) and cond < 1e6 and avg.min() > 0)
    # Independent K derivative of the log-weight tilt in every coordinate,
    # using explicit scalar Wilson weights and unprojected sample centering.
    cols = []
    for i in range(D):
        dk = np.eye(D)[i]*1e-5/np.sqrt(cells*h[i])
        shifts = [(direct_beta(k+sg*dk)-direct_beta(k))*COUNT*cells for sg in (1, -1)]
        columns = []
        for g in (ids[::2], ids[1::2]):
            pc = p[g]-p[g].mean(axis=0)
            zc = z[g]-z[g].mean(axis=0)
            def tilted(t):
                weights = np.exp(pc @ t)
                weights /= weights.sum(axis=0)
                return (weights[:, :, None]*zc).sum(axis=0).mean(axis=0)
            columns.append((tilted(shifts[0])-tilted(shifts[1]))*(len(g)/(len(g)-1))/2e-5)
        cols.append(np.mean(columns, axis=0))
    tilt_error = float(abs(np.array(cols).T-unsym).max())
    num = dict(tilt_error=tilt_error, eigen_error=float(abs(vals-alt).max()),
               action_error=float(abs(beta(k)-direct_beta(k)).max()),
               parity_error=float(abs(vals-np.sort(modes['even']+modes['odd'])).max()),
               minimum=float(vals[0]))
    passed = (max(num['eigen_error'], num['action_error'], num['parity_error']) < 1e-10
              and num['tilt_error'] < 1e-6 and num['minimum'] > -1e-10)
    def lag1(a):
        y = a-a.mean(axis=1, keepdims=True)
        return float((y[:, 1:]*y[:, :-1]).sum()/(y*y).sum())
    y = z @ u
    return dict(numerical=num, passed=bool(passed), steady=steady, K=k.tolist(),
                beta=beta(k).tolist(), P=avg.tolist(), residual=residual.tolist(),
                max_residual=dev.tolist(), half_start_gaps=gaps.tolist(),
                local_correction=correction.tolist(), max_correction=scale.tolist(),
                clr_max_real=float(growth.real.max()), condition=cond,
                H_diagonal=h.tolist(), chi=chi.tolist(), S=s.tolist(),
                spectrum=vals.tolist(), principal_whitened=u.tolist(), parities=modes,
                leading=float(vals[-1]), splits=split, held_out=cross,
                jackknife_matrix_scale=jk, leave_one_out=[radius(x) for x in loo],
                sensitivity_max=sensitivity, min_estimate=min(values+cross+[float(vals[-1]-2*jk)]),
                lag1=lag1(y), square_lag1=lag1((y-y.mean())**2))
