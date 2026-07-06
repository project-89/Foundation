#!/usr/bin/env python3
"""
z_consistency_check.py  —  EXPLORATORY-DIAGNOSTIC (does NOT touch the frozen keystone protocol).

THE TASK (Z4_CONSTRAINED_ASCENT_2026-07-05.md §4d, made a standalone solver).
  Solve the coupled system SIMULTANEOUSLY over z in {3,4,5,6} (d=3 lattices):
    (C1) per-bond SCHA fixed point   K_bulk = (r/2) * cos_eff * R0(K_bulk),  R0(K)=I1(K)/I0(K)
                                     [ProjectedAscent.lean:252 scha_fixed_point_exists, c=(r/2)cos>2]
    (C2) vortex-marginality on the z-lattice CROSS-SECTION   K_eff^cross = K_BKT = 2/pi
                                     [paper.tex:751-769 vortex_marginality; VortexMarginality.lean:69]
    (C3) variance-ratio              base = pi/z                        [paper.tex:594,714-720 PROVEN]
    (C4) bulk-coupling relation      K_bulk = 2z*K_BKT/pi = z*K_BKT^2   [paper.tex:712-715 PROVEN]

FROZEN QUESTION (fixed BEFORE computing, verbatim from the task):
  Is z=4 the UNIQUE value where the dressed bulk fixed point is CONSISTENT with the marginality
  boundary + the Dirac/bipartite constraint --- and WHICH constraint binds (the active-set signature
  the reformulation predicts)?  Report the per-z consistency table + which candidate wall (4a/4b/4c/4d
  from Z4_CONSTRAINED_ASCENT §4) the arithmetic selects, or NONE honestly.

PRE-COMMITTED VERDICT LOGIC (both-way; declared before the numbers):
  * If the four EQUALITIES pin a unique z  -> the SCHA/marginality/variance system SELECTS z (would
    upgrade 4d from NULL); report which z and its multiplier signature.
  * If the equalities are z-DEGENERATE (a free knob absorbs)  -> 4d is the NULL the reformulation
    predicts; the ONLY selector left is an inequality; report WHICH inequality binds and at which z.
  * The d=2 honeycomb cross-check (ceil(pi)=4 vs d+1=3 DIVERGE) is the discriminator between candidate
    4a (variance floor, dimension-independent ceil(pi)) and 4b (Dirac floor, dimension-dependent d+1):
    real Dirac matter at z=3,d=2 with base=pi/3>1 FALSIFIES 4a as the universal wall.

HONEST TIERS (never rounded up): IMPORTED / PROVEN-KERNEL / DERIVED / CONSISTENT / FRONTIER.
  This file computes DERIVED arithmetic on IMPORTED/PROVEN-KERNEL inputs.  It does NOT derive z=4;
  it identifies WHICH wall the arithmetic makes active and honestly flags what stays FRONTIER
  (the DIRECTION sign d C/d z, hence mu_top>0 vs slack, is NOT decidable from arithmetic).

Standalone numpy/scipy (foundation rule: no engine dependency).  Deterministic; no MC, no seeds.
Run:  python3 z_consistency_check.py            # full consistency table + verdict + JSON
      python3 z_consistency_check.py --smoke     # reproduce the doc tables (self-check) only
"""
import argparse
import json
import math
import os

import numpy as np
from scipy.special import i0, i1

# ============================================================================
# IMPORTED / PROVEN-KERNEL CONSTANTS (each pinned with provenance)
# ============================================================================
PI = math.pi
K_BKT = 2.0 / PI                    # Kosterlitz vortex-marginality [IMPORTED; EDGE_LAW_PINNING §6.1]
R0_KBKT_CANON = 0.30320246          # R0(2/pi) [PROVEN-KERNEL; LT-03, engine 1b46c82b; erratum 2026-05-29]
R_STAR = 5.905                      # paper CLR self-consistency r* [IMPORTED; paper.tex:597 item 12]
COS_EFF_ANALYTIC = 2.0 / 3.0        # cos_eff=(d-1)/d at d=3 [PROVEN; paper.tex:1352]
COS_EFF_PAPER = 0.892               # paper-measured cos-weighting over surviving bonds [IMPORTED; §4d table]
D_SPATIAL = 3                       # ambient dimension (the living configuration) [IMPORTED]
Z_GRID = [3, 4, 5, 6]               # the task's scan [DESIGN]

