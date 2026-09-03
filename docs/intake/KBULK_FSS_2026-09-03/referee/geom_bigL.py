import sys, os, importlib, numpy as np, time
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
r = 5.893; target = 16/np.pi**2
for L in [16, 20, 24, 32, 40, 48, 64]:
    t0 = time.time()
    positions, N, ei, ej, _ = mod.make_d_diamond_adjacency(3, L)
    sublat = np.array([i % 2 for i in range(N)]); deltas = mod.make_simplex_deltas(3); e1,e2,e3,_,_ = mod.get_3d_frame(deltas)
    nn = float(np.linalg.norm(deltas[0])); Rc = positions.mean(axis=0); Rring = nn*L/4
    th = mod.assign_chiral_vortex_ring_phases(positions, N, e1, e2, e3, Rc, Rring, sublat)
    c = np.cos(mod.wrap(th[ej]-th[ei])); K = kstar_vec(c, r); b = K > 0.1
    print(f"L={L:3d} N={N:7d} kappa_geom={K[b].mean()/target:.5f}  bulk frac={b.mean():.4f}  ({time.time()-t0:.0f}s)", flush=True)
