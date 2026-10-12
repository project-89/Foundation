#!/usr/bin/env python3
"""D31 (dev, binding diagnosis): are register keys BLENDS of cues? Pickled D27 organism (pacemaker eps 10, quench 40,
G2 seed 101). For each carved register: relative key agreement with EVERY training cue (|mean_j e^{i(-arg K_hj - cue_j)}|,
best global rotation), its archived actions, its owner; and which cues' presentations were routed to it (addr_log)."""
import json, os, pickle
import numpy as np
import gate_v092 as GR
G = GR.G
seed = 101
org, lr = pickle.load(open(os.path.expandvars(f"$CLAUDE_JOB_DIR/tmp/trained_v092_pm10.0_q40.0_G2_{seed}.pkl"), "rb"))
world = G.make_factor_world(seed, "G2"); regs = lr._regs(org); cc = world.cue_codes; tr = sorted(world.cues("train"))
routed = {}
for cue, w, match, fam, owner in lr.addr_log:
    routed.setdefault(w, []).append(cue)
for w in np.flatnonzero(lr.carved):
    K = org.C[np.ix_(regs[w], np.arange(16))]
    ag = {int(c): round(float(np.abs(np.exp(1j * (-np.angle(K[0]) - cc[c])).mean())), 2) for c in tr}
    top = sorted(ag.items(), key=lambda kv: -kv[1])[:3]
    acts = [e["action"] for e in lr.archive if e["reg"] == w]
    rc = routed.get(int(w), [])
    counts = {c: rc.count(c) for c in set(rc)}
    print(json.dumps({"reg": int(w), "n_acc": int(lr.n_acc[w]), "committed": bool(lr.committed[w]), "owner": lr.owner.get(int(w), -1),
                      "top_key_matches": top, "archived_actions": {int(k): int(v) for k, v in zip(*np.unique(acts, return_counts=True))} if acts else {},
                      "routed_cues": {int(k): int(v) for k, v in sorted(counts.items(), key=lambda kv: -kv[1])[:4]},
                      "true_actions_of_routed": {int(c): int(world.rule[c]) for c in sorted(counts, key=lambda c: -counts[c])[:4]}}, default=int))
