import sys, os, importlib, numpy as np
from scipy.special import i0e, i1e
sys.path.insert(0, os.path.join(os.environ['M'], 'experiments/lattice_theory/canon/v4_2026-02-14'))
mod = importlib.import_module("184b_lt183_vortex_ring_g2_convergence")
R0 = lambda K: i1e(K)/i0e(K)
def kstar_vec(c, r):
    K = np.zeros_like(c); m = c > 4.0/r
    lo = np.full(m.sum(), 1e-6); hi = np.full(m.sum(), 50.0); cc = c[m]
    for _ in range(70):
        mid = 0.5*(lo+hi); F = R0(mid)*cc - 2*mid/r
        lo = np.where(F > 0, mid, lo); hi = np.where(F > 0, hi, mid)
    K[m] = 0.5*(lo+hi); return K
target = 16/np.pi**2
cache = {}
for L in [6, 8, 10, 12, 16, 20, 24, 32]:
    positions, N, ei, ej, _ = mod.make_d_diamond_adjacency(3, L)
    sublat = np.array([i % 2 for i in range(N)]); deltas = mod.make_simplex_deltas(3); e1,e2,e3,_,_ = mod.get_3d_frame(deltas)
    nn = float(np.linalg.norm(deltas[0])); Rc = positions.mean(axis=0); Rring = nn*L/4
    th = mod.assign_chiral_vortex_ring_phases(positions, N, e1, e2, e3, Rc, Rring, sublat)
    cache[L] = np.cos(mod.wrap(th[ej]-th[ei]))
print("r      : " + " ".join("L=%-2d   " % L for L in cache))
for r in [5.882, 5.893, 5.905, 5.920]:
    vals = []
    for L, c in cache.items():
        K = kstar_vec(c, r); vals.append(K[K > 0.1].mean()/target)
    print("%.3f  : " % r + " ".join("%.4f " % v for v in vals))
# sensitivity dkappa/dr at L=16
c = cache[16]; k1 = kstar_vec(c, 5.893); k2 = kstar_vec(c, 5.905)
print("L=16: dK_bulk/dr = %.3f per unit r ; Delta over 5.893->5.905 = %.4f in K (%.2f%%)" % ((k2[k2>.1].mean()-k1[k1>.1].mean())/0.012, k2[k2>.1].mean()-k1[k1>.1].mean(), 100*(k2[k2>.1].mean()-k1[k1>.1].mean())/k1[k1>.1].mean()))
# fraction of bonds with 0 < cos < 4/r  (no nonzero fixed point but never pruned)
for L in [8, 16]:
    c = cache[L]; print("L=%d frac cos<0 %.3f ; frac 0<cos<4/r (zombie, decays but never pruned) %.3f ; frac cos>4/r %.3f" % (L, (c<0).mean(), ((c>0)&(c<4/5.893)).mean(), (c>4/5.893).mean()))
