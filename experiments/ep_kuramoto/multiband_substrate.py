#!/usr/bin/env python3
"""
THE MULTI-BAND SUBSTRATE TEST — do CO-LOCATED per-oscillator PHASE BANDS buy (Q1) separable-coordinate
CAPACITY and (Q2) a VALUE-TRANSFORM channel that the SAME degrees-of-freedom spent on MORE SITES cannot?

BUILD + SMOKE + GATE ONLY.  The verdict grid is GATED: --run REFUSES until the prereg is git-committed
clean (house idiom prereg_committed(), copied from deep_substrate.py:829 / edge_memory_v2 / flash_routing).
SMOKE proves the machinery + the fairness asserts (matched DOF + matched coupling-budget IN CODE) + the
metric PRE-CERTIFICATION (positive control detects planted structure, negative control does NOT, AND the
frozen Q2 adjudicator is proven REACHABLE on planted transforms — the hard gate that avoids the program's
recurring METRIC-SHAPE TRAP) + the causal control + both-way adjudicators (all 7 frozen tokens fire on
synthetics: Q1 4-way incl. UNRESOLVED, Q2 3-way).  No token in smoke.  DO NOT FIRE the verdict.

------------------------------------------------------------------------------------------------
THE RECOVERED THREAD.  The archived engine (apr66/apr67; PARADIGM_HANDOFF_2026_05_05_COMPREHENSIVE.md:164
"Multi-band L0/L1 (apr66/apr67): 3 bands geometric offsets on S^1") carried 3 phase-bands per oscillator,
but multi-band was NEVER FAIRLY TESTED: the apr64-76 retrospective (SESSION_HANDOFF_2026_04_30.md:11,18)
found every variation "settled within 1% on PPL — the metric was structurally insensitive… L1 lives in
directions PPL doesn't measure."  Same failure shape as the routing transport-ruler and the deep-substrate
gap-instrument (DEEP_SUBSTRATE_DIAGNOSIS_2026-07-08.md: the eigenGAP closed as ~1/L while the depth was
fully imprinted).  Avoided here BY CONSTRUCTION: EVERY metric must pass a positive control proving it CAN
register band structure BEFORE it scores anything (§E metric pre-certification, hard gate).

THE TWO QUESTIONS (both-way frozen tokens; §F):
  Q1 CAPACITY.  Per-oscillator bands are an ADDRESSING axis ORTHOGONAL to NPD depth (bands raise the
     per-site base; nesting raises the exponent).  The fairness crux: K=3 bands on N sites have 3N phase
     DOF, so the ONLY fair null is MATCHED TOTAL DOF (N sites x 3 bands  vs  3N sites x 1 band, same
     coupling budget).  Frozen question: does CO-LOCATED band structure (bands sharing a site, coupled
     cross-band) buy separable-coordinate capacity that the same DOF spent on MORE SITES does not?
       BANDS-BUY-CAPACITY        : co-located bands raise the confusion-knee vs the matched-DOF site null.
       BANDS-EQUIVALENT-TO-SITES : co-location is nothing special (the HONEST null) — knees within margin.
       BANDS-HURT                : co-located bands LOWER the knee.
       UNRESOLVED                : the knee is pinned at a P-grid end-point for >=1 arm (confusion onset
                                   NOT observed inside the grid) => the ratio is blind (P3 interior guard).
  Q2 VALUE-TRANSFORM.  The attention-correspondence prereg (ATTENTION_CORRESPONDENCE_PREREG_2026-07-05.md
     :127-133) marks break B3: the value projection W_V has NO lattice analog in a single-band substrate
     — "W_V acquires a lattice analog ONLY in a multi-band / multi-harmonic substrate, where it becomes a
     cross-band mixing / gain matrix" (:129-130), and PARTIAL->CORRESPONDENCE-SUPPORTED requires exactly
     this (:333-335).  Test: can structured CROSS-BAND coupling (the n:m theta-gamma cross-frequency-
     coupling form, K_x cos(n theta^a - m theta^b - phi_ab); bio-anchor Giraud & Poeppel 2012,
     bibliography.md:390-393; Canolty et al. 2006 theta-gamma CFC, bibliography.md:42-43) carry content
     clamped in band a to a NON-IDENTITY transformed completion read in band b, where a single-band
     substrate with matched DOF provably cannot?
       CROSS-BAND-TRANSFORM-WORKS: band-b tracks the n:m map of band-a (fid_T high, fid_identity low) AND
                                   the matched-DOF single-band control is at chance (B3's "unless" holds).
       NO-TRANSFORM              : band-b does not track the transform (fid_T at chance) — B3 stands.
       TRIVIAL-COPY              : band-b is an identity/copy of band-a (fid_identity high) — the VOID guard.

THEORY ANCHORS (verified on disk, cited file:line):
  * nested-torus / tier picture: a phase-locked cluster => one collective circle coordinate; k clusters
    => a T^k slow manifold; NPD counts the nested spectral/coherence tiers (clusters-within-clusters)
    (NestedDepth.lean:5-6; NPD_COMPLETE_2026-07-07.md:382 "NPD_spec>=2 means the K-graph carries >=2
    separable tiers", :394 integer-labeled classes => d' jump).
  * the eigenVECTOR tier-recovery gate (scale-robust where the eigenGAP is not) — the deep-substrate
    erratum idiom, imported READ-ONLY (deep_substrate.py:302 _low_evecs_sparse, :311 _recovery_acc;
    DEEP_SUBSTRATE_DIAGNOSIS_2026-07-08.md:175-204 recovery 1.000 @ L=96, finest tier 0.904).
  * m^D capacity counting (m = per-circle resolution from the phase-noise floor; D = effective circle-
    dimensions from bands x depth) is [CONJECTURE-ours] — the CTX flags it un-derived; tiered HYPOTHESIS
    here, never scored as a claim.  The capacity LAW should predict WHERE recovery degrades (the knee).

REUSE (import-and-rebind, NO fork; the shared harness modules are NEVER edited):
  em = edge_memory_v2   (em.grad_H_bonds within-band XY gradient; em.DT/D_FIXED/K_ANNEAL_START; VERBATIM)
  ds = deep_substrate   (ds._low_evecs_sparse / ds._recovery_acc — the eigvec tier-recovery idiom, READ-ONLY)

Run:  python3 multiband_substrate.py            # SMOKE (default): machinery + guards + pre-cert + adjudicators
      python3 multiband_substrate.py --run --confirm-verdict   # GATED verdict (refuses until prereg committed)
"""

import argparse
import hashlib
import json
import math
import os
import subprocess
import sys
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_EP_VEHICLE = os.path.normpath(os.path.join(_HERE, "..", "ep_vehicle"))
for p in (_HERE, _EP_VEHICLE):
    if p not in sys.path:
        sys.path.insert(0, p)

import edge_memory_v2 as em          # within-band XY gradient + EM constants (VERBATIM; never edited)
import deep_substrate as ds          # eigvec tier-recovery idiom (ds._low_evecs_sparse/_recovery_acc; READ-ONLY)

# The prereg this rig instantiates (the GATE TARGET).  --run REFUSES until it is committed clean.
# Reconciled 2026-07-08 (referee P1): repointed to the prereg's ACTUAL on-disk path (was the build agent's
# guessed name MULTIBAND_SUBSTRATE_PREREG_...; the D-agent's assigned path is MULTIBAND_PREREG_...).  Same
# document — only the filename differed.  The prereg on disk WINS on any conflict.
PREREG = "docs/MULTIBAND_PREREG_2026-07-08.md"

# ============================================================================
# FROZEN CONSTANTS (all [DESIGN-CHOICE] unless noted; frozen BEFORE any scoring run)
# ============================================================================
# --- the band lattice ---
K_BANDS = 3                          # bands per oscillator (the apr66/apr67 "3 bands"; PARADIGM_HANDOFF:164)
K_WITHIN = 0.90                      # within-band XY bond coupling (rc.K_CRIT / em QLRO-edge operating point)
K_X = 2.40                           # cross-band CFC coupling (strong enough to carry the transform vs
#                                      within-band on the read band; pre-certified in §E)
K_WITHIN_READ = 0.15                 # within-band coupling on the READ band during the value-transform test:
#                                      the OUTPUT band is GAIN-DRIVEN by the cross-band mixing (Nunley's
#                                      value-gate, B3 :129-131), not by its own lateral self-organisation.
# --- the n:m cross-frequency-coupling map (theta-gamma form; Canolty 2006 bibliography.md:42-43) ---
N_CFC = 2                            # n: band-a harmonic (frequency MULTIPLICATION 2:1 => a genuine
M_CFC = 1                            #   NON-IDENTITY transform; m=1 avoids the sub-harmonic 2-fold
#                                      degeneracy that m>1 introduces — a legitimacy/void guard).
PHI_CFC = 0.40                       # cross-band phase offset phi_ab (fixed; makes the identity read even
#                                      less likely — strengthens the void guard).  T(x) = wrap(n*x - phi)/m.
CFC_PAIRS = "consecutive"           # CFC on consecutive band pairs (0->1->2): the delta->theta->gamma
#                                      nesting ladder (Giraud & Poeppel bibliography.md:390-393).

# --- fairness (matched DOF + matched coupling-budget; asserted IN CODE, §B) ---
BUDGET_TOL = 1e-9                    # |budget_single - budget_multi| / budget_multi < this (machine-fair)

# --- dynamics (Euler-Maruyama; VERBATIM em convention) ---
DT = em.DT                           # 0.01
D_FIXED = em.D_FIXED                 # 1.0 (noise strength)
K_ANNEAL_START = em.K_ANNEAL_START   # 0.30 (graded anneal INTO order)

