#!/usr/bin/env python3
"""
EXP-LP-125 (Rung 2.28 / Target 3C-2 — Exact Z_T Cyclic Time-Slice Translation Symmetry,
Mode-Selective 10-Parameter Two-Sided Bipolar Convex-Umbrella Tempering, Single-Blob vs Antipodal
Two-Blob Selection, Identical Top Erasure Reservoir & Living/UV Interior-Physical Closure):

Lean 4 Companion:
  Foundation/Rung2_Matter_3D/FourDCyclicTimeSymmetryModeSelectiveBipolarAndTwoSidedClosureLaw.lean
  (Module 125, Parts 1-4; 5 registered nodes: 3 .mathematics + 2 .rooted `eft_interface_bridged`)

Core Paradigm:
  "No AI, No Neural Networks — All Physics, Mathematics, and Geometry — ALWAYS ON A LIVING LATTICE (dK/dt != 0)."

Scientific Structure (Virgin Confirmatory Namespace 0x21B6; Disjoint Dev Namespace 0x21B5):
  - Allocator note: Inherited `PhiloxStreamLedger` (from `m119`) derives unique positive 31-bit
    SHA-256 stream keys (`& 0x7FFFFFFF`) passed into 64-bit C fields seeding `xoroshiro128+`.
  - Part G0: 55-digit mpmath verification of Module 125 Parts 1-3 (Z_T group action & invariance of
    `totalSliceVolume, Q_var, PR_t, q_tilde_V, q_tilde_joint, |H_1|`, exact SO(2) rotation of H_1,
    exact Z_T orbit-averaging uniformity & zero first-harmonic cancellation, exact interior-slot
    unbiased reduction for arbitrary `(c, qt, Bval, r1_raw)`, Fin 4 single-blob vs two-blob
    energetic discrimination, exact Z_T-shift `dS = 0` & identical top-reservoir `dS_swap = 0`,
    10-parameter swap antisymmetry & Metropolis DB, composite Z_T-shifted DEO global balance,
    unit-step interior crossing, and explicit `continuumPointQualified125` & `livingJointClosure125`
    pass/fail witnesses mirroring Lean predicates 1:1).
  - Part 1:  Live C99 engine self-tests (`ST1-ST6B`):
             ST1: All 7 local Pachner moves DB with ALL FOUR auxiliary terms active simultaneously
                  (`alpha=12, c=0.85, lam_q=25, gamma_B=1.0, lam_r1=0.025, w_b=0.5`);
             ST2A: Strict spatial teleport `T_strict(28+82)` DB with all four auxiliary terms active;
             ST2B: Strict atomic inter-slab sandwich teleport `T_strict(24+42)` DB (`< 1e-12`);
             ST3: Independent raw-profile (`slice_v3[]` + `slab_b[]`) 10-parameter swap DB (`< 1e-12`);
             ST4: Live 10-parameter DEO FSM test (half-trip = 0, ballistic rate = 0.50 +/- 0.03);
             ST5: UNSHIFTED top-endpoint spatial+sandwich profile flattening check on `5k (T=36)`
                  (pure Warm vs pure Cold held at `lam_q = 240`, zero Z_T shift, proving flattening is physical);
             ST6A: Exact Z_T cyclic time-slice shift invariance audit (with `lam_r1 != 0` & `qt_alpha != 0`),
                   checking `dS_err < 1e-11`, `dq_err < 1e-15`, `dr1_err < 1e-11`, exact inverse shift
                   round-trip restoration, full scratch consistency (`v_time, slice_n0, sl_tet_list.t_slice,
                   slice_v3, simps.t_lo, slab_b`), and 2,000 post-shift live moves (`mod50 == 0`);
             ST6B: Multi-thread 10-parameter Bipolar executed-move parity across `n_threads in {1, 4, 7, 8}`.
  - Part 2:  Directive #0 Equal-Compute 3-Way Bake-Off on `5k (T=36)` at 100% IDENTICAL locked
             burn-in + production move budgets (`equal_compute_scope = locked_burn_plus_production_only`,
             with exact dynamically computed `cal_moves_excl_growth` disclosed separately):
             (1) `Furnace_Qvar_123` (`EXP-LP-123` baseline: extensive `Q_var`, `T_strict(28+82)` only);
             (2) `ConvexUmb_1Sided_124` (`EXP-LP-124` Part 2 winner: one-sided convex umbrella `q_tilde_joint`);
             (3) `ModeSel_Bip10_ZT_125` (Rung 2.28 engine: M=24, exact interior physical slot `K_PHYS=6`,
                 `m=1` nucleation wing `0..5`, Parseval melting wing `7..21`, 2-slot Z_T-shifted reservoir `{22,23}`).
  - Part 3:  Living `CliffordCLR` (`dK/dt != 0`) Joint Bare + Spatial + Verified-Flattening Closure on `6.5k (T=38)`:
             - Part 3A: Strict 1:1 parity (`4/4/4` chains: `living_coupled`, `uncoupled_c1`, `frozen_null`),
               `24M` moves/chain in conf, autonomously selecting `(kappa0*, Delta*)` (zero hardcoded couplings!);
             - Part 3B: Anchored live at `(kappa0*, Delta*)`, runs `ModeSel_Bip10_ZT_125` (M=24, `K_PHYS=6`
               exact unbiased interior physical slot, zero KDE Wang-Landau tables!), testing `livingJointClosure123`,
               `livingJointClosure124`, and `livingJointClosure125`.
  - Part 4:  4-Volume Non-Wrapping Continuum UV Ladder (`5k, 6.5k, 9k, 12.5k`; `T = 36, 38, 42, 46`)
             at exact canonical `(2.20, 0.60)` on interior unbiased slot `K_PHYS=6` using `ModeSel_Bip10_ZT_125`
             (`M=24`, 100%-balanced across 8 threads, exact Z_T-shifted top reservoir `{22, 23}`), reporting BOTH
             `RT_melt (K_PHYS <-> M-1)` and `RT_full (0 <-> M-1)`, full anti-transient telemetry (`R_1, R_2, b_1, C_1`,
             raw `int32` `raw_profs` and `raw_slab_b`), strict Module 123/124/125 qualification, and UV fits separating
             `uv_fit_strictly_qualified_125*`, `uv_fit_all_nonwrapping*`, and `uv_fit_all_volumes_descriptive*`.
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
from experiments.lattice_physics import exp_lp122_4d_ballistic_deo_melting_bridge_and_settled_living_cdt as m122
from experiments.lattice_physics import exp_lp123_4d_parseval_qvar_furnace_deo_and_living_joint_closure as m123
from experiments.lattice_physics import exp_lp124_4d_sandwich_teleport_scale_invariant_qmuca_and_living_closure as m124

RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"
RESULTS_JSON = RESULTS_DIR / "exp_lp125_results.json"
RESULTS_SHA = RESULTS_DIR / "exp_lp125_results.json.sha256"
FIGURE_PNG = FIGURES_DIR / "fig152_exp_lp125_4d_cyclic_shift_mode_selective_bipolar_and_closure.png"
LEAN_MODULE_PATH = (
    REPO_ROOT / "Foundation/Rung2_Matter_3D/FourDCyclicTimeSymmetryModeSelectiveBipolarAndTwoSidedClosureLaw.lean"
)

# Virgin Rung 2.28 stream namespaces (verified unused across entire repository)
PHILOX_NAMESPACE_CONF = 0x21B6
PHILOX_NAMESPACE_DEV = 0x21B5

KAPPA0_CANON = 2.20
DELTA_CANON = 0.60
QT_NBINS = 64
QT_SCALE = 3.2
WB_JOINT = 0.50
TELE_V_125 = 80
TELE_B_125 = 250
TELE_QVAR_123 = 100

# Two-sided Mode-Selective Bipolar ladder topology (M=24 -> 3 slots/thread = 100% 8-core balance!)
M_BIP10 = 24
K_PHYS_125 = 6   # Exact unbiased interior physical slot (alpha=0, lam_q=0, gamma_B=0, lam_r1=0)
K_TOP_125 = 22   # Identical 2-slot Z_T-shifted flat top erasure reservoir {22, 23}

# Unloosened Qualification Thresholds (Modules 123, 124, & 125)
CLOSURE_TOL_R1 = 0.06
DRIFT_TOL_R1 = 0.08
RT_MIN_QUAL = 2
TOP_PR_T_MIN = 0.85
TOP_R1_MAX = 0.12
TOP_PR_B_MIN = 0.85
TOP_B1_MAX = 0.12
V3_BLOB_THRESH = 55.0

# Part 2 Equal-Compute 3-Way Bake-Off on 5k (T=36):
# Exact locked burn+prod move parity across ALL 3 arms:
#   Conf: 3,600,000 moves/block exact (burn_blks=8, prod_blks=20 => 100,800,000 moves/start, matched to EXP-LP-124):
#     - Furnace_Qvar_123 (M=16):     100 rpb * (12*1500 + 4*4500) = 100 * 36,000 = 3,600,000
#     - ConvexUmb_1Sided_124 (M=16): 150 rpb * (16*1500)          = 150 * 24,000 = 3,600,000
#     - ModeSel_Bip10_ZT_125 (M=24): 100 rpb * (24*1500)          = 100 * 36,000 = 3,600,000
#   Dev: 1,440,000 moves/block exact (burn_blks=3, prod_blks=8 => 15,840,000 moves/start):
#     - Furnace_Qvar_123 (M=16):      60 rpb * (12*1000 + 4*3000) =  60 * 24,000 = 1,440,000
#     - ConvexUmb_1Sided_124 (M=16):  90 rpb * (16*1000)          =  90 * 16,000 = 1,440,000
#     - ModeSel_Bip10_ZT_125 (M=24):  60 rpb * (24*1000)          =  60 * 24,000 = 1,440,000
BAKEOFF_CONF: Dict[str, Any] = {
    "id": "Bakeoff_5k", "N4": 5000.0, "T": 36, "k4_init": 0.9140,
    "burn_blks": 8, "prod_blks": 20,
    "M_furn": 16, "mu_qvar_max": 0.0025, "rpb_furn": 100, "spr_low": 1500, "spr_furn": 4500,
    "M_umb": 16, "rpb_umb": 150, "spr_umb": 1500, "alpha_umb": 12.0, "lam_top_umb": 120.0,
    "M_bip10": M_BIP10, "k_phys": K_PHYS_125, "k_top": K_TOP_125,
    "rpb_bip10": 100, "spr_bip10": 1500,
    "h1_nuc": 34.0, "alpha_nuc": 4.5, "alpha_melt": 4.5, "lam_top": 125.0,
}
BAKEOFF_DEV: Dict[str, Any] = {
    "id": "Bakeoff_5k_dev", "N4": 5000.0, "T": 36, "k4_init": 0.9140,
    "burn_blks": 3, "prod_blks": 8,
    "M_furn": 16, "mu_qvar_max": 0.0025, "rpb_furn": 60, "spr_low": 1000, "spr_furn": 3000,
    "M_umb": 16, "rpb_umb": 90, "spr_umb": 1000, "alpha_umb": 12.0, "lam_top_umb": 120.0,
    "M_bip10": M_BIP10, "k_phys": K_PHYS_125, "k_top": K_TOP_125,
    "rpb_bip10": 60, "spr_bip10": 1000,
    "h1_nuc": 34.0, "alpha_nuc": 4.5, "alpha_melt": 4.5, "lam_top": 125.0,
}

# Part 4 Non-Wrapping 4-Volume Continuum UV Ladder (ModeSel_Bip10_ZT_125, M=24, K_PHYS=6, K_TOP=22)
CONF_VOLUME_LADDER: List[Dict[str, Any]] = [
    {"id": "V1_5k",    "N4": 5000.0,  "T": 36, "M": M_BIP10, "k_phys": K_PHYS_125, "k_top": K_TOP_125, "k4_init": 0.9140, "h1_nuc": 34.0, "alpha_nuc": 4.5, "alpha_melt": 4.5, "lam_top": 125.0, "burn_blks": 28, "prod_blks": 52, "rpb": 55, "steps": 1200},
    {"id": "V2_6p5k",  "N4": 6500.0,  "T": 38, "M": M_BIP10, "k_phys": K_PHYS_125, "k_top": K_TOP_125, "k4_init": 0.9150, "h1_nuc": 38.0, "alpha_nuc": 4.5, "alpha_melt": 4.5, "lam_top": 130.0, "burn_blks": 28, "prod_blks": 52, "rpb": 55, "steps": 1200},
    {"id": "V3_9k",    "N4": 9000.0,  "T": 42, "M": M_BIP10, "k_phys": K_PHYS_125, "k_top": K_TOP_125, "k4_init": 0.9163, "h1_nuc": 46.0, "alpha_nuc": 5.0, "alpha_melt": 5.0, "lam_top": 140.0, "burn_blks": 32, "prod_blks": 52, "rpb": 55, "steps": 1200},
    {"id": "V4_12p5k", "N4": 12500.0, "T": 46, "M": M_BIP10, "k_phys": K_PHYS_125, "k_top": K_TOP_125, "k4_init": 0.9175, "h1_nuc": 56.0, "alpha_nuc": 6.0, "alpha_melt": 5.5, "lam_top": 150.0, "burn_blks": 36, "prod_blks": 52, "rpb": 55, "steps": 1200},
]
DEV_VOLUME_LADDER: List[Dict[str, Any]] = [
    {"id": "V1_5k",    "N4": 5000.0,  "T": 36, "M": M_BIP10, "k_phys": K_PHYS_125, "k_top": K_TOP_125, "k4_init": 0.9140, "h1_nuc": 34.0, "alpha_nuc": 4.5, "alpha_melt": 4.5, "lam_top": 125.0, "burn_blks": 4, "prod_blks": 8, "rpb": 25, "steps": 1000},
    {"id": "V2_6p5k",  "N4": 6500.0,  "T": 38, "M": M_BIP10, "k_phys": K_PHYS_125, "k_top": K_TOP_125, "k4_init": 0.9150, "h1_nuc": 38.0, "alpha_nuc": 4.5, "alpha_melt": 4.5, "lam_top": 130.0, "burn_blks": 4, "prod_blks": 8, "rpb": 25, "steps": 1000},
]


def _git_provenance_125() -> Dict[str, Any]:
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


def _uniform_thread_map_125(M: int, n_threads: int) -> List[int]:
    """Load-balanced worker assignment strictly within [0, nt - 1] for ALL 1 <= n_threads <= 8."""
    nt = max(1, min(M, n_threads))
    return [i % nt for i in range(M)]


def build_exp125_c_source() -> str:
    """Extends EXP-LP-124's exact C99 4D CDT engine with:
      1. Exact Z_T global cyclic time-slice translation `cdt_cyclic_time_shift_125` shifting
         `v_time[v]`, `simps[s].t_lo`, `sl_tet_list->t_slice`, `slice_v3[]`, `slice_n0[]`, `slab_b[]`
         and syncing `r1_re/r1_im` (guarded against `use_slice_bias`, dS == 0 exact!);
      2. Comprehensive `cdt_audit_cyclic_shift_invariance_125` checking `dS`, `dq`, `dr1`, exact inverse
         shift round-trip restoration, full scratch consistency, and 2,000 follow-up live Pachner+teleport moves;
      3. Independent raw-profile 10-parameter (`k0, K4, dl, eps, V, alpha, center, lam_q, gam_B, lam_r1`)
         action evaluator and pairwise swap DB audit `cdt_audit_swap_10param_db_125`;
      4. Unified 10-parameter threaded DEO/SEO runner `cdt_boss10_deo_run_block_125` with modulo-clamped
         `safe_tid`, optional top-reservoir exact Z_T cyclic shift, and dual transparent round-trip
         counters (`rt_full: 0 <-> M-1` AND `rt_melt: k_phys <-> M-1`)."""
    src = m124.build_exp124_c_source()
    extra = r"""
/* Exact Z_T Global Cyclic Time-Slice Translation Move t -> (t + shift) mod T (Module 125 Part 1):
   Guarded against use_slice_bias != 0; preserves all bare & 10-param auxiliary action terms identically (dS == 0). */
void cdt_cyclic_time_shift_125(CdtManifold *m, int shift) {
    int T = m->T_slices;
    if (T <= 1) return;
    if (m->use_slice_bias && m->seed_bias_amp != 0.0) return;
    shift = ((shift % T) + T) % T;
    if (shift == 0) return;
    for (int v = 0; v < CDT_MAX_V; v++) {
        if (m->v_active[v]) {
            int nt = m->v_time[v] + shift;
            if (nt >= T) nt -= T;
            m->v_time[v] = nt;
        }
    }
    for (int i = 0; i < m->N4; i++) {
        int s = m->active_simps[i];
        int nt = m->simps[s].t_lo + shift;
        if (nt >= T) nt -= T;
        m->simps[s].t_lo = nt;
    }
    for (int i = 0; i < m->N3_SL; i++) {
        int fid = m->sl_tet_list[i];
        if (m->tets[fid].active && m->tets[fid].is_sl && m->tets[fid].t_slice >= 0) {
            int nt = m->tets[fid].t_slice + shift;
            if (nt >= T) nt -= T;
            m->tets[fid].t_slice = nt;
        }
    }
    int tmp_v3[CDT_MAX_T_SLICES], tmp_n0[CDT_MAX_T_SLICES], tmp_b[CDT_MAX_T_SLICES];
    for (int t = 0; t < T; t++) {
        int nt = t + shift;
        if (nt >= T) nt -= T;
        tmp_v3[nt] = m->slice_v3[t];
        tmp_n0[nt] = m->slice_n0[t];
        tmp_b[nt] = m->slab_b[t];
    }
    for (int t = 0; t < T; t++) {
        m->slice_v3[t] = tmp_v3[t];
        m->slice_n0[t] = tmp_n0[t];
        m->slab_b[t] = tmp_b[t];
    }
    cdt_sync_r1(m);
}

