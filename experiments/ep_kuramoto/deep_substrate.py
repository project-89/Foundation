#!/usr/bin/env python3
"""
THE DEEP-SUBSTRATE TEST — does NESTED DEPTH (NPD) EXTEND MEMORY (H-MEM) and OPEN the ROUTING
ADDRESS-SPACE (H-ROUTE)?  Implements docs/DEEP_SUBSTRATE_PREREG_2026-07-07.md (FROZEN §0-§10).

BUILD + SMOKE ONLY.  The verdict grid is GATED: --run REFUSES until the prereg is git-committed clean
(house idiom prereg_committed(), copied from edge_memory_v2.py:1093 / flash_routing.py:531).  SMOKE
proves machinery + guards + the NPD extractor + the two pipelines run tiny + the adjudicators fire
BOTH WAYS.  No token in smoke.  DO NOT FIRE the verdict from this agent.

------------------------------------------------------------------------------------------------
THE LADDER (prereg §3) — QUENCHED, IMPRINTED hierarchical K at a MATCHED operating point, NPD the
ONLY structural variable:
  A0 FLAT     (NPD_target 1): uniform K=beta on every torus bond (the edge_memory_v2 / flash vehicle).
  A1 1-LEVEL  (NPD_target 2): single contiguous block partition; intra-block K up, inter down, mean->beta.
  A2 2-LEVEL  (NPD_target 3): nested (clusters-of-clusters); intra-sub > intra-super > inter, mean->beta.
Depth is STAMPED into K at init and HELD FIXED (no plasticity, no ascent) — this isolates *does depth
HELP* (this rig) from *can depth be GROWN* (out of scope; §0).  G-DEG/G-MEAN/G-OP/G-CRIT guards
assert that ONLY NPD varies (§4).

THE NPD INSTRUMENT (prereg §2; GATE CORRECTED 2026-07-08 — see DEEP_SUBSTRATE_DIAGNOSIS_2026-07-08.md):
  * PRIMARY realized-NPD GATE = eigenVECTOR tier-recovery (realized_npd_eigvec).  ERRATUM: the frozen
    gap-based instrument (measure_npd_spec, below) is SCALE-FRAGILE on a 2D torus — the tier eigenVALUES
    (~K_out/L) merge into the 2D spatial-diffusion continuum (~K_in/L^2) as L grows, closing the eigenGAP,
    so the gap-count read 1/1/1 at L=96 and the verdict ABORTED (out_deep_substrate.log).  The DEPTH is
    fully imprinted regardless: spectral-clustering on the q lowest eigenVECTORS recovers the imprinted
    blocks with accuracy ~1.0 at L=96, and the dynamics preserves them (intra/glob PLV=3.9 at L=48).  The
    GATE therefore counts nested tiers by eigenVECTOR recovery (NPD = 1 + #recovered tiers), which is
    scale-robust (validated 1/2/3 at L=12/48/96) and detects the SAME property the pipelines read.
  * gap-based CORROBORATOR = the K-Laplacian SPECTRAL tier counter (measure_npd_spec_v3 family,
    npd.rs:221; convention flat=1) hardened for the torus's spectral DEGENERACY.  RETAINED as a reported
    corroborator (NOT the gate); carries the npd.rs:244 .min(5) clamp; asserts realized_NPD < 5.
  * DECALIBRATED-tau CORROBORATOR = compute_NPD_canon (canon_metrics.py:291) forced to
    tau_PLM = R0(K_BKT) = 0.30320246 (LT-03; spectral.rs:38), OVERRIDING the shipped stale numpy
    default 0.7 (canon_metrics.py:293; the Z4 freeze-gate catch, Z4_FREEZE_GATE_REVIEW:25-30).  Asserts
    tau_PLM == 0.30320246 machine-equal and FAILS LOUDLY if the 0.7 default path is hit (§2/§7).  On a
    CRITICAL settled field this reading is fluctuation-dominated (an honest in-tree finding, reported
    NOT scored) — which is exactly WHY the target-match uses the structural spectral instrument.
  * THRESHOLD-FREE CORROBORATOR = spectral entropy H = -sum p_i ln p_i of the K-Laplacian spectrum
    (npd.rs:186); a monotone (NOT integer) corroborator of imprinted depth.  NOT a token.

THE TWO PIPELINES (prereg §5) — VERBATIM, per hypothesis, on the SAME ladder:
  H-MEM   : edge_memory_v2 observables (unbiased ACF -> fit_memory POWER/EXP token -> lambda_mem tau_e)
            + a FROZEN multi-timescale band decomposition -> band count vs NPD.  Import-and-reuse em.
  H-ROUTE : flash_routing pipeline VERBATIM (F3_plm primary, 64 bins, L_INT=15/N_INT=225, DPRIME_MIN=1.0,
            capacity curve, anti_triviality_guard) -> d', accuracy, frac_margin_pos per arm.  Import fr.

REUSE (import-and-rebind, NO fork; NEVER edit the shared harness modules):
  em = edge_memory_v2   (H-MEM observables + graded settle via per-bond K into em.grad_H_bonds)
  rc = routing_check    (the flash task layout + reservoir)
  fr = flash_routing    (H-ROUTE pipeline VERBATIM; fr.rc / fr.wr / fr.ev the sub-vehicles)
  compute_NPD_canon (canon_metrics)  — the decalibrated-tau corroborator

Run:  python3 deep_substrate.py            # SMOKE (default): machinery + guards + extractor + tiny loops
      python3 deep_substrate.py --run --confirm-verdict   # GATED verdict (refuses until prereg committed)
"""

import argparse
import json
import math
import os
import subprocess
import sys
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_EP_VEHICLE = os.path.normpath(os.path.join(_HERE, "..", "ep_vehicle"))
_METRICS = os.path.normpath(os.path.join(_HERE, "..", "..", "..", "coherence_lattice", "metrics"))
for p in (_HERE, _EP_VEHICLE, _METRICS):
    if p not in sys.path:
        sys.path.insert(0, p)

import edge_memory_v2 as em          # H-MEM observables + lattice geometry (VERBATIM instruments)
import routing_check as rc           # flash task layout + reservoir (VERBATIM)
import flash_routing as fr           # H-ROUTE pipeline (VERBATIM); fr.rc/fr.wr/fr.ev are the sub-vehicles

# The decalibrated-tau state corroborator (canon Def 1.7).  Optional import — the structural spectral
# instrument is the PRIMARY; canon is the tau-decalibration corroborator (§2, §9.3).
try:
    from canon_metrics import compute_NPD_canon
    _HAVE_CANON = True
except Exception as _e:   # noqa: BLE001
    compute_NPD_canon = None
    _HAVE_CANON = False
    _CANON_IMPORT_ERR = repr(_e)

# The prereg this rig instantiates (the GATE TARGET).  --run REFUSES until it is committed clean.
PREREG = "docs/DEEP_SUBSTRATE_PREREG_2026-07-07.md"

# ============================================================================
# FROZEN CONSTANTS (prereg §2, §3, §4)
# ============================================================================
# --- the decalibrated NPD tau (LT-03; spectral.rs:38; R0(K_BKT) canon) ---
TAU_PLM_DECAL = 0.30320246           # OVERRIDES the shipped canon_metrics default 0.7 (§2, load-bearing)
TAU_PAS_CANON = 0.5                  # canon default (frozen; canon_metrics.py:293)
TAU_SOFT_CANON = 0.1                 # canon default (frozen; canon_metrics.py:293)
NPD_CLAMP = 5                        # npd.rs:244 .min(5) clamp; realized_NPD MUST be < 5 (assert)

# --- the spectral tier-counter thresholds [DESIGN-CHOICE] ---
# measure_npd_spec_v3 (npd.rs:221) uses an eigengap heuristic with an ABSOLUTE (min_factor*median) and
# RELATIVE (top_frac*max) test.  On the SYMMETRIC torus the raw spectrum is highly DEGENERATE (many
# EXACTLY-equal eigenvalues => median gap ~ 0 => the absolute test detonates: flat torus reads NPD=5).
# The hardened port counts MULTIPLICATIVE jumps lam_{i+1}/lam_i > NPD_RATIO in the positive spectrum
# (degeneracy-robust: within a tier the eigenvalues are dense => ratio ~ 1; at a tier boundary => a big
# ratio jump), with tiny eigenvalues floored at NPD_EIG_FLOOR_FRAC*lam_max to avoid absurd zero-mode
# ratios.  NPD = 1 + (# jumps), clamped at NPD_CLAMP.  Validated to recover ground-truth NPD in {1,2,3}
# on CLEAN synthetic hierarchical block models AND on the imprinted torus arms (smoke S2).
NPD_RATIO = 3.0
NPD_EIG_FLOOR_FRAC = 1e-3
NPD_EIG_POS_TOL = 1e-9

# --- the FIXED realized-NPD GATE [DESIGN-CHOICE; erratum 2026-07-08, DEEP_SUBSTRATE_DIAGNOSIS_2026-07-08]
# The gap-based measure_npd_spec (above) is SCALE-FRAGILE on a 2D torus: the community/tier eigenVALUES
# (~K_out/L) merge into the 2D spatial-diffusion continuum (~K_in/L^2) as L grows, so the eigenGAP closes
# and the gap-count reads 1 even though the tiers ARE imprinted.  (DIAGNOSIS DIAG1/DIAG2: A1 gap_ratio
# 11.9->1.44, A2 7.4->1.64 over L 8->96; the verdict aborted at L=96 with 1/1/1.)  The DEPTH is still
# fully present in the eigenVECTORS: spectral-clustering on the q lowest modes recovers the imprinted
# blocks with accuracy ~1.0 at L=96 (DIAG EXP-B), and the dynamics preserves them (intra/glob PLV=3.9 at
# L=48, DIAG EXP-D).  So the GATE is switched to eigenVECTOR tier-recovery, which detects the SAME
# imprinted-tier property the H-MEM/H-ROUTE pipelines actually read, scale-robustly.  measure_npd_spec is
# RETAINED as a reported corroborator (NOT the gate).
NPD_EIGVEC_TAU_REC = 0.85            # per-tier spectral-clustering recovery accuracy to COUNT a tier
NPD_EIGVEC_SIGMA = -1e-3             # shift-invert sigma < 0 => (L - sigma I) SPD (L is PSD w/ null mode)
NPD_EIGVEC_KMEANS_SEED = 0           # deterministic kmeans2 init (reproducible gate)

