"""Off-panel checks, no benchmark evaluations or choice of settings."""
import numpy as np

from alternate_standby import integrate
from free_latch import initial
from latch_outcomes import evaluate
from reversible_swivel import SAMPLES, swivel
from standby_power import allocate, inject, name, run_arm, FRACTIONS, PRIMARY, POLICIES
from standby_results import charge, forced, forced_summary
from swivel_results import history


def test():
    b, seed = np.full(2, 3.3), np.array([1.53, 1.61])
    v = np.array([[1.11, .78, 1.22], [1.12, .78, .56]])
    p = np.array([[.09, .21, .32], [.03, .04, .06]])
    par = b, v, p
    s = np.column_stack((initial(seed), np.zeros((2, 3))))
    s[:, :3] = np.array([[1., -.5, -.5], [-.5, 1., -.5]])
    s[:, 5:8] = [.3, .38, .28]
    s[:, 10:13] *= np.array([[.75, .89, 1.], [.82, .91, .81]])
    for f in FRACTIONS:
        cost = allocate(s, b, "rivals", f).sum(axis=1)
        for policy in POLICIES:
            power = allocate(s, b, policy, f)
            np.testing.assert_allclose(power.sum(axis=1), cost, atol=1.e-14)
            q = s.copy()
            inject(q, 3*power/(40*b[:, None]))
            np.testing.assert_allclose(b[:, None]*(q[:, 10:13]**2-s[:, 10:13]**2)/6,
                                       power/80, atol=1.e-14)
    base = run_arm(s, par, "passive", None, 40)
    np.testing.assert_array_equal(swivel(s, par, "memory", 40)["states"], base["states"])
    for policy, onset in (("rivals", 0), ("late", 8)):
        arm = run_arm(s, par, policy, PRIMARY, 40)
        history(arm, np.array([1, 2]))
        ref = integrate(s, *par, arm["power"], on=onset, off=onset+16)
        obs = arm["states"][:, [SAMPLES.index(t) for t in (16, 24, 48)]]
        np.testing.assert_allclose(ref, obs, rtol=0, atol=3.e-3)
        np.testing.assert_allclose(arm["spent"], 16*arm["power"].sum(axis=1))
    fixed = run_arm(s, par, "stay", None, 40)
    q = forced(fixed, par, 4, PRIMARY, 40)
    np.testing.assert_allclose(q["states"][:, 0, 2], fixed["states"][:, -1, :16], atol=2.e-4)
    c0 = evaluate(initial(seed)[:, None], par)[0][:, 0, 0]
    rep = forced_summary({name("probe", PRIMARY):q}, par, (c0, c0), c0, c0)
    assert rep and charge(10., 1., 1.) == 0. and charge(10., 1., 1., 0.) > 0.
    print("Off-panel matched work, baseline parity, analytic dormant flow, adaptive and pricing checks passed")


if __name__ == "__main__":
    test()
