# Read-only referee check: is Arm A's K_bulk a geometric average of the LOCAL bulk-channel
# fixed point K*(cos; r) over the frozen analytic chiral-ring phase field?
import sys, os, importlib, numpy as np
from scipy.special import i0e, i1e
sys.path.insert(0, os.path.join(os.environ['M'], 'experiments/lattice_theory/canon/v4_2026-02-14'))
mod = importlib.import_module("184b_lt183_vortex_ring_g2_convergence")
R0 = lambda K: i1e(K)/i0e(K)
def kstar(c, r):
    # nonzero root of R0(K) c = 2K/r ; exists iff c/2 > 2/r
    if c <= 4.0/r: return 0.0
    lo, hi = 1e-6, 50.0
    F = lambda K: R0(K)*c - 2*K/r
    for _ in range(80):
        mid = 0.5*(lo+hi)
        if F(mid) > 0: lo = mid
        else: hi = mid
    return 0.5*(lo+hi)
r = 5.893; target = 16/np.pi**2
print("cos threshold 4/r = %.4f ; K*(cos=1) = %.4f ; K*(cos=0.9)=%.4f ; K*(0.75)=%.4f" % (4/r, kstar(1,r), kstar(0.9,r), kstar(0.75,r)))
print("mod.solve_clr(1.0, r) =", mod.solve_clr(1.0, r), " solve_clr(0.5,r)=", mod.solve_clr(0.5, r))
d = 3
rows = []
for L in [6, 8, 10, 12, 16]:
    positions, N, ei, ej, _ = mod.make_d_diamond_adjacency(d, L)
    sublat = np.array([i % 2 for i in range(N)])
    deltas = mod.make_simplex_deltas(d); e1, e2, e3, _, _ = mod.get_3d_frame(deltas)
    nn = float(np.linalg.norm(deltas[0])); Rc = positions.mean(axis=0); Rring = nn*L/4
    th = mod.assign_chiral_vortex_ring_phases(positions, N, e1, e2, e3, Rc, Rring, sublat)
    cos = np.cos(mod.wrap(th[ej]-th[ei]))
    Ks = np.array([kstar(float(c), r) for c in cos])
    bulk = Ks > 0.1; alive = Ks > 1e-3
    kb = Ks[bulk].mean(); 
    # random-phase null, same lattice
    rng = np.random.default_rng(1); thr = rng.uniform(-np.pi, np.pi, N); cr = np.cos(mod.wrap(thr[ej]-thr[ei]))
    Kr = np.array([kstar(float(c), r) for c in cr]); kbr = Kr[Kr>0.1].mean()
    # acoustic (non-chiral) ring
    tha = mod.assign_vortex_ring_phases(positions, N, e1, e2, e3, Rc, Rring); ca = np.cos(mod.wrap(tha[ej]-tha[ei]))
    Ka = np.array([kstar(float(c), r) for c in ca]); kba = Ka[Ka>0.1].mean()
    rows.append((L, len(ei), (cos<0).mean(), alive.mean(), bulk.mean(), kb, kb/target, kbr, kba))
    print("L=%2d bonds=%6d frac(cos<0)=%.3f alive=%.3f bulk=%.3f  K*_bulk(chiral ring)=%.4f kappa=%.4f | random-phase null K*_bulk=%.4f | acoustic ring K*_bulk=%.4f" % rows[-1])
Ls = np.array([x[0] for x in rows]); kap = np.array([x[6] for x in rows])
for p in (1,2):
    A = np.vstack([np.ones_like(Ls, float), Ls**-p.__float__() if False else Ls.astype(float)**(-p)]).T
    coef, *_ = np.linalg.lstsq(A, kap, rcond=None); res = kap - A@coef
    print("geometry-only fit kappa = k_inf + a L^-%d : k_inf=%.4f a=%.4f rms=%.2e" % (p, coef[0], coef[1], np.sqrt((res**2).mean())))
# L=8 anchor saved data: n_alive~805, n_bulk~374 of 2048
print("Saved L=8 anchor: n_alive/2048=%.3f n_bulk/2048=%.3f K_bulk=1.597" % (805/2048, 374/2048))
