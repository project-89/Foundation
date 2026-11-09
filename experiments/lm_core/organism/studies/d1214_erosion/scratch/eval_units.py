"""The evaluation against the training's end, per unit (post hoc, no line). For each checkpoint P of a run: per unit
(context class, target), the evaluation's right share, the share of its evaluation trials won by the unit's owner, the
actions produced, and, from training just before trial 16 P, the owner's last own-class outcomes and the outcomes of
any trial it won since its last reward (own-class or stolen). Owners and right answers from training's second half.
usage: eval_units.py RUN.json [P ...]"""
import json
import sys
from collections import Counter, defaultdict

import numpy as np

run = sys.argv[1]
r = json.load(open(run))
z = np.load(run + ".trace.npz", allow_pickle=True)
p = np.asarray(z["pres"])
D = int(np.asarray(z["meta"])[2])
rew = np.asarray(r["train_curve"], int)
n = len(rew)
m0, mD = p[:, 1] == 0, p[:, 1] == D
ctx = np.full(n, -1); ctx[p[m0, 0]] = p[m0, 2]
tg = np.full(n, -1); tg[p[mD, 0]] = p[mD, 2]
th = np.full(n, -1); th[p[mD, 0]] = p[mD, 3]
d, ra = defaultdict(Counter), defaultdict(Counter)
for i in range(n // 2, n):
    if rew[i] == 1:
        d[(ctx[i] % 4, tg[i])][th[i]] += 1
owner = {k: v.most_common(1)[0][0] for k, v in d.items()}
Ps = [int(x) for x in sys.argv[2:]] or [int(c) for c in np.asarray(z["checkpoints"])]
print(f"== {run.split('/')[-1]} (D {D}); owners {dict(sorted(owner.items()))}")
for P in Ps:
    key = f"ck{P}_rows"
    if key not in z.files:
        continue
    rows = np.asarray(z[key])                         # context, target, context home, winner, action, ok
    end = 16 * P
    print(f"-- P {P}: evaluation {rows[:, 5].mean():.3f}")
    for u in sorted(owner):
        sel = (rows[:, 0] % 4 == u[0]) & (rows[:, 1] == u[1])
        if not sel.any():
            continue
        h = owner[u]
        acc = rows[sel, 5].mean()
        own_share = np.mean(rows[sel, 3] == h)
        acts = Counter(rows[sel, 4].tolist()).most_common(3)
        oacc = rows[sel & (rows[:, 3] == h), 5].mean() if (sel & (rows[:, 3] == h)).any() else float("nan")
        # training before the checkpoint: the owner's last 6 own-class outcomes, and its wins since its last reward
        own_last = [int(rew[i]) for i in range(end) if th[i] == h and (ctx[i] % 4, tg[i]) == u][-6:]
        last_rew = max([i for i in range(end) if th[i] == h and rew[i] == 1], default=-1)
        since = [("own" if (ctx[i] % 4, tg[i]) == u else "stolen", int(rew[i])) for i in range(last_rew + 1, end)
                 if th[i] == h]
        flag = "  <-- LOW" if acc < 0.6 else ""
        print(f"   unit {u}: eval {acc:.2f}; owner {h} wins {own_share:.2f} (its right share {oacc:.2f}); actions "
              f"{acts}; last own outcomes {own_last}; wins since last reward {since}{flag}")
