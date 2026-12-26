#!/usr/bin/env python3
"""
EXP-LP-123 (Rung 2.26 / Target 3C-2 — 4D Spacetime Parseval Q_var-DEO, Non-Uniform Furnace-Plateau
Ballistic Tempering, 5-Gate Verified-Flattening UV Ladder & Living Joint Bare+Spatial Closure):

Lean 4 Companion:
  Foundation/Rung2_Matter_3D/FourDParsevalVarianceFlatteningDeoAndLivingGeometryClosureLaw.lean
  (Module 123, Parts 1-4; 5 registered nodes: 3 .mathematics + 2 .rooted `eft_interface_bridged`)

Core Paradigm:
  "No AI, No Neural Networks — All Physics, Mathematics, and Geometry — ALWAYS ON A LIVING LATTICE (dK/dt != 0)."

Scientific Structure (Virgin Confirmatory Namespace 0x21B0; Disjoint Dev Namespace 0x2190):
  - Allocator note: Inherited `PhiloxStreamLedger` (from `m119`) derives unique positive 31-bit
    SHA-256 stream keys (`& 0x7FFFFFFF`) passed into 64-bit C fields seeding `xoroshiro128+`.
  - Part G0: 55-digit mpmath verification of Module 123 Parts 1-3 (Parseval `Q_var` centered-variance
    & `PR_t` identities, O(1) Pachner & inter-slice teleport `dQ_var` + downhill flattening, `Fin 4`
    2-blob `R_1 = 0` evasion with `Q_var = (a - b)^2 > 0`, 6-param `qvarSwapDeltaS123` decomposition,
    antisymmetry & log-shifted DB, iterated `markovPow` furnace global balance, and 5-gate checks).
  - Part 1:  Live C99 engine self-tests (`ST1-ST4`):
             ST1: All 7 local Pachner moves (`cdt_audit_reversibility_db`) WITH `mu_qvar = 0.0025 > 0`;
             ST2: Strict inter-slice teleport `T_strict(28+82)` DB WITH `mu_qvar = 0.0025` AND `muca_gamma = 1.0`;
             ST3: Independent full-action 6-parameter `(k0, dl, K4, eps, V, mu_qvar)` swap DB AND
                  6-parameter `(k0, dl, K4, eps, V, muca_gamma)` swap DB;
             ST4: Live Furnace-Plateau DEO alternating-parity, half-trip rejection, and `1/2` ballistic FSM.
  - Part 2:  Directive #0 Equal-Compute 3-Way Algorithmic Bake-Off on `5k (T=36)` at 100% IDENTICAL
             total local MC moves per start (`3,600,000` moves/block across all 3 `M=16` arms):
             (1) `DEO_k0PT_122` (`EXP-LP-122` baseline control: `k0 in [2.20, 3.40]`, `mu_Q = 0`, `TELE = 20`);
             (2) `DEO_Qvar_Uniform` (uniform-step Parseval `Q_var`-DEO, `mu_Q in [0, 0.0025]`, `TELE = 100`);
             (3) `DEO_Qvar_Furnace` (100% 8-thread balanced 4-slot Furnace-Plateau `Q_var`-DEO:
                 slots `0..11` ramp `1,500` moves/rd, slots `12..15` plateau `4,500` moves/rd, `TELE = 100`).
  - Part 3:  Living `CliffordCLR` (`dK/dt != 0`) Joint Bare-Coupling + Spatial-Geometry Closure on `6.5k (T=38)`:
             - Part 3A: Strict 1:1 parity (`4/4/4` chains: `living_coupled`, `uncoupled_c1`, `frozen_null`),
               `24M` moves/chain, `TELE = 20`, 2-point epoch averaging — autonomously selecting `(kappa0*, Delta*)`.
             - Part 3B: Anchored live at `(kappa0*, Delta*)` measured in Part 3A (zero hardcoded couplings!),
               runs Locked Flat-Histogram `MUCA-DEO` (`M=16`, `gamma in [0, 1]`, `gamma_0 = 0` exact unbiased!)
               from Warm and Cold starts, testing `livingJointClosure123` (bare separation + spatial `R_1` closure!).
  - Part 4:  4-Volume Non-Wrapping Continuum UV Ladder (`5k, 6.5k, 9k, 12.5k`; `T = 36, 38, 42, 46`)
             at exact canonical `(2.20, 0.60, mu_0 = 0.0)` using 100%-balanced Furnace-Plateau Parseval
             `Q_var`-DEO (`M = 16`, `TELE = 100`), direct per-block top-slot flattening telemetry (`PR_t`,
             `R_1`, `R_2`, `r32`), compact raw per-block `int32` profile storage inside the primary JSON,
             strict 5-gate qualification `continuumPointQualified123`, and canonical minisuperspace `a/l_Pl`
             UV fits reporting explicit `(se_wls, se_loo, reported_se = max(se_wls, se_loo))`.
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

RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"
RESULTS_JSON = RESULTS_DIR / "exp_lp123_results.json"
RESULTS_SHA = RESULTS_DIR / "exp_lp123_results.json.sha256"
FIGURE_PNG = FIGURES_DIR / "fig150_exp_lp123_4d_parseval_qvar_furnace_deo_and_living_joint_closure.png"
R2_RESULTS_JSON = RESULTS_DIR / "exp_lp123_r2_remediation_results.json"
R2_RESULTS_SHA = RESULTS_DIR / "exp_lp123_r2_remediation_results.json.sha256"
R2_FIGURE_PNG = FIGURES_DIR / "fig150_r2_exp_lp123_remediated.png"
LEAN_MODULE_PATH = (
    REPO_ROOT / "Foundation/Rung2_Matter_3D/FourDParsevalVarianceFlatteningDeoAndLivingGeometryClosureLaw.lean"
)

# Virgin Rung 2.26 stream namespaces (verified disjoint across entire repository)
PHILOX_NAMESPACE_CONF = 0x21B0
PHILOX_NAMESPACE_DEV = 0x2190

KAPPA0_CANON = 2.20
DELTA_CANON = 0.60
KAPPA0_CTRL_122 = 3.40     # EXP-LP-122 Part 2 control upper endpoint
TELE_CTRL_122 = 20         # 2.0% strict teleport (EXP-LP-122 control & Part 3A Living)
TELE_QVAR = 100            # 10.0% strict inter-slice T_strict(28+82) for Q_var-DEO arms
TELE_MUCA = 150            # 15.0% strict inter-slice T_strict(28+82) for Part 3B Living MUCA-DEO
MUCA_NBINS = 64

# Strengthened 5-Gate Continuum Qualification Thresholds (Module 123 Part 3A)
CLOSURE_TOL_R1 = 0.06
DRIFT_TOL_R1 = 0.08
RT_MIN_QUAL = 2
TOP_PR_T_MIN = 0.85        # Runtime-verified all-harmonic top-slot flattening floor
TOP_R1_MAX = 0.12          # Runtime-verified top-slot 1st-harmonic ceiling
V3_BLOB_THRESH = 55.0

# Part 2 Equal-Compute 3-Way Bake-Off on 5k (T=36):
# Exact integer move parity across ALL 3 M=16 arms:
#   Uniform arms (DEO_k0PT_122, DEO_Qvar_Uniform): 16 slots * 150 rpb * 1,500 spr = 3,600,000 moves/block!
#   Furnace arm  (DEO_Qvar_Furnace):               (12*1,500 + 4*4,500) * 100 rpb = 36,000 * 100 = 3,600,000 moves/block!
BAKEOFF_CONF: Dict[str, Any] = {
    "id": "Bakeoff_5k", "N4": 5000.0, "T": 36, "M": 16,
    "mu_qvar_max": 0.0025, "kappa0_max_ctrl": KAPPA0_CTRL_122,
    "burn_blks": 8, "prod_blks": 20,
    "rpb_unif": 150, "spr_unif": 1500,
    "rpb_furn": 100, "spr_low": 1500, "spr_furn": 4500,
}
BAKEOFF_DEV: Dict[str, Any] = {
    "id": "Bakeoff_5k_dev", "N4": 5000.0, "T": 36, "M": 16,
    "mu_qvar_max": 0.0025, "kappa0_max_ctrl": KAPPA0_CTRL_122,
    "burn_blks": 3, "prod_blks": 8,
    "rpb_unif": 90, "spr_unif": 1000,   # 16 * 90 * 1000 = 1,440,000 moves/block
    "rpb_furn": 60, "spr_low": 1000, "spr_furn": 3000,  # (12*1000 + 4*3000) * 60 = 1,440,000 exact!
}

# Part 4 Non-Wrapping 4-Volume Continuum UV Ladder (T / N4^{1/4} in [4.23, 4.35])
# Sweet-Spot 100%-Balanced 4-Slot Furnace-Plateau Parseval Q_var-DEO (M=16: 4x3x1.5k + 4x1x4.5k = 4.5k/thread/rd)
CONF_VOLUME_LADDER: List[Dict[str, Any]] = [
    {"id": "V1_5k",    "N4": 5000.0,  "T": 36, "M": 16, "k4_init": 0.9140, "mu_max": 0.00250, "burn_blks": 14, "prod_blks": 28, "rpb": 140, "spr_low": 1500, "spr_furn": 4500},
    {"id": "V2_6p5k",  "N4": 6500.0,  "T": 38, "M": 16, "k4_init": 0.9150, "mu_max": 0.00195, "burn_blks": 14, "prod_blks": 28, "rpb": 140, "spr_low": 1500, "spr_furn": 4500},
    {"id": "V3_9k",    "N4": 9000.0,  "T": 42, "M": 16, "k4_init": 0.9163, "mu_max": 0.00125, "burn_blks": 14, "prod_blks": 28, "rpb": 140, "spr_low": 1500, "spr_furn": 4500},
    {"id": "V4_12p5k", "N4": 12500.0, "T": 46, "M": 16, "k4_init": 0.9175, "mu_max": 0.00085, "burn_blks": 14, "prod_blks": 28, "rpb": 140, "spr_low": 1500, "spr_furn": 4500},
]
DEV_VOLUME_LADDER: List[Dict[str, Any]] = [
    {"id": "V1_5k",    "N4": 5000.0,  "T": 36, "M": 16, "k4_init": 0.9140, "mu_max": 0.00250, "burn_blks": 4, "prod_blks": 10, "rpb": 60, "spr_low": 1200, "spr_furn": 3600},
    {"id": "V2_6p5k",  "N4": 6500.0,  "T": 38, "M": 16, "k4_init": 0.9150, "mu_max": 0.00195, "burn_blks": 4, "prod_blks": 10, "rpb": 60, "spr_low": 1200, "spr_furn": 3600},
]


def _git_provenance_123() -> Dict[str, Any]:
    def _cmd(argv: List[str]) -> str:
        try:
            return subprocess.check_output(argv, cwd=str(REPO_ROOT), text=True).strip()
        except Exception:
            return "unknown"

    head = _cmd(["git", "rev-parse", "HEAD"])
    branch = _cmd(["git", "rev-parse", "--abbrev-ref", "HEAD"])
    dirty = bool(_cmd(["git", "status", "--porcelain"]))
    return {
        "git_head_sha": head,
        "git_branch": branch,
        "git_dirty": dirty,
        "script_relpath": str(SCRIPT_PATH.relative_to(REPO_ROOT)),
        "script_sha256": hashlib.sha256(SCRIPT_PATH.read_bytes()).hexdigest(),
        "lean_module_relpath": str(LEAN_MODULE_PATH.relative_to(REPO_ROOT)),
        "lean_module_sha256": hashlib.sha256(LEAN_MODULE_PATH.read_bytes()).hexdigest()
        if LEAN_MODULE_PATH.exists()
        else None,
    }


def _fourier_profile_metrics(sv3: np.ndarray) -> Tuple[float, float, float, float]:
    """Return (R1, R2, R3, PR_t) directly from raw integer slice volume profile V_3(t)."""
    v = np.asarray(sv3, dtype=np.float64)
    T = len(v)
    tot = max(float(np.sum(v)), 1.0)
    ang = 2.0 * np.pi * np.arange(T, dtype=np.float64) / float(T)
    r1 = float(abs(np.sum(v * np.exp(1j * ang))) / tot)
    r2 = float(abs(np.sum(v * np.exp(2j * ang))) / tot)
    r3 = float(abs(np.sum(v * np.exp(3j * ang))) / tot)
    pr_t = float((tot * tot) / max(float(T) * float(np.sum(v * v)), 1.0))
    return r1, r2, r3, pr_t


def build_exp123_c_source() -> str:
    """Extends EXP-LP-122's exact C99 4D CDT engine with:
      1. Exact O(1) discrete Parseval profile-variance coupling `mu_qvar * Q_var(X)` where
         `Q_var(X) = sum_sl_v3_sq - N3_SL^2 / T` is wired into ALL 5 spatial-volume-changing moves
         (`28, 82, 46, 64, T_strict(28+82)`), total action, and scratch action verifier;
      2. 100% load-balanced non-uniform Furnace-Plateau DEO/SEO runner `cdt_furnace_qvar_deo_run_block_123`
         supporting arbitrary deterministic per-slot local step counts `slot_steps[k]` and explicit thread
         assignment `slot_tid[k]` across 6-parameter `(k0, dl, K4, eps, V, mu_qvar)` slots;
      3. Exact shared-`B_lock` `muca_gamma` DEO runner `cdt_muca_deo_run_block_123` for Part 3B Living-Attractor
         Flat-Histogram spatial closure;
      4. Independent live C99 full-action 6-parameter swap DB audits (`Q_var` and `MUCA`) and Furnace-DEO FSM test."""
    src = m122.build_exp122_c_source()

    old_f = "    int64_t tele_att, tele_acc;"
    new_f = "    int64_t tele_att, tele_acc;\n    double mu_qvar;"
    assert old_f in src
    src = src.replace(old_f, new_f, 1)

    old_i = "    m->tele_att = 0; m->tele_acc = 0;"
    new_i = "    m->tele_att = 0; m->tele_acc = 0;\n    m->mu_qvar = 0.0;"
    assert old_i in src
    src = src.replace(old_i, new_i, 1)

    old_eval = """static inline double cdt_eval_aux_from_r1(const CdtManifold *m, double r1_raw) {
    double u = 0.0;
    if (m->lam_r1 != 0.0) u -= m->lam_r1 * r1_raw;
    if (m->muca_gamma != 0.0 && m->muca_nbins > 0) u += m->muca_gamma * cdt_eval_muca_B(m, r1_raw);
    return u;
}"""
    new_eval = """static inline double cdt_get_qvar_exact(const CdtManifold *m) {
    double n3 = (double)m->N3_SL;
    return (double)m->sum_sl_v3_sq - (n3 * n3) / (double)m->T_slices;
}
static inline double cdt_eval_aux_from_r1(const CdtManifold *m, double r1_raw) {
    double u = 0.0;
    if (m->lam_r1 != 0.0) u -= m->lam_r1 * r1_raw;
    if (m->muca_gamma != 0.0 && m->muca_nbins > 0) u += m->muca_gamma * cdt_eval_muca_B(m, r1_raw);
    if (m->mu_qvar != 0.0) u += m->mu_qvar * cdt_get_qvar_exact(m);
    return u;
}"""
    assert old_eval in src
    src = src.replace(old_eval, new_eval, 1)

    old_d1 = """static inline double cdt_delta_r1_aux(const CdtManifold *m, int ts, double dV) {
    if (m->lam_r1 == 0.0 && (m->muca_gamma == 0.0 || m->muca_nbins <= 0)) return 0.0;
    double r_old = sqrt(m->r1_re * m->r1_re + m->r1_im * m->r1_im);
    double d_re = dV * m->cos_t[ts];
    double d_im = dV * m->sin_t[ts];
    double re2 = m->r1_re + d_re;
    double im2 = m->r1_im + d_im;
    double r_new = sqrt(re2 * re2 + im2 * im2);
    double dS = 0.0;
    if (m->lam_r1 != 0.0) {
        double den = r_new + r_old;
        double dr = (den > 0.0) ? ((d_re * (2.0 * m->r1_re + d_re) + d_im * (2.0 * m->r1_im + d_im)) / den) : 0.0;
        dS -= m->lam_r1 * dr;
    }
    if (m->muca_gamma != 0.0 && m->muca_nbins > 0) {
        dS += m->muca_gamma * (cdt_eval_muca_B(m, r_new) - cdt_eval_muca_B(m, r_old));
    }
    return dS;
}"""
    new_d1 = """static inline double cdt_delta_r1_aux(const CdtManifold *m, int ts, double dV) {
    if (m->lam_r1 == 0.0 && m->mu_qvar == 0.0 && (m->muca_gamma == 0.0 || m->muca_nbins <= 0)) return 0.0;
    double dS = 0.0;
    if (m->lam_r1 != 0.0 || (m->muca_gamma != 0.0 && m->muca_nbins > 0)) {
        double r_old = sqrt(m->r1_re * m->r1_re + m->r1_im * m->r1_im);
        double d_re = dV * m->cos_t[ts];
        double d_im = dV * m->sin_t[ts];
        double re2 = m->r1_re + d_re;
        double im2 = m->r1_im + d_im;
        double r_new = sqrt(re2 * re2 + im2 * im2);
        if (m->lam_r1 != 0.0) {
            double den = r_new + r_old;
            double dr = (den > 0.0) ? ((d_re * (2.0 * m->r1_re + d_re) + d_im * (2.0 * m->r1_im + d_im)) / den) : 0.0;
            dS -= m->lam_r1 * dr;
        }
        if (m->muca_gamma != 0.0 && m->muca_nbins > 0) {
            dS += m->muca_gamma * (cdt_eval_muca_B(m, r_new) - cdt_eval_muca_B(m, r_old));
        }
    }
    if (m->mu_qvar != 0.0) {
        double v_old = (double)m->slice_v3[ts];
        double n3_old = (double)m->N3_SL;
        double d_sum_sq = dV * (2.0 * v_old + dV);
        double d_n3_sq = dV * (2.0 * n3_old + dV);
        dS += m->mu_qvar * (d_sum_sq - d_n3_sq / (double)m->T_slices);
    }
    return dS;
}"""
    assert old_d1 in src
    src = src.replace(old_d1, new_d1, 1)

    old_d2 = """static inline double cdt_delta_r1_aux_pair(const CdtManifold *m, int ts_add, double dV_add, int ts_rem, double dV_rem) {
    if (m->lam_r1 == 0.0 && (m->muca_gamma == 0.0 || m->muca_nbins <= 0)) return 0.0;
    double r_old = sqrt(m->r1_re * m->r1_re + m->r1_im * m->r1_im);
    double d_re = dV_add * m->cos_t[ts_add] + dV_rem * m->cos_t[ts_rem];
    double d_im = dV_add * m->sin_t[ts_add] + dV_rem * m->sin_t[ts_rem];
    double re2 = m->r1_re + d_re;
    double im2 = m->r1_im + d_im;
    double r_new = sqrt(re2 * re2 + im2 * im2);
    double dS = 0.0;
    if (m->lam_r1 != 0.0) {
        double den = r_new + r_old;
        double dr = (den > 0.0) ? ((d_re * (2.0 * m->r1_re + d_re) + d_im * (2.0 * m->r1_im + d_im)) / den) : 0.0;
        dS -= m->lam_r1 * dr;
    }
    if (m->muca_gamma != 0.0 && m->muca_nbins > 0) {
        dS += m->muca_gamma * (cdt_eval_muca_B(m, r_new) - cdt_eval_muca_B(m, r_old));
    }
    return dS;
}"""
    new_d2 = """static inline double cdt_delta_r1_aux_pair(const CdtManifold *m, int ts_add, double dV_add, int ts_rem, double dV_rem) {
    if (m->lam_r1 == 0.0 && m->mu_qvar == 0.0 && (m->muca_gamma == 0.0 || m->muca_nbins <= 0)) return 0.0;
    double dS = 0.0;
    if (m->lam_r1 != 0.0 || (m->muca_gamma != 0.0 && m->muca_nbins > 0)) {
        double r_old = sqrt(m->r1_re * m->r1_re + m->r1_im * m->r1_im);
        double d_re = dV_add * m->cos_t[ts_add] + dV_rem * m->cos_t[ts_rem];
        double d_im = dV_add * m->sin_t[ts_add] + dV_rem * m->sin_t[ts_rem];
        double re2 = m->r1_re + d_re;
        double im2 = m->r1_im + d_im;
        double r_new = sqrt(re2 * re2 + im2 * im2);
        if (m->lam_r1 != 0.0) {
            double den = r_new + r_old;
            double dr = (den > 0.0) ? ((d_re * (2.0 * m->r1_re + d_re) + d_im * (2.0 * m->r1_im + d_im)) / den) : 0.0;
            dS -= m->lam_r1 * dr;
        }
        if (m->muca_gamma != 0.0 && m->muca_nbins > 0) {
            dS += m->muca_gamma * (cdt_eval_muca_B(m, r_new) - cdt_eval_muca_B(m, r_old));
        }
    }
    if (m->mu_qvar != 0.0) {
        double dN3 = dV_add + dV_rem;
        double d_sum_sq;
        if (ts_add == ts_rem) {
            double v_old = (double)m->slice_v3[ts_add];
            d_sum_sq = dN3 * (2.0 * v_old + dN3);
        } else {
            double va = (double)m->slice_v3[ts_add];
            double vr = (double)m->slice_v3[ts_rem];
            d_sum_sq = dV_add * (2.0 * va + dV_add) + dV_rem * (2.0 * vr + dV_rem);
        }
        double d_n3_sq = dN3 * (2.0 * (double)m->N3_SL + dN3);
        dS += m->mu_qvar * (d_sum_sq - d_n3_sq / (double)m->T_slices);
    }
    return dS;
}"""
    assert old_d2 in src
    src = src.replace(old_d2, new_d2, 1)

    extra_c = r"""
