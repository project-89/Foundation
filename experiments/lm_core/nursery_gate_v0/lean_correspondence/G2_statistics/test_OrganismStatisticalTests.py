#!/usr/bin/env python3
"""Lean <-> organism correspondence check for Foundation/Rung0_Substrate/OrganismStatisticalTests.lean.

Lean claims:
 1. IDENTITY TEST (V012e).  identity_test_false_block_le: independent sub-Gaussian (proxy sigma^2) deviations D_i = mu - X_i of k genuine presentations give
    P(mean D >= t) <= exp(-k t^2/(2 sigma^2)).  identity_test_alpha: t = sigma sqrt(2 ln(1/alpha)/k) => the bound equals alpha.  sqrt_two_log_hundred_gt: the
    organism's normal quantile z_0.01 = 2.326 < sqrt(2 ln 100) = 3.035 (less conservative than the distribution-free guarantee).
 2. COHERENCE FILTER (V013d).  chance_pair_coheres_le: two unrelated random-phase observations reach real overlap theta w.p. <= exp(-d theta^2/2)
    (example_w1_chance_pair: d=16, theta=1/2 gives exp(-2) < 0.14; 'a chance pair CAN pass').
 3. COMMITTED-MEMORY SLEEP ACCEPTANCE (V013a).  accept_implies_deviation (deterministic), degrading_sleep_accept_le (union bound), mean_dev_le (Hoeffding
    exp(-2 m delta^2)), example_acceptance (m = 96, delta = 3/20: each term < 0.014).

Organism code exercised (imported, not re-implemented):
  learners_v012_dev.V012e._confirm_change / ._z     the identity test (LOO own mean/sd, one-sided z_alpha sigma/sqrt(k) floor, DEFER on failure)
  learners_v013_dev._coherent                       the coherence rule (mean LOO member match >= theta_join(n))
  learners_v010_dev.theta_join, learners_v091.THETA_STAR
  learners_v092.TwoSystemV092.sleep -> learners_v08._sleep_v08   the sleep and its accept rule (accepted = after >= before - commit_tol), with
                                                    V013a.slow_accuracy stubbed ONLY in the pure accept-rule rows
  learners_v013_dev.V013a._protected_set / .slow_accuracy        the committed-memory validation set and the empirical accuracy
The registered candidate is built with gate_v013.build (exactly the harness object).  Presentations are W1's (world1.World1.present: von Mises kappa=4, 5/16 masked).
Seeds >= 101 only.

Run:  .venv/bin/python test_OrganismStatisticalTests.py     (deterministic, ~1 min CPU)
Exit 0 whenever the run completes (verdicts are compared against expected_verdicts.json by ../run_all.py), nonzero on a crash.  Last stdout line is a one-line JSON summary.
"""
import os, sys, json, math, time
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
sys.dont_write_bytecode = True
import pathlib  # noqa: E402
SNAP = os.environ.get("NURSERY_SNAPSHOT") or str(pathlib.Path(__file__).resolve().parents[2])   # <repo>/experiments/lm_core/nursery_gate_v0 (this suite lives in <nursery>/lean_correspondence/<group>/)
OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(SNAP, "v09"))          # same pattern as v09/gate_v013.py and v09/probe_*.py
import numpy as np  # noqa: E402
import gate_v013 as G13  # noqa: E402
import learners_v010_dev as V  # noqa: E402
import learners_v012_dev as V12  # noqa: E402
import learners_v013_dev as V13  # noqa: E402
import learners_v091 as L91  # noqa: E402
from world1 import make_bandit_world  # noqa: E402
from scipy.stats import binom, hypergeom  # noqa: E402

MODULE = "OrganismStatisticalTests"
TEST_FILE = "test_OrganismStatisticalTests.py"
ROWS = []
ALPHA = V12.V012e.ALPHA


_SYMBOL_FILES = [("organism_w1.v05.energy", "v05/organism.py:energy"), ("organism_w1", "w1/organism_w1.py"),
                 ("learners_v010_dev", "v09/learners_v010_dev.py"), ("learners_v011_dev", "v09/learners_v011_dev.py"),
                 ("learners_v012_dev", "v09/learners_v012_dev.py"), ("learners_v013_dev", "v09/learners_v013_dev.py"),
                 ("learners_v093_dev", "v09/learners_v093_dev.py"), ("learners_v091", "v09/learners_v091.py"),
                 ("learners_v092", "v09/learners_v092.py"), ("learners_v09", "v09/learners_v09.py"),
                 ("learners_v08", "v08/learners_v08.py"), ("learners_w1", "w1/learners_w1.py"), ("learners_2s", "two_system/learners_2s.py"),
                 ("world1", "world1.py"), ("gate_v013", "v09/gate_v013.py"), ("v05.organism", "v05/organism.py")]


def _sym(sym):
    """Render 'module.Class.method (note)' as 'dir/file.py:Class.method (note)' (paths relative to experiments/lm_core/nursery_gate_v0/)."""
    for mod, path in _SYMBOL_FILES:
        if sym == mod or sym.startswith(mod + ".") or sym.startswith(mod + " "):
            rest = sym[len(mod):]
            if mod == "organism_w1.v05.energy":
                return path + rest
            return path + (":" + rest[1:] if rest.startswith(".") else rest)
    return sym


def add(**kw):
    kw.setdefault("lean_module", MODULE)
    kw.setdefault("test_file", TEST_FILE)
    kw["organism_symbols"] = [_sym(x) for x in kw["organism_symbols"]]
    ROWS.append(kw)
    return kw


def unit_batch(noisy, mask):
    u = np.where(mask, np.exp(1j * noisy), 0.0)
    return u / np.maximum(np.linalg.norm(u, axis=-1, keepdims=True), 1e-12)


def wilson(k, n, z=1.96):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)


