"""One gate, a common hub and three competing contacts. All phases are in radians."""
import numpy as np
from scipy.special import i0e, i1e

from recombination_project import cm

TURN = 7*np.pi/12
FSCALE = np.log(i0e(2.2))+2.2+.65*np.sin(TURN)**2
TIMES = (0, 2, 12, 24, 48)
TOL = 1.e-9


def start(seed, nudge=True):
    s = np.zeros((len(seed), 13))
    s[:, 1] = .30 if nudge else 0.
    s[:, 5] = 2.2
    s[:, 6:10] = seed[:, None]
    s[:, 10:] = 2.2
    return s


def params(b, v, p):
    w = np.ones((len(b), 8))
    w[:, 1] = .8
    w[:, 2:5] = b
    w[:, 5:] = 4/3
    return w, v, p


def flow(s, par, mask):
    w, v, p = par
    x, y, z, k = s[:, 0], s[:, 1], s[:, 2:5], s[:, 5:]
    t = np.cos(x)
    g = np.minimum(t, 0)**2
    gap = y[:, None]-z
    sy, sz = np.sin(y), np.sin(z)
    c = np.column_stack((np.maximum(t, 0)**2, g*sy, g[:, None]*mask*sz, np.cos(gap)))
    scaled = i0e(k)
    amp = w*(np.log(scaled)+k)
    f = (amp*c - w*k**2/6).sum(axis=1) - .65*np.sin(x)**2 - (p*(1-np.cos(z))).sum(axis=1)
    drive = amp[:, 2:5]*mask
    turn = amp[:, 1]*sy+(drive*sz).sum(axis=1)
    pull = amp[:, 5:]*np.sin(gap)
    dx = -np.sin(2*x)*(.65+np.where(t > 0, amp[:, 0], turn))
    dy = g*amp[:, 1]*np.cos(y) - pull.sum(axis=1)
    dz = v*(g[:, None]*drive*np.cos(z) + pull - p*sz)
    dk = .5*(c*i1e(k)/scaled - k/3)
    return np.column_stack((dx, dy, dz, dk)), f


def evolve(s, par, mask, ticks, samples, frozen=False):
    saved = []
    previous = None
    smallest = np.inf
    for step in range(samples[-1]+1):
        rate, f = flow(s, par, mask)
        if previous is not None:
            smallest = min(smallest, float((f-previous).min()))
        if step in samples:
            saved.append(np.column_stack((s, f)))
        if step == samples[-1]:
            break
        if frozen:
            rate[:, 5:] = 0.
        s = s+rate/ticks
        previous = f
    path = np.stack(saved, axis=1)
    if not np.isfinite(path).all() or path[:, :, 5:13].min() <= 0 or smallest < -1.e-9:
        raise ValueError(("state domain or unforced ascent", smallest))
    return path, smallest


def probe(seed, par, nudge=True):
    return evolve(start(seed, nudge), par, 0., 40, tuple(range(81)))


def branches(s, par, ticks, full=False, frozen=False):
    # Physical order per setting is stay, engage left, middle, right.
    n = len(s)
    batch = np.repeat(s, 4, axis=0)
    action = np.tile(np.arange(4), n)
    batch[action > 0, 0] = TURN
    mask = np.eye(4)[action, 1:]
    schedule = range(49) if full else TIMES
    path, low = evolve(batch, tuple(np.repeat(q, 4, axis=0) for q in par), mask, ticks,
                       tuple(t*ticks for t in schedule), frozen)
    return path.reshape(n, 4, len(schedule), 14), low


def capital(states, weights):
    """Whole structural graph including inactive candidate bonds."""
    edges = ([0, 1, 1, 1, 1, 2, 2, 2], [1, 2, 3, 4, 5, 3, 4, 5])
    shape = states.shape[:-1]
    out = np.empty((*shape, 6))
    for i, (group, w) in enumerate(zip(states, weights, strict=True)):
        for row, result in zip(group.reshape(-1, states.shape[-1]), out[i].reshape(-1, 6), strict=True):
            mat = np.zeros((6, 6))
            mat[edges] = row[5:13]*w
            mat += mat.T.copy()
            phases = np.r_[0., row[0], np.pi/2+row[1:5]]
            m = cm.compute_all_canon_metrics(phases, np.ones(6), mat, mat > 0)
            result[:] = m.C, m.I_phase, m.rho, m.K_bar, m.B_fb, m.NPD
    return out


def margins(c_end, c_prev, c0, f_end):
    """Lead above each hurdle, in fixed units. Keeping defines zero utility."""
    return np.stack(((c_end-c0[:, None])/c0[:, None],
                     (c_end-c_end[:, :1])/c0[:, None],
                     (c_end-c_prev)/c0[:, None],
                     (f_end-f_end[:, :1])/FSCALE), axis=-1)


def score(tests):
    result = np.min(tests, axis=-1)
    result[:, 0] = 0.
    return result


def pick(values):
    # Hold wins ties at zero. Ties between positive partners go to the first.
    return np.argmax(values >= values.max(axis=1, keepdims=True)-TOL, axis=1)


def summary(path, par, c0):
    cap = capital(path, par[0])
    c, f = cap[..., 0], path[..., 13]
    tests = margins(c[:, :, 4], c[:, :, 3], c0, f[:, :, 4])
    early = margins(c[:, :, 3], c[:, :, 2], c0, f[:, :, 3])
    trend = margins(3*c[:, :, 3]-2*c[:, :, 2], c[:, :, 3], c0, 3*f[:, :, 3]-2*f[:, :, 2])
    return dict(capital=cap, tests=tests, values=score(tests), short=score(early),
                trend=score(trend), force=(f[:, :, 4]-f[:, :1, 4])/FSCALE)
