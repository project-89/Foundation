"""d319 trace analysis: newborn context rows, races after each split, the race law, consistency and push size.
usage: python3 lineages.py RESULTS/trace"""
import json
import sys

import numpy as np

T = sys.argv[1]
SEEDS = (353, 356, 354, 358)
data = {s: json.load(open(f"{T}/trace_{s}.json")) for s in SEEDS}
print("NEWBORN CONTEXT ROWS (share of the row's weight on each kind of bell row; 'ctx' = the split context's memory)")
for s, d in data.items():
    for sp in d["splits"]:
        k = "PQ"[sp["context"]]
        born = np.mean([r[k] for r in sp["born_row"]])
        par = np.mean([r["parent"] for r in sp["born_row"]])
        print(f"  {s} t{sp['trial']:4d} r{sp['parent']}->r{sp['child']}: ctx at race {sp['bells_at_race'][k]:.2f}, "
              f"ctx in newborn row {born:.2f}, parent in newborn row {par:.2f}")
print("RACES AFTER EACH SPLIT (target trials of the split cue until the parent's next split)")
for s, d in data.items():
    for sp in d["splits"]:
        p, c, k, t, T0 = sp["parent"], sp["child"], sp["context"], sp["target"], sp["trial"]
        nxt = [x["trial"] for x in d["splits"] if x["parent"] == p and x["trial"] > T0]
        end = min(nxt) if nxt else 10 ** 9
        res = {True: [0, 0, 0], False: [0, 0, 0]}
        gap = {True: [], False: []}
        for x in d["trials"]:
            if x["trial"] <= T0 or x["t"] != t or x["trial"] > end:
                continue
            own = x["c"] == k
            r = res[own]
            r[2] += 1
            r[0] += x["won"] == p
            r[1] += x["won"] == c
            cd = {row[0]: row for row in x["cand"]}
            if p in cd and c in cd:
                gap[own].append(cd[c][3] - cd[p][3])
        o, w = res[True], res[False]
        print(f"  {s} t{T0:4d} r{p}->r{c}: child's context: parent wins {o[0] / max(o[2], 1):.2f}, child "
              f"{o[1] / max(o[2], 1):.2f} (n {o[2]}), drive gap child-parent {np.mean(gap[True]) if gap[True] else np.nan:+.2f}"
              f" | parent's context: parent {w[0] / max(w[2], 1):.2f}, child {w[1] / max(w[2], 1):.2f}, gap "
              f"{np.mean(gap[False]) if gap[False] else np.nan:+.2f}")
print("RACE LAW (top two candidates with key matches within 0.05: P(first wins) vs context-drive gap)")
X, Y = [], []
for d in data.values():
    for x in d["trials"]:
        c = sorted(x["cand"], key=lambda r: -r[1])
        if len(c) < 2 or abs(c[0][1] - c[1][1]) > 0.05 or x["won"] not in (c[0][0], c[1][0]):
            continue
        X.append(c[0][3] - c[1][3])
        Y.append(int(x["won"] == c[0][0]))
X, Y = np.array(X), np.array(Y)
for lo, hi in zip([-9, -2, -1, -0.5, 0, 0.5, 1, 2], [-2, -1, -0.5, 0, 0.5, 1, 2, 9]):
    m = (X >= lo) & (X < hi)
    print(f"  gap [{lo:5.2f},{hi:5.2f}): n {m.sum():4d}  P {Y[m].mean():.2f}")
ll = lambda sc: np.sum(Y * np.log(1 / (1 + np.exp(-X / sc)) + 1e-12) + (1 - Y) * np.log(1 - 1 / (1 + np.exp(-X / sc)) + 1e-12))
print(f"  logistic scale {max(np.linspace(0.05, 2, 400), key=ll):.3f} (n {len(X)})")
print("CONSISTENCY FACTOR AND PUSH SIZE (first 200 trials of the split cue after each of the first 4 splits)")
for s, d in data.items():
    for sp in d["splits"][:4]:
        for m, role in ((sp["parent"], "parent"), (sp["child"], "child")):
            L = [r for x in d["trials"] if x["trial"] > sp["trial"] and x["t"] == sp["target"] for r in x["cand"] if r[0] == m][:200]
            if L:
                L = np.array(L)
                print(f"  {s} t{sp['trial']:4d} r{m:<2d} {role:6s}: g {L[:, 5].mean():.2f}  |push| {L[:, 4].mean():.2f}")
