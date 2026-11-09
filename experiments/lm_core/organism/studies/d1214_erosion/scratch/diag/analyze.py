"""Read the spill diagnostic (spill.npz + the replay's trace) for L16 106 tag 0. Post hoc, no line.
usage: analyze.py DIAG_DIR [HOME ...]"""
import collections
import json
import os
import sys

import numpy as np

D = sys.argv[1]
homes_of_interest = [int(h) for h in sys.argv[2:]] or [11, 103, 104]
z = np.load(os.path.join(D, "spill.npz"), allow_pickle=True)
name = [f for f in os.listdir(D) if f.endswith(".json.trace.npz")][0]
tr = np.load(os.path.join(D, name), allow_pickle=True)
pres = np.asarray(tr["pres"])                       # trial, pos, cue, winner, 1  (one row per training presentation)
depth = int(np.asarray(tr["meta"])[2])
L = depth + 1
trial, pos, cue, win = pres[:, 0], pres[:, 1], pres[:, 2], pres[:, 3]
ctx_of_trial = cue[pos == 0]
kind_of = np.where(pos == 0, 0, np.where(pos == depth, 2, 1))     # 0 context, 1 filler, 2 target
KIND = ("context", "filler", "target")
Pof = lambda p: p // L / 16.0
PMAX = len(pres) // L // 16
WIN = ([(0, 48), (48, 96), (96, 160), (160, 208), (208, 256)] if PMAX >= 256 else [(0, PMAX // 2), (PMAX // 2, PMAX)])

# a home's family: the target cue it wins most (targets only), and its unit (class, target)
fam = collections.defaultdict(collections.Counter)
unit = collections.defaultdict(collections.Counter)
for i in np.flatnonzero(pos == depth):
    fam[int(win[i])][int(cue[i])] += 1
    unit[int(win[i])][(int(ctx_of_trial[trial[i]]) % 4, int(cue[i]))] += 1
family = {h: c.most_common(1)[0][0] for h, c in fam.items()}
owner = {h: c.most_common(1)[0][0] for h, c in unit.items()}

# acceptance by kind and window (first search of each presentation)
s = z["search"]
first = {}
for p_, w_, a_, f_ in s:
    first.setdefault(int(p_), (int(w_), int(a_), int(f_)))
print("== not accepted (share of presentations), by kind")
for lo, hi in WIN:
    row = []
    for k in range(3):
        idx = [p for p in range(lo * 16 * L, hi * 16 * L) if kind_of[p] == k]
        na = np.mean([1 - first[p][1] for p in idx]) if idx else float("nan")
        row.append(f"{KIND[k]} {na:.3f}")
    print(f"  P{lo}-{hi}: " + "; ".join(row))
refiles = collections.Counter(int(p_) for p_, *_ in s)
print("  presentations with a second search (refiles):", sum(1 for v in refiles.values() if v > 1))

# answer writes: spill by kind and window
wp, wk, wr, wa, wl, wn, wc = (z["w_pres"], z["w_kind"], z["w_reg"], z["w_act"], z["w_lit"], z["w_litlen"], z["w_cut"])
offs = np.concatenate([[0], np.cumsum(wn)])
lits = [tuple(wl[offs[i]:offs[i + 1]].tolist()) for i in range(len(wp))]
print("== answer writes: share whose lit set is not exactly the routed home; share missing the routed home; mean lit")
for lo, hi in WIN:
    for k in (0, 2):
        sel = [i for i in range(len(wp)) if lo * 16 * L <= wp[i] < hi * 16 * L and kind_of[wp[i]] == k]
        if not sel:
            continue
        ne = np.mean([lits[i] != (int(wr[i]),) for i in sel])
        miss = np.mean([int(wr[i]) not in lits[i] for i in sel])
        ml = np.mean([len(lits[i]) for i in sel])
        fam_share = []
        for i in sel:
            for m in lits[i]:
                if m != int(wr[i]):
                    fam_share.append(family.get(m, -1) == family.get(int(wr[i]), -2))
        fs = f"; spilled-on slots of the routed home's target family {np.mean(fam_share):.2f}" if fam_share else ""
        print(f"  P{lo}-{hi} {KIND[k]}: writes {len(sel)}; not exactly routed {ne:.3f}; routed not lit {miss:.3f}; "
              f"mean lit {ml:.2f}{fs}")

# the right action per unit (from rewarded target writes routed to an owner of that unit)
right = collections.defaultdict(collections.Counter)
for i in range(len(wp)):
    p = int(wp[i])
    if wk[i] == "S" and kind_of[p] == 2:
        right[(int(ctx_of_trial[trial[p]]) % 4, int(cue[p]))][int(wa[i])] += 1
right = {u: c.most_common(1)[0][0] for u, c in right.items()}
print("== right actions per unit:", dict(sorted(right.items())))

snapP, snap = z["snap_P"], z["snap"]
for h in homes_of_interest:
    u = owner.get(h)
    print(f"== home {h}: family target {family.get(h)}, unit {u}, right action {right.get(u)}")
    for lo, hi in WIN:
        own, spill = collections.Counter(), collections.Counter()
        for i in range(len(wp)):
            p = int(wp[i])
            if not (lo * 16 * L <= p < hi * 16 * L) or h not in lits[i]:
                continue
            tu = (int(ctx_of_trial[trial[p]]) % 4, int(cue[p])) if kind_of[p] == 2 else KIND[kind_of[p]]
            key = (wk[i], tu, int(wa[i]))
            (own if int(wr[i]) == h else spill)[key] += 1
        print(f"  P{lo}-{hi}: routed writes {sum(own.values())} {dict(own.most_common(4))}")
        print(f"           spilled writes {sum(spill.values())} {dict(spill.most_common(6))}")
    if u in right:
        a = right[u]
        traj = [(float(snapP[j]), float(snap[j, h, a]), float(np.max(np.delete(snap[j, h, :-1], a)))) for j in
                range(0, len(snapP), 16)]
        print("  answer along the right action vs the best other (every 16 P):",
              ", ".join(f"P{P:.0f} {r:.2f}/{o:.2f}" for P, r, o in traj))
cuts = wc[wk == "F"]
print("== failure cuts: n", len(cuts), "zero", int(np.sum(cuts == 0)), "positive", int(np.sum(cuts > 0)),
      "unset", int(np.sum(cuts < 0)), "mean positive", float(np.mean(cuts[cuts > 0])) if np.any(cuts > 0) else None)
