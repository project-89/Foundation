#!/usr/bin/env python3
"""
THE NUMERICAL ATTRACTOR TEST — does the coupled (CLR coherence-ascent) ∩ (LT-219-derived-noise A9′)
loop converge EMERGENTLY to β = K/D = 2/π = 0.63662 from DIVERSE initial couplings? (2026-07-07)

This is the L2 / T-PD *dynamics* question in its ANTI-SMUGGLING form.  Prior rigs (l2_precheck.py)
enforced the ceiling with an EXPLICIT wall `g = K_eff − 2/π` (DUAL / PROJECT): the 2/π was TOLD to the
homeostat.  Here the homeostat is the DERIVED LT-219 noise law and it contains NO 2/π at all:

      D = D_base + π·K·max(0, (I_φ − R₀_thr)/(1 − R₀_thr))       [LT-219; zero free params in the π·K·Φ term]

with the AGNOSTIC (primary) threshold  R₀_thr = R₀(K_eff) = I₁(K_eff)/I₀(K_eff)  — the mean-field
coherence the BARE coupling itself supports, a running function of K, referencing NO 2/π, NO
τ*=R₀(2/π)=0.3032, NO band target.  The ascent is the certified CLR drive  K̇ = η[R₀(K)·c − 2K/r]
(NO 2/π).  If β = K/D → 2/π from ALL diverse inits, 2/π is the EMERGENT fixed point of ascent-vs-noise
— NOT a band edge the homeostat was aimed at.  THE REFEREE HUNTS EXACTLY THIS: a hard-coded 2/π in the
dynamics.  The guard is in code (`grep_guard`) and bidirectional (PASSES clean on the agnostic path and
correctly TRIPS on the planted positive-control path).

VEHICLE (the object the Edge Law lives on).  BandEdge.lean is a criterion on the PER-BOND VON MISES
order parameter: for a von Mises PLM at effective coupling β = K/D, ⟨cos⟩ = I₁(β)/I₀(β) = R₀(β)
EXACTLY, so the edge identity R₀(K/D)=τ* ⟺ K/D=2/π is exact in that object.  The PRIMARY vehicle is
therefore an ENSEMBLE of von Mises PLMs (real overdamped-Langevin oscillators, imported EM convention),
whose measured coherence IS R₀(β) — the reduced-collective form the T-PD theorem itself proves
(TPD_THEOREM_2026-07-05.md).  A SECONDARY ROBUSTNESS vehicle re-uses the FROZEN 2D-XY lattice fast
layer VERBATIM (edge_memory_v2 / l2_precheck.fast_relax_and_measure_c) to ask whether the primary
reading survives real lattice (spin-wave + vortex) corrections, where the bond coherence is
collective-boosted ABOVE the two-body R₀(β).

THE REFRAME (docs/TWO_OVER_PI_FINAL_STATUS_2026-07-07.md §0, §2.5): for a DRIVEN LEARNING substrate the
operating point is where the DYNAMICS lands, not the equilibrium BKT transition.  The value 2/π is
KERNEL as single-vortex marginality (F=0 ⟺ K=2/π, VortexMarginality.lean:69) and as the band-edge locus
(R₀(K/D)=τ* ⟺ K/D=2/π, BandEdge.lean:52, KERNEL — but τ* itself is R₀(2/π), the standing import).  The
ONLY gap (L2) is proving the full CLR+A9′ loop CONVERGES to that boundary.  Closing L2 ⇒ 2/π DERIVED AS
THE DYNAMICS ATTRACTOR, which would RETIRE item-4 (marginality = equilibrium-transition, the BKT import)
as UNNECESSARY for the operating-point claim.  This rig does NOT prove L2 (that needs the two-timescale
controlled-Markov-noise SA machinery of Karmakar & Bhatnagar, Math. of Op. Research 43(1):130–151, 2018,
arXiv:1503.09105, Thm 2.6 + Cor 1, cited in the prereg); it MEASURES, with a pre-committed both-way
adjudicator, whether the antecedent is even TRUE at bench scale.

FROZEN BOTH-WAY TOKENS (a MAJOR finding EITHER way):
  ATTRACTOR-AT-2/π   : from ALL diverse inits, β → 2/π within tol; the fixed point is init-INDEPENDENT
                       (a common β*); the basin includes BOTH sides (an init < 2/π and an init > 2/π
                       both reach it) ⇒ 2/π is the dynamics' attractor ⇒ L2 empirically CONFIRMED at
                       bench scale ⇒ item-4 retirement is on the table.
  ATTRACTOR-ELSEWHERE: β converges (init-independent) but to β* ≠ 2/π ⇒ the operating point is NOT the
                       marginality boundary — the driven-substrate reframe LANDS SOMEWHERE ELSE.
  NO-ATTRACTOR       : no settling, or init-DEPENDENT finals (basin structure fails) ⇒ no single
                       operating point.

THE PARAMOUNT ANTI-SMUGGLING GUARD (in code):
  (1) `grep_guard()` scans `inspect.getsource` of the DYNAMICS path — the agnostic homeostat, the CLR
      ascent, the coupled stepper, the von Mises fast layer — with COMMENTS and STRING/DOCSTRING tokens
      removed (so a real smuggle — a NUMBER literal `0.6366`/`0.3032`, a `2.0/math.pi` expression, or a
      `K_BKT`/`tau_star` NAME in the running code — is still caught, while explanatory prose is exempt)
      and asserts NONE of {2/pi, 0.6366, 0.3032, τ*, K_BKT, R0(2.., band_edge, band_target} appears.
      Bare π (the LT-219 prefactor = the DERIVED angular integral) is LEGAL; the composite 2/π and its
      numerical shadows are FORBIDDEN.
  (2) It is BIDIRECTIONAL: it asserts the guard TRIPS on the PLANTED positive control (whose threshold
      IS R₀(2/π)) — proving detection actually works, not a vacuous pass.
  (3) A STRUCTURE control (scrambled-π): the agnostic law with the DERIVED π prefactor swapped for
      λ ≠ π.  If the landing β* MOVES with λ, the fixed point TRACKS the derived structure — it is NOT
      planted (a planted β* would sit at 2/π regardless of λ).

HONEST LABELS (per claim): KERNEL / PROVEN-PAPER / DERIVED / STANDARD / IMPORTED / EMPIRICAL /
DESIGN-CHOICE / HYPOTHESIS / FRONTIER.  Never round up.  A NULL is a result.  Same-value-wrong-object:
this rig lands on [EFF-K_eff]=K/D (the OPERATING coupling), NOT the renormalized [RENORM-Υ] (that is L1).

REUSE (VERBATIM, imported — no fork of the physics): the 2D-XY lattice geometry + EM step from the
FROZEN edge_memory_v2 rig; the Bessel R₀ + per-bond θ gradient + the fast Langevin coherence sampler
(fast_relax_and_measure_c) + the certified CLR drive from l2_precheck.py.  The ONLY new object is the
LT-219 NOISE homeostat replacing l2_precheck's explicit-2/π ceiling.

Run:  python3 attractor_2pi.py --smoke     # machinery-real + grep-guard both-ways + extractor/adjudicator
                                           #   on synthetics (all three tokens) + short real loops
      python3 attractor_2pi.py --run --confirm-verdict   # GATED verdict (prereg git-committed CLEAN)
"""

