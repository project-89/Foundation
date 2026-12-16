"""Matched release experiments. Plant state and support parameters stay out of the predictor."""
from itertools import product

import numpy as np
from scipy.special import i0e, i1e

DT = .025
TAU = 24
ANGLE = 7*np.pi/12
HEIGHT = .65


def grid():
    # Swap only a remote mobility. Every other property is equal within pair.
    rows = []
    for b, seed, pin, rates in product((1.5, 2.25, 3.), (.8, 1.4, 2.),
                                      (.03, .12, .36), ((.01, 1.), (.04, .4))):
        pair = len(rows)//2
        for speed in rates:
            rows.append(dict(b=b, seed=seed, pin=pin, speed=speed, pair=pair))
    return [rows[i] for i in np.random.default_rng(14219).permutation(len(rows))]


def start(worlds, release=False):
    params = lambda name: np.array([w[name] for w in worlds])
    b, seed = params("b"), params("seed")
    state = np.zeros((len(worlds),7))
    state[:,0] = ANGLE if release else 0.
    state[:,3] = state[:,6] = 2.2
    state[:,4:6] = seed[:,None]
    return state, (b, params("pin"), params("speed"))


def derivative(state, params):
    """Simultaneous spatial ascent and alignment-dependent CLR (Module 99)."""
    b, p, v = params
    x,y,z = state[:,:3].T
    k = state[:,3:]
    logs = np.log(i0e(k)) + k
    old, main, side, support = logs.T
    u = np.cos(x)
    a, g = np.maximum(u,0)**2, np.minimum(u,0)**2
    sy, sz = np.sin(y), np.sin(z)
    c = np.stack([a,g*sy,g*sz,np.cos(y-z)],axis=1)
    w = np.stack([np.ones_like(b),.75*b,.25*b,np.full_like(b,4.)],axis=1)
    strain = HEIGHT*np.sin(x)**2 + 2*p*np.sin(z/2)**2
    capital = (w*(c*logs - k*k/6)).sum(axis=1) - strain
    rate = np.empty_like(state)
    attraction = b*(.75*main*sy + .25*side*sz)
    # On either active half, d(cos²x)/dx = -sin(2x).
    rate[:,0] = -np.sin(2*x)*(HEIGHT + np.where(u>0,old,attraction))
    tension = 4*support*np.sin(y-z)
    rate[:,1] = .75*b*g*main*np.cos(y) - tension
    rate[:,2] = v*(.25*b*g*side*np.cos(z) + tension - p*sz)
    rate[:,3:] = .5*(c*i1e(k)/i0e(k)-k/3)
    return rate, capital


def observations(worlds):
    # A short, independent calibration on the still latched arrangement.
    state,params = start(worlds)
    state[:,1] = .2
    readings = [state[:,1]]
    for _ in range(3):
        state = state + DT*derivative(state,params)[0]
        readings.append(state[:,1])
    return [dict(b=w["b"],seed=w["seed"],readings=list(trace))
            for w,trace in zip(worlds,zip(*readings,strict=True),strict=True)]


def execute(worlds, release):
    state,params = start(worlds,release)
    steps = round(1/DT)
    paths = []
    smallest = np.inf
    kmin = np.inf
    for n in range(2*TAU*steps+1):
        rate, capital = derivative(state,params)
        if n:
            smallest = min(smallest,float(np.min(capital-prev)))
        kmin = min(kmin,float(state[:,3:].min()))
        if n%steps==0:
            paths.append(np.column_stack((state,capital)))
        prev = capital
        if n<2*TAU*steps:
            state = state + DT*rate
    if not (smallest>=-1.e-10 and kmin>0 and np.isfinite(paths).all()):
        raise ValueError("unforced ascent or domain")
    return np.stack(paths,axis=1),dict(min_increment=smallest,min_k=kmin)
