"""11.308: helpers of judge_edge.py. Curves of the stored alignment, their integrals, and resampled errors."""
import json
import os

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

XE = 1.5 / 1.3702        # K / T of the whole lattice at "the edge" (fraction 1.00): the fixed lattice of side 24
NB = 200                 # resamplings for the errors


def load(out, name):
    d = json.load(open(os.path.join(out, name + ".json")))
    r = d["rows"]
    return dict(x=np.array([q["x"] for q in r]), S=np.array([q["S"] for q in r]), Sse=np.array([q["S_se"] for q in r]),
                C=np.array([q["C"] for q in r]), Cse=np.array([q["C_se"] for q in r]), d=d)


def mean_of(jobs, key="S"):
    """The mean of several seeds of one job (same grid), with the error of the mean."""
    y = np.mean([j[key] for j in jobs], axis=0)
    se = np.sqrt(np.sum([j[key + "se"] ** 2 for j in jobs], axis=0)) / len(jobs)
    return jobs[0]["x"], y, se


def curve(x, y):
    """Spline through the origin (the alignment is odd in the scale, so its second derivative is 0 there)
    and its integral from 0."""
    sp = CubicSpline(np.concatenate([[0.0], x]), np.concatenate([[0.0], y]), bc_type=((2, 0.0), "not-a-knot"))
    return sp, sp.antiderivative()


def draws(x, y, se, rng, nb=NB):
    """The curve and nb resampled curves (each point moved by its own error): list of (spline, integral)."""
    return [curve(x, y)] + [curve(x, y + se * rng.standard_normal(len(y))) for _ in range(nb)]


def stat(vals):
    """value from the stored means, and the standard deviation of the resampled values"""
    v = np.asarray(vals, float)
    return float(v[0]), float(np.nanstd(v[1:]))


def root(fn, lo, hi):
    try:
        return brentq(fn, lo, hi) if fn(lo) * fn(hi) < 0 else float("nan")
    except ValueError:
        return float("nan")


def bulk(sp, A, xlo=0.6, xhi=1.95):
    """Per bond: u the alignment, A its integral. x_star: where u x = 2 A (T log Z per unit of budget, A / x^2,
    is largest). x_spin: where u / x is largest (the whole lattice's own onset of gathering).
    gain: how much higher, as a share, a divided lattice is than the whole one at the edge."""
    xs = root(lambda x: x * sp(x) - 2.0 * A(x), xlo, xhi)
    xp = root(lambda x: x * sp(x, 1) - sp(x), 0.5, 1.8)
    gain = (A(xs) / xs ** 2) / (A(XE) / XE ** 2) - 1.0 if xs == xs else float("nan")
    return xs, xp, gain


def box_delta(Aw, Astrip, L, m, fr, xmax=1.9):
    """log Z of the banded lattice (2m + 1 rows of bonds at zero, the rest at K / sqrt(1 - w)) minus log Z of the
    whole lattice at the fraction fr of the edge. Aw, Astrip: integrals of the total alignment."""
    w = (2 * m + 1) / (2.0 * L)
    x = XE / fr
    xk = x / np.sqrt(1.0 - w)
    if xk > xmax:
        return float("nan")
    return float(Astrip(xk) - Aw(x))


def model_cross(Abulk, g_of_x, fr, sides=range(8, 401)):
    """Smallest side at which some banded lattice is higher than the whole one, from the bulk curve (per bond)
    and the boundary term g (per unit length of one boundary), with bands of 2m + 1 rows."""
    x = XE / fr
    for L in sides:
        for m in range(0, L // 2 + 1):
            w = (2 * m + 1) / (2.0 * L)
            xk = x / np.sqrt(1.0 - w)
            if xk > 1.9:
                break
            if 2.0 * L * L * ((1.0 - w) * Abulk(xk) - Abulk(x)) + 2.0 * L * g_of_x(xk) > 0.0:
                return L
    return float("inf")
