"""A K = 32 guard run's numbers (context_world_k's JSON): the final evaluation (target, contexts), the nulls, memories per
target, slots in use, the training share by eighths, and the guard line (target at least LINE, contexts at least 0.95,
nulls at most 0.40, at most 16 memories per target).
usage: k32_summary.py RUN.json [LINE]   (LINE default 0.90)"""
import json
import sys

import numpy as np

p = sys.argv[1]
line = float(sys.argv[2]) if len(sys.argv) > 2 else 0.90
d = json.load(open(p))
ev, sh, fr = d["eval"], d["shuffled"], d["frozen"]
curve = np.asarray(d["train_curve"], float)
eighths = [float(x.mean()) for x in np.array_split(curve, 8)]
mem = d["memories_per_target"]
ok = (ev["target"] >= line and ev["context"] >= 0.95 and max(sh["target"], fr["target"]) <= 0.40
      and max(mem.values()) <= 16)
print(f"{p.split('/')[-1]}: seed {d['seed']}; target {ev['target']:.3f}, contexts {ev['context']:.3f}; nulls (shuffled, "
      f"frozen) {sh['target']:.3f}, {fr['target']:.3f}; memories per target {mem}; in use {d.get('in_use')}")
print("  training share by eighths", [round(x, 3) for x in eighths], "| training", {k: round(v, 3) for k, v in d["training"].items()})
print("  stats", {k: d["stats"][k] for k in ("recruits_new", "recruits_existing", "recruit_none", "context_depressions",
                                              "context_splits", "answer_bounds", "answer_gain_stops") if k in d["stats"]})
print(f"  guard (target >= {line:.3f}, contexts >= 0.95, nulls <= 0.40, memories <= 16): {'HOLDS' if ok else 'BELOW'}")