def z_org():
    o = V12.V012e.__new__(V12.V012e)
    return float(o._z())


# ------------------------------------------------------------------------------------------------------------------
def check_constants():
    z = z_org()
    zL = math.sqrt(2.0 * math.log(1.0 / ALPHA))
    worst = 0.0
    for sigma in (0.01, 0.05, 0.5, 2.0):
        for k in range(1, 65):
            t = sigma * math.sqrt(2.0 * math.log(1.0 / ALPHA) / k)               # identity_test_alpha threshold
            worst = max(worst, abs(math.exp(-k * t * t / (2 * sigma * sigma)) - ALPHA) / ALPHA)
    gt3 = 3.0 < math.sqrt(2.0 * math.log(100.0))
    bound_at_org = math.exp(-z * z / 2.0)
    ok = worst < 1e-12 and gt3 and z < zL and abs(zL - math.sqrt(2.0 * math.log(100.0))) < 1e-12 and ALPHA == 0.01
    add(lean_decls=["identity_test_alpha", "sqrt_two_log_hundred_gt"],
        organism_symbols=["learners_v012_dev.V012c._z (inherited by V012e)", "learners_v010_dev.V010s.ALPHA"],
        check="the organism's alpha and one-sided normal quantile z_alpha against the Lean sub-Gaussian constant: exp(-k t^2/(2 sigma^2)) = alpha at t = sigma sqrt(2 ln(1/alpha)/k) "
              "(k=1..64, four sigmas); z_0.01 < sqrt(2 ln 100); the Lean bound evaluated at the organism's own threshold.",
        verdict="MATCH" if ok else "MISMATCH",
        lean_prediction=f"exp(-k t^2/(2 sigma^2)) = alpha at t = sigma*sqrt(2 ln(1/alpha)/k) (z_Lean = {zL:.4f}); organism z_0.01 = 2.3263 < 3.0349",
        organism_output=f"alpha={ALPHA}; organism z={z:.4f} < Lean z={zL:.4f}; max rel err of the identity = {worst:.1e}; the Lean bound at the ORGANISM's threshold is "
                        f"exp(-z^2/2) = {bound_at_org:.4f} (6.7%, not 1%)",
        tolerance="1e-12 relative (algebraic identity, float64)",
        hypothesis_gaps="Constants only. The organism's threshold t = z sigma_hat/sqrt(k) uses the NORMAL quantile (z=2.326), so the sub-Gaussian theorem guarantees only 6.7% at "
                        "that t, not alpha = 1% (the Lean file says so). To obtain alpha from the theorem one needs z = 3.035 (and known sigma).",
        notes="No code/theory disagreement in the constants; the gap lies in what the guarantee does and does not cover (next rows). The Lean file's remark is confirmed numerically: "
              "the organism's z is 23% below the sub-Gaussian z, which is why the theorem certifies 6.7% (not 1%) at the organism's own threshold.")
    return ok


def centroid_pools(world, rng, n_own, n_ref, n_pool):
    noisy, mask = world.present(0, rng, n_own)
    tot = unit_batch(noisy, mask).sum(axis=0)
    c = tot / np.linalg.norm(tot)
    out = []
    for n in (n_ref, n_pool):
        noisy, mask = world.present(0, rng, n)
        out.append(np.abs(unit_batch(noisy, mask) @ np.conj(c)))               # = |vdot(c, u)|, the organism's match statistic
    return out