# active-set status tokens
INFEASIBLE = "INFEASIBLE"           # constraint violated -> no stable marginal-vortex matter
TIGHT = "TIGHT"                     # constraint saturated -> the active boundary
SLACK = "SLACK"                     # feasible but strictly interior to the constraint


def R0(K):
    """von Mises order parameter R0(K)=I1(K)/I0(K) (paper convention, paper.tex:779)."""
    return i1(K) / i0(K)


# ============================================================================
# THE COUPLED SYSTEM, per z (all four constraints, on the SAME arithmetic)
# ============================================================================
def solve_z(z, d=D_SPATIAL):
    """Impose C1..C4 simultaneously for one z and return the full active-set row.

    Structural collapse used (DERIVED, from paper.tex:714-720):
        base = pi/z = K_BKT/K_cross = 2*K_BKT/K_bulk
      => K_bulk  = z*K_BKT^2                       (C4)
      => K_cross = K_bulk/2 = z*K_BKT^2/2 = 2z/pi^2  (bipartite halving, factor 2 z-independent)
      => the cross-section-marginality condition (C2) that a SUPER-marginal bare cross coupling can
         RG-CONTRACT down to K_BKT is EXACTLY  K_cross >= K_BKT  <=>  z >= pi  <=>  base <= 1  (== C3).
      So C2+C3+C4 are ONE inequality (candidate 4a).  C1 is solved for r and checked for existence.
    """
    base = PI / z                              # C3  [PROVEN]
    K_bulk = z * K_BKT**2                       # C4  [PROVEN]  (= 2z*K_BKT/pi)
    K_cross = K_bulk / 2.0                       # bipartite halving  [PROVEN; paper.tex:714]
    r0_bulk = R0(K_bulk)

    # --- C1: SCHA fixed point.  At the fixed point (r/2)cos_eff = K_bulk/R0(K_bulk) =: c_star.
    #     Existence (scha_fixed_point_exists) requires c_star > 2.  c_star is a function of K_bulk
    #     ALONE (cos_eff cancels at the fixed point); r merely rescales: r = 2*c_star/cos_eff. ---
    c_star = K_bulk / r0_bulk                    # the SCHA existence number [PROVEN-KERNEL condition]
    scha_exists = c_star > 2.0
    r_analytic = 2.0 * c_star / COS_EFF_ANALYTIC   # r that realizes this fixed point at cos_eff=2/3
    r_paper = 2.0 * c_star / COS_EFF_PAPER          # ... at the paper-measured cos_eff=0.892

    # --- C2 (cross-section marginality) reduced form: is the bare cross coupling super-marginal? ---
    #     K_cross > K_BKT  ->  (pi*K_eff-2)>0 bare -> confined/binding regime -> a CONTRACTIVE RG
    #     (base<1) flows it DOWN to the marginal 2/pi -> stable isolated vortex (persistent matter).
    #     K_cross < K_BKT  ->  sub-marginal bare -> (pi*K_eff-2)<0 -> vortex proliferation -> matter
    #     does NOT persist (paper.tex:758-763).  So feasibility <=> K_cross >= K_BKT <=> z >= pi.
    super_marginal = K_cross > K_BKT
    contractive = base < 1.0                     # C3 read as coherent-fraction requirement (4a)
    # the two are identically the same inequality:
    assert super_marginal == contractive == (z > PI), "C2/C3 collapse broke"

    # --- C4b (Dirac/bipartite floor): z >= d+1 (BravaisBound.lean:32,42; NOT in the SCHA arithmetic,
    #     a topology/spanning fact carried alongside).  At d=3 this is z>=4. ---
    dirac_floor = d + 1
    dirac_ok = z >= dirac_floor

    # --- active-set status per constraint ---
    # 4a variance / cross-section-marginality floor: INFEASIBLE if base>1; TIGHT at the FIRST integer
    #    above pi (ceil(pi)); SLACK if base<1 but z>ceil(pi).
    ceil_pi = math.ceil(PI)
    if base > 1.0:
        status_4a = INFEASIBLE
    elif z == ceil_pi:
        status_4a = TIGHT
    else:
        status_4a = SLACK
    # 4b Dirac floor: INFEASIBLE if z<d+1; TIGHT (saturated simplex) if z==d+1; SLACK if z>d+1.
    if z < dirac_floor:
        status_4b = INFEASIBLE
    elif z == dirac_floor:
        status_4b = TIGHT
    else:
        status_4b = SLACK
    # 4d SCHA equality: SLACK/degenerate for every z that exists (c_star>2) -- r absorbs, no selection.
    status_4d = SLACK if scha_exists else INFEASIBLE

    feasible = (status_4a != INFEASIBLE) and (status_4b != INFEASIBLE) and scha_exists
    boundary = (status_4a == TIGHT) or (status_4b == TIGHT)   # an active wall is saturated here

    return {
        "z": z, "d": d,
        "base": base, "K_bulk": K_bulk, "K_cross": K_cross, "K_BKT": K_BKT,
        "R0_K_bulk": r0_bulk, "c_star": c_star, "scha_exists": bool(scha_exists),
        "r_at_cos_analytic": r_analytic, "r_at_cos_paper": r_paper,
        "super_marginal_cross": bool(super_marginal), "RG_contractive": bool(contractive),
        "dirac_floor_dplus1": dirac_floor, "dirac_ok": bool(dirac_ok),
        "status_4a_variance_cross": status_4a,
        "status_4b_dirac": status_4b,
        "status_4d_scha": status_4d,
        "feasible": bool(feasible), "is_active_boundary": bool(boundary),
    }


