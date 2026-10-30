"""Offline (development, post hoc; d371 traces): per-cue centering of the reading. Each cue keeps a slow running mean
of its onset readings (rate r, causal: updated after use); the rows learn and read on a - mean (renormalized or not).
Rule W (only the winner writes), eta 0.5, oracle filing, 12 epochs on the first 2/3, frozen test on the last 1/3."""
import glob, re, sys
import numpy as np
BAR, RAMP, NEUT, UP, FLOOR = 0.15, 0.15, 0.85, 0.4, 0.6
def gain(m):
    lift = np.clip((m - BAR) / RAMP, 0, 1); drop = np.clip((-m - BAR) / RAMP, 0, 1)
    return NEUT + (1 + UP - NEUT) * lift - (NEUT - FLOOR) * drop
def race(m, rng):
    g = gain(m); best = np.flatnonzero(g >= g.max() - 1e-12); return int(rng.choice(best))
def run(A, tgt, cls, rng, rate, renorm, oracle=False, eta=0.5, epochs=12):
    n = len(A); cut = (2 * n) // 3
    T = np.unique(tgt); W = {t: np.zeros((4, A.shape[1])) for t in T}; M = {t: np.zeros(A.shape[1]) for t in T}
    def feat(t, a):
        x = a - M[t] if rate else a
        if renorm:
            nx = np.linalg.norm(x); x = x / nx if nx > 0 else x
        return x
    for _ in range(epochs):
        for i in range(cut):
            t, k, a = tgt[i], cls[i], A[i]
            x = feat(t, a); m = W[t] @ x; w = race(m, rng)
            if oracle:
                tg = -np.ones(4); tg[k] = 1; W[t] += eta * (tg - m)[:, None] * x[None, :]
            else:
                y = 1.0 if w == k else -1.0; W[t][w] += eta * (y - m[w]) * x
            if rate:
                M[t] += rate * (a - M[t])
    ok = []
    for i in range(cut, n):
        t, k, a = tgt[i], cls[i], A[i]
        x = feat(t, a); ok.append(race(W[t] @ x, rng) == k)
        if rate:
            M[t] += rate * (a - M[t])
    return np.mean(ok)
files = sorted(glob.glob(sys.argv[1] + "/T_d*_*.npz"), key=lambda p: tuple(map(int, re.findall(r"T_d(\d+)_(\d+)", p)[0])))
cfg = [("W", 0, False, False), ("Wc32", 1/32, False, False), ("Wc32n", 1/32, True, False), ("Wc8n", 1/8, True, False),
       ("Wc128n", 1/128, True, False), ("Oc32n", 1/32, True, True)]
print("trace          org  | " + " ".join(f"{c[0]:>6s}" for c in cfg))
for p in files:
    z = np.load(p); raw, tgt, cls = z["raw"], z["tgt"], z["cls"]
    nrm = np.linalg.norm(raw, axis=1, keepdims=True); A = raw / np.where(nrm > 0, nrm, 1)
    res = [np.mean([run(A, tgt, cls, np.random.default_rng([s, 11]), r, rn, o) for s in range(3)]) for _, r, rn, o in cfg]
    print(f"{p.split('/')[-1]:14s} {z['right'].mean():.2f} | " + " ".join(f"{x:6.2f}" for x in res))
