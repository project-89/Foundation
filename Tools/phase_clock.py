"""A finite thermal rotor with living links, and separate Fourier forecasts.

Run --out in a clean checkout. --verify recomputes summaries at the results checkout.
See docs/audits/phase-clock/protocol.md for the fixed design and claim boundaries.
"""
import argparse
from functools import cache
import hashlib
from itertools import product
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
import scipy
from scipy.linalg import eigh, expm
from scipy.special import i0, i1


ROOT = Path(__file__).resolve().parents[1]
BUNDLE = (
    "Tools/DirectPhaseField.lean", "Tools/PhaseClock.lean", "Tools/AngularMemory.lean",
    "Tools/HarmonicReadout.lean", "Tools/phase_clock.py", "Tools/test_phase_clock.py",
    "Tools/check_phase_clock.py", "docs/audits/phase-clock/protocol.md",
    "Foundation/Rung0_Substrate/CliffordMotherPrimitive.lean",
    "Foundation/Rung0_Substrate/FinitePhaseGridGeneratorConsistency.lean",
    "Foundation/Rung0_Substrate/SpineNoise.lean",
    "Foundation/Rung2_Matter_3D/UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds.lean",
)
CANDIDATES = ("direct", "transformed")
MODELS = (*CANDIDATES, "anisotropic")
SPEEDS = (.25, 1., 4.)
STARTS = ("x", "y", "tilt")
GRIDS = (32, 64, 128)
FINE = GRIDS[-1]
DT, STEPS = 1/8, 32
ORDERS = (12, 24)
TOL = .005


def require(test, message):
    if not test:
        raise ValueError(message)


@cache
def circle(n):
    t = np.arange(n)*(2*np.pi/n)
    return t, np.column_stack((np.cos(t), np.sin(t)))


def initial_k(start):
    return np.array([.5, 1.5, .75] if start == "tilt" else [1., 1., 1.75])


def initial_mass(n, start):
    t, _ = circle(n)
    if start == "tilt":
        return (1 + .6*np.cos(t - 3*np.pi/4))/n
    return (1 + (.8 if start == "x" else -.8)*np.cos(2*t))/n


def living(k, m):
    return k + DT*(m[[0, 0, 1]]*(i1(k)/i0(k)) - k/4)


def score(n, model, k):
    # Directly evaluate real scalar products of the rotor with the three terminals.
    t, _ = circle(n)
    bonds = (np.exp(-1j*t[:, None])*np.array([1, 1, 1j])).real
    weights = np.log(i0(k)) if model == "transformed" else k
    a = bonds @ weights
    return a + .75*np.cos(2*t) if model == "anisotropic" else a


def links(n, mu, a):
    """Rates in the two directions on link j -> j+1, including the wrap."""
    b = mu/(2*np.pi/n)**2
    diff = np.roll(a, -1)-a
    return b*np.exp(diff/2), b*np.exp(-diff/2)


def calibration(mu):
    # One separate direct-rotor rate pair for both candidate forecasts.
    k = np.array([.75, 1.25, 1.])
    f, b = links(FINE, mu, score(FINE, "direct", k))
    return dict(mu=mu, forward=float(f[0]), backward=float(b[0]))


def clock(forward, backward):
    return (2*np.pi/FINE)**2 * np.sqrt(forward*backward)


