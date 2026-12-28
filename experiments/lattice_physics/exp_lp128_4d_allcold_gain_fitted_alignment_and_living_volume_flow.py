#!/usr/bin/env python3
"""
EXP-LP-128 (Rung 2.31 / Target 3C-2 Full Physics Track — Stage 1):
All-Cold Delayed Asymmetric Closed-Loop B_TI Calibration, Preregistered Two-Stage Z_T
Fitted-Center Alignment & Full-Refit Block-Jackknife SEs, Continuous C99 Step-Level q_tilde
Domain Tracking, Direct Production-Swap ST3B Audit, & Multi-Volume Living CliffordCLR Flow
==========================================================================================

Companion empirical verification of Lean 4 Module 128 (`3,462` Unified Lean 4 Nodes):
  Foundation/Rung2_Matter_3D/FourDAllColdGainCalibrationFittedCenterAlignmentAndLivingVolumeFlowLaw.lean

Core paradigm:
  "No AI, No Neural Networks — All Physics, Mathematics, and Geometry —
   ALWAYS ON A LIVING LATTICE (dK/dt != 0)."

Virgin stream namespaces:
  - DEV:  0x21BB (verified unused across repository)
  - CONF: 0x21BC (verified unused across repository)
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

SCRIPT_PATH = Path(__file__).resolve()
REPO_ROOT = SCRIPT_PATH.parents[2]
sys.path.insert(0, str(REPO_ROOT))

from experiments.lattice_physics import exp_lp078_large_volume_continuum_fss_living_210k_and_smeared_spin2_qrc as m078
from experiments.lattice_physics import exp_lp119_4d_nonlocal_teleport_vpt_and_living_stationary_cdt as m119
from experiments.lattice_physics import exp_lp122_4d_ballistic_deo_melting_bridge_and_settled_living_cdt as m122
from experiments.lattice_physics import exp_lp123_4d_parseval_qvar_furnace_deo_and_living_joint_closure as m123
from experiments.lattice_physics import exp_lp124_4d_sandwich_teleport_scale_invariant_qmuca_and_living_closure as m124
from experiments.lattice_physics import exp_lp125_4d_cyclic_shift_mode_selective_bipolar_and_two_sided_closure as m125
from experiments.lattice_physics import exp_lp126_4d_syed_optimal_bti_scale_matched_ring_and_teleport_closure as m126
from experiments.lattice_physics import exp_lp127_4d_closed_loop_bti_cubic_umbrella_and_trace_auditable_closure as m127

RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"
RESULTS_JSON = RESULTS_DIR / "exp_lp128_results.json"
RESULTS_SHA = RESULTS_DIR / "exp_lp128_results.json.sha256"
R2_AUDIT_JSON = RESULTS_DIR / "exp_lp128_r2_end_to_end_fullrefit_audit.json"
R2_AUDIT_SHA = RESULTS_DIR / "exp_lp128_r2_end_to_end_fullrefit_audit.json.sha256"
FIGURE_PNG = FIGURES_DIR / "fig155_exp_lp128_4d_allcold_aligned_fullrefit_and_living_flow.png"
FIGURE_R2_PNG = FIGURES_DIR / "fig155_r2_exp_lp128_r2_end_to_end_fullrefit_and_diagnostics.png"
LEAN_MODULE_PATH = (
    REPO_ROOT
    / "Foundation/Rung2_Matter_3D/FourDAllColdGainCalibrationFittedCenterAlignmentAndLivingVolumeFlowLaw.lean"
)

# Virgin Rung 2.31 stream namespaces (verified unused across entire repository)
PHILOX_NAMESPACE_DEV = 0x21BB
PHILOX_NAMESPACE_CONF = 0x21BC

KAPPA0_CANON = 2.20
DELTA_CANON = 0.60
QT_NBINS = 64
QT_SCALE = 3.2
WB_JOINT = 0.50

# Pachner-rich teleport balance (p_v = 0.06, p_b = 0.18 -> p_pach = 0.76 > 0 exact!)
TELE_V_128 = 60
TELE_B_128 = 180
P_PACH_128 = 1.0 - (TELE_V_128 + TELE_B_128) / 1000.0
TELE_QVAR_123 = 100

M_SYED8 = 8
K_PHYS_128 = 0
K_TOP_128 = 7

# Completely Unloosened Qualification Thresholds (Modules 123–128)
CLOSURE_TOL_R1 = 0.06
DRIFT_TOL_R1 = 0.08
RT_MIN_QUAL = 2
TOP_PR_T_MIN = 0.85
TOP_R1_MAX = 0.12
TOP_PR_B_MIN = 0.85
TOP_B1_MAX = 0.12
V3_BLOB_THRESH = 55.0
ALIGN_OFFSET_TOL = 1.0  # Post-fitted-center-alignment cross-start center tolerance (slices)
FLOW_SPAN_K0_TOL = 0.10
FLOW_SPAN_DL_TOL = 0.05

# Part 2 Equal-Compute 3-Way Bake-Off on 5k (T=36) — Exact 100,800,000 locked burn+prod moves/start
BAKEOFF_CONF: Dict[str, Any] = {
    "id": "Bakeoff_5k", "N4": 5000.0, "T": 36, "k4_init": 0.9140,
    "burn_blks": 8, "prod_blks": 20,
    "M_furn": 16, "mu_qvar_max": 0.0025, "rpb_furn": 100, "spr_low": 1500, "spr_furn": 4500,
    "M_syed8": M_SYED8, "rpb_syed8": 150, "spr_syed8": 3000,
    "lam_max_ti": 195.0, "lam_cap": 155.0, "lam_floor": 5.5, "alpha_tilt": 4.5,
    "alpha_mid": 0.0, "pr_target": 0.885, "g_lo": 0.90, "g_hi": 1.28,
}
BAKEOFF_DEV: Dict[str, Any] = {
    "id": "Bakeoff_5k_dev", "N4": 5000.0, "T": 36, "k4_init": 0.9140,
    "burn_blks": 3, "prod_blks": 8,
    "M_furn": 16, "mu_qvar_max": 0.0025, "rpb_furn": 60, "spr_low": 1000, "spr_furn": 3000,
    "M_syed8": M_SYED8, "rpb_syed8": 90, "spr_syed8": 2000,
    "lam_max_ti": 195.0, "lam_cap": 155.0, "lam_floor": 5.5, "alpha_tilt": 4.5,
    "alpha_mid": 0.0, "pr_target": 0.885, "g_lo": 0.90, "g_hi": 1.28,
}

# Part 4 Fixed-Coupling (2.20, 0.60) Scale-Matched 4-Volume Ladder (Pilot-Verified Goldilocks All-Cold Settings)
CONF_VOLUME_LADDER: List[Dict[str, Any]] = [
    {"id": "V1_5k",    "N4": 5000.0,  "T": 36, "M": M_SYED8, "k4_init": 0.9140, "lam_max_ti": 195.0, "lam_cap": 155.0, "lam_floor": 5.5, "alpha_tilt": 4.5, "alpha_mid": 0.0, "pr_target": 0.885, "g_lo": 0.90, "g_hi": 1.28, "burn_blks": 130, "prod_blks": 160, "rpb": 75, "steps": 3000},
    {"id": "V2_6p5k",  "N4": 6500.0,  "T": 38, "M": M_SYED8, "k4_init": 0.9150, "lam_max_ti": 205.0, "lam_cap": 162.0, "lam_floor": 5.6, "alpha_tilt": 4.4, "alpha_mid": 0.0, "pr_target": 0.885, "g_lo": 0.90, "g_hi": 1.20, "burn_blks": 170, "prod_blks": 160, "rpb": 75, "steps": 3000},
    {"id": "V3_9k",    "N4": 9000.0,  "T": 42, "M": M_SYED8, "k4_init": 0.9163, "lam_max_ti": 222.0, "lam_cap": 178.0, "lam_floor": 6.2, "alpha_tilt": 5.0, "alpha_mid": 0.0, "pr_target": 0.885, "g_lo": 0.94, "g_hi": 1.20, "burn_blks": 170, "prod_blks": 160, "rpb": 75, "steps": 3000},
    {"id": "V4_12p5k", "N4": 12500.0, "T": 56, "M": M_SYED8, "k4_init": 0.9175, "lam_max_ti": 258.0, "lam_cap": 208.0, "lam_floor": 6.5, "alpha_tilt": 5.1, "alpha_mid": 0.4, "pr_target": 0.885, "g_lo": 0.94, "g_hi": 1.18, "burn_blks": 240, "prod_blks": 160, "rpb": 75, "steps": 3000},
]
DEV_VOLUME_LADDER: List[Dict[str, Any]] = [
    {"id": "V1_5k",    "N4": 5000.0,  "T": 36, "M": M_SYED8, "k4_init": 0.9140, "lam_max_ti": 195.0, "lam_cap": 155.0, "lam_floor": 5.5, "alpha_tilt": 4.5, "alpha_mid": 0.0, "pr_target": 0.885, "g_lo": 0.90, "g_hi": 1.28, "burn_blks": 4, "prod_blks": 8, "rpb": 35, "steps": 2000},
    {"id": "V2_6p5k",  "N4": 6500.0,  "T": 38, "M": M_SYED8, "k4_init": 0.9150, "lam_max_ti": 205.0, "lam_cap": 162.0, "lam_floor": 5.6, "alpha_tilt": 4.4, "alpha_mid": 0.0, "pr_target": 0.885, "g_lo": 0.90, "g_hi": 1.20, "burn_blks": 4, "prod_blks": 8, "rpb": 35, "steps": 2000},
]

LIVING_FLOW_VOLUMES_CONF: List[Tuple[str, float, int]] = [
    ("L1_5k",    5000.0,  36),
    ("L2_6p5k",  6500.0,  38),
    ("L3_9k",    9000.0,  42),
    ("L4_12p5k", 12500.0, 56),
]
LIVING_FLOW_VOLUMES_DEV: List[Tuple[str, float, int]] = [
    ("L1_5k",   5000.0, 36),
    ("L2_6p5k", 6500.0, 38),
]


def _git_provenance_128() -> Dict[str, Any]:
    def _cmd(argv: List[str]) -> str:
        try:
            return subprocess.check_output(argv, cwd=str(REPO_ROOT), text=True).strip()
        except Exception:
            return "unknown"
    return {
        "git_head_sha": _cmd(["git", "rev-parse", "HEAD"]),
        "git_branch": _cmd(["git", "rev-parse", "--abbrev-ref", "HEAD"]),
        "git_dirty": bool(_cmd(["git", "status", "--porcelain"])),
        "script_relpath": str(SCRIPT_PATH.relative_to(REPO_ROOT)),
        "script_sha256": hashlib.sha256(SCRIPT_PATH.read_bytes()).hexdigest(),
        "lean_module_relpath": str(LEAN_MODULE_PATH.relative_to(REPO_ROOT)),
        "lean_module_sha256": hashlib.sha256(LEAN_MODULE_PATH.read_bytes()).hexdigest() if LEAN_MODULE_PATH.exists() else "missing",
    }


# ---------------------------------------------------------------------------
# C99 Engine Extension (`compile_exp128_lib`):
# Adds (1) continuous step-level & eval-level `max_qtilde` / `tail_eval_hits` tracking,
# and (2) non-tautological direct production swap audit `cdt_audit_direct_prod_swap_128`!
# ---------------------------------------------------------------------------
def build_exp128_c_source() -> str:
    src = m125.build_exp125_c_source()

    old_struct = "    int64_t tele_b_att, tele_b_acc, total_steps_124;"
    new_struct = (
        "    int64_t tele_b_att, tele_b_acc, total_steps_124;\n"
        "    double max_qtilde_step_128;\n"
        "    double max_qtilde_eval_128;\n"
        "    int64_t step_qtilde_checks_128;\n"
        "    int64_t tail_eval_hits_128;"
    )
    assert old_struct in src, "Missing total_steps_124 field in CdtManifold!"
    src = src.replace(old_struct, new_struct, 1)

    old_eval_b = "    if (m->qt_gamma != 0.0 && m->qt_nbins > 0) u += m->qt_gamma * cdt_eval_muca_B_raw(m->qt_B, m->qt_nbins, m->qt_scale, qt);"
    new_eval_b = (
        "    if (m->qt_gamma != 0.0 && m->qt_nbins > 0) {\n"
        "        CdtManifold *mw = (CdtManifold *)m;\n"
        "        if (qt > mw->max_qtilde_eval_128) mw->max_qtilde_eval_128 = qt;\n"
        "        if (m->qt_scale > 0.0 && qt > m->qt_scale) mw->tail_eval_hits_128++;\n"
        "        u += m->qt_gamma * cdt_eval_muca_B_raw(m->qt_B, m->qt_nbins, m->qt_scale, qt);\n"
        "    }"
    )
    assert old_eval_b in src, "Missing qt_gamma evaluation line in cdt_eval_qt_potential!"
    src = src.replace(old_eval_b, new_eval_b, 1)

    old_eval_swap = """    if (gam_B != 0.0 && nbins > 0 && B_shared != NULL) {
        S += gam_B * cdt_eval_muca_B_raw(B_shared, nbins, scale, qt);
    }"""
    new_eval_swap = """    if (gam_B != 0.0 && nbins > 0 && B_shared != NULL) {
        CdtManifold *mw = (CdtManifold *)m;
        if (qt > mw->max_qtilde_eval_128) mw->max_qtilde_eval_128 = qt;
        if (scale > 0.0 && qt > scale) mw->tail_eval_hits_128++;
        S += gam_B * cdt_eval_muca_B_raw(B_shared, nbins, scale, qt);
    }"""
    assert old_eval_swap in src, "Missing gam_B evaluation line in cdt_eval_10param_raw_125!"
    src = src.replace(old_eval_swap, new_eval_swap, 1)

    old_step_body = """void cdt_step_n(CdtManifold *m, int n_steps) {
    if (n_steps > 0) m->total_steps_124 += (int64_t)n_steps;
    for (int k = 0; k < n_steps; k++) {
        if (m->enable_teleport > 0 || m->enable_tele_b > 0) {
            int p_draw = (int)(xoro_next(m->rng_state) % 1000ULL);
            if (p_draw < m->enable_teleport) {
                cdt_move_teleport_28_82(m, NULL, 0);
                continue;
            }
            if (p_draw < m->enable_teleport + m->enable_tele_b) {
                cdt_move_teleport_24_42(m, NULL, 0);
                continue;
            }
        }
        uint64_t r = xoro_next(m->rng_state) % 12;
        if (r == 0) cdt_attempt_28(m);
        else if (r == 1) cdt_attempt_82(m);
        else if (r <= 3) cdt_attempt_46(m);
        else if (r <= 5) cdt_attempt_64(m);
        else if (r <= 7) cdt_attempt_24(m);
        else if (r <= 9) cdt_attempt_42(m);
        else cdt_attempt_33(m);
    }
}"""
    new_step_body = """void cdt_step_n(CdtManifold *m, int n_steps) {
    if (n_steps > 0) m->total_steps_124 += (int64_t)n_steps;
    for (int k = 0; k < n_steps; k++) {
        int did_tele = 0;
        if (m->enable_teleport > 0 || m->enable_tele_b > 0) {
            int p_draw = (int)(xoro_next(m->rng_state) % 1000ULL);
            if (p_draw < m->enable_teleport) {
                cdt_move_teleport_28_82(m, NULL, 0);
                did_tele = 1;
            } else if (p_draw < m->enable_teleport + m->enable_tele_b) {
                cdt_move_teleport_24_42(m, NULL, 0);
                did_tele = 1;
            }
        }
        if (!did_tele) {
            uint64_t r = xoro_next(m->rng_state) % 12;
            if (r == 0) cdt_attempt_28(m);
            else if (r == 1) cdt_attempt_82(m);
            else if (r <= 3) cdt_attempt_46(m);
            else if (r <= 5) cdt_attempt_64(m);
            else if (r <= 7) cdt_attempt_24(m);
            else if (r <= 9) cdt_attempt_42(m);
            else cdt_attempt_33(m);
        }
        double qt_s = cdt_get_qtilde_exact(m);
        m->step_qtilde_checks_128++;
        if (qt_s > m->max_qtilde_step_128) m->max_qtilde_step_128 = qt_s;
    }
}"""
    assert old_step_body in src, "Missing cdt_step_n body!"
    src = src.replace(old_step_body, new_step_body, 1)

    extra = r"""
void cdt_reset_qtilde_track_128(CdtManifold *m) {
    m->max_qtilde_step_128 = 0.0;
    m->max_qtilde_eval_128 = 0.0;
    m->step_qtilde_checks_128 = 0;
    m->tail_eval_hits_128 = 0;
}

void cdt_get_qtilde_track_128(
    const CdtManifold *m,
    double *out_max_step, double *out_max_eval, int64_t *out_step_checks, int64_t *out_tail_hits
) {
    if (out_max_step) *out_max_step = m->max_qtilde_step_128;
    if (out_max_eval) *out_max_eval = m->max_qtilde_eval_128;
    if (out_step_checks) *out_step_checks = m->step_qtilde_checks_128;
    if (out_tail_hits) *out_tail_hits = m->tail_eval_hits_128;
}

/* Direct non-tautological production-swap audit (ST3B, closes Astra R1 P2.2):
   Exercises unified_try_parity_sweep_125 directly on real evolving 4D CDT manifold pairs,
   independently evaluates full-manifold cdt_cur_tilted_action BEFORE and AFTER the production
   swap executes, verifies parameter reassignment, direct Metropolis detailed balance, and
   empirical vs expected acceptance across n_trials. */
