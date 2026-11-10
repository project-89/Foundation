"""Family growth timeline from a ladder run's trace: for each target, when each home first won a target presentation,
its classes, and the sampled rewards. usage: fam_timeline.py RUN.json"""
import json, sys
import numpy as np
run = sys.argv[1]
o = json.load(open(run))
z = np.load(run + ".trace.npz", allow_pickle=True)
D = int(o["depth"]); K = int(o["K"])
pres = z["pres"]
L = D + 1
tr = pres[:, 0]; pos = pres[:, 1]; cue = pres[:, 2]; home = pres[:, 3]
ctx_of = {}
m0 = pos == 0
ctx_of = dict(zip(tr[m0].tolist(), cue[m0].tolist()))
mt = pos == D
T = tr[mt]; Q = cue[mt]; H = home[mt]
C = np.array([ctx_of[t] for t in T.tolist()])
n_trials = int(T.max()) + 1
targets = sorted(set(Q.tolist()))
tt = z["train_tgt"]  # trial ctx tgt home rewarded
rew = {int(r[0]): int(r[4]) for r in tt}
print(f"{run.split('/')[-1]}: D{D} trials {n_trials} targets {targets} eval {o['eval']['target']:.3f}")
for q in targets:
    sel = Q == q
    first = {}
    for t, c, h in zip(T[sel].tolist(), C[sel].tolist(), H[sel].tolist()):
        if h not in first:
            first[h] = (t, c)
    homes = sorted(first, key=lambda h: first[h][0])
    print(f" target {q}: {len(homes)} homes (won a target race); births (first win trial / P = trial/16):")
    for h in homes:
        s = sel & (H == h)
        cls = np.bincount(C[s] % 4, minlength=4)
        ts = T[s]
        # sampled outcomes
        rr = [rew.get(int(t), -1) for t in ts.tolist()]
        rr = [x for x in rr if x >= 0]
        late = ts >= n_trials // 2
        cls_late = np.bincount(C[s][late] % 4, minlength=4)
        print(f"   reg {h:3d} first {first[h][0]:5d} (P{first[h][0]/ (n_trials/256):5.1f}) ctx {first[h][1]}  wins {s.sum():5d}"
              f"  by class {cls.tolist()}  late by class {cls_late.tolist()}  sampled reward {np.mean(rr) if rr else float('nan'):.2f} (n {len(rr)})"
              f"  last win {int(ts.max())}")
