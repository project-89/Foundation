#!/usr/bin/env python3
"""Lean <-> organism correspondence check for Foundation/Rung0_Substrate/ConsistencyThreshold.lean.

Lean claims (exact Z4 votes, class weights A,B,C,D at directions 1,i,-1,-i, total W = A+B+C+D):
  z4_resultant_le       (A-C)^2+(B-D)^2 <= A^2+(B+C+D)^2 when C <= A (resultant bounded by the largest class alone)
  split_le_of_dissent   A^2+(W-A)^2 <= (W-m)^2+m^2 when W/2 <= A <= W-m
  unanimous_resultant   unanimous votes have resultant^2 = W^2
  dissent_bound_lt_full (W-m)^2+m^2 < W^2 for 0 < m <= W/2
  midpoint_separates    rho* = (1+sqrt((W-m)^2+m^2)/W)/2 lies strictly between the dissent resultant ratio and 1
  count_bound           (N-1)^2+1 < N^2 for N >= 2
  => the zero-parameter threshold rho*(N_eff) (m = W/N_eff) keeps EVERY unanimous entry and drops EVERY entry with dissent >= m.

Organism code exercised (imported, not re-implemented):
  learners_v091.rho_star                 rho*(N) = (1+sqrt((N-1)^2+1)/N)/2
  learners_v091.consistency_organ        v0.9.1 DIGITAL rule organ: per-cluster Hebbian targets A_b, votes u_b = A_b/|A_b|, C = |sum n_b u_b|/W,
                                          N_eff = W^2/sum n_b^2 (over buckets that observed the entry), keep iff C > rho*(N_eff) (else 2.0 = never)
  learners_v092.cgp_organ                v0.9.2 / V013d rule organ (TwoSystemV092.sleep): same rule with reliability weights, rectified margin
V013d's sleep path is TwoSystemV092.sleep -> cgp_organ; consistency_organ is the v0.9.1 organ (still importable, on the V091 path).
Inputs are SYNTHETIC exact Z4 votes (phases that are multiples of pi/2) or W1-style noisy cues; the Lean-side decision is computed from
integer class weights, independently of the organism.

Run:  .venv/bin/python test_ConsistencyThreshold.py     (deterministic, ~15 s)
Exit 0 whenever the run completes (verdicts are compared against expected_verdicts.json by ../run_all.py), nonzero on a crash.  Last stdout line is a one-line JSON summary.
"""
import os, sys, json, math, time, itertools
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
sys.dont_write_bytecode = True
import pathlib  # noqa: E402
SNAP = os.environ.get("NURSERY_SNAPSHOT") or str(pathlib.Path(__file__).resolve().parents[2])   # <repo>/experiments/lm_core/nursery_gate_v0 (this suite lives in <nursery>/lean_correspondence/<group>/)
OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(SNAP, "v09"))          # same pattern as v09/gate_v013.py and v09/probe_*.py
import numpy as np  # noqa: E402
import learners_v091 as L91  # noqa: E402
import learners_v092 as L92  # noqa: E402
from organism_w1 import IU, JU  # noqa: E402

MODULE = "ConsistencyThreshold"
TEST_FILE = "test_ConsistencyThreshold.py"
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


def rho_lean(W, m):
    """The Lean midpoint threshold rho* = (1 + sqrt((W-m)^2+m^2)/W)/2 (midpoint_separates)."""
    return 0.5 * (1.0 + math.sqrt((W - m) ** 2 + m ** 2) / W)


def z4_stats(q, w):
    """Lean-side quantities for Z4 votes.  q: (B, E) integer classes 0..3 (direction i^q), w: (B,) positive weights."""
    B, E = q.shape
    cls = np.zeros((4, E))
    for b in range(B):
        for c in range(4):
            cls[c] += w[b] * (q[b] == c)
    W = float(w.sum())
    res2 = (cls[0] - cls[2]) ** 2 + (cls[1] - cls[3]) ** 2
    Neff = W ** 2 / float((w ** 2).sum())
    amax = cls.max(axis=0)
    return cls, W, res2, Neff, amax


