#!/usr/bin/env python3
"""
THE FALSIFIER — 2D-XY FINITE-SIZE-SCALING SYMMETRIC-SWEEP TRIAL  (OWN NEW FILE, SWEEP_RECONCILIATION_2026-07-09.md §6)

Instantiates docs/FALSIFIER_PREREG_2026-07-09.md (frozen; the prereg WINS on any conflict) plus the audit's
F-SCHEDULE addition (ADVERSARIAL_AUDIT_2026-07-09.md §4/§5 item 2): "the falsifier as currently specified
(N-A..N-E) still tests 'optimum near 2/pi' -- a phase-multiplexed schedule arm should be added."

THE QUESTION (SWEEP_RECONCILIATION D1/D2/D3, §6).  passive_kernel.py's flagship negative
(PHYSICS-DECORATIVE: our critical lattice loses to a random reservoir on joint CSP) is CONFOUNDED TWICE:
  (D1) N3 (reservoir) had its spectral radius rho SWEPT to best-of-4 on the SAME held-out set it was scored
       on (selection-on-test); N0 (lattice) was PINNED at a doctrine constant K_CRIT=0.90 (passive_kernel.py:
       477,1674-1682) -- an asymmetric selection budget, not a physics finding.
  (D2) N0 was never AT criticality anyway (medium_bonds:624 builds an all-positive ferromagnet, r=~0.999,
       deep-ORDERED -- the K_CRIT label is a wrong-object import from routing_check.py:83, a DIFFERENT
       substrate).  So the all-to-all lattice used in passive_kernel has NO real critical point to be near.
This rig fixes BOTH: (a) a genuine 2D-XY torus WITH a real BKT critical point (finite-T Langevin, so a
marginal regime exists on-grid -- edge_memory_v2.py's substrate, K_int and beta=K/D SWEPT, not pinned);
(b) BOTH arms' operating point is selected by NESTED CV (inner fold selects, outer fold scores) at IDENTICAL
candidate-count and fold structure -- the PRIME DIRECTIVE.  It answers three questions in one instrument:
  (a) was PHYSICS-DECORATIVE artifact or real, under a symmetric sweep on a genuinely-critical substrate?
  (b) does computation peak anywhere near 2/pi = 0.6366197723675814 (the Edge Law as mind doctrine --
      W2_DIAGNOSIS Sec5 states "No BKT / 2/pi test exists at this scale"; this is the first)?
  (c) does a SCHEDULED operating point (write@weak -> retain@QLRO -> read@stiff, F-SCHEDULE) beat every
      PINNED (constant-K) point, matching the audit's synthesis that no sub-claim's own optimum sits at a
      single shared 2/pi (memory@bare-beta~1.12, learning@cold, separation@ordered)?

REUSE (by import, cited; this file adds NEW physics + NEW adjudication, not a fork of either rig):
  passive_kernel.py (pk)   -- the joint-CSP TASK GRAMMAR (G0/G2 graph families, M_VALUES=5 symbol alphabet,
      satisfied/joint_satisfaction/global_min_oracle/greedy_solves/genuinely_joint_fraction -- ALL
      B_BAND-independent, imported UNCHANGED), the EP-TRAINED-MOUTH protocol (train_mouth_ep/mouth_predict/
      mouth_dof/feat_phase/_standardize/gradcheck_mouth/_score_J -- generic over feature width, imported
      UNCHANGED), and the torus-neighbour/reservoir/shuffle DOF-matching machinery (_torus_neighbors,
      random_reservoir_bonds, shuffle_medium_bonds -- B_BAND-independent, imported UNCHANGED).
  edge_memory_v2.py (em)  -- the finite-T Langevin 2D-XY torus (grad_H_bonds idiom, G4 annealed-init
      hardening) and lambda_mem's 1/e-crossing interpolation (em.py:492-508) -- REUSED VERBATIM for the
      crossing logic; marginality THRESHOLDS are RESCALED to this rig's much shorter read window, and the
      ACF ESTIMATOR itself is this rig's OWN biased (not em's unbiased) direct autocorrelation (disclosed
      design choice, Sec PHASE-CERT / falsifier_2dxy.py's phase_certificate()/_biased_acf_scalar: em's
      absolute-time TAU_MARG_TIME=5.0 was calibrated for em's N_RECORD=40,000-sample memory-test and would
      never fire MARGINAL on this rig's ~200-400-sample window; em's UNBIASED autocorr_unbiased_scalar
      amplifies tail noise into spurious early 1/e-crossings at this much shorter N -- reusing either
      unmodified would be a silent same-instrument-wrong-scale bug, caught and fixed before the prereg froze).

SINS OF passive_kernel.py AVOIDED (named in the owning brief):
  :477   K_CRIT=0.90 PINNED for N0 while N3's rho is swept              -> BOTH N0'/N3' swept, nested CV.
  :1677-1678  best_rho = max(...) selected AND SCORED on the SAME g2_te -> inner fold selects, OUTER fold
              (never touched by the candidate search) scores.  Candidate counts for N0'/N3'/SCHEDULE are
              IDENTICAL (12-point grid) -- no arm gets a bigger or privileged search.

DESIGN DECISIONS DISCLOSED UP FRONT (so none are silent):
  1. UNIFORM-vs-HETEROGENEOUS medium: the structured lattice's per-edge weight IS heterogeneous
     (K_int*(1+hetero*|N(0,1)|), hetero=0.6, cited passive_kernel.py:632) so the degree+weight-preserving
     shuffle (N-B) is non-vacuous; a perfectly uniform 2D-XY torus would make shuffling a no-op.
  2. CAPACITY MANDATE ("load scaled with N"): B_BAND(L) = round(3*L/8) (3/6/12 oscillators-per-variable at
     L=8/16/32) -- the per-variable representational width scales with the lattice's linear size, so a
     bigger substrate is asked to carry a richer per-symbol code, not tested on a fixed 3-oscillator toy
     regardless of L.  Reproduced (parametrized) from pk's fixed-B_BAND=3 codeword/site-map/constraint-bond
     construction (pk.py:484-486,616-621,664-685) since pk hard-codes a MODULE-LEVEL B_BAND.
  3. INPUT MAP (N-D): the classification task's golden-hash-vs-similarity-preserving distinction (pk's
     golden_clamp vs m1) has no literal analogue for a FINITE, FULLY-ENUMERATED, discrete M=5 symbol
     alphabet (no held-out-synonym generalization axis exists in the CSP grammar).  The physically valid,
     solvability-preserving substitute: codeword(v) = base + 2*pi*(gold_a*v mod M)/M for a UNIT MULTIPLIER
     gold_a (an automorphism of Z_M, M=5 prime, gold_a in {1,2,3,4}).  gold_a=1 is the RING (adjacent labels
     adjacent in phase, "similarity-preserving", PRIMARY for all tokens).  gold_a=2 SCRAMBLES which physical
     ring-slot holds which integer label (0,2,4,1,3 order -- "meaning-blind") while remaining an EXACT
     automorphism, so provably the SAME constraint-bond phase-rotation mechanism (dp = 2*pi*(gold_a*off mod
     M)/M) still correctly implements the SAME symbolic constraints -- this is REQUIRED: a non-affine
     "golden" scramble would silently break task solvability, since phase-rotation bonds can only implement
     constraints that commute with the codeword map.  N-D is reported as a corroborating check (does N0'/N3'
     at their ALREADY-SELECTED operating point still work under gold_a=2), not a primary token axis.
  4. NO medium EP-training (unlike pk's N2/EP-LEARNING axis) -- out of scope per the owning brief's arm list
     (N0'/N3'/N-B/N-C/N-D/SCHEDULE; no EP-medium arm named).  N-B isolates STRUCTURE (degree+weight-preserving
     shuffle of the quenched heterogeneous pattern) vs the reservoir's genuinely-random topology, not
     learned-vs-random weights.
  5. Read-window averaging: the "settled" free-slot phase fed to the mouth is the CIRCULAR MEAN of e^{i
     theta} over the read window (not a single snapshot) -- appropriate for a FINITE-T stochastic process
     (a T=0 rig like pk's needs no such averaging; ours does, since a single sample is a noisy draw).
  6. NO basin-restart (pk's N_RESTART=3 best-of-by-energy, pk.py:822,900-907) -- a T=0-specific device to
     escape deterministic local minima.  Finite-T Langevin with an annealed ramp is ALREADY the
     escape-local-minima mechanism (thermal fluctuations); applying pk's restart on top would be a second,
     UNEVEN advantage not offered symmetrically the same way to every arm's physics.  Dropped for all arms
     alike (disclosed deviation from pk's design, not silent).
"""

import argparse
import itertools
import json
import math
import os
import subprocess
import sys
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
import passive_kernel as pk          # noqa: E402  (task grammar + EP mouth + DOF machinery, READ-ONLY reuse)
import edge_memory_v2 as em          # noqa: E402  (finite-T Langevin substrate + phase-cert machinery, READ-ONLY reuse)

PREREG = "docs/FALSIFIER_PREREG_2026-07-09.md"     # the frozen pre-registration this verdict answers to

# =====================================================================================================
# FROZEN CONSTANTS (verified on disk this session; anti-circularity -- appear in NO scoring margin except
# as the NAMED targets of the edge-locus drift test, which is the whole point of this rig)
# =====================================================================================================
TWO_OVER_PI = 2.0 / math.pi                      # 0.6366197723675814 -- K_BKT canon (R0Interval.lean:248)
R0_BKT = 0.30320246                              # R0(K_BKT) canon (spectral.rs:38) -- cited, NOT used in any margin
TAU_PLM = 0.30320246                             # same object as R0_BKT under its other program name -- cited only
BETA_BKT_LATTICE_REF = em.BETA_BKT_LATTICE_REF   # 1.12 -- BARE square-lattice BKT coupling (Hasenbusch 2005),
                                                  # cited from edge_memory_v2.py:67-68.  NOT the same object as
                                                  # 2/pi (RENORMALIZED K_R(Tc-)) -- the D3 bare/renormalized
                                                  # distinction is carried through explicitly, never conflated.
D_FIXED = em.D_FIXED                             # 1.0 -- Langevin temperature; beta=K/D so K IS the swept coupling
DT = em.DT                                       # 0.01 -- Euler-Maruyama step (em.py:64)

M_VALUES = pk.M_VALUES                           # 5 -- ring symbol alphabet (verified pk.py:473)
K_CONS = pk.K_CONS                               # 2.0 -- constraint bond strength (verified pk.py:476)
DISJ_BETA = pk.DISJ_BETA                         # 4.0 -- DISJ double-well softmax sharpness (verified pk.py:481)
CODE_SEED = pk.CODE_SEED                         # 89  -- frozen ring-codebook base-phase seed (verified pk.py:475)
MEDIUM_HETERO = pk.MEDIUM_HETERO                 # 0.6 -- per-edge weight heterogeneity (verified pk.py:480)
BETA_MOUTH = pk.BETA                             # 1.0 -- Gibbs temperature for the EP mouth (verified pk.py:96)
GOLD_A = 2                                       # N-D "meaning-blind" multiplier: gcd(2,5)=1, unit mod M=5