import argparse
import inspect
import io
import json
import math
import os
import re
import subprocess
import sys
import time
import tokenize

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edge_memory_v2 as v2          # noqa: E402  FROZEN lattice geometry + DT (no fork)
import l2_precheck as l2             # noqa: E402  FROZEN Bessel R₀ + per-bond grad + fast Langevin sampler + CLR drive


# ============================================================================
# FROZEN CONSTANTS (frozen BEFORE any run — the prereg is docs/ATTRACTOR_2PI_PREREG_2026-07-07.md)
# ============================================================================
DT = v2.DT                            # 0.01 EM step [IMPORTED convention, edge_memory_v2]
R_STAR = 6.92                         # [IMPORTED] emergent CLR budget (repel cert; unconstrained well 2.7242 >> 2/π)

# --- the coupled ascent+noise loop (frozen) ---
K0_INIT = 0.40                        # [DESIGN] start coupling (below the well); β_init set via D0 = K0/β_init
K_FLOOR = 1e-3                        # [DESIGN] coupling floor (a PLM may die; honest, not a prop-up)
K_CAP = 20.0                          # [DESIGN] numerical cap on the coupling (safety; not physics)
ETA_K = 0.030                         # [DESIGN] slow CLR ascent rate (rate b)
RHO_D = 0.040                         # [DESIGN] A9′ noise-homeostat relaxation gain (D → D_target)
D_BASE = 0.05                         # [DESIGN / IMPORTED] cold baseline noise (A9′ ANNEAL D=0.05; RG_BRIDGE §2.2);
                                      #   the LT-219 π·K·Φ topological noise rides ON this baseline.
D_LOW = 1e-3                          # [DESIGN] hard noise floor (numerical; keeps β=K/D finite)
N_SLOW = 1200                         # [DESIGN] slow steps (verdict); each preceded by a fast Langevin block
M_PLM = 768                           # [DESIGN] von Mises ensemble size (coherence-measurement variance control)
N_FAST_BURN = 60                      # [DESIGN] fast θ relaxation before the coherence measurement (rate a)
N_FAST_SAMPLE = 100                   # [DESIGN] fast coherence-averaging window
FAST_EVERY = 3                        # [DESIGN] fast sampling stride

L_LATTICE = 16                        # [DESIGN] robustness-vehicle lattice (RG_BRIDGE §4.4: L=16–32)
L_SMOKE = 12                          # smoke lattice (robustness-vehicle smoke)

# --- the DIVERSE initial β = K/D spread (the mandate values; INIT CONDITIONS, not targets) ---
# 0.30, 0.50 are BELOW 2/π; 0.6366 starts AT it (basin-stay probe); 0.80, 1.20 ABOVE.  The both-sides
# span is what makes ATTRACTOR-AT-2/π falsifiable as a BASIN, not a lucky single approach.
BETA_INITS = [0.30, 0.50, 0.63662, 0.80, 1.20]

SEEDS = [401, 402, 403]               # fresh (NOT v1{42} / v2{101} / l1{201} / l2{301})

# --- FROZEN adjudicator thresholds (both-way tokens) ---
# NB: the adjudicator LEGITIMATELY knows the target 2/π (you must know it to classify AT vs ELSEWHERE);
#     grep_guard EXCLUDES the adjudicator/reporting and scans ONLY the DYNAMICS path.
TWO_OVER_PI = 2.0 / math.pi           # 0.63662 — the TARGET the adjudicator tests AGAINST (reporting only)
TOL_2PI = 0.03                        # |β* − 2/π| ≤ 0.03 counts as "at 2/π" (matches l2 TOL_KEFF)
BASIN_SPREAD_TOL = 0.05               # max−min of per-init β* ≤ 0.05 ⇒ init-INDEPENDENT (a common attractor)
SETTLE_DRIFT_TOL = 0.03               # |tail linear drift across the tail window| ≤ 0.03 ⇒ settled (a plateau)
SETTLE_STD_TOL = 0.06                 # tail std ≤ 0.06 ⇒ settled (fast-layer coherence-noise floor in β)
TAIL_FRAC = 0.25                      # last 25% of the β(t) trajectory = the asymptotic window

# --- controls (frozen) ---
SCRAMBLE_PREFACTORS = [2.0, 4.0]      # structure control: swap the DERIVED π for λ≠π; β* must MOVE

PREREG = "docs/ATTRACTOR_2PI_PREREG_2026-07-07.md"

# forbidden literals in the DYNAMICS path (regex; bare π is NOT here — it is legal LT-219 structure)
FORBIDDEN_PATTERNS = [
    r"2\s*/\s*(?:math\.|np\.)?pi",           # 2/pi, 2 / math.pi, 2/np.pi
    r"2\.0?\s*/\s*(?:math\.|np\.)?pi",       # 2.0/pi
    r"0\.6366",                              # 2/π numeric shadow
    r"0\.63662",
    r"0\.3032",                              # τ* = R₀(2/π) numeric shadow
    r"0\.30320",
    r"K_BKT",
    r"R0\s*\(\s*2\b",                        # R0(2..) call
    r"R0_scalar\s*\(\s*2\b",
    r"tau_?star", r"tau\*",
    r"band_edge", r"band_target",
    r"TWO_OVER_PI",                          # even the adjudicator's target constant must not leak in
]


