"""THE FROZEN-TRANSIENT TEST (post hoc, no line). Evaluate a pickled organism with run_probe.evaluate_copy's NORMAL pass
(the same presentations and evaluation streams, the onset reading taken as the checkpoints take it), as is or with
one change, and report the target accuracy per unit and overall:
  asis     nothing changed (at a checkpoint, VALID only if it equals that checkpoint's normal evaluation)
  noavoid  every slot's stored avoidance coupling cleared and mouth_avoid 0 (nothing in the recall avoids an action)
  sure     every slot's confidence raised to at least PROTECT_ABOVE (the stored avoidance couplings kept, but no slot
           is unsure, so none switches on in a recall)
The evaluation writes nothing (learn=False), so a transient state at the snapshot (an unsure owner holding an
avoidance of its own answer after a stolen failure) stays on for every evaluation trial; training would clear it at the
owner's next reward. Named run_probe.py-free; run with a ladder worker paused.
usage: eval_pickle.py PKL VARIANT OUT.json [SEED K DEPTH]   (default: 106 8 16, the diagnostic's run)"""
import json
import os
import pickle
import sys
import time
from collections import defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SNAP = "/Users/parzival/workspace/foundation-runs/run-5b55b83a2/experiments/lm_core/organism/studies"
sys.path = [os.path.join(SNAP, "d1213_law")] + [p for p in sys.path[1:] if os.path.abspath(p or ".") != HERE]
import run_probe as rp  # noqa: E402

assert os.path.dirname(os.path.abspath(rp.__file__)) == os.path.join(SNAP, "d1213_law"), rp.__file__
hw = rp.hw
PKL, VARIANT, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
SEED, K, DEPTH = (int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (106, 8, 16)
assert VARIANT in ("asis", "noavoid", "sure"), VARIANT
t0 = time.time()
world, fillers = hw.make_history_world(SEED, K, DEPTH, 2, width=64)
contexts, targets = list(range(K)), list(range(K, K + 2))
combos = [(c, t) for c in contexts for t in targets]
ev = pickle.load(open(PKL, "rb"))
O = sys.modules[type(ev).__module__]
n_avoid = len(getattr(ev, "_avoid", {}) or {})
conf = ev.filing.confidence
n_unsure_avoid = sum(1 for m in (getattr(ev, "_avoid", {}) or {}) if conf is not None and conf[m] < O.PROTECT_ABOVE)
if VARIANT == "noavoid":
    ev._avoid = {}
    ev.mouth_avoid = 0.0
elif VARIANT == "sure":
    ev.filing.confidence = np.maximum(ev.filing.confidence, O.PROTECT_ABOVE)

# run_probe.evaluate_copy's normal pass, verbatim in its streams
erng = np.random.default_rng([SEED, 1326])
pairs = [combo for combo in combos for _ in range(hw.EVAL_PER_COMBO)]
erng.shuffle(pairs)
presentations = [(world.present(c, erng, 1), [world.present(f, erng, 1) for f in fillers],
                  world.present(t, erng, 1)) for c, t in pairs]
claims = getattr(ev, "claim_bells", 0.0) > 0.0
right_t, by_unit, rows = [], defaultdict(list), []
for i, ((c, t), ((cn, cm), fp, (tn, tm))) in enumerate(zip(pairs, presentations)):
    ev.oracle_class = None
    r = ev.respond(cn[0], cm[0], learn=False, rng=np.random.default_rng([SEED, 2326, i, 0]))
    for j, (f, (fn, fm)) in enumerate(zip(fillers, fp)):
        r = ev.respond(fn[0], fm[0], learn=False, rng=np.random.default_rng([SEED, 2326, i, 2 + j]))
    if claims:
        ev._claim_decay()
    ev.oracle_class = c % 4
    rp.onset_reading(ev)
    r = ev.respond(tn[0], tm[0], learn=False, rng=np.random.default_rng([SEED, 2326, i, 1]))
    ok = int(world.reward_after(c, t, r.action))
    right_t.append(ok)
    by_unit[(c % 4, t)].append(ok)
    rows.append((c, t, int(r.register), int(r.action), ok))
acc = float(np.mean(right_t))
out = {"pkl": PKL, "variant": VARIANT, "target": acc, "by_unit": {f"{u[0]}_{u[1]}": float(np.mean(v)) for u, v in
                                                                  sorted(by_unit.items())},
       "stored_avoidance_slots": n_avoid, "unsure_slots_with_avoidance": n_unsure_avoid, "rows": rows,
       "seconds": time.time() - t0}
json.dump(out, open(OUT, "w"))
print(f"{os.path.basename(PKL)} {VARIANT}: target {acc:.4f}; slots holding an avoidance {n_avoid} (unsure "
      f"{n_unsure_avoid}); by unit " + ", ".join(f"{k} {v:.2f}" for k, v in out["by_unit"].items())
      + f" ({time.time() - t0:.0f}s)", flush=True)