def propagator(n, model, k, mu):
    """Symmetric conjugate of the column generator. Use its full spectrum."""
    a = score(n, model, k)
    f, b = links(n, mu, a)
    pair = np.arange(n)
    neighbor = np.roll(pair, -1)
    sym = np.diag(-f-np.roll(b, 1))
    sym[pair, neighbor] = sym[neighbor, pair] = np.sqrt(f*b)
    lam, v = eigh(sym, driver="evd")
    require(abs(lam[-1]) < 1e-9 and lam[-2] < 0, "invalid stationary mode")
    w = np.exp(.5*a)
    mat = (w[:, None]*v*np.exp(DT*lam)) @ (v.T / w)
    # Reconstruct conditional preference via an oriented quarter arc of rates.
    ratio = -np.log(f[:n//4]/b[:n//4]).sum()
    return mat, -lam[-2], ratio


def reference(n, model, mu, start):
    _, basis = circle(n)
    mass, k = initial_mass(n, start), initial_k(start)
    masses, ks, gaps, targets = [mass], [k], [], []
    for step in range(STEPS):
        # Both antipodally symmetric starts have exactly zero first moment.
        # Preserve their identical first two K frames even in floating point.
        m = mass @ basis
        if step == 0 and start in ("x", "y"):
            require(np.max(np.abs(m)) < 1e-14, "broken preparation symmetry")
            m = np.zeros(2)
        k = living(k, m)
        mat, gap, aim = propagator(n, model, k, mu)
        mass = mat @ mass
        masses.append(mass)
        ks.append(k)
        gaps.append(float(gap))
        targets.append(float(aim))
    p = np.array(masses)
    require(p.min() > 0 and np.max(np.abs(p.sum(axis=1)-1)) < 1e-9, "mass drift")
    row = dict(n=n, model=model, mu=mu, start=start, K=np.array(ks).tolist(),
               moment=(p @ basis).tolist(), gap=gaps, target=targets,
               log_ratio=np.log(p[:, 0]/p[:, n//4]).tolist())
    if n == FINE:
        row["mass"] = p.tolist()
    return row


def moment_matrix(field, order):
    """Unit-mobility continuum generator acting on z_j = mean(exp(i*j*angle))."""
    j = np.arange(1, order+1)
    out = np.zeros((order+1, order+1), dtype=complex)
    out[j, j] = -j*j
    out[j, j-1] = j * field / 2
    out[j[:-1], j[:-1]+1] = -j[:-1]*field.conjugate()/2
    return out


def forecast(model, packet, start, order):
    # No reference trajectories, clock label or population arrays enter the solver.
    mu = clock(*packet)
    z = np.zeros(order+1, dtype=complex)
    z[0] = 1.
    if start == "tilt":
        z[1] = .3*np.exp(3j*np.pi/4)
    else:
        z[2] = .4 if start == "x" else -.4
    k = initial_k(start)
    ks, ms, logs, gaps = [], [], [], []
    evaluation = np.exp(-1j*np.outer([0, np.pi/2], np.arange(1, order+1)))
    for t in range(STEPS+1):
        m = np.array([z[1].real, z[1].imag])
        d = 1 + 2*(evaluation @ z[1:]).real
        require(d.min() > 0, "nonpositive predicted density at comparison angles")
        ks.append(k)
        ms.append(m)
        logs.append(float(np.log(d[0]/d[1])))
        if t < STEPS:
            k = living(k, m)
            a, b, c = np.log(i0(k)) if model == "transformed" else k
            operator = mu*moment_matrix(complex(a+b, c), order)
            gaps.append(float(-np.linalg.eigvals(operator[1:, 1:]).real.max()))
            z = expm(DT*operator) @ z
    return dict(model=model, start=start, order=order, K=np.array(ks).tolist(),
                moment=np.array(ms).tolist(), gap=gaps, log_ratio=logs)


def infer_direction(k, nxt):
    return (((nxt-k)/DT + k/4)*i0(k)/i1(k))[[0, 2]]


def delayed(model, mu, frames, n=FINE):
    """Separate known-law test. Reconstruct a degree-two start from three K frames."""
    k0, k1, k2 = frames
    t, basis = circle(n)
    z1 = infer_direction(k0, k1)
    z1_next = infer_direction(k1, k2)
    base = (1 + 2*basis @ z1)/n
    modes = 2*np.column_stack([np.cos(2*t), np.sin(2*t)])/n
    mat = propagator(n, model, k1, mu)[0]
    obs = basis.T @ mat
    response = obs @ modes
    z2 = np.linalg.solve(response, z1_next - obs @ base)
    mass = base + modes @ z2
    require(mass.min() > 0, "invalid recovered mass")
    ks = [k0]
    for _ in range(STEPS):
        k = living(ks[-1], mass @ basis)
        mass = propagator(n, model, k, mu)[0] @ mass
        ks.append(k)
    return dict(second=z2.tolist(), min_singular=float(np.linalg.svd(response, compute_uv=False)[-1]),
                K=np.array(ks).tolist())


def evaluate():
    packets = [calibration(mu) for mu in SPEEDS]
    raw = dict(packets=packets, references=[], forecasts=[], delayed=[])
    for cp in packets:
        mu = cp["mu"]
        rates = (cp["forward"], cp["backward"])
        for start in STARTS:
            for kind, order in product(CANDIDATES, ORDERS):
                prediction = forecast(kind, rates, start, order)
                raw["forecasts"].append(dict(mu=mu, **prediction))
            for model in MODELS:
                for n in GRIDS:
                    ref = reference(n, model, mu, start)
                    raw["references"].append(ref)
                recovered = delayed(model, clock(*rates), np.array(ref["K"][:3]))
                raw["delayed"].append(dict(model=model, mu=mu, start=start, **recovered))
    return raw


def distance(x, y):
    return float(np.max(np.abs(np.asarray(x)-np.asarray(y))))


def compare(a, b):
    result = {key: distance(a[key], b[key]) for key in ("K", "moment", "log_ratio")}
    result["relative_gap"] = distance(np.array(a["gap"])/np.array(b["gap"]), 1.)
    return result


def summarize(raw):
    def index(table, *keys):
        return {tuple(row[k] for k in keys): row for row in raw[table]}

    refs = index("references", "model", "mu", "start", "n")
    preds = index("forecasts", "model", "mu", "start", "order")
    delay = index("delayed", "model", "mu", "start")
    grid_errors, scores, pairs, recovered = [], [], [], []
    for model, mu, start in product(MODELS, SPEEDS, STARTS):
        fine = refs[model, mu, start, FINE]
        case = dict(model=model, mu=mu, start=start)
        p = np.array(fine["mass"])
        require(p.shape == (STEPS+1, FINE) and p.min() > 0 and distance(p.sum(axis=1), 1.) < 1e-9,
                "invalid probability record")
        require(distance(p @ circle(FINE)[1], fine["moment"]) < 1e-12, "moment mismatch")
        require(distance(np.log(p[:, 0]/p[:, FINE//4]), fine["log_ratio"]) < 1e-12,
                "actual density ratio mismatch")
        for small, large in zip(GRIDS[:-1], GRIDS[1:], strict=True):
            grid_errors.append(dict(**case, n=small, **compare(refs[model, mu, start, small],
                                                              refs[model, mu, start, large])))
        for kind in CANDIDATES:
            scores.append(dict(**case, candidate=kind,
                               **compare(preds[kind, mu, start, ORDERS[0]], fine)))
        d = delay[model, mu, start]
        expected = {"x": .4, "y": -.4, "tilt": 0.}[start]
        recovered.append(dict(**case, second=distance(d["second"], [expected, 0]),
                              min_singular=d["min_singular"], K=distance(d["K"][3:], fine["K"][3:])))
        if start == "x":
            other = refs[model, mu, "y", FINE]
            pairs.append(dict(model=model, mu=mu, prefix=distance(fine["K"][:2], other["K"][:2]),
                              floor=distance(fine["K"][2], other["K"][2])/2,
                              tau=float(1/fine["gap"][0]), target=fine["target"][0]))
    orders = [compare(preds[k, mu, s, ORDERS[0]], preds[k, mu, s, ORDERS[1]])
              for k, mu, s in product(CANDIDATES, SPEEDS, STARTS)]
    metrics = ("K", "moment", "log_ratio", "relative_gap")

    def worst(rows):
        return {key: max(t[key] for t in rows) for key in metrics}

    table = []
    for model, candidate in product(MODELS, CANDIDATES):
        errors = worst([t for t in scores if t["model"] == model and t["candidate"] == candidate])
        acceptable = max(errors["K"], errors["moment"]) < TOL
        table.append(dict(model=model, candidate=candidate, acceptable=acceptable, **errors))
    mesh = [worst([t for t in grid_errors if t["n"] == n]) for n in GRIDS[:-1]]
    checks = {
        "clock": all(abs(clock(t["forward"], t["backward"])-t["mu"]) < 1e-12 for t in raw["packets"]),
        "grid_refinement": all(mesh[1][k] < mesh[0][k] for k in metrics),
        "spectral_refinement": max(worst(orders).values()) < 1e-5,
        "field_specificity": all(t["acceptable"] == (t["candidate"] == t["model"]) for t in table),
        "two_frame_collision": all(t["prefix"] == 0. and t["floor"] > 1e-7 for t in pairs),
        "restricted_three_frames": all(max(t["second"], t["K"]) < 1e-8 for t in recovered),
    }
    return dict(table=table, scores=scores, grid=mesh, order=worst(orders),
                pairs=pairs, recovered=recovered, checks=checks)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode(data):
    return (json.dumps(data, sort_keys=True, separators=(",", ":"), allow_nan=False)+"\n").encode()


def inputs(commit):
    return {path: digest(git("show", f"{commit}:{path}")) for path in BUNDLE}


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
    count = len(SPEEDS)*len(STARTS)
    require([c["mu"] for c in raw["packets"]] == list(SPEEDS), "clock packets")
    require(len(raw["references"]) == count*len(MODELS)*len(GRIDS)
            and len(raw["forecasts"]) == count*len(CANDIDATES)*len(ORDERS)
            and len(raw["delayed"]) == count*len(MODELS), "incomplete paths")
    for group in ("references", "forecasts", "delayed"):
        for row in raw[group]:
            require(np.shape(row["K"]) == (STEPS+1, 3) and np.min(row["K"]) > 0, "living path")
    require(encode(record["summary"]) == encode(summarize(raw)), "recomputed summary mismatch")
    encode(record)  # disallow nonfinite values
    return record


def run(out):
    require(not git("status", "--porcelain", "--untracked-files=all"), "run from a clean source lock")
    commit = git("rev-parse", "HEAD").decode().strip()
    hashes = inputs(commit)
    raw = evaluate()
    record = dict(schema=1, source_commit=commit, inputs=hashes,
                  pre_run_bundle_sha256=digest(encode(hashes)),
                  versions=dict(python=sys.version.split()[0], numpy=np.__version__, scipy=scipy.__version__),
                  raw=raw, summary=summarize(raw))
    out.mkdir(parents=True, exist_ok=False)
    path = out/"phase-clock.json"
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
