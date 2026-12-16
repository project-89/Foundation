"""Rebuild every fine-grid history by exponentiating the full forward generator."""
import json
from itertools import product
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import eigvals, expm
from scipy.special import i0, i1


N, STEPS, H = 128, 32, 1/8
MESH = 2*np.pi/N
INDEX = np.arange(N)
ANGLE = INDEX * MESH
BASIS = np.column_stack((np.cos(ANGLE), np.sin(ANGLE)))


def forward_generator(model, mu, k):
    """Off-diagonal entry (j,i) is the jump rate from i to j."""
    a, b, c = np.log(i0(k)) if model == "transformed" else k
    score = BASIS @ [a+b, c]
    if model == "anisotropic":
        score += .75*np.cos(2*ANGLE)
    g = np.zeros((N, N))
    for offset in (-1, 1):
        dest = (INDEX + offset) % N
        g[dest, INDEX] = mu/MESH**2 * np.exp((score[dest]-score)/2)
    g[INDEX, INDEX] = -g.sum(axis=0)
    return g


def replay(model, mu, start):
    k = np.empty((STEPS+1, 3))
    mass = np.empty((STEPS+1, N))
    gap = np.empty(STEPS)
    if start == "tilt":
        k[0] = (.5, 1.5, .75)
        mass[0] = (1 + .6*np.cos(ANGLE - 3*np.pi/4))/N
    else:
        k[0] = (1., 1., 1.75)
        amplitude = {"x": .8, "y": -.8}[start]
        mass[0] = (1 + amplitude*np.cos(2*ANGLE))/N
    for t in range(STEPS):
        x, y = mass[t] @ BASIS
        alignment = np.array([x, x, y])
        k[t+1] = k[t] + H*(alignment*i1(k[t])/i0(k[t]) - k[t]/4)
        g = forward_generator(model, mu, k[t+1])
        mass[t+1] = expm(H*g) @ mass[t]
        gap[t] = -np.sort(eigvals(g).real)[-2]
    return dict(K=k, mass=mass, moment=mass @ BASIS, gap=gap,
                log_ratio=np.log(mass[:, 0]/mass[:, N//4]))


def check(rows):
    expected = set(product(("direct", "transformed", "anisotropic"),
                           (.25, 1., 4.), ("x", "y", "tilt")))
    maxima = {}
    count = 0
    for row in rows:
        if row["n"] != N:
            continue
        case = row["model"], row["mu"], row["start"]
        expected.remove(case)
        for key, values in replay(*case).items():
            saved = np.asarray(row[key])
            if saved.shape != values.shape:
                raise ValueError(f"{case} {key} shape mismatch")
            error = np.max(np.abs(saved-values))
            if not np.isfinite(error) or error >= 1e-8:
                raise ValueError(f"{case} {key} absolute error {error}")
            maxima[key] = max(maxima.get(key, 0.), error)
        count += 1
    if expected:
        raise ValueError(f"Missing histories {expected}")
    print(f"Reconstructed {count} fine-grid histories across {count*STEPS} intervals")
    for key, error in maxima.items():
        print(f"{key} maximum absolute error {error:.10g}")


if __name__ == "__main__":
    check(json.loads(Path(sys.argv[1]).read_bytes())["raw"]["references"])