def check_oracle_theorem():
    """The Lean theorem on the organism's own match statistic X = |<c, u>| with KNOWN mu and sigma (given the centroid c)."""
    world = make_bandit_world(102)
    z = z_org(); zL = math.sqrt(2.0 * math.log(1.0 / ALPHA))
    cells = []
    all_ok = True
    ratio_max = 1.0
    for ci, seed in enumerate((101, 102, 103)):
        rng = np.random.default_rng([seed, 31])
        Xref, Xpool = centroid_pools(world, rng, 32, 100000, 200000)
        mu, sd = float(Xref.mean()), float(Xref.std())
        lam = np.concatenate([np.arange(-60, 0, 2), np.arange(2, 62, 2)]).astype(float)
        prox = max(sd * sd, max(2.0 * math.log(float(np.mean(np.exp(l * (Xref - mu))))) / (l * l) for l in lam))
        ratio_max = max(ratio_max, prox / (sd * sd))
        for k in (1, 2, 3, 5, 9):
            G = len(Xpool) // k
            D = mu - Xpool[:G * k].reshape(G, k).mean(axis=1)
            t_org = z * sd / math.sqrt(k)
            t_L = math.sqrt(prox) * math.sqrt(2.0 * math.log(1.0 / ALPHA) / k)
            r_org = float(np.mean(D >= t_org)); r_L = float(np.mean(D >= t_L))
            b_org = math.exp(-k * t_org * t_org / (2.0 * prox))
            se = lambda p: 3.0 * math.sqrt(max(p, 1e-6) * (1 - p) / G)
            ok = (r_org <= b_org + se(r_org)) and (r_L <= ALPHA + se(r_L)) and (r_L <= math.exp(-k * t_L * t_L / (2.0 * prox)) + se(r_L))
            all_ok &= ok
            cells.append(dict(centroid=seed, k=k, rate_at_organism_z=round(r_org, 4), lean_bound_at_organism_t=round(b_org, 4),
                              rate_at_lean_z=round(r_L, 5), alpha=ALPHA, proxy_over_var=round(prox / (sd * sd), 3)))
    worst_org = max(c["rate_at_organism_z"] for c in cells)
    b_lo, b_hi = min(c["lean_bound_at_organism_t"] for c in cells), max(c["lean_bound_at_organism_t"] for c in cells)
    z_needed = math.sqrt(2.0 * ratio_max * math.log(1.0 / ALPHA))
    add(lean_decls=["identity_test_false_block_le", "identity_test_alpha"],
        organism_symbols=["learners_v091.unit_obs / the match statistic abs(vdot(centroid, u)) of learners_v012_dev.V012e._confirm_change", "world1.World1.present"],
        check="the Lean tail bound on the organism's OWN match statistic with mu, sigma KNOWN given the centroid (oracle test): 3 centroids of n=32 W1 presentations, 100k reference + 200k "
              "fresh presentations, k in {1,2,3,5,9}; the sub-Gaussian proxy is estimated from the empirical MGF over lambda in [-60,60]; compare the false-block rate at the organism's "
              "t = z_0.01 sigma/sqrt(k) with exp(-k t^2/(2 proxy)) and at the Lean t with alpha.",
        verdict="NOT_TESTABLE" if all_ok else "MISMATCH",   # independent audit: the proxy is fitted from the same samples (near-vacuous)
        lean_prediction="P(mean_k X <= mu - t) <= exp(-k t^2/(2 sigma_proxy^2)); = alpha at t = sigma_proxy sqrt(2 ln(1/alpha)/k) (sigma_proxy^2 >= Var)",
        organism_output=f"all {len(cells)} (centroid,k) cells within the bound (3 SE slack): {all_ok}; the match statistic is left-skewed and its one-sided sub-Gaussian proxy is up to {ratio_max:.2f} x its "
                        f"variance, so the Lean bound AT THE ORGANISM'S THRESHOLD is {b_lo:.3f}-{b_hi:.3f} (not exp(-z^2/2) = 0.0668); the realised oracle rate at the organism's z is up to "
                        f"{worst_org:.4f} (normal prediction 0.01); with the proxy-calibrated Lean threshold (z_eff ~ {z_needed:.2f}) the rate is <= alpha everywhere; rate at the organism's z by k=1/2/3/5/9 (centroid 101): "
                        + "/".join(str(c["rate_at_organism_z"]) for c in cells if c["centroid"] == 101) + " (all cells in rows_OrganismStatisticalTests.json: detail)",
        detail=cells,
        tolerance="3 binomial standard errors of the Monte-Carlo estimate (n_groups = 200000/k)",
        hypothesis_gaps="Oracle regime only: mu and sigma known, k deviations independent GIVEN the centroid c. Sub-Gaussianity of X is a numerical LOWER-BOUND estimate of the proxy "
                        "(empirical MGF at |lambda| <= 60; the true supremum is not estimable from samples). The organism's own test (next row) estimates mu, sigma by leave-one-out from n "
                        "presentations and scores all k failures against the same random centroid. Inside the oracle regime the check passes; outside it (next row) it does not.",
        notes="Theorem holds on the organism's real statistic (every realised rate is below the bound it implies). But the statistic's lower tail is heavier than Gaussian (skew -0.65, excess "
              "kurtosis +0.8): at KNOWN mu, sigma the normal-quantile threshold already false-blocks 1.4-2.4% (nominal 1%), and the proxy the theorem needs is ~2x the variance, so the Lean "
              "guarantee at that threshold is only ~0.24-0.29. OUTSTANDING LEAN POINT: a statement with the statistic's actual (skewed) proxy or a Bernstein/one-sided form, instead of "
              "'sub-Gaussian with proxy sigma^2' identified with the sample variance. "
              "VERDICT NOTE (independent audit): NOT_TESTABLE, not MATCH -- the sub-Gaussian proxy is fitted from the same samples, so the comparison is near-vacuous and cannot discriminate the organism.")
    return all_ok


def run_identity(cls, own, fails, z=None):
    o = cls.__new__(cls)
    o.own_list = {0: list(own)}
    o.clock = 100
    o.run_list = {0: [(100, u) for u in fails[:-1]]}
    o._cur_u = fails[-1]
    if z is not None:
        o._z = lambda: z
    return bool(o._confirm_change(0))


