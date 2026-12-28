#!/usr/bin/env python3
"""
EXP-LP-129 (Rung 2.32 / Target 3C-2 Full Physics Track — Stage 2):
Minimax Dual-Branch Syed Equirejection (`M = 10-12`, `QT_SCALE = 4.2`), End-to-End
Deletion-Level Shift-Refitting Block-JK SEs, & Decisive 3-Arm 4D CDT Continuum-Scaling Test
(Arm A Fixed `(2.20, 0.60)` vs. Arm B Route-#2 RG-Flow vs. Arm C Autonomous Living `CliffordCLR`)
==================================================================================================

Companion empirical verification of Lean 4 Module 129 (`3,467` Unified Lean 4 Nodes):
  Foundation/Rung2_Matter_3D/FourDMinimaxDualBranchEquirejectionAndThreeArmContinuumFlowLaw.lean

Core paradigm:
  "No AI, No Neural Networks — All Physics, Mathematics, and Geometry —
   ALWAYS ON A LIVING LATTICE (dK/dt != 0)."

Virgin stream namespaces (verified unused across entire repository):
  - DEV:  0x21BD
  - CONF: 0x21BE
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
from typing import Any, Dict, List, Tuple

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
from experiments.lattice_physics import exp_lp126_4d_syed_optimal_bti_scale_matched_ring_and_teleport_closure as m126
from experiments.lattice_physics import exp_lp127_4d_closed_loop_bti_cubic_umbrella_and_trace_auditable_closure as m127
from experiments.lattice_physics import exp_lp128_4d_allcold_gain_fitted_alignment_and_living_volume_flow as m128

RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"
RESULTS_JSON = RESULTS_DIR / "exp_lp129_results.json"
RESULTS_SHA = RESULTS_DIR / "exp_lp129_results.json.sha256"
FIGURE_PNG = FIGURES_DIR / "fig156_exp_lp129_3arm_continuum_fixed_vs_rg_vs_living.png"
LEAN_MODULE_PATH = (
    REPO_ROOT
    / "Foundation/Rung2_Matter_3D/FourDMinimaxDualBranchEquirejectionAndThreeArmContinuumFlowLaw.lean"
)

# Virgin Rung 2.32 stream namespaces (verified unused across repository)
PHILOX_NAMESPACE_DEV = 0x21BD
PHILOX_NAMESPACE_CONF = 0x21BE

QT_NBINS_129 = 64
QT_SCALE_129 = 4.2   # Expanded from 3.2 -> 4.2 to guarantee 0 quadratic-tail escapes up to 12.5k!
WB_JOINT = 0.50
TELE_V_129 = 60
TELE_B_129 = 180
P_PACH_129 = 1.0 - (TELE_V_129 + TELE_B_129) / 1000.0

# Completely Unloosened Qualification Thresholds (Modules 123-129, min_acc >= 0.25!)
CLOSURE_TOL_R1 = 0.06
DRIFT_TOL_R1 = 0.08
RT_MIN_QUAL = 2
TOP_PR_T_MIN = 0.85
TOP_R1_MAX = 0.12
TOP_PR_B_MIN = 0.85
TOP_B1_MAX = 0.12
V3_BLOB_THRESH = 55.0
ALIGN_OFFSET_TOL = 1.0
MIN_ACC_GATE = 0.25
FLOW_SPAN_K0_TOL = 0.10
FLOW_SPAN_DL_TOL = 0.05

# Part 2 Living CliffordCLR 4-volume flow specs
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

# Part 3: Three Completely Independent 4-Volume Continuum-Scaling Arms (5k -> 6.5k -> 9k -> 12.5k)
# Goldilocks B_span tuning (pr_target=0.875, g_hi=1.14-1.16) + Minimax Dual-Branch Equirejection (M=10/12)!
ARM_A_FIXED_CONF: List[Dict[str, Any]] = [
    {"id": "A1_5k",    "N4": 5000.0,  "T": 36, "M": 10, "k0": 2.20, "dl": 0.60, "k4_init": 0.9140, "lam_max_ti": 195.0, "lam_cap": 155.0, "lam_floor": 5.0, "alpha_tilt": 4.0, "pr_target": 0.875, "g_lo": 0.88, "g_hi": 1.24, "burn_blks": 140, "prod_blks": 200, "rpb": 85, "steps": 1800},
    {"id": "A2_6p5k",  "N4": 6500.0,  "T": 38, "M": 10, "k0": 2.20, "dl": 0.60, "k4_init": 0.9150, "lam_max_ti": 205.0, "lam_cap": 162.0, "lam_floor": 5.0, "alpha_tilt": 4.0, "pr_target": 0.875, "g_lo": 0.88, "g_hi": 1.24, "burn_blks": 150, "prod_blks": 200, "rpb": 85, "steps": 1900},
    {"id": "A3_9k",    "N4": 9000.0,  "T": 42, "M": 12, "k0": 2.20, "dl": 0.60, "k4_init": 0.9163, "lam_max_ti": 220.0, "lam_cap": 175.0, "lam_floor": 5.2, "alpha_tilt": 4.2, "pr_target": 0.875, "g_lo": 0.88, "g_hi": 1.24, "burn_blks": 160, "prod_blks": 200, "rpb": 85, "steps": 2000},
    {"id": "A4_12p5k", "N4": 12500.0, "T": 56, "M": 12, "k0": 2.20, "dl": 0.60, "k4_init": 0.9175, "lam_max_ti": 245.0, "lam_cap": 195.0, "lam_floor": 5.6, "alpha_tilt": 4.4, "pr_target": 0.875, "g_lo": 0.90, "g_hi": 1.22, "burn_blks": 180, "prod_blks": 200, "rpb": 85, "steps": 2100},
]

# Arm B: Bare-Coupling Route-#2 Diagonal RG-Flow inside Module 82's cone (-1/2, -1/8):
# Endpoints (2.40, 0.56) -> (3.72, 0.18), slope = -19/66 = -0.2879 strictly inside (-0.5, -0.125)!
ARM_B_RG_CONF: List[Dict[str, Any]] = [
    {"id": "B1_5k",    "N4": 5000.0,  "T": 36, "M": 10, "k0": 2.40, "dl": 0.56, "k4_init": 0.9300, "lam_max_ti": 195.0, "lam_cap": 155.0, "lam_floor": 4.8, "alpha_tilt": 3.8, "pr_target": 0.875, "g_lo": 0.88, "g_hi": 1.24, "burn_blks": 140, "prod_blks": 200, "rpb": 85, "steps": 1800},
    {"id": "B2_6p5k",  "N4": 6500.0,  "T": 38, "M": 10, "k0": 3.05, "dl": 0.45, "k4_init": 0.9780, "lam_max_ti": 190.0, "lam_cap": 155.0, "lam_floor": 4.6, "alpha_tilt": 3.8, "pr_target": 0.875, "g_lo": 0.88, "g_hi": 1.24, "burn_blks": 150, "prod_blks": 200, "rpb": 90, "steps": 1800},
    {"id": "B3_9k",    "N4": 9000.0,  "T": 42, "M": 12, "k0": 3.55, "dl": 0.35, "k4_init": 1.0150, "lam_max_ti": 195.0, "lam_cap": 160.0, "lam_floor": 4.6, "alpha_tilt": 3.8, "pr_target": 0.875, "g_lo": 0.88, "g_hi": 1.24, "burn_blks": 160, "prod_blks": 200, "rpb": 90, "steps": 1900},
    {"id": "B4_12p5k", "N4": 12500.0, "T": 56, "M": 12, "k0": 3.72, "dl": 0.18, "k4_init": 1.0200, "lam_max_ti": 180.0, "lam_cap": 150.0, "lam_floor": 4.2, "alpha_tilt": 3.5, "pr_target": 0.875, "g_lo": 0.88, "g_hi": 1.28, "burn_blks": 180, "prod_blks": 200, "rpb": 90, "steps": 2000},
]

# Arm C: Autonomous Living CliffordCLR Trajectory (k0, dl populated LIVE from Part 2 at each N_4!)
ARM_C_LIVING_TEMPLATE_CONF: List[Dict[str, Any]] = [
    {"id": "C1_5k",    "N4": 5000.0,  "T": 36, "M": 10, "lam_max_ti": 185.0, "lam_cap": 152.0, "lam_floor": 4.8, "alpha_tilt": 3.8, "pr_target": 0.875, "g_lo": 0.88, "g_hi": 1.22, "burn_blks": 140, "prod_blks": 200, "rpb": 90, "steps": 1800},
    {"id": "C2_6p5k",  "N4": 6500.0,  "T": 38, "M": 10, "lam_max_ti": 185.0, "lam_cap": 152.0, "lam_floor": 5.0, "alpha_tilt": 4.0, "pr_target": 0.880, "g_lo": 0.88, "g_hi": 1.18, "burn_blks": 150, "prod_blks": 220, "rpb": 90, "steps": 1800},
    {"id": "C3_9k",    "N4": 9000.0,  "T": 42, "M": 12, "lam_max_ti": 205.0, "lam_cap": 168.0, "lam_floor": 5.0, "alpha_tilt": 4.0, "pr_target": 0.875, "g_lo": 0.88, "g_hi": 1.24, "burn_blks": 160, "prod_blks": 200, "rpb": 90, "steps": 1900},
    {"id": "C4_12p5k", "N4": 12500.0, "T": 56, "M": 12, "lam_max_ti": 220.0, "lam_cap": 180.0, "lam_floor": 5.2, "alpha_tilt": 4.2, "pr_target": 0.875, "g_lo": 0.88, "g_hi": 1.28, "burn_blks": 180, "prod_blks": 200, "rpb": 90, "steps": 2000},
]

# Fast dev-mode templates (2 volumes per arm, small block counts)
def _to_dev_specs(specs: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    out = []
    for s in specs[:2]:
        c = dict(s)
        c["burn_blks"] = 4
        c["prod_blks"] = 8
        c["rpb"] = 30
        c["steps"] = 1200
        out.append(c)
    return out


def _git_provenance_129() -> Dict[str, Any]:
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


def build_exp129_c_source() -> str:
    src = m128.build_exp128_c_source()
    # Close Astra Rung 2.31 R2 comment-only P2 cleanly in the C99 source!
    old_c = "/* Independent direct Metropolis DB using REAL before & live-after actions */"
    new_c = "/* Algebraic consistency sanity check on live before/after swap actions */"
    assert old_c in src, "Missing ST3B comment line in m128 C source!"
    return src.replace(old_c, new_c, 1)


def compile_exp129_lib(tmpdir: str) -> Tuple[ctypes.CDLL, Dict[str, Any]]:
    src = build_exp129_c_source()
    c_path = os.path.join(tmpdir, "cdt_exp129.c")
    so_path = os.path.join(tmpdir, "cdt_exp129.so")
    with open(c_path, "w", encoding="utf-8") as f:
        f.write(src)
    src_sha = hashlib.sha256(src.encode("utf-8")).hexdigest()
    cmd = ["cc", "-O3", "-mcpu=native", "-shared", "-fPIC", c_path, "-o", so_path, "-lm", "-lpthread"]
    subprocess.run(cmd, check=True)
    lib = m078.load_c_lib(so_path)
    # Bind all inherited 119/122/123/124/125/128 symbols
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
# Gate G0: 55-Digit mpmath Mirror of Lean 4 Module 129
# ---------------------------------------------------------------------------
def run_g0_mpmath_gate_129() -> Dict[str, Any]:
    mp.mp.dps = 55
    errs: Dict[str, float] = {}

    # Part 1: Minimax Dual-Branch Syed Equirejection + expanded QT_SCALE=4.2
    r_W = [mp.mpf("0.28"), mp.mpf("0.31"), mp.mpf("0.25"), mp.mpf("0.28"), mp.mpf("0.29"),
           mp.mpf("0.32"), mp.mpf("0.57"), mp.mpf("0.58"), mp.mpf("0.32"), mp.mpf("0.20"), mp.mpf("0.09")]
    r_C = [mp.mpf("0.32"), mp.mpf("0.34"), mp.mpf("0.26"), mp.mpf("0.21"), mp.mpf("0.20"),
           mp.mpf("0.18"), mp.mpf("0.22"), mp.mpf("0.81"), mp.mpf("0.32"), mp.mpf("0.21"), mp.mpf("0.08")]
    N = len(r_W)
    r_max = [max(w, c) for w, c in zip(r_W, r_C)]
    def imp(r: List[mp.mpf]) -> mp.mpf:
        return mp.fsum(x / (1 - x) for x in r)
    def deo(r: List[mp.mpf]) -> mp.mpf:
        return mp.mpf(1) / (2 * (1 + imp(r)))
    def deo_opt(n: int, lam: mp.mpf) -> mp.mpf:
        return (n - lam) / (2 * (n + (n - 1) * lam))

    lam_max = mp.fsum(r_max)
    r_eq = [lam_max / N] * N
    errs["p1_eq_opt_diff"] = float(abs(deo(r_eq) - deo_opt(N, lam_max)))
    p1_ok = bool(
        imp(r_W) <= imp(r_max) and imp(r_C) <= imp(r_max)
        and deo(r_max) <= min(deo(r_W), deo(r_C))
        and deo(r_max) < deo_opt(N, lam_max)
        and mp.mpf("16") / 5 < mp.mpf("332") / 100 <= mp.mpf("21") / 5
    )

    # Part 2: End-to-End Shift-Refitting JK Variance & Contiguous-Group Grand-Mean Identity
    def jk_var(v: List[mp.mpf]) -> mp.mpf:
        m = len(v)
        mu = mp.fsum(v) / m
        return (mp.mpf(m - 1) / m) * mp.fsum((x - mu) ** 2 for x in v)
    v_fix = [mp.mpf(1), mp.mpf(1), mp.mpf(1), mp.mpf(1)]
    v_ref = [mp.mpf(1), mp.mpf(1), mp.mpf(1), mp.mpf(5)]
    errs["p2_jk_fix_zero"] = float(abs(jk_var(v_fix)))
    errs["p2_jk_ref_nine"] = float(abs(jk_var(v_ref) - 9))
    grid = [[mp.mpf(10 * b + j + 1) / 7 for j in range(5)] for b in range(4)]
    g_means = [mp.fsum(row) / len(row) for row in grid]
    grand_from_g = mp.fsum(g_means) / len(g_means)
    grand_direct = mp.fsum(x for row in grid for x in row) / (4 * 5)
    errs["p2_group_grand_mean"] = float(abs(grand_from_g - grand_direct))
    p2_ok = bool(jk_var(v_fix) == 0 and jk_var(v_ref) == 9 and jk_var(v_fix) < jk_var(v_ref))

    # Part 3: Route-#2 Diagonal Cone & Module 129 Zero-Tail Qualification Witnesses
    slope_r2 = (mp.mpf("0.18") - mp.mpf("0.56")) / (mp.mpf("3.72") - mp.mpf("2.40"))
    errs["p3_route2_slope_exact"] = float(abs(slope_r2 - (-mp.mpf(19) / 66)))
    p3_ok = bool(
        mp.mpf("-0.5") < slope_r2 < mp.mpf("-0.125")
        and (mp.mpf("-0.45") + mp.mpf("1.96") * mp.mpf("0.10") < 0)
        and (4 * (mp.mpf("0.07") ** 2 + mp.mpf("0.10") ** 2) < (mp.mpf("1.55") - mp.mpf("1.05")) ** 2)
    )

    max_err = max(errs.values())
    passed = bool(max_err < 1e-45 and p1_ok and p2_ok and p3_ok)
    return {
        "dps": 55, "errors": errs, "max_err": max_err,
        "p1_minimax_and_domain_ok": p1_ok,
        "p2_jk_and_group_mean_ok": p2_ok,
        "p3_route2_cone_and_witnesses_ok": p3_ok,
        "passed": passed,
    }


# ---------------------------------------------------------------------------
# Part 1: Live C99 Engine Self-Tests (ST1-ST7 + M=12 Multi-Thread Parity!)
# ---------------------------------------------------------------------------
def run_engine_self_tests_129(lib: ctypes.CDLL, ledger: m119.PhiloxStreamLedger, dev_mode: bool) -> Dict[str, Any]:
    st128 = m128.run_engine_self_tests_128(lib, ledger, dev_mode)

    # ST6B_M12: Explicit M=12 multi-thread executed-move parity across 1, 4, 7, 8 threads!
    M12 = 12; T = 24; N4 = 2400.0; eps0 = 0.14 / N4
    q_grid = np.linspace(0.0, QT_SCALE_129, QT_NBINS_129 + 1, dtype=np.float64)
    B_tab = np.ascontiguousarray(20.0 * q_grid, dtype=np.float64)
    B_ptr = B_tab.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    k0c = (ctypes.c_double * M12)(*([2.20] * M12))
    dlc = (ctypes.c_double * M12)(*([0.60] * M12))
    k4c = (ctypes.c_double * M12)(*([0.916] * M12))
    epc = (ctypes.c_double * M12)(*([eps0] * M12))
    Vc = (ctypes.c_double * M12)(*([N4] * M12))
    zc = (ctypes.c_double * M12)(*([0.0] * M12))
    gmc = (ctypes.c_double * M12)(*np.linspace(0.0, 1.0, M12))
    st_c = (ctypes.c_int * M12)(*([20] * M12))
    mt_errs = 0; mt_m50 = 0; mt_tot = 0
    for nt in [1, 4, 7, 8]:
        reps = (ctypes.c_void_p * M12)()
        sds = [ledger.derive(f"st6b_m12_t{nt}", i) for i in range(M12)]
        lib.cdt_vpt_parallel_grow_gen(
            reps, M12, min(M12, nt), T, k0c, dlc, k4c, epc, Vc,
            (ctypes.c_uint64 * M12)(*sds), (ctypes.c_int * M12)(*([0] * M12)), TELE_V_129, 20 * T, 190000,
        )
        for k in range(M12):
            lib.cdt_set_tele_b(reps[k], TELE_B_129)
            lib.cdt_reset_total_steps_124(reps[k])
        tid_c = (ctypes.c_int * M12)(*m126._uniform_thread_map_126(M12, nt))
        sw_s = ledger.derive(f"st6b_m12_sw{nt}", 0)
        sw_rng = (ctypes.c_uint64 * 2)(sw_s, (sw_s ^ 0x9E3779B97F4A7C15) | 1)
        wid = (ctypes.c_int * M12)(*range(M12))
        wsf = (ctypes.c_int * M12)(*[1 if i == 0 else 0 for i in range(M12)])
        wsm = (ctypes.c_int * M12)(*[1 if i == 0 else 0 for i in range(M12)])
        satt = (ctypes.c_int64 * (M12 - 1))(*([0] * (M12 - 1)))
        sacc = (ctypes.c_int64 * (M12 - 1))(*([0] * (M12 - 1)))
        par = ctypes.c_int(0); rtm = ctypes.c_int(0)
        lib.cdt_boss10_deo_run_block_125(
            reps, k0c, dlc, k4c, epc, Vc, zc, zc, zc, gmc, zc, WB_JOINT, QT_SCALE_129, QT_NBINS_129, B_ptr,
            st_c, tid_c, M12, min(M12, nt), 10, 1, 1, 0, M12 - 1, ctypes.byref(par), sw_rng, wid, wsf, wsm,
            None, None, satt, sacc, ctypes.byref(rtm),
        )
        obs = sum(int(lib.cdt_get_total_steps_124(reps[k])) for k in range(M12))
        exp = M12 * 20 * 10
        mt_tot += obs
        if obs != exp: mt_errs += 1
        mt_m50 += sum(1 if lib.cdt_verify_mod50(reps[k]) != 0 else 0 for k in range(M12))
        for k in range(M12): lib.cdt_destroy(reps[k])

    st6b_m12_ok = bool(mt_errs == 0 and mt_m50 == 0 and mt_tot == 4 * M12 * 20 * 10)
    out = dict(st128)
    out.update({
        "ST6B_M12_total_moves": mt_tot,
        "ST6B_M12_parity_errs": mt_errs,
        "ST6B_M12_mod50_fail": mt_m50,
        "ST6B_M12_passed": st6b_m12_ok,
        "passed": bool(st128["passed"] and st6b_m12_ok),
    })
    return out


# ---------------------------------------------------------------------------
# Minimax Dual-Branch Syed Equirejection Calibration (`QT_SCALE = 4.2`, `M = 10/12`)
# Stage 1: TI monotone B_TI -> Stage 2A: All-Cold gain lock -> Stage 2B: Minimax Dual-Branch u_k!
# ---------------------------------------------------------------------------
def calibrate_minimax_dual_129(
    lib: ctypes.CDLL, T: int, N4: float, M: int, k0: float, dl: float, k4_init: float,
    lam_max_ti: float, lam_cap: float, lam_floor: float, alpha_tilt: float, pr_target: float,
    g_lo: float, g_hi: float, wb: float, tele_v: int, tele_b: int,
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
    svp = sv3.ctypes.data_as(ctypes.POINTER(ctypes.c_int)); sbp = sb.ctypes.data_as(ctypes.POINTER(ctypes.c_int))

    # Stage 1: Linear TI sweep building monotone B_TI up to QT_SCALE_129 = 4.2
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
    for k in range(M):
        lib.cdt_set_tele_b(reps_ti[k], tele_b)
        lib.cdt_set_qt_unified_124(reps_ti[k], 0.0, 0.0, float(lam_ti[k]), 0.0, wb, QT_SCALE_129, 0, None)
    for _ in range(4):
        lib.cdt_vpt_get_slot_stats(reps_ti, M, p0, p4, p41, pr1)
        if float(np.mean(o4)) >= 0.96 * N4: break
        st_g = int((70000 if dev_mode else 140000) * max(1.0, N4 / 6500.0))
        lib.cdt_pool_step_independent(reps_ti, M, min(M, n_threads), st_g)
        cal_moves += M * st_g

    n_ti_r = 4 if dev_mode else 10
    st_ti = 60000 if dev_mode else 120000
    q_acc = np.zeros(M, dtype=np.float64); n_qs = 0
    for r in range(n_ti_r):
        lib.cdt_pool_step_independent(reps_ti, M, min(M, n_threads), st_ti)
        cal_moves += M * st_ti
        lib.cdt_vpt_get_slot_stats(reps_ti, M, p0, p4, p41, pr1)
        ec_r = eps_cal if r < (n_ti_r // 2) else eps0
        for k in range(M):
            k4_seed[k] = float(np.clip(k4_seed[k] + np.clip(0.8 * 2.0 * ec_r * (float(o4[k]) - N4), -0.02, 0.02), 0.30, 3.0))
            lib.cdt_set_params(reps_ti[k], k0, float(k4_seed[k]), dl, ec_r, N4, 0, 0.0, 20 * T, 190000)
            lib.cdt_set_qt_unified_124(reps_ti[k], 0.0, 0.0, float(lam_ti[k]), 0.0, wb, QT_SCALE_129, 0, None)
        if r >= (n_ti_r // 2):
            for k in range(M): q_acc[k] += float(lib.cdt_get_qtilde(reps_ti[k]))
            n_qs += 1
    q_mean = q_acc / max(1, n_qs)
    for k in range(M): lib.cdt_destroy(reps_ti[k])

    qs_desc = q_mean[::-1].copy(); ls_desc = lam_ti[::-1].copy()
    for j in range(1, len(qs_desc)):
        if qs_desc[j] < qs_desc[j - 1] + 0.005: qs_desc[j] = qs_desc[j - 1] + 0.005
    q_grid = np.linspace(0.0, QT_SCALE_129, QT_NBINS_129 + 1, dtype=np.float64)
    lam_grid = np.interp(q_grid, qs_desc, ls_desc, left=float(ls_desc[0]), right=float(ls_desc[-1]))
    lam_eff = np.minimum(np.maximum(lam_grid, lam_floor) + alpha_tilt, lam_cap)
    dq = QT_SCALE_129 / QT_NBINS_129
    B_ti = np.zeros(QT_NBINS_129 + 1, dtype=np.float64)
    for j in range(1, QT_NBINS_129 + 1):
        B_ti[j] = B_ti[j - 1] + 0.5 * (lam_eff[j - 1] + lam_eff[j]) * dq
    B_ti = np.ascontiguousarray(B_ti, dtype=np.float64)
    B_ptr = B_ti.ctypes.data_as(ctypes.POINTER(ctypes.c_double))

    def _spawn_ladder(cs_flag: int, subtag: str):
        nonlocal cal_moves
        rr = (ctypes.c_void_p * M)()
        ss = [ledger.derive(f"{tag}_{subtag}", i) for i in range(M)]
        lib.cdt_vpt_parallel_grow_gen(
            rr, M, min(M, n_threads), T,
            (ctypes.c_double * M)(*([k0] * M)), (ctypes.c_double * M)(*([dl] * M)),
            (ctypes.c_double * M)(*k4_seed), (ctypes.c_double * M)(*([eps_cal] * M)), (ctypes.c_double * M)(*([N4] * M)),
            (ctypes.c_uint64 * M)(*ss), (ctypes.c_int * M)(*([cs_flag] * M)), tele_v, 20 * T, 190000,
        )
        for k in range(M): lib.cdt_set_tele_b(rr[k], tele_b)
        for _ in range(4):
            lib.cdt_vpt_get_slot_stats(rr, M, p0, p4, p41, pr1)
            if float(np.mean(o4)) >= 0.96 * N4: break
            st_g2 = int((70000 if dev_mode else 130000) * max(1.0, N4 / 6500.0))
            lib.cdt_pool_step_independent(rr, M, min(M, n_threads), st_g2)
            cal_moves += M * st_g2
        return rr

    # Stage 2A: All-Cold Delayed Asymmetric Closed-Loop Gain Lock
    reps_c = _spawn_ladder(1, "calC")
    q_top_target = (1.0 / pr_target) - 1.0
    u_grid = np.linspace(0.0, 1.0, M, dtype=np.float64)
    gam_max = float(np.clip(0.98, g_lo, g_hi))
    k0_arr = np.full(M, k0); dl_arr = np.full(M, dl)
    k4_arr = np.interp(u_grid, s_ti, k4_seed)
    eps_arr = np.full(M, eps0); V_arr = np.full(M, N4)
    zeros_arr = np.zeros(M, dtype=np.float64)
    gam_arr = gam_max * u_grid; gam_arr[0] = 0.0

    sw_s = ledger.derive(f"{tag}_cswC", 0)
    sw_rngC = (ctypes.c_uint64 * 2)(sw_s, (sw_s ^ 0x9E3779B97F4A7C15) | 1)
    widC = (ctypes.c_int * M)(*range(M))
    ws_fC = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
    ws_mC = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
    sattC = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1))); saccC = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1)))
    parC = ctypes.c_int(0); rtmC = ctypes.c_int(0)
    k0c = (ctypes.c_double * M)(*k0_arr); dlc = (ctypes.c_double * M)(*dl_arr)
    epc = (ctypes.c_double * M)(*eps_arr); Vc = (ctypes.c_double * M)(*V_arr); zc = (ctypes.c_double * M)(*zeros_arr)
    cs_v = 1200 if dev_mode else 2200
    cal_st = (ctypes.c_int * M)(*([cs_v] * M))

    n_2a = 5 if dev_mode else 12
    n_sub = 2 if dev_mode else 5
    r_sub = 25 if dev_mode else 40
    g_start = 2 if dev_mode else 5
    g_end = 4 if dev_mode else 10
    min_du = 0.012
    gam_trace: List[float] = []; pr_trace: List[float] = []

    for rnd in range(n_2a):
        for j in range(M - 1): sattC[j] = 0; saccC[j] = 0
        k4c = (ctypes.c_double * M)(*k4_arr); gmc = (ctypes.c_double * M)(*gam_arr)
        n4_avg = np.zeros(M); pr_s: List[float] = []
        for _ in range(n_sub):
            lib.cdt_boss10_deo_run_block_125(
                reps_c, k0c, dlc, k4c, epc, Vc, zc, zc, zc, gmc, zc, wb, QT_SCALE_129, QT_NBINS_129, B_ptr,
                cal_st, tid_c, M, min(M, n_threads), r_sub, 1, 1, k_phys, k_top, ctypes.byref(parC),
                sw_rngC, widC, ws_fC, ws_mC, None, None, sattC, saccC, ctypes.byref(rtmC),
            )
            cal_moves += M * cs_v * r_sub
            lib.cdt_vpt_get_slot_stats(reps_c, M, p0, p4, p41, pr1)
            n4_avg += o4
            lib.cdt_get_stats(reps_c[M - 1], stp, svp, None, None); lib.cdt_get_slab_b(reps_c[M - 1], sbp)
            pr_s.append(min(m124._profile_metrics(sv3)[3], m124._profile_metrics(sb)[3]))
        n4_avg /= float(n_sub)
        pr_obs = float(np.clip(np.mean(pr_s), 0.15, 0.992))
        q_obs = (1.0 / pr_obs) - 1.0
        accs_c = [float(saccC[j]) / max(1, int(sattC[j])) for j in range(M - 1)]
        gam_trace.append(float(gam_max)); pr_trace.append(float(pr_obs))
        for k in range(M):
            g_k4 = 0.85 / (1.0 + 0.15 * rnd)
            k4_arr[k] = float(np.clip(k4_arr[k] + np.clip(g_k4 * 2.0 * eps0 * (n4_avg[k] - N4), -0.015, 0.015), 0.30, 3.0))
        k4_poly = np.polyfit(u_grid, k4_arr, 2)
        if g_start <= rnd <= g_end:
            ratio = q_obs / max(q_top_target, 1e-6)
            step_g = 0.28 if ratio > 1.0 else 0.22
            gam_max = float(np.clip(gam_max * float(np.clip(ratio ** step_g, 0.93, 1.08)), g_lo, g_hi))
        if rnd >= 1:
            rejs = np.array([max(1.0 - a, 0.02) for a in accs_c], dtype=np.float64)
            cum = np.concatenate([[0.0], np.cumsum(rejs)])
            st_u = np.interp(np.linspace(0.0, float(cum[-1]), M), cum, u_grid)
            w_n = 0.50 if rnd <= 6 else 0.35
            sn = (1.0 - w_n) * u_grid + w_n * st_u; sn[0] = 0.0; sn[-1] = 1.0
            for k in range(1, M - 1): sn[k] = float(np.clip(sn[k], sn[k - 1] + min_du, 1.0 - (M - 1 - k) * min_du))
            u_grid = sn
        k4_arr = np.polyval(k4_poly, u_grid)
        gam_arr = gam_max * u_grid; gam_arr[0] = 0.0

    # Stage 2B: Locked-Gain Minimax Dual-Branch Syed Equirejection (Module 129 Part 1!)
    reps_w = _spawn_ladder(0, "calW")
    sw_sW = ledger.derive(f"{tag}_cswW", 0)
    sw_rngW = (ctypes.c_uint64 * 2)(sw_sW, (sw_sW ^ 0x9E3779B97F4A7C15) | 1)
    widW = (ctypes.c_int * M)(*range(M))
    ws_fW = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
    ws_mW = (ctypes.c_int * M)(*[1 if i == 0 else 0 for i in range(M)])
    sattW = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1))); saccW = (ctypes.c_int64 * (M - 1))(*([0] * (M - 1)))
    parW = ctypes.c_int(0); rtmW = ctypes.c_int(0)

    n_2b = 3 if dev_mode else 6
    n_sub_2b = 2 if dev_mode else 4
    minimax_accs_last: List[float] = []
    for rnd2 in range(n_2b):
        for j in range(M - 1): sattC[j] = 0; saccC[j] = 0; sattW[j] = 0; saccW[j] = 0
        k4c = (ctypes.c_double * M)(*k4_arr); gmc = (ctypes.c_double * M)(*gam_arr)
        n4_avg = np.zeros(M)
        for _ in range(n_sub_2b):
            lib.cdt_boss10_deo_run_block_125(
                reps_c, k0c, dlc, k4c, epc, Vc, zc, zc, zc, gmc, zc, wb, QT_SCALE_129, QT_NBINS_129, B_ptr,
                cal_st, tid_c, M, min(M, n_threads), r_sub, 1, 1, k_phys, k_top, ctypes.byref(parC),
                sw_rngC, widC, ws_fC, ws_mC, None, None, sattC, saccC, ctypes.byref(rtmC),
            )
            lib.cdt_boss10_deo_run_block_125(
                reps_w, k0c, dlc, k4c, epc, Vc, zc, zc, zc, gmc, zc, wb, QT_SCALE_129, QT_NBINS_129, B_ptr,
                cal_st, tid_c, M, min(M, n_threads), r_sub, 1, 1, k_phys, k_top, ctypes.byref(parW),
                sw_rngW, widW, ws_fW, ws_mW, None, None, sattW, saccW, ctypes.byref(rtmW),
            )
            cal_moves += 2 * M * cs_v * r_sub
            lib.cdt_vpt_get_slot_stats(reps_c, M, p0, p4, p41, pr1); n4_avg += 0.5 * o4
            lib.cdt_vpt_get_slot_stats(reps_w, M, p0, p4, p41, pr1); n4_avg += 0.5 * o4
        n4_avg /= float(n_sub_2b)
        accs_c = [float(saccC[j]) / max(1, int(sattC[j])) for j in range(M - 1)]
        accs_w = [float(saccW[j]) / max(1, int(sattW[j])) for j in range(M - 1)]
        minimax_accs_last = [min(accs_c[j], accs_w[j]) for j in range(M - 1)]
        rejs = np.array([max(1.0 - a, 0.02) for a in minimax_accs_last], dtype=np.float64)
        for k in range(M):
            k4_arr[k] = float(np.clip(k4_arr[k] + np.clip(0.35 * 2.0 * eps0 * (n4_avg[k] - N4), -0.01, 0.01), 0.30, 3.0))
        k4_poly = np.polyfit(u_grid, k4_arr, 2)
        if rnd2 < n_2b - 1:
            cum = np.concatenate([[0.0], np.cumsum(rejs)])
            st_u = np.interp(np.linspace(0.0, float(cum[-1]), M), cum, u_grid)
            w_n = 0.55 if rnd2 < 3 else 0.30
            sn = (1.0 - w_n) * u_grid + w_n * st_u; sn[0] = 0.0; sn[-1] = 1.0
            for k in range(1, M - 1): sn[k] = float(np.clip(sn[k], sn[k - 1] + min_du, 1.0 - (M - 1 - k) * min_du))
            u_grid = sn
            k4_arr = np.polyval(k4_poly, u_grid)
            gam_arr = gam_max * u_grid; gam_arr[0] = 0.0

    for k in range(M): lib.cdt_destroy(reps_c[k]); lib.cdt_destroy(reps_w[k])
    assert gam_arr[0] == 0.0
    return {
        "M": M, "k_phys": k_phys, "k_top": k_top,
        "k0_arr": k0_arr, "dl_arr": dl_arr, "k4_arr": k4_arr, "eps_arr": eps_arr, "V_arr": V_arr,
        "alp_arr": zeros_arr.copy(), "cen_arr": zeros_arr.copy(), "lam_arr": zeros_arr.copy(),
        "gam_arr": gam_arr, "lr1_arr": zeros_arr.copy(),
        "B_tab": B_ti, "nbins": QT_NBINS_129, "qt_scale": QT_SCALE_129, "B_span": float(gam_max * B_ti[-1]),
        "gam_max": float(gam_max), "g_lo": float(g_lo), "g_hi": float(g_hi),
        "pr_target": float(pr_target), "top_pr_cal": float(pr_trace[-1]),
        "gam_cal_trace": gam_trace, "top_pr_cal_trace": pr_trace,
        "u_grid": u_grid.tolist(), "cal_minimax_accs": minimax_accs_last,
        "wb": float(wb), "tele_v": int(tele_v), "tele_b": int(tele_b),
        "p_pach_phys": float(1.0 - (tele_v + tele_b) / 1000.0),
        "slot_tid": slot_tid, "cal_moves_excl_growth": int(cal_moves), "elapsed_sec": float(time.time() - t0),
    }


def run_locked_cl_bti_129(
    lib: ctypes.CDLL, cal: Dict[str, Any], T: int, N4: float,
    burn_blks: int, prod_blks: int, rpb: int, steps_per_slot: int,
    cold_start: bool, n_threads: int, ledger: m119.PhiloxStreamLedger, tag: str,
) -> Dict[str, Any]:
    # Ensure explicit QT_SCALE_129 = 4.2 in m128.run_locked_cl_bti_128!
    prev_scale = m128.QT_SCALE
    m128.QT_SCALE = float(cal["qt_scale"])
    try:
        return m128.run_locked_cl_bti_128(
            lib, cal, T, N4, burn_blks, prod_blks, rpb, steps_per_slot,
            cold_start, n_threads, ledger, tag, store_raw_profs=True,
        )
    finally:
        m128.QT_SCALE = prev_scale


def run_single_volume_point_129(
    lib: ctypes.CDLL, arm_tag: str, pt: Dict[str, Any],
    n_threads: int, ledger: m119.PhiloxStreamLedger, dev_mode: bool,
) -> Dict[str, Any]:
    tv = time.time()
    N4 = float(pt["N4"]); T = int(pt["T"]); M = int(pt["M"])
    k0 = float(pt["k0"]); dl = float(pt["dl"])
    g_lo = float(pt["g_lo"]); g_hi = float(pt["g_hi"]); prod_blks = int(pt["prod_blks"])
    cal = calibrate_minimax_dual_129(
        lib, T, N4, M, k0, dl, float(pt["k4_init"]),
        float(pt["lam_max_ti"]), float(pt["lam_cap"]), float(pt["lam_floor"]), float(pt["alpha_tilt"]),
        float(pt["pr_target"]), g_lo, g_hi, WB_JOINT, TELE_V_129, TELE_B_129,
        n_threads, ledger, f"{arm_tag}_{pt['id']}", dev_mode,
    )
    rw = run_locked_cl_bti_129(lib, cal, T, N4, int(pt["burn_blks"]), prod_blks, int(pt["rpb"]), int(pt["steps"]), False, n_threads, ledger, f"{arm_tag}_{pt['id']}_w")
    rc = run_locked_cl_bti_129(lib, cal, T, N4, int(pt["burn_blks"]), prod_blks, int(pt["rpb"]), int(pt["steps"]), True, n_threads, ledger, f"{arm_tag}_{pt['id']}_c")
    # Uses R2 end-to-end deletion-level shift-refitting block jackknife natively!
    an = m128.analyze_two_start_fitted_center_and_full_refit(rw, rc, N4, T)
    fc = an["primary_fitted_center_pooled"]
    cm = an["sensitivity_raw_com_pooled"]
    r1_diag = {
        "warm": m128._contiguous_group_se_and_lag1(rw["R1_trace"]),
        "cold": m128._contiguous_group_se_and_lag1(rc["R1_trace"]),
    }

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
    tail_hits = int(rw["tail_eval_hits"] + rc["tail_eval_hits"])
    non_wrap_ok = bool(rw["T_blob"] < T and rc["T_blob"] < T and T_blob_fc < T and loo_tb_max < T)
    top_flat_124 = bool(top_pr_t_min >= TOP_PR_T_MIN and top_r1_max <= TOP_R1_MAX and top_pr_b_min >= TOP_PR_B_MIN and top_b1_max <= TOP_B1_MAX)
    multi_rt_ok = bool(rt_min >= RT_MIN_QUAL)
    closed_ok = bool(r1_gap <= CLOSURE_TOL_R1)
    drift_ok = bool(max_dr <= DRIFT_TOL_R1)
    vol_m50_ok = bool((rw["mod50_fail"] + rc["mod50_fail"]) == 0)
    post_align_ok = bool(an["center_offset_post_align_slices"] <= ALIGN_OFFSET_TOL)
    se_e2e_ok = bool(math.isfinite(fc["a_lPl_2d_se_full_refit_jk"]) and fc["a_lPl_2d_se_full_refit_jk"] > 0.0)
    qual_128 = bool(
        non_wrap_ok and top_flat_124 and multi_rt_ok and closed_ok and drift_ok and vol_m50_ok
        and cal["p_pach_phys"] > 0.0 and zero_phys and gain_ok and traces_ok
        and post_align_ok and se_e2e_ok and step_checks > 0
    )
    qual_129 = bool(qual_128 and tail_hits == 0)
    min_acc_pt = float(min(rw["min_acc"], rc["min_acc"]))
    max_qt_pt = float(max(rw["max_qtilde_step_continuous"], rc["max_qtilde_step_continuous"]))

    print(
        f"  [{pt['id']:8s}] M={M:2d} ({k0:.3f},{dl:.3f}) gmax={cal['gam_max']:.3f} Bsp={cal['B_span']:.1f} | "
        f"R1={rw['R1_mean']:.3f}/{rc['R1_mean']:.3f} GAP={r1_gap:.4f} DR={max_dr:.4f} RT={rw['RT']}/{rc['RT']} "
        f"minA={min_acc_pt:.2f} TOP={top_pr_t_min:.3f}/{top_pr_b_min:.3f} LOO={loo_tb_max}/{T} "
        f"a/lPl={fc['a_lPl_2d']:.4f}+/-{fc['a_lPl_2d_se_full_refit_jk']:.4f} "
        f"(dSh={fc['full_refit_jk_n_changed_shifts']}/{fc['full_refit_jk_n_blocks']}) "
        f"maxQt={max_qt_pt:.2f} hits={tail_hits} Qual129={qual_129} ({time.time()-tv:.0f}s)",
        flush=True,
    )
    return {
        "id": pt["id"], "arm": arm_tag, "N4": N4, "T": T, "M": M, "kappa0": k0, "delta": dl,
        "burn_blks": int(pt["burn_blks"]), "prod_blks": prod_blks,
        "p_pach_phys": float(cal["p_pach_phys"]), "zero_physical_slot_bias": zero_phys,
        "gam_max": float(cal["gam_max"]), "g_lo": g_lo, "g_hi": g_hi, "B_span": float(cal["B_span"]),
        "qt_scale": QT_SCALE_129, "u_grid": cal["u_grid"], "cal_minimax_accs": cal["cal_minimax_accs"],
        "top_pr_cal": float(cal["top_pr_cal"]), "gam_cal_trace": cal["gam_cal_trace"], "top_pr_cal_trace": cal["top_pr_cal_trace"],
        "cal_moves_excl_growth": int(cal["cal_moves_excl_growth"]),
        "warm": rw, "cold": rc, "R1_autocorr_diagnostics": r1_diag,
        "R1_wc_gap": float(r1_gap), "max_R1_half_drift": float(max_dr), "rt_min": int(rt_min),
        "min_acc": min_acc_pt,
        "top_PR_t_min": float(top_pr_t_min), "top_R1_max": float(top_r1_max),
        "top_PR_b_min": float(top_pr_b_min), "top_b1_max": float(top_b1_max),
        "loo_T_blob_max": int(loo_tb_max), "T_blob_primary_fc": T_blob_fc,
        "center_offset_pre_align": an["center_offset_pre_align_slices"],
        "center_offset_post_align": an["center_offset_post_align_slices"],
        "shift_warm_slices": an["shift_warm_slices"], "shift_cold_slices": an["shift_cold_slices"],
        "a_lPl_2d_primary_fc": float(fc["a_lPl_2d"]),
        "a_lPl_2d_se_e2e_fullrefit_fc": float(fc["a_lPl_2d_se_full_refit_jk"]),
        "a_lPl_2d_se_fixed_geom_fc": float(fc["a_lPl_2d_se_locked_fixed_geom"]),
        "a_lPl_2d_debiased_primary_fc": float(fc["a_lPl_2d_debiased"]),
        "a_lPl_2d_debiased_se_e2e_fullrefit_fc": float(fc["a_lPl_2d_debiased_se_full_refit_jk"]),
        "a_lPl_2d_B_primary_fc": float(fc["a_lPl_2d_B"]),
        "a_lPl_2d_B_se_e2e_fullrefit_fc": float(fc["a_lPl_2d_B_se_full_refit_jk"]),
        "a_lPl_2d_raw_com": float(cm["a_lPl_2d"]),
        "a_lPl_2d_warm": float(an["warm_only"]["a_lPl_2d"]),
        "a_lPl_2d_cold": float(an["cold_only"]["a_lPl_2d"]),
        "e2e_jk_n_changed_shifts": int(fc["full_refit_jk_n_changed_shifts"]),
        "e2e_jk_n_blocks": int(fc["full_refit_jk_n_blocks"]),
        "pooled_profile_mean_fitted_aligned": an["pooled_profile_mean_fitted_aligned"],
        "alignment_full_detail": an,
        "step_qtilde_checks_min": step_checks,
        "max_qtilde_step_continuous": max_qt_pt,
        "tail_eval_hits": tail_hits,
        "non_wrapping_ok": non_wrap_ok, "top_slot_flattened_124": top_flat_124,
        "multi_rt_ok": multi_rt_ok, "two_start_closed_ok": closed_ok, "drift_settled_ok": drift_ok,
        "post_alignment_ok": post_align_ok, "continuum_point_qualified_128": qual_128,
        "continuum_point_qualified_129": qual_129,
        "mod50_fail": int(rw["mod50_fail"] + rc["mod50_fail"]),
        "elapsed_sec": float(time.time() - tv),
    }


def _summarize_arm(vols: List[Dict[str, Any]]) -> Dict[str, Any]:
    q129 = [v for v in vols if v["continuum_point_qualified_129"]]
    nw = [v for v in vols if v["non_wrapping_ok"]]
    uv_q = m123.fit_weighted_uv_with_se_decomp(q129, "a_lPl_2d_primary_fc", "a_lPl_2d_se_e2e_fullrefit_fc")
    uv_q_deb = m123.fit_weighted_uv_with_se_decomp(q129, "a_lPl_2d_debiased_primary_fc", "a_lPl_2d_debiased_se_e2e_fullrefit_fc")
    uv_q_B = m123.fit_weighted_uv_with_se_decomp(q129, "a_lPl_2d_B_primary_fc", "a_lPl_2d_B_se_e2e_fullrefit_fc")
    uv_nw = m123.fit_weighted_uv_with_se_decomp(nw, "a_lPl_2d_primary_fc", "a_lPl_2d_se_e2e_fullrefit_fc")
    uv_nw_deb = m123.fit_weighted_uv_with_se_decomp(nw, "a_lPl_2d_debiased_primary_fc", "a_lPl_2d_debiased_se_e2e_fullrefit_fc")
    uv_nw_B = m123.fit_weighted_uv_with_se_decomp(nw, "a_lPl_2d_B_primary_fc", "a_lPl_2d_B_se_e2e_fullrefit_fc")

    # Inverse-variance weighted mean lattice spacing across qualified (or NW) points
    def _ivw_mean(pts: List[Dict[str, Any]]) -> Tuple[Optional[float], Optional[float]]:
        if not pts: return None, None
        ws = [1.0 / (p["a_lPl_2d_se_e2e_fullrefit_fc"] ** 2) for p in pts if p["a_lPl_2d_se_e2e_fullrefit_fc"] > 0]
        xs = [p["a_lPl_2d_primary_fc"] for p in pts if p["a_lPl_2d_se_e2e_fullrefit_fc"] > 0]
        if not ws: return None, None
        wsum = sum(ws)
        return float(sum(w * x for w, x in zip(ws, xs)) / wsum), float(1.0 / math.sqrt(wsum))

    mean_q, se_q = _ivw_mean(q129)
    mean_nw, se_nw = _ivw_mean(nw)
    return {
        "n_volumes": len(vols),
        "n_non_wrapping": sum(1 for v in vols if v["non_wrapping_ok"]),
        "n_top_flattened": sum(1 for v in vols if v["top_slot_flattened_124"]),
        "n_rt_ge2": sum(1 for v in vols if v["multi_rt_ok"]),
        "n_closed": sum(1 for v in vols if v["two_start_closed_ok"]),
        "n_drift_ok": sum(1 for v in vols if v["drift_settled_ok"]),
        "n_aligned_ok": sum(1 for v in vols if v["post_alignment_ok"]),
        "n_qual128": sum(1 for v in vols if v["continuum_point_qualified_128"]),
        "n_qual129": len(q129),
        "total_RT": int(sum(v["warm"]["RT"] + v["cold"]["RT"] for v in vols)),
        "min_acc_all": float(min(v["min_acc"] for v in vols)) if vols else 0.0,
        "max_qtilde_step": float(max(v["max_qtilde_step_continuous"] for v in vols)) if vols else 0.0,
        "total_tail_hits": int(sum(v["tail_eval_hits"] for v in vols)),
        "total_mod50_fail": int(sum(v["mod50_fail"] for v in vols)),
        "ivw_mean_a_lPl_qual129": mean_q, "ivw_se_a_lPl_qual129": se_q,
        "ivw_mean_a_lPl_all_nw": mean_nw, "ivw_se_a_lPl_all_nw": se_nw,
        "uv_fit_qual129_primary": uv_q, "uv_fit_qual129_debiased": uv_q_deb, "uv_fit_qual129_B": uv_q_B,
        "uv_fit_nw_primary": uv_nw, "uv_fit_nw_debiased": uv_nw_deb, "uv_fit_nw_B": uv_nw_B,
    }


def _pair_z(val_hi: Optional[float], se_hi: Optional[float], val_lo: Optional[float], se_lo: Optional[float]) -> Dict[str, Any]:
    if val_hi is None or se_hi is None or val_lo is None or se_lo is None:
        return {"diff": None, "se": None, "z": None, "separated_2sigma": False}
    diff = float(val_hi - val_lo)
    se = float(math.sqrt(se_hi ** 2 + se_lo ** 2))
    z = float(diff / se) if se > 1e-12 else 0.0
    return {"diff": diff, "se": se, "z": z, "separated_2sigma": bool(diff > 0.0 and z > 2.0)}


def adjudicate_129(data: Dict[str, Any]) -> Dict[str, Any]:
    g0 = data["part_g0_mpmath"]
    st = data["part1_self_tests"]
    p2 = data["part2_living_3arm_and_flow"]
    p2s = p2["primary_6p5k_3arm"]["summary"]
    p2f = p2["multi_volume_flow"]
    arms = data["part3_three_arm_continuum"]

    arm_summaries = {name: _summarize_arm(vols) for name, vols in arms.items()}
    sA = arm_summaries["ArmA_Fixed_2p20_0p60"]
    sB = arm_summaries["ArmB_Route2_RG_Flow"]
    sC = arm_summaries["ArmC_Living_CliffordCLR"]

    tot_m50 = int(
        st["ST1_mod50_fail"] + st["ST2A_mod50_fail"] + st["ST2B_mod50_fail"]
        + st["ST3_mod50_fail"] + st["ST3B_mod50_fail"] + st["ST4_mod50_fail"]
        + st["ST5_mod50_fail"] + st["ST5B_mod50_fail"] + st["ST6A_zt_shift_mod50_fail"]
        + st["ST6B_mod50_fail"] + st["ST6B_M12_mod50_fail"] + st["ST7_mod50_fail"]
        + p2s["mod50_fail"] + sum(x["mod50_fail"] for x in p2f)
        + sA["total_mod50_fail"] + sB["total_mod50_fail"] + sC["total_mod50_fail"]
    )
    tot_tail_hits = int(sA["total_tail_hits"] + sB["total_tail_hits"] + sC["total_tail_hits"])
    max_qt_all = float(max(sA["max_qtilde_step"], sB["max_qtilde_step"], sC["max_qtilde_step"]))

    # Living multi-volume flow stability
    k0_vals = [float(x["kappa0_mean"]) for x in p2f]
    dl_vals = [float(x["delta_mean"]) for x in p2f]
    k0_span = float(max(k0_vals) - min(k0_vals)) if k0_vals else 9.9
    dl_span = float(max(dl_vals) - min(dl_vals)) if dl_vals else 9.9
    flow_stable = bool(
        len(p2f) >= 2 and 2.0 < min(k0_vals) and max(k0_vals) < 4.0 and k0_span <= FLOW_SPAN_K0_TOL
        and 0.25 < min(dl_vals) and max(dl_vals) < 1.0 and dl_span <= FLOW_SPAN_DL_TOL
        and all(x["kappa0_wc_gap"] <= 0.08 and x["max_kappa0_half_drift"] <= 0.06 for x in p2f)
    )
    h1_living_flow = bool(
        p2s["strict_1to1_parity"] and p2s["delta_K_SL_unc_minus_liv"] > 0.08
        and p2s["living_settled_separated_mod122_part3a"]
        and p2s["kappa0_living_wc_gap"] <= 0.08 and p2s["max_living_tail_half_drift"] <= 0.06
        and p2s["max_frozen_null_drift"] < 1e-12 and p2s["mod50_fail"] == 0
        and flow_stable
    )

    # Check Arm C Living 6.5k (C2_6p5k) direct H2C / livingJointClosure129!
    c2_pts = [v for v in arms["ArmC_Living_CliffordCLR"] if v["id"] == "C2_6p5k"]
    c2_qual129 = bool(c2_pts and c2_pts[0]["continuum_point_qualified_129"])
    h2_living_closure = bool(h1_living_flow and c2_qual129)

    # Pairwise comparisons (top volume & 4-volume IVW mean, plus UV beta contrast!)
    topA = arms["ArmA_Fixed_2p20_0p60"][-1]
    topB = arms["ArmB_Route2_RG_Flow"][-1]
    topC = arms["ArmC_Living_CliffordCLR"][-1]
    top_A_vs_B = _pair_z(topA["a_lPl_2d_primary_fc"], topA["a_lPl_2d_se_e2e_fullrefit_fc"],
                         topB["a_lPl_2d_primary_fc"], topB["a_lPl_2d_se_e2e_fullrefit_fc"])
    top_A_vs_C = _pair_z(topA["a_lPl_2d_primary_fc"], topA["a_lPl_2d_se_e2e_fullrefit_fc"],
                         topC["a_lPl_2d_primary_fc"], topC["a_lPl_2d_se_e2e_fullrefit_fc"])
    top_C_vs_B = _pair_z(topC["a_lPl_2d_primary_fc"], topC["a_lPl_2d_se_e2e_fullrefit_fc"],
                         topB["a_lPl_2d_primary_fc"], topB["a_lPl_2d_se_e2e_fullrefit_fc"])
    ivw_A_vs_B = _pair_z(sA["ivw_mean_a_lPl_all_nw"], sA["ivw_se_a_lPl_all_nw"],
                         sB["ivw_mean_a_lPl_all_nw"], sB["ivw_se_a_lPl_all_nw"])
    ivw_A_vs_C = _pair_z(sA["ivw_mean_a_lPl_all_nw"], sA["ivw_se_a_lPl_all_nw"],
                         sC["ivw_mean_a_lPl_all_nw"], sC["ivw_se_a_lPl_all_nw"])
    # Qualified UV contraction check on Arm B (strict Wald 95% upper bound < 0!)
    uvB_q = sB["uv_fit_qual129_primary"]
    uvB_q_contr = bool(
        uvB_q["beta"] is not None and uvB_q["beta_se"] is not None
        and uvB_q["n_pts"] >= 3 and (uvB_q["beta"] + 1.96 * uvB_q["beta_se"] < 0.0)
    )
    uvB_nw = sB["uv_fit_nw_primary"]
    uvB_nw_contr = bool(
        uvB_nw["beta"] is not None and uvB_nw["beta_se"] is not None
        and uvB_nw["n_pts"] >= 3 and (uvB_nw["beta"] + 1.96 * uvB_nw["beta_se"] < 0.0)
    )
    # Route-#2 cone check on Arm B endpoints
    b_first = arms["ArmB_Route2_RG_Flow"][0]; b_last = arms["ArmB_Route2_RG_Flow"][-1]
    r2_slope = (b_last["delta"] - b_first["delta"]) / max(b_last["kappa0"] - b_first["kappa0"], 1e-12)
    r2_cone_ok = bool(b_first["kappa0"] < b_last["kappa0"] and -0.5 < r2_slope < -0.125)

    gates = {
        "G0_mpmath_55dps_mod129": bool(g0["passed"]),
        "G1_virgin_stream_disjoint": bool(data["seed_audit"]["unique_keys"] == data["seed_audit"]["total_allocs"]),
        "G2_engine_st1_st7_m12_mod50_and_zero_tail_hits": bool(st["passed"] and tot_m50 == 0 and tot_tail_hits == 0),
        "H1_living_3arm_separation_and_4vol_flow_stable": h1_living_flow,
        "H2_living_6p5k_joint_closure_129": h2_living_closure,
        "H3_armA_fixed_strict_qual129_ge3": bool(sA["n_qual129"] >= 3),
        "H4_armB_route2_rg_strict_qual129_ge3": bool(sB["n_qual129"] >= 3 and r2_cone_ok),
        "H5_armC_living_strict_qual129_ge3": bool(sC["n_qual129"] >= 3),
        "H6_armB_qualified_uv_contraction_certified": uvB_q_contr,
    }
    return {
        "arm_summaries": arm_summaries,
        "living_flow_k0_span": k0_span, "living_flow_dl_span": dl_span, "living_flow_stable": flow_stable,
        "route2_armB_slope": float(r2_slope), "route2_armB_in_cone": r2_cone_ok,
        "comparisons": {
            "top_volume_ArmA_minus_ArmB": top_A_vs_B,
            "top_volume_ArmA_minus_ArmC": top_A_vs_C,
            "top_volume_ArmC_minus_ArmB": top_C_vs_B,
            "ivw_all_nw_ArmA_minus_ArmB": ivw_A_vs_B,
            "ivw_all_nw_ArmA_minus_ArmC": ivw_A_vs_C,
            "armB_qual129_uv_contraction": uvB_q_contr,
            "armB_nw_uv_contraction_descriptive": uvB_nw_contr,
        },
        "max_qtilde_step_all_arms": max_qt_all,
        "total_tail_eval_hits_all_arms": tot_tail_hits,
        "total_mod50_fail": tot_m50,
        "total_qual129_all_arms": int(sA["n_qual129"] + sB["n_qual129"] + sC["n_qual129"]),
        "total_volumes_all_arms": int(sA["n_volumes"] + sB["n_volumes"] + sC["n_volumes"]),
        "gates": gates,
        "overall_pass": all(gates.values()),
    }


def generate_figure_129(data: Dict[str, Any], out_png: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    s = data["summary"]
    p2f = data["part2_living_3arm_and_flow"]["multi_volume_flow"]
    arms = data["part3_three_arm_continuum"]
    vA = arms["ArmA_Fixed_2p20_0p60"]
    vB = arms["ArmB_Route2_RG_Flow"]
    vC = arms["ArmC_Living_CliffordCLR"]
    sA = s["arm_summaries"]["ArmA_Fixed_2p20_0p60"]
    sB = s["arm_summaries"]["ArmB_Route2_RG_Flow"]
    sC = s["arm_summaries"]["ArmC_Living_CliffordCLR"]

    fig, axes = plt.subplots(2, 3, figsize=(18.4, 10.4), dpi=160)
    fig.subplots_adjust(left=0.055, right=0.975, top=0.90, bottom=0.075, wspace=0.33, hspace=0.36)
    fig.suptitle(
        f"EXP-LP-129 (Rung 2.32): 3-Arm 4D CDT Continuum Scaling — Fixed (2.20,0.60) vs. Route-#2 RG-Flow vs. Autonomous Living CliffordCLR "
        f"[ns=0x{data['philox_namespace']:04X}, Qual129: A={sA['n_qual129']}/{sA['n_volumes']}, B={sB['n_qual129']}/{sB['n_volumes']}, "
        f"C={sC['n_qual129']}/{sC['n_volumes']}, tailHits={s['total_tail_eval_hits_all_arms']}]",
        fontsize=9.8, fontweight="bold", y=0.965,
    )

    # Panel A: 4-Volume Autonomous Living CliffordCLR Flow
    ax = axes[0, 0]
    n4_f = [x["N4"] for x in p2f]; k0_f = [x["kappa0_mean"] for x in p2f]; dl_f = [x["delta_mean"] for x in p2f]
    k0_g = [x["kappa0_wc_gap"] for x in p2f]
    ax.errorbar(n4_f, k0_f, yerr=k0_g, fmt="o-", color="#2563EB", lw=1.8, ms=6.5, capsize=4, label="Living kappa_0*(N_4) (+/- W-C gap)")
    ax.axhline(3.127, color="#DC2626", ls=":", lw=1.3, label="Uncoupled c=1 (3.127)")
    ax.set_xlabel("4-Volume N_4"); ax.set_ylabel("Living kappa_0*(N_4)", color="#2563EB")
    if max(k0_f) < 3.20 and min(k0_f) > 2.85:
        ax.set_ylim(2.90, 3.16)
    ax2 = ax.twinx()
    ax2.plot(n4_f, dl_f, "s--", color="#059669", lw=1.6, ms=6.0, label="Living Delta*(N_4)")
    ax2.set_ylabel("Living Delta*(N_4)", color="#059669")
    if max(dl_f) < 0.60 and min(dl_f) > 0.45:
        ax2.set_ylim(0.48, 0.56)
    ax.set_title(f"A. Live 4-Vol Living Flow (span k0={s['living_flow_k0_span']:.4f}, dl={s['living_flow_dl_span']:.4f})", fontsize=8.8, fontweight="bold")
    h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, fontsize=6.5, loc="lower right"); ax.grid(alpha=0.25)

    # Panel B: 3-Arm Warm-Cold R_1 Gap & Qualification Status across N_4
    ax = axes[0, 1]
    nv = len(vA); x = np.arange(nv); w = 0.25
    gA = [v["R1_wc_gap"] for v in vA]; gB = [v["R1_wc_gap"] for v in vB]; gC = [v["R1_wc_gap"] for v in vC]
    ax.bar(x - w, gA, w, color="#6B7280", label="Arm A Fixed (2.20,0.60)")
    ax.bar(x,     gB, w, color="#DC2626", label="Arm B Route-#2 RG-Flow")
    ax.bar(x + w, gC, w, color="#059669", label="Arm C Living CliffordCLR")
    ax.axhline(CLOSURE_TOL_R1, color="#111827", ls="--", lw=1.1, label=f"Gap Gate ({CLOSURE_TOL_R1})")
    ymx = max(max(gA + gB + gC), 0.08); ax.set_ylim(0, ymx * 1.55 + 0.03)
    for i in range(nv):
        for off, arr, gval in [(-w, vA, gA[i]), (0.0, vB, gB[i]), (w, vC, gC[i])]:
            q_sym = "Q" if arr[i]["continuum_point_qualified_129"] else "x"
            ax.text(i + off, gval + 0.004, f"{q_sym}\n{arr[i]['warm']['RT']}/{arr[i]['cold']['RT']}", ha="center", fontsize=6.0)
    ax.set_xticks(x); ax.set_xticklabels([f"{int(v['N4']//1000) if v['N4']%1000==0 else v['N4']/1000:.1f}k\n(T={v['T']})" for v in vA], fontsize=7.6)
    ax.set_ylabel("|Warm - Cold| R_1 Gap (Q = Qual129)")
    ax.set_title("B. 3-Arm Two-Start Closure & RT (Q=Qual129, W/C RT)", fontsize=8.8, fontweight="bold")
    ax.legend(fontsize=6.5, loc="upper right"); ax.grid(axis="y", alpha=0.25)

    # Panel C: DECISIVE 3-ARM a/l_Pl(N_4) COMPARISON (End-to-End Shift-Refitting Full-Refit SE!)
    ax = axes[0, 2]
    arm_styles = [
        ("ArmA_Fixed_2p20_0p60", vA, sA, "#4B5563", "s", "Arm A: Fixed (2.20,0.60)"),
        ("ArmC_Living_CliffordCLR", vC, sC, "#059669", "o", "Arm C: Living CliffordCLR"),
        ("ArmB_Route2_RG_Flow", vB, sB, "#DC2626", "D", "Arm B: Route-#2 RG-Flow"),
    ]
    all_n4 = [v["N4"] for v in vA]
    xg = np.linspace(min(all_n4) * 0.94, max(all_n4) * 1.06, 60)
    for _, vols_a, sum_a, col, mk, lbl in arm_styles:
        n4s = np.array([v["N4"] for v in vols_a], dtype=np.float64)
        als = np.array([v["a_lPl_2d_primary_fc"] for v in vols_a], dtype=np.float64)
        ses = np.array([v["a_lPl_2d_se_e2e_fullrefit_fc"] for v in vols_a], dtype=np.float64)
        ax.errorbar(n4s, als, yerr=ses, fmt=f"{mk}-", color=col, lw=1.6, ms=6.5, capsize=3.5, label=lbl)
        uv = sum_a["uv_fit_qual129_primary"] if sum_a["uv_fit_qual129_primary"]["beta"] is not None else sum_a["uv_fit_nw_primary"]
        if uv["beta"] is not None:
            yg = np.exp(uv["c0"] + uv["beta"] * np.log(xg))
            tag_f = "Q" if sum_a["uv_fit_qual129_primary"]["beta"] is not None else "NW"
            ax.plot(xg, yg, "--", color=col, lw=1.1, alpha=0.75, label=f"  {tag_f}: beta={uv['beta']:+.3f}+/-{uv['beta_se']:.3f}")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel("4-Volume N_4 (log scale)"); ax.set_ylabel("a / l_Pl (E2E Shift-Refit Full-Refit SE)")
    ax.set_title("C. Decisive 3-Arm Lattice Spacing a/l_Pl(N_4)", fontsize=8.9, fontweight="bold")
    ax.legend(fontsize=6.0, loc="best"); ax.grid(True, which="both", alpha=0.25)

    # Panel D: Top-Volume Nearest-Integer Aligned Droplets (Arm A vs Arm B vs Arm C)
    ax = axes[1, 0]
    for lbl, pt, col in [("Arm A Fixed", vA[-1], "#4B5563"), ("Arm C Living", vC[-1], "#059669"), ("Arm B Route-#2 RG", vB[-1], "#DC2626")]:
        prof = np.array(pt["pooled_profile_mean_fitted_aligned"], dtype=np.float64)
        u_t = (np.arange(len(prof)) - len(prof) / 2.0) / float(len(prof))
        ax.plot(u_t, prof / max(float(np.sum(prof)), 1.0), lw=1.9, color=col,
                label=f"{lbl} ({pt['kappa0']:.2f},{pt['delta']:.2f}) Tbl={pt['T_blob_primary_fc']}/{pt['T']} a={pt['a_lPl_2d_primary_fc']:.2f}")
    ax.set_xlabel("Centered Periodic Ring Coordinate (t - T/2) / T")
    ax.set_ylabel("Normalized Slice Volume V_3(t) / sum V_3")
    ax.set_title(f"D. Top-Vol ({int(vA[-1]['N4'])}) Droplets (Nearest-Integer Recentering)", fontsize=8.8, fontweight="bold")
    ax.legend(fontsize=6.5, loc="upper right"); ax.grid(alpha=0.25)

    # Panel E: Top-Volume Minimax Dual-Branch Swap Acceptance Profiles (All 3 Arms)
    ax = axes[1, 1]
    for lbl, pt, col in [("Arm A Fixed", vA[-1], "#4B5563"), ("Arm C Living", vC[-1], "#059669"), ("Arm B RG-Flow", vB[-1], "#DC2626")]:
        wa = pt["warm"]["accs"]; ca = pt["cold"]["accs"]
        kp = np.arange(len(wa))
        ax.plot(kp, wa, "o-", color=col, lw=1.4, ms=4.5, label=f"{lbl} W (min={pt['warm']['min_acc']:.2f})")
        ax.plot(kp, ca, "s--", color=col, lw=1.2, ms=4.0, alpha=0.72, label=f"{lbl} C (min={pt['cold']['min_acc']:.2f})")
    ax.axhline(MIN_ACC_GATE, color="#111827", ls=":", lw=1.2, label=f"Min-Acc Gate ({MIN_ACC_GATE})")
    ax.set_ylim(0.0, 1.02)
    ax.set_xlabel("Adjacent Ladder Gap Index k"); ax.set_ylabel("Production Swap Acceptance Rate")
    ax.set_title(f"E. Top-Vol ({int(vA[-1]['N4'])}) Minimax Dual-Branch Swap Profile", fontsize=8.8, fontweight="bold")
    ax.legend(fontsize=6.0, ncol=2, loc="lower right"); ax.grid(alpha=0.25)

    # Panel F: UV Contraction Slope Forest Plot (beta +/- 1.96 SE across All 3 Arms)
    ax = axes[1, 2]
    y_pos = np.arange(3)
    arm_labels = ["Arm A\nFixed (2.20,0.60)", "Arm C\nLiving CliffordCLR", "Arm B\nRoute-#2 RG-Flow"]
    arm_cols = ["#4B5563", "#059669", "#DC2626"]
    arm_sums = [sA, sC, sB]
    for idx, (sum_a, col) in enumerate(zip(arm_sums, arm_cols)):
        uv_q = sum_a["uv_fit_qual129_primary"]
        uv_nw = sum_a["uv_fit_nw_primary"]
        uv = uv_q if uv_q["beta"] is not None else uv_nw
        tag_u = "Qual129" if uv_q["beta"] is not None else "NW(desc)"
        if uv["beta"] is not None:
            b = uv["beta"]; bse = uv["beta_se"]
            ax.errorbar([b], [idx], xerr=[1.96 * bse], fmt="o", color=col, ms=8.0, lw=2.0, capsize=5)
            ax.text(b, idx + 0.18, f"{tag_u}: {b:+.3f} +/- {bse:.3f} (95% CI [{b-1.96*bse:+.2f},{b+1.96*bse:+.2f}])",
                    ha="center", fontsize=6.4, color=col, fontweight="bold")
    ax.axvline(0.0, color="#111827", ls="--", lw=1.2, label="Constant Cutoff (beta = 0)")
    ax.margins(x=0.22)
    ax.set_yticks(y_pos); ax.set_yticklabels(arm_labels, fontsize=7.8)
    ax.set_ylim(-0.6, 2.7)
    ax.set_xlabel("Power-Law UV Exponent beta (+/- 1.96 SE, E2E Full-Refit JK)")
    cAB = s["comparisons"]["top_volume_ArmA_minus_ArmB"]
    z_str = f"{cAB['z']:+.2f}s" if cAB["z"] is not None else "n/a"
    ax.set_title(f"F. UV Exponent 95% Wald CIs (Top-Vol A-B z={z_str})", fontsize=8.8, fontweight="bold")
    ax.legend(fontsize=6.8, loc="lower left"); ax.grid(axis="x", alpha=0.25)

    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png, dpi=160)
    plt.close(fig)


def main() -> None:
    ap = argparse.ArgumentParser(description="EXP-LP-129: Minimax Dual-Branch Equirejection & 3-Arm 4D CDT Continuum Scaling")
    ap.add_argument("--mode", choices=["dev", "conf"], default="conf")
    ap.add_argument("--threads", type=int, default=8)
    ap.add_argument("--no-write-receipt", action="store_true")
    args = ap.parse_args()

    t0 = time.time()
    prov_start = _git_provenance_129()
    dev_mode = args.mode == "dev"
    if not dev_mode and prov_start["git_dirty"]:
        raise RuntimeError("Refusing confirmatory run on dirty git tree! Commit all changes cleanly first.")
    ns = PHILOX_NAMESPACE_DEV if dev_mode else PHILOX_NAMESPACE_CONF
    ledger = m119.PhiloxStreamLedger(ns)
    n_threads = max(1, min(args.threads, 8))

    g0 = run_g0_mpmath_gate_129()
    print(f"[G0 55-dps mpmath Mod 129] passed={g0['passed']} max_err={g0['max_err']:.2e}", flush=True)

    with tempfile.TemporaryDirectory() as td:
        lib, c_meta = compile_exp129_lib(td)
        st = run_engine_self_tests_129(lib, ledger, dev_mode)
        print(
            f"[Part 1 Engine ST1-ST7+M12] passed={st['passed']} "
            f"ST3B_swap={st['ST3B_direct_prod_swap_passed']} (acc={st['ST3B_direct_prod_swap_accepted']}/{st['ST3B_direct_prod_swap_trials']}, z={st['ST3B_direct_prod_swap_acc_z_score']:.2f}) | "
            f"ST6B_M12={st['ST6B_M12_passed']} ({st['ST6B_M12_total_moves']}) | ST7={st['ST7_step_qtilde_tracking_passed']}",
            flush=True,
        )

        # Part 2: Live 6.5k 1:1 3-Arm Living CliffordCLR + 4-Volume Autonomous Living Flow (5k..12.5k)
        print("\n[Part 2 Live 6.5k 3-Arm Living CliffordCLR + 4-Volume Autonomous Flow (5k..12.5k)]...", flush=True)
        p2_6p5k = m122.run_part3_settled_living_3arm(lib, n_threads, ledger, dev_mode)
        p2s = p2_6p5k["summary"]
        print(
            f"  [6.5k 3-Arm] Living K_SL={p2s['K_SL_living_mean']:.4f} vs Unc={p2s['K_SL_uncoupled_mean']:.4f} "
            f"(dK={p2s['delta_K_SL_unc_minus_liv']:+.4f}, margin={p2s['K_SL_separation_margin']:+.4f}) | "
            f"k0*={p2s['kappa0_living_mean']:.4f} (gap={p2s['kappa0_living_wc_gap']:.4f}, dr={p2s['max_living_tail_half_drift']:.4f})",
            flush=True,
        )
        flow_specs = LIVING_FLOW_VOLUMES_DEV if dev_mode else LIVING_FLOW_VOLUMES_CONF
        flow_pts: List[Dict[str, Any]] = []
        for vid, vn4, vt in flow_specs:
            fp = m128.run_living_coupled_volume_point(lib, vid, vn4, vt, n_threads, ledger, dev_mode)
            flow_pts.append(fp)
            print(
                f"  [Living Flow {vid}] N4={int(vn4)} T={vt}: K_SL*={fp['K_SL_mean']:.4f} K_TL*={fp['K_TL_mean']:.4f} "
                f"-> k0*={fp['kappa0_mean']:.4f} (gap={fp['kappa0_wc_gap']:.4f}) dl*={fp['delta_mean']:.4f} (gap={fp['delta_wc_gap']:.4f}) ({fp['elapsed_sec']:.1f}s)",
                flush=True,
            )
        p2_bundle = {"primary_6p5k_3arm": p2_6p5k, "multi_volume_flow": flow_pts}

        # Populate Arm C live from Part 2's measured (k0*(N_4), dl*(N_4))!
        specsA = _to_dev_specs(ARM_A_FIXED_CONF) if dev_mode else ARM_A_FIXED_CONF
        specsB = _to_dev_specs(ARM_B_RG_CONF) if dev_mode else ARM_B_RG_CONF
        tmplC = _to_dev_specs(ARM_C_LIVING_TEMPLATE_CONF) if dev_mode else ARM_C_LIVING_TEMPLATE_CONF
        specsC: List[Dict[str, Any]] = []
        for c_pt, fp in zip(tmplC, flow_pts):
            pt = dict(c_pt)
            pt["k0"] = float(fp["kappa0_mean"])
            pt["dl"] = float(fp["delta_mean"])
            pt["k4_init"] = float(0.916 + 0.082 * (pt["k0"] - 2.20) + 0.06 * (pt["dl"] - 0.60))
            specsC.append(pt)

        # Part 3: Decisive 3-Arm 4-Volume Continuum-Scaling Comparison
        print("\n[Part 3A — Arm A: Fixed Bare Coupling (2.20, 0.60) Baseline Ladder]...", flush=True)
        volsA = [run_single_volume_point_129(lib, "armA", pt, n_threads, ledger, dev_mode) for pt in specsA]

        print("\n[Part 3B — Arm B: Bare-Coupling Route-#2 Diagonal RG-Flow Ladder]...", flush=True)
        volsB = [run_single_volume_point_129(lib, "armB", pt, n_threads, ledger, dev_mode) for pt in specsB]

        print("\n[Part 3C — Arm C: Live Autonomous Living CliffordCLR (k0*(N4), dl*(N4)) Ladder]...", flush=True)
        volsC = [run_single_volume_point_129(lib, "armC", pt, n_threads, ledger, dev_mode) for pt in specsC]

        p3_arms = {
            "ArmA_Fixed_2p20_0p60": volsA,
            "ArmB_Route2_RG_Flow": volsB,
            "ArmC_Living_CliffordCLR": volsC,
        }

    prov_end = _git_provenance_129()
    prov = {
        "git_head_sha_start": prov_start["git_head_sha"], "git_head_sha_end": prov_end["git_head_sha"],
        "git_head_sha": prov_end["git_head_sha"], "git_branch": prov_end["git_branch"],
        "git_dirty_start": prov_start["git_dirty"], "git_dirty_end": prov_end["git_dirty"],
        "git_dirty": bool(prov_start["git_dirty"] or prov_end["git_dirty"]),
        "script_relpath": prov_start["script_relpath"], "script_sha256": prov_start["script_sha256"],
        "lean_module_relpath": prov_start["lean_module_relpath"], "lean_module_sha256": prov_start["lean_module_sha256"],
    }
    seed_audit = {"namespace": f"0x{ns:04X}", "total_allocs": len(ledger.records), "unique_keys": len(ledger.used)}
    data: Dict[str, Any] = {
        "experiment": "EXP-LP-129",
        "title": "Minimax Dual-Branch Syed Equirejection (M=10-12, QT_SCALE=4.2), End-to-End Shift-Refit JK, & 3-Arm 4D CDT Continuum Scaling",
        "mode": args.mode, "threads": n_threads, "philox_namespace": ns,
        "provenance": prov, "c_kernel": c_meta, "seed_audit": seed_audit,
        "part_g0_mpmath": g0, "part1_self_tests": st,
        "part2_living_3arm_and_flow": p2_bundle,
        "part3_three_arm_continuum": p3_arms,
        "elapsed_sec": float(time.time() - t0),
    }
    data["summary"] = adjudicate_129(data)
    data = m119._sanitize_json(data)
    s = data["summary"]
    print("\n=== EXP-LP-129 SUMMARY ===", flush=True)
    print(f"  Overall PASS: {s['overall_pass']} ({data['elapsed_sec']:.1f}s) | maxQt={s['max_qtilde_step_all_arms']:.3f} tailHits={s['total_tail_eval_hits_all_arms']} mod50={s['total_mod50_fail']}", flush=True)
    for k, v in s["gates"].items():
        print(f"    {k}: {v}", flush=True)
    for name, asum in s["arm_summaries"].items():
        print(
            f"  [{name:25s}] Qual129={asum['n_qual129']}/{asum['n_volumes']} NW={asum['n_non_wrapping']}/{asum['n_volumes']} "
            f"TotRT={asum['total_RT']} minA={asum['min_acc_all']:.2f} hits={asum['total_tail_hits']} | "
            f"UV(Q129)={asum['uv_fit_qual129_primary']['beta']} ({asum['uv_fit_qual129_primary']['classification']}) | "
            f"UV(NW)={asum['uv_fit_nw_primary']['beta']} +/- {asum['uv_fit_nw_primary']['beta_se']}",
            flush=True,
        )
    print(f"  Comparisons: {s['comparisons']}", flush=True)

    if not args.no_write_receipt and not dev_mode:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        payload = json.dumps(data, indent=2, allow_nan=False)
        if "/Users/" in payload:
            raise RuntimeError("Local workstation path leak detected in EXP-LP-129 JSON!")
        RESULTS_JSON.write_text(payload + "\n", encoding="utf-8")
        digest = hashlib.sha256(RESULTS_JSON.read_bytes()).hexdigest()
        RESULTS_SHA.write_text(f"{digest}  {RESULTS_JSON.name}\n", encoding="utf-8")
        generate_figure_129(data, FIGURE_PNG)
        print(f"  Wrote {RESULTS_JSON.relative_to(REPO_ROOT)} (sha256={digest[:16]}...) and {FIGURE_PNG.relative_to(REPO_ROOT)}", flush=True)
    elif dev_mode and not args.no_write_receipt:
        tmp_fig = Path("/tmp/fig156_dev_preview.png")
        generate_figure_129(data, tmp_fig)
        print(f"  [dev] Verified figure rendering -> {tmp_fig}", flush=True)


if __name__ == "__main__":
    main()
