"""Is an owner's wrong action the one whose filler slots are strongest (post hoc, no line)? Per owner own-class trial
(continuation records, blocks before the trial): for each action a, the largest answer norm among the filler slots
storing a (argmax of |code^H A|), and its sum; at wrong answers, whether the produced action is the strongest wrong
action, against chance (1/3).
usage: ignite.py OUT.json"""
import collections
import json
import os
import sys

import numpy as np

z = np.load(sys.argv[1] + ".rec.npz", allow_pickle=True)
tr, blocks = z["trials"], z["blocks"]
tz = np.load(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "..", "diag", "L16_106_t0_diag.json.trace.npz"),
             allow_pickle=True)
p = np.asarray(tz["pres"]); dep = int(np.asarray(tz["meta"])[2])
rc = collections.defaultdict(collections.Counter)
for q in range(len(p)):
    rc[int(p[q, 3])][0 if p[q, 1] == 0 else (2 if p[q, 1] == dep else 1)] += 1
role = {h: c.most_common(1)[0][0] for h, c in rc.items()}
fill = np.array([role.get(s, -1) == 1 for s in range(blocks.shape[1])])
units = [(int(tr[k, 1]) % 4, int(tr[k, 2])) for k in range(len(tr))]
win, rightc = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter)
for k in range(len(tr)):
    if tr[k, 5] == 1:
        win[units[k]][int(tr[k, 3])] += 1
        rightc[units[k]][int(tr[k, 4])] += 1
owner = {u: c.most_common(1)[0][0] for u, c in win.items()}
right = {u: c.most_common(1)[0][0] for u, c in rightc.items()}
hit = collections.Counter()
for k in range(len(tr)):
    u, h, act, ok = units[k], int(tr[k, 3]), int(tr[k, 4]), int(tr[k, 5])
    if owner.get(u) != h or ok:
        continue
    st = blocks[k, :, :-1].argmax(axis=1)
    nm = blocks[k, :, -1]
    mx = np.zeros(4); sm = np.zeros(4)
    for s in np.flatnonzero(fill):
        mx[st[s]] = max(mx[st[s]], nm[s]); sm[st[s]] += nm[s]
    r = right[u]
    wrong = [a for a in range(4) if a != r]
    hit["n"] += 1
    hit["max"] += int(act == max(wrong, key=lambda a: mx[a]))
    hit["sum"] += int(act == max(wrong, key=lambda a: sm[a]))
    hit["min"] += int(act == min(wrong, key=lambda a: mx[a]))
print(f"wrong answers {hit['n']}: the produced action is the wrong action with the strongest filler slot "
      f"{hit['max']} ({hit['max'] / hit['n']:.2f}), the largest filler sum {hit['sum']} ({hit['sum'] / hit['n']:.2f}), "
      f"the weakest {hit['min']} ({hit['min'] / hit['n']:.2f}); chance 0.33")
k = len(tr) // 2
st = blocks[k, :, :-1].argmax(axis=1); nm = blocks[k, :, -1]
print("mid-run filler slots (slot: stored action, norm):",
      sorted(((int(s), int(st[s]), round(float(nm[s]), 2)) for s in np.flatnonzero(fill)), key=lambda x: -x[2])[:16])
