"""Offline (development): class share B with the common part removed (centered) and with an emulated strike
depression (each slot's bells scaled by its steady resource 1/(1 + U f tau), U 0.5, tau 50 presentations, f = the
slot's strikes per presentation at evaluation)."""
import glob, re, sys
import numpy as np
def B_of(X, y):
    mu = np.array([X[y == k].mean(axis=0) for k in range(4)]); m = X.mean(axis=0)
    return float(np.mean([np.sum((mu[k] - m) ** 2) for k in range(4)]))
def unit(X):
    n = np.linalg.norm(X, axis=1, keepdims=True); return np.divide(X, n, out=np.zeros_like(X), where=n > 0)
def cen(X):
    return unit(X - X.mean(axis=0))
res = {}
for p in glob.glob(sys.argv[1] + "/T_d*_*.npz"):
    d, s = map(int, re.findall(r"T_d(\d+)_(\d+)", p)[0])
    z = np.load(p); raw, y, rates, read, slot = z["raw"], z["cls"], z["bank_rates"], z["context_read"], z["bank_slot"]
    dev = raw / read
    n_pres = len(y) * (d + 1)
    strikes = np.bincount(np.concatenate([z["ctx_reg"], z["fill_reg"].ravel(), z["reg"]]), minlength=64)
    f = strikes / n_pres
    x = 1.0 / (1.0 + 0.5 * f * 50.0)
    xs = x[slot] / x[slot].max()
    out = {}
    for name, w in (("today", read), ("alpha 0.5", read ** 0.5), ("flat", np.ones_like(read))):
        out[name] = B_of(unit(dev * w), y)
        out[name + " centered"] = B_of(cen(unit(dev * w)), y)
        out[name + " depressed"] = B_of(unit(dev * w * xs), y)
    res[(d, s)] = (out, z["right"].mean())
names = list(next(iter(res.values()))[0])
print("DEPTH seed tgt  | " + " | ".join(n.replace("alpha ", "a") for n in names))
for k in sorted(res):
    out, acc = res[k]
    print(f"{k[0]:5d} {k[1]} {acc:.2f} | " + " | ".join(f"{out[n]:.3f}" for n in names))
