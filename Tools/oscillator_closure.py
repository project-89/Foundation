"""Numerical witnesses for the discrete binary oscillator reduction in Tools/*.lean.

The reference evolves two masses by a transition matrix. Reduced predictions use
only the equilibrium field or a pair of visible frames. All coordinates are in
model units. No sampling, parameter search, fitting to trajectories or data files.
"""
import argparse
import hashlib
import itertools
import json
import math
from pathlib import Path
import subprocess
import sys

import numpy as np
import scipy
from scipy.integrate import quad
from scipy.special import expit, i0, i1, i0e, i1e, logsumexp


ROOT = Path(__file__).resolve().parents[1]
BUNDLE = (
    "Tools/OscillatorClosure.lean", "Tools/ConnectedContrast.lean", "Tools/HiddenStateLag.lean",
    "Tools/oscillator_closure.py", "Tools/check_oscillator_closure.py",
    "Tools/test_oscillator_closure.py", "docs/audits/oscillator-closure/protocol.md",
    "Foundation/Rung0_Substrate/CliffordMotherPrimitive.lean",
    "Foundation/Rung0_Substrate/JointCoherenceAscent.lean",
    "Foundation/Rung0_Substrate/ThermalJointCoherenceAscent.lean",
    "Foundation/Rung2_Matter_3D/UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds.lean",
)
FIELDS = ("linear", "bessel")
CASES = ("shared", "balanced", "independent")
PREPS = ("low", "high", "equilibrium")
RHOS = (0., .25, .75, .9375)
LEVELS = (.5, 2.5)
K0 = np.array([1., 1., 1.25])
H, R, N = .125, 8., 64
# Scalar part of the product of the reversed center rotor with each terminal.
BONDS = (np.conj(np.array([1j, 1.]))[:, None] * np.array([1., 1., 1j])).real
BITS = np.array(list(itertools.product((0, 1), repeat=3)))
PARITY = 2 * (BITS.sum(axis=1) % 2) - 1
TOL = 1e-10


def field_at(kind, k):
    return k if kind == "linear" else np.log(i0(k))


def cost(kind, x):
    if kind == "bessel":
        return x*x/R
    return quad(lambda y: 2*y*i0(y)/(R*i1(y)), 1., x, epsabs=1e-13, epsrel=1e-13)[0]


def grid(kind, case):
    # Enumerate hidden configurations before removing any coordinates.
    alignments = (BONDS[BITS, np.arange(3)] if case == "independent" else BONDS)
    bias = -.5 * field_at(kind, np.array(LEVELS)).sum() if case == "balanced" else 0.
    costs = np.array([cost(kind, x) for x in LEVELS])
    energies = costs[BITS].sum(axis=1)[:, None] - field_at(kind, np.array(LEVELS)[BITS]) @ alignments.T
    energies[:, 1] -= bias
    free = -logsumexp(-energies, axis=1)
    # All lower-order Walsh modes are orthogonal, including the constant.
    signs = 2 * BITS - 1
    basis = np.stack([np.prod(signs[:, cols], axis=1) for n in range(3)
                      for cols in itertools.combinations(range(3), n)], axis=1)
    pair_fit = basis @ (basis.T @ free / len(free))
    return dict(field=kind, case=case, true_log_bias=bias, energies=energies.tolist(),
                free=free.tolist(), pair_fit=pair_fit.tolist())


def target(kind, k):
    j = field_at(kind, k)
    return expit(j[..., 0] + j[..., 1] - j[..., 2])


def advance(k, p):
    c = np.array([p, p, 1-p])
    return k + H * (c * i1(k)/i0(k) - 2*k/R)


def from_frames(kind, rho, old, now):
    # Infer the mass at the previous time solely from edge 1.
    x = old[0]
    previous_p = ((now[0]-x)/H + 2*x/R) * i0(x)/i1(x)
    return advance(now, rho * previous_p + (1-rho)*target(kind, now))


