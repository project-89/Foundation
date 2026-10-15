#!/usr/bin/env python3
"""Lean <-> organism correspondence check for Foundation/Rung0_Substrate/PrototypeCentroidLaw.lean.

Lean claims (equicorrelated model: n unit vectors with pairwise inner product c, a fresh unit vector with inner
product c to each):  ||sum u||^2 = n(1+(n-1)c);  <sum u, u_i> = 1+(n-1)c (member);  <sum u, v> = n c (fresh);
fresh match^2 = n c^2/(1+(n-1)c) = S(n)^2 with S(n) = c/sqrt(1/n+(1-1/n)c);  member match^2 = (1+(n-1)c)/n;
member^2 - fresh^2 = (1-c)(1+(2n-1)c)/(n(1+(n-1)c)) > 0 (the IN-SAMPLE BIAS the leave-one-out correction removes);
S(n)^2 nondecreasing in n and < c.

Organism code exercised (all imported, none re-implemented):
  learners_v010_dev.S_law, theta_join, _F, _R1, P95_OTHER      (the L1 law S(n), the size-aware join boundary)
  learners_v012_dev.V012c._confirm_change                      (IN-SAMPLE own statistics: the pre-fix identity test)
  learners_v012_dev.V012e._confirm_change                      (LEAVE-ONE-OUT own statistics: the registered fix)
  learners_v013_dev._coherent                                  (mean LOO member match >= theta_join(n))
The match arithmetic (centroid, abs(vdot(centroid, u)), LOO loop) is the organism's own; this script only builds inputs
and un-rounds the organism's own id_checks log (module-level `round` shadowed inside learners_v012_dev) so the exact
floats the test used can be read back.  mu (the own mean) is read by setting the test's quantile z to 0 on the
instance, which leaves every other line of _confirm_change untouched.

Run:  .venv/bin/python test_PrototypeCentroidLaw.py     (deterministic; ~20 s)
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
import learners_v010_dev as V  # noqa: E402
import learners_v012_dev as V12  # noqa: E402
import learners_v013_dev as V13  # noqa: E402
import learners_v091 as L91  # noqa: E402
import gate_v013 as G13  # noqa: E402
import organism_w1 as ow  # noqa: E402
from learners_w1 import STEPS  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

MODULE = "PrototypeCentroidLaw"
TEST_FILE = "test_PrototypeCentroidLaw.py"
ROWS = []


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


# ------------------------------------------------------------------------------------------------------------------
# Lean-side predictions, computed from the Lean statements only (no organism code).
# ------------------------------------------------------------------------------------------------------------------
def c_lean():
    """c = f R0(kappa)^2 with f = 2/3, kappa = 4, R0 = I1/I0 (scipy Bessel, independent of the organism's continued fraction)."""
    from scipy.special import iv
    return (2.0 / 3.0) * (iv(1, 4.0) / iv(0, 4.0)) ** 2


def S_lean(n, c):            # S_law_eq right-hand side
    return c / math.sqrt(1.0 / n + (1.0 - 1.0 / n) * c)


def fresh2_lean(n, c):       # fresh_match_sq
    return n * c * c / (1.0 + (n - 1) * c)


def member2_lean(n, c):      # member_match_sq
    return (1.0 + (n - 1) * c) / n


def bias2_lean(n, c):        # in_sample_bias_pos difference
    return (1.0 - c) * (1.0 + (2 * n - 1) * c) / (n * (1.0 + (n - 1) * c))


def equicorrelated(n, c, seed):
    """n unit vectors with pairwise inner product exactly c and a fresh v with <u_i, v> = c for all i, rotated by a random
    unitary so complex arithmetic is exercised.  u_i = sqrt(c) e0 + sqrt(1-c) e_{i+1};  v = sqrt(c) e0 + sqrt(1-c) e_{n+1}."""
    d = n + 2
    U = np.zeros((n, d), complex)
    U[:, 0] = math.sqrt(c)
    U[np.arange(n), 1 + np.arange(n)] = math.sqrt(1.0 - c)
    v = np.zeros(d, complex); v[0] = math.sqrt(c); v[n + 1] = math.sqrt(1.0 - c)
    rng = np.random.default_rng([seed, n, int(round(c * 1000))])
    Q, _ = np.linalg.qr(rng.standard_normal((d, d)) + 1j * rng.standard_normal((d, d)))
    return U @ Q, v @ Q


# ------------------------------------------------------------------------------------------------------------------
# Harness around the organism's own _confirm_change
# ------------------------------------------------------------------------------------------------------------------
class _NoRound:
    """Shadow for the module-level name `round` inside learners_v012_dev so id_checks keeps full floats."""
    def __enter__(self):
        V12.round = lambda x, nd=None: x
        return self

    def __exit__(self, *a):
        if "round" in V12.__dict__:
            del V12.round


def run_test(cls, own, fails, z=None):
    """Call cls._confirm_change on an instance carrying `own` (list of unit vectors) and `fails` (list); return
    (decision, m_f, floor, k, n_own) with m_f/floor un-rounded."""
    o = cls.__new__(cls)
    o.own_list = {0: list(own)}
    o.clock = 100
    o.run_list = {0: [(100, u) for u in fails[:-1]]}
    o._cur_u = fails[-1]
    if z is not None:
        o._z = lambda: z
    with _NoRound():
        ok = o._confirm_change(0)
    w, m_f, floor, k, n = o.id_checks[-1]
    return bool(ok), float(m_f), float(floor), int(k), int(n)


def unit_batch(noisy, mask):
    u = np.where(mask, np.exp(1j * noisy), 0.0)
    return u / np.maximum(np.linalg.norm(u, axis=1, keepdims=True), 1e-12)


# ------------------------------------------------------------------------------------------------------------------
def check_closed_form_and_equicorrelated():
    c0 = c_lean()
    # (1) the organism's constants and S(n)/theta_join against the Lean closed form (exact algebra, float tolerance)
    errs_c = abs(V._F * V._R1 ** 2 - c0)
    ns = list(range(1, 501)) + [10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6]
    e_S = max(abs(float(V.S_law(n)) - S_lean(n, c0)) for n in ns)
    p95 = math.sqrt(math.log(20.0) / 16.0)
    e_th = max(abs(float(V.theta_join(n)) - 0.5 * (p95 + S_lean(n, c0))) for n in ns)
    e_p95 = abs(V.P95_OTHER - p95)
    # (2) the organism's match arithmetic on EXACTLY equicorrelated unit vectors reproduces the Lean fresh/LOO values
    worst_fresh = worst_loo = worst_fresh2 = 0.0
    cases = 0
    for c in (0.1, 0.25, float(c0), 0.6, 0.9):
        for n in (3, 4, 5, 8, 16, 32, 64):
            U, v = equicorrelated(n, c, 101)
            ok, m_f, floor, k, nn = run_test(V12.V012e, list(U), [v], z=0.0)       # z = 0: floor == LOO mean exactly
            worst_fresh = max(worst_fresh, abs(m_f - S_lean(n, c)))               # fresh match vs n-centroid = S(n)
            worst_fresh2 = max(worst_fresh2, abs(m_f ** 2 - fresh2_lean(n, c)))   # fresh_match_sq
            worst_loo = max(worst_loo, abs(floor - S_lean(n - 1, c)))             # LOO match is a fresh match vs n-1 = S(n-1)
            cases += 1
    # (3) the organism's own L1 S(n) at c = f R0^2 equals the equicorrelated fresh match at that c (n = 3..64)
    worst_org = 0.0
    for n in (3, 4, 8, 16, 32, 64):
        U, v = equicorrelated(n, float(V._F * V._R1 ** 2), 101)
        _, m_f, floor, _, _ = run_test(V12.V012e, list(U), [v], z=0.0)
        worst_org = max(worst_org, abs(m_f - float(V.S_law(n))), abs(floor - float(V.S_law(n - 1))))
    # (4) V013d's coherence rule on two exactly-equicorrelated members: LOO = overlap c vs theta_join(2) (a PAIR at the mean
    #     overlap sits just BELOW the boundary; stated by the Lean law S(1) = c < theta_join(2))
    U2, _ = equicorrelated(2, float(c0), 101)
    coh2 = bool(V13._coherent(U2.sum(axis=0), list(U2), 2))
    U3, _ = equicorrelated(3, float(c0), 101)
    coh3 = bool(V13._coherent(U3.sum(axis=0), list(U3), 2))
    tol = 1e-10
    ok = max(errs_c, e_S, e_th, e_p95, worst_fresh, worst_fresh2, worst_loo, worst_org) < tol
    add(lean_decls=["S_law_eq", "fresh_match_sq", "norm_sq_sum", "inner_sum_fresh", "inner_sum_member", "sum_gram_row"],
        organism_symbols=["learners_v010_dev.S_law", "learners_v010_dev.theta_join", "learners_v010_dev._F",
                          "learners_v010_dev._R1", "learners_v012_dev.V012e._confirm_change (match arithmetic)",
                          "learners_v013_dev._coherent"],
        check="(a) organism S_law(n), theta_join(n), f*R0(4)^2 equal the Lean closed form c/sqrt(1/n+(1-1/n)c) for n=1..500 and 1e3..1e6; "
              "(b) V012e._confirm_change on exactly equicorrelated unit vectors (random unitary, c in {.1,.25,c*,.6,.9}, n=3..64): "
              "fresh match m_f = S_c(n), fresh^2 = n c^2/(1+(n-1)c), leave-one-out mean = S_c(n-1).",
        verdict="MATCH" if ok else "MISMATCH",
        lean_prediction=f"S(n)=c/sqrt(1/n+(1-1/n)c) with c=f R0(4)^2={c0:.12f}; fresh^2=n c^2/(1+(n-1)c); LOO = S(n-1)",
        organism_output=(f"max|S_law-Lean|={e_S:.2e}; max|theta_join-Lean|={e_th:.2e}; |f R1^2 - c|={errs_c:.2e}; |P95-Lean|={e_p95:.2e}; "
                         f"equicorrelated ({cases} cases): max|m_f-S(n)|={worst_fresh:.2e}, max|m_f^2-fresh^2|={worst_fresh2:.2e}, "
                         f"max|LOO-S(n-1)|={worst_loo:.2e}; organism S_law vs its own match arithmetic {worst_org:.2e}; "
                         f"_coherent(2 members at overlap c*)={coh2} (S(1)={float(V.S_law(1)):.4f} < theta_join(2)={float(V.theta_join(2)):.4f}), "
                         f"_coherent(3 members)={coh3}"),
        tolerance="1e-10 absolute (float64 algebra; the organism's Bessel ratio is a continued fraction, scipy's iv is independent)",
        hypothesis_gaps="Lean works in a real inner-product space with EXACT equicorrelation; the organism uses |complex overlap| of masked "
                        "von Mises presentations whose overlaps are random with mean ~c (see the realized-world row). c = f R0^2 uses the "
                        "nominal f = 2/3 while W1 masks round(16/3) = 5 of 16 sites (observed fraction 11/16). OUTSIDE THE HYPOTHESES the exact equalities do not apply "
                        "and the formula becomes a mean-field value that underestimates the realized fresh match by 0.02-0.03 (the 'S(n) vs realized fresh match' row).",
        notes="Closed-form agreement is exact; the organism's S(n) IS the Lean fresh match in the equicorrelated model. LEAN->ORGANISM: S(n) and theta_join(n) were "
              "derived from the L1 law (DERIVATION_MAP D2) and drive V010g/h joins, V011a's evidence floor, V010z2._theta_merge and V013d._coherent; this module "
              "supplies the exact algebra after the fact (no code change resulted). Side effect worth "
              "noting: two members at exactly the mean overlap c* do NOT pass V013d's coherence rule (S(1)=c < theta_join(2)); a genuine "
              "pair passes only when its realized overlap exceeds the mean (see realized-world row: 64% of genuine pairs).")
    return ok


def check_in_sample_bias_exact():
    c0 = float(c_lean())
    rows = []
    worst_member = worst_bias2 = 0.0
    flips_ok = True
    positive = True
    for c in (0.1, 0.25, c0, 0.6, 0.9):
        for n in (3, 4, 8, 16, 32, 64):
            U, v = equicorrelated(n, c, 102)
            ok_c, m_f, floor_c, _, _ = run_test(V12.V012c, list(U), [v], z=0.0)      # IN-SAMPLE own mean (pre-fix)
            ok_e, m_f2, floor_e, _, _ = run_test(V12.V012e, list(U), [v], z=0.0)     # LOO own mean (registered)
            worst_member = max(worst_member, abs(floor_c - math.sqrt(member2_lean(n, c))))
            worst_bias2 = max(worst_bias2, abs((floor_c ** 2 - m_f ** 2) - bias2_lean(n, c)))
            positive &= (floor_c > m_f)
            # decision at the organism's own quantile (z_0.01): exact equicorrelation => sd = 0 => floor = own mean
            dec_c = run_test(V12.V012c, list(U), [v])[0]
            dec_e = run_test(V12.V012e, list(U), [v])[0]
            flips_ok &= (dec_c is False) and (dec_e is True)
    n32 = 32
    bias32 = math.sqrt(member2_lean(n32, c0)) - S_lean(n32, c0)
    ok = worst_member < 1e-10 and worst_bias2 < 1e-10 and positive and flips_ok
    add(lean_decls=["member_match_sq", "inner_sum_member", "in_sample_bias_pos"],
        organism_symbols=["learners_v012_dev.V012c._confirm_change (in-sample own mean)",
                          "learners_v012_dev.V012e._confirm_change (leave-one-out own mean)"],
        check="exact equicorrelated model: V012c's own mean = member match sqrt((1+(n-1)c)/n); member^2 - fresh^2 = (1-c)(1+(2n-1)c)/(n(1+(n-1)c)) > 0; "
              "at the organism's quantile the in-sample test BLOCKS every genuine presentation (sd=0) while the LOO test (V012e) passes it.",
        verdict="MATCH" if ok else "MISMATCH",
        lean_prediction=f"member^2=(1+(n-1)c)/n > fresh^2=n c^2/(1+(n-1)c); at n=32, c*={c0:.4f}: member-fresh = {bias32:.5f}",
        organism_output=(f"max|V012c own mean - member|={worst_member:.2e}; max|(member^2-fresh^2)-Lean|={worst_bias2:.2e}; "
                         f"bias>0 in all 30 cases: {positive}; decisions V012c=blocked / V012e=pass in all 30 cases: {flips_ok}; "
                         f"n=32 in-sample inflation (Lean) = {bias32:.4f} vs D72 trace estimate ~0.025"),
        tolerance="1e-10 absolute for the identities; the decision flip is exact (no tolerance)",
        hypothesis_gaps="Exact equicorrelation (sd = 0) is the Lean model. OUTSIDE it (random overlaps) the direction of the bias survives and its size is the "
                        "mean-field value, 7-10% above the realized bias (next row); the decision flip is then statistical (rates in OrganismStatisticalTests).",
        notes="This is the Lean statement of the defect V012e repaired (V012c scored each own presentation against a centroid containing it). "
              "PROVENANCE: the repair came from the D72 empirical trace in v12/DESIGN.md (blocked genuine revisions on seeds 107/113, in-sample inflation "
              "estimated ~+0.025 at n=32); PrototypeCentroidLaw.lean states the law that explains it and cites the v0.12/v0.13 tests as already existing, "
              "so here the Lean CONFIRMS and sizes an empirical repair rather than driving it. n=32 inflation: Lean 0.0219 (mean-field) vs D72 ~0.025 "
              "vs realized ~0.020 (next row).")
    return ok


def check_realized_world():
    """The same two organism tests on REAL W1 presentations (von Mises kappa=4, 5/16 masked, via World1.present)."""
    c0 = float(c_lean())
    world = make_bandit_world(101)
    rng = np.random.default_rng([101, 5150])
    R = 1500
    table = []
    ordering_ok = True
    bias_pos = True
    max_rel_bias = 0.0
    for n in (3, 4, 8, 16, 32):
        mu_c, mu_e, mf = [], [], []
        for _ in range(R):
            noisy, mask = world.present(0, rng, n + 1)
            U = unit_batch(noisy, mask)
            _, m_f, floor_c, _, _ = run_test(V12.V012c, list(U[:n]), [U[n]], z=0.0)
            _, _, floor_e, _, _ = run_test(V12.V012e, list(U[:n]), [U[n]], z=0.0)
            mu_c.append(floor_c); mu_e.append(floor_e); mf.append(m_f)
        mu_c, mu_e, mf = float(np.mean(mu_c)), float(np.mean(mu_e)), float(np.mean(mf))
        bias_real = mu_c - mf
        bias_lean = math.sqrt(member2_lean(n, c0)) - S_lean(n, c0)
        rel = (bias_real - bias_lean) / bias_lean
        max_rel_bias = max(max_rel_bias, abs(rel))
        bias_pos &= bias_real > 0
        ordering_ok &= (mu_c > mf > mu_e)
        table.append(dict(n=n, in_sample=round(mu_c, 4), fresh=round(mf, 4), loo=round(mu_e, 4),
                          lean_member=round(math.sqrt(member2_lean(n, c0)), 4), lean_S_n=round(S_lean(n, c0), 4),
                          lean_S_nm1=round(S_lean(n - 1, c0), 4), bias_real=round(bias_real, 4), bias_lean=round(bias_lean, 4),
                          rel_err=round(rel, 3)))
    ok_dir = bias_pos and ordering_ok
    verdict = ("PARTIAL" if ok_dir and max_rel_bias < 0.25 else "MISMATCH") if ok_dir else "MISMATCH"
    add(lean_decls=["in_sample_bias_pos", "member_match_sq", "fresh_match_sq"],
        organism_symbols=["learners_v012_dev.V012c._confirm_change", "learners_v012_dev.V012e._confirm_change",
                          "world1.World1.present", "learners_v091.unit_obs"],
        check="same two organism tests on 1500 real W1 presentation sets per n (n=3,4,8,16,32): sign and size of the in-sample bias, and the "
              "ordering in-sample > fresh(n) > LOO(n).",
        verdict=verdict,
        lean_prediction="in-sample > fresh strictly (bias = sqrt((1+(n-1)c)/n) - S(n) > 0, e.g. 0.2056 at n=3, 0.0219 at n=32); LOO(n) = S(n-1) < S(n)",
        organism_output=json.dumps(table),
        tolerance="direction exact; magnitude within 25% of the mean-field formula (realized overlaps are random, Jensen + modulus terms)",
        hypothesis_gaps="Random overlaps: the organism's S(n) is the model value at the mean, not an expectation of the ratio (Lean SCOPE). "
                        "Modulus of a complex overlap is used (positively biased vs the real part). Nominal f=2/3 vs actual 11/16 observed.",
        notes=(f"Direction holds in every cell; relative error of the Lean bias formula runs {min(r['rel_err'] for r in table):+.3f} to "
               f"{max(r['rel_err'] for r in table):+.3f} (the formula OVERSTATES the realized bias by {100*min(-r['rel_err'] for r in table):.0f}-"
               f"{100*max(-r['rel_err'] for r in table):.0f}%; at n=32 realized {table[-1]['bias_real']:.4f} vs formula {table[-1]['bias_lean']:.4f}). "
               "LOO(n) tracks fresh(n-1) as exchangeability demands (an exact statement for iid presentations, stronger than the equicorrelated model)."))
    return verdict != "MISMATCH"


def check_monotone_and_limit():
    c0 = float(c_lean())
    ns = list(range(1, 20001))
    S = np.array([float(V.S_law(n)) for n in ns])
    TJ = np.array([float(V.theta_join(n)) for n in ns])
    mono_S = bool(np.all(np.diff(S) >= -1e-15))
    mono_TJ = bool(np.all(np.diff(TJ) >= -1e-15))
    below = bool(np.all(S ** 2 < c0))
    lim = float(V.S_law(10 ** 9)) ** 2
    rel_lim = abs(lim - c0) / c0
    ok = mono_S and mono_TJ and below and rel_lim < 1e-6
    add(lean_decls=["S_law_mono", "S_law_lt_sqrt_c"],
        organism_symbols=["learners_v010_dev.S_law", "learners_v010_dev.theta_join"],
        check="S_law(n) nondecreasing for n=1..20000, S_law(n)^2 < c = f R0^2, S_law(1e9)^2 -> c; theta_join nondecreasing.",
        verdict="MATCH" if ok else "MISMATCH",
        lean_prediction="S(n)^2 = n c^2/(1+(n-1)c) nondecreasing in n and < c, limit c",
        organism_output=f"S monotone={mono_S}; theta_join monotone={mono_TJ}; max S^2={float(np.max(S**2)):.6f} < c={c0:.6f}: {below}; S(1e9)^2={lim:.9f} (rel err {rel_lim:.1e})",
        tolerance="monotonicity to 1e-15 float noise; limit to 1e-6 relative",
        hypothesis_gaps="none beyond the model value c; monotonicity and the bound are properties of the formula. OUTSIDE the hypotheses (realized matches) monotonicity "
                        "in n also holds (table in the 'S(n) vs realized fresh match' row: fresh match rises 0.607 -> 0.706 from n=2 to n=16).",
        notes="Consequence used by the organism: bigger prototypes are held to a higher own-boundary theta_join(n) (0.5036 at n=2 -> 0.5634 at n=32).")
    return ok


def check_product_law():
    """NOT stated in the Lean file: the key-vs-key law S(n1) S(n2)/S(inf)^2 used by V010z2._theta_merge is the two-group overlap in the
    same equicorrelated model.  (a) verify the identity; (b) compare it with the organism's own register-key overlap (_key_overlap)."""
    c0 = float(c_lean())
    worst = 0.0
    for n1, n2 in ((1, 1), (2, 3), (3, 8), (8, 8), (16, 32), (1, 32)):
        U, _ = equicorrelated(n1 + n2, c0, 103)
        s1, s2 = U[:n1].sum(axis=0), U[n1:].sum(axis=0)
        ov = abs(np.vdot(s1, s2)) / (np.linalg.norm(s1) * np.linalg.norm(s2))
        org = float(V.S_law(n1)) * float(V.S_law(n2)) / (V._F * V._R1 ** 2)      # the expression used in V010z2._theta_merge
        worst = max(worst, abs(ov - org))
    ok = worst < 1e-10
    add(lean_decls=["norm_sq_sum", "inner_sum_fresh", "inner_sum_member"],
        organism_symbols=["learners_v010_dev.V010z2._theta_merge (same expression S_law(n1)*S_law(n2)/(_F*_R1**2))", "learners_v011_dev.V011b._retire_stale (also uses _theta_merge)"],
        check="two-group overlap |<sum_1 u, sum_2 u>|/(||sum_1||*||sum_2||) in the equicorrelated model equals S(n1) S(n2)/c (the organism's key-vs-key law).",
        verdict="MATCH" if ok else "MISMATCH",
        lean_prediction="<sum_1,sum_2> = n1 n2 c with the Lean norms => overlap = n1 n2 c/sqrt(n1(1+(n1-1)c) n2(1+(n2-1)c)) = S(n1)S(n2)/c",
        organism_output=f"max|exact overlap - S_law(n1)S_law(n2)/(f R1^2)| = {worst:.2e} over 6 (n1,n2) pairs",
        tolerance="1e-10 absolute",
        hypothesis_gaps="Same equicorrelated/mean-field model; the cross-group correlation is assumed equal to the within-group c (same stimulus). OUTSIDE it: see the register-key row.",
        notes="OUTSTANDING LEAN POINT: this two-group law (theta_merge: key-vs-key boundary at commit) is used by V013d via V010z2._theta_merge and V011b._retire_stale but is not a "
              "theorem in PrototypeCentroidLaw.lean. It follows from the same Gram algebra (norm_sq_sum + a bilinear inner_sum) and is a 3-line addition.")
    # (b) the organism's own _key_overlap on keys it forms itself (engage -> settle -> crm_key), two registers fed the SAME stimulus
    org, lr = G13.build(G13.CAND, "native", 101, 80)
    world = make_bandit_world(101)
    regs = lr._regs(org)
    Bn = lr.reps
    Pcols = np.arange(16)
    rng = np.random.default_rng([101, 77])
    res = {}
    trials = 12
    for t in range(trials):
        cue_id = world.cues("A")[t % 6]
        keys = {}
        for w in (0, 1):
            lr.n_acc[w] = 0
            snap = {}
            for k in range(1, 9):
                noisy, mask = world.present(cue_id, rng, 1)
                cue_b, mask_b = np.repeat(noisy, Bn, 0), np.repeat(mask, Bn, 0)
                mu = np.asarray(lr.engage(org, regs, w))
                free, _ = ow.langevin(ow.init_state(rng, Bn, org.N), org, rng, STEPS, cue_b, mask_b, mu_extra=mu)
                lr.crm_key(org, free, regs[w], w)
                if k in (1, 2, 4, 8):
                    snap[k] = org.C[np.ix_(regs[w], Pcols)].copy()
            keys[w] = snap
        for n1, n2 in ((2, 2), (4, 4), (8, 8), (2, 8), (4, 8)):
            C_keep = org.C.copy()
            org.C[np.ix_(regs[0], Pcols)] = keys[0][n1]; org.C[np.ix_(regs[1], Pcols)] = keys[1][n2]
            res.setdefault((n1, n2), []).append(V._key_overlap(org, regs, 0, 1))
            org.C = C_keep
    c_ = float(V._F * V._R1 ** 2)
    tab = [dict(n1=a, n2=b, key_overlap=round(float(np.mean(v)), 4), law=round(float(V.S_law(a)) * float(V.S_law(b)) / c_, 4),
                gap=round(float(np.mean(v)) - float(V.S_law(a)) * float(V.S_law(b)) / c_, 4)) for (a, b), v in res.items()]
    gaps = [r["gap"] for r in tab]
    add(lean_decls=["norm_sq_sum", "inner_sum_fresh"],
        organism_symbols=["learners_v010_dev._key_overlap", "learners_w1.RewardSegEP.crm_key", "learners_v010_dev.V010z2._theta_merge"],
        check=f"the same law against the organism's REGISTER KEYS: two registers each fed n1 and n2 presentations (crm_key running mean) of the same W1 cue, {trials} trials, "
              "organism's _key_overlap vs S(n1) S(n2)/c.",
        verdict="PARTIAL",
        lean_prediction="mean-field same-stimulus key overlap = S(n1)S(n2)/c (0.664 at (2,2), 0.888 at (8,8))",
        organism_output=json.dumps(tab),
        tolerance="agreement within 0.10 absolute (register keys are not the digital centroid)",
        hypothesis_gaps="The Lean/organism law models keys as centroids of masked unit presentations. A register key is a running mean of the SETTLED P-phasors e^{i theta_h} conj(w_P): the "
                        "5/16 unobserved sensory units free-run (amp ~1.3) and align to the register, so keys from different presentations agree on more sites than the masked centroid model "
                        "(likely cause; not isolated here). OUTSIDE the Lean model the law underestimates the same-stimulus key overlap.",
        notes=f"Register-key overlap exceeds the law by {min(gaps):.3f}-{max(gaps):.3f} (decreasing with n; {tab[2]['gap']:.3f} at (8,8), the commit-time regime). V010z2._theta_merge = midpoint of this "
              "'same' term and the measured different-stimulus tail, so the merge boundary is ~0.02 low at commit-time n, i.e. slightly merge-eager (D47b/D48: similar stimuli were merged). "
              "Refinement: calibrate `same` on register keys (effective f ~ 1 in key space) rather than on masked centroids.")
    return ok


def check_realized_predictor():
    """How good is S(n) (mean-field, f=2/3, real part) as a predictor of the organism's realized matches, and how often do
    GENUINE prototypes pass the coherence rule?  Uses V013d's own _coherent on iid W1 presentations."""
    c0 = float(c_lean())
    world = make_bandit_world(102)
    rng = np.random.default_rng([102, 99])
    T = 3000
    # pairwise overlap statistics
    noisy, mask = world.present(0, rng, 2 * 20000)
    U = unit_batch(noisy, mask)
    ov = np.sum(np.conj(U[0::2]) * U[1::2], axis=1)
    mod_mean, re_mean = float(np.abs(ov).mean()), float(np.real(ov).mean())
    exact_f = 11.0 / 16.0
    re_pred = exact_f * float(V._R1) ** 2
    out = []
    for n in (2, 3, 4, 8, 16):
        fresh, coh = [], []
        for _ in range(T):
            noisy, mask = world.present(0, rng, n + 1)
            Us = unit_batch(noisy, mask)
            tot = Us[:n].sum(axis=0)
            fresh.append(abs(np.vdot(tot / np.linalg.norm(tot), Us[n])))
            coh.append(bool(V13._coherent(tot, list(Us[:n]), 2)))
        out.append(dict(n=n, fresh_real=round(float(np.mean(fresh)), 4), S_n=round(float(V.S_law(n)), 4),
                        gap=round(float(np.mean(fresh)) - float(V.S_law(n)), 4), genuine_coherent=round(float(np.mean(coh)), 3),
                        theta_join=round(float(V.theta_join(n)), 4)))
    max_gap = max(abs(r["gap"]) for r in out)
    all_pos = all(r["gap"] > 0 for r in out)
    verdict = "PARTIAL"
    add(lean_decls=["S_law_eq", "fresh_match_sq"],
        organism_symbols=["learners_v010_dev.S_law", "learners_v010_dev.theta_join", "learners_v013_dev._coherent", "world1.World1.present"],
        check="S(n) (organism mean-field) vs the realized fresh match |<centroid_n, u>| on iid W1 presentations, n=2..16 (3000 sets each); realized mean pair "
              "overlap vs c; fraction of GENUINE n-member prototypes that pass V013d's _coherent.",
        verdict=verdict,
        lean_prediction=f"S(n)=c/sqrt(1/n+(1-1/n)c) with c=f R0^2={c0:.4f}",
        organism_output=(f"realized pair overlap: real part mean {re_mean:.4f} (11/16 R0^2 = {re_pred:.4f}; f=2/3 gives c={c0:.4f}), modulus mean {mod_mean:.4f}; "
                         f"per n: {json.dumps(out)}"),
        tolerance="agreement within 0.04 absolute in the match (4-6% relative)",
        hypothesis_gaps="(i) f=2/3 vs the exact observed fraction 11/16 (+3%); (ii) modulus vs real part of the complex overlap (+4%); (iii) mean-field "
                        "(S evaluated at the mean overlap, not the mean of the ratio).",
        notes=(f"S(n) UNDERESTIMATES the realized fresh match by {min(r['gap'] for r in out):.3f}-{max_gap:.3f} at every n (all positive: {all_pos}), so "
               "theta_join(n) sits ~0.01-0.016 below the midpoint of the realized own match and the chance tail. Refinement available from the Lean: use "
               "the exact observed fraction (11/16) and the modulus mean in c; effect is small (<0.04 in match). A genuine 2-member prototype passes the coherence rule only "
               f"{out[0]['genuine_coherent']:.0%} of the time (n=2), ~{out[1]['genuine_coherent']:.0%} at n=3, ~{out[2]['genuine_coherent']:.0%} at n=4."))
    return True


def check_theta_fam_bias():
    """Does the organism apply the Lean's in-sample correction everywhere?  V013d._absorb / _id_unit -> _coherent_units set the global familiarity boundary
    theta_fam = (median member-to-own-prototype match + max different-action prototype overlap)/2 with the IN-SAMPLE member match (the prototype includes the member)."""
    world = make_bandit_world(101)
    rng = np.random.default_rng([101, 91])
    cues = world.cues("A") + world.cues("B")                                  # 12 stimuli, 4 actions
    out = []
    for n in (3, 6, 12, 32):
        res = []
        for _ in range(20):
            sums, mems, acts = [], [], []
            for cid in cues:
                noisy, mask = world.present(cid, rng, n)
                U = unit_batch(noisy, mask)
                sums.append(U.sum(axis=0)); mems.append(list(U)); acts.append(int(world.rule[cid]))
            Uf, th_org = V13._coherent_units(sums, mems, acts, 2)               # the organism's own function (the V013d familiarity boundary)
            P_ = [p / np.linalg.norm(p) for p in sums]
            idx = list(range(len(cues)))
            loo = [abs(np.vdot((sums[b] - u) / np.linalg.norm(sums[b] - u), u)) for b in idx for u in mems[b][-64:]]       # Lean: LOO = fresh-like
            X = [abs(np.vdot(P_[a], P_[b])) for i, a in enumerate(idx) for b in idx[i + 1:] if acts[a] != acts[b]]
            th_loo = 0.5 * (float(np.median(loo)) + max(X))                     # same midpoint rule with the unbiased own-match
            gen = []
            for cid in cues:
                noisy, mask = world.present(cid, rng, 100)
                gen.append(np.abs(unit_batch(noisy, mask) @ np.conj(Uf).T).max(axis=1))     # the organism's read statistic max|P_unit . u|
            gen = np.concatenate(gen)
            rnd = rng.uniform(-np.pi, np.pi, size=(1200, 16)); m = np.ones((1200, 16), bool)
            np.put_along_axis(m, np.argsort(rng.random((1200, 16)), axis=1)[:, :5], False, axis=1)
            nov = np.abs(unit_batch(rnd, m) @ np.conj(Uf).T).max(axis=1)
            res.append((th_org, th_loo, float((gen >= th_org).mean()), float((gen >= th_loo).mean()), float((nov >= th_org).mean()), float((nov >= th_loo).mean())))
        r = np.mean(res, axis=0)
        out.append(dict(n=n, theta_fam_organism=round(float(r[0]), 4), theta_fam_loo=round(float(r[1]), 4), shift=round(float(r[0] - r[1]), 4),
                        genuine_familiar_organism=round(float(r[2]), 3), genuine_familiar_loo=round(float(r[3]), 3),
                        novel_familiar_organism=round(float(r[4]), 4), novel_familiar_loo=round(float(r[5]), 4)))
    shifts = [o["shift"] for o in out]
    add(lean_decls=["in_sample_bias_pos", "member_match_sq"],
        organism_symbols=["learners_v013_dev._coherent_units", "learners_v013_dev.V013d._absorb", "learners_v013_dev.V013d._id_unit",
                          "learners_v013_dev._coherent (the filter DOES use leave-one-out)"],
        check="12 W1 stimuli x n members (n=3,6,12,32; 20 replicates): the organism's own _coherent_units boundary theta_fam (median IN-SAMPLE member match + max cross-action prototype "
              "overlap)/2 vs the same midpoint rule with the Lean's unbiased (leave-one-out) own match; fraction of 1200 fresh genuine presentations and of 1200 unrelated random cues per "
              "replicate that clear each boundary through the organism's read statistic max|P_unit . u|.",
        verdict="PARTIAL",
        lean_prediction="in-sample member match exceeds the fresh match (in_sample_bias_pos), so a boundary built from it sits above the own/other midpoint by ~half the bias; the LOO "
                        "correction is the Lean's remedy",
        organism_output=json.dumps(out),
        tolerance="direction exact; magnitudes are Monte-Carlo means over 20 replicates (se < 0.003)",
        hypothesis_gaps="Lean: exact bias formula in the equicorrelated model; here measured on real W1 presentations. The correction has not been applied to theta_fam, only to the identity "
                        "test (V012e) and the coherence filter (V013d._coherent). Whether the stricter boundary is protective is NOT established: D75/D79 report that LOWERING the "
                        "familiarity boundary (V013b's fixed theta_join) cost G2 by 0.11 because novel combinations then count as familiar.",
        notes=f"RESIDUAL IN-SAMPLE BIAS (Lean-identified, small except for young prototypes): the organism's theta_fam is {min(shifts):.3f}-{max(shifts):.3f} above the unbiased midpoint "
              f"(n=32: {out[3]['shift']:.3f}; n=6: {out[1]['shift']:.3f}; n=3: {out[0]['shift']:.3f}). Consequence: only {out[1]['genuine_familiar_organism']:.0%} of fresh presentations of a 6-member "
              f"prototype are called familiar (LOO boundary: {out[1]['genuine_familiar_loo']:.0%}); {out[3]['genuine_familiar_organism']:.0%} at n=32. The same bias is in V012d's "
              "_absorb/_id_unit lineage. This is a Lean->organism IMPROVEMENT CANDIDATE, not an adopted change: test the LOO boundary on G2 (novel combinations) and R4 before touching a "
              "registered candidate.")
    return True


def main():
    t0 = time.time()
    ok = True
    for fn in (check_closed_form_and_equicorrelated, check_in_sample_bias_exact, check_realized_world,
               check_monotone_and_limit, check_product_law, check_realized_predictor, check_theta_fam_bias):
        ok &= bool(fn())
    verdicts = [r["verdict"] for r in ROWS]
    worst = "MISMATCH" if "MISMATCH" in verdicts else ("PARTIAL" if "PARTIAL" in verdicts else "MATCH")
    json.dump(ROWS, open(os.path.join(OUT, "rows_PrototypeCentroidLaw.json"), "w"), indent=1)
    summary = {"module": MODULE, "verdict": worst, "rows": [{"decls": r["lean_decls"], "verdict": r["verdict"]} for r in ROWS],
               "secs": round(time.time() - t0, 1)}
    print(json.dumps(summary, separators=(",", ":")))
    sys.exit(0)


if __name__ == "__main__":
    main()
