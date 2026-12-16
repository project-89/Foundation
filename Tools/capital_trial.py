"""Precommit longer forecasts for new settings before simulating either action."""
from itertools import product
from pathlib import Path
import sys

import numpy as np

from capital_recovery import MODES, TIMES, choices, evaluate, forecast
from exchange_replay import _integrate
from port_study import digest, encode, get, put
from recombination_physics import execute, grid, observations
from recombination_project import ROOT, TIE, altered
from recombination_study import manifest, partners

DOC = ROOT / "docs/audits/capital-recovery"


def settings():
    rows = []
    prior = grid()
    for b, seed, pin, rates in product((1.875, 2.625, 3.375), (1.1, 1.25, 1.55, 1.7),
                                       (.015, .075, .24), ((.025, .7), (.08, .3))):
        pair = len(rows)//2
        rows.extend(dict(b=b, seed=seed, pin=pin, speed=v, pair=pair) for v in rates)
    for name in ("b", "seed", "pin", "speed"):
        if {w[name] for w in rows} & {w[name] for w in prior}:
            raise ValueError("reused settings")
    return [rows[i] for i in np.random.default_rng(25019).permutation(len(rows))]


def source():
    lock = manifest()
    for name in (Path(__file__).resolve(), ROOT/"Tools/capital_recovery.py",
                 ROOT/"Tools/capital_recount.py", DOC/"protocol.md"):
        lock["sources"][str(name.relative_to(ROOT))] = digest(name.read_bytes())
    lock["pre_run_bundle_sha256"] = digest(encode(lock["sources"]))
    return lock


def report(guess, event, mate):
    guess = np.asarray(guess, bool)
    tp = int(sum(event & guess))
    fp = int(sum(~event & guess))
    fn = int(sum(event & ~guess))
    split = (np.arange(len(event)) < mate) & (event != event[mate])
    hit = (guess == event)
    return dict(hit=tp, false=fp, missed=fn, correct=int(sum(hit)),
                precision=tp/max(tp+fp, 1), recall=tp/max(tp+fn, 1),
                opposite=int(sum(split)), both=int(sum(split & hit & hit[mate])))


def grade(worlds, pred, paths):
    mate = partners(worlds)
    b = np.array([w["b"] for w in worlds])
    raw = np.asarray(paths)
    if raw.shape != (2, 144, 49, 8) or not np.array_equal(raw[0], raw[0, mate]):
        raise ValueError("panel or hold")
    metrics = evaluate(raw[0][:, TIMES], raw[1][:, TIMES], b)
    outcome = choices(metrics)
    goal = outcome["joint"]
    u = raw[1]
    x, y, _, old, new = u[:, -1, :5].T
    exchange = ((np.maximum(np.cos(x), 0)**2 < .01) & (old < .25*u[:, 0, 3]) &
                (np.minimum(np.cos(x), 0)**2*np.sin(y) > 2/3) &
                (new > u[:, :-1, 4].min(axis=1)+TIE))
    for record in pred.values():
        reconstructed = evaluate(*np.asarray(record["states"]), b)
        if (encode(reconstructed) != encode(record["metric"]) or
                encode(choices(reconstructed)) != encode(record["choice"])):
            raise ValueError("forecast reconstruction")
    base = pred["living"]["choice"]
    tests = {k: r["choice"]["joint"] for k, r in pred.items()}
    if not np.array_equal(tests["swap"], np.asarray(base["joint"])[mate]):
        raise ValueError("swap control")
    tests.update({k: base[k] for k in ("early", "early_force", "trend", "mechanical")})
    tests.update(keep=np.zeros_like(goal), release=np.ones_like(goal))
    table = {k: report(d, goal, mate) for k, d in tests.items()}
    absolute = report(base["absolute"], outcome["absolute"], mate)
    main = table["living"]
    def beats(keys):
        return all(main["correct"] > table[k]["correct"] for k in keys)

    # Independent numerical implementation. Never replace the primary labels.
    again, minimum = _integrate(worlds, 40)
    fine, minimum_half = _integrate(worlds, 80)
    err = float(abs(again-raw).max())
    if err > 1e-8:
        raise ValueError("integration mismatch")
    refined = evaluate(fine[0][:, TIMES], fine[1][:, TIMES], b)
    check = choices(refined)
    def net(m):
        return np.array(m["release"])[:, -1, 0]-np.array(m["hold"])[:, 0, 0]
    predicted = net(pred["living"]["metric"])
    return dict(total=len(worlds), events=int(sum(goal)), absolute=int(sum(outcome["absolute"])),
                mechanical=int(sum(outcome["mechanical"])), early=int(sum(outcome["early"])),
                actual_exchanges=int(sum(goal & exchange)), absolute_forecast=absolute,
                joint_forecasts=table, mean_net_error=float(abs(net(metrics)-predicted).mean()),
                gains=net(metrics)[goal], active_pairs=[w["pair"] for i, w in enumerate(worlds) if goal[i]],
                verification=dict(max_error=err, min_increments=[minimum, minimum_half],
                                  half_net_error=float(abs(net(metrics)-net(refined)).max()),
                                  sign_changes={k: int(sum(outcome[k] != check[k]))
                                                for k in ("absolute", "mechanical", "joint")}),
                gates=dict(opportunity=bool(sum(goal) >= 8 and main["opposite"] >= 6
                                            and np.all(exchange[goal])),
                           discrimination=bool(main["precision"] >= .75 and main["recall"] >= .75
                                              and main["opposite"] >= 6
                                              and main["both"] >= .75*main["opposite"]),
                           benefit=beats(("early", "early_force", "trend", "mechanical",
                                          "keep", "release", "blind", "swap")),
                           feedback=beats(("fixed",)),
                           precision=bool(table["rounded"]["precision"] >= .75
                                          and table["rounded"]["recall"] >= .75)))


def audit(folder):
    lock = get(folder/"source.json")
    if digest(encode(lock["sources"])) != lock["pre_run_bundle_sha256"]:
        raise ValueError("bundle")
    for name, h in lock["sources"].items():
        if digest((ROOT/name).read_bytes()) != h:
            raise ValueError(name)
    plant = get(folder/"paths.json.gz")
    worlds = plant["worlds"]
    if worlds != settings() or encode(observations(worlds)) != encode(get(folder/"readings.json.gz")):
        raise ValueError("panel or observation")
    return grade(worlds, get(folder/"forecast.json.gz"), plant["states"])


def run(folder):
    lock = source()
    folder.mkdir(parents=True, exist_ok=False)
    put(folder/"source.json", lock)
    worlds = settings()
    put(folder/"readings.json.gz", observations(worlds))
    obs = get(folder/"readings.json.gz")
    swap = altered(obs, partners(worlds), sham=False)
    pred = {k: forecast(swap if k == "swap" else obs, k) for k in MODES}
    seal = put(folder/"forecast.json.gz", pred)
    states, checks = zip(*(execute(worlds, active) for active in (False, True)))
    put(folder/"paths.json.gz", dict(worlds=worlds, states=states, checks=checks))
    get(folder/"forecast.json.gz", seal)
    put(folder/"results.json", audit(folder))
    if source() != lock:
        raise ValueError("source changed")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("run", "check"):
        raise SystemExit("usage: python Tools/capital_trial.py run|check DIR")
    target = Path(sys.argv[2]).resolve()
    if sys.argv[1] == "run":
        run(target)
    elif encode(audit(target)) != encode(get(target/"results.json")):
        raise ValueError("decision reconstruction")
    else:
        print("Verified observations, forecasts, paths, capital and all reported decisions")
