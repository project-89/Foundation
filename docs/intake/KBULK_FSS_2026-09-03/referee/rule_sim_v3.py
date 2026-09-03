# Referee v3 check: apply the v3 §7 decision rules to the §6 planted cases with the registered noise
# (sd 0.0055 per run, 8 runs/cell, L in {6,8,10,12}; L=16 assumed capped/excluded). Analytic WLS CIs
# stand in for the bootstrap.
import numpy as np
rng = np.random.default_rng(1)
Ls = np.array([6., 8., 10., 12.]); n = 8; sd = 0.0055; delta = 0.010
kgeom = {6: 0.985, 8: 1.005, 10: 0.996, 12: 0.994}   # v2 §0 table at r=5.893
kg = np.array([kgeom[int(L)] for L in Ls])
def wls(y, sem, p):
    X = np.vstack([np.ones_like(Ls), Ls**(-p)]).T; W = np.diag(1/sem**2)
    cov = np.linalg.inv(X.T @ W @ X); beta = cov @ X.T @ W @ y
    res = y - X @ beta; chi2 = float(res @ W @ res); dof = len(y) - 2
    return beta, cov, chi2/dof
def q1(cellmeans, sem, geom_unc=0.004):
    fits = {p: wls(cellmeans, sem, p) for p in (1, 2)}
    p = 1 if fits[1][2] <= fits[2][2] else 2
    beta, cov, _ = fits[p]
    half = 1.96*np.sqrt(cov[0,0] + geom_unc**2)
    lo, hi = beta[0]-half, beta[0]+half
    if lo >= 1-delta and hi <= 1+delta: return "PASS", p, beta[0], half
    if hi < 1-delta or lo > 1+delta: return "FAIL", p, beta[0], half
    return "INC", p, beta[0], half
def q3(cellmeans, sem):
    fits = {p: wls(cellmeans, sem, p) for p in (1, 2)}
    p = 1 if fits[1][2] <= fits[2][2] else 2
    beta, cov, c2 = fits[p]
    d = np.diff(cellmeans)
    mono = np.all(d > 0) or np.all(d < 0)
    if c2 <= 2 and abs(beta[1]*16.**(-p)) <= delta:
        conv = True
    else: conv = False
    notconv = (fits[1][2] > 2 and fits[2][2] > 2) or (mono and abs(cellmeans[3]-cellmeans[2]) >= abs(cellmeans[1]-cellmeans[0]))
    if notconv: return "NOTCONV"
    if conv: return "CONV"
    return "INC"
def sim(truth, nseed=400, mode="direct_kappa", geom_unc=0.004):
    out = {}
    for s in range(nseed):
        cells = np.array([np.mean(truth(L) + rng.normal(0, sd, n)) for L in Ls])
        sem = np.full(4, sd/np.sqrt(n))
        if mode == "direct_kappa":       # v3 §7.2 literal: fit kappa_dyn(L) itself
            v = q1(cells + kg, sem, geom_unc)
        elif mode == "delta_plus_geom":  # v2-style: fit Delta(L), add kappa_geom_inf = 0.996
            v = q1(cells, sem, geom_unc); v = (q1_from_delta(v), v[1], v[2]+0.996, v[3])
        out[v[0]] = out.get(v[0], 0) + 1
    return out
def q1_from_delta(v):
    lo, hi = v[2]-v[3]+0.996, v[2]+v[3]+0.996
    if lo >= 1-delta and hi <= 1+delta: return "PASS"
    if hi < 1-delta or lo > 1+delta: return "FAIL"
    return "INC"
def sim_q3(truth, nseed=400):
    out = {}
    for s in range(nseed):
        cells = np.array([np.mean(truth(L) + rng.normal(0, sd, n)) for L in Ls]); sem = np.full(4, sd/np.sqrt(n))
        v = q3(cells, sem); out[v] = out.get(v, 0) + 1
    return out
print("=== Q1 on planted Delta(L) (truth given as Delta = kappa_dyn - kappa_geom) ===")
cases = {
 "(a) Delta = 1.004-0.996 + 0.3/L^2  [kappa_dyn=1.004+0.3/L^2 minus geom]": lambda L: 0.008 + 0.3/L**2,
 "(b) Delta = 0.980-0.996 + 0.3/L^2": lambda L: -0.016 + 0.3/L**2,
 "(f) Delta_inf=+0.012 (+0.3/L^2)": lambda L: 0.012 + 0.3/L**2,
 "(g) Delta_inf=-0.008 (+0.3/L^2)": lambda L: -0.008 + 0.3/L**2,
 "(g'') Delta_inf=0.000 with kappa_geom_inf=0.980 (wrong-object trap)": lambda L: 0.0 + 0.3/L**2,
 "anchor-like Delta = -0.020 flat": lambda L: -0.020 + 0*L,
}
for name, f in cases.items():
    print(f"{name}")
    print(f"    v3 literal (fit kappa_dyn(L) incl. commensurability): {sim(f, mode='direct_kappa')}")
    print(f"    fit Delta(L), kappa_inf = Delta_inf + 0.996 (+-0.004):  {sim(f, mode='delta_plus_geom')}")
print("=== Q1 literal-fit with the sign of Delta-vs-0 test (a Delta-against-0 analyzer) on (g),(g'') ===")
print("=== Q3 rule 5 on planted cases ===")
print("(e) Delta_bond = -0.02*L/16:", sim_q3(lambda L: -0.02*L/16))
print("(e') Delta_bond = -0.04*L/16:", sim_q3(lambda L: -0.04*L/16))
print("(a) Delta = 0.008 + 0.3/L^2:", sim_q3(lambda L: 0.008 + 0.3/L**2))
print("flat Delta = -0.02:", sim_q3(lambda L: -0.02 + 0*L))
# collinearity of 1/L and L over the grid
x1 = 1/Ls; x2 = Ls; print("corr(1/L, L) over {6,8,10,12} =", np.corrcoef(x1, x2)[0,1], "; corr(1/L,1/L^2) =", np.corrcoef(1/Ls, 1/Ls**2)[0,1])