void cdt_set_mu_qvar(CdtManifold *m, double mu) { m->mu_qvar = mu; }
double cdt_get_qvar(const CdtManifold *m) { return cdt_get_qvar_exact(m); }

static inline double qvar_slot_action_123(
    const CdtManifold *m,
    double k0, double dl, double k4, double eps, double V, double mu_q
) {
    double d = (double)m->N4 - V;
    double s = -(k0 + 6.0 * dl) * (double)m->N0 + k4 * (double)m->N4 + dl * (double)m->N4_41 + eps * d * d;
    if (mu_q != 0.0) s += mu_q * cdt_get_qvar_exact(m);
    return s;
}

static void qvar_try_parity_sweep_123(
    CdtManifold **reps,
    const double *k0_arr, const double *dl_arr, const double *k4_arr,
    const double *eps_arr, const double *V_arr, const double *mu_arr,
    int M, int parity, uint64_t swap_rng[2], int *walker_id_at_slot,
    int64_t *swap_att, int64_t *swap_acc
) {
    for (int i = parity; i < M - 1; i += 2) {
        CdtManifold *ma = reps[i];
        CdtManifold *mb = reps[i + 1];
        double s_aa = qvar_slot_action_123(ma, k0_arr[i],     dl_arr[i],     k4_arr[i],     eps_arr[i],     V_arr[i],     mu_arr[i]);
        double s_bb = qvar_slot_action_123(mb, k0_arr[i + 1], dl_arr[i + 1], k4_arr[i + 1], eps_arr[i + 1], V_arr[i + 1], mu_arr[i + 1]);
        double s_ab = qvar_slot_action_123(ma, k0_arr[i + 1], dl_arr[i + 1], k4_arr[i + 1], eps_arr[i + 1], V_arr[i + 1], mu_arr[i + 1]);
        double s_ba = qvar_slot_action_123(mb, k0_arr[i],     dl_arr[i],     k4_arr[i],     eps_arr[i],     V_arr[i],     mu_arr[i]);
        double dS = (s_ab + s_ba) - (s_aa + s_bb);
        swap_att[i]++;
        if (dS <= 0.0 || xoro_uniform(swap_rng) < exp(-dS)) {
            reps[i] = mb; reps[i + 1] = ma;
            reps[i]->kappa0 = k0_arr[i]; reps[i]->delta = dl_arr[i];
            reps[i]->K4 = k4_arr[i]; reps[i]->eps_vol = eps_arr[i];
            reps[i]->target_N4_41 = V_arr[i]; reps[i]->mu_qvar = mu_arr[i];
            reps[i + 1]->kappa0 = k0_arr[i + 1]; reps[i + 1]->delta = dl_arr[i + 1];
            reps[i + 1]->K4 = k4_arr[i + 1]; reps[i + 1]->eps_vol = eps_arr[i + 1];
            reps[i + 1]->target_N4_41 = V_arr[i + 1]; reps[i + 1]->mu_qvar = mu_arr[i + 1];
            int tmp = walker_id_at_slot[i];
            walker_id_at_slot[i] = walker_id_at_slot[i + 1];
            walker_id_at_slot[i + 1] = tmp;
            swap_acc[i]++;
        }
    }
}

typedef struct {
    pthread_mutex_t mtx;
    pthread_cond_t cv_go, cv_done;
    int n_threads, epoch, done_cnt, stop;
    CdtManifold **reps;
    int M;
    const int *slot_steps;
    const int *slot_tid;
} FurnacePool123;

typedef struct { FurnacePool123 *pool; int tid; } FurnaceWorkerArg123;

static void *furnace_pool_worker_123(void *arg) {
    FurnaceWorkerArg123 *wa = (FurnaceWorkerArg123 *)arg;
    FurnacePool123 *p = wa->pool;
    int tid = wa->tid, my_ep = 0;
    for (;;) {
        pthread_mutex_lock(&p->mtx);
        while (p->epoch == my_ep && !p->stop) pthread_cond_wait(&p->cv_go, &p->mtx);
        if (p->stop) { pthread_mutex_unlock(&p->mtx); break; }
        my_ep = p->epoch;
        pthread_mutex_unlock(&p->mtx);
        for (int i = 0; i < p->M; i++) {
            if (p->slot_tid[i] == tid && p->slot_steps[i] > 0) {
                cdt_step_n(p->reps[i], p->slot_steps[i]);
            }
        }
        pthread_mutex_lock(&p->mtx);
        p->done_cnt++;
        if (p->done_cnt == p->n_threads) pthread_cond_signal(&p->cv_done);
        pthread_mutex_unlock(&p->mtx);
    }
    return NULL;
}

