"""11.159: replay XPB's DEPTH 4 seed 108 run (d369's history_world.py, K = 8, PER_COMBO 384, 64 registers, bank 384)
up to just past its lock-in, which begins between trials 5,450 and 5,550 (blocks of 50: 0.92, 0.68, 0.30). Runs the
snapshot's history_world.py unchanged; the hooks only read. Each target's outcome is checked against the run's training
curve (XPB_H4_108.json), and the first difference is printed. At trials 5,300, 5,400 and 5,450 (the context's learning
call) the organism and the world are saved (pickle). The run stops at trial 5,600. Named probe_trace.py so every lane
counter sees it.
usage: python3 probe_trace.py SNAPSHOT_STUDIES_DIR OUT_DIR XPB_H4_108.json <history_world arguments...>"""
import json
import os
import pickle
import runpy
import sys

import numpy as np

studies, outdir, ref = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]), sys.argv[3]
sys.path.insert(0, os.path.abspath(os.path.join(studies, "../../..")))
from lm_core.organism import gate  # noqa: E402

L = 5
CURVE = np.asarray(json.load(open(ref))["train_curve"], int)
SAVE = {5300 * L: "t5300", 5400 * L: "t5400", 5450 * L: "t5450"}
STOP = 5600 * L
state = {"k": 0, "world": None, "mismatch": None}


def save(org, tag):
    d = org.__dict__
    held = {k: d.pop(k) for k in ("respond", "learn_from_reward") if k in d}
    try:
        with open(os.path.join(outdir, tag + ".pkl"), "wb") as fh:
            pickle.dump({"org": org, "world": state["world"], "k": state["k"]}, fh, protocol=5)
        print(f"saved {tag} at learning call {state['k']}", flush=True)
    except Exception as e:  # noqa: BLE001
        print(f"save {tag} failed: {e!r}", flush=True)
    finally:
        d.update(held)


orgs = []
_make = gate.make_organism


def make(config, world, s, tag):
    org = _make(config, world, s, tag)
    orgs.append(org)
    if len(orgs) > 1:
        return org
    state["world"] = world
    _learn = org.learn_from_reward

    def learn(cue, mask, is_rewarded):
        k = state["k"]
        if k in SAVE:
            save(org, SAVE[k])
        out = _learn(cue, mask, is_rewarded)
        if k % L == L - 1 and state["mismatch"] is None and int(out[1]) != CURVE[k // L]:
            state["mismatch"] = k // L
            print(f"first difference from the run's curve at trial {k // L}", flush=True)
        state["k"] = k + 1
        if k + 1 >= STOP:
            print(f"stopping at learning call {k + 1}; first difference: {state['mismatch']}", flush=True)
            sys.stdout.flush()
            os._exit(0)
        return out

    org.learn_from_reward = learn
    return org


gate.make_organism = make
os.makedirs(outdir, exist_ok=True)
os.chdir(os.path.join(studies, "d377_exact_claims"))
sys.argv = ["history_world.py"] + sys.argv[4:]
runpy.run_path("../d369_history/history_world.py", run_name="__main__")
