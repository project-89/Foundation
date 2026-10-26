"""How far back does the slow bank separate two histories, as its noise goes to zero? (diagnostic, no claim)

d301 separation task (log bank 16 x 6 rates, additive read-in, heavy noise of stationary variance T): a random
history, then a KEY (one of two items), then filler items; a ridge readout decodes the key from the bank at lag j.
Three worlds:
  shared   the fillers are the same sequence in every event (d301; d307's in-situ probe)
  random   each event has its own random fillers (other items interfere)
  orth     random fillers, but each item deposits on its own units (one unit per item per rate: a bank fed by
           the register that recognized the item, not by a random mix of the senses)
python3 noise_horizon.py      (results/noise_horizon.txt; 8 minutes, one process)
"""
import os
import sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "d301_slow_bank"))
import probe as P  # noqa: E402

LAGS = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]
RATES = np.array([1, 1 / 3, 1 / 9, 1 / 27, 1 / 81, 1 / 243])
N, NTR = 3000, 2000


def run(world, T, capk, seed):
    rng = np.random.default_rng(seed)
    n_items = P.VOCAB + 2
    if world == "orth":
        rates = np.repeat(RATES, n_items)                       # one unit per item per rate
        drive = np.zeros((n_items, len(rates)), complex)
        for i in range(n_items):
            drive[i, i::n_items] = P.AMP                        # item i deposits only on its own units
    else:
        rates = np.repeat(RATES, 16)
        items = rng.uniform(0, 2 * np.pi, (n_items, P.WIDTH))
        proj = rng.standard_normal((len(rates), P.WIDTH)) + 1j * rng.standard_normal((len(rates), P.WIDTH))
        proj /= np.linalg.norm(proj, axis=1, keepdims=True)
        drive = (proj.conj() @ (P.AMP * np.exp(1j * items)).T).T
    a = np.exp(-rates * P.P)
    gain = (1 - a) / rates
    sd = np.sqrt(T * (1 - a * a))
    cap = capk * P.AMP
    shared = rng.integers(0, P.VOCAB, max(LAGS))
    key = rng.integers(0, 2, N)
    z = np.zeros((N, len(rates)), complex)

    def step(z, which):
        z = a * z + gain * drive[which]
        if T > 0:
            z = z + sd * (rng.standard_normal(z.shape) + 1j * rng.standard_normal(z.shape))
        if cap:
            r = np.abs(z)
            z = np.where(r > cap, z * (cap / np.maximum(r, 1e-300)), z)
        return z

    for _ in range(64):
        z = step(z, rng.integers(0, P.VOCAB, N))
    z = step(z, P.VOCAB + key)
    out = {}
    for j in range(1, max(LAGS) + 1):
        if j > 1:
            filler = np.full(N, shared[j - 2]) if world == "shared" else rng.integers(0, P.VOCAB, N)
            z = step(z, filler)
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
    for world in ("shared", "random", "orth"):
        for capk in (0, 4, 8):
            for T in (0.05, 0.0125, 0.003125, 0.0):
                acc = np.mean([run(world, T, capk, s) for s in (1, 2)], 0)
                print(f"{world:6s} cap {capk or 'none':>4} T {T:<8} horizon(0.75) {horizon(acc):>5}  "
                      + " ".join(f"{x:.2f}" for x in acc), flush=True)
