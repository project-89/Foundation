#!/usr/bin/env python3
"""D23c (dev, physics track): are register KEYS good cue stores? For each carved register, read its key rows
K = C[H_w, P] directly (no settle): key phase per site k_j = -arg K_hj (cue up to a global phase). Agreement with the
owner cue code, allowing one global rotation: |mean_j e^{i(k_j - cue_j)}| per hidden unit; and agreement of the
learner-side online PROTOTYPE (P_ph) of the same cue, for comparison. Trains once and pickles (org, lr) for reuse."""
import json, os, pickle, sys
import numpy as np
import gate_v092 as GR
from organism_w1 import P
G = GR.G
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 101
pk = os.path.expandvars(f"$CLAUDE_JOB_DIR/tmp/trained_v092_G2_{seed}.pkl")
world = G.make_factor_world(seed, "G2")
if os.path.exists(pk):
    org, lr = pickle.load(open(pk, "rb"))
else:
    org, lr = GR.build(GR.CAND, "native", seed, 60)
    G.train(lr, org, world, world.cues("train"), G.CFG["per_cue"], np.random.default_rng([seed, 7, 60]), np.random.default_rng([seed, 8, 60]), False)
    pickle.dump((org, lr), open(pk, "wb"))
regs = lr._regs(org); cc = world.cue_codes
def agree(phases, cue, valid=None):
    d = np.exp(1j * (phases - cue)); d = d if valid is None else d[valid]
    return float(np.abs(d.mean())) if d.size else None
rows = []
for w in np.flatnonzero(lr.carved):
    owner = lr.owner.get(int(w), -1)
    if owner < 0:
        continue
    K = org.C[np.ix_(regs[w], np.arange(16))]
    ka = [agree(-np.angle(K[h]), cc[owner]) for h in range(K.shape[0])]
    rows.append({"reg": int(w), "owner": owner, "committed": bool(lr.committed[w]), "n_acc": int(lr.n_acc[w]),
                 "key_agree_per_hidden": [round(x, 3) for x in ka], "key_row_norm": [round(float(np.linalg.norm(K[h])), 3) for h in range(K.shape[0])]})
cnt = np.array([c for c in lr.P_cnt]); pr = []
for ph, a, n in zip(lr.P_ph, lr.P_act, lr.P_cnt):
    tc = int(np.argmax(np.abs(np.conj(np.exp(1j * cc)) @ ph)))
    pr.append({"proto_cue": tc, "members_min_site": int(n.min()), "proto_agree_abs": round(agree(np.angle(ph), cc[tc], n > 0), 3)})
print(json.dumps({"seed": seed, "registers": rows, "prototypes": pr}))
