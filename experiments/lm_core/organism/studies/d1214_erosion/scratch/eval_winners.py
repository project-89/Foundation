"""Who wins the evaluation (post hoc, no line): per checkpoint, the share of evaluation target trials won by the
trial's unit's owner (training's second-half owner), the owner's right share there, and the right share of the trials
won by other homes; with the training's own owner-win share over the 16 P before the checkpoint for comparison.
usage: eval_winners.py RUN.json ..."""
import json
import sys
from collections import Counter, defaultdict

import numpy as np

print("| run | P | eval | owner wins (eval) | owner right | others right | owner wins (training, 16 P before) |")
print("|---|---|---|---|---|---|---|")
for run in sys.argv[1:]:
    r = json.load(open(run))
    z = np.load(run + ".trace.npz", allow_pickle=True)
    p = np.asarray(z["pres"]); D = int(np.asarray(z["meta"])[2])
    rew = np.asarray(r["train_curve"], int); n = len(rew)
    m0, mD = p[:, 1] == 0, p[:, 1] == D
    ctx = np.full(n, -1); ctx[p[m0, 0]] = p[m0, 2]
    tg = np.full(n, -1); tg[p[mD, 0]] = p[mD, 2]
    th = np.full(n, -1); th[p[mD, 0]] = p[mD, 3]
    d = defaultdict(Counter)
    for i in range(n // 2, n):
        if rew[i] == 1:
            d[(ctx[i] % 4, tg[i])][th[i]] += 1
    owner = {k: v.most_common(1)[0][0] for k, v in d.items()}
    for P in [int(c) for c in np.asarray(z["checkpoints"])]:
        key = f"ck{P}_rows"
        if key not in z.files:
            continue
        rows = np.asarray(z[key])
        own = np.array([owner.get((int(c) % 4, int(t))) == int(h) for c, t, _, h, _, _ in rows])
        lo, hi = max(0, 16 * (P - 16)), 16 * P
        tr_own = np.mean([owner.get((int(ctx[i]) % 4, int(tg[i]))) == int(th[i]) for i in range(lo, hi)])
        print(f"| {run.split('/')[-1].replace('.json', '')} | {P} | {rows[:, 5].mean():.3f} | {own.mean():.2f} | "
              f"{rows[own, 5].mean() if own.any() else float('nan'):.2f} | "
              f"{rows[~own, 5].mean() if (~own).any() else float('nan'):.2f} | {tr_own:.2f} |")
