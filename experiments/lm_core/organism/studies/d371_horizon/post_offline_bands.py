"""Offline (development): the class's share B of each candidate reading (unit-normalized) at the targets' onsets.
Readings: today (loss channel x whole normalization); read weight ~ loss^alpha (alpha 0.5, 0 = flat); per-band
normalization; and today centered on the mean target-onset reading (not physical: the common part removed)."""
import glob, re, sys
import numpy as np

def B_of(X, y):
    mu = np.array([X[y == k].mean(axis=0) for k in range(4)]); m = X.mean(axis=0)
    return float(np.mean([np.sum((mu[k] - m) ** 2) for k in range(4)]))

def unit(X):
    n = np.linalg.norm(X, axis=1, keepdims=True)
    return np.divide(X, n, out=np.zeros_like(X), where=n > 0)

rows = {}
for p in glob.glob(sys.argv[1] + "/T_d*_*.npz"):
    d, s = map(int, re.findall(r"T_d(\d+)_(\d+)", p)[0])
    z = np.load(p); raw, y, rates, read = z["raw"], z["cls"], z["bank_rates"], z["context_read"]
    bands = sorted(set(rates.tolist()), reverse=True); q = np.array([bands.index(r) for r in rates])
    dev = raw / read                                         # the bells' deviations, unweighted
    out = {"today": B_of(unit(raw), y)}
    for a in (0.5, 0.0):
        out[f"alpha {a}"] = B_of(unit(dev * read ** a), y)
    out["per-band"] = B_of(np.hstack([unit(raw[:, q == k]) for k in range(len(bands))]) / np.sqrt(len(bands)), y)
    X = unit(raw); out["today centered"] = B_of(unit(X - X.mean(axis=0)), y)
    rows[(d, s)] = (out, z["right"].mean())
names = list(next(iter(rows.values()))[0])
print("DEPTH seed targets | " + " | ".join(names))
for (d, s) in sorted(rows):
    out, acc = rows[(d, s)]
    print(f"{d:5d} {s} {acc:.2f}    | " + " | ".join(f"{out[n]:.3f}" for n in names))
