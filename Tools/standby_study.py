"""Reproduce the old contact, fund live trajectories, seal, then value forced alternatives."""
from pathlib import Path
import platform
import sys

import numpy as np
import scipy

from alternate_standby import integrate
from free_latch import initial
from latch_outcomes import evaluate
from port_study import digest, encode, get, git, put
from recombination_project import ROOT, METRIC
from reversible_swivel import SAMPLES, approach, seat
from standby_power import arms, name, run_arm, PRIMARY, FRACTIONS, WINDOW, OBS
from standby_results import DELAYS, forced, forced_summary, summarize
from swivel_study import panel, unpack

DOC = ROOT/"docs/audits/viable-alternatives"
PREV = DOC.parent/"reversible-choice"
NAMES = ("StandbyPower.lean", "alternate_standby.py", "standby_power.py",
         "standby_results.py", "standby_study.py", "test_standby.py", "alternate_swivel.py",
         "reversible_swivel.py", "swivel_results.py", "swivel_study.py", "free_latch.py",
         "latch_outcomes.py", "partner_physics.py", "recombination_project.py", "port_study.py")


def source():
    if git("status", "--porcelain", "--untracked-files=all"):
        raise ValueError("clean working tree required")
    files = [DOC/"protocol.md", DOC/"PRIOR_ART.md", METRIC,
             PREV/"motions.json.gz", PREV/"alternatives.json.gz", *(ROOT/"Tools"/n for n in NAMES)]
    inputs = {str(p.relative_to(ROOT)):digest(p.read_bytes()) for p in files}
    return dict(head=git("rev-parse", "HEAD"), sources=inputs, pre_run_bundle_sha256=digest(encode(inputs)),
                python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__)


def prepare(rows, ticks):
    seed, par, before = unpack(rows)
    prep = approach(seed[::6], (par[0][::6], par[1][::6], before[::6]), ticks)
    return np.repeat(prep["prefix"][:, -1], 6, axis=0)


def probe_key(t, f):
    return name(str(t), f)


def probe(stay, par, fine):
    levels = (0., PRIMARY, 1.) if fine else (0., *FRACTIONS)
    return {probe_key(t, f):forced(stay, par, t, f, stay["ticks"])
            for t in DELAYS for f in levels}


def audit(folder):
    lock = get(folder/"source.json")
    hashes = lock["sources"]
    if digest(encode(hashes)) != lock["pre_run_bundle_sha256"]:
        raise ValueError("source seal")
    for f, h in hashes.items():
        if digest((ROOT/f).read_bytes()) != h:
            raise ValueError(f)
    runs = get(folder/"motions.json.gz")
    archive = get(PREV/"motions.json.gz")
    rows = runs["rows"]
    if rows != panel() or rows != archive["rows"]:
        raise ValueError("settings")
    seed, par, _ = unpack(rows)
    c0 = evaluate(initial(seed)[:, None], par)[0][:, 0, 0]
    anchors = get(PREV/"alternatives.json.gz")
    interventions = get(folder/"probes.json.gz")
    numeric = get(folder/"adaptive.json.gz")
    results = {}
    for key in ("primary", "fine"):
        current = runs[key]
        start = np.asarray(current["start"])
        prior = archive[key]
        np.testing.assert_array_equal(start, np.repeat(np.asarray(prior["preparation"]["prefix"])[:, -1], 6, 0))
        arms_now = current["arms"]
        for policy, old in (("passive", "memory"), ("stay", "fixed"), ("frozen", "frozen")):
            if policy in arms_now:
                for field in ("states", "events"):
                    np.testing.assert_array_equal(arms_now[policy][field], prior["runs"][old][field])
        cap, f = evaluate(np.array(anchors[key])[:, :1, -1], par)
        anchor = cap[:, 0, 0], f[:, 0]
        report = summarize(arms_now, rows, par, start, anchor, c0, key == "fine")
        report["probes"] = forced_summary(interventions[key], par, anchor, c0,
                                           report["records"]["stay"]["margin"])
        report["gates"]["available"] = all(
            report["probes"][probe_key(t, PRIMARY)]["free"]["useful"] >=
            report["probes"][probe_key(t, 0.)]["free"]["useful"]+12 for t in DELAYS)
        report["gates"]["affordable"] = all(
            report["probes"][probe_key(t, PRIMARY)]["paid"]["useful"] >=
            report["probes"][probe_key(t, 0.)]["paid"]["useful"]+12 for t in DELAYS)
        if key == "primary":
            errors = {}
            for k, a in numeric.items():
                actual = np.asarray(arms_now[k]["states"])[:, [SAMPLES.index(t) for t in OBS]]
                ref = np.asarray(a)
                gap = abs(actual-ref)
                if not np.isfinite(gap).all():
                    raise ValueError("nonfinite reference")
                errors[k] = dict(max_error=gap.max(), rms=np.sqrt(np.mean(gap**2)),
                                 endpoint_flips=(seat(actual[:, -1, :3]) != seat(ref[:, -1, :3])).sum())
            report["adaptive"] = errors
        results[key] = report
    results["code_changes"] = {k:(results["primary"]["codes"][k] != code).sum()
                                for k, code in results["fine"]["codes"].items()}
    return results


def run(folder):
    lock = source()
    folder.mkdir(parents=True, exist_ok=False)
    put(folder/"source.json", lock)
    rows = panel()
    _, par, _ = unpack(rows)
    data = dict(rows=rows, times=SAMPLES)
    for key, ticks in (("primary", 40), ("fine", 80)):
        start = prepare(rows, ticks)
        clips = {}
        for policy, f in arms(key == "fine"):
            k = name(policy, f)
            clips[k] = run_arm(start, par, policy, f, ticks)
            print(key, k, flush=True)
        data[key] = dict(start=start, arms=clips)
    seal = put(folder/"motions.json.gz", data)
    get(folder/"motions.json.gz", seal)
    # Alternative branches and prior outcomes are unavailable to the device.
    adaptive = {}
    for policy in ("rivals", "incumbent", "late"):
        k = name(policy, PRIMARY)
        arm = data["primary"]["arms"][k]
        adaptive[k] = integrate(data["primary"]["start"], *par, arm["power"],
                                on=arm["on"], off=arm["on"]+WINDOW)
    put(folder/"adaptive.json.gz", adaptive)
    put(folder/"probes.json.gz", {key:probe(data[key]["arms"]["stay"], par, key == "fine")
                                  for key in ("primary", "fine")})
    put(folder/"results.json", audit(folder))
    if source() != lock:
        raise ValueError("lock changed")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("run", "check"):
        raise SystemExit("usage: python Tools/standby_study.py run|check DIR")
    folder = Path(sys.argv[2]).resolve()
    if sys.argv[1] == "run":
        run(folder)
    elif encode(audit(folder)) != encode(get(folder/"results.json")):
        raise ValueError("summary mismatch")
    else:
        print("Verified source, archived controls, budgets, transitions, numerical checks and scores")
