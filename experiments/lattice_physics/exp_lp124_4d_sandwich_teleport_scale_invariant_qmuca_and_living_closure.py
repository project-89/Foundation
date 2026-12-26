#!/usr/bin/env python3
"""
EXP-LP-124 (Rung 2.27 / Target 3C-2 — Exact Atomic Inter-Slab Sandwich Teleport `T_strict(24+42)`,
Scale-Invariant Joint Spatial+Sandwich Parseval Coordinate `q_tilde_joint`, Strictly Convex Umbrella
Barrier Erasure, Living Joint Verified-Flattening Closure & 4-Volume Bipolar Non-Wrapping UV Ladder):

Lean 4 Companion:
  Foundation/Rung2_Matter_3D/FourDSandwichTeleportScaleInvariantParsevalAndConvexUmbrellaLaw.lean
  (Module 124, Parts 1-4; 5 registered nodes: 3 .mathematics + 2 .rooted `eft_interface_bridged`)

Core Paradigm:
  "No AI, No Neural Networks — All Physics, Mathematics, and Geometry — ALWAYS ON A LIVING LATTICE (dK/dt != 0)."

Scientific Structure (Virgin Confirmatory Namespace 0x21B4; Disjoint Dev Namespace 0x21B3):
  - Allocator note: Inherited `PhiloxStreamLedger` (from `m119`) derives unique positive 31-bit
    SHA-256 stream keys (`& 0x7FFFFFFF`) passed into 64-bit C fields seeding `xoroshiro128+`.
  - Part G0: 55-digit mpmath verification of Module 124 Parts 1-3 (`T_strict(24+42)` bare-action
    invariance & exact O(1) `dQ_B` downhill flattening, degree-0 bi-scale invariance of `q_tilde_joint`,
    `q_tilde_V <= 3/17 <-> PR_t >= 17/20` duality, joint rigidity & `Fin 4` uniform-V hidden-sandwich
    witness, convex umbrella harmonic barrier erasure `Delta^2_h(F+U) > 0`, flat-histogram cancellation
    `P_0 exp(-log P_0) = 1`, unified 9-parameter `umbMucaCdtAction` swap DB & zero-bias slot-0 reduction,
    and explicit `continuumPointQualified124` & `livingJointClosure124` pass/fail witnesses).
  - Part 1:  Live C99 engine self-tests (`ST1-ST5`):
             ST1: All 7 local Pachner moves (`cdt_audit_reversibility_db`) with ALL THREE `q_tilde_joint`
                  terms active simultaneously (`alpha=25, c=0.7, lam=40, gamma_B=1.0, w_b=0.5`);
             ST2A: Strict spatial teleport `T_strict(28+82)` DB with all three `q_tilde_joint` terms active;
             ST2B: Strict atomic inter-slab sandwich teleport `T_strict(24+42)` DB (`cdt_audit_tele_b_db`)
                   verifying `n_tl_e4 == n_tl_e4_pred`, `max_db < 1e-12`, and `mod50_fail == 0`;
             ST3: Independent raw-profile (`slice_v3[]` + `slab_b[]`) recomputation 9-parameter
                  `(k0, dl, K4, eps, V, alpha, center, lin_lam, gamma_B)` swap DB;
             ST4: Live unified 9-parameter DEO alternating-parity, half-trip rejection & `0.50` FSM check;
             ST5: Top-endpoint spatial+sandwich profile flattening check on `5k (T=36)` (pure Warm vs
                  pure Cold held at `lam=240`, `T_strict(28+82)` + `T_strict(24+42)`, gating `PR_t, PR_b >= 0.85`
                  and `R_1, b_1 <= 0.12` while logging descriptive `N_0/N_4` and `O_max` telemetry);
             ST6: Multi-thread worker-assignment & exact executed-move parity check across `n_threads in {1, 4, 7, 8}`.
  - Part 2:  Directive #0 Equal-Compute 3-Way Bake-Off on `5k (T=36)` at 100% IDENTICAL locked
             burn-in + production move budgets (`equal_compute_scope = locked_burn_plus_production_only`,
             with exact dynamically computed pre-production calibration budgets disclosed separately):
             (1) `Furnace_Qvar_123` (`EXP-LP-123` baseline: extensive `Q_var`, `T_strict(28+82)` only);
             (2) `Bipolar_qJoint_T2442` (fixed-`k0` Bipolar Reservoir `B_TI(q_tilde_joint)` + `T_strict(28+82)` + `T_strict(24+42)`);
             (3) `ConvexUmb_qJoint_T2442` (strictly convex quadratic-linear umbrella `U_k(q_tilde_joint)` + `T_strict(28+82)` + `T_strict(24+42)`).
  - Part 3:  Living `CliffordCLR` (`dK/dt != 0`) Joint Bare + Spatial + Verified-Flattening Closure on `6.5k (T=38)`:
             - Part 3A: Strict 1:1 parity (`4/4/4` chains: `living_coupled`, `uncoupled_c1`, `frozen_null`),
               `24M` moves/chain, autonomously selecting `(kappa0*, Delta*)` (zero hardcoded couplings!);
             - Part 3B: Anchored live at `(kappa0*, Delta*)`, runs Flat-to-Pinned `q_tilde_joint` MUCA-DEO
               (`K_FLAT = 10`, `gamma_0 = lam_0 = 0` exact unbiased slot 0, `T_strict(28+82)` + `T_strict(24+42)`)
               from pure untouched Warm & Cold starts, testing BOTH `livingJointClosure123` and
               strengthened `livingJointClosure124` (requiring verified spatial AND sandwich top-slot flattening!).
  - Part 4:  4-Volume Non-Wrapping Continuum UV Ladder (`5k, 6.5k, 9k, 12.5k`; `T = 36, 38, 42, 46`)
             at exact canonical `(2.20, 0.60, alpha_0=lam_0=gamma_0=0)` using 100%-balanced Bipolar Reservoir
             `B_TI(q_tilde_joint)` DEO (`T_strict(28+82)` + `T_strict(24+42)`, with `N4 > 7500` volume pre-settle
             before `K_4` calibration), full anti-transient telemetry (`R_1, R_2, b_1, C_1, rt_quarters`, raw `int32`
             `raw_profs` and `raw_slab_b`), strict Module 123 & Module 124 qualification, and UV fits strictly
             separating `uv_fit_strictly_qualified_124*`, `uv_fit_all_nonwrapping*`, and `uv_fit_all_volumes_descriptive*`.
"""
from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import math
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
from experiments.lattice_physics import exp_lp120a_4d_centered_vpt_nonwrapping_living_cdt as m120a
from experiments.lattice_physics import exp_lp122_4d_ballistic_deo_melting_bridge_and_settled_living_cdt as m122
from experiments.lattice_physics import exp_lp123_4d_parseval_qvar_furnace_deo_and_living_joint_closure as m123

RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"
RESULTS_JSON = RESULTS_DIR / "exp_lp124_results.json"
RESULTS_SHA = RESULTS_DIR / "exp_lp124_results.json.sha256"
FIGURE_PNG = FIGURES_DIR / "fig151_exp_lp124_4d_sandwich_teleport_qmuca_and_living_closure.png"
R2_RESULTS_JSON = RESULTS_DIR / "exp_lp124_r2_remediation_results.json"
R2_RESULTS_SHA = RESULTS_DIR / "exp_lp124_r2_remediation_results.json.sha256"
LEAN_MODULE_PATH = (
    REPO_ROOT / "Foundation/Rung2_Matter_3D/FourDSandwichTeleportScaleInvariantParsevalAndConvexUmbrellaLaw.lean"
)

# Virgin Rung 2.27 stream namespaces (verified disjoint across entire repository)
PHILOX_NAMESPACE_CONF = 0x21B4
PHILOX_NAMESPACE_DEV = 0x21B3

KAPPA0_CANON = 2.20
DELTA_CANON = 0.60
QT_NBINS = 64
QT_SCALE = 3.2
WB_JOINT = 0.50
TELE_V_124 = 80
TELE_B_124 = 250
TELE_QVAR_123 = 100

# Unloosened Continuum & Living Qualification Thresholds (Modules 123 & 124)
CLOSURE_TOL_R1 = 0.06
DRIFT_TOL_R1 = 0.08
RT_MIN_QUAL = 2
TOP_PR_T_MIN = 0.85
TOP_R1_MAX = 0.12
TOP_PR_B_MIN = 0.85
TOP_B1_MAX = 0.12
V3_BLOB_THRESH = 55.0

# Part 2 Equal-Compute 3-Way Bake-Off on 5k (T=36):
# Exact locked burn+prod move parity across ALL 3 M=16 arms:
#   Conf: 3,600,000 moves/block exact!
#     - Furnace_Qvar_123:      100 rpb * (12*1500 + 4*4500)      = 100 * 36,000  = 3,600,000
#     - Bipolar_qJoint_T2442:   30 rpb * (3*15000 + 10*3000 + 3*15000) = 30 * 120,000 = 3,600,000
#     - ConvexUmb_qJoint_T2442: 150 rpb * (16*1500)              = 150 * 24,000  = 3,600,000
#   Dev: 1,440,000 moves/block exact!
#     - Furnace_Qvar_123:       60 rpb * (12*1000 + 4*3000)      = 60 * 24,000   = 1,440,000
#     - Bipolar_qJoint_T2442:   15 rpb * (3*12000 + 10*2400 + 3*12000) = 15 * 96,000 = 1,440,000
#     - ConvexUmb_qJoint_T2442: 90 rpb * (16*1000)               = 90 * 16,000   = 1,440,000
BAKEOFF_CONF: Dict[str, Any] = {
    "id": "Bakeoff_5k", "N4": 5000.0, "T": 36, "M": 16, "k4_init": 0.9140,
    "burn_blks": 8, "prod_blks": 20,
    "mu_qvar_max": 0.0025, "rpb_furn": 100, "spr_low": 1500, "spr_furn": 4500,
    "rpb_bip": 30, "res_bip": 15000, "mid_bip": 3000, "lam_max_ti": 320.0, "alpha_tilt": 7.5, "lam_floor": 8.5,
    "rpb_umb": 150, "spr_umb": 1500, "alpha_umb": 12.0, "lam_top_umb": 120.0,
}
BAKEOFF_DEV: Dict[str, Any] = {
    "id": "Bakeoff_5k_dev", "N4": 5000.0, "T": 36, "M": 16, "k4_init": 0.9140,
    "burn_blks": 3, "prod_blks": 8,
    "mu_qvar_max": 0.0025, "rpb_furn": 60, "spr_low": 1000, "spr_furn": 3000,
    "rpb_bip": 15, "res_bip": 12000, "mid_bip": 2400, "lam_max_ti": 320.0, "alpha_tilt": 7.5, "lam_floor": 8.5,
    "rpb_umb": 90, "spr_umb": 1000, "alpha_umb": 12.0, "lam_top_umb": 120.0,
}

# Part 4 Non-Wrapping 4-Volume Continuum UV Ladder (Fixed-k0 Bipolar Reservoir B_TI(q_tilde_joint) + T_strict(28+82) + T_strict(24+42))
CONF_VOLUME_LADDER: List[Dict[str, Any]] = [
    {"id": "V1_5k",    "N4": 5000.0,  "T": 36, "M": 16, "k4_init": 0.9140, "lam_max_ti": 320.0, "alpha_tilt": 7.5, "lam_floor": 8.5, "burn_blks": 14, "prod_blks": 28, "rpb": 24, "res_steps": 20000, "mid_steps": 4000},
    {"id": "V2_6p5k",  "N4": 6500.0,  "T": 38, "M": 16, "k4_init": 0.9150, "lam_max_ti": 340.0, "alpha_tilt": 7.5, "lam_floor": 8.5, "burn_blks": 14, "prod_blks": 28, "rpb": 24, "res_steps": 20000, "mid_steps": 4000},
    {"id": "V3_9k",    "N4": 9000.0,  "T": 42, "M": 16, "k4_init": 0.9163, "lam_max_ti": 365.0, "alpha_tilt": 8.0, "lam_floor": 9.0, "burn_blks": 14, "prod_blks": 28, "rpb": 24, "res_steps": 20000, "mid_steps": 4000},
    {"id": "V4_12p5k", "N4": 12500.0, "T": 46, "M": 16, "k4_init": 0.9175, "lam_max_ti": 395.0, "alpha_tilt": 8.0, "lam_floor": 9.5, "burn_blks": 16, "prod_blks": 28, "rpb": 24, "res_steps": 20000, "mid_steps": 4000},
]
DEV_VOLUME_LADDER: List[Dict[str, Any]] = [
    {"id": "V1_5k",    "N4": 5000.0,  "T": 36, "M": 16, "k4_init": 0.9140, "lam_max_ti": 320.0, "alpha_tilt": 7.5, "lam_floor": 8.5, "burn_blks": 4, "prod_blks": 8, "rpb": 12, "res_steps": 12000, "mid_steps": 2400},
    {"id": "V2_6p5k",  "N4": 6500.0,  "T": 38, "M": 16, "k4_init": 0.9150, "lam_max_ti": 340.0, "alpha_tilt": 7.5, "lam_floor": 8.5, "burn_blks": 4, "prod_blks": 8, "rpb": 12, "res_steps": 12000, "mid_steps": 2400},
]


def _git_provenance_124() -> Dict[str, Any]:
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
        "lean_module_sha256": hashlib.sha256(LEAN_MODULE_PATH.read_bytes()).hexdigest()
        if LEAN_MODULE_PATH.exists()
        else None,
    }


def _profile_metrics(arr: np.ndarray) -> Tuple[float, float, float, float, complex]:
    """Return (R1, R2, R3, PR_t, complex_h1) directly from raw integer profile."""
    v = np.asarray(arr, dtype=np.float64)
    T = len(v)
    tot = max(float(np.sum(v)), 1.0)
    ang = 2.0 * np.pi * np.arange(T, dtype=np.float64) / float(T)
    h1 = complex(np.sum(v * np.exp(1j * ang))) / tot
    r1 = float(abs(h1))
    r2 = float(abs(np.sum(v * np.exp(2j * ang))) / tot)
    r3 = float(abs(np.sum(v * np.exp(3j * ang))) / tot)
    pr_t = float((tot * tot) / max(float(T) * float(np.sum(v * v)), 1.0))
    return r1, r2, r3, pr_t, h1


