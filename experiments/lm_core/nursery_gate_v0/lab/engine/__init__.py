"""The Living Substrate Lab's engine (lab/README.md).

It records the nursery organism's life with a passive probe, keeps runs in a store, computes the canon's observables,
and runs live sessions. It imports the organism the experiments run (v15, w1, world1); it never keeps a copy of the
physics, so what the lab shows is what the tests measure.
"""

import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

LAB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NG = os.path.dirname(LAB)                      # experiments/lm_core/nursery_gate_v0
V15 = os.path.join(NG, "v15")
RUNS = os.environ.get("LAB_RUNS", os.path.join(LAB, "runs"))

for _p in reversed((V15, NG, os.path.join(NG, "v09"))):   # the order v15's own scripts use
    if _p not in sys.path:
        sys.path.insert(0, _p)
