"""CB-003. Finite diamond spectra, forced transfer and acoustic limiting tests."""
import math
import numpy as np
from scipy.linalg import block_diag, eigvals, helmert, solve
from scipy.optimize import brentq, linear_sum_assignment
from scipy.special import i0e, i1e

import diamond_dynamics as lattice

BIAS = math.pi/12
FREQ = (.15,.7,1.25,1.65)
SIZES = (96,192,384)


def response(k):
    return i1e(k)/i0e(k)


def equilibrium(angle):
    c = math.cos(angle)
    return brentq(lambda k: c*response(k)-.4*k,1e-5,3.,xtol=1e-14)


INERTIA = 4*equilibrium(0.)


def coefficients(angle):
    k = equilibrium(angle)
    h = response(k)
    g = .4-math.cos(angle)*(1-h*h-h/k)
    b = k*math.cos(angle)/INERTIA
    d = h*math.sin(angle)**2/INERTIA
    return k,h,g,b,d


def roots(lam,g,b,d):
    return np.roots([1.,g,lam*b,lam*(g*b-d)])


def pairs(z):
    return [[float(v.real),float(v.imag)] for v in z]


def unpair(values):
    return np.array([complex(*v) for v in values])


def expected_spectrum(L,angle):
    # Fourier labels are primitive reciprocal coordinates. Remove only the
    # spatially uniform angle and total momentum, both at zero frequency.
    _,_,g,b,d = coefficients(angle)
    phases = np.exp(2j*math.pi*np.arange(L)/L)
    f = abs(1+phases[:,None,None]+phases[None,:,None]+phases[None,None,:])
    lam = np.concatenate([(4-f).ravel()[1:],(4+f).ravel()])
    predicted = np.concatenate([roots(x,g,b,d) for x in lam])
    return np.r_[predicted,np.full(4*L**3-len(lam),-g)]


def finite(L,angle):
    _,incidence,_ = lattice.graph(L)
    edges,n = incidence.shape
    stagger = np.repeat([1.,-1.],n//2)
    k = equilibrium(angle)
    state = np.r_[angle*stagger/2,np.zeros(n),np.full(edges,k)]
    torque = 4*k*math.sin(angle)*stagger
    residual = lattice.rhs(state,incidence,torque,INERTIA)
    matrix = lattice.jacobian(state,incidence,INERTIA)
    # Quotient by the rigid rotation. Project out the conserved total velocity.
    q = helmert(n)
    compress = block_diag(q,q,np.eye(edges))
    reduced = compress@matrix@compress.T
    values = eigvals(reduced)
    source = compress@np.r_[np.zeros(n),stagger,np.zeros(edges)]
    detector = compress@np.r_[np.zeros(2*n),np.full(edges,1/edges)]
    # Only stable and marginal backgrounds receive the retarded transfer test.
    transfer = []
    if abs(angle)<=BIAS:
        for omega in FREQ:
            s = .02+1j*omega
            transfer.append(detector@solve(s*np.eye(len(source))-reduced,source))
    return dict(L=L,angle=angle,k=k,equilibrium_error=float(abs(residual).max()),
                eigenvalues=pairs(values),transfer=pairs(transfer))


def spectrum_summary(rows):
    result = []
    for row in rows:
        angle,L = row['angle'],row['L']
        _,h,g,b,d = coefficients(angle)
        obs = unpair(row['eigenvalues'])
        predicted = expected_spectrum(L,angle)
        costs = abs(obs[:,None]-predicted[None,:])
        ix,iy = linear_sum_assignment(costs)
        error = float(costs[ix,iy].max())
        count = int((obs.imag>1e-6).sum())
        growing = int((obs.real>1e-6).sum())
        stable = abs(angle)<=BIAS
        target = []
        if stable:
            for omega in FREQ:
                s = .02+1j*omega
                target.append(-2*h*math.sin(angle)/((s+g)*(s*s+8*b)-8*d))
        transfer_error = max([abs(o-t) for o,t in zip(unpair(row['transfer']),target)]+[0.])
        passed = (row['equilibrium_error']<1e-11 and len(obs)==len(predicted)
                  and error<1e-7 and transfer_error<1e-7 and count<=2*L**3-1
                  and (growing==0 if stable else growing>0))
        result.append(dict(L=L,angle=angle,max_error=error,pairs=count,growing=growing,
                           max_real=float(obs.real.max()),transfer_error=float(transfer_error),
                           passed=bool(passed)))
    return result


def limit():
    _,h,g,b,d = coefficients(BIAS)
    c = math.sqrt(2*(b-d/g))
    # Y is the coefficient of the unit-amplitude sine at the bond midpoint.
    expected_residue = h*math.sin(BIAS)/(2*g*c)
    out = []
    for n in [*SIZES,768,1536,3072]:
        q = 2*math.pi/n
        lam = 8*math.sin(q/2)**2
        poles = roots(lam,g,b,d)
        pole = poles[np.argmax(poles.imag)]
        derivative = 3*pole*pole+2*g*pole+lam*b
        residue = 2*h*math.sin(BIAS)*math.sin(q/2)/abs(derivative)
        out.append(dict(n=n,q=q,roots=pairs(poles),speed=float(pole.imag/q),
                        damping=float(-pole.real),residue=float(residue)))
    return dict(speed=c,residue=float(expected_residue),rows=out)