# ------------------------------------------------------------------------------------------------------------------
def check_rho_star():
    worst_form = 0.0
    sep_ok = True
    for N in list(range(2, 2001)) + [2.5, 3.7, 10.25, 33.3]:
        r = float(L91.rho_star(N))
        worst_form = max(worst_form, abs(r - rho_lean(float(N), 1.0)))                       # unweighted: W = N, m = 1 (count_bound case)
        lo = math.sqrt((N - 1) ** 2 + 1) / N                                                  # dissent resultant ratio
        sep_ok &= (lo < r < 1.0) and ((N - 1) ** 2 + 1 < N ** 2)                              # midpoint_separates, count_bound
    rng = np.random.default_rng([101, 11])
    for _ in range(2000):
        W = float(rng.uniform(1.0, 500.0)); Neff = float(rng.uniform(2.0, 50.0)); m = W / Neff           # weighted: m = W/N_eff
        worst_form = max(worst_form, abs(float(L91.rho_star(Neff)) - rho_lean(W, m)))
        sep_ok &= ((W - m) ** 2 + m ** 2 < W ** 2) and (m <= W / 2 + 1e-12)                  # dissent_bound_lt_full, unanimous_resultant: W^2
    ok = worst_form < 1e-13 and sep_ok
    add(lean_decls=["count_bound", "dissent_bound_lt_full", "midpoint_separates", "unanimous_resultant"],
        organism_symbols=["learners_v091.rho_star"],
        check="rho_star(N) vs the Lean midpoint (1+sqrt((W-m)^2+m^2)/W)/2: unweighted W=N, m=1 for N=2..2000 and four non-integers; weighted W~U(1,500), m=W/N_eff, "
              "N_eff~U(2,50) x 2000; and the strict separation sqrt((N-1)^2+1)/N < rho*(N) < 1.",
        verdict="MATCH" if ok else "MISMATCH",
        lean_prediction="rho*(N_eff) = (1+sqrt((W-m)^2+m^2)/W)/2 with m = W/N_eff; sqrt((W-m)^2+m^2)/W < rho* < 1 (e.g. 0.8727 at N=3, 0.9526 at N=10)",
        organism_output=f"max|rho_star - Lean| = {worst_form:.1e}; strict separation and count_bound hold for all cases: {sep_ok}",
        tolerance="1e-13 absolute (a sqrt and a division in float64)",
        hypothesis_gaps="The Lean needs 0 < m <= W/2, i.e. N_eff >= 2; the organism returns the sentinel 2.0 (never keep) when N_eff < 2, which is exactly the "
                        "boundary of the hypothesis. Weighted use identifies m with W/N_eff = sum n_b^2/sum n_b (size-biased mean weight), a convention the Lean "
                        "docstring states but does not prove optimal.",
        notes="LEAN->ORGANISM IMPROVEMENT (verified): this theorem's midpoint rule REPLACED the hand-set kappa_T soft threshold in v0.9.1 with zero fitted parameters: fair-twin G2 0.932 vs the "
              "hand-tuned optimum 0.938, G1 1.000 (DERIVATION_MAP D1), and the registered v0.9.1 PRIMARY passed 5/5 (GEN_G2_BEATS_TRAINED_DIGITAL). The clearest case in this group of a derived "
              "and kernel-checked bound removing a tuned parameter without loss (the derivation sits in DERIVATION_MAP D1 and the Lean file states it as 'the bound that replaces kappa_T'; "
              "the snapshot has no history to order the two).")
    return ok


def build_cgp_inputs(q, w, rng):
    """cgp_organ inputs for exact Z4 votes q (B, E): drives with random positive magnitude, per-block weights broadcast over entries."""
    B, E = q.shape
    X = [(0.2 + 3.0 * rng.random(E)) * np.exp(1j * (np.pi / 2) * q[b]) for b in range(B)]
    Wb = [np.full(E, float(w[b])) for b in range(B)]
    return X, Wb