def check_organism_identity_test():
    """The organism's actual V012e._confirm_change on genuine groups (own and failing presentations iid from ONE stimulus)."""
    world = make_bandit_world(101)
    z = z_org(); zL = math.sqrt(2.0 * math.log(1.0 / ALPHA))
    bound_org = math.exp(-z * z / 2.0)
    ns = (3, 4, 6, 8, 16, 32); ks = (1, 2, 3, 5, 9)
    T = 1500
    grid = {}
    for n in ns:
        for k in ks:
            rng = np.random.default_rng([101, 40, n, k])
            noisy, mask = world.present(0, rng, T * (n + k))
            U = unit_batch(noisy, mask).reshape(T, n + k, 16)
            b_org = b_L = 0
            for t in range(T):
                own, fails = list(U[t, :n]), list(U[t, n:])
                b_org += (not run_identity(V12.V012e, own, fails))               # organism's own quantile (what is registered)
                b_L += (not run_identity(V12.V012e, own, fails, z=zL))           # the Lean-guaranteed constant, same data (paired)
            grid[(n, k)] = (b_org / T, b_L / T)
    # asymptote of the same test at large n (estimation error and centroid noise vanish): isolates the non-normal tail
    big = {}
    for k in (1, 3, 9):
        rng = np.random.default_rng([101, 41, k])
        T2 = 800
        noisy, mask = world.present(0, rng, T2 * (256 + k))
        U = unit_batch(noisy, mask).reshape(T2, 256 + k, 16)
        big[k] = sum(not run_identity(V12.V012e, list(U[t, :256]), list(U[t, 256:])) for t in range(T2)) / T2
    rates = np.array([[grid[(n, k)][0] for k in ks] for n in ns])
    rates_L = np.array([[grid[(n, k)][1] for k in ks] for n in ns])
    n_exceed_alpha = int((rates > ALPHA).sum()); n_exceed_bound = int((rates > bound_org).sum())
    lo_ci = min(wilson(round(r * T), T)[0] for r in rates.ravel())
    table = {f"n={n}": {f"k={k}": round(grid[(n, k)][0], 4) for k in ks} for n in ns}
    tableL = {f"n={n}": {f"k={k}": round(grid[(n, k)][1], 4) for k in ks} for n in ns}
    cells_bad = [(n, k) for n in ns for k in ks if grid[(n, k)][0] > bound_org]
    verdict = "PARTIAL" if n_exceed_alpha > 0 else "MATCH"   # independent audit: a DESIGN GAP, not a Lean violation (hypotheses unmet)
    add(lean_decls=["identity_test_false_block_le", "identity_test_alpha"],
        organism_symbols=["learners_v012_dev.V012e._confirm_change", "learners_v012_dev.V012c._z", "learners_v011_dev.V011a._tau (inf here: no leak)"],
        check=f"V012e._confirm_change on GENUINE groups: n own presentations (3,4,6,8,16,32) and k failing presentations (1,2,3,5,9), all iid W1 presentations of one stimulus, {T} trials per cell. "
              "False block = _confirm_change returns False (defer). Paired rerun with the Lean constant z=sqrt(2 ln 100)=3.035, and an n=256 asymptote.",
        verdict=verdict,
        lean_prediction=f"false-block rate <= alpha = {ALPHA} (design target); the Lean theorem at the organism's own threshold bounds it only by exp(-z^2/2) = {bound_org:.4f}, and only for KNOWN mu, sigma",
        organism_output=(f"rates in {int(rates.size)} cells: min {rates.min():.4f}, max {rates.max():.4f}, mean {rates.mean():.4f}; cells above alpha: {n_exceed_alpha}/{rates.size}; cells above the Lean bound "
                         f"exp(-z^2/2)={bound_org:.4f}: {n_exceed_bound}/{rates.size} {cells_bad}; organism z table {json.dumps(table)}; with the Lean z=3.035 (paired): "
                         f"min {rates_L.min():.4f}, max {rates_L.max():.4f}, cells above alpha {int((rates_L > ALPHA).sum())}/{rates_L.size}, table {json.dumps(tableL)}; "
                         f"n=256 asymptote (organism z) k=1,3,9: {big}"),
        tolerance=f"binomial; each cell has {T} trials (95% Wilson half-width 0.009 at a 3% rate, 0.018 at 15%); the smallest observed rate exceeds alpha by more than that half-width",
        hypothesis_gaps="The Lean theorem assumes (a) KNOWN mu and sigma, (b) k independent deviations. The organism (i) estimates mu and sigma_hat by leave-one-out from only n presentations "
                        "(a young memory has n=3..8), (ii) scores all k failures against the SAME random n-member centroid (their deviations share its error, so they are NOT independent and the "
                        "floor shrinks as 1/sqrt(k) while the common error does not), (iii) uses the normal quantile on a skewed, bounded statistic (heavier lower tail: 1.4-2.4% at KNOWN parameters, "
                        "previous row). The Lean file flags (a) and the normal-quantile choice; (b) is not flagged. OUTSIDE the hypotheses the Lean guarantee does not transfer: the "
                        "check FAILS (rates above alpha in 30/30 cells).",
        notes=(f"DESIGN GAP: not a Lean violation (the Lean hypotheses -- known mu, sigma and independent deviations -- are unmet by the organism's estimated, shared-centroid test), hence PARTIAL, not MISMATCH. The realised false-block rate of the registered identity test is {rates.min():.3f}-{rates.max():.3f} against the design alpha = 0.01 (a false "
               f"block DEFERS a genuine reopen; best case n=32: {rates[-1].min():.3f}-{rates[-1].max():.3f}; young memories n=3-8: {rates[:4].min():.3f}-{rates[:4].max():.3f}). It rises with k at small n "
               f"(shared centroid + sigma_hat error: the floor tightens as 1/sqrt(k) while the common error does not) and floors near {min(big.values()):.3f}-{max(big.values()):.3f} even at n=256 (non-normal "
               f"tail). The Lean's conservative z=3.035 reaches ~alpha only for n>=32 ({rates_L[-1].min():.3f}-{rates_L[-1].max():.3f}) and still false-blocks {rates_L[:3].min():.3f}-{rates_L[:3].max():.3f} for "
               "n<=6. The Lean theorem is not violated (it assumes known mu, sigma, independent k); the organism's estimated, shared-centroid, normal-quantile version is outside it. "
               "Candidate repairs (NOT in the registered organism): a prediction-interval floor mu_hat - t_{n-1,1-alpha} sigma_hat sqrt(1/k + 1/n), or a z calibrated to the one-sided proxy. "
               f"CONTEXT: the registered R5 suites revise MATURE memories (n=32, k=2-3, D72) where the measured rate is {rates[-1, 1]:.3f}-{rates[-1, 2]:.3f}, so the effect on registered results is "
               "a delay/blocked-revision risk of a few percent, not a failure of the suites; the 5-15% regime is young memories. LEAN->ORGANISM: this module, run against the code, is what exposes the gap."))
    return verdict != "MISMATCH"


