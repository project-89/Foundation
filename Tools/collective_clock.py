"""Outside-only timing of a hidden thermal rotor using a moving ring.

The reference advances all components from one old state. A second, explicit
order control moves the outside first. No center time, mass, or future spoke
trace is supplied to the estimator. See docs/audits/collective-clock/protocol.md.
"""
import argparse
import hashlib
from itertools import product
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
import scipy
from scipy.linalg import eigh
from scipy.special import i0, i1


ROOT = Path(__file__).resolve().parents[1]
BUNDLE = (
    "Tools/BalancedClock.lean", "Tools/BoundaryPhaseObserver.lean", "Tools/CollectiveDrag.lean",
    "Tools/LivingClockScale.lean", "Tools/collective_clock.py", "Tools/check_collective_clock.py",
    "Tools/test_collective_clock.py", "docs/audits/collective-clock/protocol.md",
    "Foundation/Rung0_Substrate/FinitePhaseGridGeneratorConsistency.lean",
    "Foundation/Rung0_Substrate/NonreciprocalFlow.lean",
    "Foundation/Rung2_Matter_3D/UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds.lean",
)
N, STEPS = 64, 32
D = 2*np.pi/N
ANGLE = D*np.arange(N)
BASIS = np.column_stack([np.cos(ANGLE), np.sin(ANGLE)])
RATIOS = (.25, 1., 4.)
PROBES, TARGETS = ("plus", "minus"), ("arc", "split")
RESOLUTIONS = (0., 1e-6, 1e-4, 1e-3)
PHASE, BOND = 1/8, 1/16


def require(ok, message):
    if not ok:
        raise ValueError(message)


def initial(start):
    if start in PROBES:
        s = 1 if start == "plus" else -1
        p = (1 + .6*np.cos(ANGLE-.45) + s*(.25*np.cos(2*ANGLE+.3)+.1*np.sin(3*ANGLE)))/N
        return (np.arange(4)*np.pi/2, np.array([1.4, .5, 1.2, .6]), np.full(4, 1.2), p)
    phase, rim, spoke = {
        "arc": ((-.8, -.15, .45, 1.2), (.65, .95, .7, .55), (.9, 1.3, .8, 1.1)),
        "split": ((.1, 1.2, 2.8, 4.6), (.9, .5, 1.05, .75), (1.4, .45, .7, 1.2)),
    }[start]
    return np.array(phase), np.array(rim), np.array(spoke), np.full(N, 1/N)


def geometry(phase):
    return np.column_stack([np.cos(phase), np.sin(phase)])


def rim_force(phase, rim):
    forward = rim*np.sin(np.roll(phase, -1)-phase)
    return forward-np.roll(forward, 1)


def drift(w, alignment):
    return alignment*i1(w)/i0(w) - w/4


def heat(p, field, speed):
    # Symmetric conjugate of the column generator. No fit or renormalization.
    a = BASIS @ field
    base = speed/(D*D)
    diagonal = -base*(np.exp(.5*(np.roll(a, -1)-a)) + np.exp(.5*(np.roll(a, 1)-a)))
    matrix = np.diag(diagonal)
    j = np.arange(N)
    matrix[j, j-1] = matrix[j-1, j] = base
    values, vectors = eigh(matrix, driver="evd")
    root = np.exp(.5*a)
    return root * (vectors @ (np.exp(values)*(vectors.T @ (p/root))))


def simulate(start, outer, learning, speed, steps, outside_first=False):
    u, rim, spoke, p = initial(start)
    states = [(u, rim, spoke, p)]
    for _ in range(steps):
        mean = p @ BASIS
        axes = geometry(u)
        torque = rim_force(u, rim) + spoke*(axes[:, 0]*mean[1] - axes[:, 1]*mean[0])
        un = u + outer*torque
        ln = rim + learning*drift(rim, np.cos(np.roll(u, -1)-u))
        kn = spoke + learning*drift(spoke, axes @ mean)
        field = kn @ geometry(un) if outside_first else spoke @ axes
        u, rim, spoke, p = un, ln, kn, heat(p, field, speed)
        states.append((u, rim, spoke, p))
    return dict(zip(("phase", "rim", "spoke", "mass"),
                    [np.array(x).tolist() for x in zip(*states, strict=True)], strict=True))


