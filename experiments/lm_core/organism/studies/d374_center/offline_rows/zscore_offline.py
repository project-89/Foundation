"""Offline (development): the class's share B of the normalized reading (d371's post_offline_readings.py measure)
when each bell's contribution is divided by its own spread across presentations (per-bell gain adaptation), against
today's reading, d371's per-rate normalization, and the read exponent 0.5. Spread from the evaluation readings."""
import glob, re, sys
import numpy as np
def B_of(X, y):
    mu = np.array([X[y == k].mean(axis=0) for k in range(4)]); m = X.mean(axis=0)
    return float(np.mean([np.sum((mu[k] - m) ** 2) for k in range(4)]))
def unit(X):
    n = np.linalg.norm(X, axis=1, keepdims=True); return np.divide(X, n, out=np.zeros_like(X), where=n > 0)
rows = []
for p in sorted(glob.glob(sys.argv[1] + "/T_d*_*.npz")):
    d, s = map(int, re.findall(r"T_d(\d+)_(\d+)", p)[0])
    z = np.load(p); raw, y, read, rates = z["raw"], z["cls"], z["context_read"], z["bank_rates"]
    dev = raw / read
    sd = dev.std(axis=0); sd = np.where(sd > 0, sd, 1.0)
    perrate = np.zeros_like(dev)
    for r in np.unique(rates):
        idx = rates == r; perrate[:, idx] = unit(dev[:, idx])
    out = {"today": B_of(unit(raw), y), "a0.5": B_of(unit(dev * read ** 0.5), y), "per-rate": B_of(unit(perrate), y),
           "per-bell spread": B_of(unit(dev / sd), y), "per-bell spread, sqrt": B_of(unit(dev / np.sqrt(sd)), y)}
    rows.append((d, s, out))
names = list(rows[0][2])
print("DEPTH seed | " + " | ".join(names))
for d, s, out in rows:
    print(f"{d:5d} {s} | " + " | ".join(f"{out[n]:.3f}" for n in names))
