"""Births (birth trace) against where each newborn settled in the FULL original run (its trace: the class it won most
in the second half of training, with that share; 'gone' if it won no target race there).
Prints per target: births in order with birth class, kind (M0/M1/M3 as birth_analysis.py), settled class; the copies
per class at the end; the order in which classes were first settled.
usage: settle.py BIRTH.npz RUN.json [bar]"""
import json, sys
import numpy as np
z = np.load(sys.argv[1]); run = sys.argv[2]; bar = float(sys.argv[3]) if len(sys.argv) > 3 else 0.15
o = json.load(open(run)); zt = np.load(run + ".trace.npz")
D = int(o["depth"]); pres = zt["pres"]
tr, pos, cue, home = pres[:, 0], pres[:, 1], pres[:, 2], pres[:, 3]
m0 = pos == 0; ctx_of = dict(zip(tr[m0].tolist(), cue[m0].tolist()))
mt = pos == D; T, Q, H = tr[mt], cue[mt], home[mt]; C = np.array([ctx_of[t] for t in T.tolist()])
n_tr = int(T.max()) + 1
tgt, born, ans, conf, in_use, member, match = z["tgt"], z["born"], z["ans"], z["conf"], z["in_use"], z["member"], z["match"]
want = z["want"]; K = int(z["meta"][1])
def settled(q, h):
    s = (Q == q) & (H == h) & (T >= n_tr // 2)
    if s.sum() == 0:
        return -1, 0.0, 0
    b = np.bincount(C[s] % 4, minlength=4)
    return int(b.argmax()), float(b.max() / b.sum()), int(s.sum())
for q in (K, K + 1):
    rows = []
    for i in range(len(tgt)):
        if tgt[i, 2] != q:
            continue
        for b in born[i]:
            if b < 0:
                continue
            c = int(tgt[i, 1]); k = c % 4; astar = int(want[c, q - K])
            mem = [m for m in np.flatnonzero(member[i] & in_use[i]) if m != b]
            right = [m for m in mem if ans[i, m] == astar]
            mk = [m for m in right if match[i, m] < -bar]
            kind = "M0" if not right else ("M1" if len(mk) == len(right) else "M3")
            s, share, nw = settled(q, int(b))
            rows.append((tgt[i, 0] / 16.0, c, k, kind, int(b), s, share, nw))
    print(f"target {q}: {len(rows)} births in the trace")
    first = {}
    for P, c, k, kind, b, s, share, nw in rows:
        tag = "gone" if s < 0 else f"settled {s} ({share:.2f} of {nw} late wins)"
        home_ = "HOME" if s == k else ""
        print(f"  P{P:5.1f} ctx {c} class {k} {kind} newborn {b:3d} -> {tag} {home_}")
        if s >= 0 and s not in first:
            first[s] = P
    cop = np.bincount([r[5] for r in rows if r[5] >= 0], minlength=4)
    print(f"  copies settled per class {cop.tolist()}; gone {sum(r[5] < 0 for r in rows)}; home {sum(r[5] == r[2] for r in rows)}/{sum(r[5] >= 0 for r in rows)}")
    print(f"  births by kind: " + ", ".join(f"{kd} {sum(r[3] == kd for r in rows)}" for kd in ("M0", "M1", "M3")))
    print(f"  first settled newborn per class (birth P): {dict(sorted(first.items()))}")
    # decomposition: each settled newborn in birth order is a FIRST home (its class not yet served by an earlier
    # newborn that settled there) or a STRAY; strays born in their own settled class are MARK strays, others LOTTERY strays
    served_by = {}
    dec = {"first home": 0, "first home (cross)": 0, "mark stray": 0, "lottery stray": 0}
    for P, c, k, kind, b, s_, share, nw in rows:
        if s_ < 0:
            continue
        if s_ not in served_by:
            served_by[s_] = b
            dec["first home" if s_ == k else "first home (cross)"] += 1
        else:
            dec["mark stray" if s_ == k else "lottery stray"] += 1
    print("  decomposition:", dec)
    kap = np.zeros((4, 5), int)
    for P, c, k, kind, b, s_, share, nw in rows:
        kap[k, s_ if s_ >= 0 else 4] += 1
    print("  birth class -> settled class 0 1 2 3 gone:")
    for k in range(4):
        print(f"     {k}: {kap[k].tolist()}")