def reference(kind, rho, prep):
    """Shared living K, not separate trajectories for independently sampled spins."""
    def weights(k):
        # The state-independent costs cancel. Evaluate both scores directly.
        j = k if kind == "linear" else k + np.log(i0e(k))
        w = np.exp(BONDS @ j)
        return w/w.sum()

    k = K0.copy()
    mass = {"low": np.array([.9, .1]), "high": np.array([.1, .9]),
            "equilibrium": weights(k)}[prep]
    ks, ps = [k], [mass[1]]
    for _ in range(N):
        velocities = BONDS * (i1e(k)/i0e(k)) - 2*k/R
        k = k + H * (mass @ velocities)
        transition = rho*np.eye(2) + (1-rho)*weights(k)[None, :]
        mass = mass @ transition
        ks.append(k)
        ps.append(mass[1])
    return np.array(ks), np.array(ps)


def trajectory(kind, rho, prep):
    k, p = reference(kind, rho, prep)
    eq, delay = [K0], [K0, k[1]]
    for n in range(N):
        eq.append(advance(eq[-1], target(kind, eq[-1])))
        if n:
            delay.append(from_frames(kind, rho, delay[-2], delay[-1]))
    return dict(field=kind, rho=rho, preparation=prep, K=k.tolist(), p=p.tolist(),
                equilibrium_rollout=np.array(eq).tolist(), two_frames=np.array(delay).tolist())


def maxabs(x):
    return float(np.max(np.abs(x)))


def grid_summary(row):
    free, pair = np.array(row["free"]), np.array(row["pair_fit"])
    contrast = float(PARITY @ free)
    return dict(field=row["field"], case=row["case"], contrast=contrast,
                pair_floor=abs(contrast)/8, actual_error=maxabs(free - pair),
                fit_contrast=float(PARITY @ pair))


def path_summary(row):
    k, p = np.array(row["K"]), np.array(row["p"])
    eq, delay = np.array(row["equilibrium_rollout"]), np.array(row["two_frames"])
    kind, rho = row["field"], row["rho"]
    q = target(kind, k)
    local = np.array([advance(x, y) for x, y in zip(k[:-1], q[:-1], strict=True)]) - k[1:]
    powers = rho ** np.arange(len(p))
    delta = np.max(np.abs(np.diff(q)))
    lag = powers*abs(p[0]-q[0]) + rho*delta*(1-powers)/(1-rho)
    bound = H * i1(k[:-1])/i0(k[:-1]) * lag[:-1, None]
    history = [powers[n]*p[0] + (1-rho)*math.fsum(rho**(n-j)*q[j] for j in range(1, n+1))
               for n in range(len(p))]
    return dict(field=kind, rho=rho, preparation=row["preparation"],
                first_change=float(k[1, 0]-k[0, 0]), last_k=k[-1].tolist(),
                equilibrium_error=maxabs(eq-k), two_frame_error=maxabs(delay[2:]-k[2:]),
                history_error=maxabs(history-p), max_lag=maxabs(p-q),
                max_target_step=float(delta), max_local_error=maxabs(local),
                lag_excess=float(max(0., np.max(np.abs(p-q)-lag))),
                local_excess=float(max(0., np.max(np.abs(local)-bound))))