# --- capacity mandate: B_BAND(L) = round(3*L/8) ---
L_GRID = [8, 16, 32]
B_BAND_BASE, L_BASE = 3, 8


def b_band(L):
    return max(3, int(round(B_BAND_BASE * L / L_BASE)))


# --- frozen 12-point beta/rho/schedule-K_read grid: disordered -> critical (2/pi) -> lattice-edge
#     (1.05-1.15 densely bracketed, >=10 pts) -> deep ordered.  BOTH N0' and N3' (and SCHEDULE's K_read)
#     sweep this IDENTICAL numeric list -- the matched-cardinality, non-privileged candidate set. ---
BETA_GRID = [0.20, 0.35, 0.50, TWO_OVER_PI, 0.80, 1.00, 1.05, 1.10, 1.12, 1.15, 1.60, 3.00]
assert len(BETA_GRID) >= 10 and abs(BETA_GRID[3] - TWO_OVER_PI) < 1e-12
RHO_GRID = list(BETA_GRID)                        # IDENTICAL candidate set for the reservoir arm
SCHEDULE_K_READ_GRID = list(BETA_GRID)            # IDENTICAL candidate set for the schedule arm's stiff-end
SCHEDULE_K_WRITE = BETA_GRID[0]                   # 0.20 -- write@weak, fixed
SCHEDULE_K_RETAIN = TWO_OVER_PI                   # retain@QLRO (the doctrine's own mid-point), fixed
SCHEDULE_FRAC = (0.20, 0.50, 0.30)                # (write, retain, read) fraction of the total step budget
SMOKE_BETA_GRID = [BETA_GRID[0], TWO_OVER_PI, BETA_GRID[-1]]   # smoke's 3 points, a SUBSET of the frozen grid

# --- Langevin step budgets: (n_anneal, n_burn, n_read); COARSE = inner-fold candidate SCREENING fidelity,
#     FULL = outer-fold scoring fidelity.  IDENTICAL fidelity schedule for every arm (fairness beyond the
#     PRIME DIRECTIVE's selection-budget requirement). ---
VERDICT_FULL_STEPS = (300, 300, 200)     # total 800 (measured runtime headroom vs the 10h/10-core budget was
                                          # ~70x at the first-draft settings -- bumped for better physical
                                          # equilibration + phase-cert resolution; re-measured below)
VERDICT_COARSE_STEPS = (80, 80, 40)      # total 200
SMOKE_FULL_STEPS = (15, 15, 10)          # total 40
SMOKE_COARSE_STEPS = (6, 6, 4)           # total 16

# --- phase certificate (rescaled thresholds; em's 1/e-crossing MACHINERY reused verbatim, see module note) ---
TAU_MARG_FRAC = 0.06      # tau_e >= this fraction of the read window -> MARGINAL (censored-ish, slow).
                           # Calibrated (not guessed) against the BIASED-ACF estimator below: a synthetic
                           # AR(1) with true relaxation time >> the window still measures tau_e ~ 0.08*n_read
                           # (the biased estimator's own attenuation ceiling -- see precert_phase_certificate
                           # calibration in the module's dev notes / falsifier prereg Sec PHASE-CERT).
TAU_BULK_FRAC = 0.03      # tau_e <= this fraction -> fast/BULK
R_ORDER_THRESH = 0.40     # bulk |<e^{i theta}>| >= this (when not MARGINAL) -> ORDERED else DISORDERED
BULK_SAMPLE = 64          # max bulk sites sampled for the phase-cert order parameter
PRECERT_PHASE_N_READ = 150      # phase-cert ruler ALWAYS tested at this fixed window (pk.py's "precert ALWAYS
                                 # at VERDICT scale, independent of --smoke" idiom), not the production n_read.
PRECERT_PHASE_N_REPS = 24       # synthetic-ruler-only ensemble averaging (reduces single-draw ACF variance so
                                 # the DETECT/REJECT precert is a reliable seed-0 check; the REAL phase_certificate()
                                 # below uses a single real bulk_r series -- no replicate averaging, since the real
                                 # series already benefits from BULK_SAMPLE-site spatial averaging inside r(t) itself).

# --- nested-CV (PRIME DIRECTIVE: identical fold structure + candidate count for every swept arm) ---
N_INNER_FOLDS = 2
N_OUTER_FOLDS_BY_L = {8: 3, 16: 3, 32: 2}          # L=32 uses fewer outer folds (disclosed, brief-sanctioned)

# --- frozen verdict margins + resolution-vs-effect quantum (k=3 quanta minimum) ---
MARGIN_J = 0.08            # physics / schedule token margin, J units (rate in [0,1])
NEAR_TOL = 0.15            # edge-locus: |K*(Lmax) - target| <= this to call "NEAR" that target
DRIFT_MARGIN = 0.05        # edge-locus: distance to target must shrink by >= this from Lmin to Lmax
QUANTUM_MULT = 3           # margins must be >= QUANTUM_MULT * measurement_quantum(n_test)

# --- pre-cert margins (mirror pk.py's, cited) ---
PRECERT_J_MARGIN = 0.25
PRECERT_NULL_J_TOL = 0.10
GENUINELY_JOINT_FRAC_MIN = 0.30
DRIVE_VOID_TOL = 0.15      # smoke check: raw-drive J must sit within this of chance on genuinely-joint G2


def wrap(x):
    return pk.wrap(x)


# #####################################################################################################
# ############################  B_BAND-PARAMETRIZED TASK GRAMMAR  #####################################
# ####  reproduced from pk.py (cited per-function) because pk hard-codes a MODULE-LEVEL B_BAND=3;    ###
# ####  everything else (satisfied/joint_satisfaction/global_min_oracle/greedy_solves/               ###
# ####  genuinely_joint_fraction/gen_G0/gen_G2/make_instances/oracle_labels/analytic_chance) is       ###
# ####  B_BAND-INDEPENDENT (pure functions of M_VALUES-valued symbols) and imported from pk UNCHANGED.###
# #####################################################################################################
_PHI_CACHE = {}


def phi_table(B_BAND):
    """Ring codebook base phases, cached per B_BAND (pk.py:484-486 idiom, parametrized)."""
    if B_BAND not in _PHI_CACHE:
        rng = np.random.default_rng(CODE_SEED)
        psi = rng.uniform(-np.pi, np.pi, B_BAND)
        _PHI_CACHE[B_BAND] = np.stack([psi + 2.0 * np.pi * v / M_VALUES for v in range(M_VALUES)])
    return _PHI_CACHE[B_BAND]


def codeword(v, B_BAND, gold_a=1):
    """codeword(v) = base + 2*pi*(gold_a*v mod M)/M.  gold_a=1: RING (pk.py:489-490 exactly).  gold_a=GOLD_A:
    the N-D affine 'meaning-blind' automorphism (module docstring point 3) -- provably solvability-preserving
    because dp below is scaled by the SAME gold_a."""
    return phi_table(B_BAND)[(int(v) * gold_a) % M_VALUES]


def site_map_for_L(var_names, L, B_BAND):
    """Reproduced from pk.py:616-621, parametrized by B_BAND instead of pk's module constant."""
    assert len(var_names) <= L and B_BAND <= L
    smap = {}
    for k, name in enumerate(var_names):
        smap[name] = np.array([(k % L) * L + (cc % L) for cc in range(B_BAND)], dtype=int)
    return smap


def constraint_subbonds_L(inst, smap, B_BAND, gold_a=1):
    """Reproduced from pk.py:664-685, parametrized by B_BAND and gold_a (dp scaled by gold_a, matching
    codeword's scaling -- the automorphism consistency in the module docstring point 3)."""
    bi, bj, wmag, dph, grp = [], [], [], [], []
    g = 0
    for (i, j, kind, params) in inst["cons"]:
        si, sj = smap[i], smap[j]
        if kind == "DJ":
            for off in (params[0], params[1]):
                dp = 2.0 * np.pi * ((gold_a * off) % M_VALUES) / M_VALUES
                for m in range(B_BAND):
                    bi.append(int(si[m])); bj.append(int(sj[m])); wmag.append(K_CONS); dph.append(dp); grp.append(g)
            g += 1
        else:
            off = 0 if kind == "EQ" else params[0]
            dp = 2.0 * np.pi * ((gold_a * off) % M_VALUES) / M_VALUES
            for m in range(B_BAND):
                bi.append(int(si[m])); bj.append(int(sj[m])); wmag.append(K_CONS); dph.append(dp); grp.append(-1)
    return (np.array(bi, dtype=int), np.array(bj, dtype=int), np.array(wmag, dtype=float),
            np.array(dph, dtype=float), np.array(grp, dtype=int))


def init_theta_L(inst, L, smap, B_BAND, trial_seed, gold_a=1):
    """Reproduced from pk.py:743-752, parametrized."""
    n_tot = L * L
    rng = np.random.default_rng(trial_seed)
    theta = rng.uniform(-np.pi, np.pi, size=n_tot)
    clamp_idx = []
    for name, v in inst["clamp"].items():
        sites = smap[name]
        theta[sites] = codeword(v, B_BAND, gold_a)
        clamp_idx.extend(int(s) for s in sites)
    return theta, np.array(sorted(set(clamp_idx)), dtype=int)


def drive_readout_L(inst, L, smap, B_BAND, gold_a, trial_seed):
    """N-C: raw-drive, ONE feedforward sweep, NO propagation.  Reproduced from pk.py:825-853, parametrized."""
    theta, _ = init_theta_L(inst, L, smap, B_BAND, trial_seed, gold_a)
    clamped = set(inst["clamp"].keys())
    values = dict(inst["clamp"])
    determined = set(clamped)
    for (i, j, kind, params) in inst["cons"]:
        if kind == "DJ":
            continue
        delta = 0 if kind == "EQ" else params[0]
        if i in clamped and j not in determined:
            theta[smap[j]] = codeword((values[i] - delta) % M_VALUES, B_BAND, gold_a); determined.add(j)
        elif j in clamped and i not in determined:
            theta[smap[i]] = codeword((values[j] + delta) % M_VALUES, B_BAND, gold_a); determined.add(i)
    for name in inst["free"]:
        if name in determined:
            continue
        for (i, j, kind, params) in inst["cons"]:
            other = j if (i == name and j in clamped) else (i if (j == name and i in clamped) else None)
            if other is not None:
                theta[smap[name]] = codeword(values[other], B_BAND, gold_a); break
    return theta


