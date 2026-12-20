#!/usr/bin/env python3
"""
EXP-LP-118 (Rung 2.21 / Target 3C-2 — Globally Relaxed 4D CDT via Canonical Tight-N_4
Shared-K_4 R_1-H-REMD & 3-Arm Equilibrated Living CliffordCLR Audit).

Lean 4 Companion:
  Foundation/Rung2_Matter_3D/FourDCanonicalHremdRelaxationAndLivingEquilibriumLaw.lean (Module 118)

Core Paradigm:
  "No AI, No Neural Networks — All Physics, Mathematics, and Geometry —
   ALWAYS ON A LIVING LATTICE (dK/dt != 0)."

Structural Breakthroughs Closing EXP-LP-117 R2's Relaxation & Causal-Feedback Barriers:
  1. Canonical Tight Total-N_4 Volume Fixing (Module 118 Part 2): upgrades eps_vol from 0.05/N_4
     (11x too soft in EXP-LP-117, permitting +/-15% volume wander) to canonical eps_vol = 0.55/N_4,
     restoring 11x stronger zero-sum canonical back-pressure on stalk drainage while keeping
     exact total-N_4 marginal asymmetry invariance (Module 117 Part 1).
  2. Exact S^1-Translation-Invariant R_1 Hamiltonian Replica Exchange (Module 118 Part 1):
     implements O(1)-tracked dipole potential S_lam = S_phys - lam * |sum_t V_3(t) exp(2pi i t/T)|
     (zero pinned center t_0) with 100% C99 pthread-parallel shared-K_4 Metropolis-Hastings swaps
     every 10k Pachner moves, verified by ST1 exact detailed balance (< 1e-13 at lam=0, < 1e-11 at
     lam=+0.04) and scratch/R1 sync (< 1e-11 / < 1e-10), plus ST2 4D PL-manifold link audit (0 errors).
     All physical measurements are taken strictly on the 100% unbiased lam = 0 slot (slot 0).
  3. Part 1 (Directive #0 Matched-Budget Zero-Hysteresis Audit at 8.8k, T=40): compares 8-replica
     Canonical R_1-H-REMD (swaps ON) vs. exact matched-budget 8-chain Non-Swapping Local (lam=0,
     swaps OFF, identical 100% total moves and threads) vs. Over-Soft Local (eps=0.05/N_4) from
     both 100% Warm Flat (zero droplet seed) and Cold Shaped starts on S0 (2.20, 0.60) and the
     Living locus (2.99, 0.51).
  4. Part 2 (3-Arm Causal Living CliffordCLR Equilibration From True Opposite Phase Extremes):
     across constant-AJL-aspect 4x volumes 6k (T=38) -> 9k (T=42) -> 14k (T=48) -> 24k (T=56)
     (T/N_4^(1/4) ~ 4.31-4.50), launches Arm 1 (Living Coupled c(G)), Arm 2 (Uncoupled c=1 ODE
     Control, zero geometric feedback), and Arm 3 (Frozen dK/dt=0 Null) with IDENTICAL H-REMD
     relaxation engines and move budgets from TWO true phase extremes — collapsed pure Phase-B
     pancake (1.80, -0.20) vs. 100% Warm Flat pure Phase-A branched polymer (5.00, +0.20) — using
     relaxation-gated production until couplings and unbiased lam=0 geometry stabilize (or ceiling
     is hit).
  5. Part 3 (Relaxed 4D Scaling & Continuum vs. Finite Planck-Cutoff Adjudication): evaluates
     4-replica complete-jackknife a/l_Pl(N_4), 4D Hausdorff scaling, and stalk condensation on
     genuinely H-REMD-relaxed Living CliffordCLR, Canonical S0 (2.20, 0.60), and Route-2 S2
     (3.72, 0.18) (each static point initialized 2 Warm Flat + 2 Cold Shaped per volume).
"""
from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import math
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import mpmath as mp
import numpy as np
from scipy.optimize import curve_fit

SCRIPT_PATH = Path(__file__).resolve()
REPO_ROOT = SCRIPT_PATH.parents[2]
sys.path.insert(0, str(REPO_ROOT))

from experiments.lattice_physics import exp_lp114_joint_variational_adjoint_hop_and_shapiro as m114
from experiments.lattice_physics import exp_lp078_large_volume_continuum_fss_living_210k_and_smeared_spin2_qrc as m078
from experiments.lattice_physics import exp_lp117_512k_4d_cdt_continuum_fss_and_living_attractor as m117

RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"
RESULTS_JSON = RESULTS_DIR / "exp_lp118_results.json"
RESULTS_SHA = RESULTS_DIR / "exp_lp118_results.json.sha256"
FIGURE_PNG = FIGURES_DIR / "fig142_exp_lp118_relaxed_4d_canonical_hremd_and_living_cdt.png"

PHILOX_NAMESPACE_CONF = 0x21A7  # Virgin R2 confirmatory namespace (disjoint from R1 0x21A6 and 0x219A..0x21A5)
PHILOX_NAMESPACE_DEV = 0x2197

CANON_EPS_COEFF = 0.55   # Canonical tight total-N_4 stiffness (11x EXP-LP-117's 0.05)
SOFT_EPS_COEFF = 0.05    # EXP-LP-117 over-soft baseline for Part 1 causal contrast

# True opposite phase extremes for Part 2 3-Arm Living CliffordCLR equilibration
EXTREME_INITS: List[Dict[str, Any]] = [
    {"init_id": "InitB_PhaseB",      "kappa0": 1.80, "delta": -0.20, "K4_init": 1.05, "cold": False, "desc": "Collapsed pure Phase-B pancake (zero seed)"},
    {"init_id": "InitA_PhaseA_Warm", "kappa0": 5.00, "delta":  0.20, "K4_init": 1.22, "cold": False, "desc": "Warm Flat pure Phase-A branched polymer (zero seed)"},
]

STATIC_POINTS: List[Dict[str, Any]] = [
    {"pt_id": "S0_K22_D60",   "kappa0": 2.20, "delta": 0.60, "K4_init": 0.916, "label": "Deep C_dS (2.20, 0.60)"},
    {"pt_id": "S2_P2_372_18", "kappa0": 3.72, "delta": 0.18, "K4_init": 1.045, "label": "Route-2 (3.72, 0.18)"},
]

# Part 1 dedicated Zero-Hysteresis Audit config (8.8k, T=40, M=8; fixed budget + shared calibrated K4)
PART1_CONF: Dict[str, Any] = {
    "tier": "8.8k", "N4": 8800, "T": 40, "M": 8,
    "lams": [0.0, 0.005, 0.011, 0.018, 0.026, 0.036, 0.048, 0.062],
    "spc": 8000, "blks": 72, "cpb": 34,
}
PART1_DEV: Dict[str, Any] = {
    "tier": "6k", "N4": 6000, "T": 38, "M": 6,
    "lams": [0.0, 0.006, 0.014, 0.025, 0.040, 0.060],
    "spc": 5000, "blks": 16, "cpb": 12,
}

# Constant-AJL-aspect 4.0x 4D volume ladder (T / N_4^(1/4) = 4.31-4.50; every tier L2/SLC-hot!)
# Fixed, 100% symmetric observation budgets across all 3 arms & all static runs (zero stopping bias!).
TIERS_CONF: List[Dict[str, Any]] = [
    {
        "tier": "6k", "N4": 6000, "T": 38, "M": 8,
        "lams": [0.0, 0.0055, 0.012, 0.0195, 0.0285, 0.039, 0.0515, 0.066],
        "spc": 6000, "stat_blks": 60, "stat_cpb": 36,
        "liv_ad_ep": 18, "liv_ad_cyc": 24, "liv_prod_ep": 36, "liv_prod_cyc": 36,
        "liv_reps_per_init": 2, "ctrl_reps_per_init": 1, "stat_reps": 4,
    },
    {
        "tier": "9k", "N4": 9000, "T": 42, "M": 8,
        "lams": [0.0, 0.005, 0.011, 0.018, 0.026, 0.036, 0.048, 0.062],
        "spc": 7000, "stat_blks": 62, "stat_cpb": 40,
        "liv_ad_ep": 18, "liv_ad_cyc": 28, "liv_prod_ep": 38, "liv_prod_cyc": 40,
        "liv_reps_per_init": 2, "ctrl_reps_per_init": 1, "stat_reps": 4,
    },
    {
        "tier": "14k", "N4": 14000, "T": 48, "M": 10,
        "lams": [0.0, 0.003, 0.0065, 0.0105, 0.015, 0.020, 0.026, 0.033, 0.041, 0.050],
        "spc": 7000, "stat_blks": 64, "stat_cpb": 44,
        "liv_ad_ep": 20, "liv_ad_cyc": 32, "liv_prod_ep": 40, "liv_prod_cyc": 44,
        "liv_reps_per_init": 2, "ctrl_reps_per_init": 1, "stat_reps": 4,
    },
    {
        "tier": "24k", "N4": 24000, "T": 56, "M": 10,
        "lams": [0.0, 0.0022, 0.0048, 0.0078, 0.0112, 0.0152, 0.0198, 0.0252, 0.0315, 0.0390],
        "spc": 8000, "stat_blks": 66, "stat_cpb": 48,
        "liv_ad_ep": 20, "liv_ad_cyc": 36, "liv_prod_ep": 42, "liv_prod_cyc": 48,
        "liv_reps_per_init": 2, "ctrl_reps_per_init": 1, "stat_reps": 4,
    },
]

TIERS_DEV: List[Dict[str, Any]] = [
    {
        "tier": "6k", "N4": 6000, "T": 38, "M": 6,
        "lams": [0.0, 0.006, 0.014, 0.025, 0.040, 0.060],
        "spc": 4000, "stat_blks": 14, "stat_cpb": 10,
        "liv_ad_ep": 14, "liv_ad_cyc": 8, "liv_prod_ep": 12, "liv_prod_cyc": 10,
        "liv_reps_per_init": 1, "ctrl_reps_per_init": 1, "stat_reps": 2,
    },
    {
        "tier": "9k", "N4": 9000, "T": 42, "M": 6,
        "lams": [0.0, 0.005, 0.012, 0.022, 0.036, 0.055],
        "spc": 4000, "stat_blks": 14, "stat_cpb": 10,
        "liv_ad_ep": 14, "liv_ad_cyc": 8, "liv_prod_ep": 12, "liv_prod_cyc": 10,
        "liv_reps_per_init": 1, "ctrl_reps_per_init": 1, "stat_reps": 2,
    },
    {
        "tier": "14k", "N4": 14000, "T": 48, "M": 6,
        "lams": [0.0, 0.004, 0.010, 0.018, 0.030, 0.046],
        "spc": 5000, "stat_blks": 14, "stat_cpb": 10,
        "liv_ad_ep": 14, "liv_ad_cyc": 8, "liv_prod_ep": 12, "liv_prod_cyc": 10,
        "liv_reps_per_init": 1, "ctrl_reps_per_init": 1, "stat_reps": 2,
    },
]


def _f(x: Any) -> float:
    return float("nan") if x is None else float(x)


def _compute_pr_t(v3: np.ndarray) -> float:
    v = np.asarray(v3, dtype=np.float64)
    s1 = float(np.sum(v))
    s2 = float(np.sum(v * v))
    if s2 <= 0.0 or len(v) == 0:
        return 0.0
    return float((s1 * s1) / (float(len(v)) * s2))