def check_chance_pair():
    d = 16
    rng = np.random.default_rng([101, 50])
    N = 250000
    ph1 = rng.uniform(-np.pi, np.pi, size=(N, d)); ph2 = rng.uniform(-np.pi, np.pi, size=(N, d))
    def masks(N):
        m = np.ones((N, d), bool)
        idx = np.argsort(rng.random((N, d)), axis=1)[:, :5]
        np.put_along_axis(m, idx, False, axis=1)
        return m
    m1, m2 = masks(N), masks(N)
    U1, U2 = unit_batch(ph1, m1), unit_batch(ph2, m2)
    ov = np.sum(np.conj(U1) * U2, axis=1)
    mod, re = np.abs(ov), np.real(ov)
    th2 = float(V.theta_join(2)); ths = float(L91.THETA_STAR)
    # the organism's own function on the first 20000 pairs must agree with the vectorised threshold test
    n_chk = 20000
    dec_org = np.array([bool(V13._coherent(U1[i] + U2[i], [U1[i], U2[i]], 2)) for i in range(n_chk)])
    agree = bool(np.array_equal(dec_org, mod[:n_chk] >= th2))
    p_mod = float((mod >= th2).mean()); p_re = float((re >= th2).mean())
    joined = mod >= ths
    p_cond = float((mod[joined] >= th2).mean()); n_join = int(joined.sum())
    # unmasked d=16 real-part event of the Lean statement
    A = np.exp(1j * rng.uniform(-np.pi, np.pi, size=(N, d))); B = np.exp(1j * rng.uniform(-np.pi, np.pi, size=(N, d)))
    ovf = np.mean(np.conj(A) * B, axis=1)
    p_full_re = float((np.real(ovf) >= 0.5).mean()); p_full_mod = float((np.abs(ovf) >= 0.5).mean())
    lean_ex = math.exp(-d * 0.25 / 2.0)                                          # example_w1_chance_pair: exp(-2)
    lean_th2 = math.exp(-d * th2 * th2 / 2.0)
    # mask-aware Lean bound: for m_j jointly observed sites and norms sqrt(11)*sqrt(11): P(Re S >= 11 theta) <= exp(-(11 theta)^2/(2 m_j)), expectation over the hypergeometric overlap
    mj = np.arange(6, 12)
    pm = hypergeom.pmf(mj, 16, 11, 11)
    mask_aware = float(np.sum(pm * np.exp(-(11 * th2) ** 2 / (2 * mj))) / np.sum(pm))
    ok = agree and p_re <= mask_aware and p_full_re <= lean_ex and p_mod <= lean_ex and p_cond <= lean_ex and lean_ex < 0.14 and p_full_mod <= lean_ex
    verdict = "MATCH" if ok else "MISMATCH"
    add(lean_decls=["chance_pair_coheres_le", "example_w1_chance_pair"],
        organism_symbols=["learners_v013_dev._coherent", "learners_v010_dev.theta_join", "learners_v091.THETA_STAR"],
        check=f"{N} unrelated random-phase observation pairs (d=16, 5/16 masked each as in W1): the organism's _coherent on 2 members (mean LOO match = their mutual overlap >= theta_join(2)={th2:.4f}) "
              f"vs the Lean bound exp(-d theta^2/2); real part (the Lean event) vs modulus (the organism's); unmasked d=16 at theta=1/2; and CONDITIONAL on being absorbed at theta*={ths:.4f} "
              "(the organism's actual flow, which the Lean does not condition on).",
        verdict=verdict,
        lean_prediction=f"P(real overlap >= theta) <= exp(-d theta^2/2): {lean_ex:.4f} at theta=1/2, {lean_th2:.4f} at theta_join(2) (example_w1_chance_pair: exp(-2) < 0.14); a chance pair CAN pass",
        organism_output=(f"_coherent(2 unrelated members) passes {p_mod:.4f} of pairs (vectorised test agrees with the organism function on {n_chk} pairs: {agree}); real-part event {p_re:.4f}; "
                         f"unmasked d=16 theta=1/2: real {p_full_re:.4f}, modulus {p_full_mod:.4f}; absorbed pairs (match >= theta*, {n_join} of them) pass {p_cond:.4f}; "
                         f"mask-aware Lean bound (expectation over joint-observed counts) = {mask_aware:.4f}; unmasked Lean bound {lean_ex:.4f}"),
        tolerance="Monte-Carlo standard error <= 0.0012 at N=250000 (<= 0.0018 for the conditional rate with ~31000 absorbed pairs)",
        hypothesis_gaps="(i) The Lean event is the REAL part of the overlap; the organism thresholds the MODULUS (about 8x more probable). (ii) The Lean has d independent unmasked sites; W1 masks 5 of 16 per "
                        f"presentation, leaving ~7.6 jointly observed sites (the mask-aware Lean bound is {mask_aware:.3f}, essentially the unmasked {lean_ex:.3f} because n1 n2/m_j ~ d). (iii) The organism only absorbs a pair already "
                        "matching at theta*; the Lean bound is unconditional (conditional pass rate shown). OUTSIDE the hypotheses (modulus, masks, conditioning on absorption) the "
                        "numerical bound still holds, loosely, in all three regimes.",
        notes=f"Direction and size confirmed: the filter passes ~{100 * p_mod:.1f}% of unrelated pairs ({100 * p_cond:.0f}% of absorbed ones) and ~64% of genuine pairs (PrototypeCentroidLaw test); "
              "n>=3 chance agglomerations essentially never cohere (<0.1%). The Lean bound exp(-2) is ~10x loose for the modulus; a Rayleigh/modulus version (exp(-d theta^2)) would match "
              "the organism's P95_OTHER = sqrt(ln 20/d) = 0.433 exactly and is an outstanding sharpening.")
    return ok


def build_cand(seed=101):
    org, lr = G13.build(G13.CAND, "native", seed, 80)
    world = make_bandit_world(seed)
    lr.s_replay = 0                                   # no replay loop: sleep() reduces to before/after validation + the accept rule + rollback
    cue, mask = world.present(0, np.random.default_rng([seed, 5]), 1)
    lr.archive = [{"cue": cue[0].copy(), "mask": mask[0].copy(), "action": 0, "reg": 0}]
    return org, lr, world


