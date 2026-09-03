import numpy as np, sys
sys.argv = [sys.argv[0], '1']
exec(open(sys.path[0] + '/rule_sim_v4.py').read().split('shape = lambda')[0])   # reuse defs only
shape = lambda L: 0.3/L**2
print("=== noiseless model selection: cells = D + b*shape, SEM 1.77e-4 (2.5e-4 at L=12) ===")
sem = np.array([5e-4/np.sqrt(8)]*3 + [5e-4/np.sqrt(4)])
for name, truth in (("0.3/L^2", lambda L: 0.3/L**2), ("0.08/L", lambda L: 0.08/L), ("flat", lambda L: 0*L)):
    cells = np.array([truth(L) for L in Ls])
    f1, f2 = wls(cells, sem, 1), wls(cells, sem, 2)
    print(f"  truth {name:8s}: p=1 intercept {f1[0][0]:+.5f} chi2/dof {f1[2]:.2f} | p=2 intercept {f2[0][0]:+.5f} chi2/dof {f2[2]:.2f} | L=8 correction {truth(8.):+.5f}")
sem2 = np.array([0.0055/np.sqrt(8)]*3 + [0.0055/np.sqrt(4)])
for name, truth in (("0.3/L^2", lambda L: 0.3/L**2), ("0.08/L", lambda L: 0.08/L), ("0.15/L", lambda L: 0.15/L)):
    cells = np.array([truth(L) for L in Ls]); f1, f2 = wls(cells, sem2, 1), wls(cells, sem2, 2)
    print(f"  [sd 0.0055] truth {name:8s}: p=1 intercept {f1[0][0]:+.5f} chi2/dof {f1[2]:.2f} | p=2 intercept {f2[0][0]:+.5f} chi2/dof {f2[2]:.2f}")
def q1_agree(runs, rng, widen="quad_1sig", scale_misfit=True, kg_inf=None):
    kg_inf = KG_INF if kg_inf is None else kg_inf
    for L in Ls:
        if len(runs[int(L)]) < 4: return "INC"
    cells = np.array([runs[int(L)].mean() for L in Ls]); sem = np.maximum(np.array([runs[int(L)].std(ddof=1)/np.sqrt(len(runs[int(L)])) for L in Ls]), 1e-9)
    bc = boot_cells(runs, rng); vs = []
    for p in (1, 2):
        beta, c, chi2dof = wls(cells, sem, p); boots = bc @ c
        lo, hi = np.percentile(boots, [2.5, 97.5]); half = (hi-lo)/2; mid = (hi+lo)/2
        if scale_misfit and chi2dof > 1: half *= np.sqrt(chi2dof)
        half_tot = np.sqrt(half**2 + GEOM_W**2); k = mid + kg_inf
        vs.append("PASS" if (k-half_tot >= 1-DELTA and k+half_tot <= 1+DELTA) else ("FAIL" if (k+half_tot < 1-DELTA or k-half_tot > 1+DELTA) else "INC"))
    return vs[0] if vs[0] == vs[1] else "INC"
print("\n=== LOGIC TESTS with FLAT planting (shape-free), sd 5e-4, 20 seeds: rule as written (quad_1sig) vs model-agreement variant ===")
cases = {"(a) D=+0.004": (0.004, None, None), "(b) D=-0.020": (-0.020, None, None), "(d-fix) f_A(10)=3/8": (0.004, {10: 0.375}, None),
         "(f) D=+0.012 (k 1.0085)": (0.012, None, None), "(f-alt) D=+0.0105 (k 1.007)": (0.0105, None, None), "(g') D=0, kg=0.975": (0.0, None, 0.975)}
for name, (dinf, cf, kg) in cases.items():
    r1 = tally(lambda rng: q1(make(lambda L: dinf + 0*L, 5e-4, rng, cf), rng, "quad_1sig", kg_inf=kg)[0], 20)
    r2 = tally(lambda rng: q1_agree(make(lambda L: dinf + 0*L, 5e-4, rng, cf), rng, kg_inf=kg), 20)
    print(f"  {name:32s} as-written {r1}   agreement {r2}")
NS = 300
print(f"\n=== POWER with model-agreement + misfit scale, sd 0.0055, 8/8/8/4, {NS} seeds ===")
for kinf in (0.977, 0.985, 0.995, 1.000, 1.005):
    dinf = kinf - 0.9965
    r_sh = tally(lambda rng: q1_agree(make(lambda L: dinf + shape(L), 0.0055, rng), rng), NS)
    r_fl = tally(lambda rng: q1_agree(make(lambda L: dinf + 0*L, 0.0055, rng), rng), NS)
    r_1L = tally(lambda rng: q1_agree(make(lambda L: dinf + 0.08/L, 0.0055, rng), rng), NS)
    print(f"  kappa_inf={kinf:.3f}: +0.3/L^2 -> {r_sh} | flat -> {r_fl} | +0.08/L -> {r_1L}")
print("--- as-written rule, truth +0.08/L (L=8 correction +0.010) ---")
for kinf in (0.977, 1.000):
    dinf = kinf - 0.9965
    print(f"  kappa_inf={kinf:.3f}: ", tally(lambda rng: q1(make(lambda L: dinf + 0.08/L, 0.0055, rng), rng, "quad_1sig")[0], NS))