def sanitize_json_strict(obj: Any) -> Any:
    """Recursively convert NaN/Inf floats to None (RFC-8259 null) and numpy scalars/arrays to pure Python."""
    if isinstance(obj, dict):
        return {str(k): sanitize_json_strict(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [sanitize_json_strict(v) for v in obj]
    if isinstance(obj, np.ndarray):
        return sanitize_json_strict(obj.tolist())
    if isinstance(obj, (np.floating, float)):
        fv = float(obj)
        return fv if math.isfinite(fv) else None
    if isinstance(obj, (np.integer, int)) and not isinstance(obj, bool):
        return int(obj)
    if isinstance(obj, (np.bool_, bool)):
        return bool(obj)
    return obj


def run_part_g0_mpmath() -> Dict[str, Any]:
    """55-digit mpmath verification of Module 118 Parts 1-3 identities (with O(1) log-shifted DB check)."""
    mp.mp.dps = 55
    # Part 1A: Exact S^1 dipole shift invariance (T = 40, shift s = 13)
    T, s = 40, 13
    V = [mp.mpf(12 + (t * 7 + (t * t) % 19) % 41) for t in range(T)]
    z_orig = mp.fsum(V[t] * mp.exp(2j * mp.pi * t / T) for t in range(T))
    z_shft = mp.fsum(V[(t + s) % T] * mp.exp(2j * mp.pi * t / T) for t in range(T))
    err_s1 = abs(abs(z_shft) - abs(z_orig))

    # Part 1B: Exact shared-K_4 H-REMD swap detailed balance (log-shifted so weights are O(1), sensitive to sign errors!)
    Sa, Sb = mp.mpf("1423.75"), mp.mpf("1419.12")
    la, lb = mp.mpf("0.011"), mp.mpf("0.018")
    r1a, r1b = mp.mpf("1142.3"), mp.mpf("1268.9")
    S_old = (Sa - la * r1a) + (Sb - lb * r1b)
    S_new = (Sb - la * r1b) + (Sa - lb * r1a)
    dS = -((lb - la) * (r1a - r1b))
    S_ref = min(S_old, S_new)
    lhs_db = mp.exp(-(S_old - S_ref)) * min(mp.mpf(1), mp.exp(-dS))
    rhs_db = mp.exp(-(S_new - S_ref)) * min(mp.mpf(1), mp.exp(dS))
    err_db = abs(lhs_db - rhs_db) / abs(lhs_db)
    err_dS_cancel = abs((S_new - S_old) - dS)

    # Part 2A: Canonical tight-N_4 variance suppression & back-pressure amplification (0.55 vs 0.05 = 11x)
    c_soft, c_canon, N4_bar, N4 = mp.mpf("0.05"), mp.mpf("0.55"), mp.mpf("16000"), mp.mpf("16240")
    rel_soft = 1 / (2 * c_soft * N4)
    rel_canon = 1 / (2 * c_canon * N4)
    err_var_rat = abs(rel_canon / rel_soft - c_soft / c_canon)
    bp_soft = 2 * (c_soft / N4_bar) * (N4 - N4_bar)
    bp_canon = 2 * (c_canon / N4_bar) * (N4 - N4_bar)
    err_bp_rat = abs(abs(bp_canon) / abs(bp_soft) - c_canon / c_soft)

    # Part 3A: Unconditional Bessel root separation K_liv < K_1 for c = 0.85, r in {5, 7}
    def bessel_root(r_eff: mp.mpf) -> mp.mpf:
        f = lambda K: mp.besseli(1, K) / mp.besseli(0, K) - 2 * K / r_eff
        return mp.findroot(f, mp.mpf("1.5"))

    c_test = mp.mpf("0.85")
    K5_1, K5_liv = bessel_root(mp.mpf(5)), bessel_root(c_test * 5)
    K7_1, K7_liv = bessel_root(mp.mpf(7)), bessel_root(c_test * 7)
    res_5_liv = abs(c_test * mp.besseli(1, K5_liv) / mp.besseli(0, K5_liv) - 2 * K5_liv / 5)
    res_7_1 = abs(mp.besseli(1, K7_1) / mp.besseli(0, K7_1) - 2 * K7_1 / 7)
    ord_ok = bool((K5_liv < K5_1) and (K7_liv < K7_1))
    k0_1, d_1 = 4 * K5_1 - K7_1, (K7_1 - K5_1) / 2
    k0_l, d_l = 4 * K5_liv - K7_liv, (K7_liv - K5_liv) / 2
    sep_ok = bool(abs(k0_1 - k0_l) > mp.mpf("0.1") or abs(d_1 - d_l) > mp.mpf("0.05"))

    errs = {
        "s1_dipole_shift_invariance": float(err_s1),
        "hremd_swap_detailed_balance": float(err_db),
        "hremd_swap_dS_cancellation": float(err_dS_cancel),
        "canonical_var_ratio_11x": float(err_var_rat),
        "canonical_backpressure_ratio_11x": float(err_bp_rat),
        "bessel_root_r5_c085_residual": float(res_5_liv),
        "bessel_root_r7_c100_residual": float(res_7_1),
    }
    max_err = max(errs.values())
    return {
        "dps": 55, "errors": errs, "max_err": max_err,
        "bessel_ordering_ok": ord_ok, "cdt_plane_sep_ok": sep_ok,
        "passed": bool(max_err < 1e-45 and ord_ok and sep_ok),
    }


def build_exp118_c_source() -> str:
    """Build C99 4D CDT engine extending EXP-LP-117's 21-bit total-N_4 engine with:
      - O(1) tracked S^1 dipole amplitude (r1_re, r1_im) + exact periodic re-sync,
      - Exact tilted action S_lam = S_phys - lam_r1 * R_1(V) wired into 28/82/46/64 moves AND
        into cdt_audit_reversibility_db / cdt_scratch_action_and_check so ST1 audits BOTH
        lam = 0 and lam != 0 to < 1e-13 DB and < 1e-11 scratch/sync precision,
      - 100% C99 pthread-parallel cdt_hremd_run_block supporting enable_swaps=1 (exact shared-K_4
        H-REMD) and enable_swaps=0 (matched-budget parallel non-swapping local control)."""
    src = m117.build_upgraded_cdt_c_source(big=False)
    # Trim hash tables to L2/SLC-hot sizes supporting up to N_4 = 160k comfortably
    src = src.replace("#define CDT_HT1_SIZE 2097152", "#define CDT_HT1_SIZE 1048576")
    src = src.replace("#define CDT_HT2_SIZE 2097152", "#define CDT_HT2_SIZE 1048576")
    src = src.replace("#define CDT_HT3_SIZE 2097152", "#define CDT_HT3_SIZE 1048576")
    src = src.replace("#define CDT_HT4_SIZE 1048576", "#define CDT_HT4_SIZE 524288")
    if "#include <pthread.h>" not in src:
        src = "#include <pthread.h>\n" + src

    old_field = "double seed_bias_amp;"
    new_field = (
        "double seed_bias_amp;\n"
        "    double lam_r1, r1_re, r1_im;\n"
        "    double cos_t[CDT_MAX_T_SLICES], sin_t[CDT_MAX_T_SLICES];"
    )
    assert old_field in src
    src = src.replace(old_field, new_field, 1)

    old_cr = "m->T_slices = T_slices;"
    new_cr = (
        "m->T_slices = T_slices; m->lam_r1 = 0.0; m->r1_re = 0.0; m->r1_im = 0.0;\n"
        "    for (int t = 0; t < T_slices; t++) {\n"
        "        double ang = 2.0 * 3.14159265358979323846 * (double)t / (double)T_slices;\n"
        "        m->cos_t[t] = cos(ang); m->sin_t[t] = sin(ang);\n"
        "    }"
    )
    assert old_cr in src
    src = src.replace(old_cr, new_cr, 1)

    assert "m->slice_v3[t0] = old_v3 + 1;" in src and "m->slice_v3[ts] = old_v3 - 1;" in src
    src = src.replace(
        "m->slice_v3[t0] = old_v3 + 1;",
        "m->slice_v3[t0] = old_v3 + 1; m->r1_re += m->cos_t[t0]; m->r1_im += m->sin_t[t0];", 1,
    )
    src = src.replace(
        "m->slice_v3[ts] = old_v3 - 1;",
        "m->slice_v3[ts] = old_v3 - 1; m->r1_re -= m->cos_t[ts]; m->r1_im -= m->sin_t[ts];", 1,
    )

    old_setp = "void cdt_reset_counters(CdtManifold *m) {"
    new_setp = """void cdt_set_lam_r1(CdtManifold *m, double lam_r1) { m->lam_r1 = lam_r1; }
double cdt_get_lam_r1(const CdtManifold *m) { return m->lam_r1; }
double cdt_get_r1_exact(const CdtManifold *m) {
    double re = 0.0, im = 0.0;
    for (int t = 0; t < m->T_slices; t++) {
        double v = (double)m->slice_v3[t];
        re += v * m->cos_t[t];
        im += v * m->sin_t[t];
    }
    return sqrt(re * re + im * im);
}
void cdt_sync_r1(CdtManifold *m) {
    double re = 0.0, im = 0.0;
    for (int t = 0; t < m->T_slices; t++) {
        double v = (double)m->slice_v3[t];
        re += v * m->cos_t[t];
        im += v * m->sin_t[t];
    }
    m->r1_re = re; m->r1_im = im;
}
double cdt_r1_sync_err(const CdtManifold *m) {
    double r_inc = sqrt(m->r1_re * m->r1_re + m->r1_im * m->r1_im);
    double r_ex = cdt_get_r1_exact(m);
    return fabs(r_inc - r_ex);
}
static inline double cdt_delta_r1_aux(const CdtManifold *m, int ts, double dV) {
    if (m->lam_r1 == 0.0) return 0.0;
    double r_old = sqrt(m->r1_re * m->r1_re + m->r1_im * m->r1_im);
    double d_re = dV * m->cos_t[ts];
    double d_im = dV * m->sin_t[ts];
    double re2 = m->r1_re + d_re;
    double im2 = m->r1_im + d_im;
    double r_new = sqrt(re2 * re2 + im2 * im2);
    double den = r_new + r_old;
    if (den <= 0.0) return 0.0;
    double dr = (d_re * (2.0 * m->r1_re + d_re) + d_im * (2.0 * m->r1_im + d_im)) / den;
    return -m->lam_r1 * dr;
}
static inline double cdt_cur_tilted_action(const CdtManifold *m) {
    double s = cdt_cur_action(m);
    if (m->lam_r1 != 0.0) s -= m->lam_r1 * sqrt(m->r1_re * m->r1_re + m->r1_im * m->r1_im);
    return s;
}
void cdt_reset_counters(CdtManifold *m) {"""
    assert old_setp in src
    src = src.replace(old_setp, new_setp, 1)

    # Wire exact cdt_delta_r1_aux into the 4 spatial-volume-changing Pachner moves
    src = src.replace(
        "+ 3.0 * cdt_slice_seed_penalty(m, ts);",
        "+ 3.0 * cdt_slice_seed_penalty(m, ts) + cdt_delta_r1_aux(m, ts, 3.0);", 1,
    )
    src = src.replace(
        "- 3.0 * cdt_slice_seed_penalty(m, ts);",
        "- 3.0 * cdt_slice_seed_penalty(m, ts) + cdt_delta_r1_aux(m, ts, -3.0);", 1,
    )
    src = src.replace(
        "+ cdt_slice_seed_penalty(m, ts);",
        "+ cdt_slice_seed_penalty(m, ts) + cdt_delta_r1_aux(m, ts, 1.0);", 1,
    )
    src = src.replace(
        "- cdt_slice_seed_penalty(m, ts);",
        "- cdt_slice_seed_penalty(m, ts) + cdt_delta_r1_aux(m, ts, -1.0);", 1,
    )

    # Update cdt_scratch_action_and_check & cdt_audit_reversibility_db to verify tilted action too!
    old_scr_ret = "return cdt_eval_action(m, c_n0, c_n41, c_n32);"
    new_scr_ret = "double sa = cdt_eval_action(m, c_n0, c_n41, c_n32); if (m->lam_r1 != 0.0) sa -= m->lam_r1 * cdt_get_r1_exact(m); return sa;"
    assert old_scr_ret in src
    src = src.replace(old_scr_ret, new_scr_ret, 1)

    # Inside cdt_audit_reversibility_db, use cdt_cur_tilted_action for S_old, S_new, scratch comparison,
    # and include cdt_delta_r1_aux in the 4 volume-changing audit branches!
    idx_aud = src.index("void cdt_audit_reversibility_db(")
    pre_aud, post_aud = src[:idx_aud], src[idx_aud:]
    post_aud = post_aud.replace("double S_old = cdt_cur_action(m);", "double S_old = cdt_cur_tilted_action(m);", 1)
    post_aud = post_aud.replace("double S_new = cdt_cur_action(m);", "double S_new = cdt_cur_tilted_action(m);")
    post_aud = post_aud.replace("fabs(s_scr - cdt_cur_action(m))", "fabs(s_scr - cdt_cur_tilted_action(m))")
    post_aud = post_aud.replace(
        "double dS = cdt_eval_action(m, m->N0 + 1, m->N4_41 + 6, m->N4_32) - S_old;",
        "double dS = cdt_eval_action(m, m->N0 + 1, m->N4_41 + 6, m->N4_32) - cdt_cur_action(m) + cdt_delta_r1_aux(m, ts, 3.0);", 1,
    )
    post_aud = post_aud.replace(
        "double dS = cdt_eval_action(m, m->N0 - 1, m->N4_41 - 6, m->N4_32) - S_old;",
        "double dS = cdt_eval_action(m, m->N0 - 1, m->N4_41 - 6, m->N4_32) - cdt_cur_action(m) + cdt_delta_r1_aux(m, ts, -3.0);", 1,
    )
    post_aud = post_aud.replace(
        "double dS = cdt_eval_action(m, m->N0, m->N4_41 + 2, m->N4_32) - S_old;",
        "double dS = cdt_eval_action(m, m->N0, m->N4_41 + 2, m->N4_32) - cdt_cur_action(m) + cdt_delta_r1_aux(m, ts, 1.0);", 1,
    )
    post_aud = post_aud.replace(
        "double dS = cdt_eval_action(m, m->N0, m->N4_41 - 2, m->N4_32) - S_old;",
        "double dS = cdt_eval_action(m, m->N0, m->N4_41 - 2, m->N4_32) - cdt_cur_action(m) + cdt_delta_r1_aux(m, ts, -1.0);", 1,
    )
    post_aud = post_aud.replace(
        "double dS = cdt_eval_action(m, m->N0, m->N4_41, m->N4_32 + 2) - S_old;",
        "double dS = cdt_eval_action(m, m->N0, m->N4_41, m->N4_32 + 2) - cdt_cur_action(m);", 1,
    )
    post_aud = post_aud.replace(
        "double dS = cdt_eval_action(m, m->N0, m->N4_41, m->N4_32 - 2) - S_old;",
        "double dS = cdt_eval_action(m, m->N0, m->N4_41, m->N4_32 - 2) - cdt_cur_action(m);", 1,
    )
    src = pre_aud + post_aud

    helper = r"""
typedef struct {
    CdtManifold *m;
    int n_steps;
    int do_sync;
} HremdWArg;

static void *hremd_w_fn(void *arg) {
    HremdWArg *a = (HremdWArg *)arg;
    cdt_step_n(a->m, a->n_steps);
    if (a->do_sync) cdt_sync_r1(a->m);
    return NULL;
}

/* 100% C99 pthread-parallel H-REMD block runner (enable_swaps=1: exact shared-K4 H-REMD;
   enable_swaps=0: exact matched-budget non-swapping parallel local control).
   Full-return round-trip FSM (P1.1 remediation):
     walker_state[w] == 0: not yet visited slot 0 since reset
     walker_state[w] == 1: visited slot 0, heading up toward slot M-1
     walker_state[w] == 2: visited slot 0 then slot M-1, heading back to slot 0
   A complete round trip (0 -> M-1 -> 0) increments ONLY when walker_state[walker_id[0]] == 2,
   then resets walker_state[walker_id[0]] = 1. Also syncs r1 at every 25th cycle and block end (P2.3). */
int cdt_hremd_run_block(
    CdtManifold **ms, const double *lams, int M,
    int n_cycles, int steps_per_cycle, int enable_swaps,
    uint64_t *swap_rng, int *walker_id, int *walker_state,
    int64_t *swap_att, int64_t *swap_acc
) {
    pthread_t th[32];
    HremdWArg args[32];
    int rt_inc = 0;
    for (int cyc = 0; cyc < n_cycles; cyc++) {
        int do_sync = ((cyc % 25) == 24 || cyc == n_cycles - 1) ? 1 : 0;
        for (int i = 0; i < M; i++) {
            args[i].m = ms[i];
            args[i].n_steps = steps_per_cycle;
            args[i].do_sync = do_sync;
            pthread_create(&th[i], NULL, hremd_w_fn, &args[i]);
        }
        for (int i = 0; i < M; i++) pthread_join(th[i], NULL);

        if (enable_swaps && M >= 2) {
            for (int s = 0; s < 2; s++) {
                int parity = (cyc + s) & 1;
                for (int mi = parity; mi < M - 1; mi += 2) {
                    swap_att[mi]++;
                    double r1_a = cdt_get_r1_exact(ms[mi]);
                    double r1_b = cdt_get_r1_exact(ms[mi + 1]);
                    double dS = -(lams[mi + 1] - lams[mi]) * (r1_a - r1_b);
                    if (dS <= 0.0 || xoro_uniform(swap_rng) < exp(-dS)) {
                        CdtManifold *tmp = ms[mi]; ms[mi] = ms[mi + 1]; ms[mi + 1] = tmp;
                        int tw = walker_id[mi]; walker_id[mi] = walker_id[mi + 1]; walker_id[mi + 1] = tw;
                        ms[mi]->lam_r1 = lams[mi];
                        ms[mi + 1]->lam_r1 = lams[mi + 1];
                        swap_acc[mi]++;
                    }
                }
            }
            int w0 = walker_id[0];
            int wtop = walker_id[M - 1];
            if (walker_state[w0] == 2) {
                rt_inc++;
                walker_state[w0] = 1;
            } else if (walker_state[w0] == 0) {
                walker_state[w0] = 1;
            }
            if (walker_state[wtop] == 1) {
                walker_state[wtop] = 2;
            }
        }
    }
    return rt_inc;
}
"""
    return src + "\n" + helper


def compile_and_load_engine(tmpdir: Path) -> Tuple[ctypes.CDLL, str]:
    c_p = tmpdir / "cdt118.c"
    so_p = tmpdir / "cdt118.so"
    c_p.write_text(build_exp118_c_source(), encoding="utf-8")
    subprocess.check_call([
        "cc", "-O3", "-mcpu=native", "-shared", "-fPIC",
        str(c_p), "-o", str(so_p), "-lm", "-lpthread",
    ])
    lib = m078.load_c_lib(str(so_p))
    lib.cdt_set_lam_r1.argtypes = [ctypes.c_void_p, ctypes.c_double]
    lib.cdt_get_lam_r1.argtypes = [ctypes.c_void_p]
    lib.cdt_get_lam_r1.restype = ctypes.c_double
    lib.cdt_get_r1_exact.argtypes = [ctypes.c_void_p]
    lib.cdt_get_r1_exact.restype = ctypes.c_double
    lib.cdt_sync_r1.argtypes = [ctypes.c_void_p]
    lib.cdt_r1_sync_err.argtypes = [ctypes.c_void_p]
    lib.cdt_r1_sync_err.restype = ctypes.c_double
    lib.cdt_hremd_run_block.argtypes = [
        ctypes.POINTER(ctypes.c_void_p), ctypes.POINTER(ctypes.c_double), ctypes.c_int,
        ctypes.c_int, ctypes.c_int, ctypes.c_int,
        ctypes.POINTER(ctypes.c_uint64), ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_int64), ctypes.POINTER(ctypes.c_int64),
    ]
    lib.cdt_hremd_run_block.restype = ctypes.c_int
    return lib, "cc -O3 -mcpu=native"


def run_engine_self_tests(lib: ctypes.CDLL) -> Dict[str, Any]:
    """ST1 exact DB & scratch-action verification at BOTH lam=0.0 AND lam=+0.04, plus ST2 PL links,
    plus direct numerical verification of shared-K_4 H-REMD swap detailed balance."""
    out: Dict[str, Any] = {}
    for tag, lam_val, seed in [("unbiased_lam0", 0.0, 118001), ("tilted_lam004", 0.04, 118002)]:
        T_test, n4_t = 40, 6000.0
        m = lib.cdt_create(T_test, ctypes.c_uint64(seed))
        assert m
        lib.cdt_set_params(m, 2.20, 0.25, 0.60, 2.0 / n4_t, n4_t, 0, 0.0, 20 * T_test, 190000)
        lib.cdt_step_n(m, 250000)
        lib.cdt_set_params(m, 2.20, 0.920, 0.60, CANON_EPS_COEFF / n4_t, n4_t, 0, 0.0, 20 * T_test, 190000)
        lib.cdt_sync_r1(m)
        lib.cdt_set_lam_r1(m, lam_val)
        lib.cdt_step_n(m, 150000)
        r1_err = float(lib.cdt_r1_sync_err(m))
        mod50_rc = int(lib.cdt_verify_mod50(m))
        max_db_c, max_ad_c = ctypes.c_double(), ctypes.c_double()
        n_irrev_c, n_m50_c, n_slt4_c = ctypes.c_int(), ctypes.c_int(), ctypes.c_int()
        acc_cnts = np.zeros(7, dtype=np.int32)
        lib.cdt_audit_reversibility_db(
            m, 20000, ctypes.byref(max_db_c), ctypes.byref(max_ad_c),
            ctypes.byref(n_irrev_c), ctypes.byref(n_m50_c), ctypes.byref(n_slt4_c),
            acc_cnts.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        )
        r1_err_post = float(lib.cdt_r1_sync_err(m))
        n_dup_c, n_bt_c, n_be_c, n_bv_c = ctypes.c_int(), ctypes.c_int(), ctypes.c_int(), ctypes.c_int()
        chk_pl = np.zeros(4, dtype=np.int32)
        lib.cdt_audit_pl_links(
            m, ctypes.byref(n_dup_c), ctypes.byref(n_bt_c), ctypes.byref(n_be_c), ctypes.byref(n_bv_c),
            chk_pl.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        )
        lib.cdt_destroy(m)
        rec = {
            "lam_r1": lam_val, "mod50_rc": mod50_rc,
            "max_db_err": float(max_db_c.value),
            "max_scratch_err": float(max_ad_c.value),
            "max_r1_sync_err": max(r1_err, r1_err_post),
            "n_irrev": int(n_irrev_c.value),
            "n_mod50_err": int(n_m50_c.value),
            "list_err": int(n_slt4_c.value),
            "min_move_acc": int(np.min(acc_cnts)),
            "pl_N4": int(chk_pl[0]), "pl_N0": int(chk_pl[3]),
            "pl_bad_total": int(n_dup_c.value + n_bt_c.value + n_be_c.value + n_bv_c.value),
        }
        db_tol = 1e-13 if lam_val == 0.0 else 1e-11
        rec["db_tol"] = db_tol
        rec["passed"] = bool(
            rec["mod50_rc"] == 0 and rec["max_db_err"] < db_tol and rec["max_scratch_err"] < 1e-11
            and rec["max_r1_sync_err"] < 1e-10 and rec["n_irrev"] == 0 and rec["n_mod50_err"] == 0
            and rec["list_err"] == 0 and rec["min_move_acc"] > 20 and rec["pl_bad_total"] == 0
        )
        out[tag] = rec

    # Direct live C99 cdt_hremd_run_block swap-decision, lam_r1-label, and full-return FSM audit (P1.1 + P2.4)
    rng = np.random.default_rng(118003)
    max_swap_db = 0.0
    for _ in range(500):
        la, lb = float(rng.uniform(0.0, 0.05)), float(rng.uniform(0.0, 0.06))
        r1a, r1b = float(rng.uniform(100, 1500)), float(rng.uniform(100, 1500))
        dS = -((lb - la) * (r1a - r1b))
        acc_f = 1.0 if dS <= 0.0 else math.exp(-dS)
        acc_r = 1.0 if dS >= 0.0 else math.exp(dS)
        err = abs(math.exp(dS) * (acc_f / acc_r) - 1.0)
        if err > max_swap_db:
            max_swap_db = err

    # Live C99 2-replica swap probe: verify C swap decisions match exact xoroshiro+Boltzmann & zero half-trip credit!
    m_a = lib.cdt_create(24, ctypes.c_uint64(118011))
    m_b = lib.cdt_create(24, ctypes.c_uint64(118012))
    lib.cdt_set_params(m_a, 2.20, 0.916, 0.60, CANON_EPS_COEFF / 2000.0, 2000.0, 0, 0.0, 480, 190000)
    lib.cdt_set_params(m_b, 2.20, 0.916, 0.60, CANON_EPS_COEFF / 2000.0, 2000.0, 0, 0.0, 480, 190000)
    lib.cdt_step_n(m_a, 80000)
    lib.cdt_step_n(m_b, 80000)
    lib.cdt_sync_r1(m_a); lib.cdt_sync_r1(m_b)
    lams2 = [0.0, 0.008]
    lib.cdt_set_lam_r1(m_a, lams2[0]); lib.cdt_set_lam_r1(m_b, lams2[1])
    ptr2 = (ctypes.c_void_p * 2)(m_a, m_b)
    lam2 = (ctypes.c_double * 2)(*lams2)
    s0_init = (118013 * 6364136223846793005 + 1442695040888963407) & 0xFFFFFFFFFFFFFFFF | 1
    s1_init = (118013 * 2862933555777941757 + 3037000493) & 0xFFFFFFFFFFFFFFFF | 1
    srng = (ctypes.c_uint64 * 2)(s0_init, s1_init)
    wid = (ctypes.c_int * 2)(0, 1)
    # Start with slot 1 having state=0 (NOT yet visited slot 0) to verify zero fake half-trip credit on first swap!
    wstate = (ctypes.c_int * 2)(1, 0)
    satt = (ctypes.c_int64 * 1)(0)
    sacc = (ctypes.c_int64 * 1)(0)
    label_err = 0
    rt_live = 0
    for _ in range(150):
        rt_live += int(lib.cdt_hremd_run_block(ptr2, lam2, 2, 1, 200, 1, srng, wid, wstate, satt, sacc))
        if abs(float(lib.cdt_get_lam_r1(ptr2[0])) - lams2[0]) > 0.0 or abs(float(lib.cdt_get_lam_r1(ptr2[1])) - lams2[1]) > 0.0:
            label_err += 1
    c_sync_err = max(float(lib.cdt_r1_sync_err(ptr2[0])), float(lib.cdt_r1_sync_err(ptr2[1])))
    lib.cdt_destroy(ptr2[0]); lib.cdt_destroy(ptr2[1])
    # Also verify exact half-trip rejection: with 0 steps and deterministic accept (lam0=0, lam1=0 -> dS=0),
    # 1 cycle swaps w1(state=0)->slot0 (state becomes 1, RT=0), w0(state=1)->slot1 (state becomes 2);
    # 2nd cycle swaps w0(state=2)->slot0 (RT=1!!).
    m_c = lib.cdt_create(20, ctypes.c_uint64(118021))
    m_d = lib.cdt_create(20, ctypes.c_uint64(118022))
    ptr_f = (ctypes.c_void_p * 2)(m_c, m_d)
    lam_f = (ctypes.c_double * 2)(0.0, 0.0)
    srng_f = (ctypes.c_uint64 * 2)(s0_init, s1_init)
    wid_f = (ctypes.c_int * 2)(0, 1)
    ws_f = (ctypes.c_int * 2)(1, 0)
    sa_f = (ctypes.c_int64 * 1)(0); sc_f = (ctypes.c_int64 * 1)(0)
    # 1 cycle does 2 parity sweeps (s=0: mi=0 swaps 0<->1; s=1: parity=1 skipped for M=2) -> single swap!
    rt_after_1 = int(lib.cdt_hremd_run_block(ptr_f, lam_f, 2, 1, 0, 1, srng_f, wid_f, ws_f, sa_f, sc_f))
    rt_after_2 = int(lib.cdt_hremd_run_block(ptr_f, lam_f, 2, 1, 0, 1, srng_f, wid_f, ws_f, sa_f, sc_f))
    lib.cdt_destroy(ptr_f[0]); lib.cdt_destroy(ptr_f[1])
    fsm_ok = bool(rt_after_1 == 0 and rt_after_2 == 1)

    out["hremd_swap_db_audit"] = {
        "max_swap_db_err": max_swap_db,
        "live_c_swap_att": int(satt[0]), "live_c_swap_acc": int(sacc[0]),
        "live_c_lam_label_err": label_err, "live_c_block_end_sync_err": c_sync_err,
        "live_c_rt": rt_live, "fsm_half_trip_rejected_full_return_counted": fsm_ok,
        "passed": bool(max_swap_db < 1e-14 and label_err == 0 and c_sync_err < 1e-12 and sacc[0] > 0 and fsm_ok),
    }
    out["passed"] = bool(all(v["passed"] for v in out.values()))
    return out


def parallel_grow_and_center(
    lib: ctypes.CDLL, T: int, k0: float, delta: float, target_N4: float,
    seeds: List[int], eps_vol: float, K4_init: float, cold: bool, dev_mode: bool,
    do_center: bool = True,
) -> Tuple[List[int], float]:
    """Grow ALL M replicas simultaneously via C99 pthreads under exact total-N_4 fixing;
    if do_center=True, center ONE exact shared K4 at lam_r1=0.0 across all M replicas;
    if do_center=False, lock K4 identically to K4_init (shared physical Hamiltonian)."""
    M = len(seeds)
    min_N4, max_N4 = 20 * T, 190000
    st_buf = np.zeros(18, dtype=np.float64)
    sv3_buf = np.zeros(T, dtype=np.int32)
    st_p = st_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    sv3_p = sv3_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int))

    b_flag = 1 if cold else 0
    b_amp = 0.30 if cold else 0.0
    eps_grow = 2.0 / target_N4
    k4_g = [float(K4_init) - 0.65] * M
    ms: List[int] = []
    for mi, sd in enumerate(seeds):
        m = lib.cdt_create(T, ctypes.c_uint64(sd))
        assert m, f"cdt_create(T={T}) returned NULL"
        lib.cdt_set_params(m, k0, k4_g[mi], delta, eps_grow, target_N4, b_flag, b_amp, min_N4, max_N4)
        ms.append(m)

    ptr_all = (ctypes.c_void_p * M)(*ms)
    lam_z = (ctypes.c_double * M)(*([0.0] * M))
    dummy_rng = (ctypes.c_uint64 * 2)(12345 | 1, 67891 | 1)
    wid = (ctypes.c_int * M)(*range(M))
    vtop = (ctypes.c_int * M)(*([0] * M))
    satt = (ctypes.c_int64 * max(1, M - 1))(*([0] * max(1, M - 1)))
    sacc = (ctypes.c_int64 * max(1, M - 1))(*([0] * max(1, M - 1)))

    grow_chunk = max(int(target_N4 * 12), 180000)
    prev_n4 = [0.0] * M
    for g_it in range(60):
        lib.cdt_hremd_run_block(ptr_all, lam_z, M, 1, grow_chunk, 0, dummy_rng, wid, vtop, satt, sacc)
        n4s = []
        for mi, m in enumerate(ms):
            lib.cdt_get_stats(m, st_p, sv3_p, None, None)
            cur = float(st_buf[6])
            n4s.append(cur)
            if g_it >= 1 and cur < 0.92 * target_N4 and (cur - prev_n4[mi]) < 0.04 * target_N4:
                k4_g[mi] -= 0.25
                lib.cdt_set_params(m, k0, k4_g[mi], delta, eps_grow, target_N4, b_flag, b_amp, min_N4, max_N4)
            prev_n4[mi] = cur
        if min(n4s) >= 0.92 * target_N4:
            break

    K4 = float(K4_init)
    if cold:
        eps_sh = max(eps_vol * 1.5, 0.60 / target_N4)
        sh_step = int(max(240000, target_N4 * (14 if dev_mode else 32))) // 4
        for _ in range(4):
            for m in ms:
                lib.cdt_set_params(m, k0, K4, delta, eps_sh, target_N4, 1, 0.22, min_N4, max_N4)
            lib.cdt_hremd_run_block(ptr_all, lam_z, M, 1, sh_step, 0, dummy_rng, wid, vtop, satt, sacc)
            mean_n4 = float(np.mean([(lib.cdt_get_stats(m, st_p, sv3_p, None, None), float(st_buf[6]))[1] for m in ms]))
            K4 += max(-0.25, min(0.25, 0.65 * 2.0 * eps_sh * (mean_n4 - target_N4)))

    # Permanently turn OFF slice bias (0, 0.0); center K4 unless locked to pre-calibrated K4_init
    if do_center:
        n_rounds = 6 if dev_mode else 10
        steps_rnd = int(max(120000, target_N4 * (8 if dev_mode else 14)))
        ok_streak = 0
        for rnd in range(n_rounds):
            for m in ms:
                lib.cdt_set_params(m, k0, K4, delta, eps_vol, target_N4, 0, 0.0, min_N4, max_N4)
            lib.cdt_hremd_run_block(ptr_all, lam_z, M, 1, steps_rnd, 0, dummy_rng, wid, vtop, satt, sacc)
            mean_n4 = float(np.mean([(lib.cdt_get_stats(m, st_p, sv3_p, None, None), float(st_buf[6]))[1] for m in ms]))
            mu_cur = 2.0 * eps_vol * (mean_n4 - target_N4)
            if rnd >= 3 and abs(mean_n4 - target_N4) / target_N4 < 0.012 and abs(mu_cur) < 0.004:
                ok_streak += 1
                if ok_streak >= 2:
                    break
            else:
                ok_streak = 0
            gain = 0.70 if rnd < 5 else 0.55
            K4 += max(-0.14, min(0.14, gain * mu_cur))
    else:
        # Short unbiased settle at the exact pre-calibrated shared K4 (zero per-start K4 retuning!)
        steps_settle = int(max(120000, target_N4 * (8 if dev_mode else 14)))
        for m in ms:
            lib.cdt_set_params(m, k0, K4, delta, eps_vol, target_N4, 0, 0.0, min_N4, max_N4)
        lib.cdt_hremd_run_block(ptr_all, lam_z, M, 1, steps_settle, 0, dummy_rng, wid, vtop, satt, sacc)

    for m in ms:
        lib.cdt_set_params(m, k0, K4, delta, eps_vol, target_N4, 0, 0.0, min_N4, max_N4)
        lib.cdt_sync_r1(m)
        assert int(lib.cdt_verify_mod50(m)) == 0
    return ms, float(K4)