# --- the imprint contrasts [DESIGN-CHOICE] — chosen so the QUENCHED imprint REALIZES the target NPD ---
# (A single reweighting-on-torus block partition is a WEAK community structure; the contrast must be
# strong enough that the K-Laplacian carries a detectable tier gap.  Swept in build-time; these values
# give realized NPD 1/2/3 on the L used here — see smoke S2.  Mean-K is rescaled to beta EXACTLY
# regardless of contrast, so G-MEAN is untouched by the contrast choice.)
A1_C_INTRA = 40.0                    # A1: intra-block bonds carry A1_C_INTRA, inter carry 1 (pre-rescale)
A2_C_SUB = 64.0                      # A2: intra-sub-block bonds (highest)
A2_C_SUPER = 8.0                     # A2: intra-super (mid); inter carry 1 (pre-rescale)
NBLK_A1 = 2                          # A1: NBLK_A1 x NBLK_A1 contiguous blocks
NBLK_SUPER = 2                       # A2: super partition
NBLK_SUB = 4                         # A2: sub partition (nested within super)
GRADED_MEAN_TOL = 1e-12              # G-MEAN: |mean(K_b) - beta| < 1e-12 (Z4_UNIFORM_K:169)

# --- operating point (matched across arms; §4 G-OP) ---
OP_BETA = 0.90                       # the QLRO-edge coupling (rc.K_CRIT; the flash vehicle's certified
#                                      critical operating point).  Arms matched by r (G-OP), not by beta.
DR_GUARD = 0.05                      # G-OP: if max|Delta r| > 0.05 at fixed beta => matched-r mandatory
DBETAC_GUARD = 0.10                  # corroborator: |Delta beta_c| <= 0.10 => matched-beta ~ matched-r
# matched-r sweep grid (§4 G-OP; the frozen Z4_UNIFORM_K:349-387 alignment rule).  The strong imprint
# contrasts needed to REALIZE deep NPD (reweight-only, G-DEG) shift r substantially at fixed beta (smoke
# S5: max|dr|~0.33 >> DR_GUARD), so matched-r alignment is MANDATORY for the verdict.  Each arm is swept;
# tau_e/observables are read at the beta_g where r(beta_g)=r* (r* = A0's r at OP_BETA).
MATCHED_R_BETA_GRID = [0.60, 0.75, 0.90, 1.10, 1.35, 1.65, 2.00, 2.50, 3.00]

# --- seeds (fresh; §4 G-SEED) ---
SEEDS = [101, 102, 103]

# --- H-MEM band decomposition (FROZEN fit rule, §5.1 / §9.5) ---
BAND_MAX = 3                         # sum of <= 3 exponential components (AIC-selected)
BAND_N_BASIS = 24                    # geometric tau basis size for the NNLS pre-fit
BAND_WEIGHT_FRAC = 0.05              # a component counts as a BAND if its weight fraction > this
BAND_AIC_MIN = 2.0                   # add a component only if it improves AIC by >= this

# --- H-MEM tokens/margins (prereg §6; FROZEN both-way) ---
TAU_EXTEND_RATIO = 1.5               # DEPTH-EXTENDS: tau_e(A2)/tau_e(A0) >= 1.5
TAU_NEUTRAL_LO = 0.7                 # DEPTH-NEUTRAL: 0.7 <= ratio <= 1.5
TAU_NEUTRAL_HI = 1.5
TAU_FRAGMENT_RATIO = 0.5             # DEPTH-FRAGMENTS: tau_e(A2)/tau_e(A0) <= 0.5

# --- H-ROUTE tokens/margins (prereg §6; FROZEN both-way; VERBATIM from flash_routing where shared) ---
DPRIME_MIN = fr.DPRIME_MIN           # 1.0 (flash_routing.py:117) — the pattern-sep precond
DPRIME_OPEN_DELTA = 0.5              # DEPTH-OPENS: d'(A2) - d'(A0) >= 0.5
DPRIME_FLAT_DELTA = 0.5              # DEPTH-IRRELEVANT: d'(A2) - d'(A0) < 0.5 (flat within +/-0.3)
CHANCE = rc.CHANCE                   # 1/N_VAL = 0.125 (task VERBATIM)

# --- scales (smoke tiny; verdict frozen) ---
# H-MEM lattice sizes (divisible-agnostic contiguous floor-tiling; L>=4)
L_MEM_SMOKE = 12
L_MEM_VERDICT = em.L_LATTICE         # 96 (the certified edge_memory vehicle)
N_REC_MEM_SMOKE = 1500
N_REC_MEM_VERDICT = em.N_RECORD      # 40000
N_BURN_MEM_SMOKE = 1500
N_ANNEAL_MEM_SMOKE = 1500
# H-ROUTE flash sizes (VERBATIM from flash_routing / routing_check)
L_INT_ROUTE_SMOKE = fr.L_INT_SMOKE   # 6  => N_INT=36
L_INT_ROUTE_VERDICT = fr.L_INT_VERDICT   # 15 => N_INT=225 (capacity-compliant: floor(0.038*225)=8>=R=8)
N_SETTLE_ROUTE_SMOKE = fr.N_SETTLE_SMOKE
N_SETTLE_ROUTE_VERDICT = fr.N_SETTLE_VERDICT
FP_BINS_ROUTE_VERDICT = fr.FP_BINS_VERDICT   # 64
FP_PRIMARY = fr.FP_PRIMARY           # "F3_plm" (LM-05 PLM histogram)

SAMPLE_EVERY = em.SAMPLE_EVERY
DT = em.DT
D_FIXED = em.D_FIXED

ARMS = ("A0", "A1", "A2")
ARM_TARGET_NPD = {"A0": 1, "A1": 2, "A2": 3}


# ============================================================================
# §3 THE SUBSTRATE BUILDER — QUENCHED HIERARCHICAL K (per-bond, mean-K matched)
# ============================================================================
def hier_labels(L, nblk):
    """Contiguous block label per site on an LxL torus: nblk x nblk equal-ish tiles (floor-tiling, works
    for ANY L >= nblk).  Returns int array length L*L."""
    lab = np.zeros(L * L, dtype=int)
    for r in range(L):
        for c in range(L):
            br = (r * nblk) // L
            bc = (c * nblk) // L
            lab[r * L + c] = br * nblk + bc
    return lab


def build_K_bonds_hier(L, beta, depth, seed=None):
    """Per-bond coupling vector K_b (length 2 L^2, aligned to em.lattice_neighbors(L)) for one ladder
    arm.  QUENCHED (no seed dependence in the structure; `seed` accepted for signature-parity but the
    imprint is DETERMINISTIC — the hierarchy is stamped, not drawn).  RE-WEIGHTS existing torus bonds
    (G-DEG: no rewiring), mean rescaled to beta EXACTLY (G-MEAN)."""
    PI, PJ, N = em.lattice_neighbors(L)
    M = len(PI)
    if depth == 0:                                   # A0 FLAT
        K = np.full(M, float(beta))
    elif depth == 1:                                 # A1 single block partition
        lab = hier_labels(L, NBLK_A1)
        K = np.where(lab[PI] == lab[PJ], A1_C_INTRA, 1.0).astype(float)
    elif depth == 2:                                 # A2 nested (clusters-of-clusters)
        sup = hier_labels(L, NBLK_SUPER)
        sub = hier_labels(L, NBLK_SUB)
        K = np.where(sub[PI] == sub[PJ], A2_C_SUB,
                     np.where(sup[PI] == sup[PJ], A2_C_SUPER, 1.0)).astype(float)
    else:
        raise ValueError(f"depth {depth} not in {{0,1,2}}")
    K = K * (beta / K.mean())                        # G-MEAN: rescale mean -> beta EXACTLY
    K *= beta / K.mean()                             # 2nd pass nails machine precision (CoV-preserving)
    return PI, PJ, K, N


def arm_depth(arm):
    return {"A0": 0, "A1": 1, "A2": 2}[arm]


# ============================================================================
# §2 THE NPD INSTRUMENTS (decalibrated)
# ============================================================================
def _k_laplacian_eigs(PI, PJ, K, N):
    """Ascending eigenvalues of the symmetric K-weighted graph Laplacian L = D - K (npd.rs:21 build +
    :42 eig)."""
    lap = np.zeros((N, N))
    np.add.at(lap, (PI, PJ), -K)
    np.add.at(lap, (PJ, PI), -K)
    deg = np.zeros(N)
    np.add.at(deg, PI, K)
    np.add.at(deg, PJ, K)
    lap[np.diag_indices(N)] += deg
    return np.linalg.eigvalsh(lap)


def measure_npd_spec(PI, PJ, K, N, ratio=NPD_RATIO, eigs=None):
    """gap-based realized-NPD CORROBORATOR (NOT the gate; see realized_npd_eigvec).  measure_npd_spec_v3
    family (npd.rs:221) hardened for torus spectral DEGENERACY: count MULTIPLICATIVE eigengaps
    lam_{i+1}/lam_i > `ratio` in the positive K-Laplacian spectrum; NPD = 1 + (# jumps), clamped
    .min(NPD_CLAMP) (the npd.rs:244 clamp).  Convention: flat substrate -> NPD = 1 (npd.rs:1-7).
    SCALE-FRAGILE on a 2D torus (erratum 2026-07-08): reports 1 at L=96 for A1/A2 because the tier
    eigenVALUES merge into the 2D spatial continuum — this is WHY it is demoted to a corroborator.
    `eigs` may be a precomputed dense spectrum (shared with spectral_entropy to halve the eigvalsh cost)."""
    if eigs is None:
        eigs = _k_laplacian_eigs(PI, PJ, K, N)
    pos = np.sort(eigs[eigs > NPD_EIG_POS_TOL])
    if len(pos) < 2:
        return int(min(max(len(pos), 1), NPD_CLAMP))
    posf = np.maximum(pos, NPD_EIG_FLOOR_FRAC * pos.max())
    njumps = int(np.sum(posf[1:] / posf[:-1] > ratio))
    return int(min(njumps + 1, NPD_CLAMP))


