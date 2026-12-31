"""CB-003D. Causal wall response in dimensionless continuous CLR time.

The background and tangent are held at the CB-003C linearization point.
Both wall and bulk K perturbations evolve. In an orthonormal parity basis,

    w' = A w + B i + u,   i' = C w + D i.

The two columns are unit impulses in the horizontal and vertical wall
rates. Thus w(0+) = I and i(0+) = 0. Eliminating i gives an exact return
kernel B exp(D t) C. The driven return B i(t) is its convolution with w.
This clock is unrelated to sweep count and Euclidean plane separation.
"""
import numpy as np
from scipy.linalg import expm
from interacting_clr import projector


STEP = .5
TIMES = np.arange(121)*STEP
CHECK_TOL = 1e-9
POLE_TOL = 1e-10
PROBES = (.05+.03j, .15+.2j, .8+1.1j)


def _poles(m):
    z = np.linalg.eigvals(m)
    return np.column_stack((z.real, z.imag)).tolist()


def _sampled_memory(m):
    """Eliminate the interior from the exact step exp(STEP*M).

    With step blocks P,Q,R,T, w[n+1] = P w[n] + sum_{j=0}^{n-1}
    Q T^(n-1-j) R w[j]. This is exact at sample times without a quadrature
    assumption about w between samples. Q T^k R differs from the continuous
    kernel sampled at k*STEP.
    """
    step = expm(STEP*m)
    p, q = step[:2, :2], step[:2, 2:]
    r, t = step[2:, :2], step[2:, 2:]
    w = np.empty((len(TIMES), 2, 2))
    w[0] = np.eye(2)
    taps = np.empty_like(w)
    for n in range(len(w)-1):
        w[n+1] = p @ w[n] + (taps[:n][::-1] @ w[:n]).sum(axis=0)
        taps[n] = q @ r
        r = t @ r
    return w


def _area(m, source):
    """Integral of source.T exp(t m) source on the recorded interval."""
    n = len(m)
    augmented = np.zeros((n+2, n+2))
    augmented[:n, :n], augmented[:n, n:] = m, source
    return source.T @ expm(TIMES[-1]*augmented)[:n, n:]


