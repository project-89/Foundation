"""11.155/11.156: the credit-assignment cascade read from a probe_trace2 trace (training only).
usage: python3 cascade.py RUN.json   (reads RUN.json and RUN.json.trace.npz)
Prints: training by sixteenths; the largest fall below the best earlier sixteenth from the third on; the owners; the
errors by kind; P(own-class answer wrong | the home's previous win was stolen / own-right / own-wrong); own-class wrong
answers by sixteenth; the evaluation."""
import json
import sys
from collections import Counter, defaultdict

import numpy as np

run = sys.argv[1]
r = json.load(open(run))
z = np.load(run + ".trace.npz")
p = z["pres"]
D = int(z["meta"][1])
tr = p[:, 5] == 1
n_train = int(p[tr, 0].max()) + 1
P = p[tr]
mD, m0 = P[:, 1] == D, P[:, 1] == 0
ctx = np.full(n_train, -1); ctx[P[m0, 0].astype(int)] = P[m0, 2]
tg = np.full(n_train, -1); tg[P[mD, 0].astype(int)] = P[mD, 2]
th = np.full(n_train, -1); th[P[mD, 0].astype(int)] = P[mD, 3]
t = z["tgt_int"]; tt = t[t[:, 0] < n_train]; tt = tt[np.argsort(tt[:, 0])]
rew = tt[:, 5]
NB = 16; size = n_train // NB
curve = [float(rew[b * size:(b + 1) * size].mean()) for b in range(NB)]
fall = max(max(curve[:b]) - curve[b] for b in range(2, NB))
print("training by sixteenths", [round(c, 2) for c in curve], f"| largest fall below an earlier best (from the 3rd): {fall:.2f}")
d = defaultdict(Counter)
for n in range(n_train // 2, n_train):
    if rew[n] == 1:
        d[(ctx[n] % 4, tg[n])][th[n]] += 1
owner = {k: v.most_common(1)[0][0] for k, v in d.items()}
inv = {v: k for k, v in owner.items()}
mate_err = right_wrong = stray = 0
ev = defaultdict(list)
for n in range(n_train):
    h, key = int(th[n]), (int(ctx[n]) % 4, int(tg[n]))
    r_ = owner.get(key)
    if rew[n] == 0:
        mates = {hh for (c, q), hh in owner.items() if q == tg[n] and hh != r_}
        if h in mates: mate_err += 1
        elif h == r_: right_wrong += 1
        else: stray += 1
    if h in inv:
        ev[h].append((n, ("own_ok" if rew[n] == 1 else "own_bad") if owner.get(key) == h else "stolen"))
print(f"owners {len(owner)} homes {sorted(set(owner.values()))}; errors {int((rew == 0).sum())}: cue-mate {mate_err}, right home wrong answer {right_wrong}, other homes {stray}")
after = {"stolen": [], "own_ok": [], "own_bad": []}
for h, seq in ev.items():
    for (n1, k1), (n2, k2) in zip(seq, seq[1:]):
        if k2 != "stolen":
            after[k1].append(k2 == "own_bad")
ps = {k: (np.mean(v) if v else float("nan"), len(v)) for k, v in after.items()}
ratio = ps["stolen"][0] / ps["own_ok"][0] if ps["own_ok"][0] > 0 else float("nan")
print("P(own-class answer wrong | previous win stolen) %.3f (n %d), | own right %.3f (n %d), | own wrong %.3f (n %d); ratio stolen/own-right %.2f"
      % (ps["stolen"][0], ps["stolen"][1], ps["own_ok"][0], ps["own_ok"][1], ps["own_bad"][0], ps["own_bad"][1], ratio))
ob = np.zeros(NB, int); st = np.zeros(NB, int)
for h, seq in ev.items():
    for n, k in seq:
        b = min(n // size, NB - 1)
        ob[b] += k == "own_bad"; st[b] += k == "stolen"
print("own-class wrong answers by sixteenth", ob.tolist())
print("stolen wins by sixteenth           ", st.tolist())
print("stats", {k: v for k, v in r["stats"].items() if k.startswith(("place", "context_s", "recruit", "sibling", "outcome_lit_multi"))})
print(f"evaluation {r['eval']['target']:.3f} (nulls {r['shuffled']['target']:.3f} / {r['frozen']['target']:.3f})")
