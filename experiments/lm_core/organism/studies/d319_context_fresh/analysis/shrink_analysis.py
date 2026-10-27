"""d319 trace 3 analysis: the split lineages' context rows, length (over the context length) vs direction (cosine with
the bells, in phase with the key), for the parent and the child after each split, until the parent's next split.
usage: python3 shrink_analysis.py RESULTS_DIR"""
import json
import sys

import numpy as np

T = sys.argv[1]
for s in (353, 356, 354, 358):
    d = json.load(open(f"{T}/shrink_{s}.json"))
    trials, splits = d["trials"], d["splits"]
    print(f"seed {s}: {len(splits)} splits")
    allc = [c for tr in trials for c in tr["cand"]]
    L = np.array([c[2] for c in allc])
    last = np.array([c[6] for c in allc])
    print(f"  every candidate: length median {np.median(L):.2f}; after a failure {np.median(L[last == 0]):.2f} "
          f"(n {np.sum(last == 0)}), after a success {np.median(L[last == 1]):.2f} (n {np.sum(last == 1)}); "
          f"share with length < 0.5: {np.mean(L < 0.5):.2f}")
    for i, (t0, parent, child) in enumerate(splits):
        t1 = next((t for t, p, _ in splits[i + 1:] if p == parent), 10 ** 9)
        stats = {}
        for who, m in (("parent", parent), ("child", child)):
            rows = [c for tr in trials if t0 < tr["trial"] <= t1 for c in tr["cand"] if c[0] == m]
            if not rows:
                continue
            a = np.array([[r[2], r[3], r[4], r[5]] for r in rows])
            stats[who] = f"len {np.median(a[:, 0]):.2f} cos {np.median(np.abs(a[:, 1])):.2f} g {np.median(a[:, 2]):.2f} " \
                         f"|push| {np.median(np.abs(a[:, 3])):.2f} (n {len(rows)})"
        print(f"  t{t0:5d} r{parent}->r{child}: parent {stats.get('parent', '-')} | child {stats.get('child', '-')}")
