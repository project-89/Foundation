"""Independent midpoint replay following a first seating, with the hub engaged."""
import numpy as np
from scipy.special import i0, i1


def _rates(q, b, v, p, mode):
    # Component-major arrays. Each column represents a separate physical state.
    d, hub, speed, z = q[:3], q[3], q[4], q[5:8]
    k, memory = q[8:16], q[16:19]
    s = np.sin(z)
    load = p * s**2
    read = memory if mode == "memory" else load if mode == "instant" else 0.

    r = np.sqrt(2 * (d*d).sum(axis=0) / 3)
    tangent = np.array([d[2]-d[1], d[0]-d[2], d[1]-d[0]]) / (np.sqrt(3.) * r)
    sin_theta, cos_theta = -tangent[0], d[0] / r
    sin_three = sin_theta * (3*cos_theta**2 - sin_theta**2)
    omega = (tangent * (s - 2*read)).sum(axis=0) - sin_three/3

    u = np.clip(2.5 * (d - .5), 0., 1.)
    gate = 3*u**2 - 2*u**3
    partition = i0(k)
    gain = np.log(partition)
    brace = (4./3.) * gain[5:] * np.sin(hub-z)
    alignment = np.empty_like(k)
    alignment[0] = 0.
    alignment[1] = np.sin(hub)
    alignment[2:5] = gate * s
    alignment[5:] = np.cos(hub-z)

    result = np.empty_like(q)
    result[:3] = (1-r) * d/r + (r * omega) * tangent
    result[3] = speed
    result[4] = .8*gain[1]*np.cos(hub) + .25*speed - 2*speed**3 - brace.sum(axis=0)
    result[5:8] = v * (b*gain[2:5]*gate*np.cos(z) + brace - p*s)
    result[8:16] = .5 * (alignment*i1(k)/partition - k/3)
    result[16:19] = .5 * (load - memory)
    return result


def integrate(start, b, v, p, mode="memory", ticks=40, stop=48):
    """Advance n rows of 16 mechanical variables and three load traces."""
    if mode not in ("memory", "instant", "none"):
        raise ValueError(mode)
    steps = round(stop*ticks)
    if ticks <= 0 or stop < 0 or abs(steps - stop*ticks) > 1e-10:
        raise ValueError("duration must be a whole number of steps")
    q = np.array(start, dtype=float, copy=True).T
    b = np.asarray(b, dtype=float).reshape(-1)
    v, p = np.asarray(v).T, np.asarray(p).T
    dt = 1./ticks
    for _ in range(steps):
        mid = q + .5*dt*_rates(q, b, v, p, mode)
        q += dt*_rates(mid, b, v, p, mode)
    return q.T