def scha_existence_theorem_check():
    """PROVEN-KERNEL cross-check of the r-absorption claim: c_star=K/R0(K) is strictly >2 for ALL
    K>0, strictly increasing, with limit exactly 2 as K->0+.  This is WHY the SCHA equality (C1) is
    z-degenerate: a fixed point exists at every z (c_star>2), and r=2*c_star/cos_eff merely rescales
    to realize it.  R0(K)<K/2 strictly (R0=K/2-K^3/16+...) => c_star>2 strictly."""
    Ks = np.concatenate([np.array([1e-8, 1e-6, 1e-4, 1e-2]), np.linspace(0.05, 8.0, 400)])
    c = Ks / R0(Ks)
    return {
        "c_min_over_grid": float(c.min()),
        "all_c_gt_2": bool((c > 2.0).all()),
        "monotone_increasing": bool((np.diff(c) > 0).all()),
        "limit_as_K_to_0": float(1e-8 / R0(1e-8)),
        "note": "c_star=K/R0(K) in (2, inf), strictly increasing -> SCHA fixed point exists for EVERY "
                "z (r absorbs).  The equality system C1 does NOT select z. [candidate 4d = NULL]",
    }


def d2_divergence_check():
    """The discriminator between 4a (variance floor, ceil(pi), dimension-INDEPENDENT) and 4b (Dirac
    floor, d+1, dimension-DEPENDENT).  At d=3 they COINCIDE at 4 (the SAME-VALUE-WRONG-OBJECT accident,
    §6).  At d=2 they DIVERGE: honeycomb/graphene is real, persistent Dirac matter at z=3=d+1 with
    base=pi/3=1.047>1 (variance floor 4a would FORBID it).  Real matter where 4a fails => 4a is a
    d=3-sector CONSISTENCY, and 4b (Dirac) is the dimension-correct fundamental wall."""
    rows = []
    for d in (2, 3, 4):
        rows.append({
            "d": d, "ceil_pi_floor_4a": math.ceil(PI), "dirac_floor_4b_dplus1": d + 1,
            "coincide": math.ceil(PI) == d + 1,
        })
    honeycomb = {
        "lattice": "honeycomb (graphene)", "d": 2, "z": 3, "base_pi_over_z": PI / 3.0,
        "base_lt_1": (PI / 3.0) < 1.0,           # FALSE -> variance floor 4a violated
        "z_eq_dplus1": (3 == 2 + 1),              # TRUE  -> Dirac floor 4b satisfied
        "real_persistent_matter": True,          # empirical fact: graphene Dirac cones persist
        "verdict": "real Dirac matter at base>1 => 4a is NOT the universal matter wall; 4b (d+1) is.",
    }
    return {"floor_by_dimension": rows, "honeycomb_falsifier": honeycomb,
            "note": "ceil(pi)=d+1 ONLY at d=3 (pi in (3,4)); the d=2 divergence selects 4b as fundamental."}


