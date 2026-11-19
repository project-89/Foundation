"""Post hoc look for DESIGN 11.333 (19 November 2026), on stored and already judged runs of 11.235 and 11.256
(development seeds 105, 106; three noise paths): how many extra competitions (novelty races) each arm had run by
48, 96 and 256 per combination, beside its accuracy. It changes no verdict. usage: posthoc_novelty_11333.py"""
import json
import numpy as np
R = "/Users/parzival/workspace/foundation-runs"
rows = []
for arm, folder, pre in (("pacemaker", f"{R}/d1256/runs", "PM32"), ("exact", f"{R}/d1235/runs", "BE32")):
    for s in (105, 106):
        for t in (0, 1, 2):
            n = f"{pre}_{s}_t{t}"
            law = {int(c["P"]): c for c in json.load(open(f"{folder}/{n}.json.law.json"))["checkpoints"]}
            rows.append((arm, n, [law[k]["stats"].get("novelty_races") for k in (48, 96, 256)], [law[k]["eval"]["target"] for k in (48, 96, 160, 256)]))
print("arm, run: novelty races by 48 / 96 / 256 per combination; accuracy at 48 / 96 / 160 / 256")
for arm, n, nov, acc in rows:
    print(f"  {arm:9s} {n}: {nov[0]:5d} {nov[1]:5d} {nov[2]:5d}   " + "  ".join(f"{a:.3f}" for a in acc))
for arm in ("pacemaker", "exact"):
    v = np.array([r[2] for r in rows if r[0] == arm], float)
    print(f"{arm}: mean novelty races by 48 / 96 / 256: " + " / ".join(f"{x:.0f}" for x in v.mean(axis=0)))
print("presentations by 48 / 96 / 256 per combination: 25,344 / 50,688 / 135,168")
