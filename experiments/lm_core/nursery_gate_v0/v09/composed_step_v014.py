#!/usr/bin/env python3
"""Fresh-process step of the v0.14 suites. argv: SPEC_JSON IN_PATH [OUT_PATH].
SPEC: {"mode": "trainB" | "eval", "seed": int, "per_cue": int, "n_a": int (default 6), "n_b": int (default 6),
       "sets": ["A", "B"] (eval), "streams": [9, 10] (trainB)}.
Loads (organism checkpoint bytes, pickled learner) written by a terminated process. The world is rebuilt with the SAME
(seed, n_a, n_b) as the calling suite (the rule draw depends on the pool size). trainB: evaluates A pooled (the restart
retention), trains set B, evaluates A and B pooled, writes the new state to OUT. eval: evaluates the listed sets pooled.
Prints one JSON line. Learner classes are imported by pickle from HERE."""
import json, os, pickle, sys
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(v, "1")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.append(os.path.join(os.path.dirname(HERE), "v15"))   # v0.15 learners (python -I ignores PYTHONPATH)
import numpy as np  # noqa: E402
import gate_v092 as GR  # noqa: E402
from world1 import make_bandit_world  # noqa: E402
import organism_w1 as ow  # noqa: E402

KEYS = {"A": [0, 100, 101, 102, 103], "B": [1, 200, 201, 202, 203]}


def pooled(lr, org, world, which):
    res = [GR.G.evaluate(lr, org, world, which, k) for k in KEYS[which]]
    per = {str(c): float(np.mean([r[1][c] for r in res])) for c in res[0][1]}
    return float(np.mean([r[0] for r in res])), per


if sys.argv[1] in ("trainB", "eval"):                 # legacy argv (first d84 jobs): MODE IN SEED PER_CUE [OUT]
    spec = {"mode": sys.argv[1], "seed": int(sys.argv[3]), "per_cue": int(sys.argv[4])}
    sys.argv = [sys.argv[0], json.dumps(spec), sys.argv[2]] + sys.argv[5:]
spec = json.loads(sys.argv[1])
blob = pickle.load(open(sys.argv[2], "rb"))
org = ow.Organism.from_checkpoint(blob["org"]); lr = pickle.loads(blob["lr"])
seed, per_cue = int(spec["seed"]), int(spec.get("per_cue", 96))
world = make_bandit_world(seed, n_a=int(spec.get("n_a", 6)), n_b=int(spec.get("n_b", 6)))
out = {"pid": os.getpid(), "learner_class": type(lr).__name__}
if spec["mode"] == "trainB":
    s1, s2 = spec.get("streams", [9, 10])
    out["A_restart"], out["A_restart_per_cue"] = pooled(lr, org, world, "A")
    GR.G.train(lr, org, world, world.cues("B"), per_cue, np.random.default_rng([seed, s1]),
               np.random.default_rng([seed, s2]), False)
    out["A_after_B"], out["A_after_B_per_cue"] = pooled(lr, org, world, "A")
    out["B_after_B"], _ = pooled(lr, org, world, "B")
    pickle.dump({"org": org.checkpoint_bytes(), "lr": pickle.dumps(lr, protocol=5)}, open(sys.argv[3], "wb"), protocol=5)
elif spec["mode"] == "eval":
    for which in spec.get("sets", ["A", "B"]):
        out[which], out[f"{which}_per_cue"] = pooled(lr, org, world, which)
else:
    raise SystemExit(f"unknown mode {spec['mode']}")
print(json.dumps(out))