def alpha_landing_check():
    """CONSISTENT-column ONLY (§6): 1/alpha ~ R0(2/pi)^(-z) * base^(-n_eff), n_eff=1/sqrt(e).  z=4 lands
    near the EMPIRICAL 137; this is CONSISTENT-with-measured-alpha, NOT z-derived (alpha is an external
    anchor, not an objective the ascent optimizes -- reading it as a selection is the retired circular
    propagator-matching route, KEYSTONE_Z4_PREREG §1.1).  Reported to keep it OFF the selector ledger."""
    n_eff = 1.0 / math.sqrt(math.e)
    r0k = R0(K_BKT)
    out = {}
    for z in Z_GRID:
        base = PI / z
        out[z] = float(r0k**(-z) * base**(-n_eff))
    return {"one_over_alpha_landing": out, "n_eff": n_eff, "R0_KBKT": float(r0k),
            "tier": "CONSISTENT (NOT a selector; external empirical anchor)"}


# ============================================================================
# VERDICT — which wall does the arithmetic select (active-set signature)
# ============================================================================
def adjudicate(rows, scha_thm, d2):
    by_z = {r["z"]: r for r in rows}
    ceil_pi = math.ceil(PI)

    # is z=4 the unique FEASIBLE value?  (No: z>=4 all feasible.)  the unique ACTIVE-BOUNDARY value? (Yes.)
    feasible_zs = [r["z"] for r in rows if r["feasible"]]
    boundary_zs = [r["z"] for r in rows if r["is_active_boundary"]]
    z4_unique_feasible = feasible_zs == [4]
    z4_unique_boundary = boundary_zs == [4]

    # does the EQUALITY system (C1 SCHA) select z?  No if c_star>2 for all -> 4d NULL.
    scha_selects = not scha_thm["all_c_gt_2"]   # would be True only if some z failed existence

    # which INEQUALITY binds, and at which z?  The collapsed C2+C3+C4 => base<=1 <=> z>=pi => TIGHT at ceil(pi).
    binding_z = ceil_pi
    binding_row = by_z.get(binding_z, {})

    # the d=2 test: 4a falsified as universal wall?
    foura_universal_falsified = d2["honeycomb_falsifier"]["real_persistent_matter"] and \
        not d2["honeycomb_falsifier"]["base_lt_1"]

    # WHICH candidate wall the arithmetic selects
    if scha_selects:
        selected = "4d (SCHA equalities) -- the equality system pinned z"
    else:
        # equalities degenerate -> the binding object is the inequality C2/C3 == candidate 4a,
        # but coincident with 4b at d=3 and (by d=2) 4b is the fundamental one.
        selected = ("4a (variance / cross-section-marginality floor base<=1 <=> z>pi), binding at "
                    "z=ceil(pi)=4 -- BUT this is the d=3-sector CONSISTENCY of the fundamental "
                    "4b (Dirac/Bravais floor z>=d+1), indistinguishable at d=3 by the ceil(pi)=d+1=4 "
                    "accident and identified as fundamental by the d=2 honeycomb divergence.")

    # the honest FRONTIER caveat: the arithmetic gives feasibility + which floor is TIGHT, but NOT the
    # DIRECTION (sign dC/dz) that decides whether the floor is ACTIVE (mu_top>0) vs merely a slack
    # boundary the ascent never presses.  That stays FRONTIER (Z4_CONSTRAINED_ASCENT §5,§8).
    token = "EQUALITIES-DEGENERATE / INEQUALITY-4a-BINDS / DIRECTION-FRONTIER"

    return {
        "PRIMARY_TOKEN": token,
        "z4_unique_feasible": bool(z4_unique_feasible),
        "z4_unique_active_boundary": bool(z4_unique_boundary),
        "feasible_z": feasible_zs, "active_boundary_z": boundary_zs,
        "scha_equalities_select_z": bool(scha_selects),
        "candidate_4d_scha": "NULL (z-degenerate, r absorbs)" if not scha_selects else "SELECTS",
        "binding_inequality_z": binding_z,
        "binding_inequality": "base = pi/z <= 1  <=>  K_cross >= K_BKT  <=>  z >= pi  (C2==C3, collapsed)",
        "candidate_4a_variance": f"BINDS, TIGHT at z=ceil(pi)={ceil_pi}",
        "candidate_4b_dirac": f"z>=d+1={D_SPATIAL+1}, TIGHT/saturated at z={D_SPATIAL+1}; "
                              "FUNDAMENTAL wall (d=2 divergence); coincides with 4a at d=3",
        "candidate_4c_g2_fourth_form": "MECHANISM only (vortex-density regulation), not an independent "
                                       "wall in the arithmetic",
        "foura_universal_falsified_by_d2": bool(foura_universal_falsified),
        "WALL_ARITHMETIC_SELECTS": selected,
        "FROZEN_QUESTION_ANSWER": (
            "z=4 is NOT the unique FEASIBLE value (z in {4,5,6,...} all feasible); it IS the unique "
            "ACTIVE-CONSTRAINT BOUNDARY value -- the first integer above pi where the variance/cross-"
            "section-marginality floor (4a) is TIGHT and, at d=3, coincident with the Dirac/Bravais "
            "floor (4b) SATURATED at z=d+1.  z=3 is INFEASIBLE (sub-marginal cross-section => vortex "
            "proliferation => matter not persistent, AND base>1 => non-contractive RG).  The four "
            "EQUALITIES are z-DEGENERATE (C1/SCHA: c_star>2 for all z, r absorbs = candidate 4d NULL); "
            "the ONLY selector is the collapsed inequality C2+C3+C4 = candidate 4a, binding at "
            "z=ceil(pi)=4.  This CONFIRMS Z4_CONSTRAINED_ASCENT §4d/§4e: the arithmetic makes z=4 a "
            "BOUNDARY (not an interior optimum), the equalities carry no z-selectivity, and 4b (Dirac) "
            "is the fundamental wall that 4a images at d=3.  What the arithmetic CANNOT decide -- the "
            "DIRECTION sign(dC/dz), hence whether mu_top>0 (floor ACTIVE) vs slack -- stays FRONTIER."
        ),
        "tier": "DERIVED arithmetic on IMPORTED/PROVEN-KERNEL inputs; z=4 NOT derived; CANON_LOCK E4 OPEN.",
        "label": "EXPLORATORY-DIAGNOSTIC (feeds keystone interpretation; NOT the run, NOT a gated node).",
    }


