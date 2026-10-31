"""R5 ROUTES (development; DESIGN 11.152): the Gate's life on one seed, as part_life, recording which slot answers the
revised cue c* (gate.evaluate_routes on set A) before the revision, after its 10 trials and after the restart, and the
slot's answer and confidence. Question (canon d252/11.35): after the revision, does the revised cue's old home still
answer it in the frozen test (so the revision lives in a copy, or in the mouth's avoidance), with the gate and without?
usage (from studies/d379_write_gate): python3 r5_routes.py SEED OUT.json CONFIG_JSON"""
import json
import os
import pickle
import sys

import numpy as np

sys.path[:0] = [os.path.abspath(__file__ + "/../../../../../..")]
from lm_core.organism import gate  # noqa: E402

seed, out, cfg = int(sys.argv[1]), sys.argv[2], json.loads(sys.argv[3])
world = gate.make_bandit_world(seed, width=gate.width_of(cfg))
c_star, new_action = gate._revision_draw(world, seed)
log = {"c_star": c_star, "old_action": int(world.rule[c_star]), "new_action": int(new_action)}
_evaluate = gate.evaluate
stage = {"n": 0}


def evaluate(org, w, which, key, eval_reps=gate.EVAL_REPS):
    res = _evaluate(org, w, which, key, eval_reps)
    if which == "A":
        rows = gate.evaluate_routes(pickle.loads(pickle.dumps(org)), w, "A", key, eval_reps)
        regs = [int(r) for (c, r, _) in rows if int(c) == c_star]
        ok = [bool(k) for (c, _, k) in rows if int(c) == c_star]
        conf = getattr(org.filing, "confidence", None)
        top = max(set(regs), key=regs.count) if regs else -1
        log[f"A_eval_{stage['n']}"] = {"registers": sorted(set(regs)), "top": top, "top_share": regs.count(top) / max(len(regs), 1),
                                      "correct": float(np.mean(ok)) if ok else None,
                                      "top_confidence": float(conf[top]) if conf is not None and top >= 0 else None}
        stage["n"] += 1
    return res


gate.evaluate = evaluate
r = gate.part_life(seed, cfg)
r["routes"] = log
json.dump(r, open(out, "w"))
print(json.dumps(log))