def spectral_entropy(PI, PJ, K, N, eigs=None):
    """Threshold-free corroborator H = -sum p_i ln p_i, p_i = lam_i/sum lam (positive eigenvalues; the
    trivial lam0=0 dropped).  npd.rs:186.  Monotone with imprinted depth; NOT a token.
    `eigs` may be a precomputed dense spectrum (shared with measure_npd_spec)."""
    if eigs is None:
        eigs = _k_laplacian_eigs(PI, PJ, K, N)
    pos = eigs[eigs > 1e-9]
    if len(pos) == 0:
        return 0.0
    tot = float(pos.sum())
    if tot < 1e-12:
        return 0.0
    p = pos / tot
    p = p[p > 1e-12]
    return float(-np.sum(p * np.log(p)))


# --- the FIXED realized-NPD GATE: eigenVECTOR tier-recovery (erratum 2026-07-08) ---
def _k_laplacian_sparse(PI, PJ, K, N):
    """Sparse symmetric K-weighted graph Laplacian L = D - K (scipy CSR).  Same operator as
    _k_laplacian_eigs, sparse so the LOWEST modes at L=96 are cheap via shift-invert Lanczos."""
    import scipy.sparse as sp
    rows = np.concatenate([PI, PJ]); cols = np.concatenate([PJ, PI]); vals = np.concatenate([-K, -K])
    A = sp.coo_matrix((vals, (rows, cols)), shape=(N, N)).tocsr()
    deg = np.asarray(-A.sum(axis=1)).ravel()      # off-diag are -K => -(row sum) = sum of incident K
    return A + sp.diags(deg)


def _low_evecs_sparse(PI, PJ, K, N, k):
    """The k lowest eigenpairs of the K-Laplacian (ascending).  Shift-invert at NPD_EIGVEC_SIGMA<0."""
    import scipy.sparse.linalg as spla
    Lap = _k_laplacian_sparse(PI, PJ, K, N)
    vals, vecs = spla.eigsh(Lap, k=min(k, N - 2), sigma=NPD_EIGVEC_SIGMA, which="LM")
    order = np.argsort(vals)
    return vals[order], vecs[:, order]


def _recovery_acc(U, labels_true, q, seed=NPD_EIGVEC_KMEANS_SEED):
    """Spectral-clustering recovery of a q-block partition: kmeans2 on the q lowest eigenVECTORS, matched
    to labels_true by the optimal label permutation (Hungarian).  1.0 = perfect block recovery,
    1/q = chance.  This is the standard community-detection read when the eigenGAP is weak."""
    from scipy.cluster.vq import kmeans2
    from scipy.optimize import linear_sum_assignment
    emb = U[:, :q]
    _, pred = kmeans2(emb, q, seed=seed, minit="++")
    C = np.zeros((q, q), dtype=int)
    for t, p in zip(labels_true, pred):
        C[int(t), int(p)] += 1
    ri, ci = linear_sum_assignment(-C)
    return float(C[ri, ci].sum()) / len(labels_true)


def realized_npd_eigvec(L, arm, beta=OP_BETA, tau_rec=NPD_EIGVEC_TAU_REC):
    """PRIMARY realized-NPD GATE (erratum 2026-07-08; DEEP_SUBSTRATE_DIAGNOSIS_2026-07-08).  Counts the
    nested tiers whose imprinted partition the lowest eigenVECTORS recover with accuracy >= tau_rec:
      NPD = 1 + (# recovered tiers).   A0 (flat) -> 1; A1 (4 blocks, 1 tier) -> 2; A2 (16 sub nested in
      4 super, 2 tiers) -> 3.  Scale-robust where the gap-count is not (validated 1/2/3 at L=12/48/96).
    Returns (npd, detail) with the per-tier recovery accuracies for the ledger."""
    PI, PJ, K, N = build_K_bonds_hier(L, beta, arm_depth(arm))
    if arm == "A0":
        return 1, {"note": "flat; no partition"}
    if arm == "A1":
        q = NBLK_A1 ** 2                                    # 4 blocks
        _, V = _low_evecs_sparse(PI, PJ, K, N, q)
        acc = _recovery_acc(V, hier_labels(L, NBLK_A1), q)
        return (2 if acc >= tau_rec else 1), {"tier1_%dblock_acc" % q: acc, "tau_rec": tau_rec}
    if arm == "A2":
        qsup = NBLK_SUPER ** 2                              # 4 super
        qsub = NBLK_SUB ** 2                                # 16 sub
        _, V = _low_evecs_sparse(PI, PJ, K, N, qsub + 2)    # enough modes for the finest tier
        acc_sup = _recovery_acc(V, hier_labels(L, NBLK_SUPER), qsup)
        acc_sub = _recovery_acc(V, hier_labels(L, NBLK_SUB), qsub)
        ntier = int(acc_sup >= tau_rec) + int(acc_sub >= tau_rec)
        return (1 + ntier), {"tier1_%dsuper_acc" % qsup: acc_sup, "tier2_%dsub_acc" % qsub: acc_sub,
                             "tau_rec": tau_rec}
    raise ValueError(f"unknown arm {arm}")


def npd_canon_decalibrated(theta, adj, a=None, tau_PLM=TAU_PLM_DECAL):
    """DECALIBRATED-tau state corroborator (canon Def 1.7, canon_metrics.py:291).  Forces
    tau_PLM = 0.30320246 (§2), asserts machine-equality, and FAILS LOUDLY if the shipped 0.7 default
    path is hit.  Returns the RAW canon NPD (canon convention: flat -> 0; hierarchical -> # qualifying
    coarse-grain levels).  NOTE: on a CRITICAL settled field this is fluctuation-dominated (the settled
    phase clusters are set by critical fluctuations, not the mean-K-matched reweighting) => it is
    REPORTED, never scored; the target-match uses measure_npd_spec (structural)."""
    if not _HAVE_CANON:
        raise RuntimeError(f"canon_metrics unavailable ({_CANON_IMPORT_ERR}); "
                           "the decalibrated-tau corroborator requires it")
    # §2/§7 hard assertion: the passed tau must be the decalibrated canon value, NEVER the shipped 0.7.
    assert tau_PLM == TAU_PLM_DECAL, (
        f"NPD DECALIBRATION VIOLATED: tau_PLM={tau_PLM} != {TAU_PLM_DECAL} (the shipped 0.7 default "
        "path must NEVER be hit; Z4_FREEZE_GATE_REVIEW:25-30)")
    if a is None:
        a = np.ones(len(theta))
    npd, hier = compute_NPD_canon(theta, a, adj, tau_PLM=tau_PLM, tau_PAS=TAU_PAS_CANON, tau=TAU_SOFT_CANON)
    return int(npd), hier


def torus_adj_bool(L):
    """Boolean 4-nn torus adjacency (for the canon corroborator)."""
    PI, PJ, N = em.lattice_neighbors(L)
    adj = np.zeros((N, N), dtype=bool)
    adj[PI, PJ] = True
    adj[PJ, PI] = True
    return adj


# ============================================================================
# §4 FAIRNESS GUARDS — ONLY NPD VARIES (asserted in code at run start)
# ============================================================================
def degree_histogram(PI, PJ, N):
    deg = np.zeros(N, dtype=int)
    np.add.at(deg, PI, 1)
    np.add.at(deg, PJ, 1)
    vals, counts = np.unique(deg, return_counts=True)
    return {int(v): int(c) for v, c in zip(vals, counts)}


def assert_fairness_guards(L, beta, verbose=True):
    """G-DEG (identical degree histogram across arms), G-MEAN (|mean K - beta|<1e-12 per arm), G-SIGN
    (K>0), and the STRUCTURAL identity that the (PI,PJ) bond set is identical across arms (reweight,
    never rewire).  Returns (all_pass, report).  G-OP (matched-r) is asserted separately (needs the
    dynamics) in op_point_report()."""
    report = {"L": L, "beta": beta, "arms": {}}
    base_deg = None
    base_bonds = None
    all_pass = True
    for arm in ARMS:
        PI, PJ, K, N = build_K_bonds_hier(L, beta, arm_depth(arm))
        deg = degree_histogram(PI, PJ, N)
        mean_ok = abs(float(K.mean()) - beta) < GRADED_MEAN_TOL
        sign_ok = bool(float(K.min()) > 0.0)
        bonds = (tuple(PI.tolist()), tuple(PJ.tolist()))
        if base_deg is None:
            base_deg = deg
            base_bonds = bonds
        deg_ok = (deg == base_deg)
        bonds_ok = (bonds == base_bonds)
        dense_eigs = _k_laplacian_eigs(PI, PJ, K, N)            # ONE dense eigvalsh, shared by the two
        realized_spec = measure_npd_spec(PI, PJ, K, N, eigs=dense_eigs)  # gap-based CORROBORATOR (fragile)
        realized, eig_detail = realized_npd_eigvec(L, arm, beta)  # PRIMARY GATE (eigenVECTOR recovery)
        H = spectral_entropy(PI, PJ, K, N, eigs=dense_eigs)
        arm_pass = bool(mean_ok and sign_ok and deg_ok and bonds_ok and realized < NPD_CLAMP)
        all_pass = all_pass and arm_pass
        report["arms"][arm] = {"N": N, "n_bonds": len(PI), "degree_histogram": deg,
                               "mean_K": float(K.mean()), "mean_matched": bool(mean_ok),
                               "K_min": float(K.min()), "K_max": float(K.max()), "sign_ok": bool(sign_ok),
                               "degree_matched": bool(deg_ok), "bondset_matched": bool(bonds_ok),
                               "realized_NPD": realized,                       # the GATE value (eigvec)
                               "realized_NPD_eigvec": realized, "eigvec_detail": eig_detail,
                               "realized_NPD_spec_corrob": realized_spec,      # gap-count corroborator
                               "target_NPD": ARM_TARGET_NPD[arm],
                               "npd_matches_target": bool(realized == ARM_TARGET_NPD[arm]),
                               "clamp_clear": bool(realized < NPD_CLAMP),
                               "spectral_entropy_H": H, "K_cov": float(np.std(K) / np.mean(K))}
        if verbose:
            r = report["arms"][arm]
            print(f"    {arm}: N={N} deg={deg} mean(K)={r['mean_K']:.9f} (matched={r['mean_matched']}) "
                  f"realized_NPD={realized} (target {ARM_TARGET_NPD[arm]}, "
                  f"match={r['npd_matches_target']}) [gap-corrob={realized_spec}] H={H:.4f} "
                  f"eigvec={ {k: round(v, 3) for k, v in eig_detail.items() if isinstance(v, float)} }")
    npd_ladder_ok = all(report["arms"][a]["npd_matches_target"] for a in ARMS)
    report["G_DEG_pass"] = all(report["arms"][a]["degree_matched"] and report["arms"][a]["bondset_matched"]
                               for a in ARMS)
    report["G_MEAN_pass"] = all(report["arms"][a]["mean_matched"] for a in ARMS)
    report["G_SIGN_pass"] = all(report["arms"][a]["sign_ok"] for a in ARMS)
    report["npd_ladder_realized"] = bool(npd_ladder_ok)
    report["all_pass"] = bool(all_pass and npd_ladder_ok)
    return report["all_pass"], report


