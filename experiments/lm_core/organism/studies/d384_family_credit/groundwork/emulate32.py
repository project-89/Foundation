"""11.181 groundwork (offline, development): which row rule separates 32 back's onset readings? d374's emulation
(oracle filing: one slot per target and class with its answer fixed; the bar gain; random tie-breaks; the delta rule at
eta 0.5) on the evaluation readings of 32-back traces (the organism's own pooled reading, normalized), trained on the
first 2/3 for 12 passes, tested frozen on the rest, 5 tie-break seeds. Rules: W (only the winner writes, +-1), FC
(family credit: on a reward every slot learns its own +-1; on a failure the winner -1, the others unwritten), O (every
slot its own +-1 on every trial), and each on readings centered on the target's running mean (tau 32, renormalized)."""
import sys
import numpy as np
BAR, RAMP, NEUT, UP, FLOOR = 0.15, 0.15, 0.85, 0.4, 0.6


def gain(m):
    lift = np.clip((m - BAR) / RAMP, 0, 1); drop = np.clip((-m - BAR) / RAMP, 0, 1)
    return NEUT + (1 + UP - NEUT) * lift - (NEUT - FLOOR) * drop


def race(m, rng):
    g = gain(m); best = np.flatnonzero(g >= g.max() - 1e-12); return int(rng.choice(best))


def run(A, tgt, cls, rng, rule, rate=0.0, eta=0.5, epochs=12):
    n = len(A); cut = (2 * n) // 3
    T = np.unique(tgt); W = {t: np.zeros((4, A.shape[1])) for t in T}; M = {t: np.zeros(A.shape[1]) for t in T}

    def feat(t, a):
        if not rate:
            return a
        x = a - M[t]; nx = np.linalg.norm(x); return x / nx if nx > 0 else x
    for _ in range(epochs):
        for i in rng.permutation(cut):
            t, k, a = tgt[i], cls[i], A[i]
            x = feat(t, a); m = W[t] @ x; w = race(m, rng)
            if rule == "O" or (rule == "FC" and w == k):
                tg = -np.ones(4); tg[k] = 1; W[t] += eta * (tg - m)[:, None] * x[None, :]
            else:                                   # W, or FC's failure: the winner alone
                y = 1.0 if w == k else -1.0; W[t][w] += eta * (y - m[w]) * x
            if rate:
                M[t] += rate * (a - M[t])
    ok = []
    for i in range(cut, n):
        t, k, a = tgt[i], cls[i], A[i]
        x = feat(t, a); ok.append(race(W[t] @ x, rng) == k)
    return float(np.mean(ok))


for path in sys.argv[1:]:
    z = np.load(path)
    seed, depth, per, n_train, n_eval = [int(x) for x in z["meta"]]
    T = z["tgt_int"].astype(int)
    ev = T[T[:, 0] >= n_train]
    A = z["reading"].astype(float)
    nA = np.linalg.norm(A, axis=1, keepdims=True); A = A / np.where(nA > 0, nA, 1)
    tgt, cls = ev[: len(A), 3], ev[: len(A), 1] % 4
    assert len(tgt) == len(A), (len(tgt), len(A))
    order = np.random.default_rng(7).permutation(len(A))      # train/test split across the evaluation's order
    A, tgt, cls = A[order], tgt[order], cls[order]
    res = {}
    for name, rule, rate in (("W", "W", 0), ("FC", "FC", 0), ("O", "O", 0), ("W_c", "W", 1 / 32), ("FC_c", "FC", 1 / 32),
                             ("O_c", "O", 1 / 32)):
        res[name] = np.mean([run(A, tgt, cls, np.random.default_rng([s, 11]), rule, rate) for s in range(5)])
    print(f"{path.split('/')[-1]:28s} organism eval {ev[:, 5].mean():.2f} | " + " ".join(f"{k} {v:.2f}" for k, v in res.items()))