def build_exp124_c_source() -> str:
    """Extends EXP-LP-123's exact C99 4D CDT engine with:
      1. Exact O(1) 64-bit integer (3,2)/(2,3) slab-sandwich tracker `slab_b[t]` + `sum_slab_b_sq`
         updated atomically in `cdt_add_simp`/`cdt_rem_simp`;
      2. Exact atomic strict inter-slab sandwich teleport `T_strict(24+42)` (`cdt_move_teleport_24_42`)
         with exact `n_tl_e4_pred` accounting, 6x6 vertex disjointness, `tb_add != tb_rem`, and zero bare-action shift;
      3. Unified 9-parameter `q_tilde_joint` potential matching Module 124's `umbMucaCdtAction` literally:
         `U(qt) = qt_alpha * (qt - qt_center)^2 + qt_lin_lam * qt + qt_gamma * B_tab(qt)`
         wired into all 7 Pachner moves + `T_strict(28+82)` + `T_strict(24+42)` + total action;
      4. Unified 100%-balanced threaded DEO/SEO runner `cdt_unified_qt_deo_run_block_124` supporting
         Bipolar `B_TI(q_tilde_joint)`, Flat-to-Pinned `q_tilde_joint` MUCA-DEO, and Convex Quadratic-Linear Umbrella DEO;
      5. Independent raw-profile (`slice_v3[]` + `slab_b[]`) 9-parameter swap DB audit `cdt_audit_unified_swap_db_124`."""
    src = m123.build_exp123_c_source()

    # 1. Extend CdtManifold struct and init
    old_f = "    double mu_qvar;"
    new_f = (
        "    double mu_qvar;\n"
        "    int slab_b[CDT_MAX_T];\n"
        "    int64_t sum_slab_b_sq;\n"
        "    int enable_tele_b;\n"
        "    int64_t tele_b_att, tele_b_acc, total_steps_124;\n"
        "    double qt_alpha, qt_center, qt_lin_lam, qt_gamma, qt_w_b, qt_scale;\n"
        "    int qt_nbins;\n"
        "    double qt_B[257];"
    )
    assert old_f in src
    src = src.replace(old_f, new_f, 1)

    old_i = "    m->mu_qvar = 0.0;"
    new_i = (
        "    m->mu_qvar = 0.0;\n"
        "    memset(m->slab_b, 0, sizeof(m->slab_b));\n"
        "    m->sum_slab_b_sq = 0;\n"
        "    m->enable_tele_b = 0; m->tele_b_att = 0; m->tele_b_acc = 0; m->total_steps_124 = 0;\n"
        "    m->qt_alpha = 0.0; m->qt_center = 0.0; m->qt_lin_lam = 0.0;\n"
        "    m->qt_gamma = 0.0; m->qt_w_b = 0.5; m->qt_scale = 3.2; m->qt_nbins = 0;\n"
        "    memset(m->qt_B, 0, sizeof(m->qt_B));"
    )
    assert old_i in src
    src = src.replace(old_i, new_i, 1)

    # 2. Wire exact O(1) slab_b[] and sum_slab_b_sq into cdt_add_simp / cdt_rem_simp
    old_add = "    if (sp->stype <= 1) m->N4_41++; else m->N4_32++;"
    new_add = (
        "    if (sp->stype <= 1) m->N4_41++;\n"
        "    else {\n"
        "        int tb_ = sp->t_lo, old_b_ = m->slab_b[tb_];\n"
        "        m->sum_slab_b_sq += (int64_t)(2 * old_b_ + 1);\n"
        "        m->slab_b[tb_] = old_b_ + 1;\n"
        "        m->N4_32++;\n"
        "    }"
    )
    assert old_add in src
    src = src.replace(old_add, new_add, 1)

    old_rem = "    if (sp->stype <= 1) m->N4_41--; else m->N4_32--;"
    new_rem = (
        "    if (sp->stype <= 1) m->N4_41--;\n"
        "    else {\n"
        "        int tb_ = sp->t_lo, old_b_ = m->slab_b[tb_];\n"
        "        m->sum_slab_b_sq -= (int64_t)(2 * old_b_ - 1);\n"
        "        m->slab_b[tb_] = old_b_ - 1;\n"
        "        m->N4_32--;\n"
        "    }"
    )
    assert old_rem in src
    src = src.replace(old_rem, new_rem, 1)

    # 3. Wire unified 9-parameter q_tilde_joint potential into eval_aux, delta_r1_aux, delta_r1_aux_pair, and delta_b_aux*
    old_eval = """static inline double cdt_eval_aux_from_r1(const CdtManifold *m, double r1_raw) {
    double u = 0.0;
    if (m->lam_r1 != 0.0) u -= m->lam_r1 * r1_raw;
    if (m->muca_gamma != 0.0 && m->muca_nbins > 0) u += m->muca_gamma * cdt_eval_muca_B(m, r1_raw);
    if (m->mu_qvar != 0.0) u += m->mu_qvar * cdt_get_qvar_exact(m);
    return u;
}"""
    new_eval = """static inline double cdt_qtilde_from_sums(double T_d, double sum_v2, double n3, double sum_b2, double n32, double wb) {
    double qv = (n3 > 0.0) ? ((T_d * sum_v2) / (n3 * n3) - 1.0) : 0.0;
    if (qv < 0.0) qv = 0.0;
    if (wb == 0.0) return qv;
    double qb = (n32 > 0.0) ? ((T_d * sum_b2) / (n32 * n32) - 1.0) : 0.0;
    if (qb < 0.0) qb = 0.0;
    return (1.0 - wb) * qv + wb * qb;
}
static inline double cdt_get_qtilde_exact(const CdtManifold *m) {
    return cdt_qtilde_from_sums(
        (double)m->T_slices, (double)m->sum_sl_v3_sq, (double)m->N3_SL,
        (double)m->sum_slab_b_sq, (double)m->N4_32, m->qt_w_b
    );
}
static inline int cdt_qt_active(const CdtManifold *m) {
    return (m->qt_alpha != 0.0 || m->qt_lin_lam != 0.0 || (m->qt_gamma != 0.0 && m->qt_nbins > 0));
}
static inline double cdt_eval_qt_potential(const CdtManifold *m, double qt) {
    double u = 0.0;
    if (m->qt_alpha != 0.0) {
        double dq = qt - m->qt_center;
        u += m->qt_alpha * dq * dq;
    }
    if (m->qt_lin_lam != 0.0) u += m->qt_lin_lam * qt;
    if (m->qt_gamma != 0.0 && m->qt_nbins > 0) u += m->qt_gamma * cdt_eval_muca_B_raw(m->qt_B, m->qt_nbins, m->qt_scale, qt);
    return u;
}
static inline double cdt_eval_aux_from_r1(const CdtManifold *m, double r1_raw) {
    double u = 0.0;
    if (m->lam_r1 != 0.0) u -= m->lam_r1 * r1_raw;
    if (m->muca_gamma != 0.0 && m->muca_nbins > 0) u += m->muca_gamma * cdt_eval_muca_B(m, r1_raw);
    if (m->mu_qvar != 0.0) u += m->mu_qvar * cdt_get_qvar_exact(m);
    if (cdt_qt_active(m)) u += cdt_eval_qt_potential(m, cdt_get_qtilde_exact(m));
    return u;
}
static inline double cdt_delta_b_aux(const CdtManifold *m, int tb, double dB) {
    if (m->qt_w_b == 0.0 || !cdt_qt_active(m)) return 0.0;
    double T_d = (double)m->T_slices;
    double qt_old = cdt_get_qtilde_exact(m);
    double b_old = (double)m->slab_b[tb];
    double sum_b2_new = (double)m->sum_slab_b_sq + dB * (2.0 * b_old + dB);
    double n32_new = (double)m->N4_32 + dB;
    double qt_new = cdt_qtilde_from_sums(T_d, (double)m->sum_sl_v3_sq, (double)m->N3_SL, sum_b2_new, n32_new, m->qt_w_b);
    return cdt_eval_qt_potential(m, qt_new) - cdt_eval_qt_potential(m, qt_old);
}
static inline double cdt_delta_b_aux_pair(const CdtManifold *m, int tb_add, double dB_add, int tb_rem, double dB_rem) {
    if (m->qt_w_b == 0.0 || !cdt_qt_active(m)) return 0.0;
    double T_d = (double)m->T_slices;
    double qt_old = cdt_get_qtilde_exact(m);
    double d_sum_b2;
    if (tb_add == tb_rem) {
        double dB = dB_add + dB_rem;
        d_sum_b2 = dB * (2.0 * (double)m->slab_b[tb_add] + dB);
    } else {
        d_sum_b2 = dB_add * (2.0 * (double)m->slab_b[tb_add] + dB_add)
                 + dB_rem * (2.0 * (double)m->slab_b[tb_rem] + dB_rem);
    }
    double sum_b2_new = (double)m->sum_slab_b_sq + d_sum_b2;
    double n32_new = (double)m->N4_32 + (dB_add + dB_rem);
    double qt_new = cdt_qtilde_from_sums(T_d, (double)m->sum_sl_v3_sq, (double)m->N3_SL, sum_b2_new, n32_new, m->qt_w_b);
    return cdt_eval_qt_potential(m, qt_new) - cdt_eval_qt_potential(m, qt_old);
}"""
    assert old_eval in src
    src = src.replace(old_eval, new_eval, 1)

    old_d1_end = """    if (m->mu_qvar != 0.0) {
        double v_old = (double)m->slice_v3[ts];
        double n3_old = (double)m->N3_SL;
        double d_sum_sq = dV * (2.0 * v_old + dV);
        double d_n3_sq = dV * (2.0 * n3_old + dV);
        dS += m->mu_qvar * (d_sum_sq - d_n3_sq / (double)m->T_slices);
    }
    return dS;
}"""
    new_d1_end = """    if (m->mu_qvar != 0.0) {
        double v_old = (double)m->slice_v3[ts];
        double n3_old = (double)m->N3_SL;
        double d_sum_sq = dV * (2.0 * v_old + dV);
        double d_n3_sq = dV * (2.0 * n3_old + dV);
        dS += m->mu_qvar * (d_sum_sq - d_n3_sq / (double)m->T_slices);
    }
    if (cdt_qt_active(m)) {
        double T_d = (double)m->T_slices;
        double qt_old = cdt_get_qtilde_exact(m);
        double v_old = (double)m->slice_v3[ts];
        double sum_v2_new = (double)m->sum_sl_v3_sq + dV * (2.0 * v_old + dV);
        double n3_new = (double)m->N3_SL + dV;
        double qt_new = cdt_qtilde_from_sums(T_d, sum_v2_new, n3_new, (double)m->sum_slab_b_sq, (double)m->N4_32, m->qt_w_b);
        dS += cdt_eval_qt_potential(m, qt_new) - cdt_eval_qt_potential(m, qt_old);
    }
    return dS;
}"""
    assert old_d1_end in src
    src = src.replace(old_d1_end, new_d1_end, 1)

    old_d1_guard = "    if (m->lam_r1 == 0.0 && m->mu_qvar == 0.0 && (m->muca_gamma == 0.0 || m->muca_nbins <= 0)) return 0.0;"
    new_d1_guard = "    if (m->lam_r1 == 0.0 && m->mu_qvar == 0.0 && !cdt_qt_active(m) && (m->muca_gamma == 0.0 || m->muca_nbins <= 0)) return 0.0;"
    assert src.count(old_d1_guard) == 2
    src = src.replace(old_d1_guard, new_d1_guard)

    old_d2_end = """        double d_n3_sq = dN3 * (2.0 * (double)m->N3_SL + dN3);
        dS += m->mu_qvar * (d_sum_sq - d_n3_sq / (double)m->T_slices);
    }
    return dS;
}"""
    new_d2_end = """        double d_n3_sq = dN3 * (2.0 * (double)m->N3_SL + dN3);
        dS += m->mu_qvar * (d_sum_sq - d_n3_sq / (double)m->T_slices);
    }
    if (cdt_qt_active(m)) {
        double T_d = (double)m->T_slices;
        double qt_old = cdt_get_qtilde_exact(m);
        double dN3 = dV_add + dV_rem;
        double d_sum_sq;
        if (ts_add == ts_rem) {
            d_sum_sq = dN3 * (2.0 * (double)m->slice_v3[ts_add] + dN3);
        } else {
            d_sum_sq = dV_add * (2.0 * (double)m->slice_v3[ts_add] + dV_add)
                     + dV_rem * (2.0 * (double)m->slice_v3[ts_rem] + dV_rem);
        }
        double sum_v2_new = (double)m->sum_sl_v3_sq + d_sum_sq;
        double n3_new = (double)m->N3_SL + dN3;
        double qt_new = cdt_qtilde_from_sums(T_d, sum_v2_new, n3_new, (double)m->sum_slab_b_sq, (double)m->N4_32, m->qt_w_b);
        dS += cdt_eval_qt_potential(m, qt_new) - cdt_eval_qt_potential(m, qt_old);
    }
    return dS;
}"""
    assert old_d2_end in src
    src = src.replace(old_d2_end, new_d2_end, 1)

    # 4. Wire cdt_delta_b_aux into cdt_attempt_24, cdt_attempt_42, AND cdt_audit_reversibility_db
    old_24 = "    double dS = cdt_eval_action(m, m->N0, m->N4_41, m->N4_32 + 2) - cdt_cur_action(m);"
    new_24 = "    double dS = cdt_eval_action(m, m->N0, m->N4_41, m->N4_32 + 2) - cdt_cur_action(m) + cdt_delta_b_aux(m, m->simps[s0].t_lo, 2.0);"
    assert src.count(old_24) == 2
    src = src.replace(old_24, new_24)

    old_42 = "    double dS = cdt_eval_action(m, m->N0, m->N4_41, m->N4_32 - 2) - cdt_cur_action(m);"
    new_42 = "    double dS = cdt_eval_action(m, m->N0, m->N4_41, m->N4_32 - 2) - cdt_cur_action(m) + cdt_delta_b_aux(m, m->simps[star[0]].t_lo, -2.0);"
    assert src.count(old_42) == 2
    src = src.replace(old_42, new_42)

    # 5. Wire T_strict(24+42) into cdt_step_n
    old_step = """void cdt_step_n(CdtManifold *m, int n_steps) {
    for (int k = 0; k < n_steps; k++) {
        if (m->enable_teleport > 0 && (int)(xoro_next(m->rng_state) % 1000ULL) < m->enable_teleport) {
            cdt_move_teleport_28_82(m, NULL, 0);
            continue;
        }"""
    new_step = """static int cdt_move_teleport_24_42(CdtManifold *m, double *out_db_err, int audit_mode);
void cdt_step_n(CdtManifold *m, int n_steps) {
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
        }"""
    assert old_step in src
    src = src.replace(old_step, new_step, 1)

    extra = r"""
/* Exact Atomic Strict Inter-Slab Sandwich Teleport T_strict(24 + 42) (Rung 2.27 / Module 124 Part 1A) */
static int cdt_move_teleport_24_42(CdtManifold *m, double *out_db_err, int audit_mode) {
    m->tele_b_att++;
    if (m->N3_TL == 0 || m->n_tl_e4 == 0 || m->N0 >= CDT_MAX_V - 16 || m->N4 >= CDT_MAX_N4 - 32 ||
        m->edge_free_top < 32 || m->tri_free_top < 64 || m->tet_free_top < 48) return 0;

    int fid = m->tl_tet_list[xoro_next(m->rng_state) % (uint64_t)m->N3_TL];
    int eid = m->tl_e4_list[xoro_next(m->rng_state) % (uint64_t)m->n_tl_e4];

    const CdtTet *tp = &m->tets[fid];
    int s0 = tp->s[0], s1 = tp->s[1];
    int u_f = m->simps[s0].v[tp->slot[0]], v_f = m->simps[s1].v[tp->slot[1]];
    if (m->v_time[u_f] == m->v_time[v_f] || ht_find(m->ht1, CDT_HT1_MASK, key2_16(u_f, v_f)) >= 0) return 0;
    int tf[4] = {tp->v[0], tp->v[1], tp->v[2], tp->v[3]};
    int tb_add = m->simps[s0].t_lo;

    int u_e = m->edges[eid].v[0], v_e = m->edges[eid].v[1];
    int star[4], ns = 0, te[4], nt = 0;
    for (int node = m->edges[eid].head; node >= 0; ) {
        int sid = node >> 4, sl = node & 15;
        if (ns >= 4) return 0;
        star[ns++] = sid;
        for (int i = 0; i < 5; i++) {
            int vi = m->simps[sid].v[i];
            if (vi == u_e || vi == v_e) continue;
            int f = 0;
            for (int j = 0; j < nt; j++) if (te[j] == vi) { f = 1; break; }
            if (!f) { if (nt >= 4) return 0; te[nt++] = vi; }
        }
        node = m->simps[sid].e_next[sl];
    }
    if (ns != 4 || nt != 4) return 0;
    int t0e = m->v_time[te[0]];
    if (m->v_time[te[1]] == t0e && m->v_time[te[2]] == t0e && m->v_time[te[3]] == t0e) return 0;
    if (ht4k_find(m->ht3, CDT_HT3_MASK, key4_16(te[0], te[1], te[2], te[3])) >= 0) return 0;
    int tb_rem = m->simps[star[0]].t_lo;
    if (tb_add == tb_rem) return 0;

    int setF[6] = {u_f, v_f, tf[0], tf[1], tf[2], tf[3]};
    int setE[6] = {u_e, v_e, te[0], te[1], te[2], te[3]};
    for (int i = 0; i < 6; i++)
        for (int j = 0; j < 6; j++)
            if (setF[i] == setE[j]) return 0;

    int old_n_tle4 = m->n_tl_e4;
    int n_tle4_pred = old_n_tle4;
    for (int i = 0; i < 4; i++) {
        if (m->v_time[u_f] != m->v_time[tf[i]]) {
            int o = m->edges[ht_find(m->ht1, CDT_HT1_MASK, key2_16(u_f, tf[i]))].order;
            if (o == 4) n_tle4_pred--;
        }
        if (m->v_time[v_f] != m->v_time[tf[i]]) {
            int o = m->edges[ht_find(m->ht1, CDT_HT1_MASK, key2_16(v_f, tf[i]))].order;
            if (o == 4) n_tle4_pred--;
        }
        if (m->v_time[u_e] != m->v_time[te[i]]) {
            int o = m->edges[ht_find(m->ht1, CDT_HT1_MASK, key2_16(u_e, te[i]))].order;
            if (o == 6) n_tle4_pred++; else if (o == 4) n_tle4_pred--;
        }
        if (m->v_time[v_e] != m->v_time[te[i]]) {
            int o = m->edges[ht_find(m->ht1, CDT_HT1_MASK, key2_16(v_e, te[i]))].order;
            if (o == 6) n_tle4_pred++; else if (o == 4) n_tle4_pred--;
        }
    }
    if (n_tle4_pred <= 0) return 0;

    double dS = cdt_delta_b_aux_pair(m, tb_add, 2.0, tb_rem, -2.0);
    double ratio_fwd = ((double)old_n_tle4 / (double)n_tle4_pred) * exp(-dS);
    double S_old = audit_mode ? cdt_cur_tilted_action(m) : 0.0;
    if (ratio_fwd >= 1.0 || xoro_uniform(m->rng_state) < ratio_fwd) {
        cdt_rem_simp(m, s0);
        cdt_rem_simp(m, s1);
        for (int omit = 0; omit < 4; omit++) {
            int nv[5], idx = 0; nv[idx++] = u_f; nv[idx++] = v_f;
            for (int k = 0; k < 4; k++) if (k != omit) nv[idx++] = tf[k];
            cdt_add_simp(m, nv[0], nv[1], nv[2], nv[3], nv[4]);
        }
        for (int i = 0; i < 4; i++) cdt_rem_simp(m, star[i]);
        cdt_add_simp(m, u_e, te[0], te[1], te[2], te[3]);
        cdt_add_simp(m, v_e, te[0], te[1], te[2], te[3]);
        m->tele_b_acc++;
        if (audit_mode && out_db_err != NULL) {
            double S_new = cdt_cur_tilted_action(m);
            if (m->n_tl_e4 != n_tle4_pred) { *out_db_err = 999.0; return 1; }
            double ratio_rev = ((double)m->n_tl_e4 / (double)old_n_tle4) * exp(-(S_old - S_new));
            double q_fwd = 1.0 / ((double)m->N3_TL * (double)old_n_tle4);
            double q_rev = 1.0 / ((double)m->N3_TL * (double)m->n_tl_e4);
            double acc_f = ratio_fwd < 1.0 ? ratio_fwd : 1.0;
            double acc_r = ratio_rev < 1.0 ? ratio_rev : 1.0;
            *out_db_err = fabs((q_fwd * acc_f) / (q_rev * acc_r) * exp(S_new - S_old) - 1.0);
        }
        return 1;
    }
    return 0;
}

void cdt_audit_tele_b_db(CdtManifold *m, int n_steps, double *out_max_db, int *out_acc, int *out_mod50_fail) {
    double mdb = 0.0; int acc = 0, m50 = 0;
    for (int i = 0; i < n_steps; i++) {
        double err = 0.0;
        if (cdt_move_teleport_24_42(m, &err, 1)) {
            acc++;
            if (err > mdb) mdb = err;
            if ((acc % 200) == 0 && cdt_verify_mod50(m) != 0) m50++;
        }
    }
    *out_max_db = mdb; *out_acc = acc; *out_mod50_fail = m50;
}

void cdt_set_tele_b(CdtManifold *m, int pm) { m->enable_tele_b = pm; }
void cdt_get_tele_b_stats(const CdtManifold *m, int64_t *att, int64_t *acc) { *att = m->tele_b_att; *acc = m->tele_b_acc; }
int64_t cdt_get_total_steps_124(const CdtManifold *m) { return m->total_steps_124; }
void cdt_reset_total_steps_124(CdtManifold *m) { m->total_steps_124 = 0; }
void cdt_get_slab_b(const CdtManifold *m, int *out_b) {
    for (int t = 0; t < m->T_slices; t++) out_b[t] = m->slab_b[t];
}
double cdt_get_qtilde(const CdtManifold *m) { return cdt_get_qtilde_exact(m); }

void cdt_set_qt_unified_124(
    CdtManifold *m, double alpha, double center, double lin_lam, double gam,
    double wb, double scale, int nbins, const double *B_tab
) {
    m->qt_alpha = alpha; m->qt_center = center; m->qt_lin_lam = lin_lam;
    m->qt_gamma = gam; m->qt_w_b = wb; m->qt_scale = scale; m->qt_nbins = nbins;
    if (nbins > 0 && B_tab != NULL) {
        int nb = nbins > 256 ? 256 : nbins;
        for (int i = 0; i <= nb; i++) m->qt_B[i] = B_tab[i];
    }
}

static inline double unified_slot_action_124(
    const CdtManifold *m,
    double k0, double dl, double k4, double eps, double V,
    double alpha, double center, double lin_lam, double gam,
    double wb, double scale, int nbins, const double *B_tab
) {
    double d = (double)m->N4 - V;
    double s = -(k0 + 6.0 * dl) * (double)m->N0 + k4 * (double)m->N4 + dl * (double)m->N4_41 + eps * d * d;
    if (alpha != 0.0 || lin_lam != 0.0 || (gam != 0.0 && nbins > 0 && B_tab != NULL)) {
        double qt = cdt_qtilde_from_sums(
            (double)m->T_slices, (double)m->sum_sl_v3_sq, (double)m->N3_SL,
            (double)m->sum_slab_b_sq, (double)m->N4_32, wb
        );
        if (alpha != 0.0) { double dq = qt - center; s += alpha * dq * dq; }
        if (lin_lam != 0.0) s += lin_lam * qt;
        if (gam != 0.0 && nbins > 0 && B_tab != NULL) s += gam * cdt_eval_muca_B_raw(B_tab, nbins, scale, qt);
    }
    return s;
}

static void unified_try_parity_sweep_124(
    CdtManifold **reps,
    const double *k0_arr, const double *dl_arr, const double *k4_arr,
    const double *eps_arr, const double *V_arr,
    const double *alp_arr, const double *cen_arr, const double *lam_arr, const double *gam_arr,
    double wb, double scale, int nbins, const double *B_shared,
    int M, int parity, uint64_t swap_rng[2], int *walker_id_at_slot,
    int64_t *swap_att, int64_t *swap_acc
) {
    for (int i = parity; i < M - 1; i += 2) {
        CdtManifold *ma = reps[i];
        CdtManifold *mb = reps[i + 1];
        double s_aa = unified_slot_action_124(ma, k0_arr[i],     dl_arr[i],     k4_arr[i],     eps_arr[i],     V_arr[i],     alp_arr[i],     cen_arr[i],     lam_arr[i],     gam_arr[i],     wb, scale, nbins, B_shared);
        double s_bb = unified_slot_action_124(mb, k0_arr[i + 1], dl_arr[i + 1], k4_arr[i + 1], eps_arr[i + 1], V_arr[i + 1], alp_arr[i + 1], cen_arr[i + 1], lam_arr[i + 1], gam_arr[i + 1], wb, scale, nbins, B_shared);
        double s_ab = unified_slot_action_124(ma, k0_arr[i + 1], dl_arr[i + 1], k4_arr[i + 1], eps_arr[i + 1], V_arr[i + 1], alp_arr[i + 1], cen_arr[i + 1], lam_arr[i + 1], gam_arr[i + 1], wb, scale, nbins, B_shared);
        double s_ba = unified_slot_action_124(mb, k0_arr[i],     dl_arr[i],     k4_arr[i],     eps_arr[i],     V_arr[i],     alp_arr[i],     cen_arr[i],     lam_arr[i],     gam_arr[i],     wb, scale, nbins, B_shared);
        double dS = (s_ab + s_ba) - (s_aa + s_bb);
        swap_att[i]++;
        if (dS <= 0.0 || xoro_uniform(swap_rng) < exp(-dS)) {
            reps[i] = mb; reps[i + 1] = ma;
            reps[i]->kappa0 = k0_arr[i]; reps[i]->delta = dl_arr[i];
            reps[i]->K4 = k4_arr[i]; reps[i]->eps_vol = eps_arr[i]; reps[i]->target_N4_41 = V_arr[i];
            reps[i]->qt_alpha = alp_arr[i]; reps[i]->qt_center = cen_arr[i];
            reps[i]->qt_lin_lam = lam_arr[i]; reps[i]->qt_gamma = gam_arr[i]; reps[i]->qt_w_b = wb;
            reps[i + 1]->kappa0 = k0_arr[i + 1]; reps[i + 1]->delta = dl_arr[i + 1];
            reps[i + 1]->K4 = k4_arr[i + 1]; reps[i + 1]->eps_vol = eps_arr[i + 1]; reps[i + 1]->target_N4_41 = V_arr[i + 1];
            reps[i + 1]->qt_alpha = alp_arr[i + 1]; reps[i + 1]->qt_center = cen_arr[i + 1];
            reps[i + 1]->qt_lin_lam = lam_arr[i + 1]; reps[i + 1]->qt_gamma = gam_arr[i + 1]; reps[i + 1]->qt_w_b = wb;
            int tmp = walker_id_at_slot[i];
            walker_id_at_slot[i] = walker_id_at_slot[i + 1];
            walker_id_at_slot[i + 1] = tmp;
            swap_acc[i]++;
        }
    }
}

int cdt_unified_qt_deo_run_block_124(
    CdtManifold **reps,
    const double *k0_arr, const double *dl_arr, const double *k4_arr,
    const double *eps_arr, const double *V_arr,
    const double *alp_arr, const double *cen_arr, const double *lam_arr, const double *gam_arr,
    double wb, double scale, int nbins, const double *B_shared,
    const int *slot_steps, const int *slot_tid,
    int M, int n_threads, int n_swap_rounds,
    int do_swaps, int swap_mode, int *parity_state,
    uint64_t swap_rng[2], int *walker_id_at_slot, int *walker_state,
    int *walker_min_slot, int *walker_max_slot,
    int64_t *swap_att, int64_t *swap_acc
) {
    if (n_threads < 1) n_threads = 1;
    if (n_threads > VPT_MAX_THREADS) n_threads = VPT_MAX_THREADS;
    for (int i = 0; i < M; i++) {
        reps[i]->kappa0 = k0_arr[i]; reps[i]->delta = dl_arr[i];
        reps[i]->K4 = k4_arr[i]; reps[i]->eps_vol = eps_arr[i]; reps[i]->target_N4_41 = V_arr[i];
        reps[i]->lam_r1 = 0.0; reps[i]->muca_gamma = 0.0; reps[i]->mu_qvar = 0.0;
        cdt_set_qt_unified_124(reps[i], alp_arr[i], cen_arr[i], lam_arr[i], gam_arr[i], wb, scale, nbins, B_shared);
    }
    int safe_tid[256];
    int n_clamped = (M > 256) ? 256 : M;
    for (int i = 0; i < n_clamped; i++) {
        int t_raw = slot_tid[i];
        safe_tid[i] = ((t_raw % n_threads) + n_threads) % n_threads;
    }
    int any_steps = 0;
    for (int i = 0; i < M; i++) if (slot_steps[i] > 0) { any_steps = 1; break; }
    FurnacePool123 pool;
    pthread_t th[VPT_MAX_THREADS];
    FurnaceWorkerArg123 wargs[VPT_MAX_THREADS];
    if (any_steps) {
        pthread_mutex_init(&pool.mtx, NULL);
        pthread_cond_init(&pool.cv_go, NULL);
        pthread_cond_init(&pool.cv_done, NULL);
        pool.n_threads = n_threads; pool.epoch = 0; pool.done_cnt = 0; pool.stop = 0;
        pool.reps = reps; pool.M = M; pool.slot_steps = slot_steps; pool.slot_tid = safe_tid;
        for (int t = 0; t < n_threads; t++) {
            wargs[t].pool = &pool; wargs[t].tid = t;
            pthread_create(&th[t], NULL, furnace_pool_worker_123, &wargs[t]);
        }
    }
    int rt_inc = 0;
    for (int rd = 0; rd < n_swap_rounds; rd++) {
        if (any_steps) {
            pthread_mutex_lock(&pool.mtx);
            pool.done_cnt = 0; pool.epoch++;
            pthread_cond_broadcast(&pool.cv_go);
            while (pool.done_cnt < n_threads) pthread_cond_wait(&pool.cv_done, &pool.mtx);
            pthread_mutex_unlock(&pool.mtx);
        }
        if (!do_swaps || M < 2) continue;
        int parity;
        if (swap_mode == 1) {
            parity = (*parity_state) & 1;
            *parity_state = 1 - parity;
        } else {
            parity = (int)(xoro_next(swap_rng) & 1ULL);
        }
        unified_try_parity_sweep_124(
            reps, k0_arr, dl_arr, k4_arr, eps_arr, V_arr, alp_arr, cen_arr, lam_arr, gam_arr,
            wb, scale, nbins, B_shared, M, parity, swap_rng, walker_id_at_slot, swap_att, swap_acc
        );
        if (walker_min_slot != NULL && walker_max_slot != NULL) {
            for (int sl = 0; sl < M; sl++) {
                int w = walker_id_at_slot[sl];
                if (sl < walker_min_slot[w]) walker_min_slot[w] = sl;
                if (sl > walker_max_slot[w]) walker_max_slot[w] = sl;
            }
        }
        int w0 = walker_id_at_slot[0];
        if (walker_state[w0] == 0) walker_state[w0] = 1;
        else if (walker_state[w0] == 2) { rt_inc++; walker_state[w0] = 1; }
        int wtop = walker_id_at_slot[M - 1];
        if (walker_state[wtop] == 1) walker_state[wtop] = 2;
    }
    if (any_steps) {
        pthread_mutex_lock(&pool.mtx);
        pool.stop = 1; pthread_cond_broadcast(&pool.cv_go);
        pthread_mutex_unlock(&pool.mtx);
        for (int t = 0; t < n_threads; t++) pthread_join(th[t], NULL);
        pthread_mutex_destroy(&pool.mtx); pthread_cond_destroy(&pool.cv_go); pthread_cond_destroy(&pool.cv_done);
    }
    for (int i = 0; i < M; i++) cdt_sync_r1(reps[i]);
    return rt_inc;
}

void cdt_audit_unified_swap_db_124(
    const CdtManifold *ma, const CdtManifold *mb,
    double k0a, double dla, double k4a, double epsa, double Va, double alpa, double cena, double lama, double gama,
    double k0b, double dlb, double k4b, double epsb, double Vb, double alpb, double cenb, double lamb, double gamb,
    double wb, double scale, int nbins, const double *B_shared,
    double *out_max_err
) {
    double s_aa = unified_slot_action_124(ma, k0a, dla, k4a, epsa, Va, alpa, cena, lama, gama, wb, scale, nbins, B_shared);
    double s_bb = unified_slot_action_124(mb, k0b, dlb, k4b, epsb, Vb, alpb, cenb, lamb, gamb, wb, scale, nbins, B_shared);
    double s_ab = unified_slot_action_124(ma, k0b, dlb, k4b, epsb, Vb, alpb, cenb, lamb, gamb, wb, scale, nbins, B_shared);
    double s_ba = unified_slot_action_124(mb, k0a, dla, k4a, epsa, Va, alpa, cena, lama, gama, wb, scale, nbins, B_shared);
    double dS_fwd = (s_ab + s_ba) - (s_aa + s_bb);

    /* Independent raw-profile recomputation from slice_v3[] and slab_b[] from scratch (zero cached counters!) */
    double sv_a = 0.0, n3_a = 0.0, sb_a = 0.0, nb_a = 0.0;
    for (int t = 0; t < ma->T_slices; t++) {
        double v = (double)ma->slice_v3[t]; sv_a += v * v; n3_a += v;
        double b = (double)ma->slab_b[t]; sb_a += b * b; nb_a += b;
    }
    double sv_b = 0.0, n3_b = 0.0, sb_b = 0.0, nb_b = 0.0;
    for (int t = 0; t < mb->T_slices; t++) {
        double v = (double)mb->slice_v3[t]; sv_b += v * v; n3_b += v;
        double b = (double)mb->slab_b[t]; sb_b += b * b; nb_b += b;
    }
    double qta = cdt_qtilde_from_sums((double)ma->T_slices, sv_a, n3_a, sb_a, nb_a, wb);
    double qtb = cdt_qtilde_from_sums((double)mb->T_slices, sv_b, n3_b, sb_b, nb_b, wb);
    double ba_val = (nbins > 0 && B_shared != NULL) ? cdt_eval_muca_B_raw(B_shared, nbins, scale, qta) : 0.0;
    double bb_val = (nbins > 0 && B_shared != NULL) ? cdt_eval_muca_B_raw(B_shared, nbins, scale, qtb) : 0.0;
    double da_a = (double)ma->N4 - Va, db_b = (double)mb->N4 - Vb;
    double da_b = (double)ma->N4 - Vb, db_a = (double)mb->N4 - Va;
    double ind_aa = -(k0a + 6.0*dla)*(double)ma->N0 + k4a*(double)ma->N4 + dla*(double)ma->N4_41 + epsa*da_a*da_a + alpa*(qta-cena)*(qta-cena) + lama*qta + gama*ba_val;
    double ind_bb = -(k0b + 6.0*dlb)*(double)mb->N0 + k4b*(double)mb->N4 + dlb*(double)mb->N4_41 + epsb*db_b*db_b + alpb*(qtb-cenb)*(qtb-cenb) + lamb*qtb + gamb*bb_val;
    double ind_ab = -(k0b + 6.0*dlb)*(double)ma->N0 + k4b*(double)ma->N4 + dlb*(double)ma->N4_41 + epsb*da_b*da_b + alpb*(qta-cenb)*(qta-cenb) + lamb*qta + gamb*ba_val;
    double ind_ba = -(k0a + 6.0*dla)*(double)mb->N0 + k4a*(double)mb->N4 + dla*(double)mb->N4_41 + epsa*db_a*db_a + alpa*(qtb-cena)*(qtb-cena) + lama*qtb + gama*bb_val;
    double dS_rev = (ind_aa + ind_bb) - (ind_ab + ind_ba);
    double S_ref = ((ind_aa + ind_bb) < (ind_ab + ind_ba)) ? (ind_aa + ind_bb) : (ind_ab + ind_ba);
    double p_fwd = (dS_fwd <= 0.0) ? 1.0 : exp(-dS_fwd);
    double p_rev = (dS_rev <= 0.0) ? 1.0 : exp(-dS_rev);
    *out_max_err = fabs(exp(-((ind_aa + ind_bb) - S_ref)) * p_fwd - exp(-((ind_ab + ind_ba) - S_ref)) * p_rev);
}
"""
    return src + "\n" + extra


