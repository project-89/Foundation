"""Per run: each unit's copies (final memories of the target serving that class), its answer, and the first-win class
of each copy (first race won for the target) vs its final class. usage: copies_table.py RUN.json ..."""
import json, sys
import numpy as np
tot_same = tot = 0
allc = []
for run in sys.argv[1:]:
    o = json.load(open(run)); z = np.load(run + ".trace.npz", allow_pickle=True)
    D = int(o["depth"]); pres = z["pres"]
    tr, pos, cue, home = pres[:, 0], pres[:, 1], pres[:, 2], pres[:, 3]
    m0 = pos == 0; ctx_of = dict(zip(tr[m0].tolist(), cue[m0].tolist()))
    mt = pos == D; T, Q, H = tr[mt], cue[mt], home[mt]; C = np.array([ctx_of[t] for t in T.tolist()])
    n = int(T.max()) + 1
    rows = z["ck256_rows"]  # c t ctx_home winner action ok
    want = {}
    for c, t, _, _, a, ok in rows.tolist():
        if ok:
            want[(c % 4, t)] = a
    line = []
    for qs, regs in sorted(o["registers"].items()):
        q = int(qs)
        if q < 8:
            continue
        per = {}
        for h in regs:
            s = (Q == q) & (H == h)
            late = s & (T >= n // 2)
            if late.sum() == 0:
                continue
            k = int(np.bincount(C[late] % 4, minlength=4).argmax())
            i0 = np.flatnonzero(s)[0]
            k0 = int(C[i0] % 4)
            per.setdefault(k, []).append(k0)
            tot += 1; tot_same += int(k0 == k)
        for k in range(4):
            cps = per.get(k, [])
            allc.append(len(cps))
            line.append(f"({k},{q}) a{want.get((k, q), '?')} x{len(cps)} first{''.join(map(str, cps))}")
    print(f"{run.split('/')[-1]:16s} " + "  ".join(line))
print(f"copies whose FIRST win was in their final class: {tot_same}/{tot}; copies per unit distribution {np.bincount(allc).tolist()} mean {np.mean(allc):.2f}")