def check_exhaustive_cgp():
    """Every one of the 4^N Z4 vote configurations of N buckets as one entry each, through the registered rule organ cgp_organ."""
    rng = np.random.default_rng([101, 12])
    stats = []
    all_ok = True
    n_cover = n_unan_kept = n_unan = n_dis_drop = n_dis = n_uncovered_kept = n_uncovered = n_lowneff = n_lowneff_unan = 0
    worst_amp = 0.0
    z4_bound_ok = True
    for N in (2, 3, 4, 5, 6):
        configs = np.array(list(itertools.product(range(4), repeat=N))).T            # (N, 4^N)
        weights = [np.ones(N)]
        r2 = np.random.default_rng([101, 13, N])
        for _ in range(4):
            weights.append(r2.integers(1, 7, size=N).astype(float))
        if N >= 3:
            weights.append(np.array([10.0] + [1.0] * (N - 1)))                       # N_eff < 2: one stimulus dominates
        for w in weights:
            X, Wb = build_cgp_inputs(configs, w, rng)
            T = L92.cgp_organ(X, Wb)
            cls, W, res2, Neff, amax = z4_stats(configs, w)
            kept = np.abs(T) > 0
            C = np.sqrt(res2) / W
            thr = rho_lean(W, W / Neff) if Neff >= 2 else 2.0
            pred = C > thr
            if np.min(np.abs(C - thr)) < 1e-9:                                         # exclude exact ties (none expected)
                continue
            ok_rule = bool(np.array_equal(kept, pred))
            z4_bound_ok &= bool(np.all(res2 <= amax ** 2 + (W - amax) ** 2 + 1e-9))   # z4_resultant_le (A = largest class)
            unan = amax == W
            m = W / Neff
            dissent = W - amax
            covered = (Neff >= 2) & (dissent >= m - 1e-12) & (amax >= W / 2 - 1e-12)  # split_le_of_dissent hypotheses with the largest class as A
            if Neff >= 2:
                n_unan += int(unan.sum()); n_unan_kept += int((kept & unan).sum())
                n_cover += int(covered.sum()); n_dis_drop += int((~kept & covered).sum()); n_dis += int(covered.sum())
                unc = (~unan) & (~covered)
                n_uncovered += int(unc.sum()); n_uncovered_kept += int((kept & unc).sum())
            else:
                n_lowneff += configs.shape[1]; n_lowneff_unan += int((kept & unan).sum())
            # locked phase: arg T = direction of the resultant (for exact Z4 votes a multiple of pi/2); strength ordering follows the margin
            if kept.any():
                Zc = np.zeros(configs.shape[1], complex)
                for b in range(N):
                    Zc += w[b] * np.exp(1j * (np.pi / 2) * configs[b])
                worst_amp = max(worst_amp, float(np.max(np.abs(np.angle(T[kept] * np.conj(Zc[kept]))))))
            all_ok &= ok_rule
            stats.append((N, tuple(int(x) for x in w), round(Neff, 3), int(pred.sum()), int(kept.sum()), ok_rule))
    equal_ok = all(s[3] == 4 and s[4] == 4 for s in stats if len(set(s[1])) == 1)          # equal weights: exactly the 4 unanimous configs
    ok = all_ok and z4_bound_ok and n_unan_kept == n_unan and n_dis_drop == n_dis and n_lowneff_unan == 0 and equal_ok and worst_amp < 1e-12
    # exact tolerance of the implemented rule: a LONE 90-degree dissenter of weight d is kept iff sqrt((W-d)^2+d^2)/W > rho*(N_eff), i.e.
    # d < d_crit = W (1 - sqrt(2 rho*^2 - 1))/2 < m = W/N_eff.  Ratio d_crit/m for a few N_eff:
    dcrit = {ne: round(ne * (1.0 - math.sqrt(2.0 * float(L91.rho_star(ne)) ** 2 - 1.0)) / 2.0, 3) for ne in (2, 3, 5, 10, 100)}
    add(lean_decls=["z4_resultant_le", "split_le_of_dissent", "dissent_bound_lt_full", "midpoint_separates", "unanimous_resultant"],
        organism_symbols=["learners_v092.cgp_organ", "learners_v091.rho_star"],
        check=(f"all 4^N Z4 vote configurations (N=2..6 buckets, {len(stats)} weight vectors: equal, random integer 1..6, and one dominated by a weight-10 bucket) as "
              "entries of the registered rule organ cgp_organ; Lean-side decision from integer class weights (C = sqrt((A-C)^2+(B-D)^2)/W vs rho*(N_eff))."),
        verdict="MATCH" if ok else "MISMATCH",
        lean_prediction="unanimous (N_eff>=2) => kept; dissent weight >= m=W/N_eff with a majority class => dropped; resultant^2 <= A^2+(W-A)^2; equal weights => kept set = exactly the 4 unanimous configs",
        organism_output=(f"organism keep-set == Lean rule in all {len(stats)} cases: {all_ok}; unanimous kept {n_unan_kept}/{n_unan}; Lean-covered dissent dropped {n_dis_drop}/{n_dis}; "
                         f"z4_resultant_le on every entry: {z4_bound_ok}; equal-weight kept sets are exactly the unanimous configs: {equal_ok}; "
                         f"max|arg T - arg Z|={worst_amp:.1e}; OUTSIDE the Lean: {n_uncovered_kept}/{n_uncovered} non-unanimous entries with dissent < m or no majority are KEPT; "
                         f"N_eff<2 (dominated) cases: {n_lowneff} entries, unanimous kept {n_lowneff_unan} (abstains); "
                         f"implemented tolerance of a lone 90-degree dissenter, d_crit/m by N_eff: {dcrit}"),
        tolerance="decisions exact (integer class weights; no tie within 1e-9 of rho*); phase 1e-12",
        hypothesis_gaps="(i) With unequal bucket weights, dissent from a bucket lighter than m = W/N_eff = sum n^2/sum n is NOT caught (the Lean guarantee needs dissent >= m): "
                        f"{n_uncovered_kept} such entries are kept here. (ii) N_eff < 2 (one stimulus dominates) makes the organism abstain even on unanimous entries; the Lean "
                        "hypothesis m <= W/2 excludes this case, so no Lean statement is violated. (iii) Exact Z4 votes only.",
        notes="The rule organ is exactly the Lean midpoint rule; the Lean guarantee is a one-sided sufficient statement (dissent >= m caught) and the implementation also "
              "tolerates very light dissent by design ('one stimulus, one vote'). Exact implemented tolerance for a lone 90-degree dissenter: kept iff d < d_crit = W(1-sqrt(2 rho*^2-1))/2, "
              "which is only 0.32-0.49 of m for N_eff = 2..100 (values above), so the Lean's m is a conservative sufficient bound and a one-line quadratic-root addition "
              "(d_crit) would make the Lean state exactly what the organism does. Candidate Lean addition (outstanding).")
    return ok


