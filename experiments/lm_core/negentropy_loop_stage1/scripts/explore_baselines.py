"""Val-only exploration of the D / E / F baselines (never touches test data).

usage: python3 scripts/explore_baselines.py ARM 'JSON_CFG' [TASK] [N_OBS] [CHECKPOINTS] [TASK_SEED]
Prints val info (bits/coord) at checkpoints, the val Bayes ceiling, params, memory, wall time,
and the ledger for arms that have one. The runner-side cfg key target_idx is filled from the
task unless the cfg sets it (use "target_idx": null with "mask_mode": "random" to disable).
"""
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from negloop.learners import ARMS  # noqa: E402
from negloop.metrics import info_summary  # noqa: E402
from negloop.world import make_task  # noqa: E402


def run(arm, cfg, task_name="T1", n_obs=3000, checkpoints=(3000,), task_seed=0, seed=0):
    t = make_task(task_name, {}, task_seed)
    cfg = dict(cfg)
    cfg.setdefault("target_idx", t["target_idx"].tolist())
    L = ARMS[arm](t["n_vis"], cfg, seed)
    cue, mask, tg = t["val"]
    ceil = info_summary(t["world"].bayes_predict(cue, mask, 16) if task_name != "T3"
                        else t["worlds"]["train"].bayes_predict(cue, mask, 16), tg, t["prior"])
    res = []
    t0 = time.time()
    for i in range(n_obs):
        L.observe(t["train_stream"][i])
        if i + 1 in checkpoints:
            p = L.predict(cue, mask, 16, np.random.default_rng(99))
            s = info_summary(p, tg, t["prior"])
            res.append((i + 1, round(s["bits"], 4), round(s["se"], 4)))
    return res, ceil, L, time.time() - t0


if __name__ == "__main__":
    arm = sys.argv[1]
    cfg = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
    task = sys.argv[3] if len(sys.argv) > 3 else "T1"
    n = int(sys.argv[4]) if len(sys.argv) > 4 else 3000
    cps = [int(v) for v in sys.argv[5].split(",")] if len(sys.argv) > 5 else [n]
    ts = int(sys.argv[6]) if len(sys.argv) > 6 else 0
    res, ceil, L, wall = run(arm, cfg, task, n, cps, ts)
    extra = ""
    if hasattr(L, "current_choice"):
        extra = f" choice={L.current_choice()}"
    print(f"{arm} {task} seed{ts} cfg={cfg} n_params={L.n_params()} mem={L.memory_bytes()} "
          f"wall={wall:.1f}s{extra}")
    print(f"  val info: {res}   val Bayes {ceil['bits']:.4f} +/- {ceil['se']:.4f}")
    th = L.thermo()
    if th is not None:
        print(f"  ledger: Q={th['Q_bath']:.0f} W_param={th['W_param']:.2f} W_clamp={th['W_clamp']:.0f} "
              f"dU={th['dU_total']:.1f} closure={th['closure_residual']:+.2f} rel={th['closure_rel']:.2e} "
              f"chains={th['n_chains']}")
