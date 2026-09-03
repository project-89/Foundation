# Referee v4 check (vectorized): v4 §7 rule -- fit Delta(L) per run, kappa_inf = Delta_inf + 0.9965, widen by 0.0012
# in quadrature, delta = 0.010; bootstrap-over-runs percentile CI (2000 resamples), model chosen by chi2/dof on the sample.
import numpy as np, sys
Ls = np.array([6., 8., 10., 12.]); NCORE = {6: 8, 8: 8, 10: 8, 12: 4}
KG_INF = 0.9965; GEOM_W = 0.0012; DELTA = 0.010; NBOOT = 2000
def wls(y, sem, p):
    X = np.vstack([np.ones_like(Ls), Ls**(-p)]).T; W = np.diag(1/sem**2)
    cov = np.linalg.inv(X.T @ W @ X); H = cov @ X.T @ W; beta = H @ y
    res = y - X @ beta; chi2 = float(res @ W @ res); return beta, H[0], chi2/(len(y)-2)
def boot_cells(runs, rng):
    out = np.empty((NBOOT, 4))
    for j, L in enumerate(Ls):
        a = runs[int(L)]; idx = rng.integers(0, len(a), size=(NBOOT, len(a))); out[:, j] = a[idx].mean(axis=1)
    return out
def q1(runs, rng, widen="quad_1sig", scale_misfit=False, kg_inf=None):
    kg_inf = KG_INF if kg_inf is None else kg_inf
    for L in Ls:
        if len(runs[int(L)]) < 4: return "INC", None, None, None, None
    cells = np.array([runs[int(L)].mean() for L in Ls]); sem = np.maximum(np.array([runs[int(L)].std(ddof=1)/np.sqrt(len(runs[int(L)])) for L in Ls]), 1e-9)
    f = {p: wls(cells, sem, p) for p in (1, 2)}
    p = 1 if f[1][2] <= f[2][2] else 2
    chi2dof = f[p][2]; c = f[p][1]
    boots = boot_cells(runs, rng) @ c
    lo, hi = np.percentile(boots, [2.5, 97.5]); half = (hi-lo)/2; mid = (hi+lo)/2
    if scale_misfit and chi2dof > 1: half *= np.sqrt(chi2dof)
    w = {"quad_1sig": GEOM_W, "quad_95": 1.96*GEOM_W, "linear": GEOM_W}[widen]
    half_tot = np.sqrt(half**2 + w**2) if widen != "linear" else half + w
    k = mid + kg_inf; klo, khi = k - half_tot, k + half_tot
    v = "PASS" if (klo >= 1-DELTA and khi <= 1+DELTA) else ("FAIL" if (khi < 1-DELTA or klo > 1+DELTA) else "INC")
    return v, p, k, half_tot, chi2dof
def q2(runsA, runsC, rng):
    q = []
    for L in Ls:
        a, c = runsA[int(L)], runsC[int(L)]
        if len(a) < 4 or len(c) < 4: continue
        ba = a[rng.integers(0, len(a), (NBOOT, len(a)))].mean(1); bc = c[rng.integers(0, len(c), (NBOOT, len(c)))].mean(1)
        q.append(tuple(np.percentile(ba-bc, [2.5, 97.5])))
    if len(q) < 3: return "INC"
    pos = [o for o in q if o[0] > 0]; neg = [o for o in q if o[1] < 0]
    if len(pos) >= 3 or len(neg) >= 3: return "DISTINCT"
    if sum(1 for o in q if o[0] >= -DELTA and o[1] <= DELTA) >= 3: return "INDISTINCT"
    return "INC"
def make(truth, sd, rng, conv_frac=None):
    d = {}
    for L in Ls:
        n = NCORE[int(L)]
        if conv_frac and int(L) in conv_frac: n = int(round(n*conv_frac[int(L)]))
        d[int(L)] = truth(L) + rng.normal(0, sd, n)
    return d
def tally(fn, nseed):
    out = {}
    for s in range(nseed):
        v = fn(np.random.default_rng(1000+s)); out[v] = out.get(v, 0) + 1
    return dict(sorted(out.items()))