def _pack_L(feats, labels, inst_id, slot_name, kept, B_BAND):
    """pk._pack (pk.py:915-917) hardcodes the EMPTY-case shape to pk's own module B_BAND=3 -- a real bug if
    reused directly here (our B_BAND varies by L).  Fixed, parametrized."""
    return (np.array(feats) if feats else np.zeros((0, 2 * B_BAND)),
            np.array(labels, dtype=int), np.array(inst_id, dtype=int), slot_name, kept)


def mouth_dof_L(B_BAND):
    return pk.mouth_dof(B_BAND, M_VALUES)


# #####################################################################################################
# ##############################  FINITE-T LANGEVIN 2D-XY SUBSTRATE  ##################################
# ####  torus geometry (pk._torus_neighbors, B_BAND-independent, imported unchanged) + a finite-T     ###
# ####  Euler-Maruyama step combining: (a) the medium (em.grad_H_bonds idiom, em.py:194-200, extended ###
# ####  to a per-edge-weighted torus) and (b) the task constraint bonds incl. DISJ softmax double-well###
# ####  (pk.settle_csp's per-step gradient body, pk.py:711-734, refactored to a standalone callable). ###
# #####################################################################################################
def _grad_csp(theta, med, sub, n_tot):
    """ONE gradient evaluation of H = -sum_med w cos(dtheta) - sum_func w cos(dtheta-dph)
    - sum_DISJ softmax double-well.  Refactored from the inner-loop body of pk.settle_csp (pk.py:711-734)."""
    mbi, mbj, mw, mdph = med
    g = np.zeros(n_tot)
    d = theta[mbi] - theta[mbj] - mdph
    s = mw * np.sin(d); np.add.at(g, mbi, s); np.add.at(g, mbj, -s)
    sbi, sbj, sw, sdph, sgrp = sub
    if len(sbi):
        fmask = sgrp < 0
        if fmask.any():
            fbi, fbj, fw, fdph = sbi[fmask], sbj[fmask], sw[fmask], sdph[fmask]
            d = theta[fbi] - theta[fbj] - fdph
            s = fw * np.sin(d); np.add.at(g, fbi, s); np.add.at(g, fbj, -s)
        dmask = ~fmask
        if dmask.any():
            dbi, dbj, dw, ddph, dgrp = sbi[dmask], sbj[dmask], sw[dmask], sdph[dmask], sgrp[dmask]
            for gid in np.unique(dgrp):
                sel = np.where(dgrp == gid)[0]
                offs = ddph[sel]
                dloc = theta[dbi[sel]] - theta[dbj[sel]] - offs
                c = np.cos(dloc)
                uoff = np.unique(offs)
                masks = [offs == uo for uo in uoff]
                Cw = np.stack([c[mk] for mk in masks])
                Z = np.exp(DISJ_BETA * (Cw - Cw.max(0, keepdims=True)))
                SIG = Z / Z.sum(0, keepdims=True)
                for wi, mk in enumerate(masks):
                    s = dw[sel][mk] * SIG[wi] * np.sin(dloc[mk])
                    np.add.at(g, dbi[sel][mk], s); np.add.at(g, dbj[sel][mk], -s)
    return g


def medium_bonds_hetero_unit(L, seed, hetero=MEDIUM_HETERO):
    """UNIT-scale (K=1 baseline) heterogeneous ferromagnetic torus; actual weight = K_scale*w_unit at
    settle time.  Reproduced/parametrized from pk.medium_bonds (pk.py:624-634)."""
    bi, bj = pk._torus_neighbors(L)
    rng = np.random.default_rng(seed + 313)
    w_unit = 1.0 + hetero * np.abs(rng.normal(0.0, 1.0, len(bi)))
    return bi, bj, w_unit, np.zeros(len(bi))


def reservoir_bonds_unit(L, seed):
    """UNIT-scale (spectral radius EXACTLY 1.0) generic random reservoir couplings on the SAME torus edge
    set (matched connectivity/degree).  Reproduced/parametrized from pk.random_reservoir_bonds (pk.py:645-661)
    so the identical anneal-ramp machinery applies fairly to both N0' and N3'."""
    bi, bj = pk._torus_neighbors(L)
    rng = np.random.default_rng(seed + 2718)
    w = rng.normal(0.0, 1.0, len(bi))
    n_tot = L * L
    W = np.zeros((n_tot, n_tot))
    W[bi, bj] = w; W[bj, bi] = w
    ev = np.linalg.eigvalsh(W)
    sr = float(np.max(np.abs(ev))) + 1e-12
    return bi, bj, w / sr, np.zeros(len(bi))


def shuffle_medium_unit(med_unit, seed):
    return pk.shuffle_medium_bonds(med_unit, seed)          # B_BAND-independent, imported unchanged


def settle_const_K(theta0, med_unit, K_target, sub, n_tot, clamp_idx, n_anneal, n_burn, n_read, D, dt,
                    seed, bulk_sites, free_sites_all, K_start):
    """G4-style linear coupling-ramp anneal (em.anneal_lattice idiom, em.py:218-228) -> burn -> read
    (accumulate the free-slot circular mean + the bulk order-parameter series for the phase certificate).
    Dirichlet clamp: gradient zeroed AND the site hard-reset every step (noise would otherwise perturb a
    zero-gradient site at finite T -- a real difference from pk's T=0 rig, where zero-gradient alone suffices)."""
    rng = np.random.default_rng(seed)
    theta = theta0.copy()
    noise = math.sqrt(2.0 * D * dt)
    mbi, mbj, w_unit, mdph = med_unit
    for s in range(n_anneal):
        frac = (s + 1) / max(n_anneal, 1)
        K = K_start + frac * (K_target - K_start)
        med = (mbi, mbj, w_unit * K, mdph)
        g = _grad_csp(theta, med, sub, n_tot); g[clamp_idx] = 0.0
        theta = theta - g * dt + noise * rng.standard_normal(n_tot)
        theta[clamp_idx] = theta0[clamp_idx]
    med = (mbi, mbj, w_unit * K_target, mdph)
    for _ in range(n_burn):
        g = _grad_csp(theta, med, sub, n_tot); g[clamp_idx] = 0.0
        theta = theta - g * dt + noise * rng.standard_normal(n_tot)
        theta[clamp_idx] = theta0[clamp_idx]
    acc = np.zeros(len(free_sites_all), dtype=complex) if free_sites_all is not None and n_read > 0 else None
    bulk_r = np.empty(n_read) if bulk_sites is not None and n_read > 0 else None
    for k in range(n_read):
        g = _grad_csp(theta, med, sub, n_tot); g[clamp_idx] = 0.0
        theta = theta - g * dt + noise * rng.standard_normal(n_tot)
        theta[clamp_idx] = theta0[clamp_idx]
        if acc is not None:
            acc += np.exp(1j * theta[free_sites_all])
        if bulk_r is not None:
            bulk_r[k] = abs(np.mean(np.exp(1j * theta[bulk_sites])))
    theta_out = theta.copy()
    if acc is not None and n_read > 0:
        theta_out[free_sites_all] = np.angle(acc / n_read)
    return theta_out, (bulk_r if bulk_r is not None else np.array([]))


def settle_scheduled(theta0, med_unit, schedule, sub, n_tot, clamp_idx, D, dt, seed, bulk_sites, free_sites_all):
    """THE SCHEDULE arm (F-SCHEDULE, ADVERSARIAL_AUDIT_2026-07-09.md Sec4/Sec5#2): a PIECEWISE K_int(t) --
    write@weak -> retain@QLRO(2/pi) -> read@stiff(candidate) -- over the SAME total step budget as the
    constant-K arms (fairness).  Recording (for both the mouth feature and the phase certificate) happens
    ONLY during the final (read) phase, i.e. after the schedule has already imprinted+retained."""
    K_write, n_w, K_retain, n_r, K_read, n_rd = schedule
    rng = np.random.default_rng(seed)
    theta = theta0.copy()
    noise = math.sqrt(2.0 * D * dt)
    mbi, mbj, w_unit, mdph = med_unit

    def _phase(K, n_steps, record):
        nonlocal theta
        acc_l = np.zeros(len(free_sites_all), dtype=complex) if (record and free_sites_all is not None and n_steps > 0) else None
        bulk_l = np.empty(n_steps) if (record and bulk_sites is not None and n_steps > 0) else None
        med = (mbi, mbj, w_unit * K, mdph)
        for k in range(n_steps):
            g = _grad_csp(theta, med, sub, n_tot); g[clamp_idx] = 0.0
            theta = theta - g * dt + noise * rng.standard_normal(n_tot)
            theta[clamp_idx] = theta0[clamp_idx]
            if record:
                if acc_l is not None:
                    acc_l += np.exp(1j * theta[free_sites_all])
                if bulk_l is not None:
                    bulk_l[k] = abs(np.mean(np.exp(1j * theta[bulk_sites])))
        return acc_l, bulk_l

    _phase(K_write, n_w, False)
    _phase(K_retain, n_r, False)
    acc, bulk_r = _phase(K_read, n_rd, True)
    theta_out = theta.copy()
    if acc is not None and n_rd > 0:
        theta_out[free_sites_all] = np.angle(acc / n_rd)
    return theta_out, (bulk_r if bulk_r is not None else np.array([]))


def schedule_phase_steps(total_steps_tuple):
    total = sum(total_steps_tuple)
    n_w = int(round(SCHEDULE_FRAC[0] * total))
    n_r = int(round(SCHEDULE_FRAC[1] * total))
    n_rd = total - n_w - n_r
    return n_w, n_r, n_rd


# #####################################################################################################
# ##############################  PHASE CERTIFICATE (r, tau_e, marginality)  ##########################
# ####  em.autocorr_unbiased_scalar + em.lambda_mem's 1/e-crossing interpolation REUSED verbatim      ###
# ####  (em.py:337-349, 492-508); classification thresholds RESCALED to this rig's window (module     ###
# ####  docstring: reusing em's absolute-time TAU_MARG_TIME=5.0 on a ~100-sample window would never    ###
# ####  fire MARGINAL -- a silent wrong-scale bug, so this rig defines its OWN fraction-of-window      ###
# ####  thresholds, disclosed as a DESIGN-CHOICE distinct from em's dedicated FSS/BKT-jump precision). ###
# #####################################################################################################
def _biased_acf_scalar(x):
    """Direct (Bartlett-BIASED, i.e. divide-by-n not divide-by-(n-lag)) real-scalar autocorrelation.  em's
    OWN autocorr_unbiased_scalar (em.py:337-349) is deliberately UNBIASED (divide by n-lag) to avoid a FALSE
    NEGATIVE on em's dedicated memory-test (its N_RECORD=40,000 window makes the n/(n-lag) correction safe).
    On THIS rig's much shorter (~100-200 sample) read window, that same unbiased correction amplifies tail
    noise enough to manufacture spurious early 1/e-crossings (measured: it made a synthetic tau=6 series read
    as tau_e~1, i.e. it FAILED to detect its own plant -- verified via precert_phase_certificate before this
    rig's thresholds were frozen).  The biased estimator trades a (documented, conservative) UNDERESTIMATE of
    tau_e for much lower variance at short N -- the right trade for a short-window rig, the opposite of em's."""
    x = np.asarray(x, dtype=float)
    n = len(x)
    x = x - x.mean()
    c = np.correlate(x, x, mode="full")[n - 1:]
    if c[0] < 1e-12:
        return np.zeros(n)
    return c / c[0]