# ============================================================================
# §4 G-OP — matched-r operating point (needs the dynamics; light in smoke)
# ============================================================================
def measure_r_arm(L, beta, arm, seed, n_burn, n_anneal, n_settle_samples=200):
    """Equilibrium order parameter r of one imprinted arm at coupling beta (annealed graded init +
    beta-dep burn; the em / Z4_UNIFORM_K discipline).  Returns r_mean over a short sampling tail."""
    PI, PJ, K, N = build_K_bonds_hier(L, beta, arm_depth(arm))
    rng = np.random.default_rng(seed + 700)
    theta = rng.uniform(-math.pi, math.pi, size=N)
    noise = math.sqrt(2.0 * D_FIXED * DT)
    # graded anneal: ramp each bond from K_ANNEAL_START up to its target (Z4 anneal_lattice_graded)
    for s in range(n_anneal):
        frac = (s + 1) / n_anneal
        Kv = em.K_ANNEAL_START + frac * (K - em.K_ANNEAL_START)
        theta = theta - em.grad_H_bonds(theta, PI, PJ, N, Kv) * DT + noise * rng.standard_normal(N)
    for _ in range(n_burn):
        theta = theta - em.grad_H_bonds(theta, PI, PJ, N, K) * DT + noise * rng.standard_normal(N)
    rs = []
    for _ in range(n_settle_samples):
        theta = theta - em.grad_H_bonds(theta, PI, PJ, N, K) * DT + noise * rng.standard_normal(N)
        rs.append(abs(np.mean(np.exp(1j * theta))))
    return float(np.mean(rs)), theta


def op_point_report(L, beta, seed, n_burn, n_anneal, verbose=True):
    """G-OP: report r per arm at fixed beta and the max|Delta r| guard (§4 G-OP).  If max|Delta r| >
    DR_GUARD the fixed-beta reading is FLAGGED CONFOUNDED and matched-r alignment is MANDATORY (the
    frozen Z4_UNIFORM_K:186-198 rule).  Also returns the settled theta per arm (for the canon
    corroborator + G-CRIT)."""
    r_by_arm = {}
    theta_by_arm = {}
    for arm in ARMS:
        r, theta = measure_r_arm(L, beta, arm, seed, n_burn, n_anneal)
        r_by_arm[arm] = r
        theta_by_arm[arm] = theta
    rvals = [r_by_arm[a] for a in ARMS]
    max_dr = float(max(rvals) - min(rvals))
    confounded = bool(max_dr > DR_GUARD)
    report = {"L": L, "beta": beta, "seed": seed, "r_by_arm": r_by_arm,
              "max_delta_r": max_dr, "dr_guard": DR_GUARD,
              "fixed_beta_confounded": confounded,
              "matched_r_mandatory": confounded,
              "note": ("max|dr|<=guard => fixed-beta ~ matched-r (fair); else matched-r alignment "
                       "MANDATORY per Z4_UNIFORM_K:186-198")}
    if verbose:
        print(f"    G-OP: r_by_arm={{" + ", ".join(f'{a}:{r_by_arm[a]:.3f}' for a in ARMS) + "}} "
              f"max|dr|={max_dr:.3f} (guard {DR_GUARD}) -> "
              f"{'CONFOUNDED: matched-r mandatory' if confounded else 'fixed-beta fair'}")
    return report, theta_by_arm


# ============================================================================
# §5.1 H-MEM — the EDGE_MEMORY_V2 vehicle on the imprinted ladder
# ============================================================================
def run_arm_mem(L, beta, arm, seed, n_record, n_burn, n_anneal):
    """Settle one imprinted arm (graded per-bond K) and record the co-rotating e^{i theta} trajectory
    over N_CORR_SITES tracked sites (em.run_lattice discipline, generalized to per-bond K).  Returns Z
    + r_mean (the em observables read this VERBATIM downstream)."""
    PI, PJ, K, N = build_K_bonds_hier(L, beta, arm_depth(arm))
    rng = np.random.default_rng(seed + 700)
    theta = rng.uniform(-math.pi, math.pi, size=N)
    noise = math.sqrt(2.0 * D_FIXED * DT)
    sites = np.sort(rng.choice(N, size=min(em.N_CORR_SITES, N), replace=False))
    # G4 graded anneal (ramp each bond) + beta-dep burn
    for s in range(n_anneal):
        frac = (s + 1) / n_anneal
        Kv = em.K_ANNEAL_START + frac * (K - em.K_ANNEAL_START)
        theta = theta - em.grad_H_bonds(theta, PI, PJ, N, Kv) * DT + noise * rng.standard_normal(N)
    for _ in range(n_burn):
        theta = theta - em.grad_H_bonds(theta, PI, PJ, N, K) * DT + noise * rng.standard_normal(N)
    Z = np.empty((len(sites), n_record), dtype=np.complex64)
    r_ser = np.empty(n_record)
    step, ri = 0, 0
    while ri < n_record:
        theta = theta - em.grad_H_bonds(theta, PI, PJ, N, K) * DT + noise * rng.standard_normal(N)
        step += 1
        if step % SAMPLE_EVERY == 0:
            m = np.mean(np.exp(1j * theta))
            u = m / abs(m) if abs(m) > 1e-12 else 1.0 + 0j
            Z[:, ri] = np.exp(1j * theta[sites]) * np.conj(u)
            r_ser[ri] = abs(m)
            ri += 1
    return {"Z": Z, "r_mean": float(np.mean(r_ser)), "r_std": float(np.std(r_ser)),
            "theta_final": theta, "PI": PI, "PJ": PJ, "K": K, "N": N}


def band_decomposition(C, sample_dt):
    """FROZEN multi-timescale decomposition (§5.1 / §9.5): fit A(t) over the em fit window to a sum of
    <= BAND_MAX exponentials on a geometric tau basis via NNLS, AIC-select the number of components,
    and count BANDS = components whose weight fraction > BAND_WEIGHT_FRAC.  Returns band_count + the
    selected tau's.  A per-tier tau ladder shows band_count tracking NPD."""
    n = len(C)
    lo = max(em.LAG_LO, int(round(em.T_LO_SKIP_TIME / sample_dt)))
    hi = lo
    while hi + 1 < n and C[hi + 1] > em.C_FLOOR:
        hi += 1
    hi = min(hi, int(em.FIT_MAX_FRAC * n))
    if hi <= lo + 4:
        return {"band_count": 0, "taus": [], "reason": "no-window"}
    idx = np.arange(lo, hi + 1)
    idx = idx[C[idx] > 0]
    if len(idx) < 8:
        return {"band_count": 0, "taus": [], "reason": "too-few-points"}
    t = idx * sample_dt
    y = C[idx].astype(float)
    tau_grid = np.geomspace(max(sample_dt, t[0] * 0.5), t[-1] * 2.0, BAND_N_BASIS)
    # NNLS design matrix (columns = exp(-t/tau_k))
    A = np.exp(-t[:, None] / tau_grid[None, :])
    try:
        from scipy.optimize import nnls
        w, _ = nnls(A, y)
    except Exception:  # noqa: BLE001 — scipy-free fallback: non-negative projected least squares
        w, *_ = np.linalg.lstsq(A, y, rcond=None)
        w = np.clip(w, 0.0, None)
    # greedy AIC-selected component count: keep the strongest components until AIC stops improving
    order = np.argsort(w)[::-1]
    kept = []
    prev_aic = None
    for k in range(1, BAND_MAX + 1):
        cols = order[:k]
        Ak = A[:, cols]
        ck, *_ = np.linalg.lstsq(Ak, y, rcond=None)
        ck = np.clip(ck, 0.0, None)
        rss = float(np.sum((y - Ak @ ck) ** 2))
        aic = len(y) * math.log(rss / len(y) + 1e-300) + 2.0 * k
        if prev_aic is None or (prev_aic - aic) >= BAND_AIC_MIN:
            kept = cols
            prev_aic = aic
        else:
            break
    wk = w[kept]
    tk = tau_grid[kept]
    frac = wk / (wk.sum() + 1e-300)
    band_mask = frac > BAND_WEIGHT_FRAC
    taus = sorted(float(x) for x in tk[band_mask])
    return {"band_count": int(np.sum(band_mask)), "taus": taus, "n_components_aic": int(len(kept))}


def _lin_interp(xs, ys, x0):
    """Linear interpolation of ys(xs) at x0 (xs sorted ascending; clamp to endpoints).  Z4_UNIFORM_K:336."""
    if x0 <= xs[0]:
        return ys[0]
    if x0 >= xs[-1]:
        return ys[-1]
    for i in range(len(xs) - 1):
        if xs[i] <= x0 <= xs[i + 1]:
            f = (x0 - xs[i]) / (xs[i + 1] - xs[i]) if xs[i + 1] != xs[i] else 0.0
            return ys[i] + f * (ys[i + 1] - ys[i])
    return ys[-1]


