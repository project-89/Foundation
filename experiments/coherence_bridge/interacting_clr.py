"""CB-003C living two-channel alignment law and instantaneous tangent."""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import ive
from slab_clr import _response


def table():
    # LP073b knots, scaled Bessel functions. Common exp(-5b) factor cancels.
    grid = np.r_[np.linspace(0, 1.5, 91), np.linspace(1.55, 4, 50), np.linspace(4.1, 6, 20)]
    q = np.arange(35)[:, None, None]
    n = q + np.arange(5)[:, None] - np.arange(5)
    b = (5*grid)[:, None, None, None]
    def matrix(shift):
        return ive(abs(n+shift), b)
    m = matrix(0)
    dm = (matrix(-1)+matrix(1))/2
    terms = np.linalg.det(m)
    grad = np.zeros_like(terms)
    for i in range(5):
        tmp = m.copy()
        tmp[:, :, i] = dm[:, :, i]
        grad += np.linalg.det(tmp)
    factors = np.r_[1., np.full(34, 2.)]
    return CubicSpline(grid, (grad @ factors)/(5*(terms @ factors)), bc_type='natural')


R = table()


def check_table():
    return [dict(k=k, spline=float(R(k)), derivative=float(R(k, 1)),
                 direct=[float(v) for v in _response(k, 40)])
            for k in (.4, 1., 1.4, 1.567, 2., 2.65, 2.9, 3.)]


def alignment(k):
    """P4 followed by P5. Open edges use the degree averaged across endpoints."""
    n = (len(k)+1)//2
    h = k[:n] > .08
    v = (k[n:] > .08) & h[:-1] & h[1:]
    deg = 5. + np.r_[v, False] + np.r_[False, v]
    a = np.eye(len(k))
    for s in range(n):
        a[s, s] = 12.
        for edge in (s-1, s):
            if 0 <= edge < n-1 and v[edge]:
                a[s, n+edge] = 1.
        a[s] /= a[s].sum()
    return a, np.r_[deg, (deg[1:]+deg[:-1])/2]


def update(k, plaq, step):
    n = (len(k)+1)//2
    a, degree = alignment(k)
    c = a @ np.maximum(plaq, 0.)
    nxt = k.copy()
    for _ in range(32):
        nxt = np.maximum(nxt+step/32*(c*R(nxt)-2*nxt/degree), 0.)
        nxt[k <= .08] = 0.
    nxt[nxt < .08] = 0.
    nxt[n:][(nxt[:n-1] <= .08) | (nxt[1:n] <= .08)] = 0.
    return nxt


def projector(n, parity):
    """Orthonormal parity basis, horizontal columns first, then vertical."""
    blocks = []
    for start, m in ((0, n), (n, n-1)):
        base = np.eye(2*n-1)[:, start:start+m]
        pair = (base+parity*base[:, ::-1])[:, :m//2]/np.sqrt(2.)
        blocks.append(pair)
        if parity == 1 and m % 2:
            blocks.append(base[:, [m//2]])
    return np.column_stack(blocks)


def discriminant(a):
    return float((a[0, 0]-a[1, 1])**2+4*a[0, 1]*a[1, 0])


def response(k, plaq, covariance, cells, rho):
    """Adiabatic tangent at a specified frozen control, using reflection symmetry."""
    n = (len(k)+1)//2
    mirror = np.r_[np.arange(n)[::-1], n+np.arange(n-1)[::-1]]
    plaq = (plaq + plaq[mirror])/2
    covariance = (covariance + covariance[np.ix_(mirror, mirror)])/2
    a, degree = alignment(k)
    c = a @ np.maximum(plaq, 0.)
    rate = 2/degree - c*R(k, 1)
    drift = c*R(k)-2*k/degree
    # Loop counts and vertical coupling scale convert action sources to K.
    scale = np.r_[np.full(n, 10.*cells), np.full(n-1, 5.*cells*rho)]
    chi = covariance*scale
    gain = R(k)[:, None]*a*(plaq > 0.)
    jacobian = gain @ chi - np.diag(rate)
    result = dict(chi_K=chi.tolist(), tangent=jacobian.tolist(), drift=drift.tolist(),
                  min_alignment=float(plaq.min()))
    for name, parity in [('mean', 1), ('difference', -1)]:
        basis = projector(n, parity)
        block = basis.T @ jacobian @ basis
        wall = basis[:, [0, (n+(parity == 1))//2]]
        sigma = wall.T @ covariance @ wall
        tangent = wall.T @ jacobian @ wall
        unmixed = wall.T @ (np.diag(np.diag(gain)) @ chi - np.diag(rate)) @ wall
        eig, vec = np.linalg.eig(block)
        result[name] = dict(wall_cov=sigma.tolist(), wall=tangent.tolist(),
                            z_over_v=float(sigma[0, 1]/sigma[1, 1]),
                            discriminant=discriminant(tangent), trace=float(np.trace(tangent)),
                            unmixed=discriminant(unmixed), poles=np.c_[eig.real, eig.imag].tolist(),
                            wall_fractions=np.sum(abs(wall.T @ basis @ vec)**2, axis=0).tolist())
    return result