def compile_exp124_lib(td: str) -> Tuple[ctypes.CDLL, Dict[str, Any]]:
    src = build_exp124_c_source()
    c_sha = hashlib.sha256(src.encode("utf-8")).hexdigest()
    cp = Path(td) / "cdt4d_exp124.c"
    sp = Path(td) / "cdt4d_exp124.so"
    cp.write_text(src, encoding="utf-8")
    subprocess.check_call(["cc", "-O3", "-mcpu=native", "-shared", "-fPIC", str(cp), "-o", str(sp), "-lm", "-lpthread"])
    lib = m078.load_c_lib(str(sp))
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
    lib.cdt_get_tele_b_stats.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_int64), ctypes.POINTER(ctypes.c_int64)]
    lib.cdt_get_total_steps_124.argtypes = [ctypes.c_void_p]; lib.cdt_get_total_steps_124.restype = ctypes.c_int64
    lib.cdt_reset_total_steps_124.argtypes = [ctypes.c_void_p]
    lib.cdt_get_slab_b.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_int)]
    lib.cdt_get_qtilde.argtypes = [ctypes.c_void_p]; lib.cdt_get_qtilde.restype = ctypes.c_double
    lib.cdt_set_qt_unified_124.argtypes = [
        ctypes.c_void_p, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_double, ctypes.c_int, ctypes.POINTER(ctypes.c_double),
    ]
    lib.cdt_audit_teleport_db.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int)]
    lib.cdt_audit_tele_b_db.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int)]
    lib.cdt_audit_unified_swap_db_124.argtypes = [
        ctypes.c_void_p, ctypes.c_void_p,
        ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_double, ctypes.c_int, ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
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
        ctypes.c_int, ctypes.c_int, ctypes.c_int,
        ctypes.c_int, ctypes.c_int, ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_uint64), ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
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
        ctypes.c_int, ctypes.c_int, ctypes.c_int,
        ctypes.c_int, ctypes.c_int, ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_uint64), ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_int64), ctypes.POINTER(ctypes.c_int64),
    ]
    lib.cdt_unified_qt_deo_run_block_124.restype = ctypes.c_int
    return lib, {"c_source_sha256": c_sha, "c_source_bytes": len(src.encode("utf-8"))}


# ---------------------------------------------------------------------------
# Part G0: 55-digit mpmath Verification of Lean 4 Module 124 Parts 1-3
# ---------------------------------------------------------------------------
def run_g0_mpmath_gate() -> Dict[str, Any]:
    mp.mp.dps = 55
    errs: Dict[str, float] = {}

    def qvar(vec: List[mp.mpf]) -> mp.mpf:
        T = mp.mpf(len(vec))
        s = mp.fsum(vec)
        return mp.fsum(x * x for x in vec) - (s * s) / T

    def qtilde(vec: List[mp.mpf]) -> mp.mpf:
        T = mp.mpf(len(vec))
        s = mp.fsum(vec)
        return T * qvar(vec) / (s * s)

    def prt(vec: List[mp.mpf]) -> mp.mpf:
        T = mp.mpf(len(vec))
        s = mp.fsum(vec)
        return (s * s) / (T * mp.fsum(x * x for x in vec))

    # Part 1A: T_strict(24+42) bare invariance & exact O(1) dQ_B + downhill reduction
    B = [mp.mpf(x) for x in [412, 188, 94, 66, 310, 224]]
    dB = mp.mpf(2)
    B_tel = list(B); B_tel[3] += dB; B_tel[0] -= dB
    errs["p1a_tele_b_sum_conserved"] = float(abs(mp.fsum(B_tel) - mp.fsum(B)))
    dq_exact = qvar(B_tel) - qvar(B)
    dq_form = 2 * dB * (B[3] - B[0] + dB)
    errs["p1a_tele_b_dq_formula"] = float(abs(dq_exact - dq_form))
    downhill_ok = bool(dq_exact < 0)

    # Part 1B: Degree-0 bi-scale invariance, PR_t duality & threshold 3/17 <-> 17/20, hidden-sandwich witness
    V = [mp.mpf(x) for x in [320, 145, 78, 52, 210, 195]]
    c_sc, d_sc, wb = mp.mpf("3.7192837465"), mp.mpf("0.418273645"), mp.mpf("0.5")
    qV = qtilde(V); qB = qtilde(B)
    qV_s = qtilde([c_sc * x for x in V]); qB_s = qtilde([d_sc * x for x in B])
    qJ = (1 - wb) * qV + wb * qB
    qJ_s = (1 - wb) * qV_s + wb * qB_s
    errs["p1b_scale_inv_qV"] = float(abs(qV_s - qV))
    errs["p1b_scale_inv_qJoint"] = float(abs(qJ_s - qJ))
    errs["p1b_pr_duality"] = float(abs(qV - (1 / prt(V) - 1)))
    errs["p1b_threshold_3_17_eq_17_20"] = float(abs(1 / (1 + mp.mpf(3) / mp.mpf(17)) - mp.mpf(17) / mp.mpf(20)))
    # Fin 4 hidden-sandwich witness: V constant => qV = 0, B = [240, 80, 240, 80] => qJoint > 0
    V_unif = [mp.mpf(150)] * 4
    B_2b = [mp.mpf(240), mp.mpf(80), mp.mpf(240), mp.mpf(80)]
    errs["p1b_hidden_sandwich_qV_zero"] = float(abs(qtilde(V_unif)))
    qJ_hid = float(wb * qtilde(B_2b))
    hidden_sandwich_ok = bool(qJ_hid > 0.1)

    # Part 2A: Convex umbrella discrete 2nd difference & cosine hump barrier erasure
    def U_umb(alp, cen, lam, q):
        return alp * (q - cen) ** 2 + lam * q
    alp_t, cen_t, lam_t, q0, h = mp.mpf("6.0"), mp.mpf("0.8"), mp.mpf("14.0"), mp.mpf("0.42"), mp.mpf("0.07")
    d2U = U_umb(alp_t, cen_t, lam_t, q0 + h) - 2 * U_umb(alp_t, cen_t, lam_t, q0) + U_umb(alp_t, cen_t, lam_t, q0 - h)
    errs["p2a_convex_d2U"] = float(abs(d2U - 2 * alp_t * h * h))
    # Cosine hump F(q) = cos(3 q) has F''(q) >= -9 => B=9, alpha=6 > 4.5 guarantees d2(F+U) > 0 everywhere!
    F_cos = lambda q: mp.cos(3 * q)
    d2_comb = (F_cos(q0 + h) + U_umb(alp_t, cen_t, lam_t, q0 + h)) - 2 * (F_cos(q0) + U_umb(alp_t, cen_t, lam_t, q0)) + (F_cos(q0 - h) + U_umb(alp_t, cen_t, lam_t, q0 - h))
    barrier_erased_ok = bool(d2_comb > 0)

    # Part 2B/2C: Flat cancellation & 9-param unified swap DB
    P0 = mp.mpf("0.0314159265358979323846")
    errs["p2b_flat_cancellation"] = float(abs(P0 * mp.exp(-mp.log(P0)) - 1))

    def act9(k0, K4, dl, eps, Vt, alp, cen, lam, gam, N0, N41, N32, qt, Bv):
        N4 = N41 + N32
        return -(k0 + 6 * dl) * N0 + K4 * N4 + dl * N41 + eps * (N4 - Vt) ** 2 + U_umb(alp, cen, lam, qt) + gam * Bv

    # Zero-bias slot-0 reduction for arbitrary center c != 0 (Module 124 Part 2C)
    zb_bare = -(mp.mpf("2.2") + 6 * mp.mpf("0.6")) * mp.mpf("1120") + mp.mpf("0.916") * mp.mpf("5020") + mp.mpf("0.6") * mp.mpf("2950") + mp.mpf("2.8e-5") * mp.mpf("20") ** 2
    zb_act9 = act9(mp.mpf("2.2"), mp.mpf("0.916"), mp.mpf("0.6"), mp.mpf("2.8e-5"), mp.mpf("5000"), mp.mpf("0"), mp.mpf("1.2345"), mp.mpf("0"), mp.mpf("0"), mp.mpf("1120"), mp.mpf("2950"), mp.mpf("2070"), mp.mpf("1.34"), mp.mpf("11.2"))
    errs["p2c_zero_bias_arb_center"] = float(abs(zb_act9 - zb_bare))

    a_p = (mp.mpf("2.2"), mp.mpf("0.916"), mp.mpf("0.6"), mp.mpf("2.8e-5"), mp.mpf("5000"), mp.mpf("0"), mp.mpf("0.77"), mp.mpf("0"), mp.mpf("0"))
    b_p = (mp.mpf("2.2"), mp.mpf("0.914"), mp.mpf("0.6"), mp.mpf("2.8e-5"), mp.mpf("5000"), mp.mpf("14"), mp.mpf("0.35"), mp.mpf("95"), mp.mpf("0.75"))
    sA = (mp.mpf("1120"), mp.mpf("2950"), mp.mpf("2070"), mp.mpf("1.34"), mp.mpf("11.2"))
    sB = (mp.mpf("1145"), mp.mpf("2910"), mp.mpf("2085"), mp.mpf("0.12"), mp.mpf("2.7"))
    Saa = act9(*a_p, *sA); Sbb = act9(*b_p, *sB); Sab = act9(*b_p, *sA); Sba = act9(*a_p, *sB)
    dS_fwd = (Sab + Sba) - (Saa + Sbb)
    dS_rev = (Saa + Sbb) - (Sab + Sba)
    errs["p2c_swap_antisym"] = float(abs(dS_fwd + dS_rev))
    S_ref = min(Saa + Sbb, Sab + Sba)
    lhs = mp.exp(-((Saa + Sbb) - S_ref)) * min(mp.mpf(1), mp.exp(-dS_fwd))
    rhs = mp.exp(-((Sab + Sba) - S_ref)) * min(mp.mpf(1), mp.exp(dS_fwd))
    errs["p2c_swap_db"] = float(abs(lhs - rhs))

    # Part 3: Explicit numerical pass/fail witnesses for continuumPointQualified124 & livingJointClosure124
    def q124(tb, T, rt, gap, drift, prt_top, r1_top, prb_top, b1_top):
        return (tb < T and rt >= 2 and gap <= CLOSURE_TOL_R1 and drift <= DRIFT_TOL_R1
                and prt_top >= TOP_PR_T_MIN and r1_top <= TOP_R1_MAX
                and prb_top >= TOP_PR_B_MIN and b1_top <= TOP_B1_MAX)

    def liv124(KA, KB, K1, delta, margin, r1A, r1B, drift, rt, prt_top, r1_top, prb_top, b1_top):
        bare_sep = (max(KA, KB) + delta < K1 and 0.5 * (KA + KB) + margin <= K1)
        spat_ok = (abs(r1A - r1B) <= CLOSURE_TOL_R1 and drift <= DRIFT_TOL_R1)
        flat_ok = (rt >= 2 and prt_top >= TOP_PR_T_MIN and r1_top <= TOP_R1_MAX and prb_top >= TOP_PR_B_MIN and b1_top <= TOP_B1_MAX)
        return bare_sep and spat_ok and flat_ok

    q124_pass_w = q124(9, 36, 5, 0.03, 0.04, 0.89, 0.07, 0.89, 0.07)
    q124_fail_prb_w = not q124(9, 36, 5, 0.03, 0.04, 0.89, 0.07, 0.84, 0.07)
    q124_fail_b1_w = not q124(9, 36, 5, 0.03, 0.04, 0.89, 0.07, 0.89, 0.14)
    q124_fail_rt_w = not q124(9, 36, 1, 0.03, 0.04, 0.89, 0.07, 0.89, 0.07)
    liv124_pass_w = liv124(1.34, 1.35, 1.47, 0.01, 0.08, 0.21, 0.23, 0.02, 10, 0.88, 0.08, 0.89, 0.08)
    liv124_fail_flat_w = not liv124(1.34, 1.35, 1.47, 0.01, 0.08, 0.21, 0.23, 0.02, 10, 0.58, 0.33, 0.57, 0.35)
    liv124_fail_sep_w = not liv124(1.48, 1.35, 1.47, 0.01, 0.08, 0.21, 0.23, 0.02, 10, 0.88, 0.08, 0.89, 0.08)
    part3_ok = bool(q124_pass_w and q124_fail_prb_w and q124_fail_b1_w and q124_fail_rt_w
                    and liv124_pass_w and liv124_fail_flat_w and liv124_fail_sep_w)

    max_err = max(errs.values())
    passed = bool(max_err < 1e-45 and downhill_ok and hidden_sandwich_ok and barrier_erased_ok and part3_ok)
    return {
        "dps": 55, "errors": errs, "max_err": max_err,
        "downhill_ok": downhill_ok, "hidden_sandwich_qJ": qJ_hid,
        "barrier_erased_ok": barrier_erased_ok, "part3_witnesses_ok": part3_ok,
        "passed": passed,
    }


