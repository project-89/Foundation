"""Local spring reaction and a reversible angular degree of freedom after first contact."""
import numpy as np

from free_latch import field, initial

ARMS = ("memory", "instant", "none", "fixed", "erase", "pulse", "swap", "rotate", "sham", "frozen", "restore")
CORE = ("memory", "instant", "none")
SAMPLES = (0., .25, .5, 1., 2., 4., 8., 12., 16., 20., 24., 28., 32., 36., 40., 44., 46., 48.)


def measure(s, par):
    # Read the reaction torque on each local spring, projected on its deflection.
    angle = np.sin(s[:, 5:8])
    reaction = par[2]*angle
    return angle, reaction*angle


def motor(d, angle, memory):
    # No world parameters, forecasts or target scores enter this motor.
    r = np.sqrt(2./3.*np.sum(d*d, axis=1, keepdims=True))
    j = (d[:, [2, 0, 1]]-d[:, [1, 2, 0]])/(np.sqrt(3.)*r)
    a = -j[:, :1]
    torque = (j*(angle-2*memory)).sum(axis=1, keepdims=True)-(3*a-4*a**3)/3
    return (1-r)*d/r+r*torque*j


def rate(s, par, mode, wiring=None):
    before = mode == "approach"
    out = np.empty_like(s)
    out[:, :16] = field(s[:, :16], par, freeze=mode == "frozen", clamp=not before)
    angle, load = measure(s, par)
    m = s[:, 16:]
    out[:, 16:] = .5*(load-m)
    if before or mode == "fixed":
        return out
    if mode == "instant":
        read = load
    elif mode == "none":
        read = 0.
    elif mode in ("swap", "rotate", "sham"):
        permuted = np.take_along_axis(m, wiring, axis=1)
        if mode == "sham":
            # Equal raw perturbation norm at the same state, zero tangential drive.
            read = m+np.sqrt(((permuted-m)**2).mean(axis=1, keepdims=True))
        else:
            read = permuted
    elif mode in ("memory", "erase", "frozen"):
        read = m
    else:
        raise ValueError(mode)
    out[:, :3] = motor(s[:, :3], angle, read)
    return out


def advance(s, par, mode, dt, wiring=None):
    mid = s+(.5*dt)*rate(s, par, mode, wiring)
    return s+dt*rate(mid, par, mode, wiring)


def seat(d):
    return np.where(d.max(axis=1) >= .90, d.argmax(axis=1)+1, 0)


def approach(seed, par, ticks):
    """Stop each preparation at its own first entry, preserving the whole state."""
    s = np.column_stack((initial(seed), np.zeros((len(seed), 3))))
    entry = np.zeros(len(seed), int)
    log = [s.copy()]
    for step in range(1, 48*ticks+1):
        continuing = entry == 0
        s[continuing] = advance(s[continuing], tuple(x[continuing] for x in par),
                                  "approach", 1./ticks)
        entry[continuing & (seat(s[:, :3]) > 0)] = step
        log.append(s.copy())
        if np.all(entry):
            break
    if not np.all(entry) or not np.isfinite(log).all():
        raise ValueError("unseated preparation, retain as failure")
    return dict(entry=entry, prefix=np.stack(log, axis=1), ticks=ticks)


def swivel(start, par, mode, ticks, previous=None):
    """Follow every contact transition. The observer never writes back to the state."""
    s = start.copy()
    if mode == "erase":
        s[:, 16:] = 0.
    anchor = seat(s[:, :3])
    indices = np.arange(3)[None, :]
    if mode == "rotate":
        wiring = np.broadcast_to((indices+1) % 3, (len(s), 3))
    else:
        wiring = (2*(anchor[:, None]-1)-indices) % 3
    if mode == "pulse":
        s[:, 16:] = np.take_along_axis(s[:, 16:], wiring, axis=1)
    active = "memory" if mode in ("pulse", "restore") else mode
    prior = anchor
    events = []
    frames = [s.copy()]
    saves = {round(t*ticks) for t in SAMPLES}
    lo, hi = np.inf, 0.
    for step in range(1, ticks*48+1):
        if mode == "restore" and step == ticks*24+1:
            par = (par[0], par[1], previous)
        s = advance(s, par, active, 1./ticks, wiring)
        status = seat(s[:, :3])
        events.extend((step, i, status[i]) for i in np.flatnonzero(prior != status))
        prior = status
        radius = np.sqrt((2./3.)*(s[:, :3]**2).sum(axis=1))
        lo, hi = min(lo, float(radius.min())), max(hi, float(radius.max()))
        if step in saves:
            frames.append(s.copy())
    states = np.stack(frames, axis=1)
    if not (np.isfinite(states).all() and np.all(states[:, :, 8:16] > 0) and
            lo >= .90-1.e-8 and hi < 1.001 and abs(states[:, :, :3].sum(axis=2)).max() < 1e-9):
        raise ValueError((mode, lo, hi))
    return dict(states=states, ticks=ticks, events=events, radius=[lo, hi])