def phase_certificate(bulk_r_series, n_read):
    if bulk_r_series is None or len(bulk_r_series) < 8:
        return {"r_mean": float("nan"), "tau_e_samples": float("nan"), "label": "UNSCORED"}
    acf = _biased_acf_scalar(np.asarray(bulk_r_series, dtype=float))
    lm = em.lambda_mem(acf, sample_dt=1.0)                  # 1/e-crossing INTERPOLATION reused (em.py:492-508)
    tau_e = lm["tau_e_time"]
    r_mean = float(np.mean(bulk_r_series))
    marginal = tau_e >= TAU_MARG_FRAC * max(n_read, 1)
    bulk_fast = tau_e <= TAU_BULK_FRAC * max(n_read, 1)
    if marginal:
        label = "MARGINAL"
    elif r_mean >= R_ORDER_THRESH:
        label = "ORDERED"
    else:
        label = "DISORDERED"
    return {"r_mean": r_mean, "tau_e_samples": float(tau_e), "censored": bool(lm["censored"]),
            "marginal_by_window_frac": bool(marginal), "bulk_fast_by_window_frac": bool(bulk_fast), "label": label}


def synth_relaxing_series(tau_samples, n, seed, noise=0.05):
    """A synthetic order-parameter-like series with a KNOWN exponential relaxation time (in SAMPLE units),
    for the phase-certificate ruler's DETECT/REJECT pre-cert."""
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    phi = math.exp(-1.0 / max(tau_samples, 1e-6))
    level = 0.5
    for t in range(1, n):
        x[t] = level + phi * (x[t - 1] - level) + rng.normal(0, noise)
    x[0] = level
    return np.clip(x, 0.0, 1.0)


def precert_phase_certificate(n_read=None, seed=0):
    """ALWAYS run at the fixed PRECERT_PHASE_N_READ window (pk.py's 'precert ALWAYS at VERDICT scale,
    independent of --smoke' idiom) -- the ruler's DETECT/REJECT power must not be judged on smoke's tiny
    production window.  The synthetic plant is ENSEMBLE-AVERAGED over PRECERT_PHASE_N_REPS independent draws
    before the ACF is computed (module note on phase_certificate/_biased_acf_scalar: this mimics the real
    signal's own BULK_SAMPLE-site spatial averaging, which a single univariate synthetic draw lacks)."""
    n = PRECERT_PHASE_N_READ
    tau_slow = 1.5 * n     # true relaxation time far exceeds the window -- the estimator's own ceiling below
    tau_fast = 0.01 * n

    def _avg_acf(tau, sd):
        accs = [_biased_acf_scalar(synth_relaxing_series(tau, n, sd * 1000 + r)) for r in range(PRECERT_PHASE_N_REPS)]
        return np.mean(accs, axis=0)

    lm_slow = em.lambda_mem(_avg_acf(tau_slow, seed), sample_dt=1.0)
    lm_fast = em.lambda_mem(_avg_acf(tau_fast, seed + 1), sample_dt=1.0)
    marg_slow = lm_slow["tau_e_time"] >= TAU_MARG_FRAC * n
    marg_fast = lm_fast["tau_e_time"] >= TAU_MARG_FRAC * n
    cert_slow = {"tau_e_samples": lm_slow["tau_e_time"], "label": "MARGINAL" if marg_slow else "NOT-MARGINAL"}
    cert_fast = {"tau_e_samples": lm_fast["tau_e_time"], "label": "MARGINAL" if marg_fast else "NOT-MARGINAL"}
    detect_ok = marg_slow
    reject_ok = not marg_fast
    return {"slow": cert_slow, "fast": cert_fast, "detect_ok": bool(detect_ok), "reject_ok": bool(reject_ok),
            "n_read": n, "pass": bool(detect_ok and reject_ok)}


# #####################################################################################################
# ##############################  FEATURE BUILDERS (arm -> mouth features)  ###########################
# #####################################################################################################
def feats_from_langevin(instances, arm_kind, candidate, L, smap, B_BAND, medium_unit, n_tot, D, dt,
                         fidelity, gold_a, seed0, bulk_sites, free_sites_all, K_start, keep_unsat=False):
    """arm_kind in {'lattice','reservoir','schedule'}.  Returns (_pack_L(...) tuple, [phase_cert per kept
    instance]).  Constraint sub-bonds are built PER INSTANCE (each has its own DISJ offsets/clamp)."""
    steps = VERDICT_FULL_STEPS if fidelity == "full" else VERDICT_COARSE_STEPS
    if fidelity == "smoke_full":
        steps = SMOKE_FULL_STEPS
    elif fidelity == "smoke_coarse":
        steps = SMOKE_COARSE_STEPS
    feats, labels, inst_id, slot_name, kept, certs = [], [], [], [], [], []
    for t, inst in enumerate(instances):
        sat, vals, _ = pk.oracle_labels(inst)
        if not sat and not keep_unsat:
            continue
        theta0, clamp_idx = init_theta_L(inst, L, smap, B_BAND, seed0 + t, gold_a)
        sub = constraint_subbonds_L(inst, smap, B_BAND, gold_a)
        trial_seed = seed0 * 13 + t
        if arm_kind == "schedule":
            n_w, n_r, n_rd = schedule_phase_steps(steps)
            theta_f, bulk_r = settle_scheduled(theta0, medium_unit, (SCHEDULE_K_WRITE, n_w, SCHEDULE_K_RETAIN,
                                               n_r, candidate, n_rd), sub, n_tot, clamp_idx, D, dt, trial_seed,
                                               bulk_sites, free_sites_all)
        else:
            n_anneal, n_burn, n_read = steps
            theta_f, bulk_r = settle_const_K(theta0, medium_unit, candidate, sub, n_tot, clamp_idx,
                                             n_anneal, n_burn, n_read, D, dt, trial_seed, bulk_sites,
                                             free_sites_all, K_start)
        for name in inst["free"]:
            feats.append(pk.feat_phase(theta_f[smap[name]])); labels.append(vals[name] if sat else 0)
            inst_id.append(len(kept)); slot_name.append(name)
        kept.append(inst)
        certs.append(phase_certificate(bulk_r, len(bulk_r)))
    return _pack_L(feats, labels, inst_id, slot_name, kept, B_BAND), certs


def feats_drive(instances, L, smap, B_BAND, gold_a, seed0, keep_unsat=False):
    feats, labels, inst_id, slot_name, kept = [], [], [], [], []
    for t, inst in enumerate(instances):
        sat, vals, _ = pk.oracle_labels(inst)
        if not sat and not keep_unsat:
            continue
        theta = drive_readout_L(inst, L, smap, B_BAND, gold_a, seed0 + t)
        for name in inst["free"]:
            feats.append(pk.feat_phase(theta[smap[name]])); labels.append(vals[name] if sat else 0)
            inst_id.append(len(kept)); slot_name.append(name)
        kept.append(inst)
    return _pack_L(feats, labels, inst_id, slot_name, kept, B_BAND)


def feats_planted_L(instances, B_BAND, gold_a, signal, noise, seed):
    rng = np.random.default_rng(seed + 909)
    feats, labels, inst_id, slot_name, kept = [], [], [], [], []
    for inst in instances:
        sat, vals, _ = pk.oracle_labels(inst)
        if not sat:
            continue
        for name in inst["free"]:
            band = wrap(codeword(vals[name], B_BAND, gold_a) + rng.normal(0, noise, B_BAND)) if signal \
                else rng.uniform(-np.pi, np.pi, B_BAND)
            feats.append(pk.feat_phase(band)); labels.append(vals[name])
            inst_id.append(len(kept)); slot_name.append(name)
        kept.append(inst)
    return _pack_L(feats, labels, inst_id, slot_name, kept, B_BAND)


# #####################################################################################################
# ##############################  NESTED CV (PRIME DIRECTIVE)  ########################################
# #####################################################################################################
def make_folds(n, k, seed):
    rng = np.random.default_rng(seed)
    idx = rng.permutation(n)
    return [np.sort(f) for f in np.array_split(idx, k)]


