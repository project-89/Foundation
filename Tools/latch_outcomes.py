"""Observer only. This file never feeds a signal into the autonomous run."""
import numpy as np

from free_latch import contacts, geometry, step
from partner_physics import FSCALE, capital, margins, params, score

EPS = 1.e-9


def snapshot(packet, t):
    return np.asarray(packet["states"])[:, packet["times"].index(t)]


def evaluate(states, par):
    """C uses the same six phases and all eight structural edges as partner-choice."""
    b, v, p = par
    w = params(np.repeat(b[:, None], 3, axis=1), v, p)[0]
    d = states[..., :3]
    h = geometry(d.reshape(-1, 3))[1].reshape(d.shape[:-1])
    canonical = np.concatenate((np.pi*h[..., None], states[..., 3:4], states[..., 5:]), axis=-1)
    cap = capital(canonical, w)
    shape = (-1,)+(1,)*(h.ndim-1)+(3,)
    y, z, k = states[..., 3:4], states[..., 5:8], states[..., 8:]
    gates = .04*(1-h[..., None])+np.clip((d-.50)/.40, 0, 1)**2*(3-2*np.clip((d-.50)/.40, 0, 1))
    align = np.concatenate(((1-h)[..., None], h[..., None]*np.sin(y), gates*np.sin(z), np.cos(y-z)), axis=-1)
    weights = w.reshape((-1,)+(1,)*(h.ndim-1)+(8,))
    f = ((align*np.log(np.i0(k))-k*k/6)*weights).sum(axis=-1)
    # Mechanical diagnostic only. Active Rayleigh drive and latch need not ascend F.
    f -= .65*np.sin(np.pi*h)**2+(p.reshape(shape)*(1-np.cos(z))).sum(axis=-1)
    return cap, f


def forks(s, par, t, ticks):
    """Only the orientation is clamped. Every other coordinate and living link continues."""
    n = len(s)
    state = np.repeat(s, 4, axis=0)
    axes = np.vstack([np.zeros(3), 1.5*np.eye(3)-.5])
    state[:, :3] = np.tile(axes, (n, 1))
    panel = tuple(np.repeat(q, 4, axis=0) for q in par)
    saved = [state.reshape(n, 4, 16)]
    for j in range(int(t*ticks), 48*ticks):
        state = step(state, panel, 1./ticks, clamp=True)
        if j+1 in (24*ticks, 48*ticks):
            saved.append(state.reshape(n, 4, 16))
    return np.stack(saved, axis=2)


def targets(paths, par, c0):
    cap, f = evaluate(paths, par)
    c = cap[..., 0]
    s = score(margins(c[:, :, 2], c[:, :, 1], c0, f[:, :, 2]))
    return dict(C=c, F=f, value=s)


def live_readings(packet, par, t):
    """No fit. Read the local orientation and compare simple causal summaries."""
    i = packet["times"].index(t)
    data = np.asarray(packet["states"])[:, :i+1]
    stream = np.stack([contacts(row, par[0])[6] for row in data.transpose(1, 0, 2)], axis=1)
    drive = stream-stream.mean(axis=2, keepdims=True)
    dt = 1./packet["ticks"]
    lag = np.arange(i, -1, -1)*dt
    return dict(latch=data[:, -1, :3], signal=drive[:, -1], motion=data[:, -1, 5:8],
                strength=data[:, -1, 10:13], mean=drive.mean(axis=1),
                leaky=(drive*np.exp(-lag)[None, :, None]).sum(axis=1)*dt,
                linear=(drive*np.exp(lag)[None, :, None]).sum(axis=1)*dt,
                speed=par[1], soft=-par[2])


def ordering(x, end, chosen):
    """Per-pair C ordering. An unresolved read earns half credit."""
    i, j = np.triu_indices(3, 1)
    diff, result = x[:, i]-x[:, j], end[:, i]-end[:, j]
    other = (chosen[:, None] > 0) & (chosen[:, None] != i+1) & (chosen[:, None] != j+1)
    eligible = abs(result) > EPS
    hit = np.where(abs(diff) <= EPS, .5, (diff*result > 0).astype(float))
    def stats(mask):
        use = eligible & mask
        return dict(count=int(use.sum()), credit=float(hit[use].sum()),
                    ties=int(sum((abs(diff[use]) <= EPS))), accuracy=float(hit[use].sum()/max(1, use.sum())))
    return dict(all_pairs=stats(np.ones_like(other)), unchosen=stats(other))


def judge_action(a, t):
    a = np.asarray(a)
    best = t.max(axis=1)
    obtained = t[np.arange(len(a)), a]
    positive = best > EPS
    return dict(best=int(sum(best-obtained <= EPS)), opened=int(sum(a > 0)),
                best_when_possible=int(sum(positive & (best-obtained <= EPS))),
                harmful=int(sum(obtained < -EPS)), helpful=int(sum(obtained > EPS)),
                regret=float((best-obtained).mean()))
