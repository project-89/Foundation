"""A static look (no dynamics) at stored, judged K = 32 runs: who owns each slot, and the key match of every member
of a target's 11.215 family with that target's cue, read from the trained organism's couplings.
usage: look_keys.py ORGANISM_PARENT RUN.json [...]   (ORGANISM_PARENT holds the lm_core package)"""
import json
import pickle
import sys
from collections import Counter

import numpy as np

sys.path.insert(0, sys.argv[1])
from lm_core.organism import keys as K_  # noqa: E402
from lm_core.organism.worlds import make_context_world_k  # noqa: E402

for run in sys.argv[2:]:
    js = json.load(open(run))
    seed, K = int(js["seed"]), int(js["K"])
    pres = np.load(run + ".trace.npz")["pres"].astype(int)
    org = pickle.load(open(run[:-len(".json")] + ".final.pkl", "rb"))
    world = make_context_world_k(seed, K, 2, width=64)
    cw = Counter(pres[pres[:, 1] == 0][:, 3].tolist())
    tg = pres[pres[:, 1] == 1]
    tw = Counter(tg[:, 3].tolist())
    mixed = [(h, cw[h], tw[h]) for h in set(cw) | set(tw) if h >= 0 and min(cw[h], tw[h]) > 0]
    rng = np.random.default_rng([seed, 99991])
    name = run.split("/")[-1][:-5]
    print(f"{name}: slots with wins of both kinds {len(mixed)}: " + " ".join(f"{h}:{c}c/{t}t" for h, c, t in sorted(mixed)))
    for t in np.unique(tg[:, 2]):
        m = np.mean([K_.all_key_matches(org.body.C, org.body, K_.cue_pattern(*[a[0] for a in world.present(int(t), rng, 1)]))
                     for _ in range(32)], axis=0)
        fam = {h: n for h, n in Counter(tg[tg[:, 2] == t][:, 3].tolist()).items() if n >= 2}
        own = sorted(m[h] for h in fam if tw[h] > cw[h])
        stray = [(h, fam[h], cw[h], m[h]) for h in fam if tw[h] <= cw[h]]
        rest = np.delete(m, list(fam))
        print(f"  target {t}: family {len(fam)}; target-owned keys min {own[0]:.3f} median {np.median(own):.3f} max {own[-1]:.3f}"
              f"; all other slots max {rest.max():.3f}; context homes in the family: "
              + (" ".join(f"slot {h} ({n} wins here, {c} context wins) key {k:.3f}" for h, n, c, k in stray) or "none"))
