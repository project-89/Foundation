"""Recompute a saved oscillator-closure receipt with mpmath, independently of the driver."""
import json
import sys
from functools import cache
from itertools import product
from pathlib import Path

from mpmath import mp

mp.dps = 50
LEVELS = (mp.mpf("0.5"), mp.mpf("2.5"))
START = (mp.mpf(1), mp.mpf(1), mp.mpf("1.25"))
FIELDS = ("linear", "bessel")
RHO = tuple(map(mp.mpf, ("0", "0.25", "0.75", "0.9375")))


def ratio(x):
    return mp.besseli(1, x) / mp.besseli(0, x)


def weight(field, x):
    return mp.exp(x) if field == "linear" else mp.besseli(0, x)


@cache
def cost(field, x):
    return mp.quad(lambda u: u / (4 * ratio(u)), [1, x]) if field == "linear" else x*x / 8


def grid(field, case):
    scale = 1 / mp.sqrt(mp.fprod(weight(field, x) for x in LEVELS)) if case == "balanced" else 1
    free, signs = [], []
    for k in product(LEVELS, repeat=3):
        a, b, c = (weight(field, x) for x in k)
        z = (1+a)*(1+b)*(1+c) if case == "independent" else scale*a*b + c
        free.append(mp.fsum(cost(field, x) for x in k) - mp.log(z))
        signs.append((-1)**k.count(LEVELS[0]))
    amplitude = mp.fdot(signs, free) / 8
    return free, [f - s*amplitude for f, s in zip(free, signs, strict=True)]


def equilibrium(field, k):
    a, b, c = (weight(field, x) for x in k)
    return a*b / (a*b + c)


def advance(k, p):
    return tuple(x + (c*ratio(x) - x/4)/8 for x, c in zip(k, (p, p, 1-p), strict=True))


@cache
def instant(field):
    states = [START]
    for _ in range(64):
        states.append(advance(states[-1], equilibrium(field, states[-1])))
    return states


def dynamics(field, rho, preparation):
    initial = {"low": mp.mpf("0.1"), "high": mp.mpf("0.9"), "equilibrium": equilibrium(field, START)}
    k, p = [START], [initial[preparation]]
    for _ in range(64):
        k.append(advance(k[-1], p[-1]))
        p.append(rho*p[-1] + (1-rho)*equilibrium(field, k[-1]))
    frames = k[:2]
    for _ in range(63):
        old, current = frames[-2][0], frames[-1][0]
        inferred = (8*(current-old) + old/4) / ratio(old)
        frames.append(advance(frames[-1], rho*inferred + (1-rho)*equilibrium(field, frames[-1])))
    return k, p, instant(field), frames


def check(raw):
    maxima, changes = {}, {}

    def compare(key, actual, expected):
        if isinstance(expected, (tuple, list)):
            for a, b in zip(actual, expected, strict=True):
                compare(key, a, b)
        else:
            error = abs(actual - expected)
            if not mp.isfinite(error) or error > mp.mpf("1e-9"):
                raise ValueError(f"{key} error {error}")
            maxima[key] = max(maxima.get(key, 0), error)

    grids = set(product(FIELDS, ("shared", "balanced", "independent")))
    for row in raw["grids"]:
        args = row["field"], row["case"]
        grids.remove(args)
        for key, values in zip(("free", "pair_fit"), grid(*args), strict=True):
            compare(key, row[key], values)
    runs = set(product(FIELDS, RHO, ("low", "high", "equilibrium")))
    for row in raw["runs"]:
        field = row["field"]
        args = field, row["rho"], row["preparation"]
        runs.remove(args)
        for key, values in zip(("K", "p", "equilibrium_rollout", "two_frames"), dynamics(*args), strict=True):
            compare(key, row[key], values)
        eq = row["equilibrium_rollout"]
        changes[field] = instant(field)[1][0] - START[0]
        if mp.sign(eq[1][0] - eq[0][0]) != mp.sign(changes[field]):
            raise ValueError(f"{field} first equilibrium step sign mismatch")
    if grids or runs:
        raise ValueError("incomplete grid or trajectory set")
    for key, value in maxima.items():
        print(f"{key} maximum absolute error {mp.nstr(value, 8)}")
    for field, value in changes.items():
        print(f"{field} first equilibrium edge increment {mp.nstr(value, 12)}")


if __name__ == "__main__":
    check(json.loads(Path(sys.argv[1]).read_text(), parse_float=mp.mpf)["raw"])