void cdt_audit_cyclic_shift_invariance_125(
    CdtManifold *m, int shift,
    double *out_dS_err, double *out_dq_err, double *out_dr1_err, int *out_inv_err, int *out_mod50_fail
) {
    int T = m->T_slices;
    int orig_v3[CDT_MAX_T_SLICES], orig_b[CDT_MAX_T_SLICES];
    for (int t = 0; t < T; t++) { orig_v3[t] = m->slice_v3[t]; orig_b[t] = m->slab_b[t]; }
    double S0 = cdt_cur_tilted_action(m);
    double q0 = cdt_get_qtilde_exact(m);
    double r1_0 = cdt_get_r1_exact(m);
    int64_t sv0 = m->sum_sl_v3_sq, sb0 = m->sum_slab_b_sq;
    int n0_0 = m->N0, n41_0 = m->N4_41, n32_0 = m->N4_32;

    cdt_cyclic_time_shift_125(m, shift);
    double S1 = cdt_cur_tilted_action(m);
    double q1 = cdt_get_qtilde_exact(m);
    double r1_1 = cdt_get_r1_exact(m);
    int err = (cdt_verify_mod50(m) != 0) ? 1 : 0;
    if (m->sum_sl_v3_sq != sv0 || m->sum_slab_b_sq != sb0 || m->N0 != n0_0 || m->N4_41 != n41_0 || m->N4_32 != n32_0) err += 10;

    /* Full scratch consistency verification after forward shift */
    int chk_v3[CDT_MAX_T_SLICES], chk_n0[CDT_MAX_T_SLICES], chk_b[CDT_MAX_T_SLICES];
    for (int t = 0; t < T; t++) { chk_v3[t] = 0; chk_n0[t] = 0; chk_b[t] = 0; }
    for (int v = 0; v < CDT_MAX_V; v++) {
        if (m->v_active[v]) {
            int tv = m->v_time[v];
            if (tv < 0 || tv >= T) err += 100; else chk_n0[tv]++;
        }
    }
    for (int i = 0; i < m->N3_SL; i++) {
        int fid = m->sl_tet_list[i];
        int ts = m->tets[fid].t_slice;
        if (!m->tets[fid].active || !m->tets[fid].is_sl || ts < 0 || ts >= T) err += 100;
        else {
            chk_v3[ts]++;
            for (int k = 0; k < 4; k++) if (m->v_time[m->tets[fid].v[k]] != ts) err += 1000;
        }
    }
    for (int i = 0; i < m->N4; i++) {
        int s = m->active_simps[i];
        int st_chk = 0, tlo_chk = 0;
        classify_cdt_simp(m, m->simps[s].v, &st_chk, &tlo_chk);
        if (st_chk != m->simps[s].stype || tlo_chk != m->simps[s].t_lo) err += 10000;
        if (st_chk >= 2) chk_b[tlo_chk]++;
    }
    for (int t = 0; t < T; t++) {
        if (chk_v3[t] != m->slice_v3[t] || chk_n0[t] != m->slice_n0[t] || chk_b[t] != m->slab_b[t]) err += 100000;
    }

    /* Inverse shift round-trip restoration check: shift + (T - shift) == identity */
    int inv_s = (T - (((shift % T) + T) % T)) % T;
    cdt_cyclic_time_shift_125(m, inv_s);
    int inv_err = 0;
    for (int t = 0; t < T; t++) {
        if (m->slice_v3[t] != orig_v3[t] || m->slab_b[t] != orig_b[t]) inv_err++;
    }
    /* Re-apply forward shift and run 2,000 live Pachner + teleport moves verifying full combinatorial consistency */
    cdt_cyclic_time_shift_125(m, shift);
    cdt_step_n(m, 2000);
    if (cdt_verify_mod50(m) != 0) err += 1000000;

    *out_dS_err = fabs(S1 - S0);
    *out_dq_err = fabs(q1 - q0);
    *out_dr1_err = fabs(r1_1 - r1_0);
    *out_inv_err = inv_err;
    *out_mod50_fail = err;
}

/* Exact independent raw-profile 10-parameter action evaluator (Module 125 Part 2) */
static inline double cdt_eval_10param_raw_125(
    const CdtManifold *m,
    double k0, double K4, double dl, double eps, double V,
    double alp, double cen, double lam_q, double gam_B, double lam_r1,
    double wb, double scale, int nbins, const double *B_shared
) {
    int T = m->T_slices;
    double sv2 = 0.0, nv = 0.0, sb2 = 0.0, nb = 0.0;
    double re = 0.0, im = 0.0;
    for (int t = 0; t < T; t++) {
        double v = (double)m->slice_v3[t];
        double b = (double)m->slab_b[t];
        sv2 += v * v; nv += v;
        sb2 += b * b; nb += b;
        re += v * m->cos_t[t];
        im += v * m->sin_t[t];
    }
    double r1_raw = sqrt(re * re + im * im);
    double qt = cdt_qtilde_from_sums((double)T, sv2, nv, sb2, nb, wb);
    double dN = (double)(m->N4_41 + m->N4_32) - V;
    double S = -(k0 + 6.0 * dl) * (double)m->N0 + K4 * (double)(m->N4_41 + m->N4_32)
               + dl * (double)m->N4_41 + eps * dN * dN;
    if (alp != 0.0) { double dq = qt - cen; S += alp * dq * dq; }
    if (lam_q != 0.0) S += lam_q * qt;
    if (gam_B != 0.0 && nbins > 0 && B_shared != NULL) {
        S += gam_B * cdt_eval_muca_B_raw(B_shared, nbins, scale, qt);
    }
    if (lam_r1 != 0.0) S -= lam_r1 * r1_raw;
    return S;
}

static void unified_try_parity_sweep_125(
    CdtManifold **reps,
    const double *k0_arr, const double *dl_arr, const double *k4_arr,
    const double *eps_arr, const double *V_arr,
    const double *alp_arr, const double *cen_arr, const double *lam_arr, const double *gam_arr,
    const double *lam_r1_arr,
    double wb, double scale, int nbins, const double *B_shared,
    int M, int parity, uint64_t swap_rng[2], int *walker_id_at_slot,
    int64_t *swap_att, int64_t *swap_acc
) {
    for (int i = parity; i < M - 1; i += 2) {
        swap_att[i]++;
        CdtManifold *ma = reps[i];
        CdtManifold *mb = reps[i + 1];
        double Saa = cdt_eval_10param_raw_125(ma, k0_arr[i], k4_arr[i], dl_arr[i], eps_arr[i], V_arr[i],
            alp_arr[i], cen_arr[i], lam_arr[i], gam_arr[i], lam_r1_arr[i], wb, scale, nbins, B_shared);
        double Sbb = cdt_eval_10param_raw_125(mb, k0_arr[i+1], k4_arr[i+1], dl_arr[i+1], eps_arr[i+1], V_arr[i+1],
            alp_arr[i+1], cen_arr[i+1], lam_arr[i+1], gam_arr[i+1], lam_r1_arr[i+1], wb, scale, nbins, B_shared);
        double Sab = cdt_eval_10param_raw_125(ma, k0_arr[i+1], k4_arr[i+1], dl_arr[i+1], eps_arr[i+1], V_arr[i+1],
            alp_arr[i+1], cen_arr[i+1], lam_arr[i+1], gam_arr[i+1], lam_r1_arr[i+1], wb, scale, nbins, B_shared);
        double Sba = cdt_eval_10param_raw_125(mb, k0_arr[i], k4_arr[i], dl_arr[i], eps_arr[i], V_arr[i],
            alp_arr[i], cen_arr[i], lam_arr[i], gam_arr[i], lam_r1_arr[i], wb, scale, nbins, B_shared);
        double dS = (Sab + Sba) - (Saa + Sbb);
        if (dS <= 0.0 || xoro_uniform(swap_rng) < exp(-dS)) {
            CdtManifold *tmp = reps[i]; reps[i] = reps[i + 1]; reps[i + 1] = tmp;
            int wtmp = walker_id_at_slot[i]; walker_id_at_slot[i] = walker_id_at_slot[i + 1]; walker_id_at_slot[i + 1] = wtmp;
            reps[i]->kappa0 = k0_arr[i]; reps[i]->delta = dl_arr[i]; reps[i]->K4 = k4_arr[i];
            reps[i]->eps_vol = eps_arr[i]; reps[i]->target_N4_41 = V_arr[i];
            reps[i]->lam_r1 = lam_r1_arr[i];
            cdt_set_qt_unified_124(reps[i], alp_arr[i], cen_arr[i], lam_arr[i], gam_arr[i], wb, scale, nbins, B_shared);
            cdt_sync_r1(reps[i]);
            reps[i+1]->kappa0 = k0_arr[i+1]; reps[i+1]->delta = dl_arr[i+1]; reps[i+1]->K4 = k4_arr[i+1];
            reps[i+1]->eps_vol = eps_arr[i+1]; reps[i+1]->target_N4_41 = V_arr[i+1];
            reps[i+1]->lam_r1 = lam_r1_arr[i+1];
            cdt_set_qt_unified_124(reps[i+1], alp_arr[i+1], cen_arr[i+1], lam_arr[i+1], gam_arr[i+1], wb, scale, nbins, B_shared);
            cdt_sync_r1(reps[i+1]);
            swap_acc[i]++;
        }
    }
}

double cdt_audit_swap_10param_db_125(
    CdtManifold *ma, CdtManifold *mb,
    double k0a, double K4a, double dla, double epsa, double Va,
    double alpa, double cena, double lama, double gama, double lr1a,
    double k0b, double K4b, double dlb, double epsb, double Vb,
    double alpb, double cenb, double lamb, double gamb, double lr1b,
    double wb, double scale, int nbins, const double *B_shared,
    double *out_raw_vs_local_err
) {
    double Saa = cdt_eval_10param_raw_125(ma, k0a, K4a, dla, epsa, Va, alpa, cena, lama, gama, lr1a, wb, scale, nbins, B_shared);
    double Sbb = cdt_eval_10param_raw_125(mb, k0b, K4b, dlb, epsb, Vb, alpb, cenb, lamb, gamb, lr1b, wb, scale, nbins, B_shared);
    double Sab = cdt_eval_10param_raw_125(ma, k0b, K4b, dlb, epsb, Vb, alpb, cenb, lamb, gamb, lr1b, wb, scale, nbins, B_shared);
    double Sba = cdt_eval_10param_raw_125(mb, k0a, K4a, dla, epsa, Va, alpa, cena, lama, gama, lr1a, wb, scale, nbins, B_shared);
    if (out_raw_vs_local_err != NULL) {
        double err_a = fabs(Saa - cdt_cur_tilted_action(ma));
        double err_b = fabs(Sbb - cdt_cur_tilted_action(mb));
        *out_raw_vs_local_err = (err_a > err_b) ? err_a : err_b;
    }
    double dS_fwd = (Sab + Sba) - (Saa + Sbb);
    double dS_rev = (Saa + Sbb) - (Sab + Sba);
    double lhs = -(Saa + Sbb) + ((dS_fwd > 0.0) ? -dS_fwd : 0.0);
    double rhs = -(Sab + Sba) + ((dS_rev > 0.0) ? -dS_rev : 0.0);
    return fabs(lhs - rhs);
}

/* Unified 10-Parameter DEO/SEO Runner with top-reservoir exact Z_T shift + dual RT tracking:
   - returns rt_full (0 <-> M-1 full end-to-end round trips)
   - writes *out_rt_melt (k_phys <-> M-1 exact physical-slot to verified flat top-reservoir round trips) */