# ---------------------------------------------------------------------------
# Part 1: Live C99 Engine Self-Tests (ST1-ST5 including T_strict(24+42) & Amnesia)
# ---------------------------------------------------------------------------
def run_engine_self_tests(lib: ctypes.CDLL, ledger: m119.PhiloxStreamLedger, dev_mode: bool) -> Dict[str, Any]:
    B_test = np.ascontiguousarray(14.0 * np.linspace(0.0, 1.0, QT_NBINS + 1) ** 0.7, dtype=np.float64)
    Bp = B_test.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    m1 = lib.cdt_create(36, ctypes.c_uint64(ledger.derive("st_m1", 0)))
    m2 = lib.cdt_create(36, ctypes.c_uint64(ledger.derive("st_m2", 0)))
    lib.cdt_set_params(m1, 2.2, 0.25, 0.6, 2.0 / 5000.0, 5000.0, 0, 0.0, 720, 190000)
    lib.cdt_set_params(m2, 2.2, 0.25, 0.6, 2.0 / 5000.0, 5000.0, 0, 0.0, 720, 190000)
    lib.cdt_step_n(m1, 180000); lib.cdt_step_n(m2, 180000)
    lib.cdt_set_params(m1, 2.2, 0.915, 0.6, 0.14 / 5000.0, 5000.0, 0, 0.0, 720, 190000)
    lib.cdt_set_params(m2, 2.2, 0.915, 0.6, 0.14 / 5000.0, 5000.0, 0, 0.0, 720, 190000)
    # Activate ALL THREE q_tilde_joint terms simultaneously (alpha + lin_lam + gamma_B * B_tab)
    lib.cdt_set_qt_unified_124(m1, 25.0, 0.70, 40.0, 1.0, WB_JOINT, QT_SCALE, QT_NBINS, Bp)
    lib.cdt_set_qt_unified_124(m2, 0.0, 0.0, 0.0, 0.0, WB_JOINT, QT_SCALE, QT_NBINS, Bp)
    lib.cdt_set_teleport(m1, 80); lib.cdt_set_tele_b(m1, 120)
    lib.cdt_step_n(m1, 60000 if dev_mode else 100000)
    lib.cdt_step_n(m2, 40000 if dev_mode else 60000)
    lib.cdt_sync_r1(m1); lib.cdt_sync_r1(m2)

    # ST1: All 7 local Pachner moves with unified 9-param q_tilde_joint active
    pdb, padr = ctypes.c_double(), ctypes.c_double()
    pirr, pm50, plerr = ctypes.c_int(), ctypes.c_int(), ctypes.c_int()
    ac7 = np.zeros(7, dtype=np.int32)
    lib.cdt_audit_reversibility_db(
        m1, 15000 if dev_mode else 25000,
        ctypes.byref(pdb), ctypes.byref(padr), ctypes.byref(pirr), ctypes.byref(pm50), ctypes.byref(plerr),
        ac7.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
    )

    # ST2A: Strict spatial teleport T_strict(28+82) DB
    n_tv = 10000 if dev_mode else 18000
    tv_db, tv_acc, tv_m50 = ctypes.c_double(), ctypes.c_int(), ctypes.c_int()
    lib.cdt_audit_teleport_db(m1, n_tv, ctypes.byref(tv_db), ctypes.byref(tv_acc), ctypes.byref(tv_m50))

    # ST2B: Strict atomic inter-slab sandwich teleport T_strict(24+42) DB (verifies n_tl_e4 == n_tl_e4_pred!)
    n_tb = 15000 if dev_mode else 25000
    tb_db, tb_acc, tb_m50 = ctypes.c_double(), ctypes.c_int(), ctypes.c_int()
    lib.cdt_audit_tele_b_db(m1, n_tb, ctypes.byref(tb_db), ctypes.byref(tb_acc), ctypes.byref(tb_m50))

    # ST3: Independent raw-profile 9-parameter swap DB
    sw_db = ctypes.c_double()
    lib.cdt_audit_unified_swap_db_124(
        m1, m2,
        2.20, 0.60, 0.916, 0.14 / 5000.0, 5000.0, 25.0, 0.70, 40.0, 1.0,
        2.20, 0.60, 0.914, 0.14 / 5000.0, 5000.0, 0.0,  0.00,  0.0, 0.0,
        WB_JOINT, QT_SCALE, QT_NBINS, Bp, ctypes.byref(sw_db),
    )
    st3_m50 = int((lib.cdt_verify_mod50(m1) != 0) + (lib.cdt_verify_mod50(m2) != 0))
    lib.cdt_destroy(m1); lib.cdt_destroy(m2)

    # ST4: Live unified 9-parameter DEO FSM test (identical slots -> a=1.0 -> exact ballistic rate 0.50!)
    M_f = 8
    reps_f = (ctypes.c_void_p * M_f)()
    sds_f = [ledger.derive("st4_fsm", i) for i in range(M_f)]
    lib.cdt_vpt_parallel_grow_gen(
        reps_f, M_f, min(M_f, 4), 24,
        (ctypes.c_double * M_f)(*([2.2] * M_f)), (ctypes.c_double * M_f)(*([0.6] * M_f)),
        (ctypes.c_double * M_f)(*([0.915] * M_f)), (ctypes.c_double * M_f)(*([0.14 / 2000.0] * M_f)),
        (ctypes.c_double * M_f)(*([2000.0] * M_f)), (ctypes.c_uint64 * M_f)(*sds_f),
        (ctypes.c_int * M_f)(*([0] * M_f)), 0, 480, 20000,
    )
    z_f = (ctypes.c_double * M_f)(*([0.0] * M_f))
    zero_steps = (ctypes.c_int * M_f)(*([0] * M_f))
    tid_f = (ctypes.c_int * M_f)(*range(M_f))
    sw_s = ledger.derive("st4_sw", 0)
    sw_rng = (ctypes.c_uint64 * 2)(sw_s, (sw_s ^ 0x9E3779B97F4A7C15) | 1)
    wid = (ctypes.c_int * M_f)(*range(M_f)); ws = (ctypes.c_int * M_f)(*[1 if i == 0 else 0 for i in range(M_f)])
    satt = (ctypes.c_int64 * (M_f - 1))(*([0] * (M_f - 1))); sacc = (ctypes.c_int64 * (M_f - 1))(*([0] * (M_f - 1)))
    par = ctypes.c_int(0)
    rt_half = int(lib.cdt_unified_qt_deo_run_block_124(
        reps_f, (ctypes.c_double * M_f)(*([2.2] * M_f)), (ctypes.c_double * M_f)(*([0.6] * M_f)),
        (ctypes.c_double * M_f)(*([0.915] * M_f)), (ctypes.c_double * M_f)(*([0.14 / 2000.0] * M_f)),
        (ctypes.c_double * M_f)(*([2000.0] * M_f)), z_f, z_f, z_f, z_f,
        WB_JOINT, QT_SCALE, 0, None, zero_steps, tid_f, M_f, 1, M_f - 1, 1, 1, ctypes.byref(par),
        sw_rng, wid, ws, None, None, satt, sacc,
    ))
    rt_bulk = int(lib.cdt_unified_qt_deo_run_block_124(
        reps_f, (ctypes.c_double * M_f)(*([2.2] * M_f)), (ctypes.c_double * M_f)(*([0.6] * M_f)),
        (ctypes.c_double * M_f)(*([0.915] * M_f)), (ctypes.c_double * M_f)(*([0.14 / 2000.0] * M_f)),
        (ctypes.c_double * M_f)(*([2000.0] * M_f)), z_f, z_f, z_f, z_f,
        WB_JOINT, QT_SCALE, 0, None, zero_steps, tid_f, M_f, 1, 400, 1, 1, ctypes.byref(par),
        sw_rng, wid, ws, None, None, satt, sacc,
    ))
    st4_m50 = sum(1 if lib.cdt_verify_mod50(reps_f[i]) != 0 else 0 for i in range(M_f))
    for i in range(M_f): lib.cdt_destroy(reps_f[i])
    fsm_rate = float(rt_bulk) / 400.0

    # ST5: Direct microscopic amnesia check on 5k (T=36) at top flattening pin (lam=240, T28+82 + T24+42)
    reps_a = (ctypes.c_void_p * 2)()
    sds_a = [ledger.derive("st5_amn", i) for i in range(2)]
    lib.cdt_vpt_parallel_grow_gen(
        reps_a, 2, 2, 36,
        (ctypes.c_double * 2)(2.2, 2.2), (ctypes.c_double * 2)(0.6, 0.6),
        (ctypes.c_double * 2)(0.914, 0.914), (ctypes.c_double * 2)(0.14 / 5000.0, 0.14 / 5000.0),
        (ctypes.c_double * 2)(5000.0, 5000.0), (ctypes.c_uint64 * 2)(*sds_a),
        (ctypes.c_int * 2)(0, 1), TELE_V_124, 720, 190000,
    )
    for i in range(2):
        lib.cdt_set_tele_b(reps_a[i], TELE_B_124)
        lib.cdt_set_qt_unified_124(reps_a[i], 0.0, 0.0, 240.0, 0.0, WB_JOINT, QT_SCALE, 0, None)
    amn_moves = 450000 if dev_mode else 1200000
    lib.cdt_pool_step_independent(reps_a, 2, 2, amn_moves)
    st_arr = np.zeros(18, dtype=np.float64); sv3 = np.zeros(36, dtype=np.int32); sb = np.zeros(36, dtype=np.int32)
    amn_out: Dict[str, Any] = {}
    st5_m50 = 0
    for idx, nm in enumerate(("warm", "cold")):
        lib.cdt_get_stats(reps_a[idx], st_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_double)), sv3.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), None, None)
        lib.cdt_get_slab_b(reps_a[idx], sb.ctypes.data_as(ctypes.POINTER(ctypes.c_int)))
        r1, r2, _, prt, _ = _profile_metrics(sv3)
        b1, _, _, prb, _ = _profile_metrics(sb)
        st5_m50 += int(lib.cdt_verify_mod50(reps_a[idx]) != 0)
        amn_out[nm] = {"R1": r1, "b1": b1, "PR_t": prt, "PR_b": prb, "N0_over_N4": float(st_arr[0]) / max(float(st_arr[6]), 1.0), "Omax": float(st_arr[12])}
        lib.cdt_destroy(reps_a[idx])
    amn_ok = bool(
        min(amn_out["warm"]["PR_t"], amn_out["cold"]["PR_t"]) >= TOP_PR_T_MIN
        and min(amn_out["warm"]["PR_b"], amn_out["cold"]["PR_b"]) >= TOP_PR_B_MIN
        and max(amn_out["warm"]["R1"], amn_out["cold"]["R1"]) <= TOP_R1_MAX
        and max(amn_out["warm"]["b1"], amn_out["cold"]["b1"]) <= TOP_B1_MAX
        and st5_m50 == 0
    )

    # ST6: Multi-thread worker-assignment & exact executed-move parity check across n_threads in {1, 4, 7, 8} (P1.2)
    M_mt = 16
    mt_steps = [150] * 3 + [30] * 10 + [150] * 3
    mt_expected = int(2 * sum(mt_steps))
    mt_parity: Dict[str, Any] = {}
    mt_ok = True
    reps_mt = (ctypes.c_void_p * M_mt)()
    sds_mt = [ledger.derive("st6_mt", i) for i in range(M_mt)]
    lib.cdt_vpt_parallel_grow_gen(
        reps_mt, M_mt, 4, 24,
        (ctypes.c_double * M_mt)(*([2.2] * M_mt)), (ctypes.c_double * M_mt)(*([0.6] * M_mt)),
        (ctypes.c_double * M_mt)(*([0.915] * M_mt)), (ctypes.c_double * M_mt)(*([0.14 / 2000.0] * M_mt)),
        (ctypes.c_double * M_mt)(*([2000.0] * M_mt)), (ctypes.c_uint64 * M_mt)(*sds_mt),
        (ctypes.c_int * M_mt)(*([0] * M_mt)), 0, 480, 10000,
    )
    z_mt = (ctypes.c_double * M_mt)(*([0.0] * M_mt))
    st_mt_c = (ctypes.c_int * M_mt)(*mt_steps)
    sw_mt = ledger.derive("st6_sw", 0)
    sw_mt_rng = (ctypes.c_uint64 * 2)(sw_mt, (sw_mt ^ 0x9E3779B97F4A7C15) | 1)
    for nt in (1, 4, 7, 8):
        for i in range(M_mt): lib.cdt_reset_total_steps_124(reps_mt[i])
        tmap = _bipolar_thread_map_124(M_mt, nt)
        tid_mt = (ctypes.c_int * M_mt)(*tmap)
        wid_m = (ctypes.c_int * M_mt)(*range(M_mt)); ws_m = (ctypes.c_int * M_mt)(*[1 if i == 0 else 0 for i in range(M_mt)])
        sa_m = (ctypes.c_int64 * (M_mt - 1))(*([0] * (M_mt - 1))); sc_m = (ctypes.c_int64 * (M_mt - 1))(*([0] * (M_mt - 1)))
        pm_ = ctypes.c_int(0)
        lib.cdt_unified_qt_deo_run_block_124(
            reps_mt, (ctypes.c_double * M_mt)(*([2.2] * M_mt)), (ctypes.c_double * M_mt)(*([0.6] * M_mt)),
            (ctypes.c_double * M_mt)(*([0.915] * M_mt)), (ctypes.c_double * M_mt)(*([0.14 / 2000.0] * M_mt)),
            (ctypes.c_double * M_mt)(*([2000.0] * M_mt)), z_mt, z_mt, z_mt, z_mt,
            WB_JOINT, QT_SCALE, 0, None, st_mt_c, tid_mt, M_mt, nt, 2, 1, 1, ctypes.byref(pm_),
            sw_mt_rng, wid_m, ws_m, None, None, sa_m, sc_m,
        )
        executed = sum(int(lib.cdt_get_total_steps_124(reps_mt[i])) for i in range(M_mt))
        mt_parity[f"threads_{nt}"] = {"expected": mt_expected, "executed": executed, "exact_match": bool(executed == mt_expected)}
        if executed != mt_expected:
            mt_ok = False
    for i in range(M_mt): lib.cdt_destroy(reps_mt[i])

    passed = bool(
        pdb.value < 1e-11 and padr.value < 1e-11 and pirr.value == 0 and pm50.value == 0 and plerr.value == 0
        and int(ac7.min()) > 0
        and tv_db.value < 1e-11 and tv_m50.value == 0 and tv_acc.value > 100
        and tb_db.value < 1e-12 and tb_m50.value == 0 and tb_acc.value > 200
        and sw_db.value < 1e-12 and st3_m50 == 0
        and rt_half == 0 and abs(fsm_rate - 0.50) < 0.03 and st4_m50 == 0
        and amn_ok and mt_ok
    )
    return {
        "ST1_pachner7_qt_db_err": float(pdb.value), "ST1_pachner7_qt_action_drift": float(padr.value),
        "ST1_irrev": int(pirr.value), "ST1_lerr": int(plerr.value), "ST1_min_acc7": int(ac7.min()), "ST1_mod50_fail": int(pm50.value),
        "ST2A_tele28_82_db_err": float(tv_db.value), "ST2A_tele28_82_acc_rate": float(tv_acc.value) / float(n_tv), "ST2A_mod50_fail": int(tv_m50.value),
        "ST2B_tele24_42_db_err": float(tb_db.value), "ST2B_tele24_42_acc_rate": float(tb_acc.value) / float(n_tb), "ST2B_tele24_42_acc": int(tb_acc.value), "ST2B_mod50_fail": int(tb_m50.value),
        "ST3_unified_9param_swap_db_err": float(sw_db.value), "ST3_mod50_fail": st3_m50,
        "ST4_half_trip_rt": rt_half, "ST4_deo_ballistic_rate": fsm_rate, "ST4_mod50_fail": st4_m50,
        "ST5_top_profile_flattening_5k_moves": amn_moves, "ST5_amnesia_5k": amn_out, "ST5_amnesia_passed": amn_ok, "ST5_mod50_fail": st5_m50,
        "ST6_multithread_bipolar_move_parity": mt_parity, "ST6_multithread_parity_passed": mt_ok,
        "passed": passed,
    }


# ---------------------------------------------------------------------------
# Unified Calibration & Locked Production Runners (Bipolar B_TI, Convex Umbrella, F2P MUCA)
# ---------------------------------------------------------------------------
def _bipolar_thread_map_124(M: int, n_threads: int) -> List[int]:
    """Load-balanced worker assignment strictly within [0, nt - 1] for ALL supported thread counts (1 <= n_threads <= 8).
    For M=16 and n_threads >= 8, preserves the exact 100%-balanced 8-thread bipolar map [0,1,2,3x5,4x5,5,6,7]."""
    nt = max(1, min(M, n_threads))
    if M == 16 and nt == 8:
        return [0, 1, 2, 3, 3, 3, 3, 3, 4, 4, 4, 4, 4, 5, 6, 7]
    # Greedy LPT bin-packing using exact 5:1 reservoir-to-bridge step weights
    weights = [5 if (k < 3 or k >= M - 3) else 1 for k in range(M)]
    loads = [0] * nt
    tmap = [0] * M
    for k in sorted(range(M), key=lambda idx: (-weights[idx], idx)):
        best_t = min(range(nt), key=lambda t: (loads[t], t))
        tmap[k] = best_t
        loads[best_t] += weights[k]
    return tmap


def _furnace_cal_moves_123(M: int, N4: float, furnace: bool, dev_mode: bool) -> int:
    """Exact pre-production calibration move count (excluding growth) executed by m123.calibrate_qvar_ladder_123."""
    n_s1 = 4 if dev_mode else 5
    steps_s1 = int((80000 if dev_mode else 100000) * max(1.0, N4 / 5000.0))
    cal_steps = ([1500] * 12 + [4500] * 4) if (furnace and M == 16) else ([1200] * M)
    n_s2 = 5 if dev_mode else 7
    n_sub = 3 if dev_mode else 4
    rpb_c = 45 if dev_mode else 70
    return int(n_s1 * M * steps_s1 + n_s2 * n_sub * rpb_c * sum(cal_steps))


def _pool_stats_arrays(lib: ctypes.CDLL, reps: Any, M: int) -> Tuple[np.ndarray, np.ndarray]:
    o0 = np.zeros(M); o4 = np.zeros(M); o41 = np.zeros(M); or1 = np.zeros(M)
    lib.cdt_vpt_get_slot_stats(
        reps, M,
        o0.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        o4.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        o41.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        or1.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
    )
    return o4, or1


def calibrate_bipolar_qjoint_124(
    lib: ctypes.CDLL, T: int, N4: float, M: int, k0: float, dl: float, k4_init: float,
    lam_max_ti: float, alpha_tilt: float, lam_floor: float,
    wb: float, tele_v: int, tele_b: int, n_threads: int,
    ledger: m119.PhiloxStreamLedger, tag: str, dev_mode: bool,
) -> Dict[str, Any]:
    """Calibrates Fixed-k0 Bipolar Reservoir B_TI(q_tilde_joint) (slots 0,1,2 exact unbiased gamma=0;
    slots 3..12 equi-rejection bridge; slots 13,14,15 top flattening gamma=1) WITH N4 > 7500 volume pre-settle."""
    eps0 = 0.14 / N4; eps_cal = 0.50 / N4
    slot_tid = _bipolar_thread_map_124(M, n_threads)
    tid_c = (ctypes.c_int * M)(*slot_tid)
    cal_moves = 0

    # Stage 1: 16-slot Thermodynamic Integration for monotone B_TI(q_tilde_joint)
    s_ti = np.linspace(0.0, 1.0, M, dtype=np.float64)
    lam_ti = lam_max_ti * (s_ti ** 2.6)
    k4_ti = np.full(M, k4_init, dtype=np.float64)
    reps_ti = (ctypes.c_void_p * M)()
    sds_ti = [ledger.derive(f"{tag}_ti", i) for i in range(M)]
    cs_ti = [1 if i < 6 else (i & 1) for i in range(M)]
    lib.cdt_vpt_parallel_grow_gen(
        reps_ti, M, min(M, n_threads), T,
        (ctypes.c_double * M)(*([k0] * M)), (ctypes.c_double * M)(*([dl] * M)),
        (ctypes.c_double * M)(*k4_ti), (ctypes.c_double * M)(*([eps_cal] * M)), (ctypes.c_double * M)(*([N4] * M)),
        (ctypes.c_uint64 * M)(*sds_ti), (ctypes.c_int * M)(*cs_ti), tele_v, 20 * T, 190000,
    )
    for k in range(M): lib.cdt_set_tele_b(reps_ti[k], tele_b)
    # Pre-settle volume to target N4 with bare action (lam=0) until mean(N4) reaches target before K4 adaptation!
    for _ in range(4):
        o4_chk, _ = _pool_stats_arrays(lib, reps_ti, M)
        if float(np.mean(o4_chk)) >= 0.96 * N4:
            break
        st_grow = int(160000 * max(1.0, N4 / 6500.0))
        lib.cdt_pool_step_independent(reps_ti, M, min(M, n_threads), st_grow)
        cal_moves += M * st_grow
    for k in range(M):
        lib.cdt_set_qt_unified_124(reps_ti[k], 0.0, 0.0, float(lam_ti[k]), 0.0, wb, QT_SCALE, 0, None)

    n_ti_r = 5 if dev_mode else 7
    ti_step = int((55000 if dev_mode else 90000) * max(1.0, N4 / 5000.0))
    q_acc = np.zeros(M)
    n_q_samps = 0
    for r in range(n_ti_r):
        lib.cdt_pool_step_independent(reps_ti, M, min(M, n_threads), ti_step)
        cal_moves += M * ti_step
        o4, _ = _pool_stats_arrays(lib, reps_ti, M)
        ec_r = eps_cal if r < (n_ti_r - 2) else eps0
        for k in range(M):
            k4_ti[k] = float(np.clip(k4_ti[k] + np.clip(1.4 * ec_r * (o4[k] - N4), -0.025, 0.025), 0.30, 3.0))
        k4_ti = np.polyval(np.polyfit(s_ti, k4_ti, 2), s_ti)
        for k in range(M):
            lib.cdt_set_params(reps_ti[k], k0, float(k4_ti[k]), dl, eps_cal if r < (n_ti_r - 3) else eps0, N4, 0, 0.0, 20 * T, 190000)
            lib.cdt_set_qt_unified_124(reps_ti[k], 0.0, 0.0, float(lam_ti[k]), 0.0, wb, QT_SCALE, 0, None)
        if r >= n_ti_r - 2:
            for k in range(M): q_acc[k] += float(lib.cdt_get_qtilde(reps_ti[k]))
            n_q_samps += 1
    q_mean = q_acc / max(1, n_q_samps)
    for k in range(M): lib.cdt_destroy(reps_ti[k])

    # Enforce non-increasing lambda(q) from HIGH lambda down to LOW lambda (never erasing lam_max_ti!)
    qs_desc = q_mean[::-1].copy()
    ls_desc = lam_ti[::-1].copy()
    for j in range(1, len(qs_desc)):
        if qs_desc[j] < qs_desc[j - 1] + 0.005:
            qs_desc[j] = qs_desc[j - 1] + 0.005
    q_grid = np.linspace(0.0, QT_SCALE, QT_NBINS + 1, dtype=np.float64)
    lam_grid = np.interp(q_grid, qs_desc, ls_desc, left=float(ls_desc[0]), right=float(ls_desc[-1]))
    lam_eff = np.maximum(lam_grid, lam_floor) + alpha_tilt
    dq = QT_SCALE / QT_NBINS
    B_ti = np.zeros(QT_NBINS + 1, dtype=np.float64)
    for j in range(1, QT_NBINS + 1):
        B_ti[j] = B_ti[j - 1] + 0.5 * (lam_eff[j - 1] + lam_eff[j]) * dq
    B_ti = np.ascontiguousarray(B_ti, dtype=np.float64)
    B_ptr = B_ti.ctypes.data_as(ctypes.POINTER(ctypes.c_double))

    # Stage 2: Calibrate Bipolar gamma_k (0,0,0, bridge 3..12, 1,1,1) + smooth K_4
    M_br = 11
    s_br = np.linspace(0.0, 1.0, M_br + 1, dtype=np.float64)
    gam_arr = np.concatenate([np.zeros(2), s_br, np.ones(2)])
    k0_arr = np.full(M, k0); dl_arr = np.full(M, dl)
    k4_arr = np.interp(gam_arr, s_ti, k4_ti)
    eps_arr = np.full(M, eps0); V_arr = np.full(M, N4)
    alp_arr = np.zeros(M); cen_arr = np.zeros(M); lam_arr = np.zeros(M)

    reps_c = (ctypes.c_void_p * M)()
    sds_c = [ledger.derive(f"{tag}_cal", i) for i in range(M)]
    cs_c = [1 if i < 6 else (i & 1) for i in range(M)]
    lib.cdt_vpt_parallel_grow_gen(
        reps_c, M, min(M, n_threads), T,
        (ctypes.c_double * M)(*k0_arr), (ctypes.c_double * M)(*dl_arr),
        (ctypes.c_double * M)(*k4_arr), (ctypes.c_double * M)(*eps_arr), (ctypes.c_double * M)(*V_arr),
        (ctypes.c_uint64 * M)(*sds_c), (ctypes.c_int * M)(*cs_c), tele_v, 20 * T, 190000,
    )
    for k in range(M): lib.cdt_set_tele_b(reps_c[k], tele_b)
    for _ in range(4):
        o4_chk, _ = _pool_stats_arrays(lib, reps_c, M)
        if float(np.mean(o4_chk)) >= 0.96 * N4:
            break
        st_grow2 = int(160000 * max(1.0, N4 / 6500.0))
        lib.cdt_pool_step_independent(reps_c, M, min(M, n_threads), st_grow2)
        cal_moves += M * st_grow2

    sw_s = ledger.derive(f"{tag}_csw", 0)
    sw_rng = (ctypes.c_uint64 * 2)(sw_s, (sw_s ^ 0x9E3779B97F4A7C15) | 1)
    wid = (ctypes.c_int * M)(*range(M)); ws = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
    satt = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1))); sacc = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1)))
    par_st = ctypes.c_int(0)
    c_res = 1200 if dev_mode else 2000
    c_mid = 240 if dev_mode else 400
    cal_steps_list = [c_res] * 3 + [c_mid] * 10 + [c_res] * 3
    cal_st = (ctypes.c_int * M)(*cal_steps_list)
    n_cal_r = 5 if dev_mode else 8
    n_sub = 2 if dev_mode else 3
    r_sub = 45 if dev_mode else 70
    accs_last: List[float] = []
    for rnd in range(n_cal_r):
        for j in range(M - 1): satt[j] = 0; sacc[j] = 0
        k0c = (ctypes.c_double * M)(*k0_arr); dlc = (ctypes.c_double * M)(*dl_arr)
        k4c = (ctypes.c_double * M)(*k4_arr); epc = (ctypes.c_double * M)(*eps_arr)
        Vc = (ctypes.c_double * M)(*V_arr); zc = (ctypes.c_double * M)(*alp_arr)
        gmc = (ctypes.c_double * M)(*gam_arr)
        n4_avg = np.zeros(M)
        for _ in range(n_sub):
            lib.cdt_unified_qt_deo_run_block_124(
                reps_c, k0c, dlc, k4c, epc, Vc, zc, zc, zc, gmc,
                wb, QT_SCALE, QT_NBINS, B_ptr, cal_st, tid_c, M, min(M, n_threads), r_sub,
                1, 1, ctypes.byref(par_st), sw_rng, wid, ws, None, None, satt, sacc,
            )
            cal_moves += sum(cal_steps_list) * r_sub
            o4, _ = _pool_stats_arrays(lib, reps_c, M)
            n4_avg += o4
        n4_avg /= float(n_sub)
        accs_last = [float(sacc[j]) / max(1, int(satt[j])) for j in range(M - 1)]
        gain = 0.85 / (1.0 + 0.15 * rnd)
        k4_tgt = np.array([float(np.clip(k4_arr[k] + np.clip(gain * 2.0 * eps0 * (n4_avg[k] - N4), -0.015, 0.015), 0.30, 3.0)) for k in range(M)])
        k4_poly = np.polyfit(gam_arr, k4_tgt, 2)
        if rnd <= (1 if dev_mode else 3):
            br_accs = accs_last[2:13]
            rejs = np.array([max(1.0 - a, 0.02) for a in br_accs], dtype=np.float64)
            cum = np.concatenate([[0.0], np.cumsum(rejs)])
            if float(cum[-1]) > 1e-6:
                st = np.interp(np.linspace(0.0, float(cum[-1]), M_br + 1), cum, s_br)
                sn = 0.40 * s_br + 0.60 * st; sn[0] = 0.0; sn[-1] = 1.0
                for k in range(1, M_br):
                    sn[k] = float(np.clip(sn[k], sn[k - 1] + 0.015, 1.0 - (M_br - k) * 0.015))
                s_br = sn
                gam_arr = np.concatenate([np.zeros(2), s_br, np.ones(2)])
        k4_arr = np.polyval(k4_poly, gam_arr)
    for k in range(M): lib.cdt_destroy(reps_c[k])
    assert alp_arr[0] == 0.0 and lam_arr[0] == 0.0 and gam_arr[0] == 0.0
    return {
        "k0_arr": k0_arr, "dl_arr": dl_arr, "k4_arr": k4_arr, "eps_arr": eps_arr, "V_arr": V_arr,
        "alp_arr": alp_arr, "cen_arr": cen_arr, "lam_arr": lam_arr, "gam_arr": gam_arr,
        "B_tab": B_ti, "nbins": QT_NBINS, "wb": wb, "tele_v": tele_v, "tele_b": tele_b,
        "slot_tid": slot_tid, "cal_acc_last": accs_last, "B_span": float(B_ti[-1]),
        "cal_moves_excl_growth": int(cal_moves),
    }