def nested_cv_arm(instances, arm_kind, candidates, L, smap, B_BAND, medium_unit, n_tot, D, dt, gold_a,
                   seed, bulk_sites, free_sites_all, outer_folds, n_inner, inner_subsample,
                   ep_epochs, ep_lr, K_start, fid_full, fid_coarse):
    """IDENTICAL nested-CV structure for every swept arm (N0'/N3'/SCHEDULE): inner fold SELECTS the
    candidate (on a coarse-fidelity, subsampled screen -- IDENTICAL screening budget for every arm), outer
    fold SCORES the selected candidate at full fidelity on data the search never touched."""
    n_outer = len(outer_folds)
    outer_results = []
    for fi in range(n_outer):
        test_idx = outer_folds[fi]
        train_idx = np.concatenate([outer_folds[j] for j in range(n_outer) if j != fi]) if n_outer > 1 else np.array([], dtype=int)
        train_insts = [instances[i] for i in train_idx]
        test_insts = [instances[i] for i in test_idx]
        sub_idx = train_idx[:inner_subsample] if len(train_idx) > inner_subsample else train_idx
        sub_insts = [instances[i] for i in sub_idx]
        inner_folds = make_folds(len(sub_insts), n_inner, seed * 131 + fi) if len(sub_insts) >= n_inner else [np.arange(len(sub_insts))]
        n_inner_eff = len(inner_folds)
        cand_scores = {c: [] for c in candidates}
        for c in candidates:
            for ij in range(n_inner_eff):
                iv_idx = inner_folds[ij]
                it_idx = np.concatenate([inner_folds[j] for j in range(n_inner_eff) if j != ij]) if n_inner_eff > 1 else iv_idx
                itr = [sub_insts[i] for i in it_idx]; ival = [sub_insts[i] for i in iv_idx]
                if not itr or not ival:
                    continue
                (Ftr, ytr, _, _, _), _ = feats_from_langevin(itr, arm_kind, c, L, smap, B_BAND, medium_unit,
                                                              n_tot, D, dt, fid_coarse, gold_a,
                                                              seed + 7000 + fi * 100 + ij, bulk_sites,
                                                              free_sites_all, K_start)
                (Fva, yva, iidv, slotv, keptv), _ = feats_from_langevin(ival, arm_kind, c, L, smap, B_BAND,
                                                                        medium_unit, n_tot, D, dt, fid_coarse,
                                                                        gold_a, seed + 8000 + fi * 100 + ij,
                                                                        bulk_sites, free_sites_all, K_start)
                J, _ = pk._score_J(Ftr, ytr, Fva, iidv, slotv, keptv, seed, BETA_MOUTH, ep_epochs, ep_lr)
                if not np.isnan(J):
                    cand_scores[c].append(J)
        mean_scores = {c: (float(np.mean(v)) if v else -1.0) for c, v in cand_scores.items()}
        c_star = max(mean_scores, key=mean_scores.get)
        (Ftr, ytr, _, _, _), _certs_tr = feats_from_langevin(train_insts, arm_kind, c_star, L, smap, B_BAND,
                                                              medium_unit, n_tot, D, dt, fid_full, gold_a,
                                                              seed + 9000 + fi, bulk_sites, free_sites_all, K_start)
        (Fte, yte, iidte, slotte, keptte), certs_te = feats_from_langevin(test_insts, arm_kind, c_star, L, smap,
                                                                          B_BAND, medium_unit, n_tot, D, dt,
                                                                          fid_full, gold_a, seed + 9500 + fi,
                                                                          bulk_sites, free_sites_all, K_start)
        J_out, meta = pk._score_J(Ftr, ytr, Fte, iidte, slotte, keptte, seed, BETA_MOUTH, ep_epochs, ep_lr)
        label_counts = {}
        for c in certs_te:
            label_counts[c["label"]] = label_counts.get(c["label"], 0) + 1
        outer_results.append({"fold": fi, "candidate_selected": c_star, "inner_scores": mean_scores,
                              "J_outer_test": J_out, "n_test": len(keptte), "mouth_dof": meta["n_params"],
                              "phase_cert_labels_test": label_counts})
    return outer_results


def golden_check(instances, arm_kind, outer_results_ring, L, smap, B_BAND, medium_unit, n_tot, D, dt,
                 seed, bulk_sites, free_sites_all, outer_folds, ep_epochs, ep_lr, K_start, fid_full):
    """N-D corroborating check: re-score the RING run's ALREADY-SELECTED candidate under gold_a=GOLD_A
    (meaning-blind affine relabeling) on the SAME outer-test folds -- no re-selection (cheap, module
    docstring point 3)."""
    n_outer = len(outer_folds)
    js = []
    for fi in range(n_outer):
        test_idx = outer_folds[fi]
        train_idx = np.concatenate([outer_folds[j] for j in range(n_outer) if j != fi]) if n_outer > 1 else np.array([], dtype=int)
        c_star = outer_results_ring[fi]["candidate_selected"]
        train_insts = [instances[i] for i in train_idx]; test_insts = [instances[i] for i in test_idx]
        (Ftr, ytr, _, _, _), _ = feats_from_langevin(train_insts, arm_kind, c_star, L, smap, B_BAND, medium_unit,
                                                      n_tot, D, dt, fid_full, GOLD_A, seed + 9000 + fi,
                                                      bulk_sites, free_sites_all, K_start)
        (Fte, yte, iidte, slotte, keptte), _ = feats_from_langevin(test_insts, arm_kind, c_star, L, smap, B_BAND,
                                                                    medium_unit, n_tot, D, dt, fid_full, GOLD_A,
                                                                    seed + 9500 + fi, bulk_sites, free_sites_all,
                                                                    K_start)
        J, _ = pk._score_J(Ftr, ytr, Fte, iidte, slotte, keptte, seed, BETA_MOUTH, ep_epochs, ep_lr)
        js.append(J)
    return {"J_golden_mean": float(np.nanmean(js)) if js else float("nan"), "per_fold": js}


# #####################################################################################################
# ##############################  §5 FROZEN ADJUDICATOR — three axes  #################################
# #####################################################################################################
def measurement_quantum(n_test):
    return 1.0 / max(n_test, 1)


def adjudicate_physics(J_lattice_by_L, J_reservoir_by_L, n_test_by_L):
    """LATTICE-WINS / LATTICE-LOSES-ACROSS-SIZES / ARMS-TIE.  Requires CONSISTENCY across ALL sizes for a
    non-tie verdict ('-ACROSS-SIZES' is load-bearing -- a single-size result is toy-scoped, not a verdict).
    Unlike pk's one-sided-against-N0 convention, this rig's mandate is explicitly SYMMETRIC by construction
    (both arms nested-CV'd identically), so ARMS-TIE is a genuine 'no consistent winner' residual, not a
    damaging-token-wins-ties bias (disclosed difference from pk.py's §5.4 convention, justified by this
    rig's different mandate)."""
    Ls = sorted(J_lattice_by_L.keys())
    margins = {L: J_lattice_by_L[L] - J_reservoir_by_L[L] for L in Ls}
    quanta_ok = all(MARGIN_J >= QUANTUM_MULT * measurement_quantum(n_test_by_L[L]) for L in Ls)
    wins = all(margins[L] >= MARGIN_J for L in Ls)
    losses = all(margins[L] <= -MARGIN_J for L in Ls)
    token = "LATTICE-WINS" if wins else ("LATTICE-LOSES-ACROSS-SIZES" if losses else "ARMS-TIE")
    return token, {"margins": margins, "quanta_ok": bool(quanta_ok)}


def adjudicate_edge_locus(Kstar_by_L, L_grid):
    """OPTIMUM-NEAR-EDGE-AND-DRIFTS vs OPTIMUM-ELSEWHERE-NO-DRIFT.  States WHICH edge explicitly (2/pi vs
    the lattice's own bare beta_c=1.12) -- the bare/renormalized distinction is NEVER conflated (D3,
    same-value-wrong-object trap #4)."""
    targets = {"2/pi(renormalized_K_R)": TWO_OVER_PI, "lattice_beta_c(bare,1.12)": BETA_BKT_LATTICE_REF}
    Lmin, Lmax = min(L_grid), max(L_grid)
    best = None
    for name, tgt in targets.items():
        d_lo = abs(Kstar_by_L[Lmin] - tgt)
        d_hi = abs(Kstar_by_L[Lmax] - tgt)
        drifts = (d_lo - d_hi) >= DRIFT_MARGIN
        near = d_hi <= NEAR_TOL
        if near and drifts and (best is None or d_hi < best[2]):
            best = (name, tgt, d_hi, d_lo)
    detail = {"Kstar_by_L": Kstar_by_L, "dist_to_2pi": {L: abs(Kstar_by_L[L] - TWO_OVER_PI) for L in L_grid},
              "dist_to_beta_c": {L: abs(Kstar_by_L[L] - BETA_BKT_LATTICE_REF) for L in L_grid}}
    if best is not None:
        name, tgt, d_hi, d_lo = best
        detail.update({"which_edge": name, "target": tgt, "dist_at_Lmin": d_lo, "dist_at_Lmax": d_hi})
        return "OPTIMUM-NEAR-EDGE-AND-DRIFTS", detail
    return "OPTIMUM-ELSEWHERE-NO-DRIFT", detail


def adjudicate_schedule(J_schedule_by_L, J_bestpin_by_L, n_test_by_L):
    Ls = sorted(J_schedule_by_L.keys())
    margins = {L: J_schedule_by_L[L] - J_bestpin_by_L[L] for L in Ls}
    quanta_ok = all(MARGIN_J >= QUANTUM_MULT * measurement_quantum(n_test_by_L[L]) for L in Ls)
    beats = all(margins[L] >= MARGIN_J for L in Ls)
    token = "SCHEDULE-BEATS-BEST-PIN" if beats else "SCHEDULE-NO-GAIN"
    return token, {"margins": margins, "quanta_ok": bool(quanta_ok)}


def synthetic_token_battery():
    """Fire all three adjudicators on PLANTED inputs -- every token, BOTH polarities, mechanically reachable
    before any real number lands (mirrors pk.py's synthetic_token_battery, §5.3 idiom)."""
    out = {}
    ok = True
    n_test_by_L = {8: 40, 16: 40, 32: 30}

    cases_phys = {
        "LATTICE-WINS": (dict(J_lattice_by_L={8: 0.70, 16: 0.68, 32: 0.66}, J_reservoir_by_L={8: 0.40, 16: 0.38, 32: 0.35}), "LATTICE-WINS"),
        "LATTICE-LOSES-ACROSS-SIZES": (dict(J_lattice_by_L={8: 0.30, 16: 0.28, 32: 0.25}, J_reservoir_by_L={8: 0.60, 16: 0.58, 32: 0.55}), "LATTICE-LOSES-ACROSS-SIZES"),
        "ARMS-TIE(mixed)": (dict(J_lattice_by_L={8: 0.55, 16: 0.30, 32: 0.60}, J_reservoir_by_L={8: 0.50, 16: 0.55, 32: 0.40}), "ARMS-TIE"),
        "ARMS-TIE(within-margin)": (dict(J_lattice_by_L={8: 0.50, 16: 0.50, 32: 0.50}, J_reservoir_by_L={8: 0.49, 16: 0.49, 32: 0.49}), "ARMS-TIE"),
    }
    fired_phys = set()
    for name, (kw, want) in cases_phys.items():
        tok, _ = adjudicate_physics(n_test_by_L=n_test_by_L, **kw)
        m = (tok == want); ok = ok and m; fired_phys.add(tok)
        out[name] = {"want": want, "got": tok, "match": bool(m)}

    cases_edge = {
        "NEAR-2PI-AND-DRIFTS": ({8: 1.00, 16: 0.80, 32: 0.65}, "OPTIMUM-NEAR-EDGE-AND-DRIFTS", "2/pi(renormalized_K_R)"),
        "NEAR-BETAC-AND-DRIFTS": ({8: 1.50, 16: 1.30, 32: 1.13}, "OPTIMUM-NEAR-EDGE-AND-DRIFTS", "lattice_beta_c(bare,1.12)"),
        "ELSEWHERE-NO-DRIFT(flat)": ({8: 3.00, 16: 3.00, 32: 3.00}, "OPTIMUM-ELSEWHERE-NO-DRIFT", None),
        # already-near-at-L=8 but NOT further converging (distance barely moves, < DRIFT_MARGIN) -- correctly
        # NOT "drifts": coincidental proximity at small L is not evidence of a size-driven approach to 2/pi.
        "ELSEWHERE-NO-DRIFT(near-but-not-converging)": ({8: 0.65, 16: 0.66, 32: 0.64}, "OPTIMUM-ELSEWHERE-NO-DRIFT", None),
    }
    fired_edge = set()
    for name, (Kstar, want, which) in cases_edge.items():
        tok, det = adjudicate_edge_locus(Kstar, L_GRID)
        m = (tok == want) and (which is None or det.get("which_edge") == which)
        ok = ok and m; fired_edge.add(tok)
        out[name] = {"want": (want, which), "got": (tok, det.get("which_edge")), "match": bool(m)}

    cases_sched = {
        "SCHEDULE-BEATS-BEST-PIN": (dict(J_schedule_by_L={8: 0.70, 16: 0.68, 32: 0.66}, J_bestpin_by_L={8: 0.55, 16: 0.53, 32: 0.50}), "SCHEDULE-BEATS-BEST-PIN"),
        "SCHEDULE-NO-GAIN": (dict(J_schedule_by_L={8: 0.50, 16: 0.48, 32: 0.46}, J_bestpin_by_L={8: 0.55, 16: 0.53, 32: 0.50}), "SCHEDULE-NO-GAIN"),
    }
    fired_sched = set()
    for name, (kw, want) in cases_sched.items():
        tok, _ = adjudicate_schedule(n_test_by_L=n_test_by_L, **kw)
        m = (tok == want); ok = ok and m; fired_sched.add(tok)
        out[name] = {"want": want, "got": tok, "match": bool(m)}

    all_reached = ({"LATTICE-WINS", "LATTICE-LOSES-ACROSS-SIZES", "ARMS-TIE"} <= fired_phys and
                   {"OPTIMUM-NEAR-EDGE-AND-DRIFTS", "OPTIMUM-ELSEWHERE-NO-DRIFT"} <= fired_edge and
                   {"SCHEDULE-BEATS-BEST-PIN", "SCHEDULE-NO-GAIN"} <= fired_sched)
    return {"all_pass": bool(ok and all_reached), "cases": out, "fired_physics": sorted(fired_phys),
            "fired_edge": sorted(fired_edge), "fired_schedule": sorted(fired_sched), "all_reached": bool(all_reached)}