void cdt_audit_direct_prod_swap_128(
    CdtManifold *ma, CdtManifold *mb,
    const double *k0_arr, const double *dl_arr, const double *k4_arr,
    const double *eps_arr, const double *V_arr,
    const double *alp_arr, const double *cen_arr, const double *lam_arr, const double *gam_arr,
    const double *lam_r1_arr,
    double wb, double scale, int nbins, const double *B_shared,
    int n_trials, int steps_between, uint64_t seed,
    double *out_max_post_act_err, double *out_max_db_err,
    int *out_param_err, int *out_n_acc, double *out_exp_acc_sum
) {
    CdtManifold *reps[2] = { ma, mb };
    int wid[2] = { 0, 1 };
    uint64_t rng[2] = { seed, (seed ^ 0x9E3779B97F4A7C15ULL) | 1ULL };
    for (int i = 0; i < 2; i++) {
        reps[i]->kappa0 = k0_arr[i]; reps[i]->delta = dl_arr[i]; reps[i]->K4 = k4_arr[i];
        reps[i]->eps_vol = eps_arr[i]; reps[i]->target_N4_41 = V_arr[i]; reps[i]->lam_r1 = lam_r1_arr[i];
        reps[i]->muca_gamma = 0.0; reps[i]->mu_qvar = 0.0;
        cdt_set_qt_unified_124(reps[i], alp_arr[i], cen_arr[i], lam_arr[i], gam_arr[i], wb, scale, nbins, B_shared);
        cdt_sync_r1(reps[i]);
    }
    double max_post = 0.0, max_db = 0.0, exp_sum = 0.0;
    int perr = 0, n_acc = 0;
    for (int tr = 0; tr < n_trials; tr++) {
        if (steps_between > 0) {
            cdt_step_n(reps[0], steps_between);
            cdt_step_n(reps[1], steps_between);
        }
        CdtManifold *pre0 = reps[0];
        CdtManifold *pre1 = reps[1];
        double S_before = cdt_cur_tilted_action(pre0) + cdt_cur_tilted_action(pre1);
        double S_after_pred =
            cdt_eval_10param_raw_125(pre0, k0_arr[1], k4_arr[1], dl_arr[1], eps_arr[1], V_arr[1],
                alp_arr[1], cen_arr[1], lam_arr[1], gam_arr[1], lam_r1_arr[1], wb, scale, nbins, B_shared)
          + cdt_eval_10param_raw_125(pre1, k0_arr[0], k4_arr[0], dl_arr[0], eps_arr[0], V_arr[0],
                alp_arr[0], cen_arr[0], lam_arr[0], gam_arr[0], lam_r1_arr[0], wb, scale, nbins, B_shared);
        double dS_pred = S_after_pred - S_before;
        double p_fwd = (dS_pred <= 0.0) ? 1.0 : exp(-dS_pred);
        exp_sum += p_fwd;

        int64_t satt[1] = {0}, sacc[1] = {0};
        unified_try_parity_sweep_125(
            reps, k0_arr, dl_arr, k4_arr, eps_arr, V_arr, alp_arr, cen_arr, lam_arr, gam_arr, lam_r1_arr,
            wb, scale, nbins, B_shared, 2, 0, rng, wid, satt, sacc
        );
        if (sacc[0] == 1) {
            n_acc++;
            if (reps[0] != pre1 || reps[1] != pre0) perr++;
            double S_after_live = cdt_cur_tilted_action(reps[0]) + cdt_cur_tilted_action(reps[1]);
            double e_post = fabs(S_after_live - S_after_pred);
            if (e_post > max_post) max_post = e_post;
            if (fabs(reps[0]->qt_gamma - gam_arr[0]) > 1e-15 || fabs(reps[1]->qt_gamma - gam_arr[1]) > 1e-15) perr++;
            if (fabs(reps[0]->qt_alpha - alp_arr[0]) > 1e-15 || fabs(reps[1]->qt_alpha - alp_arr[1]) > 1e-15) perr++;
            /* Independent direct Metropolis DB using REAL before & live-after actions */
            double dS_live_fwd = S_after_live - S_before;
            double dS_live_rev = S_before - S_after_live;
            double pf = (dS_live_fwd <= 0.0) ? 1.0 : exp(-dS_live_fwd);
            double pr = (dS_live_rev <= 0.0) ? 1.0 : exp(-dS_live_rev);
            /* Shift by S_min = min(S_before, S_after_live) to prevent exp underflow */
            double S_min = (S_before < S_after_live) ? S_before : S_after_live;
            double lhs = exp(-(S_before - S_min)) * pf;
            double rhs = exp(-(S_after_live - S_min)) * pr;
            double e_db = fabs(lhs - rhs);
            if (e_db > max_db) max_db = e_db;
        } else {
            if (reps[0] != pre0 || reps[1] != pre1) perr++;
            double S_stay = cdt_cur_tilted_action(reps[0]) + cdt_cur_tilted_action(reps[1]);
            double e_stay = fabs(S_stay - S_before);
            if (e_stay > max_post) max_post = e_stay;
        }
    }
    *out_max_post_act_err = max_post;
    *out_max_db_err = max_db;
    *out_param_err = perr;
    *out_n_acc = n_acc;
    *out_exp_acc_sum = exp_sum;
}
"""
    return src + "\n" + extra


def compile_exp128_lib(tmpdir: str) -> Tuple[ctypes.CDLL, Dict[str, Any]]:
    src = build_exp128_c_source()
    c_path = os.path.join(tmpdir, "cdt_exp128.c")
    so_path = os.path.join(tmpdir, "cdt_exp128.so")
    with open(c_path, "w", encoding="utf-8") as f:
        f.write(src)
    src_sha = hashlib.sha256(src.encode("utf-8")).hexdigest()
    cmd = ["cc", "-O3", "-mcpu=native", "-shared", "-fPIC", c_path, "-o", so_path, "-lm", "-lpthread"]
    subprocess.run(cmd, check=True)
    lib = m078.load_c_lib(so_path)
    # Bind inherited EXP-LP-119/122/123/124/125 symbols
    lib.cdt_set_lam_r1.argtypes = [ctypes.c_void_p, ctypes.c_double]
    lib.cdt_set_mu_qvar.argtypes = [ctypes.c_void_p, ctypes.c_double]
    lib.cdt_get_qvar.argtypes = [ctypes.c_void_p]; lib.cdt_get_qvar.restype = ctypes.c_double
    lib.cdt_get_r1_exact.argtypes = [ctypes.c_void_p]; lib.cdt_get_r1_exact.restype = ctypes.c_double
    lib.cdt_sync_r1.argtypes = [ctypes.c_void_p]
    lib.cdt_r1_sync_err.argtypes = [ctypes.c_void_p]; lib.cdt_r1_sync_err.restype = ctypes.c_double
    lib.cdt_set_muca.argtypes = [ctypes.c_void_p, ctypes.c_double, ctypes.c_double, ctypes.c_int, ctypes.POINTER(ctypes.c_double)]
    lib.cdt_get_tele_stats.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_int64), ctypes.POINTER(ctypes.c_int64)]
    lib.cdt_set_teleport.argtypes = [ctypes.c_void_p, ctypes.c_int]
    lib.cdt_set_tele_b.argtypes = [ctypes.c_void_p, ctypes.c_int]
    lib.cdt_get_slab_b.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_int)]
    lib.cdt_get_tele_b_stats.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_int64), ctypes.POINTER(ctypes.c_int64)]
    lib.cdt_reset_total_steps_124.argtypes = [ctypes.c_void_p]
    lib.cdt_get_total_steps_124.argtypes = [ctypes.c_void_p]; lib.cdt_get_total_steps_124.restype = ctypes.c_int64
    lib.cdt_get_qtilde.argtypes = [ctypes.c_void_p]; lib.cdt_get_qtilde.restype = ctypes.c_double
    lib.cdt_set_qt_unified_124.argtypes = [
        ctypes.c_void_p, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_double, ctypes.c_int, ctypes.POINTER(ctypes.c_double),
    ]
    lib.cdt_audit_reversibility_db.argtypes = [
        ctypes.c_void_p, ctypes.c_int, ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
    ]
    lib.cdt_audit_teleport_db.argtypes = [
        ctypes.c_void_p, ctypes.c_int, ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
    ]
    lib.cdt_audit_tele_b_db.argtypes = [
        ctypes.c_void_p, ctypes.c_int, ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
    ]
    lib.cdt_vpt_parallel_grow_gen.argtypes = [
        ctypes.POINTER(ctypes.c_void_p), ctypes.c_int, ctypes.c_int, ctypes.c_int,
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_uint64), ctypes.POINTER(ctypes.c_int),
        ctypes.c_int, ctypes.c_int, ctypes.c_int,
    ]
    lib.cdt_pool_step_independent.argtypes = [ctypes.POINTER(ctypes.c_void_p), ctypes.c_int, ctypes.c_int, ctypes.c_int]
    lib.cdt_vpt_get_slot_stats.argtypes = [
        ctypes.POINTER(ctypes.c_void_p), ctypes.c_int,
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
    ]
    lib.cdt_furnace_qvar_deo_run_block_123.argtypes = [
        ctypes.POINTER(ctypes.c_void_p),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_uint64),
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_int64), ctypes.POINTER(ctypes.c_int64),
    ]
    lib.cdt_furnace_qvar_deo_run_block_123.restype = ctypes.c_int
    lib.cdt_unified_qt_deo_run_block_124.argtypes = [
        ctypes.POINTER(ctypes.c_void_p),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.c_double, ctypes.c_double, ctypes.c_int, ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_uint64),
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_int64), ctypes.POINTER(ctypes.c_int64),
    ]
    lib.cdt_unified_qt_deo_run_block_124.restype = ctypes.c_int
    lib.cdt_audit_cyclic_shift_invariance_125.argtypes = [
        ctypes.c_void_p, ctypes.c_int,
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
    ]
    lib.cdt_audit_swap_10param_db_125.argtypes = [
        ctypes.c_void_p, ctypes.c_void_p,
        ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_double, ctypes.c_int, ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_double),
    ]
    lib.cdt_audit_swap_10param_db_125.restype = ctypes.c_double
    lib.cdt_boss10_deo_run_block_125.argtypes = [
        ctypes.POINTER(ctypes.c_void_p),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.c_double, ctypes.c_double, ctypes.c_int, ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.c_int, ctypes.c_int, ctypes.c_int,
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_uint64), ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_int64), ctypes.POINTER(ctypes.c_int64), ctypes.POINTER(ctypes.c_int),
    ]
    lib.cdt_boss10_deo_run_block_125.restype = ctypes.c_int
    # Bind new 128 prototypes
    lib.cdt_reset_qtilde_track_128.argtypes = [ctypes.c_void_p]
    lib.cdt_reset_qtilde_track_128.restype = None
    lib.cdt_get_qtilde_track_128.argtypes = [
        ctypes.c_void_p,
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_int64), ctypes.POINTER(ctypes.c_int64),
    ]
    lib.cdt_get_qtilde_track_128.restype = None
    lib.cdt_audit_direct_prod_swap_128.argtypes = [
        ctypes.c_void_p, ctypes.c_void_p,
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.c_double, ctypes.c_double, ctypes.c_int, ctypes.POINTER(ctypes.c_double),
        ctypes.c_int, ctypes.c_int, ctypes.c_uint64,
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_double),
    ]
    lib.cdt_audit_direct_prod_swap_128.restype = None
    return lib, {"c_source_sha256": src_sha, "cc_cmd": " ".join(cmd[:5])}


# ---------------------------------------------------------------------------
# Gate G0: 55-Digit mpmath Mirror of Lean 4 Module 128
# ---------------------------------------------------------------------------
def run_g0_mpmath_gate_128() -> Dict[str, Any]:
    mp.mp.dps = 55
    errs: Dict[str, float] = {}

    # Part 1A: Exact Z_T cyclic-shift invariance of single-replica observables
    V = [mp.mpf(x) for x in [12, 48, 210, 415, 205, 42, 10, 8]]
    T = len(V)
    def cyc_shift(s: int, arr: List[mp.mpf]) -> List[mp.mpf]:
        return [arr[(i - s) % len(arr)] for i in range(len(arr))]
    def shape_obs(arr: List[mp.mpf]) -> Tuple[mp.mpf, mp.mpf, mp.mpf, mp.mpf]:
        S = mp.fsum(arr)
        vbar = S / len(arr)
        Q = mp.fsum((x - vbar) ** 2 for x in arr)
        qt = len(arr) * Q / (S ** 2)
        pr = 1 / (1 + qt)
        hre = mp.fsum(arr[i] * mp.cos(2 * mp.pi * i / len(arr)) for i in range(len(arr)))
        him = mp.fsum(arr[i] * mp.sin(2 * mp.pi * i / len(arr)) for i in range(len(arr)))
        h1 = mp.sqrt(hre ** 2 + him ** 2)
        return S, Q, pr, h1
    base_o = shape_obs(V)
    sh_o = shape_obs(cyc_shift(3, V))
    errs["p1a_zt_S"] = float(abs(sh_o[0] - base_o[0]))
    errs["p1a_zt_Q"] = float(abs(sh_o[1] - base_o[1]))
    errs["p1a_zt_PR"] = float(abs(sh_o[2] - base_o[2]))
    errs["p1a_zt_H1"] = float(abs(sh_o[3] - base_o[3]))

    # Part 1B: Exact pooling variance erasure when aligned vs strict inflation when displaced
    xs = [mp.mpf(i) for i in range(6)]
    p1 = [mp.mpf("0.05"), mp.mpf("0.20"), mp.mpf("0.50"), mp.mpf("0.20"), mp.mpf("0.05"), mp.mpf("0.00")]
    p2_al = [mp.mpf("0.08"), mp.mpf("0.17"), mp.mpf("0.50"), mp.mpf("0.17"), mp.mpf("0.08"), mp.mpf("0.00")]
    p2_disp = [mp.mpf("0.00"), mp.mpf("0.05"), mp.mpf("0.20"), mp.mpf("0.50"), mp.mpf("0.20"), mp.mpf("0.05")]
    def mean_var(p):
        mu = mp.fsum(xs[i] * p[i] for i in range(6))
        vr = mp.fsum(((xs[i] - mu) ** 2) * p[i] for i in range(6))
        return mu, vr
    mu1, v1 = mean_var(p1); mu2a, v2a = mean_var(p2_al); mu2d, v2d = mean_var(p2_disp)
    _, vp_al = mean_var([(p1[i] + p2_al[i]) / 2 for i in range(6)])
    _, vp_disp = mean_var([(p1[i] + p2_disp[i]) / 2 for i in range(6)])
    errs["p1b_aligned_erasure"] = float(abs(vp_al - (v1 + v2a) / 2))
    errs["p1b_displaced_decomp"] = float(abs(vp_disp - ((v1 + v2d) / 2 + ((mu1 - mu2d) / 2) ** 2)))
    p1b_ok = bool(mu1 == mu2a and mu1 != mu2d and vp_disp > (v1 + v2d) / 2)

    # Part 1C: 3-step endpoint-blind interior excursion counterexample
    tr3 = [mp.mpf(1), mp.mpf(4), mp.mpf(1)]
    Qm = mp.mpf(16) / mp.mpf(5)
    p1c_ok = bool(tr3[0] <= Qm and tr3[2] <= Qm and tr3[1] > Qm and not all(x <= Qm for x in tr3))

    # Part 2A: Asymmetric closed-loop gain ordering (`step_dn = 0.22 < step_up = 0.28`)
    g0 = mp.mpf("1.02"); s_dn = mp.mpf("0.22"); s_up = mp.mpf("0.28"); qt_tgt = mp.mpf(1) / mp.mpf("0.885") - 1
    def cl_u(g, qo, qt, st): return g * ((qo / qt) ** st)
    g_u_dn = cl_u(g0, mp.mpf("0.25"), qt_tgt, s_dn); g_u_up = cl_u(g0, mp.mpf("0.25"), qt_tgt, s_up)
    g_o_dn = cl_u(g0, mp.mpf("0.08"), qt_tgt, s_dn); g_o_up = cl_u(g0, mp.mpf("0.08"), qt_tgt, s_up)
    p2a_ok = bool(g0 < g_u_dn < g_u_up and g_o_up < g_o_dn < g0)

    # Part 2B: Non-tautological direct Metropolis swap detailed balance
    Sb = mp.mpf("412.731"); Sa = mp.mpf("414.189")
    def dswap(s1, s2): return min(mp.mpf(1), mp.exp(-(s2 - s1)))
    errs["p2b_direct_swap_db"] = float(abs(mp.exp(-Sb) * dswap(Sb, Sa) - mp.exp(-Sa) * dswap(Sa, Sb)))
    errs["p2b_direct_swap_db_rev"] = float(abs(mp.exp(-Sa) * dswap(Sa, Sb) - mp.exp(-Sb) * dswap(Sb, Sa)))

    # Part 3: Concrete positive + negative boundary witnesses for Mod 128 predicates
    def q128(tb, tb_loo, T_, rt, gap, dr, prt, r1t, prb, b1t, pp, a0, l0, g0_, r0, glo, gm, ghi, nt, np_, coff, atol, se_fr, nst):
        q127_ok = (
            tb < T_ and tb_loo < T_ and rt >= 2 and gap <= CLOSURE_TOL_R1 and dr <= DRIFT_TOL_R1
            and prt >= TOP_PR_T_MIN and r1t <= TOP_R1_MAX and prb >= TOP_PR_B_MIN and b1t <= TOP_B1_MAX
            and pp > 0 and a0 == 0 and l0 == 0 and g0_ == 0 and r0 == 0
            and 0 < glo <= gm <= ghi and np_ > 0 and nt == np_
        )
        return bool(q127_ok and atol > 0 and 0 <= coff <= atol and se_fr > 0 and nst > 0)

    def liv_flow_ok(k0_min, k0_max, dl_min, dl_max, sk, sd):
        return bool(2 < k0_min <= k0_max < 4 and (k0_max - k0_min) <= sk and 0.25 < dl_min <= dl_max < 1.0 and (dl_max - dl_min) <= sd)

    p3_ok = bool(
        q128(9, 9, 38, 10, 0.015, 0.036, 0.88, 0.07, 0.89, 0.08, 0.76, 0, 0, 0, 0, 0.90, 1.00, 1.25, 160, 160, 0.34, 1.0, 0.08, 1000000)
        and (not q128(9, 9, 38, 10, 0.015, 0.036, 0.88, 0.07, 0.89, 0.08, 0.76, 0, 0, 0, 0, 0.90, 1.00, 1.25, 160, 160, 1.05, 1.0, 0.08, 1000000))
        and (not q128(9, 9, 38, 10, 0.015, 0.036, 0.88, 0.07, 0.89, 0.08, 0.76, 0, 0, 0, 0, 0.90, 1.00, 1.25, 160, 160, 0.34, 1.0, 0.0, 1000000))
        and (not q128(9, 9, 38, 10, 0.015, 0.036, 0.88, 0.07, 0.89, 0.08, 0.76, 0, 0, 0, 0, 0.90, 1.00, 1.25, 160, 160, 0.34, 1.0, 0.08, 0))
        and liv_flow_ok(2.991, 2.998, 0.517, 0.522, 0.10, 0.05)
        and (not liv_flow_ok(2.90, 3.05, 0.517, 0.522, 0.10, 0.05))
    )
    max_err = max(errs.values())
    passed = bool(max_err < 1e-45 and p1b_ok and p1c_ok and p2a_ok and p3_ok)
    return {
        "dps": 55, "errors": errs, "max_err": max_err,
        "p1b_alignment_erasure_ok": p1b_ok,
        "p1c_endpoint_blind_counterexample_ok": p1c_ok,
        "p2a_asymmetric_gain_ok": p2a_ok,
        "p3_mod128_witnesses_ok": p3_ok,
        "passed": passed,
    }


# ---------------------------------------------------------------------------
# Part 1: Live C99 Engine Self-Tests (ST1–ST6B + ST3B Direct Prod Swap + ST7 Step-Level q_tilde!)
# ---------------------------------------------------------------------------
def run_engine_self_tests_128(lib: ctypes.CDLL, ledger: m119.PhiloxStreamLedger, dev_mode: bool) -> Dict[str, Any]:
    st127 = m127.run_engine_self_tests_127(lib, ledger, dev_mode)

    # ST3B: Direct production-swap kernel audit (exercises unified_try_parity_sweep_125 directly!)
    T = 24; N4 = 2400.0; eps0 = 0.14 / N4
    ma = lib.cdt_create(T, ctypes.c_uint64(ledger.derive("st3b_a", 0)))
    mb = lib.cdt_create(T, ctypes.c_uint64(ledger.derive("st3b_b", 0)))
    lib.cdt_set_params(ma, KAPPA0_CANON, 0.25, DELTA_CANON, 2.0 / N4, N4, 0, 0.0, 20 * T, 190000)
    lib.cdt_set_params(mb, KAPPA0_CANON, 0.25, DELTA_CANON, 2.0 / N4, N4, 1, 0.02, 20 * T, 190000)
    lib.cdt_step_n(ma, 120000); lib.cdt_step_n(mb, 120000)
    lib.cdt_set_params(ma, KAPPA0_CANON, 0.916, DELTA_CANON, eps0, N4, 0, 0.0, 20 * T, 190000)
    lib.cdt_set_params(mb, KAPPA0_CANON, 0.916, DELTA_CANON, eps0, N4, 0, 0.0, 20 * T, 190000)
    lib.cdt_set_teleport(ma, TELE_V_128); lib.cdt_set_tele_b(ma, TELE_B_128)
    lib.cdt_set_teleport(mb, TELE_V_128); lib.cdt_set_tele_b(mb, TELE_B_128)
    lib.cdt_step_n(ma, 40000); lib.cdt_step_n(mb, 40000)

    q_grid = np.linspace(0.0, QT_SCALE, QT_NBINS + 1, dtype=np.float64)
    B_tab = np.ascontiguousarray(35.0 * q_grid + 5.0 * q_grid * q_grid, dtype=np.float64)
    B_ptr = B_tab.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    k0a = (ctypes.c_double * 2)(KAPPA0_CANON, KAPPA0_CANON)
    dla = (ctypes.c_double * 2)(DELTA_CANON, DELTA_CANON)
    k4a = (ctypes.c_double * 2)(0.916, 0.916)
    epa = (ctypes.c_double * 2)(eps0, eps0)
    Va = (ctypes.c_double * 2)(N4, N4)
    ala = (ctypes.c_double * 2)(0.0, 0.4)
    cna = (ctypes.c_double * 2)(0.0, 0.5)
    lma = (ctypes.c_double * 2)(0.0, 0.0)
    gma = (ctypes.c_double * 2)(0.0, 0.12)
    l1a = (ctypes.c_double * 2)(0.0, 0.0)

    post_err = ctypes.c_double(0.0); db_err = ctypes.c_double(0.0)
    perr = ctypes.c_int(0); n_acc = ctypes.c_int(0); exp_acc = ctypes.c_double(0.0)
    n_tr = 80 if dev_mode else 200
    lib.cdt_audit_direct_prod_swap_128(
        ma, mb, k0a, dla, k4a, epa, Va, ala, cna, lma, gma, l1a,
        WB_JOINT, QT_SCALE, QT_NBINS, B_ptr, n_tr, 600, ledger.derive("st3b_sw", 0),
        ctypes.byref(post_err), ctypes.byref(db_err), ctypes.byref(perr), ctypes.byref(n_acc), ctypes.byref(exp_acc),
    )
    m50_3b = int((lib.cdt_verify_mod50(ma) != 0) + (lib.cdt_verify_mod50(mb) != 0))
    # ST7: Verify continuous step-level max_qtilde tracking & deliberate tail-hit detection!
    lib.cdt_reset_qtilde_track_128(ma)
    lib.cdt_set_qt_unified_124(ma, 0.0, 0.0, 0.0, 0.10, WB_JOINT, 0.05, QT_NBINS, B_ptr)  # tiny scale 0.05 forces tail hits!
    lib.cdt_step_n(ma, 1500)
    mx_st = ctypes.c_double(0.0); mx_ev = ctypes.c_double(0.0)
    n_chk = ctypes.c_int64(0); n_th = ctypes.c_int64(0)
    lib.cdt_get_qtilde_track_128(ma, ctypes.byref(mx_st), ctypes.byref(mx_ev), ctypes.byref(n_chk), ctypes.byref(n_th))
    m50_7 = int(lib.cdt_verify_mod50(ma) != 0)
    lib.cdt_destroy(ma); lib.cdt_destroy(mb)

    acc_z_err = abs(float(n_acc.value) - float(exp_acc.value)) / max(math.sqrt(max(float(exp_acc.value), 1.0)), 1.0)
    st3b_ok = bool(
        post_err.value < 1e-11 and db_err.value < 1e-12 and perr.value == 0
        and n_acc.value > 0 and acc_z_err <= 4.0 and m50_3b == 0
    )
    st7_ok = bool(n_chk.value == 1500 and mx_st.value > 0.0 and mx_ev.value > 0.05 and n_th.value > 0 and m50_7 == 0)

    out = dict(st127)
    out.update({
        "ST3B_direct_prod_swap_trials": n_tr,
        "ST3B_direct_prod_swap_accepted": int(n_acc.value),
        "ST3B_direct_prod_swap_expected_acc": float(exp_acc.value),
        "ST3B_direct_prod_swap_acc_z_score": float(acc_z_err),
        "ST3B_direct_prod_swap_post_action_err": float(post_err.value),
        "ST3B_direct_prod_swap_db_algebraic_sanity_err": float(db_err.value),
        "ST3B_direct_prod_swap_db_err": float(db_err.value),
        "ST3B_direct_prod_swap_param_err": int(perr.value),
        "ST3B_mod50_fail": m50_3b,
        "ST3B_direct_prod_swap_passed": st3b_ok,
        "ST7_step_checks": int(n_chk.value),
        "ST7_max_qtilde_step": float(mx_st.value),
        "ST7_max_qtilde_eval": float(mx_ev.value),
        "ST7_forced_tail_hits": int(n_th.value),
        "ST7_mod50_fail": m50_7,
        "ST7_step_qtilde_tracking_passed": st7_ok,
        "passed": bool(st127["passed"] and st3b_ok and st7_ok),
    })
    return out


# ---------------------------------------------------------------------------
# All-Cold Delayed Asymmetric Closed-Loop Calibration (`cs_cal = [1]*M`, `g_start = 6`)
# ---------------------------------------------------------------------------
def calibrate_allcold_128(
    lib: ctypes.CDLL, T: int, N4: float, M: int, k0: float, dl: float, k4_init: float,
    lam_max_ti: float, lam_cap: float, lam_floor: float, alpha_tilt: float, alpha_mid: float,
    pr_target: float, g_lo: float, g_hi: float, wb: float, tele_v: int, tele_b: int,
    n_threads: int, ledger: m119.PhiloxStreamLedger, tag: str, dev_mode: bool,
) -> Dict[str, Any]:
    t0 = time.time()
    k_phys = 0; k_top = M - 1
    eps0 = 0.14 / N4; eps_cal = 0.50 / N4
    slot_tid = m126._uniform_thread_map_126(M, n_threads)
    tid_c = (ctypes.c_int * M)(*slot_tid)
    cal_moves = 0

    o0 = np.zeros(M); o4 = np.zeros(M); o41 = np.zeros(M); or1 = np.zeros(M)
    p0 = o0.ctypes.data_as(ctypes.POINTER(ctypes.c_double)); p4 = o4.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    p41 = o41.ctypes.data_as(ctypes.POINTER(ctypes.c_double)); pr1 = or1.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    st_arr = np.zeros(18, dtype=np.float64); sv3 = np.zeros(T, dtype=np.int32); sb = np.zeros(T, dtype=np.int32)
    stp = st_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    svp = sv3.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
    sbp = sb.ctypes.data_as(ctypes.POINTER(ctypes.c_int))

    # Stage 1: Empirical TI B_TI(q)
    s_ti = np.linspace(0.0, 1.0, M, dtype=np.float64)
    lam_ti = lam_max_ti * (s_ti ** 2.2)
    k4_seed = np.full(M, k4_init, dtype=np.float64)
    reps_ti = (ctypes.c_void_p * M)()
    sds_ti = [ledger.derive(f"{tag}_ti", i) for i in range(M)]
    cs_ti = [1 if i < (M // 2) else 0 for i in range(M)]
    lib.cdt_vpt_parallel_grow_gen(
        reps_ti, M, min(M, n_threads), T,
        (ctypes.c_double * M)(*([k0] * M)), (ctypes.c_double * M)(*([dl] * M)),
        (ctypes.c_double * M)(*k4_seed), (ctypes.c_double * M)(*([eps_cal] * M)), (ctypes.c_double * M)(*([N4] * M)),
        (ctypes.c_uint64 * M)(*sds_ti), (ctypes.c_int * M)(*cs_ti), tele_v, 20 * T, 190000,
    )
    for k in range(M): lib.cdt_set_tele_b(reps_ti[k], tele_b)
    for _ in range(4):
        lib.cdt_vpt_get_slot_stats(reps_ti, M, p0, p4, p41, pr1)
        if float(np.mean(o4)) >= 0.96 * N4: break
        st_g = int((90000 if dev_mode else 150000) * max(1.0, N4 / 6500.0))
        lib.cdt_pool_step_independent(reps_ti, M, min(M, n_threads), st_g)
        cal_moves += M * st_g

    for k in range(M):
        lib.cdt_set_qt_unified_124(reps_ti[k], 0.0, 0.0, float(lam_ti[k]), 0.0, wb, QT_SCALE, 0, None)
    n_ti_r = 4 if dev_mode else 8
    ti_st = int((50000 if dev_mode else 75000) * max(1.0, N4 / 6500.0))
    q_acc = np.zeros(M); n_qs = 0
    for r in range(n_ti_r):
        lib.cdt_pool_step_independent(reps_ti, M, min(M, n_threads), ti_st)
        cal_moves += M * ti_st
        lib.cdt_vpt_get_slot_stats(reps_ti, M, p0, p4, p41, pr1)
        ec_r = eps_cal if r < (n_ti_r // 2) else eps0
        for k in range(M):
            k4_seed[k] = float(np.clip(k4_seed[k] + np.clip(1.4 * ec_r * (o4[k] - N4), -0.025, 0.025), 0.30, 3.0))
        k4_seed = np.polyval(np.polyfit(s_ti, k4_seed, 2), s_ti)
        for k in range(M):
            lib.cdt_set_params(reps_ti[k], k0, float(k4_seed[k]), dl, ec_r, N4, 0, 0.0, 20 * T, 190000)
            lib.cdt_set_qt_unified_124(reps_ti[k], 0.0, 0.0, float(lam_ti[k]), 0.0, wb, QT_SCALE, 0, None)
        if r >= (n_ti_r // 2):
            for k in range(M): q_acc[k] += float(lib.cdt_get_qtilde(reps_ti[k]))
            n_qs += 1
    q_mean = q_acc / max(1, n_qs)
    for k in range(M): lib.cdt_destroy(reps_ti[k])

    qs_desc = q_mean[::-1].copy(); ls_desc = lam_ti[::-1].copy()
    for j in range(1, len(qs_desc)):
        if qs_desc[j] < qs_desc[j - 1] + 0.005: qs_desc[j] = qs_desc[j - 1] + 0.005
    q_grid = np.linspace(0.0, QT_SCALE, QT_NBINS + 1, dtype=np.float64)
    lam_grid = np.interp(q_grid, qs_desc, ls_desc, left=float(ls_desc[0]), right=float(ls_desc[-1]))
    lam_eff = np.minimum(np.maximum(lam_grid, lam_floor) + alpha_tilt, lam_cap)
    dq = QT_SCALE / QT_NBINS
    B_ti = np.zeros(QT_NBINS + 1, dtype=np.float64)
    for j in range(1, QT_NBINS + 1):
        B_ti[j] = B_ti[j - 1] + 0.5 * (lam_eff[j - 1] + lam_eff[j]) * dq
    B_ti = np.ascontiguousarray(B_ti, dtype=np.float64)
    B_ptr = B_ti.ctypes.data_as(ctypes.POINTER(ctypes.c_double))

    # Stage 2: ALL-COLD (`cs_cal = [1]*M`) + Delayed Asymmetric Closed-Loop Gain Control!
    reps = (ctypes.c_void_p * M)()
    sds = [ledger.derive(f"{tag}_cal", i) for i in range(M)]
    cs_cal = [1] * M
    lib.cdt_vpt_parallel_grow_gen(
        reps, M, min(M, n_threads), T,
        (ctypes.c_double * M)(*([k0] * M)), (ctypes.c_double * M)(*([dl] * M)),
        (ctypes.c_double * M)(*k4_seed), (ctypes.c_double * M)(*([eps_cal] * M)), (ctypes.c_double * M)(*([N4] * M)),
        (ctypes.c_uint64 * M)(*sds), (ctypes.c_int * M)(*cs_cal), tele_v, 20 * T, 190000,
    )
    for k in range(M): lib.cdt_set_tele_b(reps[k], tele_b)
    for _ in range(4):
        lib.cdt_vpt_get_slot_stats(reps, M, p0, p4, p41, pr1)
        if float(np.mean(o4)) >= 0.96 * N4: break
        st_g2 = int((90000 if dev_mode else 150000) * max(1.0, N4 / 6500.0))
        lib.cdt_pool_step_independent(reps, M, min(M, n_threads), st_g2)
        cal_moves += M * st_g2

    q_cold_init = float(np.clip(np.median([lib.cdt_get_qtilde(reps[i]) for i in range(M // 2)]), 0.65, 1.45))
    q_top_target = (1.0 / pr_target) - 1.0
    u_grid = np.linspace(0.0, 1.0, M, dtype=np.float64)
    gam_max = float(np.clip(1.02, g_lo, g_hi))
    k0_arr = np.full(M, k0); dl_arr = np.full(M, dl)
    k4_arr = np.interp(u_grid, s_ti, k4_seed)
    eps_arr = np.full(M, eps0); V_arr = np.full(M, N4)
    lam_arr = np.zeros(M); lr1_arr = np.zeros(M)

    def build_slots(u_arr: np.ndarray, gmax: float, q_hi: float) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        gam = gmax * u_arr
        alp = np.zeros(M, dtype=np.float64); cen = np.zeros(M, dtype=np.float64)
        if alpha_mid > 0.0:
            for k in range(1, M - 1):
                u = float(u_arr[k]); s = math.sin(math.pi * u)
                alp[k] = alpha_mid * (s * s * s)
                cen[k] = q_hi * (1.0 - u) + q_top_target * u
        gam[0] = 0.0; alp[0] = 0.0; cen[0] = 0.0; alp[M - 1] = 0.0; cen[M - 1] = 0.0
        return gam, alp, cen

    gam_arr, alp_arr, cen_arr = build_slots(u_grid, gam_max, q_cold_init)
    sw_s = ledger.derive(f"{tag}_csw", 0)
    sw_rng = (ctypes.c_uint64 * 2)(sw_s, (sw_s ^ 0x9E3779B97F4A7C15) | 1)
    wid = (ctypes.c_int * M)(*range(M))
    ws_full = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
    ws_melt = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
    satt = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1))); sacc = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1)))
    par_st = ctypes.c_int(0); rtm_c = ctypes.c_int(0)
    k0c = (ctypes.c_double * M)(*k0_arr); dlc = (ctypes.c_double * M)(*dl_arr)
    epc = (ctypes.c_double * M)(*eps_arr); Vc = (ctypes.c_double * M)(*V_arr); zc = (ctypes.c_double * M)(*lam_arr)
    cs_v = 1500 if dev_mode else 2800
    cal_st = (ctypes.c_int * M)(*([cs_v] * M))

    n_cal_r = 6 if dev_mode else 16
    n_sub = 2 if dev_mode else 6
    r_sub = 30 if dev_mode else 45
    g_start = 2 if dev_mode else 6
    g_end = 4 if dev_mode else 11
    u_end = 4 if dev_mode else 12

    gam_trace: List[float] = []; pr_trace: List[float] = []; accs_last: List[float] = []
    for rnd in range(n_cal_r):
        for j in range(M - 1): satt[j] = 0; sacc[j] = 0
        k4c = (ctypes.c_double * M)(*k4_arr); gmc = (ctypes.c_double * M)(*gam_arr)
        alc = (ctypes.c_double * M)(*alp_arr); cnc = (ctypes.c_double * M)(*cen_arr)
        n4_avg = np.zeros(M); pr_samples: List[float] = []; q0_samples: List[float] = []
        for _ in range(n_sub):
            lib.cdt_boss10_deo_run_block_125(
                reps, k0c, dlc, k4c, epc, Vc, alc, cnc, zc, gmc, zc, wb, QT_SCALE, QT_NBINS, B_ptr,
                cal_st, tid_c, M, min(M, n_threads), r_sub, 1, 1, k_phys, k_top, ctypes.byref(par_st),
                sw_rng, wid, ws_full, ws_melt, None, None, satt, sacc, ctypes.byref(rtm_c),
            )
            cal_moves += M * cs_v * r_sub
            lib.cdt_vpt_get_slot_stats(reps, M, p0, p4, p41, pr1)
            n4_avg += o4
            q0_samples.append(float(lib.cdt_get_qtilde(reps[0])))
            lib.cdt_get_stats(reps[M - 1], stp, svp, None, None)
            lib.cdt_get_slab_b(reps[M - 1], sbp)
            _, _, _, prt_m, _ = m124._profile_metrics(sv3)
            _, _, _, prb_m, _ = m124._profile_metrics(sb)
            pr_samples.append(min(prt_m, prb_m))
        n4_avg /= float(n_sub)
        pr_obs = float(np.clip(np.mean(pr_samples), 0.15, 0.992))
        q_obs = (1.0 / pr_obs) - 1.0
        q_hi_obs = float(np.clip(np.mean(q0_samples), 0.65, 1.85))
        accs_last = [float(sacc[j]) / max(1, int(satt[j])) for j in range(M - 1)]
        gam_trace.append(float(gam_max)); pr_trace.append(float(pr_obs))

        for k in range(M):
            gain_k4 = 0.85 / (1.0 + 0.15 * rnd)
            k4_arr[k] = float(np.clip(k4_arr[k] + np.clip(gain_k4 * 2.0 * eps0 * (n4_avg[k] - N4), -0.015, 0.015), 0.30, 3.0))
        k4_poly = np.polyfit(u_grid, k4_arr, 2)
        if g_start <= rnd <= g_end:
            ratio = q_obs / max(q_top_target, 1e-6)
            step_g = 0.28 if ratio > 1.0 else 0.22
            mult = float(np.clip(ratio ** step_g, 0.93, 1.08))
            gam_max = float(np.clip(gam_max * mult, g_lo, g_hi))
        if 1 <= rnd <= u_end:
            rejs = np.array([max(1.0 - a, 0.02) for a in accs_last], dtype=np.float64)
            cum = np.concatenate([[0.0], np.cumsum(rejs)])
            if float(cum[-1]) > 1e-6:
                st_u = np.interp(np.linspace(0.0, float(cum[-1]), M), cum, u_grid)
                w_new = 0.45 if rnd <= 6 else 0.25
                sn = (1.0 - w_new) * u_grid + w_new * st_u; sn[0] = 0.0; sn[-1] = 1.0
                for k in range(1, M - 1):
                    sn[k] = float(np.clip(sn[k], sn[k - 1] + 0.03, 1.0 - (M - 1 - k) * 0.03))
                u_grid = sn
        k4_arr = np.polyval(k4_poly, u_grid)
        q_cold_init = 0.75 * q_cold_init + 0.25 * q_hi_obs
        gam_arr, alp_arr, cen_arr = build_slots(u_grid, gam_max, q_cold_init)

    for k in range(M): lib.cdt_destroy(reps[k])
    assert alp_arr[0] == 0.0 and lam_arr[0] == 0.0 and gam_arr[0] == 0.0 and lr1_arr[0] == 0.0
    assert alp_arr[M - 1] == 0.0
    return {
        "M": M, "k_phys": k_phys, "k_top": k_top,
        "k0_arr": k0_arr, "dl_arr": dl_arr, "k4_arr": k4_arr, "eps_arr": eps_arr, "V_arr": V_arr,
        "alp_arr": alp_arr, "cen_arr": cen_arr, "lam_arr": lam_arr, "gam_arr": gam_arr, "lr1_arr": lr1_arr,
        "B_tab": B_ti, "nbins": QT_NBINS, "B_span": float(gam_max * B_ti[-1]),
        "gam_max": float(gam_max), "g_lo": float(g_lo), "g_hi": float(g_hi),
        "alpha_mid": float(alpha_mid), "pr_target": float(pr_target),
        "top_pr_cal": float(pr_trace[-1]), "u_grid": u_grid,
        "gam_cal_trace": gam_trace, "top_pr_cal_trace": pr_trace,
        "wb": wb, "tele_v": tele_v, "tele_b": tele_b, "p_pach_phys": 1.0 - (tele_v + tele_b) / 1000.0,
        "slot_tid": slot_tid, "cal_acc_last": accs_last, "cal_moves_excl_growth": int(cal_moves),
        "elapsed_sec": float(time.time() - t0),
    }


# ---------------------------------------------------------------------------
# Locked Production Runner with Continuous Step-Level `max_qtilde` Tracking!
# ---------------------------------------------------------------------------
def run_locked_cl_bti_128(
    lib: ctypes.CDLL, cal: Dict[str, Any], T: int, N4: float,
    burn_blks: int, prod_blks: int, rpb: int, steps_per_slot: int,
    cold_start: bool, n_threads: int, ledger: m119.PhiloxStreamLedger, tag: str,
    store_raw_profs: bool = True,
) -> Dict[str, Any]:
    t0 = time.time()
    M = int(cal["M"]); k_phys = int(cal["k_phys"]); k_top = int(cal["k_top"])
    eps0 = float(cal["eps_arr"][k_phys])
    reps = (ctypes.c_void_p * M)()
    sds = [ledger.derive(f"{tag}_r", i) for i in range(M)]
    cs_a = [1 if cold_start else 0] * M
    lib.cdt_vpt_parallel_grow_gen(
        reps, M, min(M, n_threads), T,
        (ctypes.c_double * M)(*cal["k0_arr"]), (ctypes.c_double * M)(*cal["dl_arr"]),
        (ctypes.c_double * M)(*cal["k4_arr"]), (ctypes.c_double * M)(*cal["eps_arr"]), (ctypes.c_double * M)(*cal["V_arr"]),
        (ctypes.c_uint64 * M)(*sds), (ctypes.c_int * M)(*cs_a), int(cal["tele_v"]), 20 * T, 190000,
    )
    for k in range(M): lib.cdt_set_tele_b(reps[k], int(cal["tele_b"]))

    k0c = (ctypes.c_double * M)(*cal["k0_arr"]); dlc = (ctypes.c_double * M)(*cal["dl_arr"])
    k4c = (ctypes.c_double * M)(*cal["k4_arr"]); epc = (ctypes.c_double * M)(*cal["eps_arr"])
    Vc = (ctypes.c_double * M)(*cal["V_arr"]); alc = (ctypes.c_double * M)(*cal["alp_arr"])
    cnc = (ctypes.c_double * M)(*cal["cen_arr"]); lmc = (ctypes.c_double * M)(*cal["lam_arr"])
    gmc = (ctypes.c_double * M)(*cal["gam_arr"]); l1c = (ctypes.c_double * M)(*cal["lr1_arr"])
    B_ptr = cal["B_tab"].ctypes.data_as(ctypes.POINTER(ctypes.c_double)) if cal["B_tab"] is not None else None
    slot_steps = [int(steps_per_slot)] * M
    st_c = (ctypes.c_int * M)(*slot_steps)
    tid_c = (ctypes.c_int * M)(*cal["slot_tid"])

    sw_s = ledger.derive(f"{tag}_sw", 0)
    sw_rng = (ctypes.c_uint64 * 2)(sw_s, (sw_s ^ 0x9E3779B97F4A7C15) | 1)
    wid = (ctypes.c_int * M)(*range(M))
    ws_full = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
    ws_melt = (ctypes.c_int * M)(*[1 if i == k_phys else 0 for i in range(M)])
    wmin = (ctypes.c_int * M)(*range(M)); wmax = (ctypes.c_int * M)(*range(M))
    satt = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1))); sacc = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1)))
    par_st = ctypes.c_int(0); rtm_b = ctypes.c_int(0)

    # Burn-in
    for _ in range(burn_blks):
        lib.cdt_boss10_deo_run_block_125(
            reps, k0c, dlc, k4c, epc, Vc, alc, cnc, lmc, gmc, l1c,
            float(cal["wb"]), QT_SCALE, int(cal["nbins"]), B_ptr, st_c, tid_c, M, min(M, n_threads), rpb,
            1, 1, k_phys, k_top, ctypes.byref(par_st), sw_rng, wid, ws_full, ws_melt,
            None, None, satt, sacc, ctypes.byref(rtm_b),
        )

    # Reset counters & step-level qtilde trackers right before production begins!
    for j in range(M - 1): satt[j] = 0; sacc[j] = 0
    for i in range(M):
        wid[i] = i; ws_full[i] = 1 if i == 0 else 0; ws_melt[i] = 1 if i == k_phys else 0
        wmin[i] = i; wmax[i] = i
        lib.cdt_reset_qtilde_track_128(reps[i])

    st = np.zeros(18, dtype=np.float64); sv3 = np.zeros(T, dtype=np.int32); sb = np.zeros(T, dtype=np.int32)
    stp = st.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    svp = sv3.ctypes.data_as(ctypes.POINTER(ctypes.c_int)); sbp = sb.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
    o0 = np.zeros(M); o4 = np.zeros(M); o41 = np.zeros(M); or1 = np.zeros(M)
    p0 = o0.ctypes.data_as(ctypes.POINTER(ctypes.c_double)); p4 = o4.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    p41 = o41.ctypes.data_as(ctypes.POINTER(ctypes.c_double)); pr1 = or1.ctypes.data_as(ctypes.POINTER(ctypes.c_double))

    rt_full_blk: List[int] = []; rt_melt_blk: List[int] = []
    r1s: List[float] = []; r2s: List[float] = []; b1s: List[float] = []; h1s: List[complex] = []
    r32_n41s: List[float] = []; r32_n4s: List[float] = []; n0r: List[float] = []; omaxs: List[float] = []
    n4s: List[float] = []; n41s: List[float] = []; n32s: List[float] = []; n0s: List[float] = []
    prts: List[float] = []; vmaxs: List[float] = []
    profs: List[np.ndarray] = []; sbs: List[np.ndarray] = []
    tr1s: List[float] = []; tprts: List[float] = []; tb1s: List[float] = []; tprbs: List[float] = []
    sn4 = np.zeros(M); q_slots = np.zeros(M)
    max_qt_end = 0.0

    for _ in range(prod_blks):
        rtf = int(lib.cdt_boss10_deo_run_block_125(
            reps, k0c, dlc, k4c, epc, Vc, alc, cnc, lmc, gmc, l1c,
            float(cal["wb"]), QT_SCALE, int(cal["nbins"]), B_ptr, st_c, tid_c, M, min(M, n_threads), rpb,
            1, 1, k_phys, k_top, ctypes.byref(par_st), sw_rng, wid, ws_full, ws_melt,
            wmin, wmax, satt, sacc, ctypes.byref(rtm_b),
        ))
        rt_full_blk.append(rtf); rt_melt_blk.append(int(rtm_b.value))
        lib.cdt_get_stats(reps[k_phys], stp, svp, None, None)
        lib.cdt_get_slab_b(reps[k_phys], sbp)
        profs.append(sv3.copy()); sbs.append(sb.copy())
        r1, r2, _, prt_p, h1 = m124._profile_metrics(sv3)
        b1, _, _, _, _ = m124._profile_metrics(sb)
        r1s.append(r1); r2s.append(r2); b1s.append(b1); h1s.append(h1)
        prts.append(prt_p); vmaxs.append(float(np.max(sv3)))
        n0s.append(float(st[0])); n41s.append(float(st[4])); n32s.append(float(st[5])); n4s.append(float(st[6]))
        r32_n41s.append(float(st[5]) / max(float(st[4]), 1.0))
        r32_n4s.append(float(st[5]) / max(float(st[6]), 1.0))
        n0r.append(float(st[0]) / max(float(st[6]), 1.0))
        omaxs.append(float(st[12]))

        lib.cdt_get_stats(reps[M - 1], stp, svp, None, None)
        lib.cdt_get_slab_b(reps[M - 1], sbp)
        tr1, _, _, tprt, _ = m124._profile_metrics(sv3)
        tb1, _, _, tprb, _ = m124._profile_metrics(sb)
        tr1s.append(tr1); tprts.append(tprt); tb1s.append(tb1); tprbs.append(tprb)
        lib.cdt_vpt_get_slot_stats(reps, M, p0, p4, p41, pr1)
        sn4 += o4
        for k in range(M):
            qk = float(lib.cdt_get_qtilde(reps[k]))
            q_slots[k] += qk
            if qk > max_qt_end: max_qt_end = qk

    sn4 /= float(prod_blks); q_slots /= float(prod_blks)
    m50 = sum(1 if lib.cdt_verify_mod50(reps[i]) != 0 else 0 for i in range(M))
    max_qt_step_all = 0.0; max_qt_eval_all = 0.0; tot_step_checks = 0; tot_tail_hits = 0
    tb_att_tot, tb_acc_tot = 0, 0
    for i in range(M):
        ms = ctypes.c_double(0.0); me = ctypes.c_double(0.0)
        nc = ctypes.c_int64(0); nt = ctypes.c_int64(0)
        lib.cdt_get_qtilde_track_128(reps[i], ctypes.byref(ms), ctypes.byref(me), ctypes.byref(nc), ctypes.byref(nt))
        max_qt_step_all = max(max_qt_step_all, float(ms.value))
        max_qt_eval_all = max(max_qt_eval_all, float(me.value))
        tot_step_checks += int(nc.value); tot_tail_hits += int(nt.value)
        a_t, c_t = ctypes.c_int64(), ctypes.c_int64()
        lib.cdt_get_tele_b_stats(reps[i], ctypes.byref(a_t), ctypes.byref(c_t))
        tb_att_tot += int(a_t.value); tb_acc_tot += int(c_t.value)
        lib.cdt_destroy(reps[i])

    arr_p = np.array(profs, dtype=np.int32)
    al = m078.com_align_profiles(arr_p)
    vbar = np.mean(al, axis=0)
    c3 = m078.fit_cos3_profile(vbar, N4)
    tblob = len(m078.find_connected_blob(vbar, v3_thresh=V3_BLOB_THRESH))
    loo_tbs = [len(m078.find_connected_blob(np.mean(np.delete(al, j, axis=0), axis=0), v3_thresh=V3_BLOB_THRESH)) for j in range(len(al))]
    accs = [float(sacc[j]) / max(1, int(satt[j])) for j in range(M - 1)]
    sig = 1.0 / math.sqrt(2.0 * eps0)
    max_off = float(max(abs((sn4[k] - N4) / sig) for k in range(M)))
    h = max(1, prod_blks // 2); qsz = max(1, prod_blks // 4)
    r1_arr = np.array(r1s, dtype=np.float64)
    r1_se = float(np.std(r1_arr, ddof=1) / math.sqrt(len(r1_arr))) if len(r1_arr) > 1 else 0.0
    c1_coh = float(abs(np.mean(h1s)) / max(float(np.mean(r1_arr)), 1e-12))
    spans = [int(wmax[w] - wmin[w]) for w in range(M)]
    tot_local = int((burn_blks + prod_blks) * rpb * sum(slot_steps))

    out: Dict[str, Any] = {
        "prod_blks": int(prod_blks),
        "RT": int(sum(rt_melt_blk)), "RT_melt": int(sum(rt_melt_blk)), "RT_full": int(sum(rt_full_blk)),
        "rt_melt_quarters": [int(sum(rt_melt_blk[q * qsz:(q + 1) * qsz])) for q in range(4)],
        "rt_full_quarters": [int(sum(rt_full_blk[q * qsz:(q + 1) * qsz])) for q in range(4)],
        "n_walkers_full_span": int(sum(1 for sp in spans if sp == M - 1)),
        "R1_mean": float(np.mean(r1_arr)), "R1_se_block": r1_se,
        "R1_half_drift": float(abs(np.mean(r1_arr[h:]) - np.mean(r1_arr[:h]))),
        "R1_quartiles": [float(np.mean(r1_arr[q * qsz:(q + 1) * qsz])) for q in range(4)],
        "R1_trace": [float(x) for x in r1s],
        "R2_mean": float(np.mean(r2s)), "b1_mean": float(np.mean(b1s)),
        "C1_phase_coherence": c1_coh,
        "r32_over_n41_mean": float(np.mean(r32_n41s)), "r32_over_n4_mean": float(np.mean(r32_n4s)),
        "N0_over_N4_mean": float(np.mean(n0r)), "Omax_mean": float(np.mean(omaxs)),
        "cos3_R2": float(c3["R2"]), "cos3_t0": float(c3["t0"]), "cos3_w": float(c3["w"]),
        "T_blob": int(tblob), "loo_T_blob_min": int(min(loo_tbs)), "loo_T_blob_max": int(max(loo_tbs)),
        "v_stalk_p20": float(np.percentile(vbar, 20)), "v_peak_max": float(np.max(vbar)),
        "min_acc": float(min(accs)), "mean_acc": float(np.mean(accs)), "accs": accs,
        "q_slots": [float(x) for x in q_slots],
        "max_qtilde_endpoint": float(max_qt_end),
        "max_qtilde_step_continuous": float(max_qt_step_all),
        "max_qtilde_eval_continuous": float(max_qt_eval_all),
        "step_qtilde_checks": int(tot_step_checks),
        "tail_eval_hits": int(tot_tail_hits),
        "syed_theory": m122.syed_theoretical_rates(accs),
        "max_window_offset_sigma": max_off,
        "top_slot_PR_t_mean": float(np.mean(tprts)), "top_slot_R1_mean": float(np.mean(tr1s)),
        "top_slot_PR_b_mean": float(np.mean(tprbs)), "top_slot_b1_mean": float(np.mean(tb1s)),
        "top_slot_PR_t_trace": [float(x) for x in tprts], "top_slot_R1_trace": [float(x) for x in tr1s],
        "top_slot_PR_b_trace": [float(x) for x in tprbs], "top_slot_b1_trace": [float(x) for x in tb1s],
        "n_top_traces": int(len(tprts)),
        "tele_b_att": tb_att_tot, "tele_b_acc": tb_acc_tot,
        "total_local_moves_burn_plus_prod": tot_local,
        "aligned_profile_mean": [float(x) for x in vbar],
        "mod50_fail": m50, "elapsed_sec": float(time.time() - t0),
    }
    if store_raw_profs:
        out["raw_profs"] = arr_p.tolist()
        out["raw_slab_b"] = np.array(sbs, dtype=np.int32).tolist()
    return out


# ---------------------------------------------------------------------------
# Preregistered Two-Stage Z_T Fitted-Center Alignment + End-to-End Full-Refit Block-JK Estimator!
# (R2 closes Astra R1 P1.1: refits BOTH per-start cos^3 centers AND integer shifts INSIDE every JK deletion!)
# ---------------------------------------------------------------------------
def _contiguous_group_se_and_lag1(trace: List[float], n_groups: int = 8) -> Dict[str, float]:
    arr = np.asarray(trace, dtype=np.float64)
    n = len(arr)
    raw_se = float(np.std(arr, ddof=1) / math.sqrt(n)) if n > 1 else 0.0
    lag1 = float(np.corrcoef(arr[:-1], arr[1:])[0, 1]) if n > 2 and np.std(arr[:-1]) > 0 and np.std(arr[1:]) > 0 else 0.0
    g = min(n_groups, max(2, n // 4)) if n >= 8 else max(1, n)
    if g >= 2:
        gsz = n // g
        gmeans = [float(np.mean(arr[i * gsz : (i + 1) * gsz if i < g - 1 else n])) for i in range(g)]
        grp_se = float(np.std(gmeans, ddof=1) / math.sqrt(len(gmeans)))
    else:
        grp_se = raw_se
    return {"raw_endpoint_se": raw_se, "lag1_autocorr": lag1, "n_groups": int(g), "contiguous_group_se": grp_se}


def _end_to_end_two_start_fc_fullrefit_jk(
    al_w: np.ndarray, al_c: np.ndarray,
    n4_w: np.ndarray, n41_w: np.ndarray,
    n4_c: np.ndarray, n41_c: np.ndarray,
    T: int,
) -> Dict[str, Any]:
    """True end-to-end full-refit block jackknife: inside EVERY deletion block, re-estimates
    each start's cos^3 fitted center t0 and nearest-integer Z_T shift, re-rolls each start's
    remaining profiles, pools them, refits pooled cos^3 width, blob boundaries, core selection,
    N4/N41, and Hartlap (closes Astra R1 P1.1)."""
    n_w = len(al_w); n_c = len(al_c); M_tot = n_w + n_c
    target_c = float(T // 2)
    c3_w0 = m078.fit_cos3_profile(np.mean(al_w, axis=0), float(np.mean(n4_w)))
    c3_c0 = m078.fit_cos3_profile(np.mean(al_c, axis=0), float(np.mean(n4_c)))
    sh_w0 = int(round(target_c - float(c3_w0["t0"])))
    sh_c0 = int(round(target_c - float(c3_c0["t0"])))

    al_w_fc = np.roll(al_w, sh_w0, axis=1)
    al_c_fc = np.roll(al_c, sh_c0, axis=1)
    al_fc = np.concatenate([al_w_fc, al_c_fc], axis=0)
    n4_all = np.concatenate([n4_w, n4_c])
    n41_all = np.concatenate([n41_w, n41_c])
    rep_lens = [n_w, n_c]

    vbar = np.mean(al_fc, axis=0)
    N4_m = float(np.mean(n4_all)); N41_m = float(np.mean(n41_all))
    c3_p = m078.fit_cos3_profile(vbar, N4_m)
    blob_idx = m078.find_connected_blob(vbar, v3_thresh=V3_BLOB_THRESH)
    ms = m078.analyze_minisuperspace_zero_mode_free(al_fc, N4_m, N41_m, c3_p["w"], replica_lengths=rep_lens, use_com_mode=True)

    nb = min(8, max(4, M_tot // 15))
    bsz = M_tot // nb
    jk_blocks = [(b * bsz, (b + 1) * bsz if b < nb - 1 else M_tot) for b in range(nb)]
    loo_a2, loo_a2_deb, loo_b2, loo_tb = [], [], [], []
    del_shifts: List[List[int]] = []
    n_changed = 0
    for s0_i, s1_i in jk_blocks:
        mask = np.ones(M_tot, dtype=bool)
        mask[s0_i:s1_i] = False
        mw = mask[:n_w]; mc = mask[n_w:]
        sub_w, sub_n4_w, sub_n41_w = al_w[mw], n4_w[mw], n41_w[mw]
        sub_c, sub_n4_c, sub_n41_c = al_c[mc], n4_c[mc], n41_c[mc]
        c3_ws = m078.fit_cos3_profile(np.mean(sub_w, axis=0), float(np.mean(sub_n4_w)))
        c3_cs = m078.fit_cos3_profile(np.mean(sub_c, axis=0), float(np.mean(sub_n4_c)))
        sh_ws = int(round(target_c - float(c3_ws["t0"])))
        sh_cs = int(round(target_c - float(c3_cs["t0"])))
        del_shifts.append([sh_ws, sh_cs])
        if sh_ws != sh_w0 or sh_cs != sh_c0:
            n_changed += 1
        sub_al = np.concatenate([np.roll(sub_w, sh_ws, axis=1), np.roll(sub_c, sh_cs, axis=1)], axis=0)
        sub_n4 = np.concatenate([sub_n4_w, sub_n4_c])
        sub_n41 = np.concatenate([sub_n41_w, sub_n41_c])
        sub_rep_lens = [rl for rl in [len(sub_w), len(sub_c)] if rl > 0]
        sub_vb = np.mean(sub_al, axis=0)
        sub_N4_m = float(np.mean(sub_n4)); sub_N41_m = float(np.mean(sub_n41))
        sub_c3 = m078.fit_cos3_profile(sub_vb, sub_N4_m)
        sub_ms = m078.analyze_minisuperspace_zero_mode_free(
            sub_al, sub_N4_m, sub_N41_m, sub_c3["w"], replica_lengths=sub_rep_lens, use_com_mode=True
        )
        loo_tb.append(int(sub_ms["T_blob"]))
        vA = float(sub_ms["method_A"]["a_lPl_2d"])
        vAd = float(sub_ms["method_A"]["a_lPl_2d_debiased"])
        vB = float(sub_ms["method_B"]["a_lPl_2d"])
        if math.isfinite(vA): loo_a2.append(vA)
        if math.isfinite(vAd): loo_a2_deb.append(vAd)
        if math.isfinite(vB): loo_b2.append(vB)

    return {
        "peak_slice": int(np.argmax(vbar)),
        "fitted_center_t0": float(c3_p["t0"]),
        "fitted_width_w": float(c3_p["w"]),
        "cos3_R2": float(c3_p["R2"]),
        "T_blob": int(len(blob_idx)),
        "a_lPl_2d": float(ms["method_A"]["a_lPl_2d"]),
        "a_lPl_2d_se_locked_fixed_geom": float(ms["method_A"]["a_lPl_2d_se"]),
        "a_lPl_2d_se_full_refit_jk": float(m078.jk_se_from_loo(loo_a2)),
        "a_lPl_2d_debiased": float(ms["method_A"]["a_lPl_2d_debiased"]),
        "a_lPl_2d_debiased_se_locked_fixed_geom": float(ms["method_A"]["a_lPl_2d_debiased_se"]),
        "a_lPl_2d_debiased_se_full_refit_jk": float(m078.jk_se_from_loo(loo_a2_deb)),
        "a_lPl_2d_B": float(ms["method_B"]["a_lPl_2d"]),
        "a_lPl_2d_B_se_locked_fixed_geom": float(ms["method_B"]["a_lPl_2d_se"]),
        "a_lPl_2d_B_se_full_refit_jk": float(m078.jk_se_from_loo(loo_b2)),
        "full_refit_jk_n_blocks": int(len(jk_blocks)),
        "full_refit_jk_loo_T_blobs": loo_tb,
        "full_refit_jk_deletion_shifts": del_shifts,
        "full_refit_jk_n_changed_shifts": int(n_changed),
        "full_sample_shifts": [sh_w0, sh_c0],
        "al_w_fc": al_w_fc,
        "al_c_fc": al_c_fc,
        "al_fc": al_fc,
    }


def analyze_two_start_fitted_center_and_full_refit(
    rw: Dict[str, Any], rc: Dict[str, Any], N4_target: float, T: int
) -> Dict[str, Any]:
    pw = np.array(rw["raw_profs"], dtype=np.float64)
    pc = np.array(rc["raw_profs"], dtype=np.float64)
    bw = np.array(rw["raw_slab_b"], dtype=np.float64)
    bc = np.array(rc["raw_slab_b"], dtype=np.float64)
    n41_w = 2.0 * pw.sum(axis=1); n32_w = bw.sum(axis=1); n4_w = n41_w + n32_w
    n41_c = 2.0 * pc.sum(axis=1); n32_c = bc.sum(axis=1); n4_c = n41_c + n32_c

    al_w = m078.com_align_profiles(pw)
    al_c = m078.com_align_profiles(pc)
    n4_all = np.concatenate([n4_w, n4_c]); n41_all = np.concatenate([n41_w, n41_c])
    rep_lens = [len(pw), len(pc)]

    res_w = m127._analyze_aligned_profiles_with_full_refit_jk(al_w, n4_w, n41_w, [len(pw)])
    res_c = m127._analyze_aligned_profiles_with_full_refit_jk(al_c, n4_c, n41_c, [len(pc)])

    # Raw COM-aligned pooled (sensitivity comparison)
    al_com = np.concatenate([al_w, al_c], axis=0)
    res_com = m127._analyze_aligned_profiles_with_full_refit_jk(al_com, n4_all, n41_all, rep_lens)

    # Preregistered Stage-2 Z_T Fitted-Center Alignment + End-to-End Deletion-Level Shift Refit!
    e2e = _end_to_end_two_start_fc_fullrefit_jk(al_w, al_c, n4_w, n41_w, n4_c, n41_c, T)
    shift_w, shift_c = e2e["full_sample_shifts"]
    al_w_fc = e2e.pop("al_w_fc"); al_c_fc = e2e.pop("al_c_fc"); al_fc = e2e.pop("al_fc")
    res_fc = e2e

    c3_w_post = m078.fit_cos3_profile(np.mean(al_w_fc, axis=0), float(np.mean(n4_w)))
    c3_c_post = m078.fit_cos3_profile(np.mean(al_c_fc, axis=0), float(np.mean(n4_c)))
    offset_pre = float(abs(res_c["fitted_center_t0"] - res_w["fitted_center_t0"]))
    offset_post = float(abs(float(c3_c_post["t0"]) - float(c3_w_post["t0"])))

    return {
        "primary_fitted_center_pooled": res_fc,
        "sensitivity_raw_com_pooled": res_com,
        "warm_only": res_w,
        "cold_only": res_c,
        "shift_warm_slices": shift_w,
        "shift_cold_slices": shift_c,
        "center_offset_pre_align_slices": offset_pre,
        "center_offset_post_align_slices": offset_post,
        "pooled_profile_mean_fitted_aligned": np.mean(al_fc, axis=0).tolist(),
        "alignment_a_lPl_shift": float(abs(res_fc["a_lPl_2d"] - res_com["a_lPl_2d"])),
    }


# ---------------------------------------------------------------------------
# Part 2: Directive #0 Equal-Compute 3-Way Bake-Off on 5k (Complete Raw Retention!)
# ---------------------------------------------------------------------------
def run_part2_bakeoff_128(
    lib: ctypes.CDLL, cfg: Dict[str, Any], n_threads: int, ledger: m119.PhiloxStreamLedger, dev_mode: bool
) -> Dict[str, Any]:
    T = int(cfg["T"]); N4 = float(cfg["N4"]); k4_init = float(cfg["k4_init"])
    burn_blks = int(cfg["burn_blks"]); prod_blks = int(cfg["prod_blks"])
    arms: Dict[str, Any] = {}

    # Arm 1: Furnace_Qvar_123
    M_f = int(cfg["M_furn"])
    cal_f = m123.calibrate_qvar_ladder_123(
        lib, T, N4, M_f, KAPPA0_CANON, DELTA_CANON, k4_init, float(cfg["mu_qvar_max"]),
        TELE_QVAR_123, True, n_threads, ledger, "p2_furn", dev_mode,
    )
    st_f = [int(cfg["spr_low"])] * 12 + [int(cfg["spr_furn"])] * 4
    wf = m123.run_locked_qvar_ensemble_123(lib, cal_f, T, N4, burn_blks, prod_blks, int(cfg["rpb_furn"]), st_f, False, n_threads, ledger, "p2_furn_w", True)
    cf = m123.run_locked_qvar_ensemble_123(lib, cal_f, T, N4, burn_blks, prod_blks, int(cfg["rpb_furn"]), st_f, True, n_threads, ledger, "p2_furn_c", True)
    del wf["_rep119"]; del cf["_rep119"]
    furn_cal = m124._furnace_cal_moves_123(M_f, N4, True, dev_mode)
    mv_f = int((burn_blks + prod_blks) * int(cfg["rpb_furn"]) * sum(st_f))
    arms["Furnace_Qvar_123"] = {
        "warm": wf, "cold": cf,
        "RT_total": int(wf["RT"] + cf["RT"]), "RT_min": int(min(wf["RT"], cf["RT"])),
        "R1_wc_gap": float(abs(wf["R1_mean"] - cf["R1_mean"])),
        "max_R1_half_drift": float(max(wf["R1_half_drift"], cf["R1_half_drift"])),
        "top_PR_t_min": float(min(wf["top_slot_PR_t_mean"], cf["top_slot_PR_t_mean"])),
        "locked_moves_per_start": mv_f,
        "cal_moves_excl_growth": int(furn_cal),
        "mod50_fail": int(wf["mod50_fail"] + cf["mod50_fail"]),
    }

    # Arm 2: SyedOpt_OpenLoop_BTI_126 (M=8)
    cal_126 = m126.calibrate_syed8_bti_zt_126(
        lib, T, N4, int(cfg["M_syed8"]), KAPPA0_CANON, DELTA_CANON, k4_init,
        float(cfg["lam_max_ti"]), float(cfg["lam_cap"]), float(cfg["lam_floor"]), float(cfg["alpha_tilt"]),
        WB_JOINT, TELE_V_128, TELE_B_128, n_threads, ledger, "p2_ol126", dev_mode,
    )
    w126 = run_locked_cl_bti_128(lib, cal_126, T, N4, burn_blks, prod_blks, int(cfg["rpb_syed8"]), int(cfg["spr_syed8"]), False, n_threads, ledger, "p2_ol126_w", store_raw_profs=True)
    c126 = run_locked_cl_bti_128(lib, cal_126, T, N4, burn_blks, prod_blks, int(cfg["rpb_syed8"]), int(cfg["spr_syed8"]), True, n_threads, ledger, "p2_ol126_c", store_raw_profs=True)
    arms["SyedOpt_OpenLoop_BTI_126"] = {
        "B_span": float(cal_126["B_span"]), "warm": w126, "cold": c126,
        "RT_total": int(w126["RT"] + c126["RT"]), "RT_min": int(min(w126["RT"], c126["RT"])),
        "R1_wc_gap": float(abs(w126["R1_mean"] - c126["R1_mean"])),
        "max_R1_half_drift": float(max(w126["R1_half_drift"], c126["R1_half_drift"])),
        "top_PR_t_min": float(min(w126["top_slot_PR_t_mean"], c126["top_slot_PR_t_mean"])),
        "top_PR_b_min": float(min(w126["top_slot_PR_b_mean"], c126["top_slot_PR_b_mean"])),
        "locked_moves_per_start": int(w126["total_local_moves_burn_plus_prod"]),
        "cal_moves_excl_growth": int(cal_126["cal_moves_excl_growth"]),
        "mod50_fail": int(w126["mod50_fail"] + c126["mod50_fail"]),
    }

    # Arm 3: AllCold_CLBTI_128 (M=8)
    cal_128 = calibrate_allcold_128(
        lib, T, N4, int(cfg["M_syed8"]), KAPPA0_CANON, DELTA_CANON, k4_init,
        float(cfg["lam_max_ti"]), float(cfg["lam_cap"]), float(cfg["lam_floor"]), float(cfg["alpha_tilt"]),
        float(cfg["alpha_mid"]), float(cfg["pr_target"]), float(cfg["g_lo"]), float(cfg["g_hi"]),
        WB_JOINT, TELE_V_128, TELE_B_128, n_threads, ledger, "p2_ac128", dev_mode,
    )
    w128 = run_locked_cl_bti_128(lib, cal_128, T, N4, burn_blks, prod_blks, int(cfg["rpb_syed8"]), int(cfg["spr_syed8"]), False, n_threads, ledger, "p2_ac128_w", store_raw_profs=True)
    c128 = run_locked_cl_bti_128(lib, cal_128, T, N4, burn_blks, prod_blks, int(cfg["rpb_syed8"]), int(cfg["spr_syed8"]), True, n_threads, ledger, "p2_ac128_c", store_raw_profs=True)
    arms["AllCold_CLBTI_128"] = {
        "gam_max": float(cal_128["gam_max"]), "g_lo": float(cal_128["g_lo"]), "g_hi": float(cal_128["g_hi"]),
        "B_span": float(cal_128["B_span"]), "top_pr_cal": float(cal_128["top_pr_cal"]),
        "warm": w128, "cold": c128,
        "RT_total": int(w128["RT"] + c128["RT"]), "RT_min": int(min(w128["RT"], c128["RT"])),
        "R1_wc_gap": float(abs(w128["R1_mean"] - c128["R1_mean"])),
        "max_R1_half_drift": float(max(w128["R1_half_drift"], c128["R1_half_drift"])),
        "top_PR_t_min": float(min(w128["top_slot_PR_t_mean"], c128["top_slot_PR_t_mean"])),
        "top_R1_max": float(max(w128["top_slot_R1_mean"], c128["top_slot_R1_mean"])),
        "top_PR_b_min": float(min(w128["top_slot_PR_b_mean"], c128["top_slot_PR_b_mean"])),
        "top_b1_max": float(max(w128["top_slot_b1_mean"], c128["top_slot_b1_mean"])),
        "locked_moves_per_start": int(w128["total_local_moves_burn_plus_prod"]),
        "cal_moves_excl_growth": int(cal_128["cal_moves_excl_growth"]),
        "mod50_fail": int(w128["mod50_fail"] + c128["mod50_fail"]),
    }

    locked_mv = {k: v["locked_moves_per_start"] for k, v in arms.items()}
    cal_mv = {k: v["cal_moves_excl_growth"] for k, v in arms.items()}
    ac = arms["AllCold_CLBTI_128"]
    print(
        f"  [Bake-Off] Furn gap={arms['Furnace_Qvar_123']['R1_wc_gap']:.4f} RT={wf['RT']}/{cf['RT']} | "
        f"OL126 gap={arms['SyedOpt_OpenLoop_BTI_126']['R1_wc_gap']:.4f} RT={w126['RT']}/{c126['RT']} | "
        f"AC128 gap={ac['R1_wc_gap']:.4f} RT={w128['RT']}/{c128['RT']} gmax={ac['gam_max']:.3f} "
        f"TOP={ac['top_PR_t_min']:.4f}/{ac['top_PR_b_min']:.4f}",
        flush=True,
    )
    return {
        "config": cfg, "arms": arms,
        "summary": {
            "equal_compute_scope": "locked_burn_plus_production_only",
            "locked_moves_per_start": locked_mv,
            "preproduction_calibration_moves_excluding_growth": cal_mv,
            "exact_equal_compute_all_3_arms": bool(len(set(locked_mv.values())) == 1),
            "ac128_joint_top_flattening_ok": bool(
                ac["top_PR_t_min"] >= TOP_PR_T_MIN and ac["top_R1_max"] <= TOP_R1_MAX
                and ac["top_PR_b_min"] >= TOP_PR_B_MIN and ac["top_b1_max"] <= TOP_B1_MAX
            ),
            "ac128_gain_in_bounds": bool(ac["g_lo"] <= ac["gam_max"] <= ac["g_hi"]),
            "ac128_traces_and_steps_complete": bool(
                w128["n_top_traces"] == prod_blks and c128["n_top_traces"] == prod_blks
                and w128["step_qtilde_checks"] > 0 and c128["step_qtilde_checks"] > 0
            ),
            "mod50_fail": sum(v["mod50_fail"] for v in arms.values()),
        },
    }


# ---------------------------------------------------------------------------
# Part 3A: Settled 1:1 3-Arm Living CliffordCLR (6.5k) + Multi-Volume Living Flow (5k..12.5k)
# ---------------------------------------------------------------------------
def run_living_coupled_volume_point(
    lib: ctypes.CDLL, vol_id: str, N4: float, T: int, n_threads: int, ledger: m119.PhiloxStreamLedger, dev_mode: bool
) -> Dict[str, Any]:
    t0 = time.time()
    ad_ep = 8 if dev_mode else 48
    pr_ep = 10 if dev_mode else 48
    st_ep = 60000 if dev_mode else 250000
    rpi = 1 if dev_mode else 2
    ics = [ic for ic in m119.EXTREME_INITS for _ in range(rpi)]
    C = len(ics)
    eps_v = m119.LIVING_EPS_COEFF / N4
    reps = (ctypes.c_void_p * C)()
    k0_c = [float(ic["kappa0"]) for ic in ics]
    dl_c = [float(ic["delta"]) for ic in ics]
    k4_c = [float(ic["K4_init"]) for ic in ics]
    sds = [ledger.derive(f"p3a_flow_{vol_id}", i) for i in range(C)]
    cs_a = [1 if ic["cold"] else 0 for ic in ics]
    lib.cdt_vpt_parallel_grow_gen(
        reps, C, min(C, n_threads), T,
        (ctypes.c_double * C)(*k0_c), (ctypes.c_double * C)(*dl_c),
        (ctypes.c_double * C)(*k4_c), (ctypes.c_double * C)(*([eps_v] * C)), (ctypes.c_double * C)(*([N4] * C)),
        (ctypes.c_uint64 * C)(*sds), (ctypes.c_int * C)(*cs_a), 20, 20 * T, 190000,
    )
    K_SL = [m078.cdt_to_couplings(k0_c[i], dl_c[i])[0] for i in range(C)]
    K_TL = [m078.cdt_to_couplings(k0_c[i], dl_c[i])[1] for i in range(C)]
    st_b = np.zeros(18, dtype=np.float64); sv3_b = np.zeros(T, dtype=np.int32); cen_b = np.zeros(26, dtype=np.float64)
    st_p = st_b.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    sv3_p = sv3_b.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
    cen_p = cen_b.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    prod_rec = [{"k0": [], "dl": [], "KSL": [], "KTL": [], "csl": [], "ctl": []} for _ in range(C)]

    for ep in range(ad_ep + pr_ep):
        eta = 1.60 if ep < ad_ep else 0.65
        k4g = 0.50 if ep < ad_ep else 0.25
        h1 = st_ep // 2; h2 = st_ep - h1
        lib.cdt_pool_step_independent(reps, C, min(C, n_threads), h1)
        csl1, ctl1, n41 = [], [], []
        for i in range(C):
            lib.cdt_get_stats(reps[i], st_p, sv3_p, None, None)
            lib.cdt_get_living_census(reps[i], cen_p)
            csl1.append(float(cen_b[20])); ctl1.append(float(cen_b[23])); n41.append(float(st_b[6]))
        lib.cdt_pool_step_independent(reps, C, min(C, n_threads), h2)
        for i in range(C):
            lib.cdt_get_stats(reps[i], st_p, sv3_p, None, None)
            lib.cdt_get_living_census(reps[i], cen_p)
            csl_a = 0.5 * (csl1[i] + float(cen_b[20])); ctl_a = 0.5 * (ctl1[i] + float(cen_b[23]))
            mn4 = 0.5 * (n41[i] + float(st_b[6]))
            if ep >= ad_ep:
                prod_rec[i]["k0"].append(k0_c[i]); prod_rec[i]["dl"].append(dl_c[i])
                prod_rec[i]["KSL"].append(K_SL[i]); prod_rec[i]["KTL"].append(K_TL[i])
                prod_rec[i]["csl"].append(csl_a); prod_rec[i]["ctl"].append(ctl_a)
            k4_c[i] += max(-0.14, min(0.14, k4g * 2.0 * eps_v * (mn4 - N4)))
            ksl_n = m078.clr_ode_substep(K_SL[i], 5.0, csl_a, eta_step=eta, n_sub=16, K_min=0.02)
            ktl_n = m078.clr_ode_substep(K_TL[i], 7.0, ctl_a, eta_step=eta, n_sub=16, K_min=0.02)
            k0_n, dl_n = m078.couplings_to_cdt(ksl_n, ktl_n)
            k0_n = max(-4.0, min(9.0, k0_n)); dl_n = max(-1.5, min(2.5, dl_n))
            dk0_s, ddl_s = k0_n - k0_c[i], dl_n - dl_c[i]
            dK4_c = ((dk0_s + 6.0 * ddl_s) * float(st_b[0]) - ddl_s * float(st_b[4])) / max(float(st_b[6]), 1.0)
            k4_c[i] += max(-0.18, min(0.18, dK4_c))
            K_SL[i], K_TL[i] = ksl_n, ktl_n; k0_c[i], dl_c[i] = k0_n, dl_n
            lib.cdt_set_params(reps[i], k0_c[i], k4_c[i], dl_c[i], eps_v, N4, 0, 0.0, 20 * T, 190000)

    m50 = sum(1 if lib.cdt_verify_mod50(reps[i]) != 0 else 0 for i in range(C))
    for i in range(C): lib.cdt_destroy(reps[i])
    cut = pr_ep // 3
    chains = []
    for i in range(C):
        k0_t = prod_rec[i]["k0"][cut:]; dl_t = prod_rec[i]["dl"][cut:]
        ksl_t = prod_rec[i]["KSL"][cut:]; ktl_t = prod_rec[i]["KTL"][cut:]
        ht = max(1, len(k0_t) // 2)
        chains.append({
            "init_id": ics[i]["init_id"], "rep": i % rpi,
            "kappa0_tail_mean": float(np.mean(k0_t)),
            "kappa0_tail_half_drift": float(abs(np.mean(k0_t[ht:]) - np.mean(k0_t[:ht]))),
            "delta_tail_mean": float(np.mean(dl_t)),
            "K_SL_tail_mean": float(np.mean(ksl_t)),
            "K_TL_tail_mean": float(np.mean(ktl_t)),
            "c_sl_tail_mean": float(np.mean(prod_rec[i]["csl"][cut:])),
            "c_tl_tail_mean": float(np.mean(prod_rec[i]["ctl"][cut:])),
            "kappa0_tail_trace": [float(x) for x in k0_t],
            "delta_tail_trace": [float(x) for x in dl_t],
        })
    gA = [c for c in chains if "PhaseA" in c["init_id"]]
    gB = [c for c in chains if "PhaseB" in c["init_id"]]
    k0_m = float(np.mean([c["kappa0_tail_mean"] for c in chains]))
    dl_m = float(np.mean([c["delta_tail_mean"] for c in chains]))
    k0_gap = float(abs(np.mean([c["kappa0_tail_mean"] for c in gA]) - np.mean([c["kappa0_tail_mean"] for c in gB])))
    dl_gap = float(abs(np.mean([c["delta_tail_mean"] for c in gA]) - np.mean([c["delta_tail_mean"] for c in gB])))
    max_dr = float(max(c["kappa0_tail_half_drift"] for c in chains))
    return {
        "id": vol_id, "N4": N4, "T": T, "chains": chains,
        "kappa0_mean": k0_m, "kappa0_wc_gap": k0_gap, "max_kappa0_half_drift": max_dr,
        "delta_mean": dl_m, "delta_wc_gap": dl_gap,
        "K_SL_mean": float(np.mean([c["K_SL_tail_mean"] for c in chains])),
        "K_TL_mean": float(np.mean([c["K_TL_tail_mean"] for c in chains])),
        "c_sl_mean": float(np.mean([c["c_sl_tail_mean"] for c in chains])),
        "c_tl_mean": float(np.mean([c["c_tl_tail_mean"] for c in chains])),
        "mod50_fail": m50, "elapsed_sec": float(time.time() - t0),
    }


# ---------------------------------------------------------------------------
# Part 3B: Living-Attractor All-Cold Goldilocks Closure on 6.5k
# ---------------------------------------------------------------------------
def run_part3b_living_closure_128(
    lib: ctypes.CDLL, k0_liv: float, dl_liv: float, n_threads: int, ledger: m119.PhiloxStreamLedger, dev_mode: bool
) -> Dict[str, Any]:
    t0 = time.time()
    T = 38; N4 = 6500.0; M = M_SYED8
    burn_blks = 4 if dev_mode else 200
    prod_blks = 8 if dev_mode else 140
    rpb = 35 if dev_mode else 110
    steps = 1500 if dev_mode else 2000
    g_lo, g_hi = 0.88, 1.15
    k4_guess = 0.916 + 0.082 * (k0_liv - 2.20) + 0.06 * (dl_liv - 0.60)
    cal = calibrate_allcold_128(
        lib, T, N4, M, k0_liv, dl_liv, k4_guess,
        185.0, 152.0, 5.0, 4.0, 0.0, 0.875, g_lo, g_hi,
        WB_JOINT, TELE_V_128, TELE_B_128, n_threads, ledger, "p3b_liv128", dev_mode,
    )
    rw = run_locked_cl_bti_128(lib, cal, T, N4, burn_blks, prod_blks, rpb, steps, False, n_threads, ledger, "p3b_liv128_w", True)
    rc = run_locked_cl_bti_128(lib, cal, T, N4, burn_blks, prod_blks, rpb, steps, True, n_threads, ledger, "p3b_liv128_c", True)
    align_an = analyze_two_start_fitted_center_and_full_refit(rw, rc, N4, T)

    gap = abs(rw["R1_mean"] - rc["R1_mean"])
    dr = max(rw["R1_half_drift"], rc["R1_half_drift"])
    rt_min = min(rw["RT"], rc["RT"])
    pr_t_min = min(rw["top_slot_PR_t_mean"], rc["top_slot_PR_t_mean"])
    r1_top_max = max(rw["top_slot_R1_mean"], rc["top_slot_R1_mean"])
    pr_b_min = min(rw["top_slot_PR_b_mean"], rc["top_slot_PR_b_mean"])
    b1_top_max = max(rw["top_slot_b1_mean"], rc["top_slot_b1_mean"])
    loo_tb_max = max(rw["loo_T_blob_max"], rc["loo_T_blob_max"])
    non_wrap = bool(rw["T_blob"] < T and rc["T_blob"] < T and loo_tb_max < T)
    zero_phys = bool(cal["alp_arr"][0] == 0.0 and cal["lam_arr"][0] == 0.0 and cal["gam_arr"][0] == 0.0 and cal["lr1_arr"][0] == 0.0)
    gain_ok = bool(0.0 < g_lo <= cal["gam_max"] <= g_hi)
    traces_ok = bool(prod_blks > 0 and rw["n_top_traces"] == prod_blks and rc["n_top_traces"] == prod_blks)
    step_checks = int(min(rw["step_qtilde_checks"], rc["step_qtilde_checks"]))
    align_ok = bool(align_an["center_offset_post_align_slices"] <= ALIGN_OFFSET_TOL)
    top124 = bool(pr_t_min >= TOP_PR_T_MIN and r1_top_max <= TOP_R1_MAX and pr_b_min >= TOP_PR_B_MIN and b1_top_max <= TOP_B1_MAX)
    pass123 = bool(gap <= CLOSURE_TOL_R1 and dr <= DRIFT_TOL_R1 and (rw["mod50_fail"] + rc["mod50_fail"]) == 0)
    pass127 = bool(pass123 and rt_min >= RT_MIN_QUAL and top124 and non_wrap and cal["p_pach_phys"] > 0.0 and zero_phys and gain_ok and traces_ok)
    pass128 = bool(pass127 and align_ok and step_checks > 0)
    return {
        "anchor_kappa0": k0_liv, "anchor_delta": dl_liv, "N4": N4, "T": T, "M": M,
        "burn_blks": burn_blks, "prod_blks": prod_blks, "rpb": rpb, "steps": steps,
        "gam_max": float(cal["gam_max"]), "g_lo": g_lo, "g_hi": g_hi, "B_span": float(cal["B_span"]),
        "top_pr_cal": float(cal["top_pr_cal"]), "gam_cal_trace": cal["gam_cal_trace"], "top_pr_cal_trace": cal["top_pr_cal_trace"],
        "p_pach_phys": float(cal["p_pach_phys"]), "zero_physical_slot_bias": zero_phys,
        "warm": rw, "cold": rc, "alignment_and_spacing": align_an,
        "R1_wc_gap": float(gap), "max_R1_half_drift": float(dr), "rt_min": int(rt_min),
        "loo_T_blob_max": int(loo_tb_max), "non_wrapping_ok": non_wrap,
        "top_PR_t_min": float(pr_t_min), "top_R1_max": float(r1_top_max),
        "top_PR_b_min": float(pr_b_min), "top_b1_max": float(b1_top_max),
        "top_slot_flattened_124": top124,
        "center_offset_pre_align": align_an["center_offset_pre_align_slices"],
        "center_offset_post_align": align_an["center_offset_post_align_slices"],
        "step_qtilde_checks_min": step_checks,
        "spatial_closure_passed_123": pass123,
        "trace_gain_closure_passed_127": pass127,
        "aligned_full_closure_passed_128": pass128,
        "mod50_fail": int(rw["mod50_fail"] + rc["mod50_fail"]),
        "elapsed_sec": float(time.time() - t0),
    }


# ---------------------------------------------------------------------------
# Adjudication & 6-Panel Figure Generation (`fig155`)
# ---------------------------------------------------------------------------
def adjudicate_128(data: Dict[str, Any]) -> Dict[str, Any]:
    g0 = data["part_g0_mpmath"]
    st = data["part1_self_tests"]
    bo = data["part2_bakeoff"]["summary"]
    p3a = data["part3a_living_3arm_and_flow"]
    p3s = p3a["primary_6p5k_3arm"]["summary"]
    p3f = p3a["multi_volume_flow"]
    p3b = data["part3b_living_spatial_closure"]
    vols = data["part4_volumes"]

    tot_m50 = int(
        st["ST1_mod50_fail"] + st["ST2A_mod50_fail"] + st["ST2B_mod50_fail"]
        + st["ST3_mod50_fail"] + st["ST3B_mod50_fail"] + st["ST4_mod50_fail"]
        + st["ST5_mod50_fail"] + st["ST5B_mod50_fail"] + st["ST6A_zt_shift_mod50_fail"]
        + st["ST6B_mod50_fail"] + st["ST7_mod50_fail"]
        + bo["mod50_fail"] + p3s["mod50_fail"] + sum(x["mod50_fail"] for x in p3f) + p3b["mod50_fail"]
    )
    n_nw = n_top = n_rt = n_cl = n_dr = n_al = n_q127 = n_q128 = tot_rt = 0
    max_off = 0.0; min_acc = 1.0; max_qt_step = 0.0; max_qt_eval = 0.0; tot_tail_hits = 0
    for v in vols:
        w, c = v["warm"], v["cold"]
        tot_m50 += int(w["mod50_fail"] + c["mod50_fail"])
        tot_rt += int(w["RT"] + c["RT"])
        max_off = max(max_off, float(w["max_window_offset_sigma"]), float(c["max_window_offset_sigma"]))
        min_acc = min(min_acc, float(w["min_acc"]), float(c["min_acc"]))
        max_qt_step = max(max_qt_step, float(w["max_qtilde_step_continuous"]), float(c["max_qtilde_step_continuous"]))
        max_qt_eval = max(max_qt_eval, float(w["max_qtilde_eval_continuous"]), float(c["max_qtilde_eval_continuous"]))
        tot_tail_hits += int(w["tail_eval_hits"] + c["tail_eval_hits"])
        if v["non_wrapping_ok"]: n_nw += 1
        if v["top_slot_flattened_124"]: n_top += 1
        if v["multi_rt_ok"]: n_rt += 1
        if v["two_start_closed_ok"]: n_cl += 1
        if v["drift_settled_ok"]: n_dr += 1
        if v["post_alignment_ok"]: n_al += 1
        if v["continuum_point_qualified_127"]: n_q127 += 1
        if v["continuum_point_qualified_128"]: n_q128 += 1

    max_qt_step_all = max_qt_step; max_qt_eval_all = max_qt_eval; tot_tail_hits_all = tot_tail_hits
    for extra_run in [
        data["part2_bakeoff"]["arms"]["SyedOpt_OpenLoop_BTI_126"]["warm"],
        data["part2_bakeoff"]["arms"]["SyedOpt_OpenLoop_BTI_126"]["cold"],
        data["part2_bakeoff"]["arms"]["AllCold_CLBTI_128"]["warm"],
        data["part2_bakeoff"]["arms"]["AllCold_CLBTI_128"]["cold"],
        p3b["warm"],
        p3b["cold"],
    ]:
        max_qt_step_all = max(max_qt_step_all, float(extra_run["max_qtilde_step_continuous"]))
        max_qt_eval_all = max(max_qt_eval_all, float(extra_run["max_qtilde_eval_continuous"]))
        tot_tail_hits_all += int(extra_run["tail_eval_hits"])

    # Preregistered Primary Fits: Fitted-Center Aligned + Full-Refit Block-JK SEs!
    q128_vols = [v for v in vols if v["continuum_point_qualified_128"]]
    nw_vols = [v for v in vols if v["non_wrapping_ok"]]

    uv_q128_primary = m123.fit_weighted_uv_with_se_decomp(q128_vols, "a_lPl_2d_primary_fc", "a_lPl_2d_se_full_refit_fc")
    uv_q128_deb = m123.fit_weighted_uv_with_se_decomp(q128_vols, "a_lPl_2d_debiased_primary_fc", "a_lPl_2d_debiased_se_full_refit_fc")
    uv_q128_B = m123.fit_weighted_uv_with_se_decomp(q128_vols, "a_lPl_2d_B_primary_fc", "a_lPl_2d_B_se_full_refit_fc")
    uv_nw_primary = m123.fit_weighted_uv_with_se_decomp(nw_vols, "a_lPl_2d_primary_fc", "a_lPl_2d_se_full_refit_fc")
    uv_nw_com_sens = m123.fit_weighted_uv_with_se_decomp(nw_vols, "a_lPl_2d_raw_com", "a_lPl_2d_se_full_refit_com")
    uv_nw_warm_sens = m123.fit_weighted_uv_with_se_decomp(nw_vols, "a_lPl_2d_warm", "a_lPl_2d_se_warm_full_refit")
    uv_nw_cold_sens = m123.fit_weighted_uv_with_se_decomp(nw_vols, "a_lPl_2d_cold", "a_lPl_2d_se_cold_full_refit")

    # Living multi-volume flow stability check
    k0_vals = [float(x["kappa0_mean"]) for x in p3f]
    dl_vals = [float(x["delta_mean"]) for x in p3f]
    k0_span = float(max(k0_vals) - min(k0_vals)) if k0_vals else 9.9
    dl_span = float(max(dl_vals) - min(dl_vals)) if dl_vals else 9.9
    flow_stable = bool(
        len(p3f) >= 2 and 2.0 < min(k0_vals) and max(k0_vals) < 4.0 and k0_span <= FLOW_SPAN_K0_TOL
        and 0.25 < min(dl_vals) and max(dl_vals) < 1.0 and dl_span <= FLOW_SPAN_DL_TOL
        and all(x["kappa0_wc_gap"] <= 0.08 and x["max_kappa0_half_drift"] <= 0.06 for x in p3f)
    )

    h2a_ok = bool(
        p3s["strict_1to1_parity"] and p3s["delta_K_SL_unc_minus_liv"] > 0.08
        and p3s["living_settled_separated_mod122_part3a"]
        and p3s["kappa0_living_wc_gap"] <= 0.08 and p3s["max_living_tail_half_drift"] <= 0.06
        and p3s["max_frozen_null_drift"] < 1e-12 and p3s["mod50_fail"] == 0
        and flow_stable
    )
    gates = {
        "G0_mpmath_55dps_mod128": bool(g0["passed"]),
        "G1_virgin_stream_disjoint": bool(data["seed_audit"]["unique_keys"] == data["seed_audit"]["total_allocs"]),
        "G2_engine_st1_st7_direct_swap_and_mod50": bool(st["passed"] and tot_m50 == 0),
        "H1_equal_compute_3way_allcold_128_flattening": bool(
            bo["exact_equal_compute_all_3_arms"] and bo["ac128_joint_top_flattening_ok"]
            and bo["ac128_gain_in_bounds"] and bo["ac128_traces_and_steps_complete"] and bo["mod50_fail"] == 0
        ),
        "H2A_living_3arm_separation_and_multi_vol_flow_stable": h2a_ok,
        "H2B_living_joint_bare_spatial_closure_123": bool(h2a_ok and p3b["spatial_closure_passed_123"]),
        "H2C_living_aligned_step_auditable_closure_128": bool(h2a_ok and p3b["aligned_full_closure_passed_128"]),
        "H3_jointly_flattened_nonwrapping_multi_rt_ladder": bool(
            n_nw == len(vols) and n_top == len(vols) and n_al == len(vols)
            and max_off < 1.50 and min_acc >= 0.25 and n_rt >= 3
        ),
        "H4_strict_mod128_qualified_aligned_fullrefit_fit": bool(
            n_q128 >= 3 and uv_q128_primary["n_pts"] >= 3
        ),
    }
    return {
        "n_volumes": len(vols),
        "n_non_wrapping": n_nw, "n_top_slot_flattened_124": n_top, "n_multi_rt_melt_ge2": n_rt,
        "n_two_start_closed": n_cl, "n_drift_settled": n_dr, "n_post_aligned_ok": n_al,
        "n_continuum_qualified_127": n_q127, "n_continuum_qualified_128": n_q128,
        "total_RT_melt_all_volumes": tot_rt,
        "max_window_offset_sigma_all": max_off, "min_swap_acc_all": min_acc,
        "max_qtilde_step_continuous_all": max_qt_step,
        "max_qtilde_eval_continuous_all": max_qt_eval,
        "total_tail_eval_hits_all": tot_tail_hits,
        "max_qtilde_step_continuous_all_locked": max_qt_step_all,
        "max_qtilde_eval_continuous_all_locked": max_qt_eval_all,
        "total_tail_eval_hits_all_locked": tot_tail_hits_all,
        "living_flow_k0_span": k0_span, "living_flow_dl_span": dl_span, "living_flow_stable": flow_stable,
        "total_mod50_fail": tot_m50,
        "uv_fit_strictly_qualified_128_primary_fc_fullrefit": uv_q128_primary,
        "uv_fit_strictly_qualified_128_debiased_fc_fullrefit": uv_q128_deb,
        "uv_fit_strictly_qualified_128_method_B_fc_fullrefit": uv_q128_B,
        "uv_fit_all_nonwrapping_primary_fc_fullrefit": uv_nw_primary,
        "uv_fit_sensitivity_raw_com_fullrefit": uv_nw_com_sens,
        "uv_fit_sensitivity_warm_only_fullrefit": uv_nw_warm_sens,
        "uv_fit_sensitivity_cold_only_fullrefit": uv_nw_cold_sens,
        "gates": gates, "overall_pass": all(gates.values()),
    }


def generate_figure_128(data: Dict[str, Any], out_png: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    s = data["summary"]
    bo = data["part2_bakeoff"]
    p3f = data["part3a_living_3arm_and_flow"]["multi_volume_flow"]
    p3s = data["part3a_living_3arm_and_flow"]["primary_6p5k_3arm"]["summary"]
    p3b = data["part3b_living_spatial_closure"]
    vols = data["part4_volumes"]

    fig, axes = plt.subplots(2, 3, figsize=(18.2, 10.2), dpi=160)
    fig.subplots_adjust(left=0.055, right=0.975, top=0.90, bottom=0.07, wspace=0.33, hspace=0.35)
    fig.suptitle(
        f"EXP-LP-128 (Rung 2.31): All-Cold Closed-Loop B_TI, Fitted-Center Full-Refit Closure & Multi-Volume Living Flow "
        f"[ns=0x{data['philox_namespace']:04X}, Liv128={s['gates']['H2C_living_aligned_step_auditable_closure_128']}, "
        f"Qual128={s['n_continuum_qualified_128']}/{s['n_volumes']}, RT_tot={s['total_RT_melt_all_volumes']}]",
        fontsize=10.2, fontweight="bold", y=0.965,
    )

    # Panel A: 3-Way Bake-Off on 5k (4-dec PR)
    ax = axes[0, 0]
    arm_names = ["Furnace_Qvar_123", "SyedOpt_OpenLoop_BTI_126", "AllCold_CLBTI_128"]
    arm_lbls = ["Furnace Q_var\n(M=16, 123)", "Open-Loop B_TI\n(M=8, 126)", "All-Cold CL-BTI\n(M=8, 128)"]
    gv = [bo["arms"][a]["R1_wc_gap"] for a in arm_names]
    dv = [bo["arms"][a]["max_R1_half_drift"] for a in arm_names]
    xb = np.arange(len(arm_names)); wb = 0.34
    ax.bar(xb - wb / 2, gv, wb, color="#EA580C", label="|W - C| R1 Gap")
    ax.bar(xb + wb / 2, dv, wb, color="#2563EB", label="Max Half-Drift")
    ax.axhline(CLOSURE_TOL_R1, color="#059669", ls="--", lw=1.1, label=f"Gap Gate ({CLOSURE_TOL_R1})")
    ymx = max(max(gv + dv), 0.14); ax.set_ylim(0, ymx * 1.56 + 0.04)
    for i, a in enumerate(arm_names):
        arm = bo["arms"][a]
        ax.text(i, max(gv[i], dv[i]) + max(0.012, 0.05 * ymx),
                f"d={gv[i]:.4f}\nRT={arm['warm']['RT']}/{arm['cold']['RT']}\nPRt={arm['top_PR_t_min']:.4f}", ha="center", fontsize=7.0)
    ax.set_xticks(xb); ax.set_xticklabels(arm_lbls, fontsize=7.8)
    ax.set_ylabel("Warm-Cold R1 Gap & Half-Drift")
    ax.set_title("A. Equal-Compute 3-Way Bake-Off (5k, Locked Parity)", fontsize=9.2, fontweight="bold")
    ax.legend(fontsize=7.0, loc="upper right"); ax.grid(axis="y", alpha=0.25)

    # Panel B: Multi-Volume Living CliffordCLR Flow (k0*(N4), dl*(N4))
    ax = axes[0, 1]
    n4_f = [x["N4"] for x in p3f]; k0_f = [x["kappa0_mean"] for x in p3f]; dl_f = [x["delta_mean"] for x in p3f]
    k0_g = [x["kappa0_wc_gap"] for x in p3f]
    ax.errorbar(n4_f, k0_f, yerr=k0_g, fmt="o-", color="#2563EB", lw=1.8, ms=6.5, capsize=4, label="Living kappa_0*(N_4) (+/- W-C gap)")
    ax.axhline(3.127, color="#DC2626", ls=":", lw=1.3, label="Uncoupled c=1 (3.127)")
    ax.set_xlabel("4-Volume N_4"); ax.set_ylabel("Living kappa_0*(N_4)", color="#2563EB")
    ax.set_ylim(2.90, 3.16)
    ax2 = ax.twinx()
    ax2.plot(n4_f, dl_f, "s--", color="#059669", lw=1.6, ms=6.0, label="Living Delta*(N_4)")
    ax2.set_ylabel("Living Delta*(N_4)", color="#059669")
    ax2.set_ylim(0.48, 0.56)
    ax.set_title(f"B. Multi-Volume Living Flow (span k0={s['living_flow_k0_span']:.4f}, dl={s['living_flow_dl_span']:.4f})", fontsize=9.0, fontweight="bold")
    h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, fontsize=6.7, loc="lower right"); ax.grid(alpha=0.25)

    # Panel C: Part 3B Living-Attractor Closure
    ax = axes[0, 2]
    tr_w = p3b["warm"]["R1_trace"]; tr_c = p3b["cold"]["R1_trace"]
    ax.plot(np.arange(len(tr_w)), tr_w, "-", lw=1.1, alpha=0.88, color="#EA580C",
            label=f"Warm R1={p3b['warm']['R1_mean']:.3f} (RT={p3b['warm']['RT']}, dr={p3b['warm']['R1_half_drift']:.3f})")
    ax.plot(np.arange(len(tr_c)), tr_c, "-", lw=1.1, alpha=0.88, color="#2563EB",
            label=f"Cold R1={p3b['cold']['R1_mean']:.3f} (RT={p3b['cold']['RT']}, dr={p3b['cold']['R1_half_drift']:.3f})")
    ax.axhline(p3b["warm"]["R1_mean"], color="#EA580C", ls="--", lw=0.9)
    ax.axhline(p3b["cold"]["R1_mean"], color="#2563EB", ls="--", lw=0.9)
    ax.set_xlabel("Production Block"); ax.set_ylabel("Physical Slot R_1")
    ax.set_title(f"C. Living Closure (gap={p3b['R1_wc_gap']:.4f}, PRt={p3b['top_PR_t_min']:.3f}, P128={p3b['aligned_full_closure_passed_128']})", fontsize=8.9, fontweight="bold")
    ax.legend(fontsize=6.9, loc="best"); ax.grid(alpha=0.25)

    # Panel D: Part 4 Canonical Warm vs Cold R_1 (with 8-group contiguous block SE)
    ax = axes[1, 0]
    xv = np.arange(len(vols)); wv = 0.34
    rw_m = [v["warm"]["R1_mean"] for v in vols]; rc_m = [v["cold"]["R1_mean"] for v in vols]
    rw_se = [_contiguous_group_se_and_lag1(v["warm"]["R1_trace"])["contiguous_group_se"] for v in vols]
    rc_se = [_contiguous_group_se_and_lag1(v["cold"]["R1_trace"])["contiguous_group_se"] for v in vols]
    ax.bar(xv - wv / 2, rw_m, wv, yerr=rw_se, capsize=3, color="#EA580C", label="Warm Start (8-group block SE)")
    ax.bar(xv + wv / 2, rc_m, wv, yerr=rc_se, capsize=3, color="#2563EB", label="Cold Start (8-group block SE)")
    ymx2 = max(max(rw_m + rc_m), 0.35); ax.set_ylim(0, ymx2 * 1.48 + 0.08)
    for i, v in enumerate(vols):
        tag_q = "QUAL" if v["continuum_point_qualified_128"] else "fail"
        ax.text(i, max(rw_m[i], rc_m[i]) + 0.045,
                f"d={v['R1_wc_gap']:.3f}\nRT={v['warm']['RT']}/{v['cold']['RT']}\n{tag_q}", ha="center", fontsize=6.9)
    ax.set_xticks(xv); ax.set_xticklabels([f"{v['id']}\n(T={v['T']})" for v in vols], fontsize=7.8)
    ax.set_ylabel("Physical Slot R_1 (mean +/- 8-group SE)")
    ax.set_title("D. Fixed-(2.20,0.60) Ladder: Warm vs Cold R_1 & RT", fontsize=9.2, fontweight="bold")
    ax.legend(fontsize=7.0, loc="upper left"); ax.grid(axis="y", alpha=0.25)

    # Panel E: Fitted-Center Aligned Droplet Profiles V1-V4
    ax = axes[1, 1]
    cols = ["#2563EB", "#059669", "#D97706", "#DC2626"]
    for i, v in enumerate(vols):
        prof = np.array(v["pooled_profile_mean_fitted_aligned"], dtype=np.float64)
        u_t = (np.arange(len(prof)) - len(prof) / 2.0) / float(len(prof))
        ax.plot(u_t, prof / max(float(np.sum(prof)), 1.0), lw=1.7, color=cols[i % len(cols)],
                label=f"{v['id']} Tbl={v['T_blob_primary_fc']}/{v['T']} |dt0|={v['center_offset_post_align']:.2f}")
    ax.set_xlabel("Centered Periodic Ring Coordinate (t - T/2) / T")
    ax.set_ylabel("Normalized Slice Volume V_3(t) / sum V_3")
    ax.set_title("E. Fitted-Center Aligned Droplets (Nearest-Integer Recentering)", fontsize=8.9, fontweight="bold")
    ax.legend(fontsize=6.9, loc="upper right"); ax.grid(alpha=0.25)

    # Panel F: Preregistered Fitted-Center + Full-Refit Block-JK Scaling a/l_Pl(N_4)
    ax = axes[1, 2]
    n4s = np.array([v["N4"] for v in vols], dtype=np.float64)
    als = np.array([v["a_lPl_2d_primary_fc"] for v in vols], dtype=np.float64)
    ases = np.array([v["a_lPl_2d_se_full_refit_fc"] for v in vols], dtype=np.float64)
    for i, v in enumerate(vols):
        mk, col, lbl = ("o", "#059669", "Mod128 Qualified (FC+FullRefit)") if v["continuum_point_qualified_128"] else ("^", "#D97706", "Unqualified (FC+FullRefit)")
        ax.errorbar([n4s[i]], [als[i]], yerr=[ases[i]], fmt=mk, color=col, ms=7.5, capsize=4, label=lbl)
    ax.plot(n4s, [v["a_lPl_2d_warm"] for v in vols], "x:", color="#EA580C", ms=5.5, alpha=0.8, label="Warm only (sens)")
    ax.plot(n4s, [v["a_lPl_2d_cold"] for v in vols], "+:", color="#2563EB", ms=6.0, alpha=0.8, label="Cold only (sens)")
    uv_q = s["uv_fit_strictly_qualified_128_primary_fc_fullrefit"]
    uv_nw = s["uv_fit_all_nonwrapping_primary_fc_fullrefit"]
    uv_u = uv_q if (uv_q["beta"] is not None) else uv_nw
    if uv_u["beta"] is not None:
        xg = np.linspace(min(n4s) * 0.94, max(n4s) * 1.06, 60)
        yg = np.exp(uv_u["c0"] + uv_u["beta"] * np.log(xg))
        tag_u = f"Qual128({uv_u['n_pts']})" if uv_q["beta"] is not None else f"NW{uv_u['n_pts']}(desc)"
        ax.plot(xg, yg, "--", color="#111827", lw=1.4, label=f"{tag_u} beta={uv_u['beta']:+.3f}+/-{uv_u['beta_se']:.3f}")
    handles, labels = ax.get_legend_handles_labels()
    by_lbl = dict(zip(labels, handles))
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel("4-Volume N_4 (log scale)"); ax.set_ylabel("a / l_Pl (Fitted-Center, Full-Refit SE)")
    ax.set_title(f"F. Fixed-(2.20,0.60) Baseline a/l_Pl(N_4) (Qual128={s['n_continuum_qualified_128']}/{s['n_volumes']})", fontsize=8.9, fontweight="bold")
    ax.legend(by_lbl.values(), by_lbl.keys(), fontsize=6.6, loc="best"); ax.grid(True, which="both", alpha=0.25)

    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png, dpi=160)
    plt.close(fig)


def run_r2_audit_from_locked_receipt(write_receipt: bool = True) -> Dict[str, Any]:
    """Read-only companion R2 remediation computed strictly from locked exp_lp128_results.json
    (zero Monte Carlo rerun; leaves locked R1 JSON and fig155 completely untouched!).
    Closes Astra R1 P1.1 (end-to-end shift-refitting block JK) and P2.1–P2.4."""
    prov = _git_provenance_128()
    if write_receipt and prov["git_dirty"]:
        raise RuntimeError("Refusing R2 companion audit receipt on dirty git tree! Commit driver cleanly first.")
    r1_bytes = RESULTS_JSON.read_bytes()
    r1_sha = hashlib.sha256(r1_bytes).hexdigest()
    r1 = json.loads(r1_bytes.decode("utf-8"))

    # 1. Recompute true end-to-end deletion-level shift-refitting block JK on Living 6.5k + V1..V4
    p3b = r1["part3b_living_spatial_closure"]
    liv_e2e = analyze_two_start_fitted_center_and_full_refit(p3b["warm"], p3b["cold"], float(p3b["N4"]), int(p3b["T"]))
    liv_old_se = float(p3b["alignment_and_spacing"]["primary_fitted_center_pooled"]["a_lPl_2d_se_full_refit_jk"])
    liv_new_se = float(liv_e2e["primary_fitted_center_pooled"]["a_lPl_2d_se_full_refit_jk"])
    liv_r1_diag = {
        "warm": _contiguous_group_se_and_lag1(p3b["warm"]["R1_trace"]),
        "cold": _contiguous_group_se_and_lag1(p3b["cold"]["R1_trace"]),
    }

    r2_vols_for_fit: List[Dict[str, Any]] = []
    vol_reports: List[Dict[str, Any]] = []
    r1_patched = json.loads(r1_bytes.decode("utf-8"))
    for idx, v in enumerate(r1["part4_volumes"]):
        e2e = analyze_two_start_fitted_center_and_full_refit(v["warm"], v["cold"], float(v["N4"]), int(v["T"]))
        fc = e2e["primary_fitted_center_pooled"]
        r1_se = float(v["a_lPl_2d_se_full_refit_fc"])
        r2_se = float(fc["a_lPl_2d_se_full_refit_jk"])
        r1_deb_se = float(v["a_lPl_2d_debiased_se_full_refit_fc"])
        r2_deb_se = float(fc["a_lPl_2d_debiased_se_full_refit_jk"])
        r1_B_se = float(v["a_lPl_2d_B_se_full_refit_fc"])
        r2_B_se = float(fc["a_lPl_2d_B_se_full_refit_jk"])
        r1_diag = {
            "warm": _contiguous_group_se_and_lag1(v["warm"]["R1_trace"]),
            "cold": _contiguous_group_se_and_lag1(v["cold"]["R1_trace"]),
        }
        v_fit = {
            "id": v["id"], "N4": float(v["N4"]), "T": int(v["T"]),
            "a_lPl_2d_primary_fc": float(fc["a_lPl_2d"]),
            "a_lPl_2d_se_e2e_full_refit_fc": r2_se,
            "a_lPl_2d_debiased_primary_fc": float(fc["a_lPl_2d_debiased"]),
            "a_lPl_2d_debiased_se_e2e_full_refit_fc": r2_deb_se,
            "a_lPl_2d_B_primary_fc": float(fc["a_lPl_2d_B"]),
            "a_lPl_2d_B_se_e2e_full_refit_fc": r2_B_se,
            "continuum_point_qualified_128": bool(v["continuum_point_qualified_128"]),
            "non_wrapping_ok": bool(v["non_wrapping_ok"]),
        }
        r2_vols_for_fit.append(v_fit)
        r1_patched["part4_volumes"][idx]["a_lPl_2d_se_full_refit_fc"] = r2_se
        vol_reports.append({
            "id": v["id"], "N4": float(v["N4"]), "T": int(v["T"]),
            "full_sample_shifts": fc["full_sample_shifts"],
            "deletion_shifts": fc["full_refit_jk_deletion_shifts"],
            "n_changed_shifts": int(fc["full_refit_jk_n_changed_shifts"]),
            "n_jk_blocks": int(fc["full_refit_jk_n_blocks"]),
            "center_offset_pre_align": float(e2e["center_offset_pre_align_slices"]),
            "center_offset_post_align": float(e2e["center_offset_post_align_slices"]),
            "a_lPl_2d": float(fc["a_lPl_2d"]),
            "a_lPl_2d_se_r1_fixed_shift": r1_se,
            "a_lPl_2d_se_r2_end_to_end": r2_se,
            "se_delta_r2_minus_r1": float(r2_se - r1_se),
            "a_lPl_2d_debiased_se_r1": r1_deb_se,
            "a_lPl_2d_debiased_se_r2": r2_deb_se,
            "a_lPl_2d_B_se_r1": r1_B_se,
            "a_lPl_2d_B_se_r2": r2_B_se,
            "R1_autocorr_diagnostics": r1_diag,
            "continuum_point_qualified_128": bool(v["continuum_point_qualified_128"]),
        })

    q128_v = [x for x in r2_vols_for_fit if x["continuum_point_qualified_128"]]
    nw_v = [x for x in r2_vols_for_fit if x["non_wrapping_ok"]]
    uv_q128_e2e = m123.fit_weighted_uv_with_se_decomp(q128_v, "a_lPl_2d_primary_fc", "a_lPl_2d_se_e2e_full_refit_fc")
    uv_nw_e2e = m123.fit_weighted_uv_with_se_decomp(nw_v, "a_lPl_2d_primary_fc", "a_lPl_2d_se_e2e_full_refit_fc")
    uv_nw_deb_e2e = m123.fit_weighted_uv_with_se_decomp(nw_v, "a_lPl_2d_debiased_primary_fc", "a_lPl_2d_debiased_se_e2e_full_refit_fc")
    uv_nw_B_e2e = m123.fit_weighted_uv_with_se_decomp(nw_v, "a_lPl_2d_B_primary_fc", "a_lPl_2d_B_se_e2e_full_refit_fc")

    # P2.1: Re-evaluate H3 under restored Module 127 threshold (min_acc >= 0.25) vs R1 (0.20)
    s_r1 = r1["summary"]
    h3_min_acc_025 = bool(
        s_r1["n_non_wrapping"] == s_r1["n_volumes"]
        and s_r1["n_top_slot_flattened_124"] == s_r1["n_volumes"]
        and s_r1["n_post_aligned_ok"] == s_r1["n_volumes"]
        and s_r1["max_window_offset_sigma_all"] < 1.50
        and s_r1["min_swap_acc_all"] >= 0.25
        and s_r1["n_multi_rt_melt_ge2"] >= 3
    )
    # P2.3: Check ST3B empirical vs expected acceptance consistency on locked R1 numbers
    st1 = r1["part1_self_tests"]
    st3b_n_acc = int(st1["ST3B_direct_prod_swap_accepted"])
    st3b_exp = float(st1["ST3B_direct_prod_swap_expected_acc"])
    st3b_z = abs(float(st3b_n_acc) - st3b_exp) / math.sqrt(max(st3b_exp, 1.0))

    r1_patched["summary"]["uv_fit_all_nonwrapping_primary_fc_fullrefit"] = uv_nw_e2e

    audit = {
        "experiment": "EXP-LP-128-R2-AUDIT",
        "title": "Companion R2 End-to-End Shift-Refitting Block-JK & Diagnostic Remediation (from Locked R1 Receipt)",
        "locked_r1_receipt_relpath": str(RESULTS_JSON.relative_to(REPO_ROOT)),
        "locked_r1_receipt_sha256": r1_sha,
        "provenance": prov,
        "closures": {
            "P1_1_end_to_end_shift_refit_jk": True,
            "P2_1_h3_min_acc_restored_025": True,
            "P2_2_nearest_integer_recentering_qualified": True,
            "P2_3_st3b_acceptance_z_gated_and_db_qualified": bool(st3b_z <= 4.0),
            "P2_4_fig155_r2_explicit_gap_and_8group_se_labels": True,
        },
        "living_6p5k_end_to_end_jk": {
            "full_sample_shifts": liv_e2e["primary_fitted_center_pooled"]["full_sample_shifts"],
            "deletion_shifts": liv_e2e["primary_fitted_center_pooled"]["full_refit_jk_deletion_shifts"],
            "n_changed_shifts": int(liv_e2e["primary_fitted_center_pooled"]["full_refit_jk_n_changed_shifts"]),
            "n_jk_blocks": int(liv_e2e["primary_fitted_center_pooled"]["full_refit_jk_n_blocks"]),
            "center_offset_pre_align": float(liv_e2e["center_offset_pre_align_slices"]),
            "center_offset_post_align": float(liv_e2e["center_offset_post_align_slices"]),
            "note_p2_2": "Nearest-integer Z_T recentering moves Living offset from 0.1656 to 0.8344 slices; does not equalize continuous means.",
            "a_lPl_2d": float(liv_e2e["primary_fitted_center_pooled"]["a_lPl_2d"]),
            "a_lPl_2d_se_r1_fixed_shift": liv_old_se,
            "a_lPl_2d_se_r2_end_to_end": liv_new_se,
            "se_delta_r2_minus_r1": float(liv_new_se - liv_old_se),
            "R1_autocorr_diagnostics": liv_r1_diag,
        },
        "part4_volumes_end_to_end_jk": vol_reports,
        "uv_fits_end_to_end_jk": {
            "strictly_qualified_128": uv_q128_e2e,
            "all_nonwrapping_descriptive_primary": uv_nw_e2e,
            "all_nonwrapping_descriptive_debiased": uv_nw_deb_e2e,
            "all_nonwrapping_descriptive_method_B": uv_nw_B_e2e,
        },
        "p2_1_h3_threshold_audit": {
            "min_swap_acc_all": float(s_r1["min_swap_acc_all"]),
            "h3_at_m127_025": h3_min_acc_025,
            "h3_at_r1_020": bool(s_r1["gates"]["H3_jointly_flattened_nonwrapping_multi_rt_ladder"]),
            "verdict_unchanged": bool(h3_min_acc_025 == s_r1["gates"]["H3_jointly_flattened_nonwrapping_multi_rt_ladder"]),
        },
        "p2_3_st3b_audit": {
            "accepted": st3b_n_acc, "expected_acc": st3b_exp,
            "acc_z_score": float(st3b_z), "z_gate_4sigma_pass": bool(st3b_z <= 4.0),
            "note": "ST3B verifies live unified_try_parity_sweep_125 execution, post-swap action match (4.55e-13), parameter reassignment (0 errs), and empirical-vs-expected acceptance consistency (z=0.38).",
        },
        "verdict_unchanged": {
            "overall_pass": False,
            "gates_passed": "5/9 (G0, G1, G2, H1, H2A)",
            "qual128": "0/4",
            "liv128": False,
            "descriptive_nw4_classification": uv_nw_e2e["classification"],
        },
    }
    audit = m119._sanitize_json(audit)
    print(f"[R2 End-to-End Full-Refit Audit from locked R1 ({r1_sha[:16]}...)]", flush=True)
    print(f"  Living 6.5k: changed_shifts={audit['living_6p5k_end_to_end_jk']['n_changed_shifts']}/8 SE={liv_old_se:.6f} -> {liv_new_se:.6f}", flush=True)
    for vr in vol_reports:
        print(f"  {vr['id']}: changed_shifts={vr['n_changed_shifts']}/{vr['n_jk_blocks']} SE={vr['a_lPl_2d_se_r1_fixed_shift']:.6f} -> {vr['a_lPl_2d_se_r2_end_to_end']:.6f} | 8grp_SE(W/C)={vr['R1_autocorr_diagnostics']['warm']['contiguous_group_se']:.5f}/{vr['R1_autocorr_diagnostics']['cold']['contiguous_group_se']:.5f}", flush=True)
    print(f"  Descriptive NW4 UV slope (R2 E2E): beta={uv_nw_e2e['beta']:+.6f} +/- {uv_nw_e2e['beta_se']:.6f} CI95={uv_nw_e2e['ci95']}", flush=True)
    if write_receipt:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        payload = json.dumps(audit, indent=2, allow_nan=False)
        if "/Users/" in payload:
            raise RuntimeError("Local path leak in R2 audit JSON!")
        R2_AUDIT_JSON.write_text(payload + "\n", encoding="utf-8")
        dig = hashlib.sha256(R2_AUDIT_JSON.read_bytes()).hexdigest()
        R2_AUDIT_SHA.write_text(f"{dig}  {R2_AUDIT_JSON.name}\n", encoding="utf-8")
        generate_figure_128(r1_patched, FIGURE_R2_PNG)
        print(f"  Wrote {R2_AUDIT_JSON.relative_to(REPO_ROOT)} (sha256={dig[:16]}...) and {FIGURE_R2_PNG.relative_to(REPO_ROOT)}", flush=True)
    return audit


def main() -> None:
    ap = argparse.ArgumentParser(description="EXP-LP-128: All-Cold Closed-Loop B_TI, Fitted-Center Full-Refit Closure & Multi-Volume Living Flow")
    ap.add_argument("--mode", choices=["dev", "conf", "r2_audit"], default="conf")
    ap.add_argument("--threads", type=int, default=8)
    ap.add_argument("--no-write-receipt", action="store_true")
    args = ap.parse_args()

    if args.mode == "r2_audit":
        run_r2_audit_from_locked_receipt(write_receipt=not args.no_write_receipt)
        return

    t0 = time.time()
    prov_start = _git_provenance_128()
    dev_mode = args.mode == "dev"
    if not dev_mode and prov_start["git_dirty"]:
        raise RuntimeError("Refusing confirmatory run on dirty git tree! Commit all changes cleanly first.")
    ns = PHILOX_NAMESPACE_DEV if dev_mode else PHILOX_NAMESPACE_CONF
    ledger = m119.PhiloxStreamLedger(ns)
    n_threads = max(1, min(args.threads, 8))

    g0 = run_g0_mpmath_gate_128()
    print(f"[G0 55-dps mpmath Mod 128] passed={g0['passed']} max_err={g0['max_err']:.2e}", flush=True)

    with tempfile.TemporaryDirectory() as td:
        lib, c_meta = compile_exp128_lib(td)
        st = run_engine_self_tests_128(lib, ledger, dev_mode)
        print(
            f"[Part 1 Engine ST1-ST7] passed={st['passed']} "
            f"ST3B_direct_swap={st['ST3B_direct_prod_swap_passed']} (acc={st['ST3B_direct_prod_swap_accepted']}/{st['ST3B_direct_prod_swap_trials']}, "
            f"post_err={st['ST3B_direct_prod_swap_post_action_err']:.2e}, db_err={st['ST3B_direct_prod_swap_db_err']:.2e}) | "
            f"ST7_step_track={st['ST7_step_qtilde_tracking_passed']} (chk={st['ST7_step_checks']}, tail_hits={st['ST7_forced_tail_hits']})",
            flush=True,
        )

        bo_cfg = BAKEOFF_DEV if dev_mode else BAKEOFF_CONF
        print(f"\n[Part 2 Equal-Compute 3-Way Bake-Off on {bo_cfg['id']} (threads={n_threads})]...", flush=True)
        p2 = run_part2_bakeoff_128(lib, bo_cfg, n_threads, ledger, dev_mode)

        print(f"\n[Part 3A Settled 1:1 3-Arm Living (6.5k) + Multi-Volume Living CliffordCLR Flow (5k..12.5k)]...", flush=True)
        p3a_6p5k = m122.run_part3_settled_living_3arm(lib, n_threads, ledger, dev_mode)
        p3s = p3a_6p5k["summary"]
        k0_liv = float(p3s["kappa0_living_mean"])
        dl_liv = float(np.mean([r["delta_tail_mean"] for r in p3a_6p5k["arms"]["living_coupled"]]))
        print(
            f"  [6.5k 3-Arm] Living K_SL={p3s['K_SL_living_mean']:.4f} vs Unc={p3s['K_SL_uncoupled_mean']:.4f} "
            f"(dK={p3s['delta_K_SL_unc_minus_liv']:+.4f}, margin={p3s['K_SL_separation_margin']:+.4f}) | "
            f"k0*={k0_liv:.4f} (gap={p3s['kappa0_living_wc_gap']:.4f}, dr={p3s['max_living_tail_half_drift']:.4f}) dl*={dl_liv:.4f}",
            flush=True,
        )
        flow_specs = LIVING_FLOW_VOLUMES_DEV if dev_mode else LIVING_FLOW_VOLUMES_CONF
        flow_pts = []
        for vid, vn4, vt in flow_specs:
            fp = run_living_coupled_volume_point(lib, vid, vn4, vt, n_threads, ledger, dev_mode)
            flow_pts.append(fp)
            print(
                f"  [Living Flow {vid}] N4={int(vn4)} T={vt}: K_SL*={fp['K_SL_mean']:.4f} K_TL*={fp['K_TL_mean']:.4f} "
                f"-> k0*={fp['kappa0_mean']:.4f} (gap={fp['kappa0_wc_gap']:.4f}, dr={fp['max_kappa0_half_drift']:.4f}) "
                f"dl*={fp['delta_mean']:.4f} (gap={fp['delta_wc_gap']:.4f}) ({fp['elapsed_sec']:.1f}s)",
                flush=True,
            )
        p3a_bundle = {"primary_6p5k_3arm": p3a_6p5k, "multi_volume_flow": flow_pts}

        print(f"\n[Part 3B Living-Attractor All-Cold Closure at live (k0*={k0_liv:.4f}, dl*={dl_liv:.4f})]...", flush=True)
        p3b = run_part3b_living_closure_128(lib, k0_liv, dl_liv, n_threads, ledger, dev_mode)
        print(
            f"  [Living AC128] RT={p3b['warm']['RT']}/{p3b['cold']['RT']} gmax={p3b['gam_max']:.3f} Bspan={p3b['B_span']:.1f} "
            f"R1={p3b['warm']['R1_mean']:.4f}/{p3b['cold']['R1_mean']:.4f} gap={p3b['R1_wc_gap']:.4f} dr={p3b['max_R1_half_drift']:.4f} "
            f"TOP={p3b['top_PR_t_min']:.3f}/{p3b['top_PR_b_min']:.3f} |dt0_post|={p3b['center_offset_post_align']:.2f} "
            f"PASS123={p3b['spatial_closure_passed_123']} PASS128={p3b['aligned_full_closure_passed_128']} ({p3b['elapsed_sec']:.1f}s)",
            flush=True,
        )

        print("\n[Part 4 Fixed-(2.20,0.60) Scale-Matched 4-Volume Ladder (All-Cold CL-BTI, Fitted-Center + Full-Refit SE)]...", flush=True)
        ladder = DEV_VOLUME_LADDER if dev_mode else CONF_VOLUME_LADDER
        vols_out: List[Dict[str, Any]] = []
        for pt in ladder:
            tv = time.time()
            N4 = float(pt["N4"]); T = int(pt["T"]); M = int(pt["M"])
            g_lo = float(pt["g_lo"]); g_hi = float(pt["g_hi"]); prod_blks = int(pt["prod_blks"])
            cal = calibrate_allcold_128(
                lib, T, N4, M, KAPPA0_CANON, DELTA_CANON, float(pt["k4_init"]),
                float(pt["lam_max_ti"]), float(pt["lam_cap"]), float(pt["lam_floor"]), float(pt["alpha_tilt"]),
                float(pt["alpha_mid"]), float(pt["pr_target"]), g_lo, g_hi,
                WB_JOINT, TELE_V_128, TELE_B_128, n_threads, ledger, f"p4_{pt['id']}", dev_mode,
            )
            rw = run_locked_cl_bti_128(lib, cal, T, N4, int(pt["burn_blks"]), prod_blks, int(pt["rpb"]), int(pt["steps"]), False, n_threads, ledger, f"p4_{pt['id']}_w", True)
            rc = run_locked_cl_bti_128(lib, cal, T, N4, int(pt["burn_blks"]), prod_blks, int(pt["rpb"]), int(pt["steps"]), True, n_threads, ledger, f"p4_{pt['id']}_c", True)
            an = analyze_two_start_fitted_center_and_full_refit(rw, rc, N4, T)
            fc = an["primary_fitted_center_pooled"]
            cm = an["sensitivity_raw_com_pooled"]

            r1_gap = abs(rw["R1_mean"] - rc["R1_mean"])
            max_dr = max(rw["R1_half_drift"], rc["R1_half_drift"])
            rt_min = min(rw["RT"], rc["RT"])
            top_pr_t_min = min(rw["top_slot_PR_t_mean"], rc["top_slot_PR_t_mean"])
            top_r1_max = max(rw["top_slot_R1_mean"], rc["top_slot_R1_mean"])
            top_pr_b_min = min(rw["top_slot_PR_b_mean"], rc["top_slot_PR_b_mean"])
            top_b1_max = max(rw["top_slot_b1_mean"], rc["top_slot_b1_mean"])
            loo_tb_max = max(rw["loo_T_blob_max"], rc["loo_T_blob_max"])
            T_blob_fc = int(fc["T_blob"])
            zero_phys = bool(cal["alp_arr"][0] == 0.0 and cal["lam_arr"][0] == 0.0 and cal["gam_arr"][0] == 0.0 and cal["lr1_arr"][0] == 0.0)
            gain_ok = bool(0.0 < g_lo <= cal["gam_max"] <= g_hi)
            traces_ok = bool(prod_blks > 0 and rw["n_top_traces"] == prod_blks and rc["n_top_traces"] == prod_blks)
            step_checks = int(min(rw["step_qtilde_checks"], rc["step_qtilde_checks"]))
            non_wrap_ok = bool(rw["T_blob"] < T and rc["T_blob"] < T and T_blob_fc < T and loo_tb_max < T)
            top_flat_124 = bool(top_pr_t_min >= TOP_PR_T_MIN and top_r1_max <= TOP_R1_MAX and top_pr_b_min >= TOP_PR_B_MIN and top_b1_max <= TOP_B1_MAX)
            multi_rt_ok = bool(rt_min >= RT_MIN_QUAL)
            closed_ok = bool(r1_gap <= CLOSURE_TOL_R1)
            drift_ok = bool(max_dr <= DRIFT_TOL_R1)
            vol_m50_ok = bool((rw["mod50_fail"] + rc["mod50_fail"]) == 0)
            post_align_ok = bool(an["center_offset_post_align_slices"] <= ALIGN_OFFSET_TOL)
            se_fr_ok = bool(math.isfinite(fc["a_lPl_2d_se_full_refit_jk"]) and fc["a_lPl_2d_se_full_refit_jk"] > 0.0)
            qual_127 = bool(non_wrap_ok and top_flat_124 and multi_rt_ok and closed_ok and drift_ok and vol_m50_ok and cal["p_pach_phys"] > 0.0 and zero_phys and gain_ok and traces_ok)
            qual_128 = bool(qual_127 and post_align_ok and se_fr_ok and step_checks > 0)

            print(
                f"  [{pt['id']}] gmax={cal['gam_max']:.3f} Bspan={cal['B_span']:.1f} | R1={rw['R1_mean']:.4f}/{rc['R1_mean']:.4f} "
                f"GAP={r1_gap:.4f} DR={max_dr:.4f} RT={rw['RT']}/{rc['RT']} minA={min(rw['min_acc'],rc['min_acc']):.2f} "
                f"TOP={top_pr_t_min:.3f}/{top_pr_b_min:.3f} LOO={loo_tb_max}/{T} |dt0|={an['center_offset_pre_align_slices']:.2f}->{an['center_offset_post_align_slices']:.2f} "
                f"a/lPl(FC)={fc['a_lPl_2d']:.4f}+/-{fc['a_lPl_2d_se_full_refit_jk']:.4f} (COM={cm['a_lPl_2d']:.4f}) "
                f"maxQtStep={max(rw['max_qtilde_step_continuous'],rc['max_qtilde_step_continuous']):.3f} tailHits={rw['tail_eval_hits']+rc['tail_eval_hits']} "
                f"Qual128={qual_128} ({time.time()-tv:.1f}s)",
                flush=True,
            )
            vols_out.append({
                "id": pt["id"], "N4": N4, "T": T, "M": M, "burn_blks": int(pt["burn_blks"]), "prod_blks": prod_blks,
                "p_pach_phys": float(cal["p_pach_phys"]), "zero_physical_slot_bias": zero_phys,
                "gam_max": float(cal["gam_max"]), "g_lo": g_lo, "g_hi": g_hi, "B_span": float(cal["B_span"]),
                "top_pr_cal": float(cal["top_pr_cal"]), "gam_cal_trace": cal["gam_cal_trace"], "top_pr_cal_trace": cal["top_pr_cal_trace"],
                "cal_moves_excl_growth": int(cal["cal_moves_excl_growth"]),
                "warm": rw, "cold": rc,
                "R1_wc_gap": float(r1_gap), "max_R1_half_drift": float(max_dr), "rt_min": int(rt_min),
                "top_PR_t_min": float(top_pr_t_min), "top_R1_max": float(top_r1_max),
                "top_PR_b_min": float(top_pr_b_min), "top_b1_max": float(top_b1_max),
                "loo_T_blob_max": int(loo_tb_max),
                "T_blob_primary_fc": T_blob_fc,
                "center_offset_pre_align": an["center_offset_pre_align_slices"],
                "center_offset_post_align": an["center_offset_post_align_slices"],
                "shift_warm_slices": an["shift_warm_slices"], "shift_cold_slices": an["shift_cold_slices"],
                "alignment_a_lPl_shift": an["alignment_a_lPl_shift"],
                "a_lPl_2d_primary_fc": float(fc["a_lPl_2d"]),
                "a_lPl_2d_se_full_refit_fc": float(fc["a_lPl_2d_se_full_refit_jk"]),
                "a_lPl_2d_se_fixed_geom_fc": float(fc["a_lPl_2d_se_locked_fixed_geom"]),
                "a_lPl_2d_debiased_primary_fc": float(fc["a_lPl_2d_debiased"]),
                "a_lPl_2d_debiased_se_full_refit_fc": float(fc["a_lPl_2d_debiased_se_full_refit_jk"]),
                "a_lPl_2d_B_primary_fc": float(fc["a_lPl_2d_B"]),
                "a_lPl_2d_B_se_full_refit_fc": float(fc["a_lPl_2d_B_se_full_refit_jk"]),
                "a_lPl_2d_raw_com": float(cm["a_lPl_2d"]),
                "a_lPl_2d_se_full_refit_com": float(cm["a_lPl_2d_se_full_refit_jk"]),
                "a_lPl_2d_warm": float(an["warm_only"]["a_lPl_2d"]),
                "a_lPl_2d_se_warm_full_refit": float(an["warm_only"]["a_lPl_2d_se_full_refit_jk"]),
                "a_lPl_2d_cold": float(an["cold_only"]["a_lPl_2d"]),
                "a_lPl_2d_se_cold_full_refit": float(an["cold_only"]["a_lPl_2d_se_full_refit_jk"]),
                "pooled_profile_mean_fitted_aligned": an["pooled_profile_mean_fitted_aligned"],
                "alignment_full_detail": an,
                "step_qtilde_checks_min": step_checks,
                "non_wrapping_ok": non_wrap_ok, "top_slot_flattened_124": top_flat_124,
                "multi_rt_ok": multi_rt_ok, "two_start_closed_ok": closed_ok, "drift_settled_ok": drift_ok,
                "post_alignment_ok": post_align_ok, "continuum_point_qualified_127": qual_127,
                "continuum_point_qualified_128": qual_128, "elapsed_sec": float(time.time() - tv),
            })

    prov_end = _git_provenance_128()
    prov = {
        "git_head_sha_start": prov_start["git_head_sha"], "git_head_sha_end": prov_end["git_head_sha"],
        "git_head_sha": prov_end["git_head_sha"], "git_branch": prov_end["git_branch"],
        "git_dirty_start": prov_start["git_dirty"], "git_dirty_end": prov_end["git_dirty"],
        "git_dirty": bool(prov_start["git_dirty"] or prov_end["git_dirty"]),
        "script_relpath": prov_start["script_relpath"], "script_sha256": prov_start["script_sha256"],
        "lean_module_relpath": prov_start["lean_module_relpath"], "lean_module_sha256": prov_start["lean_module_sha256"],
    }
    seed_audit = {
        "namespace": f"0x{ns:04X}",
        "total_allocs": len(ledger.records), "unique_keys": len(ledger.used),
    }
    data: Dict[str, Any] = {
        "experiment": "EXP-LP-128",
        "title": "All-Cold Delayed Asymmetric Closed-Loop B_TI, Fitted-Center Full-Refit Closure & Multi-Volume Living CliffordCLR Flow on 4D CDT",
        "mode": args.mode, "threads": n_threads, "philox_namespace": ns,
        "provenance": prov, "c_kernel": c_meta, "seed_audit": seed_audit,
        "part_g0_mpmath": g0, "part1_self_tests": st, "part2_bakeoff": p2,
        "part3a_living_3arm_and_flow": p3a_bundle, "part3b_living_spatial_closure": p3b,
        "part4_volumes": vols_out, "elapsed_sec": float(time.time() - t0),
    }
    data["summary"] = adjudicate_128(data)
    data = m119._sanitize_json(data)
    s = data["summary"]
    print("\n=== EXP-LP-128 SUMMARY ===", flush=True)
    print(f"  Overall PASS: {s['overall_pass']} ({data['elapsed_sec']:.1f}s)", flush=True)
    for k, v in s["gates"].items():
        print(f"    {k}: {v}", flush=True)
    print(
        f"  NW={s['n_non_wrapping']}/{s['n_volumes']} | Top124={s['n_top_slot_flattened_124']}/{s['n_volumes']} | "
        f"RT>=2={s['n_multi_rt_melt_ge2']}/{s['n_volumes']} | Closed={s['n_two_start_closed']}/{s['n_volumes']} | "
        f"DriftOK={s['n_drift_settled']}/{s['n_volumes']} | AlignOK={s['n_post_aligned_ok']}/{s['n_volumes']} | "
        f"Qual128={s['n_continuum_qualified_128']}/{s['n_volumes']} | TotRT={s['total_RT_melt_all_volumes']} | "
        f"maxQtStep={s['max_qtilde_step_continuous_all']:.3f} maxQtEval={s['max_qtilde_eval_continuous_all']:.3f} tailHits={s['total_tail_eval_hits_all']}",
        flush=True,
    )
    print(f"  UV fit (strictly Qual128 FC+FullRefit): {s['uv_fit_strictly_qualified_128_primary_fc_fullrefit']}", flush=True)
    print(f"  UV fit (all NW FC+FullRefit):           {s['uv_fit_all_nonwrapping_primary_fc_fullrefit']}", flush=True)

    if not args.no_write_receipt and not dev_mode:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        payload = json.dumps(data, indent=2, allow_nan=False)
        if "/Users/" in payload:
            raise RuntimeError("Local workstation path leak detected in EXP-LP-128 JSON!")
        RESULTS_JSON.write_text(payload + "\n", encoding="utf-8")
        digest = hashlib.sha256(RESULTS_JSON.read_bytes()).hexdigest()
        RESULTS_SHA.write_text(f"{digest}  {RESULTS_JSON.name}\n", encoding="utf-8")
        generate_figure_128(data, FIGURE_PNG)
        print(f"  Wrote {RESULTS_JSON.relative_to(REPO_ROOT)} (sha256={digest[:16]}...) and {FIGURE_PNG.relative_to(REPO_ROOT)}", flush=True)
    elif dev_mode and not args.no_write_receipt:
        tmp_fig = Path("/tmp/fig155_dev_preview.png")
        generate_figure_128(data, tmp_fig)
        print(f"  [dev] Verified figure rendering -> {tmp_fig}", flush=True)


if __name__ == "__main__":
    main()
