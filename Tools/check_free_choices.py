"""Exploratory after the lock. Separate finite-step choice errors from utility errors."""
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp

from free_latch import field, initial, trajectory
from latch_grade import interventions, paired
from latch_outcomes import EPS, evaluate, judge_action, snapshot, targets
from latch_trial import unpack
from port_study import get, put


def adaptive(seed, par):
    start = initial(seed)
    def rhs(t, x):
        return field(x.reshape(start.shape), par).ravel()
    grid = np.arange(1, 961)/20
    sol = solve_ivp(rhs, (0, 48), start.ravel(), t_eval=grid, method="DOP853",
                    rtol=1e-10, atol=1e-12, max_step=.2)
    if not sol.success:
        raise RuntimeError(sol.message)
    states = sol.y.T.reshape(len(grid), *start.shape)
    seats = np.where(states[:, :, :3].max(axis=2) >= .9, states[:, :, :3].argmax(axis=2)+1, 0)
    event = (seats > 0).argmax(axis=0)
    if np.any(seats[-1] == 0) or np.any((seats != 0) & (seats != seats[-1])):
        raise ValueError("missing or competing seats")
    return seats[-1], grid[event], states[[479, 959]].transpose(1, 0, 2)


def recount(folder):
    base = get(folder/"decisions.json.gz")
    worlds, runs = base["worlds"], base["runs"]
    seed, par = unpack(worlds)
    c0 = evaluate(initial(seed)[:, None], par)[0][:, 0, 0]
    main = targets(np.array(get(folder/"continuations.json.gz")["0.5"]), par, c0)
    value = main["value"]
    original = runs["living"]
    old = np.array(original["choice"])
    ids = np.arange(len(old))
    fine = np.array(get(folder/"halfstep.json.gz")["live"]["choice"])
    new, when, later = adaptive(seed, par)
    quarter = {}
    for key in runs:
        if key == "living" or key.startswith(("sham", "silence", "swap")):
            mode = "intact" if key == "living" else (key[:-1], int(key[-1]))
            q = trajectory(seed, par, 80, mode, stop=12)
            if not np.all(q["choice"]) or np.any(q["changes"]):
                raise ValueError(("first crossing not stable through time 12", key))
            quarter[key] = {k:q[k] for k in ("choice", "event", "ticks", "touch")}
            if key == "living":
                quarter[key].update(states=q["states"][:, :121], times=q["times"][:121])
    checks = {}
    for label, choices in (("original", old), ("halfstep", fine),
                           ("quarterstep", quarter["living"]["choice"]), ("adaptive", new)):
        checks[label] = dict(rows_changed=np.flatnonzero(choices != old),
                             vs_adaptive=int(sum(choices != new)), grade=judge_action(choices, value))
    ctrl = interventions(quarter, value, par)
    pairs = paired(worlds, quarter, value, par)
    small = {k:{name:p[name] for name in ("choice", "event", "touch")} for k, p in quarter.items()}

    def success(paths):
        cap, f = evaluate(paths, par)
        c = cap[..., 0]
        hold_c, hold_f = main["C"][:, 0, -1], main["F"][:, 0, -1]
        gains = np.column_stack((c[:, 1]-c0, c[:, 1]-hold_c, c[:, 1]-c[:, 0], f[:, 1]-hold_f))
        return dict(positive=int((gains.min(axis=1) > EPS).sum()),
                    each=(gains > EPS).sum(axis=0), mean_C_ratio=float((c[:, 1]/c0).mean()))
    live = np.stack([snapshot(original, j) for j in (24., 48.)], axis=1)
    response = {}
    for name, packets in (("original", runs), ("quarterstep", quarter)):
        rows = []
        first = np.asarray(packets["living"]["choice"])
        for i in range(3):
            after = np.asarray(packets["silence"+str(i)]["choice"])
            use = (first != i+1) & (first != after)
            rows.extend(value[ids[use], after[use]]-value[ids[use], first[use]])
        response[name] = dict(gains=int(sum(np.asarray(rows) > EPS)),
                              losses=int(sum(np.asarray(rows) < -EPS)), changed=len(rows))
    raw = dict(quarter=small, adaptive_choice=new, seat_times=when, adaptive_states=later)
    return dict(sensitivity=checks, quarter_control=ctrl, quarter_pairs=pairs, unchosen=response,
                realized=dict(original=success(live), adaptive=success(later)), raw=raw)


if __name__ == "__main__":
    put(Path(sys.argv[2]), recount(Path(sys.argv[1])))
