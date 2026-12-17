"""Independent midpoint replay of the untreated latch or a clamped orientation."""
import numpy as np
from scipy.special import i0, i1


def _overlap(q):
    t = np.clip((q - .50) / .40, 0., 1.)
    return t*t*(3 - 2*t)


def _rates(state, b, v, p, clamp):
    # Coordinates first. Each column is one independent lattice.
    d, y, w, z, k = state[:3], state[3], state[4], state[5:8], state[8:]
    radius2 = (2/3)*np.sum(d*d, axis=0)
    h = _overlap(np.sqrt(radius2))
    g = .04*(1-h) + _overlap(d)
    gap = y-z
    sz = np.sin(z)
    alignment = np.empty_like(k)
    alignment[0] = 1-h
    alignment[1] = h*np.sin(y)
    alignment[2:5] = g*sz
    alignment[5:] = np.cos(gap)

    partition = i0(k)
    amplitude = np.log(partition)
    tip = b*amplitude[2:5]
    torque = (4/3)*amplitude[5:]*np.sin(gap)
    out = np.empty_like(state)
    if clamp:
        out[:3] = 0.
    else:
        signal = tip*sz
        drive = signal-signal.mean(axis=0)
        motion = (1-2.4*radius2)*d + 1.4*(2*d*d-radius2) + .60*(1-h)*drive
        out[:3] = motion-motion.mean(axis=0)
    out[3] = w
    out[4] = .8*h*amplitude[1]*np.cos(y) - torque.sum(axis=0) + (.25-2*w*w)*w
    out[5:8] = v*(tip*g*np.cos(z) + torque - p*sz)
    out[8:] = .5*(alignment*i1(k)/partition - k/3)
    return out


def integrate(s, b, v, p, steps, ticks=20, clamp=False):
    """Advance rows [d(3), y, w, z(3), Kold, Khub, Ktip(3), D(3)].

    Every step uses the same simultaneous midpoint for all coordinates and
    living bonds. A clamp holds only the three orientation components fixed.
    """
    state = np.array(s, dtype=float, copy=True).T
    b, v, p = (np.asarray(a, dtype=float).T for a in (b, v, p))
    dt = 1./ticks
    for _ in range(steps):
        mid = state + (.5*dt)*_rates(state, b, v, p, clamp)
        state += dt*_rates(mid, b, v, p, clamp)
    return state.T
