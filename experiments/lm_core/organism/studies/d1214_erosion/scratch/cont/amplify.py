"""The amplification model (post hoc, no line): the mouth follows the winner's answer MIXTURE (its components
|c_j^H A_w| on each action j), and the filler slot with the largest drive by that mouth, a_f x (the winner's component
on the filler's stored action), lights and takes the recall. Predicted action: argmax_j comp_w[j] x F_j, F_j the largest
answer norm among filler slots storing j (with F_j floored at the winner's own norm: no filler, the winner reads). Against
the produced action, at the owners' own-class trials, right and wrong; and the plain winner readout (argmax comp_w).
usage: amplify.py OUT.json  (continuation records) | amplify.py TRACE.npz --trace"""
import collections
import os
import sys

import numpy as np

trace = "--trace" in sys.argv
if trace:
    z = np.load(sys.argv[1])
    rows, B = z["rows"], z["blocks"]
    tr = np.array([(k, r[0], r[1], r[2], r[3], r[4]) for k, r in enumerate(rows)])
    blocks_at = lambda k: B                                                    # noqa: E731
else:
    z = np.load(sys.argv[1] + ".rec.npz", allow_pickle=True)
    tr, Bk = z["trials"], z["blocks"]
    blocks_at = lambda k: Bk[k]                                                # noqa: E731
tz = np.load(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "..", "diag", "L16_106_t0_diag.json.trace.npz"),
             allow_pickle=True)
p = np.asarray(tz["pres"]); dep = int(np.asarray(tz["meta"])[2])
rc = collections.defaultdict(collections.Counter)
for q in range(len(p)):
    rc[int(p[q, 3])][0 if p[q, 1] == 0 else (2 if p[q, 1] == dep else 1)] += 1
role = {h: c.most_common(1)[0][0] for h, c in rc.items()}
R = blocks_at(0).shape[0]
fill = np.array([role.get(s, -1) == 1 for s in range(R)])
units = [(int(tr[k, 1]) % 4, int(tr[k, 2])) for k in range(len(tr))]
win, rightc = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter)
for k in range(len(tr)):
    if tr[k, 5] == 1:
        win[units[k]][int(tr[k, 3])] += 1
        rightc[units[k]][int(tr[k, 4])] += 1
owner = {u: c.most_common(1)[0][0] for u, c in win.items()}
T = collections.Counter()
for k in range(len(tr)):
    u, w, act, ok = units[k], int(tr[k, 3]), int(tr[k, 4]), int(tr[k, 5])
    if owner.get(u) != w:
        continue
    b = blocks_at(k)
    comp = b[w, :-1]
    st = b[:, :-1].argmax(axis=1)
    F = np.full(len(comp), float(b[w, -1]))
    for s in np.flatnonzero(fill):
        F[st[s]] = max(F[st[s]], float(b[s, -1]))
    pred = int(np.argmax(comp * F))
    plain = int(np.argmax(comp))
    key = "right" if ok else "wrong"
    T[(key, "n")] += 1
    T[(key, "amplified predicts")] += int(pred == act)
    T[(key, "winner readout predicts")] += int(plain == act)
    if not ok:
        second = int(np.argsort(comp)[-2])
        T[(key, "produced = winner's 2nd component")] += int(act == second)
for key in ("right", "wrong"):
    n = T[(key, "n")]
    print(f"{key} ({n}): amplified model predicts the produced action {T[(key, 'amplified predicts')]} "
          f"({T[(key, 'amplified predicts')] / max(n, 1):.2f}); winner's readout {T[(key, 'winner readout predicts')]} "
          f"({T[(key, 'winner readout predicts')] / max(n, 1):.2f})"
          + (f"; produced = the winner's second component {T[(key, 'produced = winner' + chr(39) + 's 2nd component')]}"
             if key == "wrong" else ""))