# #####################################################################################################
# ##############################  §4-STYLE ANTI-PPL PRE-CERT  #########################################
# #####################################################################################################
def precert_J_ruler(L, B_BAND, n_inst, seed, ep_epochs, ep_lr):
    g_inst = pk.make_instances("G2", n_inst, seed=seed, L=L, satisfiable=True)
    half = max(2, n_inst // 2)
    Ftr, ytr, _, _, _ = feats_planted_L(g_inst[:half], B_BAND, 1, True, 0.20, seed)
    Fte, _, iid, slot, kept = feats_planted_L(g_inst[half:], B_BAND, 1, True, 0.20, seed + 1)
    detect_J, _ = pk._score_J(Ftr, ytr, Fte, iid, slot, kept, seed, BETA_MOUTH, ep_epochs, ep_lr)
    Rtr, rytr, _, _, _ = feats_planted_L(g_inst[:half], B_BAND, 1, False, 0.0, seed + 5)
    Rte, _, riid, rslot, rkept = feats_planted_L(g_inst[half:], B_BAND, 1, False, 0.0, seed + 6)
    reject_J, _ = pk._score_J(Rtr, rytr, Rte, riid, rslot, rkept, seed, BETA_MOUTH, ep_epochs, ep_lr)
    chance = float(np.mean([pk.analytic_chance(i) for i in g_inst]))
    detect_ok = detect_J >= chance + PRECERT_J_MARGIN
    reject_ok = abs(reject_J - chance) <= PRECERT_NULL_J_TOL
    return {"detect_J": detect_J, "reject_J": reject_J, "chance": chance,
            "detect_ok": bool(detect_ok), "reject_ok": bool(reject_ok), "pass": bool(detect_ok and reject_ok)}


def precert_falsifier(L, B_BAND, n_inst, n_read, seed=0, ep_epochs=200, ep_lr=0.5):
    jr = precert_J_ruler(L, B_BAND, n_inst, seed, ep_epochs, ep_lr)
    pc = precert_phase_certificate(n_read, seed)
    g_inst = pk.make_instances("G2", n_inst, seed=seed, L=L, satisfiable=True)
    g_frac, n_g = pk.genuinely_joint_fraction(g_inst)
    g0_inst = pk.make_instances("G0", n_inst, seed=seed, L=L)
    g0_frac, _ = pk.genuinely_joint_fraction(g0_inst)
    uq = pk.uniqueness_report(g_inst)
    Xp, yp = feats_planted_L(g_inst[:max(2, n_inst // 2)], B_BAND, 1, True, 0.20, seed)[:2]
    gc = pk.gradcheck_mouth(Xp[:min(len(Xp), 40)], yp[:min(len(yp), 40)], M_VALUES, BETA_MOUTH, seed=seed)
    g_ok = g_frac >= GENUINELY_JOINT_FRAC_MIN
    ok = jr["pass"] and pc["pass"] and gc["pass"] and g_ok
    return {"J_ruler": jr, "phase_cert_ruler": pc, "gradcheck": gc, "g_frac": g_frac, "g0_frac": g0_frac,
            "frac_unique": uq["frac_unique"], "g_ok": bool(g_ok), "pass": bool(ok)}


# #####################################################################################################
# ##############################  GATE + DETERMINISM (mirror pk.py idiom)  ############################
# #####################################################################################################
def prereg_committed():
    root = os.path.abspath(os.path.join(_HERE, "..", ".."))
    path = os.path.join(root, PREREG)
    if not os.path.exists(path):
        return False, f"{PREREG} does not exist (commit it BEFORE launch)"
    try:
        tracked = subprocess.run(["git", "ls-files", "--error-unmatch", PREREG], cwd=root,
                                 capture_output=True, text=True)
        if tracked.returncode != 0:
            return False, f"{PREREG} is not git-tracked (commit it BEFORE launch)"
        dirty = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", PREREG], cwd=root,
                               capture_output=True, text=True)
        if dirty.stdout.strip():
            return False, f"{PREREG} has UNCOMMITTED changes (freeze it BEFORE launch)"
    except Exception as e:  # noqa: BLE001
        return False, f"git check failed: {e}"
    return True, "committed"


def determinism_selfcheck(L, seed=0):
    def sig(s):
        B_BAND = b_band(L)
        smap = site_map_for_L(["E", "P", "R"], L, B_BAND)
        insts = pk.make_instances("G2", 6, seed=s, L=L, satisfiable=True)
        med = medium_bonds_hetero_unit(L, s)
        free_all = np.concatenate([smap["P"], smap["R"]])
        bulk = np.array(sorted(set(range(L * L)) - set(smap["E"]) - set(smap["P"]) - set(smap["R"])))[:BULK_SAMPLE]
        (F, y, _, _, kept), _ = feats_from_langevin(insts, "lattice", BETA_GRID[0], L, smap, B_BAND, med,
                                                    L * L, D_FIXED, DT, "smoke_coarse", 1, s, bulk, free_all,
                                                    BETA_GRID[0])
        return (round(float(np.sum(F)), 8) if F.size else 0.0, len(kept))
    a, b = sig(seed), sig(seed)
    return {"run_a": a, "run_b": b, "identical": bool(a == b)}


# #####################################################################################################
# ##############################  RUNTIME PROJECTION  #################################################
# #####################################################################################################
def project_runtime(cfg):
    """MEASURED, not hand-derived: times a REAL run_cell(L, seed, cfg) call at VERDICT config for each L
    (this exercises settle cost + EP mouth-training cost (pk.train_mouth_ep's ep_epochs loop, which a
    settle-only formula would have missed) + Python/loop overhead all together, avoiding the exact
    formula-derivation bug this rig's first draft had -- caught by cross-checking a hand-derived estimate
    against this measured one and finding a ~10x discrepancy from (a) a missing len(seeds) multiplier and
    (b) omitting mouth-training cost entirely).  Timed at ALL THREE L's directly (L=32's reservoir
    eigvalsh is O(N^3) and would NOT be captured by an L=16-only extrapolation)."""
    per_L_sec = {}
    for Lx in L_GRID:
        t0 = time.time()
        run_cell(Lx, 999, cfg)          # seed=999: a throwaway timing seed, not used by the real verdict
        per_L_sec[Lx] = time.time() - t0
    total_sec_one_seed = sum(per_L_sec.values())
    n_seeds = len(cfg["seeds"])
    precert_sec = 60.0
    total_sec = total_sec_one_seed * n_seeds + precert_sec
    return {"per_L_sec_one_seed": per_L_sec, "n_seeds": n_seeds, "precert_sec": precert_sec,
            "projected_total_sec": total_sec, "projected_total_hours": total_sec / 3600.0,
            "note": "MEASURED: one REAL run_cell() per L at verdict config/fidelity (settle + EP mouth "
                    "training + Python overhead, all three L's timed directly, not extrapolated from a "
                    "single L) x n_seeds, + a fixed pre-cert allowance.  This is a single-core serial "
                    "projection; run_cell(L,seed) is an independent unit of work, so an external process "
                    "pool over the L_GRID x seeds cells (the checkpointing granularity) divides this by up "
                    "to min(10, len(L_GRID)*n_seeds)=9 on the specified 10-core budget."}


# #####################################################################################################
# ##############################  CONFIG  ##############################################################
# #####################################################################################################
def make_config(mode):
    if mode == "smoke":
        return {"mode": "smoke", "n_inst_pool": 12, "inner_subsample": 4, "n_inner": 2,
                "ep_epochs": 60, "ep_lr": 0.5, "seeds": [0], "beta_grid": SMOKE_BETA_GRID,
                "fid_full": "smoke_full", "fid_coarse": "smoke_coarse", "precert_n_inst": 60,
                "precert_n_read": SMOKE_FULL_STEPS[2]}
    return {"mode": "verdict", "n_inst_pool": 150, "inner_subsample": 20, "n_inner": N_INNER_FOLDS,
            "ep_epochs": 350, "ep_lr": 0.6, "seeds": [0, 1, 2], "beta_grid": BETA_GRID,
            "fid_full": "full", "fid_coarse": "coarse", "precert_n_inst": 200,
            "precert_n_read": VERDICT_FULL_STEPS[2]}


# #####################################################################################################
# ##############################  ONE CELL: (L, seed) -> all arms  ####################################
# #####################################################################################################
def run_cell(L, seed, cfg):
    B_BAND = b_band(L)
    n_tot = L * L
    smap = site_map_for_L(["E", "P", "R"], L, B_BAND)
    free_all = np.concatenate([smap["P"], smap["R"]])
    used = set(smap["E"]) | set(smap["P"]) | set(smap["R"])
    bulk_all = np.array(sorted(set(range(n_tot)) - used))
    brng = np.random.default_rng(seed * 31 + L)
    bulk_sites = bulk_all[brng.permutation(len(bulk_all))[:min(BULK_SAMPLE, len(bulk_all))]] if len(bulk_all) else bulk_all

    instances = pk.make_instances("G2", cfg["n_inst_pool"], seed=seed * 1000 + L, L=L, satisfiable=True)
    n = len(instances)
    n_outer = N_OUTER_FOLDS_BY_L[L]
    outer_folds = make_folds(n, n_outer, seed * 97 + L + 1)

    med_lattice = medium_bonds_hetero_unit(L, seed)
    med_reservoir = reservoir_bonds_unit(L, seed + 500)

    common_kw = dict(L=L, smap=smap, B_BAND=B_BAND, n_tot=n_tot, D=D_FIXED, dt=DT, gold_a=1, seed=seed,
                     bulk_sites=bulk_sites, free_sites_all=free_all, outer_folds=outer_folds,
                     n_inner=cfg["n_inner"], inner_subsample=cfg["inner_subsample"], ep_epochs=cfg["ep_epochs"],
                     ep_lr=cfg["ep_lr"], K_start=cfg["beta_grid"][0], fid_full=cfg["fid_full"],
                     fid_coarse=cfg["fid_coarse"])

    res_lattice = nested_cv_arm(instances, "lattice", cfg["beta_grid"], medium_unit=med_lattice, **common_kw)
    res_reservoir = nested_cv_arm(instances, "reservoir", cfg["beta_grid"], medium_unit=med_reservoir, **common_kw)
    res_schedule = nested_cv_arm(instances, "schedule", cfg["beta_grid"], medium_unit=med_lattice, **common_kw)

    # N-B: shuffle of the STRUCTURED lattice at EACH SELECTED K (per outer fold) -- no separate search.
    res_shuffle = []
    for fi in range(n_outer):
        test_idx = outer_folds[fi]
        train_idx = np.concatenate([outer_folds[j] for j in range(n_outer) if j != fi]) if n_outer > 1 else np.array([], dtype=int)
        c_star = res_lattice[fi]["candidate_selected"]
        med_shuf = shuffle_medium_unit(med_lattice, seed + 7000 + fi)
        train_insts = [instances[i] for i in train_idx]; test_insts = [instances[i] for i in test_idx]
        (Ftr, ytr, _, _, _), _ = feats_from_langevin(train_insts, "lattice", c_star, L, smap, B_BAND, med_shuf,
                                                      n_tot, D_FIXED, DT, cfg["fid_full"], 1, seed + 9000 + fi,
                                                      bulk_sites, free_all, cfg["beta_grid"][0])
        (Fte, yte, iidte, slotte, keptte), _ = feats_from_langevin(test_insts, "lattice", c_star, L, smap, B_BAND,
                                                                    med_shuf, n_tot, D_FIXED, DT, cfg["fid_full"],
                                                                    1, seed + 9500 + fi, bulk_sites, free_all,
                                                                    cfg["beta_grid"][0])
        J, meta = pk._score_J(Ftr, ytr, Fte, iidte, slotte, keptte, seed, BETA_MOUTH, cfg["ep_epochs"], cfg["ep_lr"])
        res_shuffle.append({"fold": fi, "K_used": c_star, "J_outer_test": J, "n_test": len(keptte),
                            "mouth_dof": meta["n_params"]})

    # N-C: raw-drive feedforward -- K-independent, evaluated once per outer fold for bookkeeping symmetry.
    res_drive = []
    for fi in range(n_outer):
        test_idx = outer_folds[fi]
        train_idx = np.concatenate([outer_folds[j] for j in range(n_outer) if j != fi]) if n_outer > 1 else np.array([], dtype=int)
        train_insts = [instances[i] for i in train_idx]; test_insts = [instances[i] for i in test_idx]
        Ftr, ytr, _, _, _ = feats_drive(train_insts, L, smap, B_BAND, 1, seed + 9000)
        Fte, yte, iidte, slotte, keptte = feats_drive(test_insts, L, smap, B_BAND, 1, seed + 9500)
        J, meta = pk._score_J(Ftr, ytr, Fte, iidte, slotte, keptte, seed, BETA_MOUTH, cfg["ep_epochs"], cfg["ep_lr"])
        res_drive.append({"fold": fi, "J_outer_test": J, "n_test": len(keptte), "mouth_dof": meta["n_params"]})

    # N-D: golden/meaning-blind check on the ALREADY-SELECTED lattice + reservoir operating points.
    gold_lattice = golden_check(instances, "lattice", res_lattice, L, smap, B_BAND, med_lattice, n_tot, D_FIXED,
                                DT, seed, bulk_sites, free_all, outer_folds, cfg["ep_epochs"], cfg["ep_lr"],
                                cfg["beta_grid"][0], cfg["fid_full"])
    gold_reservoir = golden_check(instances, "reservoir", res_reservoir, L, smap, B_BAND, med_reservoir, n_tot,
                                  D_FIXED, DT, seed, bulk_sites, free_all, outer_folds, cfg["ep_epochs"],
                                  cfg["ep_lr"], cfg["beta_grid"][0], cfg["fid_full"])

    g_frac, n_g = pk.genuinely_joint_fraction(instances)

    # MATCHED-CAPACITY assert (mirrors pk.assert_matched_capacity_headroom, passive_kernel.py:1106-1118):
    # every arm's mouth DOF is IDENTICAL by construction (every arm's feature is 2*B_BAND-wide, feat_phase
    # applied uniformly), but this is VERIFIED from the ACTUAL trained-mouth parameter counts reported by
    # _score_J's meta, not assumed -- an arm that accidentally built a differently-sized mouth would trip this.
    spec_dof = mouth_dof_L(B_BAND)
    all_dof = set()
    for arm_res in (res_lattice, res_reservoir, res_schedule, res_shuffle, res_drive):
        all_dof.update(r["mouth_dof"] for r in arm_res)
    assert len(all_dof) == 1, f"MATCHED-CAPACITY VIOLATION at L={L}: arms disagree on mouth DOF {all_dof}"
    assert next(iter(all_dof)) == spec_dof, f"MATCHED-CAPACITY at L={L}: actual mouth DOF {all_dof} != spec {spec_dof}"

    return {"L": L, "seed": seed, "B_BAND": B_BAND, "n_inst": n, "n_outer": n_outer, "g_frac": g_frac,
            "n_genuine": n_g, "mouth_dof": spec_dof, "lattice": res_lattice, "reservoir": res_reservoir,
            "schedule": res_schedule, "shuffle": res_shuffle, "drive": res_drive, "golden_lattice": gold_lattice,
            "golden_reservoir": gold_reservoir}


def _cell_key(L, seed):
    return f"L{L}_s{seed}"


def mean_field(cell, arm, field):
    return float(np.mean([r[field] for r in cell[arm]]))


def median_candidate(cell, arm):
    return float(np.median([r["candidate_selected"] for r in cell[arm]]))


# #####################################################################################################
# ##############################  SMOKE  ###############################################################
# #####################################################################################################
def smoke():
    t0 = time.time()
    cfg = make_config("smoke")
    out = {"mode": "smoke"}
    print("=" * 100)
    print("THE FALSIFIER [SMOKE] — L=8, 1 seed, 3 beta points; machinery + pre-cert + both-way self-test.")
    print("  NOT the verdict (SAFE DEFAULT).")
    print("=" * 100)

    L = 8
    B_BAND = b_band(L)
    print(f"\n[0] B_BAND(L={L})={B_BAND} (capacity mandate: round(3*L/8))  BETA_GRID(smoke)={cfg['beta_grid']}")

    g2 = pk.make_instances("G2", cfg["precert_n_inst"], seed=11, L=L, satisfiable=True)
    g0 = pk.make_instances("G0", cfg["precert_n_inst"], seed=11, L=L)
    g_g2, _ = pk.genuinely_joint_fraction(g2)
    g_g0, _ = pk.genuinely_joint_fraction(g0)
    uq2 = pk.uniqueness_report(g2)
    print(f"[0] G2 genuinely-joint g={g_g2:.3f} (ceiling, want>={GENUINELY_JOINT_FRAC_MIN}) UNIQUE_frac={uq2['frac_unique']:.2f}  "
          f"G0(factorized control) g={g_g0:.3f} (~0)")
    out["construction"] = {"G2_g": g_g2, "G0_g": g_g0, "G2_unique_frac": uq2["frac_unique"]}
    assert g_g2 >= GENUINELY_JOINT_FRAC_MIN, f"G2 must be genuinely joint (g={g_g2})"
    assert uq2["frac_unique"] == 1.0, "G2 must be UNIQUE"
    assert g_g0 < 0.05, f"G0 factorized control must have g~0 (got {g_g0})"

    print("\n[1] ANTI-PPL PRE-CERT (J ruler + phase-cert ruler + gradcheck, headroom gate):")
    pc = precert_falsifier(L, B_BAND, cfg["precert_n_inst"], cfg["precert_n_read"], seed=0,
                           ep_epochs=cfg["ep_epochs"], ep_lr=cfg["ep_lr"])
    jr, phc, gc = pc["J_ruler"], pc["phase_cert_ruler"], pc["gradcheck"]
    print(f"  J-ruler: detect_J={jr['detect_J']:.3f} vs chance {jr['chance']:.3f}+{PRECERT_J_MARGIN} (detect={jr['detect_ok']}) | "
          f"reject_J={jr['reject_J']:.3f} (reject={jr['reject_ok']})")
    print(f"  phase-cert ruler: slow(tau_marg planted)->{phc['slow']['label']} (detect={phc['detect_ok']}) | "
          f"fast(planted)->{phc['fast']['label']} (reject={phc['reject_ok']})")
    print(f"  gradcheck: fd_residual={gc['fd_residual']:.2e} null={gc['null_grad_max']:.1e} pass={gc['pass']}")
    print(f"  => PRE-CERT PASS = {pc['pass']}")
    out["precert"] = pc
    assert pc["pass"], "PRE-CERT FAILED"

    print("\n[2] FROZEN-ADJUDICATOR SELF-TEST (three axes; every token BOTH polarities reachable):")
    stb = synthetic_token_battery()
    for name, r in stb["cases"].items():
        mark = "OK" if r["match"] else "MISMATCH!"
        print(f"    {name:38s} want={str(r['want']):55s} got={str(r['got']):55s} {mark}")
    print(f"    physics tokens fired: {stb['fired_physics']}")
    print(f"    edge-locus tokens fired: {stb['fired_edge']}")
    print(f"    schedule tokens fired: {stb['fired_schedule']}")
    print(f"    all_pass={stb['all_pass']}")
    out["self_test"] = stb
    assert stb["all_pass"], "adjudicator self-test FAILED"

    print("\n[3] REAL smoke-scale pipeline: raw-drive floor check + a real nested-CV cell (L=8, 3 beta pts):")
    smap = site_map_for_L(["E", "P", "R"], L, B_BAND)
    g2s = pk.make_instances("G2", cfg["n_inst_pool"], seed=0, L=L, satisfiable=True)
    Fd_tr, yd_tr, _, _, _ = feats_drive(g2s[:6], L, smap, B_BAND, 1, 0)
    Fd_te, _, iidd, slotd, keptd = feats_drive(g2s[6:], L, smap, B_BAND, 1, 1)
    J_drive, _ = pk._score_J(Fd_tr, yd_tr, Fd_te, iidd, slotd, keptd, 0, BETA_MOUTH, cfg["ep_epochs"], cfg["ep_lr"])
    chance = float(np.mean([pk.analytic_chance(i) for i in g2s]))
    print(f"    raw-drive N-C: J={J_drive:.3f} vs chance={chance:.3f} (must be near-chance: |J-chance|<={DRIVE_VOID_TOL}) "
          f"-> {'OK' if abs(J_drive - chance) <= DRIVE_VOID_TOL else 'FAIL — raw drive solves the task, VOID'}")
    out["drive_floor_check"] = {"J_drive": J_drive, "chance": chance, "within_tol": bool(abs(J_drive - chance) <= DRIVE_VOID_TOL)}
    assert abs(J_drive - chance) <= DRIVE_VOID_TOL, "RAW-HEADROOM check FAILED: raw drive already solves G2 (should be near chance)"

    t_cell0 = time.time()
    cell = run_cell(L, 0, cfg)
    t_cell = time.time() - t_cell0
    print(f"    ran a REAL (L={L}, seed=0) cell in {t_cell:.1f}s (this actually EXECUTES Langevin dynamics, not a stub)")
    for arm in ("lattice", "reservoir", "schedule"):
        js = [r["J_outer_test"] for r in cell[arm]]
        cands = [r["candidate_selected"] for r in cell[arm]]
        print(f"    {arm:10s}: J_outer_test per fold = {[round(j,3) for j in js]}  candidates_selected={cands}")
        assert all(np.isfinite(j) for j in js), f"{arm}: non-finite J — the pipeline did not actually run"
    js_shuf = [r["J_outer_test"] for r in cell["shuffle"]]
    js_drv = [r["J_outer_test"] for r in cell["drive"]]
    print(f"    shuffle(N-B): {[round(j,3) for j in js_shuf]}   drive(N-C): {[round(j,3) for j in js_drv]}")
    print(f"    golden-check(N-D) lattice: J={cell['golden_lattice']['J_golden_mean']:.3f}  "
          f"reservoir: J={cell['golden_reservoir']['J_golden_mean']:.3f}")
    print(f"    g_frac(this cell's pool)={cell['g_frac']:.3f}")
    out["real_cell_smoke"] = {"runtime_sec": t_cell,
                              "J_lattice": [r["J_outer_test"] for r in cell["lattice"]],
                              "J_reservoir": [r["J_outer_test"] for r in cell["reservoir"]],
                              "J_schedule": [r["J_outer_test"] for r in cell["schedule"]],
                              "J_shuffle": js_shuf, "J_drive": js_drv,
                              "candidates_lattice": [r["candidate_selected"] for r in cell["lattice"]],
                              "candidates_reservoir": [r["candidate_selected"] for r in cell["reservoir"]],
                              "candidates_schedule": [r["candidate_selected"] for r in cell["schedule"]],
                              "golden_lattice_J": cell["golden_lattice"]["J_golden_mean"],
                              "golden_reservoir_J": cell["golden_reservoir"]["J_golden_mean"], "g_frac": cell["g_frac"]}

    # trace the actual verdict-token pipeline on this ONE real (toy-scale) cell, to prove end-to-end wiring
    J_lat = mean_field(cell, "lattice", "J_outer_test"); J_res = mean_field(cell, "reservoir", "J_outer_test")
    J_sch = mean_field(cell, "schedule", "J_outer_test")
    n_test_mean = mean_field(cell, "lattice", "n_test")
    phys_tok, phys_det = adjudicate_physics({L: J_lat}, {L: J_res}, {L: n_test_mean})
    sched_tok, sched_det = adjudicate_schedule({L: J_sch}, {L: max(J_lat, J_res)}, {L: n_test_mean})
    print(f"    end-to-end wiring trace (1-size, NOT a verdict): physics->{phys_tok}  schedule->{sched_tok}")
    out["end_to_end_trace"] = {"physics_token": phys_tok, "physics_detail": phys_det,
                               "schedule_token": sched_tok, "schedule_detail": sched_det}

    print("\n[4] DETERMINISM self-check (same-seed bit-identical re-run):")
    det = determinism_selfcheck(L, seed=0)
    print(f"    {det}")
    out["determinism"] = det
    assert det["identical"], "determinism self-check FAILED"

    print("\n[5] RUNTIME projection (MEASURED: one real run_cell() per L at verdict config, x n_seeds):")
    vcfg = make_config("verdict")
    rt = project_runtime(vcfg)
    for Lx, sec in rt["per_L_sec_one_seed"].items():
        print(f"    L={Lx}: {sec:.1f}s measured (one seed, verdict config/fidelity)")
    print(f"    TOTAL projected (serial, 1 core, x{rt['n_seeds']} seeds + precert): "
          f"{rt['projected_total_hours']:.2f}h ({rt['projected_total_sec']:.0f}s)")
    out["runtime_projection"] = rt

    ok_git, why = prereg_committed()
    print(f"\n[6] GATE: prereg committed? {ok_git} ({why}) — verdict --run is {'UNLOCKED' if ok_git else 'GATED'}")
    out["prereg_gate"] = {"committed": bool(ok_git), "why": why, "prereg": PREREG}

    out["smoke_seconds"] = round(time.time() - t0, 1)
    out["smoke_pass"] = bool(pc["pass"] and stb["all_pass"] and det["identical"])
    print(f"\n[SMOKE] {'PASS' if out['smoke_pass'] else 'INCOMPLETE'} in {out['smoke_seconds']}s")
    with open(os.path.join(_HERE, "falsifier_2dxy_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    print("=" * 100)
    return out


# #####################################################################################################
# ##############################  VERDICT (GATED; checkpoint/resume-safe)  ############################
# #####################################################################################################
RESULTS_PATH = os.path.join(_HERE, "falsifier_2dxy_results.json")


def _load_checkpoint():
    if os.path.exists(RESULTS_PATH):
        with open(RESULTS_PATH) as f:
            return json.load(f)
    return {"mode": "verdict", "cells": {}}


def _save_checkpoint(state):
    tmp = RESULTS_PATH + ".tmp"
    with open(tmp, "w") as f:
        json.dump(state, f, indent=2, default=float)
    os.replace(tmp, RESULTS_PATH)


def run_verdict():
    t0 = time.time()
    cfg = make_config("verdict")
    print("=" * 100)
    print("THE FALSIFIER [VERDICT] — the frozen grid (checkpoint/resume-safe, cell-by-cell)")
    print("=" * 100)

    pc = precert_falsifier(16, b_band(16), cfg["precert_n_inst"], cfg["precert_n_read"], seed=0,
                           ep_epochs=cfg["ep_epochs"], ep_lr=cfg["ep_lr"])
    if not pc["pass"]:
        json.dump({"config": cfg, "precert": pc, "VERDICT": "VOID", "aborted": True},
                  open(RESULTS_PATH, "w"), indent=2, default=float)
        sys.exit("VERDICT ABORTED: pre-cert FAILED. VOID.")
    st = synthetic_token_battery()
    if not st["all_pass"]:
        sys.exit("VERDICT ABORTED: adjudicator self-test FAILED.")

    state = _load_checkpoint()
    state["config"] = cfg; state["precert"] = pc; state["self_test"] = st

    for L in L_GRID:
        for seed in cfg["seeds"]:
            key = _cell_key(L, seed)
            if key in state["cells"]:
                print(f"  [skip] {key} already checkpointed")
                continue
            tcell = time.time()
            cell = run_cell(L, seed, cfg)
            cell["runtime_sec"] = time.time() - tcell
            state["cells"][key] = cell
            _save_checkpoint(state)
            print(f"  [done] {key} in {cell['runtime_sec']:.0f}s  "
                  f"J_lat={mean_field(cell,'lattice','J_outer_test'):.3f}  "
                  f"J_res={mean_field(cell,'reservoir','J_outer_test'):.3f}  "
                  f"J_sch={mean_field(cell,'schedule','J_outer_test'):.3f}")

    # --- aggregate across seeds per L ---
    J_lattice_by_L, J_reservoir_by_L, J_schedule_by_L, n_test_by_L, Kstar_by_L = {}, {}, {}, {}, {}
    for L in L_GRID:
        cells = [state["cells"][_cell_key(L, s)] for s in cfg["seeds"]]
        J_lattice_by_L[L] = float(np.mean([mean_field(c, "lattice", "J_outer_test") for c in cells]))
        J_reservoir_by_L[L] = float(np.mean([mean_field(c, "reservoir", "J_outer_test") for c in cells]))
        J_schedule_by_L[L] = float(np.mean([mean_field(c, "schedule", "J_outer_test") for c in cells]))
        n_test_by_L[L] = float(np.mean([mean_field(c, "lattice", "n_test") for c in cells]))
        Kstar_by_L[L] = float(np.median([median_candidate(c, "lattice") for c in cells]))

    J_bestpin_by_L = {L: max(J_lattice_by_L[L], J_reservoir_by_L[L]) for L in L_GRID}
    phys_tok, phys_det = adjudicate_physics(J_lattice_by_L, J_reservoir_by_L, n_test_by_L)
    edge_tok, edge_det = adjudicate_edge_locus(Kstar_by_L, L_GRID)
    sched_tok, sched_det = adjudicate_schedule(J_schedule_by_L, J_bestpin_by_L, n_test_by_L)

    state["VERDICT"] = {"physics": phys_tok, "physics_detail": phys_det, "edge_locus": edge_tok,
                        "edge_locus_detail": edge_det, "schedule": sched_tok, "schedule_detail": sched_det,
                        "J_lattice_by_L": J_lattice_by_L, "J_reservoir_by_L": J_reservoir_by_L,
                        "J_schedule_by_L": J_schedule_by_L, "Kstar_by_L": Kstar_by_L}
    _save_checkpoint(state)
    print("\n" + "=" * 100)
    print(f"FROZEN VERDICT — PHYSICS: {phys_tok}   EDGE-LOCUS: {edge_tok}   SCHEDULE: {sched_tok}")
    print("=" * 100)
    state["runtime_seconds"] = round(time.time() - t0, 1)
    _save_checkpoint(state)
    return state


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--run", action="store_true")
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
