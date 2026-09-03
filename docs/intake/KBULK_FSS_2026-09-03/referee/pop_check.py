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
r = 5.893; target = 16/np.pi**2
for L in [6, 8, 10, 12]:
    positions, N, ei, ej, _ = mod.make_d_diamond_adjacency(3, L)
    sublat = np.array([i % 2 for i in range(N)]); deltas = mod.make_simplex_deltas(3); e1,e2,e3,_,_ = mod.get_3d_frame(deltas)
    nn = float(np.linalg.norm(deltas[0])); Rc = positions.mean(axis=0); Rring = nn*L/4
    th = mod.assign_chiral_vortex_ring_phases(positions, N, e1, e2, e3, Rc, Rring, sublat)
    c = np.cos(mod.wrap(th[ej]-th[ei])); K = kstar_vec(c, r)
    nb = len(c); bulk = K > 0.1; zomb = (c > 0) & (c <= 4/r); neg = c < 0
    print(f"L={L} bonds={nb} static: n_bulk={bulk.sum()} ({bulk.mean():.3f})  zombie(0<cos<=4/r)={zomb.sum()} ({zomb.mean():.3f})  cos<0={neg.sum()} ({neg.mean():.3f})  K*_bulk={K[bulk].mean():.4f} kappa_geom={K[bulk].mean()/target:.4f}")
    # decay rate of zombies: Kdot ~ eta K (c/2 - 2/r)  -> rate = 2/r - c/2
    rate = 2/r - c[zomb]/2
    print(f"   zombie decay rate: min={rate.min():.4f} median={np.median(rate):.4f} ; #zombies with rate<0.01 (tau>100): {(rate<0.01).sum()} ; rate<0.002: {(rate<0.002).sum()}")
    if L == 8:
        # what mean would 374 bulk bonds give if extras had K=x?
        ns = bulk.sum(); nd = 374; ks = K[bulk].mean()
        for kx in (0.1, 0.3, 0.5):
            print(f"   if n_dyn_bulk=374 with {nd-ns} extra bonds at K={kx}: mean={(ns*ks+(nd-ns)*kx)/nd:.4f}")
        # required uniform shift if same population: 
        print(f"   uniform shift needed on same population to reach 1.597: {1.597-ks:+.4f} K ({(1.597-ks)/ks*100:+.2f}%)")
        # distribution of K* in bulk
        print("   K* bulk percentiles:", np.percentile(K[bulk],[0,5,25,50,75,95,100]).round(3))