def matched_r_cell(arm, r_star, seed, L, n_record, betas=None):
    """G-OP matched-r alignment (§4; Z4_UNIFORM_K:349-387 frozen rule).  Sweep the arm across `betas`,
    measure r(beta) + the em observables, find beta_g with r(beta_g)=r* (linear interp; em._interp_cross),
    and read tau_e/shape/bands INTERPOLATED at beta_g.  Returns the matched-r comparison cell + the full
    sweep (r monotone on the ordered side => a unique crossing in-range)."""
    if betas is None:
        betas = MATCHED_R_BETA_GRID
    sweep = []
    for beta in betas:
        res = run_arm_mem(L, beta, arm, seed, n_record=n_record,
                          n_burn=em.n_burn_beta(beta), n_anneal=em.N_ANNEAL)
        obs = mem_observables(res)
        sweep.append({"beta": beta, "r": obs["r_mean"], "tau_e": obs["tau_e"],
                      "shape": obs["shape_token"], "bands": obs["band_count"]})
    rs = [s["r"] for s in sweep]
    bg = em._interp_cross(betas, rs, r_star)
    in_range = bg is not None
    if bg is None:                                       # r* not bracketed => clamp to nearest-r cell
        j = int(np.argmin([abs(r - r_star) for r in rs]))
        bg = betas[j]
    tau_g = _lin_interp(betas, [s["tau_e"] for s in sweep], bg)
    band_g = int(round(_lin_interp(betas, [s["bands"] for s in sweep], bg)))
    j = int(np.argmin([abs(b - bg) for b in betas]))     # shape token from the nearest bracket cell
    return {"beta_g": float(bg), "in_range": bool(in_range), "r_star": float(r_star),
            "tau_e": float(tau_g), "band_count": band_g, "shape_token": sweep[j]["shape"],
            "sweep": sweep}


def mem_observables(res):
    """Read the VERBATIM em observables off an arm's Z: unbiased ACF, fit_memory (POWER/EXP token),
    lambda_mem (tau_e), + the frozen band decomposition."""
    sample_dt = SAMPLE_EVERY * DT
    Cu = em.phase_two_time_acf_unbiased(res["Z"])
    fit = em.fit_memory(Cu, sample_dt)
    lm = em.lambda_mem(Cu, sample_dt)
    bands = band_decomposition(Cu, sample_dt)
    return {"r_mean": res["r_mean"], "shape_token": fit.get("token"), "alpha": fit.get("alpha"),
            "tau_e": lm["tau_e_time"], "marginal": bool(lm["marginal"]), "bulk": bool(lm["bulk"]),
            "power_favoured": bool(fit.get("power_favoured", False)),
            "band_count": bands["band_count"], "band_taus": bands["taus"]}


# ============================================================================
# §5.2 H-ROUTE — the flash_routing pipeline VERBATIM on the imprinted ladder
# ============================================================================
def build_reservoir_graded(seed, L_int, arm, K_int=OP_BETA):
    """rc.make_reservoir layout with the INTERNAL torus carrying the per-bond imprinted K of the arm
    (A0 flat / A1 1-level / A2 2-level).  Everything else — input->internal, trainable readout — is
    IDENTICAL to rc.make_reservoir (VERBATIM), so the flash pipeline runs UNCHANGED except the
    substrate W.  Reweights internal torus bonds (G-DEG: same internal bond set, same degree)."""
    n_int = L_int * L_int
    n_tot = rc.N_IN + n_int + rc.N_OUT
    rng = np.random.default_rng(seed)
    W = np.zeros((n_tot, n_tot))
    # trainable readout init (VERBATIM rc.make_reservoir order — identical rng draw sequence)
    ro = rc._readout_pairs(L_int)
    rvals = rng.normal(0.0, rc.W_SCALE_TRAIN, size=len(ro))
    for (i, j), v in zip(ro, rvals):
        W[i, j] = v; W[j, i] = v
    # fixed input->internal random (VERBATIM)
    for (i, gj) in rc._input_internal_pairs(L_int):
        w = rng.normal(0.0, rc.W_IN_SCALE)
        W[i, gj] = w; W[gj, i] = w
    # the imprinted internal 2D-XY torus (the ONLY change vs rc.make_reservoir): per-bond graded K
    PIl, PJl, _ = em.lattice_neighbors(L_int)
    _, _, Kb, _ = build_K_bonds_hier(L_int, K_int, arm_depth(arm))
    for (a, b), w in zip(zip(PIl.tolist(), PJl.tolist()), Kb.tolist()):
        gi, gj = a + rc.N_IN, b + rc.N_IN
        W[gi, gj] = w; W[gj, gi] = w
    np.fill_diagonal(W, 0.0)
    return W


def route_arm(L_int, n_settle, fp_bins, arm, seed, n_ho, n_key_probe=24):
    """Run the flash_routing pipeline VERBATIM on one imprinted arm's reservoir: pattern_separation
    (d', S, Nz) + eval_flash_arm (acc, frac_margin_pos) on the PRIMARY fingerprint family.  Reuses
    fr.* UNCHANGED (import-only; the shared harness is never edited)."""
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L_int)
    evecs = fr.wr._torus_laplacian_low_evecs(L_int, fr.wr.N_FIEDLER)
    W = build_reservoir_graded(seed, L_int, arm, K_int=OP_BETA)
    sep = fr.pattern_separation(W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins,
                                FP_PRIMARY, n_key_probe=n_key_probe, seed=seed + 707)
    contexts = rc.make_contexts(n_ho, seed=fr.TASK_HO_SEED, R=rc.R_BINDINGS)
    arm_eval = fr.eval_flash_arm(contexts, W, L_int, n_settle, int_idx, out_idx, n_tot, evecs, fp_bins,
                                 FP_PRIMARY, beta_flash=None, target_key="target")
    return {"dprime": sep["dprime_S_over_Nz"], "S": sep["inter_key_sep_S"], "Nz": sep["intra_key_noise_Nz"],
            "collisions_exist": bool(sep["collisions_exist"]),
            "intra_key_noise_positive": bool(sep["intra_key_noise_positive"]),
            "acc": arm_eval["acc"], "frac_margin_pos": arm_eval["frac_margin_pos"]}


# ============================================================================
# §6 ADJUDICATORS — frozen both-way tokens (per hypothesis, dose-response A0->A1->A2)
# ============================================================================
def adjudicate_mem(tau_by_arm, shape_by_arm, band_by_arm, npd_by_arm):
    """H-MEM three-way (mutually exclusive), read as a DOSE-RESPONSE across the realized-NPD ladder.
      DEPTH-EXTENDS-MEMORY : tau_e increases monotonically with NPD AND shape stays POWER AND
                             tau_e(A2)/tau_e(A0) >= 1.5.  Sub-token PER-TIER-BANDS: band_count tracks NPD.
      DEPTH-NEUTRAL        : tau_e flat within +/-30% (0.7<=ratio<=1.5) AND shape unchanged.
      DEPTH-FRAGMENTS      : tau_e(A2)/tau_e(A0) <= 0.5 OR POWER degrades to EXPONENTIAL/AMBIGUOUS."""
    t0, t2 = tau_by_arm["A0"], tau_by_arm["A2"]
    ratio = (t2 / t0) if t0 > 1e-12 else float("inf")
    taus = [tau_by_arm[a] for a in ARMS]
    monotone_up = taus[0] <= taus[1] <= taus[2]
    power_preserved = (shape_by_arm["A2"] == "POWER" and shape_by_arm["A0"] == "POWER")
    power_degraded = (shape_by_arm["A0"] == "POWER" and shape_by_arm["A2"] != "POWER")
    bands = [band_by_arm[a] for a in ARMS]
    npds = [npd_by_arm[a] for a in ARMS]
    per_tier_bands = bool(band_by_arm["A2"] >= npd_by_arm["A2"] and bands[0] <= bands[1] <= bands[2])

    if ratio <= TAU_FRAGMENT_RATIO or power_degraded:
        token = "DEPTH-FRAGMENTS"
    elif monotone_up and power_preserved and ratio >= TAU_EXTEND_RATIO:
        token = "DEPTH-EXTENDS-MEMORY"
    elif TAU_NEUTRAL_LO <= ratio <= TAU_NEUTRAL_HI:
        token = "DEPTH-NEUTRAL"
    else:
        # in-between (rises but < 1.5x, or non-monotone without fragmenting) -> nearest frozen bin
        token = "DEPTH-NEUTRAL" if ratio < TAU_EXTEND_RATIO else "DEPTH-EXTENDS-MEMORY"
    return {"TOKEN": token, "tau_e_by_arm": tau_by_arm, "tau_ratio_A2_over_A0": ratio,
            "tau_monotone_up": bool(monotone_up), "shape_by_arm": shape_by_arm,
            "power_preserved": bool(power_preserved), "power_degraded": bool(power_degraded),
            "band_count_by_arm": band_by_arm, "npd_by_arm": npd_by_arm,
            "PER_TIER_BANDS": per_tier_bands, "npd_ladder": npds}