# ============================================================================
# SMOKE — reproduce the Z4_CONSTRAINED_ASCENT §4a/§4d tables + canon R0 value
# ============================================================================
def smoke():
    print("=" * 96)
    print("Z-CONSISTENCY [SMOKE] — reproduce Z4_CONSTRAINED_ASCENT §4a/§4d tables + canon R0(2/pi)")
    print("=" * 96)
    ok = True
    # canon R0(2/pi)
    r0k = R0(K_BKT)
    c_r0 = abs(r0k - R0_KBKT_CANON) < 1e-7
    ok &= c_r0
    print(f"  R0(2/pi) = {r0k:.8f}  (canon {R0_KBKT_CANON})  -> {'PASS' if c_r0 else 'FAIL'}")
    # §4a table: base, K_bulk ; §4d table: R0(K_bulk), r(cos=0.892), c
    doc = {  # (base, K_bulk, R0_Kbulk, r_paper, c)  from the doc's two tables
        3: (1.0472, 1.2159, 0.5177, 5.266, 2.35),
        4: (0.7854, 1.6211, 0.6247, 5.819, 2.60),
        5: (0.6283, 2.0264, 0.7021, 6.472, 2.89),
        6: (0.5236, 2.4317, 0.7574, 7.199, 3.21),
    }
    print(f"  {'z':>2} {'base':>8} {'K_bulk':>8} {'R0(Kb)':>8} {'r(.892)':>8} {'c':>6}  vs doc")
    for z in Z_GRID:
        r = solve_z(z)
        got = (r["base"], r["K_bulk"], r["R0_K_bulk"], r["r_at_cos_paper"], r["c_star"])
        exp = doc[z]
        rowok = (abs(got[0]-exp[0]) < 5e-4 and abs(got[1]-exp[1]) < 5e-4 and abs(got[2]-exp[2]) < 5e-4
                 and abs(got[3]-exp[3]) < 5e-3 and abs(got[4]-exp[4]) < 6e-3)
        ok &= rowok
        print(f"  {z:>2} {got[0]:8.4f} {got[1]:8.4f} {got[2]:8.4f} {got[3]:8.3f} {got[4]:6.2f}  "
              f"{'PASS' if rowok else 'FAIL (doc %s)' % (exp,)}")
    # alpha landing z=4 -> ~137, z=5 -> ~517
    al = alpha_landing_check()["one_over_alpha_landing"]
    al_ok = abs(al[4] - 137.0) < 1.0 and abs(al[5] - 517.0) < 3.0
    ok &= al_ok
    print(f"  alpha-landing z=4 -> {al[4]:.1f} (~137), z=5 -> {al[5]:.1f} (~517)  -> "
          f"{'PASS' if al_ok else 'FAIL'}")
    print("=" * 96)
    print(f"SMOKE: {'ALL PASS' if ok else 'FAIL'}")
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "z_consistency_check_results_smoke.json"), "w") as f:
        json.dump({"smoke_pass": bool(ok)}, f, indent=2)
    return ok


