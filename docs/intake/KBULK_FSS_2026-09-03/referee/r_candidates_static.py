import sys, os, importlib, numpy as np
from scipy.special import i0e, i1e
M='/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice'
sys.path.insert(0, os.path.join(M, 'experiments/lattice_theory/canon/v4_2026-02-14'))
mod = importlib.import_module("184b_lt183_vortex_ring_g2_convergence")
R0 = lambda K: i1e(K)/i0e(K)
KB = 2/np.pi; R0B = R0(KB); target = 16/np.pi**2
print(f"K_BKT={KB:.6f} R0(K_BKT)={R0B:.6f}  16/pi^2={target:.6f}")
print("candidate r values and their stated origin:")
cands = {
 'r_c saddle-node (LT-60)': 1.528, 'r=2 tricritical (LT-60)': 2.0,
 'mean-field fixed point at K_BKT, c=1: r=2K/R0 (LT-75 r_BKT)': 2*KB/R0B,
 'LT-106 r_match (K_match=0.6115)': 4.184,
 'paramagnetic-window r* (registry 2175)': 5.38,
 'da1=0 crossing L=8 (alpha paper)': 5.893, 'thermodynamic 16/pi^2 bisection (paper.tex:786)': 5.905,
 'LT-183 vortex-ring runs': 6.0,
 '"emergent" r*=K_BKT/R0^2 (Bipartite CLR)': KB/R0B**2,
}
for k,v in cands.items(): print(f"  {v:7.3f}  {k}")
def kstar_vec(c, r):
    K = np.zeros_like(c); m = c > 4.0/r
    lo = np.full(m.sum(), 1e-6); hi = np.full(m.sum(), 50.0); cc = c[m]
    for _ in range(70):
        mid = 0.5*(lo+hi); F = R0(mid)*cc - 2*mid/r
        lo = np.where(F > 0, mid, lo); hi = np.where(F > 0, hi, mid)
    K[m] = 0.5*(lo+hi); return K
cache={}
for L in [8, 12, 16]:
    positions, N, ei, ej, _ = mod.make_d_diamond_adjacency(3, L)
    sublat = np.array([i % 2 for i in range(N)]); deltas = mod.make_simplex_deltas(3); e1,e2,e3,_,_ = mod.get_3d_frame(deltas)
    nn = float(np.linalg.norm(deltas[0])); Rc = positions.mean(axis=0); Rring = nn*L/4
    th = mod.assign_chiral_vortex_ring_phases(positions, N, e1, e2, e3, Rc, Rring, sublat)
    cache[L] = np.cos(mod.wrap(th[ej]-th[ei]))
print("\nstatic kappa_geom = K*_bulk(K>0.1)/(16/pi^2) on the chiral-ring profile, and the implied 1/alpha_skeleton = R0(K_bulk)^-4:")
print(f"{'r':>7} | " + " | ".join(f"L={L}: kappa  1/R0^4" for L in cache))
rs = sorted(set([round(v,3) for v in cands.values()] + [4.5, 5.0, 5.5, 6.5, 7.0]))
for r in rs:
    row=[]
    for L,c in cache.items():
        K = kstar_vec(c, r); b = K > 0.1
        kb = K[b].mean() if b.any() else float('nan')
        row.append(f"{kb/target:6.3f}  {1/R0(kb)**4 if b.any() else float('nan'):7.1f}")
    print(f"{r:7.3f} | " + " | ".join(row))
print("\n(1/alpha skeleton uses the alpha paper's own R0(K_bulk)^-4 with K_bulk from the static profile; 137.04 needs kappa ~ 1)")
