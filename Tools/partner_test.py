"""Off-grid preflight. Exercise both halves of the gate and the decision ruler."""
import numpy as np

from partner_physics import branches, capital, flow, params, pick, probe, score, start
from partner_forecast import forecasts
from partner_grade import grade
from partner_replay import integrate
from partner_trial import measure


def check():
    v = np.array([[.3, .52, .95], [.95, .52, .3]])
    p = np.array([[.12, .03, .19], [.19, .03, .12]])
    b = np.tile([1.3, 2.1, 2.6], (2, 1))
    seed = np.array([1.37, 1.37])
    par = params(b, v, p)
    s = start(seed)
    s[:, 0] = [.61, 2.1]
    s[:, 2:5] = [.23, .13, .72]
    mask = np.array([[0., 1., 0.], [0., 1., 0.]])
    force = flow(s, par, mask)[0]
    fd = np.stack([(flow(s+d, par, mask)[1]-flow(s-d, par, mask)[1])/2e-6
                   for d in np.eye(13)*1e-6], axis=1)
    metric = np.column_stack((np.ones((2, 2)), 1/v, 2*par[0]))
    err = abs(force*metric-fd).max()
    if err > 2e-8:
        raise ValueError(err)
    tests = np.ones((2, 4, 4))
    tests[0, 1, 2] = -.05
    tests[0, 3, 0] = 0.
    tests[1, 1:, 3] = -1.
    if pick(score(tests)).tolist() != [2, 0]:
        raise ValueError("acceptance or rejection")
    trace = probe(seed, par)[0]
    pred = forecasts(b, seed, measure(trace))
    for name, val in (("v", v), ("p", p)):
        if not np.allclose(pred["arms"]["exact"][name], val, atol=1e-9, rtol=0):
            raise ValueError("torque inversion")
    true = branches(trace[:, -1, :13], par, 40, full=True)[0]
    if not np.array_equal(trace[:, -1], true[:, 0, 0]):
        raise ValueError("same-state seam")
    ref, paths = integrate(b, seed, v, p)
    if max(abs(trace-ref).max(), abs(paths-true).max()) > 1e-8:
        raise ValueError("replay")
    fixture = [dict(shape=0, family=0, seed=1.37)]*2
    grade(fixture, true, pred, par, seed, trace, true, paths)
    cap = capital(true[:, :, -1], par[0])
    if not np.allclose(cap[..., 0], cap[..., 1]*cap[..., 2]):
        raise ValueError("capital")
    print("Off-grid checks passed. Maximum derivative error", float(err))


if __name__ == "__main__":
    check()
