"""CB-003D. Prescribed SU(5) link histories with continuous living CLR.

The clock is the CLR parameter. The Wilson energy is a hypothesis. No link
equation of motion, thermal sampling or physical time identification is used.
"""
from itertools import combinations

import numpy as np
from scipy.integrate import quad
from interacting_clr import R, alignment


N, L, T = 12, 2, 8
WALL = [0, N]
AH, AV = .003, .001
RATES = (.01, .001, .0001, .00001)
PHASE = 2*np.pi*np.arange(128)/128


def _links(p):
    """Invert the analytic means on their interior branch, returning angles."""
    alpha = .5*np.arccos(1-25/8*(1-p[:, :N]))
    psi = np.arccos((p[:, N:]-.2)*25/(4*(4+np.cos(np.diff(alpha, axis=1)))))
    return alpha, psi


def _loops(alpha, psi):
    """Enumerate all loops on the CB-003C torus using five diagonal entries."""
    shape = (T, L, L, L)
    cells = np.array([x for x in np.ndindex(shape) if sum(x) % 2 == 0])
    index = {tuple(x): i for i, x in enumerate(cells)}
    shifts = np.array([[0, 0, 0, 0], [-2, 0, 0, 0], [-1, 1, 0, 0],
                       [-1, 0, 1, 0], [-1, 0, 0, 1]])

    def move(delta):
        return [index[tuple(x)] for x in (cells+delta) % shape]

    def group(angle):
        return np.exp(1j*angle[..., None]*np.array([1, -1, 1, -1, 0]))

    # U[direction][phase, layer, cell, color]. Diagonal multiplication is exact.
    u = np.ones((5, len(alpha), N, len(cells), 5), complex)
    u[2] = group(alpha[:, :, None]*(-1)**cells[:, 0])
    va = group(psi[:, :, None])
    vb = np.ones_like(u[0, :, :-1])
    h, v = np.zeros_like(alpha), np.zeros_like(psi)
    for i, j, k in combinations(range(5), 3):
        y, z = move(shifts[i]-shifts[j]), move(shifts[k]-shifts[j])
        loop = (u[i]*u[j][:, :, y].conj()*u[k][:, :, y]*
                u[i][:, :, z].conj()*u[j][:, :, z]*u[k].conj())
        h += loop.real.mean(axis=(2, 3))/10
    for i, shift in enumerate(shifts):
        loop = u[i, :, :-1]*vb[:, :, move(shift)]*u[i, :, 1:].conj()*va.conj()
        v += loop.real.mean(axis=(2, 3))/5
    return np.column_stack((h, v))


def _path(center, sign, rate):
    k = np.tile(center, (len(PHASE), 1))
    dk = np.zeros_like(k)
    k[:, WALL] += np.column_stack((AH*np.cos(PHASE), sign*AV*np.sin(PHASE)))
    dk[:, WALL] = rate*np.column_stack((-AH*np.sin(PHASE), sign*AV*np.cos(PHASE)))
    return k, dk


def _laws(center):
    a, degree = alignment(center)
    return {'mixed': a, 'reciprocal': np.eye(len(center))}, degree


def measure(k, rho):
    """Record closed prescribed cycles. All unlisted K stay at their centers."""
    k = np.asarray(k, float)
    if k.shape != (2*N-1,) or k.min() <= .08+AH or k.max() >= 6-AH or rho <= 0:
        raise ValueError('Expected the active 12-layer branch inside the spline domain')
    laws, degree = _laws(k)
    paths = []
    for law, a in laws.items():
        for sign in (1, -1):
            for rate in RATES:
                x, dx = _path(k, sign, rate)
                q = (2*x/degree+dx)/R(x)
                target = np.linalg.solve(a, q.T).T
                with np.errstate(invalid='raise'):
                    p = _loops(*_links(target))
                paths.append(dict(law=law, orientation=sign, rate=rate, wall_k=x[:, WALL].tolist(),
                                  wall_kdot=dx[:, WALL].tolist(), plaquette=p.tolist()))
    return dict(center=k.tolist(), rho=float(rho), phase=PHASE.tolist(), paths=paths)