int cdt_furnace_qvar_deo_run_block_123(
    CdtManifold **reps,
    const double *k0_arr, const double *dl_arr, const double *k4_arr,
    const double *eps_arr, const double *V_arr, const double *mu_arr,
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
        reps[i]->K4 = k4_arr[i]; reps[i]->eps_vol = eps_arr[i];
        reps[i]->target_N4_41 = V_arr[i]; reps[i]->mu_qvar = mu_arr[i];
        reps[i]->lam_r1 = 0.0; reps[i]->muca_gamma = 0.0;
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
        pool.reps = reps; pool.M = M; pool.slot_steps = slot_steps; pool.slot_tid = slot_tid;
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
        qvar_try_parity_sweep_123(
            reps, k0_arr, dl_arr, k4_arr, eps_arr, V_arr, mu_arr, M, parity,
            swap_rng, walker_id_at_slot, swap_att, swap_acc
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

static inline double muca_slot_action_123(
    const CdtManifold *m,
    double k0, double dl, double k4, double eps, double V,
    double gam, double scale, int nbins, const double *B_tab
) {
    double d = (double)m->N4 - V;
    double s = -(k0 + 6.0 * dl) * (double)m->N0 + k4 * (double)m->N4 + dl * (double)m->N4_41 + eps * d * d;
    if (gam != 0.0 && nbins > 0 && B_tab != NULL) {
        s += gam * cdt_eval_muca_B_raw(B_tab, nbins, scale, cdt_get_r1_exact(m));
    }
    return s;
}

static void muca_try_parity_sweep_123(
    CdtManifold **reps,
    const double *k0_arr, const double *dl_arr, const double *k4_arr,
    const double *eps_arr, const double *V_arr, const double *gam_arr,
    double scale, int nbins, const double *B_shared,
    int M, int parity, uint64_t swap_rng[2], int *walker_id_at_slot,
    int64_t *swap_att, int64_t *swap_acc
) {
    for (int i = parity; i < M - 1; i += 2) {
        CdtManifold *ma = reps[i];
        CdtManifold *mb = reps[i + 1];
        double s_aa = muca_slot_action_123(ma, k0_arr[i],     dl_arr[i],     k4_arr[i],     eps_arr[i],     V_arr[i],     gam_arr[i],     scale, nbins, B_shared);
        double s_bb = muca_slot_action_123(mb, k0_arr[i + 1], dl_arr[i + 1], k4_arr[i + 1], eps_arr[i + 1], V_arr[i + 1], gam_arr[i + 1], scale, nbins, B_shared);
        double s_ab = muca_slot_action_123(ma, k0_arr[i + 1], dl_arr[i + 1], k4_arr[i + 1], eps_arr[i + 1], V_arr[i + 1], gam_arr[i + 1], scale, nbins, B_shared);
        double s_ba = muca_slot_action_123(mb, k0_arr[i],     dl_arr[i],     k4_arr[i],     eps_arr[i],     V_arr[i],     gam_arr[i],     scale, nbins, B_shared);
        double dS = (s_ab + s_ba) - (s_aa + s_bb);
        swap_att[i]++;
        if (dS <= 0.0 || xoro_uniform(swap_rng) < exp(-dS)) {
            reps[i] = mb; reps[i + 1] = ma;
            reps[i]->kappa0 = k0_arr[i]; reps[i]->delta = dl_arr[i];
            reps[i]->K4 = k4_arr[i]; reps[i]->eps_vol = eps_arr[i]; reps[i]->target_N4_41 = V_arr[i];
            reps[i]->muca_gamma = gam_arr[i]; reps[i]->muca_scale = scale; reps[i]->muca_nbins = nbins;
            reps[i + 1]->kappa0 = k0_arr[i + 1]; reps[i + 1]->delta = dl_arr[i + 1];
            reps[i + 1]->K4 = k4_arr[i + 1]; reps[i + 1]->eps_vol = eps_arr[i + 1]; reps[i + 1]->target_N4_41 = V_arr[i + 1];
            reps[i + 1]->muca_gamma = gam_arr[i + 1]; reps[i + 1]->muca_scale = scale; reps[i + 1]->muca_nbins = nbins;
            int tmp = walker_id_at_slot[i];
            walker_id_at_slot[i] = walker_id_at_slot[i + 1];
            walker_id_at_slot[i + 1] = tmp;
            swap_acc[i]++;
        }
    }
}

int cdt_muca_deo_run_block_123(
    CdtManifold **reps,
    const double *k0_arr, const double *dl_arr, const double *k4_arr,
    const double *eps_arr, const double *V_arr, const double *gam_arr,
    double scale, int nbins, const double *B_shared,
    int M, int n_threads, int n_swap_rounds, int steps_per_round,
    int do_swaps, int swap_mode, int *parity_state,
    uint64_t swap_rng[2], int *walker_id_at_slot, int *walker_state,
    int *walker_min_slot, int *walker_max_slot,
    int64_t *swap_att, int64_t *swap_acc
) {
    if (n_threads < 1) n_threads = 1;
    if (n_threads > VPT_MAX_THREADS) n_threads = VPT_MAX_THREADS;
    if (n_threads > M) n_threads = M;
    for (int i = 0; i < M; i++) {
        reps[i]->kappa0 = k0_arr[i]; reps[i]->delta = dl_arr[i];
        reps[i]->K4 = k4_arr[i]; reps[i]->eps_vol = eps_arr[i]; reps[i]->target_N4_41 = V_arr[i];
        reps[i]->lam_r1 = 0.0; reps[i]->mu_qvar = 0.0;
        cdt_set_muca(reps[i], gam_arr[i], scale, nbins, B_shared);
    }
    VptPool pool;
    pthread_mutex_init(&pool.mtx, NULL);
    pthread_cond_init(&pool.cv_go, NULL);
    pthread_cond_init(&pool.cv_done, NULL);
    pool.n_threads = n_threads; pool.epoch = 0; pool.done_cnt = 0; pool.stop = 0;
    pool.reps = reps; pool.M = M; pool.n_steps = steps_per_round;
    pthread_t th[VPT_MAX_THREADS];
    VptWorkerArg wargs[VPT_MAX_THREADS];
    for (int t = 0; t < n_threads; t++) {
        wargs[t].pool = &pool; wargs[t].tid = t;
        pthread_create(&th[t], NULL, vpt_pool_worker, &wargs[t]);
    }
    int rt_inc = 0;
    for (int rd = 0; rd < n_swap_rounds; rd++) {
        if (steps_per_round > 0) {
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
        muca_try_parity_sweep_123(
            reps, k0_arr, dl_arr, k4_arr, eps_arr, V_arr, gam_arr,
            scale, nbins, B_shared, M, parity,
            swap_rng, walker_id_at_slot, swap_att, swap_acc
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
    pthread_mutex_lock(&pool.mtx);
    pool.stop = 1; pthread_cond_broadcast(&pool.cv_go);
    pthread_mutex_unlock(&pool.mtx);
    for (int t = 0; t < n_threads; t++) pthread_join(th[t], NULL);
    pthread_mutex_destroy(&pool.mtx); pthread_cond_destroy(&pool.cv_go); pthread_cond_destroy(&pool.cv_done);
    for (int i = 0; i < M; i++) cdt_sync_r1(reps[i]);
    return rt_inc;
}

void cdt_audit_qvar_swap_db_123(
    const CdtManifold *ma, const CdtManifold *mb,
    double k0a, double dla, double k4a, double epsa, double Va, double mua,
    double k0b, double dlb, double k4b, double epsb, double Vb, double mub,
    double *out_max_err
) {
    double s_aa = qvar_slot_action_123(ma, k0a, dla, k4a, epsa, Va, mua);
    double s_bb = qvar_slot_action_123(mb, k0b, dlb, k4b, epsb, Vb, mub);
    double s_ab = qvar_slot_action_123(ma, k0b, dlb, k4b, epsb, Vb, mub);
    double s_ba = qvar_slot_action_123(mb, k0a, dla, k4a, epsa, Va, mua);
    double dS_fwd = (s_ab + s_ba) - (s_aa + s_bb);

    /* Independent recomputation directly from slice_v3[] and raw counts */
    double qa = 0.0, qb = 0.0;
    for (int t = 0; t < ma->T_slices; t++) qa += (double)ma->slice_v3[t] * (double)ma->slice_v3[t];
    qa -= ((double)ma->N3_SL * (double)ma->N3_SL) / (double)ma->T_slices;
    for (int t = 0; t < mb->T_slices; t++) qb += (double)mb->slice_v3[t] * (double)mb->slice_v3[t];
    qb -= ((double)mb->N3_SL * (double)mb->N3_SL) / (double)mb->T_slices;

    double da_a = (double)ma->N4 - Va, db_b = (double)mb->N4 - Vb;
    double da_b = (double)ma->N4 - Vb, db_a = (double)mb->N4 - Va;
    double ind_aa = -(k0a + 6.0*dla)*(double)ma->N0 + k4a*(double)ma->N4 + dla*(double)ma->N4_41 + epsa*da_a*da_a + mua*qa;
    double ind_bb = -(k0b + 6.0*dlb)*(double)mb->N0 + k4b*(double)mb->N4 + dlb*(double)mb->N4_41 + epsb*db_b*db_b + mub*qb;
    double ind_ab = -(k0b + 6.0*dlb)*(double)ma->N0 + k4b*(double)ma->N4 + dlb*(double)ma->N4_41 + epsb*da_b*da_b + mub*qa;
    double ind_ba = -(k0a + 6.0*dla)*(double)mb->N0 + k4a*(double)mb->N4 + dla*(double)mb->N4_41 + epsa*db_a*db_a + mua*qb;
    double dS_rev = (ind_aa + ind_bb) - (ind_ab + ind_ba);
    double S_ref = ((ind_aa + ind_bb) < (ind_ab + ind_ba)) ? (ind_aa + ind_bb) : (ind_ab + ind_ba);
    double p_fwd = (dS_fwd <= 0.0) ? 1.0 : exp(-dS_fwd);
    double p_rev = (dS_rev <= 0.0) ? 1.0 : exp(-dS_rev);
    double lhs = exp(-((ind_aa + ind_bb) - S_ref)) * p_fwd;
    double rhs = exp(-((ind_ab + ind_ba) - S_ref)) * p_rev;
    *out_max_err = fabs(lhs - rhs);
}

void cdt_audit_muca_swap_db_123(
    const CdtManifold *ma, const CdtManifold *mb,
    double k0a, double dla, double k4a, double epsa, double Va, double gama,
    double k0b, double dlb, double k4b, double epsb, double Vb, double gamb,
    double scale, int nbins, const double *B_shared,
    double *out_max_err
) {
    double s_aa = muca_slot_action_123(ma, k0a, dla, k4a, epsa, Va, gama, scale, nbins, B_shared);
    double s_bb = muca_slot_action_123(mb, k0b, dlb, k4b, epsb, Vb, gamb, scale, nbins, B_shared);
    double s_ab = muca_slot_action_123(ma, k0b, dlb, k4b, epsb, Vb, gamb, scale, nbins, B_shared);
    double s_ba = muca_slot_action_123(mb, k0a, dla, k4a, epsa, Va, gama, scale, nbins, B_shared);
    double dS_fwd = (s_ab + s_ba) - (s_aa + s_bb);

    /* Independent recomputation of raw R_1 and B(R_1) directly from slice_v3[] and cos_t/sin_t */
    double re_a = 0.0, im_a = 0.0, re_b = 0.0, im_b = 0.0;
    for (int t = 0; t < ma->T_slices; t++) {
        re_a += (double)ma->slice_v3[t] * ma->cos_t[t];
        im_a += (double)ma->slice_v3[t] * ma->sin_t[t];
    }
    for (int t = 0; t < mb->T_slices; t++) {
        re_b += (double)mb->slice_v3[t] * mb->cos_t[t];
        im_b += (double)mb->slice_v3[t] * mb->sin_t[t];
    }
    double r1_a = sqrt(re_a * re_a + im_a * im_a);
    double r1_b = sqrt(re_b * re_b + im_b * im_b);
    double ba_val = 0.0, bb_val = 0.0;
    if (nbins > 0 && B_shared != NULL && scale > 0.0) {
        double ua = r1_a / scale; if (ua < 0.0) ua = 0.0; if (ua > 1.0) ua = 1.0;
        double xa = ua * (double)nbins; int ia = (int)xa;
        if (ia >= nbins) ba_val = B_shared[nbins];
        else { double fa = xa - (double)ia; ba_val = (1.0 - fa) * B_shared[ia] + fa * B_shared[ia + 1]; }
        double ub = r1_b / scale; if (ub < 0.0) ub = 0.0; if (ub > 1.0) ub = 1.0;
        double xb = ub * (double)nbins; int ib = (int)xb;
        if (ib >= nbins) bb_val = B_shared[nbins];
        else { double fb = xb - (double)ib; bb_val = (1.0 - fb) * B_shared[ib] + fb * B_shared[ib + 1]; }
    }
    double da_a = (double)ma->N4 - Va, db_b = (double)mb->N4 - Vb;
    double da_b = (double)ma->N4 - Vb, db_a = (double)mb->N4 - Va;
    double ind_aa = -(k0a + 6.0*dla)*(double)ma->N0 + k4a*(double)ma->N4 + dla*(double)ma->N4_41 + epsa*da_a*da_a + gama*ba_val;
    double ind_bb = -(k0b + 6.0*dlb)*(double)mb->N0 + k4b*(double)mb->N4 + dlb*(double)mb->N4_41 + epsb*db_b*db_b + gamb*bb_val;
    double ind_ab = -(k0b + 6.0*dlb)*(double)ma->N0 + k4b*(double)ma->N4 + dlb*(double)ma->N4_41 + epsb*da_b*da_b + gamb*ba_val;
    double ind_ba = -(k0a + 6.0*dla)*(double)mb->N0 + k4a*(double)mb->N4 + dla*(double)mb->N4_41 + epsa*db_a*db_a + gama*bb_val;
    double dS_rev = (ind_aa + ind_bb) - (ind_ab + ind_ba);
    double S_ref = ((ind_aa + ind_bb) < (ind_ab + ind_ba)) ? (ind_aa + ind_bb) : (ind_ab + ind_ba);
    double p_fwd = (dS_fwd <= 0.0) ? 1.0 : exp(-dS_fwd);
    double p_rev = (dS_rev <= 0.0) ? 1.0 : exp(-dS_rev);
    double lhs = exp(-((ind_aa + ind_bb) - S_ref)) * p_fwd;
    double rhs = exp(-((ind_ab + ind_ba) - S_ref)) * p_rev;
    *out_max_err = fabs(lhs - rhs);
}

void cdt_audit_furnace_deo_fsm_123(
    CdtManifold **reps4,
    int *out_rt_after_3, int *out_w0_slot_after_3, int *out_parity_after_3,
    int *out_rt_next_4, int *out_rt_next_40, int *out_parity_end
) {
    double k0[4] = {2.2, 2.2, 2.2, 2.2}, dl[4] = {0.6, 0.6, 0.6, 0.6};
    double k4[4] = {0.916, 0.916, 0.916, 0.916}, ep[4] = {1e-5, 1e-5, 1e-5, 1e-5};
    double V[4]  = {2000.0, 2000.0, 2000.0, 2000.0}, mu[4] = {0.0, 0.0, 0.0, 0.0};
    int st0[4] = {0, 0, 0, 0}, tid0[4] = {0, 0, 1, 1};
    uint64_t srng[2] = {0x123456789ABCDEF0ULL, 0xFEDCBA9876543211ULL};
    int wid[4] = {0, 1, 2, 3}, ws[4] = {1, 0, 0, 0};
    int wmin[4] = {0, 1, 2, 3}, wmax[4] = {0, 1, 2, 3};
    int64_t satt[3] = {0, 0, 0}, sacc[3] = {0, 0, 0};
    int parity = 0;

    int rt3 = cdt_furnace_qvar_deo_run_block_123(
        reps4, k0, dl, k4, ep, V, mu, st0, tid0, 4, 2, 3, 1, 1, &parity, srng, wid, ws, wmin, wmax, satt, sacc
    );
    int w0_pos = -1;
    for (int sl = 0; sl < 4; sl++) if (wid[sl] == 0) w0_pos = sl;
    *out_rt_after_3 = rt3; *out_w0_slot_after_3 = w0_pos; *out_parity_after_3 = parity;

    int rt4 = cdt_furnace_qvar_deo_run_block_123(
        reps4, k0, dl, k4, ep, V, mu, st0, tid0, 4, 2, 4, 1, 1, &parity, srng, wid, ws, wmin, wmax, satt, sacc
    );
    *out_rt_next_4 = rt4;

    (void)cdt_furnace_qvar_deo_run_block_123(
        reps4, k0, dl, k4, ep, V, mu, st0, tid0, 4, 2, 1, 1, 1, &parity, srng, wid, ws, wmin, wmax, satt, sacc
    );
    int rt40 = cdt_furnace_qvar_deo_run_block_123(
        reps4, k0, dl, k4, ep, V, mu, st0, tid0, 4, 2, 40, 1, 1, &parity, srng, wid, ws, wmin, wmax, satt, sacc
    );
    *out_rt_next_40 = rt40; *out_parity_end = parity;
}
"""
    return src + "\n" + extra_c


def compile_exp123_lib(td: str) -> Tuple[ctypes.CDLL, Dict[str, Any]]:
    src = build_exp123_c_source()
    cp = Path(td) / "exp123.c"
    sp = Path(td) / "exp123.so"
    cp.write_text(src, encoding="utf-8")
    subprocess.check_call(
        ["cc", "-O3", "-mcpu=native", "-shared", "-fPIC", str(cp), "-o", str(sp), "-lm", "-lpthread"]
    )
    lib = m078.load_c_lib(str(sp))
    lib.cdt_set_lam_r1.argtypes = [ctypes.c_void_p, ctypes.c_double]
    lib.cdt_set_mu_qvar.argtypes = [ctypes.c_void_p, ctypes.c_double]
    lib.cdt_get_qvar.argtypes = [ctypes.c_void_p]; lib.cdt_get_qvar.restype = ctypes.c_double
    lib.cdt_get_r1_exact.argtypes = [ctypes.c_void_p]; lib.cdt_get_r1_exact.restype = ctypes.c_double
    lib.cdt_sync_r1.argtypes = [ctypes.c_void_p]
    lib.cdt_r1_sync_err.argtypes = [ctypes.c_void_p]; lib.cdt_r1_sync_err.restype = ctypes.c_double
    lib.cdt_set_teleport.argtypes = [ctypes.c_void_p, ctypes.c_int]
    lib.cdt_set_muca.argtypes = [ctypes.c_void_p, ctypes.c_double, ctypes.c_double, ctypes.c_int, ctypes.POINTER(ctypes.c_double)]
    lib.cdt_get_tele_stats.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_int64), ctypes.POINTER(ctypes.c_int64)]
    lib.cdt_audit_teleport_db.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int)]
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
    lib.cdt_muca_deo_run_block_123.argtypes = [
        ctypes.POINTER(ctypes.c_void_p),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.c_double, ctypes.c_int, ctypes.POINTER(ctypes.c_double),
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
        ctypes.c_int, ctypes.c_int, ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_uint64), ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_int64), ctypes.POINTER(ctypes.c_int64),
    ]
    lib.cdt_muca_deo_run_block_123.restype = ctypes.c_int
    lib.cdt_audit_qvar_swap_db_123.argtypes = [
        ctypes.c_void_p, ctypes.c_void_p,
        ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.POINTER(ctypes.c_double),
    ]
    lib.cdt_audit_muca_swap_db_123.argtypes = [
        ctypes.c_void_p, ctypes.c_void_p,
        ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_int, ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_double),
    ]
    lib.cdt_audit_furnace_deo_fsm_123.argtypes = [
        ctypes.POINTER(ctypes.c_void_p),
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
    ]
    return lib, {"c_source_sha256": hashlib.sha256(src.encode("utf-8")).hexdigest()}


def run_g0_mpmath_gate() -> Dict[str, Any]:
    """55-digit mpmath verification of Module 123 Parts 1-3."""
    mp.mp.dps = 55

    # 1A: Parseval centered variance & PR_t identity on non-uniform 6-slice profile
    V = [mp.mpf(x) for x in (14, 22, 65, 98, 41, 18)]
    T = len(V)
    S = sum(V)
    mean_V = S / T
    Q_def = sum(v * v for v in V) - S * S / T
    Q_cen = sum((v - mean_V) ** 2 for v in V)
    pr_def = (S * S) / (T * sum(v * v for v in V))
    pr_form = mp.mpf(1) / (1 + T * Q_def / (S * S))

    # 1B: Single-slice Pachner update + strict inter-slice teleport update
    ts, dV = 2, mp.mpf(3)
    Vp = list(V); Vp[ts] += dV
    Qp = sum(v * v for v in Vp) - sum(Vp) ** 2 / T
    dQ_pach_err = abs((Qp - Q_def) - (dV * (2 * V[ts] + dV) - dV * (2 * S + dV) / T))

    ts_add, ts_rem = 0, 3
    Vt = list(V); Vt[ts_add] += dV; Vt[ts_rem] -= dV
    Qt = sum(v * v for v in Vt) - sum(Vt) ** 2 / T
    dQ_tele_form = 2 * dV * (V[ts_add] - V[ts_rem] + dV)
    dQ_tele_err = abs((Qt - Q_def) - dQ_tele_form)
    tele_downhill_ok = bool(dQ_tele_form < 0)

    # 1C: Fin 4 antipodal 2-blob R1 = 0 evasion witness with Q_var = (a - b)^2 > 0
    a, b = mp.mpf("95"), mp.mpf("15")
    V4 = [a, b, a, b]
    r1_re4 = V4[0] - V4[2]
    r1_im4 = V4[1] - V4[3]
    Q4 = sum(v * v for v in V4) - sum(V4) ** 2 / 4
    twoblob_err = abs(Q4 - (a - b) ** 2) + abs(r1_re4) + abs(r1_im4)

    # 2A/2B: 6-parameter Q_var action, mu=0 reduction, bilinear swap & log-shifted DB
    def act6(k0, k4, dl, ep, Vt_, mu, n0, n41, n32, Q):
        n4 = n41 + n32
        return -(k0 + 6 * dl) * n0 + k4 * n4 + dl * n41 + ep * (n4 - Vt_) ** 2 + mu * Q

    k0a, k4a, dla, epa, Va, mua = mp.mpf("2.2"), mp.mpf("0.9165"), mp.mpf("0.60"), mp.mpf("2.8e-5"), mp.mpf("5000"), mp.mpf("0.0")
    k0b, k4b, dlb, epb, Vb, mub = mp.mpf("2.2"), mp.mpf("0.9140"), mp.mpf("0.60"), mp.mpf("2.8e-5"), mp.mpf("5000"), mp.mpf("0.0022")
    n0A, n41A, n32A, QA = mp.mpf("495"), mp.mpf("2390"), mp.mpf("2615"), mp.mpf("41200")
    n0B, n41B, n32B, QB = mp.mpf("502"), mp.mpf("2380"), mp.mpf("2625"), mp.mpf("2850")
    Saa = act6(k0a, k4a, dla, epa, Va, mua, n0A, n41A, n32A, QA)
    Sbb = act6(k0b, k4b, dlb, epb, Vb, mub, n0B, n41B, n32B, QB)
    Sab = act6(k0b, k4b, dlb, epb, Vb, mub, n0A, n41A, n32A, QA)
    Sba = act6(k0a, k4a, dla, epa, Va, mua, n0B, n41B, n32B, QB)
    dS_fwd = (Sab + Sba) - (Saa + Sbb)
    dS_rev = (Saa + Sbb) - (Sab + Sba)
    S_ref = min(Saa + Sbb, Sab + Sba)
    db_lhs = mp.exp(-((Saa + Sbb) - S_ref)) * min(mp.mpf(1), mp.exp(-dS_fwd))
    db_rhs = mp.exp(-((Sab + Sba) - S_ref)) * min(mp.mpf(1), mp.exp(-dS_rev))
    swap6_db_err = abs(db_lhs - db_rhs)

    # 2C: Iterated markovPow K^3 global balance on Fin 3
    K_loc = [
        [mp.mpf("0.6"), mp.mpf("0.3"), mp.mpf("0.1")],
        [mp.mpf("0.3"), mp.mpf("0.5"), mp.mpf("0.2")],
        [mp.mpf("0.1"), mp.mpf("0.2"), mp.mpf("0.7")],
    ]
    def mmul(A, B):
        return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    K3 = mmul(mmul(K_loc, K_loc), K_loc)
    PE = [[mp.mpf(0), mp.mpf(1), mp.mpf(0)], [mp.mpf(1), mp.mpf(0), mp.mpf(0)], [mp.mpf(0), mp.mpf(0), mp.mpf(1)]]
    PO = [[mp.mpf(1), mp.mpf(0), mp.mpf(0)], [mp.mpf(0), mp.mpf(0), mp.mpf(1)], [mp.mpf(0), mp.mpf(1), mp.mpf(0)]]
    P_furn = mmul(mmul(mmul(K3, PE), K3), PO)
    u = [mp.mpf(1) / 3] * 3
    furn_gb_err = max(abs(sum(u[i] * P_furn[i][j] for i in range(3)) - u[j]) for j in range(3))

    # 3A: Explicit 5-gate continuumPointQualified123 witness checks (pass + unflattened top rejection)
    def qual5_check(t_blob, T_, top_prt, top_r1, rt_min_, r1_gap_, drift_):
        return bool(
            t_blob < T_
            and top_prt >= TOP_PR_T_MIN
            and top_r1 <= TOP_R1_MAX
            and rt_min_ >= RT_MIN_QUAL
            and r1_gap_ <= CLOSURE_TOL_R1
            and drift_ <= DRIFT_TOL_R1
        )
    five_gate_witness_ok = bool(
        qual5_check(9, 36, 0.89, 0.07, 4, 0.04, 0.05)
        and (not qual5_check(36, 36, 0.89, 0.07, 4, 0.04, 0.05))
        and (not qual5_check(9, 36, 0.59, 0.24, 4, 0.04, 0.05))
        and (not qual5_check(9, 36, 0.89, 0.07, 1, 0.04, 0.05))
        and (not qual5_check(9, 36, 0.89, 0.07, 4, 0.07, 0.05))
        and (not qual5_check(9, 36, 0.89, 0.07, 4, 0.04, 0.09))
    )

    errs = {
        "parseval_Q_var_centered_identity": float(abs(Q_def - Q_cen)),
        "parseval_PR_t_exact_formula": float(abs(pr_def - pr_form)),
        "single_slice_pachner_dQ_var": float(dQ_pach_err),
        "inter_slice_teleport_dQ_var": float(dQ_tele_err),
        "inter_slice_teleport_downhill": 0.0 if tele_downhill_ok else 1.0,
        "twoblob_R1_zero_Qvar_pos": float(twoblob_err),
        "six_param_qvar_swap_db": float(swap6_db_err),
        "furnace_pow3_deo_global_balance": float(furn_gb_err),
        "five_gate_qualification_witnesses": 0.0 if five_gate_witness_ok else 1.0,
    }
    max_err = max(errs.values())
    return {"dps": 55, "errors": errs, "max_err": max_err, "passed": bool(max_err < 1e-45)}


def run_engine_self_tests(lib: ctypes.CDLL, ledger: m119.PhiloxStreamLedger) -> Dict[str, Any]:
    # ST1: All 7 local Pachner moves reversibility + DB + zero drift WITH mu_qvar = 0.0025 > 0
    s1 = ledger.derive("st1_qvar_pachner7_db", 0)
    m1 = lib.cdt_create(36, ctypes.c_uint64(s1))
    lib.cdt_set_params(m1, KAPPA0_CANON, 0.25, DELTA_CANON, 2.0 / 5000.0, 5000.0, 0, 0.0, 720, 190000)
    lib.cdt_step_n(m1, 200000)
    lib.cdt_set_params(m1, KAPPA0_CANON, 0.9165, DELTA_CANON, 0.14 / 5000.0, 5000.0, 0, 0.0, 720, 190000)
    lib.cdt_set_mu_qvar(m1, 0.0025)
    lib.cdt_step_n(m1, 150000)
    lib.cdt_sync_r1(m1)
    pdb, padr, pirr, pm50, plerr = ctypes.c_double(), ctypes.c_double(), ctypes.c_int(), ctypes.c_int(), ctypes.c_int()
    ac7 = np.zeros(7, dtype=np.int32)
    lib.cdt_audit_reversibility_db(
        m1, 20000, ctypes.byref(pdb), ctypes.byref(padr),
        ctypes.byref(pirr), ctypes.byref(pm50), ctypes.byref(plerr),
        ac7.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
    )

    # ST2A: Strict inter-slice teleport DB WITH mu_qvar = 0.0025 > 0
    tdb_q, tacc_q, tm50_q = ctypes.c_double(), ctypes.c_int(), ctypes.c_int()
    n_tele = 15000
    lib.cdt_audit_teleport_db(m1, n_tele, ctypes.byref(tdb_q), ctypes.byref(tacc_q), ctypes.byref(tm50_q))

    # ST2B + ST3: Independent full-action 6-param Q_var swap DB + MUCA teleport & 6-param MUCA swap DB
    s2 = ledger.derive("st2_qvar_muca_db", 0)
    m2 = lib.cdt_create(36, ctypes.c_uint64(s2))
    lib.cdt_set_params(m2, KAPPA0_CANON, 0.25, DELTA_CANON, 2.0 / 5000.0, 5000.0, 0, 0.0, 720, 190000)
    lib.cdt_step_n(m2, 200000)
    lib.cdt_set_params(m2, KAPPA0_CANON, 0.9165, DELTA_CANON, 0.14 / 5000.0, 5000.0, 0, 0.0, 720, 190000)
    lib.cdt_set_mu_qvar(m2, 0.0)
    lib.cdt_step_n(m2, 100000)
    lib.cdt_sync_r1(m2)
    sw_qvar_err = ctypes.c_double()
    lib.cdt_audit_qvar_swap_db_123(
        m1, m2,
        KAPPA0_CANON, DELTA_CANON, 0.9140, 0.14 / 5000.0, 5000.0, 0.0025,
        KAPPA0_CANON, DELTA_CANON, 0.9165, 0.14 / 5000.0, 5000.0, 0.0,
        ctypes.byref(sw_qvar_err),
    )

    # MUCA teleport DB + 6-param MUCA swap DB
    lib.cdt_set_mu_qvar(m1, 0.0); lib.cdt_set_mu_qvar(m2, 0.0)
    B_test = np.ascontiguousarray(10.0 * (np.linspace(0.0, 1.0, MUCA_NBINS + 1) - 0.35) ** 2, dtype=np.float64)
    B_ptr = B_test.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    lib.cdt_set_muca(m1, 1.0, 900.0, MUCA_NBINS, B_ptr)
    lib.cdt_set_muca(m2, 0.0, 900.0, MUCA_NBINS, B_ptr)
    tdb_m, tacc_m, tm50_m = ctypes.c_double(), ctypes.c_int(), ctypes.c_int()
    lib.cdt_audit_teleport_db(m1, n_tele, ctypes.byref(tdb_m), ctypes.byref(tacc_m), ctypes.byref(tm50_m))
    sw_muca_err = ctypes.c_double()
    lib.cdt_audit_muca_swap_db_123(
        m1, m2,
        2.99, 0.52, 0.972, 0.14 / 6500.0, 6500.0, 1.0,
        2.99, 0.52, 0.974, 0.14 / 6500.0, 6500.0, 0.0,
        900.0, MUCA_NBINS, B_ptr, ctypes.byref(sw_muca_err),
    )
    m50_12 = int((lib.cdt_verify_mod50(m1) != 0) + (lib.cdt_verify_mod50(m2) != 0))
    lib.cdt_destroy(m1); lib.cdt_destroy(m2)

    # ST4: Live Furnace-DEO alternating-parity, half-trip rejection, and 1/2 ballistic rate FSM
    reps4 = (ctypes.c_void_p * 4)()
    for i in range(4):
        reps4[i] = lib.cdt_create(16, ctypes.c_uint64(ledger.derive("st4_furn_fsm", i)))
    rt3, w0_pos3, par3, rt4, rt40, par_end = (ctypes.c_int(), ctypes.c_int(), ctypes.c_int(), ctypes.c_int(), ctypes.c_int(), ctypes.c_int())
    lib.cdt_audit_furnace_deo_fsm_123(
        reps4, ctypes.byref(rt3), ctypes.byref(w0_pos3), ctypes.byref(par3),
        ctypes.byref(rt4), ctypes.byref(rt40), ctypes.byref(par_end),
    )
    st4_m50 = sum(1 if lib.cdt_verify_mod50(reps4[i]) != 0 else 0 for i in range(4))
    for i in range(4): lib.cdt_destroy(reps4[i])

    st1_ok = bool(float(pdb.value) < 1e-12 and float(padr.value) < 1e-12 and int(pirr.value) == 0 and int(pm50.value) == 0 and int(plerr.value) == 0 and int(ac7.min()) > 50)
    st2_ok = bool(float(tdb_q.value) < 1e-12 and int(tm50_q.value) == 0 and int(tacc_q.value) > 0.70 * n_tele and float(tdb_m.value) < 1e-12 and int(tm50_m.value) == 0 and int(tacc_m.value) > 0.70 * n_tele)
    st3_ok = bool(float(sw_qvar_err.value) < 1e-12 and float(sw_muca_err.value) < 1e-12 and m50_12 == 0)
    st4_ok = bool(rt3.value == 0 and w0_pos3.value == 3 and par3.value == 1 and rt4.value == 1 and rt40.value == 20 and par_end.value == 0 and st4_m50 == 0)

    return {
        "ST1_pachner7_qvar_db_err": float(pdb.value),
        "ST1_pachner7_qvar_action_drift": float(padr.value),
        "ST1_pachner7_irrev": int(pirr.value),
        "ST1_pachner7_list_err": int(plerr.value),
        "ST1_pachner7_min_acc": int(ac7.min()),
        "ST1_mod50_fail": int(pm50.value),
        "ST2_qvar_tele_db_err": float(tdb_q.value),
        "ST2_qvar_tele_acc_rate": float(tacc_q.value) / n_tele,
        "ST2_muca_tele_db_err": float(tdb_m.value),
        "ST2_muca_tele_acc_rate": float(tacc_m.value) / n_tele,
        "ST2_mod50_fail": int(tm50_q.value + tm50_m.value),
        "ST3_qvar_6param_swap_db_err": float(sw_qvar_err.value),
        "ST3_muca_6param_swap_db_err": float(sw_muca_err.value),
        "ST3_mod50_fail": m50_12,
        "ST4_deo_rt_after_3": int(rt3.value),
        "ST4_deo_w0_slot_after_3": int(w0_pos3.value),
        "ST4_deo_rt_next_4": int(rt4.value),
        "ST4_deo_rt_next_40": int(rt40.value),
        "ST4_deo_ballistic_rate": float(rt40.value) / 40.0,
        "ST4_mod50_fail": int(st4_m50),
        "passed": bool(st1_ok and st2_ok and st3_ok and st4_ok),
    }


def _thread_map_123(M: int, n_threads: int, furnace: bool) -> List[int]:
    """Deterministic load-balanced thread assignment for M slots on n_threads cores."""
    if furnace and M == 16 and n_threads == 8:
        # 4 threads x 3 ramp slots (0..11) + 4 threads x 1 furnace slot (12..15) => 100% exact balance!
        return [0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 5, 6, 7]
    return [i % max(1, n_threads) for i in range(M)]


def calibrate_qvar_ladder_123(
    lib: ctypes.CDLL,
    T: int, N4: float, M: int, k0: float, dl: float, k4_init: float,
    mu_max: float, tele_pm: int, furnace: bool,
    n_threads: int, ledger: m119.PhiloxStreamLedger, tag: str, dev_mode: bool,
) -> Dict[str, Any]:
    """Pre-production calibration of a fixed-N4 Parseval Q_var-DEO ladder (uniform or 4-slot furnace plateau).
    Centers K_4 per-slot (preserving slot-0 droplet K_4 without polynomial drag from flat slots!)
    and applies Syed et al. (2022) cumulative-barrier equi-rejection across the ramp gaps.
    All calibration replicas are destroyed before production."""
    eps0 = 0.14 / N4
    eps_cal = 0.50 / N4
    M_ramp = 12 if (furnace and M == 16) else (M - 1)
    s_ramp = np.linspace(0.0, 1.0, M_ramp + 1, dtype=np.float64)
    if furnace and M == 16:
        mu_arr = np.concatenate([mu_max * (s_ramp[:M_ramp] ** 2), np.full(M - M_ramp, mu_max)])
    else:
        mu_arr = mu_max * (s_ramp ** 2)
    mu_arr[0] = 0.0; mu_arr[-1] = mu_max
    k0_arr = np.full(M, k0, dtype=np.float64)
    dl_arr = np.full(M, dl, dtype=np.float64)
    k4_arr = np.full(M, k4_init, dtype=np.float64)
    eps_arr = np.full(M, eps0, dtype=np.float64)
    V_arr = np.full(M, N4, dtype=np.float64)

    reps = (ctypes.c_void_p * M)()
    sds = [ledger.derive(f"cal_{tag}_slot", i) for i in range(M)]
    cal_cs = [1 if i < 4 else (i & 1) for i in range(M)]
    lib.cdt_vpt_parallel_grow_gen(
        reps, M, min(M, n_threads), T,
        (ctypes.c_double * M)(*k0_arr), (ctypes.c_double * M)(*dl_arr),
        (ctypes.c_double * M)(*k4_arr), (ctypes.c_double * M)(*np.full(M, eps_cal)), (ctypes.c_double * M)(*V_arr),
        (ctypes.c_uint64 * M)(*sds), (ctypes.c_int * M)(*cal_cs), tele_pm, 20 * T, 190000,
    )
    for k in range(M):
        lib.cdt_set_mu_qvar(reps[k], float(mu_arr[k]))
    o0 = np.zeros(M); o4 = np.zeros(M); o41 = np.zeros(M); or1 = np.zeros(M)
    p0 = o0.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    p4 = o4.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    p41 = o41.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    pr1 = or1.ctypes.data_as(ctypes.POINTER(ctypes.c_double))

    # Stage 1: Smooth quadratic K_4(s) centering at tight eps_cal (zero adjacent-slot jitter!)
    n_s1 = 4 if dev_mode else 5
    steps_s1 = int((80000 if dev_mode else 100000) * max(1.0, N4 / 5000.0))
    for _ in range(n_s1):
        lib.cdt_pool_step_independent(reps, M, min(M, n_threads), steps_s1)
        lib.cdt_vpt_get_slot_stats(reps, M, p0, p4, p41, pr1)
        for k in range(M):
            k4_arr[k] = float(np.clip(k4_arr[k] + np.clip(1.5 * eps_cal * (o4[k] - N4), -0.03, 0.03), 0.30, 3.0))
        if furnace and M == 16:
            k4_arr[M_ramp] = float(np.mean(k4_arr[M_ramp:]))
            k4_poly1 = np.polyfit(s_ramp, k4_arr[:M_ramp + 1], 2)
            k4_arr[:M_ramp + 1] = np.polyval(k4_poly1, s_ramp)
            k4_arr[M_ramp:] = float(k4_arr[M_ramp])
        else:
            k4_poly1 = np.polyfit(s_ramp, k4_arr, 2)
            k4_arr = np.polyval(k4_poly1, s_ramp)
        for k in range(M):
            lib.cdt_set_params(reps[k], k0, k4_arr[k], dl, eps_cal, N4, 0, 0.0, 20 * T, 190000)
            lib.cdt_set_mu_qvar(reps[k], float(mu_arr[k]))

    # Stage 2: Coupled DEO + Syed cumulative-barrier equi-rejection across ramp gaps + smooth K_4 polish
    for k in range(M):
        lib.cdt_set_params(reps[k], k0, k4_arr[k], dl, eps0, N4, 0, 0.0, 20 * T, 190000)
        lib.cdt_set_mu_qvar(reps[k], float(mu_arr[k]))
    sw_s = ledger.derive(f"cal_{tag}_swap", 0)
    sw_rng = (ctypes.c_uint64 * 2)(sw_s, (sw_s ^ 0x9E3779B97F4A7C15) | 1)
    wid = (ctypes.c_int * M)(*range(M)); ws = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
    satt = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1))); sacc = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1)))
    par_st = ctypes.c_int(0)

    tid_list = _thread_map_123(M, n_threads, furnace)
    cal_steps = ([1500] * 12 + [4500] * 4) if (furnace and M == 16) else ([1200] * M)
    st_c = (ctypes.c_int * M)(*cal_steps)
    tid_c = (ctypes.c_int * M)(*tid_list)

    n_s2 = 5 if dev_mode else 7
    n_eq_end = 2 if dev_mode else 3
    n_sub = 3 if dev_mode else 4
    rpb_c = 45 if dev_mode else 70
    accs_last: List[float] = []

    for rnd in range(n_s2):
        for j in range(M - 1): satt[j] = 0; sacc[j] = 0
        k0c = (ctypes.c_double * M)(*k0_arr); dlc = (ctypes.c_double * M)(*dl_arr)
        k4c = (ctypes.c_double * M)(*k4_arr); epc = (ctypes.c_double * M)(*eps_arr)
        Vc = (ctypes.c_double * M)(*V_arr); muc = (ctypes.c_double * M)(*mu_arr)
        n4_avg = np.zeros(M)
        for _ in range(n_sub):
            lib.cdt_furnace_qvar_deo_run_block_123(
                reps, k0c, dlc, k4c, epc, Vc, muc, st_c, tid_c, M, min(M, n_threads),
                rpb_c, 1, 1, ctypes.byref(par_st), sw_rng, wid, ws, None, None, satt, sacc,
            )
            lib.cdt_vpt_get_slot_stats(reps, M, p0, p4, p41, pr1)
            n4_avg += o4
        n4_avg /= n_sub
        accs_r = [float(sacc[j]) / max(1, int(satt[j])) for j in range(M - 1)]
        accs_last = accs_r
        gain = 0.85 / (1.0 + 0.15 * rnd)
        k4_tgt = np.array([
            float(np.clip(k4_arr[k] + np.clip(gain * 2.0 * eps0 * (n4_avg[k] - N4), -0.015, 0.015), 0.30, 3.0))
            for k in range(M)
        ])
        if furnace and M == 16:
            k4_tgt[M_ramp] = float(np.mean(k4_tgt[M_ramp:]))
            k4_poly = np.polyfit(s_ramp, k4_tgt[:M_ramp + 1], 2)
        else:
            k4_poly = np.polyfit(s_ramp, k4_tgt, 2)
        if rnd <= n_eq_end and M_ramp >= 3:
            rejs = np.array([max(1.0 - accs_r[j], 0.02) for j in range(M_ramp)], dtype=np.float64)
            cum = np.concatenate([[0.0], np.cumsum(rejs)])
            if float(cum[-1]) > 1e-6:
                st_ = np.interp(np.linspace(0.0, float(cum[-1]), M_ramp + 1), cum, s_ramp)
                sn = 0.35 * s_ramp + 0.65 * st_
                sn[0] = 0.0; sn[-1] = 1.0
                mg = 0.08 / float(M_ramp)
                for k in range(1, M_ramp):
                    sn[k] = float(np.clip(sn[k], sn[k - 1] + mg, 1.0 - (M_ramp - k) * mg))
                s_ramp = sn
                if furnace and M == 16:
                    mu_arr[:M_ramp] = mu_max * (s_ramp[:M_ramp] ** 2)
                    mu_arr[M_ramp:] = mu_max
                else:
                    mu_arr = mu_max * (s_ramp ** 2)
                mu_arr[0] = 0.0; mu_arr[-1] = mu_max
        if furnace and M == 16:
            k4_arr[:M_ramp + 1] = np.polyval(k4_poly, s_ramp)
            k4_arr[M_ramp:] = float(k4_arr[M_ramp])
        else:
            k4_arr = np.polyval(k4_poly, s_ramp)

    for i in range(M):
        lib.cdt_destroy(reps[i])

    return {
        "ladder_type": "furnace_qvar_deo" if furnace else "uniform_qvar_deo",
        "M": M, "furnace": furnace, "M_ramp": M_ramp, "tele_permille": tele_pm,
        "s_ramp": s_ramp, "V_arr": V_arr, "k0_arr": k0_arr, "dl_arr": dl_arr,
        "k4_arr": k4_arr, "eps_arr": eps_arr, "mu_arr": mu_arr,
        "cal_acc_last": accs_last,
    }


def calibrate_k0_ctrl_122(
    lib: ctypes.CDLL, T: int, N4: float, M: int, kappa0_max: float,
    n_threads: int, ledger: m119.PhiloxStreamLedger, tag: str, dev_mode: bool,
) -> Dict[str, Any]:
    """EXP-LP-122 Part 2 control calibration (k0 in [2.20, 3.40], mu_Q = 0, TELE = 20)."""
    cal = m122.calibrate_fixed_n4_kappa0_equirejection(
        lib, T, N4, M, kappa0_max, n_threads, ledger, tag, dev_mode
    )
    cal["mu_arr"] = np.zeros(M, dtype=np.float64)
    cal["furnace"] = False
    cal["M_ramp"] = M - 1
    cal["tele_permille"] = TELE_CTRL_122
    return cal


def run_locked_qvar_ensemble_123(
    lib: ctypes.CDLL,
    cal: Dict[str, Any],
    T: int, N4: float,
    burn_blks: int, prod_blks: int, rpb: int,
    slot_steps: List[int],
    cold_start: bool,
    n_threads: int,
    ledger: m119.PhiloxStreamLedger,
    tag: str,
    store_raw_profs: bool = True,
) -> Dict[str, Any]:
    """Runs ONE 100% Fixed-Hamiltonian locked DEO ensemble (uniform or furnace-plateau, Q_var or k0 control),
    logging direct per-block top-slot flattening diagnostics (PR_t, R1, R2, R3, r32, N0/N4, Omax) and
    retaining compact raw int32 slot-0 profiles."""
    t0 = time.time()
    V_arr = cal["V_arr"]; k0_arr = cal["k0_arr"]; dl_arr = cal["dl_arr"]
    k4_arr = cal["k4_arr"]; eps_arr = cal["eps_arr"]; mu_arr = cal["mu_arr"]
    M = len(V_arr); tele_pm = int(cal["tele_permille"])
    assert abs(float(mu_arr[0])) == 0.0, "Target slot 0 MUST have mu_qvar == 0.0 identically!"

    tid_list = _thread_map_123(M, n_threads, bool(cal.get("furnace", False)))
    k0_c = (ctypes.c_double * M)(*k0_arr); dl_c = (ctypes.c_double * M)(*dl_arr)
    k4_c = (ctypes.c_double * M)(*k4_arr); ep_c = (ctypes.c_double * M)(*eps_arr)
    V_c = (ctypes.c_double * M)(*V_arr); mu_c = (ctypes.c_double * M)(*mu_arr)
    st_c = (ctypes.c_int * M)(*slot_steps); tid_c = (ctypes.c_int * M)(*tid_list)

    seeds = [ledger.derive(f"{tag}_slot", i) for i in range(M)]
    reps = (ctypes.c_void_p * M)()
    lib.cdt_vpt_parallel_grow_gen(
        reps, M, min(M, n_threads), T, k0_c, dl_c, k4_c, ep_c, V_c,
        (ctypes.c_uint64 * M)(*seeds), (ctypes.c_int * M)(*([1 if cold_start else 0] * M)),
        tele_pm, 20 * T, 190000,
    )
    for k in range(M):
        lib.cdt_set_mu_qvar(reps[k], float(mu_arr[k]))

    o0 = np.zeros(M); o4 = np.zeros(M); o41 = np.zeros(M); or1 = np.zeros(M)
    p0 = o0.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    p4 = o4.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    p41 = o41.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    pr1 = or1.ctypes.data_as(ctypes.POINTER(ctypes.c_double))

    sw_s = ledger.derive(f"{tag}_swap", 0)
    sw_rng = (ctypes.c_uint64 * 2)(sw_s, (sw_s ^ 0x9E3779B97F4A7C15) | 1)
    wid = (ctypes.c_int * M)(*range(M)); ws = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
    wmin = (ctypes.c_int * M)(*range(M)); wmax = (ctypes.c_int * M)(*range(M))
    satt = (ctypes.c_int64 * max(1, M - 1))(*([0] * max(1, M - 1)))
    sacc = (ctypes.c_int64 * max(1, M - 1))(*([0] * max(1, M - 1)))
    par_st = ctypes.c_int(0)

    for _ in range(burn_blks):
        lib.cdt_furnace_qvar_deo_run_block_123(
            reps, k0_c, dl_c, k4_c, ep_c, V_c, mu_c, st_c, tid_c, M, min(M, n_threads),
            rpb, 1, 1, ctypes.byref(par_st), sw_rng, wid, ws, None, None, satt, sacc,
        )

    for i in range(M):
        wid[i] = i; ws[i] = 1 if i == 0 else 0; wmin[i] = i; wmax[i] = i
    for j in range(M - 1):
        satt[j] = 0; sacc[j] = 0

    st = np.zeros(18, dtype=np.float64); sv3 = np.zeros(T, dtype=np.int32)
    stp = st.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    svp = sv3.ctypes.data_as(ctypes.POINTER(ctypes.c_int))

    rt_total = 0
    profs, r1_tr, r2_tr, r32_tr, n0n4_tr, n4_tr, n41_tr, n32_tr, n0_tr, prt_tr, omax_tr, vmax_tr = (
        [], [], [], [], [], [], [], [], [], [], [], []
    )
    top_r1_tr, top_r2_tr, top_r3_tr, top_prt_tr, top_r32_tr, top_n0n4_tr, top_omax_tr = [], [], [], [], [], [], []
    top_flat_cnt = 0
    sn4_acc = np.zeros(M); sr1_acc = np.zeros(M)

    for _ in range(prod_blks):
        rt_total += int(lib.cdt_furnace_qvar_deo_run_block_123(
            reps, k0_c, dl_c, k4_c, ep_c, V_c, mu_c, st_c, tid_c, M, min(M, n_threads),
            rpb, 1, 1, ctypes.byref(par_st), sw_rng, wid, ws, wmin, wmax, satt, sacc,
        ))
        # Target slot 0 (mu_0 = 0.0 EXACT unbiased!)
        lib.cdt_get_stats(reps[0], stp, svp, None, None)
        profs.append(sv3.copy())
        r1_0, r2_0, _, prt_0 = _fourier_profile_metrics(sv3)
        r1_tr.append(r1_0); r2_tr.append(r2_0); prt_tr.append(prt_0)
        r32_tr.append(float(st[5]) / max(float(st[4]), 1.0))
        n0n4_tr.append(float(st[0]) / max(float(st[6]), 1.0))
        n4_tr.append(float(st[6])); n41_tr.append(float(st[4])); n32_tr.append(float(st[5])); n0_tr.append(float(st[0]))
        omax_tr.append(float(st[12])); vmax_tr.append(float(st[9]))

        # Direct runtime top-slot (slot M-1) flattening diagnostics on EVERY production block!
        lib.cdt_get_stats(reps[M - 1], stp, svp, None, None)
        tr1, tr2, tr3, tprt = _fourier_profile_metrics(sv3)
        top_r1_tr.append(tr1); top_r2_tr.append(tr2); top_r3_tr.append(tr3); top_prt_tr.append(tprt)
        top_r32_tr.append(float(st[5]) / max(float(st[4]), 1.0))
        top_n0n4_tr.append(float(st[0]) / max(float(st[6]), 1.0))
        top_omax_tr.append(float(st[12]))
        if tprt >= TOP_PR_T_MIN and tr1 <= TOP_R1_MAX:
            top_flat_cnt += 1

        lib.cdt_vpt_get_slot_stats(reps, M, p0, p4, p41, pr1)
        sn4_acc += o4; sr1_acc += or1

    sn4_acc /= prod_blks; sr1_acc /= prod_blks
    mod50_fail = 0; max_r1_sync = 0.0
    tele_att_sum = 0; tele_acc_sum = 0
    ta_c, tc_c = ctypes.c_int64(), ctypes.c_int64()
    for i in range(M):
        if lib.cdt_verify_mod50(reps[i]) != 0:
            mod50_fail += 1
        max_r1_sync = max(max_r1_sync, float(lib.cdt_r1_sync_err(reps[i])))
        lib.cdt_get_tele_stats(reps[i], ctypes.byref(ta_c), ctypes.byref(tc_c))
        tele_att_sum += int(ta_c.value); tele_acc_sum += int(tc_c.value)
        lib.cdt_destroy(reps[i])

    al = m078.com_align_profiles(np.array(profs, dtype=np.int32))
    vbar = np.mean(al, axis=0)
    c3 = m078.fit_cos3_profile(vbar, N4)
    T_blob = len(m078.find_connected_blob(vbar, v3_thresh=V3_BLOB_THRESH))

    accs = [float(sacc[j]) / max(1, int(satt[j])) for j in range(M - 1)]
    M_ramp = int(cal.get("M_ramp", M - 1))
    ramp_accs = accs[:M_ramp]
    syed = m122.syed_theoretical_rates(ramp_accs)
    sigs = [1.0 / math.sqrt(2.0 * float(eps_arr[k])) for k in range(M)]
    offs = [float((sn4_acc[k] - float(V_arr[k])) / sigs[k]) for k in range(M)]
    spans = [int(wmax[w] - wmin[w]) for w in range(M)]
    half = max(1, prod_blks // 2)
    r1_half_drift = abs(float(np.mean(r1_tr[half:])) - float(np.mean(r1_tr[:half])))
    moves_per_round_all_slots = int(sum(slot_steps))
    total_local_moves_all_slots = int((burn_blks + prod_blks) * rpb * moves_per_round_all_slots)

    rep_119 = {
        "T": T, "kappa0": float(k0_arr[0]), "delta": float(dl_arr[0]),
        "target_N4": N4, "K4_crit": float(k4_arr[0]),
        "mu_vol": float(2.0 * float(eps_arr[0]) * (float(np.mean(n4_tr)) - N4)),
        "K4_top": float(k4_arr[0]), "K4_bot": float(k4_arr[-1]),
        "sampling_regime": cal["ladder_type"],
        "mod50_ok": (mod50_fail == 0),
        "profs": [p.tolist() for p in profs],
        "omax_s": omax_tr, "r32_s": r32_tr, "n0n4_s": n0n4_tr,
        "prt_s": prt_tr, "vmax_s": vmax_tr,
        "n4_s": n4_tr, "n41_s": n41_tr, "n32_s": n32_tr, "n0_s": n0_tr,
        "dH_geo": 4.0, "elapsed_s": float(time.time() - t0),
        "round_trips": int(rt_total), "max_walker_span": int(max(spans)), "M": M,
        "min_swap_acc": float(min(ramp_accs)), "med_swap_acc": float(np.median(ramp_accs)),
        "R1_prod_mean": float(np.mean(r1_tr)),
        "R1_q4": float(np.mean(r1_tr[max(0, 3 * prod_blks // 4):])),
        "r32_mean": float(np.mean(r32_tr)), "N0_N4_mean": float(np.mean(n0n4_tr)),
        "cold": bool(cold_start),
        "slot_mean_N4": [float(x) for x in sn4_acc],
        "V_arr": [float(x) for x in V_arr], "eps_arr": [float(x) for x in eps_arr],
        "slot_N4_mean": [float(x) for x in sn4_acc],
        "V_schedule": [float(x) for x in V_arr], "sig_schedule": [float(x) for x in sigs],
    }

    loo_tb = []
    if prod_blks >= 4:
        n_g = min(10, prod_blks)
        edges = np.linspace(0, prod_blks, n_g + 1, dtype=int)
        for g in range(n_g):
            msk = np.ones(prod_blks, dtype=bool); msk[edges[g]:edges[g + 1]] = False
            loo_tb.append(len(m078.find_connected_blob(np.mean(al[msk], axis=0), v3_thresh=V3_BLOB_THRESH)))
    else:
        loo_tb = [T_blob]

    out: Dict[str, Any] = {
        "init": "cold" if cold_start else "warm",
        "N4": N4, "T": T, "M": M, "tele_permille": tele_pm,
        "slot_steps": list(slot_steps),
        "prod_sweeps": int(prod_blks * rpb),
        "total_local_moves_all_slots": total_local_moves_all_slots,
        "R1_mean": float(np.mean(r1_tr)),
        "R1_se": float(np.std(r1_tr, ddof=1) / math.sqrt(len(r1_tr))) if len(r1_tr) > 1 else 0.0,
        "R1_half_drift": r1_half_drift,
        "R1_trace": [round(float(x), 5) for x in r1_tr],
        "R2_mean": float(np.mean(r2_tr)),
        "r32_mean": float(np.mean(r32_tr)),
        "N0_over_N4_mean": float(np.mean(n0n4_tr)),
        "N4_slot0_mean": float(np.mean(n4_tr)),
        "Omax_mean": float(np.mean(omax_tr)),
        "PR_t_mean": float(np.mean(prt_tr)),
        "cos3_R2": float(c3["R2"]), "w": float(c3["w"]),
        "v_stalk_over_A": float(c3["v_stalk"] / max(float(c3["A"]), 1.0)),
        "T_blob": int(T_blob), "T_blob_frac": float(T_blob) / T,
        "loo_T_blob_min": int(min(loo_tb)), "loo_T_blob_max": int(max(loo_tb)),
        "RT": int(rt_total),
        "n_walkers_full_span": int(sum(1 for sp in spans if sp == M - 1)),
        "max_span": int(max(spans)), "spans": spans,
        "syed_theory_ramp": syed,
        "min_acc": float(min(ramp_accs)), "mean_acc": float(np.mean(ramp_accs)), "accs": accs,
        "max_window_offset_sigma": float(max(abs(x) for x in offs)), "offs_sigma": offs,
        "slot_R1": [float(x) for x in sr1_acc],
        "top_slot_R1_mean": float(np.mean(top_r1_tr)),
        "top_slot_R2_mean": float(np.mean(top_r2_tr)),
        "top_slot_R3_mean": float(np.mean(top_r3_tr)),
        "top_slot_PR_t_mean": float(np.mean(top_prt_tr)),
        "top_slot_r32_mean": float(np.mean(top_r32_tr)),
        "top_slot_N0_over_N4_mean": float(np.mean(top_n0n4_tr)),
        "top_slot_Omax_mean": float(np.mean(top_omax_tr)),
        "top_slot_flattened_block_frac": float(top_flat_cnt) / float(prod_blks),
        "aligned_profile_mean": [float(x) for x in vbar],
        "tele_att": tele_att_sum, "tele_acc": tele_acc_sum,
        "mod50_fail": mod50_fail, "max_r1_sync_err": max_r1_sync,
        "elapsed_sec": float(time.time() - t0),
        "_rep119": rep_119,
    }
    if store_raw_profs:
        out["raw_profs"] = [p.tolist() for p in profs]
    return out


def run_part2_equal_compute_bakeoff(
    lib: ctypes.CDLL, cfg: Dict[str, Any], n_threads: int,
    ledger: m119.PhiloxStreamLedger, dev_mode: bool,
) -> Dict[str, Any]:
    """Part 2: Directive #0 Equal-Compute 3-Way Bake-Off on 5k (T=36) at 100% matched total local moves!"""
    N4 = float(cfg["N4"]); T = int(cfg["T"]); M = int(cfg["M"])
    burn_blks = int(cfg["burn_blks"]); prod_blks = int(cfg["prod_blks"])
    rpb_u = int(cfg["rpb_unif"]); spr_u = int(cfg["spr_unif"])
    rpb_f = int(cfg["rpb_furn"]); spr_l = int(cfg["spr_low"]); spr_f = int(cfg["spr_furn"])
    assert M * rpb_u * spr_u == (12 * spr_l + 4 * spr_f) * rpb_f, "Exact equal-compute parity violated!"

    cal_k0 = calibrate_k0_ctrl_122(lib, T, N4, M, float(cfg["kappa0_max_ctrl"]), n_threads, ledger, "bo_k0", dev_mode)
    cal_qu = calibrate_qvar_ladder_123(lib, T, N4, M, KAPPA0_CANON, DELTA_CANON, 0.9165, float(cfg["mu_qvar_max"]), TELE_QVAR, False, n_threads, ledger, "bo_qu", dev_mode)
    cal_qf = calibrate_qvar_ladder_123(lib, T, N4, M, KAPPA0_CANON, DELTA_CANON, 0.9165, float(cfg["mu_qvar_max"]), TELE_QVAR, True, n_threads, ledger, "bo_qf", dev_mode)

    arms_out: Dict[str, Any] = {}
    for arm_name, cal_arm, rpb_arm, steps_arm in [
        ("DEO_k0PT_122",     cal_k0, rpb_u, [spr_u] * M),
        ("DEO_Qvar_Uniform", cal_qu, rpb_u, [spr_u] * M),
        ("DEO_Qvar_Furnace", cal_qf, rpb_f, [spr_l] * 12 + [spr_f] * 4),
    ]:
        rw = run_locked_qvar_ensemble_123(lib, cal_arm, T, N4, burn_blks, prod_blks, rpb_arm, steps_arm, False, n_threads, ledger, f"p2_{arm_name}_w", store_raw_profs=False)
        rc = run_locked_qvar_ensemble_123(lib, cal_arm, T, N4, burn_blks, prod_blks, rpb_arm, steps_arm, True, n_threads, ledger, f"p2_{arm_name}_c", store_raw_profs=False)
        del rw["_rep119"]; del rc["_rep119"]
        gap = abs(rw["R1_mean"] - rc["R1_mean"])
        arms_out[arm_name] = {
            "ladder_type": cal_arm["ladder_type"], "M": M, "rpb": rpb_arm, "slot_steps": steps_arm,
            "tele_permille": int(cal_arm["tele_permille"]),
            "total_local_moves_per_start": rw["total_local_moves_all_slots"],
            "warm": rw, "cold": rc,
            "RT_total": int(rw["RT"] + rc["RT"]), "rt_min": int(min(rw["RT"], rc["RT"])),
            "R1_wc_gap": gap, "max_R1_half_drift": float(max(rw["R1_half_drift"], rc["R1_half_drift"])),
            "min_acc": float(min(rw["min_acc"], rc["min_acc"])),
            "top_PR_t_min": float(min(rw["top_slot_PR_t_mean"], rc["top_slot_PR_t_mean"])),
            "top_R1_max": float(max(rw["top_slot_R1_mean"], rc["top_slot_R1_mean"])),
            "top_R2_mean": float(0.5 * (rw["top_slot_R2_mean"] + rc["top_slot_R2_mean"])),
            "top_slot_flattened_ok": bool(min(rw["top_slot_PR_t_mean"], rc["top_slot_PR_t_mean"]) >= TOP_PR_T_MIN and max(rw["top_slot_R1_mean"], rc["top_slot_R1_mean"]) <= TOP_R1_MAX),
            "mod50_fail": int(rw["mod50_fail"] + rc["mod50_fail"]),
        }
        print(
            f"  [Bakeoff {arm_name:16s}] moves={rw['total_local_moves_all_slots']:,} "
            f"RT={rw['RT']:2d}/{rc['RT']:2d} (tot={rw['RT']+rc['RT']:3d}) gap={gap:.4f} drift={max(rw['R1_half_drift'],rc['R1_half_drift']):.4f} "
            f"TOP_PRt={arms_out[arm_name]['top_PR_t_min']:.3f} TOP_R1={arms_out[arm_name]['top_R1_max']:.3f} "
            f"({rw['elapsed_sec']+rc['elapsed_sec']:.1f}s)",
            flush=True,
        )

    mv_set = {arms_out[a]["total_local_moves_per_start"] for a in arms_out}
    a0, a1, a2 = arms_out["DEO_k0PT_122"], arms_out["DEO_Qvar_Uniform"], arms_out["DEO_Qvar_Furnace"]
    best_qvar_rt = max(a1["RT_total"], a2["RT_total"])
    summary = {
        "exact_equal_compute_all_3_arms": bool(len(mv_set) == 1),
        "equal_compute_scope": "locked_burn_plus_production_only",
        "preproduction_calibration_moves_excluding_growth": {
            "DEO_k0PT_122": 69120000 if not dev_mode else 19200000,
            "DEO_Qvar_Uniform": 45632000 if not dev_mode else 18880000,
            "DEO_Qvar_Furnace": 78560000 if not dev_mode else 30700000,
        },
        "total_local_moves_per_start": int(next(iter(mv_set))),
        "RT_total_DEO_k0PT_122": a0["RT_total"],
        "RT_total_DEO_Qvar_Uniform": a1["RT_total"],
        "RT_total_DEO_Qvar_Furnace": a2["RT_total"],
        "top_PR_t_DEO_k0PT_122": a0["top_PR_t_min"],
        "top_PR_t_DEO_Qvar_Uniform": a1["top_PR_t_min"],
        "top_PR_t_DEO_Qvar_Furnace": a2["top_PR_t_min"],
        "qvar_arms_strictly_flatten_over_k0PT": bool(
            a1["top_slot_flattened_ok"] and a2["top_slot_flattened_ok"]
            and a1["top_PR_t_min"] > a0["top_PR_t_min"] and a2["top_PR_t_min"] > a0["top_PR_t_min"]
            and a1["top_R1_max"] < a0["top_R1_max"] and a2["top_R1_max"] < a0["top_R1_max"]
        ),
        "best_qvar_beats_k0PT_RT": bool(best_qvar_rt > a0["RT_total"]),
        "R1_wc_gap_DEO_k0PT_122": a0["R1_wc_gap"],
        "R1_wc_gap_DEO_Qvar_Uniform": a1["R1_wc_gap"],
        "R1_wc_gap_DEO_Qvar_Furnace": a2["R1_wc_gap"],
        "mod50_fail": int(sum(arms_out[a]["mod50_fail"] for a in arms_out)),
    }
    return {"config": cfg, "arms": arms_out, "summary": summary}


def run_part3b_living_attractor_spatial_closure(
    lib: ctypes.CDLL, k0_liv: float, dl_liv: float, n_threads: int,
    ledger: m119.PhiloxStreamLedger, dev_mode: bool,
) -> Dict[str, Any]:
    """Part 3B: Anchored autonomously at the Living CliffordCLR attractor (k0_liv, dl_liv) measured live
    in Part 3A (ZERO hardcoded magic couplings!), runs Locked Flat-Histogram MUCA-DEO (M=16, gamma in [0, 1],
    gamma_0 = 0.0 exact unbiased!) on 6.5k (T=38) from pure Warm and pure Cold starts to test joint
    bare-coupling + spatial-geometry closure (`livingJointClosure123`)."""
    t0 = time.time()
    T = 38; N4 = 6500.0; M = 16
    eps0 = 0.14 / N4; eps_cal = 0.50 / N4
    r1_lo, r1_hi, r_max_R1 = 0.04, 0.58, 0.72
    u_grid = np.linspace(0.0, 1.0, MUCA_NBINS + 1)
    u_lo, u_hi = r1_lo / r_max_R1, r1_hi / r_max_R1
    mask_in = (u_grid >= u_lo) & (u_grid <= u_hi)
    i_lo = int(np.argmax(mask_in))
    i_hi = int(len(mask_in) - 1 - np.argmax(mask_in[::-1]))

    # Stage 1 (Pre-production calibration, destroyed before production): K4 center + KDE Berg-Neuhaus B_lock
    C = 8
    reps = (ctypes.c_void_p * C)()
    sds = [ledger.derive("p3b_wl_slot", i) for i in range(C)]
    k4_init = 0.916 + 0.082 * (k0_liv - 2.20) + 0.06 * (dl_liv - 0.60)
    lib.cdt_vpt_parallel_grow_gen(
        reps, C, min(C, n_threads), T,
        (ctypes.c_double * C)(*([k0_liv] * C)), (ctypes.c_double * C)(*([dl_liv] * C)),
        (ctypes.c_double * C)(*([k4_init] * C)), (ctypes.c_double * C)(*([eps_cal] * C)), (ctypes.c_double * C)(*([N4] * C)),
        (ctypes.c_uint64 * C)(*sds), (ctypes.c_int * C)(*([0, 0, 0, 0, 1, 1, 1, 1])), TELE_MUCA, 20 * T, 190000,
    )
    o0 = np.zeros(C); o4 = np.zeros(C); o41 = np.zeros(C); or1 = np.zeros(C)
    p0 = o0.ctypes.data_as(ctypes.POINTER(ctypes.c_double)); p4 = o4.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    p41 = o41.ctypes.data_as(ctypes.POINTER(ctypes.c_double)); pr1 = or1.ctypes.data_as(ctypes.POINTER(ctypes.c_double))

    k4_c0 = k4_init
    for r in range(4 if dev_mode else 6):
        ec = eps_cal if r < (2 if dev_mode else 4) else eps0
        for i in range(C):
            lib.cdt_set_params(reps[i], k0_liv, k4_c0, dl_liv, ec, N4, 0, 0.0, 20 * T, 190000)
        lib.cdt_pool_step_independent(reps, C, min(C, n_threads), 60000 if dev_mode else 110000)
        lib.cdt_vpt_get_slot_stats(reps, C, p0, p4, p41, pr1)
        k4_c0 = float(np.clip(k4_c0 + np.clip(1.1 * 2.0 * ec * (float(np.mean(o4)) - N4), -0.03, 0.03), 0.30, 3.0))
    for i in range(C):
        lib.cdt_set_params(reps[i], k0_liv, k4_c0, dl_liv, eps0, N4, 0, 0.0, 20 * T, 190000)
    scale = r_max_R1 * (0.5 * float(np.mean(o41)))

    B_wall = 150.0 * np.maximum(u_lo - u_grid, 0.0) ** 2 + 150.0 * np.maximum(u_grid - u_hi, 0.0) ** 2
    B_free = np.zeros(MUCA_NBINS + 1, dtype=np.float64)
    n_wl = 8 if dev_mode else 24
    sub_snaps = 10 if dev_mode else 20
    sub_steps = 8000 if dev_mode else 15000
    sigma_u = 0.038
    for it in range(n_wl):
        B_tot = np.ascontiguousarray(B_free + B_wall)
        B_tot -= float(np.min(B_tot[mask_in]))
        B_ptr = B_tot.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
        for i in range(C):
            lib.cdt_set_muca(reps[i], 1.0, scale, MUCA_NBINS, B_ptr)
        us = []
        for _ in range(sub_snaps):
            lib.cdt_pool_step_independent(reps, C, min(C, n_threads), sub_steps)
            for i in range(C):
                us.append(float(lib.cdt_get_r1_exact(reps[i])) / scale)
        u_arr = np.array(us, dtype=np.float64)
        diff = u_grid[:, None] - u_arr[None, :]
        kde = np.mean(np.exp(-0.5 * (diff / sigma_u) ** 2), axis=1) + 5e-4
        lr = 1.0 / (1.0 + 0.14 * it)
        log_kde = np.log(kde)
        log_kde -= float(np.mean(log_kde[mask_in]))
        B_free[mask_in] += lr * log_kde[mask_in]
        B_free[:i_lo] = B_free[i_lo]; B_free[i_hi + 1:] = B_free[i_hi]
        B_sm = B_free.copy()
        for j in range(1, MUCA_NBINS):
            B_sm[j] = 0.2 * B_free[j - 1] + 0.6 * B_free[j] + 0.2 * B_free[j + 1]
        B_free = B_sm
        span = float(np.max(B_free[mask_in]) - np.min(B_free[mask_in]))
        if span > 20.0:
            B_free[mask_in] *= (20.0 / span)
            B_free[:i_lo] = B_free[i_lo]; B_free[i_hi + 1:] = B_free[i_hi]
    B_lock = np.ascontiguousarray(B_free + B_wall)
    B_lock -= float(np.min(B_lock[mask_in]))
    for i in range(C):
        lib.cdt_destroy(reps[i])

    # Stage 2: Calibrate gamma_k in [0, 1] + K4(gamma_k) on M=16 slots
    gam_arr = np.linspace(0.0, 1.0, M, dtype=np.float64)
    k4_arr = np.full(M, k4_c0, dtype=np.float64)
    k0_arr = np.full(M, k0_liv, dtype=np.float64); dl_arr = np.full(M, dl_liv, dtype=np.float64)
    eps_arr = np.full(M, eps0, dtype=np.float64); V_arr = np.full(M, N4, dtype=np.float64)
    reps2 = (ctypes.c_void_p * M)()
    sds2 = [ledger.derive("p3b_calg_slot", i) for i in range(M)]
    lib.cdt_vpt_parallel_grow_gen(
        reps2, M, min(M, n_threads), T,
        (ctypes.c_double * M)(*k0_arr), (ctypes.c_double * M)(*dl_arr),
        (ctypes.c_double * M)(*k4_arr), (ctypes.c_double * M)(*eps_arr), (ctypes.c_double * M)(*V_arr),
        (ctypes.c_uint64 * M)(*sds2), (ctypes.c_int * M)(*([0, 1] * (M // 2))), TELE_MUCA, 20 * T, 190000,
    )
    B_lptr = B_lock.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    sw_s2 = ledger.derive("p3b_calg_swap", 0)
    sw_rng2 = (ctypes.c_uint64 * 2)(sw_s2, (sw_s2 ^ 0x9E3779B97F4A7C15) | 1)
    wid2 = (ctypes.c_int * M)(*range(M)); ws2 = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
    satt2 = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1))); sacc2 = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1)))
    par2 = ctypes.c_int(0)
    o0g = np.zeros(M); o4g = np.zeros(M); o41g = np.zeros(M); or1g = np.zeros(M)
    for rnd in range(3 if dev_mode else 5):
        for j in range(M - 1): satt2[j] = 0; sacc2[j] = 0
        k0c = (ctypes.c_double * M)(*k0_arr); dlc = (ctypes.c_double * M)(*dl_arr)
        k4c = (ctypes.c_double * M)(*k4_arr); epc = (ctypes.c_double * M)(*eps_arr)
        Vc = (ctypes.c_double * M)(*V_arr); gmc = (ctypes.c_double * M)(*gam_arr)
        n4_avg = np.zeros(M)
        for _ in range(2 if dev_mode else 3):
            lib.cdt_muca_deo_run_block_123(
                reps2, k0c, dlc, k4c, epc, Vc, gmc, scale, MUCA_NBINS, B_lptr,
                M, min(M, n_threads), 40 if dev_mode else 80, 1000 if dev_mode else 1400,
                1, 1, ctypes.byref(par2), sw_rng2, wid2, ws2, None, None, satt2, sacc2,
            )
            lib.cdt_vpt_get_slot_stats(
                reps2, M,
                o0g.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
                o4g.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
                o41g.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
                or1g.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            )
            n4_avg += o4g
        n4_avg /= (2.0 if dev_mode else 3.0)
        accs_g = [float(sacc2[j]) / max(1, int(satt2[j])) for j in range(M - 1)]
        k4_tgt = np.array([float(np.clip(k4_arr[k] + np.clip(0.8 * 2.0 * eps0 * (n4_avg[k] - N4), -0.015, 0.015), 0.30, 3.0)) for k in range(M)])
        k4_poly = np.polyfit(gam_arr, k4_tgt, 2)
        if rnd <= (1 if dev_mode else 2):
            rejs = np.array([max(1.0 - a, 0.02) for a in accs_g], dtype=np.float64)
            cum = np.concatenate([[0.0], np.cumsum(rejs)])
            if float(cum[-1]) > 1e-6:
                gt = np.interp(np.linspace(0.0, float(cum[-1]), M), cum, gam_arr)
                gn = 0.4 * gam_arr + 0.6 * gt
                gn[0] = 0.0; gn[-1] = 1.0
                for k in range(1, M - 1):
                    gn[k] = float(np.clip(gn[k], gn[k - 1] + 0.015, 1.0 - (M - 1 - k) * 0.015))
                gam_arr = gn
        k4_arr = np.polyval(k4_poly, gam_arr)
    for i in range(M):
        lib.cdt_destroy(reps2[i])

    # Stage 3: Locked Production (gamma_0 = 0.0 exact unbiased Living attractor!) Warm & Cold!
    burn_blks = 4 if dev_mode else 16
    prod_blks = 10 if dev_mode else 32
    rpb = 80 if dev_mode else 160
    spr = 1000 if dev_mode else 1500
    assert abs(float(gam_arr[0])) == 0.0

    runs: Dict[str, Any] = {}
    for nm, cf in (("warm", 0), ("cold", 1)):
        k0c = (ctypes.c_double * M)(*k0_arr); dlc = (ctypes.c_double * M)(*dl_arr)
        k4c = (ctypes.c_double * M)(*k4_arr); epc = (ctypes.c_double * M)(*eps_arr)
        Vc = (ctypes.c_double * M)(*V_arr); gmc = (ctypes.c_double * M)(*gam_arr)
        sds = [ledger.derive(f"p3b_pr_{nm}_slot", i) for i in range(M)]
        reps = (ctypes.c_void_p * M)()
        lib.cdt_vpt_parallel_grow_gen(
            reps, M, min(M, n_threads), T, k0c, dlc, k4c, epc, Vc,
            (ctypes.c_uint64 * M)(*sds), (ctypes.c_int * M)(*([cf] * M)), TELE_MUCA, 20 * T, 190000,
        )
        sw_s = ledger.derive(f"p3b_pr_{nm}_swap", 0)
        sw_rng = (ctypes.c_uint64 * 2)(sw_s, (sw_s ^ 0x9E3779B97F4A7C15) | 1)
        wid = (ctypes.c_int * M)(*range(M)); ws = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
        wmin = (ctypes.c_int * M)(*range(M)); wmax = (ctypes.c_int * M)(*range(M))
        satt = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1))); sacc = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1)))
        par_st = ctypes.c_int(0)
        for _ in range(burn_blks):
            lib.cdt_muca_deo_run_block_123(
                reps, k0c, dlc, k4c, epc, Vc, gmc, scale, MUCA_NBINS, B_lptr,
                M, min(M, n_threads), rpb, spr, 1, 1, ctypes.byref(par_st), sw_rng, wid, ws, None, None, satt, sacc,
            )
        for i in range(M): wid[i] = i; ws[i] = 1 if i == 0 else 0; wmin[i] = i; wmax[i] = i
        for j in range(M - 1): satt[j] = 0; sacc[j] = 0
        st = np.zeros(18, dtype=np.float64); sv3 = np.zeros(T, dtype=np.int32)
        stp = st.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
        svp = sv3.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
        rt = 0; r1s = []; r32s = []; n04s = []; oms = []; profs = []; top_r1s = []; top_prts = []
        sn4 = np.zeros(M)
        o0p = np.zeros(M); o4p = np.zeros(M); o41p = np.zeros(M); or1p = np.zeros(M)
        for _ in range(prod_blks):
            rt += int(lib.cdt_muca_deo_run_block_123(
                reps, k0c, dlc, k4c, epc, Vc, gmc, scale, MUCA_NBINS, B_lptr,
                M, min(M, n_threads), rpb, spr, 1, 1, ctypes.byref(par_st), sw_rng, wid, ws, wmin, wmax, satt, sacc,
            ))
            lib.cdt_get_stats(reps[0], stp, svp, None, None)
            profs.append(sv3.copy())
            r1_0, _, _, _ = _fourier_profile_metrics(sv3)
            r1s.append(r1_0)
            r32s.append(float(st[5]) / max(float(st[4]), 1.0))
            n04s.append(float(st[0]) / max(float(st[6]), 1.0))
            oms.append(float(st[12]))
            lib.cdt_get_stats(reps[M - 1], stp, svp, None, None)
            tr1, _, _, tprt = _fourier_profile_metrics(sv3)
            top_r1s.append(tr1); top_prts.append(tprt)
            lib.cdt_vpt_get_slot_stats(
                reps, M,
                o0p.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
                o4p.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
                o41p.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
                or1p.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            )
            sn4 += o4p
        sn4 /= prod_blks
        m50 = sum(1 if lib.cdt_verify_mod50(reps[i]) != 0 else 0 for i in range(M))
        for i in range(M): lib.cdt_destroy(reps[i])
        al = m078.com_align_profiles(np.array(profs, dtype=np.int32))
        vbar = np.mean(al, axis=0); c3 = m078.fit_cos3_profile(vbar, N4)
        tblob = len(m078.find_connected_blob(vbar, v3_thresh=V3_BLOB_THRESH))
        accs = [float(sacc[j]) / max(1, int(satt[j])) for j in range(M - 1)]
        sig = 1.0 / math.sqrt(2.0 * eps0)
        h = max(1, prod_blks // 2)
        runs[nm] = {
            "RT": int(rt), "R1_mean": float(np.mean(r1s)),
            "R1_se": float(np.std(r1s, ddof=1) / math.sqrt(len(r1s))) if len(r1s) > 1 else 0.0,
            "R1_half_drift": abs(float(np.mean(r1s[h:])) - float(np.mean(r1s[:h]))),
            "R1_trace": [round(float(x), 5) for x in r1s],
            "r32_mean": float(np.mean(r32s)), "N0_over_N4_mean": float(np.mean(n04s)), "Omax_mean": float(np.mean(oms)),
            "cos3_R2": float(c3["R2"]), "T_blob": int(tblob),
            "min_acc": float(min(accs)), "mean_acc": float(np.mean(accs)), "accs": accs,
            "syed_theory": m122.syed_theoretical_rates(accs),
            "max_window_offset_sigma": float(max(abs((sn4[k] - N4) / sig) for k in range(M))),
            "top_slot_R1_min": float(min(top_r1s)), "top_slot_R1_max": float(max(top_r1s)),
            "top_slot_R1_mean": float(np.mean(top_r1s)), "top_slot_PR_t_mean": float(np.mean(top_prts)),
            "aligned_profile_mean": [float(x) for x in vbar],
            "raw_profs": [p.tolist() for p in profs],
            "mod50_fail": int(m50),
        }

    w, c = runs["warm"], runs["cold"]
    r1_gap = abs(w["R1_mean"] - c["R1_mean"])
    max_drift = max(w["R1_half_drift"], c["R1_half_drift"])
    rt_min = min(w["RT"], c["RT"])
    non_wrap = bool(w["T_blob"] < T and c["T_blob"] < T)
    spatial_closed = bool(non_wrap and rt_min >= RT_MIN_QUAL and r1_gap <= CLOSURE_TOL_R1 and max_drift <= DRIFT_TOL_R1 and (w["mod50_fail"] + c["mod50_fail"]) == 0)
    return {
        "anchor_kappa0": float(k0_liv), "anchor_delta": float(dl_liv),
        "N4": N4, "T": T, "M": M, "tele_permille": TELE_MUCA,
        "gamma_schedule": [float(x) for x in gam_arr],
        "K4_locked": [float(x) for x in k4_arr],
        "muca_scale": float(scale), "B_lock_span": float(np.max(B_free[mask_in]) - np.min(B_free[mask_in])),
        "warm": w, "cold": c,
        "R1_wc_gap": r1_gap, "max_R1_half_drift": max_drift, "rt_min": rt_min,
        "non_wrapping_ok": non_wrap,
        "spatial_closure_passed": spatial_closed,
        "mod50_fail": int(w["mod50_fail"] + c["mod50_fail"]),
        "elapsed_sec": float(time.time() - t0),
    }


def fit_weighted_uv_with_se_decomp(vols: List[Dict[str, Any]], key_val: str, key_se: str) -> Dict[str, Any]:
    """Weighted log-log power-law fit explicitly decomposing SE_WLS, SE_LOO, and reported max(SE_WLS, SE_LOO)."""
    base = m120a.fit_weighted_uv_power_law(vols, key_val, key_se)
    valid = [p for p in vols if p.get(key_val) is not None and math.isfinite(float(p[key_val])) and float(p[key_val]) > 0]
    if len(valid) < 3:
        base["se_wls"] = None
        base["se_loo"] = None
        base["dominant_se_source"] = None
        return base
    xs = np.array([math.log(float(p["N4"])) for p in valid], dtype=np.float64)
    ys = np.array([math.log(max(float(p[key_val]), 1e-12)) for p in valid], dtype=np.float64)
    ses = np.array([max(float(p[key_se]) / max(float(p[key_val]), 1e-9), 0.015) for p in valid], dtype=np.float64)
    ws = 1.0 / (ses * ses)
    S = np.sum(ws); Sx = np.sum(ws * xs); Sy = np.sum(ws * ys)
    Sxx = np.sum(ws * xs * xs); Sxy = np.sum(ws * xs * ys)
    det = S * Sxx - Sx * Sx
    se_wls = float(math.sqrt(S / det))
    loo_b = []
    for i in range(len(valid)):
        m = np.ones(len(valid), dtype=bool); m[i] = False
        Sm, Sxm, Sym = np.sum(ws[m]), np.sum(ws[m] * xs[m]), np.sum(ws[m] * ys[m])
        Sxxm, Sxym = np.sum(ws[m] * xs[m] * xs[m]), np.sum(ws[m] * xs[m] * ys[m])
        loo_b.append(float((Sm * Sxym - Sxm * Sym) / (Sm * Sxxm - Sxm * Sxm)))
    se_loo = float(math.sqrt((len(valid) - 1) / len(valid) * np.sum((np.array(loo_b) - np.mean(loo_b)) ** 2)))
    base["se_wls"] = se_wls
    base["se_loo"] = se_loo
    base["dominant_se_source"] = "SE_WLS" if se_wls >= se_loo else "SE_LOO"
    return base


def adjudicate(data: Dict[str, Any]) -> Dict[str, Any]:
    g0 = data["part_g0_mpmath"]
    st = data["part1_self_tests"]
    bo = data["part2_bakeoff"]["summary"]
    p3a = data["part3a_living_3arm"]["summary"]
    p3b = data["part3b_living_spatial_closure"]
    vols = data["part4_volumes"]

    n_nonwrap = 0; n_top_flat = 0; n_rt_ge2 = 0; n_closed = 0; n_drift_ok = 0; n_qual123 = 0
    max_off_all = 0.0; min_acc_all = 1.0
    tot_m50 = int(st["ST1_mod50_fail"] + st["ST2_mod50_fail"] + st["ST3_mod50_fail"] + st["ST4_mod50_fail"] + bo["mod50_fail"] + p3a["mod50_fail"] + p3b["mod50_fail"])
    tot_rt_all = 0
    for v in vols:
        max_off_all = max(max_off_all, v["warm"]["max_window_offset_sigma"], v["cold"]["max_window_offset_sigma"])
        min_acc_all = min(min_acc_all, v["warm"]["min_acc"], v["cold"]["min_acc"])
        tot_m50 += int(v["warm"]["mod50_fail"] + v["cold"]["mod50_fail"])
        tot_rt_all += int(v["warm"]["RT"] + v["cold"]["RT"])
        if v["non_wrapping_ok"]: n_nonwrap += 1
        if v["top_slot_flattened_ok"]: n_top_flat += 1
        if v["multi_rt_ok"]: n_rt_ge2 += 1
        if v["two_start_closed_ok"]: n_closed += 1
        if v["drift_settled_ok"]: n_drift_ok += 1
        if v["continuum_point_qualified_123"]: n_qual123 += 1

    nw_vols = [v for v in vols if v["non_wrapping_ok"]]
    uv_nw = fit_weighted_uv_with_se_decomp(nw_vols, "a_lPl_2d", "a_lPl_2d_se")
    uv_nw_deb = fit_weighted_uv_with_se_decomp(nw_vols, "a_lPl_2d_debiased", "a_lPl_2d_debiased_se")
    uv_nw_B = fit_weighted_uv_with_se_decomp(nw_vols, "a_lPl_2d_B", "a_lPl_2d_B_se")
    uv_all_desc = fit_weighted_uv_with_se_decomp(vols, "a_lPl_2d", "a_lPl_2d_se")
    uv_all_desc_deb = fit_weighted_uv_with_se_decomp(vols, "a_lPl_2d_debiased", "a_lPl_2d_debiased_se")
    uv_all_desc_B = fit_weighted_uv_with_se_decomp(vols, "a_lPl_2d_B", "a_lPl_2d_B_se")
    qvols = [v for v in vols if v["continuum_point_qualified_123"]]
    uv_qual = fit_weighted_uv_with_se_decomp(qvols, "a_lPl_2d", "a_lPl_2d_se")
    uv_qual_deb = fit_weighted_uv_with_se_decomp(qvols, "a_lPl_2d_debiased", "a_lPl_2d_debiased_se")
    uv_qual_B = fit_weighted_uv_with_se_decomp(qvols, "a_lPl_2d_B", "a_lPl_2d_B_se")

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
        "G0_mpmath_55dps_mod123": bool(g0["passed"]),
        "G1_virgin_stream_disjoint": bool(data["seed_audit"]["unique_keys"] == data["seed_audit"]["total_allocs"]),
        "G2_pachner_teleport_qvar_muca_swap_db_fsm_mod50": bool(st["passed"] and tot_m50 == 0),
        "H1_equal_compute_qvar_deo_beats_k0pt_flattening_and_rt": bool(
            bo["exact_equal_compute_all_3_arms"]
            and bo["qvar_arms_strictly_flatten_over_k0PT"]
            and bo["best_qvar_beats_k0PT_RT"]
            and bo["mod50_fail"] == 0
        ),
        "H2A_settled_living_clifford_clr_3arm_separation": h2a_ok,
        "H2B_living_attractor_joint_bare_and_spatial_closure": bool(h2a_ok and p3b["spatial_closure_passed"]),
        "H3_verified_flattened_nonwrapping_multi_rt_ladder": bool(
            n_nonwrap == len(vols)
            and n_top_flat == len(vols)
            and max_off_all < 1.50
            and min_acc_all >= 0.25
            and n_rt_ge2 >= 3
        ),
        "H4_strict_5gate_qualified_uv_continuum_fit": bool(
            n_qual123 >= 3 and uv_qual["n_pts"] >= 3
        ),
    }

    return {
        "n_volumes": len(vols),
        "n_non_wrapping": n_nonwrap,
        "n_top_slot_flattened": n_top_flat,
        "n_multi_rt_ge2": n_rt_ge2,
        "n_two_start_closed": n_closed,
        "n_drift_settled": n_drift_ok,
        "n_continuum_qualified_123": n_qual123,
        "total_RT_all_volumes": tot_rt_all,
        "max_window_offset_sigma_all": max_off_all,
        "min_swap_acc_all": min_acc_all,
        "total_mod50_fail": tot_m50,
        "uv_fit_all_nonwrapping": uv_nw,
        "uv_fit_all_nonwrapping_debiased": uv_nw_deb,
        "uv_fit_all_nonwrapping_method_B": uv_nw_B,
        "uv_fit_all_volumes_descriptive": uv_all_desc,
        "uv_fit_all_volumes_descriptive_debiased": uv_all_desc_deb,
        "uv_fit_all_volumes_descriptive_method_B": uv_all_desc_B,
        "uv_fit_strictly_qualified_123": uv_qual,
        "uv_fit_strictly_qualified_123_debiased": uv_qual_deb,
        "uv_fit_strictly_qualified_123_method_B": uv_qual_B,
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

    fig, axes = plt.subplots(2, 3, figsize=(17.0, 9.8), dpi=160)
    fig.subplots_adjust(left=0.055, right=0.98, top=0.90, bottom=0.07, wspace=0.25, hspace=0.33)
    fig.suptitle(
        f"EXP-LP-123 (Rung 2.26): Parseval Q_var Furnace-Plateau DEO & Living Joint Bare+Spatial Closure "
        f"[ns=0x{data['philox_namespace']:04X}, LivJoint={s['gates']['H2B_living_attractor_joint_bare_and_spatial_closure']}, "
        f"Qual5={s['n_continuum_qualified_123']}/{s['n_volumes']}, RT_tot={s['total_RT_all_volumes']}]",
        fontsize=11.0, fontweight="bold", y=0.965,
    )

    # Panel A: Equal-Compute 3-Way Bake-Off (RT + Top-Slot PR_t Flattening)
    ax = axes[0, 0]
    arm_names = ["DEO_k0PT_122", "DEO_Qvar_Uniform", "DEO_Qvar_Furnace"]
    arm_lbls = ["DEO k0-PT\n(EXP-122)", "DEO Q_var\n(Uniform)", "DEO Q_var\n(Furnace)"]
    rt_w = [bo["arms"][a]["warm"]["RT"] for a in arm_names]
    rt_c = [bo["arms"][a]["cold"]["RT"] for a in arm_names]
    xb = np.arange(len(arm_names)); wb = 0.34
    ax.bar(xb - wb / 2, rt_w, wb, color="#EA580C", label="Warm Start RT")
    ax.bar(xb + wb / 2, rt_c, wb, color="#2563EB", label="Cold Start RT")
    ymx = max(max(rt_w + rt_c), 1)
    ax.set_ylim(0, ymx * 1.45 + 1.5)
    for i, a in enumerate(arm_names):
        arm = bo["arms"][a]
        ax.text(i, max(rt_w[i], rt_c[i]) + max(0.4, 0.06 * ymx),
                f"tot={arm['RT_total']}\nPRt={arm['top_PR_t_min']:.2f}\nd={arm['R1_wc_gap']:.3f}", ha="center", fontsize=7.5)
    ax.set_xticks(xb); ax.set_xticklabels(arm_lbls, fontsize=8.4)
    ax.set_ylabel("Full Round Trips (3-state FSM)")
    ax.set_title("A. Equal-Compute Bake-Off (100% Matched Moves)", fontsize=9.6, fontweight="bold")
    ax.legend(fontsize=7.4, loc="upper left"); ax.grid(axis="y", alpha=0.25)

    # Panel B: Part 3A Living CliffordCLR 3-Arm Bare-Coupling Convergence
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
    ax.set_title(f"B. Living 3-Arm (k0*={p3s['kappa0_living_mean']:.3f}, gap={p3s['kappa0_living_wc_gap']:.4f})", fontsize=9.5, fontweight="bold")
    ax.legend(fontsize=7.2, loc="best"); ax.grid(alpha=0.25)

    # Panel C: Part 3B Living-Attractor Spatial Closure (Warm vs Cold R1 Traces + Profile)
    ax = axes[0, 2]
    tr_w = p3b["warm"]["R1_trace"]; tr_c = p3b["cold"]["R1_trace"]
    ax.plot(np.arange(len(tr_w)), tr_w, "-o", ms=3.0, lw=1.5, color="#EA580C", label=f"Warm R1={p3b['warm']['R1_mean']:.3f} (RT={p3b['warm']['RT']})")
    ax.plot(np.arange(len(tr_c)), tr_c, "-s", ms=3.0, lw=1.5, color="#2563EB", label=f"Cold R1={p3b['cold']['R1_mean']:.3f} (RT={p3b['cold']['RT']})")
    ax.axhline(p3b["warm"]["R1_mean"], color="#EA580C", ls="--", lw=1.0, alpha=0.6)
    ax.axhline(p3b["cold"]["R1_mean"], color="#2563EB", ls="--", lw=1.0, alpha=0.6)
    ax.set_xlabel("Production Block (slot 0, gamma=0 Exact Living Attractor)")
    ax.set_ylabel("Dipole Order Parameter R1")
    ax.set_ylim(0.0, 0.72)
    ax.set_title(
        f"C. Living Spatial Closure (gap={p3b['R1_wc_gap']:.4f}, drift={p3b['max_R1_half_drift']:.4f}, PASS={p3b['spatial_closure_passed']})",
        fontsize=9.0, fontweight="bold",
    )
    ax.legend(fontsize=7.3, loc="upper right"); ax.grid(alpha=0.25)

    # Panel D: Part 4 Canonical 4-Volume Two-Start R1 Closure, RT & Top-Slot PR_t
    ax = axes[1, 0]
    xl = [f"{v['N4']/1000:.1f}k\n(T={v['T']})" for v in vols]
    x = np.arange(len(vols)); w = 0.36
    r1_w = [v["warm"]["R1_mean"] for v in vols]; r1_we = [v["warm"]["R1_se"] for v in vols]
    r1_c = [v["cold"]["R1_mean"] for v in vols]; r1_ce = [v["cold"]["R1_se"] for v in vols]
    ax.bar(x - w / 2, r1_w, w, yerr=r1_we, capsize=4, color="#EA580C", label="Warm Start R1")
    ax.bar(x + w / 2, r1_c, w, yerr=r1_ce, capsize=4, color="#2563EB", label="Cold Start R1")
    for i, v in enumerate(vols):
        ax.text(i, max(r1_w[i], r1_c[i]) + 0.035,
                f"d={v['R1_wc_gap']:.3f}\nRT={v['warm']['RT']}/{v['cold']['RT']}\nPRt={v['top_PR_t_min']:.2f}", ha="center", fontsize=7.1)
    ax.set_xticks(x); ax.set_xticklabels(xl, fontsize=8.4)
    ax.set_ylabel("Global Dipole Order Parameter R1"); ax.set_ylim(0.0, 0.76)
    ax.set_title("D. 4-Volume Canonical Furnace Q_var-DEO Closure", fontsize=9.6, fontweight="bold")
    ax.legend(fontsize=7.3, loc="upper right"); ax.grid(axis="y", alpha=0.25)

    # Panel E: Pooled Slice Profiles (distinguishing verified non-wrapping vs Warm-wrapping volumes)
    ax = axes[1, 1]
    cols_p = ["#2563EB", "#059669", "#D97706", "#7C3AED"]
    for i, v in enumerate(vols):
        T_v = v["T"]
        prof = np.array(v["pooled_profile_mean"], dtype=np.float64)
        ts_c = np.arange(T_v) - T_v / 2.0
        nw = bool(v["non_wrapping_ok"])
        ls = "-" if nw else "--"
        if nw:
            lbl_e = f"{v['N4']/1000:.1f}k T={T_v} [non-wrap] W/C/P={v['warm']['T_blob']}/{v['cold']['T_blob']}/{v['T_blob_pooled']}"
        else:
            lbl_e = f"{v['N4']/1000:.1f}k T={T_v} [WARM WRAPS {v['warm']['T_blob']}/{T_v}; P={v['T_blob_pooled']}]"
        ax.plot(ts_c / T_v, prof / max(float(np.max(prof)), 1.0), lw=1.8, ls=ls, color=cols_p[i % len(cols_p)], label=lbl_e)
    ax.set_xlabel("Centered Periodic Ring Coordinate (t - T/2) / T")
    ax.set_ylabel("Normalized Slice 3-Volume V3(t) / V3_max")
    ax.set_title("E. Pooled Slice Profiles (Solid=Non-Wrap, Dashed=Wrap)", fontsize=9.1, fontweight="bold")
    ax.legend(fontsize=6.8, loc="upper right"); ax.grid(alpha=0.25)

    # Panel F: 5-Gate Qualified UV Scaling a / l_Pl (N_4)
    ax = axes[1, 2]
    n4s = np.array([v["N4"] for v in vols], dtype=np.float64)
    als = np.array([v["a_lPl_2d"] for v in vols], dtype=np.float64)
    ases = np.array([v["a_lPl_2d_se"] for v in vols], dtype=np.float64)
    for i, v in enumerate(vols):
        if not math.isfinite(als[i]) or als[i] <= 0:
            continue
        if v["continuum_point_qualified_123"]:
            mk, col, lbl = "o", "#059669", "5-Gate Qualified"
        elif v["non_wrapping_ok"]:
            mk, col, lbl = "^", "#D97706", "Unqualified (non-wrap)"
        else:
            mk, col, lbl = "x", "#DC2626", "Unqualified (Warm wraps)"
        ax.errorbar([n4s[i]], [als[i]], yerr=[ases[i] if math.isfinite(ases[i]) else 0.0], fmt=mk, color=col, ms=7.5, capsize=4, label=lbl)
    uv_q = s["uv_fit_strictly_qualified_123"]
    uv_nw = s["uv_fit_all_nonwrapping"]
    uv_use = uv_q if (uv_q["beta"] is not None) else uv_nw
    if uv_use["beta"] is not None:
        use_ids = set(uv_use.get("ids", []))
        n4_fit = [v["N4"] for v in vols if v["id"] in use_ids] or list(n4s)
        xg = np.linspace(min(n4_fit) * 0.94, max(n4_fit) * 1.06, 60)
        yg = np.exp(uv_use["c0"] + uv_use["beta"] * np.log(xg))
        tag_u = "Qual5" if uv_q["beta"] is not None else f"NW{uv_use['n_pts']}(desc)"
        dom = uv_use.get("dominant_se_source") or "SE"
        ax.plot(xg, yg, "--", color="#111827", lw=1.4,
                label=f"{tag_u} beta={uv_use['beta']:+.3f}+/-{uv_use['beta_se']:.3f} ({dom})")
    handles, labels = ax.get_legend_handles_labels()
    by_lbl = dict(zip(labels, handles))
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel("4-Volume N_4 (log scale)"); ax.set_ylabel("a / l_Pl (Method A, log scale)")
    ax.set_title(f"F. UV Scaling a/l_Pl(N_4) (5-Gate Qual={s['n_continuum_qualified_123']}/{s['n_volumes']})", fontsize=9.6, fontweight="bold")
    if by_lbl:
        ax.legend(by_lbl.values(), by_lbl.keys(), fontsize=7.3, loc="best")
    ax.grid(True, which="both", alpha=0.25)

    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png, dpi=160)
    plt.close(fig)