def measure(tangent, parity):
    """Measure one parity of a reflection-symmetric, real 23-by-23 tangent."""
    j = np.asarray(tangent, dtype=float)
    if j.shape != (23, 23) or parity not in (-1, 1) or not np.isfinite(j).all():
        raise ValueError('Expected a finite twelve-layer CLR tangent and parity ±1')
    basis = projector(12, parity)
    # The first horizontal and first vertical pairs are the two wall channels.
    ids = [0, 6]
    basis = np.column_stack((basis[:, ids], np.delete(basis, ids, axis=1)))
    wall = basis[:, :2]
    m = basis.T @ j @ basis
    a, b, c, d = m[:2, :2], m[:2, 2:], m[2:, :2], m[2:, 2:]
    poles = dict(block=_poles(m), interior=_poles(d), clamped=_poles(a))
    times = TIMES[:, None, None]
    path = expm(times*j) @ wall
    exact = wall.T @ path
    sampled = _sampled_memory(m)
    raw = dict(parity=int(parity), times=TIMES.tolist(), block=m.tolist(), poles=poles,
               kernel=(b @ expm(times*d) @ c).tolist(),
               driven_return=(b @ (basis[:, 2:].T @ path)).tolist(),
               exact=exact.tolist(), sampled=sampled.tolist(), clamped=expm(times*a).tolist(),
               area_exact=_area(j, wall).tolist(), area_clamped=_area(a, np.eye(2)).tolist())

    # Sigma(s) = B(sI-D)^(-1)C = Sigma0 - s Sigma1 + O(s^2).
    # Only a decaying interior warrants interpreting these as time moments.
    if max(z[0] for z in poles['interior']) < -POLE_TOL:
        x = np.linalg.solve(-d, c)
        zero, first = b @ x, b @ np.linalg.solve(-d, x)
        static = a + zero
        raw.update(sigma0=zero.tolist(), sigma1=first.tolist(),
                   static=expm(times*static).tolist())
        poles['static'] = _poles(static)
        # The low-frequency approximation changes the impulse normalization.
        # Its extrapolated value at t=0 need not reproduce the true jump.
        mass = np.eye(2) + first
        if np.linalg.svd(mass, compute_uv=False).min() > POLE_TOL:
            gain = np.linalg.solve(mass, np.eye(2))
            low = gain @ static
            raw['low_s'] = (expm(times*low) @ gain).tolist()
            poles['low_s'] = _poles(low)

    # Compare both the projected full resolvent and the parity determinant
    # with their Schur factorizations. Use DC only in the decaying regime.
    stable = all(max(z[0] for z in poles[key]) < -POLE_TOL for key in ('block', 'interior'))
    checks = []
    for s in ((0.,) if stable else ()) + PROBES:
        interior = s*np.eye(len(d))-d
        inverse = s*np.eye(2)-a-b @ np.linalg.solve(interior, c)
        direct = wall.T @ np.linalg.solve(s*np.eye(len(j))-j, wall)
        schur = np.linalg.solve(inverse, np.eye(2))
        det = np.linalg.det(s*np.eye(len(m))-m)
        product = np.linalg.det(interior)*np.linalg.det(inverse)
        checks.append(dict(s=[s.real, s.imag],
                           resolvent_error=float(abs(direct-schur).max()),
                           determinant_relative_error=float(abs(det-product)/abs(det))))
    raw['probes'] = checks
    raw['parity_error'] = float(abs(j @ basis-basis @ m).max())
    raw['convolution_error'] = float(abs(exact-sampled).max())
    return raw


def _peak(history):
    """Earliest sampled Frobenius maximum, including t=0+."""
    norm = np.linalg.norm(history, axis=(1, 2))
    idx = int(norm.argmax())
    return dict(time=float(TIMES[idx]), norm=float(norm[idx]))


def summarize(raw):
    """Recompute diagnostics and numerical gates. No significance inference."""
    exact, clamped, kernel = (np.asarray(raw[k]) for k in ('exact', 'clamped', 'kernel'))
    errors = dict(parity=raw['parity_error'],
                  convolution=float(abs(exact-np.asarray(raw['sampled'])).max()),
                  resolvent=max(p['resolvent_error'] for p in raw['probes']),
                  determinant_relative=max(p['determinant_relative_error'] for p in raw['probes']))
    growth = {k:max(z[0] for z in vals) for k, vals in raw['poles'].items()}
    pairs = {k:sum(z[1] > POLE_TOL for z in vals) for k, vals in raw['poles'].items()}
    relative = {k:float(np.linalg.norm(exact-np.asarray(raw[k]))/np.linalg.norm(exact))
                for k in ('clamped', 'static', 'low_s') if k in raw}
    area = np.asarray(raw['area_clamped'])
    correction = np.asarray(raw['area_exact'])-area
    peak, change = _peak(kernel), _peak(exact-clamped)
    passed = all(e < CHECK_TOL for e in errors.values())
    return dict(checks_pass=passed, errors=errors, max_real=growth, complex_pairs=pairs,
                stable=all(growth[k] < -POLE_TOL for k in ('block', 'interior')),
                memory_resolved=passed and min(peak['norm'], change['norm']) > CHECK_TOL,
                kernel_peak=peak, driven_peak=_peak(raw['driven_return']), correction_peak=change,
                kernel_min=kernel.min(axis=0).tolist(), kernel_max=kernel.max(axis=0).tolist(),
                sigma0=raw.get('sigma0'), sigma1=raw.get('sigma1'), relative_error=relative,
                area_correction=correction.tolist(),
                area_fraction=float(np.linalg.norm(correction)/np.linalg.norm(area)))