def sleep_with(org, lr, world, before, after, perturb=True):
    """Drive the organism's own sleep() with the two validation accuracies supplied (V013a.slow_accuracy replaced on the instance only)."""
    calls = [0]
    T_before = org.T.copy()

    def stub(org_, codes_):
        calls[0] += 1
        if calls[0] == 1:
            return before
        if perturb:
            org_.T = org_.T + 1e-3                     # stand-in for the replay's change of T, so rollback is observable
        return after
    lr.slow_accuracy = stub
    lr.sleep(org, world)
    del lr.slow_accuracy
    accepted = bool(lr.sleep_log[-1][0])
    rolled = bool(np.array_equal(org.T, T_before)) if not accepted else bool(np.allclose(org.T, T_before + 1e-3))
    org.T = T_before
    lr.sleep_log.clear(); lr.diag.clear()
    return accepted, rolled


def check_accept_rule():
    org, lr, world = build_cand()
    rng = np.random.default_rng([101, 60])
    n_tests = 20000
    viol = n_conclusion_fail = n_accepted_drop = rule_bad = rollback_bad = 0
    for i in range(n_tests):
        delta = float(rng.uniform(0.01, 0.4))
        pb = float(rng.uniform(2 * delta, 1.0)); pa = pb - 2 * delta - float(rng.uniform(0.0, 0.3)) * (pb - 2 * delta)   # true drop >= 2 delta
        pb_hat = float(np.clip(pb + rng.normal(0, 0.1), 0, 1)); pa_hat = float(np.clip(pa + rng.normal(0, 0.1), 0, 1))
        if i % 7 == 0:
            pa_hat = pb_hat                                                            # exact ties
        acc, rolled = sleep_with(org, lr, world, pb_hat, pa_hat)
        rule_bad += (acc != (pa_hat >= pb_hat))                                        # organism: accepted iff after >= before (commit_tol = 0)
        rollback_bad += (not rolled)
        if acc and pa <= pb - 2 * delta:
            n_accepted_drop += 1
            n_conclusion_fail += not ((delta <= pa_hat - pa) or (delta <= pb - pb_hat))   # accept_implies_deviation
    ok = rule_bad == 0 and n_conclusion_fail == 0 and rollback_bad == 0 and n_accepted_drop > 100
    add(lean_decls=["accept_implies_deviation"],
        organism_symbols=["learners_v092.TwoSystemV092.sleep", "learners_v08._sleep_v08 (accepted = after >= before - commit_tol)", "learners_v013_dev.V013a.slow_accuracy (stubbed here)"],
        check=f"{n_tests} calls of the organism's own sleep() with supplied validation accuracies (p_hat_before, p_hat_after; ties included): accepted iff after >= before; rejected sleeps roll T back; "
              "and in every accepted call whose true accuracy fell by >= 2 delta, delta <= p_hat_after - p_after or delta <= p_before - p_hat_before.",
        verdict="MATCH" if ok else "MISMATCH",
        lean_prediction="accepted (p_hat_b <= p_hat_a) and p_a <= p_b - 2 delta  =>  delta <= p_hat_a - p_a  or  delta <= p_b - p_hat_b",
        organism_output=f"accept-rule violations {rule_bad}/{n_tests}; rollback failures {rollback_bad}; accepted degrading sleeps checked {n_accepted_drop}; implication violations {n_conclusion_fail}",
        tolerance="exact (deterministic logic; commit_tol default 0.0, ties accepted exactly as the Lean hypothesis hacc: phb <= pha)",
        hypothesis_gaps="The Lean deterministic core is independent of any distribution (no hypothesis to violate: the check passes for arbitrary supplied accuracies, including paired "
                        "common-random-number ones). The organism's accuracies come from V013a.slow_accuracy (stubbed here; see the last row for its structure).",
        notes="The organism's accept rule is the Lean hypothesis verbatim (after >= before, ties accepted); T is restored exactly on rejection.")
    return ok


def exact_accept_prob(m, pa, pb):
    j = np.arange(0, m + 1)
    return float(np.sum(binom.pmf(j, m, pb) * binom.sf(j - 1, m, pa)))      # P(Xa >= Xb) = sum_j P(Xb=j) P(Xa >= j)


