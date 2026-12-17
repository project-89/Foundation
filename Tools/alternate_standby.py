"""Adaptive replay of a funded swivel, using stored energy for the three tip bonds."""
import numpy as np
from scipy.integrate import solve_ivp

from alternate_swivel import _rates


def integrate(start, b, v, p, power, ticks=40, on=0, off=16, stop=48):
    """Return mechanical states at 16, 24 and stop as an (n, 3, 19) array.

    The step count argument is for compatibility only. Each interval has
    constant external power, so no adaptive step straddles a funding change.
    """
    if not (0 <= on <= off <= stop and stop > 24):
        raise ValueError("invalid funding window or observation times")
    q = np.array(start, dtype=float, copy=True).T
    b = np.asarray(b, dtype=float).reshape(-1)
    v, p, power = (np.asarray(x, dtype=float).T for x in (v, p, power))
    tips = slice(10, 13)
    q[tips] = b * q[tips]**2 / 6

    def mechanical(y):
        state = y.reshape(q.shape).copy()
        state[tips] = np.sqrt(6 * state[tips] / b)
        return state

    def rhs(t, y):
        state = mechanical(y)
        rate = _rates(state, b, v, p, "memory")
        # The natural flow changes E = b K²/6 at b K K'/3.
        rate[tips] = b * state[tips] * rate[tips] / 3 + supply
        return rate.ravel()

    frames = []
    y = q.ravel()
    edges = sorted({0, on, off, 16, 24, stop})
    for left, right in zip(edges, edges[1:]):
        supply = power if on <= left < off else 0.
        solution = solve_ivp(rhs, (left, right), y, t_eval=[right], method="DOP853",
                             rtol=2e-10, atol=1e-12, max_step=.1)
        if not solution.success:
            raise RuntimeError(solution.message)
        y = solution.y[:, -1]
        if right in (16, 24, stop):
            frames.append(mechanical(y).T)
    return np.stack(frames, axis=1)