def build_buckets(rng, N, sizes, q_dis):
    """Exact-Z4 buckets for consistency_organ: a shared rule on sites 0..7 (with dissent probability q_dis per bucket-site), random phases on 8..15."""
    codes_int = rng.integers(0, 4, size=(4, 16))
    base = rng.integers(0, 4, size=16)
    buckets, phis = [], []
    for b in range(N):
        phi = rng.integers(0, 4, size=16)
        dis = rng.random(8) < q_dis
        phi[:8] = (base[:8] + np.where(dis, rng.integers(1, 4, size=8), 0)) % 4
        phis.append(phi)
        cue = phi * (np.pi / 2)
        buckets.append([dict(cue=cue.copy(), mask=np.ones(16, bool), action=0) for _ in range(int(sizes[b]))])
    return buckets, codes_int * (np.pi / 2), codes_int, phis


def check_consistency_organ():
    """The v0.9.1 digital rule organ on structured exact-Z4 buckets (16 x 120 entries)."""
    rng = np.random.default_rng([101, 14])
    ok = True
    tot = unan = unan_kept = cov = cov_drop = unc = unc_kept = 0
    ncases = 0
    for N, sizes in ((2, [3, 3]), (3, [2, 2, 2]), (3, [1, 4, 2]), (4, [1, 1, 1, 1]), (4, [3, 1, 2, 2]), (6, [4, 1, 3, 2, 1, 2]), (8, [2] * 8), (5, [6, 1, 1, 1, 1])):
        for q_dis in (0.02, 0.08, 0.25):
            buckets, codes, codes_int, phis = build_buckets(rng, N, sizes, q_dis)
            mask, mean = L91.consistency_organ(buckets, codes)
            w = np.array(sizes, float)
            q = np.stack([(codes_int[0][:, None] - (phis[b][IU] + phis[b][JU])[None, :]) % 4 for b in range(N)]).reshape(N, -1)
            cls, W, res2, Neff, amax = z4_stats(q, w)
            C = (np.sqrt(res2) / W).reshape(16, -1)
            thr = rho_lean(W, W / Neff) if Neff >= 2 else 2.0
            if np.min(np.abs(C - thr)) < 1e-9:
                continue
            pred = C > thr
            ok &= bool(np.array_equal(mask, pred)); ncases += 1
            amax = amax.reshape(16, -1); un = amax == W
            dis = W - amax; cvd = (Neff >= 2) & (dis >= W / Neff - 1e-12) & (amax >= W / 2 - 1e-12)
            if Neff >= 2:
                unan += int(un.sum()); unan_kept += int((mask & un).sum()); cov += int(cvd.sum()); cov_drop += int((~mask & cvd).sum())
                u2 = (~un) & (~cvd); unc += int(u2.sum()); unc_kept += int((mask & u2).sum())
            tot += mask.size
    cover_ok = unan > 100 and cov > 1000
    ok = ok and unan_kept == unan and cov_drop == cov and cover_ok
    add(lean_decls=["z4_resultant_le", "split_le_of_dissent", "dissent_bound_lt_full", "unanimous_resultant"],
        organism_symbols=["learners_v091.consistency_organ", "learners_v091.rho_star"],
        check=f"the v0.9.1 digital rule organ on {ncases} structured exact-Z4 bucket sets (N=2..8 buckets of 1..6 identical entries, dissent probability 0.02/0.08/0.25 on the "
              f"shared rule sites; {tot} (output x pair) entries): keep-mask vs the Lean-derived rule from integer class weights.",
        verdict="MATCH" if ok else "MISMATCH",
        lean_prediction="mask == (C > rho*(N_eff)); every unanimous entry kept; every entry with dissent >= W/N_eff and a majority class dropped",
        organism_output=f"mask equals the Lean rule in all {ncases} cases: {ok}; unanimous kept {unan_kept}/{unan}; Lean-covered dissent dropped {cov_drop}/{cov}; "
                        f"outside the Lean (dissent < m or no majority) kept {unc_kept}/{unc}",
        tolerance="exact integer-class decisions; no entry within 1e-9 of the threshold",
        hypothesis_gaps="Exact Z4 phases and identical entries per bucket (so A_b has full modulus); real archives have noisy within-bucket votes (see the noisy row). "
                        "consistency_organ is the v0.9.1 organ; V013d uses cgp_organ (previous row) for the same rule. OUTSIDE the hypotheses (sub-m dissent, N_eff<2) the organism rule "
                        "still equals the C > rho*(N_eff) criterion in all cases; only the Lean's 'dissent => dropped' implication stops applying (kept entries counted above).",
        notes="Same rule, second implementation path: the digital archive pass agrees with the Lean midpoint rule entry by entry.")
    return ok


