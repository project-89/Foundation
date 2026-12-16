"""Independent replay and two-probe clock reconstruction for the living wheel."""
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import expm
from scipy.special import i0, i1


N = 64
D = 2*np.pi/N
INDEX = np.arange(N)
THETA = INDEX*D


def drift(w, alignment):
    return alignment*i1(w)/i0(w) - w/4


def peer(u, rim):
    current = rim*np.sin(np.roll(u, -1)-u)
    return current - np.roll(current, 1)


def replay(ratio, u, rim, spoke, mass):
    """Advance all quantities from old values. Stored later frames are never inputs."""
    history = [(u, rim, spoke, mass)]
    for _ in range(32):
        delta = THETA[:, None] - u
        score = np.cos(delta) @ spoke
        generator = np.zeros((N, N))
        for offset in (-1, 1):
            dest = (INDEX+offset) % N
            generator[dest, INDEX] = ratio/(8*D**2)*np.exp((score[dest]-score)/2)
        generator[INDEX, INDEX] = -generator.sum(axis=0)
        du = peer(u, rim) + spoke*(mass @ np.sin(delta))
        dl = drift(rim, np.cos(np.roll(u, -1)-u))
        dk = drift(spoke, mass @ np.cos(delta))
        u, rim, spoke, mass = u+du/8, rim+dl/16, spoke+dk/16, expm(generator) @ mass
        history.append((u, rim, spoke, mass))
    return [np.asarray(values) for values in zip(*history, strict=True)]


def infer(phase, rim0, first_value, spoke0):
    """Use only three exterior frames, the initial spoke design and first rim change."""
    alternating = np.array([1., -1., 1., -1.])
    changes = np.diff(phase, axis=0)
    hnu = (alternating @ changes[0]) / (alternating @ peer(phase[0], rim0))
    dr = drift(rim0, np.cos(np.roll(phase[0], -1)-phase[0]))
    heta = (first_value-rim0[0])/dr[0]
    rim = (rim0, rim0 + heta*dr)
    spoke, lengths = spoke0, []
    for u, links, du in zip(phase[:2], rim, changes, strict=True):
        residual = (du/hnu - peer(u, links))/spoke
        basis = np.column_stack((np.cos(u), np.sin(u)))
        probes = np.column_stack((-np.sin(u[:2]), np.cos(u[:2])))
        mean = np.linalg.solve(probes, residual[:2])
        lengths.append(np.linalg.norm(mean))
        spoke = spoke + heta*drift(spoke, basis @ mean)
    hmu = -np.log(lengths[1]/lengths[0]) / (2*(1-np.cos(D))/D**2)
    return hnu, heta, hmu


def check(paths):
    expected = set(product((.25, 1., 4.), ("plus", "minus", "arc", "split")))
    errors = {}

    def compare(key, actual, reference):
        error = float(np.max(np.abs(actual-reference)))
        if not np.isfinite(error) or error >= 1e-8:
            raise ValueError(f"{key} maximum absolute error {error}")
        errors[key] = max(error, errors.get(key, 0.))

    for row in paths:
        ratio, start = row["ratio"], row["start"]
        expected.remove((ratio, start))
        keys = ("phase", "rim", "spoke", "mass")
        saved = [np.asarray(row[key]) for key in keys]
        for key, values in zip(keys, saved, strict=True):
            if values.shape != (33, N if key == "mass" else 4):
                raise ValueError(f"Unexpected {key} dimensions")
        rebuilt = replay(ratio, *(values[0] for values in saved))
        for key, data, reference in zip(keys, saved, rebuilt, strict=True):
            compare(key, data, reference)
        if start in ("plus", "minus"):
            hnu, heta, hmu = infer(saved[0][:3], saved[1][0], saved[1][1, 0], saved[2][0])
            compare("h_nu", hnu, 1/8)
            compare("h_eta", heta, 1/16)
            compare("h_mu", hmu, ratio*hnu)
            compare("speed ratio", hmu/hnu, ratio)
    if expected:
        raise ValueError(f"Missing paths {expected}")
    print("Replayed 12 trajectories and recovered 6 clocks with two probes")
    for key, value in errors.items():
        print(f"{key} maximum absolute error {value:.10g}")


if __name__ == "__main__":
    check(json.loads(Path(sys.argv[1]).read_bytes())["raw"]["paths"])
