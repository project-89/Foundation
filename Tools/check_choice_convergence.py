"""Post-run diagnostic for the frozen decisions. Never replace the primary labels."""
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp

from partner_grade import performance
from partner_physics import TIMES, TOL, capital, params, pick, start, summary
from partner_replay import _field
from partner_trial import unpack
from port_study import get, put


def reference(b, seed, v, p, tol, times=TIMES):
    """Adaptive integration with an exact restart at each prescribed discontinuity."""
    w = params(b, v, p)[0].T[:, None, :]
    mask = np.eye(3, 4, k=1)[:, :, None]

    def run(initial, times):
        def vector(y):
            return _field(y.reshape(initial.shape), w, v.T[:, None, :], p.T[:, None, :],
                          mask[:, :initial.shape[1]])
        sol = solve_ivp(lambda t, y: vector(y)[0].ravel(), (0., times[-1]),
                        initial.ravel(), method="DOP853", t_eval=times, rtol=tol, atol=tol*.01)
        if not sol.success:
            raise ValueError(sol.message)
        return np.stack([np.concatenate((y.reshape(initial.shape), vector(y)[1][None]))
                         for y in sol.y.T]).transpose(3, 2, 0, 1)

    measured = run(start(seed).T[:, None, :], [2.])
    forks = np.repeat(measured[:, 0, -1, :13].T[:, None, :], 4, axis=1)
    forks[0, 1:] = 7*np.pi/12
    return run(forks, times)


def audit(folder):
    raw = get(folder/"paths.json.gz")
    plan = get(folder/"forecasts.json.gz")["arms"]["primary"]
    b, seed, v, p = unpack(raw["worlds"])
    par = params(b, v, p)
    base = capital(start(seed, False)[:, None], par[0])[:, 0, 0]
    # Diagnostic shortcut only. Require projected C to exceed both the old
    # starting level and projected hold. Do not access the future to abstain.
    ends = np.asarray(plan["metric"]["capital"])[:, :, -1, 0].copy()
    ends[:, 0] = np.maximum(ends[:, 0], base)
    simple = pick(ends)
    chosen = np.array(plan["action"])
    primary = summary(np.array(raw["active"])[:, :, TIMES], par, base)["values"]
    coarse = reference(b, seed, v, p, 1e-8)
    fine = reference(b, seed, v, p, 1e-11)
    values = [summary(traces, par, base)["values"] for traces in (coarse, fine)]
    switch = np.flatnonzero(pick(primary) != pick(values[1]))
    return dict(max_state_difference=float(abs(coarse-fine).max()),
                max_margin_difference=float(abs(values[0]-values[1]).max()),
                tolerance_switches=int(sum(pick(values[0]) != pick(values[1]))),
                sign_changes=int(np.count_nonzero((primary > TOL) != (values[1] > TOL))),
                best_changes=switch, primary_changed=primary[switch], reference_changed=values[1][switch],
                accuracy=performance(chosen, values[1]), simple_accuracy=performance(simple, primary),
                simple_changes=np.flatnonzero(simple != chosen), scores=values[1])


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: python Tools/check_choice_convergence.py STUDY NEW_OUTPUT.json")
    put(Path(sys.argv[2]), audit(Path(sys.argv[1])))
