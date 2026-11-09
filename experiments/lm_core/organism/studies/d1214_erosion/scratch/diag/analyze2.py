"""TUG-OF-WAR TEST on the spill diagnostic (post hoc, no line). Reads spill.npz, the replay's trace and its JSON.

With write_target "lit", a rewarded trial writes toward its action on every lit slot, and a failed trial cuts the
produced action's component from every lit slot (failure_write "directional"), with ONE cut for all of them (the
_phys_cut left by the last lit slot's evidence step). A spill is HARMFUL when it works against the hit slot's own unit:
  harmful write: a rewarded write toward action a lands on a co-lit slot whose unit's right answer is not a;
  harmful cut:   a failed trial's cut (> 0) of action a lands on a co-lit slot whose unit's right answer IS a.
A slot's unit = the unit it won most at target onsets (whole run; "owner"). A unit = (context class, target).
Tests (no thresholds, reported as they fall):
  T1 harmful spill per window (rates per P), by kind, and how many hit siblings (same target cue, other class);
  T2 for each loss episode of a unit (churn.py's rule, W 24, HI 0.70, LO 0.40): the unit's home before the loss,
     the harmful events on it in the 4 P before the loss start against its own run-average rate, and the snapshot
     answer (right component vs the best other, and which action is the best other) before and after;
  T3 the cut values applied to more than one slot (0, 0 < cut < 1, 1 = a gate opened somewhere).
usage: analyze2.py DIAG_DIR"""
import collections
import json
import os
import sys

import numpy as np

