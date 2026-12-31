"""CB-003 nonlinear propagation in the exact z-plane sector of diamond.

The phase variable is the departure from a fixed winding. The two neighbors
in each adjacent plane are equivalent under a transversely uniform kick.
"""
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from mode_spectrum import BIAS, INERTIA, SIZES, coefficients, equilibrium, response, roots

EPS = (1e-4,5e-5)
TIMES = (0.,32.,64.,96.,128.)


def difference(u):
    return u-np.roll(u,-1)


def energy(theta,v,dk,p,k):
    # Stable difference of E relative to equilibrium. Two links per plane.
    z = difference(theta)
    delta = 2*k*np.sin(p+z/2)*np.sin(z/2)-dk*np.cos(p+z)
    a,b = np.polynomial.legendre.leggauss(5)
    for x,w in zip(a,b):
        u = k+(1+x)*dk/2
        delta += dk*w*.2*u/response(u)
    return INERTIA*(v@v)/2+2*delta.sum()


def kick(n,p,amp,packet=False,frozen=False):
    assert abs(n*p/(2*math.pi)-round(n*p/(2*math.pi))) < 1e-12
    k = equilibrium(p)
    sites = np.arange(n)
    q = 2*math.pi/n
    shape = np.cos(q*sites)
    if packet:
        shape = np.exp(-.5*(np.minimum(sites,n-sites)/9)**2)
        shape -= shape.mean()
    # The evolution is autonomous after the velocity impulse.
    initial = np.r_[np.zeros(n),amp*shape,np.zeros(n),0.]
    e0 = INERTIA*amp**2*(shape@shape)/2

    def rhs(t,y):
        x,v,dk = y[:n],y[n:2*n],y[2*n:3*n]
        strain = p+difference(x)
        K = k+dk
        h = response(K)
        flow = K*np.sin(strain)
        acc = 2*(np.roll(flow,1)-flow)/INERTIA
        drift = np.zeros_like(K) if frozen else h*np.cos(strain)-.4*K
        return np.concatenate((v,acc,drift,[2*np.sum(drift**2/h)]))

    times = np.array(TIMES) if packet else np.linspace(0.,3.5*n,351)
    sol = solve_ivp(rhs,(0.,times[-1]),initial,t_eval=times,method='DOP853',
                    atol=2e-13,rtol=2e-10,max_step=1.)
    assert sol.success
    x,v,dk = sol.y[:n],sol.y[n:2*n],sol.y[2*n:3*n]
    final = energy(x[:,-1],v[:,-1],dk[:,-1],p,k)
    row = dict(n=n,p=p,amp=amp,packet=packet,frozen=frozen,times=times.tolist(),
               K_min=float(k+dk.min()),initial_energy=float(e0),final_energy=float(final),
               loss=float(sol.y[-1,-1]),momentum_error=float(abs(v.mean(axis=0)).max()))
    if packet:
        return dict(**row,initial_velocity=initial[n:2*n].tolist(),dk=dk.T.tolist())
    sin = np.sin(q*(sites+.5))
    return dict(**row,velocity=(2*shape@v/n).tolist(),bond=(2*sin@dk/n).tolist(),
                cosine=(2*np.cos(q*(sites+.5))@dk/n).tolist())


def measure():
    rows = []
    for n in SIZES:
        print('winding planes',n,flush=True)
        for p in (BIAS,-BIAS):
            for eps in EPS:
                for sign in (1,-1):
                    rows.append(kick(n,p,sign*eps))
    for p,frozen in ((0.,False),(BIAS,True)):
        for sign in (1,-1):
            rows.append(kick(SIZES[0],p,sign*EPS[0],frozen=frozen))
    for sign in (1,-1):
        rows.append(kick(SIZES[-1],BIAS,sign*EPS[0],packet=True))
    return rows


def period(t,signal):
    # Three crossings after the impulse. Use two successive half periods.
    zeros = CubicSpline(t,signal).roots(extrapolate=False)
    zeros = zeros[zeros>t[-1]*.05]
    if len(zeros)<3:
        return None
    return float(zeros[2]-zeros[0])


def impulse(t,q):
    _,h,g,b,d = coefficients(BIAS)
    lam = 8*math.sin(q/2)**2
    z = roots(lam,g,b,d)
    modes = np.exp(z[:,None]*t)/(3*z*z+2*g*z+lam*b)[:,None]
    v = ((z*(z+g))@modes).real
    bond = -h*math.sin(BIAS)*2*math.sin(q/2)*modes.sum(axis=0).real
    return v,bond


def wave_summary(rows):
    def by_sign(n,p,eps,name,packet=False,frozen=False):
        found = {r['amp']:np.array(r[name]) for r in rows if
                 (r['n'],r['p'],r['packet'],r['frozen'])==(n,p,packet,frozen)}
        return (found[eps]-found[-eps])/(2*eps)

    results = []
    for n in SIZES:
        t = np.array(next(r['times'] for r in rows if r['n']==n and not r['packet']))
        q = 2*math.pi/n
        pred_v,pred_k = impulse(t,q)
        for eps in EPS:
            v = by_sign(n,BIAS,eps,'velocity')
            y = by_sign(n,BIAS,eps,'bond')
            opposite = by_sign(n,-BIAS,eps,'bond')
            cosine = by_sign(n,BIAS,eps,'cosine')
            pv,py = period(t,v),period(t,y)
            results.append(dict(n=n,eps=eps,velocity_speed=n/pv if pv else None,
                bond_speed=n/py if py else None,peak=float(max(abs(y))),
                reversal_error=float(max(abs(y+opposite))),quadrature=float(max(abs(cosine))),
                v_error=float(max(abs(v-pred_v))),k_error=float(max(abs(y-pred_k)))))
    nulls = [float(max(abs(by_sign(SIZES[0],p,EPS[0],'bond',frozen=frozen))))
             for p,frozen in ((0.,False),(BIAS,True))]
    budget = max(abs(r['final_energy']+r['loss']-r['initial_energy'])/r['initial_energy']
                 for r in rows)
    n = SIZES[-1]
    pulse = by_sign(n,BIAS,EPS[0],'dk',packet=True)
    v0 = by_sign(n,BIAS,EPS[0],'initial_velocity',packet=True)
    vf = np.fft.rfft(v0)
    predicted = np.zeros((len(TIMES),len(vf)),dtype=complex)
    for j in range(1,len(vf)):
        q = 2*math.pi*j/n
        _,y = impulse(np.array(TIMES),q)
        # Re sin projection expressed in the bond-index Fourier basis.
        predicted[:,j] = -1j*np.exp(.5j*q)*y*vf[j]
    profile = np.fft.irfft(predicted,n=n,axis=1)
    peaks = []
    for t,line in zip(TIMES[1:],pulse[1:]):
        peaks.append(dict(t=t,right=float(np.argmax(abs(line[:n//2]))+.5),
                          left=float(np.argmax(abs(line[n//2:][::-1]))+.5),
                          amplitude=float(max(abs(line)))))
    return dict(traces=results,aligned_null=nulls[0],frozen_null=nulls[1],
                energy_error=budget,min_k=min(r['K_min'] for r in rows),
                momentum_error=max(r['momentum_error'] for r in rows),
                pulse_error=float(abs(profile-pulse).max()/abs(profile).max()),peaks=peaks)
