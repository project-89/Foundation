"""11.164: replay XPSR's DEPTH 16 seed 105 run (the long world, full training, the rate step) up to just past the start
of its late cascade (a young home for target 8, register 43, takes over from about trial 5,400). Adapted from B8's
replay (ckpt/probe_trace.py); ORIGINAL TEXT FOLLOWS.
11.155 (c): replay B8 up to just past its collapse.

Runs the snapshot's probe_trace2.py unchanged, as B8 did; the hooks only read. On every learning presentation the
home (the register respond returns) is checked against B8's trace, and the first difference is printed. At trials
4100 and 4140 (position 0) and at trial 4149 position 6 the whole organism and the world are saved (pickle), and the
inputs of every learning presentation from trial 4140 to 4152 are saved (the noisy cue, the mask, which reward the
world computes and the oracle class the loop set), so the collapse can be dissected and candidate fixes tried from those states. The run stops at
trial 4170. Named probe_trace.py so every lane counter sees it.
usage: python3 probe_trace.py SNAPSHOT_STUDIES_DIR OUT_DIR B8_TRACE_NPZ <probe_trace2 arguments...>"""
import os
import pickle
import runpy
import sys

import numpy as np

studies, outdir, b8 = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]), sys.argv[3]
sys.path.insert(0, os.path.abspath(os.path.join(studies, "../../..")))
from lm_core.organism import gate  # noqa: E402

L = 17
ONSET = 5400 * L                                    # the learning-call index of trial 4149, position 0
P = np.load(b8)["pres"]
HOMES = P[P[:, 5] == 1, 3].astype(int)               # B8's home at each learning presentation, in order
SAVE = {5000 * L: "t5000", 5300 * L: "t5300", 5400 * L: "t5400"}
REC_FROM, REC_TO, STOP = 5300 * L, 5301 * L, 5450 * L
state = {"k": 0, "home": None, "world": None, "mismatch": None}
inputs = []


def describe(fn):
    """Which reward the world computes for this presentation: (method name, its fixed arguments)."""
    return (fn.__code__.co_names[-1], tuple(int(x) for x in (fn.__defaults__ or ())))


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
    if len(orgs) > 1:                                  # the training organism only
        return org
    state["world"] = world
    _respond, _learn = org.respond, org.learn_from_reward

    def respond(cue, mask, *a, **kw):
        r = _respond(cue, mask, *a, **kw)
        state["home"] = int(r.register)
        return r

    def learn(cue, mask, is_rewarded):
        k = state["k"]
        if k in SAVE:
            save(org, SAVE[k])
        if REC_FROM <= k < REC_TO:
            inputs.append((k, np.array(cue), np.array(mask), describe(is_rewarded), getattr(org, "oracle_class", None)))
        out = _learn(cue, mask, is_rewarded)
        if state["mismatch"] is None and k < len(HOMES) and state["home"] != HOMES[k]:
            state["mismatch"] = (k, state["home"], int(HOMES[k]))
            print(f"first difference from B8 at learning call {k} (trial {k // L}, position {k % L}): home "
                  f"{state['home']}, B8 {int(HOMES[k])}", flush=True)
        state["k"] = k + 1
        if k + 1 == REC_TO:
            with open(os.path.join(outdir, "inputs.pkl"), "wb") as fh:
                pickle.dump(inputs, fh, protocol=5)
            print(f"saved the inputs of learning calls {REC_FROM}-{REC_TO - 1}", flush=True)
        if k + 1 >= STOP:
            print(f"stopping at learning call {k + 1}; first difference: {state['mismatch']}", flush=True)
            sys.stdout.flush()
            os._exit(0)
        return out

    org.respond, org.learn_from_reward = respond, learn
    return org


gate.make_organism = make
os.makedirs(outdir, exist_ok=True)
os.chdir(os.path.join(studies, "d378_long"))
sys.argv = ["probe_trace2.py"] + sys.argv[4:]
runpy.run_path("probe_trace2.py", run_name="__main__")