def packet(row, resolution):
    """Only controlled initial geometry, two new exterior phase frames, one rim reading."""
    u = np.array(row["phase"][:3])
    l = np.array(row["rim"][0])
    value = row["rim"][1][0]
    if resolution:
        u[1:] = resolution*np.rint(u[1:]/resolution)
        value = float(resolution*np.rint(value/resolution))
    return u, l, np.array(row["spoke"][0]), value


def observe(u, rim, spoke, value):
    """Three exterior snapshots suffice when the initial spoke field cancels."""
    contrast = np.array([1., -1., 1., -1.])
    x = contrast @ rim_force(u[0], rim)
    require(abs(x) > 1e-12, "unidentified exterior scale")
    outer = contrast @ (u[1]-u[0])/x
    learning = 4*(1-value/rim[0])  # initial edge spans a quarter turn
    moments, singular = [], []
    for t in range(2):
        axes = geometry(u[t])
        tangents = np.column_stack([-axes[:, 1], axes[:, 0]])
        residual = ((u[t+1]-u[t])/outer - rim_force(u[t], rim))/spoke
        m, _, rank, sv = np.linalg.lstsq(tangents, residual, rcond=None)
        require(rank == 2, "collinear probes")
        singular.append(float(sv[-1]))
        moments.append(m)
        if t == 0:
            spoke = spoke + learning*drift(spoke, axes @ m)
            rim = rim + learning*drift(rim, np.cos(np.roll(u[t], -1)-u[t]))
    n0, n1 = np.linalg.norm(moments, axis=1)
    require(min(n0, n1) > 1e-12, "zero observed first harmonic")
    speed = -np.log(n1/n0)/(2*(1-np.cos(D))/D**2)
    return dict(outer=float(outer), learning=float(learning), speed=float(speed),
                ratio=float(speed/outer), moments=np.array(moments).tolist(),
                min_singular=min(singular))


def forecast(start, estimate, equal=False):
    require(start in TARGETS, "not a transfer target")
    b, a = estimate["outer"], estimate["learning"]
    c = b if equal else estimate["speed"]
    if min(a, b, c) <= 0:
        return None
    path = simulate(start, b, a, c, STEPS)
    return {k: path[k] for k in ("phase", "rim", "spoke")}


def evaluate():
    paths, trials, shifted = [], [], []
    for ratio in RATIOS:
        for start in PROBES+TARGETS:
            ref = simulate(start, PHASE, BOND, ratio*PHASE, STEPS)
            paths.append(dict(ratio=ratio, start=start, **ref))
            if start not in PROBES:
                continue
            for delta in RESOLUTIONS:
                obs = observe(*packet(ref, delta))
                trials.append(dict(ratio=ratio, start=start, resolution=delta, estimate=obs,
                                   predicted={t: forecast(t, obs) for t in TARGETS},
                                   equal={t: forecast(t, obs, True) for t in TARGETS}))
            alt = simulate(start, PHASE, BOND, ratio*PHASE, 2, outside_first=True)
            shifted.append(dict(ratio=ratio, start=start, **alt))
    return dict(paths=paths, trials=trials, outside_first=shifted)


def distance(x, y):
    return float(np.max(np.abs(np.array(x)-np.array(y))))


