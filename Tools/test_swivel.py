"""Artificial off-panel fixtures. No mechanism choice or parameter search."""
from itertools import permutations

import numpy as np

from alternate_swivel import integrate
from free_latch import field, initial
from latch_outcomes import targets, evaluate
from port_study import encode
from reversible_swivel import ARMS, CORE, motor, rate, seat
from swivel_results import assess
from swivel_study import decision, reference, unpack


def test():
    loads = list(permutations((.04, .19, .37)))
    rows = [dict(seed=1.39, b=3.23, before=list(loads[0]), p=list(p), unchanged=p == loads[0],
                 v=[1.25, .69, 1.04]) for p in loads]
    seed, par, _ = unpack(rows)
    batch = decision(rows, 40, ARMS)
    start = np.array(batch["runs"]["memory"]["states"])[:, 0]
    assert (start == start[:1]).all() and np.all(seat(start[:, :3]) > 0)
    np.testing.assert_allclose(rate(start, par, "approach")[:, :16], field(start[:, :16], par))
    d = start[:, :3]
    s = np.sin(start[:, 5:8])
    m = start[:, 16:]
    np.testing.assert_allclose(motor(d, s, m+.32), motor(d, s, m), atol=2.e-15)
    np.testing.assert_allclose(motor(d, s, m)[:, [2, 0, 1]],
        motor(d[:, [2, 0, 1]], s[:, [2, 0, 1]], m[:, [2, 0, 1]]), atol=2.e-15)
    r = np.sqrt(2./3.*(d**2).sum(axis=1))
    np.testing.assert_allclose((2./3.)*(d*motor(d, s, m)).sum(axis=1)/r, 1-r, atol=2.e-15)
    for k in CORE:
        endpoint = batch["runs"][k]["states"][:, -1]
        np.testing.assert_allclose(integrate(start, *par, mode=k), endpoint, rtol=0, atol=1e-7)
    c0 = evaluate(initial(seed)[:, None], par)[0][:, 0, 0]
    ref = targets(reference(batch, par), par, c0)
    result = assess(batch, rows, par, start, ref, c0)
    encode(result)
    print("Off-panel geometry, intervention, symmetry, continuation and endpoint checks passed")


if __name__ == "__main__":
    test()