def summarize(raw):
    grids = [grid_summary(g) for g in raw["grids"]]
    runs = [path_summary(t) for t in raw["runs"]]
    first = {t["preparation"]: np.array(t["K"][1]) for t in raw["runs"]
             if t["field"] == "linear" and t["rho"] == 0.}
    floor = maxabs(first["low"]-first["high"])/2
    changes = {t["field"]: t["first_change"] for t in runs
               if t["rho"] == 0. and t["preparation"] == "equilibrium"}
    matched = [t for t in runs if t["preparation"] == "equilibrium"]
    checks = {
        "shared_exceeds_pairwise": all(g["pair_floor"] > TOL for g in grids if g["case"] == "shared"),
        "zero_controls": all(g["pair_floor"] < TOL for g in grids if g["case"] != "shared"),
        "sharp_pair_bound": all(abs(g["pair_floor"]-g["actual_error"]) < TOL and
                                abs(g["fit_contrast"]) < TOL for g in grids),
        "opposite_equilibrium_directions": changes["linear"] * changes["bessel"] < 0,
        "prepared_opposite_directions": all(t["first_change"] < 0 if t["preparation"] == "low"
                                             else t["first_change"] > 0 for t in runs
                                             if t["preparation"] != "equilibrium"),
        "instant_exact_after_equilibrium_start": all(t["equilibrium_error"] < TOL
                                                      for t in matched if t["rho"] == 0.),
        "lag_visible_after_equilibrium_start": all(t["equilibrium_error"] > TOL
                                                    for t in matched if t["rho"] > 0.),
        "two_frames_suffice": all(t["two_frame_error"] < TOL for t in runs),
        "history_and_bounds": all(max(t["lag_excess"], t["local_excess"], t["history_error"]) < TOL
                                  for t in runs),
    }
    return dict(grids=grids, runs=runs, first_equilibrium_change=changes,
                first_step_minimax_floor=floor, checks=checks)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode(data):
    return (json.dumps(data, sort_keys=True, separators=(",", ":"), allow_nan=False)+"\n").encode()


def inputs(commit):
    return {path: digest(git("show", f"{commit}:{path}")) for path in BUNDLE}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sidecar(path):
    return f"{digest(path.read_bytes())}  {path.name}\n"


def verify(path):
    require(Path(str(path)+".sha256").read_text() == sidecar(path), "sidecar mismatch")
    record = json.loads(path.read_bytes())
    require(record["schema"] == 1, "unknown schema")
    hashes = inputs(record["source_commit"])
    require(record["inputs"] == hashes and record["pre_run_bundle_sha256"] == digest(encode(hashes)),
            "source mismatch")
    require(all(digest((ROOT/p).read_bytes()) == hashes[p] for p in BUNDLE), "checkout mismatch")
    raw = record["raw"]
    require([(g["field"], g["case"]) for g in raw["grids"]] == list(itertools.product(FIELDS, CASES)),
            "incomplete grids")
    require([(t["field"], t["rho"], t["preparation"]) for t in raw["runs"]] ==
            list(itertools.product(FIELDS, RHOS, PREPS)), "incomplete paths")
    for t in raw["runs"]:
        require(np.shape(t["p"]) == (N+1,) and np.all((0 <= np.array(t["p"])) & (np.array(t["p"]) <= 1)),
                "occupancy range")
        for name in ("K", "equilibrium_rollout", "two_frames"):
            require(np.shape(t[name]) == (N+1, 3) and np.min(t[name]) > 0, "invalid living path")
    require(encode(record["summary"]) == encode(summarize(raw)), "recomputed summary mismatch")
    encode(record)  # disallow nonfinite values
    return record


def run(out):
    require(not git("status", "--porcelain", "--untracked-files=all"), "run from a clean source lock")
    commit = git("rev-parse", "HEAD").decode().strip()
    hashes = inputs(commit)
    raw = dict(grids=[grid(*a) for a in itertools.product(FIELDS, CASES)],
               runs=[trajectory(*a) for a in itertools.product(FIELDS, RHOS, PREPS)])
    record = dict(schema=1, source_commit=commit, inputs=hashes,
                  pre_run_bundle_sha256=digest(encode(hashes)),
                  versions=dict(python=sys.version.split()[0], numpy=np.__version__, scipy=scipy.__version__),
                  raw=raw, summary=summarize(raw))
    out.mkdir(parents=True, exist_ok=False)
    path = out/"closure.json"
    path.write_bytes(encode(record))
    Path(str(path)+".sha256").write_text(sidecar(path))
    return path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--out", type=Path)
    mode.add_argument("--verify", type=Path)
    args = parser.parse_args()
    receipt = args.verify or run(args.out)
    saved = verify(receipt)
    print(sidecar(receipt).strip())
    print(json.dumps(saved["summary"]["checks"], indent=2))
