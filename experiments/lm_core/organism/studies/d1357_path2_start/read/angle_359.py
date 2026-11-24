"""Post hoc (11.359); stored organisms only, no run. For every home with at least 64 presentations in the 26 stored
lives of 11.358's scan: the coherence of its two units' keys, c = <k1,k2>/(|k1||k2|) (complex), the angle delta = arg c,
and the bond between the two units. Expectations in expect_359.txt were written first.
usage: angle_359.py SNAPSHOT_ORGANISM_DIR D1354 D1352 D1256"""
import glob, os, pickle, sys
from collections import Counter, defaultdict
import numpy as np
snap = sys.argv[1]; r54, r52, r56 = (a + "/runs" for a in sys.argv[2:5])
sys.path[:0] = [os.path.join(snap, "studies", "d1213_law")]
import run_probe  # noqa: F401,E402
L = {f"B107_t{t}": r52 for t in (0, 1, 2)} | {f"B107_t{t}": r54 for t in (3, 4)} | {f"F107_t{t}": r52 for t in (0, 1, 2)}
L |= {f"{a}107_t{t}": r54 for a in ("FK", "PK") for t in range(6)}
L |= {os.path.basename(p)[:-len(".json.law.json")]: r56 for p in sorted(glob.glob(r56 + "/PM32_*.json.law.json"))}
rows = []   # life, home, presentations, |c|, delta, |bond|, arg bond, key sizes
for n in sorted(L):
    org = pickle.load(open(f"{L[n]}/{n}.final.pkl", "rb")); body = org.body; C = np.asarray(body.C)
    pres = np.load(f"{L[n]}/{n}.json.trace.npz")["pres"]
    for h, m in Counter(pres[:, 3].tolist()).items():
        if m < 64:
            continue
        u = np.asarray(body.register_units(int(h))); k1, k2 = C[u[0], :64], C[u[1], :64]
        c = np.vdot(k1, k2) / max(np.linalg.norm(k1) * np.linalg.norm(k2), 1e-300)
        b = C[u[0], u[1]]
        rows.append((n, int(h), int(m), abs(c), float(np.angle(c)), abs(b), float(np.angle(b)), float(np.linalg.norm(k1)), float(np.linalg.norm(k2))))
N = len(rows); coh = np.array([r[3] for r in rows]); d = np.array([r[4] for r in rows])
print(f"homes with at least 64 presentations: {N}")
print(f"E1 coherence |c|: min {coh.min():.4f}, 1st percentile {np.percentile(coh, 1):.4f}, 5th {np.percentile(coh, 5):.4f}, median {np.median(coh):.4f}; "
      f"at least 0.99: {int((coh >= 0.99).sum())} ({(coh >= 0.99).mean():.3f}); at least 0.999: {int((coh >= 0.999).sum())}")
print(f"   largest |Re c - cos(delta)| where |c| >= 0.99: {np.abs(coh * np.cos(d) - np.cos(d))[coh >= 0.99].max():.4f}")
h12, _ = np.histogram(d, bins=np.linspace(-np.pi, np.pi, 13))
print(f"E2 delta in twelve bins of 30 degrees from -180: {h12.tolist()}; mean {N / 12:.1f}; largest/mean {h12.max() / (N / 12):.2f}, smallest/mean {h12.min() / (N / 12):.2f}")
near = np.abs(np.abs(d) - np.pi)
for th in (0.0316, 0.0633, 0.1415, 0.4510):
    print(f"   within {th:.4f} rad of opposition: {int((near <= th).sum())} of {N} (a uniform angle gives {N * th / np.pi:.1f})")
# one value per (seed, path, register): lives of one path share their start
def seed_path(n):
    if n.startswith("PM32"):
        s, t = n.split("_")[1], n.split("_t")[1]; return (s, t)
    return ("107", n.split("_t")[1])
byp = defaultdict(list)
for r in rows:
    byp[(seed_path(r[0]), r[1])].append(r)
spread_arms = [np.abs(np.angle(np.exp(1j * (np.array([x[4] for x in v]) - v[0][4])))).max() for v in byp.values() if len(v) >= 2]
print(f"same path, same register, different arms: {len(spread_arms)} registers; largest difference of delta among the arms: median {np.median(spread_arms):.3f} rad, "
      f"90th percentile {np.percentile(spread_arms, 90):.3f}, max {max(spread_arms):.3f}")
one = {k: np.angle(np.mean(np.exp(1j * np.array([x[4] for x in v])))) for k, v in byp.items()}
dd = np.array(list(one.values())); h12b, _ = np.histogram(dd, bins=np.linspace(-np.pi, np.pi, 13)); M = len(dd)
print(f"   one angle per (seed, path, register): {M}; twelve bins: {h12b.tolist()}; mean {M / 12:.1f}; largest/mean {h12b.max() / (M / 12):.2f}, smallest/mean {h12b.min() / (M / 12):.2f}")
nb = np.abs(np.abs(dd) - np.pi)
for th in (0.0316, 0.0633, 0.1415, 0.4510):
    print(f"   within {th:.4f} rad of opposition: {int((nb <= th).sum())} of {M} (a uniform angle gives {M * th / np.pi:.1f})")
# E3: seed 107, one register across noise paths
reg = defaultdict(dict)
for (sp, h), a in one.items():
    if sp[0] == "107":
        reg[h][sp[1]] = a
R = [abs(np.mean(np.exp(1j * np.array(list(v.values()))))) for v in reg.values() if len(v) >= 3]
print(f"E3 seed 107, registers that are homes on three or more paths: {len(R)}; circular resultant of delta across paths: median {np.median(R):.3f}, "
      f"at least 0.9 in {int(sum(x >= 0.9 for x in R))}, below 0.5 in {int(sum(x < 0.5 for x in R))}")
for h in (120, 63, 22, 4, 113, 5):
    if h in reg:
        print(f"   register {h}: " + "  ".join(f"path {t}: {a:+.3f}" for t, a in sorted(reg[h].items())))
# E4: the bond between the two units
bm = np.array([r[5] for r in rows]); ba = np.array([r[6] for r in rows])
print(f"E4 bond between the two units, size: median {np.median(bm):.4f}, 5th percentile {np.percentile(bm, 5):.4f}, 95th {np.percentile(bm, 95):.4f}")
big = bm >= np.percentile(bm, 10)
w = lambda x: np.abs(np.angle(np.exp(1j * x)))
dm, dp = w(ba - d)[big], w(ba + d)[big]
print(f"   homes above the 10th percentile of bond size: {int(big.sum())}; |arg bond - delta| below 0.3: {int((dm < 0.3).sum())}; |arg bond + delta| below 0.3: {int((dp < 0.3).sum())}; "
      f"medians {np.median(dm):.3f}, {np.median(dp):.3f}")
ks = np.array([[r[7], r[8]] for r in rows]); print(f"key sizes: unit 0 median {np.median(ks[:, 0]):.3f}, unit 1 median {np.median(ks[:, 1]):.3f}; ratio median {np.median(ks[:, 1] / ks[:, 0]):.3f}")
