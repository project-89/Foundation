"""CB-002. Static proper-time determinant with local clock and field measure.

The contact and bubble kernels integrate from s0 to infinity. The dense
calibration uses a separate frequency integral of the matrix E1 functional.
"""
import math
import numpy as np
from scipy.special import erfc, exp1
import diamond as d
import realspace

FIELDS = d.BASE + ['u_phi', 'u_psi']
TT = d.BASE[-2:]
CLOCKS = (0.5, 0.0)
PV_COEFF = 6*math.log(2)-3*math.log(3)


def grid(n):
    """Gauss product boxes. Nine dyadic shells and the central cube."""
    z, a = np.polynomial.legendre.leggauss(n)
    points, weights = [], []

    def box(bounds):
        centers = [(lo+hi)/2 for lo,hi in bounds]
        radii = [(hi-lo)/2 for lo,hi in bounds]
        points.append((nodes*radii + centers) @ d.B)
        weights.append(cube_weight * np.prod(radii))

    nodes = np.stack(np.meshgrid(z,z,z, indexing='ij'), axis=-1).reshape(-1,3)
    cube_weight = np.einsum('i,j,k->ijk', a,a,a).ravel()
    r = 0.5
    for _ in range(9):
        h = r/2
        for axis in range(3):
            for side in [(-r,-h), (h,r)]:
                box([(-h,h)]*axis + [side] + [(-r,r)]*(2-axis))
        r = h
    box([(-r,r)]*3)
    w = np.concatenate(weights)
    assert abs(w.sum()-1) < 1e-12
    return np.concatenate(points), w


def kernels(x, s):
    if np.any(x <= 0):
        raise ArithmeticError('nonpositive eigenvalue at a quadrature point')
    p = np.exp(-s*x)/math.sqrt(4*math.pi*s)
    j0 = erfc(np.sqrt(s*x))/(2*np.sqrt(x))
    j1 = p-x*j0
    return j0, j1, p/(2*s)-x*j1


def divided(x, y, s):
    # Symmetric divided differences, using the derivative at coalescing bands.
    dx = x-y
    z = (x+y)/2
    close = abs(dx) < 1e-6*np.minimum(z,1/s)
    left, right = kernels(x,s), kernels(y,s)
    mid = z[close]
    j0,j1,_ = kernels(mid,s)
    p = np.exp(-s*mid)/math.sqrt(4*math.pi*s)
    primes = (-(j0/2+s*p)/mid, -j0/2, -1.5*j1)
    out = []
    for l,r,prime in zip(left,right,primes):
        a = np.divide(l-r, dx, out=np.zeros_like(dx), where=~close)
        a[close] = prime
        out.append(a)
    return out


def vertices(g, gc, q, w, mapping):
    phase = np.exp(0.5j*q*d.VECTORS[:,2])
    c = phase.real
    site = {'phi':-0.5, 'psi':1.5, 'u':-w}
    bond = {'phi':np.ones(10), 'psi':-np.ones(10),
            'u':c if mapping=='ends' else np.ones(10)}
    v, contact = {}, {}
    for name, z in site.items():
        l = bond[name]
        v[name] = d.bond_matrix(g, d.T*(l*phase+2*z), d.T*(l+2*z*c))
    for pair in FIELDS:
        a,b = pair.split('_')
        if a in ('plus','cross'):
            w1,w2 = d.shear_weights(a,1), d.shear_weights(a,2)
            v[a] = d.bond_matrix(g,w1*phase,w1)
            contact[pair] = d.bond_matrix(gc,w2/2,w2/2)
        else:
            la,lb,da,db = bond[a],bond[b],site[a],site[b]
            common = la*lb+2*c*(la*db+lb*da)
            contact[pair] = d.bond_matrix(gc,d.T*(common+4*da*db)/2,
                                         d.T*(common+4*da*db*c*c)/2)
    return v,contact


