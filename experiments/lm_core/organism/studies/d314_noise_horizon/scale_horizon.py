"""How far can a per-item slow bank reach if it gets slower units? (diagnostic, no claim; DESIGN 11.93)

The orth world of noise_horizon.py (random fillers; each item deposits only on its own row of units, one per rate),
with the rates extended below 1/243: 3^0 ... 3^-k per time unit (2 time units per item), k = 5 (today), 7, 9.
One unit per item per rate; heavy noise of stationary variance T; no cap binds (one deposit per key).
python3 scale_horizon.py      (results/scale_horizon.txt)
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "d301_slow_bank"))
import probe as P  # noqa: E402

LAGS = [1, 4, 16, 64, 256, 1024, 4096, 16384]
N, NTR = 3000, 2000


def run(k, T, seed, copies=1):
    rng = np.random.default_rng(seed)
    n_items = P.VOCAB + 2
    rates = np.repeat(3.0 ** -np.arange(k + 1), n_items * copies)
    per_rate = n_items * copies
    drive = np.zeros((n_items, len(rates)), complex)
    for i in range(n_items):
        for q in range(k + 1):
            drive[i, q * per_rate + i * copies: q * per_rate + (i + 1) * copies] = P.AMP
    a = np.exp(-rates * P.P)
    gain = (1 - a) / rates
    sd = np.sqrt(T * (1 - a * a))
    key = rng.integers(0, 2, N)
    z = np.zeros((N, len(rates)), complex)

    def step(z, which):
        return a * z + gain * drive[which] + sd * (rng.standard_normal(z.shape) + 1j * rng.standard_normal(z.shape))

    for _ in range(64):
        z = step(z, rng.integers(0, P.VOCAB, N))
    z = step(z, P.VOCAB + key)
    out = {}
    for j in range(1, max(LAGS) + 1):
        if j > 1:
            z = step(z, rng.integers(0, P.VOCAB, N))
        if j in LAGS:
            X = np.concatenate([z.real, z.imag], 1)
            mu, s = X[:NTR].mean(0), X[:NTR].std(0) + 1e-12
            Xs = np.concatenate([(X - mu) / s, np.ones((N, 1))], 1)
            y = 2.0 * key - 1
            best = 0.0
            for alpha in (1e-3, 1.0, 10.0, 100.0):
                w = np.linalg.solve(Xs[:NTR].T @ Xs[:NTR] + alpha * np.eye(Xs.shape[1]), Xs[:NTR].T @ y[:NTR])
                best = max(best, float(((Xs[NTR:] @ w > 0) == (y[NTR:] > 0)).mean()))
            out[j] = best
    return np.array([out[j] for j in LAGS])


def horizon(acc, level=0.75):
    h = 0
    for j, x in zip(LAGS, acc):
        if x >= level:
            h = j
        else:
            break
    return h


if __name__ == "__main__":
    print("lags " + " ".join(str(j) for j in LAGS), flush=True)
    for T in (0.05, 0.0125):
        for k, copies in ((5, 1), (7, 1), (9, 1), (9, 4)):
            acc = np.mean([run(k, T, s, copies) for s in (1, 2)], 0)
            print(f"T {T:<7} slowest 3^-{k} (time constant {3 ** k / P.P:.0f} items) units/row {(k + 1) * copies:>2}  "
                  f"horizon(0.75) {horizon(acc):>6}  " + " ".join(f"{x:.2f}" for x in acc), flush=True)
