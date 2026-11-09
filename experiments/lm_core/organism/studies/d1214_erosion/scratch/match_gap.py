"""Gain drift toward co-lighting? (post hoc, no line.) From run_probe's traces (every 4th training trial's target
onset: train_tgt = trial, ctx, tgt, home, rewarded; train_match = every slot's context match m at that onset), per
window: at onsets where the winner is the trial's unit's owner, the owner's match minus the best match among the
owners of the same target's other classes (its siblings), and how often that lead is under 0.15 (inside the bar gain's
ramp, where SiblingFold puts co-lighting). Owners: the unit's most frequent rewarded winner in the run's second half.
usage: match_gap.py RUN.json ..."""
import json
import sys
from collections import Counter, defaultdict

import numpy as np

for run in sys.argv[1:]:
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
    d = defaultdict(Counter)
    for i in range(n // 2, n):
        if rew[i] == 1:
            d[(ctx[i] % 4, tg[i])][th[i]] += 1
    owner = {k: v.most_common(1)[0][0] for k, v in d.items()}
    T = np.asarray(z["train_tgt"])
    M = np.asarray(z["train_match"])
    print(f"== {run.split('/')[-1]} (D {D}; eval {r['eval']['target']:.3f})")
    for lo, hi in ((0, 48), (48, 96), (96, 160), (160, 208), (208, 256)):
        leads, close, ok_close, ok_far = [], 0, [], []
        for j in range(len(T)):
            i, c, t, h = int(T[j, 0]), int(T[j, 1]), int(T[j, 2]), int(T[j, 3])
            if not (lo <= (i + 1) / 16.0 < hi):
                continue
            u = (c % 4, t)
            if owner.get(u) != h:
                continue
            sibs = [owner[(k, t)] for k in range(4) if k != c % 4 and (k, t) in owner and owner[(k, t)] != h]
            if not sibs:
                continue
            lead = float(M[j, h] - max(M[j, s] for s in sibs))
            leads.append(lead)
            (ok_close if lead < 0.15 else ok_far).append(int(rew[i]))
        if leads:
            print(f"  P {lo}-{hi}: owner wins {len(leads)}; lead over the best sibling: median {np.median(leads):+.2f}, "
                  f"share under 0.15 {np.mean(np.array(leads) < 0.15):.2f}; right share with lead < 0.15 "
                  f"{np.mean(ok_close) if ok_close else float('nan'):.2f} (n {len(ok_close)}), with lead >= 0.15 "
                  f"{np.mean(ok_far) if ok_far else float('nan'):.2f} (n {len(ok_far)})")
