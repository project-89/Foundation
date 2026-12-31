"""CB-002 clock and spatial readouts on a moving substrate."""
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import i0e, i1e

import study


def ticks(k5):
    """Count seven full cycles. x is the staggered angle and y the bulk reference."""
    rows = []
    for amp in (1e-4,5e-5):
        for eps in (0.,*study.EPS):
            def rhs(t,state):
                x,dx,y,dy,k,area = state
                dk = (1-eps)*math.cos(x)*i1e(k)/i0e(k)-.4*k
                return dx,-2*(k/k5)*math.sin(x),dy,-2*math.sin(y),dk,math.log(k/k5)

            def optical(t,state):
                return state[0]

            def vertical(t,state):
                return state[2]

            optical.direction = vertical.direction = 1
            sol = solve_ivp(rhs,(0.,32.),[0.,amp,0.,amp,k5,0.],method='DOP853',
                            max_step=.08,rtol=2e-12,atol=1e-15,events=(optical,vertical))
            assert sol.success and all(len(v) >= 8 for v in sol.t_events)
            rows.append(dict(amp=amp,eps=eps,optical=sol.t_events[0].tolist(),
                             vertical=sol.t_events[1].tolist(),area=sol.y_events[0][7,5],
                             K_final=sol.y[4,-1]))
    return rows


def clock_summary(rows,source):
    estimates = []
    for r in rows:
        if not r['eps']:
            continue
        ref = next(v for v in rows if v['amp']==r['amp'] and v['eps']==0)
        k = next(v['K'][0] for v in source['rows'] if v['arm']=='homogeneous'
                 and v['eps']==r['eps'] and v['t']==32)
        du = r['area']/r['optical'][7] - ref['area']/ref['optical'][7]
        estimates.append(dict(amp=r['amp'],eps=r['eps'],
            optical=math.log(ref['optical'][7]/r['optical'][7])/du,
            vertical=math.log(ref['vertical'][7]/r['vertical'][7])/du,
            backreaction=abs(r['K_final']/k-1)))
    return estimates


def spatial(source):
    """Endpoint residual on a 64-plane ring, using the z-projected diamond stencil."""
    rows = []
    for r in source['rows']:
        u = np.log(np.asarray(r['K'])/source['K5'])
        linear,finite = np.zeros_like(u),np.zeros_like(u)
        for j,weight in ((1,.5),(-1,.5),(2,.125),(-2,.125)):
            z = (np.roll(u,j)-u)/2
            linear += weight*z
            finite += weight*np.expm1(z)
        rows.append(dict(arm=r['arm'],eps=r['eps'],t=r['t'],
                         tangent=linear.tolist(),finite=finite.tolist()))
    return rows


def spatial_summary(rows,source):
    z = np.array(source['phases'])
    basis = dict(uniform=np.ones_like(z),matched=2*np.cos(z),
                 opposite=2*np.roll(np.cos(z),32),quadrature=2*np.sin(z))
    q = 2*math.pi/len(z)
    lam = 1-math.cos(q)+.25*(1-math.cos(2*q))
    out = []
    for r in rows:
        readings = {key:{name:float(np.mean(v*np.array(r[key]))) for name,v in basis.items()}
                    for key in ('tangent','finite')}
        v = next(v for v in source['rows'] if
                 all(v[k]==r[k] for k in ('arm','eps','t')))
        uq = np.mean(basis['matched']*np.log(np.array(v['K'])/source['K5']))
        out.append(dict(arm=r['arm'],eps=r['eps'],t=r['t'],prediction=-lam*uq/2,**readings))
    return out