# ============================================================================
# THE DIAGNOSTIC RUN
# ============================================================================
def run():
    here = os.path.dirname(os.path.abspath(__file__))
    print("=" * 96)
    print("Z-CONSISTENCY CHECK [DIAGNOSTIC] — coupled SCHA/marginality/variance/K_bulk over z in {3,4,5,6}")
    print("  (EXPLORATORY-DIAGNOSTIC; does NOT touch the frozen keystone protocol)")
    print("=" * 96)

    rows = [solve_z(z) for z in Z_GRID]
    scha_thm = scha_existence_theorem_check()
    d2 = d2_divergence_check()
    alpha = alpha_landing_check()

    # --- per-z consistency table ---
    print("\nPER-z CONSISTENCY TABLE (d=3):")
    print(f"  {'z':>2} {'base':>7} {'K_bulk':>7} {'K_cross':>7} {'c*=Kb/R0':>9} {'SCHA?':>6} "
          f"{'4a var':>10} {'4b Dirac':>10} {'4d SCHA':>8} {'FEAS':>5} {'BNDRY':>6}")
    for r in rows:
        print(f"  {r['z']:>2} {r['base']:7.4f} {r['K_bulk']:7.4f} {r['K_cross']:7.4f} "
              f"{r['c_star']:9.3f} {str(r['scha_exists']):>6} {r['status_4a_variance_cross']:>10} "
              f"{r['status_4b_dirac']:>10} {r['status_4d_scha']:>8} "
              f"{str(r['feasible']):>5} {str(r['is_active_boundary']):>6}")
    print("  (K_cross = K_bulk/2 bipartite-halved; marginality-consistency <=> K_cross>=K_BKT="
          f"{K_BKT:.4f} <=> z>=pi <=> base<=1)")

    # --- SCHA r-absorption (why the equalities do not select z) ---
    print("\nSCHA EXISTENCE (C1) — r-absorption / z-degeneracy [candidate 4d]:")
    print(f"  c_star=K/R0(K) in (2,inf), strictly increasing: min-on-grid={scha_thm['c_min_over_grid']:.6f}, "
          f"all>2={scha_thm['all_c_gt_2']}, mono-inc={scha_thm['monotone_increasing']}, "
          f"lim K->0={scha_thm['limit_as_K_to_0']:.6f}")
    print("  => a SCHA fixed point exists at EVERY z (r=2c*/cos_eff merely rescales) => 4d is the NULL.")

    # --- d=2 divergence discriminator ---
    print("\nd=2 DIVERGENCE (discriminates 4a variance-floor vs 4b Dirac-floor):")
    for row in d2["floor_by_dimension"]:
        print(f"  d={row['d']}: ceil(pi) floor (4a)={row['ceil_pi_floor_4a']}  d+1 floor (4b)="
              f"{row['dirac_floor_4b_dplus1']}  coincide={row['coincide']}")
    hc = d2["honeycomb_falsifier"]
    print(f"  honeycomb d=2 z=3: base=pi/3={hc['base_pi_over_z']:.4f}>1 (4a FAILS) but z=d+1 (4b OK) "
          f"AND real Dirac matter => {hc['verdict']}")

    # --- alpha-landing (CONSISTENT only) ---
    print("\nALPHA-LANDING (CONSISTENT column ONLY, NOT a selector):")
    for z in Z_GRID:
        print(f"  z={z}: 1/alpha ~ {alpha['one_over_alpha_landing'][z]:8.1f}"
              + ("   <- lands near empirical 137" if z == 4 else ""))

    # --- verdict ---
    verdict = adjudicate(rows, scha_thm, d2)
    print("\n" + "=" * 96)
    print(f"TOKEN: {verdict['PRIMARY_TOKEN']}")
    print(f"  z=4 unique FEASIBLE?        {verdict['z4_unique_feasible']}  (feasible z = {verdict['feasible_z']})")
    print(f"  z=4 unique ACTIVE-BOUNDARY? {verdict['z4_unique_active_boundary']}  (boundary z = {verdict['active_boundary_z']})")
    print(f"  SCHA equalities select z?   {verdict['scha_equalities_select_z']}  -> 4d {verdict['candidate_4d_scha']}")
    print(f"  binding inequality:         {verdict['binding_inequality']}  (TIGHT at z={verdict['binding_inequality_z']})")
    print(f"  WALL THE ARITHMETIC SELECTS: {verdict['WALL_ARITHMETIC_SELECTS']}")
    print(f"\n  {verdict['FROZEN_QUESTION_ANSWER']}")
    print("=" * 96)

    out = {
        "label": "EXPLORATORY-DIAGNOSTIC",
        "frozen_question": "Is z=4 the unique value where the dressed bulk fixed point is CONSISTENT "
                           "with the marginality boundary + Dirac/bipartite constraint, and WHICH "
                           "constraint binds?",
        "imports": {"K_BKT": K_BKT, "R0_KBKT_canon": R0_KBKT_CANON, "r_star": R_STAR,
                    "cos_eff_analytic": COS_EFF_ANALYTIC, "cos_eff_paper": COS_EFF_PAPER, "d": D_SPATIAL},
        "per_z": rows,
        "scha_existence_theorem": scha_thm,
        "d2_divergence": d2,
        "alpha_landing": alpha,
        "VERDICT": verdict,
    }
    with open(os.path.join(here, "z_consistency_check_results.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    print(f"wrote {os.path.join(here, 'z_consistency_check_results.json')}")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="reproduce the doc tables (self-check) only")
    args = ap.parse_args()
    if args.smoke:
        smoke()
    else:
        run()


if __name__ == "__main__":
    main()
