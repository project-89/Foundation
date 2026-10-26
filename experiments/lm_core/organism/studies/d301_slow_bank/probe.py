"""
d301: can a slow bank hold a power-law memory at the organism's temperature? (v15/DESIGN.md 11.78; development, no claim)

Damped linear units driven additively by the clamped sensory pattern through fixed random projections, each fading at
its own rate: dz = (-lam z + lam r^H z_P) dt + noise (temperature T). A stream of items (8 patterns, 2 time units each);
a ridge readout names the item j back from the bank's state at each item's end. Exact Ornstein-Uhlenbeck transitions.

    python3 probe.py        results in results/ (JSON + report)
"""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
WIDTH, VOCAB, P, AMP = 16, 8, 2.0, 2.0
LAGS = [1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64]
TEMPS = [0.05, 0.0125, 0.003125, 0.00078125]
BANKS = {
    "log (16 x 6 rates)": np.repeat([1, 1 / 3, 1 / 9, 1 / 27, 1 / 81, 1 / 243], 16),
    "single 1/3": np.full(96, 1 / 3),
    "single 1/9": np.full(96, 1 / 9),
    "single 1/27": np.full(96, 1 / 27),
}
N_TRAIN, N_TEST, BURN = 6000, 2000, 300


def run_bank(rates, T, seed):
    rng = np.random.default_rng(seed)
    items = rng.uniform(0, 2 * np.pi, (VOCAB, WIDTH))
    proj = rng.standard_normal((len(rates), WIDTH)) + 1j * rng.standard_normal((len(rates), WIDTH))
    proj /= np.linalg.norm(proj, axis=1, keepdims=True)
    drive = (proj.conj() @ (AMP * np.exp(1j * items)).T).T            # (VOCAB, units): r^H z_P per item
    n = BURN + N_TRAIN + N_TEST
    seq = rng.integers(0, VOCAB, n)
    a = np.exp(-rates * P)
    sd = np.sqrt(T / rates * (1 - a * a))
    z = np.zeros(len(rates), complex)
    states = np.zeros((n, len(rates)), complex)
    for t in range(n):
        z = a * z + (1 - a) * drive[seq[t]] + sd * (rng.standard_normal(len(rates)) + 1j * rng.standard_normal(len(rates)))
        states[t] = z
    X = np.concatenate([states.real, states.imag], 1)
    X = (X - X[BURN:BURN + N_TRAIN].mean(0)) / (X[BURN:BURN + N_TRAIN].std(0) + 1e-12)
    X = np.concatenate([X, np.ones((n, 1))], 1)
    idx_tr = np.arange(BURN, BURN + N_TRAIN)
    idx_te = np.arange(BURN + N_TRAIN, n)
    Y = np.zeros((n, len(LAGS) * VOCAB))
    for li, j in enumerate(LAGS):
        Y[np.arange(j, n), li * VOCAB + seq[:n - j]] = 1.0
    # ridge strength chosen on a split of the training stream
    best = None
    G = X[idx_tr[:4000]].T @ X[idx_tr[:4000]]
    for alpha in (0.1, 1.0, 10.0, 100.0, 1000.0):
        W = np.linalg.solve(G + alpha * np.eye(G.shape[0]), X[idx_tr[:4000]].T @ Y[idx_tr[:4000]])
        acc = score(X[idx_tr[4000:]] @ W, seq, idx_tr[4000:]).mean()
        if best is None or acc > best[0]:
            best = (acc, alpha)
    G = X[idx_tr].T @ X[idx_tr]
    W = np.linalg.solve(G + best[1] * np.eye(G.shape[0]), X[idx_tr].T @ Y[idx_tr])
    return score(X[idx_te] @ W, seq, idx_te), best[1]


def score(pred, seq, idx):
    accs = []
    for li, j in enumerate(LAGS):
        guess = pred[:, li * VOCAB:(li + 1) * VOCAB].argmax(1)
        accs.append(float((guess == seq[idx - j]).mean()))
    return np.array(accs)


def horizon(acc, level=0.5):
    ok = [j for j, a in zip(LAGS, acc) if a >= level]
    # the largest lag of the run of passing lags that starts at lag 1
    h = 0
    for j, a in zip(LAGS, acc):
        if a >= level:
            h = j
        else:
            break
    return h


