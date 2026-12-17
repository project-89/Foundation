"""Distinct equal-strength panel. Reuse the original dynamics, predictors and grading."""
from itertools import permutations, product
from pathlib import Path
import sys

import numpy as np

from partner_trial import ROOT, manifest, unpack
from partner_physics import TIMES, TOL, branches, capital, params, pick, probe, start, summary
from partner_grade import grade, performance
from partner_forecast import forecasts, simple
from partner_replay import integrate
from port_study import digest, encode, get, put

DOC = ROOT/"docs/audits/equal-partners"


def panel():
    families = (((.72, .015), (1.05, .05), (1.45, .14)),
                ((.65, .012), (1.1, .09), (1.55, .28)),
                ((1.2, .018), (1.2, .08), (1.2, .16)))
    rows = []
    for b, k, f in product((2.85, 3.45, 4.05), (1.25, 1.50, 1.75), range(3)):
        for order in permutations(families[f]):
            v, p = zip(*order)
            rows.append(dict(shape=b, b=[b]*3, seed=k, family=f, v=list(v), p=list(p)))
    return [rows[i] for i in np.random.default_rng(86211).permutation(len(rows))]


def source():
    m = manifest()
    for f in (Path(__file__).resolve(), DOC/"protocol.md", ROOT/"Tools/check_partner_decisions.py"):
        m["sources"][str(f.relative_to(ROOT))] = digest(f.read_bytes())
    m["pre_run_bundle_sha256"] = digest(encode(m["sources"]))
    return m


def observations(trace):
    exact = trace[:, :, 1:5]
    draw = np.random.default_rng(16361).uniform(-1., 1., exact.shape)
    draw[:, 0] = 0.
    return dict(primary=exact+.001*draw, exact=exact, coarse=exact+.01*draw)


def shortcuts(model, b, obs):
    result = simple(model, b)
    result["soft"] = np.asarray(model["p"]).argmin(axis=1)+1
    result["response"] = np.asarray(obs)[:, -1, 1:].argmax(axis=1)+1
    return result


def audit(folder):
    src = get(folder/"source.json")
    if digest(encode(src["sources"])) != src["pre_run_bundle_sha256"]:
        raise ValueError("manifest")
    for name, sha in src["sources"].items():
        if digest((ROOT/name).read_bytes()) != sha:
            raise ValueError(name)
    raw, pred, obs = (get(folder/(k+".json.gz")) for k in ("paths", "forecasts", "observations"))
    worlds = raw["worlds"]
    trace, active, quiet = (np.array(raw[k]) for k in ("trace", "active", "quiet"))
    if worlds != panel() or encode(observations(trace)) != encode(obs):
        raise ValueError("observation seal")
    b, seed, v, p = unpack(worlds)
    par = params(b, v, p)
    c0 = capital(start(seed, False)[:, None], par[0])[:, 0, 0]
    for item in pred["arms"].values():
        if encode(summary(np.array(item["states"]), par, c0)) != encode(item["metric"]):
            raise ValueError("projected score")
    if encode(shortcuts(pred["arms"]["primary"], b, obs["primary"])) != encode(pred["simple"]):
        raise ValueError("controls")
    check, paths = integrate(b, seed, v, p)
    _, rest = integrate(b, seed, v, p, probe=False)
    err = max(float(abs(x-y).max()) for x, y in ((trace, check), (active, paths), (quiet, rest)))
    if not np.isfinite(err) or err > 1e-8:
        raise ValueError("reconstruction")
    _, fine = integrate(b, seed, v, p, ticks=80)
    result = grade(worlds, active, pred, par, seed, trace, quiet, fine)
    result["replay_error"] = err
    table = result["actions"]
    value = summary(active[:, :, TIMES], par, c0)["values"]
    for key in ("soft", "response"):
        a = np.array(pred["simple"][key])
        table[key+"_veto"] = performance(np.where(value[np.arange(len(a)), a] > TOL, a, 0), value)
    best = pick(value)
    result["partner_wins"] = np.bincount(best, minlength=4)
    result["by_family"] = {}
    for j in range(3):
        keep = np.array([w["family"] == j for w in worlds])
        result["by_family"][str(j)] = performance(
            np.array(pred["arms"]["primary"]["action"])[keep], value[keep])
    def beats(keys):
        return all(table["primary"]["regret"]+TOL < table[k]["regret"] for k in keys)
    result["gates"]["local_veto"] = beats(("strong_veto", "fast_veto", "drive_veto",
                                          "soft_veto", "response_veto"))
    result["gates"]["added_shortcuts"] = beats(("soft", "response"))
    return result


def run(folder):
    lock = source()
    folder.mkdir(parents=True, exist_ok=False)
    put(folder/"source.json", lock)
    rows = panel()
    b, seed, v, p = unpack(rows)
    par = params(b, v, p)
    trace, low = probe(seed, par)
    put(folder/"observations.json.gz", observations(trace))
    sensor = {k:np.array(a) for k, a in get(folder/"observations.json.gz").items()}
    pred = forecasts(b, seed, sensor)
    pred["simple"] = shortcuts(pred["arms"]["primary"], b, sensor["primary"])
    seal = put(folder/"forecasts.json.gz", pred)
    active, first = branches(trace[:, -1, :13], par, 40, full=True)
    rest, second = probe(seed, par, nudge=False)
    quiet, third = branches(rest[:, -1, :13], par, 40, full=True)
    put(folder/"paths.json.gz", dict(worlds=rows, trace=trace, active=active, quiet=quiet,
                                    minimum_steps=[low, first, second, third]))
    get(folder/"forecasts.json.gz", seal)
    put(folder/"results.json", audit(folder))
    if source() != lock:
        raise ValueError("source changed")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("run", "check"):
        raise SystemExit("usage: python Tools/equal_partners.py run|check DIR")
    target = Path(sys.argv[2]).resolve()
    if sys.argv[1] == "run":
        run(target)
    elif encode(audit(target)) != encode(get(target/"results.json")):
        raise ValueError("summary verification")
    else:
        print("Verified both integrators and all saved decisions")
