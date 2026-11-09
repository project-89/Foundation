"""Unit churn in a finished ladder run (post hoc reading, no line). A unit = (context class c % 4, target): the two
contexts of a class share the target's answer. From the training record (every trial's target outcome, aligned with
the trial's context and target cues), each unit's rolling accuracy over its own last W trials. After the unit first
holds (rolling >= HI), a loss episode starts when it falls below LO and ends when it is back above HI.
usage: churn.py RUN.json [W]"""
import json
import sys

import numpy as np

path = sys.argv[1]
W = int(sys.argv[2]) if len(sys.argv) > 2 else 24
HI, LO = 0.70, 0.40
r = json.load(open(path))
z = np.load(path + ".trace.npz", allow_pickle=True)
pres = np.asarray(z["pres"])
meta = np.asarray(z["meta"])
depth = int(meta[2])
curve = np.asarray(r["train_curve"], float)
c = pres[pres[:, 1] == 0][:, 2]
t = pres[pres[:, 1] == depth][:, 2]
n = len(curve)
P_of = lambda i: (i + 1) / 16.0          # trials per combination at trial i (16 combos)
tot_after, down_after, episodes, firsts = 0, 0, 0, []
lines = []
for cl in range(4):
    for tg in (8, 9):
        idx = np.where(((c % 4) == cl) & (t == tg))[0]
        ok = curve[idx]
        roll = np.array([ok[max(0, k - W + 1):k + 1].mean() for k in range(len(ok))])
        held, down, eps, first = False, False, [], None
        for k in range(W - 1, len(ok)):
            if not held and roll[k] >= HI:
                held, first = True, k
            elif held and not down and roll[k] < LO:
                down, start = True, k
            elif held and down and roll[k] >= HI:
                down = False
                eps.append((P_of(idx[start]), P_of(idx[k])))
            if held:
                tot_after += 1
                down_after += int(down)
        if down:
            eps.append((P_of(idx[start]), None))
        episodes += len(eps)
        firsts.append(P_of(idx[first]) if first is not None else None)
        lines.append(f"  unit ({cl},{tg}): first held at P {P_of(idx[first]) if first is not None else '-':>5}  "
                     f"loss episodes {len(eps)}: " + ", ".join(f"P {a:.0f}-{(f'{b:.0f}' if b else 'end')}" for a, b in eps))
q = down_after / max(tot_after, 1)
print(f"{path.split('/')[-1]}: depth {depth}, W {W}; units held {sum(f is not None for f in firsts)}/8; "
      f"loss episodes {episodes}; share of held time down {q:.3f}")
print("\n".join(lines))
