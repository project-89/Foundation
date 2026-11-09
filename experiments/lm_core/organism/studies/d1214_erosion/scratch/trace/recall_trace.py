"""THE RECALL TRACE (post hoc, no line). Evaluate a pickled organism with run_probe.evaluate_copy's NORMAL pass (as
eval_pickle.py asis: the same presentations and evaluation streams) and, at every TARGET recall, record the trajectory:
the 800-step recall window run as built (recall - record steps, then the recorded end), with the state copied every
EVERY steps of the first part (record_every only copies the state; the noise and the dynamics are unchanged, checked
below against eval_pickle's rows). Per sample: each register's power (128) and the mouth's overlap |c_j^H m| with each
action code (4) and its power. Also: the state at the recall's start (after the race), the answer blocks (each slot's
|c_j^H A| and norm, fixed in a frozen evaluation), and per trial (c, t, winner, action, ok).
usage: recall_trace.py PKL OUT.npz [SEED K DEPTH] [CHECK_ROWS.json]   (default: 106 8 16)"""
import json
import os
import pickle
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SNAP = "/Users/parzival/workspace/foundation-runs/run-5b55b83a2/experiments/lm_core/organism/studies"
sys.path = [os.path.join(SNAP, "d1213_law")] + [p for p in sys.path[1:] if os.path.abspath(p or ".") != HERE]
import run_probe as rp  # noqa: E402

assert os.path.dirname(os.path.abspath(rp.__file__)) == os.path.join(SNAP, "d1213_law"), rp.__file__
hw = rp.hw
PKL, OUT = sys.argv[1], sys.argv[2]
SEED, K, DEPTH = (int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (106, 8, 16)
CHECK = sys.argv[6] if len(sys.argv) > 6 else None
EVERY = 8
t0 = time.time()
world, fillers = hw.make_history_world(SEED, K, DEPTH, 2, width=64)
contexts, targets = list(range(K)), list(range(K, K + 2))
combos = [(c, t) for c in contexts for t in targets]
ev = pickle.load(open(PKL, "rb"))
body = ev.body
first, R = body.first_hidden, body.registers
per = (body.n_units - first) // R
mouth = np.asarray(ev._mouth_units)
codes = np.exp(1j * np.asarray(ev.action_codes, float))
codes = codes / np.linalg.norm(codes, axis=1, keepdims=True)


def summary(states):
    s = np.asarray(states).reshape(-1, body.n_units)
    pw = (np.abs(s[:, first:]) ** 2).reshape(len(s), R, per).sum(axis=2)
    m = s[:, mouth]
    ov = np.abs(m @ codes.conj().T)
    return np.concatenate([pw, ov, (np.abs(m) ** 2).sum(axis=1, keepdims=True)], axis=1).astype(np.float32)


def answer_blocks():
    C = body.C
    out_ = np.zeros((R, codes.shape[0] + 1), np.float32)
    for m in range(R):
        A = C[np.ix_(mouth, body.register_units(m))]
        out_[m, :-1] = np.linalg.norm(codes.conj() @ A, axis=1)
        out_[m, -1] = np.linalg.norm(A)
    return out_


blocks = answer_blocks()
orig = ev._clamped_window
flag = {"on": False, "traj": None}


def traced(cue, mask, target=None, nudge=0.0, rng=None):
    if not flag["on"] or target is not None:
        return orig(cue, mask, target, nudge, rng)
    quench = ev.search_quench.copy()
    t = ev.timing
    start = ev.substrate.state.copy()
    a = ev.substrate.run(t.recall - t.record, cue, mask, target, nudge, excitability_offset=quench, rng=rng,
                         record_every=EVERY)
    samples = ev.substrate.run(t.record, cue, mask, target, nudge, excitability_offset=quench, rng=rng,
                               record_every=t.record_every)
    flag["traj"] = (summary(start), summary(a), summary(samples))
    return ev.substrate.state.copy(), samples


ev._clamped_window = traced
erng = np.random.default_rng([SEED, 1326])
pairs = [combo for combo in combos for _ in range(hw.EVAL_PER_COMBO)]
erng.shuffle(pairs)
presentations = [(world.present(c, erng, 1), [world.present(f, erng, 1) for f in fillers],
                  world.present(t, erng, 1)) for c, t in pairs]
claims = getattr(ev, "claim_bells", 0.0) > 0.0
rows, starts, trajs = [], [], []
for i, ((c, t), ((cn, cm), fp, (tn, tm))) in enumerate(zip(pairs, presentations)):
    ev.oracle_class = None
    r = ev.respond(cn[0], cm[0], learn=False, rng=np.random.default_rng([SEED, 2326, i, 0]))
    for j, (f, (fn, fm)) in enumerate(zip(fillers, fp)):
        r = ev.respond(fn[0], fm[0], learn=False, rng=np.random.default_rng([SEED, 2326, i, 2 + j]))
    if claims:
        ev._claim_decay()
    ev.oracle_class = c % 4
    rp.onset_reading(ev)
    flag["on"], flag["traj"] = True, None
    r = ev.respond(tn[0], tm[0], learn=False, rng=np.random.default_rng([SEED, 2326, i, 1]))
    flag["on"] = False
    ok = int(world.reward_after(c, t, r.action))
    rows.append((c, t, int(r.register), int(r.action), ok))
    s0, a, b = flag["traj"]
    starts.append(s0[0])
    trajs.append(np.concatenate([a, b], axis=0))
acc = float(np.mean([x[4] for x in rows]))
same = None
if CHECK:
    ref = [tuple(x) for x in json.load(open(CHECK))["rows"]]
    same = ref == [tuple(x) for x in rows]
np.savez_compressed(OUT, rows=np.array(rows, np.int64), start=np.array(starts), traj=np.array(trajs), blocks=blocks,
                    every=EVERY, first_steps=ev.timing.recall - ev.timing.record, rec_every=ev.timing.record_every,
                    lit_threshold=float(ev.substrate.lit_threshold))
print(f"{os.path.basename(PKL)}: target {acc:.4f}; rows identical to {CHECK}: {same} ({time.time() - t0:.0f}s)",
      flush=True)
