#!/usr/bin/env python3
"""D128 probe: trace the R5 revision episodes of the bandit suite (why did re-engagement not fire on seed 106?).
Wraps the learner's episode (this process only) and records, for every presentation of the revised cue c* (chosen
exactly as gate_v011.suite_bandit chooses it): the register addressed and whether it was familiar, the best
consolidated memory (match, key, action), the link and revising state, the action and reward.
argv: CLASS_SPEC SEED [PER_CUE]   (PYTHONPATH must include v15)"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json, sys  # noqa: E401,E402
import numpy as np  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import run_v014_dev as R  # noqa: E402

spec, seed = sys.argv[1], int(sys.argv[2])
per_cue = int(sys.argv[3]) if len(sys.argv) > 3 else 96
Cls = R.load_class(spec)
world = R.G13.G11.G.make_bandit_world(seed)
c_star = int(np.random.default_rng([seed, 9]).choice(world.cues("A")))
REC = []
orig = Cls.episode


def episode(self, org, cue_idx, cue, mask, world_, reward_fn):
    if int(cue_idx) != c_star:
        return orig(self, org, cue_idx, cue, mask, world_, reward_fn)
    full = self.committed is not None and not (~self.carved).any()
    m_c, k = self._consol_best(cue, mask) if getattr(self, "consol", None) else (0.0, None)
    a, r = orig(self, org, cue_idx, cue, mask, world_, reward_fn)
    w = int(getattr(self, "_last_w", -1))
    REC.append({"t": int(self.clock), "full_before": bool(full), "w": w, "reason": getattr(self, "_gate_reason", None),
                "consol_k": k, "m_c": round(float(m_c), 3),
                "consol_action": (int(self.consol[k]["action"]) if k is not None and k in self.consol else None),
                "link": getattr(self, "cons_link", {}).get(w), "revising": sorted(getattr(self, "revising", {}).get(w, [])),
                "committed": (bool(self.committed[w]) if w >= 0 else None), "mem": getattr(self, "mem_action", {}).get(w),
                "a": int(a), "r": int(r), "cons_fail": {int(kk): sorted(v) for kk, v in getattr(self, "cons_fail", {}).items()}})
    return a, r


Cls.episode = episode
res = R.ARM_SUITES["bandit"](R.arm_for(spec), seed, per_cue)
print(json.dumps({"c_star": c_star, "revision": res["revision"], "post_sleep": res.get("post_sleep_pooled")}))
for e in REC[-24:]:
    print(json.dumps(e, default=int))
