"""A fresh organism at P0 for the continuation tool (post hoc): built as the ladder built L16_106_t0's (the run's own
recorded extra, seed 106, noise tag 0; gate.make_organism, no hooks), pickled before any trial.
usage: mk_p0.py RUN.json SEED K DEPTH OUT_P0.pkl"""
import json
import os
import pickle
import sys

SNAP = "/Users/parzival/workspace/foundation-runs/run-5b55b83a2/experiments/lm_core/organism/studies"
sys.path = [os.path.join(SNAP, "d1213_law")] + sys.path[1:]
import run_probe as rp  # noqa: E402
from lm_core.organism import gate  # noqa: E402

run = json.load(open(sys.argv[1]))
seed, K, depth, out = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
extra = dict(run["extra"])
tag = int(extra.pop("noise_tag", 0))
world, fillers = rp.hw.make_history_world(seed, K, depth, 2, width=64)
assert gate.make_organism.__module__.endswith("gate"), gate.make_organism
org = gate.make_organism(dict(rp.hw.CORE, **extra), world, seed, tag)
pickle.dump(org, open(out, "wb"), protocol=pickle.HIGHEST_PROTOCOL)
print("pickled a fresh organism:", out, "noise tag", tag, "registers", org.body.registers)