# --- Q1 capacity (oscillator associative-memory confusion knee) ---
TAU_RECALL = 0.80                    # a pattern counts RECOVERED if overlap m_p >= this AND argmax over
#                                      patterns == p (no confusion).
RECALL_MARGIN = 0.10                 # A0 anti-cheat: settled overlap must beat the CORRUPTED-CUE overlap
#                                      by >= this (else the recall is echoing the cue, not recalling).
CUE_CORRUPT_FRAC = 0.50             # fraction of oscillators randomized in the recall cue (binary cue =>
#                                      cue overlap ~0.50, clearly SUB-threshold; genuine recall must CROSS
#                                      TAU_RECALL the cue itself does not — the A0 echo anti-cheat).
STORE_PER_OSC = 10.0                 # per-oscillator Hebbian storage budget.  c_store = STORE_PER_OSC*D/
#                                      (2*n_bonds) => BOTH the total storage MASS (=STORE_PER_OSC*D/2) AND
#                                      the mean per-oscillator drive (=STORE_PER_OSC) are MATCHED across
#                                      arms (D matched, §B).  Capacity then measures ONLY how the identical
#                                      coupling budget is ROUTED — the co-located-band topology (MB) vs the
#                                      more-sites topology (SB).  [DESIGN-CHOICE: capacity probes the
#                                      ADDRESSING topology; the geometric K magnitudes drive the Q2 value
#                                      channel, not Q1 — so recall runs on the storage coupling alone.]
KNEE_RECOVERY_FLOOR = 0.50           # confusion knee = largest P with mean-recovery >= this.

# --- Q2 value-transform fidelity thresholds (frozen both-way margins) ---
FID_HI = 0.70                        # "high" fidelity (well above the ~1/sqrt(D) PLV chance floor).
FID_LO = 0.30                        # "chance/low" fidelity band.
FID_MARGIN = 0.25                    # Q2 WORKS margin (referee P2 fix): band-b must track the n:m map BETTER
#                                      than a copy by >= this, i.e. (fid_T - fid_id) >= FID_MARGIN.  WHY a
#                                      margin and not absolute fid_id<=FID_LO: the n:m map is partially
#                                      correlated with IDENTITY on a spatially-coherent content field
#                                      (fid_id reduces to the field's own order parameter ~0.5 EVEN FOR AN
#                                      EXACT transform), so the old absolute-fid_id gate was UNREACHABLE by a
#                                      perfect transform (pre-cert: exact fid_id=0.496 > FID_LO).  Pinned
#                                      from the pre-cert plants: the EXACT transform gives margin ~0.50
#                                      (fid_T 1.000 - fid_id 0.496), an IDENTITY copy gives margin ~0 (or
#                                      negative; fid_id~1); 0.25 sits cleanly between (~2x below the
#                                      exact-transform margin, well above the copy margin).

# --- eigvec tier-recovery pre-cert (imported idiom) ---
EIGVEC_TAU_REC = ds.NPD_EIGVEC_TAU_REC   # 0.85 (the deep-substrate gate threshold, reused)

# --- seeds (fresh, deterministic; no hash()) ---
SEEDS = [101, 102, 103]

# --- scales (smoke tiny <2 min; verdict frozen) ---
L_SMOKE = 4                          # multi-band torus side (N=16, K=3 => D=48 oscillators)
L_VERDICT = 12                       # multi-band torus side (N=144, K=3 => D=432)
N_ANNEAL_SMOKE, N_BURN_SMOKE, N_RELAX_SMOKE = 300, 300, 400
N_ANNEAL_VERDICT, N_BURN_VERDICT, N_RELAX_VERDICT = 4000, 4000, 6000
CAP_PGRID_SMOKE = [1, 2, 3, 5, 8]
CAP_PGRID_VERDICT = [1, 2, 4, 8, 16, 24, 32, 48, 64]

ARMS = ("MB", "SB")                  # MB = co-located multi-band; SB = matched-DOF single-band site null


# ============================================================================
# §A THE K-BAND LATTICE — geometry + dynamics (NEW; owned here)
# ============================================================================
def torus_neighbors(Lr, Lc):
    """4-nearest-neighbour bond list on an Lr x Lc periodic torus (each undirected bond once).  Generalises
    em.lattice_neighbors (square-only) to a RECTANGLE, so the matched-DOF single-band null can be a
    (K*L) x L torus with exactly K*L^2 sites.  Reduces to em.lattice_neighbors when Lr==Lc."""
    PI, PJ = [], []
    for r in range(Lr):
        for c in range(Lc):
            i = (r % Lr) * Lc + (c % Lc)
            PI.append(i); PJ.append((r % Lr) * Lc + ((c + 1) % Lc))       # right (x-bond)
            PI.append(i); PJ.append(((r + 1) % Lr) * Lc + (c % Lc))       # down  (y-bond)
    return np.array(PI, dtype=int), np.array(PJ, dtype=int), Lr * Lc


def build_multiband(L, K=K_BANDS, k_within=K_WITHIN, k_x=K_X):
    """The CO-LOCATED multi-band substrate: N = L*L sites, each carrying K phase bands.  Within-band bonds
    = the standard XY torus bonds (SAME (PI,PJ) reused for every band).  Cross-band bonds = at the SAME
    site, the n:m CFC form K_x cos(n theta^a - m theta^b - phi) on CONSECUTIVE band pairs (0-1, 1-2, ...).
    Returns a spec dict (no dynamics)."""
    PI, PJ, N = torus_neighbors(L, L)
    n_within_bonds = K * len(PI)                       # K bands x (2N torus bonds)
    n_cross_bonds = (K - 1) * N                        # consecutive band pairs, one per site per pair
    budget = n_within_bonds * abs(k_within) + n_cross_bonds * abs(k_x)
    dof = K * N
    return {"kind": "MB", "L": L, "K": K, "N": N, "dof": dof,
            "PI": PI, "PJ": PJ, "k_within": k_within, "k_x": k_x,
            "n_within_bonds": n_within_bonds, "n_cross_bonds": n_cross_bonds,
            "n_bonds": n_within_bonds + n_cross_bonds, "budget": budget}


def build_singleband_matched(L, K=K_BANDS, k_within=K_WITHIN, k_x=K_X):
    """The MATCHED-DOF single-band null: K*L^2 sites on a (K*L) x L torus, ONE band.  Same total DOF
    (K*L^2) as the multi-band arm.  Its single per-bond coupling k_single is SET so the total
    bond-count x |K| BUDGET equals the multi-band arm's (the frozen fairness rule) — the extra DOF are
    spent on MORE SITES, not co-located bands.  Returns a spec dict."""
    Lr, Lc = K * L, L
    PI, PJ, N = torus_neighbors(Lr, Lc)                # N = K*L^2, 2N bonds
    mb = build_multiband(L, K, k_within, k_x)
    n_bonds = len(PI)
    k_single = mb["budget"] / n_bonds                  # BUDGET-MATCH: n_bonds * k_single == mb.budget
    budget = n_bonds * abs(k_single)
    return {"kind": "SB", "L": L, "K": K, "N": N, "dof": N, "Lr": Lr, "Lc": Lc,
            "PI": PI, "PJ": PJ, "k_within": k_single, "k_x": 0.0,
            "n_within_bonds": n_bonds, "n_cross_bonds": 0, "n_bonds": n_bonds,
            "k_single": k_single, "budget": budget}


def cross_pairs(K):
    """Consecutive band pairs (a, b=a+1) — the CFC ladder."""
    return [(a, a + 1) for a in range(K - 1)]


def _wrap(x):
    return (x + math.pi) % (2.0 * math.pi) - math.pi


def cfc_transform(x, n=N_CFC, m=M_CFC, phi=PHI_CFC):
    """The n:m map band-a -> band-b fixed point: from sin(n*x - m*y - phi)=0 => y = (n*x - phi)/m
    (principal branch).  T(x) = wrap((n*x - phi)/m)."""
    return _wrap((n * x - phi) / m)


# --- multi-band gradient + settle ---
def mb_grad(theta, spec, band_kw=None):
    """dH/dtheta for the multi-band field theta shape (K, N).  Within-band: em.grad_H_bonds per band
    (VERBATIM), coupling band_kw[k] (defaults to spec['k_within'] for every band).  Cross-band CFC on
    consecutive pairs: for Delta = n*th^a - m*th^b - phi, dH/dth^a += k_x*n*sin(Delta),
    dH/dth^b += -k_x*m*sin(Delta)."""
    K, N = theta.shape
    PI, PJ, kx = spec["PI"], spec["PJ"], spec["k_x"]
    if band_kw is None:
        band_kw = [spec["k_within"]] * K
    g = np.empty_like(theta)
    for k in range(K):
        g[k] = em.grad_H_bonds(theta[k], PI, PJ, N, band_kw[k])
    for (a, b) in cross_pairs(K):
        delta = N_CFC * theta[a] - M_CFC * theta[b] - PHI_CFC
        s = kx * np.sin(delta)
        g[a] += N_CFC * s
        g[b] += -M_CFC * s
    return g


def mb_settle(spec, seed, n_anneal, n_burn, n_relax, clamp=None, band_kw=None):
    """Settle the multi-band field with graded anneal (ramp within-band from K_ANNEAL_START) + burn + relax
    (Euler-Maruyama, em discipline).  `clamp` = dict {band_index: theta_vec} held FIXED each step (the
    value-transform clamp).  `band_kw` = per-band within-band coupling (defaults to spec['k_within']);
    used to GAIN-DOWN the read band in the value-transform test.  Returns theta (K, N)."""
    K, N = spec["K"], spec["N"]
    if band_kw is None:
        band_kw = [spec["k_within"]] * K
    rng = np.random.default_rng(seed + 700)
    theta = rng.uniform(-math.pi, math.pi, size=(K, N))
    if clamp:
        for k, v in clamp.items():
            theta[k] = v
    noise = math.sqrt(2.0 * D_FIXED * DT)

    def step(kw_scale):
        nonlocal theta
        # ramp within-band by kw_scale; cross-band held at full (it carries the map)
        g = mb_grad(theta, spec, band_kw=[kw * kw_scale for kw in band_kw])
        theta = theta - g * DT + noise * rng.standard_normal((K, N))
        if clamp:
            for k, v in clamp.items():
                theta[k] = v

    for s in range(n_anneal):
        frac = (s + 1) / max(n_anneal, 1)
        kw_scale = K_ANNEAL_START / max(K_WITHIN, 1e-9) + frac * (1.0 - K_ANNEAL_START / max(K_WITHIN, 1e-9))
        step(kw_scale)
    for _ in range(n_burn):
        step(1.0)
    for _ in range(n_relax):
        step(1.0)
    return theta


