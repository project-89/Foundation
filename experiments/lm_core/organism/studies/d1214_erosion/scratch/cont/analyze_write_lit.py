"""At each target presentation of a continuation (post hoc, no line): the slots lit at the target's write (after the
recall, when the outcome arrives) against the race's end (the recall record), with each lit slot's role (the
diagnostic trace's: the presentation kind it wins most) and its stored action (argmax of |code^H A| before the trial).
Asks: at the owners' wrong answers, do the lit filler slots store the PRODUCED action? at right answers, the right one?
And is the produced wrong action the last filler's (the mouth's carry-over)?
usage: analyze_write_lit.py OUT.json RUN.json"""
import collections
import json
import os
import sys

import numpy as np

out = json.load(open(sys.argv[1]))
run = json.load(open(sys.argv[2]))
z = np.load(sys.argv[1] + ".rec.npz", allow_pickle=True)
tr, blocks = z["trials"], z["blocks"]
W, litn, litf = z["writes"], z["lit_n"], z["lit"]
offs = np.concatenate([[0], np.cumsum(litn)])
fillers, facts = run["fillers"], run["filler_actions"]
last_act = int(facts[-1])
print(f"last filler {fillers[-1]} (action {last_act}); filler actions by position {facts}")
diag = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "..", "diag", "L16_106_t0_diag.json.trace.npz")
tz = np.load(diag, allow_pickle=True)
p = np.asarray(tz["pres"]); dep = int(np.asarray(tz["meta"])[2])
rc = collections.defaultdict(collections.Counter)
for q in range(len(p)):
    rc[int(p[q, 3])][0 if p[q, 1] == 0 else (2 if p[q, 1] == dep else 1)] += 1
role = {h: c.most_common(1)[0][0] for h, c in rc.items()}
# writes at target presentations, by absolute trial
wt = collections.defaultdict(list)
for j in range(len(W)):
    if W[j, 1] == 2:
        wt[int(W[j, 0])].append((int(W[j, 2]), int(W[j, 3]), int(W[j, 4]), litf[offs[j]:offs[j + 1]].tolist()))
units = [(int(tr[k, 1]) % 4, int(tr[k, 2])) for k in range(len(tr))]
win, rightc = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter)
for k in range(len(tr)):
    if tr[k, 5] == 1:
        win[units[k]][int(tr[k, 3])] += 1
        rightc[units[k]][int(tr[k, 4])] += 1
owner = {u: c.most_common(1)[0][0] for u, c in win.items()}
right = {u: c.most_common(1)[0][0] for u, c in rightc.items()}
T = collections.Counter()
fill_match = collections.defaultdict(lambda: [0, 0, 0])     # (ok, half) -> [trials with a lit filler, filler stores produced, filler stores right]
wrong_act = collections.Counter()
by_halves = collections.defaultdict(lambda: collections.Counter())
for k in range(len(tr)):
    i, u, h, act, ok = int(tr[k, 0]), units[k], int(tr[k, 3]), int(tr[k, 4]), int(tr[k, 5])
    if owner.get(u) != h:
        continue
    half = 0 if i < 16 * 208 else 1
    ws = wt.get(i, [])
    if not ws:
        T[("no write", ok)] += 1
        continue
    lit = ws[-1][3]
    stored = {s: int(np.argmax(blocks[k, s, :-1])) for s in lit}
    norm = {s: float(blocks[k, s, -1]) for s in lit}
    fl = [s for s in lit if role.get(s, 2) == 1]
    T[("winner lit at write", ok, h in lit)] += 1
    T[("a filler lit", ok, bool(fl))] += 1
    if fl:
        top = max(fl, key=lambda s: norm[s])
        fill_match[(ok, half)][0] += 1
        fill_match[(ok, half)][1] += int(stored[top] == act)
        fill_match[(ok, half)][2] += int(stored[top] == right[u])
    if not ok:
        wrong_act[(act == last_act, half)] += 1
        by_halves[half][act] += 1
print("owners' own-class target trials:")
for key in sorted(T, key=str):
    print("  ", key, T[key])
print("the largest-norm lit filler slot at the write: (ok, half) -> trials with a lit filler, it stores the PRODUCED"
      " action, it stores the unit's RIGHT action")
for key in sorted(fill_match):
    a, b, c = fill_match[key]
    print(f"   ok={key[0]} {'P160-208' if key[1] == 0 else 'P208-256'}: {a}, produced {b} ({b / max(a, 1):.2f}), "
          f"right {c} ({c / max(a, 1):.2f})")
print("wrong answers = the last filler's action:", dict(wrong_act))
print("wrong answers by action, per half:", {h: dict(sorted(c.items())) for h, c in by_halves.items()})