if __name__ == "__main__" and not any(os.environ.get(k) for k in ("D301B", "D301C", "D301D")):
    out = {"lags": LAGS, "temps": TEMPS, "rows": []}
    for T in TEMPS:
        for name, rates in BANKS.items():
            accs = []
            for seed in (1, 2):
                acc, alpha = run_bank(rates, T, seed)
                accs.append(acc)
            acc = np.mean(accs, 0)
            row = {"T": T, "bank": name, "acc": acc.tolist(), "horizon": horizon(acc)}
            out["rows"].append(row)
            print(f"T {T:<9.6g} {name:20s} horizon {row['horizon']:>3}   " +
                  " ".join(f"{j}:{a:.2f}" for j, a in zip(LAGS, acc)), flush=True)
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    with open(os.path.join(HERE, "results", "d301.json"), "w") as f:
        json.dump(out, f)


# ---------------------------------------------------------------------------------------- d301b: separation (the bank's job)

def separation(rates, T, seed, lags=LAGS, prefix=64, n_trials=3000, n_test=1000):
    """Trials: `prefix` random items, a key item (A or Z), then j - 1 fixed shared items. Accuracy of a ridge readout
    saying A or Z from the bank's state, per lag j."""
    rng = np.random.default_rng(seed)
    items = rng.uniform(0, 2 * np.pi, (VOCAB + 2, WIDTH))                # 0..7 stream items, 8 = A, 9 = Z
    proj = rng.standard_normal((len(rates), WIDTH)) + 1j * rng.standard_normal((len(rates), WIDTH))
    proj /= np.linalg.norm(proj, axis=1, keepdims=True)
    drive = (proj.conj() @ (AMP * np.exp(1j * items)).T).T
    a = np.exp(-rates * P)
    sd = np.sqrt(T / rates * (1 - a * a))
    shared = rng.integers(0, VOCAB, max(lags))                            # the fixed items after the key
    key = rng.integers(0, 2, n_trials)
    z = np.zeros((n_trials, len(rates)), complex)

    def step(z, which):
        return a * z + (1 - a) * drive[which] + sd * (rng.standard_normal(z.shape) + 1j * rng.standard_normal(z.shape))

    for _ in range(prefix):
        z = step(z, rng.integers(0, VOCAB, n_trials))
    z = step(z, VOCAB + key)
    accs = {}
    for j in range(1, max(lags) + 1):
        if j > 1:
            z = step(z, np.full(n_trials, shared[j - 2]))
        if j in lags:
            X = np.concatenate([z.real, z.imag, np.ones((n_trials, 1))], 1)
            y = 2.0 * key - 1
            tr, te = slice(0, n_trials - n_test), slice(n_trials - n_test, None)
            mu, sdv = X[tr].mean(0), X[tr].std(0) + 1e-12
            mu[-1], sdv[-1] = 0.0, 1.0
            Xs = (X - mu) / sdv
            best = 0.0
            for alpha in (1.0, 10.0, 100.0):
                w = np.linalg.solve(Xs[tr].T @ Xs[tr] + alpha * np.eye(X.shape[1]), Xs[tr].T @ y[tr])
                best = max(best, float(((Xs[te] @ w > 0) == (y[te] > 0)).mean()))
            accs[j] = best
    return np.array([accs[j] for j in lags])


def horizon_sep(acc, level=0.75):
    h = 0
    for j, x in zip(LAGS, acc):
        if x >= level:
            h = j
        else:
            break
    return h


if __name__ == "__main__" and os.environ.get("D301B"):
    out = {"lags": LAGS, "temps": TEMPS, "rows": []}
    for T in TEMPS:
        for name, rates in BANKS.items():
            acc = np.mean([separation(rates, T, s) for s in (1, 2)], 0)
            row = {"T": T, "bank": name, "acc": acc.tolist(), "horizon": horizon_sep(acc)}
            out["rows"].append(row)
            print(f"T {T:<9.6g} {name:20s} horizon {row['horizon']:>3}   " +
                  " ".join(f"{j}:{x:.2f}" for j, x in zip(LAGS, acc)), flush=True)
    with open(os.path.join(HERE, "results", "d301b.json"), "w") as f:
        json.dump(out, f)


# ---------------------------------------------------------------------------------- d301c: how the input enters (DESIGN 11.80)
# "normalized" (d301, d301b): dz = -lam (z - d) dt + noise: every unit relaxes TO the drive, so a slow unit's deposit per
#              item is about lam P |d| while its thermal spread is sqrt(T / lam): information falls as 1/t^3 (11.80).
# "additive":  dz = (-lam z + d) dt + noise: the same coupling for every unit, so a slow unit builds up |d| / lam
#              (TraceInformation.lean: information falls only as 1/t). Amplitudes grow to |d| / lam.
# "capped":    additive, with each unit's amplitude held at most CAP (an oscillator saturates): the dynamic-range cost.
CAP = 4 * AMP
READINS = ("normalized", "additive", "capped")


