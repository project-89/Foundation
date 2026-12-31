"""Partial living susceptibility of one spatial plaquette term at zero momentum."""
from itertools import combinations_with_replacement
from math import factorial
import numpy as np
from scipy.integrate import simpson

from slab_clr import filter_gain, wall_tangent
from slab_spectrum import branches

CHANNELS = ('mean', 'difference')


def pair_lines(L, lam, u, sign):
    """Sum ordered pairs. Compress only permutation, reflection and glide orbits."""
    orbits = {}
    for k in combinations_with_replacement(range(L), 3):
        if k[0] == k[2]:
            continue
        count = factorial(3)
        for j in set(k):
            count //= factorial(k.count(j))
        key = min(tuple(sorted((s*a+b) % L for a in k))
                  for s in (-1, 1) for b in (0, L//2))
        orbits[key] = orbits.get(key, 0) + count
    assert sum(orbits.values()) == L**3-L
    f = np.exp((2j*np.pi/L)*np.array(list(orbits))).sum(axis=1)
    energy, w = branches(f, lam, u[0]**2)
    omega = energy[:, :, None] + energy[:, None, :]
    weights = w[:, :, None]*w[:, None, :]*np.array(list(orbits.values()))[:, None, None]/L**3
    parity = np.tile(sign, 2)
    product = np.outer(parity, parity)
    return [(omega[:, product == s].ravel(), weights[:, product == s].ravel()) for s in (1, -1)]


def time_trace(omega, sine, eta, tangent):
    t = np.linspace(0, 24, 193)
    d = [float(sine @ filter_gain(omega, x, eta, tangent)) for x in t]
    # Check at t=4 by convolving the drive history in time instead of mode by mode.
    grid = np.linspace(0, 4, 513)
    pulse = np.array([sine @ np.sin(omega*x) for x in grid])
    decay = np.exp(-eta*tangent['g']*(4-grid))
    reference = eta*tangent['w']*tangent['R']*simpson(decay*pulse, x=grid)
    return dict(eta=eta, delta_K=d, convolution_at_4=reference)


def drive(profile, raw):
    tangent = wall_tangent(profile)
    primary = profile['N5'] == 9 and profile['init_mode'] == 'cold'
    L = 8 if primary else 4
    lam = np.array(raw['eigenvalues'])
    lam[0] = 0.
    pairs = pair_lines(L, lam, np.array(raw['basis']), np.array(raw['parity']))
    # A common source convention per slab, in units of reduced equal-time variance.
    norm = sum(weights.sum() for _, weights in pairs)
    t = np.linspace(0, 24, 193)
    result = dict(tangent=tangent, L=L, times=t.tolist(), scale=norm)
    for i, (omega, weights) in enumerate(pairs):
        sine = 2*weights/norm
        delta_p = np.array([sine @ np.sin(omega*x) for x in t])
        # Mirror projection acts on both wall signals before their CLR update.
        left, right = delta_p, (-1)**i * delta_p
        projected = (left+right)/2
        traces = [time_trace(omega, sine, eta, tangent)
                  for eta in ((.5, 1., 2.) if primary else (1.,))]
        frozen = time_trace(omega, sine, 0., tangent)
        result[CHANNELS[i]] = dict(c0=weights.sum(), delta_P=delta_p.tolist(),
                                   mirrored=projected.tolist(), traces=traces, frozen=frozen)
    return result
