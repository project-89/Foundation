"""SPILL DIAGNOSTIC (post hoc, no line; DESIGN 11.214's ladder, L16 106 tag 0). Replays L16_106_t0 (FCXP0K R128, D16,
seed 106, tag 0, 256 per combination) through the snapshot's run_probe.main with read-only recorders, to see why homes
11, 103 and 104 lost their answers between P 160 and P 256 while each served one unit.
Records (training only):
  per learning search: the winner, accepted, familiar;
  per answer write (learn_toward after a reward = "S", weaken_answer after a failure = "F"): the presentation, the
     routed register, the produced action, the lit set the write went to, and the failure's cut;
  every 16 trials: each register's answer block A = C[mouth, units] projected on each action's unit phase code
     (|code^H A|), and its Frobenius norm;
  at P 160 and 208: the organism (deep copy, hooks off) pickled, for counterfactual continuations.
At P 160 and 208 the probe's checkpoint machinery runs, but its evaluation is replaced by the pickle (nothing is
evaluated). VALIDITY: the run's own JSON must equal runs/L16_106_t0.json in every field but seconds (checked at the end).
Named run_probe.py so the ladder driver's worker count includes it; the snapshot's run_probe is imported instead of
this file."""
import copy
import json
import os
import pickle
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SNAP = "/Users/parzival/workspace/foundation-runs/run-5b55b83a2/experiments/lm_core/organism/studies"
sys.path = [os.path.join(SNAP, "d1213_law")] + [p for p in sys.path[1:] if os.path.abspath(p or ".") != HERE]
import run_probe as rp  # noqa: E402  (the snapshot's)

assert os.path.dirname(os.path.abspath(rp.__file__)) == os.path.join(SNAP, "d1213_law"), rp.__file__
SMOKE = os.environ.get("DIAG_SMOKE") == "1"       # the twin's setting: seed 105, D4, 16 per combination
SEED, K, DEPTH, PER = (105, 8, 4, 16) if SMOKE else (106, 8, 16, 256)
CKS = "8,12" if SMOKE else "160,208"
L = DEPTH + 1
N_PRES = 16 * PER * L
if SMOKE:
    HERE = os.path.join(HERE, "smoke")
    os.makedirs(HERE, exist_ok=True)
OUT = os.path.join(HERE, "smoke.json" if SMOKE else "L16_106_t0_diag.json")
REF = ("/Users/parzival/workspace/foundation-runs/d1213/twin/probed.json" if SMOKE
       else "/Users/parzival/workspace/foundation-runs/d1213/runs/L16_106_t0.json")
MINE = ("_finish_search", "_lit_registers", "learn_toward", "weaken_answer")    # respond is in rp.HOOKS
rec = {"search": [], "writes": [], "snap_P": [], "snap": [], "pickles": []}
st = {"p": 0, "kind": None, "lit": None}         # p: training presentations begun (respond calls with learn=True)


def answer_block(org):
    body, C = org.body, org.body.C
    mouth = np.asarray(org._mouth_units)
    codes = np.exp(1j * np.asarray(org.action_codes, float))
    codes = codes / np.linalg.norm(codes, axis=1, keepdims=True)
    out = np.zeros((body.registers, codes.shape[0] + 1), np.float32)
    for m in range(body.registers):
        A = C[np.ix_(mouth, body.register_units(m))]
        out[m, :-1] = np.linalg.norm(codes.conj() @ A, axis=1)
        out[m, -1] = np.linalg.norm(A)
    return out