# --- generic single-band graph settle (for the capacity read: both arms as bond graphs) ---
def graph_settle(n_osc, bond_i, bond_j, k_bond, seed, n_anneal, n_burn, n_relax, theta0=None,
                 clamp_mask=None, anneal=True):
    """Settle a single-band phase field on an arbitrary bond graph (Euler-Maruyama).  k_bond = per-bond
    coupling (scalar or array).  `clamp_mask` (bool, len n_osc) holds those oscillators at theta0.
    `anneal=False` => pure gradient DESCENT from theta0 at full coupling (no disorder ramp) — used by
    associative RECALL, which must fall from the CUE, not be re-randomised.  Used by the CAPACITY read
    (both arms as bond graphs) and the single-band transform control."""
    rng = np.random.default_rng(seed + 700)
    theta = rng.uniform(-math.pi, math.pi, size=n_osc) if theta0 is None else theta0.copy()
    noise = math.sqrt(2.0 * D_FIXED * DT)
    kb = np.asarray(k_bond, dtype=float)

    def step(scale):
        nonlocal theta
        s = (kb * scale) * np.sin(theta[bond_i] - theta[bond_j])
        g = np.zeros(n_osc)
        np.add.at(g, bond_i, s)
        np.add.at(g, bond_j, -s)
        theta = theta - g * DT + noise * rng.standard_normal(n_osc)
        if clamp_mask is not None:
            theta[clamp_mask] = theta0[clamp_mask]

    if anneal:
        for a in range(n_anneal):
            step(K_ANNEAL_START + (1.0 - K_ANNEAL_START) * (a + 1) / max(n_anneal, 1))
    for _ in range(n_burn):
        step(1.0)
    for _ in range(n_relax):
        step(1.0)
    return theta


# ============================================================================
# §B FAIRNESS GUARDS — matched DOF + matched coupling budget (asserted IN CODE)
# ============================================================================
def assert_fairness(L, verbose=True):
    """The frozen fairness crux, numerically asserted: (G-DOF) the multi-band arm (N sites x K bands) and
    the single-band null (K*L^2 sites x 1 band) have IDENTICAL total phase-DOF; (G-BUDGET) their total
    bond-count x |K| coupling budgets are equal to machine tolerance; (G-SIGN) all couplings > 0.
    Returns (all_pass, report)."""
    mb = build_multiband(L)
    sb = build_singleband_matched(L)
    dof_ok = (mb["dof"] == sb["dof"])
    budget_rel = abs(sb["budget"] - mb["budget"]) / max(mb["budget"], 1e-12)
    budget_ok = budget_rel < BUDGET_TOL
    sign_ok = (mb["k_within"] > 0 and mb["k_x"] > 0 and sb["k_within"] > 0)
    report = {"L": L, "K": K_BANDS,
              "MB": {"N_sites": mb["N"], "bands": mb["K"], "dof": mb["dof"], "n_bonds": mb["n_bonds"],
                     "n_within": mb["n_within_bonds"], "n_cross": mb["n_cross_bonds"],
                     "k_within": mb["k_within"], "k_x": mb["k_x"], "budget": mb["budget"]},
              "SB": {"N_sites": sb["N"], "bands": 1, "dof": sb["dof"], "n_bonds": sb["n_bonds"],
                     "torus": [sb["Lr"], sb["Lc"]], "k_single": sb["k_single"], "budget": sb["budget"]},
              "G_DOF_pass": bool(dof_ok), "G_BUDGET_pass": bool(budget_ok), "budget_rel_err": float(budget_rel),
              "G_SIGN_pass": bool(sign_ok)}
    report["all_pass"] = bool(dof_ok and budget_ok and sign_ok)
    if verbose:
        print(f"    MB: {mb['N']} sites x {mb['K']} bands = {mb['dof']} DOF, {mb['n_bonds']} bonds "
              f"({mb['n_within_bonds']} within + {mb['n_cross_bonds']} cross), budget={mb['budget']:.6f}")
        print(f"    SB: {sb['N']} sites x 1 band = {sb['dof']} DOF ({sb['Lr']}x{sb['Lc']} torus), "
              f"{sb['n_bonds']} bonds, k_single={sb['k_single']:.6f}, budget={sb['budget']:.6f}")
        print(f"    -> G-DOF(matched)={dof_ok}  G-BUDGET(rel_err={budget_rel:.2e}<{BUDGET_TOL})={budget_ok}  "
              f"G-SIGN={sign_ok}: {'PASS' if report['all_pass'] else 'CHECK'}")
    return report["all_pass"], report


# ============================================================================
# §B.2 CAUSAL CONTROL — cross-band moves band-b iff K_x > 0
# ============================================================================
def causal_control(L, seed, n_anneal, n_burn, n_relax):
    """Clamp band-a to a spatial pattern, settle, read band-b; repeat with a DIFFERENT band-a pattern.
    band-b OUTPUTS differ (response>0) iff the cross-band channel is live.  With K_x=0 the band-b outputs
    are independent of band-a (response ~ 0).  response = 1 - PLV(theta_b[patA] - theta_b[patA'])."""
    mb = build_multiband(L)
    rng = np.random.default_rng(seed + 11)
    N = mb["N"]
    # two smooth-ish band-a patterns (low spatial frequency so within-band coupling doesn't fight the map)
    patA = _smooth_field(L, rng)
    patAp = _smooth_field(L, rng)

    def band_b_out(spec):
        tb1 = mb_settle(spec, seed, n_anneal, n_burn, n_relax, clamp={0: patA})[1]
        tb2 = mb_settle(spec, seed, n_anneal, n_burn, n_relax, clamp={0: patAp})[1]
        return 1.0 - abs(np.mean(np.exp(1j * (tb1 - tb2))))

    resp_on = band_b_out(mb)
    mb0 = build_multiband(L, k_x=0.0)
    resp_off = band_b_out(mb0)
    passed = bool(resp_on > 0.15 and resp_off < 0.05)
    return {"response_Kx_on": float(resp_on), "response_Kx_off": float(resp_off),
            "causal_pass": passed}


def _smooth_field(L, rng):
    """A low-spatial-frequency phase field on the L x L torus (few Fourier modes) so a per-site pattern
    survives within-band XY coupling — the substrate on which a genuine content-transform is legible."""
    field = np.zeros((L, L))
    for _ in range(3):
        kx, ky = rng.integers(0, 2, size=2)            # modes 0/1 only (smooth)
        ph = rng.uniform(0, 2 * math.pi)
        amp = rng.uniform(0.5, 1.5)
        rr, cc = np.meshgrid(np.arange(L), np.arange(L), indexing="ij")
        field += amp * np.cos(2 * math.pi * (kx * rr + ky * cc) / L + ph)
    return _wrap(field.ravel())


# ============================================================================
# §C Q1 CAPACITY INSTRUMENTS
# ============================================================================
# ---- (i) planted multi-cluster imprint + (ii) eigenVECTOR tier-recovery (ds idiom, READ-ONLY) ----
def eigvec_recovery(spec, labels_true, q, seed=0):
    """Import-and-reuse the deep-substrate eigvec tier-recovery gate (READ-ONLY): spectral-clustering on
    the q lowest K-Laplacian eigenVECTORS, Hungarian-matched to labels_true.  1.0 = perfect recovery,
    1/q = chance.  Scale-robust where the eigenGAP is not (DEEP_SUBSTRATE_DIAGNOSIS_2026-07-08.md:175-204).
    Operates on the arm's WITHIN-band bond graph (the addressing topology)."""
    PI, PJ = spec["PI"], spec["PJ"]
    N = spec["N"] if spec["kind"] == "SB" else spec["N"]
    kw = spec["k_within"]
    K = np.full(len(PI), float(kw))
    _, V = ds._low_evecs_sparse(PI, PJ, K, N, q)
    return ds._recovery_acc(V, labels_true, q, seed=seed)


