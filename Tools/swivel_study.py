"""Lock one synthetic test, seal free paths before forcing any alternatives."""
from itertools import product, permutations
from pathlib import Path
import platform
import sys

import numpy as np
import scipy

from alternate_swivel import integrate
from free_latch import initial
from latch_outcomes import evaluate, forks, targets
from port_study import digest, encode, get, git, put
from recombination_project import ROOT, METRIC
from reversible_swivel import ARMS, CORE, SAMPLES, approach, swivel
from swivel_results import assess

DOC = ROOT/"docs/audits/reversible-choice"
NAMES = ("ReversibleResistance.lean", "reversible_swivel.py", "alternate_swivel.py",
         "swivel_study.py", "swivel_results.py", "test_swivel.py", "free_latch.py",
         "latch_outcomes.py", "partner_physics.py", "port_study.py", "recombination_project.py")


def source():
    if git("status", "--porcelain", "--untracked-files=all"):
        raise ValueError("clean checkout required")
    files = [DOC/"protocol.md", DOC/"PRIOR_ART.md", METRIC, *(ROOT/"Tools"/k for k in NAMES)]
    inputs = {str(p.relative_to(ROOT)):digest(p.read_bytes()) for p in files}
    return dict(head=git("rev-parse", "HEAD"), sources=inputs, pre_run_bundle_sha256=digest(encode(inputs)),
                python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__)


def panel():
    velocity = ((.55, .91, 1.32), (1.30, .68, .96), (.84, 1.24, .63), (.97, 1.08, 1.17))
    loads = list(permutations((.018, .115, .40)))
    settings = product((3.05, 3.75, 4.45), (1.22, 1.48, 1.78), velocity)
    cases = []
    for j, (b, seed, v) in enumerate(settings):
        for h, p in enumerate(loads):
            cases.append(dict(group=j, b=b, seed=seed, v=list(v), before=list(loads[j % 6]),
                              p=list(p), unchanged=h == j % 6))
    return cases


def unpack(rows):
    b, seed, v, before, p = (np.asarray([r[key] for r in rows])
                             for key in ("b", "seed", "v", "before", "p"))
    return seed, (b, v, p), before


def decision(rows, ticks, arms):
    seed, par, before = unpack(rows)
    prep = approach(seed[::6], (par[0][::6], par[1][::6], before[::6]), ticks)
    start = np.repeat(prep["prefix"][:, -1], 6, axis=0)
    runs = {name:swivel(start, par, name, ticks, before) for name in arms}
    return dict(preparation=prep, runs=runs)


def reference(observations, par):
    # Time is reset by the evaluator at engagement, never by the autonomous torque law.
    prep = observations["preparation"]
    start = np.repeat(np.asarray(prep["prefix"])[:, -1, :16], 6, axis=0)
    return forks(start, par, 0., prep["ticks"])


def audit(folder):
    manifest = get(folder/"source.json")
    inputs = manifest["sources"]
    if digest(encode(inputs)) != manifest["pre_run_bundle_sha256"]:
        raise ValueError("bundle")
    for f, sha in inputs.items():
        if digest((ROOT/f).read_bytes()) != sha:
            raise ValueError(f)
    data = get(folder/"motions.json.gz")
    rows = data["rows"]
    if rows != panel():
        raise ValueError("settings")
    seed, par, _ = unpack(rows)
    c0 = evaluate(initial(seed)[:, None], par)[0][:, 0, 0]
    ref = get(folder/"alternatives.json.gz")
    summary = {}
    for key in ("primary", "fine"):
        bundle, raw = data[key], np.asarray(ref[key])
        start = np.repeat(np.asarray(bundle["preparation"]["prefix"])[:, -1], 6, axis=0)
        if not np.all(start[:, None, 3:16] == raw[:, :, 0, 3:]):
            raise ValueError("alternative changed more than the latch")
        result = assess(bundle, rows, par, start, targets(raw, par, c0), c0)
        if key == "primary":
            errors = {}
            for name in CORE:
                end = np.asarray(bundle["runs"][name]["states"])[:, -1]
                errors[name] = float(abs(integrate(start, *par, mode=name)-end).max())
            if not np.isfinite(list(errors.values())).all() or max(errors.values()) > 1.e-6:
                raise ValueError(("independent midpoint", errors))
            result["independent_errors"] = errors
        summary[key] = result
    summary["step_changes"] = {
        k:int(sum(np.asarray(summary["primary"]["codes"][k]) != summary["fine"]["codes"][k]))
        for k in summary["fine"]["codes"]}
    return summary


def run(folder):
    tag = source()
    folder.mkdir(parents=True, exist_ok=False)
    put(folder/"source.json", tag)
    rows = panel()
    _, par, _ = unpack(rows)
    data = dict(rows=rows, samples=SAMPLES, primary=decision(rows, 40, ARMS),
                fine=decision(rows, 80, (*CORE, "fixed", "swap", "pulse", "restore")))
    seal = put(folder/"motions.json.gz", data)
    # Force no alternatives, evaluate no score until all decisions are on disk.
    get(folder/"motions.json.gz", seal)
    put(folder/"alternatives.json.gz", {k:reference(data[k], par) for k in ("primary", "fine")})
    put(folder/"results.json", audit(folder))
    if source() != tag:
        raise ValueError("source changed during run")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("run", "check"):
        raise SystemExit("usage: python Tools/swivel_study.py run|check DIR")
    path = Path(sys.argv[2]).resolve()
    if sys.argv[1] == "run":
        run(path)
    elif encode(audit(path)) != encode(get(path/"results.json")):
        raise ValueError("outcome reconstruction")
    else:
        print("All reported comparisons, transitions, and independent endpoints verified")