def calibrate_shared_k4(
    lib: ctypes.CDLL, T: int, target_N4: float, k0: float, delta: float, K4_init: float,
    eps_coeff: float, seeds: List[int], dev_mode: bool,
) -> float:
    """Calibrate ONE shared canonical K4 at lam_r1=0.0 from a neutral 50/50 Warm+Cold ensemble
    so Part 1 Warm vs. Cold & H-REMD vs. Local share the 100% IDENTICAL physical Hamiltonian (P1.3)."""
    eps_vol = eps_coeff / target_N4
    ms_w, k4_w = parallel_grow_and_center(lib, T, k0, delta, target_N4, seeds[: len(seeds) // 2], eps_vol, K4_init, False, dev_mode, do_center=True)
    ms_c, k4_c = parallel_grow_and_center(lib, T, k0, delta, target_N4, seeds[len(seeds) // 2 :], eps_vol, K4_init, True, dev_mode, do_center=True)
    for m in ms_w + ms_c:
        lib.cdt_destroy(m)
    return float(0.5 * (k4_w + k4_c))


def run_static_hremd_ensemble(
    lib: ctypes.CDLL, T: int, target_N4: float, k0: float, delta: float, K4_init: float,
    cold: bool, lams: List[float], eps_coeff: float, enable_swaps: bool,
    n_blks: int, cyc_per_blk: int, spc: int,
    seeds: List[int], swap_seed: int, dev_mode: bool, export_dH: bool = True,
    K4_fixed: Optional[float] = None,
) -> Dict[str, Any]:
    """Run one fixed-budget M-replica pthread-parallel H-REMD (or matched-budget parallel local)
    ensemble with exact 3-state full-return RT accounting and strictly unbiased slot-0 measurement."""
    t0 = time.time()
    M = len(lams)
    assert lams[0] == 0.0 and len(seeds) == M
    eps_vol = eps_coeff / target_N4
    min_N4, max_N4 = 20 * T, 190000
    st_buf = np.zeros(18, dtype=np.float64)
    sv3_buf = np.zeros(T, dtype=np.int32)
    st_p = st_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    sv3_p = sv3_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int))

    # Grow ALL M replicas in parallel; lock K4 identically to K4_fixed when provided (Part 1 P1.3 fix)
    if K4_fixed is not None:
        ms, K4_sh = parallel_grow_and_center(lib, T, k0, delta, target_N4, seeds, eps_vol, float(K4_fixed), cold, dev_mode, do_center=False)
        K4_sh = float(K4_fixed)
    else:
        ms, K4_sh = parallel_grow_and_center(lib, T, k0, delta, target_N4, seeds, eps_vol, K4_init, cold, dev_mode, do_center=True)
    for mi in range(M):
        lib.cdt_set_params(ms[mi], k0, K4_sh, delta, eps_vol, target_N4, 0, 0.0, min_N4, max_N4)
        lib.cdt_set_lam_r1(ms[mi], lams[mi] if enable_swaps else 0.0)

    ptr_arr = (ctypes.c_void_p * M)(*ms)
    lam_eff = lams if enable_swaps else [0.0] * M
    lam_arr = (ctypes.c_double * M)(*lam_eff)
    swap_rng = (ctypes.c_uint64 * 2)(
        ((swap_seed * 6364136223846793005 + 1442695040888963407) & 0xFFFFFFFFFFFFFFFF) | 1,
        ((swap_seed * 2862933555777941757 + 3037000493) & 0xFFFFFFFFFFFFFFFF) | 1,
    )
    wid = (ctypes.c_int * M)(*range(M))
    wstate = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
    satt = (ctypes.c_int64 * max(1, M - 1))(*([0] * max(1, M - 1)))
    sacc = (ctypes.c_int64 * max(1, M - 1))(*([0] * max(1, M - 1)))

    # Warm-up 10% blocks; only re-center K4 when K4_fixed is None (Part 1 keeps K4 100% identical across starts!)
    pre_blks = max(4, n_blks // 8)
    pre_n4s = []
    for _ in range(pre_blks):
        lib.cdt_hremd_run_block(ptr_arr, lam_arr, M, cyc_per_blk, spc, int(enable_swaps), swap_rng, wid, wstate, satt, sacc)
        lib.cdt_get_stats(ptr_arr[0], st_p, sv3_p, None, None)
        pre_n4s.append(float(st_buf[6]))
    if K4_fixed is None:
        mu_pre = 2.0 * eps_vol * (float(np.mean(pre_n4s[-max(2, pre_blks // 2):])) - target_N4)
        if abs(mu_pre) > 0.004:
            K4_sh += max(-0.08, min(0.08, 0.60 * mu_pre))
            for mi in range(M):
                lib.cdt_set_params(ptr_arr[mi], k0, K4_sh, delta, eps_vol, target_N4, 0, 0.0, min_N4, max_N4)

    # Reset swap counters & full-return FSM at production entry (P1.1 fix: wstate[0]=1, others=0!)
    for i in range(M - 1):
        satt[i] = 0
        sacc[i] = 0
    for i in range(M):
        wid[i] = i
        wstate[i] = 1 if i == 0 else 0

    rt_tot = 0
    all_profs: List[np.ndarray] = []
    all_r1, all_r32, all_omax, all_n0n4, all_prt, all_vmax, all_n4, all_n41, all_n32, all_n0 = [], [], [], [], [], [], [], [], [], []
    all_chains_r1_tail: List[float] = []
    cut = n_blks // 2

    for bi in range(n_blks):
        rt_tot += int(lib.cdt_hremd_run_block(ptr_arr, lam_arr, M, cyc_per_blk, spc, int(enable_swaps), swap_rng, wid, wstate, satt, sacc))
        lib.cdt_get_stats(ptr_arr[0], st_p, sv3_p, None, None)
        r1_0 = float(lib.cdt_get_r1_exact(ptr_arr[0])) / max(float(st_buf[4]) / 2.0, 1.0)
        all_profs.append(sv3_buf.copy())
        all_r1.append(r1_0)
        all_r32.append(float(st_buf[5]) / max(float(st_buf[4]), 1.0))
        all_omax.append(float(st_buf[12]))
        all_n0n4.append(float(st_buf[0]) / max(float(st_buf[6]), 1.0))
        all_prt.append(_compute_pr_t(sv3_buf))
        all_vmax.append(float(st_buf[9]))
        all_n4.append(float(st_buf[6]))
        all_n41.append(float(st_buf[4]))
        all_n32.append(float(st_buf[5]))
        all_n0.append(float(st_buf[0]))
        if not enable_swaps and bi >= cut:
            r1_ms = []
            for mi in range(M):
                lib.cdt_get_stats(ptr_arr[mi], st_p, sv3_p, None, None)
                r1_ms.append(float(lib.cdt_get_r1_exact(ptr_arr[mi])) / max(float(st_buf[4]) / 2.0, 1.0))
            all_chains_r1_tail.append(float(np.mean(r1_ms)))

    # Measured relaxation diagnostic on fixed production window (zero early stopping, zero automatic credit!)
    profs_prod = all_profs[cut:]
    r1_prod = all_r1[cut:]
    r32_prod = all_r32[cut:]
    n4_prod = all_n4[cut:]
    n41_prod = all_n41[cut:]
    n32_prod = all_n32[cut:]
    n0_prod = all_n0[cut:]
    omax_prod = all_omax[cut:]
    n0n4_prod = all_n0n4[cut:]
    prt_prod = all_prt[cut:]
    vmax_prod = all_vmax[cut:]
    h_p = max(1, len(r1_prod) // 2)
    dr1_prod = abs(float(np.mean(r1_prod[h_p:])) - float(np.mean(r1_prod[:h_p])))
    dr32_prod = abs(float(np.mean(r32_prod[h_p:])) - float(np.mean(r32_prod[:h_p])))
    rt_req = 1 if dev_mode else 3
    relaxed_ok = bool((rt_tot >= rt_req if enable_swaps else True) and dr1_prod < 0.055 and dr32_prod < 0.015)

    # Export dual on unbiased slot 0 for geodesic dH
    dH_geo = float("nan")
    lib.cdt_get_stats(ptr_arr[0], st_p, sv3_p, None, None)
    if export_dH:
        N4_fin = int(st_buf[6])
        nbr5 = np.zeros((N4_fin, 5), dtype=np.int32)
        v5 = np.zeros((N4_fin, 5), dtype=np.int32)
        t_simp = np.zeros(N4_fin, dtype=np.int32)
        stype = np.zeros(N4_fin, dtype=np.int32)
        lib.cdt_export_dual(
            ptr_arr[0], nbr5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            v5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            t_simp.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            stype.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        )
        dH_geo = float(m078.compute_dH_geo(lib, nbr5, t_simp, sv3_buf, seed=seeds[0] + 31))

    slot_r1_end, slot_n4_end = [], []
    all_mod50 = True
    max_sync_err = 0.0
    for mi in range(M):
        all_mod50 = all_mod50 and (int(lib.cdt_verify_mod50(ptr_arr[mi])) == 0)
        max_sync_err = max(max_sync_err, float(lib.cdt_r1_sync_err(ptr_arr[mi])))
        lib.cdt_get_stats(ptr_arr[mi], st_p, sv3_p, None, None)
        slot_r1_end.append(round(float(lib.cdt_get_r1_exact(ptr_arr[mi])) / max(float(st_buf[4]) / 2.0, 1.0), 4))
        slot_n4_end.append(int(st_buf[6]))
        lib.cdt_destroy(ptr_arr[mi])
    assert all_mod50, "mod50 check failed!"

    al = m078.com_align_profiles(np.array(profs_prod, dtype=np.int32))
    n4_m = float(np.mean(n4_prod))
    n41_m = float(np.mean(n41_prod))
    c3 = m078.fit_cos3_profile(np.mean(al, axis=0), n4_m)
    ms = m078.analyze_minisuperspace_zero_mode_free(al, n4_m, n41_m, c3["w"], [len(al)], True)
    phase = m078.classify_cdt_phase(c3["R2"], float(np.mean(omax_prod)), float(np.mean(r32_prod)), float(np.mean(n0n4_prod)), float(np.mean(vmax_prod)))
    acc_rates = [round(float(sacc[i]) / max(float(satt[i]), 1.0), 3) for i in range(M - 1)] if enable_swaps else []
    q = max(1, len(all_r1) // 4)
    r1_quartiles = [round(float(np.mean(all_r1[i * q : (i + 1) * q])), 4) for i in range(4)]
    return {
        "T": T, "kappa0": k0, "delta": delta, "target_N4": target_N4, "K4_crit": K4_sh,
        "K4_shared_fixed": (K4_fixed is not None),
        "sampling_regime": "fixed_hamiltonian_hremd" if enable_swaps else "fixed_hamiltonian_local",
        "mu_vol": float(2.0 * eps_vol * (n4_m - target_N4)),
        "cold": cold, "eps_coeff": eps_coeff, "enable_swaps": enable_swaps, "M": M,
        "blks_run": n_blks, "prod_samples": len(profs_prod),
        "total_moves_after_growth": int(M * (pre_blks + n_blks) * cyc_per_blk * spc),
        "relaxed_ok": bool(relaxed_ok), "round_trips": int(rt_tot),
        "swap_acc_rates": acc_rates, "min_swap_acc": float(min(acc_rates)) if acc_rates else 0.0,
        "slot_r1_end": slot_r1_end, "slot_n4_end": slot_n4_end, "max_r1_sync_err_end": max_sync_err,
        "mod50_ok": all_mod50,
        "profs": [p.tolist() for p in profs_prod], "omax_s": omax_prod, "r32_s": r32_prod, "n0n4_s": n0n4_prod,
        "prt_s": prt_prod, "vmax_s": vmax_prod, "r1_s": r1_prod,
        "n4_s": n4_prod, "n41_s": n41_prod, "n32_s": n32_prod, "n0_s": n0_prod,
        "N4_mean": n4_m, "r32_mean": float(np.mean(r32_prod)), "Omax_mean": float(np.mean(omax_prod)),
        "PR_t_mean": float(np.mean(prt_prod)),
        "R1_prod_mean": float(np.mean(r1_prod)),
        "R1_prod_split_diff": dr1_prod, "r32_prod_split_diff": dr32_prod,
        "r32_lag1_autocorr": float(m117._lag1_autocorr(np.array(r32_prod, dtype=np.float64))),
        "R1_quartiles": r1_quartiles,
        "all_chains_R1_mean": float(np.mean(all_chains_r1_tail)) if all_chains_r1_tail else float(np.mean(r1_prod)),
        "cos3_fit": c3, "stalk_over_A": float(c3["v_stalk"] / max(c3["A"], 1.0)),
        "phase": phase, "dH_geo": dH_geo,
        "a_lPl_2d": float(ms["method_A"]["a_lPl_2d"]),
        "a_lPl_2d_se": float(ms["method_A"]["a_lPl_2d_se"]),
        "a_lPl_2d_debiased": float(ms["method_A"]["a_lPl_2d_debiased"]),
        "elapsed_s": round(time.time() - t0, 2),
    }


def run_living_3arm_hremd_ensemble(
    lib: ctypes.CDLL, arm: str, T: int, target_N4: float, init_cfg: Dict[str, Any],
    lams: List[float], ad_ep: int, ad_cyc: int, prod_ep: int, prod_cyc: int, spc: int,
    seeds: List[int], swap_seed: int, dev_mode: bool,
) -> Dict[str, Any]:
    """Run one 3-Arm causal ensemble with 100% IDENTICAL fixed H-REMD budget across all 3 arms:
      - arm == 'living_coupled': dK/dt != 0 with live c(G) = exp(-Var(eps/q)/2) on unbiased slot 0
      - arm == 'uncoupled_c1'  : dK/dt != 0 with frozen c_sl = c_tl = 1.0 (zero geometric feedback)
      - arm == 'frozen_null'   : dK/dt = 0 (couplings permanently locked at extreme Phase B / A)
    Fixes P1.1 (3-state full-return RT), P1.2 (identical fixed budget & measured stationarity for all arms),
    P1.3 (epoch geometry recorded BEFORE next coupling update + explicit adaptive sampling regime & K4 span),
    and P2.2/P2.5 (real PR_t & complete raw geometry arrays retained)."""
    assert arm in ("living_coupled", "uncoupled_c1", "frozen_null")
    t0 = time.time()
    M = len(lams)
    eps_vol = CANON_EPS_COEFF / target_N4
    min_N4, max_N4 = 20 * T, 190000
    st_buf = np.zeros(18, dtype=np.float64)
    sv3_buf = np.zeros(T, dtype=np.int32)
    cen_buf = np.zeros(26, dtype=np.float64)
    st_p = st_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    sv3_p = sv3_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
    cen_p = cen_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))

    k0_init, d_init = float(init_cfg["kappa0"]), float(init_cfg["delta"])
    K4_init = float(init_cfg["K4_init"])
    cold = bool(init_cfg["cold"])

    ms, K4_cur = parallel_grow_and_center(lib, T, k0_init, d_init, target_N4, seeds, eps_vol, K4_init, cold, dev_mode, do_center=True)
    for mi in range(M):
        lib.cdt_set_params(ms[mi], k0_init, K4_cur, d_init, eps_vol, target_N4, 0, 0.0, min_N4, max_N4)
        lib.cdt_set_lam_r1(ms[mi], lams[mi])

    ptr_arr = (ctypes.c_void_p * M)(*ms)
    lam_arr = (ctypes.c_double * M)(*lams)
    swap_rng = (ctypes.c_uint64 * 2)(
        ((swap_seed * 6364136223846793005 + 1442695040888963407) & 0xFFFFFFFFFFFFFFFF) | 1,
        ((swap_seed * 2862933555777941757 + 3037000493) & 0xFFFFFFFFFFFFFFFF) | 1,
    )
    wid = (ctypes.c_int * M)(*range(M))
    wstate = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
    satt = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1)))
    sacc = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1)))

    K_SL, K_TL = m078.cdt_to_couplings(k0_init, d_init)
    k0_cur, d_cur = k0_init, d_init
    hit_clamp = False

    lib.cdt_get_stats(ptr_arr[0], st_p, sv3_p, None, None)
    lib.cdt_get_living_census(ptr_arr[0], cen_p)
    init_diag = {
        "r32_init": float(st_buf[5] / max(st_buf[4], 1.0)),
        "Omax_init": float(st_buf[12]),
        "R1_init": float(lib.cdt_get_r1_exact(ptr_arr[0])) / max(float(st_buf[4]) / 2.0, 1.0),
        "c_sl_init": float(cen_buf[20]),
        "c_tl_init": float(cen_buf[23]),
    }

    k0_trace, d_trace, csl_trace, ctl_trace = [k0_cur], [d_cur], [init_diag["c_sl_init"]], [init_diag["c_tl_init"]]

    def _apply_living_epoch_step(eta_val: float, k4_gain: float) -> None:
        nonlocal K_SL, K_TL, k0_cur, d_cur, K4_cur, hit_clamp
        lib.cdt_get_stats(ptr_arr[0], st_p, sv3_p, None, None)
        lib.cdt_get_living_census(ptr_arr[0], cen_p)
        m_n4 = float(st_buf[6])
        mu_cur = 2.0 * eps_vol * (m_n4 - target_N4)
        K4_cur += max(-0.14, min(0.14, k4_gain * mu_cur))
        c_sl_live, c_tl_live = float(cen_buf[20]), float(cen_buf[23])
        csl_trace.append(c_sl_live)
        ctl_trace.append(c_tl_live)
        if arm != "frozen_null":
            c_sl_use = c_sl_live if arm == "living_coupled" else 1.0
            c_tl_use = c_tl_live if arm == "living_coupled" else 1.0
            K_SL_new = m078.clr_ode_substep(K_SL, 5.0, c_sl_use, eta_step=eta_val, n_sub=16, K_min=0.02)
            K_TL_new = m078.clr_ode_substep(K_TL, 7.0, c_tl_use, eta_step=eta_val, n_sub=16, K_min=0.02)
            k0_raw, d_raw = m078.couplings_to_cdt(K_SL_new, K_TL_new)
            if k0_raw < -4.0 or k0_raw > 9.0 or d_raw < -1.5 or d_raw > 2.5:
                hit_clamp = True
            k0_new = max(-4.0, min(9.0, k0_raw))
            d_new = max(-1.5, min(2.5, d_raw))
            dk0_s, dd_s = k0_new - k0_cur, d_new - d_cur
            n4_now = max(m_n4, 1.0)
            dK4_comp = ((dk0_s + 6.0 * dd_s) * float(st_buf[0]) - dd_s * float(st_buf[4])) / n4_now
            K4_cur += max(-0.18, min(0.18, dK4_comp))
            K_SL, K_TL = K_SL_new, K_TL_new
            k0_cur, d_cur = k0_new, d_new
        k0_trace.append(k0_cur)
        d_trace.append(d_cur)
        for mi in range(M):
            lib.cdt_set_params(ptr_arr[mi], k0_cur, K4_cur, d_cur, eps_vol, target_N4, 0, 0.0, min_N4, max_N4)

    # Phase 1: Adiabatic coupled Living + H-REMD adaptation (identical length across all 3 arms!)
    for _ in range(ad_ep):
        lib.cdt_hremd_run_block(ptr_arr, lam_arr, M, ad_cyc, spc, 1, swap_rng, wid, wstate, satt, sacc)
        _apply_living_epoch_step(eta_val=1.75, k4_gain=0.55)

    # Reset swap counters & 3-state full-return FSM at Phase 2 entry (P1.1 fix!)
    for i in range(M - 1):
        satt[i] = 0
        sacc[i] = 0
    for i in range(M):
        wid[i] = i
        wstate[i] = 1 if i == 0 else 0

    # Phase 2: Fixed-Budget Observation Window (100% identical across Living, c=1, and Frozen!)
    # Record each epoch's geometry paired with the EXACT (k0, D, K4) that generated it BEFORE updating (P1.3 fix!).
    rt_prod = 0
    prod_profs: List[np.ndarray] = []
    prod_k0, prod_d, prod_KSL, prod_KTL, prod_K4, prod_csl, prod_ctl = [], [], [], [], [], [], []
    prod_r1, prod_r32, prod_omax, prod_n0n4, prod_prt, prod_vmax, prod_n4, prod_n41, prod_n32, prod_n0 = [], [], [], [], [], [], [], [], [], []

    for _ in range(prod_ep):
        rt_prod += int(lib.cdt_hremd_run_block(ptr_arr, lam_arr, M, prod_cyc, spc, 1, swap_rng, wid, wstate, satt, sacc))
        lib.cdt_get_stats(ptr_arr[0], st_p, sv3_p, None, None)
        lib.cdt_get_living_census(ptr_arr[0], cen_p)
        prod_profs.append(sv3_buf.copy())
        prod_k0.append(k0_cur)
        prod_d.append(d_cur)
        prod_KSL.append(K_SL)
        prod_KTL.append(K_TL)
        prod_K4.append(K4_cur)
        prod_csl.append(float(cen_buf[20]))
        prod_ctl.append(float(cen_buf[23]))
        prod_r1.append(float(lib.cdt_get_r1_exact(ptr_arr[0])) / max(float(st_buf[4]) / 2.0, 1.0))
        prod_r32.append(float(st_buf[5]) / max(float(st_buf[4]), 1.0))
        prod_omax.append(float(st_buf[12]))
        prod_n0n4.append(float(st_buf[0]) / max(float(st_buf[6]), 1.0))
        prod_prt.append(_compute_pr_t(sv3_buf))
        prod_vmax.append(float(st_buf[9]))
        prod_n4.append(float(st_buf[6]))
        prod_n41.append(float(st_buf[4]))
        prod_n32.append(float(st_buf[5]))
        prod_n0.append(float(st_buf[0]))
        _apply_living_epoch_step(eta_val=1.15, k4_gain=0.35)

    cut = prod_ep // 3
    r1_w = np.array(prod_r1[cut:], dtype=np.float64)
    r32_w = np.array(prod_r32[cut:], dtype=np.float64)
    h_w = max(1, len(r1_w) // 2)
    dr1_tail = abs(float(np.mean(r1_w[h_w:])) - float(np.mean(r1_w[:h_w])))
    dr32_tail = abs(float(np.mean(r32_w[h_w:])) - float(np.mean(r32_w[:h_w])))
    rt_req = 1 if dev_mode else 3
    # Identical measured stationarity criterion for ALL arms (NO automatic credit for Frozen! P1.2 fix!)
    relaxed_ok = bool(rt_prod >= rt_req and dr1_tail < 0.06 and dr32_tail < 0.015)

    # Export dual on unbiased slot 0 for geodesic dH
    lib.cdt_get_stats(ptr_arr[0], st_p, sv3_p, None, None)
    N4_fin = int(st_buf[6])
    nbr5 = np.zeros((N4_fin, 5), dtype=np.int32)
    v5 = np.zeros((N4_fin, 5), dtype=np.int32)
    t_simp = np.zeros(N4_fin, dtype=np.int32)
    stype = np.zeros(N4_fin, dtype=np.int32)
    lib.cdt_export_dual(
        ptr_arr[0], nbr5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        v5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        t_simp.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        stype.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
    )
    dH_geo = float(m078.compute_dH_geo(lib, nbr5, t_simp, sv3_buf, seed=seeds[0] + 47))

    all_mod50 = True
    max_sync_err = 0.0
    for mi in range(M):
        all_mod50 = all_mod50 and (int(lib.cdt_verify_mod50(ptr_arr[mi])) == 0)
        max_sync_err = max(max_sync_err, float(lib.cdt_r1_sync_err(ptr_arr[mi])))
        lib.cdt_destroy(ptr_arr[mi])
    assert all_mod50, "mod50 check failed in 3-arm run!"

    profs_tail = prod_profs[cut:]
    al = m078.com_align_profiles(np.array(profs_tail, dtype=np.int32))
    n4_m = float(np.mean(prod_n4[cut:]))
    n41_m = float(np.mean(prod_n41[cut:]))
    c3 = m078.fit_cos3_profile(np.mean(al, axis=0), n4_m)
    ms = m078.analyze_minisuperspace_zero_mode_free(al, n4_m, n41_m, c3["w"], [len(al)], True)
    r32_m = float(np.mean(prod_r32[cut:]))
    omax_m = float(np.mean(prod_omax[cut:]))
    phase = m078.classify_cdt_phase(c3["R2"], omax_m, r32_m, float(np.mean(prod_n0n4[cut:])), float(np.mean(prod_vmax[cut:])))
    acc_rates = [round(float(sacc[i]) / max(float(satt[i]), 1.0), 3) for i in range(M - 1)]
    k4_tail = prod_K4[cut:]
    sampling_regime = "adaptive_k4_frozen_couplings" if arm == "frozen_null" else "adaptive_nonstationary_living_trajectory"

    return {
        "arm": arm, "init_id": init_cfg["init_id"], "T": T, "target_N4": target_N4, "M": M,
        "sampling_regime": sampling_regime,
        "kappa0_init": k0_init, "delta_init": d_init, "init_diagnostics": init_diag,
        "kappa0_tail_mean": float(np.mean(prod_k0[cut:])), "kappa0_tail_sd": float(np.std(prod_k0[cut:])),
        "delta_tail_mean": float(np.mean(prod_d[cut:])), "delta_tail_sd": float(np.std(prod_d[cut:])),
        "kappa0_final": float(k0_cur), "delta_final": float(d_cur),
        "K_SL_tail_mean": float(np.mean(prod_KSL[cut:])), "K_TL_tail_mean": float(np.mean(prod_KTL[cut:])),
        "c_sl_tail_mean": float(np.mean(prod_csl[cut:])), "c_tl_tail_mean": float(np.mean(prod_ctl[cut:])),
        "K4_crit": float(np.mean(k4_tail)), "K4_prod_min": float(min(prod_K4)), "K4_prod_max": float(max(prod_K4)),
        "K4_tail_span": float(max(k4_tail) - min(k4_tail)),
        "mu_vol": float(2.0 * eps_vol * (n4_m - target_N4)),
        "ad_epochs_run": ad_ep, "prod_epochs_run": prod_ep, "prod_samples": len(profs_tail),
        "total_moves_after_growth": int(M * (ad_ep * ad_cyc + prod_ep * prod_cyc) * spc),
        "relaxed_ok": bool(relaxed_ok), "round_trips": int(rt_prod),
        "R1_tail_split_diff": dr1_tail, "r32_tail_split_diff": dr32_tail,
        "swap_acc_rates": acc_rates, "min_swap_acc": float(min(acc_rates)) if acc_rates else 0.0,
        "max_r1_sync_err_end": max_sync_err,
        "N4_mean": n4_m, "r32_mean": r32_m, "Omax_mean": omax_m,
        "PR_t_mean": float(np.mean(prod_prt[cut:])), "R1_mean": float(np.mean(prod_r1[cut:])),
        "cos3_fit": c3, "stalk_over_A": float(c3["v_stalk"] / max(c3["A"], 1.0)),
        "phase": phase, "dH_geo": dH_geo,
        "a_lPl_2d": float(ms["method_A"]["a_lPl_2d"]),
        "a_lPl_2d_se": float(ms["method_A"]["a_lPl_2d_se"]),
        "a_lPl_2d_debiased": float(ms["method_A"]["a_lPl_2d_debiased"]),
        "mod50_ok": all_mod50, "hit_clamp": bool(hit_clamp),
        "k0_trace_sub": [round(float(x), 4) for x in k0_trace[::max(1, len(k0_trace) // 16)]],
        "delta_trace_sub": [round(float(x), 4) for x in d_trace[::max(1, len(d_trace) // 16)]],
        "c_sl_trace_sub": [round(float(x), 4) for x in csl_trace[::max(1, len(csl_trace) // 16)]],
        # Retain complete tail geometry & series arrays directly for receipt-only reconstruction (P2.5)
        "profs": [p.tolist() for p in profs_tail], "omax_s": prod_omax[cut:], "r32_s": prod_r32[cut:],
        "n0n4_s": prod_n0n4[cut:], "prt_s": prod_prt[cut:], "vmax_s": prod_vmax[cut:],
        "r1_s": prod_r1[cut:], "k4_s": k4_tail,
        "n4_s": prod_n4[cut:], "n41_s": prod_n41[cut:], "n32_s": prod_n32[cut:], "n0_s": prod_n0[cut:],
        "elapsed_s": round(time.time() - t0, 2),
    }


def pool_hremd_replicas(reps: List[Dict[str, Any]], pt_id: str, tier: str, dev_mode: bool = False) -> Dict[str, Any]:
    """Pool independent H-REMD ensembles with strict complete-replica jackknife enforcement
    (Module 117 R2 P1.1 discipline), true ensemble-mean couplings (P2.2), and global relaxation check (P1.3)."""
    reps_for_m078 = []
    for idx, r in enumerate(reps):
        reps_for_m078.append({
            "pt_id": pt_id, "tier": tier, "rep": idx, "T": r["T"],
            "kappa0": r.get("kappa0", r.get("kappa0_tail_mean", 0.0)),
            "delta": r.get("delta", r.get("delta_tail_mean", 0.0)),
            "target_N4": r["target_N4"], "K4_crit": r["K4_crit"], "mu_vol": r["mu_vol"],
            "mod50_ok": r["mod50_ok"], "profs": np.array(r["profs"], dtype=np.int32),
            "omax_s": r["omax_s"], "r32_s": r["r32_s"], "n0n4_s": r["n0n4_s"],
            "prt_s": r["prt_s"], "vmax_s": r["vmax_s"],
            "n4_s": r["n4_s"], "n41_s": r["n41_s"], "n32_s": r["n32_s"], "n0_s": r["n0_s"],
            "dH_geo": r["dH_geo"], "elapsed_s": r["elapsed_s"],
        })
    pooled = m117.pool_and_diagnose_point(reps_for_m078)
    pooled["target_N4"] = float(reps[0]["target_N4"])
    # True ensemble-mean couplings (fixes m078 inheriting replica-0 couplings on Living pools, P2.2!)
    pooled["kappa0"] = float(np.mean([r.get("kappa0", r.get("kappa0_tail_mean", 0.0)) for r in reps]))
    pooled["delta"] = float(np.mean([r.get("delta", r.get("delta_tail_mean", 0.0)) for r in reps]))
    pooled["sampling_regime"] = str(reps[0].get("sampling_regime", "unknown"))
    pooled["round_trips_per_rep"] = [int(r["round_trips"]) for r in reps]
    pooled["min_swap_acc_per_rep"] = [float(r["min_swap_acc"]) for r in reps]
    pooled["relaxed_ok_per_rep"] = [bool(r["relaxed_ok"]) for r in reps]
    pooled["R1_per_rep"] = [float(r.get("R1_prod_mean", r.get("R1_mean", 0.0))) for r in reps]
    pooled["r32_per_rep"] = [float(r["r32_mean"]) for r in reps]
    pooled["start_tags"] = [r.get("init_id", "cold" if r.get("cold") else "warm") for r in reps]
    if len(reps) >= 2:
        g0_idx = [i for i, tag in enumerate(pooled["start_tags"]) if tag in ("warm", "InitA_PhaseA_Warm")]
        g1_idx = [i for i, tag in enumerate(pooled["start_tags"]) if tag in ("cold", "InitB_PhaseB")]
        if g0_idx and g1_idx:
            pooled["two_start_R1_gap"] = float(abs(np.mean([pooled["R1_per_rep"][i] for i in g0_idx]) - np.mean([pooled["R1_per_rep"][i] for i in g1_idx])))
            pooled["two_start_r32_gap"] = float(abs(np.mean([pooled["r32_per_rep"][i] for i in g0_idx]) - np.mean([pooled["r32_per_rep"][i] for i in g1_idx])))
    rt_req = 1 if dev_mode else 3
    r1_gap = float(pooled.get("two_start_R1_gap", float("nan")))
    pooled["local_r32_equilibration_ok"] = bool(pooled.get("equilibration_ok", False))
    pooled["global_relaxation_ok"] = bool(
        all(pooled["relaxed_ok_per_rep"])
        and min(pooled["round_trips_per_rep"]) >= rt_req
        and math.isfinite(r1_gap) and r1_gap < 0.14
        and pooled["local_r32_equilibration_ok"]
    )
    # Retain raw replica geometry profiles for receipt-only reconstruction (P2.5)
    pooled["replica_raw_profs"] = [r["profs"] for r in reps]
    return pooled


def keep_receipt_record(r: Dict[str, Any]) -> Dict[str, Any]:
    """Keep full receipt record (including raw geometry & series arrays for standalone auditability, P2.5)."""
    return dict(r)


def adjudicate(data: Dict[str, Any]) -> Dict[str, Any]:
    tiers_cfg = data["tiers_config"]
    tier_names = [t["tier"] for t in tiers_cfg]
    top_tier = tier_names[-1]
    base_N4 = float(tiers_cfg[0]["N4"])
    dev_mode = (data["mode"] == "dev")

    p1 = data["part1_hysteresis_8k"]
    p2 = data["part2_living_3arm"]
    p3 = data["part3_relaxed_fss"]

    # 1. Part 1 Hysteresis Closure Summary
    p1_summary: Dict[str, Any] = {}
    p1_hremd_rt_ok = True
    p1_hremd_swap_ok = True
    p1_hremd_hyst_ok = True
    p1_s0_warm_cds = False
    all_mod50 = True
    max_rel_n4_err = 0.0
    all_3arm_budgets_equal = True
    all_p1_k4_shared = True

    for key, rec in p1["runs"].items():
        all_mod50 = all_mod50 and bool(rec["mod50_ok"])
        all_p1_k4_shared = all_p1_k4_shared and bool(rec.get("K4_shared_fixed", False))
        if rec["eps_coeff"] >= 0.50:
            max_rel_n4_err = max(max_rel_n4_err, abs(rec["N4_mean"] - rec["target_N4"]) / rec["target_N4"])

    for pt_lbl in ("S0", "LIV"):
        hw, hc = p1["runs"][f"{pt_lbl}_HREMD_WARM"], p1["runs"][f"{pt_lbl}_HREMD_COLD"]
        lw, lc = p1["runs"][f"{pt_lbl}_LOCAL_WARM"], p1["runs"][f"{pt_lbl}_LOCAL_COLD"]
        dR1_h = abs(hw["R1_prod_mean"] - hc["R1_prod_mean"])
        dr32_h = abs(hw["r32_mean"] - hc["r32_mean"])
        dR1_l = abs(lw["R1_prod_mean"] - lc["R1_prod_mean"])
        dR1_l_8m = abs(lw["all_chains_R1_mean"] - lc["all_chains_R1_mean"])
        rt_min = min(hw["round_trips"], hc["round_trips"])
        acc_min = min(hw["min_swap_acc"], hc["min_swap_acc"])
        p1_summary[pt_lbl] = {
            "hremd_warm_R1": hw["R1_prod_mean"], "hremd_cold_R1": hc["R1_prod_mean"],
            "hremd_warm_R2": hw["cos3_fit"]["R2"], "hremd_cold_R2": hc["cos3_fit"]["R2"],
            "hremd_warm_vs": hw["cos3_fit"]["v_stalk"], "hremd_cold_vs": hc["cos3_fit"]["v_stalk"],
            "hremd_abs_R1_gap": dR1_h, "hremd_abs_r32_gap": dr32_h,
            "hremd_min_RT": rt_min, "hremd_min_swap_acc": acc_min,
            "local_warm_R1": lw["R1_prod_mean"], "local_cold_R1": lc["R1_prod_mean"],
            "local_8chain_warm_R1": lw["all_chains_R1_mean"], "local_8chain_cold_R1": lc["all_chains_R1_mean"],
            "local_abs_R1_gap": dR1_l, "local_8chain_abs_R1_gap": dR1_l_8m,
        }
        if rt_min < (1 if dev_mode else 3):
            p1_hremd_rt_ok = False
        if acc_min < 0.15:
            p1_hremd_swap_ok = False
        if dR1_h >= (0.20 if dev_mode else 0.14) or dr32_h >= 0.04:
            p1_hremd_hyst_ok = False
        if pt_lbl == "S0":
            p1_s0_warm_cds = bool(hw["cos3_fit"]["R2"] >= 0.85 and hw["R1_prod_mean"] >= 0.35)

    sw, sc = p1["runs"]["S0_SOFT_WARM"], p1["runs"]["S0_SOFT_COLD"]
    p1_summary["S0_OVER_SOFT_CONTROL"] = {
        "soft_warm_R1": sw["R1_prod_mean"], "soft_cold_R1": sc["R1_prod_mean"],
        "soft_8chain_warm_R1": sw["all_chains_R1_mean"], "soft_8chain_cold_R1": sc["all_chains_R1_mean"],
        "soft_warm_R2": sw["cos3_fit"]["R2"], "soft_cold_R2": sc["cos3_fit"]["R2"],
        "soft_abs_R1_gap": abs(sw["R1_prod_mean"] - sc["R1_prod_mean"]),
        "soft_8chain_abs_R1_gap": abs(sw["all_chains_R1_mean"] - sc["all_chains_R1_mean"]),
    }

    # 2. Part 2 3-Arm Causal Living Summary across all tiers
    d_init_BA = math.hypot(EXTREME_INITS[1]["kappa0"] - EXTREME_INITS[0]["kappa0"],
                           EXTREME_INITS[1]["delta"] - EXTREME_INITS[0]["delta"])
    p2_tiers: Dict[str, Any] = {}
    all_noclamp = True
    max_frozen_dev = 0.0
    liv_all_converged_couplings = True
    liv_all_converged_geom = True
    liv_all_sep_from_c1 = True
    liv_all_bessel_ordered = True
    liv_all_pooled_cds = True
    frozen_all_trapped = True

    for tn in tier_names:
        l_runs = p2["living_by_tier"][tn]
        c1_runs = p2["uncoupled_c1_by_tier"][tn]
        f_runs = p2["frozen_by_tier"][tn]
        for r in l_runs + c1_runs + f_runs:
            all_mod50 = all_mod50 and bool(r["mod50_ok"])
            all_noclamp = all_noclamp and (not bool(r["hit_clamp"]))
            max_rel_n4_err = max(max_rel_n4_err, abs(r["N4_mean"] - r["target_N4"]) / r["target_N4"])
        # Verify 100% identical move & sample budgets across Living, Uncoupled c=1, and Frozen (P1.2!)
        move_set = {int(r["total_moves_after_growth"]) for r in l_runs + c1_runs + f_runs}
        samp_set = {int(r["prod_samples"]) for r in l_runs + c1_runs + f_runs}
        if len(move_set) != 1 or len(samp_set) != 1:
            all_3arm_budgets_equal = False
        for r in f_runs:
            max_frozen_dev = max(
                max_frozen_dev,
                abs(r["kappa0_final"] - r["kappa0_init"]),
                abs(r["delta_final"] - r["delta_init"]),
            )

        lB = [r for r in l_runs if r["init_id"] == "InitB_PhaseB"]
        lA = [r for r in l_runs if r["init_id"] == "InitA_PhaseA_Warm"]
        cB = [r for r in c1_runs if r["init_id"] == "InitB_PhaseB"]
        cA = [r for r in c1_runs if r["init_id"] == "InitA_PhaseA_Warm"]
        fB = [r for r in f_runs if r["init_id"] == "InitB_PhaseB"]
        fA = [r for r in f_runs if r["init_id"] == "InitA_PhaseA_Warm"]

        k0_lB, d_lB = float(np.mean([r["kappa0_tail_mean"] for r in lB])), float(np.mean([r["delta_tail_mean"] for r in lB]))
        k0_lA, d_lA = float(np.mean([r["kappa0_tail_mean"] for r in lA])), float(np.mean([r["delta_tail_mean"] for r in lA]))
        k0_liv, d_liv = float(np.mean([r["kappa0_tail_mean"] for r in l_runs])), float(np.mean([r["delta_tail_mean"] for r in l_runs]))
        k0_c1, d_c1 = float(np.mean([r["kappa0_tail_mean"] for r in c1_runs])), float(np.mean([r["delta_tail_mean"] for r in c1_runs]))

        KSL_liv, KTL_liv = float(np.mean([r["K_SL_tail_mean"] for r in l_runs])), float(np.mean([r["K_TL_tail_mean"] for r in l_runs]))
        KSL_c1, KTL_c1 = float(np.mean([r["K_SL_tail_mean"] for r in c1_runs])), float(np.mean([r["K_TL_tail_mean"] for r in c1_runs]))
        csl_liv, ctl_liv = float(np.mean([r["c_sl_tail_mean"] for r in l_runs])), float(np.mean([r["c_tl_tail_mean"] for r in l_runs]))

        d_liv_BA = math.hypot(k0_lA - k0_lB, d_lA - d_lB)
        d_c1_BA = math.hypot(cA[0]["kappa0_tail_mean"] - cB[0]["kappa0_tail_mean"], cA[0]["delta_tail_mean"] - cB[0]["delta_tail_mean"])
        d_frz_BA = math.hypot(fA[0]["kappa0_final"] - fB[0]["kappa0_final"], fA[0]["delta_final"] - fB[0]["delta_final"])
        d_liv_vs_c1 = math.hypot(k0_liv - k0_c1, d_liv - d_c1)

        r32_lB, r32_lA = float(np.mean([r["r32_mean"] for r in lB])), float(np.mean([r["r32_mean"] for r in lA]))
        R1_lB, R1_lA = float(np.mean([r["R1_mean"] for r in lB])), float(np.mean([r["R1_mean"] for r in lA]))
        r32_c1 = float(np.mean([r["r32_mean"] for r in c1_runs]))
        r32_liv = float(np.mean([r["r32_mean"] for r in l_runs]))
        r32_fB, omax_fB, r32_fA = float(fB[0]["r32_mean"]), float(fB[0]["Omax_mean"]), float(fA[0]["r32_mean"])

        pooled_liv = p3["living_pooled_by_tier"][tn]
        if d_liv_BA >= 0.08:
            liv_all_converged_couplings = False
        if abs(r32_lB - r32_lA) >= 0.045:
            liv_all_converged_geom = False
        if d_liv_vs_c1 <= 0.12:
            liv_all_sep_from_c1 = False
        if not (KSL_liv < KSL_c1 and KTL_liv < KTL_c1):
            liv_all_bessel_ordered = False
        if not (pooled_liv["phase"] == "PHASE_C_DS" and float(pooled_liv["cos3_fit"]["R2"]) >= 0.85):
            liv_all_pooled_cds = False
        if not (fB[0]["phase"] != "PHASE_C_DS" and omax_fB >= 0.10 and fA[0]["phase"] != "PHASE_C_DS" and r32_fA < 0.25):
            frozen_all_trapped = False

        p2_tiers[tn] = {
            "d_init_BA": d_init_BA,
            "k0_liv_mean": k0_liv, "delta_liv_mean": d_liv,
            "k0_c1_mean": k0_c1, "delta_c1_mean": d_c1,
            "K_SL_liv": KSL_liv, "K_TL_liv": KTL_liv, "K_SL_c1": KSL_c1, "K_TL_c1": KTL_c1,
            "c_sl_liv": csl_liv, "c_tl_liv": ctl_liv,
            "d_liv_BA": d_liv_BA, "d_c1_BA": d_c1_BA, "d_frozen_BA": d_frz_BA,
            "d_liv_vs_c1": d_liv_vs_c1,
            "r32_liv_PhaseB": r32_lB, "r32_liv_PhaseA": r32_lA, "r32_liv_gap": abs(r32_lB - r32_lA),
            "R1_liv_PhaseB": R1_lB, "R1_liv_PhaseA": R1_lA, "R1_liv_gap": abs(R1_lB - R1_lA),
            "r32_liv_mean": r32_liv, "r32_c1_mean": r32_c1, "r32_liv_minus_c1": r32_liv - r32_c1,
            "frozen_PhaseB_r32": r32_fB, "frozen_PhaseB_Omax": omax_fB, "frozen_PhaseA_r32": r32_fA,
            "pooled_living_phase": pooled_liv["phase"], "pooled_living_R2": float(pooled_liv["cos3_fit"]["R2"]),
            "pooled_living_stalk_over_A": float(pooled_liv["stalk_over_A"]),
            "pooled_living_dH_geo": _f(pooled_liv["dH_geo"]),
            "pooled_living_min_RT": min(pooled_liv["round_trips_per_rep"]),
        }

    # 3. Part 3 Relaxed 4D Scaling & FSS Curves (Living Coupled + Static S0 + Static S2)
    def _analyze_series(series_by_tier: Dict[str, Any], label: str) -> Dict[str, Any]:
        nonlocal all_mod50, max_rel_n4_err
        N4s, Ts, trs, a2s, a2_ses, a2d_s, a2d_ses = [], [], [], [], [], [], []
        jk_ok_vec, R2s, ws, As, vss, soAs, dHs, phases, r1_gaps, r32_gaps, min_rts = [], [], [], [], [], [], [], [], [], [], []
        for tn in tier_names:
            rec = series_by_tier[tn]
            all_mod50 = all_mod50 and bool(rec["all_mod50_ok"])
            max_rel_n4_err = max(max_rel_n4_err, abs(rec["N4_mean"] - rec["target_N4"]) / rec["target_N4"])
            N4s.append(float(rec["N4_mean"]))
            Ts.append(int(rec["T"]))
            trs.append(float(rec["T_over_N4_quarter"]))
            mA = rec["minisuperspace"]["method_A"]
            jk = rec["full_replica_jk"]
            n_rep = int(rec["n_replicas"])
            a2_val = _f(mA["a_lPl_2d"])
            a2d_val = _f(mA["a_lPl_2d_debiased"])
            loo_raw = jk.get("loo_a_lPl_2d_vals", [])
            jk_ok = bool((len(loo_raw) == n_rep if n_rep >= 3 else True) and math.isfinite(a2_val))
            loo_deb = jk.get("loo_a_lPl_2d_debiased_vals")
            jk_deb_ok = bool((len(loo_deb) == n_rep if (n_rep >= 3 and loo_deb is not None) else jk_ok) and math.isfinite(a2d_val))
            jk_ok_vec.append(jk_ok)
            a2s.append(a2_val)
            a2_ses.append(_f(jk["a_lPl_2d_se_conservative"]) if jk_ok else float("nan"))
            a2d_s.append(a2d_val)
            a2d_ses.append(_f(jk["a_lPl_2d_debiased_se_conservative"]) if jk_deb_ok else float("nan"))
            R2s.append(_f(rec["cos3_fit"]["R2"]))
            ws.append(_f(rec["cos3_fit"]["w"]))
            As.append(_f(rec["cos3_fit"]["A"]))
            vss.append(_f(rec["cos3_fit"]["v_stalk"]))
            soAs.append(_f(rec["stalk_over_A"]))
            dHs.append(_f(rec["dH_geo"]))
            phases.append(str(rec["phase"]))
            r1_gaps.append(_f(rec.get("two_start_R1_gap")))
            r32_gaps.append(_f(rec.get("two_start_r32_gap")))
            min_rts.append(min(rec["round_trips_per_rep"]))

        fit_raw = m117.fit_fss_curve(N4s, a2s, a2_ses, base_N4)
        fit_deb = m117.fit_fss_curve(N4s, a2d_s, a2d_ses, base_N4)
        logN = np.log(np.array(N4s, dtype=np.float64))
        sl_w = float(np.polyfit(logN, np.log(np.maximum(ws, 1e-6)), 1)[0])
        dH_w = float(1.0 / sl_w) if sl_w > 1e-6 else float("nan")
        gam_A = float(np.polyfit(logN, np.log(np.maximum(As, 1e-6)), 1)[0])
        top = series_by_tier[top_tier]
        vd_top = top["r32_variance_decomposition"]
        max_lag1_top = float(max(_f(d["r32_lag1_autocorr"]) for d in top["replica_diagnostics"]))
        rt_req = 1 if dev_mode else 3
        top_r1_gap = _f(top.get("two_start_R1_gap"))
        global_rel_top = bool(
            all(top.get("relaxed_ok_per_rep", [False]))
            and min(top["round_trips_per_rep"]) >= rt_req
            and math.isfinite(top_r1_gap) and top_r1_gap < 0.14
        )
        cond1 = (top["phase"] == "PHASE_C_DS" and _f(top["cos3_fit"]["R2"]) >= 0.85)
        cond2 = (
            fit_raw.get("ok", False)
            and math.isfinite(_f(fit_raw.get("pow_alpha_FSS")))
            and _f(fit_raw["pow_alpha_FSS"]) > 0.05
            and math.isfinite(_f(fit_raw.get("delta_AIC_pow_minus_const")))
            and _f(fit_raw["delta_AIC_pow_minus_const"]) < -2.0
        )
        cond3 = (fit_raw.get("ok", False) and math.isfinite(_f(fit_raw.get("chi2_pow_per_df"))) and _f(fit_raw["chi2_pow_per_df"]) < 4.0)
        cond4 = (_f(vd_top["between_replica_chi_frac"]) < 0.50)
        cond5 = (_f(vd_top["max_abs_replica_r32_drift"]) < 0.025)
        cond6_global = global_rel_top
        return {
            "label": label, "N4_vec": N4s, "T_vec": Ts, "T_over_N4_quarter_vec": trs,
            "phases": phases, "R2_cos3_vec": R2s, "w_vec": ws, "A_vec": As, "v_stalk_vec": vss,
            "stalk_over_A_vec": soAs, "dH_geo_vec": dHs, "dH_from_width_fit": dH_w, "gamma_A_peak_fit": gam_A,
            "a_lPl_2d_vec": a2s, "a_lPl_2d_se_vec": a2_ses, "jk_complete_vec": jk_ok_vec,
            "a_lPl_2d_debiased_vec": a2d_s, "a_lPl_2d_debiased_se_vec": a2d_ses,
            "two_start_R1_gap_vec": r1_gaps, "two_start_r32_gap_vec": r32_gaps, "min_RT_vec": min_rts,
            "between_replica_chi_frac_top": _f(vd_top["between_replica_chi_frac"]),
            "max_abs_drift_top": _f(vd_top["max_abs_replica_r32_drift"]),
            "max_lag1_autocorr_top": max_lag1_top,
            "global_relaxation_ok_top": global_rel_top,
            "fss_fit_raw": fit_raw, "fss_fit_debiased": fit_deb,
            "strict_5cond_top": {
                "cond1_phase_cds_R2_ge_085": cond1,
                "cond2_alpha_gt_005_and_dAIC_lt_m2": cond2,
                "cond3_chi2_pow_per_df_lt_4": cond3,
                "cond4_between_rep_chi_frac_lt_050": cond4,
                "cond5_max_rep_r32_drift_lt_0025": cond5,
                "cond6_global_relaxation_full_return_and_low_R1_gap": cond6_global,
                "qualifies_2nd_order": bool(cond1 and cond2 and cond3 and cond4 and cond5 and cond6_global),
            },
        }

    fss_liv = _analyze_series(p3["living_pooled_by_tier"], "Living CliffordCLR (dK/dt != 0)")
    fss_s0 = _analyze_series({tn: p3["static_by_tier"][tn]["S0_K22_D60"] for tn in tier_names}, "Deep C_dS (2.20, 0.60)")
    fss_s2 = _analyze_series({tn: p3["static_by_tier"][tn]["S2_P2_372_18"] for tn in tier_names}, "Route-2 (3.72, 0.18)")

    # Honest zero-prejudgment classification requiring explicit GLOBAL relaxation evidence (P1.3 fix!)
    liv_equil_clean = bool(
        liv_all_converged_couplings and liv_all_converged_geom and liv_all_pooled_cds
        and fss_liv["global_relaxation_ok_top"]
        and sum(fss_liv["jk_complete_vec"]) >= 3
        and fss_liv["fss_fit_raw"].get("ok", False)
    )
    if liv_equil_clean and fss_liv["strict_5cond_top"]["qualifies_2nd_order"]:
        liv_scaling_tag = "LIVING_RELAXED_UV_CONTINUUM_CONTRACTION"
    elif liv_equil_clean and fss_liv["between_replica_chi_frac_top"] < 0.50 and fss_liv["max_abs_drift_top"] < 0.025:
        liv_scaling_tag = "LIVING_RELAXED_FINITE_PLANCK_LOCK"
    else:
        liv_scaling_tag = "LIVING_STILL_CROSSOVER_OR_UNRESOLVED"

    static_contracting = [pid for pid, rec in [("S0_K22_D60", fss_s0), ("S2_P2_372_18", fss_s2)] if rec["strict_5cond_top"]["qualifies_2nd_order"]]
    if static_contracting:
        static_3c2_verdict = f"SECOND_ORDER_UV_CONTRACTION_SUPPORTED_TO_{top_tier.upper()}"
    elif (
        fss_s2["strict_5cond_top"]["cond1_phase_cds_R2_ge_085"]
        and fss_s2["strict_5cond_top"]["cond4_between_rep_chi_frac_lt_050"]
        and fss_s2["strict_5cond_top"]["cond5_max_rep_r32_drift_lt_0025"]
        and fss_s2["strict_5cond_top"]["cond6_global_relaxation_full_return_and_low_R1_gap"]
    ):
        static_3c2_verdict = f"RELAXED_FINITE_PLANCK_FLOOR_TO_{top_tier.upper()}"
    else:
        static_3c2_verdict = "EQUILIBRATION_OR_PHASE_LIMITED_TARGET_3C2_OPEN"

    def _stalk_and_4d_ok(fs: Dict[str, Any]) -> bool:
        dHw = _f(fs["dH_from_width_fit"])
        gamA = _f(fs["gamma_A_peak_fit"])
        dHg = _f(fs["dH_geo_vec"][-1])
        return bool(
            _f(fs["R2_cos3_vec"][-1]) >= 0.85
            and math.isfinite(dHw) and 2.5 <= dHw <= 5.5
            and math.isfinite(gamA) and 0.50 <= gamA <= 1.00
            and math.isfinite(dHg) and 3.3 <= dHg <= 4.7
            and (_f(fs["stalk_over_A_vec"][-1]) < _f(fs["stalk_over_A_vec"][0]) or _f(fs["stalk_over_A_vec"][-1]) < 0.25)
        )

    gates = {
        "G1_virgin_philox_disjoint": bool(
            data["seed_audit"]["namespace_virgin"] and data["seed_audit"]["total_allocs"] == data["seed_audit"]["unique_keys"]
        ),
        "G2A_mpmath_55dps_mod118": bool(data["part_g0_mpmath"]["passed"]),
        "G2B_c99_st1_db_tilted_and_st2_pl": bool(data["engine_self_tests"]["passed"]),
        "G3_all_manifolds_mod50_and_canonical_centering": bool(
            all_mod50 and all_noclamp and max_frozen_dev < 1e-12 and max_rel_n4_err < 0.045
            and all_3arm_budgets_equal and all_p1_k4_shared
        ),
        "H1_hremd_ergodic_roundtrips_and_hysteresis_collapse": bool(
            p1_hremd_rt_ok and p1_hremd_swap_ok and p1_hremd_hyst_ok and p1_s0_warm_cds
            and p1_summary["S0"]["hremd_abs_R1_gap"] < p1_summary["S0_OVER_SOFT_CONTROL"]["soft_abs_R1_gap"]
        ),
        "H2_living_3arm_causal_equilibration_from_phaseB_and_phaseA": bool(
            liv_all_converged_couplings and liv_all_converged_geom and liv_all_sep_from_c1
            and liv_all_bessel_ordered and liv_all_pooled_cds and frozen_all_trapped
        ),
        "H3_canonical_4d_hausdorff_and_stalk_condensation": bool(
            _stalk_and_4d_ok(fss_s0) and _stalk_and_4d_ok(fss_liv)
        ),
    }

    return {
        "part1_hysteresis_summary": p1_summary,
        "part2_3arm_summary_by_tier": p2_tiers,
        "part3_fss": {
            "living_coupled": fss_liv,
            "S0_K22_D60": fss_s0,
            "S2_P2_372_18": fss_s2,
        },
        "living_relaxed_scaling_tag": liv_scaling_tag,
        "static_3c2_verdict": static_3c2_verdict,
        "static_contracting_points": static_contracting,
        "diagnostics": {
            "all_mod50": all_mod50,
            "all_noclamp": all_noclamp,
            "all_3arm_budgets_equal": all_3arm_budgets_equal,
            "all_p1_k4_shared": all_p1_k4_shared,
            "max_frozen_dev": max_frozen_dev,
            "max_rel_n4_err": max_rel_n4_err,
            "d_init_BA": d_init_BA,
            "c_prng_seeding": "philox_disjoint_keys_seeding_c99_xoroshiro128plus",
        },
        "gates": gates,
        "all_passed": all(gates.values()),
    }


def make_figure(data: Dict[str, Any]) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    adj = data["adjudication"]
    p1s = adj["part1_hysteresis_summary"]
    p2t = adj["part2_3arm_summary_by_tier"]
    fss = adj["part3_fss"]
    tier_names = [t["tier"] for t in data["tiers_config"]]

    fig, axes = plt.subplots(2, 2, figsize=(13.6, 9.4), dpi=300, facecolor="white")
    plt.rcParams.update({"font.size": 8.8, "axes.edgecolor": "#333333"})

    # Panel A: Part 1 Zero-Hysteresis Audit (Warm vs Cold R1 gap across H-REMD vs Local vs Over-Soft)
    ax = axes[0, 0]
    cats = ["S0\nOver-Soft\n(0.05/N4)", "S0\nCanon Local\n(No Swap)", "S0\nCanon\nH-REMD", "LIV\nCanon Local\n(No Swap)", "LIV\nCanon\nH-REMD"]
    w_vals = [
        p1s["S0_OVER_SOFT_CONTROL"]["soft_warm_R1"],
        p1s["S0"]["local_warm_R1"], p1s["S0"]["hremd_warm_R1"],
        p1s["LIV"]["local_warm_R1"], p1s["LIV"]["hremd_warm_R1"],
    ]
    c_vals = [
        p1s["S0_OVER_SOFT_CONTROL"]["soft_cold_R1"],
        p1s["S0"]["local_cold_R1"], p1s["S0"]["hremd_cold_R1"],
        p1s["LIV"]["local_cold_R1"], p1s["LIV"]["hremd_cold_R1"],
    ]
    x = np.arange(len(cats))
    wb = 0.35
    ax.bar(x - wb / 2, w_vals, width=wb, color="#E67E22", edgecolor="#222222", label="Warm Flat Start (slot 0)")
    ax.bar(x + wb / 2, c_vals, width=wb, color="#2E86C1", edgecolor="#222222", label="Cold Shaped Start (slot 0)")
    # Overlay 8-chain means for non-swapping local/over-soft controls (P2.6!)
    local_idx = [0, 1, 3]
    w8_vals = [
        p1s["S0_OVER_SOFT_CONTROL"]["soft_warm_R1"] if "soft_8chain_warm_R1" not in p1s["S0_OVER_SOFT_CONTROL"] else p1s["S0_OVER_SOFT_CONTROL"]["soft_8chain_warm_R1"],
        p1s["S0"]["local_8chain_warm_R1"], p1s["LIV"]["local_8chain_warm_R1"],
    ]
    c8_vals = [
        p1s["S0_OVER_SOFT_CONTROL"]["soft_cold_R1"] if "soft_8chain_cold_R1" not in p1s["S0_OVER_SOFT_CONTROL"] else p1s["S0_OVER_SOFT_CONTROL"]["soft_8chain_cold_R1"],
        p1s["S0"]["local_8chain_cold_R1"], p1s["LIV"]["local_8chain_cold_R1"],
    ]
    ax.scatter([i - wb / 2 for i in local_idx], w8_vals, marker="D", s=34, color="#A04000", edgecolors="white", lw=0.7, zorder=6, label="8-chain mean (Warm / Cold)")
    ax.scatter([i + wb / 2 for i in local_idx], c8_vals, marker="D", s=34, color="#154360", edgecolors="white", lw=0.7, zorder=6)
    for i in range(len(cats)):
        ax.text(i - wb / 2, max(w_vals[i], w8_vals[local_idx.index(i)] if i in local_idx else 0.0) + 0.018, f"{w_vals[i]:.2f}", ha="center", va="bottom", fontsize=7.0, fontweight="bold")
        ax.text(i + wb / 2, max(c_vals[i], c8_vals[local_idx.index(i)] if i in local_idx else 0.0) + 0.018, f"{c_vals[i]:.2f}", ha="center", va="bottom", fontsize=7.0, fontweight="bold")
    ax.set_xticks(x); ax.set_xticklabels(cats, fontsize=7.5)
    ax.set_ylim(0.0, max(max(w_vals), max(c_vals), max(w8_vals), max(c8_vals)) + 0.20)
    ax.set_ylabel(r"Unbiased $\lambda=0$ Dipole Order Parameter $R_1$")
    p1_tier = data["part1_hysteresis_8k"]["tier"]
    p1_T = data["part1_hysteresis_8k"]["T"]
    ax.set_title(rf"A. Shared-$K_4$ Hysteresis Audit ({p1_tier}, $T={p1_T}$): H-REMD vs. Controls", fontweight="bold")
    ax.legend(loc="upper left", fontsize=6.7, frameon=True, facecolor="white")
    ax.grid(axis="y", alpha=0.25)

    # Panel B: Part 2 3-Arm Causal Phase-Plane Equilibration (Phase B & Phase A -> Living vs c=1 vs Frozen)
    ax = axes[0, 1]
    top_tn = tier_names[-1]
    l_runs_top = data["part2_living_3arm"]["living_by_tier"][top_tn]
    c1_runs_top = data["part2_living_3arm"]["uncoupled_c1_by_tier"][top_tn]
    f_runs_top = data["part2_living_3arm"]["frozen_by_tier"][top_tn]
    for i, r in enumerate(l_runs_top):
        lbl = f"Living Coupled c(G) ({top_tn})" if i == 0 else None
        ax.plot(r["k0_trace_sub"], r["delta_trace_sub"], "o-", color="#8E44AD", lw=1.6, ms=3.5, alpha=0.85, label=lbl)
    for i, r in enumerate(c1_runs_top):
        lbl = f"Uncoupled c≡1 ODE ({top_tn})" if i == 0 else None
        ax.plot(r["k0_trace_sub"], r["delta_trace_sub"], "s--", color="#27AE60", lw=1.5, ms=3.5, alpha=0.85, label=lbl)
    for i, r in enumerate(f_runs_top):
        lbl = f"Frozen Null dK/dt=0 ({top_tn})" if i == 0 else None
        ax.plot(r["kappa0_final"], r["delta_final"], "X", color="#7F8C8D", ms=9.5, markeredgecolor="#111111", label=lbl)
    # Mark exact converged loci
    pt_top = p2t[top_tn]
    ax.scatter([pt_top["k0_liv_mean"]], [pt_top["delta_liv_mean"]], s=110, color="#8E44AD", edgecolors="black", zorder=6)
    ax.scatter([pt_top["k0_c1_mean"]], [pt_top["delta_c1_mean"]], s=110, color="#27AE60", edgecolors="black", zorder=6)
    ax.annotate("Phase B start\n(1.80, -0.20)", xy=(1.80, -0.20), xytext=(1.95, 0.10), fontsize=7.0, arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.annotate("Phase A start\n(5.00, +0.20)", xy=(5.00, 0.20), xytext=(4.15, -0.14), fontsize=7.0, arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.set_xlabel(r"Bare Gravitational Coupling $\kappa_0$")
    ax.set_ylabel(r"Bare Anisotropy Coupling $\Delta$")
    ax.set_title(rf"B. 3-Arm Causal Coupling Flow ({top_tn}): Living $c(G)$ vs. $c\equiv 1$ vs. Frozen", fontweight="bold")
    ax.legend(loc="upper left", fontsize=6.9, frameon=True, facecolor="white")
    ax.grid(True, alpha=0.25)

    # Panel C: Part 3 Stalk Condensation & 4D Scaling (stalk/A across 8k -> 64k)
    ax = axes[1, 0]
    styles_c = [
        ("living_coupled", "#8E44AD", "D-", "Living Coupled (dK/dt ≠ 0)"),
        ("S0_K22_D60", "#2E86C1", "o-", "Canonical Deep C_dS (2.20, 0.60)"),
        ("S2_P2_372_18", "#D35400", "^-", "Route-2 (3.72, 0.18)"),
    ]
    for key, col, fmt, lbl in styles_c:
        fp = fss[key]
        N4s = np.array(fp["N4_vec"], dtype=np.float64) / 1000.0
        ax.plot(N4s, fp["stalk_over_A_vec"], fmt, color=col, lw=1.8, ms=5.5,
                label=rf"{lbl} ($d_H^w$={_f(fp['dH_from_width_fit']):.2f}, $d_H^g$={_f(fp['dH_geo_vec'][-1]):.2f})")
    ax.axhline(0.25, color="#555555", ls=":", lw=1.1, label="H3 stalk reference (0.25 or decreasing)")
    ax.set_xscale("log", base=2)
    ax.set_xlabel(r"Total 4-volume $N_4$ (thousands, $T / N_4^{1/4} \approx 4.35$)")
    ax.set_ylabel(r"Relative Stalk Volume $v_{\mathrm{stalk}} / A$")
    ax.set_title(r"C. Canonical Stalk Ratio & 4D Hausdorff Diagnostics ($6\mathrm{k} \to 24\mathrm{k}$)", fontweight="bold")
    ax.legend(loc="best", fontsize=6.9, frameon=True, facecolor="white")
    ax.grid(True, alpha=0.25)

    # Panel D: Part 3 Relaxed Effective Planck Spacing a/l_Pl(N_4) + Verdict Box
    ax = axes[1, 1]
    all_a_hi = []
    for key, col, fmt, lbl in styles_c:
        fp = fss[key]
        N4s = np.array(fp["N4_vec"], dtype=np.float64) / 1000.0
        a2s = np.array([_f(v) for v in fp["a_lPl_2d_vec"]], dtype=np.float64)
        ses = np.array([_f(v) for v in fp["a_lPl_2d_se_vec"]], dtype=np.float64)
        jk_ok = np.array(fp["jk_complete_vec"], dtype=bool)
        ok_m = jk_ok & np.isfinite(a2s) & np.isfinite(ses)
        inc_m = (~jk_ok) & np.isfinite(a2s)
        fr = fp["fss_fit_raw"]
        f_txt = f"α={_f(fr.get('pow_alpha_FSS')):.2f}, ΔAIC={_f(fr.get('delta_AIC_pow_minus_const')):.1f}" if fr.get("ok") else "n/a"
        ax.errorbar(N4s[ok_m], a2s[ok_m], yerr=ses[ok_m], fmt=fmt, color=col, lw=1.8, ms=5.5, capsize=3.5, label=f"{lbl} ({f_txt})")
        if np.any(inc_m):
            ax.plot(N4s[inc_m], a2s[inc_m], fmt[0], color=col, markerfacecolor="white", markeredgewidth=1.5, ms=6.0)
        if np.any(ok_m):
            all_a_hi.extend((a2s[ok_m] + ses[ok_m]).tolist())
    ax.set_xscale("log", base=2)
    ymax = max(all_a_hi) * 1.25 if all_a_hi else 2.0
    ax.set_ylim(-0.35, max(1.8, ymax))
    ax.set_xlabel(r"Total 4-volume $N_4$ (thousands)")
    ax.set_ylabel(r"Effective Lattice Spacing $a / \ell_{\mathrm{Pl}}$ (complete 4-rep LOO-JK SE)")
    ax.set_title("D. 4D Effective Planck Spacing FSS (Global-Relaxation-Gated)", fontweight="bold")
    ax.legend(loc="upper left", fontsize=6.7, frameon=True, facecolor="white")
    ax.grid(True, alpha=0.25)
    g = adj["gates"]
    note_d = (
        f"Living: {adj['living_relaxed_scaling_tag']}\n"
        f"Static 3C-2: {adj['static_3c2_verdict']}\n"
        f"Gates: G1={g['G1_virgin_philox_disjoint']} G2B={g['G2B_c99_st1_db_tilted_and_st2_pl']} G3={g['G3_all_manifolds_mod50_and_canonical_centering']}\n"
        f"H1={g['H1_hremd_ergodic_roundtrips_and_hysteresis_collapse']} H2={g['H2_living_3arm_causal_equilibration_from_phaseB_and_phaseA']} H3={g['H3_canonical_4d_hausdorff_and_stalk_condensation']}"
    )
    ax.text(
        0.985, 0.03, note_d, transform=ax.transAxes, ha="right", va="bottom", fontsize=6.2,
        bbox=dict(boxstyle="round,pad=0.28", facecolor="#F8F9FA", edgecolor="#BBBBBB"),
    )

    fig.suptitle(
        "EXP-LP-118 R2 (Module 118 / Rung 2.21): 4D Canonical H-REMD & 3-Arm Living CliffordCLR Audit",
        fontsize=10.6, fontweight="bold", y=0.985,
    )
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    fig.savefig(FIGURE_PNG, dpi=300, facecolor="white")
    plt.close(fig)


def verify_receipt() -> None:
    if not RESULTS_JSON.exists() or not RESULTS_SHA.exists():
        raise SystemExit("ERROR: receipt or .sha256 missing")
    raw = RESULTS_JSON.read_bytes()
    actual_sha = hashlib.sha256(raw).hexdigest()
    expected_sha = RESULTS_SHA.read_text(encoding="utf-8").strip().split()[0]
    if actual_sha != expected_sha:
        raise SystemExit(f"SHA-256 MISMATCH: {actual_sha} != {expected_sha}")
    d = json.loads(raw.decode("utf-8"))
    adj = sanitize_json_strict(adjudicate(d))
    if (
        adj["gates"] != d["adjudication"]["gates"]
        or adj["living_relaxed_scaling_tag"] != d["adjudication"]["living_relaxed_scaling_tag"]
        or adj["static_3c2_verdict"] != d["adjudication"]["static_3c2_verdict"]
    ):
        raise SystemExit("ADJUDICATION RECOMPUTATION MISMATCH")
    if d["mode"] == "confirmatory" and d["provenance"]["git_dirty"]:
        raise SystemExit("ERROR: confirmatory receipt has git_dirty=True")
    print(
        f"VERIFY OK: {RESULTS_JSON.name} | sha256={actual_sha[:16]}... | "
        f"living={adj['living_relaxed_scaling_tag']} | static={adj['static_3c2_verdict']} | gates={adj['gates']}"
    )


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["confirmatory", "dev"], default="confirmatory")
    ap.add_argument("--verify-only", action="store_true")
    ap.add_argument("--replot-only", action="store_true")
    ap.add_argument("--no-write-receipt", action="store_true")
    args = ap.parse_args()

    if args.verify_only:
        verify_receipt()
        return
    if args.replot_only:
        verify_receipt()
        make_figure(json.loads(RESULTS_JSON.read_text(encoding="utf-8")))
        print(f"REPLOTTED: {FIGURE_PNG}")
        return

    prov = m114.git_provenance()
    prov["script_relpath"] = str(SCRIPT_PATH.relative_to(REPO_ROOT))
    if args.mode == "confirmatory" and prov["git_dirty"]:
        raise SystemExit("REFUSING confirmatory run on dirty git worktree! Commit cleanly first.")

    dev_mode = (args.mode == "dev")
    ns = PHILOX_NAMESPACE_DEV if dev_mode else PHILOX_NAMESPACE_CONF
    tiers = TIERS_DEV if dev_mode else TIERS_CONF
    seed_reg = m114.SeedRegistry(ns)
    t0 = time.perf_counter()

    def make_seed(stage: int, a: int, b: int) -> int:
        # Philox-derived disjoint keys seeding C99 xoroshiro128+ PRNG
        k0_s, k1_s = seed_reg.alloc(stage, a, b)
        return int((k0_s ^ (k1_s * 2654435761)) & 0x7FFFFFFF)

    print(f"[EXP-LP-118] mode={args.mode}, ns={hex(ns)}, tiers={[t['tier'] for t in tiers]}", flush=True)
    g0 = run_part_g0_mpmath()
    print(f"  G2A mpmath 55dps max_err={g0['max_err']:.3e} passed={g0['passed']}", flush=True)
    assert g0["passed"]

    with tempfile.TemporaryDirectory(prefix="exp_lp118_cdt_") as tmpdir:
        lib, compiler_str = compile_and_load_engine(Path(tmpdir))
        st_res = run_engine_self_tests(lib)
        print(
            f"  G2B C99 Self-Tests ({compiler_str}): passed={st_res['passed']} | "
            f"lam0 db={st_res['unbiased_lam0']['max_db_err']:.2e} pl={st_res['unbiased_lam0']['pl_bad_total']} | "
            f"lam0.04 db={st_res['tilted_lam004']['max_db_err']:.2e} sync={st_res['tilted_lam004']['max_r1_sync_err']:.2e} "
            f"scr={st_res['tilted_lam004']['max_scratch_err']:.2e} | swap_db={st_res['hremd_swap_db_audit']['max_swap_db_err']:.2e}",
            flush=True,
        )
        assert st_res["passed"], f"Self-tests failed: {st_res}"

        # ----------------------------------------------------------------------
        # PART 1: Shared-K4 Hysteresis Audit (Canonical H-REMD vs Matched Local vs Over-Soft)
        # ----------------------------------------------------------------------
        print("\n[Part 1] Shared-K4 Matched-Budget Hysteresis Audit (Warm Flat vs. Cold Shaped)...", flush=True)
        t_p1 = PART1_DEV if dev_mode else PART1_CONF
        # Pre-calibrate ONE shared physical K4 per (point, eps) so Warm & Cold & H-REMD & Local
        # share the 100% IDENTICAL physical Hamiltonian (P1.3 remediation!).
        p1_cal_k4: Dict[str, float] = {
            "S0_CANON": calibrate_shared_k4(
                lib, t_p1["T"], float(t_p1["N4"]), 2.20, 0.60, 0.916, CANON_EPS_COEFF,
                [make_seed(9, 0, mi) for mi in range(t_p1["M"])], dev_mode,
            ),
            "S0_SOFT": calibrate_shared_k4(
                lib, t_p1["T"], float(t_p1["N4"]), 2.20, 0.60, 0.916, SOFT_EPS_COEFF,
                [make_seed(9, 1, mi) for mi in range(t_p1["M"])], dev_mode,
            ),
            "LIV_CANON": calibrate_shared_k4(
                lib, t_p1["T"], float(t_p1["N4"]), 2.99, 0.51, 0.975, CANON_EPS_COEFF,
                [make_seed(9, 2, mi) for mi in range(t_p1["M"])], dev_mode,
            ),
        }
        print(f"  Part 1 shared calibrated K4: { {k: round(v, 5) for k, v in p1_cal_k4.items()} }", flush=True)
        p1_runs: Dict[str, Any] = {}
        p1_specs = [
            ("S0_HREMD_WARM",  2.20, 0.60, p1_cal_k4["S0_CANON"],  False, CANON_EPS_COEFF, True),
            ("S0_HREMD_COLD",  2.20, 0.60, p1_cal_k4["S0_CANON"],  True,  CANON_EPS_COEFF, True),
            ("S0_LOCAL_WARM",  2.20, 0.60, p1_cal_k4["S0_CANON"],  False, CANON_EPS_COEFF, False),
            ("S0_LOCAL_COLD",  2.20, 0.60, p1_cal_k4["S0_CANON"],  True,  CANON_EPS_COEFF, False),
            ("S0_SOFT_WARM",   2.20, 0.60, p1_cal_k4["S0_SOFT"],   False, SOFT_EPS_COEFF,  False),
            ("S0_SOFT_COLD",   2.20, 0.60, p1_cal_k4["S0_SOFT"],   True,  SOFT_EPS_COEFF,  False),
            ("LIV_HREMD_WARM", 2.99, 0.51, p1_cal_k4["LIV_CANON"], False, CANON_EPS_COEFF, True),
            ("LIV_HREMD_COLD", 2.99, 0.51, p1_cal_k4["LIV_CANON"], True,  CANON_EPS_COEFF, True),
            ("LIV_LOCAL_WARM", 2.99, 0.51, p1_cal_k4["LIV_CANON"], False, CANON_EPS_COEFF, False),
            ("LIV_LOCAL_COLD", 2.99, 0.51, p1_cal_k4["LIV_CANON"], True,  CANON_EPS_COEFF, False),
        ]
        for idx, (lbl, k0, dl, k4_sh, cold, ec, sw) in enumerate(p1_specs):
            m_seeds = [make_seed(10, idx, mi) for mi in range(t_p1["M"])]
            sw_seed = make_seed(11, idx, 0)
            res = run_static_hremd_ensemble(
                lib, t_p1["T"], float(t_p1["N4"]), k0, dl, k4_sh, cold, t_p1["lams"], ec, sw,
                t_p1["blks"], t_p1["cpb"], t_p1["spc"],
                m_seeds, sw_seed, dev_mode, export_dH=False, K4_fixed=k4_sh,
            )
            p1_runs[lbl] = keep_receipt_record(res)
            print(
                f"  P1 {lbl:15s}: K4={res['K4_crit']:.4f} R1={res['R1_prod_mean']:.3f} R1_8ch={res['all_chains_R1_mean']:.3f} "
                f"R2={res['cos3_fit']['R2']:.3f} vs={res['cos3_fit']['v_stalk']:4.1f} r32={res['r32_mean']:.4f} "
                f"RT={res['round_trips']:2d} min_acc={res['min_swap_acc']:.2f} ({res['elapsed_s']:.0f}s)",
                flush=True,
            )

        # ----------------------------------------------------------------------
        # PART 2: 3-Arm Causal Living CliffordCLR (100% Identical Fixed Budget Across All 3 Arms!)
        # ----------------------------------------------------------------------
        print("\n[Part 2] 3-Arm Causal Living CliffordCLR (Symmetric Budget, Pure Phase B vs. Phase A)...", flush=True)
        p2_liv_by_tier: Dict[str, List[Dict[str, Any]]] = {}
        p2_c1_by_tier: Dict[str, List[Dict[str, Any]]] = {}
        p2_frz_by_tier: Dict[str, List[Dict[str, Any]]] = {}
        p3_liv_pooled_by_tier: Dict[str, Any] = {}

        for ti, tcfg in enumerate(tiers):
            tn = tcfg["tier"]
            liv_raw, c1_raw, frz_raw = [], [], []
            for ii, icfg in enumerate(EXTREME_INITS):
                # Arm 1: Living Coupled c(G)
                for ri in range(tcfg["liv_reps_per_init"]):
                    m_seeds = [make_seed(20 + ti, ii * 10 + ri, mi) for mi in range(tcfg["M"])]
                    sw_seed = make_seed(25 + ti, ii, ri)
                    res = run_living_3arm_hremd_ensemble(
                        lib, "living_coupled", tcfg["T"], float(tcfg["N4"]), icfg, tcfg["lams"],
                        tcfg["liv_ad_ep"], tcfg["liv_ad_cyc"], tcfg["liv_prod_ep"],
                        tcfg["liv_prod_cyc"], tcfg["spc"], m_seeds, sw_seed, dev_mode,
                    )
                    liv_raw.append(res)
                    print(
                        f"  P2 {tn:4s} LIV {icfg['init_id']:17s} r{ri}: k0={res['kappa0_tail_mean']:.3f} D={res['delta_tail_mean']:.3f} "
                        f"r32={res['r32_mean']:.3f} R1={res['R1_mean']:.3f} R2={res['cos3_fit']['R2']:.3f} "
                        f"vs/A={res['stalk_over_A']:.2f} RT={res['round_trips']} rel={res['relaxed_ok']} ({res['elapsed_s']:.0f}s)",
                        flush=True,
                    )
                # Arm 2: Uncoupled c=1 ODE Control (100% identical fixed budget & H-REMD!)
                for ri in range(tcfg["ctrl_reps_per_init"]):
                    m_seeds = [make_seed(30 + ti, ii * 10 + ri, mi) for mi in range(tcfg["M"])]
                    sw_seed = make_seed(35 + ti, ii, ri)
                    res = run_living_3arm_hremd_ensemble(
                        lib, "uncoupled_c1", tcfg["T"], float(tcfg["N4"]), icfg, tcfg["lams"],
                        tcfg["liv_ad_ep"], tcfg["liv_ad_cyc"], tcfg["liv_prod_ep"],
                        tcfg["liv_prod_cyc"], tcfg["spc"], m_seeds, sw_seed, dev_mode,
                    )
                    c1_raw.append(res)
                    print(
                        f"  P2 {tn:4s} C=1 {icfg['init_id']:17s} r{ri}: k0={res['kappa0_tail_mean']:.3f} D={res['delta_tail_mean']:.3f} "
                        f"r32={res['r32_mean']:.3f} R1={res['R1_mean']:.3f} R2={res['cos3_fit']['R2']:.3f} "
                        f"RT={res['round_trips']} rel={res['relaxed_ok']} ({res['elapsed_s']:.0f}s)",
                        flush=True,
                    )
                # Arm 3: Frozen-CLR Null (dK/dt = 0, 100% IDENTICAL fixed budget & measured stationarity!)
                for ri in range(tcfg["ctrl_reps_per_init"]):
                    m_seeds = [make_seed(40 + ti, ii * 10 + ri, mi) for mi in range(tcfg["M"])]
                    sw_seed = make_seed(45 + ti, ii, ri)
                    res = run_living_3arm_hremd_ensemble(
                        lib, "frozen_null", tcfg["T"], float(tcfg["N4"]), icfg, tcfg["lams"],
                        tcfg["liv_ad_ep"], tcfg["liv_ad_cyc"], tcfg["liv_prod_ep"],
                        tcfg["liv_prod_cyc"], tcfg["spc"], m_seeds, sw_seed, dev_mode,
                    )
                    frz_raw.append(res)
                    print(
                        f"  P2 {tn:4s} FRZ {icfg['init_id']:17s} r{ri}: k0={res['kappa0_final']:.3f} D={res['delta_final']:.3f} "
                        f"r32={res['r32_mean']:.3f} Omax={res['Omax_mean']:.3f} ph={res['phase']} RT={res['round_trips']} rel={res['relaxed_ok']} ({res['elapsed_s']:.0f}s)",
                        flush=True,
                    )
            p3_liv_pooled_by_tier[tn] = pool_hremd_replicas(liv_raw, "LIVING_COUPLED", tn, dev_mode=dev_mode)
            p2_liv_by_tier[tn] = [keep_receipt_record(r) for r in liv_raw]
            p2_c1_by_tier[tn] = [keep_receipt_record(r) for r in c1_raw]
            p2_frz_by_tier[tn] = [keep_receipt_record(r) for r in frz_raw]

        # ----------------------------------------------------------------------
        # PART 3: Fixed-Budget Static 4D Scaling (S0 & S2, half Warm + half Cold per tier!)
        # ----------------------------------------------------------------------
        print("\n[Part 3] Fixed-Budget Static 4D Scaling (S0 & S2, Warm+Cold Bracket per Volume)...", flush=True)
        p3_static_by_tier: Dict[str, Dict[str, Any]] = {}
        for ti, tcfg in enumerate(tiers):
            tn = tcfg["tier"]
            p3_static_by_tier[tn] = {}
            for pi, pt in enumerate(STATIC_POINTS):
                pid = pt["pt_id"]
                reps_pt = []
                for ri in range(tcfg["stat_reps"]):
                    cold = (ri >= tcfg["stat_reps"] // 2)
                    m_seeds = [make_seed(50 + ti, pi * 10 + ri, mi) for mi in range(tcfg["M"])]
                    sw_seed = make_seed(55 + ti, pi, ri)
                    res = run_static_hremd_ensemble(
                        lib, tcfg["T"], float(tcfg["N4"]), pt["kappa0"], pt["delta"], pt["K4_init"],
                        cold, tcfg["lams"], CANON_EPS_COEFF, True,
                        tcfg["stat_blks"], tcfg["stat_cpb"], tcfg["spc"],
                        m_seeds, sw_seed, dev_mode, export_dH=True, K4_fixed=None,
                    )
                    reps_pt.append(res)
                    print(
                        f"  P3 {tn:4s} {pid:12s} r{ri} ({'COLD' if cold else 'WARM'}): R1={res['R1_prod_mean']:.3f} "
                        f"R2={res['cos3_fit']['R2']:.3f} vs/A={res['stalk_over_A']:.2f} r32={res['r32_mean']:.4f} "
                        f"a2={res['a_lPl_2d']:.3f} RT={res['round_trips']} rel={res['relaxed_ok']} ({res['elapsed_s']:.0f}s)",
                        flush=True,
                    )
                p3_static_by_tier[tn][pid] = pool_hremd_replicas(reps_pt, pid, tn, dev_mode=dev_mode)

    payload: Dict[str, Any] = {
        "experiment_id": "EXP-LP-118",
        "revision": "R2",
        "r1_immutable_archive": {
            "relpath": "experiments/lattice_physics/results/exp_lp118_r1_results.json",
            "sha256": "a89098aa1bd4102bb54037b25fda16906a6fe5512ae9dd39237be2f9254d7465",
        },
        "rung": "Rung 2.21 (Target 3C-2 — R2 Audited 4D Canonical H-REMD & 3-Arm Living CliffordCLR Audit)",
        "lean_module": "Foundation/Rung2_Matter_3D/FourDCanonicalHremdRelaxationAndLivingEquilibriumLaw.lean",
        "mode": args.mode,
        "part1_config": t_p1,
        "part1_calibrated_K4": p1_cal_k4,
        "tiers_config": tiers,
        "compiler": compiler_str,
        "provenance": prov,
        "seed_audit": seed_reg.summary(),
        "part_g0_mpmath": g0,
        "engine_self_tests": st_res,
        "part1_hysteresis_8k": {"tier": t_p1["tier"], "T": t_p1["T"], "runs": p1_runs},
        "part2_living_3arm": {
            "living_by_tier": p2_liv_by_tier,
            "uncoupled_c1_by_tier": p2_c1_by_tier,
            "frozen_by_tier": p2_frz_by_tier,
        },
        "part3_relaxed_fss": {
            "living_pooled_by_tier": p3_liv_pooled_by_tier,
            "static_by_tier": p3_static_by_tier,
        },
        "total_elapsed_s": round(time.perf_counter() - t0, 2),
    }
    payload["adjudication"] = adjudicate(payload)
    payload_clean = sanitize_json_strict(payload)
    adj = payload_clean["adjudication"]

    print(f"\n[EXP-LP-118 R2] DONE in {payload_clean['total_elapsed_s']}s | living={adj['living_relaxed_scaling_tag']} | static={adj['static_3c2_verdict']}", flush=True)
    for k, fp in adj["part3_fss"].items():
        fr = fp["fss_fit_raw"]
        print(
            f"  FSS {k:14s}: a_vec={[round(_f(x),3) for x in fp['a_lPl_2d_vec']]} | "
            f"vs/A={[round(_f(x),3) for x in fp['stalk_over_A_vec']]} | R2={[round(_f(x),3) for x in fp['R2_cos3_vec']]} | "
            f"alpha={_f(fr.get('pow_alpha_FSS')):.3f} dAIC={_f(fr.get('delta_AIC_pow_minus_const')):.2f} "
            f"dH_w={_f(fp['dH_from_width_fit']):.2f}",
            flush=True,
        )
    print(f"  Gates: {adj['gates']}", flush=True)

    if not args.no_write_receipt:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        raw_txt = json.dumps(payload_clean, indent=2, allow_nan=False) + "\n"
        RESULTS_JSON.write_text(raw_txt, encoding="utf-8")
        sha = hashlib.sha256(raw_txt.encode("utf-8")).hexdigest()
        RESULTS_SHA.write_text(f"{sha}  {RESULTS_JSON.name}\n", encoding="utf-8")
        make_figure(payload_clean)
        print(f"  SHA-256: {sha}")
        verify_receipt()


if __name__ == "__main__":
    main()
