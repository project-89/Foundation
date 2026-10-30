"""Offline (development, post hoc; d371 traces): rule W (only the winner writes, as built) and O (oracle) at slower row
rates; 12 epochs over the first 2/3 of trials (about the organism's 3,072 target trials per target), frozen test on
the last 1/3. Also two-timescale rows: a fast row (eta 0.5) plus a slow row (eta_s), the gain read on their sum."""
import glob, re, sys
import numpy as np
sys.path.insert(0, '.')
from emulate_rows import gain, race, BAR, RAMP
def run(A, tgt, cls, eta, rng, epochs=12, oracle=False, slow=None):
    n = len(A); cut = (2 * n) // 3
    T = np.unique(tgt); W = {t: np.zeros((4, A.shape[1])) for t in T}; S = {t: np.zeros((4, A.shape[1])) for t in T}
    for _ in range(epochs):
        for i in range(cut):
            t, k, a = tgt[i], cls[i], A[i]
            mf, ms = W[t] @ a, S[t] @ a
            m = mf + ms if slow else mf
            w, _ = race(m, rng, False)
            if oracle:
                tg = -np.ones(4); tg[k] = 1
                W[t] += eta * (tg - m)[:, None] * a[None, :]
                continue
            y = 1.0 if w == k else -1.0
            W[t][w] += eta * (y - mf[w]) * a
            if slow:
                S[t][w] += slow * (y - m[w]) * a
    ok = []
    for i in range(cut, n):
        t, k, a = tgt[i], cls[i], A[i]
        m = W[t] @ a + (S[t] @ a if slow else 0)
        w, _ = race(m, rng, False); ok.append(w == k)
    return np.mean(ok)
files = sorted(glob.glob(sys.argv[1] + "/T_d*_*.npz"), key=lambda p: tuple(map(int, re.findall(r"T_d(\d+)_(\d+)", p)[0])))
cfg = [("W.5", 0.5, False, None), ("W.2", 0.2, False, None), ("W.1", 0.1, False, None), ("W.05", 0.05, False, None),
       ("W.02", 0.02, False, None), ("O.5", 0.5, True, None), ("O.05", 0.05, True, None), ("FS.05", 0.5, False, 0.05)]
print("trace          org  | " + " ".join(f"{c[0]:>5s}" for c in cfg))
for p in files:
    z = np.load(p); raw, tgt, cls = z["raw"], z["tgt"], z["cls"]
    nrm = np.linalg.norm(raw, axis=1, keepdims=True); A = raw / np.where(nrm > 0, nrm, 1)
    res = [np.mean([run(A, tgt, cls, e, np.random.default_rng([s, 9]), oracle=o, slow=sl) for s in range(3)]) for _, e, o, sl in cfg]
    print(f"{p.split('/')[-1]:14s} {z['right'].mean():.2f} | " + " ".join(f"{r:5.2f}" for r in res))
