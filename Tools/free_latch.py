"""Autonomous six-site mechanism. No horizon, target score or alternative solver in field()."""
import numpy as np
from scipy.special import i0e, i1e


def smooth(x):
    u = np.clip((x-.50)/.40, 0., 1.)
    return u*u*(3.-2.*u)


def initial(seed, warm=True):
    s = np.zeros((len(seed), 16))
    s[:, 4] = .60 if warm else 0.
    s[:, 8] = 2.2
    s[:, 9:13] = seed[:, None]
    s[:, 13:] = 2.2
    return s


def geometry(d):
    r2 = (2./3.)*np.sum(d*d, axis=1, keepdims=True)
    h = smooth(np.sqrt(r2))
    return r2, h, .04*(1.-h)+smooth(d)


def contacts(s, b):
    d, y, z = s[:, :3], s[:, 3:4], s[:, 5:8]
    r2, h, g = geometry(d)
    k = s[:, 8:]
    scaled = i0e(k)
    log = np.log(scaled)+k
    link = b[:, None]*log[:, 2:5]
    drive = link*np.sin(z)
    brace = (4./3.)*log[:, 5:]*np.sin(y-z)
    return r2, h, g, scaled, log, link, drive, brace


def reroute(signal, mode):
    """Change only the contact currents reaching the motor, never the mechanics."""
    if mode == "intact":
        return signal
    if mode == "off":
        return np.zeros_like(signal)
    name, index = mode
    i, j = index, (index+1) % 3
    shifted = signal.copy()
    if name == "swap":
        shifted[:, [i, j]] = signal[:, [j, i]]
    elif name in ("silence", "sham"):
        change = .5*(signal[:, j]+signal[:, (i+2) % 3])-signal[:, i]
        if name == "silence":
            shifted[:, i] += change
        else:
            shifted += change[:, None]/np.sqrt(3.)
    else:
        raise ValueError(mode)
    return shifted


def field(s, par, mode="intact", freeze=False, clamp=False):
    """d is one planar displacement expressed on three axes 120 degrees apart."""
    b, v, p = par
    d, y, w, z, k = s[:, :3], s[:, 3:4], s[:, 4:5], s[:, 5:8], s[:, 8:]
    r2, h, g, scaled, log, link, signal, brace = contacts(s, b)
    signal = reroute(signal, mode)
    motor = (1.-2.4*r2)*d+1.4*(2.*d*d-r2)+.60*(1.-h)*signal
    out = np.empty_like(s)
    out[:, :3] = 0. if clamp else motor-motor.mean(axis=1, keepdims=True)
    out[:, 3:4] = w
    out[:, 4:5] = .8*h*log[:, 1:2]*np.cos(y)-brace.sum(axis=1, keepdims=True)+(.25-2*w*w)*w
    out[:, 5:8] = v*(g*link*np.cos(z)+brace-p*np.sin(z))
    c = np.column_stack((1.-h, h*np.sin(y), g*np.sin(z), np.cos(y-z)))
    out[:, 8:] = 0. if freeze else .5*(c*i1e(k)/scaled-k/3.)
    return out


def step(s, par, dt, mode="intact", freeze=False, clamp=False):
    m = s+.5*dt*field(s, par, mode, freeze, clamp)
    return s+dt*field(m, par, mode, freeze, clamp)


def observe(s, par):
    """Local drive, sampled independently of the motor update."""
    return contacts(s, par[0])[6]


def trajectory(seed, par, ticks=20, mode="intact", freeze=False, warm=True, stop=48):
    # The pulse is a laboratory intervention. Untreated motion uses only the current state.
    s = initial(seed, warm)
    n = len(s)
    event = np.full(n, -1)
    choice = np.zeros(n, int)
    changes = np.zeros(n, bool)
    first_touch = np.full(n, -1)
    # Passive recorders run to the last frame before physical opening begins.
    # None is read by the field. Each integrates the same centered incoming drive.
    last = np.zeros((len(s), 3))
    leaky, linear, total = last.copy(), last.copy(), last.copy()
    largest = 0.
    min_k = np.inf
    history, samples = [], []
    for t in range(ticks*stop+1):
        if t <= 2*ticks or t % ticks == 0:
            samples.append(t/ticks)
            history.append(s)
        radius = np.sqrt((2./3.)*(s[:, :3]**2).sum(axis=1))
        largest = max(largest, float(radius.max()))
        min_k = min(min_k, float(s[:, 8:].min()))
        first_touch[(first_touch < 0) & (radius > .50)] = t
        if np.any(first_touch < 0):
            use = first_touch < 0
            measured = observe(s, par)
            last[use] = (measured-measured.mean(axis=1, keepdims=True))[use]
            total[use] += last[use]/ticks
            leaky[use] = np.exp(-1./ticks)*leaky[use]+last[use]/ticks
            linear[use] = np.exp(1./ticks)*linear[use]+last[use]/ticks
        crossed = s[:, :3].max(axis=1) >= .90
        index = s[:, :3].argmax(axis=1)+1
        first = (event < 0) & crossed
        event[first] = t
        choice[first] = index[first]
        changes |= (event >= 0) & ((choice != index) | ~crossed)
        if t == ticks*stop:
            break
        pulse = mode if mode == "off" or ticks//2 <= t < 3*ticks//2 else "intact"
        s = step(s, par, 1./ticks, pulse, freeze)
    states = np.stack(history, axis=1)
    if not (min_k > 0 and np.isfinite(states).all() and largest <= 1.0001 and
            np.max(abs(states[:, :, :3].sum(axis=2))) < 1e-10):
        raise ValueError(("trajectory domain", largest, min_k))
    return dict(times=samples, states=states, event=event, choice=choice, changes=changes,
                controls=dict(last=last, leaky=leaky, linear=linear, total=total),
                touch=first_touch, largest=largest, min_k=min_k, ticks=ticks)
