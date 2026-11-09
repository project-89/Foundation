"""The certificate in the organism's regime, measured (post hoc, no line). At each checkpoint's evaluation target
onsets (judge_1214.links' families and classes, verbatim): the best right-class home's match m_R* and the best
wrong-class home's match m_W*; the events R_l = {m_R* >= l} and W = {m_W* <= -3/10} (every wrong home on the bar gain's
floor); their joint probability; and the floor-line bound q (P(R_l and W) - n_W Phi(-fairRatio(delta(l), 9, sqrt(1/5))))
with delta(l) = D0 k (1/2 + (5/3) l) (the drive gap from a right home at line l on the drop ramp to a wrong home on the
floor; D0 31.5, k 0.71, DepthLaw's receipts), against the measured accuracy, the share won by a right-class home, and q
(a right-class winner answers right).
usage: floor_cert.py RUN.json ..."""
import json
import math
import sys
from collections import Counter, defaultdict

import numpy as np

D0, KEY = 31.5, 0.71
LINES = (-0.15, -0.2, -0.25)


def Phi(x):
    return 0.5 * math.erfc(-x / math.sqrt(2.0))


def delta(l):
    return D0 * KEY * (0.5 + (5.0 / 3.0) * l)


def fair(d):
    return d * math.sqrt(2.0 / 9.0) / math.sqrt(1.0 / 5.0)


print("| run | P | acc | right-class wins | q | n_W | P(W) | " + " | ".join(f"P(R{l})" for l in LINES) + " | "
      + " | ".join(f"bound at l={l}" for l in LINES) + " |")
print("|---|" * (6 + 2 * len(LINES) + 1))
for run in sys.argv[1:]:
    js = json.load(open(run))
    law = json.load(open(run + ".law.json"))
    d = np.load(run + ".trace.npz")
    depth = int(law["depth"])
    pres = d["pres"]
    tg = pres[pres[:, 1] == depth]
    curve_ok = np.asarray(js["train_curve"], int)
    ctx_of = pres[pres[:, 1] == 0]
    ctx_cue = dict(zip(ctx_of[:, 0].tolist(), ctx_of[:, 2].tolist()))
    for ck in law["checkpoints"]:
        P = int(ck["P"])
        if f"ck{P}_rows" not in d.files:
            continue
        n = 16 * P
        sel = tg[:, 0] < n
        t_tr, h_tr = tg[sel, 2], tg[sel, 3]
        ok_tr = curve_ok[tg[sel, 0]]
        c_tr = np.array([ctx_cue[int(x)] for x in tg[sel, 0]])
        fam = {int(t): {int(h) for h, cnt in Counter(h_tr[t_tr == t].tolist()).items() if cnt >= 2}
               for t in np.unique(t_tr)}
        cls = {}
        for part in (tg[sel, 0] >= n // 2, np.ones(sel.sum(), bool)):
            ans = defaultdict(Counter)
            for t, h, c, okk in zip(t_tr[part], h_tr[part], c_tr[part], ok_tr[part]):
                if okk:
                    ans[(int(t), int(h))][int(c) % 4] += 1
            for key, v in ans.items():
                cls.setdefault(key, v.most_common(1)[0][0])
        rows = d[f"ck{P}_rows"].astype(int)
        M = d[f"ck{P}_match"].astype(float)
        evW, evR, nW, rwin, qv, both = [], defaultdict(list), [], [], [], defaultdict(list)
        for i in range(len(rows)):
            c, t, w, okk = int(rows[i, 0]), int(rows[i, 1]), int(rows[i, 3]), int(rows[i, 5])
            homes = [h for h in fam.get(t, ()) if (t, h) in cls]
            right = [h for h in homes if cls[(t, h)] == c % 4]
            wrong = [h for h in homes if cls[(t, h)] != c % 4]
            if not right:
                continue
            nW.append(len(wrong))
            mr = max(M[i, h] for h in right)
            mw = max((M[i, h] for h in wrong), default=-9.0)
            evW.append(mw <= -0.3)
            for l in LINES:
                evR[l].append(mr >= l)
                both[l].append(mr >= l and mw <= -0.3)
            rwin.append(w in right)
            if w in right:
                qv.append(okk)
        acc = float(rows[:, 5].mean())
        q = float(np.mean(qv)) if qv else float("nan")
        nw = float(np.mean(nW)) if nW else float("nan")
        bounds = [max(0.0, q * (np.mean(both[l]) - nw * Phi(-fair(delta(l))))) for l in LINES]
        print(f"| {run.split('/')[-1].replace('.json', '')} | {P} | {acc:.3f} | {np.mean(rwin):.3f} | {q:.3f} | "
              f"{nw:.1f} | {np.mean(evW):.3f} | " + " | ".join(f"{np.mean(evR[l]):.3f}" for l in LINES) + " | "
              + " | ".join(f"{b:.3f}" for b in bounds) + " |")
print("race term per wrong home at each line: " + ", ".join(f"l={l}: delta {delta(l):.2f}, Phi(-rho) "
                                                              f"{Phi(-fair(delta(l))):.2e}" for l in LINES))