def summarize(raw):
    refs = {(r["ratio"], r["start"]): r for r in raw["paths"]}
    scores, shifted, echoes, floors = [], [], [], []
    for row in raw["trials"]:
        ratio, start, delta = row["ratio"], row["start"], row["resolution"]
        obs = observe(*packet(refs[ratio, start], delta))
        require(obs == row["estimate"], "calibration mismatch")
        for target in TARGETS:
            metrics = dict(ratio=ratio, start=start, resolution=delta, target=target,
                           ratio_error=abs(obs["ratio"]-ratio),
                           phase_scale_error=abs(obs["outer"]-PHASE),
                           bond_scale_error=abs(obs["learning"]-BOND))
            truth = refs[ratio, target]
            for arm in ("predicted", "equal"):
                forecast_path = row[arm][target]
                metrics[arm] = (None if forecast_path is None else
                                {k: distance(forecast_path[k], truth[k]) for k in ("phase", "rim", "spoke")})
            scores.append(metrics)
    for row in raw["outside_first"]:
        obs = observe(*packet(row, 0.))
        shifted.append(dict(ratio=row["ratio"], start=row["start"], estimate=obs["ratio"],
                            ratio_error=abs(obs["ratio"]-row["ratio"])))
    for ratio in RATIOS:
        x, y = (refs[ratio, p] for p in PROBES)
        echoes.append(dict(ratio=ratio, prefix=distance(x["phase"][:3], y["phase"][:3]),
                           next_gap=distance(x["phase"][3], y["phase"][3]),
                           late_gap=distance(x["phase"][3:], y["phase"][3:])))
    for target in TARGETS:
        stacked = np.array([refs[s, target]["phase"] for s in RATIOS])
        floors.append(dict(target=target, phase_floor=float(np.ptp(stacked, axis=0).max()/2)))

    def worst(group, arm):
        valid = [s[arm] for s in group if s[arm] is not None]
        return {k: max((a[k] for a in valid), default=None) for k in ("phase", "rim", "spoke")}

    table = []
    for delta in RESOLUTIONS:
        rows = [s for s in scores if s["resolution"] == delta]
        table.append(dict(resolution=delta,
                          max_ratio_error=max(s["ratio_error"] for s in rows),
                          invalid=sum(s["predicted"] is None for s in rows),
                          predicted=worst(rows, "predicted"), equal=worst(rows, "equal")))
    exact = [s for s in scores if s["resolution"] == 0]
    checks = {
        "clock_recovery": all(max(s["phase_scale_error"], s["bond_scale_error"],
                                  s["ratio_error"]) < 1e-8 for s in exact),
        "transfer": all(s["predicted"] and max(s["predicted"].values()) < 1e-8 for s in exact),
        "common_speed_control": all(s["equal"] and
                                    ((s["equal"]["phase"] < 1e-8) if s["ratio"] == 1 else
                                     (s["equal"]["phase"] > 1e-4)) for s in exact),
        "geometry_ambiguous": all(f["phase_floor"] > 1e-4 for f in floors),
        "hidden_shape": all(e["prefix"] < 1e-11 and e["next_gap"] > 1e-7 for e in echoes),
    }
    return dict(checks=checks, table=table, scores=scores, outside_first=shifted,
                same_speed_pairs=echoes, geometry=floors)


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
    require([(r["ratio"], r["start"]) for r in raw["paths"]] ==
            list(product(RATIOS, PROBES+TARGETS)), "incomplete histories")
    require([(r["ratio"], r["start"], r["resolution"]) for r in raw["trials"]] ==
            list(product(RATIOS, PROBES, RESOLUTIONS)), "incomplete forecasts")
    require([(r["ratio"], r["start"]) for r in raw["outside_first"]] ==
            list(product(RATIOS, PROBES)), "incomplete order check")
    for r in raw["paths"] + raw["outside_first"]:
        p = np.array(r["mass"])
        require(p.min() > 0 and distance(p.sum(axis=1), 1.) < 1e-9, "mass drift")
        require(np.min(r["rim"]) > 0 and np.min(r["spoke"]) > 0, "inactive edge")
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
    path = out/"collective-clock.json"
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