def _bounds(k, a, degree):
    """All phases and rates. The spline's linear second derivative peaks at knots."""
    w = np.zeros_like(k)
    w[WALL] = [AH, AV]
    curvature = abs(R(R.x, 2)).max()
    err = w*(abs(R(k, 1))+.5*curvature*w)
    rmin, rmax = R(k)-err, R(k)+err
    qlo = (2*(k-w)/degree-max(RATES)*w)/rmax
    qhi = (2*(k+w)/degree+max(RATES)*w)/rmin
    inv = np.linalg.inv(a)
    mid, rad = inv @ ((qhi+qlo)/2), abs(inv) @ ((qhi-qlo)/2)
    lo, hi = mid-rad, mid+rad
    # Upper bound on |alpha_s-alpha_{s+1}| for the vertical inversion.
    c2 = 1-25/8*(1-np.stack((lo, hi))[:, :N])
    amax, amin = .5*np.arccos(c2)
    delta = np.maximum(amax[:-1]-amin[1:], amax[1:]-amin[:-1])
    cps = np.maximum(abs(lo[N:]-.2), abs(hi[N:]-.2))*25/(4*(4+np.cos(delta)))
    slope = rmin[N]-(k[N]+AV)*(abs(R(k[N], 1))+curvature*AV)
    return dict(min_R=float(rmin.min()), min_plaquette=float(lo.min()),
                cosine_margin=float(1-np.maximum(abs(c2).max(), cps.max())),
                min_dv_prime=float(2*slope/(degree[N]*rmax[N]**2)))


def _coefficients(k, rho, degree):
    """Independent continuous integrals for W = orientation*C + rate*D.

    Integrate the d_v term by parts. The velocity cross term integrates to
    zero as cos(u) times a function of sin(u). All outputs are per A cell.
    """
    def integral(f):
        return quad(f, 0, 2*np.pi, epsabs=1e-12, epsrel=1e-12)[0]

    def dv_prime(x):
        return 2*(R(x)-x*R(x, 1))/(degree[N]*R(x)**2)

    c = 10*AH*AV/12*integral(lambda u: np.cos(u)**2*dv_prime(k[N]+AV*np.sin(u)))
    dh = 10*AH**2*integral(lambda u: np.sin(u)**2/R(k[0]+AH*np.cos(u)))
    dv = 5*rho*AV**2*integral(lambda u: np.cos(u)**2/R(k[N]+AV*np.sin(u)))
    return {'mixed': dict(C=float(c), D=float(13*dh/12+dv)),
            'reciprocal': dict(C=0., D=float(dh+dv))}


def summarize(raw):
    """Reconstruct Wilson work and all 23 CLR rates from recorded loop means."""
    center, rho = np.array(raw['center']), raw['rho']
    laws, degree = _laws(center)
    coeff = _coefficients(center, rho, degree)
    bounds = {name: _bounds(center, a, degree) for name, a in laws.items()}
    cycles = []
    np.testing.assert_array_equal(raw['phase'], PHASE)
    expected = [(law, s, w) for law in laws for s in (1, -1) for w in RATES]
    for path, (law, sign, rate) in zip(raw['paths'], expected, strict=True):
        if (path['law'], path['orientation'], path['rate']) != (law, sign, rate):
            raise ValueError('Unexpected cycle')
        k, dk = _path(center, sign, rate)
        np.testing.assert_array_equal(k[:, WALL], path['wall_k'])
        np.testing.assert_array_equal(dk[:, WALL], path['wall_kdot'])
        p = np.array(path['plaquette'])
        if p.shape != k.shape or not np.isfinite(p).all():
            raise ValueError('Invalid plaquette history')
        drift = (np.maximum(p, 0.) @ laws[law].T)*R(k)-2*k/degree
        # Center the integrand by a constant, whose closed integral vanishes.
        power = (p[:, WALL]-p[0, WALL])*dk[:, WALL]*[10., 5*rho]
        work = float(2*np.pi/rate*power.sum(axis=1).mean())
        pred = sign*coeff[law]['C']+rate*coeff[law]['D']
        # Counterfactual source A^T B K. Keep the identical K and link
        # histories, change only which loop combination does work.
        c = p @ laws[law].T
        b = np.array([10., 5*rho])
        matched = float(2*np.pi/rate*((c[:, WALL]-c[0, WALL])*dk[:, WALL]*b).sum(axis=1).mean())
        loss = float(2*np.pi/rate*(dk[:, WALL]**2/R(k[:, WALL])*b).sum(axis=1).mean())
        cycles.append(dict(matched_work=matched, integrated_loss=loss, law=law, orientation=sign, rate=rate, work=work, prediction=pred,
                           max_clr_error=float(abs(drift-dk).max()), error=abs(work-pred)))
    checks = dict(
        interior=all(value > 0 for b in bounds.values() for value in b.values()),
        living=all(x['max_clr_error'] < 1e-12 for x in cycles),
        quadrature=all(x['error'] < 1e-11 for x in cycles),
        matched=all(x['matched_work'] > 0 and abs(x['matched_work']-x['integrated_loss']) < 1e-11
                    for x in cycles),
        reciprocal=all(x['work'] > 0 for x in cycles if x['law'] == 'reciprocal'),
        reversal=all(x['work']*x['orientation'] > 0 for x in cycles
                     if x['law'] == 'mixed' and x['rate'] == min(RATES)),
        fast_dissipation=all(x['work'] > 0 for x in cycles if x['rate'] == max(RATES)))
    return dict(checks=checks, coefficients=coeff, bounds=bounds, cycles=cycles)