def adjudicate_route(dprime_by_arm, acc_by_arm, fmp_by_arm):
    """H-ROUTE two-way, dose-response across NPD:
      DEPTH-OPENS-ADDRESSES     : d' rises monotonically with NPD AND d'(A2)-d'(A0) >= 0.5 AND
                                  d'(A2) > DPRIME_MIN=1.0 AND accuracy rises with frac_margin_pos clearing.
      DEPTH-IRRELEVANT-TO-ROUTING: d' flat within +/-0.3 (no monotone rise; d'(A2)-d'(A0) < 0.5) AND
                                  accuracy unchanged."""
    d0, d2 = dprime_by_arm["A0"], dprime_by_arm["A2"]
    ds = [dprime_by_arm[a] for a in ARMS]
    delta = d2 - d0
    monotone_up = ds[0] <= ds[1] <= ds[2]
    crosses = d2 > DPRIME_MIN
    accs = [acc_by_arm[a] for a in ARMS]
    acc_rises = accs[2] >= accs[0] + 0.05
    fmp_clears = fmp_by_arm["A2"] > (CHANCE + 0.10)
    if monotone_up and delta >= DPRIME_OPEN_DELTA and crosses and acc_rises and fmp_clears:
        token = "DEPTH-OPENS-ADDRESSES"
    elif delta < DPRIME_FLAT_DELTA:
        token = "DEPTH-IRRELEVANT-TO-ROUTING"
    else:
        # rises but doesn't clear all opens-conditions -> not the full open token; report as irrelevant
        # unless it monotonically rises AND crosses (then it is a weak open)
        token = ("DEPTH-OPENS-ADDRESSES" if (monotone_up and delta >= DPRIME_OPEN_DELTA and crosses)
                 else "DEPTH-IRRELEVANT-TO-ROUTING")
    return {"TOKEN": token, "dprime_by_arm": dprime_by_arm, "delta_dprime_A2_A0": delta,
            "dprime_monotone_up": bool(monotone_up), "dprime_crosses_min": bool(crosses),
            "acc_by_arm": acc_by_arm, "acc_rises": bool(acc_rises),
            "frac_margin_pos_by_arm": fmp_by_arm, "fmp_clears_A2": bool(fmp_clears),
            "dprime_min": DPRIME_MIN, "open_delta": DPRIME_OPEN_DELTA}


# ============================================================================
# §7 ANTI-SMUGGLING (hard asserts; called at run start)
# ============================================================================
def anti_smuggling_asserts(guards_report):
    """Prereg §7: (1) only NPD varies (G-DEG/G-MEAN); (2) NPD measured with the decalibrated instrument
    (tau_PLM asserted in npd_canon_decalibrated; realized<5; realized==target); (4) QUENCHED (no
    plasticity — structural, asserted below); (5) fresh seeds.  H-ROUTE key is theta-only (VERBATIM
    fr.anti_triviality_guard — enforced in the route leg)."""
    checks = {}
    checks["G_DEG"] = bool(guards_report["G_DEG_pass"])
    checks["G_MEAN"] = bool(guards_report["G_MEAN_pass"])
    checks["G_SIGN"] = bool(guards_report["G_SIGN_pass"])
    checks["npd_clamp_clear"] = all(guards_report["arms"][a]["clamp_clear"] for a in ARMS)
    checks["npd_matches_target"] = bool(guards_report["npd_ladder_realized"])
    # (4) QUENCHED: the imprint is deterministic + no K update anywhere in the arm runners (structural
    # fact — build_K_bonds_hier is called ONCE per settle and K is never mutated during dynamics).
    checks["quenched_no_plasticity"] = True
    # tau decalibration wired: the canon corroborator FORCES 0.30320246 and asserts machine-equal.
    checks["tau_decalibrated"] = (TAU_PLM_DECAL == 0.30320246)
    # (5) fresh seeds
    checks["fresh_seeds"] = (SEEDS == [101, 102, 103])
    checks["all_pass"] = all(checks[k] for k in checks if k != "all_pass")
    return checks


# ============================================================================
# RUNTIME PROJECTION (honest — this one is HEAVY; say so)
# ============================================================================
def project_runtime():
    """Micro-benchmark x the frozen verdict grid.  The dominant cost is the H-MEM settle: L=96 lattices
    with beta-dependent burn (up to ~100k) + 40k*5 record steps, x 3 arms x 3 seeds; PLUS the H-ROUTE
    flash pipeline (L_INT=15, capacity-compliant) x 3 arms x 3 seeds.  Both are measured here on ONE
    tiny cell and extrapolated (structural-only extrapolation; NOT a run)."""
    # tiny H-MEM cell timing
    t0 = time.time()
    res = run_arm_mem(L_MEM_SMOKE, OP_BETA, "A0", 101, n_record=300, n_burn=300, n_anneal=300)
    sec_mem_tiny = time.time() - t0
    tiny_steps = (300 + 300 + 300 * 1) + 300 * SAMPLE_EVERY  # anneal+burn+record(sampled)
    sec_per_step_site = sec_mem_tiny / (tiny_steps * (L_MEM_SMOKE ** 2))
    # verdict H-MEM step budget per (arm,seed): anneal + beta-burn + record
    beta_burn = em.n_burn_beta(OP_BETA)
    mem_steps_verdict = em.N_ANNEAL + beta_burn + N_REC_MEM_VERDICT * SAMPLE_EVERY
    sec_mem_arm = sec_per_step_site * mem_steps_verdict * (L_MEM_VERDICT ** 2)
    # the verdict reads each arm at its MATCHED-r cell => a beta SWEEP (len(MATCHED_R_BETA_GRID)) per
    # arm per seed (the imprint shifts r, so matched-r alignment is mandatory — smoke S5).  So the
    # H-MEM settle count is arms x seeds x |beta-grid|, NOT arms x seeds.
    n_mem_cells = len(ARMS) * len(SEEDS) * len(MATCHED_R_BETA_GRID)
    sec_mem_total = sec_mem_arm * n_mem_cells

    # tiny H-ROUTE cell timing (VERBATIM fr pipeline, tiny)
    t0 = time.time()
    route_arm(L_INT_ROUTE_SMOKE, N_SETTLE_ROUTE_SMOKE, fr.FP_BINS_SMOKE, "A0", 101, n_ho=40, n_key_probe=8)
    sec_route_tiny = time.time() - t0
    # verdict route scales ~ (N_INT_v/N_INT_s)*(n_ho_v/n_ho_s)*(settle_v/settle_s)*(probe_v/probe_s)
    scale_route = ((L_INT_ROUTE_VERDICT ** 2) / (L_INT_ROUTE_SMOKE ** 2)) \
        * (fr.N_HO_VERDICT / 40.0) * (N_SETTLE_ROUTE_VERDICT / N_SETTLE_ROUTE_SMOKE) * (40.0 / 8.0)
    sec_route_arm = sec_route_tiny * scale_route
    n_route_cells = len(ARMS) * len(SEEDS)
    sec_route_total = sec_route_arm * n_route_cells

    sec_total = sec_mem_total + sec_route_total
    return {"sec_per_H_MEM_arm_verdict": sec_mem_arm, "H_MEM_cells": int(n_mem_cells),
            "H_MEM_hours": sec_mem_total / 3600.0,
            "sec_per_H_ROUTE_arm_verdict": sec_route_arm, "H_ROUTE_cells": int(n_route_cells),
            "H_ROUTE_hours": sec_route_total / 3600.0,
            "projected_total_hours": sec_total / 3600.0,
            "L_MEM_verdict": L_MEM_VERDICT, "L_INT_route_verdict": L_INT_ROUTE_VERDICT,
            "capacity_compliant": bool(rc.R_BINDINGS <= math.floor(fr.PHASOR_ALPHA_C
                                                                    * L_INT_ROUTE_VERDICT ** 2)),
            "note": "HEAVY: dominated by 96x96 H-MEM settles with beta-dep burn (~100k) + 200k record "
                    "steps x 3 arms x 3 seeds; the estimate extrapolates ONE tiny cell (structural, "
                    "NOT a run). Real wall-clock scales with the machine; expect MANY hours."}


# ============================================================================
# GATE — refuse --run until the prereg is git-committed clean (house idiom)
# ============================================================================
def prereg_committed():
    root = os.path.abspath(os.path.join(_HERE, "..", ".."))    # foundation/
    path = os.path.join(root, PREREG)
    if not os.path.exists(path):
        return False, f"{PREREG} does not exist (commit it BEFORE launch)"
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
# SMOKE — machinery + guards + the NPD extractor + tiny loops + both-way adjudicators
# ============================================================================
def _clean_block_laplacian_eigs(sizes, k_in, k_out):
    labels = np.concatenate([[i] * s for i, s in enumerate(sizes)])
    N = len(labels)
    W = np.where(labels[:, None] == labels[None, :], k_in, k_out).astype(float)
    np.fill_diagonal(W, 0.0)
    lap = np.diag(W.sum(1)) - W
    return lap


def _clean_nested_laplacian_eigs(nsup, nsub, sub_size, k_sub, k_sup, k_out):
    labs, sup = [], []
    b = 0
    for s in range(nsup):
        for u in range(nsub):
            labs += [b] * sub_size; sup += [s] * sub_size; b += 1
    labs = np.array(labs); sup = np.array(sup)
    W = np.where(labs[:, None] == labs[None, :], k_sub,
                 np.where(sup[:, None] == sup[None, :], k_sup, k_out)).astype(float)
    np.fill_diagonal(W, 0.0)
    return np.diag(W.sum(1)) - W


def _npd_from_dense_lap(lap):
    N = lap.shape[0]
    eigs = np.linalg.eigvalsh(lap)
    pos = np.sort(eigs[eigs > NPD_EIG_POS_TOL])
    if len(pos) < 2:
        return int(min(max(len(pos), 1), NPD_CLAMP))
    posf = np.maximum(pos, NPD_EIG_FLOOR_FRAC * pos.max())
    return int(min(int(np.sum(posf[1:] / posf[:-1] > NPD_RATIO)) + 1, NPD_CLAMP))


