"""Independent simultaneous Euler replay of the shared probe and four continuations."""
import numpy as np
from scipy.special import i0, i1


def _field(state, weights, speed, pin, selected):
    """Coordinate first, then action and world. All torques use the same old state."""
    x, y = state[:2]
    z, k = state[2:5], state[5:]
    sx, cx = np.sin(x), np.cos(x)
    plus, minus = np.maximum(cx, 0.), np.minimum(cx, 0.)
    sy, sz = np.sin(y), np.sin(z)
    gap = y - z
    alignment = np.empty_like(k)
    alignment[0] = plus**2
    alignment[1] = minus**2 * sy
    alignment[2:5] = minus**2 * selected * sz
    alignment[5:] = np.cos(gap)

    partition = i0(k)
    strength = weights * np.log(partition)
    value = sum(alignment * strength - weights * k**2 / 6)
    value -= .65 * sx**2 + (pin * (1 - np.cos(z))).sum(axis=0)

    active = selected * strength[2:5]
    torque = strength[5:] * np.sin(gap)
    latch = strength[1] * sy + (active * sz).sum(axis=0)
    rate = np.empty_like(state)
    rate[0] = -2 * sx * (plus * strength[0] + minus * latch + .65 * cx)
    rate[1] = minus**2 * strength[1] * np.cos(y) - torque.sum(axis=0)
    rate[2:5] = speed * (minus**2 * active * np.cos(z) + torque - pin * sz)
    rate[5:] = .5 * (alignment * i1(k) / partition - k / 3)
    return rate, value


def integrate(b, seed, v, p, ticks=40, probe=True):
    """Return full held trace and integer-time paths in hold, tip 0, tip 1, tip 2 order.

    The last axis contains x, y, three z, old K, hub K, three tip K, three
    brace K and F. Both arrays include their own time zero after intervention.
    """
    n = len(seed)
    weights = np.empty((8, 1, n))
    weights[0], weights[1], weights[5:] = 1., .8, 4/3
    weights[2:5, 0] = np.asarray(b).T
    speed, pin = (np.asarray(a).T[:, None, :] for a in (v, p))
    masks = np.eye(3, 4, k=1)[:, :, None]

    def record(start, duration, stride):
        state = start
        count = state.shape[1]
        out = np.empty((n, count, duration*ticks//stride+1, 14))
        for step in range(duration*ticks+1):
            rate, value = _field(state, weights, speed, pin, masks[:, :count])
            if step % stride == 0:
                out[:, :, step//stride, :13] = state.transpose(2, 1, 0)
                out[:, :, step//stride, 13] = value.T
            if step != duration*ticks:
                state = state + rate/ticks
        return state, out

    initial = np.zeros((13, 1, n))
    initial[1] = .30 if probe else 0.
    initial[5] = initial[10:] = 2.2
    initial[6:10] = seed
    terminal, history = record(initial, 2, 1)
    branches = np.repeat(terminal, 4, axis=1)
    branches[0, 1:] = 7*np.pi/12
    _, paths = record(branches, 48, ticks)
    return history[:, 0], paths