D = sys.argv[1]
z = np.load(os.path.join(D, "spill.npz"), allow_pickle=True)
name = [f for f in os.listdir(D) if f.endswith(".json.trace.npz")][0]
run = json.load(open(os.path.join(D, name[: -len(".trace.npz")])))
tr = np.load(os.path.join(D, name), allow_pickle=True)
pres = np.asarray(tr["pres"])
depth = int(np.asarray(tr["meta"])[2])
L = depth + 1
trial, pos, cue, win = pres[:, 0], pres[:, 1], pres[:, 2], pres[:, 3]
ctx_of_trial = cue[pos == 0]
P_of = lambda p: p // L / 16.0
PMAX = len(pres) // L // 16
WIN = ([(0, 48), (48, 96), (96, 160), (160, 208), (208, 256)] if PMAX >= 256 else [(0, PMAX // 2), (PMAX // 2, PMAX)])
tgt = np.flatnonzero(pos == depth)
unit_at = {int(p): (int(ctx_of_trial[trial[p]]) % 4, int(cue[p])) for p in tgt}

# owners and right answers
own_c = collections.defaultdict(collections.Counter)
for p in tgt:
    own_c[int(win[p])][unit_at[int(p)]] += 1
owner = {h: c.most_common(1)[0][0] for h, c in own_c.items()}
wp, wk, wr, wa, wl, wn, wc = (z["w_pres"], z["w_kind"], z["w_reg"], z["w_act"], z["w_lit"], z["w_litlen"], z["w_cut"])
offs = np.concatenate([[0], np.cumsum(wn)])
lits = [tuple(wl[offs[i]:offs[i + 1]].tolist()) for i in range(len(wp))]
right_c = collections.defaultdict(collections.Counter)
for i in range(len(wp)):
    if wk[i] == "S" and int(wp[i]) in unit_at:
        right_c[unit_at[int(wp[i])]][int(wa[i])] += 1
right = {u: c.most_common(1)[0][0] for u, c in right_c.items()}
print("right answers:", dict(sorted(right.items())))
print("homes per unit (owners):", dict(sorted(collections.Counter(owner.values()).items())))

# harmful events per slot
harm = collections.defaultdict(list)          # slot -> [(p, "w"|"c", action, cut, source unit)]
tally = collections.defaultdict(collections.Counter)
for i in range(len(wp)):
    p = int(wp[i])
    if p not in unit_at:
        continue
    win_i = next((k for k, (lo, hi) in enumerate(WIN) if lo * 16 * L <= p < hi * 16 * L), None)
    if win_i is None:
        continue
    u, a, r = unit_at[p], int(wa[i]), int(wr[i])
    for m in lits[i]:
        if m == r:
            continue
        mu = owner.get(m)
        sib = mu is not None and mu[1] == u[1] and mu[0] != u[0]
        if wk[i] == "S":
            tally[win_i]["spill writes"] += 1
            if mu is not None and right.get(mu) is not None and right[mu] != a:
                tally[win_i]["harmful writes"] += 1
                tally[win_i]["harmful writes on siblings"] += int(sib)
                harm[m].append((p, "w", a, 0.0, u))
        elif wk[i] == "F":
            tally[win_i]["spill cuts"] += 1
            if float(wc[i]) > 0.0:
                tally[win_i]["spill cuts > 0"] += 1
                if mu is not None and right.get(mu) == a:
                    tally[win_i]["harmful cuts"] += 1
                    tally[win_i]["harmful cuts on siblings"] += int(sib)
                    tally[win_i]["harmful full cuts"] += int(float(wc[i]) >= 1.0)
                    harm[m].append((p, "c", a, float(wc[i]), u))
print("== T1 spill per window (counts; per P in brackets)")
keys = ["spill writes", "harmful writes", "harmful writes on siblings", "spill cuts", "spill cuts > 0", "harmful cuts",
        "harmful cuts on siblings", "harmful full cuts"]
for k, (lo, hi) in enumerate(WIN):
    print(f"  P{lo}-{hi}: " + "; ".join(f"{key} {tally[k][key]} [{tally[k][key] / (hi - lo):.2f}]" for key in keys))

# T3 the shared cut
multi = [i for i in range(len(wp)) if wk[i] == "F" and len(lits[i]) > 1]
cv = np.array([float(wc[i]) for i in multi])
print(f"== T3 cuts applied to more than one slot: {len(multi)}; zero {int(np.sum(cv == 0))}, "
      f"partial {int(np.sum((cv > 0) & (cv < 1)))}, full {int(np.sum(cv >= 1))}, unset {int(np.sum(cv < 0))}")

# T2 loss episodes
curve = np.asarray(run["train_curve"], float)
cls_t = ctx_of_trial % 4
tg_t = cue[pos == depth]
W_, HI, LO = 24, 0.70, 0.40
snapP, snap = np.asarray(z["snap_P"]), np.asarray(z["snap"])


def snap_at(P):
    j = int(np.searchsorted(snapP, P, side="right")) - 1
    return max(j, 0)


print("== T2 loss episodes (unit, start P): home before; harmful events on it in the 4 P before (rate vs its run "
      "average per 4 P); answer right/best-other(action) at -8 P, start, +8 P")
n_ep, n_pre = 0, 0
for cl in range(4):
    for tg in sorted(set(int(x) for x in tg_t)):
        idx = np.where((cls_t == cl) & (tg_t == tg))[0]
        ok = curve[idx]
        roll = np.array([ok[max(0, k - W_ + 1):k + 1].mean() for k in range(len(ok))])
        held, down = False, False
        for k in range(W_ - 1, len(ok)):
            if not held and roll[k] >= HI:
                held = True
            elif held and not down and roll[k] < LO:
                down = True
                # the episode's start: the first failure of the run of failures that took the roll below LO
                s = k
                while s > 0 and ok[s - 1] == 0:
                    s -= 1
                p_start = int(idx[s]) * L + depth
                before = [int(idx[j]) * L + depth for j in range(max(0, s - 16), s)]
                homes = collections.Counter(int(win[p]) for p in before)
                h = homes.most_common(1)[0][0] if homes else -1
                lo_p = p_start - 4 * 16 * L
                ev = [e for e in harm.get(h, []) if lo_p <= e[0] < p_start]
                rate = len(harm.get(h, [])) / max(PMAX / 4.0, 1.0)
                n_ep += 1
                n_pre += int(len(ev) > 0)
                r_u = right.get((cl, tg))
                desc = []
                for dP in (-8, 0, 8):
                    j = snap_at(P_of(p_start) + dP)
                    row = snap[j, h, :-1] if h >= 0 else None
                    if row is None or r_u is None:
                        desc.append("-")
                        continue
                    others = np.delete(np.arange(len(row)), r_u)
                    b = int(others[np.argmax(row[others])])
                    desc.append(f"{row[r_u]:.2f}/{row[b]:.2f}({b})")
                srcs = collections.Counter((e[1], e[2], e[4]) for e in ev)
                print(f"  unit ({cl},{tg}) right {r_u} start P {P_of(p_start):.1f}: home {h} (owner {owner.get(h)}); "
                      f"harmful before {len(ev)} vs avg {rate:.1f} {dict(srcs.most_common(4))}; answer "
                      + " | ".join(desc))
            elif held and down and roll[k] >= HI:
                down = False
print(f"  episodes {n_ep}; with harmful events on the home in the 4 P before: {n_pre}")

# T4 every own-class wrong answer by an owner: was the stored answer intact (its right component above every other
# action's, at the last snapshot before) or flipped? Intact-but-wrong points at the recall (avoidance coupling, noise),
# flipped at the answer couplings (spill writes, cuts).
own_w = collections.defaultdict(collections.Counter)
for n in range(len(curve)):
    p = n * L + depth
    if p >= len(pres) or curve[n] == 1:
        continue
    u = (int(ctx_of_trial[n]) % 4, int(cue[p]))
    h = int(win[p])
    if owner.get(h) != u or right.get(u) is None:
        continue
    j = snap_at(P_of(p))
    row = snap[j, h, :-1]
    r_u = right[u]
    others = np.delete(np.arange(len(row)), r_u)
    k = next((i for i, (lo, hi) in enumerate(WIN) if lo <= P_of(p) < hi), len(WIN) - 1)
    own_w[k]["intact" if row[r_u] > row[others].max() else "flipped"] += 1
print("== T4 owners' own-class wrong answers: stored answer intact / flipped at the snapshot before")
for k, (lo, hi) in enumerate(WIN):
    print(f"  P{lo}-{hi}: intact {own_w[k]['intact']}, flipped {own_w[k]['flipped']}")

# T5 acceptance at the owners' own-class trials: the first search of the target presentation accepted its winner or
# not (a rejected winner is quenched through the recall), and the right share in each case
first_acc = {}
for p_, w_, a_, f_ in z["search"]:
    first_acc.setdefault(int(p_), (int(w_), int(a_)))
acc_tab = collections.defaultdict(lambda: collections.Counter())
for n in range(len(curve)):
    p = n * L + depth
    if p >= len(pres):
        continue
    u = (int(ctx_of_trial[n]) % 4, int(cue[p]))
    h = int(win[p])
    if owner.get(h) != u or p not in first_acc:
        continue
    k = next((i for i, (lo, hi) in enumerate(WIN) if lo <= P_of(p) < hi), len(WIN) - 1)
    acc_tab[k][("accepted" if first_acc[p][1] else "rejected", int(curve[n]))] += 1
print("== T5 owners' own-class trials by the first search's acceptance: right share (n)")
for k, (lo, hi) in enumerate(WIN):
    c = acc_tab[k]
    parts = []
    for a in ("accepted", "rejected"):
        nn = c[(a, 0)] + c[(a, 1)]
        parts.append(f"{a} {c[(a, 1)] / nn if nn else float('nan'):.3f} (n {nn})")
    print(f"  P{lo}-{hi}: " + "; ".join(parts))

# T6 who else is lit when an answer is written: each home's role = the presentation kind it wins most (context,
# filler, target); per window and by the write's own kind, the share of writes whose lit set holds a home of each
# role besides the routed one, and the actions written onto filler homes at target trials
role_c = collections.defaultdict(collections.Counter)
for p_ in range(len(pres)):
    role_c[int(win[p_])][int(np.where(pos[p_] == 0, 0, np.where(pos[p_] == depth, 2, 1)))] += 1
role = {h: c.most_common(1)[0][0] for h, c in role_c.items()}
RN = ("context home", "filler home", "target home")
print("== T6 lit sets at answer writes: share of writes reaching a home of each role besides the routed one")
for k, (lo, hi) in enumerate(WIN):
    for wkind_p in (1, 2):                    # writes at filler presentations, at target presentations
        sel = [i for i in range(len(wp)) if lo * 16 * L <= wp[i] < hi * 16 * L
               and int(np.where(pos[int(wp[i])] == 0, 0, np.where(pos[int(wp[i])] == depth, 2, 1))) == wkind_p]
        if not sel:
            continue
        sh = []
        for rr in range(3):
            sh.append(np.mean([any(role.get(m) == rr and m != int(wr[i]) for m in lits[i]) for i in sel]))
        acts = collections.Counter(int(wa[i]) for i in sel if wk[i] == "S" and wkind_p == 2
                                   and any(role.get(m) == 1 and m != int(wr[i]) for m in lits[i]))
        print(f"  P{lo}-{hi} writes at {('context', 'filler', 'target')[wkind_p]} presentations ({len(sel)}): "
              + ", ".join(f"{RN[rr]} {sh[rr]:.3f}" for rr in range(3))
              + (f"; rewarded actions written onto filler homes {dict(acts)}" if acts else ""))