def calibrate_convex_umbrella_124(
    lib: ctypes.CDLL, T: int, N4: float, M: int, k0: float, dl: float, k4_init: float,
    alpha_max: float, lam_top: float, wb: float, tele_v: int, tele_b: int, n_threads: int,
    ledger: m119.PhiloxStreamLedger, tag: str, dev_mode: bool,
) -> Dict[str, Any]:
    """Calibrates Strictly Convex Quadratic-Linear Umbrella U_k(q̃) = α_k (q̃ - c_k)^2 + λ_k q̃ (α_0 = λ_0 = 0 exact)."""
    eps0 = 0.14 / N4; eps_cal = 0.50 / N4
    slot_tid = [i % min(8, n_threads) for i in range(M)]
    tid_c = (ctypes.c_int * M)(*slot_tid)
    cal_moves = 0

    reps = (ctypes.c_void_p * M)()
    sds = [ledger.derive(f"{tag}_cal", i) for i in range(M)]
    lib.cdt_vpt_parallel_grow_gen(
        reps, M, min(M, n_threads), T,
        (ctypes.c_double * M)(*([k0] * M)), (ctypes.c_double * M)(*([dl] * M)),
        (ctypes.c_double * M)(*([k4_init] * M)), (ctypes.c_double * M)(*([eps_cal] * M)), (ctypes.c_double * M)(*([N4] * M)),
        (ctypes.c_uint64 * M)(*sds), (ctypes.c_int * M)(*([0, 1] * (M // 2))), tele_v, 20 * T, 190000,
    )
    for k in range(M): lib.cdt_set_tele_b(reps[k], tele_b)
    if N4 > 7500.0:
        pre_st = int((180000 if dev_mode else 450000) * (N4 / 12500.0))
        lib.cdt_pool_step_independent(reps, M, min(M, n_threads), pre_st)
        cal_moves += M * pre_st

    k4_c0 = k4_init
    n_k4 = 3 if dev_mode else 5
    k4_st = int((45000 if dev_mode else 80000) * max(1.0, N4 / 6500.0))
    for r in range(n_k4):
        ec = eps_cal if r < max(1, n_k4 - 2) else eps0
        for i in range(M): lib.cdt_set_params(reps[i], k0, k4_c0, dl, ec, N4, 0, 0.0, 20 * T, 190000)
        lib.cdt_pool_step_independent(reps, M, min(M, n_threads), k4_st)
        cal_moves += M * k4_st
        o4, _ = _pool_stats_arrays(lib, reps, M)
        k4_c0 = float(np.clip(k4_c0 + np.clip(1.4 * ec * (float(np.mean(o4)) - N4), -0.025, 0.025), 0.30, 3.0))
    q_bare = np.array([float(lib.cdt_get_qtilde(reps[i])) for i in range(M)])
    c_hi = float(np.clip(np.percentile(q_bare, 65), 0.55, 1.15))

    s_ramp = 0.22
    def eval_curve(s_arr: np.ndarray):
        alp = np.zeros_like(s_arr); cen = np.full_like(s_arr, c_hi); lam = np.zeros_like(s_arr)
        for k, s in enumerate(s_arr):
            if s <= 0.0:
                alp[k] = 0.0; cen[k] = c_hi; lam[k] = 0.0
            elif s < s_ramp:
                u = s / s_ramp; alp[k] = alpha_max * (u * u); cen[k] = c_hi; lam[k] = 0.0
            else:
                u = (s - s_ramp) / (1.0 - s_ramp)
                alp[k] = alpha_max; cen[k] = c_hi * (1.0 - u)
                lam[k] = lam_top * (max(0.0, (u - 0.55) / 0.45) ** 1.5)
        alp[0] = 0.0; lam[0] = 0.0
        return alp, cen, lam

    s_grid = np.linspace(0.0, 1.0, M, dtype=np.float64)
    alp_arr, cen_arr, lam_arr = eval_curve(s_grid)
    k0_arr = np.full(M, k0); dl_arr = np.full(M, dl); k4_arr = np.full(M, k4_c0)
    eps_arr = np.full(M, eps0); V_arr = np.full(M, N4); gam_arr = np.zeros(M)

    sw_s = ledger.derive(f"{tag}_csw", 0)
    sw_rng = (ctypes.c_uint64 * 2)(sw_s, (sw_s ^ 0x9E3779B97F4A7C15) | 1)
    wid = (ctypes.c_int * M)(*range(M)); ws = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
    satt = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1))); sacc = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1)))
    par_st = ctypes.c_int(0)
    cs_v = 1000 if dev_mode else 1400
    cal_st = (ctypes.c_int * M)(*([cs_v] * M))
    n_cal_r = 4 if dev_mode else 7
    n_sub = 2 if dev_mode else 3
    r_sub = 45 if dev_mode else 80
    accs_last: List[float] = []
    for rnd in range(n_cal_r):
        for j in range(M - 1): satt[j] = 0; sacc[j] = 0
        k0c = (ctypes.c_double * M)(*k0_arr); dlc = (ctypes.c_double * M)(*dl_arr)
        k4c = (ctypes.c_double * M)(*k4_arr); epc = (ctypes.c_double * M)(*eps_arr)
        Vc = (ctypes.c_double * M)(*V_arr); alc = (ctypes.c_double * M)(*alp_arr)
        cnc = (ctypes.c_double * M)(*cen_arr); lmc = (ctypes.c_double * M)(*lam_arr); gmc = (ctypes.c_double * M)(*gam_arr)
        n4_avg = np.zeros(M)
        for _ in range(n_sub):
            lib.cdt_unified_qt_deo_run_block_124(
                reps, k0c, dlc, k4c, epc, Vc, alc, cnc, lmc, gmc,
                wb, QT_SCALE, 0, None, cal_st, tid_c, M, min(M, n_threads), r_sub,
                1, 1, ctypes.byref(par_st), sw_rng, wid, ws, None, None, satt, sacc,
            )
            cal_moves += M * cs_v * r_sub
            o4, _ = _pool_stats_arrays(lib, reps, M)
            n4_avg += o4
        n4_avg /= float(n_sub)
        accs_last = [float(sacc[j]) / max(1, int(satt[j])) for j in range(M - 1)]
        gain = 0.85 / (1.0 + 0.15 * rnd)
        k4_tgt = np.array([float(np.clip(k4_arr[k] + np.clip(gain * 2.0 * eps0 * (n4_avg[k] - N4), -0.015, 0.015), 0.30, 3.0)) for k in range(M)])
        x_all = np.linspace(0.0, 1.0, M)
        k4_poly = np.polyfit(x_all, k4_tgt, 2)
        if rnd <= (1 if dev_mode else 3):
            rejs = np.array([max(1.0 - a, 0.02) for a in accs_last], dtype=np.float64)
            cum = np.concatenate([[0.0], np.cumsum(rejs)])
            if float(cum[-1]) > 1e-6:
                st = np.interp(np.linspace(0.0, float(cum[-1]), M), cum, s_grid)
                sn = 0.35 * s_grid + 0.65 * st; sn[0] = 0.0; sn[-1] = 1.0
                for k in range(1, M - 1): sn[k] = float(np.clip(sn[k], sn[k - 1] + 0.015, 1.0 - (M - 1 - k) * 0.015))
                s_grid = sn
                alp_arr, cen_arr, lam_arr = eval_curve(s_grid)
        k4_arr = np.polyval(k4_poly, x_all)
    for k in range(M): lib.cdt_destroy(reps[k])
    assert alp_arr[0] == 0.0 and lam_arr[0] == 0.0 and gam_arr[0] == 0.0
    return {
        "k0_arr": k0_arr, "dl_arr": dl_arr, "k4_arr": k4_arr, "eps_arr": eps_arr, "V_arr": V_arr,
        "alp_arr": alp_arr, "cen_arr": cen_arr, "lam_arr": lam_arr, "gam_arr": gam_arr,
        "B_tab": None, "nbins": 0, "wb": wb, "tele_v": tele_v, "tele_b": tele_b,
        "slot_tid": slot_tid, "cal_acc_last": accs_last, "c_hi": c_hi,
        "cal_moves_excl_growth": int(cal_moves),
    }


