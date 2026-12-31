"""Static mixed and tensor Hessians on the two-site periodic diamond lattice.

Units and tensor stencil follow EXP-LP-016A. This implementation integrates over
continuous Euclidean frequency after normalizing the temporal kinetic energy.
The independent real-space check uses no Bloch vertices.
"""
import math
import numpy as np

NN = np.array([[1,1,1], [1,-1,-1], [-1,1,-1], [-1,-1,1]], float)
A = NN[0] - NN[1:]
B = 2*np.pi*np.linalg.inv(A).T
FCC = np.array([[0,2,2], [0,2,-2], [2,0,2], [2,0,-2], [2,2,0], [2,-2,0]], float)
VOL = 16.
T = np.array([1/4]*4 + [1/32]*6)
VECTORS = np.vstack((NN, FCC))
CASES = [(1,0), (0,1), (0,0)]
MAPS = ['mid', 'ends']
BASE = ['phi_phi', 'phi_psi', 'psi_psi', 'plus_plus', 'cross_cross']


def grid(n):
    """Nested midpoint cubature in primitive reciprocal coordinates."""
    pts, weights = [], []
    for scale in (1., 0.25, 0.0625):
        assert n % 8 == 0
        axis = ((np.arange(n) + 0.5)/n - 0.5)*scale
        p = np.stack(np.meshgrid(axis, axis, axis, indexing='ij'), axis=-1).reshape(-1,3)
        if scale > 0.0625:
            p = p[np.max(np.abs(p), axis=1) > scale/8]
        pts.append(p @ B)
        weights.append(np.full(len(p), (scale/n)**3))
    w = np.concatenate(weights)
    assert abs(w.sum()-1) < 1e-13
    return np.concatenate(pts), w


def finite_grid(L):
    pts = np.indices((L,L,L)).reshape(3,-1).T @ B / L
    return pts, np.full(len(pts), L**-3)


def geom(k):
    return np.exp(1j*(k@NN.T)), np.cos(k@FCC.T)


def bands(g):
    off = g[0].sum(axis=1)
    diag = 1 + (6-g[1].sum(axis=1))/16
    phase = np.divide(off.conj(), abs(off), out=np.ones_like(off), where=abs(off)>1e-14)
    return [(np.maximum(diag-s*abs(off)/4, 0.), s*phase) for s in (1,-1)]


def bond_matrix(g, diagonal, hopping):
    """Diagonal on sublattice A, off-diagonal AB. B and BA are conjugates."""
    aa = diagonal[:4].sum() + 2*(diagonal[4:].real.sum()-g[1]@hopping[4:])
    ab = -(g[0]@hopping[:4])
    return aa, ab


def project(matrix, left, right):
    a, b = matrix
    return (a + b*right + left.conj()*(b.conj() + a.conj()*right))/2


def shear_weights(mode, order):
    # Linear inverse of the NN + FCC second moment, applied to exp(-h).
    diag = np.array([-1.,1.,0.]) if mode == 'plus' else np.zeros(3)
    xy = -1. if mode == 'cross' else 0.
    if order == 2:
        diag, xy = np.array([1.,1.,0.]), 0.
    avg = diag.mean()
    w = T*avg
    w[4:] -= np.repeat(diag-avg, 2)/8
    w[8:] += np.array([xy,-xy])/8
    return w


def vertices(g, gc, q, p, mapping):
    # A spatial log-field has bond derivative l, site log b derivative d.
    # M² exp(2 phi + beta u) is handled separately.
    phase = np.exp(0.5j*q*VECTORS[:,2])
    c = phase.real
    site = {'phi':0.5, 'psi':1.5, 'u':-p/2}
    bond = {'phi':np.ones(10), 'psi':-np.ones(10), 'u':c if mapping=='ends' else np.ones(10)}
    v, contact = {}, {}
    for name, d in site.items():
        l = bond[name]
        v[name] = bond_matrix(g, T*(l*phase+2*d), T*(l+2*d*c))
    for pair in BASE[:3]+['u_phi','u_psi']:
        a, b = pair.split('_')
        la, lb, da, db = bond[a], bond[b], site[a], site[b]
        common = la*lb + 2*c*(la*db+lb*da)
        contact[pair] = bond_matrix(gc, T*(common+4*da*db)/2, T*(common+4*da*db*c*c)/2)
    for mode in ('plus','cross'):
        w1, w2 = shear_weights(mode,1), shear_weights(mode,2)
        v[mode] = bond_matrix(g, w1*phase, w1)
        contact[mode+'_'+mode] = bond_matrix(gc, w2/2, w2/2)
    return v, contact


def spectral(k, weights, q, species, p, beta, mapping, finite=False, u0=0., tensor=False):
    """2 Γ''/V for cosine amplitudes, with a continuous q→0 phase average.

    k is the midpoint of the scattering pair for cubature. On a finite torus,
    the initial k must be an actual lattice momentum instead.
    """
    half = np.array([0.,0.,q/2])
    center = k+half if finite else k
    bc = bands(geom(k))
    lo, hi = bands(geom(center-half)), bands(geom(center+half))
    v, contact = vertices(geom(center), geom(k), q, p, mapping)
    names = BASE[3:] if tensor else BASE+['u_phi','u_psi']
    dm = {'phi':2., 'psi':0., 'u':beta, 'plus':0., 'cross':0.}
    s2 = math.exp((1-p)*u0)
    ms = [(coeff, m*m*math.exp(beta*u0)) for coeff,m in species]
    # Combine species locally before integrating. At u0 != 0 only TT entries
    # are used. There is no temporal rescaling of the reported Hessian.
    total = {name: np.zeros(len(k)) for name in names}
    for lam, ph in bc:
        inv = sum(coeff/(2*np.sqrt(s2*lam+m2)) for coeff,m2 in ms)
        mass_inv = sum(coeff*m2/(2*np.sqrt(s2*lam+m2)) for coeff,m2 in ms)
        for name in names:
            a,b = name.split('_')
            total[name] += inv*s2*project(contact[name], ph, ph).real + mass_inv*dm[a]*dm[b]/2
    for left_lam, left in hi:
        for right_lam, right in lo:
            mat = {key:s2*project(v[key], left, right) for key in dm if not tensor or key in ('plus','cross')}
            ov = (1+left.conj()*right)/2
            for coeff, m2 in ms:
                e1 = np.sqrt(s2*left_lam+m2)
                e2 = np.sqrt(s2*right_lam+m2)
                w = coeff/(4*e1*e2*(e1+e2))
                z = {a:val+m2*dm[a]*ov for a,val in mat.items()}
                for name in names:
                    a,b = name.split('_')
                    total[name] -= w*(z[a]*z[b].conj()).real
    return {name:float(weights@vals)/VOL for name,vals in total.items()}


def pv(M):
    return [(1.,0.),(-3.,M),(3.,math.sqrt(2)*M),(-1.,math.sqrt(3)*M)]
