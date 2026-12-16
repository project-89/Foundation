"""Extend the sealed short-horizon model to test absolute capital recovery."""
import numpy as np
from scipy.special import i0, i1

from recombination_project import SAMPLES, TIE, composite, identify, project

TIMES = (0, 2, 12, 24, 48)
MODES = ("living", "rounded", "fixed", "swap", "blind")


def extend(last, b, pin, speed, release, frozen):
    """At 24 the unloaded latch is within 2e-13 of its limiting angle."""
    y, z = last[:, 1:3].T
    k = last[:, 3:7]
    x = np.full_like(b, np.pi if release else 0.)
    one = np.ones_like(b)
    w = np.column_stack((one, .75*b, .25*b, 4*one))
    for step in range(241):
        lam = w*np.log(i0(k))
        c = np.column_stack((one*(not release), release*np.sin(y), release*np.sin(z),
                             1 - .5*(y-z)**2))
        if step == 240:
            f = (lam*c - w*k*k/6).sum(axis=1) - pin*(1-np.cos(z))
            break
        brace = lam[:, 3]*(y-z)
        dy = release*lam[:, 1]*np.cos(y) - brace
        dz = speed*(release*lam[:, 2]*np.cos(z) + brace - pin*np.sin(z))
        y, z = y + .1*dy, z + .1*dz
        if not frozen:
            k = k + .05*(c*i1(k)/i0(k) - k/3)
    return np.column_stack((x, y, z, k, f))


def evaluate(hold, release, b):
    """Inputs sampled at TIMES. Hold at t=0 is the common pre-action state."""
    ch, cr = (np.stack([composite(q[:, j], b) for j in range(len(TIMES))], axis=1)
              for q in (hold, release))
    if not (np.isfinite([ch, cr]).all() and np.isfinite([hold, release]).all()
            and min(q[:, :, 3:7].min() for q in (hold, release)) > 0):
        raise ValueError("state domain")
    return dict(hold=ch, release=cr, gain=release[:, :, 7]-hold[:, :, 7])


def choices(metrics):
    h, r = (np.asarray(metrics[key])[:, :, 0] for key in ("hold", "release"))
    f = np.asarray(metrics["gain"])
    dip = r[:, 1] < h[:, 0]-TIE

    def decision(gain, stay, new, earlier):
        return dip & (gain > TIE) & (new > np.maximum.reduce([h[:, 0], stay, earlier])+TIE)

    def line(values):
        return values[:, 3] + 2*(values[:, 3]-values[:, 2])

    return dict(joint=decision(f[:, 4], h[:, 4], r[:, 4], r[:, 3]),
                absolute=r[:, 4] > h[:, 0]+TIE,
                mechanical=f[:, 4] > TIE,
                early=decision(f[:, 3], h[:, 3], r[:, 3], r[:, 2]),
                early_force=f[:, 3] > TIE,
                trend=decision(line(f), line(h), line(r), r[:, 3]))


def forecast(rows, mode):
    if mode not in MODES or not all(set(r) == {"b", "seed", "readings"} for r in rows):
        raise ValueError("information boundary")
    b, seed = (np.array([r[key] for r in rows]) for key in ("b", "seed"))
    trace = np.array([r["readings"] for r in rows])
    if mode == "blind":
        pin, speed = np.full_like(b, .12), np.full_like(b, .2)
    else:
        pin, speed = identify(np.round(trace, 6) if mode == "rounded" else trace)
    states = []
    for release in (False, True):
        frozen = mode == "fixed"
        short = project(b, seed, pin, speed, "fixed" if frozen else "living", release)
        late = extend(short[:, -1], b, pin, speed, release, frozen)
        states.append(np.stack([short[:, SAMPLES.index(t)] for t in TIMES[:-1]] + [late], axis=1))
    metric = evaluate(*states, b)
    return dict(states=states, metric=metric, choice=choices(metric), speed=speed, pin=pin)
