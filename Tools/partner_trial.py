"""Local experiment. Run on a clean source commit with a fresh ignored directory."""
from itertools import permutations, product
from pathlib import Path
import platform
import sys

import numpy as np
import scipy

from partner_forecast import forecasts, simple
from partner_grade import grade
from partner_physics import TIMES, branches, capital, params, probe, start, summary
from partner_replay import integrate
from port_study import digest, encode, get, git, put
from recombination_project import METRIC, ROOT

DOC = ROOT/"docs/audits/partner-choice"
TOOLS = ROOT/"Tools"


def panel():
    shapes = ((1.25, 2., 2.75), (2.4, 2.4, 2.4), (2.5, 3., 3.5))
    supports = (((.35, .03), (.7, .05), (1.35, .12)),
                ((.85, .01), (1., .065), (1.25, .025)),
                ((.18, .24), (.5, .12), (1.1, .04)),
                ((.75, .015), (.78, .18), (.81, .36)))
    rows = []
    for a, k, f in product(range(3), (1.05, 1.35, 1.65, 2.05), range(4)):
        for assignment in permutations(supports[f]):
            v, p = zip(*assignment)
            rows.append(dict(shape=a, b=list(shapes[a]), seed=k, family=f, v=list(v), p=list(p)))
    return [rows[i] for i in np.random.default_rng(37019).permutation(len(rows))]


def measure(trace):
    exact = trace[:, :, 1:5]
    # A common draw within each noise comparison. Initial geometry is known.
    eps = np.random.default_rng(73531).uniform(-1., 1., exact.shape)
    eps[:, 0] = 0.
    return dict(primary=exact+.001*eps, exact=exact, coarse=exact+.01*eps)


def manifest():
    if git("status", "--porcelain", "--untracked-files=all"):
        raise ValueError("dirty source")
    files = [DOC/"protocol.md", METRIC, TOOLS/"recombination_project.py", TOOLS/"port_study.py",
             TOOLS/"RecoveryMargin.lean", TOOLS/"NoisyPartnerChoice.lean",
             ROOT/"Foundation/Rung0_Substrate/PersistenceQualifiedRichness.lean",
             *TOOLS.glob("partner_*.py")]
    data = {str(f.relative_to(ROOT)):digest(f.read_bytes()) for f in files}
    return dict(head=git("rev-parse", "HEAD"), sources=data,
                pre_run_bundle_sha256=digest(encode(data)), python=platform.python_version(),
                numpy=np.__version__, scipy=scipy.__version__)


def unpack(worlds):
    return tuple(np.array([w[k] for w in worlds]) for k in ("b", "seed", "v", "p"))


def evaluate(folder):
    lock = get(folder/"source.json")
    if digest(encode(lock["sources"])) != lock["pre_run_bundle_sha256"]:
        raise ValueError("source manifest")
    for name, h in lock["sources"].items():
        if digest((ROOT/name).read_bytes()) != h:
            raise ValueError(name)
    pred = get(folder/"forecasts.json.gz")
    raw = get(folder/"paths.json.gz")
    worlds = raw["worlds"]
    if worlds != panel():
        raise ValueError("panel")
    b, seed, v, p = unpack(worlds)
    par = params(b, v, p)
    trace, true, quiet = (np.asarray(raw[k]) for k in ("trace", "active", "quiet"))
    if encode(measure(trace)) != encode(get(folder/"observations.json.gz")):
        raise ValueError("readings")
    if not np.array_equal(trace[:, -1], true[:, 0, 0]):
        raise ValueError("probe seam")
    if not np.array_equal(true[:, :, 0, 1:13], np.repeat(trace[:, None, -1, 1:13], 4, axis=1)):
        raise ValueError("branch seam")
    init = capital(start(seed, False)[:, None], par[0])[:, 0, 0]
    for record in pred["arms"].values():
        if encode(record["metric"]) != encode(summary(np.asarray(record["states"]), par, init)):
            raise ValueError("projected capital")
    if encode(simple(pred["arms"]["primary"], b)) != encode(pred["simple"]):
        raise ValueError("controls")
    history, again = integrate(b, seed, v, p)
    _, baseline = integrate(b, seed, v, p, probe=False)
    err = max(float(np.max(abs(u-t))) for u, t in ((history, trace), (again, true), (baseline, quiet)))
    if not np.isfinite(err) or err > 1e-8:
        raise ValueError(("alternate integrator", err))
    print("Independent replay", err, flush=True)
    _, refined = integrate(b, seed, v, p, ticks=80)
    result = grade(worlds, true, pred, par, seed, trace, quiet, refined)
    result["replay_error"] = err
    return result


def run(folder):
    src = manifest()
    folder.mkdir(parents=True, exist_ok=False)
    put(folder/"source.json", src)
    worlds = panel()
    b, seed, v, p = unpack(worlds)
    par = params(b, v, p)
    trace, low = probe(seed, par)
    put(folder/"observations.json.gz", measure(trace))
    pred = forecasts(b, seed, {k:np.array(q) for k, q in get(folder/"observations.json.gz").items()})
    seal = put(folder/"forecasts.json.gz", pred)
    active, first = branches(trace[:, -1, :13], par, 40, full=True)
    rest, second = probe(seed, par, nudge=False)
    quiet, third = branches(rest[:, -1, :13], par, 40, full=True)
    put(folder/"paths.json.gz", dict(worlds=worlds, trace=trace, active=active, quiet=quiet,
                                    minimum_steps=[low, first, second, third]))
    get(folder/"forecasts.json.gz", seal)
    put(folder/"results.json", evaluate(folder))
    if src != manifest():
        raise ValueError("source changed")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("run", "check"):
        raise SystemExit("usage: python Tools/partner_trial.py run|check DIR")
    target = Path(sys.argv[2]).resolve()
    if sys.argv[1] == "run":
        run(target)
    elif encode(evaluate(target)) != encode(get(target/"results.json")):
        raise ValueError("summary verification")
    else:
        print("Verified all sealed actions, physical trajectories, readings and summary")
