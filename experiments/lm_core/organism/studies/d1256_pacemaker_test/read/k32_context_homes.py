"""Post hoc, descriptive (after judge_1256.py was read; nothing is judged here): context homes inside a target's
family in the K = 32 runs. A context home is a slot that won at least 100 context presentations in training. The
family and the class are race_k32.py's (a slot that won at least two of the target's training presentations; classed
only if it answered right at least once).
usage: k32_context_homes.py RUN.json [...]"""
import sys
from collections import Counter, defaultdict

import numpy as np


def look(run):
    d = np.load(run + ".trace.npz")
    pres, rows, M = d["pres"].astype(int), d["rows"].astype(int), d["match"].astype(float)
    n_trials = int(pres[:, 0].max()) + 1
    cx = pres[pres[:, 1] == 0]
    ctx = {int(x[0]): int(x[2]) for x in cx}
    cwins = Counter(cx[:, 3].tolist())
    tg = pres[pres[:, 1] == 1]
    n, classed = 0, 0
    out = []
    for t in np.unique(tg[:, 2]):
        mine_t = tg[tg[:, 2] == t]
        for h, k in sorted(Counter(mine_t[:, 3].tolist()).items()):
            if k < 2 or cwins.get(h, 0) < 100:
                continue
            w = mine_t[mine_t[:, 3] == h]
            item = Counter(cx[cx[:, 3] == h, 2].tolist()).most_common(1)[0]
            right = int(w[:, 4].sum())
            sel = rows[:, 1] == t
            m = M[sel, h]
            n += 1
            classed += int(right > 0)
            out.append(f"   target {int(t)} slot {int(h)}: home of context {int(item[0])} ({int(item[1])} of its presentations); "
                       f"target wins {k} at trials {sorted(int(x) for x in w[:, 0])} of {n_trials}, right {right} "
                       f"({'classed' if right else 'no class, left out of the measure'}); match at this target's evaluation "
                       f"onsets {m.min():+.2f} to {m.max():+.2f}; target wins in the evaluation {int(np.sum(rows[:, 3] == h))}")
    print(f"{run.split('/')[-1]}: context homes in a target's family {n}, classed {classed}")
    for s in out:
        print(s)
    return n, classed


tot = defaultdict(lambda: [0, 0, 0])
for r in sys.argv[1:]:
    n, c = look(r)
    arm = r.split("/")[-1].rsplit("_", 1)[0]
    tot[arm][0] += n
    tot[arm][1] += c
    tot[arm][2] += 1
print()
for arm, (n, c, k) in tot.items():
    print(f"{arm}: {n} such slots in {k} runs, {c} classed")