shape = lambda L: 0.3/L**2
print("=== LOGIC TESTS, sd 5e-4, 20 seeds, n/cell 8/8/8/4, planted Delta(L) = Delta_inf + 0.3/L^2 ===")
for widen in ("quad_1sig", "quad_95", "linear"):
    print(f"--- widening: {widen} ---")
    cases = {"(a) D=+0.004 -> PASS": (0.004, None, None), "(b) D=-0.020 -> FAIL": (-0.020, None, None),
             "(d) (a) with f_A(10)=0.5 = 4 of 8 conv -> planted INC": (0.004, {10: 0.5}, None),
             "(d-fix) (a) with f_A(10)=3/8 -> INC": (0.004, {10: 0.375}, None),
             "(f) D=+0.012 -> PASS (k 1.0085)": (0.012, None, None),
             "(g') D=0, kappa_geom_inf:=0.975 -> FAIL": (0.0, None, 0.975)}
    for name, (dinf, cf, kg) in cases.items():
        r = tally(lambda rng: q1(make(lambda L: dinf + shape(L), 5e-4, rng, cf), rng, widen, kg_inf=kg)[0], 20)
        ex = q1(make(lambda L: dinf + shape(L), 5e-4, np.random.default_rng(7), cf), np.random.default_rng(7), widen, kg_inf=kg)
        print(f"  {name:58s} {r}   e.g. p={ex[1]} kappa={None if ex[2] is None else round(ex[2],5)} half={None if ex[3] is None else round(ex[3],5)}")
print("--- Q2 logic (sd 5e-4, 20 seeds) ---")
print("  (c) C2' = A + N(0,1e-4) -> INDISTINCT:", tally(lambda rng: q2(make(lambda L: -0.02+shape(L), 5e-4, rng), make(lambda L: -0.02+shape(L), 5e-4, rng), rng), 20))
print("  (e') bond offset -0.015 -> DISTINCT:", tally(lambda rng: q2(make(lambda L: -0.02, 5e-4, rng), make(lambda L: -0.005, 5e-4, rng), rng), 20))
print("  (e') pop equal -> INDISTINCT:", tally(lambda rng: q2(make(lambda L: 0.01, 5e-4, rng), make(lambda L: 0.01, 5e-4, rng), rng), 20))
NS = int(sys.argv[1]) if len(sys.argv) > 1 else 300
print(f"\n=== POWER, sd 0.0055, n/cell 8/8/8/4, {NS} seeds ===")
for widen in ("quad_1sig", "quad_95"):
    for sm in (False, True):
        print(f"--- widening {widen}, misfit scale factor {'ON' if sm else 'off'} ---")
        for kinf in (0.975, 0.977, 0.985, 0.995, 1.000, 1.005):
            dinf = kinf - 0.9965
            r_sh = tally(lambda rng: q1(make(lambda L: dinf + shape(L), 0.0055, rng), rng, widen, sm)[0], NS)
            r_fl = tally(lambda rng: q1(make(lambda L: dinf + 0*L, 0.0055, rng), rng, widen, sm)[0], NS)
            print(f"  kappa_inf={kinf:.3f}: +0.3/L^2 -> {r_sh} | flat -> {r_fl}")
print("--- misfit stress: Delta carries 30% of geometry commensurability (kappa_geom(L)-0.9965 = -0.0115,+0.0085,-0.0005,-0.0025), flat truth ---")
kg = {6: 0.985, 8: 1.005, 10: 0.996, 12: 0.994}
for kinf in (0.977, 1.000):
    dinf = kinf - 0.9965
    for sm in (False, True):
        r = tally(lambda rng: q1(make(lambda L: dinf + 0.3*(kg[int(L)]-0.9965), 0.0055, rng), rng, "quad_1sig", sm)[0], NS)
        ex = [q1(make(lambda L: dinf + 0.3*(kg[int(L)]-0.9965), 0.0055, np.random.default_rng(s)), np.random.default_rng(s), "quad_1sig", sm) for s in range(3)]
        print(f"  kappa_inf={kinf}: scale {'ON ' if sm else 'off'} -> {r}   e.g. {[(e[0], e[1], round(e[2],4), round(e[3],4), round(e[4],1)) for e in ex]}")
print("--- Q2 power (sd 0.0055, 8/8/8/4 both arms) ---")
for off in (0.0, 0.005, 0.010, 0.015):
    print(f"  offset {off}: ", tally(lambda rng: q2(make(lambda L: -0.02, 0.0055, rng), make(lambda L: -0.02+off, 0.0055, rng), rng), NS))