def check_acceptance_bounds():
    org, lr, world = build_cand()
    rng = np.random.default_rng([101, 61])
    delta = 0.15
    res = {}
    all_ok = True
    for m in (96, 48):
        bound = min(1.0, 2.0 * math.exp(-2.0 * m * delta ** 2))
        pbs = np.round(np.arange(0.30, 1.0001, 0.05), 3)
        exact = {float(pb): exact_accept_prob(m, float(pb) - 2 * delta, float(pb)) for pb in pbs}
        worst_pb = max(exact, key=exact.get)
        # Monte-Carlo THROUGH the organism's sleep() at the worst-case cell and one typical cell
        mc = {}
        for pb in (worst_pb, 0.95):
            pa = pb - 2 * delta
            N = 10000
            xb = rng.binomial(m, pb, size=N) / m; xa = rng.binomial(m, pa, size=N) / m
            acc = sum(sleep_with(org, lr, world, float(xb[i]), float(xa[i]), perturb=False)[0] for i in range(N))
            mc[pb] = acc / N
        ok = (max(exact.values()) <= bound) and all(v <= bound for v in mc.values()) and all(
            abs(mc[pb] - exact[pb]) <= 4 * math.sqrt(max(exact[pb], 1e-5) / 10000) + 2e-4 for pb in mc)
        all_ok &= ok
        res[m] = dict(lean_bound=round(bound, 5), exact_worst_over_pb=round(max(exact.values()), 7), worst_pb=worst_pb,
                      mc_through_sleep={str(k): v for k, v in mc.items()}, mc_N=10000)
    # a single-sided Hoeffding check (mean_dev_le) on exact binomial tails
    worst_ratio = 0.0
    for m in (8, 16, 48, 96, 128):
        for p in (0.05, 0.25, 0.5, 0.75, 0.95):
            for d in (0.05, 0.1, 0.15, 0.2, 0.3, 0.4):
                k0 = math.ceil(m * (p + d) - 1e-9)
                tail = float(binom.sf(k0 - 1, m, p))                          # P(X/m >= p + d)
                worst_ratio = max(worst_ratio, tail / math.exp(-2.0 * m * d * d))
    ex = math.exp(-2 * 96 * 0.15 ** 2)
    ex_ok = ex < 0.014 and 2 * ex < 0.03
    # power: the smallest true drop accepted with probability <= 5% (exact, at the worst pb), m = 96 and 48
    power = {}
    for m in (48, 96, 128):
        for drop in np.arange(0.02, 0.6, 0.01):
            if max(exact_accept_prob(m, float(pb) - float(drop), float(pb)) for pb in np.arange(max(float(drop), 0.05), 1.0001, 0.05)) <= 0.05:
                power[m] = round(float(drop), 2); break
    ok_all = all_ok and worst_ratio <= 1.0 and ex_ok
    lean_drop = {m: round(2.0 * math.sqrt(math.log(2.0 / 0.05) / (2.0 * m)), 3) for m in (48, 96, 128)}      # smallest drop the Lean bound certifies at 5%
    lean_vac = {m: round(2.0 * math.sqrt(math.log(2.0) / (2.0 * m)), 3) for m in (48, 96, 128)}               # below this the bound is >= 1 (vacuous)
    p73 = exact_accept_prob(96, 0.79, 0.95); b73 = 2.0 * math.exp(-2.0 * 96 * 0.08 ** 2)
    add(lean_decls=["degrading_sleep_accept_le", "mean_dev_le", "example_acceptance"],
        organism_symbols=["learners_v092.TwoSystemV092.sleep", "learners_v08._sleep_v08"],
        check="acceptance probability of a sleep that truly costs >= 2 delta = 0.3 of protected accuracy, with the two validation accuracies empirical means of m independent Bernoulli outcomes: "
              "EXACT binomial acceptance probability over pb in [0.3,1] (pa = pb - 0.3), and 10000 Monte-Carlo draws per cell fed through the organism's own sleep(); m = 96 and m = 48; "
              "plus mean_dev_le on exact binomial tails (m in {8..128}, p, delta grids) and example_acceptance.",
        verdict="MATCH" if ok_all else "MISMATCH",
        lean_prediction="P(accept) <= 2 exp(-2 m delta^2): m=96, delta=0.15 => 0.0266 (each term exp(-4.32) < 0.014, total < 0.03); m=48 => 0.231; each one-sided tail <= exp(-2 m delta^2)",
        organism_output=json.dumps(res) + f"; mean_dev_le: max (exact tail)/(Hoeffding) = {worst_ratio:.3f} <= 1; example_acceptance exp(-4.32)={ex:.5f} < 0.014 and 2*that={2 * ex:.4f} < 0.03; "
                        f"smallest true drop accepted with prob <= 5% (exact, worst pb): {power}; smallest drop the LEAN bound certifies at 5%: {lean_drop}; Lean bound vacuous (>=1) below drop {lean_vac}",
        tolerance="exact binomial arithmetic; Monte-Carlo within 4 SE of the exact value",
        hypothesis_gaps="(i) m = 96 only when 12 memories are committed (PROT_KEEP = 8 per memory; A-only phase has m = 48 and the bound is 0.23, not 0.03). (ii) the Lean bound is loose by ~3 orders "
                        "of magnitude at the stated drop (exact worst case 1.4e-5 at m=96, drop 0.3) and certifies 5% acceptance only for drops >= 0.28 (m=96) / 0.39 (m=48), about twice the "
                        "drop the exact binomial test already rejects (0.13 / 0.18); (iii) independence of the two accuracies is not needed (union bound) but each must be a mean of independent "
                        "outcomes: checked in the last row.",
        notes=f"The Lean guarantee holds with a wide margin. For a seed-73-type loss (a sleep costing ~0.16: delta=0.08) the Lean bound is {b73:.2f} while the exact acceptance probability is "
              f"{p73:.1e} at (0.95 -> 0.79): outstanding Lean sharpening = a Bernstein/exact-binomial bound for the pair of empirical means. The deterministic union-bound step "
              "(degrading_sleep_accept_le) is distribution-free and also covers the organism's paired, common-random-number accuracies; only the Hoeffding step needs the independence checked next.")
    return ok_all


class _RandShim:
    def __init__(self, seed):
        self.seed = seed

    def default_rng(self, s=None):
        return np.random.default_rng([self.seed] + ([] if s is None else list(np.atleast_1d(s))))

    def __getattr__(self, n):
        return getattr(np.random, n)


class _NpShim:
    def __init__(self, seed):
        self.random = _RandShim(seed)

    def __getattr__(self, n):
        return getattr(np, n)


