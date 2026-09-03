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
r = 5.893; target = 16/np.pi**2; L = 8
positions, N, ei, ej, _ = mod.make_d_diamond_adjacency(3, L)
sublat = np.array([i % 2 for i in range(N)]); deltas = mod.make_simplex_deltas(3); e1,e2,e3,_,_ = mod.get_3d_frame(deltas)
nn = float(np.linalg.norm(deltas[0])); Rc = positions.mean(axis=0); Rring = nn*L/4
th_c = mod.assign_chiral_vortex_ring_phases(positions, N, e1, e2, e3, Rc, Rring, sublat)
th_a = mod.assign_vortex_ring_phases(positions, N, e1, e2, e3, Rc, Rring)
cc = np.cos(mod.wrap(th_c[ej]-th_c[ei])); Kc = kstar_vec(cc, r)
ca = np.cos(mod.wrap(th_a[ej]-th_a[ei])); Ka = kstar_vec(ca, r)
srt = np.sort(Kc)[::-1]
print("L=8 static chiral bulk n=%d mean=%.4f ; top-374 mean=%.4f (kappa %.4f); K* at rank 374 = %.3f" % ((Kc>0.1).sum(), Kc[Kc>0.1].mean(), srt[:374].mean(), srt[:374].mean()/target, srt[373]))
for thr in (0.1, 0.5, 0.8, 1.0, 1.2, 1.5):
    m = Kc > thr; print("  K*>%.1f: n=%d mean=%.4f" % (thr, m.sum(), Kc[m].mean()))
# birth-path: bonds whose cos goes negative somewhere along the acoustic->chiral interpolation but end with cos>4/r
neg_any = np.zeros(len(ei), bool)
for t in range(1, 31):
    f = t/30; th_t = (1-f)*th_a + f*th_c; ct = np.cos(mod.wrap(th_t[ej]-th_t[ei])); neg_any |= ct < 0
m = (cc > 4/r) & neg_any
print("bonds with final cos>4/r that had cos<0 at some birth step (killable): %d of %d static bulk-eligible; their K* mean=%.3f" % (m.sum(), (cc>4/r).sum(), Kc[m].mean() if m.sum() else 0))
m2 = (Kc > 0.1) & neg_any
print("bonds with static K*>0.1 that were killable during birth: %d ; remaining static bulk if killed: n=%d mean=%.4f" % (m2.sum(), ((Kc>0.1)&~neg_any).sum(), Kc[(Kc>0.1)&~neg_any].mean()))
# acoustic bulk
print("acoustic static bulk n=%d mean=%.4f ; bonds bulk in acoustic but cos<0 in chiral: %d" % ((Ka>0.1).sum(), Ka[Ka>0.1].mean(), ((Ka>0.1)&(cc<0)).sum()))
# regrowth time from K_seed=1e-8 for static-bulk bonds: rate ~ (c/2 - 2/r) at small K
rate = cc/2 - 2/r
mb = Kc > 0.1
t_regrow = np.log(0.1/1e-8)/np.maximum(rate[mb], 1e-9)
print("regrowth time from 1e-8 to 0.1 for static bulk bonds: percentiles (time units)", np.percentile(t_regrow, [5,25,50,75,95]).round(0), "; at dt_max=0.02 100k steps = 2000 t.u.; frac needing >2000: %.3f" % (t_regrow>2000).mean())
