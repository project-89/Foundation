"""C1's preregistered reading (DESIGN 11.214, committed 8b388f42b before it ran), applied as written:
  CAUSE      if C1's final evaluation >= 0.90, its owners' late slip (all serving homes, P 208-256) <= 0.05, and its
             fillers (the final evaluation's) >= 0.95;
  NOT CAUSE  if the evaluation is within 0.05 of 0.810 (C0, as built);
  otherwise  two more matched paths per arm decide (reported as IN BETWEEN; a result outside both, e.g. below 0.760,
             is reported as such).
usage: judge_c1.py C1.json C0.json"""
import json
import subprocess
import sys

import numpy as np

c1, c0 = sys.argv[1], sys.argv[2]


def late_slip(run):
    z = np.load(run + ".rec.npz", allow_pickle=True)
    tr = z["trials"]
    from collections import Counter, defaultdict
    d = defaultdict(Counter)
    for i, c, t, h, a, ok, av in tr:
        if ok:
            d[(int(c) % 4, int(t))][int(h)] += 1
    own_of = {}
    for k, v in d.items():
        tot = sum(v.values())
        for h, cnt in v.items():
            if cnt >= 0.15 * tot and h not in own_of:
                own_of[h] = k
    seqs = defaultdict(list)
    for i, c, t, h, a, ok, av in tr:
        if own_of.get(int(h)) == (int(c) % 4, int(t)):
            seqs[int(h)].append((int(i), int(ok)))
    T = Counter()
    for h, s in seqs.items():
        for j in range(1, len(s)):
            n, ok = s[j]
            if 208 <= (n + 1) / 16.0 < 256:
                T[(s[j - 1][1], ok)] += 1
    return T[(1, 0)] / max(T[(1, 0)] + T[(1, 1)], 1), T[(1, 0)] + T[(1, 1)]


o1, o0 = json.load(open(c1)), json.load(open(c0))
ev1, ev0 = o1["eval"]["target"], o0["eval"]["target"]
f1 = o1["eval"].get("filler", float("nan"))
e1, n1 = late_slip(c1)
e0, n0 = late_slip(c0)
print(f"C1 ({o1['variant']}): eval {ev1:.4f}, fillers {f1:.4f}, contexts {o1['eval'].get('context', float('nan')):.4f}, "
      f"late slip {e1:.3f} (n {n1}), trained last-1536 {np.mean(o1['curve']):.4f}")
print(f"C0 ({o0['variant']}): eval {ev0:.4f}, fillers {o0['eval'].get('filler', float('nan')):.4f}, late slip {e0:.3f} "
      f"(n {n0}), trained last-1536 {np.mean(o0['curve']):.4f}")
cause = ev1 >= 0.90 and e1 <= 0.05 and f1 >= 0.95
notc = abs(ev1 - 0.810) <= 0.05
verdict = ("CAUSE (all three conditions hold)" if cause else
           "NOT THE CAUSE (evaluation within 0.05 of 0.810)" if notc else
           ("BELOW BOTH (evaluation more than 0.05 under 0.810): the cap does not rescue" if ev1 < 0.760 else
            "IN BETWEEN: two more matched paths per arm decide"))
print(f"conditions: eval >= 0.90 {ev1 >= 0.90}; late slip <= 0.05 {e1 <= 0.05}; fillers >= 0.95 {f1 >= 0.95}; "
      f"|eval - 0.810| <= 0.05 {notc}")
print("C1 READS:", verdict)
