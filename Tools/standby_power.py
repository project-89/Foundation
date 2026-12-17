"""Supply bounded power to contact strengths while the living swivel keeps moving."""
import numpy as np

from reversible_swivel import advance, seat, SAMPLES

FRACTIONS = (1/64, 1/16, 1/4, 1.)
PRIMARY = 1/4
WINDOW = 16
POLICIES = ("rivals", "incumbent", "uniform", "late", "one_plus", "one_minus")
BASES = ("passive", "stay", "delayed_motion", "frozen")
FINER = ("passive", "stay", "delayed_motion", "rivals", "incumbent", "uniform",
         "late", "one_plus", "one_minus", "instant")
OBS = (16, 24, 48)


def name(policy, fraction):
    return policy if fraction is None else f"{policy}_{round(64*fraction):02d}"


def arms(fine=False):
    if fine:
        return [(k, None if k in BASES else PRIMARY) for k in FINER]
    return ([(k, None) for k in BASES] +
            [(k, f) for f in FRACTIONS for k in POLICIES] + [("instant", PRIMARY)])


def allocate(start, b, policy, fraction):
    """Read the first seat and bond strengths only, before any subsequent response."""
    first = seat(start[:, :3])-1
    if np.any(first < 0):
        raise ValueError("allocation before first contact")
    current = np.eye(3)[first]
    entry = b[:, None]*start[:, 10:13]**2/6
    if policy in BASES:
        return np.zeros_like(entry)
    rivals = (1-current)*entry*fraction/3
    pool = rivals.sum(axis=1, keepdims=True)
    if policy in ("rivals", "late", "instant"):
        return rivals
    if policy == "incumbent":
        return current*pool
    if policy == "uniform":
        return np.ones_like(entry)*pool/3
    if policy in ("one_plus", "one_minus"):
        return np.roll(current, 1 if policy == "one_plus" else -1, axis=1)*pool
    raise ValueError(policy)


def inject(s, delta_square):
    # half a step in the supply-only flow. Added K² is 6 P (dt/2) / b.
    s[:, 10:13] = np.sqrt(s[:, 10:13]**2+delta_square)


def run_arm(start, par, policy, fraction, ticks):
    power = allocate(start, par[0], policy, fraction)
    on = 8 if policy == "late" else 0
    half = 3*power/(ticks*par[0][:, None])
    s = start.copy()
    status = seat(s[:, :3])
    frames, events = [s.copy()], []
    saves = {round(t*ticks) for t in SAMPLES}
    active_steps = 0
    for step in range(48*ticks):
        supplied = policy not in BASES and on*ticks <= step < (on+WINDOW)*ticks
        if policy == "stay" or policy == "delayed_motion" and step < WINDOW*ticks:
            mode = "fixed"
        else:
            mode = policy if policy in ("instant", "frozen") else "memory"
        if supplied:
            inject(s, half)
            active_steps += 1
        s = advance(s, par, mode, 1/ticks)
        if supplied:
            inject(s, half)
        nxt = seat(s[:, :3])
        events.extend((step+1, i, nxt[i]) for i in np.flatnonzero(status != nxt))
        status = nxt
        if step+1 in saves:
            frames.append(s.copy())
    states = np.stack(frames, axis=1)
    radius = np.sqrt((2/3)*(states[:, :, :3]**2).sum(axis=2))
    if (not np.isfinite(states).all() or (states[:, :, 8:16] <= 0).any()
            or radius.min() < .90-1e-8 or radius.max() >= 1.001):
        raise ValueError(("state domain", policy, fraction))
    return dict(states=states, ticks=ticks, events=events, power=power, on=on,
                spent=power.sum(axis=1)*(active_steps/ticks))
