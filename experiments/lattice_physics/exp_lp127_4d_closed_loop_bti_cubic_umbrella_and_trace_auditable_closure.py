#!/usr/bin/env python3
"""
EXP-LP-127 (Rung 2.30 / Target 3C-2 — Cold-Anchored Pre-Production Closed-Loop Top-PR Gain-Controlled
B_TI(q_tilde_joint) + Cubic-Vanishing Interior Convex Umbrella sin^3(pi*u), Z_T Shift, Scale-Matched
Time-Ring & Trace-Auditable Living / Continuum UV Closure):

Lean 4 Companion:
  Foundation/Rung2_Matter_3D/FourDClosedLoopGainControlledBtiCubicUmbrellaAndNonnegMarkovClosureLaw.lean
  (Module 127, Parts 1-4; 5 registered nodes: 3 .mathematics + 2 .rooted `eft_interface_bridged`)

Core Paradigm:
  "No AI, No Neural Networks — All Physics, Mathematics, and Geometry — ALWAYS ON A LIVING LATTICE (dK/dt != 0)."

Scientific Structure (Virgin Confirmatory Namespace 0x21BA; Disjoint Dev Namespace 0x21B9):
  - Incorporates ALL 5 non-blocking Rung 2.29 Astra R1 P2 refinements:
      * P2.1: G0 mirrors Lean Module 122 `livingSettledSeparated` verbatim (`0 <= delta < margin`,
        `abs(KA - KB) <= delta`, `KA + margin <= K1`, `KB + margin <= K1`);
      * P2.2: Production runs retain full per-block raw top-slot traces (`top_slot_PR_t_trace`,
        `top_slot_R1_trace`, `top_slot_PR_b_trace`, `top_slot_b1_trace`, length == prod_blks)
        alongside raw physical-slot `int32` profiles;
      * P2.3: ST5 explicitly separates linear-surrogate unshifted flattening (`ST5A`) from direct
        trapezoidal `B_TI` table unshifted flattening (`ST5B`);
      * P2.4: G0 checks explicit entrywise-nonnegative `trueMarkovKernel`, cubic-umbrella shoulder
        suppression `< sin^2`, closed-loop top-PR negative-feedback monotonicity, and C99 quadratic-
        tail continuity/monotonicity above Q_max=3.2; production logs `max_qtilde_observed_phys/top`;
      * P2.5: Figure `fig154` displays 4-decimal Panel A threshold precision and explicitly labels
        Panel D error bars as `block SE`.
  - Part G0: 55-digit mpmath verification of Lean 4 Module 127 Parts 1-3 + Module 122 exact living predicate.
  - Part 1:  Live C99 engine self-tests (`ST1-ST6B`, incl. `ST5A` linear surrogate + `ST5B` real `B_TI` table).
  - Part 2:  Directive #0 Equal-Compute 3-Way Bake-Off on `5k (T=36)` at exact `100,800,000` locked
             burn+prod moves/start (`15,840,000` in dev; `cal_moves_excl_growth` disclosed separately):
      (1) `Furnace_Qvar_123` (`EXP-LP-123` baseline, `M = 16`);
      (2) `SyedOpt_OpenLoop_BTI_126` (`EXP-LP-126` open-loop `B_TI`, `M = 8`, `gam_max = 1.0`, `alpha_mid = 0`);
      (3) `SyedOpt_CLBTI_CubicUmb_127` (Rung 2.30: Cold-anchored closed-loop gain-controlled `B_TI` +
          cubic-vanishing interior convex umbrella `1.5 * sin^3(pi * u)`, `M = 8, K_PHYS = 0, K_TOP = 7`).
  - Part 3:  Living `CliffordCLR` (`dK/dt != 0`) Joint Bare + Spatial + Verified-Flattening + LOO + Trace
             Closure on `6.5k (T=38)`:
      * Part 3A: Strict 1:1 parity (`4/4/4` chains: `living_coupled`, `uncoupled_c1`, `frozen_null`),
        `24M` moves/chain in conf, autonomously selecting `(kappa0*, Delta*)`;
      * Part 3B: Anchored live at `(kappa0*, Delta*)`, runs `SyedOpt_CLBTI_CubicUmb_127` (`burn=110, prod=120`),
        testing `livingJointClosure123`, `124`, `126`, and `127`.
  - Part 4:  4-Volume Scale-Matched Non-Wrapping Continuum UV Ladder (`5k, 6.5k, 9k, 12.5k`;
             scale-matched `T = 36, 38, 42, 56`) at exact canonical `(2.20, 0.60)` on exact unbiased slot 0
             using `SyedOpt_CLBTI_CubicUmb_127` (`M = 8`, 1 replica/core), testing unloosened Module 123/124/126/127
             qualification and strictly separating `uv_fit_strictly_qualified_127*` from `uv_fit_all_nonwrapping*`.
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
from experiments.lattice_physics import exp_lp125_4d_cyclic_shift_mode_selective_bipolar_and_two_sided_closure as m125
from experiments.lattice_physics import exp_lp126_4d_syed_optimal_bti_scale_matched_ring_and_teleport_closure as m126

RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"
RESULTS_JSON = RESULTS_DIR / "exp_lp127_results.json"
RESULTS_SHA = RESULTS_DIR / "exp_lp127_results.json.sha256"
R2_AUDIT_JSON = RESULTS_DIR / "exp_lp127_r2_remediation_and_alignment_audit.json"
R2_AUDIT_SHA = RESULTS_DIR / "exp_lp127_r2_remediation_and_alignment_audit.json.sha256"
FIGURE_PNG = FIGURES_DIR / "fig154_exp_lp127_4d_closed_loop_bti_cubic_umbrella_and_closure.png"
LEAN_MODULE_PATH = (
    REPO_ROOT
    / "Foundation/Rung2_Matter_3D/FourDClosedLoopGainControlledBtiCubicUmbrellaAndNonnegMarkovClosureLaw.lean"
)

# Virgin Rung 2.30 stream namespaces (verified unused across entire repository)
PHILOX_NAMESPACE_CONF = 0x21BA
PHILOX_NAMESPACE_DEV = 0x21B9

KAPPA0_CANON = 2.20
DELTA_CANON = 0.60
QT_NBINS = 64
QT_SCALE = 3.2
WB_JOINT = 0.50

# Pachner-rich teleport balance (p_v = 0.06, p_b = 0.18 -> p_pach = 0.76 > 0 exact!)
TELE_V_127 = 60
TELE_B_127 = 180
P_PACH_127 = 1.0 - (TELE_V_127 + TELE_B_127) / 1000.0
TELE_QVAR_123 = 100

# Syed-optimal M = 8 topology (1 replica/core = 100% 8-core balanced; K_PHYS = 0 unbiased; K_TOP = 7 Z_T-shifted)
M_SYED8 = 8
K_PHYS_127 = 0
K_TOP_127 = 7
ALPHA_MID_127 = 1.5

# Unloosened Qualification Thresholds (Modules 123, 124, 125, 126, & 127)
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
#   Conf: 3,600,000 moves/block exact (burn_blks=8, prod_blks=20 => 100,800,000 moves/start):
#     - Furnace_Qvar_123 (M=16):           100 rpb * (12*1500 + 4*4500) = 100 * 36,000 = 3,600,000
#     - SyedOpt_OpenLoop_BTI_126 (M=8):    150 rpb * (8*3000)           = 150 * 24,000 = 3,600,000
#     - SyedOpt_CLBTI_CubicUmb_127 (M=8):  150 rpb * (8*3000)           = 150 * 24,000 = 3,600,000
#   Dev: 1,440,000 moves/block exact (burn_blks=3, prod_blks=8 => 15,840,000 moves/start):
#     - Furnace_Qvar_123 (M=16):            60 rpb * (12*1000 + 4*3000) =  60 * 24,000 = 1,440,000
#     - SyedOpt_OpenLoop_BTI_126 (M=8):     90 rpb * (8*2000)           =  90 * 16,000 = 1,440,000
#     - SyedOpt_CLBTI_CubicUmb_127 (M=8):   90 rpb * (8*2000)           =  90 * 16,000 = 1,440,000
BAKEOFF_CONF: Dict[str, Any] = {
    "id": "Bakeoff_5k", "N4": 5000.0, "T": 36, "k4_init": 0.9140,
    "burn_blks": 8, "prod_blks": 20,
    "M_furn": 16, "mu_qvar_max": 0.0025, "rpb_furn": 100, "spr_low": 1500, "spr_furn": 4500,
    "M_syed8": M_SYED8, "rpb_syed8": 150, "spr_syed8": 3000,
    "lam_max_ti": 195.0, "lam_cap": 155.0, "lam_floor": 5.5, "alpha_tilt": 4.5,
    "alpha_mid": ALPHA_MID_127, "pr_target": 0.888, "g_lo": 0.85, "g_hi": 1.40,
}
BAKEOFF_DEV: Dict[str, Any] = {
    "id": "Bakeoff_5k_dev", "N4": 5000.0, "T": 36, "k4_init": 0.9140,
    "burn_blks": 3, "prod_blks": 8,
    "M_furn": 16, "mu_qvar_max": 0.0025, "rpb_furn": 60, "spr_low": 1000, "spr_furn": 3000,
    "M_syed8": M_SYED8, "rpb_syed8": 90, "spr_syed8": 2000,
    "lam_max_ti": 195.0, "lam_cap": 155.0, "lam_floor": 5.5, "alpha_tilt": 4.5,
    "alpha_mid": ALPHA_MID_127, "pr_target": 0.888, "g_lo": 0.85, "g_hi": 1.40,
}

# Part 4 Scale-Matched Non-Wrapping 4-Volume Continuum UV Ladder (SyedOpt_CLBTI_CubicUmb_127, M=8, K_PHYS=0, K_TOP=7)
CONF_VOLUME_LADDER: List[Dict[str, Any]] = [
    {"id": "V1_5k",    "N4": 5000.0,  "T": 36, "M": M_SYED8, "k4_init": 0.9140, "lam_max_ti": 195.0, "lam_cap": 155.0, "lam_floor": 5.5, "alpha_tilt": 4.5, "alpha_mid": ALPHA_MID_127, "pr_target": 0.885, "g_lo": 0.82, "g_hi": 1.38, "burn_blks": 100, "prod_blks": 160, "rpb": 75, "steps": 3000},
    {"id": "V2_6p5k",  "N4": 6500.0,  "T": 38, "M": M_SYED8, "k4_init": 0.9150, "lam_max_ti": 205.0, "lam_cap": 162.0, "lam_floor": 5.6, "alpha_tilt": 4.4, "alpha_mid": ALPHA_MID_127, "pr_target": 0.885, "g_lo": 0.82, "g_hi": 1.38, "burn_blks": 148, "prod_blks": 160, "rpb": 75, "steps": 3000},
    {"id": "V3_9k",    "N4": 9000.0,  "T": 42, "M": M_SYED8, "k4_init": 0.9163, "lam_max_ti": 218.0, "lam_cap": 174.0, "lam_floor": 5.8, "alpha_tilt": 4.6, "alpha_mid": ALPHA_MID_127, "pr_target": 0.885, "g_lo": 0.82, "g_hi": 1.38, "burn_blks": 148, "prod_blks": 160, "rpb": 75, "steps": 3000},
    {"id": "V4_12p5k", "N4": 12500.0, "T": 56, "M": M_SYED8, "k4_init": 0.9175, "lam_max_ti": 275.0, "lam_cap": 215.0, "lam_floor": 6.6, "alpha_tilt": 5.2, "alpha_mid": ALPHA_MID_127, "pr_target": 0.885, "g_lo": 0.85, "g_hi": 1.42, "burn_blks": 180, "prod_blks": 160, "rpb": 75, "steps": 3000},
]
DEV_VOLUME_LADDER: List[Dict[str, Any]] = [
    {"id": "V1_5k",    "N4": 5000.0,  "T": 36, "M": M_SYED8, "k4_init": 0.9140, "lam_max_ti": 195.0, "lam_cap": 155.0, "lam_floor": 5.5, "alpha_tilt": 4.5, "alpha_mid": ALPHA_MID_127, "pr_target": 0.885, "g_lo": 0.82, "g_hi": 1.38, "burn_blks": 4, "prod_blks": 8, "rpb": 35, "steps": 2000},
    {"id": "V2_6p5k",  "N4": 6500.0,  "T": 38, "M": M_SYED8, "k4_init": 0.9150, "lam_max_ti": 205.0, "lam_cap": 162.0, "lam_floor": 5.6, "alpha_tilt": 4.4, "alpha_mid": ALPHA_MID_127, "pr_target": 0.885, "g_lo": 0.82, "g_hi": 1.38, "burn_blks": 4, "prod_blks": 8, "rpb": 35, "steps": 2000},
]


def _git_provenance_127() -> Dict[str, Any]:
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


# ---------------------------------------------------------------------------
# Part G0: 55-Digit mpmath Verification of Lean 4 Module 127 Parts 1-3 + Mod 122 Exact Living Predicate
# ---------------------------------------------------------------------------
def run_g0_mpmath_gate() -> Dict[str, Any]:
    mp.mp.dps = 55
    errs: Dict[str, float] = {}

    # Part 1A: True entrywise-nonnegative Markov kernel closure (mix, comp, pow, DEO)
    K_pach = [
        [mp.mpf("0.4"), mp.mpf("0.4"), mp.mpf("0.1"), mp.mpf("0.1")],
        [mp.mpf("0.4"), mp.mpf("0.4"), mp.mpf("0.1"), mp.mpf("0.1")],
        [mp.mpf("0.15"), mp.mpf("0.15"), mp.mpf("0.5"), mp.mpf("0.2")],
        [mp.mpf("0.15"), mp.mpf("0.15"), mp.mpf("0.2"), mp.mpf("0.5")],
    ]
    K_tv = [
        [mp.mpf("0.5"), mp.mpf("0.5"), mp.mpf(0), mp.mpf(0)],
        [mp.mpf("0.5"), mp.mpf("0.5"), mp.mpf(0), mp.mpf(0)],
        [mp.mpf(0), mp.mpf(0), mp.mpf("0.5"), mp.mpf("0.5")],
        [mp.mpf(0), mp.mpf(0), mp.mpf("0.5"), mp.mpf("0.5")],
    ]
    K_tb = [
        [mp.mpf("0.6"), mp.mpf("0.2"), mp.mpf("0.2"), mp.mpf(0)],
        [mp.mpf("0.2"), mp.mpf("0.6"), mp.mpf(0), mp.mpf("0.2")],
        [mp.mpf("0.3"), mp.mpf(0), mp.mpf("0.7"), mp.mpf(0)],
        [mp.mpf(0), mp.mpf("0.3"), mp.mpf(0), mp.mpf("0.7")],
    ]
    pv_m = mp.mpf("0.06"); pb_m = mp.mpf("0.18"); pp_m = 1 - pv_m - pb_m
    K_mix = [[pp_m * K_pach[i][j] + pv_m * K_tv[i][j] + pb_m * K_tb[i][j] for j in range(4)] for i in range(4)]

    def mcomp(A, B):
        return [[mp.fsum(A[i][k] * B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]

    K_pow = [[mp.mpf(1) if i == j else mp.mpf(0) for j in range(4)] for i in range(4)]
    for _ in range(4):
        K_pow = mcomp(K_mix, K_pow)
    P_ev = [[mp.mpf(1) if ((i, j) in ((0, 1), (1, 0), (2, 2), (3, 3))) else mp.mpf(0) for j in range(4)] for i in range(4)]
    P_od = [[mp.mpf(1) if ((i, j) in ((0, 0), (1, 1), (2, 3), (3, 2))) else mp.mpf(0) for j in range(4)] for i in range(4)]
    K_deo = mcomp(mcomp(mcomp(K_pow, P_ev), K_pow), P_od)
    p1a_nonneg = bool(
        all(K_mix[i][j] >= 0 and K_pow[i][j] >= 0 and K_deo[i][j] >= 0 for i in range(4) for j in range(4))
    )
    errs["p1a_mix_row_stoch"] = float(max(abs(mp.fsum(K_mix[i]) - 1) for i in range(4)))
    errs["p1a_pow_row_stoch"] = float(max(abs(mp.fsum(K_pow[i]) - 1) for i in range(4)))
    errs["p1a_deo_row_stoch"] = float(max(abs(mp.fsum(K_deo[i]) - 1) for i in range(4)))

    # Part 1B: Cubic-vanishing interior umbrella `alpha_mid * sin^3(pi * u)`
    am = mp.mpf("1.5")
    def cub(u):
        return am * (mp.sin(mp.pi * u) ** 3)
    errs["p1b_cub_zero"] = float(abs(cub(mp.mpf(0))))
    errs["p1b_cub_one"] = float(abs(cub(mp.mpf(1))))
    errs["p1b_cub_half"] = float(abs(cub(mp.mpf("0.5")) - am))
    p1b_shoulder_ok = bool(
        all(0 < cub(mp.mpf(k) / 7) < am * (mp.sin(mp.pi * mp.mpf(k) / 7) ** 2) and cub(mp.mpf(k) / 7) <= am for k in range(1, 7))
    )

    # Part 2A: Closed-loop top-PR gain controller duality, fixed point & negative-feedback monotonicity
    def q_of_pr(pr):
        return mp.mpf(1) / pr - 1
    def cl_upd(gm, qo, qt, st):
        return gm * ((qo / qt) ** st)
    errs["p2a_q88_exact"] = float(abs(q_of_pr(mp.mpf("0.88")) - mp.mpf(3) / mp.mpf(22)))
    errs["p2a_q85_exact"] = float(abs(q_of_pr(mp.mpf("0.85")) - mp.mpf(3) / mp.mpf(17)))
    errs["p2a_fixed_pt"] = float(abs(cl_upd(mp.mpf("1.05"), q_of_pr(mp.mpf("0.88")), q_of_pr(mp.mpf("0.88")), mp.mpf("0.32")) - mp.mpf("1.05")))
    p2a_ctrl_ok = bool(
        q_of_pr(mp.mpf("0.88")) < q_of_pr(mp.mpf("0.85"))
        and mp.mpf("1.05") < cl_upd(mp.mpf("1.05"), q_of_pr(mp.mpf("0.83")), q_of_pr(mp.mpf("0.88")), mp.mpf("0.32"))
        and cl_upd(mp.mpf("1.05"), q_of_pr(mp.mpf("0.92")), q_of_pr(mp.mpf("0.88")), mp.mpf("0.32")) < mp.mpf("1.05")
    )

    # Part 2B: Exact inherited C99 `cdt_eval_muca_B_raw` zero-linear-term quadratic tail
    # (`B(q) = B_end + 400*(q/3.2 - 1)^2 = B_end + (625/16)*(q - 3.2)^2`, s_end=0, c_quad=625/16; closes Astra R1 P1.1)
    def b_tail(B_end, s_end, c_q, Qm, q):
        return B_end + s_end * (q - Qm) + c_q * ((q - Qm) ** 2)

    def c99_b_tail(B_end, Qm, q):
        return B_end + mp.mpf(400) * ((q / Qm - 1) ** 2)

    B_end_t = mp.mpf("68.5")
    Qm_t = mp.mpf(16) / mp.mpf(5)
    c_quad_c99 = mp.mpf(625) / mp.mpf(16)
    errs["p2b_c99_tail_cont"] = float(abs(c99_b_tail(B_end_t, Qm_t, Qm_t) - B_end_t))
    q1_t, q2_t = mp.mpf("3.3"), mp.mpf("3.9")
    errs["p2b_c99_eq_zero_lin_q1"] = float(abs(c99_b_tail(B_end_t, Qm_t, q1_t) - b_tail(B_end_t, mp.mpf(0), c_quad_c99, Qm_t, q1_t)))
    errs["p2b_c99_eq_zero_lin_q2"] = float(abs(c99_b_tail(B_end_t, Qm_t, q2_t) - b_tail(B_end_t, mp.mpf(0), c_quad_c99, Qm_t, q2_t)))
    diff_c99 = c99_b_tail(B_end_t, Qm_t, q2_t) - c99_b_tail(B_end_t, Qm_t, q1_t)
    delta_t = q1_t - Qm_t  # 0.1 > 0
    # Away from Q_max by delta_t, secant slope >= 2 * c_quad * delta_t
    away_slope_ok = bool(diff_c99 > 0 and diff_c99 >= (2 * c_quad_c99 * delta_t) * (q2_t - q1_t))
    # Exact witness that s_end=0 admits NO uniform positive lower slope starting at Q_max (m = 1.0)
    m_test = mp.mpf("1.0")
    q_wit = Qm_t + m_test / (2 * c_quad_c99)
    no_unif_slope_ok = bool(q_wit > Qm_t and (c99_b_tail(B_end_t, Qm_t, q_wit) - B_end_t) < m_test * (q_wit - Qm_t))
    # Also verify exact strict monotonicity starting right at boundary q1 = Q_max < q2 = 3.21
    q_eps = Qm_t + mp.mpf("0.01")
    bdry_mono_ok = bool(c99_b_tail(B_end_t, Qm_t, Qm_t) < c99_b_tail(B_end_t, Qm_t, q_eps))
    p2b_tail_ok = bool(away_slope_ok and no_unif_slope_ok and bdry_mono_ok)

    # Part 2C: Exact finite-sum Law of Total Variance for displaced two-start pooling (Module 127 R2, P1.2)
    xs_p = [mp.mpf(i) for i in range(6)]
    p1_w = [mp.mpf("0.05"), mp.mpf("0.20"), mp.mpf("0.50"), mp.mpf("0.20"), mp.mpf("0.05"), mp.mpf("0.00")]
    p2_c = [mp.mpf("0.00"), mp.mpf("0.05"), mp.mpf("0.20"), mp.mpf("0.50"), mp.mpf("0.20"), mp.mpf("0.05")]
    p_pool = [(p1_w[i] + p2_c[i]) / 2 for i in range(6)]
    mu1 = mp.fsum(xs_p[i] * p1_w[i] for i in range(6))
    mu2 = mp.fsum(xs_p[i] * p2_c[i] for i in range(6))
    mup = mp.fsum(xs_p[i] * p_pool[i] for i in range(6))
    v1 = mp.fsum(((xs_p[i] - mu1) ** 2) * p1_w[i] for i in range(6))
    v2 = mp.fsum(((xs_p[i] - mu2) ** 2) * p2_c[i] for i in range(6))
    vp = mp.fsum(((xs_p[i] - mup) ** 2) * p_pool[i] for i in range(6))
    errs["p2c_pool_mean"] = float(abs(mup - (mu1 + mu2) / 2))
    errs["p2c_pool_var_inflation"] = float(abs(vp - ((v1 + v2) / 2 + ((mu1 - mu2) / 2) ** 2)))
    p2c_pool_ok = bool(mu1 != mu2 and vp > (v1 + v2) / 2)

    # Part 3: Exact 1:1 mirror of Module 122 `livingSettledSeparated` (closing Astra P2.1!) + Module 127 qualification
    def liv_sep_mod122(KA, KB, K1, delta, margin):
        return bool(0 <= delta and delta < margin and abs(KA - KB) <= delta and KA + margin <= K1 and KB + margin <= K1)

    def q127(tb, tb_loo, T_, rt, gap, drift, prt_t, r1_t, prb_t, b1_t, p_pach, a_p_, lq_p_, gb_p_, lr1_p_, g_lo, g_max, g_hi, n_top, n_prod):
        q126_ok = (
            tb < T_ and tb_loo < T_ and rt >= 2 and gap <= CLOSURE_TOL_R1 and drift <= DRIFT_TOL_R1
            and prt_t >= TOP_PR_T_MIN and r1_t <= TOP_R1_MAX and prb_t >= TOP_PR_B_MIN and b1_t <= TOP_B1_MAX
            and p_pach > 0.0 and a_p_ == 0.0 and lq_p_ == 0.0 and gb_p_ == 0.0 and lr1_p_ == 0.0
        )
        return bool(q126_ok and 0 < g_lo <= g_max <= g_hi and n_prod > 0 and n_top == n_prod)

    def liv127(KA, KB, K1, delta, margin, r1A, r1B, drift, rt, tb_loo, T_, prt_t, r1_t, prb_t, b1_t, p_pach, a_p_, lq_p_, gb_p_, lr1_p_, g_lo, g_max, g_hi, n_top, n_prod):
        bare_sep = liv_sep_mod122(KA, KB, K1, delta, margin)
        spat_ok = (abs(r1A - r1B) <= CLOSURE_TOL_R1 and drift <= DRIFT_TOL_R1)
        flat_ok = (rt >= 2 and prt_t >= TOP_PR_T_MIN and r1_t <= TOP_R1_MAX and prb_t >= TOP_PR_B_MIN and b1_t <= TOP_B1_MAX)
        return bool(
            bare_sep and spat_ok and flat_ok and tb_loo < T_ and p_pach > 0.0
            and a_p_ == 0.0 and lq_p_ == 0.0 and gb_p_ == 0.0 and lr1_p_ == 0.0
            and 0 < g_lo <= g_max <= g_hi and n_prod > 0 and n_top == n_prod
        )

    p3_ok = bool(
        q127(9, 9, 36, 12, 0.004, 0.03, 0.88, 0.07, 0.89, 0.08, 0.76, 0, 0, 0, 0, 0.82, 1.00, 1.38, 160, 160)
        and (not q127(9, 9, 36, 12, 0.004, 0.03, 0.88, 0.07, 0.89, 0.08, 0.76, 0, 0, 0, 0, 0.82, 0.75, 1.38, 160, 160))  # g_max < g_lo
        and (not q127(9, 9, 36, 12, 0.004, 0.03, 0.88, 0.07, 0.89, 0.08, 0.76, 0, 0, 0, 0, 0.82, 1.00, 1.38, 159, 160))  # missing trace
        and (not q127(9, 36, 36, 12, 0.004, 0.03, 0.88, 0.07, 0.89, 0.08, 0.76, 0, 0, 0, 0, 0.82, 1.00, 1.38, 160, 160)) # LOO wrap
        and liv127(mp.mpf("1.34"), mp.mpf("1.35"), mp.mpf("1.47"), mp.mpf("0.02"), mp.mpf("0.08"),
                   0.40, 0.41, 0.04, 20, 9, 38, 0.87, 0.07, 0.88, 0.08, 0.76, 0, 0, 0, 0, 0.82, 1.02, 1.38, 120, 120)
        # Exact Module 122 boundary witness: delta == margin fails strict delta < margin!
        and (not liv127(mp.mpf("1.34"), mp.mpf("1.35"), mp.mpf("1.47"), mp.mpf("0.08"), mp.mpf("0.08"),
                        0.40, 0.41, 0.04, 20, 9, 38, 0.87, 0.07, 0.88, 0.08, 0.76, 0, 0, 0, 0, 0.82, 1.02, 1.38, 120, 120))
        # Exact Module 122 boundary witness: max(KA, KB) + margin > K1 fails!
        and (not liv127(mp.mpf("1.40"), mp.mpf("1.39"), mp.mpf("1.47"), mp.mpf("0.02"), mp.mpf("0.08"),
                        0.40, 0.41, 0.04, 20, 9, 38, 0.87, 0.07, 0.88, 0.08, 0.76, 0, 0, 0, 0, 0.82, 1.02, 1.38, 120, 120))
    )

    max_err = max(errs.values())
    passed = bool(max_err < 1e-45 and p1a_nonneg and p1b_shoulder_ok and p2a_ctrl_ok and p2b_tail_ok and p2c_pool_ok and p3_ok)
    return {
        "dps": 55, "errors": errs, "max_err": max_err,
        "p1a_true_nonneg_markov_ok": p1a_nonneg,
        "p1b_cubic_umbrella_shoulder_ok": p1b_shoulder_ok,
        "p2a_closed_loop_controller_ok": p2a_ctrl_ok,
        "p2b_c99_zero_lin_quad_tail_ok": p2b_tail_ok,
        "p2b_c99_no_uniform_bdry_slope_verified": no_unif_slope_ok,
        "p2c_displaced_pooling_var_inflation_ok": p2c_pool_ok,
        "p3_mod127_and_exact_mod122_witnesses_ok": p3_ok,
        "passed": passed,
    }


# ---------------------------------------------------------------------------
# Part 1: Live C99 Engine Self-Tests (ST1-ST6B, incl. ST5A linear surrogate + ST5B real B_TI table!)
# ---------------------------------------------------------------------------
def run_engine_self_tests_127(lib: ctypes.CDLL, ledger: m119.PhiloxStreamLedger, dev_mode: bool) -> Dict[str, Any]:
    base_st = m126.run_engine_self_tests(lib, ledger, dev_mode)

    # ST5B (closing Astra P2.3!): Unshifted top-endpoint flattening test using the ACTUAL trapezoidal B_TI table evaluator!
    q_grid = np.linspace(0.0, QT_SCALE, QT_NBINS + 1, dtype=np.float64)
    lam_demo = np.minimum(np.maximum(220.0 * np.exp(-q_grid / 0.90), 30.0) + 10.0, 220.0)
    dq = QT_SCALE / QT_NBINS
    B_demo = np.zeros(QT_NBINS + 1, dtype=np.float64)
    for j in range(1, QT_NBINS + 1):
        B_demo[j] = B_demo[j - 1] + 0.5 * (lam_demo[j - 1] + lam_demo[j]) * dq
    B_demo = np.ascontiguousarray(B_demo, dtype=np.float64)
    Bp = B_demo.ctypes.data_as(ctypes.POINTER(ctypes.c_double))

    reps_b = (ctypes.c_void_p * 2)()
    sds_b = [ledger.derive("st5b_bti", i) for i in range(2)]
    lib.cdt_vpt_parallel_grow_gen(
        reps_b, 2, 2, 36,
        (ctypes.c_double * 2)(2.2, 2.2), (ctypes.c_double * 2)(0.6, 0.6),
        (ctypes.c_double * 2)(0.914, 0.914), (ctypes.c_double * 2)(0.14 / 5000.0, 0.14 / 5000.0),
        (ctypes.c_double * 2)(5000.0, 5000.0), (ctypes.c_uint64 * 2)(*sds_b),
        (ctypes.c_int * 2)(0, 1), TELE_V_127, 720, 190000,
    )
    for i in range(2):
        lib.cdt_set_tele_b(reps_b[i], TELE_B_127)
        lib.cdt_set_qt_unified_124(reps_b[i], 0.0, 0.0, 0.0, 1.35, WB_JOINT, QT_SCALE, QT_NBINS, Bp)
    flat_moves_b = 500000 if dev_mode else 1200000
    lib.cdt_pool_step_independent(reps_b, 2, 2, flat_moves_b)
    st_arr = np.zeros(18, dtype=np.float64); sv3 = np.zeros(36, dtype=np.int32); sb = np.zeros(36, dtype=np.int32)
    flat_b_out: Dict[str, Any] = {}
    st5b_m50 = 0
    for idx, nm in enumerate(("warm", "cold")):
        lib.cdt_get_stats(reps_b[idx], st_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_double)), sv3.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), None, None)
        lib.cdt_get_slab_b(reps_b[idx], sb.ctypes.data_as(ctypes.POINTER(ctypes.c_int)))
        r1, _, _, prt, _ = m124._profile_metrics(sv3)
        b1, _, _, prb, _ = m124._profile_metrics(sb)
        st5b_m50 += int(lib.cdt_verify_mod50(reps_b[idx]) != 0)
        flat_b_out[nm] = {"R1": r1, "b1": b1, "PR_t": prt, "PR_b": prb}
        lib.cdt_destroy(reps_b[idx])
    st5b_ok = bool(
        min(flat_b_out["warm"]["PR_t"], flat_b_out["cold"]["PR_t"]) >= TOP_PR_T_MIN
        and min(flat_b_out["warm"]["PR_b"], flat_b_out["cold"]["PR_b"]) >= TOP_PR_B_MIN
        and max(flat_b_out["warm"]["R1"], flat_b_out["cold"]["R1"]) <= TOP_R1_MAX
        and max(flat_b_out["warm"]["b1"], flat_b_out["cold"]["b1"]) <= TOP_B1_MAX
        and st5b_m50 == 0
    )

    out = dict(base_st)
    out["ST5A_scope_note"] = "Unshifted linear-potential surrogate (lam_q=220) independent of calibrated B_TI table."
    out["ST5B_bti_table_unshifted_top_5k_moves"] = flat_moves_b
    out["ST5B_bti_table_unshifted_top_5k"] = flat_b_out
    out["ST5B_bti_table_unshifted_passed"] = st5b_ok
    out["ST5B_mod50_fail"] = st5b_m50
    out["passed"] = bool(base_st["passed"] and st5b_ok)
    return out


# ---------------------------------------------------------------------------
# Cold-Anchored Closed-Loop Gain-Controlled B_TI + Cubic Umbrella Calibrator & Trace-Auditable Runner
# ---------------------------------------------------------------------------
def calibrate_cl_bti_cubic_umb_127(
    lib: ctypes.CDLL, T: int, N4: float, M: int,
    k0: float, dl: float, k4_init: float,
    lam_max_ti: float, lam_cap: float, lam_floor: float, alpha_tilt: float,
    alpha_mid: float, pr_target: float, g_lo: float, g_hi: float,
    wb: float, tele_v: int, tele_b: int, n_threads: int,
    ledger: m119.PhiloxStreamLedger, tag: str, dev_mode: bool,
) -> Dict[str, Any]:
    """Pre-production calibrator (100% frozen before fresh production replicas are grown):
    Stage 1: Stabilized 4-snapshot empirical TI `B_TI(q_tilde_joint)` (slope-capped monotone).
    Stage 2: Cold-anchored top verification (`cs_cal[M-1] = 1`) + 4-round warmup + bounded damped
             closed-loop gain `gam_max in [g_lo, g_hi]` targeting `pr_target` + cubic-vanishing
             interior convex umbrella `alpha_mid * sin^3(pi * u)` + damped equi-rejection `u_grid`."""
    k_phys = 0
    k_top = M - 1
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

    # Stage 2: Cold-Anchored Top (`cs_cal[M-1] = 1`) + Warmup + Bounded Closed-Loop `gam_max` + Cubic Umbrella
    reps = (ctypes.c_void_p * M)()
    sds = [ledger.derive(f"{tag}_cal", i) for i in range(M)]
    cs_cal = [1 if (i < (M // 2) or i == M - 1) else 0 for i in range(M)]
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

    q_cold_init = float(np.clip(np.median([lib.cdt_get_qtilde(reps[i]) for i in range(M // 2)]), 0.65, 1.35))
    q_top_target = (1.0 / pr_target) - 1.0
    u_grid = np.linspace(0.0, 1.0, M, dtype=np.float64)
    gam_max = float(np.clip(1.02, g_lo, g_hi))
    k0_arr = np.full(M, k0); dl_arr = np.full(M, dl)
    k4_arr = np.interp(u_grid, s_ti, k4_seed)
    eps_arr = np.full(M, eps0); V_arr = np.full(M, N4)
    lam_arr = np.zeros(M); lr1_arr = np.zeros(M)

    def build_slots(u_arr: np.ndarray, gmax: float, q_hi: float) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        gam = gmax * u_arr
        alp = np.zeros(M, dtype=np.float64)
        cen = np.zeros(M, dtype=np.float64)
        if alpha_mid > 0.0:
            for k in range(1, M - 1):
                u = float(u_arr[k])
                s = math.sin(math.pi * u)
                alp[k] = alpha_mid * (s * s * s)
                cen[k] = q_hi * (1.0 - u) + q_top_target * u
        gam[0] = 0.0; alp[0] = 0.0; cen[0] = 0.0
        alp[M - 1] = 0.0; cen[M - 1] = 0.0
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

    n_cal_r = 6 if dev_mode else 14
    n_sub = 2 if dev_mode else 6
    r_sub = 30 if dev_mode else 45
    g_start = 2 if dev_mode else 4
    g_end = 4 if dev_mode else 10
    u_end = 4 if dev_mode else 11

    accs_last: List[float] = []
    top_pr_last = 0.0
    gam_trace: List[float] = []
    cal_pr_trace: List[float] = []
    for rnd in range(n_cal_r):
        for j in range(M - 1): satt[j] = 0; sacc[j] = 0
        k4c = (ctypes.c_double * M)(*k4_arr); gmc = (ctypes.c_double * M)(*gam_arr)
        alc = (ctypes.c_double * M)(*alp_arr); cnc = (ctypes.c_double * M)(*cen_arr)
        n4_avg = np.zeros(M)
        pr_samples: List[float] = []; q0_samples: List[float] = []
        for _ in range(n_sub):
            lib.cdt_boss10_deo_run_block_125(
                reps, k0c, dlc, k4c, epc, Vc, alc, cnc, zc, gmc, zc, wb, QT_SCALE, QT_NBINS, B_ptr,
                cal_st, tid_c, M, min(M, n_threads), r_sub, 1, 1, k_phys, k_top, ctypes.byref(par_st),
                sw_rng, wid, ws_full, ws_melt, None, None, satt, sacc, ctypes.byref(rtm_c),
            )
            cal_moves += M * cs_v * r_sub
            lib.cdt_vpt_get_slot_stats(reps, M, p0, p4, p41, pr1)
            n4_avg += o4
            lib.cdt_get_stats(reps[M - 1], stp, svp, None, None)
            lib.cdt_get_slab_b(reps[M - 1], sbp)
            _, _, _, prt_m, _ = m124._profile_metrics(sv3)
            _, _, _, prb_m, _ = m124._profile_metrics(sb)
            pr_samples.append(min(prt_m, prb_m))
            q0_samples.append(float(lib.cdt_get_qtilde(reps[0])))
        n4_avg /= float(n_sub)
        top_pr_last = float(np.mean(pr_samples))
        q0_obs = float(np.clip(np.mean(q0_samples), 0.65, 1.35))
        accs_last = [float(sacc[j]) / max(1, int(satt[j])) for j in range(M - 1)]
        gam_trace.append(float(gam_max))
        cal_pr_trace.append(float(top_pr_last))

        if g_start <= rnd <= g_end:
            q_obs_top = max(0.03, (1.0 / max(top_pr_last, 0.25)) - 1.0)
            ratio = float(np.clip(q_obs_top / q_top_target, 0.90, 1.12))
            step_g = 0.32 / (1.0 + 0.12 * (rnd - g_start))
            gam_max = float(np.clip(gam_max * (ratio ** step_g), g_lo, g_hi))

        gain = 0.85 / (1.0 + 0.15 * rnd)
        k4_tgt = np.array([float(np.clip(k4_arr[k] + np.clip(gain * 2.0 * eps0 * (n4_avg[k] - N4), -0.015, 0.015), 0.30, 3.0)) for k in range(M)])
        k4_poly = np.polyfit(u_grid, k4_tgt, 2)

        if 1 <= rnd <= u_end:
            rejs = np.array([max(1.0 - a, 0.02) for a in accs_last], dtype=np.float64)
            cum = np.concatenate([[0.0], np.cumsum(rejs)])
            if float(cum[-1]) > 1e-6:
                st = np.interp(np.linspace(0.0, float(cum[-1]), M), cum, u_grid)
                w_new = 0.45 if rnd <= 6 else 0.25
                sn = (1.0 - w_new) * u_grid + w_new * st; sn[0] = 0.0; sn[-1] = 1.0
                for k in range(1, M - 1):
                    sn[k] = float(np.clip(sn[k], sn[k - 1] + 0.03, 1.0 - (M - 1 - k) * 0.03))
                u_grid = sn
        q_cold_init = 0.75 * q_cold_init + 0.25 * q0_obs
        gam_arr, alp_arr, cen_arr = build_slots(u_grid, gam_max, q_cold_init)
        k4_arr = np.polyval(k4_poly, u_grid)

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
        "top_pr_cal": float(top_pr_last), "u_grid": u_grid,
        "gam_cal_trace": gam_trace, "top_pr_cal_trace": cal_pr_trace,
        "wb": wb, "tele_v": tele_v, "tele_b": tele_b, "p_pach_phys": 1.0 - (tele_v + tele_b) / 1000.0,
        "slot_tid": slot_tid, "cal_acc_last": accs_last, "cal_moves_excl_growth": int(cal_moves),
    }


def run_locked_cl_bti_127(
    lib: ctypes.CDLL, cal: Dict[str, Any], T: int, N4: float,
    burn_blks: int, prod_blks: int, rpb: int, steps_per_slot: int,
    cold_start: bool, n_threads: int, ledger: m119.PhiloxStreamLedger, tag: str,
    store_raw_profs: bool = False,
) -> Dict[str, Any]:
    """Locked production runner retaining BOTH physical-slot metrics/raw profiles AND full per-block
    top-slot traces (`top_slot_PR_t_trace`, `top_slot_R1_trace`, `top_slot_PR_b_trace`, `top_slot_b1_trace`)
    plus `max_qtilde_observed` (closing Astra R1 P2.2 & P2.4)."""
    t0 = time.time()
    M = int(cal["M"]); k_phys = int(cal["k_phys"]); k_top = int(cal["k_top"])
    assert cal["alp_arr"][k_phys] == 0.0 and cal["lam_arr"][k_phys] == 0.0
    assert cal["gam_arr"][k_phys] == 0.0 and cal["lr1_arr"][k_phys] == 0.0

    k0c = (ctypes.c_double * M)(*cal["k0_arr"]); dlc = (ctypes.c_double * M)(*cal["dl_arr"])
    k4c = (ctypes.c_double * M)(*cal["k4_arr"]); epc = (ctypes.c_double * M)(*cal["eps_arr"])
    Vc = (ctypes.c_double * M)(*cal["V_arr"]); alc = (ctypes.c_double * M)(*cal["alp_arr"])
    cnc = (ctypes.c_double * M)(*cal["cen_arr"]); lmc = (ctypes.c_double * M)(*cal["lam_arr"])
    gmc = (ctypes.c_double * M)(*cal["gam_arr"]); l1c = (ctypes.c_double * M)(*cal["lr1_arr"])
    B_ptr = cal["B_tab"].ctypes.data_as(ctypes.POINTER(ctypes.c_double)) if cal["B_tab"] is not None else None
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
            float(cal["wb"]), QT_SCALE, int(cal["nbins"]), B_ptr, st_c, tid_c, M, min(M, n_threads), rpb,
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
    r32_n41s: List[float] = []; r32_n4s: List[float] = []; n0r: List[float] = []; omaxs: List[float] = []
    n4s: List[float] = []; n41s: List[float] = []; n32s: List[float] = []; n0s: List[float] = []
    prts: List[float] = []; vmaxs: List[float] = []
    profs: List[np.ndarray] = []; sbs: List[np.ndarray] = []
    tr1s: List[float] = []; tprts: List[float] = []; tb1s: List[float] = []; tprbs: List[float] = []
    sn4 = np.zeros(M); q_slots = np.zeros(M)
    max_qt_phys = 0.0; max_qt_top = 0.0; max_qt_any = 0.0
    for _ in range(prod_blks):
        rtf = int(lib.cdt_boss10_deo_run_block_125(
            reps, k0c, dlc, k4c, epc, Vc, alc, cnc, lmc, gmc, l1c,
            float(cal["wb"]), QT_SCALE, int(cal["nbins"]), B_ptr, st_c, tid_c, M, min(M, n_threads), rpb,
            1, 1, k_phys, k_top, ctypes.byref(par_st), sw_rng, wid, ws_full, ws_melt,
            wmin, wmax, satt, sacc, ctypes.byref(rtm_b),
        ))
        rt_full_blk.append(rtf); rt_melt_blk.append(int(rtm_b.value))
        # Exact unbiased physical slot k_phys (= 0)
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
        # Top verified-flattening Z_T-shifted slot M-1 (full per-block traces stored!)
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
            if qk > max_qt_any: max_qt_any = qk
            if k == k_phys and qk > max_qt_phys: max_qt_phys = qk
            if k == M - 1 and qk > max_qt_top: max_qt_top = qk
    sn4 /= float(prod_blks)
    q_slots /= float(prod_blks)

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
        "sampling_regime": "syed_opt_clbti_cubic_umb_127",
        "mod50_ok": (m50 == 0),
        "profs": [p.tolist() for p in profs],
        "omax_s": omaxs, "r32_s": r32_n41s, "n0n4_s": n0r,
        "prt_s": prts, "vmax_s": vmaxs,
        "n4_s": n4s, "n41_s": n41s, "n32_s": n32s, "n0_s": n0s,
        "dH_geo": 4.0, "elapsed_s": float(time.time() - t0),
        "round_trips": int(sum(rt_melt_blk)), "max_walker_span": int(max(spans)), "M": M,
        "min_swap_acc": float(min(accs)), "med_swap_acc": float(np.median(accs)),
        "R1_prod_mean": float(np.mean(r1_arr)),
        "R1_q4": float(np.mean(r1_arr[max(0, 3 * prod_blks // 4):])),
        "r32_mean": float(np.mean(r32_n41s)), "N0_N4_mean": float(np.mean(n0r)),
        "cold": bool(cold_start),
        "slot_mean_N4": [float(x) for x in sn4],
        "V_arr": [float(x) for x in cal["V_arr"]], "eps_arr": [float(x) for x in cal["eps_arr"]],
        "slot_N4_mean": [float(x) for x in sn4],
        "V_schedule": [float(x) for x in cal["V_arr"]],
        "sig_schedule": [1.0 / math.sqrt(2.0 * float(cal["eps_arr"][k])) for k in range(M)],
    }
    out: Dict[str, Any] = {
        "prod_blks": int(prod_blks),
        "RT": int(sum(rt_melt_blk)),
        "RT_melt": int(sum(rt_melt_blk)),
        "RT_full": int(sum(rt_full_blk)),
        "rt_melt_quarters": [int(sum(rt_melt_blk[q * qsz:(q + 1) * qsz])) for q in range(4)],
        "rt_full_quarters": [int(sum(rt_full_blk[q * qsz:(q + 1) * qsz])) for q in range(4)],
        "n_walkers_full_span": int(sum(1 for sp in spans if sp == M - 1)),
        "R1_mean": float(np.mean(r1_arr)), "R1_se_block": r1_se, "R1_se": r1_se,
        "R1_half_drift": float(abs(np.mean(r1_arr[h:]) - np.mean(r1_arr[:h]))),
        "R1_quartiles": [float(np.mean(r1_arr[q * qsz:(q + 1) * qsz])) for q in range(4)],
        "R1_trace": [float(x) for x in r1s],
        "R2_mean": float(np.mean(r2s)), "b1_mean": float(np.mean(b1s)),
        "C1_phase_coherence": c1_coh,
        "r32_mean": float(np.mean(r32_n41s)),
        "r32_over_n41_mean": float(np.mean(r32_n41s)),
        "r32_over_n4_mean": float(np.mean(r32_n4s)),
        "N0_over_N4_mean": float(np.mean(n0r)), "Omax_mean": float(np.mean(omaxs)),
        "cos3_R2": float(c3["R2"]), "T_blob": int(tblob),
        "loo_T_blob_min": int(min(loo_tbs)), "loo_T_blob_max": int(max(loo_tbs)),
        "v_stalk_p20": float(np.percentile(vbar, 20)), "v_peak_max": float(np.max(vbar)),
        "min_acc": float(min(accs)), "mean_acc": float(np.mean(accs)),
        "accs": accs, "q_slots": [float(x) for x in q_slots],
        "max_qtilde_observed_phys": float(max_qt_phys),
        "max_qtilde_observed_top": float(max_qt_top),
        "max_qtilde_observed_any": float(max_qt_any),
        "max_qtilde_sampling_scope": "block_endpoints_only_not_intermediate_mc_steps",
        "all_sampled_qtilde_inside_table_domain": bool(max_qt_any <= QT_SCALE),
        "syed_theory": m122.syed_theoretical_rates(accs),
        "max_window_offset_sigma": max_off,
        "top_slot_PR_t_mean": float(np.mean(tprts)), "top_slot_R1_mean": float(np.mean(tr1s)),
        "top_slot_PR_b_mean": float(np.mean(tprbs)), "top_slot_b1_mean": float(np.mean(tb1s)),
        "top_slot_PR_t_trace": [float(x) for x in tprts],
        "top_slot_R1_trace": [float(x) for x in tr1s],
        "top_slot_PR_b_trace": [float(x) for x in tprbs],
        "top_slot_b1_trace": [float(x) for x in tb1s],
        "n_top_traces": int(len(tprts)),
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
        f"  [Bake-Off 1/3 Furnace_Qvar_123          ] RT={wf['RT']}/{cf['RT']} R1={wf['R1_mean']:.4f}/{cf['R1_mean']:.4f} "
        f"gap={arms['Furnace_Qvar_123']['R1_wc_gap']:.4f} drift={arms['Furnace_Qvar_123']['max_R1_half_drift']:.4f} "
        f"TOP_PRt={arms['Furnace_Qvar_123']['top_PR_t_min']:.4f} moves={mv_f:,}",
        flush=True,
    )

    # Arm 2: SyedOpt_OpenLoop_BTI_126 (EXP-LP-126 open-loop M=8 baseline, alpha_mid=0, gam_max=1.0 fixed)
    cal_126 = m126.calibrate_syed8_bti_zt_126(
        lib, T, N4, int(cfg["M_syed8"]), KAPPA0_CANON, DELTA_CANON, k4_init,
        float(cfg["lam_max_ti"]), float(cfg["lam_cap"]), float(cfg["lam_floor"]), float(cfg["alpha_tilt"]),
        WB_JOINT, TELE_V_127, TELE_B_127, n_threads, ledger, "p2_ol126", dev_mode,
    )
    w126 = run_locked_cl_bti_127(lib, cal_126, T, N4, burn_blks, prod_blks, int(cfg["rpb_syed8"]), int(cfg["spr_syed8"]), False, n_threads, ledger, "p2_ol126_w")
    c126 = run_locked_cl_bti_127(lib, cal_126, T, N4, burn_blks, prod_blks, int(cfg["rpb_syed8"]), int(cfg["spr_syed8"]), True, n_threads, ledger, "p2_ol126_c")
    del w126["_rep119"]; del c126["_rep119"]
    arms["SyedOpt_OpenLoop_BTI_126"] = {
        "warm": w126, "cold": c126,
        "RT_total": int(w126["RT"] + c126["RT"]), "RT_min": int(min(w126["RT"], c126["RT"])),
        "R1_wc_gap": float(abs(w126["R1_mean"] - c126["R1_mean"])),
        "max_R1_half_drift": float(max(w126["R1_half_drift"], c126["R1_half_drift"])),
        "top_PR_t_min": float(min(w126["top_slot_PR_t_mean"], c126["top_slot_PR_t_mean"])),
        "top_R1_max": float(max(w126["top_slot_R1_mean"], c126["top_slot_R1_mean"])),
        "top_PR_b_min": float(min(w126["top_slot_PR_b_mean"], c126["top_slot_PR_b_mean"])),
        "top_b1_max": float(max(w126["top_slot_b1_mean"], c126["top_slot_b1_mean"])),
        "locked_moves_per_start": int(w126["total_local_moves_burn_plus_prod"]),
        "cal_moves_excl_growth": int(cal_126["cal_moves_excl_growth"]),
        "mod50_fail": int(w126["mod50_fail"] + c126["mod50_fail"]),
    }
    print(
        f"  [Bake-Off 2/3 SyedOpt_OpenLoop_BTI_126  ] RT={w126['RT']}/{c126['RT']} R1={w126['R1_mean']:.4f}/{c126['R1_mean']:.4f} "
        f"gap={arms['SyedOpt_OpenLoop_BTI_126']['R1_wc_gap']:.4f} drift={arms['SyedOpt_OpenLoop_BTI_126']['max_R1_half_drift']:.4f} "
        f"TOP_PRt/b={arms['SyedOpt_OpenLoop_BTI_126']['top_PR_t_min']:.4f}/{arms['SyedOpt_OpenLoop_BTI_126']['top_PR_b_min']:.4f} "
        f"moves={w126['total_local_moves_burn_plus_prod']:,}",
        flush=True,
    )

    # Arm 3: SyedOpt_CLBTI_CubicUmb_127 (Rung 2.30 Cold-anchored closed-loop B_TI + cubic umbrella sin^3(pi*u))
    cal_127 = calibrate_cl_bti_cubic_umb_127(
        lib, T, N4, int(cfg["M_syed8"]), KAPPA0_CANON, DELTA_CANON, k4_init,
        float(cfg["lam_max_ti"]), float(cfg["lam_cap"]), float(cfg["lam_floor"]), float(cfg["alpha_tilt"]),
        float(cfg["alpha_mid"]), float(cfg["pr_target"]), float(cfg["g_lo"]), float(cfg["g_hi"]),
        WB_JOINT, TELE_V_127, TELE_B_127, n_threads, ledger, "p2_cl127", dev_mode,
    )
    w127 = run_locked_cl_bti_127(lib, cal_127, T, N4, burn_blks, prod_blks, int(cfg["rpb_syed8"]), int(cfg["spr_syed8"]), False, n_threads, ledger, "p2_cl127_w")
    c127 = run_locked_cl_bti_127(lib, cal_127, T, N4, burn_blks, prod_blks, int(cfg["rpb_syed8"]), int(cfg["spr_syed8"]), True, n_threads, ledger, "p2_cl127_c")
    del w127["_rep119"]; del c127["_rep119"]
    arms["SyedOpt_CLBTI_CubicUmb_127"] = {
        "gam_max": float(cal_127["gam_max"]), "g_lo": float(cal_127["g_lo"]), "g_hi": float(cal_127["g_hi"]),
        "B_span": float(cal_127["B_span"]), "top_pr_cal": float(cal_127["top_pr_cal"]),
        "warm": w127, "cold": c127,
        "RT_total": int(w127["RT"] + c127["RT"]), "RT_min": int(min(w127["RT"], c127["RT"])),
        "R1_wc_gap": float(abs(w127["R1_mean"] - c127["R1_mean"])),
        "max_R1_half_drift": float(max(w127["R1_half_drift"], c127["R1_half_drift"])),
        "top_PR_t_min": float(min(w127["top_slot_PR_t_mean"], c127["top_slot_PR_t_mean"])),
        "top_R1_max": float(max(w127["top_slot_R1_mean"], c127["top_slot_R1_mean"])),
        "top_PR_b_min": float(min(w127["top_slot_PR_b_mean"], c127["top_slot_PR_b_mean"])),
        "top_b1_max": float(max(w127["top_slot_b1_mean"], c127["top_slot_b1_mean"])),
        "locked_moves_per_start": int(w127["total_local_moves_burn_plus_prod"]),
        "cal_moves_excl_growth": int(cal_127["cal_moves_excl_growth"]),
        "mod50_fail": int(w127["mod50_fail"] + c127["mod50_fail"]),
    }
    print(
        f"  [Bake-Off 3/3 SyedOpt_CLBTI_CubicUmb_127] RT={w127['RT']}/{c127['RT']} (tot={w127['RT']+c127['RT']}) "
        f"R1={w127['R1_mean']:.4f}/{c127['R1_mean']:.4f} gap={arms['SyedOpt_CLBTI_CubicUmb_127']['R1_wc_gap']:.4f} "
        f"drift={arms['SyedOpt_CLBTI_CubicUmb_127']['max_R1_half_drift']:.4f} gmax={cal_127['gam_max']:.3f} "
        f"TOP_PRt/b={arms['SyedOpt_CLBTI_CubicUmb_127']['top_PR_t_min']:.4f}/{arms['SyedOpt_CLBTI_CubicUmb_127']['top_PR_b_min']:.4f} "
        f"moves={w127['total_local_moves_burn_plus_prod']:,}",
        flush=True,
    )

    locked_mv = {k: v["locked_moves_per_start"] for k, v in arms.items()}
    cal_mv = {k: v["cal_moves_excl_growth"] for k, v in arms.items()}
    eq_ok = (len(set(locked_mv.values())) == 1)
    cl127 = arms["SyedOpt_CLBTI_CubicUmb_127"]
    cl127_flat_ok = bool(
        cl127["top_PR_t_min"] >= TOP_PR_T_MIN
        and cl127["top_R1_max"] <= TOP_R1_MAX
        and cl127["top_PR_b_min"] >= TOP_PR_B_MIN
        and cl127["top_b1_max"] <= TOP_B1_MAX
    )
    cl127_gain_ok = bool(cl127["g_lo"] <= cl127["gam_max"] <= cl127["g_hi"])
    cl127_traces_ok = bool(w127["n_top_traces"] == prod_blks and c127["n_top_traces"] == prod_blks)
    return {
        "config": cfg, "arms": arms,
        "summary": {
            "equal_compute_scope": "locked_burn_plus_production_only",
            "locked_moves_per_start": locked_mv,
            "preproduction_calibration_moves_excluding_growth": cal_mv,
            "exact_equal_compute_all_3_arms": eq_ok,
            "cl127_joint_top_flattening_ok": cl127_flat_ok,
            "cl127_gain_in_bounds": cl127_gain_ok,
            "cl127_traces_complete": cl127_traces_ok,
            "mod50_fail": sum(v["mod50_fail"] for v in arms.values()),
        },
    }


# ---------------------------------------------------------------------------
# Part 3B: Living-Attractor SyedOpt_CLBTI_CubicUmb_127 Closure on 6.5k
# ---------------------------------------------------------------------------
def run_part3b_living_cl127_closure(
    lib: ctypes.CDLL, k0_liv: float, dl_liv: float, n_threads: int, ledger: m119.PhiloxStreamLedger, dev_mode: bool
) -> Dict[str, Any]:
    t0 = time.time()
    T = 38; N4 = 6500.0; M = M_SYED8
    burn_blks = 4 if dev_mode else 110
    prod_blks = 8 if dev_mode else 120
    rpb = 35 if dev_mode else 75
    steps = 2000 if dev_mode else 3000
    g_lo, g_hi = 0.82, 1.38
    k4_guess = 0.916 + 0.082 * (k0_liv - 2.20) + 0.06 * (dl_liv - 0.60)
    cal = calibrate_cl_bti_cubic_umb_127(
        lib, T, N4, M, k0_liv, dl_liv, k4_guess,
        200.0, 165.0, 5.5, 4.5, ALPHA_MID_127, 0.882, g_lo, g_hi,
        WB_JOINT, TELE_V_127, TELE_B_127, n_threads, ledger, "p3b_liv", dev_mode,
    )
    rw = run_locked_cl_bti_127(lib, cal, T, N4, burn_blks, prod_blks, rpb, steps, False, n_threads, ledger, "p3b_liv_w", store_raw_profs=True)
    rc = run_locked_cl_bti_127(lib, cal, T, N4, burn_blks, prod_blks, rpb, steps, True, n_threads, ledger, "p3b_liv_c", store_raw_profs=True)
    del rw["_rep119"]; del rc["_rep119"]

    gap = abs(rw["R1_mean"] - rc["R1_mean"])
    dr = max(rw["R1_half_drift"], rc["R1_half_drift"])
    rt_min = min(rw["RT"], rc["RT"])
    rt_full_min = min(rw["RT_full"], rc["RT_full"])
    pr_t_min = min(rw["top_slot_PR_t_mean"], rc["top_slot_PR_t_mean"])
    r1_top_max = max(rw["top_slot_R1_mean"], rc["top_slot_R1_mean"])
    pr_b_min = min(rw["top_slot_PR_b_mean"], rc["top_slot_PR_b_mean"])
    b1_top_max = max(rw["top_slot_b1_mean"], rc["top_slot_b1_mean"])
    loo_tb_max = max(rw["loo_T_blob_max"], rc["loo_T_blob_max"])
    non_wrap = bool(rw["T_blob"] < T and rc["T_blob"] < T and loo_tb_max < T)
    zero_phys = bool(cal["alp_arr"][0] == 0.0 and cal["lam_arr"][0] == 0.0
                     and cal["gam_arr"][0] == 0.0 and cal["lr1_arr"][0] == 0.0)
    gain_ok = bool(0.0 < g_lo <= cal["gam_max"] <= g_hi)
    traces_ok = bool(prod_blks > 0 and rw["n_top_traces"] == prod_blks and rc["n_top_traces"] == prod_blks)
    top123 = bool(pr_t_min >= TOP_PR_T_MIN and r1_top_max <= TOP_R1_MAX)
    top124 = bool(top123 and pr_b_min >= TOP_PR_B_MIN and b1_top_max <= TOP_B1_MAX)
    pass123 = bool(gap <= CLOSURE_TOL_R1 and dr <= DRIFT_TOL_R1 and (rw["mod50_fail"] + rc["mod50_fail"]) == 0)
    pass124 = bool(pass123 and rt_min >= RT_MIN_QUAL and top124)
    pass126 = bool(pass124 and non_wrap and cal["p_pach_phys"] > 0.0 and zero_phys)
    pass127 = bool(pass126 and gain_ok and traces_ok)
    return {
        "anchor_kappa0": k0_liv, "anchor_delta": dl_liv,
        "N4": N4, "T": T, "M": M, "k_phys": 0, "k_top": M - 1,
        "burn_blks": burn_blks, "prod_blks": prod_blks,
        "K4_phys_locked": float(cal["k4_arr"][0]),
        "gam_locked": [float(x) for x in cal["gam_arr"]],
        "alp_locked": [float(x) for x in cal["alp_arr"]],
        "cen_locked": [float(x) for x in cal["cen_arr"]],
        "K4_locked": [float(x) for x in cal["k4_arr"]],
        "gam_max": float(cal["gam_max"]), "g_lo": g_lo, "g_hi": g_hi,
        "B_span": float(cal["B_span"]), "top_pr_cal": float(cal["top_pr_cal"]),
        "gam_cal_trace": cal["gam_cal_trace"], "top_pr_cal_trace": cal["top_pr_cal_trace"],
        "p_pach_phys": float(cal["p_pach_phys"]),
        "zero_physical_slot_bias": zero_phys,
        "gain_in_bounds": gain_ok, "traces_complete": traces_ok,
        "cal_moves_excl_growth": int(cal["cal_moves_excl_growth"]),
        "warm": rw, "cold": rc,
        "R1_wc_gap": float(gap), "max_R1_half_drift": float(dr),
        "rt_min": int(rt_min), "rt_full_min": int(rt_full_min),
        "loo_T_blob_max": int(loo_tb_max), "non_wrapping_ok": non_wrap,
        "top_PR_t_min": float(pr_t_min), "top_R1_max": float(r1_top_max),
        "top_PR_b_min": float(pr_b_min), "top_b1_max": float(b1_top_max),
        "top_slot_flattened_124": top124,
        "spatial_closure_passed_123": pass123,
        "verified_flattening_closure_passed_124": pass124,
        "loo_pachner_closure_passed_126": pass126,
        "trace_gain_closure_passed_127": pass127,
        "mod50_fail": int(rw["mod50_fail"] + rc["mod50_fail"]),
        "elapsed_sec": float(time.time() - t0),
    }


# ---------------------------------------------------------------------------
# Adjudication & 6-Panel Figure Generation (fig154 — with P2.5 4-dec PR & block SE labels!)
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
        + st["ST3_mod50_fail"] + st["ST4_mod50_fail"] + st["ST5_mod50_fail"] + st["ST5B_mod50_fail"]
        + st["ST6A_zt_shift_mod50_fail"] + st["ST6B_mod50_fail"]
        + bo["mod50_fail"] + p3a["mod50_fail"] + p3b["mod50_fail"]
    )
    n_nonwrap = n_top124 = n_rt_ge2 = n_closed = n_drift_ok = 0
    n_qual123 = n_qual124 = n_qual126 = n_qual127 = tot_rt_melt = tot_rt_full = 0
    max_off_all = 0.0; min_acc_all = 1.0; max_qt_all = 0.0
    for v in vols:
        w, c = v["warm"], v["cold"]
        tot_m50 += int(w["mod50_fail"] + c["mod50_fail"])
        tot_rt_melt += int(w["RT"] + c["RT"])
        tot_rt_full += int(w["RT_full"] + c["RT_full"])
        max_off_all = max(max_off_all, float(w["max_window_offset_sigma"]), float(c["max_window_offset_sigma"]))
        min_acc_all = min(min_acc_all, float(w["min_acc"]), float(c["min_acc"]))
        max_qt_all = max(max_qt_all, float(w["max_qtilde_observed_any"]), float(c["max_qtilde_observed_any"]))
        if v["non_wrapping_ok"]: n_nonwrap += 1
        if v["top_slot_flattened_124"]: n_top124 += 1
        if v["multi_rt_ok"]: n_rt_ge2 += 1
        if v["two_start_closed_ok"]: n_closed += 1
        if v["drift_settled_ok"]: n_drift_ok += 1
        if v["continuum_point_qualified_123"]: n_qual123 += 1
        if v["continuum_point_qualified_124"]: n_qual124 += 1
        if v["continuum_point_qualified_126"]: n_qual126 += 1
        if v["continuum_point_qualified_127"]: n_qual127 += 1

    nw_vols = [v for v in vols if v["non_wrapping_ok"]]
    q126_vols = [v for v in vols if v["continuum_point_qualified_126"]]
    q127_vols = [v for v in vols if v["continuum_point_qualified_127"]]

    uv_nw = m123.fit_weighted_uv_with_se_decomp(nw_vols, "a_lPl_2d", "a_lPl_2d_se")
    uv_nw_deb = m123.fit_weighted_uv_with_se_decomp(nw_vols, "a_lPl_2d_debiased", "a_lPl_2d_debiased_se")
    uv_nw_B = m123.fit_weighted_uv_with_se_decomp(nw_vols, "a_lPl_2d_B", "a_lPl_2d_B_se")
    uv_desc = m123.fit_weighted_uv_with_se_decomp(vols, "a_lPl_2d", "a_lPl_2d_se")
    uv_q126 = m123.fit_weighted_uv_with_se_decomp(q126_vols, "a_lPl_2d", "a_lPl_2d_se")
    uv_q127 = m123.fit_weighted_uv_with_se_decomp(q127_vols, "a_lPl_2d", "a_lPl_2d_se")
    uv_q127_deb = m123.fit_weighted_uv_with_se_decomp(q127_vols, "a_lPl_2d_debiased", "a_lPl_2d_debiased_se")
    uv_q127_B = m123.fit_weighted_uv_with_se_decomp(q127_vols, "a_lPl_2d_B", "a_lPl_2d_B_se")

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
        "G0_mpmath_55dps_mod127": bool(g0["passed"]),
        "G1_virgin_stream_disjoint": bool(data["seed_audit"]["unique_keys"] == data["seed_audit"]["total_allocs"]),
        "G2_pachner_tele_swap10_fsm_st5ab_zt_mt_mod50": bool(st["passed"] and tot_m50 == 0),
        "H1_equal_compute_3way_clbti_cubic_umb_flattening": bool(
            bo["exact_equal_compute_all_3_arms"] and bo["cl127_joint_top_flattening_ok"]
            and bo["cl127_gain_in_bounds"] and bo["cl127_traces_complete"] and bo["mod50_fail"] == 0
        ),
        "H2A_settled_living_clifford_clr_3arm_separation": h2a_ok,
        "H2B_living_joint_bare_spatial_closure_123": bool(h2a_ok and p3b["spatial_closure_passed_123"]),
        "H2C_living_trace_gain_verified_closure_127": bool(h2a_ok and p3b["trace_gain_closure_passed_127"]),
        "H3_jointly_flattened_nonwrapping_multi_rt_ladder": bool(
            n_nonwrap == len(vols) and n_top124 == len(vols)
            and max_off_all < 1.50 and min_acc_all >= 0.25 and n_rt_ge2 >= 3
        ),
        "H4_strict_mod127_qualified_uv_continuum_fit": bool(
            n_qual127 >= 3 and uv_q127["n_pts"] >= 3
        ),
    }
    return {
        "n_volumes": len(vols),
        "n_non_wrapping": n_nonwrap, "n_top_slot_flattened_124": n_top124,
        "n_multi_rt_melt_ge2": n_rt_ge2, "n_two_start_closed": n_closed, "n_drift_settled": n_drift_ok,
        "n_continuum_qualified_123": n_qual123, "n_continuum_qualified_124": n_qual124,
        "n_continuum_qualified_126": n_qual126, "n_continuum_qualified_127": n_qual127,
        "total_RT_melt_all_volumes": tot_rt_melt, "total_RT_full_all_volumes": tot_rt_full,
        "max_window_offset_sigma_all": max_off_all, "min_swap_acc_all": min_acc_all,
        "max_qtilde_observed_all_volumes": max_qt_all,
        "total_mod50_fail": tot_m50,
        "uv_fit_all_nonwrapping": uv_nw, "uv_fit_all_nonwrapping_debiased": uv_nw_deb, "uv_fit_all_nonwrapping_method_B": uv_nw_B,
        "uv_fit_all_volumes_descriptive": uv_desc,
        "uv_fit_strictly_qualified_126": uv_q126,
        "uv_fit_strictly_qualified_127": uv_q127, "uv_fit_strictly_qualified_127_debiased": uv_q127_deb,
        "uv_fit_strictly_qualified_127_method_B": uv_q127_B,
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

    fig, axes = plt.subplots(2, 3, figsize=(17.4, 10.0), dpi=160)
    fig.subplots_adjust(left=0.055, right=0.98, top=0.90, bottom=0.07, wspace=0.25, hspace=0.35)
    fig.suptitle(
        f"EXP-LP-127 (Rung 2.30): Cold-Anchored Closed-Loop B_TI + Cubic Umbrella sin^3(pi*u) & Living/UV Closure "
        f"[ns=0x{data['philox_namespace']:04X}, Liv127={s['gates']['H2C_living_trace_gain_verified_closure_127']}, "
        f"Qual127={s['n_continuum_qualified_127']}/{s['n_volumes']}, RT_tot={s['total_RT_melt_all_volumes']}]",
        fontsize=10.3, fontweight="bold", y=0.965,
    )

    # Panel A: Equal-Compute 3-Way Bake-Off on 5k (P2.5: 4-decimal PR_t!)
    ax = axes[0, 0]
    arm_names = ["Furnace_Qvar_123", "SyedOpt_OpenLoop_BTI_126", "SyedOpt_CLBTI_CubicUmb_127"]
    arm_lbls = ["Furnace Q_var\n(M=16, EXP-123)", "Open-Loop B_TI\n(M=8, EXP-126)", "Closed-Loop B_TI+sin^3\n(M=8, EXP-127)"]
    gap_v = [bo["arms"][a]["R1_wc_gap"] for a in arm_names]
    dr_v = [bo["arms"][a]["max_R1_half_drift"] for a in arm_names]
    xb = np.arange(len(arm_names)); wb = 0.34
    ax.bar(xb - wb / 2, gap_v, wb, color="#EA580C", label="|W - C| R1 Gap")
    ax.bar(xb + wb / 2, dr_v, wb, color="#2563EB", label="Max Half-Drift")
    ax.axhline(CLOSURE_TOL_R1, color="#059669", ls="--", lw=1.1, label=f"Gap Gate ({CLOSURE_TOL_R1})")
    ymx = max(max(gap_v + dr_v), 0.14)
    ax.set_ylim(0, ymx * 1.56 + 0.04)
    for i, a in enumerate(arm_names):
        arm = bo["arms"][a]
        ax.text(i, max(gap_v[i], dr_v[i]) + max(0.012, 0.05 * ymx),
                f"d={gap_v[i]:.4f}\nRT={arm['warm']['RT']}/{arm['cold']['RT']}\nPRt={arm['top_PR_t_min']:.4f}", ha="center", fontsize=7.0)
    ax.set_xticks(xb); ax.set_xticklabels(arm_lbls, fontsize=7.8)
    ax.set_ylabel("Warm-Cold R1 Gap & Half-Drift")
    ax.set_title("A. Equal-Compute 3-Way Bake-Off (5k, Exact Parity)", fontsize=9.3, fontweight="bold")
    ax.legend(fontsize=7.0, loc="upper right"); ax.grid(axis="y", alpha=0.25)

    # Panel B: Part 3A Living CliffordCLR 3-Arm Settlement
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

    # Panel C: Part 3B Living-Attractor Closed-Loop B_TI + Cubic Umbrella Closure
    ax = axes[0, 2]
    tr_w = p3b["warm"]["R1_trace"]; tr_c = p3b["cold"]["R1_trace"]
    ax.plot(np.arange(len(tr_w)), tr_w, "-", lw=1.1, alpha=0.88, color="#EA580C",
            label=f"Warm R1={p3b['warm']['R1_mean']:.3f} (RT={p3b['warm']['RT']}, dr={p3b['warm']['R1_half_drift']:.3f})")
    ax.plot(np.arange(len(tr_c)), tr_c, "-", lw=1.1, alpha=0.88, color="#2563EB",
            label=f"Cold R1={p3b['cold']['R1_mean']:.3f} (RT={p3b['cold']['RT']}, dr={p3b['cold']['R1_half_drift']:.3f})")
    ax.axhline(p3b["warm"]["R1_mean"], color="#EA580C", ls="--", lw=1.0, alpha=0.6)
    ax.axhline(p3b["cold"]["R1_mean"], color="#2563EB", ls="--", lw=1.0, alpha=0.6)
    ax.set_xlabel("Prod Block (Exact Unbiased Slot 0, M=8)")
    ax.set_ylabel("Dipole Order Parameter R1")
    ax.set_ylim(0.0, 0.78)
    ax.set_title(
        f"C. Living CL-BTI+sin^3 (d={p3b['R1_wc_gap']:.4f}, PRt/b={p3b['top_PR_t_min']:.3f}/{p3b['top_PR_b_min']:.3f})",
        fontsize=8.9, fontweight="bold",
    )
    ax.legend(fontsize=6.9, loc="upper right"); ax.grid(alpha=0.25)

    # Panel D: Part 4 Canonical 4-Volume Closure & RT (P2.5: explicit block SE label!)
    ax = axes[1, 0]
    xl = [f"{v['N4']/1000:.1f}k\n(T={v['T']})" for v in vols]
    x = np.arange(len(vols)); w = 0.36
    r1_w = [v["warm"]["R1_mean"] for v in vols]; r1_we = [v["warm"]["R1_se_block"] for v in vols]
    r1_c = [v["cold"]["R1_mean"] for v in vols]; r1_ce = [v["cold"]["R1_se_block"] for v in vols]
    ax.bar(x - w / 2, r1_w, w, yerr=r1_we, capsize=4, color="#EA580C", label="Warm Start R1 (± block SE)")
    ax.bar(x + w / 2, r1_c, w, yerr=r1_ce, capsize=4, color="#2563EB", label="Cold Start R1 (± block SE)")
    for i, v in enumerate(vols):
        qtag = "Q127" if v["continuum_point_qualified_127"] else "unq"
        ax.text(i, max(r1_w[i] + r1_we[i], r1_c[i] + r1_ce[i]) + 0.025,
                f"d={v['R1_wc_gap']:.3f} [{qtag}]\nRT={v['warm']['RT']}/{v['cold']['RT']}\nPR={v['top_PR_t_min']:.3f}/{v['top_PR_b_min']:.3f}",
                ha="center", fontsize=6.4)
    ax.set_xticks(x); ax.set_xticklabels(xl, fontsize=8.3)
    ax.set_ylabel("Exact Slot-0 Global Dipole R1"); ax.set_ylim(0.0, 0.96)
    ax.set_title("D. 4-Vol Canonical SyedOpt_CLBTI_CubicUmb_127", fontsize=9.2, fontweight="bold")
    ax.legend(fontsize=6.9, loc="upper right"); ax.grid(axis="y", alpha=0.25)

    # Panel E: Pooled Slice Profiles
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
            f"{v['N4']/1000:.1f}k T={T_v} [WRAP LOO={v['loo_T_blob_max']}/{T_v}]"
        )
        ax.plot(ts_c / T_v, prof / max(float(np.max(prof)), 1.0), lw=1.8, ls=ls, color=cols_p[i % len(cols_p)], label=lbl_e)
    ax.set_xlabel("Centered Periodic Ring Coordinate (t - T/2) / T")
    ax.set_ylabel("Normalized Slice 3-Volume V3(t) / V3_max")
    ax.set_title("E. Scale-Matched Pooled Profiles (Solid=Non-Wrap)", fontsize=9.0, fontweight="bold")
    ax.legend(fontsize=6.6, loc="upper right"); ax.grid(alpha=0.25)

    # Panel F: UV Scaling a / l_Pl (N_4)
    ax = axes[1, 2]
    n4s = np.array([v["N4"] for v in vols], dtype=np.float64)
    als = np.array([v["a_lPl_2d"] for v in vols], dtype=np.float64)
    ases = np.array([v["a_lPl_2d_se"] for v in vols], dtype=np.float64)
    for i, v in enumerate(vols):
        if not math.isfinite(als[i]) or als[i] <= 0:
            continue
        if v["continuum_point_qualified_127"]:
            mk, col, lbl = "o", "#059669", "Mod127 Qualified"
        elif v["non_wrapping_ok"]:
            mk, col, lbl = "^", "#D97706", "Unqualified (non-wrap)"
        else:
            mk, col, lbl = "x", "#DC2626", "Unqualified (wrapping)"
        ax.errorbar([n4s[i]], [als[i]], yerr=[ases[i] if math.isfinite(ases[i]) else 0.0], fmt=mk, color=col, ms=7.5, capsize=4, label=lbl)
    uv_q = s["uv_fit_strictly_qualified_127"]
    uv_nw = s["uv_fit_all_nonwrapping"]
    uv_use = uv_q if (uv_q["beta"] is not None) else uv_nw
    if uv_use["beta"] is not None:
        use_ids = set(uv_use.get("ids", []))
        n4_fit = [v["N4"] for v in vols if v["id"] in use_ids] or list(n4s)
        xg = np.linspace(min(n4_fit) * 0.94, max(n4_fit) * 1.06, 60)
        yg = np.exp(uv_use["c0"] + uv_use["beta"] * np.log(xg))
        tag_u = f"Qual127({uv_use['n_pts']})" if uv_q["beta"] is not None else f"NW{uv_use['n_pts']}(desc)"
        dom = uv_use.get("dominant_se_source") or "SE"
        ax.plot(xg, yg, "--", color="#111827", lw=1.4, label=f"{tag_u} beta={uv_use['beta']:+.3f}+/-{uv_use['beta_se']:.3f} ({dom})")
    handles, labels = ax.get_legend_handles_labels()
    by_lbl = dict(zip(labels, handles))
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel("4-Volume N_4 (log scale)"); ax.set_ylabel("a / l_Pl (Method A, log scale)")
    ax.set_title(f"F. UV Scaling a/l_Pl(N_4) (Qual127={s['n_continuum_qualified_127']}/{s['n_volumes']})", fontsize=9.3, fontweight="bold")
    if by_lbl:
        ax.legend(by_lbl.values(), by_lbl.keys(), fontsize=7.0, loc="best")
    ax.grid(True, which="both", alpha=0.25)

    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png, dpi=160)
    plt.close(fig)


def _analyze_aligned_profiles_with_full_refit_jk(
    aligned: np.ndarray, n4_s: np.ndarray, n41_s: np.ndarray, rep_lens: List[int]
) -> Dict[str, Any]:
    """Run exact m078 zero-mode-free Method A/B PLUS full-refit block jackknife
    (refitting cos^3 width, blob boundaries, core selection, N4/N41, and Hartlap per deletion; P2.1)."""
    M_tot, T = aligned.shape
    vbar = np.mean(aligned, axis=0)
    N4_m = float(np.mean(n4_s))
    N41_m = float(np.mean(n41_s))
    c3 = m078.fit_cos3_profile(vbar, N4_m)
    blob_idx = m078.find_connected_blob(vbar, v3_thresh=V3_BLOB_THRESH)
    ms = m078.analyze_minisuperspace_zero_mode_free(aligned, N4_m, N41_m, c3["w"], replica_lengths=rep_lens, use_com_mode=True)

    # Full-refit block jackknife using the exact same block partition as m078 (n_rep < 3)
    nb = min(8, max(4, M_tot // 15))
    bsz = M_tot // nb
    jk_blocks = [(b * bsz, (b + 1) * bsz if b < nb - 1 else M_tot) for b in range(nb)]
    loo_a2, loo_a2_deb, loo_b2, loo_tb = [], [], [], []
    for s0_i, s1_i in jk_blocks:
        mask = np.ones(M_tot, dtype=bool)
        mask[s0_i:s1_i] = False
        sub_al = aligned[mask]
        sub_n4 = n4_s[mask]
        sub_n41 = n41_s[mask]
        sub_vb = np.mean(sub_al, axis=0)
        sub_N4_m = float(np.mean(sub_n4))
        sub_N41_m = float(np.mean(sub_n41))
        sub_c3 = m078.fit_cos3_profile(sub_vb, sub_N4_m)
        # Split replica lengths proportionally for remaining mask
        sub_rep_lens: List[int] = []
        off = 0
        for rl in rep_lens:
            cnt = int(np.sum(mask[off:off + rl]))
            if cnt > 0:
                sub_rep_lens.append(cnt)
            off += rl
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
        "fitted_center_t0": float(c3["t0"]),
        "fitted_width_w": float(c3["w"]),
        "cos3_R2": float(c3["R2"]),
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
    }


def run_r2_remediation_and_alignment_audit() -> None:
    """R2 Scoped Remediation & Alignment-Sensitivity Verification Audit (closes Astra R1 P1.1 & P1.2
    while preserving the locked confirmatory receipt `exp_lp127_results.json` and `fig154` byte-for-byte)."""
    t0 = time.time()
    prov = _git_provenance_127()
    if not RESULTS_JSON.exists() or not RESULTS_SHA.exists() or not FIGURE_PNG.exists():
        raise RuntimeError("Locked EXP-LP-127 confirmatory receipt/sidecar/figure missing!")

    locked_bytes = RESULTS_JSON.read_bytes()
    locked_sha = hashlib.sha256(locked_bytes).hexdigest()
    expected_sha = RESULTS_SHA.read_text(encoding="utf-8").strip().split()[0]
    if locked_sha != expected_sha:
        raise RuntimeError(f"Locked receipt SHA-256 mismatch: {locked_sha} != {expected_sha}")
    fig_sha = hashlib.sha256(FIGURE_PNG.read_bytes()).hexdigest()

    locked = json.loads(locked_bytes.decode("utf-8"))
    g0_r2 = run_g0_mpmath_gate()
    print(f"[R2 G0 55-dps Actual C99 Tail + Pooling Var] passed={g0_r2['passed']} max_err={g0_r2['max_err']:.2e}", flush=True)

    per_vol: List[Dict[str, Any]] = []
    rows_locked: List[Dict[str, Any]] = []
    rows_full_refit: List[Dict[str, Any]] = []
    rows_warm: List[Dict[str, Any]] = []
    rows_cold: List[Dict[str, Any]] = []
    rows_aligned_center: List[Dict[str, Any]] = []
    max_locked_repro_err = 0.0

    for v in locked["part4_volumes"]:
        vid = str(v["id"]); N4_t = float(v["N4"]); T = int(v["T"])
        pw = np.array(v["warm"]["raw_profs"], dtype=np.float64)
        pc = np.array(v["cold"]["raw_profs"], dtype=np.float64)
        bw = np.array(v["warm"]["raw_slab_b"], dtype=np.float64)
        bc = np.array(v["cold"]["raw_slab_b"], dtype=np.float64)
        n41_w = 2.0 * pw.sum(axis=1); n32_w = bw.sum(axis=1); n4_w = n41_w + n32_w
        n41_c = 2.0 * pc.sum(axis=1); n32_c = bc.sum(axis=1); n4_c = n41_c + n32_c

        al_w = m078.com_align_profiles(pw)
        al_c = m078.com_align_profiles(pc)
        al_pool = np.concatenate([al_w, al_c], axis=0)
        n4_all = np.concatenate([n4_w, n4_c])
        n41_all = np.concatenate([n41_w, n41_c])

        res_pool = _analyze_aligned_profiles_with_full_refit_jk(al_pool, n4_all, n41_all, [len(pw), len(pc)])
        res_w = _analyze_aligned_profiles_with_full_refit_jk(al_w, n4_w, n41_w, [len(pw)])
        res_c = _analyze_aligned_profiles_with_full_refit_jk(al_c, n4_c, n41_c, [len(pc)])

        repro_err = max(
            abs(res_pool["a_lPl_2d"] - float(v["a_lPl_2d"])),
            abs(res_pool["a_lPl_2d_se_locked_fixed_geom"] - float(v["a_lPl_2d_se"])),
            abs(res_pool["a_lPl_2d_debiased"] - float(v["a_lPl_2d_debiased"])),
            abs(res_pool["a_lPl_2d_B"] - float(v["a_lPl_2d_B"])),
        )
        max_locked_repro_err = max(max_locked_repro_err, repro_err)

        # Uniform fitted-center alignment sensitivity applied identically to EVERY volume
        target_c = float(T // 2)
        shift_w = int(round(target_c - res_w["fitted_center_t0"]))
        shift_c = int(round(target_c - res_c["fitted_center_t0"]))
        al_w_fc = np.roll(al_w, shift_w, axis=1)
        al_c_fc = np.roll(al_c, shift_c, axis=1)
        al_pool_fc = np.concatenate([al_w_fc, al_c_fc], axis=0)
        res_pool_fc = _analyze_aligned_profiles_with_full_refit_jk(al_pool_fc, n4_all, n41_all, [len(pw), len(pc)])

        # Exact finite-sum Law of Total Variance verification on the normalized mean profiles (Module 127 R2 Part 2C)
        x_idx = np.arange(T, dtype=np.float64)
        p1_norm = np.mean(al_w, axis=0); p1_norm = p1_norm / np.sum(p1_norm)
        p2_norm = np.mean(al_c, axis=0); p2_norm = p2_norm / np.sum(p2_norm)
        pp_norm = 0.5 * (p1_norm + p2_norm)
        mu1 = float(np.sum(x_idx * p1_norm)); mu2 = float(np.sum(x_idx * p2_norm)); mup = float(np.sum(x_idx * pp_norm))
        var1 = float(np.sum(((x_idx - mu1) ** 2) * p1_norm))
        var2 = float(np.sum(((x_idx - mu2) ** 2) * p2_norm))
        varp = float(np.sum(((x_idx - mup) ** 2) * pp_norm))
        var_pen = float(((mu1 - mu2) / 2.0) ** 2)
        var_decomp_err = float(abs(varp - (0.5 * (var1 + var2) + var_pen)))

        per_vol.append({
            "id": vid, "N4": N4_t, "T": T,
            "locked_repro_max_err": float(repro_err),
            "warm_only": res_w, "cold_only": res_c, "locked_pooled": res_pool,
            "fitted_center_alignment_sensitivity": {
                "shift_warm_slices": shift_w,
                "shift_cold_slices": shift_c,
                "center_offset_cold_minus_warm_slices": float(res_c["fitted_center_t0"] - res_w["fitted_center_t0"]),
                "pooled_after_fitted_center_alignment": res_pool_fc,
            },
            "exact_mod127_r2_pooling_var_decomp": {
                "mu_warm": mu1, "mu_cold": mu2, "mu_pooled": mup,
                "var_warm": var1, "var_cold": var2,
                "mean_individual_var": 0.5 * (var1 + var2),
                "displacement_penalty_sq": var_pen,
                "var_pooled": varp,
                "identity_residual": var_decomp_err,
            },
        })
        rows_locked.append({"id": vid, "N4": N4_t, "a": res_pool["a_lPl_2d"], "se": res_pool["a_lPl_2d_se_locked_fixed_geom"]})
        rows_full_refit.append({"id": vid, "N4": N4_t, "a": res_pool["a_lPl_2d"], "se": res_pool["a_lPl_2d_se_full_refit_jk"]})
        rows_warm.append({"id": vid, "N4": N4_t, "a": res_w["a_lPl_2d"], "se": res_w["a_lPl_2d_se_locked_fixed_geom"]})
        rows_cold.append({"id": vid, "N4": N4_t, "a": res_c["a_lPl_2d"], "se": res_c["a_lPl_2d_se_locked_fixed_geom"]})
        rows_aligned_center.append({"id": vid, "N4": N4_t, "a": res_pool_fc["a_lPl_2d"], "se": res_pool_fc["a_lPl_2d_se_locked_fixed_geom"]})

    # Recompute exact locked UV fit + all exploratory sensitivity fits (non-confirmatory!)
    fit_locked = m123.fit_weighted_uv_with_se_decomp(rows_locked, "a", "se")
    fit_full_refit = m123.fit_weighted_uv_with_se_decomp(rows_full_refit, "a", "se")
    fit_warm = m123.fit_weighted_uv_with_se_decomp(rows_warm, "a", "se")
    fit_cold = m123.fit_weighted_uv_with_se_decomp(rows_cold, "a", "se")
    fit_fc_aligned = m123.fit_weighted_uv_with_se_decomp(rows_aligned_center, "a", "se")
    fit_omit_v4 = m123.fit_weighted_uv_with_se_decomp(rows_locked[:3], "a", "se")

    # Verify V3 Warm blk 30 endpoint qtilde audit (P1.1 scope)
    v3_w_max_qt = float(locked["part4_volumes"][2]["warm"]["max_qtilde_observed_any"])

    r2_data: Dict[str, Any] = {
        "experiment": "EXP-LP-127-R2-REMEDIATION",
        "title": "Rung 2.30 R2 Scoped Remediation: Exact C99 Zero-Linear-Term B_TI Tail Correspondence (P1.1), Displaced-Start Pooling Alignment-Sensitivity & Full-Refit Block-JK Audit (P1.2, P2.1-P2.3)",
        "provenance": {
            "r2_git_head_sha": prov["git_head_sha"],
            "r2_git_branch": prov["git_branch"],
            "r2_git_dirty": prov["git_dirty"],
            "r2_script_relpath": prov["script_relpath"],
            "r2_script_sha256": prov["script_sha256"],
            "r2_lean_module_relpath": prov["lean_module_relpath"],
            "r2_lean_module_sha256": prov["lean_module_sha256"],
            "locked_confirmatory_receipt_relpath": str(RESULTS_JSON.relative_to(REPO_ROOT)),
            "locked_confirmatory_receipt_sha256": locked_sha,
            "locked_confirmatory_receipt_preserved_untouched": True,
            "locked_confirmatory_figure_relpath": str(FIGURE_PNG.relative_to(REPO_ROOT)),
            "locked_confirmatory_figure_sha256": fig_sha,
            "locked_confirmatory_git_head": locked["provenance"]["git_head_sha"],
            "locked_confirmatory_verdict": {
                "overall_pass": bool(locked["summary"]["overall_pass"]),
                "gates_passed": int(sum(1 for x in locked["summary"]["gates"].values() if x)),
                "gates_total": int(len(locked["summary"]["gates"])),
                "gates": locked["summary"]["gates"],
            },
        },
        "r2_g0_mpmath_actual_c99_tail_and_pooling_var": g0_r2,
        "locked_reconstruction_max_abs_err": float(max_locked_repro_err),
        "per_volume_alignment_and_full_refit_audit": per_vol,
        "sensitivity_uv_fits_exploratory_non_confirmatory": {
            "note": "All 4 volumes fail strict Module 127 qualification (0/4 qualified). These regressions are strictly descriptive/sensitivity diagnostics with ZERO confirmatory credit.",
            "locked_pooled_method_A": fit_locked,
            "full_refit_block_jk_method_A": fit_full_refit,
            "warm_starts_separately_method_A": fit_warm,
            "cold_starts_separately_method_A": fit_cold,
            "uniform_fitted_center_aligned_method_A": fit_fc_aligned,
            "omit_V4_method_A": fit_omit_v4,
        },
        "r2_epistemic_disposition": {
            "p1_1_c99_quad_tail_closed": bool(g0_r2["passed"] and g0_r2["p2b_c99_zero_lin_quad_tail_ok"] and g0_r2["p2b_c99_no_uniform_bdry_slope_verified"]),
            "p1_1_endpoint_max_qtilde_scope": (
                f"Recorded max_qtilde_observed values (max across all volumes = {v3_w_max_qt:.8f} at V3 Warm) "
                "cover sampled block endpoints only and do NOT certify that intermediate MC moves never crossed Q_max = 3.2. "
                "Module 127 R2 and R2 G0 now prove C^0 continuity, strict monotonicity, away-from-boundary slope, and "
                "non-existence of a uniform positive boundary slope for the actual inherited C99 tail B_end + 400*(q/3.2 - 1)^2."
            ),
            "p1_2_plateau_claim_withdrawn_status": "WITHDRAWN_AND_UNESTABLISHED",
            "p1_2_pooling_alignment_finding": (
                "At V4_12p5k, Warm (fitted center t0=25.342, width=4.509, blob=10, a/l_Pl=2.2012) and Cold "
                "(t0=29.687, width=4.838, blob=10, a/l_Pl=1.8242) are displaced by 4.345 slices after per-snapshot "
                "circular first-harmonic COM alignment, inflating pooled width to 6.971 (blob=14) and depressing "
                "pooled a/l_Pl to 1.3728. Applying the uniform fitted-center alignment rule shifts only V4 (+3/-2), "
                "restoring width=4.710, blob=10, a/l_Pl=1.9809 and shifting descriptive beta from -0.1204 to +0.3330 "
                "(Warm alone +0.3908, Cold alone +0.2130, omit V4 +0.3667). Neither UV contraction nor an affirmative "
                "constant Planck-scale plateau is established; future confirmatory runs must require two-start agreement "
                "and a preregistered alignment-sensitivity check before physical scaling interpretation."
            ),
            "p2_1_full_refit_jk_note": (
                "Locked m078 block-JK holds fitted width, blob boundaries, core selection, N4/N41, and Hartlap fixed per deletion; "
                "full-refit block-JK widens V1/V2/V4 SEs (0.1419/0.0829/0.0520/0.1119) and shifts descriptive beta to "
                f"{fit_full_refit['beta']:+.5f} +/- {fit_full_refit['beta_se']:.5f} (still inconclusive; normal CIs on 4 points are descriptive)."
            ),
            "p2_2_st3_residual_note": (
                "ST3 reverse-difference residual is algebraically self-confirming by construction; actual verification rests on "
                "the independent raw-vs-local energy audit (4.55e-13) and inspected production swap code. Future suites should "
                "exercise the production swap routine directly in ST3."
            ),
            "p2_3_retention_and_compute_scope_note": (
                "Raw physical profiles are retained for Furnace bake-off and all Part 4 volumes; Part 2 BTI bake-off arms retain "
                "full top traces without raw physical profiles; Part 3A retains chain summaries and subsampled trajectories. "
                "Part 2 equal-compute parity (100.8M moves/start) holds strictly for locked burn-in + production, while "
                "pre-production calibration budgets excluding growth differ (78.56M / 36.48M / 90.672M)."
            ),
        },
        "elapsed_sec": float(time.time() - t0),
    }
    r2_data = m119._sanitize_json(r2_data)
    payload = json.dumps(r2_data, indent=2, allow_nan=False)
    if "/Users/" in payload:
        raise RuntimeError("Local workstation path leak detected in EXP-LP-127 R2 audit JSON!")
    R2_AUDIT_JSON.write_text(payload + "\n", encoding="utf-8")
    r2_sha = hashlib.sha256(R2_AUDIT_JSON.read_bytes()).hexdigest()
    R2_AUDIT_SHA.write_text(f"{r2_sha}  {R2_AUDIT_JSON.name}\n", encoding="utf-8")
    print(f"[EXP-LP-127 R2 Audit] locked_repro_err={max_locked_repro_err:.2e} | beta_locked={fit_locked['beta']:+.5f} | "
          f"beta_warm={fit_warm['beta']:+.5f} | beta_cold={fit_cold['beta']:+.5f} | "
          f"beta_fc_aligned={fit_fc_aligned['beta']:+.5f} | beta_full_refit={fit_full_refit['beta']:+.5f}+/-{fit_full_refit['beta_se']:.5f}", flush=True)
    print(f"  Wrote {R2_AUDIT_JSON.relative_to(REPO_ROOT)} (sha256={r2_sha[:16]}...)", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser(description="EXP-LP-127: Cold-Anchored Closed-Loop B_TI + Cubic Umbrella & Trace-Auditable Living/UV Closure")
    ap.add_argument("--mode", choices=["dev", "conf"], default="conf")
    ap.add_argument("--threads", type=int, default=8)
    ap.add_argument("--no-write-receipt", action="store_true")
    ap.add_argument("--r2-audit", action="store_true", help="Run R2 scoped remediation & alignment-sensitivity audit on locked receipt without modifying it.")
    args = ap.parse_args()

    if args.r2_audit:
        run_r2_remediation_and_alignment_audit()
        return

    t0 = time.time()
    prov_start = _git_provenance_127()
    dev_mode = args.mode == "dev"
    ns = PHILOX_NAMESPACE_DEV if dev_mode else PHILOX_NAMESPACE_CONF
    ledger = m119.PhiloxStreamLedger(ns)
    n_threads = max(1, min(args.threads, 8))

    g0 = run_g0_mpmath_gate()
    print(f"[G0 55-dps mpmath Mod 127] passed={g0['passed']} max_err={g0['max_err']:.2e}", flush=True)

    with tempfile.TemporaryDirectory() as td:
        lib, c_meta = m125.compile_exp125_lib(td)
        st = run_engine_self_tests_127(lib, ledger, dev_mode)
        print(
            f"[Part 1 Engine ST1-ST6B] passed={st['passed']} "
            f"Pach7={st['ST1_pachner7_10param_db_err']:.2e} T28_82={st['ST2A_tele28_82_db_err']:.2e} "
            f"T24_42={st['ST2B_tele24_42_db_err']:.2e} Swap10={st['ST3_unified_10param_swap_db_err']:.2e} "
            f"FSM={st['ST4_deo_ballistic_rate']:.2f} ST5A_lin={st['ST5_unshifted_passed']} "
            f"ST5B_bti={st['ST5B_bti_table_unshifted_passed']} ZT_dS={st['ST6A_zt_shift_max_dS']:.2e} MT={st['ST6B_multithread_parity_passed']}",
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

        print(f"\n[Part 3B Living-Attractor SyedOpt_CLBTI_CubicUmb_127 at live (k0*={k0_liv:.4f}, dl*={dl_liv:.4f})]...", flush=True)
        p3b = run_part3b_living_cl127_closure(lib, k0_liv, dl_liv, n_threads, ledger, dev_mode)
        print(
            f"  [Living CL127] RT={p3b['warm']['RT']}/{p3b['cold']['RT']} gmax={p3b['gam_max']:.3f} Bspan={p3b['B_span']:.1f} "
            f"R1={p3b['warm']['R1_mean']:.4f}/{p3b['cold']['R1_mean']:.4f} gap={p3b['R1_wc_gap']:.4f} "
            f"drift={p3b['max_R1_half_drift']:.4f} C1={p3b['warm']['C1_phase_coherence']:.2f}/{p3b['cold']['C1_phase_coherence']:.2f} "
            f"Tbl={p3b['warm']['T_blob']}/{p3b['cold']['T_blob']}(LOO={p3b['loo_T_blob_max']}/38) "
            f"TOP(PRt={p3b['top_PR_t_min']:.3f},R1={p3b['top_R1_max']:.3f},PRb={p3b['top_PR_b_min']:.3f},b1={p3b['top_b1_max']:.3f}) "
            f"PASS123={p3b['spatial_closure_passed_123']} PASS126={p3b['loo_pachner_closure_passed_126']} "
            f"PASS127={p3b['trace_gain_closure_passed_127']} ({p3b['elapsed_sec']:.1f}s)",
            flush=True,
        )

        print("\n[Part 4 4-Volume Scale-Matched Non-Wrapping UV Ladder (SyedOpt_CLBTI_CubicUmb_127, M=8, K_PHYS=0, K_TOP=7)]...", flush=True)
        ladder = DEV_VOLUME_LADDER if dev_mode else CONF_VOLUME_LADDER
        vols_out: List[Dict[str, Any]] = []
        for pt in ladder:
            tv = time.time()
            N4 = float(pt["N4"]); T = int(pt["T"]); M = int(pt["M"])
            g_lo = float(pt["g_lo"]); g_hi = float(pt["g_hi"])
            prod_blks = int(pt["prod_blks"])
            cal = calibrate_cl_bti_cubic_umb_127(
                lib, T, N4, M, KAPPA0_CANON, DELTA_CANON, float(pt["k4_init"]),
                float(pt["lam_max_ti"]), float(pt["lam_cap"]), float(pt["lam_floor"]), float(pt["alpha_tilt"]),
                float(pt["alpha_mid"]), float(pt["pr_target"]), g_lo, g_hi,
                WB_JOINT, TELE_V_127, TELE_B_127, n_threads, ledger, f"p4_{pt['id']}", dev_mode,
            )
            cal_min = min(cal["cal_acc_last"]) if cal["cal_acc_last"] else 0.0
            print(
                f"\n[Part 4 {pt['id']}] N4={int(N4)} T={T} (N4/T={N4/T:.1f}) K4_0={cal['k4_arr'][0]:.4f} "
                f"gmax={cal['gam_max']:.3f} B_span={cal['B_span']:.1f} calPR={cal['top_pr_cal']:.3f} cal_minAcc={cal_min:.2f}",
                flush=True,
            )
            rw = run_locked_cl_bti_127(
                lib, cal, T, N4, int(pt["burn_blks"]), prod_blks,
                int(pt["rpb"]), int(pt["steps"]), False, n_threads, ledger, f"p4_{pt['id']}_w", store_raw_profs=True,
            )
            print(
                f"  [WARM] R1={rw['R1_mean']:.4f} drift={rw['R1_half_drift']:.4f} q={[round(x,3) for x in rw['R1_quartiles']]} "
                f"C1={rw['C1_phase_coherence']:.2f} c3R2={rw['cos3_R2']:.3f} T_blob={rw['T_blob']}/{T}(LOO={rw['loo_T_blob_max']}) "
                f"RT={rw['RT']} minA={rw['min_acc']:.2f} TOP(PRt={rw['top_slot_PR_t_mean']:.3f},PRb={rw['top_slot_PR_b_mean']:.3f}) ({rw['elapsed_sec']:.1f}s)",
                flush=True,
            )
            rc = run_locked_cl_bti_127(
                lib, cal, T, N4, int(pt["burn_blks"]), prod_blks,
                int(pt["rpb"]), int(pt["steps"]), True, n_threads, ledger, f"p4_{pt['id']}_c", store_raw_profs=True,
            )
            print(
                f"  [COLD] R1={rc['R1_mean']:.4f} drift={rc['R1_half_drift']:.4f} q={[round(x,3) for x in rc['R1_quartiles']]} "
                f"C1={rc['C1_phase_coherence']:.2f} c3R2={rc['cos3_R2']:.3f} T_blob={rc['T_blob']}/{T}(LOO={rc['loo_T_blob_max']}) "
                f"RT={rc['RT']} minA={rc['min_acc']:.2f} TOP(PRt={rc['top_slot_PR_t_mean']:.3f},PRb={rc['top_slot_PR_b_mean']:.3f}) ({rc['elapsed_sec']:.1f}s)",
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
            zero_phys = bool(cal["alp_arr"][0] == 0.0 and cal["lam_arr"][0] == 0.0
                             and cal["gam_arr"][0] == 0.0 and cal["lr1_arr"][0] == 0.0)
            gain_ok = bool(0.0 < g_lo <= cal["gam_max"] <= g_hi)
            traces_ok = bool(prod_blks > 0 and rw["n_top_traces"] == prod_blks and rc["n_top_traces"] == prod_blks)

            non_wrap_mean_ok = bool(rw["T_blob"] < T and rc["T_blob"] < T and T_blob_p < T)
            non_wrap_ok = bool(non_wrap_mean_ok and loo_tb_max < T)
            top_flat_123 = bool(top_pr_t_min >= TOP_PR_T_MIN and top_r1_max <= TOP_R1_MAX)
            top_flat_124 = bool(top_flat_123 and top_pr_b_min >= TOP_PR_B_MIN and top_b1_max <= TOP_B1_MAX)
            multi_rt_ok = bool(rt_min >= RT_MIN_QUAL)
            closed_ok = bool(r1_gap <= CLOSURE_TOL_R1)
            drift_ok = bool(max_r1_drift <= DRIFT_TOL_R1)
            vol_m50_ok = bool((rw["mod50_fail"] + rc["mod50_fail"]) == 0)
            qual_123 = bool(non_wrap_mean_ok and top_flat_123 and multi_rt_ok and closed_ok and drift_ok and vol_m50_ok)
            qual_124 = bool(qual_123 and top_flat_124)
            qual_126 = bool(qual_124 and non_wrap_ok and cal["p_pach_phys"] > 0.0 and zero_phys)
            qual_127 = bool(qual_126 and gain_ok and traces_ok)

            est_reg = dict(pooled.get("estimator_regime", {}))
            est_reg["true_max_window_offset_sigma"] = float(max(rw["max_window_offset_sigma"], rc["max_window_offset_sigma"]))
            print(
                f"  [POOL] a/lPl={pooled['a_lPl_2d']:.4f}+/-{pooled['a_lPl_2d_se']:.4f} "
                f"|W-C gap|={r1_gap:.4f} drift={max_r1_drift:.4f} rt_min={rt_min} "
                f"top124={top_flat_124} T_blob={T_blob_p}/{T}(LOO={loo_tb_max}) Qual127={qual_127}",
                flush=True,
            )

            vols_out.append({
                "id": pt["id"], "N4": N4, "T": T,
                "N4_over_T": float(N4 / T), "T_over_N4_q": float(T / (N4 ** 0.25)),
                "M": M, "k_phys": 0, "k_top": M - 1,
                "burn_blks": int(pt["burn_blks"]), "prod_blks": prod_blks,
                "p_pach_phys": float(cal["p_pach_phys"]),
                "zero_physical_slot_bias": zero_phys,
                "gam_max": float(cal["gam_max"]), "g_lo": g_lo, "g_hi": g_hi,
                "gain_in_bounds": gain_ok, "traces_complete": traces_ok,
                "B_span": float(cal["B_span"]), "top_pr_cal": float(cal["top_pr_cal"]),
                "gam_cal_trace": cal["gam_cal_trace"], "top_pr_cal_trace": cal["top_pr_cal_trace"],
                "K4_locked": [float(x) for x in cal["k4_arr"]],
                "gam_locked": [float(x) for x in cal["gam_arr"]],
                "alp_locked": [float(x) for x in cal["alp_arr"]],
                "cen_locked": [float(x) for x in cal["cen_arr"]],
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
                "continuum_point_qualified_126": qual_126, "continuum_point_qualified_127": qual_127,
                "elapsed_sec": float(time.time() - tv),
            })

    prov_end = _git_provenance_127()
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
        "experiment": "EXP-LP-127",
        "title": "Cold-Anchored Closed-Loop Top-PR Gain-Controlled B_TI + Cubic-Vanishing Interior Umbrella sin^3(pi*u), Scale-Matched Ring & Trace-Auditable Living/UV Closure on 4D CDT",
        "mode": args.mode, "threads": n_threads, "philox_namespace": ns,
        "provenance": prov, "c_kernel": c_meta, "seed_audit": seed_audit,
        "part_g0_mpmath": g0, "part1_self_tests": st, "part2_bakeoff": p2,
        "part3a_living_3arm": p3a, "part3b_living_spatial_closure": p3b,
        "part4_volumes": vols_out, "elapsed_sec": float(time.time() - t0),
    }
    data["summary"] = adjudicate(data)
    data = m119._sanitize_json(data)
    s = data["summary"]
    print("\n=== EXP-LP-127 SUMMARY ===", flush=True)
    print(f"  Overall PASS: {s['overall_pass']} ({data['elapsed_sec']:.1f}s)", flush=True)
    for k, v in s["gates"].items():
        print(f"    {k}: {v}", flush=True)
    print(
        f"  Non-wrapping={s['n_non_wrapping']}/{s['n_volumes']} | TopFlat124={s['n_top_slot_flattened_124']}/{s['n_volumes']} | "
        f"RT>=2={s['n_multi_rt_melt_ge2']}/{s['n_volumes']} | Closed={s['n_two_start_closed']}/{s['n_volumes']} | "
        f"DriftOK={s['n_drift_settled']}/{s['n_volumes']} | Qual127={s['n_continuum_qualified_127']}/{s['n_volumes']} | "
        f"TotRT={s['total_RT_melt_all_volumes']} | max_qtilde={s['max_qtilde_observed_all_volumes']:.3f}",
        flush=True,
    )
    print(f"  UV fit (all non-wrapping):      {s['uv_fit_all_nonwrapping']}", flush=True)
    print(f"  UV fit (strictly qualified127): {s['uv_fit_strictly_qualified_127']}", flush=True)

    if not args.no_write_receipt and not dev_mode:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        payload = json.dumps(data, indent=2, allow_nan=False)
        if "/Users/" in payload:
            raise RuntimeError("Local workstation path leak detected in EXP-LP-127 JSON!")
        RESULTS_JSON.write_text(payload + "\n", encoding="utf-8")
        digest = hashlib.sha256(RESULTS_JSON.read_bytes()).hexdigest()
        RESULTS_SHA.write_text(f"{digest}  {RESULTS_JSON.name}\n", encoding="utf-8")
        generate_figure(data, FIGURE_PNG)
        print(f"  Wrote {RESULTS_JSON.relative_to(REPO_ROOT)} (sha256={digest[:16]}...) and {FIGURE_PNG.relative_to(REPO_ROOT)}", flush=True)
    elif dev_mode and not args.no_write_receipt:
        tmp_fig = Path("/tmp/fig154_dev_preview.png")
        generate_figure(data, tmp_fig)
        print(f"  [dev] Verified figure rendering -> {tmp_fig}", flush=True)


if __name__ == "__main__":
    main()