def check_noisy_scope():
    """SCOPE LIMIT of the theorem: 'nothing about noisy phases'.  W1-style noisy presentations (von Mises kappa=4, 5/16 masked) of stimuli whose rule entries
    are unanimous by construction; how many are kept by consistency_organ, as a function of bucket count N and entries per bucket m?"""
    rng = np.random.default_rng([101, 15])
    codes_int = rng.integers(0, 4, size=(4, 16)); codes = codes_int * (np.pi / 2)
    table = []
    for N in (3, 6, 10):
        for m in (1, 3, 8, 24):
            kept_u = tot_u = kept_d = tot_d = kept_d_unobs = 0
            for rep in range(40):
                base = rng.integers(0, 4, size=16)
                phis = []
                for b in range(N):
                    phi = rng.integers(0, 4, size=16)
                    phi[:8] = base[:8]                                  # unanimous on sites 0..7 by construction
                    if b == 0:
                        phi[4:8] = (base[4:8] + 1) % 4                  # bucket 0 dissents on sites 4..7 (90 degrees)
                    phis.append(phi)
                buckets = []
                for b in range(N):
                    grp = []
                    for _ in range(m):
                        cue = phis[b] * (np.pi / 2) + rng.vonmises(0.0, 4.0, size=16)
                        mask = np.ones(16, bool); mask[rng.choice(16, 5, replace=False)] = False
                        grp.append(dict(cue=cue, mask=mask, action=0))
                    buckets.append(grp)
                mk, _ = L91.consistency_organ(buckets, codes)
                pair_un = (IU < 4) & (JU < 4); pair_dis = (IU >= 4) & (IU < 8) & (JU >= 4) & (JU < 8)       # both sites rule-consistent / both in the dissent block
                kept_u += int(mk[:, pair_un].sum()); tot_u += 16 * int(pair_un.sum())
                kept_d += int(mk[:, pair_dis].sum()); tot_d += 16 * int(pair_dis.sum())
                seen0 = np.zeros(len(IU), bool)                                                              # did the dissenting bucket (0) observe the pair at all?
                for e in buckets[0]:
                    seen0 |= e["mask"][IU] & e["mask"][JU]
                kept_d_unobs += int((mk[:, pair_dis] & ~seen0[pair_dis][None, :]).sum())
            table.append(dict(N=N, m=m, kept_unanimous=round(kept_u / tot_u, 3), kept_dissent=round(kept_d / tot_d, 3),
                              kept_dissent_that_were_abstentions=round(kept_d_unobs / max(kept_d, 1), 3), rho_star=round(float(L91.rho_star(N)), 4)))
    # the exact-Z4 limit for comparison is 1.0 / 0.0 (previous rows); noise must lower the first and may raise the second
    lowest = min(r["kept_unanimous"] for r in table); highest_false = max(r["kept_dissent"] for r in table)
    add(lean_decls=["dissent_bound_lt_full", "midpoint_separates"],
        organism_symbols=["learners_v091.consistency_organ", "world1.World1.present noise model (von Mises kappa=4, 5/16 masked)"],
        check="consistency_organ on noisy buckets (N=3,6,10 stimuli x m=1,3,8,24 noisy presentations each; rule entries unanimous by construction on 6 site-pairs; stimulus 0 is shifted by 90 degrees on each site of 6 "
              "other pairs, i.e. a 180-degree vote dissent): fraction of unanimous entries kept, of dissent entries kept, and how many of the kept dissent entries are pairs the dissenting bucket "
              "never observed (abstention).",
        verdict="PARTIAL",
        lean_prediction="exact Z4: unanimous kept (fraction 1.0), dissent >= m dropped (fraction 0.0).  Lean SCOPE: nothing about noisy phases.",
        organism_output=json.dumps(table),
        tolerance="n/a (operating characteristic); the check is that the Lean separation does NOT carry over unchanged to noisy votes",
        hypothesis_gaps="Exact Z4 votes are the entire hypothesis; with W1 noise the resultant of a TRUE rule entry falls below W and can fall below rho*(N_eff) (vetoed by noise, "
                        "DERIVATION_MAP seed-34 post-hoc: median unanimous C 0.923 vs rho* 0.947), while dissent can HIDE by abstention: an entry the dissenting bucket never observed abstains, so the observers look unanimous (abstention column).",
        notes=(f"Kept fraction of true rule entries ranges {lowest:.3f}..{max(r['kept_unanimous'] for r in table):.3f}; false keeps of 180-degree dissent up to {highest_false:.3f}, of which {min(r['kept_dissent_that_were_abstentions'] for r in table if r['kept_dissent'] > 0.05):.2f}-1.00 "
               "(cells with >5% kept) are pairs the dissenting bucket never observed (abstention, not noise). "
               "The curve is NON-monotone in m: at m=1 the pair is unobserved in most buckets (abstention), so N_eff and the bar rho*(N_eff) are low and coincidental keeps "
               "appear; at m=3-8 more buckets observe the entry, the bar rises faster than the noise averages out and true rule entries are vetoed; only m>=24 presentations "
               "per bucket recovers the Lean regime (kept >= 0.93, false keeps 0). This is the 'evidence starvation' mode of D20/D21. The registered organism counters it with "
               "reliability weights (cgp_organ; CoherenceGatedPlasticity rows) and keeps rho* exact (a noise-lowered threshold admitted spurious entries, D18). "
               "LEAN SCOPE -> ORGANISM: the Lean's own scope line ('nothing about noisy phases') is exactly the failure that the v0.9.1 registered run showed on seed 34 "
               "(G2 0.451; median unanimous C 0.923 vs rho*(N_eff) 0.947, DERIVATION_MAP post-hoc) and that v0.9.2's reliability-weighted physical organ removed (dev seeds 101-108: min arbitrated G2 0.875, DERIVATION_MAP D19)."))
    return True


def main():
    t0 = time.time()
    ok = True
    for fn in (check_rho_star, check_exhaustive_cgp, check_consistency_organ, check_noisy_scope):
        ok &= bool(fn())
    verdicts = [r["verdict"] for r in ROWS]
    worst = "MISMATCH" if "MISMATCH" in verdicts else ("PARTIAL" if "PARTIAL" in verdicts else "MATCH")
    json.dump(ROWS, open(os.path.join(OUT, "rows_ConsistencyThreshold.json"), "w"), indent=1)
    summary = {"module": MODULE, "verdict": worst, "rows": [{"decls": r["lean_decls"], "verdict": r["verdict"]} for r in ROWS],
               "secs": round(time.time() - t0, 1)}
    print(json.dumps(summary, separators=(",", ":")))
    sys.exit(0)


if __name__ == "__main__":
    main()