# ============================================================================
# THE VON MISES PLM FAST LAYER (primary vehicle)  —  ⟨cos⟩ = R₀(β) EXACT, real Langevin, NO 2/π
# ============================================================================
def fast_plm_measure_c(K, D, rng, m=M_PLM, n_burn=N_FAST_BURN, n_sample=N_FAST_SAMPLE,
                       every=FAST_EVERY, dt=DT):
    """Ensemble of `m` von Mises PLMs in a unit mean field: dθ = −K·sinθ·dt + √(2D·dt)·ξ (the imported
    overdamped-Langevin EM convention).  The stationary law is von Mises ∝ exp((K/D)cosθ), so the
    measured coherence ⟨cosθ⟩ → R₀(K/D) = R₀(β) EXACTLY — the object BandEdge.lean is about.  This is a
    REAL stochastic sampler (the coherence EMERGES from the SDE, it is not a closed-form target)."""
    if D <= 0.0:
        return 1.0
    noise = math.sqrt(2.0 * D * dt)
    th = rng.uniform(-math.pi, math.pi, m)
    for _ in range(n_burn):
        th = th - K * np.sin(th) * dt + noise * rng.standard_normal(m)
    acc, cnt = 0.0, 0
    total = n_sample * every
    for s in range(total):
        th = th - K * np.sin(th) * dt + noise * rng.standard_normal(m)
        if (s + 1) % every == 0:
            acc += float(np.mean(np.cos(th))); cnt += 1
    return max(0.0, acc / max(cnt, 1))


def fast_lattice_measure_c(state, K, D, rng, n_burn=N_FAST_BURN, n_sample=N_FAST_SAMPLE):
    """ROBUSTNESS vehicle: the FROZEN 2D-XY lattice fast layer, reused VERBATIM from l2_precheck
    (edge_memory_v2 geometry).  Returns (state, mean bond coherence).  On the lattice ⟨cos Δθ⟩ is
    collective-boosted ABOVE the two-body R₀(β) — that is exactly the correction we want to probe."""
    PI, PJ, N, theta = state
    Kbond = np.full(len(PI), float(K))
    theta, c_bond, _r = l2.fast_relax_and_measure_c(theta, PI, PJ, N, Kbond, D, rng,
                                                    n_burn=n_burn, n_sample=n_sample)
    return (PI, PJ, N, theta), float(np.mean(c_bond))


# ============================================================================
# THE COHERENCE-ASCENT (CLR) STEP  —  NO 2/π (grep-guarded)
# ============================================================================
def clr_ascent(K, c, r=R_STAR, eta=ETA_K):
    """The certified CLR drive (l2_precheck / EDGE_LAW_PINNING; CLR.lean N-CLR-GRAD, KERNEL):
    K̇ = η[R₀(K)·c − 2K/r], gradient ASCENT toward the coherence well K*(r) ≈ 2.72 >> 2/π.  Contains NO
    2/π — the well is at 2.72; the DOWNWARD force that could land β at 2/π is the SEPARATE noise
    homeostat.  Numerically floored/capped (a PLM may die; not a prop-up)."""
    drive_raw = l2.R0_scalar(K) * c - 2.0 * K / r        # K_dot / eta   (the ACTUAL rule)
    K = K + eta * drive_raw
    return float(min(max(K, K_FLOOR), K_CAP))


# ============================================================================
# THE A9′ NOISE HOMEOSTAT — LT-219 (docs/LT_MAP.md:243; MIGRATION_STRATEGY.md:55)  —  NO 2/π
# ============================================================================
def a9_noise_homeostat_agnostic(K_eff, I_phi):
    """LT-219 A9′ noise law in its 2/π-AGNOSTIC (primary) form — the π·K·Φ TOPOLOGICAL noise term:

        π · K_eff · max(0, (I_φ − R₀_thr)/(1 − R₀_thr)),   R₀_thr = R₀(K_eff).

    The threshold R₀_thr is the mean-field coherence the BARE coupling K_eff itself supports (Bessel
    I₁/I₀) — a running function of K, referencing NO 2/π, NO τ*, NO band target.  The homeostat injects
    noise ∝ π·K on the coherence EXCESS above what the coupling alone would sustain.  The DERIVED π
    prefactor is the angular integral (TWO_OVER_PI_FINAL_STATUS §2.1, DERIVED+NUMERIC), not the import.
    Zero free parameters in this term: π (derived), R₀(K) (standard Bessel).  If β=K/D lands at 2/π,
    it EMERGED — nothing here was told 2/π.  (The cold baseline D_base is added by the caller.)"""
    R0_thr = l2.R0_scalar(K_eff)                          # in (0,1); K-dependent; NOT a fixed τ*
    denom = 1.0 - R0_thr
    if denom <= 1e-9:
        return math.pi * K_eff                            # K_eff huge ⇒ R₀→1 ⇒ Φ→1 saturation
    phi = max(0.0, (I_phi - R0_thr) / denom)
    return math.pi * K_eff * phi


def a9_noise_homeostat_scrambled(K_eff, I_phi, prefactor):
    """STRUCTURE CONTROL: identical AGNOSTIC threshold R₀(K_eff), but the DERIVED π prefactor replaced
    by an arbitrary `prefactor` λ.  Used to show the landing β* TRACKS the derived structure (moves
    with λ) rather than sitting at 2/π regardless — i.e. the fixed point is NOT planted.  Still contains
    NO 2/π."""
    R0_thr = l2.R0_scalar(K_eff)
    denom = 1.0 - R0_thr
    if denom <= 1e-9:
        return prefactor * K_eff
    phi = max(0.0, (I_phi - R0_thr) / denom)
    return prefactor * K_eff * phi


# ---- PLANTED positive control (the SMUGGLE demonstrator; kept OUT of the primary path) ----
def _planted_tau_star():
    """The SMUGGLED band-target τ* = R₀(2/π) = 0.3032.  Present ONLY in the planted positive-control
    path — its presence here is INTENTIONAL: `grep_guard` asserts detection TRIPS on this source, i.e.
    the guard is not vacuous.  The primary agnostic path never calls this."""
    return l2.R0_scalar(2.0 / math.pi)