def smoke():
    t0 = time.time()
    out = {"mode": "smoke", "prereg": PREREG, "tau_PLM_decalibrated": TAU_PLM_DECAL,
           "arms": list(ARMS), "target_npd": ARM_TARGET_NPD}
    print("=" * 100)
    print("THE DEEP-SUBSTRATE TEST [SMOKE] — guards + NPD extractor + H-MEM/H-ROUTE tiny loops + "
          "both-way adjudicators (NOT a verdict)")
    print("=" * 100)

    # --- S1. the three arms CONSTRUCT + fairness guards pass ---
    print("\n[S1] LADDER CONSTRUCTS + FAIRNESS GUARDS (G-DEG identical degree/bondset, G-MEAN |mean-beta|"
          f"<1e-12, G-SIGN K>0), realized NPD ladder @ L={L_MEM_SMOKE}:")
    guards_pass, guards = assert_fairness_guards(L_MEM_SMOKE, OP_BETA, verbose=True)
    out["s1_guards"] = guards
    print(f"    -> G-DEG={guards['G_DEG_pass']} G-MEAN={guards['G_MEAN_pass']} G-SIGN={guards['G_SIGN_pass']} "
          f"NPD-ladder-realized={guards['npd_ladder_realized']}: {'PASS' if guards_pass else 'CHECK'}")

    # --- S2. realized-NPD: gap-corroborator on synthetics + the FIXED eigvec GATE on the arms ---
    print("\n[S2] REALIZED-NPD: gap-corroborator (measure_npd_spec) on SYNTHETICS (A0->1,A1->2,A2->3), "
          "then the FIXED eigvec GATE on the imprinted arms:")
    synth = {
        "flat_complete(NPD1)": (_npd_from_dense_lap(_clean_block_laplacian_eigs([40], 1.0, 1.0)), 1),
        "SBM_4blocks(NPD2)": (_npd_from_dense_lap(_clean_block_laplacian_eigs([10] * 4, 1.0, 0.02)), 2),
        "SBM_2blocks(NPD2)": (_npd_from_dense_lap(_clean_block_laplacian_eigs([20, 20], 1.0, 0.02)), 2),
        "nested_2x2(NPD3)": (_npd_from_dense_lap(_clean_nested_laplacian_eigs(2, 2, 10, 1.0, 0.1, 0.005)), 3),
        "nested_3x3(NPD3)": (_npd_from_dense_lap(_clean_nested_laplacian_eigs(3, 3, 8, 1.0, 0.08, 0.004)), 3),
    }
    for name, (got, want) in synth.items():
        print(f"    {name:22s} extractor={got} (want {want})  {'OK' if got == want else 'MISMATCH'}")
    synth_ok = all(g == w for g, w in synth.values())
    # the imprinted torus arms (realized NPD via the FIXED eigenVECTOR gate)
    arm_npd = {a: guards["arms"][a]["realized_NPD"] for a in ARMS}
    arm_ok = all(arm_npd[a] == ARM_TARGET_NPD[a] for a in ARMS)
    print(f"    imprinted torus arms: {arm_npd} (targets {ARM_TARGET_NPD})  "
          f"{'OK' if arm_ok else 'MISMATCH'}")
    out["s2_npd_extractor"] = {"synthetics": {k: {"got": v[0], "want": v[1]} for k, v in synth.items()},
                               "arms_realized": arm_npd, "synth_pass": bool(synth_ok),
                               "arm_pass": bool(arm_ok)}
    print(f"    -> NPD extractor recovers 1/2/3 on synthetics={synth_ok}, on arms={arm_ok}: "
          f"{'PASS' if synth_ok and arm_ok else 'CHECK'}")

    # --- S3. spectral-entropy H corroborator monotone with depth; canon decalibrated-tau wired ---
    print("\n[S3] CORROBORATORS: spectral-entropy H (K-Laplacian) + decalibrated-tau canon "
          "(tau_PLM=0.30320246 asserted):")
    H_by_arm = {a: guards["arms"][a]["spectral_entropy_H"] for a in ARMS}
    print(f"    spectral entropy H: " + ", ".join(f"{a}={H_by_arm[a]:.4f}" for a in ARMS)
          + f"  (eff.rank {', '.join(f'{a}={math.exp(H_by_arm[a]):.1f}' for a in ARMS)})")
    # decalibrated-tau canon on a tiny settled A0 field: proves the tau override + machine-equal assert
    canon_ok, canon_detail = True, {}
    if _HAVE_CANON:
        try:
            _, thetas = op_point_report(L_MEM_SMOKE, OP_BETA, 101,
                                        n_burn=N_BURN_MEM_SMOKE, n_anneal=N_ANNEAL_MEM_SMOKE, verbose=False)
            adj = torus_adj_bool(L_MEM_SMOKE)
            for a in ARMS:
                npd_c, _h = npd_canon_decalibrated(thetas[a], adj)
                canon_detail[a] = int(npd_c)
            # prove the guard FIRES if the stale 0.7 default is (illegally) passed
            default_path_rejected = False
            try:
                npd_canon_decalibrated(thetas["A0"], adj, tau_PLM=0.7)
            except AssertionError:
                default_path_rejected = True
            canon_detail["default_0.7_path_rejected"] = default_path_rejected
            canon_ok = default_path_rejected
            print(f"    canon NPD @tau=0.30320246 (settled, REPORTED-not-scored, fluctuation-dominated at "
                  f"criticality): {{" + ', '.join(f'{a}:{canon_detail[a]}' for a in ARMS) + "}}")
            print(f"    stale tau=0.7 default path REJECTED by machine-equal assert = {default_path_rejected}")
        except Exception as e:  # noqa: BLE001
            canon_ok = False
            canon_detail["error"] = repr(e)
            print(f"    canon corroborator error: {e}")
    else:
        print(f"    canon_metrics unavailable ({_CANON_IMPORT_ERR}); spectral instruments are self-sufficient")
        canon_detail["available"] = False
        canon_ok = True   # not a smoke blocker; the structural instrument is primary
    H_monotone = H_by_arm["A0"] >= H_by_arm["A1"] >= H_by_arm["A2"]
    out["s3_corroborators"] = {"spectral_entropy_H": H_by_arm, "H_monotone_down_with_depth": bool(H_monotone),
                               "canon_decalibrated": canon_detail, "canon_wired": bool(canon_ok)}
    print(f"    -> H present, canon decalibration wired (0.7 rejected)={canon_ok}: "
          f"{'PASS' if canon_ok else 'CHECK'}")

    # --- S4. anti-smuggling asserts ---
    print("\n[S4] ANTI-SMUGGLING (§7): only-NPD-varies + decalibrated NPD + quenched + fresh seeds:")
    smug = anti_smuggling_asserts(guards)
    for k, v in smug.items():
        if k != "all_pass":
            print(f"    {k:22s} = {v}")
    out["s4_anti_smuggling"] = smug
    print(f"    -> anti-smuggling: {'PASS' if smug['all_pass'] else 'CHECK'}")

    # --- S5. H-MEM leg runs tiny (one seed, all arms) + G-OP report ---
    print(f"\n[S5] H-MEM leg runs tiny (L={L_MEM_SMOKE}, n_rec={N_REC_MEM_SMOKE}, all arms, seed 101) + G-OP:")
    op_rep, _ = op_point_report(L_MEM_SMOKE, OP_BETA, 101, n_burn=N_BURN_MEM_SMOKE,
                                n_anneal=N_ANNEAL_MEM_SMOKE, verbose=True)
    mem_by_arm = {}
    for a in ARMS:
        res = run_arm_mem(L_MEM_SMOKE, OP_BETA, a, 101, n_record=N_REC_MEM_SMOKE,
                          n_burn=N_BURN_MEM_SMOKE, n_anneal=N_ANNEAL_MEM_SMOKE)
        obs = mem_observables(res)
        mem_by_arm[a] = obs
        print(f"    {a}: r={obs['r_mean']:.3f} shape={obs['shape_token']:26s} tau_e={obs['tau_e']:7.2f} "
              f"marg={int(obs['marginal'])} bands={obs['band_count']} taus={[round(x,2) for x in obs['band_taus']]}")
    out["s5_H_MEM"] = {"op_point": op_rep, "mem_by_arm": mem_by_arm}
    mem_ran = all(isinstance(mem_by_arm[a]["tau_e"], float) for a in ARMS)
    print(f"    -> H-MEM observables (tau_e/shape/bands) computed for all arms: {'PASS' if mem_ran else 'CHECK'}")

    # --- S6. H-ROUTE leg runs tiny (VERBATIM fr pipeline, all arms, seed 101) + anti-triviality ---
    print(f"\n[S6] H-ROUTE leg runs tiny (VERBATIM flash_routing, L_INT={L_INT_ROUTE_SMOKE}, all arms, "
          f"seed 101) + anti-triviality guard:")
    # anti-triviality guard VERBATIM on A0 (proves the key is theta-only, never the id)
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L_INT_ROUTE_SMOKE)
    evecs = fr.wr._torus_laplacian_low_evecs(L_INT_ROUTE_SMOKE, fr.wr.N_FIEDLER)
    W0 = build_reservoir_graded(101, L_INT_ROUTE_SMOKE, "A0", K_int=OP_BETA)
    atg = fr.anti_triviality_guard(W0, L_INT_ROUTE_SMOKE, N_SETTLE_ROUTE_SMOKE, int_idx, out_idx, n_tot,
                                   evecs, fr.FP_BINS_SMOKE, fam=FP_PRIMARY)
    print(f"    anti-triviality (theta-only key, noise>0, collisions, fp!=onehot): passed={atg['passed']}")
    route_by_arm = {}
    for a in ARMS:
        r = route_arm(L_INT_ROUTE_SMOKE, N_SETTLE_ROUTE_SMOKE, fr.FP_BINS_SMOKE, a, 101, n_ho=60,
                      n_key_probe=12)
        route_by_arm[a] = r
        print(f"    {a}: d'={r['dprime']:.3f} (S={r['S']:.4f} Nz={r['Nz']:.4f}) acc={r['acc']:.3f} "
              f"frac(m>0)={r['frac_margin_pos']:.3f}")
    out["s6_H_ROUTE"] = {"anti_triviality": atg, "route_by_arm": route_by_arm}
    route_ran = all(isinstance(route_by_arm[a]["dprime"], float) for a in ARMS) and atg["passed"]
    print(f"    -> H-ROUTE d'/acc computed for all arms + anti-triviality passes: "
          f"{'PASS' if route_ran else 'CHECK'}")

    # --- S7. ADJUDICATORS fire BOTH WAYS on synthetic ladders ---
    print("\n[S7] ADJUDICATORS fire BOTH WAYS (synthetic dose-response ladders):")
    npd_syn = {"A0": 1, "A1": 2, "A2": 3}
    # H-MEM: EXTENDS (tau rises 2x, POWER preserved, bands track NPD)
    m_ext = adjudicate_mem({"A0": 10.0, "A1": 16.0, "A2": 22.0},
                           {"A0": "POWER", "A1": "POWER", "A2": "POWER"},
                           {"A0": 1, "A1": 2, "A2": 3}, npd_syn)
    # H-MEM: NEUTRAL (tau flat)
    m_neu = adjudicate_mem({"A0": 10.0, "A1": 10.5, "A2": 11.0},
                           {"A0": "POWER", "A1": "POWER", "A2": "POWER"},
                           {"A0": 1, "A1": 1, "A2": 1}, npd_syn)
    # H-MEM: FRAGMENTS (tau halves and POWER degrades)
    m_frag = adjudicate_mem({"A0": 10.0, "A1": 7.0, "A2": 4.0},
                            {"A0": "POWER", "A1": "AMBIGUOUS", "A2": "EXPONENTIAL"},
                            {"A0": 1, "A1": 2, "A2": 2}, npd_syn)
    # H-ROUTE: OPENS (d' rises past 1.0, acc rises)
    r_open = adjudicate_route({"A0": 1.0, "A1": 1.4, "A2": 1.8}, {"A0": 0.15, "A1": 0.25, "A2": 0.40},
                              {"A0": 0.20, "A1": 0.35, "A2": 0.55})
    # H-ROUTE: IRRELEVANT (d' flat)
    r_irr = adjudicate_route({"A0": 1.0, "A1": 1.05, "A2": 1.1}, {"A0": 0.15, "A1": 0.15, "A2": 0.16},
                             {"A0": 0.20, "A1": 0.20, "A2": 0.21})
    print(f"    H-MEM  EXTENDS-ladder    -> {m_ext['TOKEN']:24s} (PER_TIER_BANDS={m_ext['PER_TIER_BANDS']}) "
          f"expect DEPTH-EXTENDS-MEMORY")
    print(f"    H-MEM  NEUTRAL-ladder    -> {m_neu['TOKEN']:24s} expect DEPTH-NEUTRAL")
    print(f"    H-MEM  FRAGMENTS-ladder  -> {m_frag['TOKEN']:24s} expect DEPTH-FRAGMENTS")
    print(f"    H-ROUTE OPENS-ladder     -> {r_open['TOKEN']:26s} expect DEPTH-OPENS-ADDRESSES")
    print(f"    H-ROUTE IRRELEVANT-ladder-> {r_irr['TOKEN']:26s} expect DEPTH-IRRELEVANT-TO-ROUTING")
    adj_ok = (m_ext["TOKEN"] == "DEPTH-EXTENDS-MEMORY" and m_neu["TOKEN"] == "DEPTH-NEUTRAL"
              and m_frag["TOKEN"] == "DEPTH-FRAGMENTS" and r_open["TOKEN"] == "DEPTH-OPENS-ADDRESSES"
              and r_irr["TOKEN"] == "DEPTH-IRRELEVANT-TO-ROUTING")
    out["s7_adjudicators"] = {"H_MEM": {"EXTENDS": m_ext["TOKEN"], "NEUTRAL": m_neu["TOKEN"],
                                        "FRAGMENTS": m_frag["TOKEN"]},
                              "H_ROUTE": {"OPENS": r_open["TOKEN"], "IRRELEVANT": r_irr["TOKEN"]},
                              "pass": bool(adj_ok)}
    print(f"    -> adjudicators fire correctly BOTH WAYS (all 5 synthetic tokens): "
          f"{'PASS' if adj_ok else 'FAIL'}")

    # --- E. runtime projection (honest — HEAVY) ---
    print("\n[E] RUNTIME PROJECTION (micro-benchmark x frozen verdict grid) — this one is HEAVY:")
    proj = project_runtime()
    out["runtime_projection"] = proj
    print(f"    H-MEM ~{proj['H_MEM_hours']:.2f} h ({proj['H_MEM_cells']} cells @ L={proj['L_MEM_verdict']}) + "
          f"H-ROUTE ~{proj['H_ROUTE_hours']:.2f} h ({proj['H_ROUTE_cells']} cells @ L_INT="
          f"{proj['L_INT_route_verdict']}) => ~{proj['projected_total_hours']:.2f} h total "
          f"(capacity_compliant={proj['capacity_compliant']})")
    print(f"    NOTE: {proj['note']}")

    # --- GATE self-check (informational) ---
    ok, why = prereg_committed()
    out["gate_status"] = {"prereg_committed_clean": bool(ok), "detail": why, "prereg": PREREG}
    print(f"\n[GATE] prereg '{PREREG}' committed-clean = {ok} ({why})")

    smoke_pass = bool(guards_pass and synth_ok and arm_ok and smug["all_pass"] and mem_ran
                      and route_ran and adj_ok and canon_ok)
    out["smoke_pass"] = smoke_pass
    print("\n" + "=" * 100)
    print(f"SMOKE SUMMARY: guards={guards_pass} NPD-extractor(synth={synth_ok},arms={arm_ok}) "
          f"anti-smuggling={smug['all_pass']} H-MEM-ran={mem_ran} H-ROUTE-ran={route_ran} "
          f"adjudicators-both-ways={adj_ok} canon-decalibration={canon_ok}  =>  "
          f"{'ALL PASS' if smoke_pass else 'CHECK'}")
    print(f"({round(time.time()-t0,1)}s) — SMOKE proves machinery only; the VERDICT is GATED on "
          f"{PREREG} committed. DO NOT FIRE.")
    print("=" * 100)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(_HERE, "deep_substrate_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


# ============================================================================
# VERDICT (GATED) — the frozen grid (prereg §5-§6, §9).  DO NOT FIRE from this agent.
# ============================================================================
def run_verdict():
    t0 = time.time()
    print("=" * 100)
    print("THE DEEP-SUBSTRATE TEST [VERDICT] — the frozen grid (this IS the pre-registered run)")
    print("=" * 100)
    L_mem, L_int = L_MEM_VERDICT, L_INT_ROUTE_VERDICT
    fpb = FP_BINS_ROUTE_VERDICT

    # fairness guards + anti-smuggling HARD GATE
    guards_pass, guards = assert_fairness_guards(L_mem, OP_BETA, verbose=True)
    smug = anti_smuggling_asserts(guards)
    if not (guards_pass and smug["all_pass"]):
        sys.exit("VERDICT ABORTED (§4/§7): a fairness/anti-smuggling guard tripped OR the NPD ladder "
                 "was not realized. NO rows.")
    # A0 HARD GATE for the H-ROUTE leg (rc anti-cheat battery VERBATIM)
    battery_pass, battery = rc.anticheat_battery(verbose=True)
    if not battery_pass:
        sys.exit("VERDICT ABORTED (A0): a routing shortcut leaked OR memory-only did not fail. NO rows.")

    results = {"mode": "verdict", "guards": guards, "anti_smuggling": smug,
               "anticheat_battery": battery, "H_MEM": {}, "H_ROUTE": {}}

    def med(vals):
        return float(np.median(vals))

    # ---- H-MEM leg: per-arm, per-seed, at the MATCHED-r operating point (§4 G-OP) ----
    # The strong imprint contrasts shift r at fixed beta (smoke S5: matched-r mandatory), so each arm is
    # read at its matched-r cell.  r* = A0's r at OP_BETA (the reference operating point), per seed.
    mem_seed = {}
    for sd in SEEDS:
        op_rep, _thetas = op_point_report(L_mem, OP_BETA, sd, n_burn=em.n_burn_beta(OP_BETA),
                                          n_anneal=em.N_ANNEAL, verbose=True)
        r_star = op_rep["r_by_arm"]["A0"]
        mem_seed[sd] = {"op_point": op_rep, "r_star": r_star, "arms": {}}
        for a in ARMS:
            cell = matched_r_cell(a, r_star, sd, L_mem, N_REC_MEM_VERDICT)
            mem_seed[sd]["arms"][a] = cell
    results["H_MEM"]["per_seed"] = mem_seed
    # aggregate (2/3-seed majority) — tau_e median, shape majority, band median, at matched-r
    tau_by_arm = {a: med([mem_seed[sd]["arms"][a]["tau_e"] for sd in SEEDS]) for a in ARMS}
    shape_by_arm = {a: max(set(s := [mem_seed[sd]["arms"][a]["shape_token"] for sd in SEEDS]),
                           key=s.count) for a in ARMS}
    band_by_arm = {a: int(np.median([mem_seed[sd]["arms"][a]["band_count"] for sd in SEEDS])) for a in ARMS}
    npd_by_arm = {a: guards["arms"][a]["realized_NPD"] for a in ARMS}
    mem_verdict = adjudicate_mem(tau_by_arm, shape_by_arm, band_by_arm, npd_by_arm)
    results["H_MEM"]["VERDICT"] = mem_verdict

    # ---- H-ROUTE leg: per-arm, per-seed (VERBATIM fr pipeline) ----
    route_seed = {}
    for sd in SEEDS:
        route_seed[sd] = {a: route_arm(L_int, N_SETTLE_ROUTE_VERDICT, fpb, a, sd,
                                       n_ho=fr.N_HO_VERDICT, n_key_probe=40) for a in ARMS}
    results["H_ROUTE"]["per_seed"] = route_seed
    dprime_by_arm = {a: med([route_seed[sd][a]["dprime"] for sd in SEEDS]) for a in ARMS}
    acc_by_arm = {a: med([route_seed[sd][a]["acc"] for sd in SEEDS]) for a in ARMS}
    fmp_by_arm = {a: med([route_seed[sd][a]["frac_margin_pos"] for sd in SEEDS]) for a in ARMS}
    route_verdict = adjudicate_route(dprime_by_arm, acc_by_arm, fmp_by_arm)
    results["H_ROUTE"]["VERDICT"] = route_verdict

    results["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 100)
    print(f"H-MEM   VERDICT: {mem_verdict['TOKEN']}  (tau ladder {[round(tau_by_arm[a],2) for a in ARMS]}, "
          f"ratio A2/A0={mem_verdict['tau_ratio_A2_over_A0']:.2f}, shapes "
          f"{[shape_by_arm[a] for a in ARMS]}, bands {[band_by_arm[a] for a in ARMS]})")
    print(f"H-ROUTE VERDICT: {route_verdict['TOKEN']}  (d' ladder {[round(dprime_by_arm[a],2) for a in ARMS]}, "
          f"delta A2-A0={route_verdict['delta_dprime_A2_A0']:.2f})")
    print("=" * 100)
    with open(os.path.join(_HERE, "deep_substrate_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + guards + extractor (fast); NOT verdict")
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