def separation_readin(rates, T, seed, readin, lags=LAGS, prefix=64, n_trials=3000, n_test=1000):
    """d301b's separation task with the read-in chosen. Same draws as separation() for the same seed."""
    rng = np.random.default_rng(seed)
    items = rng.uniform(0, 2 * np.pi, (VOCAB + 2, WIDTH))
    proj = rng.standard_normal((len(rates), WIDTH)) + 1j * rng.standard_normal((len(rates), WIDTH))
    proj /= np.linalg.norm(proj, axis=1, keepdims=True)
    drive = (proj.conj() @ (AMP * np.exp(1j * items)).T).T
    a = np.exp(-rates * P)
    gain = (1 - a) if readin in ("normalized", "heavy") else (1 - a) / rates
    # "heavy" (d301d): stiffness 1 and mobility lambda (a slow unit made slow by friction, not by a weak restoring force):
    # by fluctuation-dissipation its thermal variance is T, not T / lambda, and its amplitude stays about |d|
    sd = np.sqrt((T if readin == "heavy" else T / rates) * (1 - a * a))
    shared = rng.integers(0, VOCAB, max(lags))
    key = rng.integers(0, 2, n_trials)
    z = np.zeros((n_trials, len(rates)), complex)

    def step(z, which):
        z = a * z + gain * drive[which] + sd * (rng.standard_normal(z.shape) + 1j * rng.standard_normal(z.shape))
        if readin == "capped":
            r = np.abs(z)
            z = np.where(r > CAP, z * (CAP / np.maximum(r, 1e-300)), z)
        return z

    for _ in range(prefix):
        z = step(z, rng.integers(0, VOCAB, n_trials))
    z = step(z, VOCAB + key)
    accs = {}
    for j in range(1, max(lags) + 1):
        if j > 1:
            z = step(z, np.full(n_trials, shared[j - 2]))
        if j in lags:
            X = np.concatenate([z.real, z.imag, np.ones((n_trials, 1))], 1)
            y = 2.0 * key - 1
            tr, te = slice(0, n_trials - n_test), slice(n_trials - n_test, None)
            mu, sdv = X[tr].mean(0), X[tr].std(0) + 1e-12
            mu[-1], sdv[-1] = 0.0, 1.0
            Xs = (X - mu) / sdv
            best = 0.0
            for alpha in (1.0, 10.0, 100.0):
                w = np.linalg.solve(Xs[tr].T @ Xs[tr] + alpha * np.eye(X.shape[1]), Xs[tr].T @ y[tr])
                best = max(best, float(((Xs[te] @ w > 0) == (y[te] > 0)).mean()))
            accs[j] = best
    return np.array([accs[j] for j in lags])


if __name__ == "__main__" and os.environ.get("D301C") and not os.environ.get("D301D"):
    out = {"lags": LAGS, "temps": TEMPS, "rows": []}
    for readin in READINS:
        for T in TEMPS:
            for name, rates in BANKS.items():
                acc = np.mean([separation_readin(rates, T, s, readin) for s in (1, 2)], 0)
                row = {"readin": readin, "T": T, "bank": name, "acc": acc.tolist(), "horizon": horizon_sep(acc)}
                out["rows"].append(row)
                print(f"{readin:10s} T {T:<9.6g} {name:20s} horizon {row['horizon']:>3}   " +
                      " ".join(f"{j}:{x:.2f}" for j, x in zip(LAGS, acc)), flush=True)
    with open(os.path.join(HERE, "results", "d301c.json"), "w") as f:
        json.dump(out, f)


if __name__ == "__main__" and os.environ.get("D301D"):
    out = {"lags": LAGS, "temps": TEMPS, "rows": []}
    for T in TEMPS:
        for name, rates in BANKS.items():
            acc = np.mean([separation_readin(rates, T, s, "heavy") for s in (1, 2)], 0)
            row = {"readin": "heavy", "T": T, "bank": name, "acc": acc.tolist(), "horizon": horizon_sep(acc)}
            out["rows"].append(row)
            print(f"heavy      T {T:<9.6g} {name:20s} horizon {row['horizon']:>3}   " +
                  " ".join(f"{j}:{x:.2f}" for j, x in zip(LAGS, acc)), flush=True)
    with open(os.path.join(HERE, "results", "d301d.json"), "w") as f:
        json.dump(out, f)
