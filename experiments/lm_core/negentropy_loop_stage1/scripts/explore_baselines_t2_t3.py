"""Val-only T2 (continual) and T3 (composition) check of the D / E / F baselines. No test data.

usage: python3 scripts/explore_baselines_t2_t3.py ARM ['JSON_CFG'] [TASK_SEED]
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

arm = sys.argv[1]
cfg0 = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
ts = int(sys.argv[3]) if len(sys.argv) > 3 else 0

t = make_task("T2", {}, ts)
cfg = dict(cfg0)
cfg.setdefault("target_idx", t["target_idx"].tolist())
L = ARMS[arm](6, cfg, 0)
i = 0
t0 = time.time()
line = []
for ep in t["eval_points"]:
    while i < ep["after_n"]:
        L.observe(t["train_stream"][i])
        i += 1
    cue, mask, tg = t["val_sets"][ep["world"]]
    s = info_summary(L.predict(cue, mask, 16, np.random.default_rng(9)), tg, t["priors"][ep["world"]])
    b = info_summary(t["worlds"][ep["world"]].bayes_predict(cue, mask, 16), tg, t["priors"][ep["world"]])
    line.append(f"{ep['label']} {s['bits']:+.3f}+/-{s['se']:.3f} (Bayes {b['bits']:.3f})")
print(f"{arm} cfg={cfg0} T2 seed{ts} [{time.time() - t0:.0f}s]: " + " | ".join(line))

t = make_task("T3", {}, ts)
cfg = dict(cfg0)
cfg.setdefault("target_idx", t["target_idx"].tolist())
L = ARMS[arm](6, cfg, 0)
t0 = time.time()
for x in t["train_stream"]:
    L.observe(x)
line = []
for key, world in (("val", "train"), ("val_heldout", "heldout")):
    cue, mask, tg = t[key]
    s = info_summary(L.predict(cue, mask, 16, np.random.default_rng(9)), tg, t["prior"])
    bf = info_summary(t["worlds"]["factorized"].bayes_predict(cue, mask, 16), tg, t["prior"])
    bw = info_summary(t["worlds"]["train"].bayes_predict(cue, mask, 16), tg, t["prior"])
    line.append(f"{key} {s['bits']:+.3f}+/-{s['se']:.3f} (factorised Bayes {bf['bits']:.3f}, "
                f"train-world memory Bayes {bw['bits']:+.3f})")
print(f"{arm} cfg={cfg0} T3 seed{ts} [{time.time() - t0:.0f}s]: " + " | ".join(line))
