"""d317: pool the shards of one arm and decode the key at each lag (d315's readout: 2-fold, alternating events, ridge,
best of three strengths), on all events and on the first 300 (d315's readout size).
usage: python3 decode.py ARM SHARD.npz [SHARD.npz ...]"""
import sys

import numpy as np


def decode(X, y):
    best = 0.0
    for alpha in (1.0, 10.0, 100.0):
        acc = []
        for fold in (0, 1):
            tr, te = np.arange(len(X)) % 2 != fold, np.arange(len(X)) % 2 == fold
            mu, s = X[tr].mean(0), X[tr].std(0) + 1e-12
            Xs = np.concatenate([(X - mu) / s, np.ones((len(X), 1))], 1)
            w = np.linalg.solve(Xs[tr].T @ Xs[tr] + alpha * np.eye(Xs.shape[1]), Xs[tr].T @ (2.0 * y[tr] - 1))
            acc.append(float(((Xs[te] @ w > 0) == (y[te] > 0.5)).mean()))
        best = max(best, float(np.mean(acc)))
    return best


arm, files = sys.argv[1], sys.argv[2:]
D = [np.load(f) for f in files]
lags = D[0]["lags"]
keys = np.concatenate([d["keys"] for d in D])
bank = np.concatenate([d["bank"] for d in D], axis=1)            # (lags, events, units)
bells, R = int(D[0]["bells"]), int(D[0]["registers"])
for n in (300, len(keys)):
    accs = [decode(np.concatenate([b[:n].real, b[:n].imag], 1), keys[:n].astype(float)) for b in bank]
    print(f"{arm} {n} events  " + " ".join(f"{j}:{a:.2f}" for j, a in zip(lags, accs)), flush=True)
amp = np.abs(bank[-1]).reshape(len(keys), bells, R)
print(f"{arm} bell amplitude by rate at lag {lags[-1]} (mean over rows; max over rows, mean over events): "
      f"{np.round(amp.mean((0, 2)), 2).tolist()} {np.round(amp.max(2).mean(0), 2).tolist()}")