def response(k, weights, q, s, w, mapping, u0=0., mass=0., finite=False):
    """A = 2 Γ'' / V with phase averaging. Uniform u0 needs shear entries only."""
    half = np.array([0.,0.,q/2])
    center = k+half if finite else k
    gc = d.geom(k)
    lo,hi = d.bands(d.geom(center-half)), d.bands(d.geom(center+half))
    v, contact = vertices(d.geom(center),gc,q,w,mapping)
    temporal = {'phi':-2., 'psi':0., 'u':-2*w, 'plus':0., 'cross':0.}
    pairs = TT if u0 else FIELDS
    # Rescale the frequency integration variable to normalize the uniform
    # temporal coefficient. At nonzero u0 the only insertions are spatial TT.
    jacobian, factor = math.exp(w*u0), math.exp((1-2*w)*u0)
    total = {key:np.zeros(len(k)) for key in pairs}
    vacuum = np.zeros(len(k))
    for lam,ph in d.bands(gc):
        j0,j1,_ = kernels(factor*lam+mass**2,s)
        vacuum -= j1
        for key in pairs:
            a,b = key.split('_')
            total[key] += factor*j0*d.project(contact[key],ph,ph).real
            total[key] += (temporal[a]*temporal[b]/2)*j1

    for l1,left in hi:
        for l2,right in lo:
            m = {key:factor*d.project(v[key],left,right) for key in v
                 if not u0 or key in ('plus','cross')}
            ov = (1+left.conj()*right)/2
            r0,r1,r2 = divided(factor*l1+mass**2,factor*l2+mass**2,s)
            for key in pairs:
                a,b = key.split('_')
                ta,tb = temporal[a],temporal[b]
                total[key] += r0*(m[a]*m[b].conj()).real/2
                if ta or tb:
                    total[key] += r1*((ta*m[b]+tb*m[a])*ov.conj()).real/2
                if ta and tb:
                    total[key] += (ta*tb/2)*r2*abs(ov)**2
    result = {key:float(weights@val)*jacobian/d.VOL for key,val in total.items()}
    return dict(A=result, vacuum=float(weights@vacuum)*jacobian/d.VOL)


def dense_checks():
    """Finite-volume test of all clock insertions using nonlinear fields."""
    L,q,s,mass = 3, math.pi/3, 1.3, 0.7
    ia,ib,kind,wave,mid = realspace._torus(L,q)
    k,weights = d.finite_grid(L)
    ends = (wave[ia]+wave[ib])/2
    flat = np.where(kind<4,1/4,1/32)
    rows = []
    for w in CLOCKS:
        for location in d.MAPS:
            y = response(k,weights,q,s,w,location,mass=mass,finite=True)
            for pair in (FIELDS if w == .5 and location == 'mid' else FIELDS[-2:]):
                a,b = pair.split('_')

                def action(ea,eb,n):
                    fields = dict.fromkeys(('u','phi','psi','plus','cross'),0.)
                    fields[a] += ea
                    fields[b] += eb
                    phi,psi,u = fields['phi'], fields['psi'], fields['u']
                    weight = flat
                    if fields['plus'] or fields['cross']:
                        weight = realspace._weights(kind,fields['plus']*mid,fields['cross']*mid)
                    weight = weight * np.exp((phi-psi)*mid+u*(mid if location=='mid' else ends))
                    lap = np.zeros((len(wave),len(wave)))
                    for i,j,sign in ((ia,ia,1),(ib,ib,1),(ia,ib,-1),(ib,ia,-1)):
                        np.add.at(lap,(i,j),sign*weight)
                    measure = np.exp((phi-3*psi+2*w*u)*wave)
                    inertia = np.exp((-phi-3*psi)*wave)
                    z,c = np.polynomial.legendre.leggauss(n)
                    omega = 4*(1+z)
                    H = np.broadcast_to(lap,(n,len(wave),len(wave))).copy()
                    idx = np.arange(len(wave))
                    H[:,idx,idx] += omega[:,None]**2*inertia
                    H /= np.sqrt(np.outer(measure,measure))
                    eigen = np.linalg.eigvalsh(H)+mass**2
                    return -4*float(c@exp1(s*eigen).sum(axis=1))/(math.pi*16*L**3)

                def derivative(h,n):
                    return math.fsum(i*j*action(i*h,j*h,n)
                                     for i in (-1,1) for j in (-1,1))/(4*h*h)

                def richardson(h,n):
                    return (4*derivative(h/2,n)-derivative(h,n))/3

                rows.append(dict(pair=pair,clock=w,mapping=location,bloch=y['A'][pair],
                                 coarse=richardson(.010,40),dense=richardson(.007,56)))
    return rows
