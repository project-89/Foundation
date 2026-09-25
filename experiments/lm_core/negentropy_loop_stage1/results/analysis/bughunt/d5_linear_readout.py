#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC (bug hunt), context for check (3)/(4): how much of E's score is its
direct input path? E always selected include_input=True, i.e. its linear softmax readout sees
encode_cue (cos, sin of the cue, mask bits) next to the reservoir features. D_backprop with
hidden=[] is exactly that linear softmax on encode_cue with NO reservoir, trained the same way
(task mask, Adam, one pass). VAL only (T3: val and the diagnostics-only val_heldout).
"""
import numpy as np

import common as C
from negloop.metrics import info_summary

OUT = {}
for tname in ("T1", "T2", "T3"):
    tk = C.task(tname)
    for lr in (0.003, 0.01):
        cfg = {"hidden": [], "lr": lr, "wd": 0.0, "input_noise_kappa": 8.0,
               "target_idx": [int(v) for v in tk["target_idx"]]}
        row = {}
        for seed in (0, 1, 2):
            lrn = C.ARMS["D_backprop"](tk["n_vis"], dict(cfg), seed)
            if tname == "T2":
                i = 0
                for ep in tk["eval_points"]:
                    while i < ep["after_n"]:
                        lrn.observe(tk["train_stream"][i]); i += 1
                    cue, mask, tg = tk["val_sets"][ep["world"]]
                    pr = lrn.predict(cue, mask, 16, C.rng_val(0))
                    row.setdefault(ep["label"], []).append(info_summary(pr, tg, tk["priors"][ep["world"]])["bits"])
            else:
                for x in tk["train_stream"]:
                    lrn.observe(x)
                keys = ("val", "val_heldout") if tname == "T3" else ("val",)
                for k in keys:
                    cue, mask, tg = tk[k]
                    pr = lrn.predict(cue, mask, 16, C.rng_val(0))
                    row.setdefault(k, []).append(info_summary(pr, tg, tk["prior"])["bits"])
        OUT[f"{tname}_lr{lr}"] = {k: {"mean": float(np.mean(v)), "per_seed": v} for k, v in row.items()}
        print(tname, lr, {k: round(float(np.mean(v)), 3) for k, v in row.items()}, flush=True)
C.dump_json("d5_linear_readout.json", OUT)