def run_locked_unified_qt_ensemble_124(
    lib: ctypes.CDLL, cal: Dict[str, Any], T: int, N4: float,
    burn_blks: int, prod_blks: int, rpb: int, slot_steps: List[int],
    cold_start: bool, n_threads: int, ledger: m119.PhiloxStreamLedger, tag: str,
    store_raw_profs: bool = False,
) -> Dict[str, Any]:
    """Locked production runner for any calibrated 9-parameter `q_tilde_joint` ladder (slot 0 = exact unbiased!)."""
    t0 = time.time()
    M = len(cal["k0_arr"])
    assert abs(float(cal["alp_arr"][0])) == 0.0 and abs(float(cal["lam_arr"][0])) == 0.0 and abs(float(cal["gam_arr"][0])) == 0.0
    k0c = (ctypes.c_double * M)(*cal["k0_arr"]); dlc = (ctypes.c_double * M)(*cal["dl_arr"])
    k4c = (ctypes.c_double * M)(*cal["k4_arr"]); epc = (ctypes.c_double * M)(*cal["eps_arr"])
    Vc = (ctypes.c_double * M)(*cal["V_arr"]); alc = (ctypes.c_double * M)(*cal["alp_arr"])
    cnc = (ctypes.c_double * M)(*cal["cen_arr"]); lmc = (ctypes.c_double * M)(*cal["lam_arr"])
    gmc = (ctypes.c_double * M)(*cal["gam_arr"])
    B_ptr = cal["B_tab"].ctypes.data_as(ctypes.POINTER(ctypes.c_double)) if cal["B_tab"] is not None else None
    st_c = (ctypes.c_int * M)(*slot_steps)
    tid_c = (ctypes.c_int * M)(*cal["slot_tid"])

    sds = [ledger.derive(f"{tag}_slot", i) for i in range(M)]
    reps = (ctypes.c_void_p * M)()
    lib.cdt_vpt_parallel_grow_gen(
        reps, M, min(M, n_threads), T, k0c, dlc, k4c, epc, Vc,
        (ctypes.c_uint64 * M)(*sds), (ctypes.c_int * M)(*([1 if cold_start else 0] * M)),
        int(cal["tele_v"]), 20 * T, 190000,
    )
    for k in range(M): lib.cdt_set_tele_b(reps[k], int(cal["tele_b"]))
    sw_s = ledger.derive(f"{tag}_sw", 0)
    sw_rng = (ctypes.c_uint64 * 2)(sw_s, (sw_s ^ 0x9E3779B97F4A7C15) | 1)
    wid = (ctypes.c_int * M)(*range(M)); ws = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
    wmin = (ctypes.c_int * M)(*range(M)); wmax = (ctypes.c_int * M)(*range(M))
    satt = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1))); sacc = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1)))
    par_st = ctypes.c_int(0)

    for _ in range(burn_blks):
        lib.cdt_unified_qt_deo_run_block_124(
            reps, k0c, dlc, k4c, epc, Vc, alc, cnc, lmc, gmc,
            float(cal["wb"]), QT_SCALE, int(cal["nbins"]), B_ptr,
            st_c, tid_c, M, min(M, n_threads), rpb, 1, 1, ctypes.byref(par_st), sw_rng, wid, ws, None, None, satt, sacc,
        )
    for i in range(M): wid[i] = i; ws[i] = 1 if i == 0 else 0; wmin[i] = i; wmax[i] = i
    for j in range(M - 1): satt[j] = 0; sacc[j] = 0

    st = np.zeros(18, dtype=np.float64); sv3 = np.zeros(T, dtype=np.int32); sb = np.zeros(T, dtype=np.int32)
    stp = st.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    svp = sv3.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
    sbp = sb.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
    rt_blk: List[int] = []; r1s: List[float] = []; r2s: List[float] = []; b1s: List[float] = []
    h1s: List[complex] = []; r32s: List[float] = []; n04s: List[float] = []; oms: List[float] = []
    prts: List[float] = []; vmaxs: List[float] = []; n4s: List[float] = []; n41s: List[float] = []
    n32s: List[float] = []; n0s: List[float] = []
    profs: List[np.ndarray] = []; sbs: List[np.ndarray] = []
    tr1s: List[float] = []; tprts: List[float] = []; tb1s: List[float] = []; tprbs: List[float] = []
    sn4 = np.zeros(M)

    for _ in range(prod_blks):
        rt_b = int(lib.cdt_unified_qt_deo_run_block_124(
            reps, k0c, dlc, k4c, epc, Vc, alc, cnc, lmc, gmc,
            float(cal["wb"]), QT_SCALE, int(cal["nbins"]), B_ptr,
            st_c, tid_c, M, min(M, n_threads), rpb, 1, 1, ctypes.byref(par_st), sw_rng, wid, ws, wmin, wmax, satt, sacc,
        ))
        rt_blk.append(rt_b)
        lib.cdt_get_stats(reps[0], stp, svp, None, None)
        lib.cdt_get_slab_b(reps[0], sbp)
        profs.append(sv3.copy()); sbs.append(sb.copy())
        r1, r2, _, prt0, h1 = _profile_metrics(sv3)
        b1, _, _, _, _ = _profile_metrics(sb)
        r1s.append(r1); r2s.append(r2); b1s.append(b1); h1s.append(h1); prts.append(prt0)
        vmaxs.append(float(np.max(sv3)))
        n0s.append(float(st[0])); n41s.append(float(st[4])); n32s.append(float(st[5])); n4s.append(float(st[6]))
        r32s.append(float(st[5]) / max(float(st[4]), 1.0))
        n04s.append(float(st[0]) / max(float(st[6]), 1.0))
        oms.append(float(st[12]))

        lib.cdt_get_stats(reps[M - 1], stp, svp, None, None)
        lib.cdt_get_slab_b(reps[M - 1], sbp)
        tr1, _, _, tprt, _ = _profile_metrics(sv3)
        tb1, _, _, tprb, _ = _profile_metrics(sb)
        tr1s.append(tr1); tprts.append(tprt); tb1s.append(tb1); tprbs.append(tprb)
        o4, _ = _pool_stats_arrays(lib, reps, M)
        sn4 += o4

    sn4 /= max(1, prod_blks)
    m50 = sum(1 if lib.cdt_verify_mod50(reps[i]) != 0 else 0 for i in range(M))
    tb_att_tot = 0; tb_acc_tot = 0
    a_c, c_c = ctypes.c_int64(), ctypes.c_int64()
    for i in range(M):
        lib.cdt_get_tele_b_stats(reps[i], ctypes.byref(a_c), ctypes.byref(c_c))
        tb_att_tot += int(a_c.value); tb_acc_tot += int(c_c.value)
        lib.cdt_destroy(reps[i])

    profs_arr = np.array(profs, dtype=np.int32)
    al = m078.com_align_profiles(profs_arr)
    vbar = np.mean(al, axis=0); c3 = m078.fit_cos3_profile(vbar, N4)
    tblob = len(m078.find_connected_blob(vbar, v3_thresh=V3_BLOB_THRESH))
    loo_tbs = [len(m078.find_connected_blob(np.mean(np.delete(al, j, axis=0), axis=0), v3_thresh=V3_BLOB_THRESH)) for j in range(len(al))] if len(al) >= 4 else [tblob]
    accs = [float(sacc[j]) / max(1, int(satt[j])) for j in range(M - 1)]
    sig = 1.0 / math.sqrt(2.0 * float(cal["eps_arr"][0]))
    h = max(1, prod_blks // 2)
    qsz = max(1, prod_blks // 4)
    rt_q = [int(sum(rt_blk[q * qsz:(q + 1) * qsz])) for q in range(4)]
    c1_coh = float(abs(np.mean(h1s)) / max(float(np.mean(r1s)), 1e-12))
    spans = [int(wmax[w] - wmin[w]) for w in range(M)]
    tot_moves = int((burn_blks + prod_blks) * rpb * sum(slot_steps))
    out: Dict[str, Any] = {
        "RT": int(sum(rt_blk)), "rt_quarters": rt_q,
        "n_walkers_full_span": sum(1 for sp in spans if sp == M - 1),
        "R1_mean": float(np.mean(r1s)),
        "R1_se": float(np.std(r1s, ddof=1) / math.sqrt(len(r1s))) if len(r1s) > 1 else 0.0,
        "R1_half_drift": abs(float(np.mean(r1s[h:])) - float(np.mean(r1s[:h]))),
        "R1_quartiles": [round(float(np.mean(r1s[q * qsz:(q + 1) * qsz])), 4) for q in range(4)],
        "R1_trace": [round(float(x), 5) for x in r1s],
        "R2_mean": float(np.mean(r2s)), "b1_mean": float(np.mean(b1s)), "C1_phase_coherence": c1_coh,
        "r32_mean": float(np.mean(r32s)), "N0_over_N4_mean": float(np.mean(n04s)), "Omax_mean": float(np.mean(oms)),
        "cos3_R2": float(c3["R2"]), "T_blob": int(tblob),
        "loo_T_blob_min": int(min(loo_tbs)), "loo_T_blob_max": int(max(loo_tbs)),
        "min_acc": float(min(accs)), "mean_acc": float(np.mean(accs)), "accs": accs,
        "syed_theory": m122.syed_theoretical_rates(accs),
        "max_window_offset_sigma": float(max(abs((sn4[k] - N4) / sig) for k in range(M))),
        "top_slot_PR_t_mean": float(np.mean(tprts)), "top_slot_R1_mean": float(np.mean(tr1s)),
        "top_slot_PR_b_mean": float(np.mean(tprbs)), "top_slot_b1_mean": float(np.mean(tb1s)),
        "tele_b_att": tb_att_tot, "tele_b_acc": tb_acc_tot,
        "tele_b_acc_rate": float(tb_acc_tot) / max(1, tb_att_tot),
        "total_local_moves_burn_plus_prod": tot_moves,
        "aligned_profile_mean": [float(x) for x in vbar],
        "mod50_fail": int(m50), "elapsed_sec": float(time.time() - t0),
        "_rep119": {
            "T": T, "kappa0": float(cal["k0_arr"][0]), "delta": float(cal["dl_arr"][0]),
            "target_N4": N4, "K4_crit": float(cal["k4_arr"][0]),
            "mu_vol": float(2.0 * float(cal["eps_arr"][0]) * (float(np.mean(n4s)) - N4)),
            "K4_top": float(cal["k4_arr"][0]), "K4_bot": float(cal["k4_arr"][-1]),
            "sampling_regime": "bipolar_qtilde_joint_deo_124",
            "mod50_ok": (m50 == 0),
            "profs": [p.tolist() for p in profs],
            "omax_s": oms, "r32_s": r32s, "n0n4_s": n04s,
            "prt_s": prts, "vmax_s": vmaxs,
            "n4_s": n4s, "n41_s": n41s, "n32_s": n32s, "n0_s": n0s,
            "dH_geo": 4.0, "elapsed_s": float(time.time() - t0),
            "round_trips": int(sum(rt_blk)), "max_walker_span": int(max(spans)), "M": M,
            "min_swap_acc": float(min(accs)), "med_swap_acc": float(np.median(accs)),
            "R1_prod_mean": float(np.mean(r1s)),
            "R1_q4": float(np.mean(r1s[max(0, 3 * prod_blks // 4):])),
            "r32_mean": float(np.mean(r32s)), "N0_N4_mean": float(np.mean(n04s)),
            "cold": bool(cold_start),
            "slot_mean_N4": [float(x) for x in sn4],
            "V_arr": [float(x) for x in cal["V_arr"]], "eps_arr": [float(x) for x in cal["eps_arr"]],
            "slot_N4_mean": [float(x) for x in sn4],
            "V_schedule": [float(x) for x in cal["V_arr"]],
            "sig_schedule": [1.0 / math.sqrt(2.0 * float(cal["eps_arr"][k])) for k in range(M)],
        },
    }
    if store_raw_profs:
        out["raw_profs"] = [p.tolist() for p in profs]
        out["raw_slab_b"] = [b.tolist() for b in sbs]
    return out


# ---------------------------------------------------------------------------
# Part 2: Directive #0 Equal-Compute 3-Way Bake-Off on 5k (T=36)
# ---------------------------------------------------------------------------
def run_part2_equal_compute_bakeoff(
    lib: ctypes.CDLL, cfg: Dict[str, Any], n_threads: int,
    ledger: m119.PhiloxStreamLedger, dev_mode: bool,
) -> Dict[str, Any]:
    N4 = float(cfg["N4"]); T = int(cfg["T"]); M = int(cfg["M"])
    burn = int(cfg["burn_blks"]); prod = int(cfg["prod_blks"])

    # Arm 1: EXP-LP-123 Baseline Furnace_Qvar_123 (extensive Q_var, T_strict(28+82) only, tele_b=0)
    steps_furn = [int(cfg["spr_low"])] * 12 + [int(cfg["spr_furn"])] * 4
    rpb_furn = int(cfg["rpb_furn"])
    cal_f = m123.calibrate_qvar_ladder_123(
        lib, T, N4, M, KAPPA0_CANON, DELTA_CANON, float(cfg["k4_init"]),
        float(cfg["mu_qvar_max"]), TELE_QVAR_123, True, n_threads, ledger, "p2_furn", dev_mode,
    )
    f_cal_moves = _furnace_cal_moves_123(M, N4, True, dev_mode)
    rw_f = m123.run_locked_qvar_ensemble_123(lib, cal_f, T, N4, burn, prod, rpb_furn, steps_furn, False, n_threads, ledger, "p2_furn_w")
    rc_f = m123.run_locked_qvar_ensemble_123(lib, cal_f, T, N4, burn, prod, rpb_furn, steps_furn, True, n_threads, ledger, "p2_furn_c")
    del rw_f["_rep119"]; del rc_f["_rep119"]
    mv_f = int((burn + prod) * rpb_furn * sum(steps_furn))
    arm1 = {
        "warm": rw_f, "cold": rc_f, "total_moves_burn_plus_prod_per_start": mv_f,
        "cal_moves_excl_growth": int(f_cal_moves),
        "RT_total": int(rw_f["RT"] + rc_f["RT"]), "rt_min": min(rw_f["RT"], rc_f["RT"]),
        "R1_wc_gap": abs(rw_f["R1_mean"] - rc_f["R1_mean"]),
        "max_R1_half_drift": max(rw_f["R1_half_drift"], rc_f["R1_half_drift"]),
        "top_PR_t_min": min(rw_f["top_slot_PR_t_mean"], rc_f["top_slot_PR_t_mean"]),
        "top_R1_max": max(rw_f["top_slot_R1_mean"], rc_f["top_slot_R1_mean"]),
        "top_slot_flattened_ok": bool(min(rw_f["top_slot_PR_t_mean"], rc_f["top_slot_PR_t_mean"]) >= TOP_PR_T_MIN and max(rw_f["top_slot_R1_mean"], rc_f["top_slot_R1_mean"]) <= TOP_R1_MAX),
        "mod50_fail": int(rw_f["mod50_fail"] + rc_f["mod50_fail"]),
    }

    # Arm 2: Bipolar_qJoint_T2442 (B_TI(q_tilde_joint) + T_strict(28+82) + T_strict(24+42))
    steps_bip = [int(cfg["res_bip"])] * 3 + [int(cfg["mid_bip"])] * 10 + [int(cfg["res_bip"])] * 3
    rpb_bip = int(cfg["rpb_bip"])
    cal_b = calibrate_bipolar_qjoint_124(
        lib, T, N4, M, KAPPA0_CANON, DELTA_CANON, float(cfg["k4_init"]),
        float(cfg["lam_max_ti"]), float(cfg["alpha_tilt"]), float(cfg["lam_floor"]),
        WB_JOINT, TELE_V_124, TELE_B_124, n_threads, ledger, "p2_bip", dev_mode,
    )
    rw_b = run_locked_unified_qt_ensemble_124(lib, cal_b, T, N4, burn, prod, rpb_bip, steps_bip, False, n_threads, ledger, "p2_bip_w")
    rc_b = run_locked_unified_qt_ensemble_124(lib, cal_b, T, N4, burn, prod, rpb_bip, steps_bip, True, n_threads, ledger, "p2_bip_c")
    del rw_b["_rep119"]; del rc_b["_rep119"]
    mv_b = int(rw_b["total_local_moves_burn_plus_prod"])
    arm2 = {
        "warm": rw_b, "cold": rc_b, "total_moves_burn_plus_prod_per_start": mv_b,
        "cal_moves_excl_growth": int(cal_b["cal_moves_excl_growth"]),
        "RT_total": int(rw_b["RT"] + rc_b["RT"]), "rt_min": min(rw_b["RT"], rc_b["RT"]),
        "R1_wc_gap": abs(rw_b["R1_mean"] - rc_b["R1_mean"]),
        "max_R1_half_drift": max(rw_b["R1_half_drift"], rc_b["R1_half_drift"]),
        "top_PR_t_min": min(rw_b["top_slot_PR_t_mean"], rc_b["top_slot_PR_t_mean"]),
        "top_R1_max": max(rw_b["top_slot_R1_mean"], rc_b["top_slot_R1_mean"]),
        "top_PR_b_min": min(rw_b["top_slot_PR_b_mean"], rc_b["top_slot_PR_b_mean"]),
        "top_b1_max": max(rw_b["top_slot_b1_mean"], rc_b["top_slot_b1_mean"]),
        "top_slot_flattened_ok": bool(
            min(rw_b["top_slot_PR_t_mean"], rc_b["top_slot_PR_t_mean"]) >= TOP_PR_T_MIN
            and max(rw_b["top_slot_R1_mean"], rc_b["top_slot_R1_mean"]) <= TOP_R1_MAX
            and min(rw_b["top_slot_PR_b_mean"], rc_b["top_slot_PR_b_mean"]) >= TOP_PR_B_MIN
            and max(rw_b["top_slot_b1_mean"], rc_b["top_slot_b1_mean"]) <= TOP_B1_MAX
        ),
        "mod50_fail": int(rw_b["mod50_fail"] + rc_b["mod50_fail"]),
    }

    # Arm 3: ConvexUmb_qJoint_T2442 (Strictly Convex Quadratic-Linear Umbrella + T_strict(28+82) + T_strict(24+42))
    steps_umb = [int(cfg["spr_umb"])] * M
    rpb_umb = int(cfg["rpb_umb"])
    cal_u = calibrate_convex_umbrella_124(
        lib, T, N4, M, KAPPA0_CANON, DELTA_CANON, float(cfg["k4_init"]),
        float(cfg["alpha_umb"]), float(cfg["lam_top_umb"]),
        WB_JOINT, TELE_V_124, TELE_B_124, n_threads, ledger, "p2_umb", dev_mode,
    )
    rw_u = run_locked_unified_qt_ensemble_124(lib, cal_u, T, N4, burn, prod, rpb_umb, steps_umb, False, n_threads, ledger, "p2_umb_w")
    rc_u = run_locked_unified_qt_ensemble_124(lib, cal_u, T, N4, burn, prod, rpb_umb, steps_umb, True, n_threads, ledger, "p2_umb_c")
    del rw_u["_rep119"]; del rc_u["_rep119"]
    mv_u = int(rw_u["total_local_moves_burn_plus_prod"])
    arm3 = {
        "warm": rw_u, "cold": rc_u, "total_moves_burn_plus_prod_per_start": mv_u,
        "cal_moves_excl_growth": int(cal_u["cal_moves_excl_growth"]),
        "RT_total": int(rw_u["RT"] + rc_u["RT"]), "rt_min": min(rw_u["RT"], rc_u["RT"]),
        "R1_wc_gap": abs(rw_u["R1_mean"] - rc_u["R1_mean"]),
        "max_R1_half_drift": max(rw_u["R1_half_drift"], rc_u["R1_half_drift"]),
        "top_PR_t_min": min(rw_u["top_slot_PR_t_mean"], rc_u["top_slot_PR_t_mean"]),
        "top_R1_max": max(rw_u["top_slot_R1_mean"], rc_u["top_slot_R1_mean"]),
        "top_PR_b_min": min(rw_u["top_slot_PR_b_mean"], rc_u["top_slot_PR_b_mean"]),
        "top_b1_max": max(rw_u["top_slot_b1_mean"], rc_u["top_slot_b1_mean"]),
        "top_slot_flattened_ok": bool(
            min(rw_u["top_slot_PR_t_mean"], rc_u["top_slot_PR_t_mean"]) >= TOP_PR_T_MIN
            and max(rw_u["top_slot_R1_mean"], rc_u["top_slot_R1_mean"]) <= TOP_R1_MAX
            and min(rw_u["top_slot_PR_b_mean"], rc_u["top_slot_PR_b_mean"]) >= TOP_PR_B_MIN
            and max(rw_u["top_slot_b1_mean"], rc_u["top_slot_b1_mean"]) <= TOP_B1_MAX
        ),
        "mod50_fail": int(rw_u["mod50_fail"] + rc_u["mod50_fail"]),
    }

    arms_out = {
        "Furnace_Qvar_123": arm1,
        "Bipolar_qJoint_T2442": arm2,
        "ConvexUmb_qJoint_T2442": arm3,
    }
    exact_eq = bool(mv_f == mv_b == mv_u)
    for k, a in arms_out.items():
        print(
            f"  [BakeOff {k:22s}] moves={a['total_moves_burn_plus_prod_per_start']//1000000:.1f}M "
            f"RT={a['warm']['RT']}/{a['cold']['RT']} (tot={a['RT_total']}) R1={a['warm']['R1_mean']:.4f}/{a['cold']['R1_mean']:.4f} "
            f"gap={a['R1_wc_gap']:.4f} drift={a['max_R1_half_drift']:.4f} topPRt={a['top_PR_t_min']:.3f} m50={a['mod50_fail']}",
            flush=True,
        )
    summary = {
        "equal_compute_scope": "locked_burn_plus_production_only",
        "exact_equal_compute_all_3_arms": exact_eq,
        "locked_moves_per_start": mv_f,
        "preproduction_calibration_moves_excluding_growth": {k: arms_out[k]["cal_moves_excl_growth"] for k in arms_out},
        "RT_total_Furnace_Qvar_123": arm1["RT_total"],
        "RT_total_Bipolar_qJoint_T2442": arm2["RT_total"],
        "RT_total_ConvexUmb_qJoint_T2442": arm3["RT_total"],
        "R1_wc_gap_Furnace_Qvar_123": arm1["R1_wc_gap"],
        "R1_wc_gap_Bipolar_qJoint_T2442": arm2["R1_wc_gap"],
        "R1_wc_gap_ConvexUmb_qJoint_T2442": arm3["R1_wc_gap"],
        "qjoint_arms_jointly_flatten_spatial_and_sandwich": bool(arm2["top_slot_flattened_ok"] and arm3["top_slot_flattened_ok"]),
        "mod50_fail": int(sum(arms_out[k]["mod50_fail"] for k in arms_out)),
    }
    return {"config": cfg, "arms": arms_out, "summary": summary}


# ---------------------------------------------------------------------------
# Part 3B: Living Attractor Verified-Flattening Joint Closure (F2P q_tilde_joint MUCA-DEO)
# ---------------------------------------------------------------------------
def run_part3b_living_f2p_qjoint_closure(
    lib: ctypes.CDLL, k0_liv: float, dl_liv: float, n_threads: int,
    ledger: m119.PhiloxStreamLedger, dev_mode: bool,
) -> Dict[str, Any]:
    """Part 3B: Anchored autonomously at the Living CliffordCLR attractor (k0_liv*, dl_liv*) from Part 3A,
    runs Flat-to-Pinned `q_tilde_joint` MUCA-DEO (K_FLAT=10, exact unbiased gamma_0=lam_0=0 at slot 0,
    T_strict(28+82) + T_strict(24+42)) from pure Warm & Cold starts, testing BOTH livingJointClosure123
    AND strengthened livingJointClosure124 (requiring verified spatial + sandwich top-slot flattening!)."""
    t0 = time.time()
    T = 38; N4 = 6500.0; M = 16; K_FLAT = 10
    eps0 = 0.14 / N4; eps_cal = 0.50 / N4
    q_lo, q_hi = 0.06, 2.20
    lam_pin_max = 40.0
    u_grid = np.linspace(0.0, 1.0, QT_NBINS + 1, dtype=np.float64)
    u_lo, u_hi = q_lo / QT_SCALE, q_hi / QT_SCALE
    mask_in = (u_grid >= u_lo) & (u_grid <= u_hi)
    i_lo = int(np.argmax(mask_in))
    i_hi = int(len(mask_in) - 1 - np.argmax(mask_in[::-1]))

    # Stage 1: K_4 center + damped KDE Berg-Neuhaus B_flat(q_tilde_joint)
    C = 8
    reps = (ctypes.c_void_p * C)()
    sds = [ledger.derive("p3b_wl", i) for i in range(C)]
    k4_init = 0.916 + 0.082 * (k0_liv - 2.20) + 0.06 * (dl_liv - 0.60)
    lib.cdt_vpt_parallel_grow_gen(
        reps, C, min(C, n_threads), T,
        (ctypes.c_double * C)(*([k0_liv] * C)), (ctypes.c_double * C)(*([dl_liv] * C)),
        (ctypes.c_double * C)(*([k4_init] * C)), (ctypes.c_double * C)(*([eps_cal] * C)), (ctypes.c_double * C)(*([N4] * C)),
        (ctypes.c_uint64 * C)(*sds), (ctypes.c_int * C)(*([0, 0, 0, 0, 1, 1, 1, 1])), TELE_V_124, 20 * T, 190000,
    )
    for i in range(C): lib.cdt_set_tele_b(reps[i], TELE_B_124)

    k4_c0 = k4_init
    for r in range(4 if dev_mode else 6):
        ec = eps_cal if r < (2 if dev_mode else 4) else eps0
        for i in range(C): lib.cdt_set_params(reps[i], k0_liv, k4_c0, dl_liv, ec, N4, 0, 0.0, 20 * T, 190000)
        lib.cdt_pool_step_independent(reps, C, min(C, n_threads), 60000 if dev_mode else 110000)
        o4, _ = _pool_stats_arrays(lib, reps, C)
        k4_c0 = float(np.clip(k4_c0 + np.clip(1.4 * ec * (float(np.mean(o4)) - N4), -0.025, 0.025), 0.30, 3.0))
    for i in range(C): lib.cdt_set_params(reps[i], k0_liv, k4_c0, dl_liv, eps0, N4, 0, 0.0, 20 * T, 190000)

    B_wall = 120.0 * np.maximum(u_lo - u_grid, 0.0) ** 2 + 120.0 * np.maximum(u_grid - u_hi, 0.0) ** 2
    B_free = np.zeros(QT_NBINS + 1, dtype=np.float64)
    n_wl = 8 if dev_mode else 26
    sub_snaps = 10 if dev_mode else 18
    sub_steps = 8000 if dev_mode else 15000
    sigma_u = 0.042
    for it in range(n_wl):
        B_tot = np.ascontiguousarray(B_free + B_wall)
        B_tot -= float(np.min(B_tot[mask_in]))
        Bp = B_tot.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
        for i in range(C): lib.cdt_set_qt_unified_124(reps[i], 0.0, 0.0, 0.0, 1.0, WB_JOINT, QT_SCALE, QT_NBINS, Bp)
        us = []
        for _ in range(sub_snaps):
            lib.cdt_pool_step_independent(reps, C, min(C, n_threads), sub_steps)
            for i in range(C): us.append(float(lib.cdt_get_qtilde(reps[i])) / QT_SCALE)
        u_arr = np.array(us, dtype=np.float64)
        diff = u_grid[:, None] - u_arr[None, :]
        kde = np.mean(np.exp(-0.5 * (diff / sigma_u) ** 2), axis=1) + 5e-4
        lr = 1.0 / (1.0 + 0.14 * it)
        log_kde = np.log(kde); log_kde -= float(np.mean(log_kde[mask_in]))
        B_free[mask_in] += lr * log_kde[mask_in]
        B_free[:i_lo] = B_free[i_lo]; B_free[i_hi + 1:] = B_free[i_hi]
        B_sm = B_free.copy()
        for j in range(1, QT_NBINS): B_sm[j] = 0.2 * B_free[j - 1] + 0.6 * B_free[j] + 0.2 * B_free[j + 1]
        B_free = B_sm
        span = float(np.max(B_free[mask_in]) - np.min(B_free[mask_in]))
        if span > 36.0:
            B_free[mask_in] *= (36.0 / span)
            B_free[:i_lo] = B_free[i_lo]; B_free[i_hi + 1:] = B_free[i_hi]
    B_lock = np.ascontiguousarray(B_free + B_wall, dtype=np.float64)
    B_lock -= float(np.min(B_lock[mask_in]))
    B_ptr = B_lock.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    for i in range(C): lib.cdt_destroy(reps[i])

    # Stage 2: Equi-rejection on slots 0..K_FLAT (gam 0->1) and K_FLAT..15 (gam=1, lam_pin 0->lam_pin_max) + K_4
    s_g = np.linspace(0.0, 1.0, K_FLAT + 1, dtype=np.float64)
    s_p = np.linspace(0.0, 1.0, M - K_FLAT, dtype=np.float64)
    def mk_sched(sg, sp):
        g = np.ones(M, dtype=np.float64); g[:K_FLAT + 1] = sg; g[0] = 0.0
        p_ = np.zeros(M, dtype=np.float64); p_[K_FLAT:] = lam_pin_max * (sp ** 1.5); p_[0] = 0.0
        return g, p_
    gam_arr, lam_arr = mk_sched(s_g, s_p)
    k0_arr = np.full(M, k0_liv); dl_arr = np.full(M, dl_liv); k4_arr = np.full(M, k4_c0)
    eps_arr = np.full(M, eps0); V_arr = np.full(M, N4); alp_arr = np.zeros(M); cen_arr = np.zeros(M)
    slot_tid = [i % min(8, n_threads) for i in range(M)]
    tid_c = (ctypes.c_int * M)(*slot_tid)

    reps2 = (ctypes.c_void_p * M)()
    sds2 = [ledger.derive("p3b_cal", i) for i in range(M)]
    lib.cdt_vpt_parallel_grow_gen(
        reps2, M, min(M, n_threads), T,
        (ctypes.c_double * M)(*k0_arr), (ctypes.c_double * M)(*dl_arr),
        (ctypes.c_double * M)(*k4_arr), (ctypes.c_double * M)(*eps_arr), (ctypes.c_double * M)(*V_arr),
        (ctypes.c_uint64 * M)(*sds2), (ctypes.c_int * M)(*([0, 1] * (M // 2))), TELE_V_124, 20 * T, 190000,
    )
    for k in range(M): lib.cdt_set_tele_b(reps2[k], TELE_B_124)
    sw_s2 = ledger.derive("p3b_csw", 0)
    sw_rng2 = (ctypes.c_uint64 * 2)(sw_s2, (sw_s2 ^ 0x9E3779B97F4A7C15) | 1)
    wid2 = (ctypes.c_int * M)(*range(M)); ws2 = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
    satt2 = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1))); sacc2 = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1)))
    par2 = ctypes.c_int(0)
    cal_st = (ctypes.c_int * M)(*([1000 if dev_mode else 1200] * M))
    for rnd in range(4 if dev_mode else 6):
        for j in range(M - 1): satt2[j] = 0; sacc2[j] = 0
        k0c = (ctypes.c_double * M)(*k0_arr); dlc = (ctypes.c_double * M)(*dl_arr)
        k4c = (ctypes.c_double * M)(*k4_arr); epc = (ctypes.c_double * M)(*eps_arr)
        Vc = (ctypes.c_double * M)(*V_arr); zc = (ctypes.c_double * M)(*alp_arr)
        lmc = (ctypes.c_double * M)(*lam_arr); gmc = (ctypes.c_double * M)(*gam_arr)
        n4_avg = np.zeros(M)
        for _ in range(2 if dev_mode else 3):
            lib.cdt_unified_qt_deo_run_block_124(
                reps2, k0c, dlc, k4c, epc, Vc, zc, zc, lmc, gmc,
                WB_JOINT, QT_SCALE, QT_NBINS, B_ptr, cal_st, tid_c, M, min(M, n_threads),
                45 if dev_mode else 80, 1, 1, ctypes.byref(par2), sw_rng2, wid2, ws2, None, None, satt2, sacc2,
            )
            o4, _ = _pool_stats_arrays(lib, reps2, M)
            n4_avg += o4
        n4_avg /= (2.0 if dev_mode else 3.0)
        accs_r = [float(sacc2[j]) / max(1, int(satt2[j])) for j in range(M - 1)]
        gain = 0.85 / (1.0 + 0.15 * rnd)
        k4_tgt = np.array([float(np.clip(k4_arr[k] + np.clip(gain * 2.0 * eps0 * (n4_avg[k] - N4), -0.015, 0.015), 0.30, 3.0)) for k in range(M)])
        x_all = np.linspace(0.0, 1.0, M)
        k4_poly = np.polyfit(x_all, k4_tgt, 2)
        if rnd <= (1 if dev_mode else 2):
            rejs_g = np.array([max(1.0 - accs_r[j], 0.02) for j in range(K_FLAT)], dtype=np.float64)
            cum_g = np.concatenate([[0.0], np.cumsum(rejs_g)])
            if float(cum_g[-1]) > 1e-6:
                st_g = np.interp(np.linspace(0.0, float(cum_g[-1]), K_FLAT + 1), cum_g, s_g)
                sg_n = 0.4 * s_g + 0.6 * st_g; sg_n[0] = 0.0; sg_n[-1] = 1.0
                for k in range(1, K_FLAT): sg_n[k] = float(np.clip(sg_n[k], sg_n[k - 1] + 0.02, 1.0 - (K_FLAT - k) * 0.02))
                s_g = sg_n
            npin = M - 1 - K_FLAT
            rejs_p = np.array([max(1.0 - accs_r[j], 0.02) for j in range(K_FLAT, M - 1)], dtype=np.float64)
            cum_p = np.concatenate([[0.0], np.cumsum(rejs_p)])
            if float(cum_p[-1]) > 1e-6:
                st_p = np.interp(np.linspace(0.0, float(cum_p[-1]), npin + 1), cum_p, s_p)
                sp_n = 0.4 * s_p + 0.6 * st_p; sp_n[0] = 0.0; sp_n[-1] = 1.0
                for k in range(1, npin): sp_n[k] = float(np.clip(sp_n[k], sp_n[k - 1] + 0.03, 1.0 - (npin - k) * 0.03))
                s_p = sp_n
            gam_arr, lam_arr = mk_sched(s_g, s_p)
        k4_arr = np.polyval(k4_poly, x_all)
    for k in range(M): lib.cdt_destroy(reps2[k])

    cal_liv = {
        "k0_arr": k0_arr, "dl_arr": dl_arr, "k4_arr": k4_arr, "eps_arr": eps_arr, "V_arr": V_arr,
        "alp_arr": alp_arr, "cen_arr": cen_arr, "lam_arr": lam_arr, "gam_arr": gam_arr,
        "B_tab": B_lock, "nbins": QT_NBINS, "wb": WB_JOINT, "tele_v": TELE_V_124, "tele_b": TELE_B_124,
        "slot_tid": slot_tid,
    }
    burn_blks = 4 if dev_mode else 14
    prod_blks = 8 if dev_mode else 28
    rpb = 70 if dev_mode else 140
    spr = 1200 if dev_mode else 2000
    w = run_locked_unified_qt_ensemble_124(lib, cal_liv, T, N4, burn_blks, prod_blks, rpb, [spr] * M, False, n_threads, ledger, "p3b_pr_w", store_raw_profs=True)
    c = run_locked_unified_qt_ensemble_124(lib, cal_liv, T, N4, burn_blks, prod_blks, rpb, [spr] * M, True, n_threads, ledger, "p3b_pr_c", store_raw_profs=True)
    del w["_rep119"]; del c["_rep119"]

    r1_gap = abs(w["R1_mean"] - c["R1_mean"])
    max_drift = max(w["R1_half_drift"], c["R1_half_drift"])
    rt_min = min(w["RT"], c["RT"])
    non_wrap = bool(w["T_blob"] < T and c["T_blob"] < T and max(w["loo_T_blob_max"], c["loo_T_blob_max"]) < T)
    top_pr_t_min = min(w["top_slot_PR_t_mean"], c["top_slot_PR_t_mean"])
    top_r1_max = max(w["top_slot_R1_mean"], c["top_slot_R1_mean"])
    top_pr_b_min = min(w["top_slot_PR_b_mean"], c["top_slot_PR_b_mean"])
    top_b1_max = max(w["top_slot_b1_mean"], c["top_slot_b1_mean"])
    top_flat_123 = bool(top_pr_t_min >= TOP_PR_T_MIN and top_r1_max <= TOP_R1_MAX)
    top_flat_124 = bool(top_flat_123 and top_pr_b_min >= TOP_PR_B_MIN and top_b1_max <= TOP_B1_MAX)
    spatial_closed_123 = bool(non_wrap and rt_min >= RT_MIN_QUAL and r1_gap <= CLOSURE_TOL_R1 and max_drift <= DRIFT_TOL_R1 and (w["mod50_fail"] + c["mod50_fail"]) == 0)
    verified_closed_124 = bool(spatial_closed_123 and top_flat_124)

    return {
        "anchor_kappa0": float(k0_liv), "anchor_delta": float(dl_liv),
        "N4": N4, "T": T, "M": M, "K_FLAT": K_FLAT, "lam_pin_max": lam_pin_max,
        "tele_v_permille": TELE_V_124, "tele_b_permille": TELE_B_124, "w_b": WB_JOINT,
        "gamma_schedule": [float(x) for x in gam_arr], "lam_pin_schedule": [float(x) for x in lam_arr],
        "K4_locked": [float(x) for x in k4_arr],
        "B_lock_span": float(np.max(B_free[mask_in]) - np.min(B_free[mask_in])),
        "warm": w, "cold": c,
        "R1_wc_gap": r1_gap, "max_R1_half_drift": max_drift, "rt_min": rt_min,
        "top_PR_t_min": top_pr_t_min, "top_R1_max": top_r1_max,
        "top_PR_b_min": top_pr_b_min, "top_b1_max": top_b1_max,
        "non_wrapping_ok": non_wrap,
        "top_slot_flattened_123": top_flat_123,
        "top_slot_flattened_124": top_flat_124,
        "spatial_closure_passed_123": spatial_closed_123,
        "verified_flattening_closure_passed_124": verified_closed_124,
        "mod50_fail": int(w["mod50_fail"] + c["mod50_fail"]),
        "elapsed_sec": float(time.time() - t0),
    }


def adjudicate(data: Dict[str, Any]) -> Dict[str, Any]:
    g0 = data["part_g0_mpmath"]
    st = data["part1_self_tests"]
    bo = data["part2_bakeoff"]["summary"]
    p3a = data["part3a_living_3arm"]["summary"]
    p3b = data["part3b_living_spatial_closure"]
    vols = data["part4_volumes"]

    n_nonwrap = 0; n_top123 = 0; n_top124 = 0; n_rt_ge2 = 0; n_closed = 0; n_drift_ok = 0
    n_qual123 = 0; n_qual124 = 0
    max_off_all = 0.0; min_acc_all = 1.0
    tot_m50 = int(
        st["ST1_mod50_fail"] + st["ST2A_mod50_fail"] + st["ST2B_mod50_fail"]
        + st["ST3_mod50_fail"] + st["ST4_mod50_fail"] + st["ST5_mod50_fail"]
        + bo["mod50_fail"] + p3a["mod50_fail"] + p3b["mod50_fail"]
    )
    tot_rt_all = 0
    for v in vols:
        max_off_all = max(max_off_all, v["warm"]["max_window_offset_sigma"], v["cold"]["max_window_offset_sigma"])
        min_acc_all = min(min_acc_all, v["warm"]["min_acc"], v["cold"]["min_acc"])
        tot_m50 += int(v["warm"]["mod50_fail"] + v["cold"]["mod50_fail"])
        tot_rt_all += int(v["warm"]["RT"] + v["cold"]["RT"])
        if v["non_wrapping_ok"]: n_nonwrap += 1
        if v["top_slot_flattened_123"]: n_top123 += 1
        if v["top_slot_flattened_124"]: n_top124 += 1
        if v["multi_rt_ok"]: n_rt_ge2 += 1
        if v["two_start_closed_ok"]: n_closed += 1
        if v["drift_settled_ok"]: n_drift_ok += 1
        if v["continuum_point_qualified_123"]: n_qual123 += 1
        if v["continuum_point_qualified_124"]: n_qual124 += 1

    # Strict P1.1 separation: non-wrapping vs all-volume descriptive vs strictly qualified!
    nw_vols = [v for v in vols if v["non_wrapping_ok"]]
    q123_vols = [v for v in vols if v["continuum_point_qualified_123"]]
    q124_vols = [v for v in vols if v["continuum_point_qualified_124"]]

    uv_nw = m123.fit_weighted_uv_with_se_decomp(nw_vols, "a_lPl_2d", "a_lPl_2d_se")
    uv_nw_deb = m123.fit_weighted_uv_with_se_decomp(nw_vols, "a_lPl_2d_debiased", "a_lPl_2d_debiased_se")
    uv_nw_B = m123.fit_weighted_uv_with_se_decomp(nw_vols, "a_lPl_2d_B", "a_lPl_2d_B_se")
    uv_desc = m123.fit_weighted_uv_with_se_decomp(vols, "a_lPl_2d", "a_lPl_2d_se")
    uv_desc_deb = m123.fit_weighted_uv_with_se_decomp(vols, "a_lPl_2d_debiased", "a_lPl_2d_debiased_se")
    uv_desc_B = m123.fit_weighted_uv_with_se_decomp(vols, "a_lPl_2d_B", "a_lPl_2d_B_se")
    uv_q123 = m123.fit_weighted_uv_with_se_decomp(q123_vols, "a_lPl_2d", "a_lPl_2d_se")
    uv_q124 = m123.fit_weighted_uv_with_se_decomp(q124_vols, "a_lPl_2d", "a_lPl_2d_se")
    uv_q124_deb = m123.fit_weighted_uv_with_se_decomp(q124_vols, "a_lPl_2d_debiased", "a_lPl_2d_debiased_se")
    uv_q124_B = m123.fit_weighted_uv_with_se_decomp(q124_vols, "a_lPl_2d_B", "a_lPl_2d_B_se")

    h2a_ok = bool(
        p3a["strict_1to1_parity"]
        and p3a["delta_K_SL_unc_minus_liv"] > 0.08
        and p3a["living_settled_separated_mod122_part3a"]
        and p3a["kappa0_living_wc_gap"] <= 0.08
        and p3a["max_living_tail_half_drift"] <= 0.06
        and p3a["max_frozen_null_drift"] < 1e-12
        and p3a["mod50_fail"] == 0
    )
    gates = {
        "G0_mpmath_55dps_mod124": bool(g0["passed"]),
        "G1_virgin_stream_disjoint": bool(data["seed_audit"]["unique_keys"] == data["seed_audit"]["total_allocs"]),
        "G2_pachner_tele2882_tele2442_swap9_fsm_amnesia_mod50": bool(st["passed"] and tot_m50 == 0),
        "H1_equal_compute_3way_qjoint_t2442_joint_flattening": bool(
            bo["exact_equal_compute_all_3_arms"]
            and bo["qjoint_arms_jointly_flatten_spatial_and_sandwich"]
            and bo["mod50_fail"] == 0
        ),
        "H2A_settled_living_clifford_clr_3arm_separation": h2a_ok,
        "H2B_living_joint_bare_spatial_closure_123": bool(h2a_ok and p3b["spatial_closure_passed_123"]),
        "H2C_living_verified_spatial_sandwich_closure_124": bool(h2a_ok and p3b["verified_flattening_closure_passed_124"]),
        "H3_jointly_flattened_nonwrapping_multi_rt_ladder": bool(
            n_nonwrap == len(vols)
            and n_top124 == len(vols)
            and max_off_all < 1.50
            and min_acc_all >= 0.25
            and n_rt_ge2 >= 3
        ),
        "H4_strict_mod124_qualified_uv_continuum_fit": bool(
            n_qual124 >= 3 and uv_q124["n_pts"] >= 3
        ),
    }
    return {
        "n_volumes": len(vols),
        "n_non_wrapping": n_nonwrap,
        "n_top_slot_flattened_123": n_top123,
        "n_top_slot_flattened_124": n_top124,
        "n_multi_rt_ge2": n_rt_ge2,
        "n_two_start_closed": n_closed,
        "n_drift_settled": n_drift_ok,
        "n_continuum_qualified_123": n_qual123,
        "n_continuum_qualified_124": n_qual124,
        "total_RT_all_volumes": tot_rt_all,
        "max_window_offset_sigma_all": max_off_all,
        "min_swap_acc_all": min_acc_all,
        "total_mod50_fail": tot_m50,
        "uv_fit_all_nonwrapping": uv_nw,
        "uv_fit_all_nonwrapping_debiased": uv_nw_deb,
        "uv_fit_all_nonwrapping_method_B": uv_nw_B,
        "uv_fit_all_volumes_descriptive": uv_desc,
        "uv_fit_all_volumes_descriptive_debiased": uv_desc_deb,
        "uv_fit_all_volumes_descriptive_method_B": uv_desc_B,
        "uv_fit_strictly_qualified_123": uv_q123,
        "uv_fit_strictly_qualified_124": uv_q124,
        "uv_fit_strictly_qualified_124_debiased": uv_q124_deb,
        "uv_fit_strictly_qualified_124_method_B": uv_q124_B,
        "gates": gates,
        "overall_pass": all(gates.values()),
    }


def generate_figure(data: Dict[str, Any], out_png: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    s = data["summary"]
    bo = data["part2_bakeoff"]
    p3a = data["part3a_living_3arm"]
    p3b = data["part3b_living_spatial_closure"]
    vols = data["part4_volumes"]

    fig, axes = plt.subplots(2, 3, figsize=(17.2, 9.9), dpi=160)
    fig.subplots_adjust(left=0.055, right=0.98, top=0.90, bottom=0.07, wspace=0.25, hspace=0.34)
    fig.suptitle(
        f"EXP-LP-124 (Rung 2.27): T_strict(24+42) Sandwich Teleport, Scale-Invariant q_tilde_joint & Living Verified Closure "
        f"[ns=0x{data['philox_namespace']:04X}, Liv124={s['gates']['H2C_living_verified_spatial_sandwich_closure_124']}, "
        f"Qual124={s['n_continuum_qualified_124']}/{s['n_volumes']}, RT_tot={s['total_RT_all_volumes']}]",
        fontsize=10.6, fontweight="bold", y=0.965,
    )

    # Panel A: Equal-Compute 3-Way Bake-Off on 5k
    ax = axes[0, 0]
    arm_names = ["Furnace_Qvar_123", "Bipolar_qJoint_T2442", "ConvexUmb_qJoint_T2442"]
    arm_lbls = ["Furnace Q_var\n(EXP-123)", "Bipolar B_TI(q_J)\n+ T(24+42)", "Convex Umb(q_J)\n+ T(24+42)"]
    rt_w = [bo["arms"][a]["warm"]["RT"] for a in arm_names]
    rt_c = [bo["arms"][a]["cold"]["RT"] for a in arm_names]
    xb = np.arange(len(arm_names)); wb = 0.34
    ax.bar(xb - wb / 2, rt_w, wb, color="#EA580C", label="Warm Start RT")
    ax.bar(xb + wb / 2, rt_c, wb, color="#2563EB", label="Cold Start RT")
    ymx = max(max(rt_w + rt_c), 1)
    ax.set_ylim(0, ymx * 1.48 + 1.8)
    for i, a in enumerate(arm_names):
        arm = bo["arms"][a]
        prb_str = f"PRb={arm['top_PR_b_min']:.2f}" if "top_PR_b_min" in arm else "no-B_t"
        ax.text(i, max(rt_w[i], rt_c[i]) + max(0.4, 0.06 * ymx),
                f"tot={arm['RT_total']}\nPRt={arm['top_PR_t_min']:.2f} {prb_str}\nd={arm['R1_wc_gap']:.3f}", ha="center", fontsize=7.1)
    ax.set_xticks(xb); ax.set_xticklabels(arm_lbls, fontsize=8.2)
    ax.set_ylabel("Full Round Trips (3-state FSM)")
    ax.set_title("A. Equal-Compute Bake-Off (Locked Burn+Prod)", fontsize=9.5, fontweight="bold")
    ax.legend(fontsize=7.3, loc="upper right"); ax.grid(axis="y", alpha=0.25)

    # Panel B: Part 3A Living CliffordCLR 3-Arm Bare-Coupling Settlement
    ax = axes[0, 1]
    for arm, col, lbl in [
        ("living_coupled", "#2563EB", "Living CliffordCLR (dK/dt!=0)"),
        ("uncoupled_c1", "#DC2626", "Uncoupled c=1 Null"),
        ("frozen_null", "#6B7280", "Frozen Static Null"),
    ]:
        for idx, rec in enumerate(p3a["arms"][arm]):
            tr = rec.get("k0_trace_sub", [])
            ls = "-" if "PhaseA" in rec["init_id"] else "--"
            ax.plot(np.arange(len(tr)), tr, color=col, ls=ls, lw=1.6, alpha=0.88, label=lbl if idx == 0 else None)
    p3s = p3a["summary"]
    ax.set_xlabel("Subsampled Living CLR Epoch"); ax.set_ylabel("Bare Coupling kappa_0(t)")
    ax.set_title(f"B. Living 3-Arm (k0*={p3s['kappa0_living_mean']:.3f}, gap={p3s['kappa0_living_wc_gap']:.4f})", fontsize=9.4, fontweight="bold")
    ax.legend(fontsize=7.2, loc="best"); ax.grid(alpha=0.25)

    # Panel C: Part 3B Living-Attractor F2P q_tilde_joint Verified Closure
    ax = axes[0, 2]
    tr_w = p3b["warm"]["R1_trace"]; tr_c = p3b["cold"]["R1_trace"]
    ax.plot(np.arange(len(tr_w)), tr_w, "-o", ms=3.0, lw=1.5, color="#EA580C", label=f"Warm R1={p3b['warm']['R1_mean']:.3f} (RT={p3b['warm']['RT']}, C1={p3b['warm']['C1_phase_coherence']:.2f})")
    ax.plot(np.arange(len(tr_c)), tr_c, "-s", ms=3.0, lw=1.5, color="#2563EB", label=f"Cold R1={p3b['cold']['R1_mean']:.3f} (RT={p3b['cold']['RT']}, C1={p3b['cold']['C1_phase_coherence']:.2f})")
    ax.axhline(p3b["warm"]["R1_mean"], color="#EA580C", ls="--", lw=1.0, alpha=0.6)
    ax.axhline(p3b["cold"]["R1_mean"], color="#2563EB", ls="--", lw=1.0, alpha=0.6)
    ax.set_xlabel("Production Block (slot 0, Exact Living Attractor)")
    ax.set_ylabel("Dipole Order Parameter R1")
    ax.set_ylim(0.0, 0.72)
    ax.set_title(
        f"C. Living F2P q_J Closure (d={p3b['R1_wc_gap']:.4f}, PRt/b={p3b['top_PR_t_min']:.2f}/{p3b['top_PR_b_min']:.2f})",
        fontsize=8.9, fontweight="bold",
    )
    ax.legend(fontsize=7.0, loc="upper right"); ax.grid(alpha=0.25)

    # Panel D: Part 4 Canonical 4-Volume Bipolar B_TI(q_tilde_joint) Closure & RT
    ax = axes[1, 0]
    xl = [f"{v['N4']/1000:.1f}k\n(T={v['T']})" for v in vols]
    x = np.arange(len(vols)); w = 0.36
    r1_w = [v["warm"]["R1_mean"] for v in vols]; r1_we = [v["warm"]["R1_se"] for v in vols]
    r1_c = [v["cold"]["R1_mean"] for v in vols]; r1_ce = [v["cold"]["R1_se"] for v in vols]
    ax.bar(x - w / 2, r1_w, w, yerr=r1_we, capsize=4, color="#EA580C", label="Warm Start R1")
    ax.bar(x + w / 2, r1_c, w, yerr=r1_ce, capsize=4, color="#2563EB", label="Cold Start R1")
    for i, v in enumerate(vols):
        ax.text(i, max(r1_w[i] + r1_we[i], r1_c[i] + r1_ce[i]) + 0.030,
                f"d={v['R1_wc_gap']:.3f}\nRT={v['warm']['RT']}/{v['cold']['RT']}\nPRt/b={v['top_PR_t_min']:.2f}/{v['top_PR_b_min']:.2f}", ha="center", fontsize=6.7)
    ax.set_xticks(x); ax.set_xticklabels(xl, fontsize=8.3)
    ax.set_ylabel("Global Dipole Order Parameter R1"); ax.set_ylim(0.0, 0.84)
    ax.set_title("D. 4-Vol Canonical Bipolar B_TI(q_J) + T(24+42)", fontsize=9.4, fontweight="bold")
    ax.legend(fontsize=7.3, loc="upper right"); ax.grid(axis="y", alpha=0.25)

    # Panel E: Pooled Slice Profiles (Solid = Non-Wrap, Dashed = Wrap)
    ax = axes[1, 1]
    cols_p = ["#2563EB", "#059669", "#D97706", "#7C3AED"]
    for i, v in enumerate(vols):
        T_v = v["T"]
        prof = np.array(v["pooled_profile_mean"], dtype=np.float64)
        ts_c = np.arange(T_v) - T_v / 2.0
        nw = bool(v["non_wrapping_ok"])
        ls = "-" if nw else "--"
        lbl_e = (
            f"{v['N4']/1000:.1f}k T={T_v} [non-wrap] W/C/P={v['warm']['T_blob']}/{v['cold']['T_blob']}/{v['T_blob_pooled']}"
            if nw else
            f"{v['N4']/1000:.1f}k T={T_v} [WRAP W={v['warm']['T_blob']},C={v['cold']['T_blob']}/{T_v}]"
        )
        ax.plot(ts_c / T_v, prof / max(float(np.max(prof)), 1.0), lw=1.8, ls=ls, color=cols_p[i % len(cols_p)], label=lbl_e)
    ax.set_xlabel("Centered Periodic Ring Coordinate (t - T/2) / T")
    ax.set_ylabel("Normalized Slice 3-Volume V3(t) / V3_max")
    ax.set_title("E. Pooled Slice Profiles (Solid=Non-Wrap, Dashed=Wrap)", fontsize=9.0, fontweight="bold")
    ax.legend(fontsize=6.7, loc="upper right"); ax.grid(alpha=0.25)

    # Panel F: UV Scaling a / l_Pl (N_4)
    ax = axes[1, 2]
    n4s = np.array([v["N4"] for v in vols], dtype=np.float64)
    als = np.array([v["a_lPl_2d"] for v in vols], dtype=np.float64)
    ases = np.array([v["a_lPl_2d_se"] for v in vols], dtype=np.float64)
    for i, v in enumerate(vols):
        if not math.isfinite(als[i]) or als[i] <= 0:
            continue
        if v["continuum_point_qualified_124"]:
            mk, col, lbl = "o", "#059669", "Mod124 Qualified"
        elif v["non_wrapping_ok"]:
            mk, col, lbl = "^", "#D97706", "Unqualified (non-wrap)"
        else:
            mk, col, lbl = "x", "#DC2626", "Unqualified (wrapping)"
        ax.errorbar([n4s[i]], [als[i]], yerr=[ases[i] if math.isfinite(ases[i]) else 0.0], fmt=mk, color=col, ms=7.5, capsize=4, label=lbl)
    uv_q = s["uv_fit_strictly_qualified_124"]
    uv_nw = s["uv_fit_all_nonwrapping"]
    uv_use = uv_q if (uv_q["beta"] is not None) else uv_nw
    if uv_use["beta"] is not None:
        use_ids = set(uv_use.get("ids", []))
        n4_fit = [v["N4"] for v in vols if v["id"] in use_ids] or list(n4s)
        xg = np.linspace(min(n4_fit) * 0.94, max(n4_fit) * 1.06, 60)
        yg = np.exp(uv_use["c0"] + uv_use["beta"] * np.log(xg))
        tag_u = "Qual124" if uv_q["beta"] is not None else f"NW{uv_use['n_pts']}(desc)"
        dom = uv_use.get("dominant_se_source") or "SE"
        ax.plot(xg, yg, "--", color="#111827", lw=1.4, label=f"{tag_u} beta={uv_use['beta']:+.3f}+/-{uv_use['beta_se']:.3f} ({dom})")
    handles, labels = ax.get_legend_handles_labels()
    by_lbl = dict(zip(labels, handles))
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel("4-Volume N_4 (log scale)"); ax.set_ylabel("a / l_Pl (Method A, log scale)")
    ax.set_title(f"F. UV Scaling a/l_Pl(N_4) (Qual124={s['n_continuum_qualified_124']}/{s['n_volumes']})", fontsize=9.5, fontweight="bold")
    if by_lbl:
        ax.legend(by_lbl.values(), by_lbl.keys(), fontsize=7.2, loc="best")
    ax.grid(True, which="both", alpha=0.25)

    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png, dpi=160)
    plt.close(fig)


def run_r2_remediation() -> None:
    """Preserves locked R1 receipt (`exp_lp124_results.json` + `.sha256` + `fig151`) byte-for-byte untouched
    and issues a clean companion R2 remediation receipt closing Astra R1 P1.1, P1.2, and P2.1-P2.3:
      - Verifies locked R1 SHA-256 (`f496aa9a...`) before reading;
      - Corrects disclosed Furnace_Qvar_123 pre-production calibration budget (51,072,000 -> 78,560,000, P1.1);
      - Runs upgraded G0 (with arbitrary-center zero-bias check + livingJointClosure124 witnesses, P2.2) and
        upgraded live C99 ST1-ST6 (including ST2B < 1e-12, ST5 profile-flattening wording, and live ST6
        multi-thread Bipolar executed-move parity across n_threads in {1, 4, 7, 8}, closing P1.2 & P2.3);
      - Writes `exp_lp124_r2_remediation_results.json` and `.sha256` from clean HEAD (`r2_git_dirty == False`)."""
    prov_start = _git_provenance_124()
    expected_sha = RESULTS_SHA.read_text(encoding="utf-8").strip().split()[0]
    actual_sha = hashlib.sha256(RESULTS_JSON.read_bytes()).hexdigest()
    if actual_sha != expected_sha:
        raise RuntimeError(f"Locked R1 SHA-256 mismatch: {actual_sha} != {expected_sha}")
    r1_data = json.loads(RESULTS_JSON.read_text(encoding="utf-8"))
    r2_data = json.loads(json.dumps(r1_data))

    # P1.1: Correct Furnace_Qvar_123 pre-production calibration move count (excluding growth) to exact 78,560,000
    exact_furn_cal = _furnace_cal_moves_123(16, 5000.0, True, False)
    r2_data["part2_bakeoff"]["arms"]["Furnace_Qvar_123"]["cal_moves_excl_growth"] = exact_furn_cal
    r2_data["part2_bakeoff"]["summary"]["preproduction_calibration_moves_excluding_growth"]["Furnace_Qvar_123"] = exact_furn_cal
    r2_data["summary"] = adjudicate(r2_data)

    # Upgraded G0 (P2.2) and upgraded ST1-ST6 (P1.2 + P2.3)
    g0_r2 = run_g0_mpmath_gate()
    ledger_r2 = m119.PhiloxStreamLedger(PHILOX_NAMESPACE_DEV)
    with tempfile.TemporaryDirectory() as td:
        lib, c_meta_r2 = compile_exp124_lib(td)
        st_r2 = run_engine_self_tests(lib, ledger_r2, dev_mode=False)

    prov_end = _git_provenance_124()
    r2_data["remediation_r2"] = {
        "status": "R2_COMPANION_REMEDIATION_OF_LOCKED_R1_RECEIPT",
        "no_new_confirmatory_simulation_run": True,
        "source_r1_receipt_relpath": str(RESULTS_JSON.relative_to(REPO_ROOT)),
        "source_r1_receipt_sha256": actual_sha,
        "fixes_applied": [
            "P1.1: Corrected Part 2 Furnace_Qvar_123 disclosed pre-production calibration count (excluding growth) from 51,072,000 to exact 78,560,000 via _furnace_cal_moves_123 matching m123.calibrate_qvar_ladder_123.",
            "P1.2: Replaced hardcoded 8-thread Bipolar slot_tid with load-balanced _bipolar_thread_map_124(M, n_threads) + C99 modulo clamp in cdt_unified_qt_deo_run_block_124, verified via live C99 ST6 executed-move parity across n_threads in {1, 4, 7, 8}.",
            "P2.1: Generalized Module 124 zero-bias slot-0 theorem to arbitrary center c and aligned Part 4A/4B docstrings and NodeMeta SCOPE strings 1:1 with projected conjuncts.",
            "P2.2: Added arbitrary-center zero-bias check and explicit livingJointClosure124 pass/fail witnesses to run_g0_mpmath_gate().",
            "P2.3: Tightened ST2B assertion to < 1e-12 (matching docstring) and aligned ST5 wording accurately as top-endpoint spatial+sandwich profile flattening with descriptive N0/N4 and Omax telemetry.",
        ],
        "r2_git_head_sha_start": prov_start["git_head_sha"],
        "r2_git_head_sha_end": prov_end["git_head_sha"],
        "r2_git_dirty": bool(prov_start["git_dirty"] or prov_end["git_dirty"]),
        "r2_script_sha256": prov_start["script_sha256"],
        "r2_lean_module_sha256": prov_start["lean_module_sha256"],
        "r2_c_source_sha256": c_meta_r2["c_source_sha256"],
        "r2_upgraded_g0_mpmath": g0_r2,
        "r2_upgraded_engine_self_tests_st1_to_st6": st_r2,
    }
    r2_data = m119._sanitize_json(r2_data)
    payload = json.dumps(r2_data, indent=2, allow_nan=False)
    if "/Users/" in payload:
        raise RuntimeError("Local workstation path leak detected in EXP-LP-124 R2 remediation JSON!")
    R2_RESULTS_JSON.write_text(payload + "\n", encoding="utf-8")
    digest = hashlib.sha256(R2_RESULTS_JSON.read_bytes()).hexdigest()
    R2_RESULTS_SHA.write_text(f"{digest}  {R2_RESULTS_JSON.name}\n", encoding="utf-8")
    print("=== EXP-LP-124 R2 COMPANION REMEDIATION ===", flush=True)
    print(f"  Verified locked R1 SHA-256: {actual_sha}", flush=True)
    print(f"  Furnace cal moves corrected: {exact_furn_cal:,}", flush=True)
    print(f"  Upgraded G0 passed={g0_r2['passed']} max_err={g0_r2['max_err']:.2e}", flush=True)
    print(f"  Upgraded ST1-ST6 passed={st_r2['passed']} ST2B={st_r2['ST2B_tele24_42_db_err']:.2e} ST6={st_r2['ST6_multithread_parity_passed']}", flush=True)
    print(f"  Wrote {R2_RESULTS_JSON.relative_to(REPO_ROOT)} (sha256={digest[:16]}...)", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser(description="EXP-LP-124: Sandwich Teleport T_strict(24+42), Scale-Invariant q_tilde_joint & Living Verified Closure")
    ap.add_argument("--mode", choices=["dev", "conf"], default="conf")
    ap.add_argument("--threads", type=int, default=8)
    ap.add_argument("--no-write-receipt", action="store_true")
    ap.add_argument("--remediate-r2", action="store_true", help="Issue clean R2 companion receipt from locked R1 receipt")
    args = ap.parse_args()
    if args.remediate_r2:
        run_r2_remediation()
        return

    t0 = time.time()
    prov_start = _git_provenance_124()
    dev_mode = args.mode == "dev"
    ns = PHILOX_NAMESPACE_DEV if dev_mode else PHILOX_NAMESPACE_CONF
    ledger = m119.PhiloxStreamLedger(ns)
    n_threads = max(1, min(args.threads, 8))

    g0 = run_g0_mpmath_gate()
    print(f"[G0 55-dps mpmath Mod 124] passed={g0['passed']} max_err={g0['max_err']:.2e}", flush=True)

    with tempfile.TemporaryDirectory() as td:
        lib, c_meta = compile_exp124_lib(td)
        st = run_engine_self_tests(lib, ledger, dev_mode)
        print(
            f"[Part 1 Engine ST1-ST5] passed={st['passed']} "
            f"Pach7={st['ST1_pachner7_qt_db_err']:.2e} T28_82={st['ST2A_tele28_82_db_err']:.2e} "
            f"T24_42={st['ST2B_tele24_42_db_err']:.2e}({100*st['ST2B_tele24_42_acc_rate']:.1f}%,m50={st['ST2B_mod50_fail']}) "
            f"Swap9={st['ST3_unified_9param_swap_db_err']:.2e} FSM={st['ST4_deo_ballistic_rate']:.2f} "
            f"Amn5k={st['ST5_amnesia_passed']}",
            flush=True,
        )

        bo_cfg = BAKEOFF_DEV if dev_mode else BAKEOFF_CONF
        print(f"\n[Part 2 Equal-Compute 3-Way Bake-Off on {bo_cfg['id']} (threads={n_threads})]...", flush=True)
        p2 = run_part2_equal_compute_bakeoff(lib, bo_cfg, n_threads, ledger, dev_mode)

        print(f"\n[Part 3A Settled Living CliffordCLR 3-Arm 1:1 Parity on 6.5k T=38 (threads={n_threads})]...", flush=True)
        p3a = m122.run_part3_settled_living_3arm(lib, n_threads, ledger, dev_mode)
        p3s = p3a["summary"]
        k0_liv = float(p3s["kappa0_living_mean"])
        dl_liv = float(np.mean([r["delta_tail_mean"] for r in p3a["arms"]["living_coupled"]]))
        print(
            f"  Living K_SL={p3s['K_SL_living_mean']:.4f} vs Unc={p3s['K_SL_uncoupled_mean']:.4f} "
            f"(dK={p3s['delta_K_SL_unc_minus_liv']:+.4f}, margin={p3s['K_SL_separation_margin']:+.4f}) | "
            f"k0*={k0_liv:.4f} (gap={p3s['kappa0_living_wc_gap']:.4f}, drift={p3s['max_living_tail_half_drift']:.4f}) "
            f"dl*={dl_liv:.4f} ({p3s['elapsed_sec']:.1f}s)",
            flush=True,
        )

        print(f"\n[Part 3B Living-Attractor F2P q_tilde_joint Closure at live (k0*={k0_liv:.4f}, dl*={dl_liv:.4f})]...", flush=True)
        p3b = run_part3b_living_f2p_qjoint_closure(lib, k0_liv, dl_liv, n_threads, ledger, dev_mode)
        print(
            f"  [Living F2P q_J] RT={p3b['warm']['RT']}/{p3b['cold']['RT']} "
            f"R1={p3b['warm']['R1_mean']:.4f}/{p3b['cold']['R1_mean']:.4f} gap={p3b['R1_wc_gap']:.4f} "
            f"drift={p3b['max_R1_half_drift']:.4f} C1={p3b['warm']['C1_phase_coherence']:.2f}/{p3b['cold']['C1_phase_coherence']:.2f} "
            f"TOP(PRt={p3b['top_PR_t_min']:.3f},R1={p3b['top_R1_max']:.3f},PRb={p3b['top_PR_b_min']:.3f},b1={p3b['top_b1_max']:.3f}) "
            f"PASS123={p3b['spatial_closure_passed_123']} PASS124={p3b['verified_flattening_closure_passed_124']} ({p3b['elapsed_sec']:.1f}s)",
            flush=True,
        )

        print("\n[Part 4 4-Volume Non-Wrapping Continuum UV Ladder (Bipolar B_TI(q_tilde_joint) + T_strict(24+42))]...", flush=True)
        ladder = DEV_VOLUME_LADDER if dev_mode else CONF_VOLUME_LADDER
        vols_out: List[Dict[str, Any]] = []
        for pt in ladder:
            tv = time.time()
            N4 = float(pt["N4"]); T = int(pt["T"]); M = int(pt["M"])
            steps_v = [int(pt["res_steps"])] * 3 + [int(pt["mid_steps"])] * 10 + [int(pt["res_steps"])] * 3
            cal = calibrate_bipolar_qjoint_124(
                lib, T, N4, M, KAPPA0_CANON, DELTA_CANON, float(pt["k4_init"]),
                float(pt["lam_max_ti"]), float(pt["alpha_tilt"]), float(pt["lam_floor"]),
                WB_JOINT, TELE_V_124, TELE_B_124, n_threads, ledger, f"p4_{pt['id']}", dev_mode,
            )
            br_min = min(cal["cal_acc_last"][2:13]) if len(cal["cal_acc_last"]) >= 13 else 0.0
            print(
                f"\n[Part 4 {pt['id']}] N4={int(N4)} T={T} (T/N4^0.25={T/N4**0.25:.2f}) B_span={cal['B_span']:.1f} "
                f"K4=[{cal['k4_arr'][0]:.4f}..{cal['k4_arr'][-1]:.4f}] cal_brMinAcc={br_min:.2f}",
                flush=True,
            )
            rw = run_locked_unified_qt_ensemble_124(
                lib, cal, T, N4, int(pt["burn_blks"]), int(pt["prod_blks"]),
                int(pt["rpb"]), steps_v, False, n_threads, ledger, f"p4_{pt['id']}_w", store_raw_profs=True,
            )
            print(
                f"  [WARM] R1={rw['R1_mean']:.4f} b1={rw['b1_mean']:.4f} drift={rw['R1_half_drift']:.4f} C1={rw['C1_phase_coherence']:.2f} "
                f"c3R2={rw['cos3_R2']:.3f} T_blob={rw['T_blob']}/{T} RT={rw['RT']}(q={rw['rt_quarters']}) "
                f"minA={rw['min_acc']:.2f} maxOff={rw['max_window_offset_sigma']:.2f}s "
                f"TOP(PRt={rw['top_slot_PR_t_mean']:.3f},PRb={rw['top_slot_PR_b_mean']:.3f}) ({rw['elapsed_sec']:.1f}s)",
                flush=True,
            )
            rc = run_locked_unified_qt_ensemble_124(
                lib, cal, T, N4, int(pt["burn_blks"]), int(pt["prod_blks"]),
                int(pt["rpb"]), steps_v, True, n_threads, ledger, f"p4_{pt['id']}_c", store_raw_profs=True,
            )
            print(
                f"  [COLD] R1={rc['R1_mean']:.4f} b1={rc['b1_mean']:.4f} drift={rc['R1_half_drift']:.4f} C1={rc['C1_phase_coherence']:.2f} "
                f"c3R2={rc['cos3_R2']:.3f} T_blob={rc['T_blob']}/{T} RT={rc['RT']}(q={rc['rt_quarters']}) "
                f"minA={rc['min_acc']:.2f} maxOff={rc['max_window_offset_sigma']:.2f}s "
                f"TOP(PRt={rc['top_slot_PR_t_mean']:.3f},PRb={rc['top_slot_PR_b_mean']:.3f}) ({rc['elapsed_sec']:.1f}s)",
                flush=True,
            )

            pooled = m119.pool_stationary_vpt_replicas([rw["_rep119"], rc["_rep119"]], pt["id"], pt["id"])
            del rw["_rep119"]; del rc["_rep119"]
            if "replica_raw_profs" in pooled: del pooled["replica_raw_profs"]

            vbar_p = np.array(pooled["mean_profile"], dtype=np.float64)
            c3_p = m078.fit_cos3_profile(vbar_p, N4)
            T_blob_p = len(m078.find_connected_blob(vbar_p, v3_thresh=V3_BLOB_THRESH))

            r1_gap = abs(rw["R1_mean"] - rc["R1_mean"])
            max_r1_drift = max(rw["R1_half_drift"], rc["R1_half_drift"])
            rt_min = min(rw["RT"], rc["RT"])
            top_pr_t_min = min(rw["top_slot_PR_t_mean"], rc["top_slot_PR_t_mean"])
            top_r1_max = max(rw["top_slot_R1_mean"], rc["top_slot_R1_mean"])
            top_pr_b_min = min(rw["top_slot_PR_b_mean"], rc["top_slot_PR_b_mean"])
            top_b1_max = max(rw["top_slot_b1_mean"], rc["top_slot_b1_mean"])
            loo_tb_min = min(rw["loo_T_blob_min"], rc["loo_T_blob_min"])
            loo_tb_max = max(rw["loo_T_blob_max"], rc["loo_T_blob_max"])

            non_wrap_ok = bool(rw["T_blob"] < T and rc["T_blob"] < T and T_blob_p < T and loo_tb_max < T)
            top_flat_123 = bool(top_pr_t_min >= TOP_PR_T_MIN and top_r1_max <= TOP_R1_MAX)
            top_flat_124 = bool(top_flat_123 and top_pr_b_min >= TOP_PR_B_MIN and top_b1_max <= TOP_B1_MAX)
            multi_rt_ok = bool(rt_min >= RT_MIN_QUAL)
            closed_ok = bool(r1_gap <= CLOSURE_TOL_R1)
            drift_ok = bool(max_r1_drift <= DRIFT_TOL_R1)
            qual_123 = bool(non_wrap_ok and top_flat_123 and multi_rt_ok and closed_ok and drift_ok)
            qual_124 = bool(qual_123 and top_flat_124)

            est_reg = dict(pooled.get("estimator_regime", {}))
            est_reg["true_max_window_offset_sigma"] = float(max(rw["max_window_offset_sigma"], rc["max_window_offset_sigma"]))
            print(
                f"  [POOL] a/lPl={pooled['a_lPl_2d']:.4f}+/-{pooled['a_lPl_2d_se']:.4f} "
                f"|W-C gap|={r1_gap:.4f} drift={max_r1_drift:.4f} rt_min={rt_min} "
                f"top124={top_flat_124} T_blob={T_blob_p}/{T} Qual123={qual_123} Qual124={qual_124}",
                flush=True,
            )

            vols_out.append({
                "id": pt["id"], "N4": N4, "T": T, "T_over_N4_q": float(T / (N4 ** 0.25)),
                "M": M, "slot_steps": steps_v,
                "gamma_schedule": [float(x) for x in cal["gam_arr"]],
                "K4_locked": [float(x) for x in cal["k4_arr"]],
                "B_span": float(cal["B_span"]),
                "warm": rw, "cold": rc,
                "R1_wc_gap": r1_gap, "max_R1_half_drift": max_r1_drift, "rt_min": rt_min,
                "top_PR_t_min": top_pr_t_min, "top_R1_max": top_r1_max,
                "top_PR_b_min": top_pr_b_min, "top_b1_max": top_b1_max,
                "T_blob_pooled": int(T_blob_p), "loo_T_blob_min": int(loo_tb_min), "loo_T_blob_max": int(loo_tb_max),
                "cos3_R2_pooled": float(c3_p["R2"]), "w_pooled": float(c3_p["w"]),
                "a_lPl_2d": float(pooled["a_lPl_2d"]), "a_lPl_2d_se": float(pooled["a_lPl_2d_se"]),
                "a_lPl_2d_debiased": float(pooled["a_lPl_2d_debiased"]),
                "a_lPl_2d_debiased_se": float(pooled["a_lPl_2d_debiased_se"]),
                "a_lPl_2d_B": float(pooled["minisuperspace"]["method_B"]["a_lPl_2d"]),
                "a_lPl_2d_B_se": float(
                    pooled["minisuperspace"]["method_B"]["a_lPl_2d_se"]
                    if (
                        pooled["minisuperspace"]["method_B"].get("a_lPl_2d_se") is not None
                        and math.isfinite(float(pooled["minisuperspace"]["method_B"]["a_lPl_2d_se"]))
                    )
                    else pooled["a_lPl_2d_se"]
                ),
                "estimator_regime": est_reg,
                "pooled_profile_mean": [float(x) for x in vbar_p],
                "non_wrapping_ok": non_wrap_ok,
                "top_slot_flattened_123": top_flat_123,
                "top_slot_flattened_124": top_flat_124,
                "multi_rt_ok": multi_rt_ok,
                "two_start_closed_ok": closed_ok,
                "drift_settled_ok": drift_ok,
                "continuum_point_qualified_123": qual_123,
                "continuum_point_qualified_124": qual_124,
                "elapsed_sec": float(time.time() - tv),
            })

    prov_end = _git_provenance_124()
    prov = {
        "git_head_sha_start": prov_start["git_head_sha"],
        "git_head_sha_end": prov_end["git_head_sha"],
        "git_head_sha": prov_end["git_head_sha"],
        "git_branch": prov_end["git_branch"],
        "git_dirty_start": prov_start["git_dirty"],
        "git_dirty_end": prov_end["git_dirty"],
        "git_dirty": bool(prov_start["git_dirty"] or prov_end["git_dirty"]),
        "script_relpath": prov_start["script_relpath"],
        "script_sha256": prov_start["script_sha256"],
        "lean_module_relpath": prov_start["lean_module_relpath"],
        "lean_module_sha256": prov_start["lean_module_sha256"],
    }
    seed_audit = {
        "namespace": f"0x{ns:04X}",
        "allocator_note": "Inherited PhiloxStreamLedger derives positive 31-bit SHA-256 stream keys (& 0x7FFFFFFF) passed into 64-bit C fields seeding xoroshiro128+.",
        "total_allocs": len(ledger.records),
        "unique_keys": len(ledger.used),
    }
    data: Dict[str, Any] = {
        "experiment": "EXP-LP-124",
        "title": "Exact Atomic Sandwich Teleport T_strict(24+42), Scale-Invariant Joint q_tilde_joint, Convex Umbrella Barrier Erasure & Living Verified Closure on 4D CDT",
        "mode": args.mode,
        "threads": n_threads,
        "philox_namespace": ns,
        "provenance": prov,
        "c_kernel": c_meta,
        "seed_audit": seed_audit,
        "part_g0_mpmath": g0,
        "part1_self_tests": st,
        "part2_bakeoff": p2,
        "part3a_living_3arm": p3a,
        "part3b_living_spatial_closure": p3b,
        "part4_volumes": vols_out,
        "elapsed_sec": float(time.time() - t0),
    }
    data["summary"] = adjudicate(data)
    data = m119._sanitize_json(data)
    s = data["summary"]
    print("\n=== EXP-LP-124 SUMMARY ===", flush=True)
    print(f"  Overall PASS: {s['overall_pass']} ({data['elapsed_sec']:.1f}s)", flush=True)
    for k, v in s["gates"].items():
        print(f"    {k}: {v}", flush=True)
    print(
        f"  Non-wrapping={s['n_non_wrapping']}/{s['n_volumes']} | TopFlat124={s['n_top_slot_flattened_124']}/{s['n_volumes']} | "
        f"Multi-RT(>=2)={s['n_multi_rt_ge2']}/{s['n_volumes']} | Closed={s['n_two_start_closed']}/{s['n_volumes']} | "
        f"DriftOK={s['n_drift_settled']}/{s['n_volumes']} | Qual123={s['n_continuum_qualified_123']}/{s['n_volumes']} | "
        f"Qual124={s['n_continuum_qualified_124']}/{s['n_volumes']} | Total RT={s['total_RT_all_volumes']}",
        flush=True,
    )
    print(f"  UV fit (all non-wrapping):      {s['uv_fit_all_nonwrapping']}", flush=True)
    print(f"  UV fit (strictly qualified124): {s['uv_fit_strictly_qualified_124']}", flush=True)

    if not args.no_write_receipt and not dev_mode:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        payload = json.dumps(data, indent=2, allow_nan=False)
        if "/Users/" in payload:
            raise RuntimeError("Local workstation path leak detected in EXP-LP-124 JSON!")
        RESULTS_JSON.write_text(payload + "\n", encoding="utf-8")
        digest = hashlib.sha256(RESULTS_JSON.read_bytes()).hexdigest()
        RESULTS_SHA.write_text(f"{digest}  {RESULTS_JSON.name}\n", encoding="utf-8")
        generate_figure(data, FIGURE_PNG)
        print(f"  Wrote {RESULTS_JSON.relative_to(REPO_ROOT)} (sha256={digest[:16]}...) and {FIGURE_PNG.relative_to(REPO_ROOT)}", flush=True)
    elif dev_mode and not args.no_write_receipt:
        tmp_fig = Path("/tmp/fig151_dev_preview.png")
        generate_figure(data, tmp_fig)
        print(f"  [dev] Verified figure rendering -> {tmp_fig}", flush=True)


if __name__ == "__main__":
    main()
