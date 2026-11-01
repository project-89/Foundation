"""11.159 (c): replay XPB's K = 32 seed 105 run (context_world_k.py, PER_COMBO 512, 128 registers, bank 768) up to just
past its local break, which begins between trials 29,720 and 29,925 (the eight contexts of class 3 then fail on target
32 for the rest of training). Runs the snapshot's context_world_k.py unchanged; the hooks only read. Each target's
outcome is checked against the run's training curve (XPB_K32_105.json), and the first difference is printed. At trials
29,000, 29,500 and 29,700 (the context's learning call) the organism and the world are saved (pickle). The run stops at
trial 30,100. Named probe_trace.py so every lane counter sees it.
usage: python3 probe_trace.py SNAPSHOT_STUDIES_DIR OUT_DIR XPB_K32_105.json <context_world_k arguments...>"""
import json
import os
import pickle
import runpy
import sys

import numpy as np

studies, outdir, ref = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]), sys.argv[3]
sys.path.insert(0, os.path.abspath(os.path.join(studies, "../../..")))
from lm_core.organism import gate  # noqa: E402

L = 2
CURVE = np.asarray(json.load(open(ref))["train_curve"], int)
SAVE = {29000 * L: "t29000", 29500 * L: "t29500", 29700 * L: "t29700"}
STOP = 30100 * L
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
        if k % L == 1 and state["mismatch"] is None and int(out[1]) != CURVE[k // L]:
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
sys.argv = ["context_world_k.py"] + sys.argv[4:]
runpy.run_path("../d326_context_scale/context_world_k.py", run_name="__main__")