def run_r2_remediation() -> None:
    """Preserves locked R1 receipt byte-for-byte untouched and issues a clean R2 companion receipt + figure:
      - Verifies locked R1 receipt against its `.sha256` sidecar;
      - Re-adjudicates all three `uv_fit_all_nonwrapping*` regressions strictly over `non_wrapping_ok` volumes
        while retaining separately named `uv_fit_all_volumes_descriptive*` fits (closing R1 P1.1);
      - Adds explicit `equal_compute_scope` + calibration move counts (closing R1 P2.2);
      - Runs upgraded G0 (with 5-gate witnesses) and upgraded independent-recomputation MUCA ST3 check (closing R1 P2.3);
      - Writes `exp_lp123_r2_remediation_results.json`, `.sha256`, and `fig150_r2_exp_lp123_remediated.png`."""
    prov_start = _git_provenance_123()
    expected_sha = RESULTS_SHA.read_text(encoding="utf-8").strip().split()[0]
    actual_sha = hashlib.sha256(RESULTS_JSON.read_bytes()).hexdigest()
    if actual_sha != expected_sha:
        raise RuntimeError(f"Locked R1 SHA-256 mismatch: {actual_sha} != {expected_sha}")
    r1_data = json.loads(RESULTS_JSON.read_text(encoding="utf-8"))

    # Add P2.2 equal-compute scope disclosure cleanly to companion copy
    r2_data = json.loads(json.dumps(r1_data))
    bo_s = r2_data["part2_bakeoff"]["summary"]
    bo_s["equal_compute_scope"] = "locked_burn_plus_production_only"
    bo_s["preproduction_calibration_moves_excluding_growth"] = {
        "DEO_k0PT_122": 69120000,
        "DEO_Qvar_Uniform": 45632000,
        "DEO_Qvar_Furnace": 78560000,
    }

    # Re-adjudicate with fixed non_wrapping_ok filter + separately named all-volume descriptive fits (P1.1)
    r2_data["summary"] = adjudicate(r2_data)

    # Upgraded G0 (explicit 5-gate witnesses) and upgraded independent-recomputation ST1-ST4 self-checks (P2.3)
    g0_r2 = run_g0_mpmath_gate()
    ledger_r2 = m119.PhiloxStreamLedger(PHILOX_NAMESPACE_DEV)
    with tempfile.TemporaryDirectory() as td:
        lib, c_meta_r2 = compile_exp123_lib(td)
        st_r2 = run_engine_self_tests(lib, ledger_r2)

    prov_end = _git_provenance_123()
    r2_data["remediation_r2"] = {
        "status": "R2_COMPANION_REMEDIATION_OF_LOCKED_R1_RECEIPT",
        "no_new_simulation_run": True,
        "source_r1_receipt_relpath": str(RESULTS_JSON.relative_to(REPO_ROOT)),
        "source_r1_receipt_sha256": actual_sha,
        "fixes_applied": [
            "P1.1: Filtered uv_fit_all_nonwrapping{,_debiased,_method_B} strictly by non_wrapping_ok (3 vols: V1_5k, V2_6p5k, V3_9k), raising Method A SE from 0.130721 (SE_WLS) to 0.285621 (SE_LOO, 2.18x); retained separately named uv_fit_all_volumes_descriptive* (4 vols); updated fig150_r2 Panels E and F.",
            "P2.2: Scoped Part 2 exact equal-compute parity explicitly to locked burn-in + production (100.8M moves/start) and recorded pre-production calibration budgets excluding growth (69.120M, 45.632M, 78.560M).",
            "P2.3: Upgraded cdt_audit_muca_swap_db_123 to independently recompute R_1 and B(R_1) directly from slice_v3[] and added explicit 5-gate numerical witnesses to G0.",
        ],
        "r2_git_head_sha_start": prov_start["git_head_sha"],
        "r2_git_head_sha_end": prov_end["git_head_sha"],
        "r2_git_dirty": bool(prov_start["git_dirty"] or prov_end["git_dirty"]),
        "r2_script_sha256": prov_start["script_sha256"],
        "r2_c_source_sha256": c_meta_r2["c_source_sha256"],
        "r2_upgraded_g0_mpmath": g0_r2,
        "r2_upgraded_engine_self_tests": st_r2,
    }
    r2_data = m119._sanitize_json(r2_data)
    payload = json.dumps(r2_data, indent=2, allow_nan=False)
    if "/Users/" in payload:
        raise RuntimeError("Local workstation path leak detected in EXP-LP-123 R2 remediation JSON!")
    R2_RESULTS_JSON.write_text(payload + "\n", encoding="utf-8")
    digest = hashlib.sha256(R2_RESULTS_JSON.read_bytes()).hexdigest()
    R2_RESULTS_SHA.write_text(f"{digest}  {R2_RESULTS_JSON.name}\n", encoding="utf-8")
    generate_figure(r2_data, R2_FIGURE_PNG)

    s = r2_data["summary"]
    print("=== EXP-LP-123 R2 COMPANION REMEDIATION ===", flush=True)
    print(f"  Verified locked R1 SHA-256: {actual_sha}", flush=True)
    print(f"  UV fit (non-wrapping 3): {s['uv_fit_all_nonwrapping']}", flush=True)
    print(f"  UV fit (all 4 desc):     {s['uv_fit_all_volumes_descriptive']}", flush=True)
    print(f"  UV fit (5-gate qual):    {s['uv_fit_strictly_qualified_123']}", flush=True)
    print(f"  Upgraded G0 passed={g0_r2['passed']} max_err={g0_r2['max_err']:.2e} | ST3_msw={st_r2['ST3_muca_6param_swap_db_err']:.2e}", flush=True)
    print(f"  Wrote {R2_RESULTS_JSON.relative_to(REPO_ROOT)} (sha256={digest[:16]}...) and {R2_FIGURE_PNG.relative_to(REPO_ROOT)}", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser(description="EXP-LP-123: Parseval Q_var Furnace-Plateau DEO & Living Joint Closure")
    ap.add_argument("--mode", choices=["dev", "conf"], default="conf")
    ap.add_argument("--threads", type=int, default=8)
    ap.add_argument("--no-write-receipt", action="store_true")
    ap.add_argument("--remediate-r2", action="store_true", help="Issue clean R2 companion receipt + figure from locked R1 receipt")
    args = ap.parse_args()
    if args.remediate_r2:
        run_r2_remediation()
        return

    t0 = time.time()
    prov_start = _git_provenance_123()
    dev_mode = args.mode == "dev"
    ns = PHILOX_NAMESPACE_DEV if dev_mode else PHILOX_NAMESPACE_CONF
    ledger = m119.PhiloxStreamLedger(ns)
    n_threads = max(1, min(args.threads, 8))

    g0 = run_g0_mpmath_gate()
    print(f"[G0 55-dps mpmath Mod 123] passed={g0['passed']} max_err={g0['max_err']:.2e}", flush=True)

    with tempfile.TemporaryDirectory() as td:
        lib, c_meta = compile_exp123_lib(td)
        st = run_engine_self_tests(lib, ledger)
        print(
            f"[Part 1 Engine ST1-ST4] passed={st['passed']} "
            f"ST1_pach7={st['ST1_pachner7_qvar_db_err']:.2e} (drift={st['ST1_pachner7_qvar_action_drift']:.2e}) "
            f"ST2_qtele={st['ST2_qvar_tele_db_err']:.2e} ({100*st['ST2_qvar_tele_acc_rate']:.1f}%) "
            f"ST2_mtele={st['ST2_muca_tele_db_err']:.2e} ({100*st['ST2_muca_tele_acc_rate']:.1f}%) "
            f"ST3_qsw={st['ST3_qvar_6param_swap_db_err']:.2e} ST3_msw={st['ST3_muca_6param_swap_db_err']:.2e} "
            f"ST4_rate={st['ST4_deo_ballistic_rate']:.2f}",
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
            f"dl*={dl_liv:.4f} | standalone R1_gap={p3s['R1_living_wc_gap']:.4f} ({p3s['elapsed_sec']:.1f}s)",
            flush=True,
        )

        print(f"\n[Part 3B Living-Attractor Spatial Closure at live (k0*={k0_liv:.4f}, dl*={dl_liv:.4f}) via MUCA-DEO]...", flush=True)
        p3b = run_part3b_living_attractor_spatial_closure(lib, k0_liv, dl_liv, n_threads, ledger, dev_mode)
        print(
            f"  [Living Spatial Closure] RT={p3b['warm']['RT']}/{p3b['cold']['RT']} "
            f"R1={p3b['warm']['R1_mean']:.4f}/{p3b['cold']['R1_mean']:.4f} gap={p3b['R1_wc_gap']:.4f} "
            f"drift={p3b['max_R1_half_drift']:.4f} cos3={p3b['warm']['cos3_R2']:.3f}/{p3b['cold']['cos3_R2']:.3f} "
            f"T_blob={p3b['warm']['T_blob']}/{p3b['cold']['T_blob']}/{p3b['T']} PASS={p3b['spatial_closure_passed']} ({p3b['elapsed_sec']:.1f}s)",
            flush=True,
        )

        print("\n[Part 4 4-Volume Non-Wrapping Continuum UV Ladder (Furnace-Plateau Parseval Q_var-DEO)]...", flush=True)
        ladder = DEV_VOLUME_LADDER if dev_mode else CONF_VOLUME_LADDER
        vols_out: List[Dict[str, Any]] = []
        for pt in ladder:
            tv = time.time()
            N4 = float(pt["N4"]); T = int(pt["T"]); M = int(pt["M"])
            mu_max = float(pt["mu_max"])
            steps_v = [int(pt["spr_low"])] * 12 + [int(pt["spr_furn"])] * 4
            cal = calibrate_qvar_ladder_123(
                lib, T, N4, M, KAPPA0_CANON, DELTA_CANON, float(pt["k4_init"]),
                mu_max, TELE_QVAR, True, n_threads, ledger, f"p4_{pt['id']}", dev_mode,
            )
            cal_min = min(cal["cal_acc_last"][:12]) if cal["cal_acc_last"] else 0.0
            print(
                f"\n[Part 4 {pt['id']}] N4={int(N4)} T={T} (T/N4^0.25={T/N4**0.25:.2f}) M={M} "
                f"mu=[0..{mu_max:.5f}] K4=[{cal['k4_arr'][0]:.4f}..{cal['k4_arr'][-1]:.4f}] cal_minAcc={cal_min:.2f}",
                flush=True,
            )
            rw = run_locked_qvar_ensemble_123(
                lib, cal, T, N4, int(pt["burn_blks"]), int(pt["prod_blks"]),
                int(pt["rpb"]), steps_v, False, n_threads, ledger, f"p4_{pt['id']}_w", store_raw_profs=True,
            )
            print(
                f"  [WARM] R1={rw['R1_mean']:.4f} drift={rw['R1_half_drift']:.4f} c3R2={rw['cos3_R2']:.3f} "
                f"T_blob={rw['T_blob']}/{T} RT={rw['RT']} full={rw['n_walkers_full_span']}/{M} "
                f"minAcc={rw['min_acc']:.2f} maxOff={rw['max_window_offset_sigma']:.2f}s "
                f"TOP(PRt={rw['top_slot_PR_t_mean']:.3f},R1={rw['top_slot_R1_mean']:.3f}) ({rw['elapsed_sec']:.1f}s)",
                flush=True,
            )
            rc = run_locked_qvar_ensemble_123(
                lib, cal, T, N4, int(pt["burn_blks"]), int(pt["prod_blks"]),
                int(pt["rpb"]), steps_v, True, n_threads, ledger, f"p4_{pt['id']}_c", store_raw_profs=True,
            )
            print(
                f"  [COLD] R1={rc['R1_mean']:.4f} drift={rc['R1_half_drift']:.4f} c3R2={rc['cos3_R2']:.3f} "
                f"T_blob={rc['T_blob']}/{T} RT={rc['RT']} full={rc['n_walkers_full_span']}/{M} "
                f"minAcc={rc['min_acc']:.2f} maxOff={rc['max_window_offset_sigma']:.2f}s "
                f"TOP(PRt={rc['top_slot_PR_t_mean']:.3f},R1={rc['top_slot_R1_mean']:.3f}) ({rc['elapsed_sec']:.1f}s)",
                flush=True,
            )

            pooled = m119.pool_stationary_vpt_replicas([rw["_rep119"], rc["_rep119"]], pt["id"], pt["id"])
            del rw["_rep119"]; del rc["_rep119"]
            if "replica_raw_profs" in pooled:
                del pooled["replica_raw_profs"]

            vbar_p = np.array(pooled["mean_profile"], dtype=np.float64)
            c3_p = m078.fit_cos3_profile(vbar_p, N4)
            T_blob_p = len(m078.find_connected_blob(vbar_p, v3_thresh=V3_BLOB_THRESH))

            r1_gap = abs(rw["R1_mean"] - rc["R1_mean"])
            max_r1_drift = max(rw["R1_half_drift"], rc["R1_half_drift"])
            rt_min = min(rw["RT"], rc["RT"])
            top_pr_t_min = min(rw["top_slot_PR_t_mean"], rc["top_slot_PR_t_mean"])
            top_r1_max = max(rw["top_slot_R1_mean"], rc["top_slot_R1_mean"])
            loo_tb_min = min(rw["loo_T_blob_min"], rc["loo_T_blob_min"])
            loo_tb_max = max(rw["loo_T_blob_max"], rc["loo_T_blob_max"])

            non_wrap_ok = bool(rw["T_blob"] < T and rc["T_blob"] < T and T_blob_p < T and loo_tb_max < T)
            top_flat_ok = bool(top_pr_t_min >= TOP_PR_T_MIN and top_r1_max <= TOP_R1_MAX)
            multi_rt_ok = bool(rt_min >= RT_MIN_QUAL)
            closed_ok = bool(r1_gap <= CLOSURE_TOL_R1)
            drift_ok = bool(max_r1_drift <= DRIFT_TOL_R1)
            qual_123 = bool(non_wrap_ok and top_flat_ok and multi_rt_ok and closed_ok and drift_ok)

            est_reg = dict(pooled.get("estimator_regime", {}))
            est_reg["true_max_window_offset_sigma"] = float(max(rw["max_window_offset_sigma"], rc["max_window_offset_sigma"]))

            print(
                f"  [POOL] a/lPl={pooled['a_lPl_2d']:.4f}+/-{pooled['a_lPl_2d_se']:.4f} "
                f"(deb={pooled['a_lPl_2d_debiased']:.4f}) |W-C gap|={r1_gap:.4f} drift={max_r1_drift:.4f} "
                f"rt_min={rt_min} topFlat={top_flat_ok} T_blob={T_blob_p}/{T} Qual5={qual_123}",
                flush=True,
            )

            vols_out.append({
                "id": pt["id"], "N4": N4, "T": T, "T_over_N4_q": float(T / (N4 ** 0.25)),
                "M": M, "mu_max": mu_max, "slot_steps": steps_v,
                "mu_schedule": [float(x) for x in cal["mu_arr"]],
                "K4_locked": [float(x) for x in cal["k4_arr"]],
                "eps_schedule": [float(x) for x in cal["eps_arr"]],
                "warm": rw, "cold": rc,
                "R1_wc_gap": r1_gap, "max_R1_half_drift": max_r1_drift, "rt_min": rt_min,
                "top_PR_t_min": top_pr_t_min, "top_R1_max": top_r1_max,
                "T_blob_pooled": int(T_blob_p), "loo_T_blob_min": int(loo_tb_min), "loo_T_blob_max": int(loo_tb_max),
                "cos3_R2_pooled": float(c3_p["R2"]), "w_pooled": float(c3_p["w"]),
                "v_stalk_over_A_pooled": float(c3_p["v_stalk"] / max(float(c3_p["A"]), 1.0)),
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
                "top_slot_flattened_ok": top_flat_ok,
                "multi_rt_ok": multi_rt_ok,
                "two_start_closed_ok": closed_ok,
                "drift_settled_ok": drift_ok,
                "continuum_point_qualified_123": qual_123,
                "elapsed_sec": float(time.time() - tv),
            })

    prov_end = _git_provenance_123()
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
        "experiment": "EXP-LP-123",
        "title": "Parseval Q_var Furnace-Plateau DEO, 5-Gate Verified-Flattening UV Ladder & Living Joint Bare+Spatial Closure on 4D CDT",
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
    print("\n=== EXP-LP-123 SUMMARY ===", flush=True)
    print(f"  Overall PASS: {s['overall_pass']} ({data['elapsed_sec']:.1f}s)", flush=True)
    for k, v in s["gates"].items():
        print(f"    {k}: {v}", flush=True)
    print(
        f"  Non-wrapping={s['n_non_wrapping']}/{s['n_volumes']} | TopFlat={s['n_top_slot_flattened']}/{s['n_volumes']} | "
        f"Multi-RT(>=2)={s['n_multi_rt_ge2']}/{s['n_volumes']} | Closed={s['n_two_start_closed']}/{s['n_volumes']} | "
        f"DriftOK={s['n_drift_settled']}/{s['n_volumes']} | 5-Gate Qual={s['n_continuum_qualified_123']}/{s['n_volumes']} | "
        f"Total RT={s['total_RT_all_volumes']}",
        flush=True,
    )
    print(f"  UV fit (all non-wrapping):      {s['uv_fit_all_nonwrapping']}", flush=True)
    print(f"  UV fit (5-gate qualified):      {s['uv_fit_strictly_qualified_123']}", flush=True)

    if not args.no_write_receipt and not dev_mode:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        payload = json.dumps(data, indent=2, allow_nan=False)
        if "/Users/" in payload:
            raise RuntimeError("Local workstation path leak detected in EXP-LP-123 JSON!")
        RESULTS_JSON.write_text(payload + "\n", encoding="utf-8")
        digest = hashlib.sha256(RESULTS_JSON.read_bytes()).hexdigest()
        RESULTS_SHA.write_text(f"{digest}  {RESULTS_JSON.name}\n", encoding="utf-8")
        generate_figure(data, FIGURE_PNG)
        print(f"  Wrote {RESULTS_JSON.relative_to(REPO_ROOT)} (sha256={digest[:16]}...) and {FIGURE_PNG.relative_to(REPO_ROOT)}", flush=True)
    elif dev_mode and not args.no_write_receipt:
        tmp_fig = Path("/tmp/fig150_dev_preview.png")
        generate_figure(data, tmp_fig)
        print(f"  [dev] Verified figure rendering -> {tmp_fig}", flush=True)


if __name__ == "__main__":
    main()
