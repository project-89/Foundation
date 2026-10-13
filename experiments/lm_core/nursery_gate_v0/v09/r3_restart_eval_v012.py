#!/usr/bin/env python3
"""Fresh-process side of the v0.12 R3 suites: load (organism checkpoint bytes, pickled learner) from a file written by a
terminated process and evaluate set A POOLED over the 5 registered evaluation draws (keys 0, 100-103). Prints one JSON
line. The learner classes are imported by pickle from HERE (no learner module is imported explicitly)."""
import json, os, pickle, sys
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(v, "1")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import gate_v092 as GR  # noqa: E402
from world1 import make_bandit_world  # noqa: E402
import organism_w1 as ow  # noqa: E402
blob = pickle.load(open(sys.argv[1], "rb")); seed = int(sys.argv[2])
org = ow.Organism.from_checkpoint(blob["org"]); lr = pickle.loads(blob["lr"])
world = make_bandit_world(seed)
res = [GR.G.evaluate(lr, org, world, "A", k) for k in (0, 100, 101, 102, 103)]
per = {str(c): float(np.mean([r[1][c] for r in res])) for c in res[0][1]}
print(json.dumps({"A": float(np.mean([r[0] for r in res])), "per_cue": per, "pid": os.getpid(),
                  "learner_module": type(lr).__module__, "learner_class": type(lr).__name__}))
