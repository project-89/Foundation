"""answer_chain.py's chain on a continuation's records (post hoc; C1's preregistered "owners' late slip, all serving
homes, P 208-256"): serving homes = every home holding at least 15% of a unit's rewarded wins over the continuation
(P from the pickle to 256: the late half of the run, as answer_chain takes the run's second half); over each serving
home's consecutive own-class trials, the slip e = P(wrong | last right) and the persistence w, per window.
usage: chain_cont.py OUT.json ..."""
import json
import sys
from collections import Counter, defaultdict

import numpy as np

SHARE = 0.15
for run in sys.argv[1:]:
    out = json.load(open(run))
    z = np.load(run + ".rec.npz", allow_pickle=True)
    tr = z["trials"]                                         # i, c, t, reg, act, ok, avoid
    d = defaultdict(Counter)
    for i, c, t, h, a, ok, av in tr:
        if ok:
            d[(int(c) % 4, int(t))][int(h)] += 1
    own_of = {}
    for k, v in d.items():
        tot = sum(v.values())
        for h, cnt in v.items():
            if cnt >= SHARE * tot and h not in own_of:
                own_of[h] = k
    seqs = defaultdict(list)
    for i, c, t, h, a, ok, av in tr:
        if own_of.get(int(h)) == (int(c) % 4, int(t)):
            seqs[int(h)].append((int(i), int(ok)))
    ev = out["eval"]
    print(f"== {run.split('/')[-1]}: eval target {ev['target']:.4f}, filler {ev.get('filler', float('nan')):.4f}, "
          f"context {ev.get('context', float('nan')):.4f}; serving homes {len(own_of)}")
    for lo, hi in ((160, 208), (208, 256), (160, 256)):
        T = Counter(); n_own = n_ok = 0
        for h, s in seqs.items():
            for j in range(len(s)):
                n, ok = s[j]
                if not (lo <= (n + 1) / 16.0 < hi):
                    continue
                n_own += 1; n_ok += ok
                if j >= 1:
                    T[(s[j - 1][1], ok)] += 1
        e = T[(1, 0)] / max(T[(1, 0)] + T[(1, 1)], 1)
        w = T[(0, 0)] / max(T[(0, 0)] + T[(0, 1)], 1)
        print(f"   P {lo}-{hi}: own trials {n_own}, right {n_ok / max(n_own, 1):.3f}, slip e {e:.3f} "
              f"(n {T[(1, 0)] + T[(1, 1)]}), persistence w {w:.3f} (n {T[(0, 0)] + T[(0, 1)]})")
