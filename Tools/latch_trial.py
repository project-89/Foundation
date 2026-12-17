"""Seal free behavior and interventions before an observer evaluates imposed continuations."""
from itertools import product
from pathlib import Path
import platform
import sys

import numpy as np
import scipy

from free_latch import initial, trajectory
from latch_grade import summarize
from latch_outcomes import EPS, evaluate, forks, snapshot, targets
from port_study import digest, encode, get, git, put
from recombination_project import ROOT, METRIC
from independent_latch import integrate

DOC = ROOT/"docs/audits/continuous-choice"
TOOLS = ROOT/"Tools"
LANDMARKS = (.5, 1.5)


def panel():
    # Within a pair change only the resistance at the last tip before rotation.
    families = (((.75, 1.05, 1.4), (.02, .07), (.01, .42)),
                ((1.15, 1.15, 1.15), (.035, .12), (.008, .40)),
                ((.48, .92, 1.22), (.12, .06), (.02, .33)),
                ((.95, 1.35, 1.10), (.025, .18), (.015, .28)))
    rows = []
    for b, seed, f, rot in product((2.9, 3.6, 4.3), (1.2, 1.6, 2.), range(4), range(3)):
        v, common, variable = families[f]
        pair = len(rows)//2
        for bit, endpoint in enumerate(variable):
            rows.append(dict(b=b, seed=seed, family=f, rot=rot, pair=pair, variant=bit,
                             v=np.roll(v, rot).tolist(), p=np.roll((*common, endpoint), rot).tolist(),
                             changed=(2+rot)%3))
    return [rows[i] for i in np.random.default_rng(314159).permutation(len(rows))]


def unpack(worlds):
    x = lambda name: np.array([row[name] for row in worlds])
    return x("seed"), (x("b"), x("v"), x("p"))


def source():
    if git("status", "--porcelain", "--untracked-files=all"):
        raise ValueError("clean checkout required")
    names = ("EndogenousChoice.lean", "free_latch.py", "latch_outcomes.py", "latch_trial.py",
             "latch_grade.py", "independent_latch.py", "test_free_latch.py",
             "partner_physics.py", "recombination_project.py", "port_study.py")
    files = [DOC/"protocol.md", METRIC, *(TOOLS/n for n in names)]
    data = {str(f.relative_to(ROOT)):digest(f.read_bytes()) for f in files}
    return dict(head=git("rev-parse", "HEAD"), sources=data, pre_run_bundle_sha256=digest(encode(data)),
                python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__)


def actions(seed, par, ticks=20):
    runs = dict(living=trajectory(seed, par, ticks),
                frozen=trajectory(seed, par, ticks, freeze=True),
                quiet=trajectory(seed, par, ticks, warm=False),
                off=trajectory(seed, par, ticks, mode="off"))
    for name, i in product(("silence", "swap", "sham"), range(3)):
        runs[name+str(i)] = trajectory(seed, par, ticks, mode=(name, i))
    return runs


def seal_forks(packet, par):
    return {str(t):forks(snapshot(packet, t), par, t, packet["ticks"]) for t in LANDMARKS}


def audit(folder):
    tag = get(folder/"source.json")
    if digest(encode(tag["sources"])) != tag["pre_run_bundle_sha256"]:
        raise ValueError("bundle")
    for name, h in tag["sources"].items():
        if digest((ROOT/name).read_bytes()) != h:
            raise ValueError(name)
    record = get(folder/"decisions.json.gz")
    worlds, runs = record["worlds"], record["runs"]
    if worlds != panel():
        raise ValueError("panel")
    seed, par = unpack(worlds)
    live = runs["living"]
    for name, packet in runs.items():
        if name.startswith(("sham", "swap", "silence")) and not np.array_equal(
                np.asarray(packet["states"])[:, :11], np.asarray(live["states"])[:, :11]):
            raise ValueError("intervention prefix")
    counter = get(folder/"continuations.json.gz")
    c0 = evaluate(initial(seed)[:, None], par)[0][:, 0, 0]
    result = summarize(worlds, par, runs, counter, c0)
    # Independent implementation uses unscaled Bessel functions.
    alt = integrate(initial(seed), *par, steps=960)
    err = float(abs(alt-snapshot(live, 48.)).max())
    for t in LANDMARKS:
        raw = np.asarray(counter[str(t)])
        snap = snapshot(live, t)
        if not np.all(raw[:, :, 0, 3:] == snap[:, None, 3:]):
            raise ValueError("fork changed non-motor state")
        rerun = integrate(raw[:, :, 0].reshape(-1, 16),
                          *(np.repeat(x, 4, axis=0) for x in par),
                          steps=int((48-t)*20), clamp=True)
        err = max(err, float(abs(raw[:, :, 2].reshape(-1, 16)-rerun).max()))
    if not np.isfinite(err) or err > 1e-7:
        raise ValueError(("alternate midpoint", err))
    fine = get(folder/"halfstep.json.gz")
    finer = fine["live"]
    q = targets(np.asarray(counter["0.5"]), par, c0)
    u = targets(np.asarray(fine["counter"]), par, c0)
    result["verification"] = dict(replay_error=err,
        free_flips=int(sum(np.array(live["choice"]) != finer["choice"])),
        opening_sign_flips=int(np.count_nonzero((q["value"] > EPS) != (u["value"] > EPS))),
        best_action_flips=int(sum(q["value"].argmax(axis=1) != u["value"].argmax(axis=1))),
        max_C_change=float(abs(q["C"][:, :, -1]-u["C"][:, :, -1]).max()))
    return result


def run(folder):
    lock = source()
    folder.mkdir(parents=True, exist_ok=False)
    put(folder/"source.json", lock)
    worlds = panel()
    seed, par = unpack(worlds)
    runs = actions(seed, par)
    finer = trajectory(seed, par, 40)
    seal = put(folder/"decisions.json.gz", dict(worlds=worlds, runs=runs, fine_choice=finer["choice"]))
    # No counterfactual or terminal utility is computed above this line.
    put(folder/"continuations.json.gz", seal_forks(runs["living"], par))
    put(folder/"halfstep.json.gz", dict(live=finer, counter=forks(snapshot(finer, .5), par, .5, 40)))
    get(folder/"decisions.json.gz", seal)
    put(folder/"results.json", audit(folder))
    if source() != lock:
        raise ValueError("source changed")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("run", "check"):
        raise SystemExit("usage: python Tools/latch_trial.py run|check DIR")
    target = Path(sys.argv[2]).resolve()
    if sys.argv[1] == "run":
        run(target)
    elif encode(audit(target)) != encode(get(target/"results.json")):
        raise ValueError("decision reconstruction")
    else:
        print("Verified decisions, interventions, outcomes and independent replay")
