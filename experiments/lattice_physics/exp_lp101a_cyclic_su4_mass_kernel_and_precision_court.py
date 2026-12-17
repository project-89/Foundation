#!/usr/bin/env python3
"""
EXP-LP-101A — Cyclic SU(4)^3 Mass-Kernel Kill Gate, Trinification No-Go & Precision Closure Court (Rung 2.6)
=============================================================================================================
Companion analytical & spectral court to Lean 4 Module 101
(`LivingCasimirBudgetCyclicUnificationAndHyperchargeObstructions.lean`) and `EXP-LP-101B`.

Runs strictly BEFORE the heavy native C99 5D Monte Carlo campaign (`EXP-LP-101B`) and adjudicates:
  Part A0: Universal Living Casimir Budget Law (`delta * A_bare = (pi*rho*f/3) C_2(R)`) across
           `A_4`, `Z^4`, and `D_4` substrates + 35-digit exact CliffordCLR roots & critical
           alignments across `SU(2), SU(3), SU(4), SU(5), SU(6), SO(10)` + deterministic
           living Bloch/Gaussian exploratory predictor (explicitly zero experimental verdict!).
  Part A1: Rank-20 Hyperflavor Mass-Kernel Kill Gate for Cyclic `[SU(4)_C x SU(4)_L x SU(4)_R] x| Z_3 x Sp(4)_h`
           (Astra's #1 Hard Falsifier):
             - Exact 24 x 24 skew-symmetric mass matrices (`M^T = -M`) over 100 generic nonzero draws
               for seven explicit scalar/symmetry fixtures:
                 M1: Strict minimal `{M_0, Phi_i ~ 4_i, Sigma_ij ~ (4_i, 4bar_j)}` (dim-4 only)
                 M2: Minimal + adjoint `{15_i}` (tests exact Dirac-doubling obstruction!)
                 M3: Minimal + unrestricted real/non-chiral `{6_i}`
                 M4a: Single global `Z_8` with ALL allowed cross-node singlet Yukawas
                      `S_C Psibar_L Psi_L + cyc` (both O(1) and 1e-3 suppression — confirms Astra's
                      R1 catch that single global `Z_8` restores rank 24!)
                 M4b: Node-wise anomaly-free `(Z_8)_C x (Z_8)_L x (Z_8)_R x| Z_3` protection
                      (`S_i, H_i` carry `-2` ONLY under `(Z_8)_i`; `Sigma_ij` carries `(+1,+1)` under
                      `(Z_8)_i x (Z_8)_j`) — strictly forbids cross-node singlet Yukawas and achieves
                      exact rank 20 / ker = 4 (custodial `4_EW`) in 100/100 generic draws!
             - Explicit discrete gauge anomaly check (`Z_4` fails! `Z_8` passes all 4 gauge factors!)
               and honest accounting of remaining VEV-alignment and chiral-exotic obligations.
  Part A2: Exact Rational 1L/2L Betas (Machacek-Vaughn / Luo-Wang-Xiao), Exact Anomaly Audits &
           Negative Controls:
             - Canonical Trinification `SU(3)^3` center-parity no-go (exhaustive check up to rank-6
               tensors!), exotic `3(D+L)` squeeze `Delta b = (2,2,2)`, and `(27; 5_h)` (`SU(5)/SO(5)`)
               negative control (`b = (7,7,7,7)` -> `alpha_s = 1` before `t_3 = 3`).
             - Rank #2 candidate `SU(4)_C x SU(4)_W x| Z_2` anomaly/chirality obstruction check.
             - Strict PDG-blind 2-loop coupled downward RG on cyclic `SU(4)^3 x Sp(4)_h` (M1 & M4
               fixtures, `t_break in {0, 1, 2, 3}` and exotic mass-ratio squeeze).
  Part A3: Precision Closure & Systematics Court on archived `SU(4) N_5 = 7, xi = 6.0`
           (`EXP-LP-100B` `PS_embedded_equal_AU`, `A_U = 38.654054178`):
             (1) Exact `< 1e-10` replay of `EXP-LP-100B` baseline;
             (2) 2-loop Top Yukawa sensitivity below `Lambda_IR` (explicit external SM sensitivity);
             (3) Method 2A `SU(4)` 2-loop `A_4` lattice residual from `exp_lp071f_results.json`;
             (4) Exact layered 5D Bloch open-minus-periodic boundary shift `Delta c_1` (`L=3, 4`)
                 WITH explicit decomposition into tadpole-already-counted vs 1-loop KK tower vs
                 net residual BLKT (eliminating double counting!);
             (5) Correlated `M_X = M_{W_R}` vs decoupled `(M_X, M_{W_R}, M_S)` PS threshold matching;
             (6) Exploratory post-hoc continuous `t_3` & `Delta A_hc` overlap window (ZERO confirmatory credit!).
  Part A4: Genuine in-memory global deletion/perturbation clean-lane zero-leakage test,
           preregistered gates `A01-A08`, `fig116`, locked JSON + `.sha256`.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import subprocess
import sys
import time
from fractions import Fraction
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq, minimize_scalar

REPO_ROOT = Path(__file__).resolve().parents[2]
RESULTS_DIR = REPO_ROOT / "experiments/lattice_physics/results"
FIGURES_DIR = REPO_ROOT / "experiments/lattice_physics/figures"

LEAN_MOD101 = REPO_ROOT / "Foundation/Rung2_Matter_3D/LivingCasimirBudgetCyclicUnificationAndHyperchargeObstructions.lean"
EXP071F_JSON = RESULTS_DIR / "exp_lp071f_results.json"
EXP100A_JSON = RESULTS_DIR / "exp_lp100a_results.json"
EXP100B_JSON = RESULTS_DIR / "exp_lp100b_results.json"
EXP073_PY = REPO_ROOT / "experiments/lattice_physics/exp_lp073_living_5d_clifford_clr_crystal_slab.py"
EXP075_PY = REPO_ROOT / "experiments/lattice_physics/exp_lp075_two_stage_living_pq_seesaw_and_unquenched_5d_slab.py"
EXP099A_PY = REPO_ROOT / "experiments/lattice_physics/exp_lp099a_conditional_top_down_alpha_and_threshold_audit.py"
EXP100A_PY = REPO_ROOT / "experiments/lattice_physics/exp_lp100a_flat_slab_nogo_and_complete_su5_composite_higgs_audit.py"
EXP100B_PY = REPO_ROOT / "experiments/lattice_physics/exp_lp100b_living_uv_escape_hatch_audit.py"

OUT_JSON = RESULTS_DIR / "exp_lp101a_results.json"
OUT_SHA = RESULTS_DIR / "exp_lp101a_results.json.sha256"
OUT_FIG = FIGURES_DIR / "fig116_exp_lp101a_mass_kernel_and_precision_court.png"

# External PDG 2024 / CODATA bundle — NEVER touched by clean-lane top-down functions!
PDG2024_EXTERNAL_BUNDLE = {
    "M_Z_GeV": 91.1876,
    "inv_alpha_OS_0": 137.035999177,
    "inv_alpha_MSbar_MZ_5f": 127.930,
    "sin2_thetaW_MSbar_MZ_5f": 0.23129,
    "sin2_thetaW_tol_theory": 0.0020,
    "alpha_s_MZ_5f": 0.1180,
    "alpha_s_tol_theory": 0.0040,
    "inv_alpha_0_tol_theory": 2.0,
    "delta_alpha_had5_MZ": 0.02783,
    "m_e_over_MZ": 0.00051099895 / 91.1876,
    "m_mu_over_MZ": 0.1056583755 / 91.1876,
    "m_tau_over_MZ": 1.77686 / 91.1876,
    "m_c_over_MZ": 1.27 / 91.1876,
    "m_b_over_MZ": 4.18 / 91.1876,
    "m_t_pole_over_MZ": 172.57 / 91.1876,
    "m_t_msbar_over_MZ": 162.5 / 91.1876,
    "y_t_MZ_external": 0.98,
}


def sanitize_json(obj: Any) -> Any:
    if isinstance(obj, Fraction):
        return f"{obj.numerator}/{obj.denominator}" if obj.denominator != 1 else str(obj.numerator)
    if isinstance(obj, float):
        return None if (math.isnan(obj) or math.isinf(obj)) else obj
    if isinstance(obj, (np.floating,)):
        v = float(obj)
        return None if (math.isnan(v) or math.isinf(v)) else v
    if isinstance(obj, (np.integer,)):
        return int(obj)
    if isinstance(obj, (np.bool_,)):
        return bool(obj)
    if isinstance(obj, dict):
        return {str(k): sanitize_json(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [sanitize_json(v) for v in obj]
    return obj


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def git_info() -> tuple[str, bool]:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO_ROOT, text=True).strip()
    dirty = bool(subprocess.check_output(["git", "status", "--porcelain"], cwd=REPO_ROOT, text=True).strip())
    return head, dirty


def load_module_ro(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


# ---------------------------------------------------------------------------
# PART A0 — Universal Living Casimir Budget & Multi-Geometry CliffordCLR Court
# ---------------------------------------------------------------------------
SUBSTRATE_GEOMS = {
    "A4": {
        "r_4D": 5, "r_wall": 6, "r_bulk": 7,
        "f_eq": 3.0 / 10.0,
        "rho_geom": 6.0 * math.sqrt(5.0),
        "mult_CG": math.sqrt(5.0),
        "ratio_vh_iso": 5.0 ** 0.75,
        "n_plaq_per_link": 12.0,
        "exact_prefactor": 3.0 * math.pi * math.sqrt(5.0) / 5.0,
    },
    "Z4": {
        "r_4D": 8, "r_wall": 9, "r_bulk": 10,
        "f_eq": 0.5,
        "rho_geom": 6.0,
        "mult_CG": 1.0,
        "ratio_vh_iso": 1.0,
        "n_plaq_per_link": 6.0,
        "exact_prefactor": math.pi,
    },
    "D4": {
        "r_4D": 24, "r_wall": 25, "r_bulk": 26,
        "f_eq": 11.0 / 32.0,
        "rho_geom": 12.0,
        "mult_CG": 2.0,
        "ratio_vh_iso": math.sqrt(2.0) / 3.0,
        "n_plaq_per_link": 8.0,
        "exact_prefactor": 11.0 * math.pi / 8.0,
    },
}

GROUP_TABLE = {
    "SU(2)":  {"family": "SU", "N": 2,  "T_R": 0.5, "d_R": 2.0,  "d_G": 3,  "C2_R": 3.0 / 4.0,   "C2_G": 2.0, "beta_scale": 1.0},
    "SU(3)":  {"family": "SU", "N": 3,  "T_R": 0.5, "d_R": 3.0,  "d_G": 8,  "C2_R": 4.0 / 3.0,   "C2_G": 3.0, "beta_scale": 3.0},
    "SU(4)":  {"family": "SU", "N": 4,  "T_R": 0.5, "d_R": 4.0,  "d_G": 15, "C2_R": 15.0 / 8.0,  "C2_G": 4.0, "beta_scale": 4.0},
    "SU(5)":  {"family": "SU", "N": 5,  "T_R": 0.5, "d_R": 5.0,  "d_G": 24, "C2_R": 12.0 / 5.0,  "C2_G": 5.0, "beta_scale": 5.0},
    "SU(6)":  {"family": "SU", "N": 6,  "T_R": 0.5, "d_R": 6.0,  "d_G": 35, "C2_R": 35.0 / 12.0, "C2_G": 6.0, "beta_scale": 6.0},
    "SO(10)": {"family": "SO", "N": 10, "T_R": 1.0, "d_R": 10.0, "d_G": 45, "C2_R": 9.0 / 2.0,   "C2_G": 8.0, "beta_scale": 5.0},
}


def compute_part_a0_casimir_and_clr(exp075_mod) -> dict[str, Any]:
    mp.mp.dps = 35

    def R_exact(gname: str, K: float) -> float:
        if K <= 0.0:
            return 0.0
        sp = GROUP_TABLE[gname]
        if sp["family"] == "SO":
            return float(exp075_mod._R_SO_even_mp(sp["N"], sp["beta_scale"] * K))
        return float(exp075_mod._R_SUN_mp(sp["N"], sp["beta_scale"] * K))

    # Verify Module 101 Part 1 exact substrate prefactors & Z^4/A_4 ratio
    geom_checks = {}
    max_pref_err = 0.0
    for gk, gv in SUBSTRATE_GEOMS.items():
        pref_formula = (math.pi * gv["rho_geom"] * gv["f_eq"]) / 3.0
        err = abs(pref_formula - gv["exact_prefactor"])
        max_pref_err = max(max_pref_err, err)
        geom_checks[gk] = {
            "r_4D": gv["r_4D"], "r_wall": gv["r_wall"], "r_bulk": gv["r_bulk"],
            "f_eq": gv["f_eq"], "rho_geom": gv["rho_geom"],
            "prefactor": pref_formula, "exact_prefactor": gv["exact_prefactor"],
            "abs_err": err,
        }

    cg_ratio_su5 = (
        (4.0 * math.pi * SUBSTRATE_GEOMS["Z4"]["mult_CG"] * 0.5 / 5.0)
        / (4.0 * math.pi * SUBSTRATE_GEOMS["A4"]["mult_CG"] * 0.5 / 5.0)
    )
    cg_ratio_err = abs(cg_ratio_su5 - 1.0 / math.sqrt(5.0))

    # Exact 35-digit CliffordCLR invariants across all 6 groups & 3 geometries
    clr_by_group: dict[str, Any] = {}
    for gn, sp in GROUP_TABLE.items():
        if gn == "SU(2)":
            kp = 0.0
            rpk = 0.5
        else:
            res = minimize_scalar(lambda K: -R_exact(gn, K) / K, bounds=(0.15, 2.5), method="bounded")
            kp = float(res.x)
            rpk = float(R_exact(gn, kp) / kp)
        r_act = 2.0 / rpk  # minimum effective coordination c*r to stay on ordered branch

        roots = {}
        c_crits = {}
        cg_by_geom = {}
        a_min_budget = {}
        for gk, gv in SUBSTRATE_GEOMS.items():
            rw, rb = gv["r_wall"], gv["r_bulk"]
            kw = float(brentq(lambda K: R_exact(gn, K) - 2.0 * K / rw, 0.2, 18.0, xtol=1e-13))
            kb = float(brentq(lambda K: R_exact(gn, K) - 2.0 * K / rb, 0.2, 18.0, xtol=1e-13))
            roots[gk] = {"K_wall_c1": kw, "K_bulk_c1": kb}
            c_crits[gk] = {
                "c_crit_wall": (2.0 / rw) / rpk,
                "c_crit_bulk": (2.0 / rb) / rpk,
            }
            cg_val = 4.0 * math.pi * gv["mult_CG"] * (sp["T_R"] / sp["d_R"])
            cg_by_geom[gk] = cg_val
            # Casimir budget floor at representative 1-loop wall deficit delta_crit = 1 - c_crit_wall
            # and at empirical 1-loop/non-perturbative band delta in [0.16, 0.396]
            pref = gv["exact_prefactor"]
            a_min_budget[gk] = {
                "pref_times_C2R": pref * sp["C2_R"],
                "A_bare_at_delta_0p35": pref * sp["C2_R"] / 0.35,
                "A_bare_at_delta_0p396": pref * sp["C2_R"] / 0.396,
                "A_bare_at_delta_1minus_ccrit_wall": pref * sp["C2_R"] / (1.0 - (2.0 / rw) / rpk),
            }

        clr_by_group[gn] = {
            "N": sp["N"], "d_G": sp["d_G"], "C2_R": sp["C2_R"], "C2_G": sp["C2_G"],
            "K_peak": kp, "R_over_K_peak": rpk, "r_act": r_act,
            "roots_c1": roots, "c_crits": c_crits, "C_G": cg_by_geom,
            "casimir_budget_bounds": a_min_budget,
        }

    # Check Astra's exact SU(3) reference values
    su3_ref_err = max(
        abs(clr_by_group["SU(3)"]["roots_c1"]["A4"]["K_wall_c1"] - 2.4671223881),
        abs(clr_by_group["SU(3)"]["roots_c1"]["A4"]["K_bulk_c1"] - 2.9845882352),
        abs(clr_by_group["SU(3)"]["C_G"]["A4"] - 2.0 * math.pi * math.sqrt(5.0) / 3.0),
    )

    return {
        "substrate_geometries": geom_checks,
        "max_prefactor_err": max_pref_err,
        "Z4_over_A4_CG_ratio": cg_ratio_su5,
        "Z4_over_A4_CG_ratio_err": cg_ratio_err,
        "su3_astra_ref_max_err": su3_ref_err,
        "by_group": clr_by_group,
    }


# ---------------------------------------------------------------------------
# PART A1 — Cyclic SU(4)^3 x Sp(4)_h Rank-20 Hyperflavor Mass-Kernel Kill Gate
# ---------------------------------------------------------------------------
def _eps2() -> np.ndarray:
    return np.array([[0.0, 1.0], [-1.0, 0.0]], dtype=np.complex128)


def _hodge_dual_su4(H: np.ndarray) -> np.ndarray:
    """Exact SU(4) antisymmetric Hodge dual: Htilde_{ab} = (1/2) sum_{cd} eps_{abcd} H_{cd}.
    Note: linear in H (NOT H^*!), maps 6 -> 6bar (and swaps top-left 2x2 <-> bottom-right 2x2!)."""
    # Levi-Civita eps_{abcd} for 4 indices
    Ht = np.zeros((4, 4), dtype=np.complex128)
    perms = [
        (0, 1, 2, 3, +1), (0, 1, 3, 2, -1), (0, 2, 1, 3, -1), (0, 2, 3, 1, +1),
        (0, 3, 1, 2, +1), (0, 3, 2, 1, -1), (1, 0, 2, 3, -1), (1, 0, 3, 2, +1),
        (1, 2, 0, 3, +1), (1, 2, 3, 0, -1), (1, 3, 0, 2, -1), (1, 3, 2, 0, +1),
        (2, 0, 1, 3, +1), (2, 0, 3, 1, -1), (2, 1, 0, 3, -1), (2, 1, 3, 0, +1),
        (2, 3, 0, 1, +1), (2, 3, 1, 0, -1), (3, 0, 1, 2, -1), (3, 0, 2, 1, +1),
        (3, 1, 0, 2, +1), (3, 1, 2, 0, -1), (3, 2, 0, 1, -1), (3, 2, 1, 0, +1),
    ]
    for a, b, c, d, sgn in perms:
        Ht[a, b] += 0.5 * sgn * H[c, d]
    return Ht


def _build_su4_cubed_mass_matrix(
    fixture: str,
    rng: np.random.Generator,
    m0: float | None = None,
    fine_tune_adj: bool = False,
) -> tuple[np.ndarray, dict[str, Any]]:
    """
    Construct the EXACT 24 x 24 skew-symmetric (`M^T = -M`) Sp(4)_h hyperflavor mass matrix
    in basis:
      0..3:   Psi_C    ~ (4_C, 1, 1; 4_h)
      4..7:   Psibar_C ~ (4bar_C, 1, 1; 4_h)
      8..11:  Psi_L    ~ (1, 4_L, 1; 4_h)   [8..9 = 2_L,  10..11 = s_L]
      12..15: Psibar_L ~ (1, 4bar_L, 1; 4_h)[12..13 = 2bar_L, 14..15 = sbar_L]
      16..19: Psi_R    ~ (1, 1, 4_R; 4_h)   [16..17 = 2_R,  18..19 = s_R]
      20..23: Psibar_R ~ (1, 1, 4bar_R; 4_h)[20..21 = 2bar_R, 22..23 = sbar_R]
    preserving SU(4)_C x SU(2)_L x SU(2)_R!
    """
    M = np.zeros((24, 24), dtype=np.complex128)
    I4 = np.eye(4, dtype=np.complex128)
    e2 = _eps2()

    def add_dirac_block(r0: int, c0: int, B: np.ndarray) -> None:
        """Adds B in (r0..r0+3, c0..c0+3) and -B^T in (c0..c0+3, r0..r0+3) so M^T = -M identically."""
        M[r0:r0+4, c0:c0+4] += B
        M[c0:c0+4, r0:r0+4] -= B.T

    def add_majorana_skew_block(r0: int, A: np.ndarray) -> None:
        """Adds skew-symmetric 4x4 block A (A^T = -A) on diagonal (r0..r0+3)."""
        assert np.max(np.abs(A + A.T)) < 1e-12
        M[r0:r0+4, r0:r0+4] += A

    # Generic SU(4)_C x SU(2)_L x SU(2)_R-preserving VEV of Sigma_LR ~ (1, 4_L, 4bar_R):
    # Lives strictly in bottom-right 2x2 singlet block (indices 2..3 of L and 2..3 of R).
    V_LR_2x2 = rng.uniform(0.5, 2.0, (2, 2)) + 1j * rng.uniform(-1.0, 1.0, (2, 2))
    # Guarantee full rank 2 on generic draw
    while np.linalg.cond(V_LR_2x2) > 50.0:
        V_LR_2x2 = rng.uniform(0.5, 2.0, (2, 2)) + 1j * rng.uniform(-1.0, 1.0, (2, 2))
    Sigma_LR = np.zeros((4, 4), dtype=np.complex128)
    Sigma_LR[2:4, 2:4] = V_LR_2x2

    # Note: Sigma_CL ~ (4_C, 4bar_L, 1) and Sigma_RC ~ (4bar_C, 1, 4_R) have ZERO SU(4)_C-singlet VEV!
    # Note: Phi_i ~ 4_i has ZERO dim-4 gauge-invariant Yukawa with any Psi_A Psi_B (N-ality mismatch!).
    y_sig = float(rng.uniform(0.5, 1.8))
    y_sig_bar = float(rng.uniform(0.5, 1.8))

    # M0 bare Z_3-invariant vectorlike mass M_0 (Psibar_i Omega Psi_i)
    if m0 is None:
        m0_val = float(rng.uniform(0.6, 2.0))
    else:
        m0_val = float(m0)

    info: dict[str, Any] = {"fixture": fixture}

    if fixture in ("M1_minimal_M0_nonzero", "M1_minimal_M0_zero"):
        # Dim-4 operators allowed by {M_0, Phi_i, Sigma_ij}:
        #   M_0 (Psibar_C Psi_C + Psibar_L Psi_L + Psibar_R Psi_R)
        #   + y_sig (Psi_L^T Omega Sigma_LR^* Psibar_R)
        #   + y_sig_bar (Psibar_L^T Omega Sigma_LR Psi_R)
        if fixture == "M1_minimal_M0_nonzero":
            add_dirac_block(0, 4, m0_val * I4)
            add_dirac_block(8, 12, m0_val * I4)
            add_dirac_block(16, 20, m0_val * I4)
        add_dirac_block(8, 20, y_sig * Sigma_LR.conj())
        add_dirac_block(12, 16, y_sig_bar * Sigma_LR)

    elif fixture in ("M2_adjoint15_generic", "M2_adjoint15_finetuned"):
        # Add SU(4)_i adjoint scalars A_i ~ 15_i with SU(2)_L / SU(2)_R-preserving VEVs:
        #   <A_C> = 0 (preserves SU(4)_C)
        #   <A_L> = diag(a_L, a_L, -a_L, -a_L)  (traceless, preserves SU(2)_L x SU(2)'_L)
        #   <A_R> = diag(a_R, a_R, -a_R, -a_R)  (traceless, preserves SU(2)_R x SU(2)'_R)
        y_A = float(rng.uniform(0.5, 1.8))
        a_L = (-m0_val / y_A) if fine_tune_adj else float(rng.uniform(0.5, 1.8))
        a_R = (-m0_val / y_A) if fine_tune_adj else float(rng.uniform(0.5, 1.8))
        A_L = np.diag([a_L, a_L, -a_L, -a_L]).astype(np.complex128)
        A_R = np.diag([a_R, a_R, -a_R, -a_R]).astype(np.complex128)
        add_dirac_block(0, 4, m0_val * I4)
        add_dirac_block(8, 12, m0_val * I4 + y_A * A_L)
        add_dirac_block(16, 20, m0_val * I4 + y_A * A_R)
        add_dirac_block(8, 20, y_sig * Sigma_LR.conj())
        add_dirac_block(12, 16, y_sig_bar * Sigma_LR)
        info["fine_tuned_cancellation_M0_plus_yA_a"] = bool(fine_tune_adj)

    elif fixture == "M3_unrestricted_real_6i":
        # Add antisymmetric 6_i scalars WITHOUT chiral Z_8 symmetry:
        # Both H_i and H_i^* (and their duals) couple to BOTH Psi_i Psi_i and Psibar_i Psibar_i, plus M_0!
        vL_dn = float(rng.uniform(0.5, 1.8))
        vR_up = float(rng.uniform(0.5, 1.8))
        H_L = np.zeros((4, 4), dtype=np.complex128); H_L[2:4, 2:4] = vL_dn * e2
        H_R = np.zeros((4, 4), dtype=np.complex128); H_R[0:2, 0:2] = vR_up * e2
        Ht_L = _hodge_dual_su4(H_L)
        Ht_R = _hodge_dual_su4(H_R)
        y1, y2, y3, y4 = rng.uniform(0.5, 1.8, 4)
        add_dirac_block(0, 4, m0_val * I4)
        add_dirac_block(8, 12, m0_val * I4)
        add_dirac_block(16, 20, m0_val * I4)
        add_majorana_skew_block(8, y1 * Ht_L + y3 * H_L.conj())
        add_majorana_skew_block(12, y2 * H_L + y4 * Ht_L.conj())
        add_majorana_skew_block(16, y1 * Ht_R + y3 * H_R.conj())
        add_majorana_skew_block(20, y2 * H_R + y4 * Ht_R.conj())
        add_dirac_block(8, 20, y_sig * Sigma_LR.conj())
        add_dirac_block(12, 16, y_sig_bar * Sigma_LR)

    elif fixture in (
        "M4a_global_Z8_cross_singlet_O1",
        "M4a_global_Z8_cross_singlet_1e3",
        "M4b_nodewise_Z8cubed_6i_Si_Sigma",
    ):
        # Node-wise anomaly-free (Z_8)_C x (Z_8)_L x (Z_8)_R rtimes Z_3 charges:
        #   Psi_i, Psibar_i : +1 under (Z_8)_i, 0 under (Z_8)_{j!=i}
        #   S_i, H_i        : -2 under (Z_8)_i, 0 under (Z_8)_{j!=i}
        #   Sigma_{ij}      : +1 under (Z_8)_i, +1 under (Z_8)_j  => Sigma_{ij}^* has (-1, -1)
        # Allowed dim-4 operators under (Z_8)^3 rtimes Z_3 (zero omitted renormalizable terms!):
        #   y_S  * S_i * (Psibar_i^T Omega Psi_i)          [node i: +1 - 2 + 1 = 0]
        #   y_H  * H_i * (Psibar_i^T Omega Psibar_i)       [node i: +1 - 2 + 1 = 0]
        #   y_Ht * Htilde_i * (Psi_i^T Omega Psi_i)        [node i: +1 - 2 + 1 = 0]
        #   y_Sig * Sigma_LR^* * (Psi_L^T Omega Psibar_R)  [nodes L,R: (+1-1, +1-1) = (0,0)]
        # STRICTLY FORBIDDEN by (Z_8)^3:
        #   - Bare mass M_0 (Psibar_i Psi_i) [node i: +2 != 0]
        #   - Conjugate H_i^* (Psi_i Psi_i), Htilde_i^* (Psibar_i Psibar_i) [node i: +4 != 0]
        #   - Sigma_LR (Psibar_L Psi_R) [nodes L,R: (+2, +2) != (0, 0)]
        #   - Cross-node singlets S_C (Psibar_L Psi_L) [nodes C,L: (-2, +2) != (0, 0)]!
        # By contrast, under a SINGLE global Z_8 (M4a), S_C Psibar_L Psi_L and S_C Psibar_R Psi_R
        # ARE gauge- and Z_3 x Z_8-invariant, restoring rank 24 even at 1e-3 suppression!
        v_SC = float(rng.uniform(0.5, 2.0))
        v_L = float(rng.uniform(0.5, 2.0))
        v_R = float(rng.uniform(0.5, 2.0))
        y_S, y_H, y_Ht = rng.uniform(0.5, 1.8, 3)

        H_L = np.zeros((4, 4), dtype=np.complex128); H_L[2:4, 2:4] = v_L * e2
        H_R = np.zeros((4, 4), dtype=np.complex128); H_R[0:2, 0:2] = v_R * e2
        Ht_L = _hodge_dual_su4(H_L)   # automatically diag(+v_L e2, 0)!
        Ht_R = _hodge_dual_su4(H_R)   # automatically diag(0, +v_R e2)!

        add_dirac_block(0, 4, (y_S * v_SC) * I4)
        add_majorana_skew_block(8, y_Ht * Ht_L)     # lifts 2_L (8..9), leaves s_L (10..11)
        add_majorana_skew_block(12, y_H * H_L)      # lifts sbar_L (14..15), leaves 2bar_L (12..13)
        add_majorana_skew_block(16, y_Ht * Ht_R)    # lifts s_R (18..19), leaves 2_R (16..17)
        add_majorana_skew_block(20, y_H * H_R)      # lifts 2bar_R (20..21), leaves sbar_R (22..23)
        add_dirac_block(8, 20, y_sig * Sigma_LR.conj())  # pairs s_L (10..11) with sbar_R (22..23)

        if fixture in ("M4a_global_Z8_cross_singlet_O1", "M4a_global_Z8_cross_singlet_1e3"):
            scale = 1.0 if fixture.endswith("_O1") else 1e-3
            y_Sp = scale * float(rng.uniform(0.5, 1.8))
            y_Spp = scale * float(rng.uniform(0.5, 1.8))
            # Z_3-invariant cyclic cross-node singlet Yukawas evaluated at <S_C> = v_SC, <S_L>=<S_R>=0:
            #   y_S' * (S_C Psibar_L Psi_L + S_L Psibar_R Psi_R + S_R Psibar_C Psi_C)
            # + y_S'' * (S_C Psibar_R Psi_R + S_L Psibar_C Psi_C + S_R Psibar_L Psi_L)
            add_dirac_block(8, 12, (y_Sp * v_SC) * I4)
            add_dirac_block(16, 20, (y_Spp * v_SC) * I4)
    else:
        raise ValueError(fixture)

    return M, info


def compute_part_a1_mass_kernel_kill_gate() -> dict[str, Any]:
    """Exhaustive 24 x 24 skew-symmetric SVD & irrep-kernel decomposition across 100 generic draws."""
    rng = np.random.default_rng(20261011)
    n_trials = 100

    # Irrep projectors on the 24-flavor space under SU(4)_C x SU(2)_L x SU(2)_R:
    sectors = {
        "colored_4C_4barC": list(range(0, 8)),
        "2L_in_PsiL": [8, 9],
        "sL_in_PsiL": [10, 11],
        "2barL_in_PsibarL": [12, 13],
        "sbarL_in_PsibarL": [14, 15],
        "2R_in_PsiR": [16, 17],
        "sR_in_PsiR": [18, 19],
        "2barR_in_PsibarR": [20, 21],
        "sbarR_in_PsibarR": [22, 23],
    }

    fixtures = [
        ("M1_minimal_M0_nonzero", False),
        ("M1_minimal_M0_zero", False),
        ("M2_adjoint15_generic", False),
        ("M2_adjoint15_finetuned", True),
        ("M3_unrestricted_real_6i", False),
        ("M4a_global_Z8_cross_singlet_O1", False),
        ("M4a_global_Z8_cross_singlet_1e3", False),
        ("M4b_nodewise_Z8cubed_6i_Si_Sigma", False),
    ]

    results_by_fixture: dict[str, Any] = {}
    for fname, ft_flag in fixtures:
        ranks = []
        null_dims = []
        max_skew_err = 0.0
        min_nonzero_sv = float("inf")
        max_zero_sv = 0.0
        sector_null_weights = {s: [] for s in sectors}
        exact_4ew_hits = 0

        for _ in range(n_trials):
            M, _ = _build_su4_cubed_mass_matrix(fname, rng, fine_tune_adj=ft_flag)
            skew_err = float(np.max(np.abs(M + M.T)))
            max_skew_err = max(max_skew_err, skew_err)
            _, svals, vh = np.linalg.svd(M)
            tol = 1e-10 * max(1.0, float(svals[0]))
            nz = svals > tol
            rk = int(np.sum(nz))
            nd = 24 - rk
            ranks.append(rk)
            null_dims.append(nd)
            if rk > 0:
                min_nonzero_sv = min(min_nonzero_sv, float(svals[rk - 1]))
            if nd > 0:
                max_zero_sv = max(max_zero_sv, float(svals[rk]))
                null_basis = vh[rk:, :].conj().T  # 24 x nd orthonormal columns
                P_ker = null_basis @ null_basis.conj().T
                w_sec = {}
                for sname, idxs in sectors.items():
                    wt = float(np.real(np.trace(P_ker[np.ix_(idxs, idxs)])))
                    sector_null_weights[sname].append(wt)
                    w_sec[sname] = wt
                # Check if kernel is EXACTLY 1 copy of (1,2_L,1;4_h) + 1 copy of (1,1,2_R;4_h) (total dim 4!)
                n_2L_tot = w_sec["2L_in_PsiL"] + w_sec["2barL_in_PsibarL"]
                n_2R_tot = w_sec["2R_in_PsiR"] + w_sec["2barR_in_PsibarR"]
                n_other = nd - n_2L_tot - n_2R_tot
                if (
                    nd == 4
                    and abs(n_2L_tot - 2.0) < 1e-9
                    and abs(n_2R_tot - 2.0) < 1e-9
                    and abs(n_other) < 1e-9
                ):
                    exact_4ew_hits += 1
            else:
                for sname in sectors:
                    sector_null_weights[sname].append(0.0)

        results_by_fixture[fname] = {
            "n_trials": n_trials,
            "unique_ranks": sorted(set(ranks)),
            "unique_kernel_dims": sorted(set(null_dims)),
            "exact_4EW_kernel_hits": exact_4ew_hits,
            "exact_4EW_hit_rate": exact_4ew_hits / float(n_trials),
            "max_skew_symmetry_err": max_skew_err,
            "min_nonzero_singular_val": min_nonzero_sv if min_nonzero_sv < float("inf") else None,
            "max_zero_singular_val": max_zero_sv,
            "mean_kernel_sector_dims": {s: float(np.mean(v)) for s, v in sector_null_weights.items()},
        }

    # Discrete node-wise (Z_N)_C x (Z_N)_L x (Z_N)_R rtimes Z_3 selection & mixed-anomaly audit
    # Per-node hyperfermions (4_i + 4bar_i; 4_h) carry q_i = +1 (8 Sp(4)_h fundamentals per node):
    #   2 * A((Z_N)_i x SU(4)_i^2) = 2 * [4_h_dim * (T(4)+T(4bar)) * 1] = 8
    #   2 * A((Z_N)_i x Sp(4)_h^2) = 2 * [8 * T(4_h) * 1] = 8
    # Forbidden operators: M_0 (+2), H_i^* (+4), cross-node S_C Psibar_L Psi_L (-2, +2, 0), Sigma_LR Psibar_L Psi_R (+2, +2, 0).
    zn_audit = {}
    for N_z in (2, 4, 6, 8, 16):
        forbids_M0 = (2 % N_z != 0)
        forbids_Hstar = (4 % N_z != 0)
        forbids_cross_singlet = (2 % N_z != 0)
        anom_su4_free = (8 % N_z == 0)
        anom_sp4_per_node_free = (8 % N_z == 0)
        zn_audit[f"Z_{N_z}_cubed"] = {
            "forbids_bare_M0": forbids_M0,
            "forbids_conjugate_Hstar_and_Sigma": forbids_Hstar,
            "forbids_cross_node_singlet_Yukawas": forbids_cross_singlet,
            "anomaly_free_SU4_i_sq": anom_su4_free,
            "anomaly_free_Sp4_h_sq_per_node": anom_sp4_per_node_free,
            "all_conditions_satisfied": bool(
                forbids_M0 and forbids_Hstar and forbids_cross_singlet
                and anom_su4_free and anom_sp4_per_node_free
            ),
        }

    # Explicit Hodge dual involution verification
    e2 = _eps2()
    HL_test = np.zeros((4, 4), dtype=np.complex128); HL_test[2:4, 2:4] = e2
    Ht_test = _hodge_dual_su4(HL_test)
    expected_Ht = np.zeros((4, 4), dtype=np.complex128); expected_Ht[0:2, 0:2] = e2
    hodge_err = float(np.max(np.abs(Ht_test - expected_Ht)))

    return {
        "fixtures": results_by_fixture,
        "discrete_ZN_cubed_selection_and_anomaly_audit": zn_audit,
        "hodge_dual_block_swap_err": hodge_err,
        "kill_gate_summary": {
            "M1_minimal_falsified": (
                results_by_fixture["M1_minimal_M0_nonzero"]["exact_4EW_kernel_hits"] == 0
                and results_by_fixture["M1_minimal_M0_zero"]["exact_4EW_kernel_hits"] == 0
            ),
            "M2_adjoint15_doubling_nogo": (
                results_by_fixture["M2_adjoint15_generic"]["exact_4EW_kernel_hits"] == 0
                and results_by_fixture["M2_adjoint15_finetuned"]["exact_4EW_kernel_hits"] == 0
                and results_by_fixture["M2_adjoint15_finetuned"]["unique_kernel_dims"] == [8]
            ),
            "M3_unrestricted_6i_falsified": (
                results_by_fixture["M3_unrestricted_real_6i"]["exact_4EW_kernel_hits"] == 0
            ),
            "M4a_single_global_Z8_falsified_by_cross_singlets": (
                results_by_fixture["M4a_global_Z8_cross_singlet_O1"]["unique_ranks"] == [24]
                and results_by_fixture["M4a_global_Z8_cross_singlet_1e3"]["unique_ranks"] == [24]
                and results_by_fixture["M4a_global_Z8_cross_singlet_1e3"]["exact_4EW_kernel_hits"] == 0
            ),
            "M4b_nodewise_Z8cubed_6i_realized_100pct": (
                results_by_fixture["M4b_nodewise_Z8cubed_6i_Si_Sigma"]["exact_4EW_kernel_hits"] == n_trials
                and zn_audit["Z_8_cubed"]["all_conditions_satisfied"]
                and (not zn_audit["Z_4_cubed"]["all_conditions_satisfied"])
            ),
            "remaining_open_obligations_for_M4b": [
                "Prove scalar potential V(S_i, H_i, Sigma_ij, Phi_i) naturally stabilizes Z_3-breaking corner <S_C>!=0, <S_L>=<S_R>=0 and <H_C>=0, <H_L>=diag(0, v_L eps2), <H_R>=diag(v_R eps2, 0).",
                "Complete the chiral-generation exotic mass sector (e.g. G_LR G_LR bilinear has no single-scalar renormalizable invariant in the minimal listed field set and requires explicit higher-dim or additional scalar completion).",
                "Verify (Z_8)^3 charge assignment on chiral generations preserves full anomaly cancellation and forbids rapid dim-6 baryon decay.",
            ],
        },
    }


# ---------------------------------------------------------------------------
# PART A2 — Exact Rational 1L/2L Betas, Trinification Center-Parity & RG Court
# ---------------------------------------------------------------------------
def _su4_rep(rep: str) -> tuple[Fraction, Fraction, Fraction]:
    if rep == "1":
        return (Fraction(1), Fraction(0), Fraction(0))
    if rep in ("4", "4bar"):
        return (Fraction(4), Fraction(1, 2), Fraction(15, 8))
    if rep == "6":
        return (Fraction(6), Fraction(1), Fraction(5, 2))
    if rep == "15":
        return (Fraction(15), Fraction(4), Fraction(4))
    raise ValueError(rep)


def _sp4_rep(rep: str) -> tuple[Fraction, Fraction, Fraction]:
    if rep == "1":
        return (Fraction(1), Fraction(0), Fraction(0))
    if rep == "4":
        return (Fraction(4), Fraction(1, 2), Fraction(5, 4))
    if rep == "5":
        return (Fraction(5), Fraction(1), Fraction(2))
    if rep == "10":
        return (Fraction(10), Fraction(3), Fraction(3))
    raise ValueError(rep)


def _su3_rep(rep: str) -> tuple[Fraction, Fraction, Fraction]:
    if rep == "1":
        return (Fraction(1), Fraction(0), Fraction(0))
    if rep in ("3", "3bar"):
        return (Fraction(3), Fraction(1, 2), Fraction(4, 3))
    if rep == "8":
        return (Fraction(8), Fraction(3), Fraction(3))
    raise ValueError(rep)


def _make_field(name: str, kind: str, mult: int, reps: list[tuple[Fraction, Fraction, Fraction]], exp100a_mod):
    return exp100a_mod.FieldRep(
        name=name, kind=kind, mult=Fraction(mult),
        dims=tuple(r[0] for r in reps),
        Ts=tuple(r[1] for r in reps),
        C2s=tuple(r[2] for r in reps),
    )


def _integrate_coupled_rg_down(
    A_init: np.ndarray,
    b: np.ndarray,
    B: np.ndarray,
    t_span: float,
    stop_alpha_val: float | None = None,
    stop_idx: int | None = None,
    top_yukawa_fn=None,
    d_t: np.ndarray | None = None,
) -> dict[str, Any]:
    """Exact 2-loop coupled downward RG: dA_i/dt = b_i/(2pi) + (1/(8pi^2)) sum_j B_ij / A_j (- d_{t,i} y_t^2 / (32 pi^3))."""
    b_arr = np.asarray(b, dtype=np.float64)
    B_arr = np.asarray(B, dtype=np.float64)
    A0 = np.asarray(A_init, dtype=np.float64)

    def rhs(t: float, y: np.ndarray) -> np.ndarray:
        safe_y = np.maximum(y, 1e-6)
        dy = b_arr / (2.0 * math.pi) + (B_arr @ (1.0 / safe_y)) / (8.0 * (math.pi ** 2))
        if top_yukawa_fn is not None and d_t is not None:
            yt = float(top_yukawa_fn(t))
            dy -= d_t * (yt ** 2) / (32.0 * (math.pi ** 3))
        return dy

    events = []
    if stop_alpha_val is not None and stop_idx is not None:
        target_A = 1.0 / stop_alpha_val

        def ev_stop(t: float, y: np.ndarray) -> float:
            return float(y[stop_idx] - target_A)

        ev_stop.terminal = True
        ev_stop.direction = -1
        events.append(ev_stop)

    sol = solve_ivp(
        rhs, (0.0, float(t_span)), A0,
        method="DOP853", rtol=1e-12, atol=1e-14,
        events=events if events else None,
    )
    hit = bool(events and len(sol.t_events[0]) > 0)
    t_end = float(sol.t_events[0][0]) if hit else float(sol.t[-1])
    A_end = np.asarray(sol.y_events[0][0] if hit else sol.y[:, -1], dtype=np.float64)
    return {"A_end": A_end, "t_end": t_end, "hit_event": hit, "success": bool(sol.success)}


def _build_blind_su4_stationary_anchors(exp100b_data: dict[str, Any]) -> list[dict[str, Any]]:
    """STRICTLY MEASUREMENT-INDEPENDENT (PDG-BLIND) stationary SU(4) anchor catalogue from EXP-LP-100B.
    Selects ALL cold Full5D unquenched SU(4) slabs with stationarity_status=='stationary_alive' and xi_geom <= N5,
    and matches each using the native 4D A_4 SU(4) plaquette calibration + 1-loop KK shift (ZERO PDG input!)."""
    cal = exp100b_data["parts"]["b0_native_su4_4d_plaq_calibration"]
    su4_interp = PchipInterpolator(np.asarray(cal["g0_sq_grid"], dtype=np.float64), np.asarray(cal["P_MC_grid"], dtype=np.float64))
    scans = exp100b_data["parts"]["b3_native_su4_su2_5d_mc_scans"]
    out = []
    for tag, r in sorted(scans.items()):
        if (
            r.get("group") == "SU(4)"
            and r.get("cold_start") is True
            and float(r.get("kappa_W", 0.0)) > 0.0
            and r.get("alignment_mode") == "Full5D"
            and r.get("stationarity_status") == "stationary_alive"
            and float(r.get("xi_geom", 99.0)) <= float(r.get("N5", 0))
        ):
            ia_bare = float(r["inv_alpha_bare"])
            N5 = int(r["N5"])
            g0sq = 4.0 * math.pi / ia_bare
            p4d = float(max(0.1, min(1.0, float(su4_interp(min(g0sq, 0.80))))))
            ia_4d_cal = p4d * ia_bare
            d_kk_100b = (7.0 * 4.0 / (8.0 * math.pi)) * math.log(float(N5))
            ia_uv_100b = ia_4d_cal + d_kk_100b
            ia_mf_5d = ia_bare * float(r["P_h_mean"])
            out.append({
                "tag": tag, "N5": N5, "xi_geom": float(r["xi_geom"]),
                "A_bare": ia_bare, "P_4D_cal": p4d, "A_4D_cal": ia_4d_cal,
                "Delta_A_KK_100B": d_kk_100b, "A_UV_100B_scheme": ia_uv_100b,
                "P_5D_mean": float(r["P_h_mean"]), "A_MF_5D_direct": ia_mf_5d,
            })
    return out


def compute_part_a2_betas_trinification_and_rg(exp100a_mod, exp100b_mod, exp100b_data: dict[str, Any]) -> dict[str, Any]:
    beta_fn = exp100a_mod.compute_exact_2loop_betas

    # --- 1. Exhaustive Canonical Trinification SU(3)^3 Center-Parity Verification (up to tensor rank 6) ---
    factor_weights = {
        "3C": [(0, 0)], "3bC": [(0, 0)],
        "3L": [(-1, 1), (-1, -1), (2, 0)], "3bL": [(1, -1), (1, 1), (-2, 0)],
        "3R": [(2, 0), (-4, 0)], "3bR": [(-2, 0), (4, 0)],
    }
    reachable_by_rank = {0: {(0, 0)}}
    all_reachable = {(0, 0)}
    for rk in range(1, 7):
        nxt = set()
        for (y6, tm) in reachable_by_rank[rk - 1]:
            for wlist in factor_weights.values():
                for (dy6, dtm) in wlist:
                    nxt.add((y6 + dy6, tm + dtm))
        reachable_by_rank[rk] = nxt
        all_reachable |= nxt

    parity_violations = [w for w in all_reachable if (w[0] - w[1]) % 2 != 0]
    custodial_targets = {"(1,2,0)": (0, 1), "(1,1,+1/2)": (3, 0), "(1,1,-1/2)": (-3, 0)}
    custodial_present = {k: (v in all_reachable) for k, v in custodial_targets.items()}

    # --- 2. Exact Rational 1L/2L Betas for Trinification Fixtures ---
    C_trin3 = (Fraction(3), Fraction(3), Fraction(3))
    C_trin4 = (Fraction(3), Fraction(3), Fraction(3), Fraction(3))  # C_2(Sp(4)) = 3

    def trin_27_weyl(mult: int, sp4_r: str | None = None):
        extra = [_sp4_rep(sp4_r)] if sp4_r is not None else []
        return [
            _make_field("QL", "weyl", mult, [_su3_rep("3"), _su3_rep("3bar"), _su3_rep("1")] + extra, exp100a_mod),
            _make_field("LR", "weyl", mult, [_su3_rep("1"), _su3_rep("3"), _su3_rep("3bar")] + extra, exp100a_mod),
            _make_field("RC", "weyl", mult, [_su3_rep("3bar"), _su3_rep("1"), _su3_rep("3")] + extra, exp100a_mod),
        ]

    def trin_27_scalar(mult: int, sp4_r: str | None = None):
        extra = [_sp4_rep(sp4_r)] if sp4_r is not None else []
        return [
            _make_field("H_CL", "complex_scalar", mult, [_su3_rep("3"), _su3_rep("3bar"), _su3_rep("1")] + extra, exp100a_mod),
            _make_field("H_LR", "complex_scalar", mult, [_su3_rep("1"), _su3_rep("3"), _su3_rep("3bar")] + extra, exp100a_mod),
            _make_field("H_RC", "complex_scalar", mult, [_su3_rep("3bar"), _su3_rep("1"), _su3_rep("3")] + extra, exp100a_mod),
        ]

    b_t3g, B_t3g = beta_fn(C_trin3, trin_27_weyl(3))
    b_t3g2h, B_t3g2h = beta_fn(C_trin3, trin_27_weyl(3) + trin_27_scalar(2))

    # Trinification + vectorlike (3_i + 3bar_i; 4_h) + 2 scalar 27s
    f_trin_vf = trin_27_weyl(3, "1") + trin_27_scalar(2, "1") + [
        _make_field("PsiC", "weyl", 2, [_su3_rep("3"), _su3_rep("1"), _su3_rep("1"), _sp4_rep("4")], exp100a_mod),
        _make_field("PsiL", "weyl", 2, [_su3_rep("1"), _su3_rep("3"), _su3_rep("1"), _sp4_rep("4")], exp100a_mod),
        _make_field("PsiR", "weyl", 2, [_su3_rep("1"), _su3_rep("1"), _su3_rep("3"), _sp4_rep("4")], exp100a_mod),
    ]
    b_tvf, B_tvf = beta_fn(C_trin4, f_trin_vf)

    # Trinification + (27; 4_h) + (1; 4_h)
    f_trin_27_4h = trin_27_weyl(3, "1") + trin_27_scalar(2, "1") + trin_27_weyl(1, "4") + [
        _make_field("Sing4h", "weyl", 1, [_su3_rep("1"), _su3_rep("1"), _su3_rep("1"), _sp4_rep("4")], exp100a_mod)
    ]
    b_t27_4h, B_t27_4h = beta_fn(C_trin4, f_trin_27_4h)

    # Trinification + (27; 5_h) negative control (SU(5)/SO(5) real hyperfermions)
    f_trin_27_5h = trin_27_weyl(3, "1") + trin_27_scalar(2, "1") + trin_27_weyl(1, "5")
    b_t27_5h, B_t27_5h = beta_fn(C_trin4, f_trin_27_5h)

    # IR negative control for SU(5)/SO(5): SM 3g (NO elem Higgs) + (1,2,+-1/2;5_h) + (1,1,0;5_h)
    # 4-gauge order: (U(1)_Y, SU(2)_L, SU(3)_C, Sp(4)_h)
    C_sm_sp4 = (Fraction(0), Fraction(2), Fraction(3), Fraction(3))
    sm3g_noH = [
        _make_field("Q", "weyl", 3, [exp100a_mod._u1_gut(Fraction(1, 6)), exp100a_mod._su2("2"), _su3_rep("3"), _sp4_rep("1")], exp100a_mod),
        _make_field("u", "weyl", 3, [exp100a_mod._u1_gut(Fraction(-2, 3)), exp100a_mod._su2("1"), _su3_rep("3bar"), _sp4_rep("1")], exp100a_mod),
        _make_field("d", "weyl", 3, [exp100a_mod._u1_gut(Fraction(1, 3)), exp100a_mod._su2("1"), _su3_rep("3bar"), _sp4_rep("1")], exp100a_mod),
        _make_field("L", "weyl", 3, [exp100a_mod._u1_gut(Fraction(-1, 2)), exp100a_mod._su2("2"), _su3_rep("1"), _sp4_rep("1")], exp100a_mod),
        _make_field("e", "weyl", 3, [exp100a_mod._u1_gut(Fraction(1, 1)), exp100a_mod._su2("1"), _su3_rep("1"), _sp4_rep("1")], exp100a_mod),
    ]
    hc_5h_light = [
        _make_field("chi_p", "weyl", 1, [exp100a_mod._u1_gut(Fraction(1, 2)), exp100a_mod._su2("2"), _su3_rep("1"), _sp4_rep("5")], exp100a_mod),
        _make_field("chi_m", "weyl", 1, [exp100a_mod._u1_gut(Fraction(-1, 2)), exp100a_mod._su2("2"), _su3_rep("1"), _sp4_rep("5")], exp100a_mod),
        _make_field("chi_0", "weyl", 1, [exp100a_mod._u1_gut(Fraction(0)), exp100a_mod._su2("1"), _su3_rep("1"), _sp4_rep("5")], exp100a_mod),
    ]
    b_5h_ir, B_5h_ir = beta_fn(C_sm_sp4, sm3g_noH + hc_5h_light)

    # Replay SU(5)/SO(5) negative control from equal anchor A_U = 38.654054178
    A_anchor = 38.65405417795078
    r_5h_hc = _integrate_coupled_rg_down(
        np.array([A_anchor, A_anchor, A_anchor, A_anchor]),
        np.array([float(x) for x in b_5h_ir]),
        np.array([[float(x) for x in row] for row in B_5h_ir]),
        t_span=60.0, stop_alpha_val=1.0, stop_idx=3,
    )
    # Below Sp(4) confinement: SM + 1 composite Higgs doublet!
    sm_1H = sm3g_noH + [
        _make_field("H_comp", "complex_scalar", 1, [exp100a_mod._u1_gut(Fraction(1, 2)), exp100a_mod._su2("2"), _su3_rep("1"), _sp4_rep("1")], exp100a_mod)
    ]
    b_sm1H, B_sm1H = beta_fn(C_sm_sp4, sm_1H)
    r_5h_sm = _integrate_coupled_rg_down(
        r_5h_hc["A_end"][:3],
        np.array([float(x) for x in b_sm1H[:3]]),
        np.array([[float(B_sm1H[i][j]) for j in range(3)] for i in range(3)]),
        t_span=10.0, stop_alpha_val=1.0, stop_idx=2,
    )

    # --- 3. Exact Rational 1L/2L Betas for Cyclic SU(4)^3 x Sp(4)_h (M1 Minimal & M4 Z_8-Extended!) ---
    C_su4_4 = (Fraction(4), Fraction(4), Fraction(4), Fraction(3))
    f_su4_m1 = [
        # 3 chiral bifundamental generations
        _make_field("G_CL", "weyl", 3, [_su4_rep("4"), _su4_rep("4bar"), _su4_rep("1"), _sp4_rep("1")], exp100a_mod),
        _make_field("G_LR", "weyl", 3, [_su4_rep("1"), _su4_rep("4"), _su4_rep("4bar"), _sp4_rep("1")], exp100a_mod),
        _make_field("G_RC", "weyl", 3, [_su4_rep("4bar"), _su4_rep("1"), _su4_rep("4"), _sp4_rep("1")], exp100a_mod),
        # 1 vectorlike hyperfermion orbit (4_i + 4bar_i; 4_h)
        _make_field("PsiC", "weyl", 2, [_su4_rep("4"), _su4_rep("1"), _su4_rep("1"), _sp4_rep("4")], exp100a_mod),
        _make_field("PsiL", "weyl", 2, [_su4_rep("1"), _su4_rep("4"), _su4_rep("1"), _sp4_rep("4")], exp100a_mod),
        _make_field("PsiR", "weyl", 2, [_su4_rep("1"), _su4_rep("1"), _su4_rep("4"), _sp4_rep("4")], exp100a_mod),
        # 2 complex fundamental scalar orbits
        _make_field("PhiC", "complex_scalar", 2, [_su4_rep("4"), _su4_rep("1"), _su4_rep("1"), _sp4_rep("1")], exp100a_mod),
        _make_field("PhiL", "complex_scalar", 2, [_su4_rep("1"), _su4_rep("4"), _su4_rep("1"), _sp4_rep("1")], exp100a_mod),
        _make_field("PhiR", "complex_scalar", 2, [_su4_rep("1"), _su4_rep("1"), _su4_rep("4"), _sp4_rep("1")], exp100a_mod),
        # 1 complex cyclic bifundamental scalar orbit
        _make_field("SigCL", "complex_scalar", 1, [_su4_rep("4"), _su4_rep("4bar"), _su4_rep("1"), _sp4_rep("1")], exp100a_mod),
        _make_field("SigLR", "complex_scalar", 1, [_su4_rep("1"), _su4_rep("4"), _su4_rep("4bar"), _sp4_rep("1")], exp100a_mod),
        _make_field("SigRC", "complex_scalar", 1, [_su4_rep("4bar"), _su4_rep("1"), _su4_rep("4"), _sp4_rep("1")], exp100a_mod),
    ]
    b_su4_m1, B_su4_m1 = beta_fn(C_su4_4, f_su4_m1)

    # M4 Z_8-extended fixture: adds 1 complex antisymmetric 6_i scalar orbit (+ gauge singlets S_i, zero gauge beta)
    f_su4_m4 = f_su4_m1 + [
        _make_field("HC_6", "complex_scalar", 1, [_su4_rep("6"), _su4_rep("1"), _su4_rep("1"), _sp4_rep("1")], exp100a_mod),
        _make_field("HL_6", "complex_scalar", 1, [_su4_rep("1"), _su4_rep("6"), _su4_rep("1"), _sp4_rep("1")], exp100a_mod),
        _make_field("HR_6", "complex_scalar", 1, [_su4_rep("1"), _su4_rep("1"), _su4_rep("6"), _sp4_rep("1")], exp100a_mod),
    ]
    b_su4_m4, B_su4_m4 = beta_fn(C_su4_4, f_su4_m4)

    # Check exact UV 2-loop effective beta sign at A = 38.654 for both M1 and M4
    def uv_2l_eff_beta(b_l, B_m, A_val):
        return [
            float(b_l[i]) + sum(float(B_m[i][j]) for j in range(len(b_l))) / (4.0 * math.pi * A_val)
            for i in range(len(b_l))
        ]

    # Exact verification against Astra's rational matrix for SU(4)^3 M1
    astra_b_ok = (b_su4_m1 == [Fraction(-7, 3), Fraction(-7, 3), Fraction(-7, 3), Fraction(-3, 1)])
    astra_B_ok = (
        B_su4_m1[0][0] == Fraction(857, 6)
        and B_su4_m1[0][1] == Fraction(75, 2)
        and B_su4_m1[0][3] == Fraction(10, 1)
        and B_su4_m1[3][0] == Fraction(15, 1)
        and B_su4_m1[3][3] == Fraction(48, 1)
    )

    # --- 4. Rank #2 Candidate SU(4)_C x SU(4)_W x| Z_2 Structural Anomaly & Chirality Audit ---
    # Under SU(4)_C x SU(4)_W -> SU(4)_C x SU(2)_L x SU(2)_R x U(1)_W:
    #   4_W -> (2_L, 1)_{+1} + (1, 2_R)_{-1}
    #   A single bifundamental Weyl (4_C, 4bar_W) contains (4_C, 2_L, 1)_{-1} + (4_C, 1, 2_R)_{+1}
    #   Wait: in Pati-Salam, the right-handed quarks/leptons are in (4bar_C, 1, 2_R), NOT (4_C, 1, 2_R)!
    #   Even worse: (4_C, 4bar_W) has cubic anomaly A(SU(4)_C^3) = +4 != 0, A(SU(4)_W^3) = -4 != 0!
    #   Canceling it with (4bar_C, 4_W) makes the 4D spectrum strictly VECTORLIKE (non-chiral!),
    #   requiring 5D orbifold chiral projection on the boundaries (which explicitly breaks Z_2 /
    #   introduces U(1)_W anomaly inflow & boundary kinetic splitting!).
    su4_x_su4_audit = {
        "group": "[SU(4)_C x SU(4)_W] x| Z_2",
        "index1_subgroup": "SU(4)_W -> SU(2)_L x SU(2)_R x U(1)_W via 4_W -> (2_L, 1)_{+1} + (1, 2_R)_{-1}",
        "extra_abelian_boson": "U(1)_W (must be broken/projected at M_break; otherwise adds massless Z' boson)",
        "bifundamental_chirality_mismatch": (
            "(4_C, 4bar_W) decomposes to (4_C, 2_L, 1)_{-1} + (4_C, 1, 2_R)_{+1}, NOT Pati-Salam "
            "(4_C, 2_L, 1) + (4bar_C, 1, 2_R)! It also carries nonzero cubic anomalies A(SU(4)_C^3)=+4, A(SU(4)_W^3)=-4."
        ),
        "anomaly_canceled_4d_pair": "(4_C, 4bar_W) + (4bar_C, 4_W) is anomaly-free (A=0) but strictly VECTORLIKE in 4D!",
        "structural_verdict": "REQUIRES_5D_ORBIFOLD_CHIRAL_PROJECTION_AND_U1W_BREAKING",
    }

    # --- 5. Strictly Measurement-Independent Blind Anchor Catalogue RG + Conditional Anchor Diagnostic ---
    blind_anchors = _build_blind_su4_stationary_anchors(exp100b_data)
    hc_4h_light = [
        _make_field("chi_L", "weyl", 1, [exp100a_mod._u1_gut(Fraction(0)), exp100a_mod._su2("2"), _su3_rep("1"), _sp4_rep("4")], exp100a_mod),
        _make_field("chi_Rp", "weyl", 1, [exp100a_mod._u1_gut(Fraction(1, 2)), exp100a_mod._su2("1"), _su3_rep("1"), _sp4_rep("4")], exp100a_mod),
        _make_field("chi_Rm", "weyl", 1, [exp100a_mod._u1_gut(Fraction(-1, 2)), exp100a_mod._su2("1"), _su3_rep("1"), _sp4_rep("4")], exp100a_mod),
    ]
    b_sm_hc_ex, B_sm_hc_ex = beta_fn(C_sm_sp4, sm3g_noH + hc_4h_light)

    def _run_cyclic_clean_rg_on_anchor(anchor_val: float, fixture_name: str, b_uv, B_uv, t_break: float) -> dict[str, Any]:
        if t_break > 0.0:
            r_uv = _integrate_coupled_rg_down(
                np.array([anchor_val, anchor_val, anchor_val, anchor_val]),
                np.array([float(x) for x in b_uv]),
                np.array([[float(x) for x in row] for row in B_uv]),
                t_span=t_break,
            )
            A_brk = r_uv["A_end"]
        else:
            A_brk = np.array([anchor_val, anchor_val, anchor_val, anchor_val], dtype=np.float64)
        A1_brk = 0.6 * A_brk[2] + 0.4 * A_brk[0]
        A2_brk = A_brk[1]
        A3_brk = A_brk[0]
        Ahc_brk = A_brk[3]
        r_hc = _integrate_coupled_rg_down(
            np.array([A1_brk, A2_brk, A3_brk, Ahc_brk]),
            np.array([float(x) for x in b_sm_hc_ex]),
            np.array([[float(x) for x in row] for row in B_sm_hc_ex]),
            t_span=60.0, stop_alpha_val=1.0, stop_idx=3,
        )
        r_sm = _integrate_coupled_rg_down(
            r_hc["A_end"][:3],
            np.array([float(x) for x in b_sm1H[:3]]),
            np.array([[float(B_sm1H[i][j]) for j in range(3)] for i in range(3)]),
            t_span=4.0,
        )
        return {
            "fixture": fixture_name,
            "A_UV_anchor": anchor_val,
            "t_break": t_break,
            "A_at_break_C_L_R_h": [float(x) for x in A_brk],
            "t_hc": float(r_hc["t_end"]),
            "t_3": 4.0,
            "A_IR_6f_clean": [float(x) for x in r_sm["A_end"]],
        }

    # Blind measurement-independent catalogue across ALL stationary cutoff-safe SU(4) slabs!
    blind_catalogue_rg_rows = []
    for anc in blind_anchors:
        for t_break in (0.0, 2.0):
            row = _run_cyclic_clean_rg_on_anchor(anc["A_UV_100B_scheme"], "M4b_Z8cubed_6i_betas", b_su4_m4, B_su4_m4, t_break)
            row["source_tag"] = anc["tag"]
            row["N5"] = anc["N5"]
            row["xi_geom"] = anc["xi_geom"]
            row["selection_provenance"] = "measurement_independent_all_stationary_cutoff_safe_SU4_slabs"
            blind_catalogue_rg_rows.append(row)

    # Conditional anchor replay rows (explicitly marked as inherited from EXP-LP-100B closest-to-PDG diagnostic!)
    cyclic_rg_rows = []
    for fixture_name, b_uv, B_uv in [("M1_minimal_betas", b_su4_m1, B_su4_m1), ("M4b_Z8cubed_6i_betas", b_su4_m4, B_su4_m4)]:
        for t_break in (0.0, 1.0, 2.0, 3.0):
            row = _run_cyclic_clean_rg_on_anchor(A_anchor, fixture_name, b_uv, B_uv, t_break)
            row["selection_provenance"] = "conditional_posthoc_selected_anchor_from_EXP_LP_100B_closest_diagnostic"
            cyclic_rg_rows.append(row)

    return {
        "trinification_center_parity_exhaustive_rank6": {
            "total_distinct_weights_rank_le_6": len(all_reachable),
            "parity_violations_found": len(parity_violations),
            "custodial_targets_present": custodial_present,
            "all_three_minimal_custodial_excluded": all(not v for v in custodial_present.values()),
        },
        "exact_rational_betas": {
            "trinification_3g_only": {"b": b_t3g, "B": B_t3g},
            "trinification_3g_2H": {"b": b_t3g2h, "B": B_t3g2h},
            "trinification_3g_2H_vecfund_4h": {"b": b_tvf, "B": B_tvf, "uv_2l_eff_at_38p65": uv_2l_eff_beta(b_tvf, B_tvf, A_anchor)},
            "trinification_3g_2H_27_4h_plus_1": {"b": b_t27_4h, "B": B_t27_4h},
            "trinification_3g_2H_27_5h_neg_control": {"b": b_t27_5h, "B": B_t27_5h},
            "trinification_5h_IR_light": {"b": b_5h_ir, "B": B_5h_ir},
            "cyclic_SU4_cubed_M1_minimal": {
                "b": b_su4_m1, "B": B_su4_m1,
                "matches_astra_exact": bool(astra_b_ok and astra_B_ok),
                "uv_2l_eff_at_38p65": uv_2l_eff_beta(b_su4_m1, B_su4_m1, A_anchor),
                "all_2l_af_at_38p65": all(v < 0.0 for v in uv_2l_eff_beta(b_su4_m1, B_su4_m1, A_anchor)),
            },
            "cyclic_SU4_cubed_M4_Z8_6i": {
                "b": b_su4_m4, "B": B_su4_m4,
                "uv_2l_eff_at_38p65": uv_2l_eff_beta(b_su4_m4, B_su4_m4, A_anchor),
                "all_2l_af_at_38p65": all(v < 0.0 for v in uv_2l_eff_beta(b_su4_m4, B_su4_m4, A_anchor)),
            },
            "SM_plus_4EW_Sp4h": {"b": b_sm_hc_ex, "B": B_sm_hc_ex},
            "SM_plus_1H": {"b": b_sm1H[:3], "B": [row[:3] for row in B_sm1H[:3]]},
        },
        "trinification_5h_negative_control_replay": {
            "A_anchor": A_anchor,
            "t_hc_confinement": float(r_5h_hc["t_end"]),
            "t_alpha_s_hits_1_after_hc": float(r_5h_sm["t_end"]),
            "hits_alpha_s_1_before_t3_eq_3": bool(r_5h_sm["hit_event"] and r_5h_sm["t_end"] < 3.0),
        },
        "trinification_3DL_exotic_squeeze": {
            "delta_b_3DL": [2, 2, 2],
            "delta_AU_per_decade": -2.0 * math.log(10.0) / (2.0 * math.pi),
            "delta_AU_3_decades": -2.0 * math.log(1e3) / (2.0 * math.pi),
        },
        "rank2_su4C_x_su4W_audit": su4_x_su4_audit,
        "blind_su4_stationary_anchors": blind_anchors,
        "cyclic_SU4_cubed_blind_stationary_catalogue_rg": blind_catalogue_rg_rows,
        "cyclic_SU4_cubed_conditional_anchor_rg_rows": cyclic_rg_rows,
    }


# ---------------------------------------------------------------------------
# PART A3 — SU(4) N_5 = 7 Precision Closure & Systematics Court
# ---------------------------------------------------------------------------
def _clean_sm_4ew_rg_run(
    A_uv_1234: tuple[float, float, float, float],
    t_3: float,
    b_sm_hc: np.ndarray, B_sm_hc: np.ndarray,
    b_sm1H: np.ndarray, B_sm1H: np.ndarray,
    y_t_MZ: float | None = None,
) -> dict[str, Any]:
    """Strictly PDG-blind 2-loop coupled downward RG from (A_1, A_2, A_3, A_hc) at M_break -> M_Z."""
    r_hc = _integrate_coupled_rg_down(
        np.array(A_uv_1234, dtype=np.float64),
        b_sm_hc, B_sm_hc, t_span=60.0, stop_alpha_val=1.0, stop_idx=3,
    )
    # Optional 2-loop top-Yukawa sensitivity (explicitly external SM sensitivity when y_t_MZ is not None!)
    yt_fn = None
    d_t = None
    if y_t_MZ is not None:
        # Evolve y_t upward from M_Z (t_down = t_3) to Lambda_IR (t_down = 0) at 1-loop with SM couplings
        # Run first pass without y_t to get gauge trajectory A_i(t), then integrate 1-loop y_t upward
        r_tmp = _integrate_coupled_rg_down(r_hc["A_end"][:3], b_sm1H, B_sm1H, t_span=t_3)
        # 1-loop RGE: dy_t/d(ln mu) = (y_t / 16pi^2) * [ (9/2) y_t^2 - 8 g_3^2 - (9/4) g_2^2 - (17/20) g_1^2 ]
        # As a function of downward time tau in [0, t_3], ln mu = ln M_Z + (t_3 - tau)
        A_ir0 = r_hc["A_end"][:3]
        A_mz0 = r_tmp["A_end"]

        def yt_up_rhs(u: float, y: np.ndarray) -> np.ndarray:
            # u = ln(mu/M_Z) in [0, t_3]; linear interpolation of A_i(u) is <1e-4 accurate for 1-loop y_t
            frac = u / max(t_3, 1e-12)
            Ai = (1.0 - frac) * A_mz0 + frac * A_ir0
            g1sq = 4.0 * math.pi / Ai[0]
            g2sq = 4.0 * math.pi / Ai[1]
            g3sq = 4.0 * math.pi / Ai[2]
            yt = float(y[0])
            return np.array([(yt / (16.0 * math.pi ** 2)) * (4.5 * yt ** 2 - 8.0 * g3sq - 2.25 * g2sq - 0.85 * g1sq)])

        sol_yt = solve_ivp(yt_up_rhs, (0.0, t_3), [float(y_t_MZ)], method="DOP853", rtol=1e-11, atol=1e-13, dense_output=True)
        yt_fn = lambda tau: float(sol_yt.sol(max(0.0, min(t_3, t_3 - tau)))[0])
        d_t = np.array([17.0 / 10.0, 3.0 / 2.0, 2.0], dtype=np.float64)

    r_sm = _integrate_coupled_rg_down(
        r_hc["A_end"][:3], b_sm1H, B_sm1H, t_span=t_3,
        top_yukawa_fn=yt_fn, d_t=d_t,
    )
    return {
        "A_uv_1234": [float(x) for x in A_uv_1234],
        "t_hc": float(r_hc["t_end"]),
        "t_3": float(t_3),
        "A_IR_6f_clean": [float(x) for x in r_sm["A_end"]],
    }


def compute_part_a3_precision_closure(
    exp071f_data: dict[str, Any],
    exp100b_data: dict[str, Any],
    exp073_mod,
    exp099a_mod,
    exp100a_mod,
    exp100b_mod,
    part_a2: dict[str, Any],
) -> dict[str, Any]:
    # Extract archived SU(4) N5=7, xi=6.0 living profile and PS_embedded_equal_AU receipt
    su4_rec = exp100b_data["parts"]["b3_native_su4_su2_5d_mc_scans"]["SU4_N7_xi6.0"]
    ps_ref = exp100b_data["parts"]["b3_patisalam_closest_diagnostic_by_arm"]["PS_embedded_equal_AU"]
    A_ref = float(ps_ref["A4_uv"])

    b_sm_hc = np.array([float(x) for x in part_a2["exact_rational_betas"]["SM_plus_4EW_Sp4h"]["b"]], dtype=np.float64)
    B_sm_hc = np.array([[float(x) for x in row] for row in part_a2["exact_rational_betas"]["SM_plus_4EW_Sp4h"]["B"]], dtype=np.float64)
    b_sm1H = np.array([float(x) for x in part_a2["exact_rational_betas"]["SM_plus_1H"]["b"]], dtype=np.float64)
    B_sm1H = np.array([[float(x) for x in row] for row in part_a2["exact_rational_betas"]["SM_plus_1H"]["B"]], dtype=np.float64)

    # Use exp099a_mod's EXACT scheme_consistent_matching (same call as exp_lp100b line 1050!)
    def posthoc_exact_100b(A_6f_list: list[float], t_tot: float) -> dict[str, Any]:
        ext = PDG2024_EXTERNAL_BUNDLE
        mass_ratios = {k: ext[k] for k in ("m_e_over_MZ", "m_mu_over_MZ", "m_tau_over_MZ", "m_c_over_MZ", "m_b_over_MZ", "m_t_pole_over_MZ", "m_t_msbar_over_MZ")}
        m_had5 = exp099a_mod.scheme_consistent_matching(
            [float(A_6f_list[0]), float(A_6f_list[1]), float(A_6f_list[2])],
            mass_ratios,
            measured_delta_alpha_had5=ext["delta_alpha_had5_MZ"],
        )
        s2 = float(m_had5["s2_5f_PDG_Eq10p27"])
        als = float(m_had5["alpha_s_5f_top_decoupled"])
        a0 = float(m_had5["alpha_OS_inv_0_measured_had5_arm"])
        return {
            "sin2_thetaW_5f": s2, "alpha_s_5f": als, "inv_alpha_OS_0": a0,
            "err_s2": s2 - ext["sin2_thetaW_MSbar_MZ_5f"],
            "err_alpha_s": als - ext["alpha_s_MZ_5f"],
            "err_inv_alpha_0": a0 - ext["inv_alpha_OS_0"],
            "within_all3_tol": bool(
                abs(s2 - ext["sin2_thetaW_MSbar_MZ_5f"]) <= ext["sin2_thetaW_tol_theory"]
                and abs(als - ext["alpha_s_MZ_5f"]) <= ext["alpha_s_tol_theory"]
                and abs(a0 - ext["inv_alpha_OS_0"]) <= ext["inv_alpha_0_tol_theory"]
            ),
        }

    # (1) Exact replay of EXP-LP-100B baseline
    base_clean = _clean_sm_4ew_rg_run((A_ref, A_ref, A_ref, A_ref), 4.0, b_sm_hc, B_sm_hc, b_sm1H, B_sm1H)
    base_pdg = posthoc_exact_100b(base_clean["A_IR_6f_clean"], base_clean["t_hc"] + 4.0)
    replay_max_err = max(
        abs(base_pdg["sin2_thetaW_5f"] - float(ps_ref["external_posthoc"]["s2_5f_PDG_Eq10p27"])),
        abs(base_pdg["alpha_s_5f"] - float(ps_ref["external_posthoc"]["alpha_s_5f"])),
        abs(base_pdg["inv_alpha_OS_0"] - float(ps_ref["external_posthoc"]["alpha_OS_inv_0_H2_had5"])),
    )

    # (2) 2-loop Top Yukawa sensitivity below Lambda_IR (explicitly external SM sensitivity!)
    yt_clean = _clean_sm_4ew_rg_run(
        (A_ref, A_ref, A_ref, A_ref), 4.0, b_sm_hc, B_sm_hc, b_sm1H, B_sm1H,
        y_t_MZ=PDG2024_EXTERNAL_BUNDLE["y_t_MZ_external"],
    )
    yt_pdg = posthoc_exact_100b(yt_clean["A_IR_6f_clean"], yt_clean["t_hc"] + 4.0)

    # (3) Method 2A SU(4) 2-loop A_4 lattice residual extrapolated from exp_lp071f_results.json
    # EXPLICIT SCHEME RECONCILIATION (R1 P1-4):
    #   EXP-LP-100B's archived anchor A_ref = 38.654054178 is:
    #     A_4D_cal (= A_bare * P_4D_cal(g0^2=4pi/A_bare) = 36.486146)
    #   + Delta_A_KK_100B (= (7*4/(8*pi))*ln(7) = +2.167909) = 38.654054!
    #   By contrast, direct 5D boosted mean-field gives A_MF_5D = A_bare * P_5D_mean = 31.292249!
    #   We report Method 2A residual cleanly across ALL THREE reference denominators!
    cal_su4 = exp100b_data["parts"]["b0_native_su4_4d_plaq_calibration"]
    su4_interp = PchipInterpolator(np.asarray(cal_su4["g0_sq_grid"], dtype=np.float64), np.asarray(cal_su4["P_MC_grid"], dtype=np.float64))
    A_bare_su4 = float(su4_rec["inv_alpha_bare"])
    g0sq_su4 = 4.0 * math.pi / A_bare_su4
    P_4D_cal_su4 = float(su4_interp(min(g0sq_su4, 0.80)))
    A_4D_cal_su4 = P_4D_cal_su4 * A_bare_su4
    Delta_A_KK_100B = (7.0 * 4.0 / (8.0 * math.pi)) * math.log(7.0)
    reconcile_100b_err = abs((A_4D_cal_su4 + Delta_A_KK_100B) - A_ref)
    A_MF_5D_su4 = A_bare_su4 * float(su4_rec["P_h_mean"])

    p2_71 = exp071f_data["part2_two_loop_4diamond_matching"]
    su5_71 = p2_71["four_diamond_A4_2loop_by_group"]["SU(5)"]
    C2G_5 = 5.0
    r2_NT_A4_live = (
        float(su5_71["resid_beyond_MF_Method2A"])
        - float(su5_71["kappa1sq_Q"])
        - float(su5_71["two_b1_ln_qstar_C2Gsq"])
    ) / (C2G_5 ** 2)
    r2_NT_A4_se = float(su5_71["resid_beyond_MF_se"]) / (C2G_5 ** 2)
    two_b1_ln_q = float(su5_71["two_b1_ln_qstar_C2Gsq"]) / (C2G_5 ** 2)
    kappa1_A4 = 3.0 * math.sqrt(5.0) / 20.0
    Q_4 = (15.0 / 8.0 - 2.0) * (15.0 / 8.0 - 4.0 / 3.0)
    c2_res_su4 = (kappa1_A4 ** 2) * Q_4 + two_b1_ln_q * (4.0 ** 2) + r2_NT_A4_live * (4.0 ** 2)
    c2_res_su4_se = r2_NT_A4_se * (4.0 ** 2)
    # Primary denominator matching EXP-LP-100B's 4D-calibrated boosted coupling A_4D_cal = 36.486146
    # (note: Astra's -0.0728 uses 4*pi*c2_res/g_4D^2 = (4pi)^2*c2_res/A_bare = -0.07282; report ALL denominators explicitly!)
    dA4_bare_denom = -((4.0 * math.pi) ** 2) * c2_res_su4 / A_bare_su4
    dA4_bare_denom_se = ((4.0 * math.pi) ** 2) * c2_res_su4_se / A_bare_su4
    dA4_4dcal_denom = -((4.0 * math.pi) ** 2) * c2_res_su4 / A_4D_cal_su4
    dA4_4dcal_denom_se = ((4.0 * math.pi) ** 2) * c2_res_su4_se / A_4D_cal_su4
    dA4_5dmf_denom = -((4.0 * math.pi) ** 2) * c2_res_su4 / A_MF_5D_su4
    dA4_5dmf_denom_se = ((4.0 * math.pi) ** 2) * c2_res_su4_se / A_MF_5D_su4
    # Evaluate shared anchor and visible-only shifts using the 4D-calibrated denominator consistent with 100B!
    m2a_shared_clean = _clean_sm_4ew_rg_run((A_ref + dA4_4dcal_denom,) * 4, 4.0, b_sm_hc, B_sm_hc, b_sm1H, B_sm1H)
    m2a_shared_pdg = posthoc_exact_100b(m2a_shared_clean["A_IR_6f_clean"], m2a_shared_clean["t_hc"] + 4.0)
    m2a_vis_clean = _clean_sm_4ew_rg_run((A_ref + dA4_4dcal_denom, A_ref + dA4_4dcal_denom, A_ref + dA4_4dcal_denom, A_ref), 4.0, b_sm_hc, B_sm_hc, b_sm1H, B_sm1H)
    m2a_vis_pdg = posthoc_exact_100b(m2a_vis_clean["A_IR_6f_clean"], m2a_vis_clean["t_hc"] + 4.0)

    # (4) Exact Layered 5D Bloch Open-Minus-Periodic Boundary Shift & Isolated KK Diagnostic
    # HONEST R1 RECONCILIATION (P1-4): Do NOT claim double-counting cancellation!
    # EXP-LP-100B's 38.654054 uses 4D-calibrated A_4D_cal (36.486) + existing KK shift (+2.168),
    # NOT direct 5D MC plaquette A_MF_5D (31.292). We report the exact open-minus-periodic horizontal
    # tadpole shift (-2.082), the isolated massive-vector KK log-det shift (-2.108, noting the extra
    # periodic A_5 scalar zero-mode caveat), and the existing 100B KK shift (+2.168) side by side,
    # flagging the net 5D open-slab boundary-to-MSbar matching as an unresolved O(+-2) systematic!
    Kh = np.asarray(su4_rec["K_h_profile"], dtype=np.float64)
    Kv = np.asarray(su4_rec["K_v_profile"], dtype=np.float64)
    rvh = float(SUBSTRATE_GEOMS["A4"]["ratio_vh_iso"]) * (6.0 ** 2)
    N5 = len(Kh)
    w_hex_open = Kh / float(np.mean(Kh))
    w_vert_open = (rvh * Kv) / float(np.mean(Kh))
    w_vert_per = np.concatenate([w_vert_open, [w_vert_open[0]]])

    bloch_by_L = {}
    for L_bl in (3, 4):
        b_open = exp073_mod._exact_1loop_5d_slab_bloch_layered(L_bl, N5, False, w_hex_open, w_vert_open)
        b_per = exp073_mod._exact_1loop_5d_slab_bloch_layered(L_bl, N5, True, w_hex_open, w_vert_per)
        wh = w_hex_open / float(np.sum(w_hex_open))
        c1_open_w = float(np.sum(wh * b_open["c1_4d_over_C2R_g4D2"]))
        c1_per_w = float(np.sum(wh * b_per["c1_4d_over_C2R_g4D2"]))
        dc1_w = c1_open_w - c1_per_w
        dc1_unw = float(b_open["mean_c1_4d"] - b_per["mean_c1_4d"])

        L_open = np.zeros((N5, N5), dtype=np.float64)
        for s in range(N5 - 1):
            w = float(rvh * Kv[s])
            L_open[s, s] += w; L_open[s + 1, s + 1] += w
            L_open[s, s + 1] -= w; L_open[s + 1, s] -= w
        L_per = L_open.copy()
        w_close = float(rvh * Kv[0])
        L_per[0, 0] += w_close; L_per[N5 - 1, N5 - 1] += w_close
        L_per[0, N5 - 1] -= w_close; L_per[N5 - 1, 0] -= w_close

        inv_sq_H = 1.0 / np.sqrt(Kh)
        ev_open = np.linalg.eigvalsh((inv_sq_H[:, None] * L_open) * inv_sq_H[None, :])
        ev_per = np.linalg.eigvalsh((inv_sq_H[:, None] * L_per) * inv_sq_H[None, :])
        m_open = np.sqrt(np.maximum(ev_open[1:], 1e-15))
        m_per = np.sqrt(np.maximum(ev_per[1:], 1e-15))
        sum_ln_m_ratio = float(np.sum(np.log(m_open / m_per)))
        C2_G_su4 = 4.0
        C2_R_su4 = 15.0 / 8.0
        dA_tadpole_unw = -4.0 * math.pi * C2_R_su4 * dc1_unw
        dA_tadpole_w = -4.0 * math.pi * C2_R_su4 * dc1_w
        dA_kk_massive_vec_only = (21.0 * C2_G_su4 / (12.0 * math.pi)) * sum_ln_m_ratio
        bloch_by_L[f"L{L_bl}"] = {
            "L": L_bl,
            "c1_open_unweighted": float(b_open["mean_c1_4d"]),
            "c1_per_unweighted": float(b_per["mean_c1_4d"]),
            "dc1_unweighted": dc1_unw,
            "dc1_layer_weighted": dc1_w,
            "equip_err_open": float(b_open["equip_err"]),
            "equip_err_per": float(b_per["equip_err"]),
            "dA_1loop_open_minus_per_tadpole_unw": dA_tadpole_unw,
            "dA_1loop_open_minus_per_tadpole_weighted": dA_tadpole_w,
            "kk_masses_open_a4": [float(x) for x in m_open],
            "kk_masses_per_a4": [float(x) for x in m_per],
            "sum_ln_m_open_over_m_per": sum_ln_m_ratio,
            "dA_kk_isolated_massive_vector_diff": dA_kk_massive_vec_only,
            "existing_100B_KK_term_in_38p654": Delta_A_KK_100B,
            "unresolved_systematic_note": (
                "Reconciled explicitly: EXP-LP-100B anchor 38.654054 = A_4D_cal (36.486146) + Delta_A_KK_100B (+2.167909), "
                "NOT direct 5D boosted A_MF_5D = A_bare * P_5D (31.292249). The isolated massive-vector KK log difference "
                "(-2.1077) omits the periodic A_5 scalar zero mode and does NOT establish double-counting cancellation; "
                "full non-double-counted 5D open-slab boundary-to-MSbar matching remains an open O(+-2) systematic."
            ),
        }

    # (5) Correlated vs Decoupled Pati-Salam Heavy Threshold Matching
    # Standard formula (Astra §5.4):
    #   delta A_i = (1 / (12 pi)) * [ (8/5, 0, 1)*(21 ln(M_X/mu) - 1) + (6/5, 0, 0)*(21 ln(M_WR/mu) - 1) - (2/5, 0, 1)*ln(M_S/mu) ]
    ps_thresh_cases = {}
    for label, rX, rWR, rS in [
        ("degenerate_1x_mu", 1.0, 1.0, 1.0),
        ("correlated_2x_mu_MX_eq_MWR", 2.0, 2.0, 2.0),
        ("correlated_0p5x_mu_MX_eq_MWR", 0.5, 0.5, 0.5),
        ("split_heavy_MX_3x_MWR_1x_MS_1x", 3.0, 1.0, 1.0),
        ("split_heavy_MX_2p5x_MWR_0p5x_MS_1x", 2.5, 0.5, 1.0),
    ]:
        lX, lR, lS = math.log(rX), math.log(rWR), math.log(rS)
        dA1 = ((8.0 / 5.0) * (21.0 * lX - 1.0) + (6.0 / 5.0) * (21.0 * lR - 1.0) - (2.0 / 5.0) * lS) / (12.0 * math.pi)
        dA2 = 0.0
        dA3 = (1.0 * (21.0 * lX - 1.0) - 1.0 * lS) / (12.0 * math.pi)
        cl = _clean_sm_4ew_rg_run((A_ref + dA1, A_ref + dA2, A_ref + dA3, A_ref), 4.0, b_sm_hc, B_sm_hc, b_sm1H, B_sm1H)
        pd = posthoc_exact_100b(cl["A_IR_6f_clean"], cl["t_hc"] + 4.0)
        ps_thresh_cases[label] = {
            "M_X_over_mu": rX, "M_WR_over_mu": rWR, "M_S_over_mu": rS,
            "delta_A_UV": [dA1, dA2, dA3], "posthoc": pd,
        }

    # Exact color-only UV shift needed for alpha_s edge / center (Astra §5.4)
    def err_as_color_only(delta_c: float, target_err: float) -> float:
        cl = _clean_sm_4ew_rg_run((A_ref + 0.4 * delta_c, A_ref, A_ref + delta_c, A_ref), 4.0, b_sm_hc, B_sm_hc, b_sm1H, B_sm1H)
        pd = posthoc_exact_100b(cl["A_IR_6f_clean"], cl["t_hc"] + 4.0)
        return pd["err_alpha_s"] - target_err

    dc_enter = float(brentq(lambda d: err_as_color_only(d, +0.0040), 0.0, 2.0, xtol=1e-10))
    dc_center = float(brentq(lambda d: err_as_color_only(d, 0.0), 0.0, 2.0, xtol=1e-10))
    cl_dc_center = _clean_sm_4ew_rg_run((A_ref + 0.4 * dc_center, A_ref, A_ref + dc_center, A_ref), 4.0, b_sm_hc, B_sm_hc, b_sm1H, B_sm1H)
    pd_dc_center = posthoc_exact_100b(cl_dc_center["A_IR_6f_clean"], cl_dc_center["t_hc"] + 4.0)

    # (6) EXPLORATORY POST-HOC DIAGNOSTIC ONLY (ZERO CONFIRMATORY CREDIT!):
    # Continuous t_3 sensitivity window & equivalent Delta A_hc shift at t_3 = 4
    def eval_t3(t3_val: float) -> dict[str, Any]:
        cl = _clean_sm_4ew_rg_run((A_ref, A_ref, A_ref, A_ref), t3_val, b_sm_hc, B_sm_hc, b_sm1H, B_sm1H)
        return posthoc_exact_100b(cl["A_IR_6f_clean"], cl["t_hc"] + t3_val)

    t3_lo = float(brentq(lambda t: eval_t3(t)["err_s2"] - 0.0020, 3.0, 4.0, xtol=1e-8))
    t3_hi = float(brentq(lambda t: eval_t3(t)["err_alpha_s"] - 0.0040, 3.0, 4.0, xtol=1e-8))
    t3_mid = 3.70
    t3_mid_pdg = eval_t3(t3_mid)

    def err_as_hc_shift(dA_hc: float) -> float:
        cl = _clean_sm_4ew_rg_run((A_ref, A_ref, A_ref, A_ref + dA_hc), 4.0, b_sm_hc, B_sm_hc, b_sm1H, B_sm1H)
        return posthoc_exact_100b(cl["A_IR_6f_clean"], cl["t_hc"] + 4.0)["err_alpha_s"] - 0.0040

    dA_hc_edge = float(brentq(err_as_hc_shift, -3.0, 0.0, xtol=1e-9))

    return {
        "selection_provenance": "conditional_posthoc_selected_anchor_from_EXP_LP_100B_closest_diagnostic",
        "archived_anchor_scheme_reconciliation": {
            "A_bare_SU4_N7_xi6": A_bare_su4,
            "P_4D_cal_at_g0sq": P_4D_cal_su4,
            "A_4D_cal": A_4D_cal_su4,
            "Delta_A_KK_100B_existing": Delta_A_KK_100B,
            "A_4D_cal_plus_KK_vs_A_ref_err": reconcile_100b_err,
            "P_5D_MC_mean": float(su4_rec["P_h_mean"]),
            "A_MF_5D_direct": A_MF_5D_su4,
        },
        "archived_baseline_replay": {
            "source_tag": "SU4_N7_xi6.0",
            "A_UV_ref": A_ref,
            "t_hc": base_clean["t_hc"],
            "A_IR_6f_clean": base_clean["A_IR_6f_clean"],
            "posthoc": base_pdg,
            "max_replay_diff_vs_100B": replay_max_err,
        },
        "top_yukawa_external_sensitivity": {
            "y_t_MZ_external": PDG2024_EXTERNAL_BUNDLE["y_t_MZ_external"],
            "posthoc": yt_pdg,
            "delta_alpha_s": yt_pdg["alpha_s_5f"] - base_pdg["alpha_s_5f"],
            "moves_away_from_pdg": bool(abs(yt_pdg["err_alpha_s"]) > abs(base_pdg["err_alpha_s"])),
        },
        "method2A_su4_2loop_residual": {
            "Q_4_exact": Q_4,
            "r2_NT_A4_live": r2_NT_A4_live,
            "r2_NT_A4_se": r2_NT_A4_se,
            "c2_res_SU4": c2_res_su4,
            "c2_res_SU4_se": c2_res_su4_se,
            "by_denominator_scheme": {
                "A_bare_44p931": {"denom": A_bare_su4, "delta_A4": dA4_bare_denom, "se": dA4_bare_denom_se},
                "A_4D_cal_36p486_primary_100B": {"denom": A_4D_cal_su4, "delta_A4": dA4_4dcal_denom, "se": dA4_4dcal_denom_se},
                "A_MF_5D_31p292": {"denom": A_MF_5D_su4, "delta_A4": dA4_5dmf_denom, "se": dA4_5dmf_denom_se},
            },
            "shared_anchor_posthoc_4Dcal_denom": m2a_shared_pdg,
            "visible_only_posthoc_4Dcal_denom": m2a_vis_pdg,
        },
        "layered_5d_bloch_boundary_kk_audit": bloch_by_L,
        "ps_heavy_thresholds": {
            "cases": ps_thresh_cases,
            "color_only_delta_A_to_enter_tol": dc_enter,
            "color_only_delta_A_for_center": dc_center,
            "color_only_center_posthoc": pd_dc_center,
        },
        "exploratory_posthoc_t3_sensitivity_zero_confirmatory_credit": {
            "confirmatory_credit": 0,
            "t3_overlap_window": [t3_lo, t3_hi],
            "t3_window_nonempty": bool(t3_lo < t3_hi),
            "t3_3p70_posthoc": t3_mid_pdg,
            "equivalent_delta_A_hc_at_t3_4_to_enter_as_tol": dA_hc_edge,
        },
    }


# ---------------------------------------------------------------------------
# PART A4 — Clean-Lane Zero-Leakage Check, Plot & Locked Receipt
# ---------------------------------------------------------------------------
def verify_clean_lane_zero_leakage(part_a2: dict[str, Any], exp100b_data: dict[str, Any]) -> dict[str, Any]:
    """Genuine in-memory deletion & +20% perturbation test on PDG2024_EXTERNAL_BUNDLE
    across BOTH the full measurement-independent stationary anchor catalogue AND the RG solver."""
    b_sm_hc = np.array([float(x) for x in part_a2["exact_rational_betas"]["SM_plus_4EW_Sp4h"]["b"]], dtype=np.float64)
    B_sm_hc = np.array([[float(x) for x in row] for row in part_a2["exact_rational_betas"]["SM_plus_4EW_Sp4h"]["B"]], dtype=np.float64)
    b_sm1H = np.array([float(x) for x in part_a2["exact_rational_betas"]["SM_plus_1H"]["b"]], dtype=np.float64)
    B_sm1H = np.array([[float(x) for x in row] for row in part_a2["exact_rational_betas"]["SM_plus_1H"]["B"]], dtype=np.float64)

    def _run_blind_pipeline() -> np.ndarray:
        ancs = _build_blind_su4_stationary_anchors(exp100b_data)
        outs = []
        for a in ancs:
            av = a["A_UV_100B_scheme"]
            res = _clean_sm_4ew_rg_run((av, av, av, av), 4.0, b_sm_hc, B_sm_hc, b_sm1H, B_sm1H)
            outs.extend([av] + res["A_IR_6f_clean"])
        return np.asarray(outs, dtype=np.float64)

    v_orig = _run_blind_pipeline()
    saved = globals()["PDG2024_EXTERNAL_BUNDLE"]
    try:
        globals()["PDG2024_EXTERNAL_BUNDLE"] = None
        v_del = _run_blind_pipeline()
        globals()["PDG2024_EXTERNAL_BUNDLE"] = {
            k: (1.20 * v if isinstance(v, (int, float)) else v) for k, v in saved.items()
        }
        v_pert = _run_blind_pipeline()
    finally:
        globals()["PDG2024_EXTERNAL_BUNDLE"] = saved

    diff_del = float(np.max(np.abs(v_orig - v_del)))
    diff_pert = float(np.max(np.abs(v_orig - v_pert)))
    return {
        "n_blind_stationary_anchors_tested": len(part_a2["blind_su4_stationary_anchors"]),
        "max_diff_on_bundle_deletion": diff_del,
        "max_diff_on_20pct_perturbation": diff_pert,
        "conditional_a3_anchor_caveat": "Part A3 replays EXP-LP-100B's post-hoc closest-to-PDG anchor (38.654054) as a conditional sensitivity diagnostic; end-to-end blindness holds for the full stationary anchor catalogue tested here.",
        "strict_zero_leakage": bool(diff_del == 0.0 and diff_pert == 0.0 and len(v_orig) >= 16),
    }


def make_figure(out_path: Path, a0: dict, a1: dict, a2: dict, a3: dict) -> None:
    fig, axes = plt.subplots(2, 2, figsize=(13.5, 9.6), dpi=160)
    fig.patch.set_facecolor("#0f1419")
    for ax in axes.flat:
        ax.set_facecolor("#151c24")
        ax.tick_params(colors="#d0d7de", labelsize=9)
        ax.xaxis.label.set_color("#d0d7de")
        ax.yaxis.label.set_color("#d0d7de")
        ax.title.set_color("#f0f6fc")
        for sp in ax.spines.values():
            sp.set_color("#30363d")

    # Panel 1: Universal Casimir Budget floor A_bare(delta=0.35) across A4, Z4, D4
    ax = axes[0, 0]
    groups = ["SU(2)", "SU(3)", "SU(4)", "SU(5)", "SU(6)", "SO(10)"]
    x = np.arange(len(groups))
    w = 0.26
    for idx, (gk, col, lbl) in enumerate([("Z4", "#3fb950", "Z^4 (pi)"), ("A4", "#58a6ff", "A_4 (3pi sqrt(5)/5)"), ("D4", "#d29922", "D_4 (11pi/8)")]):
        vals = [a0["by_group"][g]["casimir_budget_bounds"][gk]["A_bare_at_delta_0p35"] for g in groups]
        ax.bar(x + (idx - 1) * w, vals, width=w, color=col, alpha=0.88, label=lbl)
    ax.axhline(43.7, color="#f85149", ls="--", lw=1.4, label="C5 SU(5) bare ceiling (~43.7)")
    ax.set_xticks(x)
    ax.set_xticklabels(groups)
    ax.set_ylabel("Cutoff-Consistent Min A_bare (delta=0.35)")
    ax.set_title("A0: Universal Living Casimir Budget Across Substrates")
    ax.legend(fontsize=7.5, facecolor="#0f1419", edgecolor="#30363d", labelcolor="#d0d7de")
    ax.grid(axis="y", color="#26303c", alpha=0.6)

    # Panel 2: Cyclic SU(4)^3 Rank-20 Hyperflavor Mass-Kernel Kill Gate
    ax = axes[0, 1]
    f_keys = [
        ("M1_minimal_M0_nonzero", "M1 (M0!=0)"),
        ("M1_minimal_M0_zero", "M1 (M0=0)"),
        ("M2_adjoint15_generic", "M2 (+15 gen)"),
        ("M2_adjoint15_finetuned", "M2 (+15 FT)"),
        ("M3_unrestricted_real_6i", "M3 (real 6_i)"),
        ("M4a_global_Z8_cross_singlet_1e3", "M4a (1xZ8 1e-3)"),
        ("M4b_nodewise_Z8cubed_6i_Si_Sigma", "M4b (Z_8^3 6_i)"),
    ]
    y_pos = np.arange(len(f_keys))
    ker_dims = [a1["fixtures"][k]["unique_kernel_dims"][0] for k, _ in f_keys]
    cols = ["#3fb950" if a1["fixtures"][k]["exact_4EW_hit_rate"] == 1.0 else "#f85149" for k, _ in f_keys]
    bars = ax.barh(y_pos, ker_dims, color=cols, alpha=0.88)
    ax.axvline(4.0, color="#58a6ff", ls="--", lw=1.5, label="Target ker = 4 (custodial 4_EW)")
    ax.set_yticks(y_pos)
    ax.set_yticklabels([lbl for _, lbl in f_keys])
    ax.set_xlabel("Exact Kernel Dimension dim ker(M_HC) out of 24")
    ax.set_title("A1: SU(4)^3 x Sp(4)_h Rank-20 Mass-Kernel Kill Gate")
    for b, kd in zip(bars, ker_dims):
        ax.text(kd + 0.4, b.get_y() + b.get_height() / 2, f"ker={kd}", va="center", color="#f0f6fc", fontsize=8.5)
    ax.set_xlim(0, 24)
    ax.legend(fontsize=8, facecolor="#0f1419", edgecolor="#30363d", labelcolor="#d0d7de")
    ax.grid(axis="x", color="#26303c", alpha=0.6)

    # Panel 3: Precision Closure Budget on SU(4) N5=7, xi=6.0 (sin2_thetaW vs alpha_s)
    ax = axes[1, 0]
    ext = PDG2024_EXTERNAL_BUNDLE
    rect = plt.Rectangle(
        (ext["sin2_thetaW_MSbar_MZ_5f"] - ext["sin2_thetaW_tol_theory"], ext["alpha_s_MZ_5f"] - ext["alpha_s_tol_theory"]),
        2 * ext["sin2_thetaW_tol_theory"], 2 * ext["alpha_s_tol_theory"],
        facecolor="#3fb950", alpha=0.18, edgecolor="#3fb950", lw=1.5, label="PDG 2024 theory band",
    )
    ax.add_patch(rect)
    pts = [
        ("100B Baseline (t3=4)", a3["archived_baseline_replay"]["posthoc"], "#58a6ff", "o"),
        ("+Top y_t (ext)", a3["top_yukawa_external_sensitivity"]["posthoc"], "#a371f7", "s"),
        ("+M2A 2L res (vis)", a3["method2A_su4_2loop_residual"]["visible_only_posthoc_4Dcal_denom"], "#d29922", "^"),
        ("PS M_X=M_WR=2mu", a3["ps_heavy_thresholds"]["cases"]["correlated_2x_mu_MX_eq_MWR"]["posthoc"], "#f85149", "D"),
        ("Exploratory t3=3.70*", a3["exploratory_posthoc_t3_sensitivity_zero_confirmatory_credit"]["t3_3p70_posthoc"], "#3fb950", "*"),
    ]
    for lbl, pd, col, mk in pts:
        ax.scatter(pd["sin2_thetaW_5f"], pd["alpha_s_5f"], c=col, marker=mk, s=95, label=lbl, zorder=5)
    ax.set_xlabel("sin^2 theta_W (MSbar, M_Z, 5f)")
    ax.set_ylabel("alpha_s (M_Z, 5f)")
    ax.set_title("A3: SU(4) N5=7 Precision Closure (*post-hoc diagnostic)")
    ax.legend(fontsize=7.5, facecolor="#0f1419", edgecolor="#30363d", labelcolor="#d0d7de", loc="lower left")
    ax.grid(color="#26303c", alpha=0.6)

    # Panel 4: Exact 1-Loop Beta Comparison (UV Asymptotic Freedom Map)
    ax = axes[1, 1]
    models = [
        ("Trin 3g+2H", -3.0, 0.0),
        ("Trin +(27;4h)", +5.0, -5.0 / 3.0),
        ("Trin +(27;5h)", +7.0, +7.0),
        ("SU(4)^3 M1", -7.0 / 3.0, -3.0),
        ("SU(4)^3 M4(Z8)", -2.0, -3.0),
    ]
    xm = np.arange(len(models))
    ax.bar(xm - 0.18, [m[1] for m in models], width=0.35, color="#58a6ff", label="b_vis (1-loop)")
    ax.bar(xm + 0.18, [m[2] for m in models], width=0.35, color="#f0883e", label="b_hc (Sp(4)_h)")
    ax.axhline(0.0, color="#f85149", lw=1.3, ls="--")
    ax.set_xticks(xm)
    ax.set_xticklabels([m[0] for m in models], rotation=15, ha="right")
    ax.set_ylabel("1-Loop Beta Coefficient (< 0 = UV AF)")
    ax.set_title("A2: Asymptotic Freedom & Negative Controls")
    ax.legend(fontsize=8, facecolor="#0f1419", edgecolor="#30363d", labelcolor="#d0d7de")
    ax.grid(axis="y", color="#26303c", alpha=0.6)

    fig.suptitle("EXP-LP-101A — Rung 2.6 Analytical & Spectral Court (Cyclic SU(4)^3 Kill Gate + Precision Closure)",
                 color="#f0f6fc", fontsize=12.5, fontweight="bold", y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.955])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=160, facecolor=fig.get_facecolor())
    plt.close(fig)


def main() -> None:
    t0 = time.time()
    head, dirty = git_info()

    exp071f_data = json.loads(EXP071F_JSON.read_text())
    exp100b_data = json.loads(EXP100B_JSON.read_text())
    exp073_mod = load_module_ro("exp073_ro", EXP073_PY)
    exp075_mod = load_module_ro("exp075_ro", EXP075_PY)
    exp099a_mod = load_module_ro("exp099a_ro", EXP099A_PY)
    exp100a_mod = load_module_ro("exp100a_ro", EXP100A_PY)
    exp100b_mod = load_module_ro("exp100b_ro", EXP100B_PY)

    part_a0 = compute_part_a0_casimir_and_clr(exp075_mod)
    part_a1 = compute_part_a1_mass_kernel_kill_gate()
    part_a2 = compute_part_a2_betas_trinification_and_rg(exp100a_mod, exp100b_mod, exp100b_data)
    part_a3 = compute_part_a3_precision_closure(exp071f_data, exp100b_data, exp073_mod, exp099a_mod, exp100a_mod, exp100b_mod, part_a2)
    leak_check = verify_clean_lane_zero_leakage(part_a2, exp100b_data)

    make_figure(OUT_FIG, part_a0, part_a1, part_a2, part_a3)

    # Preregistered audit integrity gates A01-A08
    gates = {
        "A01_casimir_budget_and_clr_exact": bool(
            part_a0["max_prefactor_err"] < 1e-14
            and part_a0["Z4_over_A4_CG_ratio_err"] < 1e-14
            and part_a0["su3_astra_ref_max_err"] < 1e-9
        ),
        "A02_trinification_center_parity_nogo_verified": bool(
            part_a2["trinification_center_parity_exhaustive_rank6"]["parity_violations_found"] == 0
            and part_a2["trinification_center_parity_exhaustive_rank6"]["all_three_minimal_custodial_excluded"]
            and part_a2["trinification_5h_negative_control_replay"]["hits_alpha_s_1_before_t3_eq_3"]
        ),
        "A03_su4_cubed_minimal_adjoint_and_global_Z8_falsified": bool(
            part_a1["kill_gate_summary"]["M1_minimal_falsified"]
            and part_a1["kill_gate_summary"]["M2_adjoint15_doubling_nogo"]
            and part_a1["kill_gate_summary"]["M3_unrestricted_6i_falsified"]
            and part_a1["kill_gate_summary"]["M4a_single_global_Z8_falsified_by_cross_singlets"]
        ),
        "A04_su4_cubed_nodewise_Z8cubed_6i_rank20_witness": bool(
            part_a1["kill_gate_summary"]["M4b_nodewise_Z8cubed_6i_realized_100pct"]
            and part_a1["hodge_dual_block_swap_err"] < 1e-14
            and part_a2["exact_rational_betas"]["cyclic_SU4_cubed_M4_Z8_6i"]["all_2l_af_at_38p65"]
        ),
        "A05_rational_betas_match_astra_exact": bool(
            part_a2["exact_rational_betas"]["cyclic_SU4_cubed_M1_minimal"]["matches_astra_exact"]
        ),
        "A06_exp100b_baseline_and_scheme_reconciled_sub_1e10": bool(
            part_a3["archived_baseline_replay"]["max_replay_diff_vs_100B"] < 1e-10
            and part_a3["archived_anchor_scheme_reconciliation"]["A_4D_cal_plus_KK_vs_A_ref_err"] < 1e-10
        ),
        "A07_bloch_kk_equipartition_and_precision_complete": bool(
            part_a3["layered_5d_bloch_boundary_kk_audit"]["L3"]["equip_err_open"] < 1e-10
            and part_a3["layered_5d_bloch_boundary_kk_audit"]["L4"]["equip_err_open"] < 1e-10
            and part_a3["exploratory_posthoc_t3_sensitivity_zero_confirmatory_credit"]["t3_window_nonempty"]
        ),
        "A08_strict_blind_catalogue_zero_leakage": bool(leak_check["strict_zero_leakage"]),
    }

    audit_integrity = "AUDIT_PASS" if all(gates.values()) else "AUDIT_FAIL"
    physics_verdict = (
        "MINIMAL_ADJOINT_AND_GLOBAL_Z8_FALSIFIED__NODEWISE_Z8CUBED_6I_RANK20_CONSTRUCTED_WITH_OPEN_OBLIGATIONS"
        if (gates["A03_su4_cubed_minimal_adjoint_and_global_Z8_falsified"] and gates["A04_su4_cubed_nodewise_Z8cubed_6i_rank20_witness"])
        else "UNRESOLVED"
    )

    payload = sanitize_json({
        "experiment": "EXP-LP-101A",
        "title": "Cyclic SU(4)^3 Mass-Kernel Kill Gate, Trinification No-Go & SU(4) Precision Closure Court (Rung 2.6)",
        "lean_module": str(LEAN_MOD101.relative_to(REPO_ROOT)),
        "lean_module_sha256": sha256_file(LEAN_MOD101),
        "script_relpath": str(Path(__file__).resolve().relative_to(REPO_ROOT)),
        "script_sha256": sha256_file(Path(__file__).resolve()),
        "git_head": head,
        "git_worktree_dirty": dirty,
        "elapsed_s": round(time.time() - t0, 3),
        "locked_input_sha256s": {
            "exp_lp071f_results.json": sha256_file(EXP071F_JSON),
            "exp_lp100a_results.json": sha256_file(EXP100A_JSON),
            "exp_lp100b_results.json": sha256_file(EXP100B_JSON),
        },
        "verdicts": {
            "audit_integrity": audit_integrity,
            "physics_verdict": physics_verdict,
        },
        "gates": gates,
        "all_gates_passed": all(gates.values()),
        "clean_lane_zero_leakage": leak_check,
        "parts": {
            "a0_casimir_budget_and_clr": part_a0,
            "a1_cyclic_su4_mass_kernel_kill_gate": part_a1,
            "a2_rational_betas_trinification_and_rg": part_a2,
            "a3_su4_n7_precision_closure_court": part_a3,
        },
        "figure_relpath": str(OUT_FIG.relative_to(REPO_ROOT)),
        "figure_sha256": sha256_file(OUT_FIG),
    })

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    raw = json.dumps(payload, indent=2) + "\n"
    OUT_JSON.write_text(raw, encoding="utf-8")
    digest = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    OUT_SHA.write_text(f"{digest}  {OUT_JSON.name}\n", encoding="utf-8")

    print(f"EXP-LP-101A finished in {payload['elapsed_s']}s | git_head={head[:12]} dirty={dirty}")
    print(f"  audit_integrity={audit_integrity} | physics_verdict={physics_verdict}")
    print(f"  all_gates_passed={payload['all_gates_passed']} | sha256={digest}")
    for gk, gv in gates.items():
        print(f"    {gk}: {'PASS' if gv else 'FAIL'}")


if __name__ == "__main__":
    main()