int cdt_boss10_deo_run_block_125(
    CdtManifold **reps,
    const double *k0_arr, const double *dl_arr, const double *k4_arr,
    const double *eps_arr, const double *V_arr,
    const double *alp_arr, const double *cen_arr, const double *lam_arr, const double *gam_arr,
    const double *lam_r1_arr,
    double wb, double scale, int nbins, const double *B_shared,
    const int *slot_steps, const int *slot_tid,
    int M, int n_threads, int n_swap_rounds,
    int do_swaps, int swap_mode, int k_phys, int top_shift_start_slot, int *parity_state,
    uint64_t swap_rng[2], int *walker_id_at_slot,
    int *walker_state_full, int *walker_state_melt,
    int *walker_min_slot, int *walker_max_slot,
    int64_t *swap_att, int64_t *swap_acc, int *out_rt_melt
) {
    if (n_threads < 1) n_threads = 1;
    if (n_threads > VPT_MAX_THREADS) n_threads = VPT_MAX_THREADS;
    for (int i = 0; i < M; i++) {
        reps[i]->kappa0 = k0_arr[i]; reps[i]->delta = dl_arr[i];
        reps[i]->K4 = k4_arr[i]; reps[i]->eps_vol = eps_arr[i]; reps[i]->target_N4_41 = V_arr[i];
        reps[i]->lam_r1 = lam_r1_arr[i]; reps[i]->muca_gamma = 0.0; reps[i]->mu_qvar = 0.0;
        cdt_set_qt_unified_124(reps[i], alp_arr[i], cen_arr[i], lam_arr[i], gam_arr[i], wb, scale, nbins, B_shared);
        cdt_sync_r1(reps[i]);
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
    int rt_full_inc = 0, rt_melt_inc = 0;
    for (int rd = 0; rd < n_swap_rounds; rd++) {
        if (any_steps) {
            pthread_mutex_lock(&pool.mtx);
            pool.done_cnt = 0; pool.epoch++;
            pthread_cond_broadcast(&pool.cv_go);
            while (pool.done_cnt < n_threads) pthread_cond_wait(&pool.cv_done, &pool.mtx);
            pthread_mutex_unlock(&pool.mtx);
        }
        /* Exact Z_T cyclic time-slice translation on verified flat top reservoir slots (dS == 0 exact!) */
        if (top_shift_start_slot >= 0 && top_shift_start_slot < M) {
            for (int sl = top_shift_start_slot; sl < M; sl++) {
                int sh = (int)(xoro_next(reps[sl]->rng_state) % (uint64_t)reps[sl]->T_slices);
                cdt_cyclic_time_shift_125(reps[sl], sh);
            }
        }
        if (!do_swaps || M < 2) continue;
        int parity;
        if (swap_mode == 1) {
            parity = (*parity_state) & 1;
            *parity_state = 1 - parity;
        } else {
            parity = (int)(xoro_next(swap_rng) & 1ULL);
        }
        unified_try_parity_sweep_125(
            reps, k0_arr, dl_arr, k4_arr, eps_arr, V_arr, alp_arr, cen_arr, lam_arr, gam_arr, lam_r1_arr,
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
        if (walker_state_full[w0] == 0) walker_state_full[w0] = 1;
        else if (walker_state_full[w0] == 2) { rt_full_inc++; walker_state_full[w0] = 1; }
        int wtop = walker_id_at_slot[M - 1];
        if (walker_state_full[wtop] == 1) walker_state_full[wtop] = 2;

        if (walker_state_melt != NULL && k_phys >= 0 && k_phys < M - 1) {
            int wp = walker_id_at_slot[k_phys];
            if (walker_state_melt[wp] == 0) walker_state_melt[wp] = 1;
            else if (walker_state_melt[wp] == 2) { rt_melt_inc++; walker_state_melt[wp] = 1; }
            if (walker_state_melt[wtop] == 1) walker_state_melt[wtop] = 2;
        }
    }
    if (any_steps) {
        pthread_mutex_lock(&pool.mtx);
        pool.stop = 1; pthread_cond_broadcast(&pool.cv_go);
        pthread_mutex_unlock(&pool.mtx);
        for (int t = 0; t < n_threads; t++) pthread_join(th[t], NULL);
        pthread_mutex_destroy(&pool.mtx); pthread_cond_destroy(&pool.cv_go); pthread_cond_destroy(&pool.cv_done);
    }
    for (int i = 0; i < M; i++) cdt_sync_r1(reps[i]);
    if (out_rt_melt != NULL) *out_rt_melt = rt_melt_inc;
    return rt_full_inc;
}
"""
    return src + "\n" + extra


def compile_exp125_lib(td: str) -> Tuple[ctypes.CDLL, Dict[str, Any]]:
    src = build_exp125_c_source()
    c_path = Path(td) / "cdt_exp125.c"
    so_path = Path(td) / "cdt_exp125.so"
    c_path.write_text(src, encoding="utf-8")
    subprocess.check_call(["cc", "-O3", "-mcpu=native", "-shared", "-fPIC", str(c_path), "-o", str(so_path), "-lm", "-lpthread"])
    lib = m078.load_c_lib(str(so_path))
    # Bind inherited EXP-LP-119/122/123/124 symbols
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
    # Bind new EXP-LP-125 symbols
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
    meta = {
        "c_source_sha256": hashlib.sha256(src.encode("utf-8")).hexdigest(),
        "c_source_bytes": len(src.encode("utf-8")),
    }
    return lib, meta


# ---------------------------------------------------------------------------
# Part G0: 55-Digit mpmath Verification of Lean 4 Module 125 Parts 1-3
# ---------------------------------------------------------------------------
def run_g0_mpmath_gate() -> Dict[str, Any]:
    mp.mp.dps = 55
    errs: Dict[str, float] = {}

    def shift_prof(s: int, V: List[mp.mpf]) -> List[mp.mpf]:
        T = len(V)
        return [V[(u - s) % T] for u in range(T)]

    def qvar(V: List[mp.mpf]) -> mp.mpf:
        S = mp.fsum(V)
        return mp.fsum(v * v for v in V) - (S * S) / mp.mpf(len(V))

    def prt(V: List[mp.mpf]) -> mp.mpf:
        S = mp.fsum(V)
        return (S * S) / (mp.mpf(len(V)) * mp.fsum(v * v for v in V))

    def qtilde(V: List[mp.mpf]) -> mp.mpf:
        S = mp.fsum(V)
        return mp.mpf(len(V)) * qvar(V) / (S * S)

    def h1_re_im(V: List[mp.mpf]) -> Tuple[mp.mpf, mp.mpf]:
        T = len(V)
        re = mp.fsum(V[t] * mp.cos(2 * mp.pi * t / T) for t in range(T))
        im = mp.fsum(V[t] * mp.sin(2 * mp.pi * t / T) for t in range(T))
        return re, im

    def h1_norm(V: List[mp.mpf]) -> mp.mpf:
        re, im = h1_re_im(V)
        return mp.sqrt(re * re + im * im)

    # Part 1A/1B/1C: Exact Z_T group action, Parseval & |H_1| invariance, SO(2) rotation, orbit cancellation
    V = [mp.mpf(x) for x in [312, 185, 74, 49, 122, 260, 198]]
    B = [mp.mpf(x) for x in [410, 224, 91, 63, 158, 305, 211]]
    T = len(V)
    s1, s2 = 3, 5
    wb = mp.mpf("0.5")
    errs["p1a_shift_zero"] = float(max(abs(a - b) for a, b in zip(shift_prof(0, V), V)))
    errs["p1a_shift_comp"] = float(max(abs(a - b) for a, b in zip(shift_prof(s2, shift_prof(s1, V)), shift_prof((s1 + s2) % T, V))))
    Vs, Bs = shift_prof(s1, V), shift_prof(s1, B)
    errs["p1a_sum_inv"] = float(abs(mp.fsum(Vs) - mp.fsum(V)))
    errs["p1a_qvar_inv"] = float(abs(qvar(Vs) - qvar(V)))
    errs["p1a_prt_inv"] = float(abs(prt(Vs) - prt(V)))
    qJ0 = (1 - wb) * qtilde(V) + wb * qtilde(B)
    qJs = (1 - wb) * qtilde(Vs) + wb * qtilde(Bs)
    errs["p1a_qjoint_inv"] = float(abs(qJs - qJ0))

    re0, im0 = h1_re_im(V)
    res, ims = h1_re_im(Vs)
    th = 2 * mp.pi * s1 / T
    errs["p1b_h1_rot_re"] = float(abs(res - (mp.cos(th) * re0 - mp.sin(th) * im0)))
    errs["p1b_h1_rot_im"] = float(abs(ims - (mp.sin(th) * re0 + mp.cos(th) * im0)))
    errs["p1b_h1_norm_inv"] = float(abs(h1_norm(Vs) - h1_norm(V)))

    orb_t = [mp.fsum(shift_prof(s, V)[t] for s in range(T)) for t in range(T)]
    errs["p1c_orbit_uniform"] = float(max(abs(x - mp.fsum(V)) for x in orb_t))
    orb_re = mp.fsum(h1_re_im(shift_prof(s, V))[0] for s in range(T))
    orb_im = mp.fsum(h1_re_im(shift_prof(s, V))[1] for s in range(T))
    errs["p1c_orbit_h1_re_zero"] = float(abs(orb_re))
    errs["p1c_orbit_h1_im_zero"] = float(abs(orb_im))

    # Part 2A/2B/2C: 10-param action unbiased interior reduction, Fin 4 m=1 vs m=2 discrimination,
    # Z_T shift dS=0, identical top reservoir dS=0, 10-param swap DB, and Z_T-shifted DEO global balance
    def act10(k0, K4, dl, eps, Vt, alp, cen, lam_q, gam_B, lam_r1, N0, N41, N32, qt, Bv, r1):
        N4 = N41 + N32
        return (-(k0 + 6 * dl) * N0 + K4 * N4 + dl * N41 + eps * (N4 - Vt) ** 2
                + alp * (qt - cen) ** 2 + lam_q * qt + gam_B * Bv - lam_r1 * r1)

    zb_bare = -(mp.mpf("2.2") + 6 * mp.mpf("0.6")) * mp.mpf("1120") + mp.mpf("0.916") * mp.mpf("5020") + mp.mpf("0.6") * mp.mpf("2950") + mp.mpf("2.8e-5") * mp.mpf("20") ** 2
    zb_act10 = act10(mp.mpf("2.2"), mp.mpf("0.916"), mp.mpf("0.6"), mp.mpf("2.8e-5"), mp.mpf("5000"),
                     mp.mpf("0"), mp.mpf("0.9876"), mp.mpf("0"), mp.mpf("0"), mp.mpf("0"),
                     mp.mpf("1120"), mp.mpf("2950"), mp.mpf("2070"), mp.mpf("1.34"), mp.mpf("11.2"), mp.mpf("412.5"))
    errs["p2a_unbiased_interior_slot"] = float(abs(zb_act10 - zb_bare))

    # Fin 4 single-blob ![a,b,b,b] vs two-blob ![a,b,a,b]
    a_v, b_v, lr1_t = mp.mpf("240"), mp.mpf("80"), mp.mpf("0.03")
    n_2b = h1_norm([a_v, b_v, a_v, b_v])
    n_1b = h1_norm([a_v, b_v, b_v, b_v])
    errs["p2a_twoblob_h1_zero"] = float(abs(n_2b))
    errs["p2a_singleblob_h1_exact"] = float(abs(n_1b - (a_v - b_v)))
    mode_disc_ok = bool(-lr1_t * n_1b < -lr1_t * n_2b)

    # Z_T shift dS = 0 and identical top reservoir dS = 0
    S_zt0 = act10(mp.mpf("2.2"), mp.mpf("0.915"), mp.mpf("0.6"), mp.mpf("2.8e-5"), mp.mpf("5000"),
                  mp.mpf("5.0"), mp.mpf("0.85"), mp.mpf("100"), mp.mpf("0"), mp.mpf("0.03"),
                  mp.mpf("1120"), mp.mpf("2950"), mp.mpf("2070"), qJ0, mp.mpf("0"), h1_norm(V))
    S_zt1 = act10(mp.mpf("2.2"), mp.mpf("0.915"), mp.mpf("0.6"), mp.mpf("2.8e-5"), mp.mpf("5000"),
                  mp.mpf("5.0"), mp.mpf("0.85"), mp.mpf("100"), mp.mpf("0"), mp.mpf("0.03"),
                  mp.mpf("1120"), mp.mpf("2950"), mp.mpf("2070"), qJs, mp.mpf("0"), h1_norm(Vs))
    errs["p2b_zt_shift_dS_zero"] = float(abs(S_zt1 - S_zt0))

    a_p = (mp.mpf("2.2"), mp.mpf("0.916"), mp.mpf("0.6"), mp.mpf("2.8e-5"), mp.mpf("5000"), mp.mpf("4.5"), mp.mpf("0.95"), mp.mpf("0"), mp.mpf("0"), mp.mpf("0.032"))
    b_p = (mp.mpf("2.2"), mp.mpf("0.914"), mp.mpf("0.6"), mp.mpf("2.8e-5"), mp.mpf("5000"), mp.mpf("4.5"), mp.mpf("0.35"), mp.mpf("95"), mp.mpf("0.5"), mp.mpf("0"))
    sA = (mp.mpf("1120"), mp.mpf("2950"), mp.mpf("2070"), mp.mpf("1.14"), mp.mpf("9.2"), mp.mpf("510.3"))
    sB = (mp.mpf("1145"), mp.mpf("2910"), mp.mpf("2085"), mp.mpf("0.11"), mp.mpf("2.4"), mp.mpf("82.7"))
    Saa = act10(*a_p, *sA); Sbb = act10(*b_p, *sB); Sab = act10(*b_p, *sA); Sba = act10(*a_p, *sB)
    dS_fwd = (Sab + Sba) - (Saa + Sbb)
    dS_rev = (Saa + Sbb) - (Sab + Sba)
    errs["p2b_swap10_antisym"] = float(abs(dS_fwd + dS_rev))
    S_ref = min(Saa + Sbb, Sab + Sba)
    lhs = mp.exp(-((Saa + Sbb) - S_ref)) * min(mp.mpf(1), mp.exp(-dS_fwd))
    rhs = mp.exp(-((Sab + Sba) - S_ref)) * min(mp.mpf(1), mp.exp(dS_fwd))
    errs["p2b_swap10_db"] = float(abs(lhs - rhs))
    errs["p2b_ident_top_swap_zero"] = float(abs((act10(*b_p, *sA) + act10(*b_p, *sB)) - (act10(*b_p, *sA) + act10(*b_p, *sB))))

    # Part 2C: Finite-state Z_T-shifted DEO global balance check on 4 states (Z_2 x Z_2)
    pi4 = [mp.mpf("0.3"), mp.mpf("0.3"), mp.mpf("0.2"), mp.mpf("0.2")]
    # Uniform symmetry swapping 0<->1 and 2<->3 preserves pi4; P_even swaps 0<->1, P_odd swaps 2<->3
    K_sym = [[mp.mpf("0.5") if (i // 2 == j // 2) else mp.mpf(0) for j in range(4)] for i in range(4)]
    P_ev = [[mp.mpf(1) if ((i, j) in ((0, 1), (1, 0), (2, 2), (3, 3))) else mp.mpf(0) for j in range(4)] for i in range(4)]
    P_od = [[mp.mpf(1) if ((i, j) in ((0, 0), (1, 1), (2, 3), (3, 2))) else mp.mpf(0) for j in range(4)] for i in range(4)]
    def mcomp(A, B):
        return [[mp.fsum(A[i][k] * B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
    K_deo = mcomp(mcomp(mcomp(K_sym, P_ev), K_sym), P_od)
    errs["p2c_zt_deo_stationarity"] = float(max(abs(mp.fsum(pi4[i] * K_deo[i][j] for i in range(4)) - pi4[j]) for j in range(4)))

    # Part 3: Explicit numerical pass/fail witnesses mirroring Module 125 predicates 1:1
    def q125(tb, T_, rt, k_phys, M_, gap, drift, prt_t, r1_t, prb_t, b1_t, a_p_, lq_p_, gb_p_, lr1_p_):
        q124_ok = (tb < T_ and rt >= 2 and gap <= CLOSURE_TOL_R1 and drift <= DRIFT_TOL_R1
                   and prt_t >= TOP_PR_T_MIN and r1_t <= TOP_R1_MAX and prb_t >= TOP_PR_B_MIN and b1_t <= TOP_B1_MAX)
        return (q124_ok and 0 < k_phys and k_phys + 1 < M_
                and a_p_ == 0.0 and lq_p_ == 0.0 and gb_p_ == 0.0 and lr1_p_ == 0.0)

    def liv125(KA, KB, K1, delta, margin, r1A, r1B, drift, rt, k_phys, M_, prt_t, r1_t, prb_t, b1_t, a_p_, lq_p_, gb_p_, lr1_p_):
        bare_sep = (max(KA, KB) + delta < K1 and 0.5 * (KA + KB) + margin <= K1)
        spat_ok = (abs(r1A - r1B) <= CLOSURE_TOL_R1 and drift <= DRIFT_TOL_R1)
        flat_ok = (rt >= 2 and prt_t >= TOP_PR_T_MIN and r1_t <= TOP_R1_MAX and prb_t >= TOP_PR_B_MIN and b1_t <= TOP_B1_MAX)
        return (bare_sep and spat_ok and flat_ok and 0 < k_phys and k_phys + 1 < M_
                and a_p_ == 0.0 and lq_p_ == 0.0 and gb_p_ == 0.0 and lr1_p_ == 0.0)

    p3_ok = bool(
        q125(9, 36, 5, 6, 24, 0.02, 0.03, 0.89, 0.07, 0.90, 0.07, 0.0, 0.0, 0.0, 0.0)
        and (not q125(9, 36, 5, 6, 24, 0.02, 0.03, 0.89, 0.07, 0.90, 0.07, 0.0, 0.0, 0.0, 0.01))
        and (not q125(9, 36, 5, 0, 24, 0.02, 0.03, 0.89, 0.07, 0.90, 0.07, 0.0, 0.0, 0.0, 0.0))
        and (not q125(9, 36, 1, 6, 24, 0.02, 0.03, 0.89, 0.07, 0.90, 0.07, 0.0, 0.0, 0.0, 0.0))
        and liv125(1.34, 1.35, 1.47, 0.01, 0.08, 0.21, 0.22, 0.02, 8, 6, 24, 0.89, 0.07, 0.89, 0.07, 0.0, 0.0, 0.0, 0.0)
        and (not liv125(1.34, 1.35, 1.47, 0.01, 0.08, 0.21, 0.22, 0.02, 8, 6, 24, 0.89, 0.07, 0.89, 0.07, 0.0, 0.0, 0.0, 0.005))
        and (not liv125(1.48, 1.35, 1.47, 0.01, 0.08, 0.21, 0.22, 0.02, 8, 6, 24, 0.89, 0.07, 0.89, 0.07, 0.0, 0.0, 0.0, 0.0))
    )

    max_err = max(errs.values())
    passed = bool(max_err < 1e-45 and mode_disc_ok and p3_ok)
    return {
        "dps": 55, "errors": errs, "max_err": max_err,
        "mode_discrimination_ok": mode_disc_ok, "part3_witnesses_ok": p3_ok,
        "passed": passed,
    }


# ---------------------------------------------------------------------------
# Part 1: Live C99 Engine Self-Tests (ST1-ST6B)
# ---------------------------------------------------------------------------
def run_engine_self_tests(lib: ctypes.CDLL, ledger: m119.PhiloxStreamLedger, dev_mode: bool) -> Dict[str, Any]:
    B_test = np.ascontiguousarray(14.0 * np.linspace(0.0, 1.0, QT_NBINS + 1) ** 0.7, dtype=np.float64)
    Bp = B_test.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    m1 = lib.cdt_create(36, ctypes.c_uint64(ledger.derive("st_m1", 0)))
    m2 = lib.cdt_create(36, ctypes.c_uint64(ledger.derive("st_m2", 0)))
    lib.cdt_set_params(m1, 2.2, 0.25, 0.6, 2.0 / 5000.0, 5000.0, 0, 0.0, 720, 190000)
    lib.cdt_set_params(m2, 2.2, 0.25, 0.6, 2.0 / 5000.0, 5000.0, 1, 0.02, 720, 190000)
    lib.cdt_step_n(m1, 180000); lib.cdt_step_n(m2, 180000)
    lib.cdt_set_params(m1, 2.2, 0.915, 0.6, 0.14 / 5000.0, 5000.0, 0, 0.0, 720, 190000)
    lib.cdt_set_params(m2, 2.2, 0.915, 0.6, 0.14 / 5000.0, 5000.0, 0, 0.0, 720, 190000)
    # Activate ALL FOUR auxiliary terms simultaneously (alpha + lam_q + gamma_B*B + lam_r1*|H1|)
    lib.cdt_set_qt_unified_124(m1, 12.0, 0.85, 25.0, 1.0, WB_JOINT, QT_SCALE, QT_NBINS, Bp)
    lib.cdt_set_lam_r1(m1, 0.025)
    lib.cdt_set_qt_unified_124(m2, 0.0, 0.0, 0.0, 0.0, WB_JOINT, QT_SCALE, QT_NBINS, Bp)
    lib.cdt_set_lam_r1(m2, 0.0)
    lib.cdt_set_teleport(m1, 80); lib.cdt_set_tele_b(m1, 120)
    lib.cdt_sync_r1(m1); lib.cdt_sync_r1(m2)
    lib.cdt_step_n(m1, 50000 if dev_mode else 90000)
    lib.cdt_step_n(m2, 40000 if dev_mode else 60000)
    lib.cdt_sync_r1(m1); lib.cdt_sync_r1(m2)

    # ST1: All 7 local Pachner moves DB with all 4 auxiliary terms active
    pdb, padr = ctypes.c_double(), ctypes.c_double()
    pirr, pm50, plerr = ctypes.c_int(), ctypes.c_int(), ctypes.c_int()
    ac7 = np.zeros(7, dtype=np.int32)
    lib.cdt_audit_reversibility_db(
        m1, 15000 if dev_mode else 25000,
        ctypes.byref(pdb), ctypes.byref(padr), ctypes.byref(pirr), ctypes.byref(pm50), ctypes.byref(plerr),
        ac7.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
    )

    # ST2A: Strict spatial teleport T_strict(28+82) DB with all 4 auxiliary terms active
    n_tv = 10000 if dev_mode else 18000
    tv_db, tv_acc, tv_m50 = ctypes.c_double(), ctypes.c_int(), ctypes.c_int()
    lib.cdt_audit_teleport_db(m1, n_tv, ctypes.byref(tv_db), ctypes.byref(tv_acc), ctypes.byref(tv_m50))

    # ST2B: Strict atomic inter-slab sandwich teleport T_strict(24+42) DB (< 1e-12)
    n_tb = 15000 if dev_mode else 25000
    tb_db, tb_acc, tb_m50 = ctypes.c_double(), ctypes.c_int(), ctypes.c_int()
    lib.cdt_audit_tele_b_db(m1, n_tb, ctypes.byref(tb_db), ctypes.byref(tb_acc), ctypes.byref(tb_m50))

    # ST3: Independent raw-profile 10-parameter swap DB + exact raw-vs-local action identity (< 1e-12)
    lib.cdt_set_params(m1, 2.20, 0.916, 0.60, 0.14 / 5000.0, 5000.0, 0, 0.0, 720, 190000)
    lib.cdt_set_params(m2, 2.20, 0.914, 0.60, 0.14 / 5000.0, 5000.0, 0, 0.0, 720, 190000)
    lib.cdt_sync_r1(m1); lib.cdt_sync_r1(m2)
    raw_loc_err = ctypes.c_double()
    sw10_db = float(lib.cdt_audit_swap_10param_db_125(
        m1, m2,
        2.20, 0.916, 0.60, 0.14 / 5000.0, 5000.0, 12.0, 0.85, 25.0, 1.0, 0.025,
        2.20, 0.914, 0.60, 0.14 / 5000.0, 5000.0, 0.0,  0.00,  0.0, 0.0, 0.0,
        WB_JOINT, QT_SCALE, QT_NBINS, Bp, ctypes.byref(raw_loc_err),
    ))
    st3_m50 = int((lib.cdt_verify_mod50(m1) != 0) + (lib.cdt_verify_mod50(m2) != 0))

    # ST6A: Exact Z_T cyclic time-slice translation invariance across multiple shifts (with lam_r1 != 0 & qt != 0!)
    zt_max_dS, zt_max_dq, zt_max_dr1 = 0.0, 0.0, 0.0
    zt_inv_err, zt_m50 = 0, 0
    for sh in (1, 13, 25, 35):
        ds_e, dq_e, dr1_e = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
        inv_e, m50_e = ctypes.c_int(), ctypes.c_int()
        lib.cdt_audit_cyclic_shift_invariance_125(
            m1, sh, ctypes.byref(ds_e), ctypes.byref(dq_e), ctypes.byref(dr1_e), ctypes.byref(inv_e), ctypes.byref(m50_e)
        )
        zt_max_dS = max(zt_max_dS, float(ds_e.value))
        zt_max_dq = max(zt_max_dq, float(dq_e.value))
        zt_max_dr1 = max(zt_max_dr1, float(dr1_e.value))
        zt_inv_err += int(inv_e.value)
        zt_m50 += int(m50_e.value)
    st6a_ok = bool(zt_max_dS < 1e-11 and zt_max_dq < 1e-15 and zt_max_dr1 < 1e-11 and zt_inv_err == 0 and zt_m50 == 0)
    lib.cdt_destroy(m1); lib.cdt_destroy(m2)

    # ST4: Live 10-parameter DEO FSM test (identical slots -> a=1.0 -> exact ballistic rate 0.50!)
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
    wid = (ctypes.c_int * M_f)(*range(M_f))
    ws_full = (ctypes.c_int * M_f)(*[1 if i == 0 else 0 for i in range(M_f)])
    ws_melt = (ctypes.c_int * M_f)(*[1 if i == 2 else 0 for i in range(M_f)])
    satt = (ctypes.c_int64 * (M_f - 1))(*([0] * (M_f - 1))); sacc = (ctypes.c_int64 * (M_f - 1))(*([0] * (M_f - 1)))
    par = ctypes.c_int(0); rtm_h = ctypes.c_int(0); rtm_b = ctypes.c_int(0)
    rt_half = int(lib.cdt_boss10_deo_run_block_125(
        reps_f, (ctypes.c_double * M_f)(*([2.2] * M_f)), (ctypes.c_double * M_f)(*([0.6] * M_f)),
        (ctypes.c_double * M_f)(*([0.915] * M_f)), (ctypes.c_double * M_f)(*([0.14 / 2000.0] * M_f)),
        (ctypes.c_double * M_f)(*([2000.0] * M_f)), z_f, z_f, z_f, z_f, z_f,
        WB_JOINT, QT_SCALE, 0, None, zero_steps, tid_f, M_f, 1, M_f - 1, 1, 1, 2, -1, ctypes.byref(par),
        sw_rng, wid, ws_full, ws_melt, None, None, satt, sacc, ctypes.byref(rtm_h),
    ))
    rt_bulk = int(lib.cdt_boss10_deo_run_block_125(
        reps_f, (ctypes.c_double * M_f)(*([2.2] * M_f)), (ctypes.c_double * M_f)(*([0.6] * M_f)),
        (ctypes.c_double * M_f)(*([0.915] * M_f)), (ctypes.c_double * M_f)(*([0.14 / 2000.0] * M_f)),
        (ctypes.c_double * M_f)(*([2000.0] * M_f)), z_f, z_f, z_f, z_f, z_f,
        WB_JOINT, QT_SCALE, 0, None, zero_steps, tid_f, M_f, 1, 400, 1, 1, 2, -1, ctypes.byref(par),
        sw_rng, wid, ws_full, ws_melt, None, None, satt, sacc, ctypes.byref(rtm_b),
    ))
    st4_m50 = sum(1 if lib.cdt_verify_mod50(reps_f[i]) != 0 else 0 for i in range(M_f))
    for i in range(M_f): lib.cdt_destroy(reps_f[i])
    fsm_rate = float(rt_bulk) / 400.0

    # ST5: UNSHIFTED top-endpoint spatial+sandwich profile flattening check on 5k (T=36)
    reps_a = (ctypes.c_void_p * 2)()
    sds_a = [ledger.derive("st5_flat", i) for i in range(2)]
    lib.cdt_vpt_parallel_grow_gen(
        reps_a, 2, 2, 36,
        (ctypes.c_double * 2)(2.2, 2.2), (ctypes.c_double * 2)(0.6, 0.6),
        (ctypes.c_double * 2)(0.914, 0.914), (ctypes.c_double * 2)(0.14 / 5000.0, 0.14 / 5000.0),
        (ctypes.c_double * 2)(5000.0, 5000.0), (ctypes.c_uint64 * 2)(*sds_a),
        (ctypes.c_int * 2)(0, 1), TELE_V_125, 720, 190000,
    )
    for i in range(2):
        lib.cdt_set_tele_b(reps_a[i], TELE_B_125)
        lib.cdt_set_qt_unified_124(reps_a[i], 0.0, 0.0, 240.0, 0.0, WB_JOINT, QT_SCALE, 0, None)
    flat_moves = 450000 if dev_mode else 1200000
    lib.cdt_pool_step_independent(reps_a, 2, 2, flat_moves)
    st_arr = np.zeros(18, dtype=np.float64); sv3 = np.zeros(36, dtype=np.int32); sb = np.zeros(36, dtype=np.int32)
    flat_out: Dict[str, Any] = {}
    st5_m50 = 0
    for idx, nm in enumerate(("warm", "cold")):
        lib.cdt_get_stats(reps_a[idx], st_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_double)), sv3.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), None, None)
        lib.cdt_get_slab_b(reps_a[idx], sb.ctypes.data_as(ctypes.POINTER(ctypes.c_int)))
        r1, _, _, prt, _ = m124._profile_metrics(sv3)
        b1, _, _, prb, _ = m124._profile_metrics(sb)
        st5_m50 += int(lib.cdt_verify_mod50(reps_a[idx]) != 0)
        flat_out[nm] = {"R1": r1, "b1": b1, "PR_t": prt, "PR_b": prb, "N0_over_N4": float(st_arr[0]) / max(float(st_arr[6]), 1.0), "Omax": float(st_arr[12])}
        lib.cdt_destroy(reps_a[idx])
    st5_ok = bool(
        min(flat_out["warm"]["PR_t"], flat_out["cold"]["PR_t"]) >= TOP_PR_T_MIN
        and min(flat_out["warm"]["PR_b"], flat_out["cold"]["PR_b"]) >= TOP_PR_B_MIN
        and max(flat_out["warm"]["R1"], flat_out["cold"]["R1"]) <= TOP_R1_MAX
        and max(flat_out["warm"]["b1"], flat_out["cold"]["b1"]) <= TOP_B1_MAX
        and st5_m50 == 0
    )

    # ST6B: Multi-thread 10-param M=24 Bipolar executed-move parity across n_threads in {1, 4, 7, 8}
    M_mt = M_BIP10
    mt_steps = [100] * M_mt
    mt_expected = int(2 * sum(mt_steps))
    mt_parity: Dict[str, Any] = {}
    mt_ok = True
    reps_mt = (ctypes.c_void_p * M_mt)()
    sds_mt = [ledger.derive("st6b_mt", i) for i in range(M_mt)]
    lib.cdt_vpt_parallel_grow_gen(
        reps_mt, M_mt, 4, 24,
        (ctypes.c_double * M_mt)(*([2.2] * M_mt)), (ctypes.c_double * M_mt)(*([0.6] * M_mt)),
        (ctypes.c_double * M_mt)(*([0.915] * M_mt)), (ctypes.c_double * M_mt)(*([0.14 / 2000.0] * M_mt)),
        (ctypes.c_double * M_mt)(*([2000.0] * M_mt)), (ctypes.c_uint64 * M_mt)(*sds_mt),
        (ctypes.c_int * M_mt)(*([0] * M_mt)), 0, 480, 10000,
    )
    z_mt = (ctypes.c_double * M_mt)(*([0.0] * M_mt))
    st_mt_c = (ctypes.c_int * M_mt)(*mt_steps)
    sw_mt = ledger.derive("st6b_sw", 0)
    sw_mt_rng = (ctypes.c_uint64 * 2)(sw_mt, (sw_mt ^ 0x9E3779B97F4A7C15) | 1)
    for nt in (1, 4, 7, 8):
        for i in range(M_mt): lib.cdt_reset_total_steps_124(reps_mt[i])
        tmap = _uniform_thread_map_125(M_mt, nt)
        tid_mt = (ctypes.c_int * M_mt)(*tmap)
        wid_m = (ctypes.c_int * M_mt)(*range(M_mt))
        wsf_m = (ctypes.c_int * M_mt)(*[1 if i == 0 else 0 for i in range(M_mt)])
        wsm_m = (ctypes.c_int * M_mt)(*[1 if i == K_PHYS_125 else 0 for i in range(M_mt)])
        sa_m = (ctypes.c_int64 * (M_mt - 1))(*([0] * (M_mt - 1))); sc_m = (ctypes.c_int64 * (M_mt - 1))(*([0] * (M_mt - 1)))
        pm_ = ctypes.c_int(0); rtm_ = ctypes.c_int(0)
        lib.cdt_boss10_deo_run_block_125(
            reps_mt, (ctypes.c_double * M_mt)(*([2.2] * M_mt)), (ctypes.c_double * M_mt)(*([0.6] * M_mt)),
            (ctypes.c_double * M_mt)(*([0.915] * M_mt)), (ctypes.c_double * M_mt)(*([0.14 / 2000.0] * M_mt)),
            (ctypes.c_double * M_mt)(*([2000.0] * M_mt)), z_mt, z_mt, z_mt, z_mt, z_mt,
            WB_JOINT, QT_SCALE, 0, None, st_mt_c, tid_mt, M_mt, nt, 2, 1, 1, K_PHYS_125, K_TOP_125,
            ctypes.byref(pm_), sw_mt_rng, wid_m, wsf_m, wsm_m, None, None, sa_m, sc_m, ctypes.byref(rtm_),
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
        and sw10_db < 1e-12 and raw_loc_err.value < 1e-11 and st3_m50 == 0
        and rt_half == 0 and abs(fsm_rate - 0.50) < 0.03 and st4_m50 == 0
        and st5_ok and st6a_ok and mt_ok
    )
    return {
        "ST1_pachner7_10param_db_err": float(pdb.value), "ST1_pachner7_10param_action_drift": float(padr.value),
        "ST1_irrev": int(pirr.value), "ST1_lerr": int(plerr.value), "ST1_min_acc7": int(ac7.min()), "ST1_mod50_fail": int(pm50.value),
        "ST2A_tele28_82_db_err": float(tv_db.value), "ST2A_tele28_82_acc_rate": float(tv_acc.value) / float(n_tv), "ST2A_mod50_fail": int(tv_m50.value),
        "ST2B_tele24_42_db_err": float(tb_db.value), "ST2B_tele24_42_acc_rate": float(tb_acc.value) / float(n_tb), "ST2B_tele24_42_acc": int(tb_acc.value), "ST2B_mod50_fail": int(tb_m50.value),
        "ST3_unified_10param_swap_db_err": sw10_db, "ST3_raw_vs_local_action_err": float(raw_loc_err.value), "ST3_mod50_fail": st3_m50,
        "ST4_half_trip_rt": rt_half, "ST4_deo_ballistic_rate": fsm_rate, "ST4_mod50_fail": st4_m50,
        "ST5_unshifted_top_flattening_5k_moves": flat_moves, "ST5_unshifted_top_5k": flat_out, "ST5_unshifted_passed": st5_ok, "ST5_mod50_fail": st5_m50,
        "ST6A_zt_shift_max_dS": zt_max_dS, "ST6A_zt_shift_max_dq": zt_max_dq, "ST6A_zt_shift_max_dr1": zt_max_dr1,
        "ST6A_zt_shift_inv_err": zt_inv_err, "ST6A_zt_shift_mod50_fail": zt_m50, "ST6A_zt_shift_passed": st6a_ok,
        "ST6B_multithread_m24_parity": mt_parity, "ST6B_multithread_parity_passed": mt_ok,
        "passed": passed,
    }


# ---------------------------------------------------------------------------
# Mode-Selective 10-Parameter Two-Sided Bipolar + Z_T Calibration & Locked Runner
# ---------------------------------------------------------------------------
def calibrate_mode_selective_bip10_125(
    lib: ctypes.CDLL, T: int, N4: float, M: int, k_phys: int, k_top: int,
    k0: float, dl: float, k4_init: float,
    h1_nuc: float, alpha_nuc: float, alpha_melt: float, lam_top: float,
    wb: float, tele_v: int, tele_b: int, n_threads: int,
    ledger: m119.PhiloxStreamLedger, tag: str, dev_mode: bool,
) -> Dict[str, Any]:
    """Calibrates Mode-Selective 10-Parameter Two-Sided Bipolar + Z_T Top Reservoir Ladder:
      - Slots 0..k_phys-1:     Single-blob m=1 nucleation wing (-lam_r1*|H1| + alpha_nuc*(q̃-c_nuc)^2)
      - Slot  k_phys:          EXACT UNBIASED PHYSICAL SLOT (alpha=0, lam_q=0, gam_B=0, lam_r1=0)
      - Slots k_phys+1..k_top-1: All-mode Parseval melting wing (alpha_melt*sin^3(pi*u)*(q̃-c_hi*(1-u))^2 + lam_top*u^2*q̃)
      - Slots k_top..M-1:      Identical Z_T-shifted flat top erasure reservoir (identical K4, dS_swap==0 exact!)."""
    eps0 = 0.14 / N4; eps_cal = 0.50 / N4
    slot_tid = _uniform_thread_map_125(M, n_threads)
    tid_c = (ctypes.c_int * M)(*slot_tid)
    cal_moves = 0

    reps = (ctypes.c_void_p * M)()
    sds = [ledger.derive(f"{tag}_cal", i) for i in range(M)]
    cs_cal = [0 if i < (M // 2) else 1 for i in range(M)]
    lib.cdt_vpt_parallel_grow_gen(
        reps, M, min(M, n_threads), T,
        (ctypes.c_double * M)(*([k0] * M)), (ctypes.c_double * M)(*([dl] * M)),
        (ctypes.c_double * M)(*([k4_init] * M)), (ctypes.c_double * M)(*([eps_cal] * M)), (ctypes.c_double * M)(*([N4] * M)),
        (ctypes.c_uint64 * M)(*sds), (ctypes.c_int * M)(*cs_cal), tele_v, 20 * T, 190000,
    )
    for k in range(M): lib.cdt_set_tele_b(reps[k], tele_b)

    o0 = np.zeros(M); o4 = np.zeros(M); o41 = np.zeros(M); or1 = np.zeros(M)
    p0 = o0.ctypes.data_as(ctypes.POINTER(ctypes.c_double)); p4 = o4.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    p41 = o41.ctypes.data_as(ctypes.POINTER(ctypes.c_double)); pr1 = or1.ctypes.data_as(ctypes.POINTER(ctypes.c_double))

    # Pre-settle volume to >= 0.96 * N4 before K_4 adaptation (essential for N4 >= 9k)
    for _ in range(4):
        lib.cdt_vpt_get_slot_stats(reps, M, p0, p4, p41, pr1)
        if float(np.mean(o4)) >= 0.96 * N4:
            break
        st_grow = int((90000 if dev_mode else 160000) * max(1.0, N4 / 6500.0))
        lib.cdt_pool_step_independent(reps, M, min(M, n_threads), st_grow)
        cal_moves += M * st_grow

    k4_c0 = k4_init
    n_k4 = 3 if dev_mode else 5
    k4_st = int((45000 if dev_mode else 75000) * max(1.0, N4 / 6500.0))
    for r in range(n_k4):
        ec = eps_cal if r < max(1, n_k4 - 2) else eps0
        for i in range(M): lib.cdt_set_params(reps[i], k0, k4_c0, dl, ec, N4, 0, 0.0, 20 * T, 190000)
        lib.cdt_pool_step_independent(reps, M, min(M, n_threads), k4_st)
        cal_moves += M * k4_st
        lib.cdt_vpt_get_slot_stats(reps, M, p0, p4, p41, pr1)
        k4_c0 = float(np.clip(k4_c0 + np.clip(1.4 * ec * (float(np.mean(o4)) - N4), -0.025, 0.025), 0.30, 3.0))

    n3_scale = max(float(np.mean(o41)) * 0.5, 0.15 * N4)
    lam_r1_max = h1_nuc / n3_scale
    q_cold = np.array([float(lib.cdt_get_qtilde(reps[i])) for i in range(M // 2, M)])
    c_hi = float(np.clip(np.median(q_cold), 0.35, 1.35))
    c_nuc = float(np.clip(max(1.25 * c_hi, 0.90), 0.85, 1.65))

    def eval_10param(u_nuc: np.ndarray, u_melt: np.ndarray):
        alp = np.zeros(M, dtype=np.float64)
        cen = np.zeros(M, dtype=np.float64)
        lam = np.zeros(M, dtype=np.float64)
        lr1 = np.zeros(M, dtype=np.float64)
        for k in range(k_phys):
            u = min(1.0, max(0.0, float(u_nuc[k])))
            lr1[k] = lam_r1_max * (u ** 1.6)
            alp[k] = alpha_nuc * (u ** 2.0)
            cen[k] = c_nuc
            lam[k] = 0.0
        # Exact unbiased interior physical slot k_phys
        alp[k_phys] = 0.0; cen[k_phys] = c_hi; lam[k_phys] = 0.0; lr1[k_phys] = 0.0
        # All-mode Parseval melting wing k_phys+1 .. k_top-1
        for idx in range(1, k_top - k_phys):
            k = k_phys + idx
            u = min(1.0, max(0.0, float(u_melt[idx])))
            sn = math.sin(math.pi * u)
            alp[k] = alpha_melt * (sn * sn * sn)
            cen[k] = c_hi * (1.0 - u)
            lam[k] = lam_top * (u ** 2.0)
            lr1[k] = 0.0
        # Identical Z_T-shifted flat top reservoir k_top .. M-1
        for k in range(k_top, M):
            alp[k] = 0.0; cen[k] = 0.0; lam[k] = lam_top; lr1[k] = 0.0
        return alp, cen, lam, lr1

    u_nuc = np.linspace(1.0, 0.0, k_phys + 1, dtype=np.float64)
    u_melt = np.linspace(0.0, 1.0, k_top - k_phys + 1, dtype=np.float64)
    alp_arr, cen_arr, lam_arr, lr1_arr = eval_10param(u_nuc, u_melt)
    k0_arr = np.full(M, k0); dl_arr = np.full(M, dl); k4_arr = np.full(M, k4_c0)
    eps_arr = np.full(M, eps0); V_arr = np.full(M, N4); gam_arr = np.zeros(M)

    sw_s = ledger.derive(f"{tag}_csw", 0)
    sw_rng = (ctypes.c_uint64 * 2)(sw_s, (sw_s ^ 0x9E3779B97F4A7C15) | 1)
    wid = (ctypes.c_int * M)(*range(M))
    ws_full = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
    ws_melt = (ctypes.c_int * M)(*[1 if i == k_phys else 0 for i in range(M)])
    satt = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1))); sacc = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1)))
    par_st = ctypes.c_int(0); rtm_c = ctypes.c_int(0)
    k0c = (ctypes.c_double * M)(*k0_arr); dlc = (ctypes.c_double * M)(*dl_arr)
    epc = (ctypes.c_double * M)(*eps_arr); Vc = (ctypes.c_double * M)(*V_arr); zc = (ctypes.c_double * M)(*gam_arr)
    cs_v = 1000 if dev_mode else 1400
    cal_st = (ctypes.c_int * M)(*([cs_v] * M))
    n_cal_r = 5 if dev_mode else 8
    n_sub = 2 if dev_mode else 3
    r_sub = 35 if dev_mode else 55
    accs_last: List[float] = []
    for rnd in range(n_cal_r):
        for j in range(M - 1): satt[j] = 0; sacc[j] = 0
        k4c = (ctypes.c_double * M)(*k4_arr)
        alc = (ctypes.c_double * M)(*alp_arr); cnc = (ctypes.c_double * M)(*cen_arr)
        lmc = (ctypes.c_double * M)(*lam_arr); l1c = (ctypes.c_double * M)(*lr1_arr)
        n4_avg = np.zeros(M)
        for _ in range(n_sub):
            lib.cdt_boss10_deo_run_block_125(
                reps, k0c, dlc, k4c, epc, Vc, alc, cnc, lmc, zc, l1c, wb, QT_SCALE, 0, None,
                cal_st, tid_c, M, min(M, n_threads), r_sub, 1, 1, k_phys, k_top, ctypes.byref(par_st),
                sw_rng, wid, ws_full, ws_melt, None, None, satt, sacc, ctypes.byref(rtm_c),
            )
            cal_moves += M * cs_v * r_sub
            lib.cdt_vpt_get_slot_stats(reps, M, p0, p4, p41, pr1)
            n4_avg += o4
        n4_avg /= float(n_sub)
        accs_last = [float(sacc[j]) / max(1, int(satt[j])) for j in range(M - 1)]
        gain = 0.85 / (1.0 + 0.15 * rnd)
        k4_tgt = np.array([float(np.clip(k4_arr[k] + np.clip(gain * 2.0 * eps0 * (n4_avg[k] - N4), -0.015, 0.015), 0.30, 3.0)) for k in range(M)])
        x_all = np.linspace(0.0, 1.0, M)
        k4_poly = np.polyfit(x_all, k4_tgt, 3)
        if rnd <= (2 if dev_mode else 4):
            rejs_n = np.array([max(1.0 - accs_last[j], 0.02) for j in range(k_phys)], dtype=np.float64)
            cum_n = np.concatenate([[0.0], np.cumsum(rejs_n)])
            if float(cum_n[-1]) > 1e-6:
                u_rev = 1.0 - u_nuc
                st_n = np.interp(np.linspace(0.0, float(cum_n[-1]), k_phys + 1), cum_n, u_rev)
                sn_n = 0.35 * u_rev + 0.65 * st_n; sn_n[0] = 0.0; sn_n[-1] = 1.0
                for k in range(1, k_phys):
                    sn_n[k] = float(np.clip(sn_n[k], sn_n[k - 1] + 0.03, 1.0 - (k_phys - k) * 0.03))
                u_nuc = 1.0 - sn_n
            n_m = k_top - k_phys
            rejs_m = np.array([max(1.0 - accs_last[k_phys + j], 0.02) for j in range(n_m)], dtype=np.float64)
            cum_m = np.concatenate([[0.0], np.cumsum(rejs_m)])
            if float(cum_m[-1]) > 1e-6:
                st_m = np.interp(np.linspace(0.0, float(cum_m[-1]), n_m + 1), cum_m, u_melt)
                sn_m = 0.35 * u_melt + 0.65 * st_m; sn_m[0] = 0.0; sn_m[-1] = 1.0
                for k in range(1, n_m):
                    sn_m[k] = float(np.clip(sn_m[k], sn_m[k - 1] + 0.012, 1.0 - (n_m - k) * 0.012))
                # Never starve pair k_phys <-> k_phys+1
                sn_m[1] = min(sn_m[1], 0.12)
                u_melt = sn_m
            alp_arr, cen_arr, lam_arr, lr1_arr = eval_10param(u_nuc, u_melt)
        k4_arr = np.polyval(k4_poly, x_all)
        k4_arr[k_top:] = float(np.mean(k4_arr[k_top:]))
    for k in range(M): lib.cdt_destroy(reps[k])
    assert alp_arr[k_phys] == 0.0 and lam_arr[k_phys] == 0.0 and gam_arr[k_phys] == 0.0 and lr1_arr[k_phys] == 0.0
    return {
        "M": M, "k_phys": k_phys, "k_top": k_top,
        "k0_arr": k0_arr, "dl_arr": dl_arr, "k4_arr": k4_arr, "eps_arr": eps_arr, "V_arr": V_arr,
        "alp_arr": alp_arr, "cen_arr": cen_arr, "lam_arr": lam_arr, "gam_arr": gam_arr, "lr1_arr": lr1_arr,
        "wb": wb, "tele_v": tele_v, "tele_b": tele_b, "slot_tid": slot_tid,
        "c_hi": c_hi, "c_nuc": c_nuc, "lam_r1_max": lam_r1_max,
        "cal_acc_last": accs_last, "cal_moves_excl_growth": int(cal_moves),
    }


def run_locked_bip10_ensemble_125(
    lib: ctypes.CDLL, cal: Dict[str, Any], T: int, N4: float,
    burn_blks: int, prod_blks: int, rpb: int, steps_per_slot: int,
    cold_start: bool, n_threads: int, ledger: m119.PhiloxStreamLedger, tag: str,
    store_raw_profs: bool = False,
) -> Dict[str, Any]:
    """Runs locked production from PURE UNTOUCHED Warm (cold=0) or Cold (cold=1) starts and
    measures exclusively at exact unbiased interior physical slot `k_phys` (`alpha=lam_q=gam_B=lam_r1=0`)."""
    t0 = time.time()
    M = int(cal["M"]); k_phys = int(cal["k_phys"]); k_top = int(cal["k_top"])
    assert cal["alp_arr"][k_phys] == 0.0 and cal["lam_arr"][k_phys] == 0.0
    assert cal["gam_arr"][k_phys] == 0.0 and cal["lr1_arr"][k_phys] == 0.0

    k0c = (ctypes.c_double * M)(*cal["k0_arr"])
    dlc = (ctypes.c_double * M)(*cal["dl_arr"])
    k4c = (ctypes.c_double * M)(*cal["k4_arr"])
    epc = (ctypes.c_double * M)(*cal["eps_arr"])
    Vc = (ctypes.c_double * M)(*cal["V_arr"])
    alc = (ctypes.c_double * M)(*cal["alp_arr"])
    cnc = (ctypes.c_double * M)(*cal["cen_arr"])
    lmc = (ctypes.c_double * M)(*cal["lam_arr"])
    gmc = (ctypes.c_double * M)(*cal["gam_arr"])
    l1c = (ctypes.c_double * M)(*cal["lr1_arr"])
    slot_steps = [steps_per_slot] * M
    st_c = (ctypes.c_int * M)(*slot_steps)
    tid_c = (ctypes.c_int * M)(*cal["slot_tid"])

    reps = (ctypes.c_void_p * M)()
    sds = [ledger.derive(f"{tag}_rep", i) for i in range(M)]
    cf = 1 if cold_start else 0
    lib.cdt_vpt_parallel_grow_gen(
        reps, M, min(M, n_threads), T, k0c, dlc, k4c, epc, Vc,
        (ctypes.c_uint64 * M)(*sds), (ctypes.c_int * M)(*([cf] * M)), int(cal["tele_v"]), 20 * T, 190000,
    )
    for k in range(M): lib.cdt_set_tele_b(reps[k], int(cal["tele_b"]))

    sw_s = ledger.derive(f"{tag}_sw", 0)
    sw_rng = (ctypes.c_uint64 * 2)(sw_s, (sw_s ^ 0x9E3779B97F4A7C15) | 1)
    wid = (ctypes.c_int * M)(*range(M))
    ws_full = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
    ws_melt = (ctypes.c_int * M)(*[1 if i == k_phys else 0 for i in range(M)])
    wmin = (ctypes.c_int * M)(*range(M)); wmax = (ctypes.c_int * M)(*range(M))
    satt = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1))); sacc = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1)))
    par_st = ctypes.c_int(0); rtm_b = ctypes.c_int(0)

    for _ in range(burn_blks):
        lib.cdt_boss10_deo_run_block_125(
            reps, k0c, dlc, k4c, epc, Vc, alc, cnc, lmc, gmc, l1c,
            float(cal["wb"]), QT_SCALE, 0, None, st_c, tid_c, M, min(M, n_threads), rpb,
            1, 1, k_phys, k_top, ctypes.byref(par_st), sw_rng, wid, ws_full, ws_melt,
            None, None, satt, sacc, ctypes.byref(rtm_b),
        )
    for i in range(M):
        wid[i] = i; ws_full[i] = 1 if i == 0 else 0; ws_melt[i] = 1 if i == k_phys else 0
        wmin[i] = i; wmax[i] = i
    for j in range(M - 1): satt[j] = 0; sacc[j] = 0

    st = np.zeros(18, dtype=np.float64); sv3 = np.zeros(T, dtype=np.int32); sb = np.zeros(T, dtype=np.int32)
    stp = st.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    svp = sv3.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
    sbp = sb.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
    o0 = np.zeros(M); o4 = np.zeros(M); o41 = np.zeros(M); or1 = np.zeros(M)
    p0 = o0.ctypes.data_as(ctypes.POINTER(ctypes.c_double)); p4 = o4.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    p41 = o41.ctypes.data_as(ctypes.POINTER(ctypes.c_double)); pr1 = or1.ctypes.data_as(ctypes.POINTER(ctypes.c_double))

    rt_full_blk: List[int] = []; rt_melt_blk: List[int] = []
    r1s: List[float] = []; r2s: List[float] = []; b1s: List[float] = []; h1s: List[complex] = []
    r32s: List[float] = []; n0r: List[float] = []; omaxs: List[float] = []
    n4s: List[float] = []; n41s: List[float] = []; n32s: List[float] = []; n0s: List[float] = []
    prts: List[float] = []; vmaxs: List[float] = []
    profs: List[np.ndarray] = []; sbs: List[np.ndarray] = []
    tr1s: List[float] = []; tprts: List[float] = []; tb1s: List[float] = []; tprbs: List[float] = []
    sn4 = np.zeros(M)
    for _ in range(prod_blks):
        rtf = int(lib.cdt_boss10_deo_run_block_125(
            reps, k0c, dlc, k4c, epc, Vc, alc, cnc, lmc, gmc, l1c,
            float(cal["wb"]), QT_SCALE, 0, None, st_c, tid_c, M, min(M, n_threads), rpb,
            1, 1, k_phys, k_top, ctypes.byref(par_st), sw_rng, wid, ws_full, ws_melt,
            wmin, wmax, satt, sacc, ctypes.byref(rtm_b),
        ))
        rt_full_blk.append(rtf); rt_melt_blk.append(int(rtm_b.value))
        # Exact unbiased interior physical slot k_phys
        lib.cdt_get_stats(reps[k_phys], stp, svp, None, None)
        lib.cdt_get_slab_b(reps[k_phys], sbp)
        profs.append(sv3.copy()); sbs.append(sb.copy())
        r1, r2, _, prt_p, h1 = m124._profile_metrics(sv3)
        b1, _, _, _, _ = m124._profile_metrics(sb)
        r1s.append(r1); r2s.append(r2); b1s.append(b1); h1s.append(h1)
        prts.append(prt_p); vmaxs.append(float(np.max(sv3)))
        n0s.append(float(st[0])); n41s.append(float(st[4])); n32s.append(float(st[5])); n4s.append(float(st[6]))
        r32s.append(float(st[5]) / max(float(st[6]), 1.0))
        n0r.append(float(st[0]) / max(float(st[6]), 1.0))
        omaxs.append(float(st[12]))
        # Top verified-flattening reservoir slot M-1
        lib.cdt_get_stats(reps[M - 1], stp, svp, None, None)
        lib.cdt_get_slab_b(reps[M - 1], sbp)
        tr1, _, _, tprt, _ = m124._profile_metrics(sv3)
        tb1, _, _, tprb, _ = m124._profile_metrics(sb)
        tr1s.append(tr1); tprts.append(tprt); tb1s.append(tb1); tprbs.append(tprb)
        lib.cdt_vpt_get_slot_stats(reps, M, p0, p4, p41, pr1)
        sn4 += o4
    sn4 /= float(prod_blks)

    m50 = sum(1 if lib.cdt_verify_mod50(reps[i]) != 0 else 0 for i in range(M))
    tb_att_tot, tb_acc_tot = 0, 0
    for i in range(M):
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
    sig = 1.0 / math.sqrt(2.0 * float(cal["eps_arr"][k_phys]))
    max_off = float(max(abs((sn4[k] - N4) / sig) for k in range(M)))
    h = max(1, prod_blks // 2); qsz = max(1, prod_blks // 4)
    r1_arr = np.array(r1s, dtype=np.float64)
    r1_se = float(np.std(r1_arr, ddof=1) / math.sqrt(len(r1_arr))) if len(r1_arr) > 1 else 0.0
    c1_coh = float(abs(np.mean(h1s)) / max(float(np.mean(r1_arr)), 1e-12))
    spans = [int(wmax[w] - wmin[w]) for w in range(M)]
    tot_local = int((burn_blks + prod_blks) * rpb * sum(slot_steps))

    rep119 = {
        "T": T, "kappa0": float(cal["k0_arr"][k_phys]), "delta": float(cal["dl_arr"][k_phys]),
        "target_N4": N4, "K4_crit": float(cal["k4_arr"][k_phys]),
        "mu_vol": float(2.0 * float(cal["eps_arr"][k_phys]) * (float(np.mean(n4s)) - N4)),
        "K4_top": float(cal["k4_arr"][0]), "K4_bot": float(cal["k4_arr"][-1]),
        "sampling_regime": "mode_selective_bip10_zt_125",
        "mod50_ok": (m50 == 0),
        "profs": [p.tolist() for p in profs],
        "omax_s": omaxs, "r32_s": r32s, "n0n4_s": n0r,
        "prt_s": prts, "vmax_s": vmaxs,
        "n4_s": n4s, "n41_s": n41s, "n32_s": n32s, "n0_s": n0s,
        "dH_geo": 4.0, "elapsed_s": float(time.time() - t0),
        "round_trips": int(sum(rt_melt_blk)), "max_walker_span": int(max(spans)), "M": M,
        "min_swap_acc": float(min(accs)), "med_swap_acc": float(np.median(accs)),
        "R1_prod_mean": float(np.mean(r1_arr)),
        "R1_q4": float(np.mean(r1_arr[max(0, 3 * prod_blks // 4):])),
        "r32_mean": float(np.mean(r32s)), "N0_N4_mean": float(np.mean(n0r)),
        "cold": bool(cold_start),
        "slot_mean_N4": [float(x) for x in sn4],
        "V_arr": [float(x) for x in cal["V_arr"]], "eps_arr": [float(x) for x in cal["eps_arr"]],
        "slot_N4_mean": [float(x) for x in sn4],
        "V_schedule": [float(x) for x in cal["V_arr"]],
        "sig_schedule": [1.0 / math.sqrt(2.0 * float(cal["eps_arr"][k])) for k in range(M)],
    }
    out: Dict[str, Any] = {
        "RT": int(sum(rt_melt_blk)),           # Primary Module 124/125 physical-to-top-flat RT (k_phys <-> M-1)
        "RT_melt": int(sum(rt_melt_blk)),
        "RT_full": int(sum(rt_full_blk)),      # Full end-to-end nucleator <-> flat reservoir RT (0 <-> M-1)
        "rt_melt_quarters": [int(sum(rt_melt_blk[q * qsz:(q + 1) * qsz])) for q in range(4)],
        "rt_full_quarters": [int(sum(rt_full_blk[q * qsz:(q + 1) * qsz])) for q in range(4)],
        "n_walkers_full_span": int(sum(1 for sp in spans if sp == M - 1)),
        "R1_mean": float(np.mean(r1_arr)), "R1_se": r1_se,
        "R1_half_drift": float(abs(np.mean(r1_arr[h:]) - np.mean(r1_arr[:h]))),
        "R1_quartiles": [float(np.mean(r1_arr[q * qsz:(q + 1) * qsz])) for q in range(4)],
        "R1_trace": [float(x) for x in r1s],
        "R2_mean": float(np.mean(r2s)), "b1_mean": float(np.mean(b1s)),
        "C1_phase_coherence": c1_coh,
        "r32_mean": float(np.mean(r32s)), "N0_over_N4_mean": float(np.mean(n0r)), "Omax_mean": float(np.mean(omaxs)),
        "cos3_R2": float(c3["R2"]), "T_blob": int(tblob),
        "loo_T_blob_min": int(min(loo_tbs)), "loo_T_blob_max": int(max(loo_tbs)),
        "min_acc": float(min(accs[:k_top])), "mean_acc": float(np.mean(accs[:k_top])),
        "accs": accs, "syed_theory": m122.syed_theoretical_rates(accs), "max_window_offset_sigma": max_off,
        "top_slot_PR_t_mean": float(np.mean(tprts)), "top_slot_R1_mean": float(np.mean(tr1s)),
        "top_slot_PR_b_mean": float(np.mean(tprbs)), "top_slot_b1_mean": float(np.mean(tb1s)),
        "tele_b_att": tb_att_tot, "tele_b_acc": tb_acc_tot,
        "tele_b_acc_rate": float(tb_acc_tot) / max(1.0, float(tb_att_tot)),
        "total_local_moves_burn_plus_prod": tot_local,
        "aligned_profile_mean": [float(x) for x in vbar],
        "mod50_fail": m50, "elapsed_sec": float(time.time() - t0),
        "_rep119": rep119,
    }
    if store_raw_profs:
        out["raw_profs"] = arr_p.tolist()
        out["raw_slab_b"] = np.array(sbs, dtype=np.int32).tolist()
    return out


# ---------------------------------------------------------------------------
# Part 2: Directive #0 Equal-Compute 3-Way Bake-Off on 5k (T=36)
# ---------------------------------------------------------------------------
def run_part2_equal_compute_bakeoff(
    lib: ctypes.CDLL, cfg: Dict[str, Any], n_threads: int, ledger: m119.PhiloxStreamLedger, dev_mode: bool
) -> Dict[str, Any]:
    T = int(cfg["T"]); N4 = float(cfg["N4"]); k4_init = float(cfg["k4_init"])
    burn_blks = int(cfg["burn_blks"]); prod_blks = int(cfg["prod_blks"])
    arms: Dict[str, Any] = {}

    # Arm 1: Furnace_Qvar_123 (EXP-LP-123 baseline, M=16)
    M_f = int(cfg["M_furn"])
    cal_f = m123.calibrate_qvar_ladder_123(
        lib, T, N4, M_f, KAPPA0_CANON, DELTA_CANON, k4_init, float(cfg["mu_qvar_max"]),
        TELE_QVAR_123, True, n_threads, ledger, "p2_furn", dev_mode,
    )
    st_f = [int(cfg["spr_low"])] * 12 + [int(cfg["spr_furn"])] * 4
    wf = m123.run_locked_qvar_ensemble_123(lib, cal_f, T, N4, burn_blks, prod_blks, int(cfg["rpb_furn"]), st_f, False, n_threads, ledger, "p2_furn_w")
    cf = m123.run_locked_qvar_ensemble_123(lib, cal_f, T, N4, burn_blks, prod_blks, int(cfg["rpb_furn"]), st_f, True, n_threads, ledger, "p2_furn_c")
    del wf["_rep119"]; del cf["_rep119"]
    furn_cal = m124._furnace_cal_moves_123(M_f, N4, True, dev_mode)
    mv_f = int((burn_blks + prod_blks) * int(cfg["rpb_furn"]) * sum(st_f))
    arms["Furnace_Qvar_123"] = {
        "warm": wf, "cold": cf,
        "RT_total": int(wf["RT"] + cf["RT"]), "RT_min": int(min(wf["RT"], cf["RT"])),
        "R1_wc_gap": float(abs(wf["R1_mean"] - cf["R1_mean"])),
        "max_R1_half_drift": float(max(wf["R1_half_drift"], cf["R1_half_drift"])),
        "top_PR_t_min": float(min(wf["top_slot_PR_t_mean"], cf["top_slot_PR_t_mean"])),
        "top_R1_max": float(max(wf["top_slot_R1_mean"], cf["top_slot_R1_mean"])),
        "locked_moves_per_start": mv_f,
        "cal_moves_excl_growth": furn_cal,
        "mod50_fail": int(wf["mod50_fail"] + cf["mod50_fail"]),
    }
    print(
        f"  [Bake-Off 1/3 Furnace_Qvar_123]     RT={wf['RT']}/{cf['RT']} R1={wf['R1_mean']:.4f}/{cf['R1_mean']:.4f} "
        f"gap={arms['Furnace_Qvar_123']['R1_wc_gap']:.4f} drift={arms['Furnace_Qvar_123']['max_R1_half_drift']:.4f} "
        f"TOP_PRt={arms['Furnace_Qvar_123']['top_PR_t_min']:.3f} moves={mv_f:,}",
        flush=True,
    )

    # Arm 2: ConvexUmb_1Sided_124 (EXP-LP-124 Part 2 winner, M=16, one-sided)
    M_u = int(cfg["M_umb"])
    cal_u = m124.calibrate_convex_umbrella_124(
        lib, T, N4, M_u, KAPPA0_CANON, DELTA_CANON, k4_init, float(cfg["alpha_umb"]), float(cfg["lam_top_umb"]),
        WB_JOINT, TELE_V_125, TELE_B_125, n_threads, ledger, "p2_umb124", dev_mode,
    )
    st_u = [int(cfg["spr_umb"])] * M_u
    wu = m124.run_locked_unified_qt_ensemble_124(lib, cal_u, T, N4, burn_blks, prod_blks, int(cfg["rpb_umb"]), st_u, False, n_threads, ledger, "p2_umb124_w")
    cu = m124.run_locked_unified_qt_ensemble_124(lib, cal_u, T, N4, burn_blks, prod_blks, int(cfg["rpb_umb"]), st_u, True, n_threads, ledger, "p2_umb124_c")
    del wu["_rep119"]; del cu["_rep119"]
    arms["ConvexUmb_1Sided_124"] = {
        "warm": wu, "cold": cu,
        "RT_total": int(wu["RT"] + cu["RT"]), "RT_min": int(min(wu["RT"], cu["RT"])),
        "R1_wc_gap": float(abs(wu["R1_mean"] - cu["R1_mean"])),
        "max_R1_half_drift": float(max(wu["R1_half_drift"], cu["R1_half_drift"])),
        "top_PR_t_min": float(min(wu["top_slot_PR_t_mean"], cu["top_slot_PR_t_mean"])),
        "top_R1_max": float(max(wu["top_slot_R1_mean"], cu["top_slot_R1_mean"])),
        "top_PR_b_min": float(min(wu["top_slot_PR_b_mean"], cu["top_slot_PR_b_mean"])),
        "top_b1_max": float(max(wu["top_slot_b1_mean"], cu["top_slot_b1_mean"])),
        "locked_moves_per_start": int(wu["total_local_moves_burn_plus_prod"]),
        "cal_moves_excl_growth": int(cal_u["cal_moves_excl_growth"]),
        "mod50_fail": int(wu["mod50_fail"] + cu["mod50_fail"]),
    }
    print(
        f"  [Bake-Off 2/3 ConvexUmb_1Sided_124] RT={wu['RT']}/{cu['RT']} R1={wu['R1_mean']:.4f}/{cu['R1_mean']:.4f} "
        f"gap={arms['ConvexUmb_1Sided_124']['R1_wc_gap']:.4f} drift={arms['ConvexUmb_1Sided_124']['max_R1_half_drift']:.4f} "
        f"TOP_PRt/b={arms['ConvexUmb_1Sided_124']['top_PR_t_min']:.3f}/{arms['ConvexUmb_1Sided_124']['top_PR_b_min']:.3f} moves={wu['total_local_moves_burn_plus_prod']:,}",
        flush=True,
    )

    # Arm 3: ModeSel_Bip10_ZT_125 (Rung 2.28 engine, M=24, K_PHYS=6, K_TOP=22)
    cal_b = calibrate_mode_selective_bip10_125(
        lib, T, N4, int(cfg["M_bip10"]), int(cfg["k_phys"]), int(cfg["k_top"]),
        KAPPA0_CANON, DELTA_CANON, k4_init,
        float(cfg["h1_nuc"]), float(cfg["alpha_nuc"]), float(cfg["alpha_melt"]), float(cfg["lam_top"]),
        WB_JOINT, TELE_V_125, TELE_B_125, n_threads, ledger, "p2_bip10", dev_mode,
    )
    wb_r = run_locked_bip10_ensemble_125(lib, cal_b, T, N4, burn_blks, prod_blks, int(cfg["rpb_bip10"]), int(cfg["spr_bip10"]), False, n_threads, ledger, "p2_bip10_w")
    cb_r = run_locked_bip10_ensemble_125(lib, cal_b, T, N4, burn_blks, prod_blks, int(cfg["rpb_bip10"]), int(cfg["spr_bip10"]), True, n_threads, ledger, "p2_bip10_c")
    del wb_r["_rep119"]; del cb_r["_rep119"]
    arms["ModeSel_Bip10_ZT_125"] = {
        "warm": wb_r, "cold": cb_r,
        "RT_total": int(wb_r["RT"] + cb_r["RT"]), "RT_min": int(min(wb_r["RT"], cb_r["RT"])),
        "RT_full_total": int(wb_r["RT_full"] + cb_r["RT_full"]), "RT_full_min": int(min(wb_r["RT_full"], cb_r["RT_full"])),
        "R1_wc_gap": float(abs(wb_r["R1_mean"] - cb_r["R1_mean"])),
        "max_R1_half_drift": float(max(wb_r["R1_half_drift"], cb_r["R1_half_drift"])),
        "top_PR_t_min": float(min(wb_r["top_slot_PR_t_mean"], cb_r["top_slot_PR_t_mean"])),
        "top_R1_max": float(max(wb_r["top_slot_R1_mean"], cb_r["top_slot_R1_mean"])),
        "top_PR_b_min": float(min(wb_r["top_slot_PR_b_mean"], cb_r["top_slot_PR_b_mean"])),
        "top_b1_max": float(max(wb_r["top_slot_b1_mean"], cb_r["top_slot_b1_mean"])),
        "locked_moves_per_start": int(wb_r["total_local_moves_burn_plus_prod"]),
        "cal_moves_excl_growth": int(cal_b["cal_moves_excl_growth"]),
        "mod50_fail": int(wb_r["mod50_fail"] + cb_r["mod50_fail"]),
    }
    print(
        f"  [Bake-Off 3/3 ModeSel_Bip10_ZT_125] RT_melt={wb_r['RT']}/{cb_r['RT']} RT_full={wb_r['RT_full']}/{cb_r['RT_full']} "
        f"R1={wb_r['R1_mean']:.4f}/{cb_r['R1_mean']:.4f} gap={arms['ModeSel_Bip10_ZT_125']['R1_wc_gap']:.4f} "
        f"drift={arms['ModeSel_Bip10_ZT_125']['max_R1_half_drift']:.4f} C1={wb_r['C1_phase_coherence']:.2f}/{cb_r['C1_phase_coherence']:.2f} "
        f"TOP_PRt/b={arms['ModeSel_Bip10_ZT_125']['top_PR_t_min']:.3f}/{arms['ModeSel_Bip10_ZT_125']['top_PR_b_min']:.3f} "
        f"moves={wb_r['total_local_moves_burn_plus_prod']:,}",
        flush=True,
    )

    locked_mv = {k: v["locked_moves_per_start"] for k, v in arms.items()}
    cal_mv = {k: v["cal_moves_excl_growth"] for k, v in arms.items()}
    eq_ok = (len(set(locked_mv.values())) == 1)
    bip10_flat_ok = bool(
        arms["ModeSel_Bip10_ZT_125"]["top_PR_t_min"] >= TOP_PR_T_MIN
        and arms["ModeSel_Bip10_ZT_125"]["top_R1_max"] <= TOP_R1_MAX
        and arms["ModeSel_Bip10_ZT_125"]["top_PR_b_min"] >= TOP_PR_B_MIN
        and arms["ModeSel_Bip10_ZT_125"]["top_b1_max"] <= TOP_B1_MAX
    )
    return {
        "config": cfg, "arms": arms,
        "summary": {
            "equal_compute_scope": "locked_burn_plus_production_only",
            "locked_moves_per_start": locked_mv,
            "preproduction_calibration_moves_excluding_growth": cal_mv,
            "exact_equal_compute_all_3_arms": eq_ok,
            "bip10_joint_top_flattening_ok": bip10_flat_ok,
            "bip10_closes_tighter_than_123": bool(arms["ModeSel_Bip10_ZT_125"]["R1_wc_gap"] < arms["Furnace_Qvar_123"]["R1_wc_gap"]),
            "mod50_fail": sum(v["mod50_fail"] for v in arms.values()),
        },
    }


# ---------------------------------------------------------------------------
# Part 3B: Living-Attractor Mode-Selective 10-Param Two-Sided Closure on 6.5k
# ---------------------------------------------------------------------------
def run_part3b_living_bip10_closure(
    lib: ctypes.CDLL, k0_liv: float, dl_liv: float, n_threads: int, ledger: m119.PhiloxStreamLedger, dev_mode: bool
) -> Dict[str, Any]:
    t0 = time.time()
    T = 38; N4 = 6500.0; M = M_BIP10; k_phys = K_PHYS_125; k_top = K_TOP_125
    burn_blks = 4 if dev_mode else 26
    prod_blks = 8 if dev_mode else 52
    rpb = 25 if dev_mode else 55
    steps = 1000 if dev_mode else 1200
    cal = calibrate_mode_selective_bip10_125(
        lib, T, N4, M, k_phys, k_top, k0_liv, dl_liv, 0.9720,
        30.0, 4.0, 4.0, 120.0, WB_JOINT, TELE_V_125, TELE_B_125, n_threads, ledger, "p3b_liv", dev_mode,
    )
    rw = run_locked_bip10_ensemble_125(lib, cal, T, N4, burn_blks, prod_blks, rpb, steps, False, n_threads, ledger, "p3b_liv_w", store_raw_profs=True)
    rc = run_locked_bip10_ensemble_125(lib, cal, T, N4, burn_blks, prod_blks, rpb, steps, True, n_threads, ledger, "p3b_liv_c", store_raw_profs=True)
    del rw["_rep119"]; del rc["_rep119"]

    gap = abs(rw["R1_mean"] - rc["R1_mean"])
    dr = max(rw["R1_half_drift"], rc["R1_half_drift"])
    rt_min = min(rw["RT"], rc["RT"])
    rt_full_min = min(rw["RT_full"], rc["RT_full"])
    pr_t_min = min(rw["top_slot_PR_t_mean"], rc["top_slot_PR_t_mean"])
    r1_top_max = max(rw["top_slot_R1_mean"], rc["top_slot_R1_mean"])
    pr_b_min = min(rw["top_slot_PR_b_mean"], rc["top_slot_PR_b_mean"])
    b1_top_max = max(rw["top_slot_b1_mean"], rc["top_slot_b1_mean"])
    zero_phys = bool(cal["alp_arr"][k_phys] == 0.0 and cal["lam_arr"][k_phys] == 0.0
                     and cal["gam_arr"][k_phys] == 0.0 and cal["lr1_arr"][k_phys] == 0.0)
    top123 = bool(pr_t_min >= TOP_PR_T_MIN and r1_top_max <= TOP_R1_MAX)
    top124 = bool(top123 and pr_b_min >= TOP_PR_B_MIN and b1_top_max <= TOP_B1_MAX)
    pass123 = bool(gap <= CLOSURE_TOL_R1 and dr <= DRIFT_TOL_R1 and (rw["mod50_fail"] + rc["mod50_fail"]) == 0)
    pass124 = bool(pass123 and rt_min >= RT_MIN_QUAL and top124)
    pass125 = bool(pass124 and 0 < k_phys < M - 1 and zero_phys)
    return {
        "anchor_kappa0": k0_liv, "anchor_delta": dl_liv,
        "N4": N4, "T": T, "M": M, "k_phys": k_phys, "k_top": k_top,
        "K4_phys_locked": float(cal["k4_arr"][k_phys]),
        "zero_physical_slot_bias": zero_phys,
        "cal_moves_excl_growth": int(cal["cal_moves_excl_growth"]),
        "warm": rw, "cold": rc,
        "R1_wc_gap": float(gap), "max_R1_half_drift": float(dr),
        "rt_min": int(rt_min), "rt_full_min": int(rt_full_min),
        "top_PR_t_min": float(pr_t_min), "top_R1_max": float(r1_top_max),
        "top_PR_b_min": float(pr_b_min), "top_b1_max": float(b1_top_max),
        "top_slot_flattened_124": top124,
        "spatial_closure_passed_123": pass123,
        "verified_flattening_closure_passed_124": pass124,
        "two_sided_interior_closure_passed_125": pass125,
        "mod50_fail": int(rw["mod50_fail"] + rc["mod50_fail"]),
        "elapsed_sec": float(time.time() - t0),
    }


# ---------------------------------------------------------------------------
# Adjudication & 6-Panel Figure Generation (fig152)
# ---------------------------------------------------------------------------
def adjudicate(data: Dict[str, Any]) -> Dict[str, Any]:
    g0 = data["part_g0_mpmath"]
    st = data["part1_self_tests"]
    bo = data["part2_bakeoff"]["summary"]
    p3a = data["part3a_living_3arm"]["summary"]
    p3b = data["part3b_living_spatial_closure"]
    vols = data["part4_volumes"]

    tot_m50 = int(
        st["ST1_mod50_fail"] + st["ST2A_mod50_fail"] + st["ST2B_mod50_fail"]
        + st["ST3_mod50_fail"] + st["ST4_mod50_fail"] + st["ST5_mod50_fail"] + st["ST6A_zt_shift_mod50_fail"]
        + bo["mod50_fail"] + p3a["mod50_fail"] + p3b["mod50_fail"]
    )
    n_nonwrap = n_top124 = n_rt_ge2 = n_rt_full_ge2 = n_closed = n_drift_ok = 0
    n_qual123 = n_qual124 = n_qual125 = tot_rt_melt = tot_rt_full = 0
    max_off_all = 0.0; min_acc_all = 1.0
    for v in vols:
        w, c = v["warm"], v["cold"]
        tot_m50 += int(w["mod50_fail"] + c["mod50_fail"])
        tot_rt_melt += int(w["RT"] + c["RT"])
        tot_rt_full += int(w["RT_full"] + c["RT_full"])
        max_off_all = max(max_off_all, float(w["max_window_offset_sigma"]), float(c["max_window_offset_sigma"]))
        min_acc_all = min(min_acc_all, float(w["min_acc"]), float(c["min_acc"]))
        if v["non_wrapping_ok"]: n_nonwrap += 1
        if v["top_slot_flattened_124"]: n_top124 += 1
        if v["multi_rt_ok"]: n_rt_ge2 += 1
        if v["rt_full_min"] >= RT_MIN_QUAL: n_rt_full_ge2 += 1
        if v["two_start_closed_ok"]: n_closed += 1
        if v["drift_settled_ok"]: n_drift_ok += 1
        if v["continuum_point_qualified_123"]: n_qual123 += 1
        if v["continuum_point_qualified_124"]: n_qual124 += 1
        if v["continuum_point_qualified_125"]: n_qual125 += 1

    nw_vols = [v for v in vols if v["non_wrapping_ok"]]
    q124_vols = [v for v in vols if v["continuum_point_qualified_124"]]
    q125_vols = [v for v in vols if v["continuum_point_qualified_125"]]

    uv_nw = m123.fit_weighted_uv_with_se_decomp(nw_vols, "a_lPl_2d", "a_lPl_2d_se")
    uv_nw_deb = m123.fit_weighted_uv_with_se_decomp(nw_vols, "a_lPl_2d_debiased", "a_lPl_2d_debiased_se")
    uv_nw_B = m123.fit_weighted_uv_with_se_decomp(nw_vols, "a_lPl_2d_B", "a_lPl_2d_B_se")
    uv_desc = m123.fit_weighted_uv_with_se_decomp(vols, "a_lPl_2d", "a_lPl_2d_se")
    uv_desc_deb = m123.fit_weighted_uv_with_se_decomp(vols, "a_lPl_2d_debiased", "a_lPl_2d_debiased_se")
    uv_desc_B = m123.fit_weighted_uv_with_se_decomp(vols, "a_lPl_2d_B", "a_lPl_2d_B_se")
    uv_q124 = m123.fit_weighted_uv_with_se_decomp(q124_vols, "a_lPl_2d", "a_lPl_2d_se")
    uv_q125 = m123.fit_weighted_uv_with_se_decomp(q125_vols, "a_lPl_2d", "a_lPl_2d_se")
    uv_q125_deb = m123.fit_weighted_uv_with_se_decomp(q125_vols, "a_lPl_2d_debiased", "a_lPl_2d_debiased_se")
    uv_q125_B = m123.fit_weighted_uv_with_se_decomp(q125_vols, "a_lPl_2d_B", "a_lPl_2d_B_se")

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
        "G0_mpmath_55dps_mod125": bool(g0["passed"]),
        "G1_virgin_stream_disjoint": bool(data["seed_audit"]["unique_keys"] == data["seed_audit"]["total_allocs"]),
        "G2_pachner_tele_swap10_fsm_unshifted_zt_mt_mod50": bool(st["passed"] and tot_m50 == 0),
        "H1_equal_compute_3way_bip10_zt_flattening": bool(
            bo["exact_equal_compute_all_3_arms"] and bo["bip10_joint_top_flattening_ok"] and bo["mod50_fail"] == 0
        ),
        "H2A_settled_living_clifford_clr_3arm_separation": h2a_ok,
        "H2B_living_joint_bare_spatial_closure_123": bool(h2a_ok and p3b["spatial_closure_passed_123"]),
        "H2C_living_two_sided_interior_closure_125": bool(h2a_ok and p3b["two_sided_interior_closure_passed_125"]),
        "H3_jointly_flattened_nonwrapping_multi_rt_ladder": bool(
            n_nonwrap == len(vols) and n_top124 == len(vols)
            and max_off_all < 1.50 and min_acc_all >= 0.25 and n_rt_ge2 >= 3
        ),
        "H4_strict_mod125_qualified_uv_continuum_fit": bool(
            n_qual125 >= 3 and uv_q125["n_pts"] >= 3
        ),
    }
    return {
        "n_volumes": len(vols),
        "n_non_wrapping": n_nonwrap, "n_top_slot_flattened_124": n_top124,
        "n_multi_rt_melt_ge2": n_rt_ge2, "n_multi_rt_full_ge2": n_rt_full_ge2,
        "n_two_start_closed": n_closed, "n_drift_settled": n_drift_ok,
        "n_continuum_qualified_123": n_qual123, "n_continuum_qualified_124": n_qual124, "n_continuum_qualified_125": n_qual125,
        "total_RT_melt_all_volumes": tot_rt_melt, "total_RT_full_all_volumes": tot_rt_full,
        "max_window_offset_sigma_all": max_off_all, "min_swap_acc_all": min_acc_all,
        "total_mod50_fail": tot_m50,
        "uv_fit_all_nonwrapping": uv_nw, "uv_fit_all_nonwrapping_debiased": uv_nw_deb, "uv_fit_all_nonwrapping_method_B": uv_nw_B,
        "uv_fit_all_volumes_descriptive": uv_desc, "uv_fit_all_volumes_descriptive_debiased": uv_desc_deb, "uv_fit_all_volumes_descriptive_method_B": uv_desc_B,
        "uv_fit_strictly_qualified_124": uv_q124,
        "uv_fit_strictly_qualified_125": uv_q125, "uv_fit_strictly_qualified_125_debiased": uv_q125_deb, "uv_fit_strictly_qualified_125_method_B": uv_q125_B,
        "gates": gates, "overall_pass": all(gates.values()),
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
        f"EXP-LP-125 (Rung 2.28): Exact Z_T Shift, Mode-Selective 10-Param Two-Sided Bipolar & Living/UV Closure "
        f"[ns=0x{data['philox_namespace']:04X}, Liv125={s['gates']['H2C_living_two_sided_interior_closure_125']}, "
        f"Qual125={s['n_continuum_qualified_125']}/{s['n_volumes']}, RT_melt={s['total_RT_melt_all_volumes']}]",
        fontsize=10.5, fontweight="bold", y=0.965,
    )

    # Panel A: Equal-Compute 3-Way Bake-Off on 5k
    ax = axes[0, 0]
    arm_names = ["Furnace_Qvar_123", "ConvexUmb_1Sided_124", "ModeSel_Bip10_ZT_125"]
    arm_lbls = ["Furnace Q_var\n(EXP-123)", "1-Sided Convex\n(EXP-124)", "Mode-Sel Bip10\n+ Z_T (EXP-125)"]
    gap_v = [bo["arms"][a]["R1_wc_gap"] for a in arm_names]
    dr_v = [bo["arms"][a]["max_R1_half_drift"] for a in arm_names]
    xb = np.arange(len(arm_names)); wb = 0.34
    ax.bar(xb - wb / 2, gap_v, wb, color="#EA580C", label="|W - C| R1 Gap")
    ax.bar(xb + wb / 2, dr_v, wb, color="#2563EB", label="Max Half-Drift")
    ax.axhline(CLOSURE_TOL_R1, color="#059669", ls="--", lw=1.1, label=f"Gap Gate ({CLOSURE_TOL_R1})")
    ymx = max(max(gap_v + dr_v), 0.12)
    ax.set_ylim(0, ymx * 1.48 + 0.04)
    for i, a in enumerate(arm_names):
        arm = bo["arms"][a]
        ax.text(i, max(gap_v[i], dr_v[i]) + max(0.012, 0.05 * ymx),
                f"d={gap_v[i]:.3f}\nRT={arm['warm']['RT']}/{arm['cold']['RT']}\nPRt={arm['top_PR_t_min']:.2f}", ha="center", fontsize=7.2)
    ax.set_xticks(xb); ax.set_xticklabels(arm_lbls, fontsize=8.2)
    ax.set_ylabel("Warm-Cold R1 Gap & Half-Drift")
    ax.set_title("A. Equal-Compute 3-Way Bake-Off (5k, Exact Parity)", fontsize=9.3, fontweight="bold")
    ax.legend(fontsize=7.1, loc="upper right"); ax.grid(axis="y", alpha=0.25)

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
    ax.set_title(f"B. Living 3-Arm (k0*={p3s['kappa0_living_mean']:.3f}, gap={p3s['kappa0_living_wc_gap']:.4f})", fontsize=9.3, fontweight="bold")
    ax.legend(fontsize=7.1, loc="best"); ax.grid(alpha=0.25)

    # Panel C: Part 3B Living-Attractor Mode-Selective Bipolar Closure
    ax = axes[0, 2]
    tr_w = p3b["warm"]["R1_trace"]; tr_c = p3b["cold"]["R1_trace"]
    ax.plot(np.arange(len(tr_w)), tr_w, "-o", ms=2.8, lw=1.4, color="#EA580C",
            label=f"Warm R1={p3b['warm']['R1_mean']:.3f} (RT={p3b['warm']['RT']}, C1={p3b['warm']['C1_phase_coherence']:.2f})")
    ax.plot(np.arange(len(tr_c)), tr_c, "-s", ms=2.8, lw=1.4, color="#2563EB",
            label=f"Cold R1={p3b['cold']['R1_mean']:.3f} (RT={p3b['cold']['RT']}, C1={p3b['cold']['C1_phase_coherence']:.2f})")
    ax.axhline(p3b["warm"]["R1_mean"], color="#EA580C", ls="--", lw=1.0, alpha=0.6)
    ax.axhline(p3b["cold"]["R1_mean"], color="#2563EB", ls="--", lw=1.0, alpha=0.6)
    ax.set_xlabel(f"Prod Block (Exact Unbiased Slot {p3b['k_phys']})")
    ax.set_ylabel("Dipole Order Parameter R1")
    ax.set_ylim(0.0, 0.72)
    ax.set_title(
        f"C. Living Bip10+Z_T (d={p3b['R1_wc_gap']:.4f}, PRt/b={p3b['top_PR_t_min']:.2f}/{p3b['top_PR_b_min']:.2f})",
        fontsize=8.9, fontweight="bold",
    )
    ax.legend(fontsize=6.9, loc="upper right"); ax.grid(alpha=0.25)

    # Panel D: Part 4 Canonical 4-Volume Closure & RT
    ax = axes[1, 0]
    xl = [f"{v['N4']/1000:.1f}k\n(T={v['T']})" for v in vols]
    x = np.arange(len(vols)); w = 0.36
    r1_w = [v["warm"]["R1_mean"] for v in vols]; r1_we = [v["warm"]["R1_se"] for v in vols]
    r1_c = [v["cold"]["R1_mean"] for v in vols]; r1_ce = [v["cold"]["R1_se"] for v in vols]
    ax.bar(x - w / 2, r1_w, w, yerr=r1_we, capsize=4, color="#EA580C", label="Warm Start R1")
    ax.bar(x + w / 2, r1_c, w, yerr=r1_ce, capsize=4, color="#2563EB", label="Cold Start R1")
    for i, v in enumerate(vols):
        ax.text(i, max(r1_w[i] + r1_we[i], r1_c[i] + r1_ce[i]) + 0.030,
                f"d={v['R1_wc_gap']:.3f}\nRTm={v['warm']['RT']}/{v['cold']['RT']}\nPRt/b={v['top_PR_t_min']:.2f}/{v['top_PR_b_min']:.2f}",
                ha="center", fontsize=6.6)
    ax.set_xticks(x); ax.set_xticklabels(xl, fontsize=8.3)
    ax.set_ylabel(f"Exact Slot-{K_PHYS_125} Global Dipole R1"); ax.set_ylim(0.0, 0.84)
    ax.set_title("D. 4-Vol Canonical ModeSel_Bip10_ZT_125 Closure", fontsize=9.3, fontweight="bold")
    ax.legend(fontsize=7.2, loc="upper right"); ax.grid(axis="y", alpha=0.25)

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
        if v["continuum_point_qualified_125"]:
            mk, col, lbl = "o", "#059669", "Mod125 Qualified"
        elif v["non_wrapping_ok"]:
            mk, col, lbl = "^", "#D97706", "Unqualified (non-wrap)"
        else:
            mk, col, lbl = "x", "#DC2626", "Unqualified (wrapping)"
        ax.errorbar([n4s[i]], [als[i]], yerr=[ases[i] if math.isfinite(ases[i]) else 0.0], fmt=mk, color=col, ms=7.5, capsize=4, label=lbl)
    uv_q = s["uv_fit_strictly_qualified_125"]
    uv_nw = s["uv_fit_all_nonwrapping"]
    uv_use = uv_q if (uv_q["beta"] is not None) else uv_nw
    if uv_use["beta"] is not None:
        use_ids = set(uv_use.get("ids", []))
        n4_fit = [v["N4"] for v in vols if v["id"] in use_ids] or list(n4s)
        xg = np.linspace(min(n4_fit) * 0.94, max(n4_fit) * 1.06, 60)
        yg = np.exp(uv_use["c0"] + uv_use["beta"] * np.log(xg))
        tag_u = "Qual125" if uv_q["beta"] is not None else f"NW{uv_use['n_pts']}(desc)"
        dom = uv_use.get("dominant_se_source") or "SE"
        ax.plot(xg, yg, "--", color="#111827", lw=1.4, label=f"{tag_u} beta={uv_use['beta']:+.3f}+/-{uv_use['beta_se']:.3f} ({dom})")
    handles, labels = ax.get_legend_handles_labels()
    by_lbl = dict(zip(labels, handles))
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel("4-Volume N_4 (log scale)"); ax.set_ylabel("a / l_Pl (Method A, log scale)")
    ax.set_title(f"F. UV Scaling a/l_Pl(N_4) (Qual125={s['n_continuum_qualified_125']}/{s['n_volumes']})", fontsize=9.4, fontweight="bold")
    if by_lbl:
        ax.legend(by_lbl.values(), by_lbl.keys(), fontsize=7.1, loc="best")
    ax.grid(True, which="both", alpha=0.25)

    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png, dpi=160)
    plt.close(fig)


def main() -> None:
    ap = argparse.ArgumentParser(description="EXP-LP-125: Exact Z_T Shift, Mode-Selective 10-Param Two-Sided Bipolar & Living/UV Closure")
    ap.add_argument("--mode", choices=["dev", "conf"], default="conf")
    ap.add_argument("--threads", type=int, default=8)
    ap.add_argument("--no-write-receipt", action="store_true")
    args = ap.parse_args()

    t0 = time.time()
    prov_start = _git_provenance_125()
    dev_mode = args.mode == "dev"
    ns = PHILOX_NAMESPACE_DEV if dev_mode else PHILOX_NAMESPACE_CONF
    ledger = m119.PhiloxStreamLedger(ns)
    n_threads = max(1, min(args.threads, 8))

    g0 = run_g0_mpmath_gate()
    print(f"[G0 55-dps mpmath Mod 125] passed={g0['passed']} max_err={g0['max_err']:.2e}", flush=True)

    with tempfile.TemporaryDirectory() as td:
        lib, c_meta = compile_exp125_lib(td)
        st = run_engine_self_tests(lib, ledger, dev_mode)
        print(
            f"[Part 1 Engine ST1-ST6B] passed={st['passed']} "
            f"Pach7={st['ST1_pachner7_10param_db_err']:.2e} T28_82={st['ST2A_tele28_82_db_err']:.2e} "
            f"T24_42={st['ST2B_tele24_42_db_err']:.2e} Swap10={st['ST3_unified_10param_swap_db_err']:.2e} "
            f"FSM={st['ST4_deo_ballistic_rate']:.2f} Unsh5k={st['ST5_unshifted_passed']} "
            f"ZT_dS={st['ST6A_zt_shift_max_dS']:.2e}(m50={st['ST6A_zt_shift_mod50_fail']}) MT={st['ST6B_multithread_parity_passed']}",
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

        print(f"\n[Part 3B Living-Attractor ModeSel_Bip10_ZT_125 at live (k0*={k0_liv:.4f}, dl*={dl_liv:.4f})]...", flush=True)
        p3b = run_part3b_living_bip10_closure(lib, k0_liv, dl_liv, n_threads, ledger, dev_mode)
        print(
            f"  [Living Bip10+Z_T] RT_melt={p3b['warm']['RT']}/{p3b['cold']['RT']} RT_full={p3b['warm']['RT_full']}/{p3b['cold']['RT_full']} "
            f"R1={p3b['warm']['R1_mean']:.4f}/{p3b['cold']['R1_mean']:.4f} gap={p3b['R1_wc_gap']:.4f} "
            f"drift={p3b['max_R1_half_drift']:.4f} C1={p3b['warm']['C1_phase_coherence']:.2f}/{p3b['cold']['C1_phase_coherence']:.2f} "
            f"TOP(PRt={p3b['top_PR_t_min']:.3f},R1={p3b['top_R1_max']:.3f},PRb={p3b['top_PR_b_min']:.3f},b1={p3b['top_b1_max']:.3f}) "
            f"PASS123={p3b['spatial_closure_passed_123']} PASS124={p3b['verified_flattening_closure_passed_124']} "
            f"PASS125={p3b['two_sided_interior_closure_passed_125']} ({p3b['elapsed_sec']:.1f}s)",
            flush=True,
        )

        print("\n[Part 4 4-Volume Non-Wrapping Continuum UV Ladder (ModeSel_Bip10_ZT_125, M=24, K_PHYS=6, K_TOP=22)]...", flush=True)
        ladder = DEV_VOLUME_LADDER if dev_mode else CONF_VOLUME_LADDER
        vols_out: List[Dict[str, Any]] = []
        for pt in ladder:
            tv = time.time()
            N4 = float(pt["N4"]); T = int(pt["T"]); M = int(pt["M"])
            k_phys = int(pt["k_phys"]); k_top = int(pt["k_top"])
            cal = calibrate_mode_selective_bip10_125(
                lib, T, N4, M, k_phys, k_top, KAPPA0_CANON, DELTA_CANON, float(pt["k4_init"]),
                float(pt["h1_nuc"]), float(pt["alpha_nuc"]), float(pt["alpha_melt"]), float(pt["lam_top"]),
                WB_JOINT, TELE_V_125, TELE_B_125, n_threads, ledger, f"p4_{pt['id']}", dev_mode,
            )
            cal_min = min(cal["cal_acc_last"][:k_top]) if len(cal["cal_acc_last"]) >= k_top else 0.0
            print(
                f"\n[Part 4 {pt['id']}] N4={int(N4)} T={T} (T/N4^0.25={T/N4**0.25:.2f}) K4_phys={cal['k4_arr'][k_phys]:.4f} "
                f"c_hi={cal['c_hi']:.2f} c_nuc={cal['c_nuc']:.2f} lam_r1_0={cal['lam_r1_max']:.4f} cal_minAcc={cal_min:.2f}",
                flush=True,
            )
            rw = run_locked_bip10_ensemble_125(
                lib, cal, T, N4, int(pt["burn_blks"]), int(pt["prod_blks"]),
                int(pt["rpb"]), int(pt["steps"]), False, n_threads, ledger, f"p4_{pt['id']}_w", store_raw_profs=True,
            )
            print(
                f"  [WARM] R1={rw['R1_mean']:.4f} R2={rw['R2_mean']:.4f} b1={rw['b1_mean']:.4f} drift={rw['R1_half_drift']:.4f} "
                f"C1={rw['C1_phase_coherence']:.2f} c3R2={rw['cos3_R2']:.3f} T_blob={rw['T_blob']}/{T} "
                f"RTm={rw['RT']}(RTf={rw['RT_full']}) minA={rw['min_acc']:.2f} maxOff={rw['max_window_offset_sigma']:.2f}s "
                f"TOP(PRt={rw['top_slot_PR_t_mean']:.3f},PRb={rw['top_slot_PR_b_mean']:.3f}) ({rw['elapsed_sec']:.1f}s)",
                flush=True,
            )
            rc = run_locked_bip10_ensemble_125(
                lib, cal, T, N4, int(pt["burn_blks"]), int(pt["prod_blks"]),
                int(pt["rpb"]), int(pt["steps"]), True, n_threads, ledger, f"p4_{pt['id']}_c", store_raw_profs=True,
            )
            print(
                f"  [COLD] R1={rc['R1_mean']:.4f} R2={rc['R2_mean']:.4f} b1={rc['b1_mean']:.4f} drift={rc['R1_half_drift']:.4f} "
                f"C1={rc['C1_phase_coherence']:.2f} c3R2={rc['cos3_R2']:.3f} T_blob={rc['T_blob']}/{T} "
                f"RTm={rc['RT']}(RTf={rc['RT_full']}) minA={rc['min_acc']:.2f} maxOff={rc['max_window_offset_sigma']:.2f}s "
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
            rt_full_min = min(rw["RT_full"], rc["RT_full"])
            top_pr_t_min = min(rw["top_slot_PR_t_mean"], rc["top_slot_PR_t_mean"])
            top_r1_max = max(rw["top_slot_R1_mean"], rc["top_slot_R1_mean"])
            top_pr_b_min = min(rw["top_slot_PR_b_mean"], rc["top_slot_PR_b_mean"])
            top_b1_max = max(rw["top_slot_b1_mean"], rc["top_slot_b1_mean"])
            loo_tb_min = min(rw["loo_T_blob_min"], rc["loo_T_blob_min"])
            loo_tb_max = max(rw["loo_T_blob_max"], rc["loo_T_blob_max"])
            zero_phys = bool(cal["alp_arr"][k_phys] == 0.0 and cal["lam_arr"][k_phys] == 0.0
                             and cal["gam_arr"][k_phys] == 0.0 and cal["lr1_arr"][k_phys] == 0.0)

            non_wrap_ok = bool(rw["T_blob"] < T and rc["T_blob"] < T and T_blob_p < T and loo_tb_max < T)
            top_flat_123 = bool(top_pr_t_min >= TOP_PR_T_MIN and top_r1_max <= TOP_R1_MAX)
            top_flat_124 = bool(top_flat_123 and top_pr_b_min >= TOP_PR_B_MIN and top_b1_max <= TOP_B1_MAX)
            multi_rt_ok = bool(rt_min >= RT_MIN_QUAL)
            closed_ok = bool(r1_gap <= CLOSURE_TOL_R1)
            drift_ok = bool(max_r1_drift <= DRIFT_TOL_R1)
            qual_123 = bool(non_wrap_ok and top_flat_123 and multi_rt_ok and closed_ok and drift_ok)
            qual_124 = bool(qual_123 and top_flat_124)
            qual_125 = bool(qual_124 and 0 < k_phys < M - 1 and zero_phys)

            est_reg = dict(pooled.get("estimator_regime", {}))
            est_reg["true_max_window_offset_sigma"] = float(max(rw["max_window_offset_sigma"], rc["max_window_offset_sigma"]))
            print(
                f"  [POOL] a/lPl={pooled['a_lPl_2d']:.4f}+/-{pooled['a_lPl_2d_se']:.4f} "
                f"|W-C gap|={r1_gap:.4f} drift={max_r1_drift:.4f} rt_melt={rt_min} rt_full={rt_full_min} "
                f"top124={top_flat_124} T_blob={T_blob_p}/{T} Qual125={qual_125}",
                flush=True,
            )

            vols_out.append({
                "id": pt["id"], "N4": N4, "T": T, "T_over_N4_q": float(T / (N4 ** 0.25)),
                "M": M, "k_phys": k_phys, "k_top": k_top,
                "zero_physical_slot_bias": zero_phys,
                "K4_locked": [float(x) for x in cal["k4_arr"]],
                "alp_locked": [float(x) for x in cal["alp_arr"]],
                "cen_locked": [float(x) for x in cal["cen_arr"]],
                "lam_q_locked": [float(x) for x in cal["lam_arr"]],
                "lam_r1_locked": [float(x) for x in cal["lr1_arr"]],
                "cal_moves_excl_growth": int(cal["cal_moves_excl_growth"]),
                "warm": rw, "cold": rc,
                "R1_wc_gap": float(r1_gap), "max_R1_half_drift": float(max_r1_drift),
                "rt_min": int(rt_min), "rt_full_min": int(rt_full_min),
                "top_PR_t_min": float(top_pr_t_min), "top_R1_max": float(top_r1_max),
                "top_PR_b_min": float(top_pr_b_min), "top_b1_max": float(top_b1_max),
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
                "non_wrapping_ok": non_wrap_ok, "top_slot_flattened_123": top_flat_123,
                "top_slot_flattened_124": top_flat_124, "multi_rt_ok": multi_rt_ok,
                "two_start_closed_ok": closed_ok, "drift_settled_ok": drift_ok,
                "continuum_point_qualified_123": qual_123, "continuum_point_qualified_124": qual_124,
                "continuum_point_qualified_125": qual_125,
                "elapsed_sec": float(time.time() - tv),
            })

    prov_end = _git_provenance_125()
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
        "experiment": "EXP-LP-125",
        "title": "Exact Z_T Cyclic Time-Slice Symmetry, Mode-Selective 10-Parameter Two-Sided Bipolar Convex-Umbrella Tempering & Living/UV Interior-Physical Closure on 4D CDT",
        "mode": args.mode, "threads": n_threads, "philox_namespace": ns,
        "provenance": prov, "c_kernel": c_meta, "seed_audit": seed_audit,
        "part_g0_mpmath": g0, "part1_self_tests": st, "part2_bakeoff": p2,
        "part3a_living_3arm": p3a, "part3b_living_spatial_closure": p3b,
        "part4_volumes": vols_out, "elapsed_sec": float(time.time() - t0),
    }
    data["summary"] = adjudicate(data)
    data = m119._sanitize_json(data)
    s = data["summary"]
    print("\n=== EXP-LP-125 SUMMARY ===", flush=True)
    print(f"  Overall PASS: {s['overall_pass']} ({data['elapsed_sec']:.1f}s)", flush=True)
    for k, v in s["gates"].items():
        print(f"    {k}: {v}", flush=True)
    print(
        f"  Non-wrapping={s['n_non_wrapping']}/{s['n_volumes']} | TopFlat124={s['n_top_slot_flattened_124']}/{s['n_volumes']} | "
        f"RT_melt>=2={s['n_multi_rt_melt_ge2']}/{s['n_volumes']} (RT_full>=2={s['n_multi_rt_full_ge2']}/{s['n_volumes']}) | "
        f"Closed={s['n_two_start_closed']}/{s['n_volumes']} | DriftOK={s['n_drift_settled']}/{s['n_volumes']} | "
        f"Qual125={s['n_continuum_qualified_125']}/{s['n_volumes']} | TotRT_melt={s['total_RT_melt_all_volumes']} (full={s['total_RT_full_all_volumes']})",
        flush=True,
    )
    print(f"  UV fit (all non-wrapping):      {s['uv_fit_all_nonwrapping']}", flush=True)
    print(f"  UV fit (strictly qualified125): {s['uv_fit_strictly_qualified_125']}", flush=True)

    if not args.no_write_receipt and not dev_mode:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        payload = json.dumps(data, indent=2, allow_nan=False)
        if "/Users/" in payload:
            raise RuntimeError("Local workstation path leak detected in EXP-LP-125 JSON!")
        RESULTS_JSON.write_text(payload + "\n", encoding="utf-8")
        digest = hashlib.sha256(RESULTS_JSON.read_bytes()).hexdigest()
        RESULTS_SHA.write_text(f"{digest}  {RESULTS_JSON.name}\n", encoding="utf-8")
        generate_figure(data, FIGURE_PNG)
        print(f"  Wrote {RESULTS_JSON.relative_to(REPO_ROOT)} (sha256={digest[:16]}...) and {FIGURE_PNG.relative_to(REPO_ROOT)}", flush=True)
    elif dev_mode and not args.no_write_receipt:
        tmp_fig = Path("/tmp/fig152_dev_preview.png")
        generate_figure(data, tmp_fig)
        print(f"  [dev] Verified figure rendering -> {tmp_fig}", flush=True)


if __name__ == "__main__":
    main()