def install(org):
    f_respond, f_search, f_lit, f_toward, f_weaken = (org.respond, org._finish_search, org._lit_registers,
                                                      org.learn_toward, org.weaken_answer)

    def respond(cue, mask, learn=True, rng=None):
        if learn:
            p = st["p"]
            if p < N_PRES and p % (16 * L) == 0:
                rec["snap_P"].append(p // L / 16.0)
                rec["snap"].append(answer_block(org))
            st["p"] = p + 1
        return f_respond(cue, mask, learn, rng)

    def _finish_search(winner, accepted, quench, samples, resets, familiar):
        p = st["p"] - 1                                  # the presentation this search belongs to (a refile repeats it)
        if p < N_PRES:
            rec["search"].append((p, int(winner), int(bool(accepted)), int(bool(familiar))))
        return f_search(winner, accepted, quench, samples, resets, familiar)

    def _lit_registers():
        lit = f_lit()
        if st["kind"] is not None:
            st["lit"] = list(lit)
        return lit

    def learn_toward(cue, mask, target_code, after_success):
        st["kind"], st["lit"] = "S", None
        try:
            return f_toward(cue, mask, target_code, after_success)
        finally:
            if st["p"] <= N_PRES and org.last_search_accepted:
                rec["writes"].append((st["p"] - 1, "S" if after_success else "s", int(org.current_register),
                                      int(org._produced_action), tuple(st["lit"] or ()), 0.0))
            st["kind"], st["lit"] = None, None

    def weaken_answer():
        st["kind"], st["lit"] = "F", None
        cut = getattr(org, "_phys_cut", None)
        try:
            return f_weaken()
        finally:
            if st["p"] <= N_PRES and org.last_search_accepted:
                rec["writes"].append((st["p"] - 1, "F", int(org.current_register), int(org._produced_action),
                                      tuple(st["lit"] or ()), float(cut) if cut is not None else -1.0))
            st["kind"], st["lit"] = None, None

    org.respond, org._finish_search, org._lit_registers, org.learn_toward, org.weaken_answer = (
        respond, _finish_search, _lit_registers, learn_toward, weaken_answer)


real_make = rp.gate.make_organism


def make(config, world, s, tag):
    org = real_make(config, world, s, tag)
    install(org)
    return org


COPIES = set()                                      # ids of the checkpoint copies (only those are pickled)
real_eval = rp.evaluate_copy


def copy_without_hooks(org):
    saved = {k: org.__dict__.pop(k) for k in rp.HOOKS + MINE if k in org.__dict__}
    try:
        ev = copy.deepcopy(org)
    finally:
        org.__dict__.update(saved)
    COPIES.add(id(ev))
    return ev


def pickle_instead(ev, world, fillers, seed, combos, contexts, targets, codes, trace):
    if id(ev) not in COPIES:                         # the run's own final evaluation: main's, untouched
        return real_eval(ev, world, fillers, seed, combos, contexts, targets, codes, trace)
    COPIES.discard(id(ev))
    P = st["p"] // L / 16.0
    path = os.path.join(HERE, f"org_P{int(round(P))}.pkl")
    try:
        with open(path, "wb") as fh:
            pickle.dump(ev, fh, protocol=pickle.HIGHEST_PROTOCOL)
        rec["pickles"].append((P, path, os.path.getsize(path)))
        print(f"pickled the organism at P {P}: {os.path.getsize(path) / 1e6:.0f} MB", flush=True)
    except Exception as e:                                   # noqa: BLE001  (reported; the run goes on)
        rec["pickles"].append((P, f"FAILED: {e!r}", 0))
        print(f"pickle at P {P} failed: {e!r}", flush=True)
    dummy = {"context": -1.0, "target": -1.0, "by_combo": {}}
    return dummy, dummy, dummy, {str(t): [] for t in targets}


rp.gate.make_organism = make
rp.fresh_copy = copy_without_hooks
rp.evaluate_copy = pickle_instead
X = open("/Users/parzival/workspace/foundation-runs/d1213/fcxp0k_r128.json").read()
sys.argv = ["run_probe.py", str(SEED), str(K), str(DEPTH), OUT, str(PER), X, CKS]
rp.main()

s = np.array(rec["search"], np.int64)
w = rec["writes"]
lit_len = np.array([len(x[4]) for x in w], np.int64)
lit_flat = np.array([m for x in w for m in x[4]], np.int64)
np.savez_compressed(os.path.join(HERE, "spill.npz"), search=s,
                    w_pres=np.array([x[0] for x in w], np.int64), w_kind=np.array([x[1] for x in w]),
                    w_reg=np.array([x[2] for x in w], np.int64), w_act=np.array([x[3] for x in w], np.int64),
                    w_cut=np.array([x[5] for x in w], np.float64), w_litlen=lit_len, w_lit=lit_flat,
                    snap_P=np.array(rec["snap_P"]), snap=np.array(rec["snap"]))
json.dump({"pickles": rec["pickles"]}, open(os.path.join(HERE, "pickles.json"), "w"))
a, b = json.load(open(OUT)), json.load(open(REF))
if SMOKE:          # the twin ran on the arm before the in-use amendment: only that key may differ in the extras
    ea = {k: v for k, v in a["extra"].items() if k != "in_use_source"}
    eb = {k: v for k, v in b["extra"].items() if k != "in_use_source"}
    a, b = dict(a, extra=ea), dict(b, extra=eb)
diff = sorted(k for k in set(a) | set(b) if k != "seconds" and a.get(k) != b.get(k))
print("DIAG REPLAY IDENTICAL: the recorders were read-only" if not diff else f"DIAG REPLAY DIFFERS: {diff}", flush=True)
sys.exit(0 if not diff else 5)
