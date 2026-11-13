"""Builds organisms statically (as check_wiring.py does; no organism window is run) and pickles them for pm_report.
The pacemaker alone is stepped for a few windows (pacemaker dynamics only, no substrate)."""
import json, os, pickle, sys
import numpy as np
studies, config_path, out = sys.argv[1:4]
sys.path[:0] = [os.path.join(studies, "d1213_law")]
import run_probe as rp
config = json.load(open(config_path)); config.pop("noise_tag", None)
def build(**more):
    world, _ = rp.hw.make_history_world(105, 8, 16, 2, width=64)
    return rp.gate.make_organism(dict(rp.hw.CORE, **dict(config, **more)), world, 105, 0)
T = build(cycle="exact", pacemaker=64, pacemaker_noise=False)
N = build(cycle="exact", pacemaker=64)
E = build(cycle="exact")
res = {}
# a twin: three full cycles through the pacemaker alone, then one open cycle stopped after the tune window
for org, name in ((T, "twin"), (N, "noisy")):
    pm = org._pacemaker
    for _ in range(3):
        pm.begin()
        for w in ("gap", "race", "tune", "recall", "learn", "learn"):
            pm.window(w)
    pm.begin()
    for w in ("gap", "race", "tune"):
        pm.window(w)
    with open(f"{out}/{name}.final.pkl", "wb") as f:
        pickle.dump(org, f)
with open(f"{out}/exact.final.pkl", "wb") as f:
    pickle.dump(E, f)
# the certificate's skipped recall, on a fresh twin pacemaker (pacemaker alone)
T2 = build(cycle="exact", pacemaker=64, pacemaker_noise=False)
pm = T2._pacemaker
pm.begin()
for w in ("gap", "race", "tune"):
    pm.window(w)
try:
    pm.window("learn")      # the replay's traced recall bypasses window("recall")
    res["skip_raises"] = False
except RuntimeError as e:
    res["skip_raises"] = str(e)
print(json.dumps(res))
