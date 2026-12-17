"""Off-panel symmetry, null, state-seam and analytic fixtures. No benchmark configurations."""
import numpy as np

from free_latch import field, initial, reroute, trajectory
from independent_latch import integrate
from latch_grade import summarize
from latch_outcomes import evaluate, forks, ordering, snapshot


def check():
    seed = np.array([1.47, 1.47])
    b = np.full(2, 3.23)
    v = np.array([[.61, .99, 1.17]]*2)
    p = np.array([[.03, .12, .04], [.03, .12, .36]])
    par = b, v, p
    s = initial(seed)
    test = s.copy()
    test[:, :3] = [[.65, -.28, -.37], [-.24, -.38, .62]]
    test[:, 3:8] = [.22, -.13, .4, .16, .05]
    force = field(test, par)
    # With fixed orientation and no active hub damping, configuration rates
    # are the contact potential gradient times their diagonal mobilities.
    def energy(q):
        return evaluate(q[:, None], par)[1][:, 0]
    fd = np.stack([(energy(test+dx)-energy(test-dx))/2e-6 for dx in np.eye(16)*1e-6], axis=1)
    check_w = force[:, 4]-(.25-2*test[:, 4]**2)*test[:, 4]
    grad = np.column_stack((check_w, force[:, 5:8]/v,
                            2*force[:, 8:]*np.column_stack((np.ones(2), .8*np.ones(2),
                                                  np.tile(b[:, None], (1,3)), np.full((2,3), 4/3)))))
    err = float(abs(fd[:, [3, *range(5,16)]]-grad).max())
    if err > 2.e-8:
        raise ValueError(err)
    if not np.array_equal(field(s, par)[0], field(s, par)[1]):
        raise ValueError("initial derivative leaked pin")
    for i in range(3):
        x = np.array([[.4, -.5, .3], [.7, .5, .1]])
        def size(k):
            return np.linalg.norm(x-reroute(x, (k, i)), axis=1)
        np.testing.assert_allclose(size("sham"), size("silence"), atol=1e-14)
        np.testing.assert_allclose(field(test, par, ("sham", i)), force, atol=1e-14)
    live = trajectory(seed, par)
    np.testing.assert_allclose(integrate(s, *par, steps=960), snapshot(live, 48), atol=1e-9, rtol=0)
    off = trajectory(seed, par, mode="off")
    assert not off["choice"].any()
    perm = [2, 0, 1]
    rep = trajectory(seed, (b, v[:, perm], p[:, perm]))
    np.testing.assert_allclose(rep["states"][:, :, :3], live["states"][:, :, perm], atol=1e-10)
    fixture = dict(living=live, off=off, frozen=live, quiet=live)
    for kind in ("sham", "silence", "swap"):
        for j in range(3):
            fixture[kind+str(j)] = live
    worlds = [dict(pair=0, variant=j, changed=2) for j in range(2)]
    branches = {str(t):forks(snapshot(live,t), par, t, 20) for t in (.5, 1.5)}
    c0 = evaluate(s[:, None], par)[0][:, 0, 0]
    summarize(worlds, par, fixture, branches, c0)
    x = np.array([[1.,2.,3.],[2.,3.,1.]])
    assert ordering(x, x, np.array([1,2]))["unchosen"]["accuracy"] == 1
    assert ordering(x, -x, np.array([1,2]))["all_pairs"]["accuracy"] == 0
    print("Off-panel checks passed. Gradient error", err)


if __name__ == "__main__":
    check()
