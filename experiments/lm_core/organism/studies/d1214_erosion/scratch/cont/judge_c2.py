"""C2's preregistered reading (DESIGN 11.214, committed bdb73f432 before it ran), applied as written:
  SUPPORTS the cap as an arm candidate if all of: the final evaluation >= 0.90; fillers >= 0.95; the owners' late slip
           (all serving homes, P 208-256) <= 0.05; the training share over P 64-96 >= 0.598 (as built minus 0.05);
  SLOWS EARLY LEARNING if the P 64-96 share < 0.548 (as built minus 0.10);
  otherwise reported as it is.
Serving homes: every home holding at least 15% of a unit's rewarded wins over the run's second half (P 128-256, trials
2048-4095), as the ladder's answer_chain.py takes them (CHAIN_SHARE 0.15). The as-built reference is L16_106_t0
(same path, the training stream as built).
usage: judge_c2.py C2.json [REF.json]"""
import json
import sys
from collections import Counter, defaultdict

import numpy as np

c2 = sys.argv[1]
REF = sys.argv[2] if len(sys.argv) > 2 else "/Users/parzival/workspace/foundation-runs/d1213/runs/L16_106_t0.json"
WINS = [(0, 48), (48, 64), (64, 96), (96, 160), (160, 208), (208, 256)]


def late_slip(tr, half=2048):
    d = defaultdict(Counter)
    for i, c, t, h, a, ok, av in tr:
        if ok and int(i) >= half:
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
    out = {}
    for lo, hi in ((96, 160), (160, 208), (208, 256)):
        T = Counter()
        for h, s in seqs.items():
            for j in range(1, len(s)):
                n, ok = s[j]
                if lo <= (n + 1) / 16.0 < hi:
                    T[(s[j - 1][1], ok)] += 1
        out[(lo, hi)] = (T[(1, 0)] / max(T[(1, 0)] + T[(1, 1)], 1), T[(1, 0)] + T[(1, 1)])
    return out, len(own_of)


o = json.load(open(c2))
ref = json.load(open(REF))
curve, rcurve = np.asarray(o["curve"], float), np.asarray(ref["train_curve"], float)
assert len(curve) == 4096 and len(rcurve) == 4096, (len(curve), len(rcurve))
share = {w: float(curve[16 * w[0]:16 * w[1]].mean()) for w in WINS}
rshare = {w: float(rcurve[16 * w[0]:16 * w[1]].mean()) for w in WINS}
z = np.load(c2 + ".rec.npz", allow_pickle=True)
slips, n_serving = late_slip(z["trials"])
ev, fl, cx = o["eval"]["target"], o["eval"].get("filler", float("nan")), o["eval"].get("context", float("nan"))
print(f"C2 ({o.get('variant')}, path 0, from P0): eval {ev:.4f} (as built {ref['eval']['target']:.4f}); fillers {fl:.4f}; "
      f"contexts {cx:.4f}; nulls in the run's own evaluation: see the JSON")
print("| P | C2 training share | as built (L16_106_t0) |")
print("|---|---|---|")
for w in WINS:
    print(f"| {w[0]}-{w[1]} | {share[w]:.3f} | {rshare[w]:.3f} |")
print(f"owners' slip, all serving homes ({n_serving} homes): " +
      ", ".join(f"P {lo}-{hi} {e:.3f} (n {n})" for (lo, hi), (e, n) in slips.items()))
e_late = slips[(208, 256)][0]
early = share[(64, 96)]
sup = ev >= 0.90 and fl >= 0.95 and e_late <= 0.05 and early >= 0.598
slow = early < 0.548
print(f"conditions: eval >= 0.90 {ev >= 0.90}; fillers >= 0.95 {fl >= 0.95}; late slip <= 0.05 {e_late <= 0.05}; "
      f"P 64-96 share >= 0.598 {early >= 0.598} ({early:.3f}); below 0.548 {slow}")
print("C2 READS:", "SUPPORTS THE CAP AS AN ARM CANDIDATE" if sup else
      "SLOWS EARLY LEARNING" if slow else "NEITHER (reported as it is)")