def a9_noise_homeostat_planted(K_eff, I_phi, tau_star):
    """POSITIVE CONTROL — the DEPLOYED band-target A9′ (g2_sector_check.py:24; a9.rs:333):
    threshold = τ* = R₀(2/π), the fixed marginal coherence.  This is what TARGETING the edge looks like.
    NOTE (the finding this rig makes): even this planted form does NOT pin β at 2/π, because LT-219
    gives Φ=0 (noise OFF) at the edge c=τ* whereas the edge D_high=πK/2 needs Φ=1/2 — a factor-of-2
    proportional-controller offset.  Kept to make the contrast explicit and to arm the guard."""
    denom = 1.0 - tau_star
    phi = max(0.0, (I_phi - tau_star) / denom)
    return math.pi * K_eff * phi


# ============================================================================
# THE COUPLED ASCENT + NOISE LOOP (the dynamics)  —  NO 2/π (grep-guarded)
# ============================================================================
def run_coupled_loop(beta_init, seed, homeostat="agnostic", vehicle="plm", prefactor=None,
                     thr_override=None, L=L_LATTICE, k0=K0_INIT, r=R_STAR, eta=ETA_K, rho_D=RHO_D,
                     d_base=D_BASE, n_slow=N_SLOW, n_fast_burn=N_FAST_BURN, n_fast_sample=N_FAST_SAMPLE,
                     m_plm=M_PLM):
    """One coupled trajectory.  State: coupling K (ascends via CLR), noise D (relaxes toward the LT-219
    A9′ target ON the cold baseline d_base), fast substrate (von Mises PLM ensemble or 2D lattice).
    β = K/D is the tracked observable.  The INITIAL β is set by D0 = k0/β_init, so diverse β_init
    genuinely start the loop at diverse operating points.  The fast layer is a REAL stochastic sampler
    (coherence EMERGES from Langevin), NOT a closed-form target — this is what makes the loop 'the real
    machinery', not a toy that trivially targets a number.  Returns β(t) plus the tail extraction."""
    rng = np.random.default_rng(seed + 4000)
    K = float(k0)
    D = max(float(k0) / float(beta_init), D_LOW)          # <-- sets the INITIAL β = K/D
    if vehicle == "lattice":
        PI, PJ, N = v2.lattice_neighbors(L)
        lat_state = (PI, PJ, N, 0.01 * rng.standard_normal(N))

    beta_t, keff_t, D_t, Iphi_t = [], [], [], []
    for _ in range(n_slow):
        # --- fast (rate a): REAL Langevin relaxation at fixed (K,D); measure coherence ---
        if vehicle == "plm":
            I_phi = fast_plm_measure_c(K, D, rng, m=m_plm, n_burn=n_fast_burn, n_sample=n_fast_sample)
        elif vehicle == "lattice":
            lat_state, I_phi = fast_lattice_measure_c(lat_state, K, D, rng,
                                                      n_burn=n_fast_burn, n_sample=n_fast_sample)
        else:
            raise ValueError(vehicle)

        # --- slow (rate b): CLR coherence-ascent on K (NO 2/π) ---
        K = clr_ascent(K, I_phi, r=r, eta=eta)

        # --- A9′ noise homeostat (LT-219): relax D toward d_base + π·K·Φ (NO 2/π in the agnostic path) ---
        if homeostat == "agnostic":
            noise_extra = a9_noise_homeostat_agnostic(K, I_phi)
        elif homeostat == "scrambled":
            noise_extra = a9_noise_homeostat_scrambled(K, I_phi, prefactor)
        elif homeostat == "planted":
            noise_extra = a9_noise_homeostat_planted(K, I_phi, thr_override)
        else:
            raise ValueError(homeostat)
        D_target = d_base + noise_extra
        D = D + rho_D * (D_target - D)
        D = max(D, D_LOW)

        beta_t.append(K / D if D > 0 else float("inf"))
        keff_t.append(K); D_t.append(D); Iphi_t.append(I_phi)

    beta_t = np.array(beta_t)
    ext = extract_convergence(beta_t)
    return {
        "beta_init": float(beta_init), "seed": seed, "homeostat": homeostat, "vehicle": vehicle,
        "prefactor": prefactor, "n_slow": n_slow,
        "beta_star": ext["beta_star"], "settled": ext["settled"],
        "tail_std": ext["tail_std"], "tail_drift": ext["tail_drift"],
        "K_final": keff_t[-1], "D_final": D_t[-1], "I_phi_final": Iphi_t[-1],
        "beta_final": float(beta_t[-1]),
        "traj_beta": [float(x) for x in beta_t[:: max(1, n_slow // 40)]],
        "traj_K": [float(x) for x in np.array(keff_t)[:: max(1, n_slow // 40)]],
        "traj_D": [float(x) for x in np.array(D_t)[:: max(1, n_slow // 40)]],
    }


# ============================================================================
# THE CONVERGENCE EXTRACTOR  +  THE FROZEN BOTH-WAY ADJUDICATOR
# ============================================================================
def extract_convergence(beta_t, tail_frac=TAIL_FRAC):
    """From a β(t) trajectory, extract the settled value β* (tail mean), whether it SETTLED (small tail
    drift AND small tail std — not drifting, not limit-cycling), and the diagnostics."""
    beta_t = np.asarray(beta_t, float)
    n = len(beta_t)
    if not np.isfinite(beta_t).all():
        return {"beta_star": float("nan"), "settled": False, "tail_std": float("inf"),
                "tail_drift": float("inf")}
    lo = int((1.0 - tail_frac) * n)
    tail = beta_t[lo:]
    beta_star = float(np.mean(tail))
    tail_std = float(np.std(tail))
    xs = np.arange(len(tail), dtype=float)
    if len(tail) >= 4:
        slope = float(np.polyfit(xs, tail, 1)[0])
        drift = abs(slope * len(tail))                    # total linear change across the tail window
    else:
        drift = float("inf")
    settled = bool(drift <= SETTLE_DRIFT_TOL and tail_std <= SETTLE_STD_TOL)
    return {"beta_star": beta_star, "settled": settled, "tail_std": tail_std, "tail_drift": drift}


def adjudicate_attractor(per_init, label=""):
    """FROZEN both-way classification over the DIVERSE-INIT ensemble (one homeostat arm).

    per_init: list of dicts with keys {beta_init, beta_star, settled}.
      ATTRACTOR-AT-2/π    : ALL settled AND init-independent (spread ≤ BASIN_SPREAD_TOL) AND
                            |β* − 2/π| ≤ TOL_2PI AND both-sides basin (an init<2/π and an init>2/π
                            both reach the common β*).
      ATTRACTOR-ELSEWHERE : ALL settled AND init-independent AND |β* − 2/π| > TOL_2PI.
      NO-ATTRACTOR        : not all settled, OR init-DEPENDENT finals (spread > BASIN_SPREAD_TOL)."""
    stars = np.array([p["beta_star"] for p in per_init], float)
    settled = [bool(p["settled"]) for p in per_init]
    inits = np.array([p["beta_init"] for p in per_init], float)
    all_settled = all(settled) and np.isfinite(stars).all()
    spread = float(np.nanmax(stars) - np.nanmin(stars)) if np.isfinite(stars).all() else float("inf")
    init_independent = spread <= BASIN_SPREAD_TOL
    common = float(np.mean(stars)) if np.isfinite(stars).all() else float("nan")
    dist_2pi = abs(common - TWO_OVER_PI) if math.isfinite(common) else float("inf")
    below = any(s and math.isfinite(st) and (i < TWO_OVER_PI) and abs(st - common) <= BASIN_SPREAD_TOL
                for s, st, i in zip(settled, stars, inits))
    above = any(s and math.isfinite(st) and (i > TWO_OVER_PI) and abs(st - common) <= BASIN_SPREAD_TOL
                for s, st, i in zip(settled, stars, inits))
    both_way = bool(below and above)

    if not all_settled or not init_independent:
        token = "NO-ATTRACTOR"
        why = (f"all_settled={all_settled} init_independent={init_independent} "
               f"(β* spread={spread:.3f} vs tol {BASIN_SPREAD_TOL}) — no single init-independent operating point")
    elif dist_2pi <= TOL_2PI and both_way:
        token = "ATTRACTOR-AT-2/π"
        why = (f"β*={common:.4f} (|Δ|={dist_2pi:.4f} ≤ {TOL_2PI}); init-independent (spread={spread:.3f}); "
               f"basin BOTH-SIDES (below&above 2/π both reach it) ⇒ EMERGENT")
    elif dist_2pi <= TOL_2PI and not both_way:
        token = "ATTRACTOR-AT-2/π(ONE-SIDED)"
        why = (f"β*={common:.4f} near 2/π but basin NOT proven both-sides (below={below} above={above})")
    else:
        token = "ATTRACTOR-ELSEWHERE"
        why = (f"β*={common:.4f} (|Δ|={dist_2pi:.4f} > {TOL_2PI}); init-independent (spread={spread:.3f}) "
               "— a single operating point, but NOT the marginality boundary")
    return {"label": label, "TOKEN": token, "why": why, "beta_star_common": common,
            "beta_star_spread": spread, "dist_2pi": dist_2pi, "both_way_basin": both_way,
            "all_settled": bool(all_settled), "per_init_beta_star": [float(x) for x in stars],
            "per_init_settled": settled, "per_init_beta_init": [float(x) for x in inits]}


# ============================================================================
# THE ANTI-SMUGGLING GREP GUARD (bidirectional, in code)
# ============================================================================
def _code_only(fn):
    """Return the EXECUTABLE tokens of a function with COMMENT and STRING/docstring tokens removed.
    NUMBER and NAME tokens SURVIVE — so a real smuggle (a literal `0.6366`, a `2.0/math.pi` expression,
    or a `tau_star`/`K_BKT` name used in the actual computation) is still caught, while explanatory
    prose (a docstring saying 'contains NO 2/π', or the doc filename 'TWO_OVER_PI_FINAL_STATUS') is
    exempt.  This is the faithful reading of 'the noise/homeostat CONTAINS no literal 2/π' = the code."""
    src = inspect.getsource(fn)
    fstring_mid = getattr(tokenize, "FSTRING_MIDDLE", None)
    drop = {tokenize.COMMENT, tokenize.STRING}
    if fstring_mid is not None:
        drop.add(fstring_mid)
    pieces = []
    try:
        for tok in tokenize.generate_tokens(io.StringIO(src).readline):
            if tok.type in drop:
                continue
            pieces.append(tok.string)
    except tokenize.TokenError:
        return src
    return " ".join(pieces)


def _scan(fn):
    code = _code_only(fn)
    hits = []
    for pat in FORBIDDEN_PATTERNS:
        for m in re.finditer(pat, code):
            hits.append((pat, m.group(0)))
    return hits


def grep_guard(verbose=True):
    """PARAMOUNT guard.  (A) the DYNAMICS path (agnostic homeostat + scrambled + CLR ascent + coupled
    stepper + von Mises fast layer) must contain NONE of the forbidden 2/π literals.  (B) the guard must
    TRIP on the planted positive control (proving detection works — not a vacuous pass)."""
    clean_fns = [a9_noise_homeostat_agnostic, a9_noise_homeostat_scrambled, clr_ascent,
                 run_coupled_loop, fast_plm_measure_c]
    dirty_fns = [_planted_tau_star, a9_noise_homeostat_planted]
    rep = {"clean_path": {}, "planted_path": {}}
    clean_ok = True
    for fn in clean_fns:
        hits = _scan(fn)
        rep["clean_path"][fn.__name__] = [{"pattern": p, "match": m} for p, m in hits]
        clean_ok = clean_ok and (len(hits) == 0)
        if verbose:
            print(f"    [clean] {fn.__name__:32s}: {'CLEAN' if not hits else 'DIRTY ' + str(hits)}")
    planted_trips = False
    for fn in dirty_fns:
        hits = _scan(fn)
        rep["planted_path"][fn.__name__] = [{"pattern": p, "match": m} for p, m in hits]
        planted_trips = planted_trips or (len(hits) > 0)
        if verbose:
            print(f"    [planted] {fn.__name__:30s}: {'TRIPS (good) ' + str([m for _, m in hits]) if hits else 'no-trip'}")
    passed = bool(clean_ok and planted_trips)
    rep.update({"clean_ok": bool(clean_ok), "planted_trips": bool(planted_trips), "passed": passed})
    if verbose:
        print(f"  [grep_guard] dynamics-path-clean={clean_ok}  detection-trips-on-planted={planted_trips} "
              f"=> {'PASS' if passed else 'FAIL'}")
    return passed, rep


# ============================================================================
# SMOKE
# ============================================================================
def _synth_beta(kind, beta_init, n=400, seed=0):
    """Synthetic β(t) with a KNOWN convergence SHAPE (for the extractor/adjudicator calibration).
      to_2pi     : exponential relax from β_init to 2/π       (⇒ ATTRACTOR-AT-2/π across inits)
      to_value   : exponential relax to a fixed 0.95          (⇒ ATTRACTOR-ELSEWHERE)
      to_init    : stays near β_init (init-dependent finals)  (⇒ NO-ATTRACTOR)
      random     : random walk (never settles)                (⇒ NO-ATTRACTOR)"""
    rng = np.random.default_rng(seed)
    t = np.arange(n)
    if kind == "to_2pi":
        target = TWO_OVER_PI
        b = target + (beta_init - target) * np.exp(-t / (n / 6.0)) + 0.003 * rng.standard_normal(n)
    elif kind == "to_value":
        target = 0.95
        b = target + (beta_init - target) * np.exp(-t / (n / 6.0)) + 0.003 * rng.standard_normal(n)
    elif kind == "to_init":
        b = beta_init + 0.003 * rng.standard_normal(n)
    elif kind == "random":
        b = beta_init + np.cumsum(0.02 * rng.standard_normal(n))
    else:
        raise ValueError(kind)
    return b


def smoke():
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    out = {"mode": "smoke"}
    print("=" * 96)
    print("ATTRACTOR-2/π [SMOKE] — machinery-real + grep-guard (both-ways) + extractor/adjudicator "
          "on synthetics")
    print("=" * 96)

    # [1] MACHINERY IS REAL --------------------------------------------------------------------------
    print("\n[1] machinery is real (frozen imports; von Mises ⟨cos⟩=R₀(β) exact; a short REAL loop moves β):")
    tau_ref = l2.R0_scalar(2.0 / math.pi)
    PI, _PJ, _N = v2.lattice_neighbors(L_SMOKE)
    # von Mises sampler reproduces R₀(β) (the Edge-Law object) — not a closed-form target, a real SDE
    rng = np.random.default_rng(7)
    cA = fast_plm_measure_c(1.0, 1.0, rng, m=2048, n_burn=200, n_sample=400)   # β=1 ⇒ R₀(1)=0.4464
    cB = fast_plm_measure_c(2.0, 1.0, rng, m=2048, n_burn=200, n_sample=400)   # β=2 ⇒ R₀(2)=0.6978
    vm_exact = (abs(cA - l2.R0_scalar(1.0)) < 0.03 and abs(cB - l2.R0_scalar(2.0)) < 0.03)
    real_imports = (abs(v2.DT - 0.01) < 1e-12 and len(PI) == 2 * L_SMOKE * L_SMOKE
                    and abs(tau_ref - 0.30320246) < 1e-6)
    lo = run_coupled_loop(0.40, 401, homeostat="agnostic", vehicle="plm", n_slow=60,
                          n_fast_burn=40, n_fast_sample=60, m_plm=256)
    hi = run_coupled_loop(1.20, 401, homeostat="agnostic", vehicle="plm", n_slow=60,
                          n_fast_burn=40, n_fast_sample=60, m_plm=256)
    moved = (math.isfinite(lo["beta_final"]) and math.isfinite(hi["beta_final"])
             and abs(lo["beta_final"] - 0.40) > 1e-3 and abs(hi["beta_final"] - 1.20) > 1e-3)
    real_ok = bool(real_imports and vm_exact and moved)
    print(f"    frozen imports (DT={v2.DT}, bonds={len(PI)}=2·{L_SMOKE}², R₀(2/π)={tau_ref:.8f}): "
          f"{'OK' if real_imports else 'FAIL'}")
    print(f"    von Mises ⟨cos⟩=R₀(β): β=1 sim {cA:.3f} vs R₀ {l2.R0_scalar(1.0):.3f}; "
          f"β=2 sim {cB:.3f} vs R₀ {l2.R0_scalar(2.0):.3f}  {'OK' if vm_exact else 'FAIL'}")
    print(f"    real loop moves β: init0.40→{lo['beta_final']:.4f}  init1.20→{hi['beta_final']:.4f}  "
          f"{'OK' if moved else 'FAIL'}")
    out["smoke1_machinery_real"] = {"real_imports": bool(real_imports), "vm_exact": bool(vm_exact),
                                    "loop_moved": bool(moved), "c_beta1": cA, "c_beta2": cB,
                                    "lo_beta_final": lo["beta_final"], "hi_beta_final": hi["beta_final"],
                                    "pass": real_ok}

    # [2] GREP GUARD — bidirectional -----------------------------------------------------------------
    print("\n[2] anti-smuggling grep-guard (dynamics-path CLEAN; detection TRIPS on planted control):")
    guard_ok, guard_rep = grep_guard(verbose=True)
    out["smoke2_grep_guard"] = guard_rep

    # [3] EXTRACTOR + ADJUDICATOR on synthetics — all three tokens FIRE, both-way reachable ----------
    print("\n[3] extractor + adjudicator on synthetics (all three tokens must fire):")

    def _adj(kind):
        per = []
        for bi in BETA_INITS:
            b = _synth_beta(kind, bi, seed=int(bi * 1000))
            e = extract_convergence(b)
            per.append({"beta_init": bi, "beta_star": e["beta_star"], "settled": e["settled"]})
        return adjudicate_attractor(per, label=kind)

    a_at = _adj("to_2pi")
    a_else = _adj("to_value")
    a_none_init = _adj("to_init")
    a_none_rand = _adj("random")
    for tag, a, expect in (("to_2pi", a_at, "ATTRACTOR-AT-2/π"),
                           ("to_value", a_else, "ATTRACTOR-ELSEWHERE"),
                           ("to_init", a_none_init, "NO-ATTRACTOR"),
                           ("random", a_none_rand, "NO-ATTRACTOR")):
        ok = a["TOKEN"] == expect
        print(f"    synth {tag:9s} -> {a['TOKEN']:26s} (expect {expect:20s}) {'OK' if ok else 'FAIL'}")
    tokens_ok = (a_at["TOKEN"] == "ATTRACTOR-AT-2/π" and a_else["TOKEN"] == "ATTRACTOR-ELSEWHERE"
                 and a_none_init["TOKEN"] == "NO-ATTRACTOR" and a_none_rand["TOKEN"] == "NO-ATTRACTOR")
    both_way_reachable = a_at["both_way_basin"] is True
    print(f"    all three tokens reachable: {'OK' if tokens_ok else 'FAIL'};  "
          f"both-way basin reachable on the AT synthetic: {'OK' if both_way_reachable else 'FAIL'}")
    out["smoke3_adjudicator"] = {"to_2pi": a_at["TOKEN"], "to_value": a_else["TOKEN"],
                                 "to_init": a_none_init["TOKEN"], "random": a_none_rand["TOKEN"],
                                 "tokens_ok": bool(tokens_ok), "both_way_reachable": bool(both_way_reachable),
                                 "at_detail": a_at["why"]}

    # [4] all three HOMEOSTAT arms + BOTH vehicles integrate a real loop finitely ---------------------
    print("\n[4] all homeostat arms + both vehicles integrate a real loop (finite β):")
    r_ag = run_coupled_loop(0.50, 402, homeostat="agnostic", vehicle="plm", n_slow=50,
                            n_fast_burn=40, n_fast_sample=60, m_plm=256)
    r_sc = run_coupled_loop(0.50, 402, homeostat="scrambled", vehicle="plm", prefactor=2.0, n_slow=50,
                            n_fast_burn=40, n_fast_sample=60, m_plm=256)
    r_pl = run_coupled_loop(0.50, 402, homeostat="planted", vehicle="plm", thr_override=_planted_tau_star(),
                            n_slow=50, n_fast_burn=40, n_fast_sample=60, m_plm=256)
    r_lat = run_coupled_loop(0.50, 402, homeostat="agnostic", vehicle="lattice", L=L_SMOKE, n_slow=20,
                             n_fast_burn=40, n_fast_sample=60)
    arms_ok = all(math.isfinite(x["beta_final"]) for x in (r_ag, r_sc, r_pl, r_lat))
    print(f"    plm/agnostic β_f={r_ag['beta_final']:.4f}  plm/scrambled(λ=2) β_f={r_sc['beta_final']:.4f}  "
          f"plm/planted(τ*) β_f={r_pl['beta_final']:.4f}  lattice/agnostic β_f={r_lat['beta_final']:.4f}  "
          f"{'OK' if arms_ok else 'FAIL'}")
    out["smoke4_arms"] = {"plm_agnostic": r_ag["beta_final"], "plm_scrambled2": r_sc["beta_final"],
                          "plm_planted": r_pl["beta_final"], "lattice_agnostic": r_lat["beta_final"],
                          "pass": bool(arms_ok)}

    out["smoke_pass"] = bool(real_ok and guard_ok and tokens_ok and both_way_reachable and arms_ok)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 96)
    print(f"SMOKE: machinery_real={real_ok} grep_guard={guard_ok} tokens={tokens_ok} "
          f"both_way={both_way_reachable} arms={arms_ok} -> "
          f"{'ALL PASS' if out['smoke_pass'] else 'FAIL'} ({out['runtime_seconds']}s)")
    print("=" * 96)
    with open(os.path.join(here, "attractor_2pi_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


# ============================================================================
# FROZEN CONSTANTS SNAPSHOT (for the results JSON)
# ============================================================================
def frozen_constants():
    return {"DT": DT, "R_STAR_imported": R_STAR, "k0_init": K0_INIT, "k_floor": K_FLOOR, "k_cap": K_CAP,
            "eta_K": ETA_K, "rho_D": RHO_D, "d_base": D_BASE, "d_low": D_LOW, "n_slow": N_SLOW,
            "m_plm": M_PLM, "n_fast_burn": N_FAST_BURN, "n_fast_sample": N_FAST_SAMPLE,
            "L_lattice": L_LATTICE, "beta_inits": BETA_INITS, "seeds": SEEDS,
            "tol_2pi": TOL_2PI, "basin_spread_tol": BASIN_SPREAD_TOL,
            "settle_drift_tol": SETTLE_DRIFT_TOL, "settle_std_tol": SETTLE_STD_TOL, "tail_frac": TAIL_FRAC,
            "scramble_prefactors": SCRAMBLE_PREFACTORS,
            "vehicle_primary": "plm (von Mises PLM ensemble; ⟨cos⟩=R₀(β) EXACT — the BandEdge object)",
            "vehicle_robust": "lattice (2D-XY; l2_precheck.fast_relax_and_measure_c, reused verbatim)",
            "noise_law": "LT-219 A9′: D = D_base + π·K·max(0,(I_φ − R₀_thr)/(1 − R₀_thr)); "
                         "AGNOSTIC R₀_thr = R₀(K_eff) [NO 2/π]",
            "ascent_law": "CLR: K̇ = η[R₀(K)·c − 2K/r] [KERNEL CLR.lean; NO 2/π]",
            "tokens": "ATTRACTOR-AT-2/π | ATTRACTOR-ELSEWHERE | NO-ATTRACTOR",
            "label": "L2 / T-PD dynamics ATTRACTOR test (bench-scale; both-way; NOT a proof of T-PD)"}


# ============================================================================
# VERDICT RUN (GATED — prereg committed CLEAN before launch)
# ============================================================================
def prereg_committed():
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.abspath(os.path.join(here, "..", ".."))     # foundation/
    path = os.path.join(root, PREREG)
    if not os.path.exists(path):
        return False, f"{PREREG} does not exist"
    try:
        tracked = subprocess.run(["git", "ls-files", "--error-unmatch", PREREG],
                                 cwd=root, capture_output=True, text=True)
        if tracked.returncode != 0:
            return False, f"{PREREG} is not git-tracked (commit it BEFORE launch)"
        dirty = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", PREREG],
                               cwd=root, capture_output=True, text=True)
        if dirty.stdout.strip():
            return False, f"{PREREG} has UNCOMMITTED changes (freeze it BEFORE launch)"
    except Exception as e:  # noqa: BLE001
        return False, f"git check failed: {e}"
    return True, "committed"


def run_verdict():
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    print("=" * 96)
    print("ATTRACTOR-2/π [VERDICT] — the frozen diverse-init grid (this IS the pre-registered run)")
    print("=" * 96)

    guard_ok, guard_rep = grep_guard(verbose=True)
    if not guard_ok:
        sys.exit("VERDICT ABORTED: the anti-smuggling grep-guard FAILED — the dynamics path is not "
                 "certified 2/π-free (or detection did not trip on the planted control). NO rows.")

    results = {"mode": "verdict", "frozen_constants": frozen_constants(), "grep_guard": guard_rep,
               "arms": {}, "robust": {}}

    def run_arm(homeostat, vehicle="plm", prefactor=None, thr_override=None, L=L_LATTICE, seeds=SEEDS):
        per_init, rows = [], []
        for bi in BETA_INITS:
            seed_rows = [run_coupled_loop(bi, s, homeostat=homeostat, vehicle=vehicle,
                         prefactor=prefactor, thr_override=thr_override, L=L) for s in seeds]
            beta_stars = [x["beta_star"] for x in seed_rows]
            settled = all(x["settled"] for x in seed_rows)
            bmean = float(np.mean(beta_stars))
            per_init.append({"beta_init": bi, "beta_star": bmean, "settled": bool(settled)})
            for x in seed_rows:
                rows.append({k: x[k] for k in ("beta_init", "seed", "homeostat", "vehicle", "prefactor",
                             "beta_star", "settled", "tail_std", "tail_drift", "beta_final",
                             "K_final", "D_final", "I_phi_final")})
            print(f"  [{homeostat}/{vehicle}] β_init={bi:.4f}: β*={bmean:.4f} settled={int(settled)} "
                  f"(seeds {', '.join(f'{b:.3f}' for b in beta_stars)})")
        adj = adjudicate_attractor(per_init, label=f"{homeostat}/{vehicle}")
        trajs = {f"{bi:.4f}": run_coupled_loop(bi, seeds[0], homeostat=homeostat, vehicle=vehicle,
                 prefactor=prefactor, thr_override=thr_override, L=L)["traj_beta"] for bi in BETA_INITS}
        return {"adjudication": adj, "per_init": per_init, "rows": rows, "traj_beta_by_init": trajs}

    # --- PRIMARY: the AGNOSTIC arm on the von Mises PLM vehicle (the verdict token) ---
    print("\n[PRIMARY] AGNOSTIC homeostat R₀_thr=R₀(K_eff) — NO 2/π  (von Mises PLM, 3 seeds, 5 diverse inits):")
    results["arms"]["agnostic_plm"] = run_arm("agnostic", vehicle="plm")
    print(f"  => {results['arms']['agnostic_plm']['adjudication']['TOKEN']}: "
          f"{results['arms']['agnostic_plm']['adjudication']['why']}")

    # --- CONTROL 1: PLANTED positive control (the DEPLOYED band-target — smuggle demonstrator) ---
    print("\n[CONTROL-planted] threshold τ*=R₀(2/π) (the DEPLOYED band-target):")
    results["arms"]["planted_plm"] = run_arm("planted", vehicle="plm", thr_override=_planted_tau_star())
    print(f"  => {results['arms']['planted_plm']['adjudication']['TOKEN']}: "
          f"{results['arms']['planted_plm']['adjudication']['why']}")

    # --- CONTROL 2: SCRAMBLED-π structure control (β* must MOVE with λ ⇒ not planted) ---
    for lam in SCRAMBLE_PREFACTORS:
        key = f"scrambled_{lam:g}_plm"
        print(f"\n[CONTROL-scrambled λ={lam:g}] agnostic threshold, DERIVED π→{lam:g} (β* must move):")
        results["arms"][key] = run_arm("scrambled", vehicle="plm", prefactor=lam)
        print(f"  => {results['arms'][key]['adjudication']['TOKEN']}  "
              f"β*={results['arms'][key]['adjudication']['beta_star_common']:.4f}")

    # --- ROBUSTNESS: the AGNOSTIC arm on the real 2D lattice (object-mismatch probe) ---
    print(f"\n[ROBUST] AGNOSTIC arm on the 2D-XY lattice (L={L_LATTICE}; bond coherence ≠ R₀(β)):")
    results["robust"]["agnostic_lattice"] = run_arm("agnostic", vehicle="lattice", L=L_LATTICE)
    print(f"  => {results['robust']['agnostic_lattice']['adjudication']['TOKEN']}")

    # --- headline ---
    ag = results["arms"]["agnostic_plm"]["adjudication"]
    pl = results["arms"]["planted_plm"]["adjudication"]
    scr = {k: results["arms"][k]["adjudication"]["beta_star_common"]
           for k in results["arms"] if k.startswith("scrambled")}
    not_planted = any(math.isfinite(v) and abs(v - TWO_OVER_PI) > TOL_2PI for v in scr.values())
    results["headline"] = {
        "AGNOSTIC_TOKEN": ag["TOKEN"], "agnostic_beta_star": ag["beta_star_common"],
        "PLANTED_TOKEN": pl["TOKEN"], "planted_beta_star": pl["beta_star_common"],
        "scrambled_beta_stars": scr, "target_2_over_pi": TWO_OVER_PI,
        "not_planted_demonstrated": bool(not_planted),
        "lattice_robust_token": results["robust"]["agnostic_lattice"]["adjudication"]["TOKEN"],
        "reading": ("AGNOSTIC/plm token is the verdict; SCRAMBLED β* moving with λ confirms the emergent "
                    "point tracks derived structure (not planted); lattice arm probes object-mismatch survival.")}
    results["runtime_seconds"] = round(time.time() - t0, 1)

    print("\n" + "=" * 96)
    print(f"FROZEN VERDICT (AGNOSTIC/plm, the token that counts): {ag['TOKEN']}")
    print(f"  agnostic β* = {ag['beta_star_common']:.4f}  vs 2/π = {TWO_OVER_PI:.4f}")
    print(f"  planted control = {pl['TOKEN']} (β*={pl['beta_star_common']:.4f}); scrambled β* = {scr}; "
          f"not-planted demonstrated = {not_planted}")
    print(f"  ({results['runtime_seconds']}s)")
    print("=" * 96)
    with open(os.path.join(here, "attractor_2pi_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    print(f"wrote {os.path.join(here, 'attractor_2pi_results.json')}")
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + grep-guard + adjudicator (fast); NOT the verdict")
    ap.add_argument("--run", action="store_true", help="the frozen diverse-init verdict (GATED)")
    ap.add_argument("--confirm-verdict", action="store_true")
    args = ap.parse_args()

    if args.smoke or not args.run:
        smoke()
        return
    if not args.confirm_verdict:
        sys.exit("VERDICT RUN GATED: requires --confirm-verdict AND the prereg "
                 f"({PREREG}) git-committed CLEAN BEFORE launch.")
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"VERDICT RUN GATED: {why}")
    run_verdict()


if __name__ == "__main__":
    main()
