"""Marks on a family over training, from a ladder run's trace (train_match: every slot's row match at every 4th target
onset). For each final memory of a target (o['registers']), its unit class = the class it won most in the second half.
Per unit (target, class): copies; per time bin: share of the unit's own-class onsets where EVERY existing copy is
marked (match < -bar; the ideal search's birth condition), and members' mean own/other-class match.
usage: fam_marks.py RUN.json [bar]"""
import json, sys
import numpy as np
run = sys.argv[1]; bar = float(sys.argv[2]) if len(sys.argv) > 2 else 0.15
o = json.load(open(run)); z = np.load(run + ".trace.npz", allow_pickle=True)
D = int(o["depth"]); pres = z["pres"]
tr, pos, cue, home = pres[:, 0], pres[:, 1], pres[:, 2], pres[:, 3]
m0 = pos == 0; ctx_of = dict(zip(tr[m0].tolist(), cue[m0].tolist()))
mt = pos == D; T, Q, H = tr[mt], cue[mt], home[mt]; C = np.array([ctx_of[t] for t in T.tolist()])
n = int(T.max()) + 1; P = n / 256.0
first = {}
for t, q, h in zip(T.tolist(), Q.tolist(), H.tolist()):
    first.setdefault((q, h), t)
tt = z["train_tgt"]; M = z["train_match"]
units = {}
for qs, regs in o["registers"].items():
    q = int(qs)
    if len(regs) < 2 and q < 8:
        continue
    for h in regs:
        s = (Q == q) & (H == h) & (T >= n // 2)
        if s.sum() == 0:
            continue
        k = int(np.bincount(C[s] % 4, minlength=4).argmax())
        units.setdefault((q, k), []).append(h)
bins = [0, 16, 32, 64, 128, 256]
print(f"{run.split('/')[-1]} eval {o['eval']['target']:.3f}; bar {bar}; per unit: copies, birth P (first win) ; "
      f"share of own-class onsets with EVERY existing copy marked, by P bin {bins}")
for (q, k), regs in sorted(units.items()):
    births = sorted(first[(q, h)] / P for h in regs)
    row = []
    own_m, oth_m = [], []
    for b0, b1 in zip(bins[:-1], bins[1:]):
        sel = (tt[:, 2] == q) & (tt[:, 1] % 4 == k) & (tt[:, 0] >= b0 * P) & (tt[:, 0] < b1 * P)
        idx = np.flatnonzero(sel)
        allm, cnt = 0, 0
        for i in idx:
            t = int(tt[i, 0])
            ex = [h for h in regs if first[(q, h)] <= t]
            if not ex:
                continue
            cnt += 1
            allm += int(all(M[i, h] < -bar for h in ex))
            own_m.extend(float(M[i, h]) for h in ex)
        row.append(f"{allm}/{cnt}")
        selo = (tt[:, 2] == q) & (tt[:, 1] % 4 != k) & (tt[:, 0] >= b0 * P) & (tt[:, 0] < b1 * P)
        for i in np.flatnonzero(selo):
            t = int(tt[i, 0])
            oth_m.extend(float(M[i, h]) for h in regs if first[(q, h)] <= t)
    print(f"  unit ({k},{q}) copies {len(regs)} births P {' '.join(f'{b:.0f}' for b in births):28s} all-marked {' '.join(row)}"
          f"   mean match own {np.mean(own_m):+.2f} other {np.mean(oth_m):+.2f}")
