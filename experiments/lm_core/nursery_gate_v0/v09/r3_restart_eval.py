#!/usr/bin/env python3
"""Fresh-process side of R3: load (organism checkpoint bytes, pickled learner) from a file written by a terminated
process, and evaluate set A on the registered evaluation draw. Prints one JSON line."""
import json, os, pickle, sys
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(v, "1")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gate_v092 as GR  # noqa: E402
import learners_v011_dev  # noqa: E402,F401  (unpickling needs the learner classes importable)
try:
    import learners_v012_dev  # noqa: E402,F401
except ImportError:
    pass
from world1 import make_bandit_world  # noqa: E402
import organism_w1 as ow  # noqa: E402
blob = pickle.load(open(sys.argv[1], "rb")); seed = int(sys.argv[2])
org = ow.Organism.from_checkpoint(blob["org"]); lr = pickle.loads(blob["lr"])
acc, per = GR.G.evaluate(lr, org, make_bandit_world(seed), "A", 0)
print(json.dumps({"A": acc, "per_cue": {str(k): v for k, v in per.items()}, "pid": os.getpid()}))