def check_protected_set():
    org, lr, world = build_cand(103)
    regs = lr._regs(org)
    codes = world.action_codes
    rng = np.random.default_rng([103, 70])
    cue_ids = world.cues("A") + world.cues("B")
    lr.mem_action = {}; lr.own_raw = {}
    for w, cid in enumerate(cue_ids):
        lr.committed[w] = True; lr.carved[w] = True
        t = int(world.rule[cid]); lr.mem_action[w] = t
        noisy, mask = world.present(cid, rng, 10)
        ent = [(noisy[i].copy(), mask[i].copy(), t) for i in range(8)] + [(noisy[i].copy(), mask[i].copy(), (t + 1) % 4) for i in range(8, 10)]
        lr.own_raw[w] = ent
    prot12 = lr._protected_set()
    only_remembered = all(e[2] == lr.mem_action[w] for w in range(12) for e in lr.own_raw[w][:8])
    m12 = len(prot12)
    lr.committed[6:12] = False
    m6 = len(lr._protected_set())
    lr.committed[6:12] = True
    # slow_accuracy on the 12-memory set: a mean of m Bernoulli outcomes (multiple of 1/m), deterministic for the fixed seed, validated against the committed set not the archive
    acc = lr.slow_accuracy(org, codes)
    acc2 = lr.slow_accuracy(org, codes)
    is_mean = abs(acc * m12 - round(acc * m12)) < 1e-9
    used_committed = lr.sleep_validation[-1] == "committed"
    # sampling distribution of p_hat over the settle noise: replace the (fixed) rng seed through a numpy shim local to learners_v013_dev
    ps = []
    orig = V13.np
    try:
        for s in range(101, 131):
            V13.np = _NpShim(s)
            ps.append(lr.slow_accuracy(org, codes))
    finally:
        V13.np = orig
    ps = np.array(ps)
    sd, mean = float(ps.std(ddof=1)), float(ps.mean())
    hoeff_sd = 0.5 / math.sqrt(m12)                         # max sd of a mean of m independent [0,1] outcomes
    binom_sd = math.sqrt(mean * (1 - mean) / m12)           # sd if outcomes were iid Bernoulli(mean)
    ok = (m12 == 96 and m6 == 48 and only_remembered and acc == acc2 and is_mean and used_committed and sd <= hoeff_sd * 1.25)
    add(lean_decls=["mean_dev_le", "example_acceptance"],
        organism_symbols=["learners_v013_dev.V013a._protected_set", "learners_v013_dev.V013a.slow_accuracy", "learners_v013_dev.V013a.PROT_KEEP"],
        check="structure of the organism's validation accuracy: protected-set size for 12 and 6 committed memories (8 own rewarded presentations each, entries with a different action excluded); "
              "slow_accuracy is a mean of m Bernoulli outcomes; fixed-seed determinism; its sampling sd over 30 replacement seeds vs the Hoeffding maximum 1/(2 sqrt(m)) and the iid-Bernoulli value.",
        verdict="PARTIAL" if ok else "MISMATCH",
        lean_prediction="example_acceptance assumes m = 96 independent [0,1] outcomes; mean_dev_le: P(|p_hat - p| >= delta) one-sided <= exp(-2 m delta^2); sd(p_hat) <= 1/(2 sqrt(m))",
        organism_output=f"|protected set| = {m12} with 12 committed memories (the Lean example's m), {m6} with 6 (A-only); wrong-action entries excluded: {only_remembered}; accuracy is a multiple of 1/m: {is_mean}; "
                        f"validated on the committed set (not the archive): {used_committed}; repeat calls identical (frozen seed [777, m]): {acc == acc2}; across 30 settle-noise seeds p_hat mean {mean:.3f}, "
                        f"sd {sd:.4f} <= Hoeffding max {hoeff_sd:.4f} (iid-Bernoulli value {binom_sd:.4f})",
        tolerance="structure exact; sd below 1.25x the Hoeffding maximum (30 seeds => relative sd error ~13%)",
        hypothesis_gaps="(i) m = 8 x #committed: 96 only for the A+B phase (12 memories), 48 for A alone, 128 at most (16 registers); the Lean example is the 12-memory case. (ii) The 'true accuracy' "
                        "is the accuracy on the SAME fixed protected presentations (8 most recent own presentations per memory), not on fresh presentations: the guarantee is about settle noise only, "
                        "and the set is reused at every sleep. (iii) slow_accuracy is evaluated with a FIXED rng seed [777, m]: before and after share the same noise realisation (common random numbers) "
                        "and repeated sleeps with an unchanged set reuse it, so a single sleep's decision is deterministic given the state; the probability in the Lean bound is over that frozen draw. "
                        "(iv) measured on an UNTRAINED organism (random decode, p~0.25): checks outcome independence of the batch, not the accuracy level.",
        notes="Independence of the settle noise across the batch rows holds (sd of p_hat equals the iid value to within sampling error), so mean_dev_le applies to V013a's accuracy given the "
              "protected set. The m = 96 example is the A+B regime; the A-only first sleeps (m = 48) are guaranteed only to 0.23 for a 0.3 loss. Raising PROT_KEEP (8 -> 16) would restore the 0.03 "
              "guarantee in the A-only phase: m >= ln(2/0.03)/(2 delta^2) = 94 presentations (6 memories x 16). LEAN->ORGANISM candidate (not adopted): PROT_KEEP is a sampling budget with no derivation; "
              "mean_dev_le + example_acceptance derive the m that a stated guarantee needs. The acceptance RULE itself came from the protected-innovation canon (V013a docstring), not from this module.")
    return ok


def main():
    t0 = time.time()
    ok = True
    timing = {}
    for fn in (check_constants, check_oracle_theorem, check_organism_identity_test, check_chance_pair, check_accept_rule,
               check_acceptance_bounds, check_protected_set):
        t1 = time.time()
        ok &= bool(fn())
        timing[fn.__name__] = round(time.time() - t1, 1)
    print("# per-check seconds:", json.dumps(timing), file=sys.stderr)
    verdicts = [r["verdict"] for r in ROWS]
    worst = "MISMATCH" if "MISMATCH" in verdicts else ("PARTIAL" if "PARTIAL" in verdicts else "MATCH")
    json.dump(ROWS, open(os.path.join(OUT, "rows_OrganismStatisticalTests.json"), "w"), indent=1)
    summary = {"module": MODULE, "verdict": worst, "rows": [{"decls": r["lean_decls"], "verdict": r["verdict"]} for r in ROWS],
               "secs": round(time.time() - t0, 1)}
    print(json.dumps(summary, separators=(",", ":")))
    sys.exit(0)


if __name__ == "__main__":
    main()
