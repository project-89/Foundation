"""11.215 H-HORIZON: answer_chain.py (studies/d1214_erosion/scratch, DESIGN 11.214) with the windows extended past
256 per combination for runs trained longer (P 256-384 and 384-512); serving homes, as there, from the run's second
half (CHAIN_SHARE). Otherwise identical.
The owners' own-class answers as a chain (post hoc, no line). Per run and window: over each owner's consecutive
own-class trials (its stolen wins skipped, as in 11.155's cascade.py), the slip e = P(wrong | last right), the
persistence w = P(wrong | last wrong), the chain's stationary right share q* = (1 - w)/(1 - w + e) against the measured
right share q, and the second-order test: P(wrong | two wrong) against P(wrong | right, then wrong) (Markov: equal).
usage: answer_chain.py RUN.json ..."""
import json
import sys
from collections import Counter, defaultdict

import numpy as np

for run in sys.argv[1:]:
    r = json.load(open(run))
    z = np.load(run + ".trace.npz", allow_pickle=True)
    p = np.asarray(z["pres"])
    D = int(np.asarray(z["meta"])[2])
    rew = np.asarray(r["train_curve"], int)
    n_train = len(rew)
    m0, mD = p[:, 1] == 0, p[:, 1] == D
    ctx = np.full(n_train, -1); ctx[p[m0, 0]] = p[m0, 2]
    tg = np.full(n_train, -1); tg[p[mD, 0]] = p[mD, 2]
    th = np.full(n_train, -1); th[p[mD, 0]] = p[mD, 3]
    d = defaultdict(Counter)
    for n in range(n_train // 2, n_train):
        if rew[n] == 1:
            d[(ctx[n] % 4, tg[n])][th[n]] += 1
    SHARE = float(__import__("os").environ.get("CHAIN_SHARE", "1.01"))      # >1: the top home only (as first run)
    if SHARE > 1.0:
        owner = {k: v.most_common(1)[0][0] for k, v in d.items()}
        own_of = {h: k for k, h in owner.items()}
    else:                                        # every home holding at least SHARE of the unit's rewarded wins
        own_of = {}
        for k, v in d.items():
            tot = sum(v.values())
            for h, cnt in v.items():
                if cnt >= SHARE * tot and h not in own_of:
                    own_of[h] = k
    seqs = defaultdict(list)                     # home -> [(trial, ok)] over its own-class trials
    for n in range(n_train):
        h = int(th[n])
        if h in own_of and own_of[h] == (int(ctx[n]) % 4, int(tg[n])):
            seqs[h].append((n, int(rew[n])))
    P_of = lambda n: (n + 1) / 16.0
    wins = [(0, 48), (48, 96), (96, 160), (160, 208), (208, 256)]
    if n_train > 16 * 256:                       # the horizon runs (11.215 H-HORIZON): the windows past 256
        wins += [(256, 384), (384, 512)]
    print(f"== {run.split('/')[-1]} (D {D}; eval {r['eval']['target']:.3f})")
    print("  | P | own trials | q measured | e (slip) | w (persist) | q* | P(wrong | wrong, wrong) | P(wrong | right, wrong) |")
    for lo, hi in wins:
        tr = Counter()
        second = Counter()
        n_own, n_ok = 0, 0
        for h, s in seqs.items():
            for j in range(1, len(s)):
                n, ok = s[j]
                if not (lo <= P_of(n) < hi):
                    continue
                prev = s[j - 1][1]
                tr[(prev, ok)] += 1
                if j >= 2 and prev == 0:
                    second[(s[j - 2][1], ok)] += 1
            for n, ok in s:
                if lo <= P_of(n) < hi:
                    n_own += 1
                    n_ok += ok
        e = tr[(1, 0)] / max(tr[(1, 0)] + tr[(1, 1)], 1)
        w = tr[(0, 0)] / max(tr[(0, 0)] + tr[(0, 1)], 1)
        qs = (1 - w) / (1 - w + e) if (1 - w + e) > 0 else float("nan")
        ww = second[(0, 0)] / max(second[(0, 0)] + second[(0, 1)], 1)
        rw = second[(1, 0)] / max(second[(1, 0)] + second[(1, 1)], 1)
        nww = second[(0, 0)] + second[(0, 1)]
        nrw = second[(1, 0)] + second[(1, 1)]
        print(f"  | {lo}-{hi} | {n_own} | {n_ok / max(n_own, 1):.3f} | {e:.3f} | {w:.3f} (n {tr[(0, 0)] + tr[(0, 1)]}) | "
              f"{qs:.3f} | {ww:.2f} (n {nww}) | {rw:.2f} (n {nrw}) |")