def planted_clusters(spec, nblk, rng):
    """Plant an nblk-cluster partition into the arm's within-band bond graph by re-weighting intra-cluster
    bonds UP (mean preserved).  Returns (spec_planted, labels).  For MB the partition is over sites (the
    within-band topology); the eigvec read then certifies the substrate CAN register planted structure."""
    PI, PJ, N = spec["PI"], spec["PJ"], spec["N"]
    if spec["kind"] == "MB":
        L = spec["L"]
        lab = ds.hier_labels(L, int(round(math.sqrt(nblk))))
    else:
        lab = (np.arange(N) * nblk // N).astype(int)   # contiguous blocks on the (K*L)xL torus
    kw = spec["k_within"]
    Kb = np.where(lab[PI] == lab[PJ], 40.0 * kw, kw).astype(float)
    Kb *= (kw / Kb.mean())                              # mean-preserve
    planted = dict(spec); planted["K_bonds"] = Kb; planted["labels"] = lab
    return planted, lab


def eigvec_recovery_planted(planted, q, seed=0):
    PI, PJ, N = planted["PI"], planted["PJ"], planted["N"]
    _, V = ds._low_evecs_sparse(PI, PJ, planted["K_bonds"], N, q)
    return ds._recovery_acc(V, planted["labels"], q, seed=seed)


# ---- (iii) the pattern-capacity read: plant P patterns, sweep P, find the confusion knee ----
def _arm_bond_graph(spec):
    """Express an arm as a flat oscillator bond graph for the associative-memory capacity read.  MB:
    D=K*N oscillators o=k*N+i; bonds = within-band (per band, coupling k_within) + cross-band 1:1
    (consecutive pairs, coupling k_x).  [DESIGN-CHOICE: the capacity graph uses 1:1 storage on ALL bonds
    — capacity is the ADDRESSING/connectivity axis; the n:m harmonic is the Q2 value-channel, not Q1.]
    SB: D=N oscillators; bonds = the torus bonds (coupling k_single).  Both budget-matched (§B)."""
    if spec["kind"] == "MB":
        K, N, PI, PJ = spec["K"], spec["N"], spec["PI"], spec["PJ"]
        D = K * N
        bi, bj, kb = [], [], []
        for k in range(K):                             # within-band
            bi.append(PI + k * N); bj.append(PJ + k * N)
            kb.append(np.full(len(PI), spec["k_within"]))
        for (a, b) in cross_pairs(K):                  # cross-band 1:1
            sites = np.arange(N)
            bi.append(sites + a * N); bj.append(sites + b * N)
            kb.append(np.full(N, spec["k_x"]))
        return D, np.concatenate(bi), np.concatenate(bj), np.concatenate(kb)
    else:
        return spec["N"], spec["PI"], spec["PJ"], np.full(len(spec["PI"]), spec["k_single"])


def capacity_knee(spec, P_grid, seed, n_anneal, n_burn, n_relax, tau=TAU_RECALL):
    """Oscillator associative-memory confusion knee.  Store P BINARY phase patterns via Hebbian coupling
    J_ij = (c_store/P) sum_p cos(xi_i^p - xi_j^p) on the arm's ADDRESSING bond graph (recall runs on the
    storage coupling ALONE; c_store = STORE_PER_OSC*D/(2*n_bonds) => storage mass AND per-oscillator drive
    both MATCHED across arms, §STORE_PER_OSC).  Recall descends from a CORRUPTED cue (anneal=False);
    overlap m_p = |mean exp(i(theta - xi^p))|.  Recovered iff m_p>=tau AND argmax_p m == p.  Knee = largest
    P with mean-recovery >= KNEE_RECOVERY_FLOOR.  Returns knee, per-P recovery, and the A0 echo anti-cheat."""
    D, bi, bj, _k_geo = _arm_bond_graph(spec)
    n_bonds = len(bi)
    c_store = STORE_PER_OSC * D / (2.0 * n_bonds)       # matched mass AND matched per-oscillator drive
    rng = np.random.default_rng(seed + 31)
    recovery_by_P = {}
    cue_beats = []
    p1_recall_m, p1_cue_m = None, None
    for P in P_grid:
        # BINARY phase patterns xi in {0, pi}: cos-Hebbian J_ij = cos(xi_i - xi_j) makes xi an EXACT
        # equilibrium (sin(xi_i - xi_j) = 0) on ANY graph, and the P=1 ground state — so recall is a
        # genuine attractor descent.  Capacity still tracks the arm's connectivity TOPOLOGY.
        xis = (rng.integers(0, 2, size=(P, D)) * math.pi).astype(float)
        # Hebbian storage on the arm's bond graph (the ADDRESSING topology); recall on storage alone
        J = np.zeros(n_bonds)
        for p in range(P):
            J += np.cos(xis[p, bi] - xis[p, bj])
        k_bond = J * (c_store / P)
        recov, cue_gain = 0, []
        for p in range(P):
            cue = xis[p].copy()
            flip = rng.random(D) < CUE_CORRUPT_FRAC
            cue[flip] = (rng.integers(0, 2, size=int(flip.sum())) * math.pi).astype(float)
            m_cue = abs(np.mean(np.exp(1j * (cue - xis[p]))))
            theta = graph_settle(D, bi, bj, k_bond, seed + 1000 + p, n_anneal, n_burn, n_relax,
                                 theta0=cue, anneal=False)
            overlaps = np.abs(np.mean(np.exp(1j * (theta[None, :] - xis)), axis=1))
            m_p = overlaps[p]
            is_arg = (int(np.argmax(overlaps)) == p)
            if m_p >= tau and is_arg:
                recov += 1
            cue_gain.append(float(m_p - m_cue))
            if P == P_grid[0] and p == 0:
                p1_recall_m, p1_cue_m = float(m_p), float(m_cue)
        recovery_by_P[P] = recov / P
        cue_beats.append((P, float(np.median(cue_gain))))
    knee = 0
    for P in P_grid:
        if recovery_by_P[P] >= KNEE_RECOVERY_FLOOR:
            knee = P
    # A0 echo anti-cheat (evaluated at the smallest, certified-storable P): recall must CROSS TAU_RECALL
    # while the corrupted cue does NOT — proof it recalls the stored pattern, not echoes the cue.
    recall_beats_cue = bool(p1_recall_m >= tau and p1_cue_m < tau)
    return {"knee": int(knee), "alpha_knee": float(knee / D), "D": int(D),
            "recovery_by_P": recovery_by_P, "recall_beats_cue": recall_beats_cue,
            "p1_recall_m": p1_recall_m, "p1_cue_m": p1_cue_m,
            "cue_beat_by_P": {p: g for p, g in cue_beats}}


# ============================================================================
# §D Q2 VALUE-TRANSFORM INSTRUMENTS
# ============================================================================
def transform_fidelity(theta_b, phi_a):
    """PLV fidelity of a band-b read to the n:m TRANSFORM of band-a vs to the IDENTITY (copy) of band-a.
    fid_T high + fid_id low = a genuine non-identity transform; fid_id high = a trivial copy (void)."""
    T = cfc_transform(phi_a)
    fid_T = abs(np.mean(np.exp(1j * (theta_b - T))))
    fid_id = abs(np.mean(np.exp(1j * (theta_b - phi_a))))
    return float(fid_T), float(fid_id)


def value_transform(L, seed, n_anneal, n_burn, n_relax):
    """Q2 on the multi-band arm: clamp band-a (band 0) to a smooth content pattern phi_a, settle, read
    band-b (band 1), score fid_T (positive) + fid_id (void guard).  The matched-DOF single-band CONTROL:
    split the K*L^2-site torus into a contiguous a-region (clamped to phi_a) and a b-region (read); with
    only attractive XY and NO n:m channel it cannot produce the transform (fid_T -> chance) — B3's break."""
    mb = build_multiband(L)
    rng = np.random.default_rng(seed + 5)
    phi_a = _smooth_field(L, rng)
    # read band (band 1) is GAIN-DOWN (K_WITHIN_READ): the OUTPUT band is written by the cross-band
    # mixing, not by its own lateral self-organisation (B3 value-gate, :129-131).
    band_kw = [mb["k_within"], K_WITHIN_READ] + [mb["k_within"]] * (mb["K"] - 2)
    theta = mb_settle(mb, seed, n_anneal, n_burn, n_relax, clamp={0: phi_a}, band_kw=band_kw)
    fid_T, fid_id = transform_fidelity(theta[1], phi_a)

    # single-band matched-DOF control: region-split, no cross-band channel exists
    sb = build_singleband_matched(L)
    D = sb["N"]
    # a-region = first N oscillators clamped to phi_a (tiled), b-region = read the matching next N
    Nsite = mb["N"]
    a_idx = np.arange(Nsite)
    b_idx = np.arange(Nsite, 2 * Nsite)
    theta0 = rng.uniform(-math.pi, math.pi, size=D)
    theta0[a_idx] = phi_a
    clamp_mask = np.zeros(D, dtype=bool); clamp_mask[a_idx] = True
    kb = np.full(len(sb["PI"]), sb["k_single"])
    tb_sb = graph_settle(D, sb["PI"], sb["PJ"], kb, seed, n_anneal, n_burn, n_relax,
                         theta0=theta0, clamp_mask=clamp_mask)
    fid_T_sb, _ = transform_fidelity(tb_sb[b_idx], phi_a)
    return {"fid_T_MB": fid_T, "fid_identity_MB": fid_id, "fid_T_SB_control": fid_T_sb}


# ============================================================================
# §D.2 CROSS-BAND NOISE COVARIANCE ρ + SIGN-LAW Φ(K,ρ)  (REPORTED-ONLY; NOT adjudicating)
# ============================================================================
# NPD_BAND_CAPACITY §2.4 derives the matched-DOF sign law Φ(K,ρ) = K·log(ρ+1) − log(ρ+1/K) − (K−1)·log 2,
# with ρ = σ_c²/σ_i² the ratio of the site-COMMON to band-INDEPENDENT phase-noise variance.  §4 P1 promised
# the rig would MEASURE ρ and report the predicted sign.  This is that first data point — REPORTED-ONLY: the
# Q1 verdict is adjudicated by the confusion-knee ratio (§F, interior-guarded), NOT by Φ.  ρ is reported
# alongside as the sign-law's first empirical anchor, never as a token.
def phi_sign_law(K, rho):
    """Φ(K,ρ) = K·log(ρ+1) − log(ρ+1/K) − (K−1)·log 2  (NPD_BAND_CAPACITY §2.4).  Φ>0 ⇒ bands buy capacity
    (common-mode-rejected cross-band contrasts are sharper than any distributed-site coordinate); Φ<0 ⇒
    bands hurt; Φ=0 ⇒ equivalent.  ρ clamped to ≥0 for the sign (a measured ρ<0 means noise is essentially
    all-independent → treat as ρ=0)."""
    r = max(float(rho), 0.0)
    return K * math.log(r + 1.0) - math.log(r + 1.0 / K) - (K - 1) * math.log(2.0)


def measure_rho(L, seed, n_anneal, n_burn, n_relax, n_snap=40):
    """REPORTED-ONLY: settle the MB field collecting n_snap relax snapshots, decompose each site's per-band
    phase FLUCTUATIONS (about the per-(band,site) circular-mean) into a site-COMMON component (mean over
    bands) and a band-INDEPENDENT residual, and estimate ρ = σ_c²/σ_i² (NPD_BAND_CAPACITY §2.4 model
    θ_{site,b}=φ_site+η_site+ξ_b).  Unbiased moment estimator: with dev = η̃+ξ̃, Var(common) = σ_c²+σ_i²/K
    and Var(indep) = σ_i²·(K−1)/K, so σ_i² = Var(indep)·K/(K−1) and σ_c² = Var(common) − σ_i²/K.  Returns ρ,
    the raw variances, Φ(K,ρ), and the predicted sign.  NOT a token — the Q1 verdict is the knee ratio."""
    mb = build_multiband(L)
    K, N = mb["K"], mb["N"]
    rng = np.random.default_rng(seed + 700)
    theta = rng.uniform(-math.pi, math.pi, size=(K, N))
    noise = math.sqrt(2.0 * D_FIXED * DT)
    base = K_ANNEAL_START / max(K_WITHIN, 1e-9)

    def step(kw_scale):
        nonlocal theta
        g = mb_grad(theta, mb, band_kw=[mb["k_within"] * kw_scale] * K)
        theta = theta - g * DT + noise * rng.standard_normal((K, N))

    for s in range(n_anneal):
        frac = (s + 1) / max(n_anneal, 1)
        step(base + frac * (1.0 - base))
    for _ in range(n_burn):
        step(1.0)
    snaps = []
    every = max(1, n_relax // max(n_snap, 1))
    for t in range(n_relax):
        step(1.0)
        if t % every == 0:
            snaps.append(theta.copy())
    S = np.asarray(snaps)                                   # (T, K, N)
    mu = np.angle(np.mean(np.exp(1j * S), axis=0))          # (K, N) per-(band,site) circular mean
    dev = _wrap(S - mu[None, :, :])                         # (T, K, N) phase fluctuations
    common = dev.mean(axis=1)                               # (T, N) site-common component
    indep = dev - common[:, None, :]                        # (T, K, N) band-independent residual
    Vc, Vi = float(np.var(common)), float(np.var(indep))
    sig_i2 = Vi * K / (K - 1) if K > 1 else Vi              # unbias the (K-1)/K contraction
    sig_c2 = Vc - sig_i2 / K
    rho = sig_c2 / max(sig_i2, 1e-12)
    phi = phi_sign_law(K, rho)
    return {"rho": float(rho), "sigma_c2": sig_c2, "sigma_i2": sig_i2, "var_common": Vc, "var_indep": Vi,
            "Phi_K_rho": float(phi), "predicted_sign": int(np.sign(phi)), "K": int(K),
            "n_snap": int(len(snaps)),
            "predicted_token": ("BANDS-BUY-CAPACITY" if phi > 0 else
                                "BANDS-HURT" if phi < 0 else "BANDS-EQUIVALENT-TO-SITES")}


# ============================================================================
# §E METRIC PRE-CERTIFICATION — positive+negative controls run FIRST (HARD GATE)
# ============================================================================
def precertify_metrics(L, seed=101, verbose=True):
    """Every metric must pass a positive control (planted structure DETECTED) AND a negative control
    (a null NOT detected) BEFORE it is allowed to score — the by-construction defence against the
    program's recurring METRIC-SHAPE TRAP (SESSION_HANDOFF_2026_04_30.md:11,18).  Hard gate."""
    out = {}
    rng = np.random.default_rng(seed + 77)

    # --- METRIC 1: eigvec tier-recovery (Q1 addressing) ---
    mb = build_multiband(L)
    q = 4
    planted, lab = planted_clusters(mb, q, rng)
    acc_pos = eigvec_recovery_planted(planted, q, seed=0)
    lab_shuf = lab.copy(); rng.shuffle(lab_shuf)
    shuffled = dict(planted); shuffled["labels"] = lab_shuf
    acc_neg = eigvec_recovery_planted(shuffled, q, seed=0)      # scoring shuffled labels => chance
    m1_pos = acc_pos >= EIGVEC_TAU_REC
    m1_neg = acc_neg < EIGVEC_TAU_REC
    out["eigvec"] = {"pos_acc": float(acc_pos), "neg_acc": float(acc_neg),
                     "pos_pass": bool(m1_pos), "neg_pass": bool(m1_neg), "chance": 1.0 / q}

    # --- METRIC 2: capacity confusion knee (Q1) ---
    # positive: P=1 single pattern MUST be recovered (mean-recovery 1.0); negative: a FOREIGN (unstored)
    # cue MUST NOT be recovered.
    D, bi, bj, _k_geo = _arm_bond_graph(mb)
    c_store = STORE_PER_OSC * D / (2.0 * len(bi))
    xi = (rng.integers(0, 2, size=D) * math.pi).astype(float)   # binary phase pattern (exact P=1 ground state)
    J = np.cos(xi[bi] - xi[bj]) * c_store
    cue = xi.copy(); flip = rng.random(D) < CUE_CORRUPT_FRAC
    cue[flip] = (rng.integers(0, 2, size=int(flip.sum())) * math.pi).astype(float)
    th_pos = graph_settle(D, bi, bj, J, seed + 2, N_ANNEAL_SMOKE, N_BURN_SMOKE, N_RELAX_SMOKE,
                          theta0=cue, anneal=False)
    m_pos = abs(np.mean(np.exp(1j * (th_pos - xi))))
    foreign = (rng.integers(0, 2, size=D) * math.pi).astype(float)   # never stored
    m_foreign = abs(np.mean(np.exp(1j * (th_pos - foreign))))
    m2_pos = m_pos >= TAU_RECALL
    m2_neg = m_foreign < TAU_RECALL
    out["capacity"] = {"stored_overlap": float(m_pos), "foreign_overlap": float(m_foreign),
                       "pos_pass": bool(m2_pos), "neg_pass": bool(m2_neg)}

    # --- METRIC 3: transform fidelity (Q2) + P2 adjudicator-REACHABILITY plants ---
    # The fidelity metric pre-cert (M3 pos/neg) plus the P2 requirement that the FROZEN adjudicator is
    # REACHABLE: an EXACT transform MUST adjudicate WORKS (it could NOT under the old absolute
    # fid_id<=FID_LO gate — exact fid_id~0.5), an IDENTITY copy MUST adjudicate TRIVIAL-COPY, a RANDOM read
    # MUST adjudicate NO-TRANSFORM.  Plants drawn at L_cert (>=12 sites so the ~1/sqrt(N) chance floor is
    # resolved cleanly and the NO-TRANSFORM plant's fid_id sits below FID_LO robustly at ALL scales).
    L_cert = max(L, 12)
    phi_a = _smooth_field(L_cert, rng)
    exactT = cfc_transform(phi_a)                              # band-b == the exact transform
    fidT_pos, fidid_pos = transform_fidelity(exactT, phi_a)
    randb = rng.uniform(-math.pi, math.pi, size=len(phi_a))    # band-b random
    fidT_neg, fidid_neg = transform_fidelity(randb, phi_a)
    fidT_copy, fidid_copy = transform_fidelity(phi_a, phi_a)   # band-b == identity copy of band-a
    m3_pos = fidT_pos >= FID_HI
    m3_neg = fidT_neg < FID_LO
    adj_works = adjudicate_transform(fidT_pos, fidid_pos, fidT_neg)["TOKEN"]   # SB control at chance (fidT_neg)
    adj_copy = adjudicate_transform(fidT_copy, fidid_copy, fidT_neg)["TOKEN"]
    adj_no = adjudicate_transform(fidT_neg, fidid_neg, fidT_neg)["TOKEN"]
    m3_adj = (adj_works == "CROSS-BAND-TRANSFORM-WORKS" and adj_copy == "TRIVIAL-COPY"
              and adj_no == "NO-TRANSFORM")
    out["transform"] = {"pos_fidT": float(fidT_pos), "pos_fid_identity": float(fidid_pos),
                        "pos_margin": float(fidT_pos - fidid_pos), "neg_fidT": float(fidT_neg),
                        "neg_fid_identity": float(fidid_neg), "copy_fidT": float(fidT_copy),
                        "copy_fid_identity": float(fidid_copy),
                        "plant_adjudications": {"exact_transform": adj_works, "identity_copy": adj_copy,
                                                "random": adj_no},
                        "pos_pass": bool(m3_pos), "neg_pass": bool(m3_neg), "adj_reachable_pass": bool(m3_adj)}

    all_pass = bool(m1_pos and m1_neg and m2_pos and m2_neg and m3_pos and m3_neg and m3_adj)
    out["all_pass"] = all_pass
    if verbose:
        print(f"    M1 eigvec   : planted acc={acc_pos:.3f}(>= {EIGVEC_TAU_REC} pos={m1_pos}) | "
              f"shuffled acc={acc_neg:.3f}(< {EIGVEC_TAU_REC} neg={m1_neg})")
        print(f"    M2 capacity : stored m={m_pos:.3f}(>= {TAU_RECALL} pos={m2_pos}) | "
              f"foreign m={m_foreign:.3f}(< {TAU_RECALL} neg={m2_neg})")
        print(f"    M3 transform: exact fid_T={fidT_pos:.3f}(>= {FID_HI} pos={m3_pos}, fid_id="
              f"{fidid_pos:.3f}, margin={fidT_pos-fidid_pos:.3f}) | random fid_T={fidT_neg:.3f}"
              f"(< {FID_LO} neg={m3_neg}, fid_id={fidid_neg:.3f})")
        print(f"    M3 plants   : exact->{adj_works} | identity->{adj_copy} | random->{adj_no}  "
              f"(adjudicator REACHABLE={m3_adj})")
        print(f"    -> METRIC PRE-CERTIFICATION: {'PASS (all metrics register plants, reject nulls, adjudicator reachable)' if all_pass else 'CHECK'}")
    return all_pass, out


# ============================================================================
# §F ADJUDICATORS — frozen both-way tokens (Q1: 3-way; Q2: 3-way)
# ============================================================================
CAP_BUY_RATIO = 1.30                 # BANDS-BUY-CAPACITY: knee_MB / knee_SB >= this
CAP_HURT_RATIO = 1.0 / CAP_BUY_RATIO # BANDS-HURT: ratio <= this


def knee_interior(knee, pgrid):
    """Referee P3 knee-INTERIOR guard.  A knee RESOLVES the MB-vs-SB question only if recovery crosses the
    KNEE_RECOVERY_FLOOR *within* the grid — i.e. the knee is INTERIOR: 0 < knee < max(pgrid).  knee==0
    (never recovered, even P=1) or knee==max(pgrid) (the arm SATURATED the grid — the onset of confusion
    was never observed) are BLIND end-points: the ratio there is uninformative even though stored-vs-foreign
    pre-cert passed.  pgrid=None (legacy call) => guard disabled (returns True)."""
    if not pgrid:
        return True
    return 0 < knee < max(pgrid)


def adjudicate_capacity(knee_MB, knee_SB, pgrid=None):
    """Q1 FOUR-way (mutually exclusive).  Compares the co-located multi-band confusion knee to the
    matched-DOF single-band site null (both at matched budget).  Referee P3: the cell is UNRESOLVED unless
    the knee is INTERIOR to the P-grid for BOTH arms — otherwise both arms can saturate the grid identically
    (smoke: both knee=1 on the toy) and the ratio is BLIND to the MB-vs-SB question yet passes the
    stored-vs-foreign pre-cert.  UNRESOLVED is the honest end-point token — DISTINCT from
    BANDS-EQUIVALENT-TO-SITES, which requires a RESOLVED interior tie within margin.  If a verdict returns
    UNRESOLVED by top-saturation, the grid is extended upward in a revision and re-run (§9)."""
    int_MB, int_SB = knee_interior(knee_MB, pgrid), knee_interior(knee_SB, pgrid)
    ratio = (knee_MB / knee_SB) if knee_SB > 0 else (float("inf") if knee_MB > 0 else 1.0)
    if not (int_MB and int_SB):
        token = "UNRESOLVED"
    elif ratio >= CAP_BUY_RATIO:
        token = "BANDS-BUY-CAPACITY"
    elif ratio <= CAP_HURT_RATIO:
        token = "BANDS-HURT"
    else:
        token = "BANDS-EQUIVALENT-TO-SITES"
    return {"TOKEN": token, "knee_MB": knee_MB, "knee_SB": knee_SB, "ratio_MB_over_SB": float(ratio),
            "buy_ratio": CAP_BUY_RATIO, "knee_interior_MB": bool(int_MB), "knee_interior_SB": bool(int_SB),
            "pgrid_max": (max(pgrid) if pgrid else None)}


def adjudicate_transform(fid_T_MB, fid_identity_MB, fid_T_SB_control):
    """Q2 three-way (mutually exclusive), MARGIN-based (referee P2 fix), with the void guard and the
    single-band control baked in.  The ABSOLUTE fid_id is NOT a valid discriminator: the n:m map is
    partially correlated with identity on a spatially-coherent content field (fid_id reduces to the field's
    own order parameter ~0.5 EVEN FOR AN EXACT transform), so the old fid_id<=FID_LO gate made WORKS
    UNREACHABLE by a perfect transform.  Adjudicate on the MARGIN (fid_T − fid_id) instead:
      CROSS-BAND-TRANSFORM-WORKS: fid_T >= FID_HI AND (fid_T − fid_id) >= FID_MARGIN (band-b tracks the map
                                  SUBSTANTIALLY better than a copy) AND the SB control at chance.
      TRIVIAL-COPY              : fid_id >= FID_HI (a strong copy), OR SMALL MARGIN with fid_id above the
                                  chance band (band-b is copy-like, not a transform) — VOID guard, FIRST.
      NO-TRANSFORM              : fid_T low / band-b decorrelated from band-a — B3 stands."""
    margin = fid_T_MB - fid_identity_MB
    copy = (fid_identity_MB >= FID_HI) or (fid_identity_MB >= FID_LO and margin < FID_MARGIN)
    works = (fid_T_MB >= FID_HI and margin >= FID_MARGIN and fid_T_SB_control <= FID_LO)
    if copy:
        token = "TRIVIAL-COPY"                          # void guard priority (§7)
    elif works:
        token = "CROSS-BAND-TRANSFORM-WORKS"
    elif fid_T_MB <= FID_LO:
        token = "NO-TRANSFORM"
    else:
        # a transform is present but the margin is insufficient (and band-b is not copy-like) OR the SB
        # control did not fall to chance => not the full "works" claim; honest fallback is NO-TRANSFORM.
        token = "NO-TRANSFORM"
    return {"TOKEN": token, "fid_T_MB": fid_T_MB, "fid_identity_MB": fid_identity_MB,
            "margin": float(margin), "fid_T_SB_control": fid_T_SB_control, "fid_hi": FID_HI,
            "fid_lo": FID_LO, "fid_margin": FID_MARGIN}


# ============================================================================
# §G ANTI-SMUGGLING / A0 ANTI-CHEAT (hard asserts; called at run start)
# ============================================================================
def anti_smuggling_asserts(fair_report, causal, cap_MB=None, cap_SB=None):
    """A0 anti-cheat battery: (1) only the band-vs-sites variable differs (matched DOF + budget, §B);
    (2) the cross-band channel is CAUSAL (band-b moves iff K_x>0); (3) the transform token requires the
    void guard (baked into adjudicate_transform); (4) capacity recall must BEAT the corrupted cue (else
    it echoes the cue) — checked when caps supplied; (5) deterministic seeds; (6) no hash() (§determinism)."""
    checks = {}
    checks["G_DOF"] = bool(fair_report["G_DOF_pass"])
    checks["G_BUDGET"] = bool(fair_report["G_BUDGET_pass"])
    checks["G_SIGN"] = bool(fair_report["G_SIGN_pass"])
    checks["causal_channel"] = bool(causal["causal_pass"])
    if cap_MB is not None:
        checks["capacity_recall_not_echo_MB"] = bool(cap_MB["recall_beats_cue"])
    if cap_SB is not None:
        checks["capacity_recall_not_echo_SB"] = bool(cap_SB["recall_beats_cue"])
    checks["fresh_seeds"] = (SEEDS == [101, 102, 103])
    checks["deterministic_rng"] = True                  # default_rng(seed) everywhere; no hash() (asserted below)
    checks["all_pass"] = all(v for k, v in checks.items() if k != "all_pass")
    return checks


def determinism_digest(seed=101, L=L_SMOKE):
    """A deterministic digest (hashlib on float bytes; NOT python hash()) of a tiny settle — identical
    across PYTHONHASHSEED values proves the rig uses seeded rng only.  The launch runs the smoke under two
    PYTHONHASHSEED values and diffs this line."""
    mb = build_multiband(L)
    theta = mb_settle(mb, seed, 50, 50, 50)
    b = np.round(theta, 6).astype(np.float64).tobytes()
    return hashlib.sha256(b).hexdigest()[:16]


# ============================================================================
# RUNTIME PROJECTION (honest micro-bench x the frozen verdict grid)
# ============================================================================
def project_runtime():
    """Micro-benchmark ONE tiny settle + ONE capacity cell and extrapolate to the frozen verdict grid
    (structural extrapolation; NOT a run)."""
    mb_s = build_multiband(L_SMOKE)
    t0 = time.time()
    mb_settle(mb_s, 101, 100, 100, 100)
    sec_settle_tiny = time.time() - t0
    steps_tiny = 300
    D_tiny = mb_s["dof"]
    sec_per_step_dof = sec_settle_tiny / (steps_tiny * D_tiny)

    # verdict: value-transform = 1 clamped settle/seed/arm; capacity = |P_grid| patterns x settle/seed/arm
    D_v = build_multiband(L_VERDICT)["dof"]
    steps_v = N_ANNEAL_VERDICT + N_BURN_VERDICT + N_RELAX_VERDICT
    sec_settle_v = sec_per_step_dof * steps_v * D_v
    n_transform_settles = len(SEEDS) * 2               # MB clamp + SB control per seed
    n_capacity_settles = len(SEEDS) * len(ARMS) * sum(CAP_PGRID_VERDICT)   # P settles per (arm,seed)
    n_rho_settles = len(SEEDS)                          # REPORTED-ONLY ρ: one MB settle per seed
    sec_transform = sec_settle_v * n_transform_settles
    sec_capacity = sec_settle_v * n_capacity_settles
    sec_rho = sec_settle_v * n_rho_settles
    sec_total = sec_transform + sec_capacity + sec_rho
    return {"sec_settle_verdict_cell": sec_settle_v, "D_verdict": int(D_v),
            "n_transform_settles": int(n_transform_settles),
            "n_capacity_settles": int(n_capacity_settles), "n_rho_settles": int(n_rho_settles),
            "transform_hours": sec_transform / 3600.0, "capacity_hours": sec_capacity / 3600.0,
            "rho_hours": sec_rho / 3600.0, "projected_total_hours": sec_total / 3600.0,
            "note": "MODERATE: dominated by the capacity sweep (sum(P) settles per arm per seed) at "
                    "L=12 (D=432); +3 tiny reported-only ρ settles. Extrapolates ONE tiny cell "
                    "(structural, NOT a run). Runtime budget amended to ~60 min (referee P5, prereg §9)."}


# ============================================================================
# GATE — refuse --run until the prereg is git-committed clean (house idiom)
# ============================================================================
def prereg_committed():
    root = os.path.abspath(os.path.join(_HERE, "..", ".."))    # foundation/
    path = os.path.join(root, PREREG)
    if not os.path.exists(path):
        return False, f"{PREREG} does not exist (D commits it BEFORE launch)"
    try:
        tracked = subprocess.run(["git", "ls-files", "--error-unmatch", PREREG],
                                 cwd=root, capture_output=True, text=True)
        if tracked.returncode != 0:
            return False, f"{PREREG} is not git-tracked (commit it BEFORE launch)"
        dirty = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", PREREG],
                               cwd=root, capture_output=True, text=True)
        if dirty.stdout.strip():
            return False, f"{PREREG} has UNCOMMITTED changes (freeze it BEFORE launch)"
    except Exception as e:   # noqa: BLE001
        return False, f"git check failed: {e}"
    return True, "committed"


# ============================================================================
# SMOKE — machinery + guards + pre-cert + causal + tiny loops + both-way adjudicators
# ============================================================================
def smoke():
    t0 = time.time()
    out = {"mode": "smoke", "prereg": PREREG, "K_bands": K_BANDS, "cfc_map": f"{N_CFC}:{M_CFC}",
           "arms": list(ARMS)}
    print("=" * 100)
    print("THE MULTI-BAND SUBSTRATE TEST [SMOKE] — fairness(DOF+budget) + metric PRE-CERT + causal + "
          "capacity/transform tiny loops + both-way adjudicators (NOT a verdict)")
    print("=" * 100)

    # --- S1. fairness: matched DOF + matched coupling budget (asserted in code) ---
    print(f"\n[S1] FAIRNESS (matched DOF + matched bond-count x |K| budget), L={L_SMOKE}, K={K_BANDS}:")
    fair_pass, fair = assert_fairness(L_SMOKE, verbose=True)
    out["s1_fairness"] = fair

    # --- S2. METRIC PRE-CERTIFICATION (runs FIRST as the hard gate) ---
    print("\n[S2] METRIC PRE-CERTIFICATION (positive control detects plant; negative control rejects null):")
    precert_pass, precert = precertify_metrics(L_SMOKE, seed=101, verbose=True)
    out["s2_precert"] = precert

    # --- S3. K=3 lattice builds + settles; eigvec recovery on a planted 2-cluster synthetic (both arms) --
    print("\n[S3] K=3 LATTICE BUILDS + SETTLES; eigvec recovery on a planted 2-cluster synthetic (both arms):")
    mb = build_multiband(L_SMOKE); sb = build_singleband_matched(L_SMOKE)
    th = mb_settle(mb, 101, N_ANNEAL_SMOKE, N_BURN_SMOKE, N_RELAX_SMOKE)
    r_bands = [abs(np.mean(np.exp(1j * th[k]))) for k in range(mb["K"])]
    print(f"    MB settled: per-band order r={[round(x,3) for x in r_bands]} (K={mb['K']} bands, "
          f"D={mb['dof']})")
    rng = np.random.default_rng(9)
    mb_pl, lab_mb = planted_clusters(mb, 4, rng)
    sb_pl, lab_sb = planted_clusters(sb, 4, rng)
    acc_mb = eigvec_recovery_planted(mb_pl, 4, seed=0)
    acc_sb = eigvec_recovery_planted(sb_pl, 4, seed=0)
    eig_ok = bool(acc_mb >= EIGVEC_TAU_REC and acc_sb >= EIGVEC_TAU_REC)
    print(f"    eigvec 4-cluster recovery: MB={acc_mb:.3f}  SB={acc_sb:.3f}  (>= {EIGVEC_TAU_REC}): "
          f"{'PASS' if eig_ok else 'CHECK'}")
    out["s3_build_settle_eigvec"] = {"mb_per_band_r": [float(x) for x in r_bands],
                                     "eigvec_acc_MB": float(acc_mb), "eigvec_acc_SB": float(acc_sb),
                                     "pass": eig_ok}

    # --- S4. causal control: cross-band moves band-b iff K_x>0 ---
    print("\n[S4] CAUSAL CONTROL (band-b responds to band-a clamp iff K_x>0):")
    causal = causal_control(L_SMOKE, 101, N_ANNEAL_SMOKE, N_BURN_SMOKE, N_RELAX_SMOKE)
    print(f"    response(K_x on)={causal['response_Kx_on']:.3f}  response(K_x=0)={causal['response_Kx_off']:.3f}"
          f"  -> causal={'PASS' if causal['causal_pass'] else 'CHECK'}")
    out["s4_causal"] = causal

    # --- S5. capacity-knee machinery runs on a toy (both arms) ---
    print("\n[S5] CAPACITY-KNEE machinery runs on a toy (both arms; tiny P-grid):")
    cap_MB = capacity_knee(mb, CAP_PGRID_SMOKE, 101, N_ANNEAL_SMOKE, N_BURN_SMOKE, N_RELAX_SMOKE)
    cap_SB = capacity_knee(sb, CAP_PGRID_SMOKE, 101, N_ANNEAL_SMOKE, N_BURN_SMOKE, N_RELAX_SMOKE)
    print(f"    MB: knee={cap_MB['knee']} (alpha={cap_MB['alpha_knee']:.3f}, D={cap_MB['D']}) "
          f"recovery={ {k: round(v,2) for k,v in cap_MB['recovery_by_P'].items()} }")
    print(f"    SB: knee={cap_SB['knee']} (alpha={cap_SB['alpha_knee']:.3f}, D={cap_SB['D']}) "
          f"recovery={ {k: round(v,2) for k,v in cap_SB['recovery_by_P'].items()} }")
    cap_ran = isinstance(cap_MB["knee"], int) and isinstance(cap_SB["knee"], int)
    out["s5_capacity"] = {"MB": cap_MB, "SB": cap_SB, "ran": bool(cap_ran)}
    print(f"    -> capacity-knee machinery ran on both arms: {'PASS' if cap_ran else 'CHECK'}")

    # --- S6. value-transform machinery runs on a toy ---
    print("\n[S6] VALUE-TRANSFORM machinery runs (clamp band-a, read band-b; + single-band control):")
    vt = value_transform(L_SMOKE, 101, N_ANNEAL_SMOKE, N_BURN_SMOKE, N_RELAX_SMOKE)
    print(f"    MB: fid_T={vt['fid_T_MB']:.3f}  fid_identity={vt['fid_identity_MB']:.3f}  | "
          f"SB control: fid_T={vt['fid_T_SB_control']:.3f}")
    vt_ran = all(isinstance(vt[k], float) for k in vt)
    out["s6_transform"] = {"result": vt, "ran": bool(vt_ran)}
    print(f"    -> value-transform machinery ran: {'PASS' if vt_ran else 'CHECK'}")

    # --- S6b. cross-band noise ρ + sign-law Φ(K,ρ) (REPORTED-ONLY; theory §2.4 first data point) ---
    print("\n[S6b] CROSS-BAND NOISE ρ + SIGN-LAW Φ(K,ρ) (REPORTED-ONLY — NOT a token; the Q1 verdict is the "
          "knee ratio):")
    rho = measure_rho(L_SMOKE, 101, N_ANNEAL_SMOKE, N_BURN_SMOKE, N_RELAX_SMOKE)
    print(f"    ρ=σ_c²/σ_i²={rho['rho']:.4f} (σ_c²={rho['sigma_c2']:.4g}, σ_i²={rho['sigma_i2']:.4g}) -> "
          f"Φ(K={rho['K']},ρ)={rho['Phi_K_rho']:+.4f} => sign-law predicts {rho['predicted_token']} "
          f"(REPORTED-ONLY)")
    rho_ran = isinstance(rho["rho"], float)
    out["s6b_rho_reported"] = rho
    print(f"    -> ρ measurement ran (reported-only, never adjudicates): {'PASS' if rho_ran else 'CHECK'}")

    # --- S7. ADJUDICATORS fire BOTH WAYS — all 7 frozen tokens on synthetics (Q1 4-way, Q2 3-way) ---
    print("\n[S7] ADJUDICATORS fire ALL 7 TOKENS on synthetics (Q1 4-way incl. UNRESOLVED, Q2 3-way):")
    pg = CAP_PGRID_VERDICT                              # max 64; the interior guard is exercised
    q1_buy = adjudicate_capacity(24, 12, pg)           # knee_MB >> knee_SB, both interior
    q1_eq = adjudicate_capacity(12, 12, pg)            # equal, both interior
    q1_hurt = adjudicate_capacity(8, 20, pg)           # knee_MB << knee_SB, both interior
    q1_unres = adjudicate_capacity(64, 64, pg)         # both knees PINNED at grid top => saturated => blind
    q2_works = adjudicate_transform(0.90, 0.40, 0.12)  # high fid_T, margin 0.50 >= FID_MARGIN, SB at chance
    q2_copy = adjudicate_transform(0.55, 0.60, 0.50)   # small/neg margin + fid_id above chance => void copy
    q2_no = adjudicate_transform(0.15, 0.15, 0.14)     # fid_T at chance, fid_id below chance band
    print(f"    Q1 BUY-ladder  -> {q1_buy['TOKEN']:26s} expect BANDS-BUY-CAPACITY")
    print(f"    Q1 EQ-ladder   -> {q1_eq['TOKEN']:26s} expect BANDS-EQUIVALENT-TO-SITES")
    print(f"    Q1 HURT-ladder -> {q1_hurt['TOKEN']:26s} expect BANDS-HURT")
    print(f"    Q1 SATURATED   -> {q1_unres['TOKEN']:26s} expect UNRESOLVED (knee pinned at grid top)")
    print(f"    Q2 WORKS       -> {q2_works['TOKEN']:26s} expect CROSS-BAND-TRANSFORM-WORKS")
    print(f"    Q2 COPY        -> {q2_copy['TOKEN']:26s} expect TRIVIAL-COPY")
    print(f"    Q2 NO          -> {q2_no['TOKEN']:26s} expect NO-TRANSFORM")
    adj_ok = (q1_buy["TOKEN"] == "BANDS-BUY-CAPACITY" and q1_eq["TOKEN"] == "BANDS-EQUIVALENT-TO-SITES"
              and q1_hurt["TOKEN"] == "BANDS-HURT" and q1_unres["TOKEN"] == "UNRESOLVED"
              and q2_works["TOKEN"] == "CROSS-BAND-TRANSFORM-WORKS"
              and q2_copy["TOKEN"] == "TRIVIAL-COPY" and q2_no["TOKEN"] == "NO-TRANSFORM")
    out["s7_adjudicators"] = {"Q1": {"BUY": q1_buy["TOKEN"], "EQ": q1_eq["TOKEN"], "HURT": q1_hurt["TOKEN"],
                                     "UNRESOLVED": q1_unres["TOKEN"]},
                              "Q2": {"WORKS": q2_works["TOKEN"], "COPY": q2_copy["TOKEN"], "NO": q2_no["TOKEN"]},
                              "pass": bool(adj_ok)}
    print(f"    -> all 7 tokens fire correctly: {'PASS' if adj_ok else 'FAIL'}")

    # --- S8. anti-smuggling / A0 anti-cheat + determinism digest ---
    print("\n[S8] ANTI-SMUGGLING / A0 anti-cheat + determinism:")
    smug = anti_smuggling_asserts(fair, causal, cap_MB, cap_SB)
    for k, v in smug.items():
        if k != "all_pass":
            print(f"    {k:24s} = {v}")
    dig = determinism_digest()
    print(f"    determinism_digest(sha256, seeded-rng-only, PYTHONHASHSEED-invariant) = {dig}")
    out["s8_anti_smuggling"] = smug
    out["determinism_digest"] = dig
    print(f"    -> anti-smuggling: {'PASS' if smug['all_pass'] else 'CHECK'}")

    # --- E. runtime projection ---
    print("\n[E] RUNTIME PROJECTION (micro-bench x frozen verdict grid):")
    proj = project_runtime()
    out["runtime_projection"] = proj
    print(f"    transform ~{proj['transform_hours']:.3f} h ({proj['n_transform_settles']} settles) + "
          f"capacity ~{proj['capacity_hours']:.3f} h ({proj['n_capacity_settles']} settles) + "
          f"ρ ~{proj['rho_hours']:.3f} h ({proj['n_rho_settles']} settles) => "
          f"~{proj['projected_total_hours']:.3f} h total ({proj['projected_total_hours']*60:.1f} min) "
          f"@ L={L_VERDICT} (D={proj['D_verdict']}); budget ~60 min (P5)")
    print(f"    NOTE: {proj['note']}")

    # --- GATE self-check ---
    ok, why = prereg_committed()
    out["gate_status"] = {"prereg_committed_clean": bool(ok), "detail": why, "prereg": PREREG}
    print(f"\n[GATE] prereg '{PREREG}' committed-clean = {ok} ({why})")

    smoke_pass = bool(fair_pass and precert_pass and eig_ok and causal["causal_pass"] and cap_ran
                      and vt_ran and adj_ok and smug["all_pass"])
    out["smoke_pass"] = smoke_pass
    print("\n" + "=" * 100)
    print(f"SMOKE SUMMARY: fairness={fair_pass} precert={precert_pass} build/settle/eigvec={eig_ok} "
          f"causal={causal['causal_pass']} capacity-ran={cap_ran} transform-ran={vt_ran} "
          f"adjudicators-7tokens={adj_ok} anti-smuggling={smug['all_pass']}  =>  "
          f"{'ALL PASS' if smoke_pass else 'CHECK'}")
    print(f"({round(time.time()-t0,1)}s) — SMOKE proves machinery only; the VERDICT is GATED on "
          f"{PREREG} committed. DO NOT FIRE.")
    print("=" * 100)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(_HERE, "multiband_substrate_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


# ============================================================================
# VERDICT (GATED) — the frozen grid.  DO NOT FIRE from this agent.
# ============================================================================
def run_verdict():
    t0 = time.time()
    print("=" * 100)
    print("THE MULTI-BAND SUBSTRATE TEST [VERDICT] — the frozen grid (this IS the pre-registered run)")
    print("=" * 100)
    L = L_VERDICT

    # fairness + metric pre-cert + causal HARD GATE
    fair_pass, fair = assert_fairness(L, verbose=True)
    precert_pass, precert = precertify_metrics(L, seed=SEEDS[0], verbose=True)
    causal = causal_control(L, SEEDS[0], N_ANNEAL_VERDICT, N_BURN_VERDICT, N_RELAX_VERDICT)
    if not (fair_pass and precert_pass and causal["causal_pass"]):
        sys.exit("VERDICT ABORTED (§B/§E/§B.2): fairness, metric pre-certification, or the causal control "
                 "failed. NO rows.")

    results = {"mode": "verdict", "fairness": fair, "precert": precert, "causal": causal,
               "Q1_capacity": {}, "Q2_transform": {}}
    mb, sb = build_multiband(L), build_singleband_matched(L)

    # ---- Q1 CAPACITY: confusion knee per arm, per seed ----
    cap_seed = {"MB": [], "SB": []}
    for sd in SEEDS:
        cap_seed["MB"].append(capacity_knee(mb, CAP_PGRID_VERDICT, sd,
                                            N_ANNEAL_VERDICT, N_BURN_VERDICT, N_RELAX_VERDICT))
        cap_seed["SB"].append(capacity_knee(sb, CAP_PGRID_VERDICT, sd,
                                            N_ANNEAL_VERDICT, N_BURN_VERDICT, N_RELAX_VERDICT))
    knee_MB = float(np.median([c["knee"] for c in cap_seed["MB"]]))
    knee_SB = float(np.median([c["knee"] for c in cap_seed["SB"]]))
    q1 = adjudicate_capacity(knee_MB, knee_SB, CAP_PGRID_VERDICT)   # P3 interior guard armed
    # REPORTED-ONLY: the cross-band noise ρ + sign-law Φ(K,ρ) per seed (theory §2.4 first data point; NOT
    # adjudicating — the Q1 verdict above is the knee ratio).
    rho_seed = [measure_rho(L, sd, N_ANNEAL_VERDICT, N_BURN_VERDICT, N_RELAX_VERDICT) for sd in SEEDS]
    rho_med = float(np.median([r["rho"] for r in rho_seed]))
    phi_med = phi_sign_law(K_BANDS, rho_med)
    rho_report = {"per_seed": rho_seed, "rho_median": rho_med, "Phi_median": float(phi_med),
                  "sign_law_predicts": ("BANDS-BUY-CAPACITY" if phi_med > 0 else
                                        "BANDS-HURT" if phi_med < 0 else "BANDS-EQUIVALENT-TO-SITES"),
                  "note": "REPORTED-ONLY — the sign-law's first data point; the Q1 token is the knee ratio."}
    results["Q1_capacity"] = {"per_seed": cap_seed, "knee_MB_median": knee_MB, "knee_SB_median": knee_SB,
                              "VERDICT": q1, "rho_sign_law_reported": rho_report}

    # ---- Q2 VALUE-TRANSFORM: fidelities per seed ----
    vt_seed = []
    for sd in SEEDS:
        vt_seed.append(value_transform(L, sd, N_ANNEAL_VERDICT, N_BURN_VERDICT, N_RELAX_VERDICT))
    fid_T = float(np.median([v["fid_T_MB"] for v in vt_seed]))
    fid_id = float(np.median([v["fid_identity_MB"] for v in vt_seed]))
    fid_sb = float(np.median([v["fid_T_SB_control"] for v in vt_seed]))
    q2 = adjudicate_transform(fid_T, fid_id, fid_sb)
    results["Q2_transform"] = {"per_seed": vt_seed, "fid_T_MB_median": fid_T,
                               "fid_identity_MB_median": fid_id, "fid_T_SB_control_median": fid_sb,
                               "VERDICT": q2}

    results["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 100)
    print(f"Q1 CAPACITY  VERDICT: {q1['TOKEN']}  (knee MB={knee_MB} vs SB={knee_SB}, "
          f"ratio={q1['ratio_MB_over_SB']:.2f}; interior MB={q1['knee_interior_MB']} SB="
          f"{q1['knee_interior_SB']}, grid_top={q1['pgrid_max']})")
    print(f"    [reported-only] ρ_median={rho_med:.4f} -> Φ(K,ρ)={phi_med:+.4f} => sign-law predicts "
          f"{rho_report['sign_law_predicts']} (NOT the token)")
    print(f"Q2 TRANSFORM VERDICT: {q2['TOKEN']}  (fid_T={fid_T:.2f} fid_id={fid_id:.2f} "
          f"margin={fid_T-fid_id:.2f} SB-control={fid_sb:.2f})")
    print("=" * 100)
    with open(os.path.join(_HERE, "multiband_substrate_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + guards + pre-cert (fast); NOT verdict")
    ap.add_argument("--run", action="store_true", help="the frozen verdict grid (GATED)")
    ap.add_argument("--confirm-verdict", action="store_true")
    args = ap.parse_args()
    if args.smoke or not args.run:
        smoke()
        return
    if not args.confirm_verdict:
        sys.exit(f"VERDICT RUN GATED: requires --confirm-verdict AND {PREREG} git-committed BEFORE launch.")
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"VERDICT RUN GATED: {why}")
    run_verdict()


if __name__ == "__main__":
    main()
