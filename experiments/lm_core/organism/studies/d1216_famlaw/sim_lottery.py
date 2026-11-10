"""The uniform lottery (births until all 4 classes are served; each newborn lands on a uniform class) against the
measured families: family size per target and copies per unit (homes answering the unit right at P256)."""
import json, glob
import numpy as np
rng = np.random.default_rng(0)
def sim(n=4, reps=200000):
    N = np.zeros(reps, int); cop = np.zeros((reps, n), int)
    for r in range(reps):
        served = set(); c = np.zeros(n, int)
        while len(served) < n:
            j = rng.integers(n); c[j] += 1; served.add(j)
        N[r] = c.sum(); cop[r] = c
    return N, cop
N, cop = sim()
print(f"uniform lottery: family mean {N.mean():.2f} (25/3 = {25/3:.2f}) sd {N.std():.2f}; copies per class mean {cop.mean():.2f} var {cop.var():.2f}; "
      f"P(some class >= 5) {np.mean(cop.max(1) >= 5):.3f}, P(>= 6) {np.mean(cop.max(1) >= 6):.3f}")
# measured
fam, units = [], []
for f in sorted(glob.glob("/Users/parzival/workspace/foundation-runs/d1215/runs_ks/L*_t?.json")):
    z = np.load(f + ".trace.npz")
    serve = {}
    for c, t, ch, w, a, ok in z["ck256_rows"].tolist():
        if ok:
            serve.setdefault((c % 4, t), set()).add(w)
    for t in (8, 9):
        cs = [len(serve.get((k, t), ())) for k in range(4)]
        units.extend(cs); fam.append(sum(cs))
fam, units = np.array(fam), np.array(units)
print(f"measured ({len(fam)} families): family mean {fam.mean():.2f} sd {fam.std():.2f}; copies per unit mean {units.mean():.2f} var {units.var():.2f}; "
      f"families with a unit >= 5: {np.mean([max(units[4*i:4*i+4]) >= 5 for i in range(len(fam))]):.3f}; >= 6: {np.mean([max(units[4*i:4*i+4]) >= 6 for i in range(len(fam))]):.3f}")
print("measured copies distribution", np.bincount(units).tolist())
# conditional on the family size: within-family spread of copies vs multinomial(N, 1/4) conditioned all >= 1
def cond_var(Nv, reps=20000):
    out = []
    for _ in range(reps):
        while True:
            c = rng.multinomial(Nv, [0.25] * 4)
            if (c >= 1).all(): break
        out.append(c.var())
    return np.mean(out)
wv = [units[4*i:4*i+4].var() for i in range(len(fam))]
pv = [cond_var(int(n), 3000) for n in fam]
print(f"within-family variance of copies: measured mean {np.mean(wv):.2f}; uniform landing given the family size {np.mean(pv):.2f}")
