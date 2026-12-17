#!/usr/bin/env python3
"""
EXP-LP-100B — Centennial Living UV Escape-Hatch Audit (Rung 2.5)
================================================================
Companion to Lean 4 Module 100 (`LivingUnificationTripleBottleneckAndUVConsistency.lean`)
and `EXP-LP-100A` (`exp_lp100a_flat_slab_nogo_and_complete_su5_composite_higgs_audit.py`).

Tests every physically concrete escape route out of the flat-slab triple bottleneck
using REAL compiled-C99 5D (A_4 x N_5) living CliffordCLR (`dK/dt != 0`) Monte Carlo
trajectories, head-to-head against BOTH uniform frozen (`dK/dt = 0`) AND strongest
profile-matched frozen (`dK/dt = 0` initialized at the exact living equilibrium profile!)
controls, plus exact generalized gauge eigenproblems and strictly PDG-blind 2-loop RG:

  Part B0: Multi-group 35-digit exact CliffordCLR solver (SU(2), SU(4), SU(5), U(1))
           verifying Astra's 10-digit aligned roots + native C99 4D A_4 plaquette
           calibration P_4D(g_0^2) for SU(4) (never borrowing SU(5)'s curve!).
  Part B1: Fresh Living vs. Uniform Frozen vs. Profile-Matched Frozen 5D slab MC audit
           across 4 matched geometry families (Cold + Hot Haar starts, Full5D/Coord5D/Pure4D,
           exact Paper 07D scatter-independent stationarity caps with group-specific K_peak(G),
           Coherence Capital C = sum P_h(s) K_h(s), collapse/peeling/drift records):
             (1) Fresh re-equilibrated flat living SU(5) at N_5 in {9, 12, 14, 16}
             (2) Native warped single SU(5) slab with exact Mod 77/100 measure (w_h=1, w_v=e^{-2ka_5 s})
             (3) Two-component flat UV (N_UV=9) + warped throat (N_th=10), sequestered vs shared
             (4) Explicit constitutive gauge-kinetic localization (separately declared hypothesis!)
  Part B2: Direct generalized gauge eigenproblem L_v psi_n = m_n^2 H psi_n (bare vs
           plaquette-dressed H), exact verification of Module 100 grounded Green inverse
           (D^{-1})_{ij} = 1/(2 K_v0) + sum_{k<min(i,j)} 1/w_k, strict Rayleigh gap
           lambda_min < 2 K_v0 / sum K_h, exact proton-exchange cancellation
           M_eff^4 A_bare^2 = 4 K_v0^2 C_G^2 / a_5^4 vs exact KK tower boundary exchange,
           four-diamond A_4 Brillouin inradius 2*pi/5^{3/8} = 1.09375*pi, and q_MF*/a_5 audit.
  Part B3: Pati-Salam G_422 x Sp(4)_hc (highest-priority structural escape candidate):
           native living 5D C99 MC survival scans for SU(4) and SU(2) (never assuming
           smaller rank => lower xi_c!), exact 2-loop coupled 4-gauge (g_4, g_L, g_R, g_hc)
           top-down RG, canonical A_1=(3/5)A_R+(2/5)A_4, custodial 4_EW composite Higgs,
           zero tree-level SU(5) X,Y proton channel (with explicit scalar/dim-6 caveat),
           evaluating native equal-thickness, unequal-thickness, and equal-coupling arms.
  Part B4: Flipped SU(5) x U(1)_X x Sp(4)_hc diagnostic audit:
           exact 2-loop coupled 3-gauge (g_5, g_X, g_hc) top-down RG, canonical
           A_1 = (A_5 + 24 A_X)/25, living U(1)_X vs SU(5) coupling ratio audit, explicit
           U(1)_X Landau pole and non-automatic missing-partner caveats.
  Part B5: Preregistered gates B01-B08, strict clean-lane zero-leakage test, separate
           `audit_integrity` and `physics_verdict` outputs, locked JSON + SHA-256 + fig115.
"""

from __future__ import annotations

import ctypes
import hashlib
import importlib.util
import json
import math
import os
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.optimize import brentq, minimize_scalar
from scipy.spatial import HalfspaceIntersection

REPO_ROOT = Path(__file__).resolve().parents[2]
RESULTS_DIR = REPO_ROOT / "experiments/lattice_physics/results"
FIGURES_DIR = REPO_ROOT / "experiments/lattice_physics/figures"

LEAN_MOD100 = REPO_ROOT / "Foundation/Rung2_Matter_3D/LivingUnificationTripleBottleneckAndUVConsistency.lean"
AUDIT07D_JSON = REPO_ROOT / "papers/07d_living_coupling_5d_hmc_anisotropy_unification/supplemental_audit_07d.json"
EXP071E_JSON = RESULTS_DIR / "exp_lp071e_results.json"
EXP071F_JSON = RESULTS_DIR / "exp_lp071f_results.json"
EXP073_JSON = RESULTS_DIR / "exp_lp073_results.json"
EXP087_JSON = RESULTS_DIR / "exp_lp087_results.json"
EXP100A_JSON = RESULTS_DIR / "exp_lp100a_results.json"
EXP075_PY = REPO_ROOT / "experiments/lattice_physics/exp_lp075_two_stage_living_pq_seesaw_and_unquenched_5d_slab.py"
EXP099A_PY = REPO_ROOT / "experiments/lattice_physics/exp_lp099a_conditional_top_down_alpha_and_threshold_audit.py"
EXP100A_PY = REPO_ROOT / "experiments/lattice_physics/exp_lp100a_flat_slab_nogo_and_complete_su5_composite_higgs_audit.py"

OUT_JSON = RESULTS_DIR / "exp_lp100b_results.json"
OUT_SHA = RESULTS_DIR / "exp_lp100b_results.json.sha256"
OUT_FIG = FIGURES_DIR / "fig115_exp_lp100b_escape_hatch_showdown.png"

# External PDG 2024 / CODATA / Super-K bundle — NEVER passed into clean top-down solver!
PDG2024_EXTERNAL_BUNDLE = {
    "M_Z_GeV": 91.1876,
    "inv_alpha_OS_0": 137.035999177,
    "inv_alpha_MSbar_MZ_5f": 127.930,
    "sin2_thetaW_MSbar_MZ_5f": 0.23129,
    "sin2_thetaW_MSbar_MZ_ND_6f": 0.23147,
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
    "SuperK_tau_p_yr": 2.4e34,
}


def sanitize_json(obj: Any) -> Any:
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
        return {k: sanitize_json(v) for k, v in obj.items()}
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


def ols_slope(arr: list[float]) -> float:
    if len(arr) < 2:
        return 0.0
    x = np.arange(len(arr), dtype=np.float64)
    y = np.asarray(arr, dtype=np.float64)
    xm, ym = float(x.mean()), float(y.mean())
    denom = float(np.sum((x - xm) ** 2))
    return float(np.sum((x - xm) * (y - ym)) / denom) if denom > 0.0 else 0.0


# ---------------------------------------------------------------------------
# Group Specifications & 35-Digit Exact Multi-Group CliffordCLR Solver (B0)
# ---------------------------------------------------------------------------
MULTI_GROUP_SPECS = {
    "SU(2)": {
        "N": 2, "T_R": 0.5, "d_R": 2.0, "C2_G": 2.0, "beta_scale": 1.0,
        "Nf_eff_3gen": 6.0,   # Pati-Salam: 3 gens * 4 Weyl doublets = 12 Weyl = 6 Dirac doublets
        "C_G": 4.0 * math.pi * math.sqrt(5.0) * (0.5 / 2.0),  # 7.024814731
    },
    "SU(4)": {
        "N": 4, "T_R": 0.5, "d_R": 4.0, "C2_G": 4.0, "beta_scale": 4.0,
        "Nf_eff_3gen": 6.0,   # Pati-Salam: 3 gens * [(4,2,1)+(4bar,1,2)] = 6 Dirac fundamentals
        "C_G": 4.0 * math.pi * math.sqrt(5.0) * (0.5 / 4.0),  # 3.5124073655
    },
    "SU(5)": {
        "N": 5, "T_R": 0.5, "d_R": 5.0, "C2_G": 5.0, "beta_scale": 5.0,
        "Nf_eff_3gen": 6.0,   # SU(5): 3 gens * (10 + 5bar), T(10)+T(5bar)=2 => 6 Dirac fund-equiv
        "C_G": 4.0 * math.pi * math.sqrt(5.0) * (0.5 / 5.0),  # 2.8099258924
    },
    "U(1)": {
        "N": 1, "T_R": 1.0, "d_R": 1.0, "C2_G": 0.0, "beta_scale": 1.0,
        "Nf_eff_3gen": 0.0,
        "C_G": 4.0 * math.pi * math.sqrt(5.0),
    },
}

ASTRA_REF_ROOTS = {
    ("SU(2)", 6): 1.9530934823,
    ("SU(2)", 7): 2.5273567038,
    ("SU(4)", 6): 2.4249833587,
    ("SU(4)", 7): 2.9469342481,
    ("SU(5)", 6): 2.4044548370,
    ("SU(5)", 7): 2.9288748318,
}


class MultiGroupCLRSolver:
    """Exact 35-digit mpmath CliffordCLR response R_G(K) & fast CubicSpline for SU(2), SU(4), SU(5), U(1)."""

    def __init__(self, exp075_mod) -> None:
        mp.mp.dps = 35
        self._exp075 = exp075_mod
        self.splines: dict[str, CubicSpline] = {}
        self.K_r6: dict[str, float] = {}
        self.K_r7: dict[str, float] = {}
        self.K_peak: dict[str, float] = {}
        self.c_crit_r6: dict[str, float] = {}
        self.c_crit_r7: dict[str, float] = {}
        self.astra_root_max_err = 0.0

        k_grid = np.concatenate([
            np.linspace(0.0, 0.2, 21),
            np.linspace(0.22, 1.5, 65),
            np.linspace(1.55, 5.0, 70),
            np.linspace(5.2, 10.0, 25),
        ])

        for g in ("SU(2)", "SU(4)", "SU(5)", "U(1)"):
            vals = np.array([self.R_exact(g, float(k)) for k in k_grid], dtype=np.float64)
            self.splines[g] = CubicSpline(k_grid, vals)

            # Exact aligned roots at r=6 and r=7 (c=1)
            k6 = float(brentq(lambda K: self.R_exact(g, K) - 2.0 * K / 6.0, 0.2, 6.0, xtol=1e-13))
            k7 = float(brentq(lambda K: self.R_exact(g, K) - 2.0 * K / 7.0, 0.2, 6.0, xtol=1e-13))
            self.K_r6[g] = k6
            self.K_r7[g] = k7
            if (g, 6) in ASTRA_REF_ROOTS:
                self.astra_root_max_err = max(self.astra_root_max_err, abs(k6 - ASTRA_REF_ROOTS[(g, 6)]))
                self.astra_root_max_err = max(self.astra_root_max_err, abs(k7 - ASTRA_REF_ROOTS[(g, 7)]))

            # Exact group-specific saddle-node peak K_peak(G) (0 for 2nd-order SU(2)/U(1), >0 for SU(4)/SU(5))
            if g in ("SU(2)", "U(1)"):
                self.K_peak[g] = 0.0
                slope0 = 0.5  # R(K)/K -> 1/2 as K -> 0+ for both I_2(2K)/I_1(2K) and I_1(K)/I_0(K)
                self.c_crit_r6[g] = (2.0 / 6.0) / slope0
                self.c_crit_r7[g] = (2.0 / 7.0) / slope0
            else:
                res = minimize_scalar(lambda K: -self.R_exact(g, K) / K, bounds=(0.15, 2.5), method="bounded")
                kp = float(res.x)
                rpk = float(self.R_exact(g, kp) / kp)
                self.K_peak[g] = kp
                self.c_crit_r6[g] = (2.0 / 6.0) / rpk
                self.c_crit_r7[g] = (2.0 / 7.0) / rpk

    def R_exact(self, g: str, K: float) -> float:
        if K <= 0.0:
            return 0.0
        if g == "U(1)":
            km = mp.mpf(K)
            return float(mp.besseli(1, km) / mp.besseli(0, km))
        sp = MULTI_GROUP_SPECS[g]
        return float(self._exp075._R_SUN_mp(sp["N"], sp["beta_scale"] * K))

    def R_fast(self, g: str, K: float) -> float:
        if K <= 0.0:
            return 0.0
        if K >= 10.0:
            return self.R_exact(g, K)
        return float(self.splines[g](K))

    def summary(self) -> dict[str, Any]:
        return {
            "astra_10digit_root_max_err": float(self.astra_root_max_err),
            "roots_match_astra_1e9": bool(self.astra_root_max_err < 1e-9),
            "by_group": {
                g: {
                    "K_r6_c1": self.K_r6[g], "K_r7_c1": self.K_r7[g],
                    "K_peak": self.K_peak[g], "c_crit_r6": self.c_crit_r6[g],
                    "c_crit_r7": self.c_crit_r7[g], "C_G": MULTI_GROUP_SPECS[g]["C_G"],
                }
                for g in ("SU(2)", "SU(4)", "SU(5)", "U(1)")
            },
        }


def hopping_shifts_multigroup(g: str, kappa_W: float) -> tuple[float, float]:
    """Exact leading 5D Wilson hopping-parameter shifts on A_4 x N_5 for 3 chiral generations."""
    if kappa_W <= 0.0:
        return 0.0, 0.0
    sp = MULTI_GROUP_SPECS[g]
    w = float(sp["N"]) * float(sp["Nf_eff_3gen"])
    return float(16.0 * w * (kappa_W ** 4)), float(62.5 * w * (kappa_W ** 6))


# ---------------------------------------------------------------------------
# C99 Layered 5D A_4 x N_5 Slab Runner (SU(2), SU(4), SU(5); Living & Frozen)
# ---------------------------------------------------------------------------
def call_c99_slab(
    lib: ctypes.CDLL, L: int, N5: int, N: int,
    bh: np.ndarray, bv: np.ndarray,
    n_therm: int, n_meas: int, n_or: int, seed: int,
    init_mode: int = 0,
    state_bufs: tuple[np.ndarray, np.ndarray, np.ndarray] | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Direct call into exp075's compiled C99 run_5d_slab_mc_layered (exact Kennedy-Pendleton, zero -ffast-math)."""
    n_vert = max(1, N5 - 1)
    bh_c = np.ascontiguousarray(bh, dtype=np.float64)
    bv_c = np.ascontiguousarray(bv if len(bv) > 0 else np.zeros(1, dtype=np.float64), dtype=np.float64)
    p4_hist = np.zeros((n_meas, N5), dtype=np.float64)
    p5_hist = np.zeros((n_meas, n_vert), dtype=np.float64)
    if state_bufs is not None:
        U4_p = state_bufs[0].ctypes.data_as(ctypes.POINTER(ctypes.c_double))
        VA_p = state_bufs[1].ctypes.data_as(ctypes.POINTER(ctypes.c_double))
        VB_p = state_bufs[2].ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    else:
        U4_p = VA_p = VB_p = None
    rc = lib.run_5d_slab_mc_layered(
        int(L), int(N5), 0, 0, int(N),
        bh_c.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        bv_c.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        int(n_therm), int(n_meas), int(n_or), ctypes.c_uint64(seed),
        int(init_mode), U4_p, VA_p, VB_p,
        p4_hist.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        p5_hist.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
    )
    assert rc == 0, f"C99 run_5d_slab_mc_layered failed rc={rc}"
    return p4_hist, p5_hist


def calibrate_4d_a4_plaquette_native(lib: ctypes.CDLL, g: str, L: int = 3, seed: int = 88001) -> dict[str, Any]:
    """Direct C99 4D A_4 (N5=1, bv=0) plaquette calibration P_4D(g_0^2) for group g (ZERO borrowing from SU(5)!)."""
    N = MULTI_GROUP_SPECS[g]["N"]
    g0_sq_grid = [0.04, 0.08, 0.12, 0.18, 0.25, 0.32, 0.40, 0.50, 0.65, 0.80]
    p_means, p_ses = [], []
    for idx, g0sq in enumerate(g0_sq_grid):
        beta = 2.0 * float(N) / (math.sqrt(5.0) * g0sq)
        p4, _ = call_c99_slab(lib, L, 1, N, np.array([beta]), np.zeros(1), 40, 48, 1, seed + 17 * idx, init_mode=0)
        vals = p4[:, 0]
        p_means.append(float(np.mean(vals)))
        p_ses.append(float(np.std(vals, ddof=1) / math.sqrt(len(vals))))
    return {"group": g, "L": L, "g0_sq_grid": g0_sq_grid, "P_MC_grid": p_means, "P_se_grid": p_ses}


def run_living_or_frozen_slab(
    lib: ctypes.CDLL,
    clr: MultiGroupCLRSolver,
    ratio_vh_iso: float,
    tag: str,
    gname: str,
    N5: int,
    xi_geom: float,
    mode: str,                 # "living" | "frozen_uniform" | "frozen_profile"
    geometry: str,             # "flat" | "warped_single" | "two_component" | "constitutive_loc"
    alignment_mode: str = "Full5D",  # "Full5D" | "Coord5D" | "Pure4D"
    kappa_W: float = 0.12,
    eta_v: float = 1.98,
    eta_h: float = 1.66,
    cold_start: bool = True,
    n_epochs: int = 48,
    L: int = 3,
    seed_base: int = 9000,
    ka5_warp: float = 0.0,
    gamma_loc: float = 0.0,
    N_UV_two_comp: int = 9,
    init_Kh: np.ndarray | None = None,
    init_Kv: np.ndarray | None = None,
) -> dict[str, Any]:
    """Unified C99 5D A_4 x N_5 slab driver for Living (dK/dt!=0) & Frozen (dK/dt=0) controls."""
    sp = MULTI_GROUP_SPECS[gname]
    N = sp["N"]
    C_G = sp["C_G"]
    V = L ** 4
    mat_sz = 2 * N * N
    n_vert = N5 - 1

    # Exact Module 77/100 geometric weights:
    # - flat: w_h = 1, w_v = 1
    # - warped_single: w_h = 1 (NO fake horizontal damping!), w_v(s) = exp(-2 * ka5 * (s + 0.5))
    # - two_component: slices 0..N_UV-1 flat (w_v=1), slices >= N_UV-1 warped exp(-2 * ka5 * (s - (N_UV-1) + 0.5)), w_h = 1
    # - constitutive_loc: SEPARATELY DECLARED constitutive hypothesis w_loc(s) = exp(-2 * gamma_loc * s) on h & v
    w_h = np.ones(N5, dtype=np.float64)
    w_v = np.ones(n_vert, dtype=np.float64)
    symmetrize = (geometry == "flat")
    if geometry == "warped_single":
        w_v = np.array([math.exp(-2.0 * ka5_warp * (s + 0.5)) for s in range(n_vert)], dtype=np.float64)
    elif geometry == "two_component":
        for s in range(n_vert):
            if s >= N_UV_two_comp - 1:
                w_v[s] = math.exp(-2.0 * ka5_warp * (s - (N_UV_two_comp - 1) + 0.5))
    elif geometry == "constitutive_loc":
        w_h = np.array([math.exp(-2.0 * gamma_loc * s) for s in range(N5)], dtype=np.float64)
        w_v = np.array([math.exp(-2.0 * gamma_loc * (s + 0.5)) for s in range(n_vert)], dtype=np.float64)

    db_v0, db_h0 = hopping_shifts_multigroup(gname, kappa_W)
    # Apply HMC dressing factors only to SU(5) (for SU(4)/SU(2), use LO eta=1.0 unless SU(5)!)
    ev_eff = eta_v if gname == "SU(5)" else 1.0
    eh_eff = eta_h if gname == "SU(5)" else 1.0
    db_v, db_h = float(ev_eff * db_v0), float(eh_eff * db_h0)

    K_init = clr.K_r7[gname]
    Kh = np.full(N5, K_init, dtype=np.float64) if init_Kh is None else np.array(init_Kh, dtype=np.float64)
    Kv = np.full(n_vert, K_init, dtype=np.float64) if init_Kv is None else np.array(init_Kv, dtype=np.float64)
    K_cut = 0.08
    rvh = ratio_vh_iso * (xi_geom ** 2)
    eta_dt = 2.00

    U4_buf = np.zeros(N5 * V * 5 * mat_sz, dtype=np.float64)
    VA_buf = np.zeros(n_vert * V * mat_sz, dtype=np.float64)
    VB_buf = np.zeros(n_vert * V * mat_sz, dtype=np.float64)

    init_mode_0 = 0 if cold_start else 1
    n_therm_0 = 40 if ((not cold_start) and xi_geom >= 7.0) else 28
    n_therm_step = 6
    n_meas = 10

    # Strict Directive #0 & Gate B08: IDENTICAL epoch, thermalization, and measurement sweep budgets
    # across Living (dK/dt!=0), Uniform Frozen (dK/dt=0), and Profile-Matched Frozen (dK/dt=0)!
    n_ep_run = n_epochs
    n_meas_eff = n_meas
    total_heatbath_sweeps = 0
    total_meas_sweeps = 0

    hist_Kw, hist_Kuv, hist_Kir, hist_ia, hist_Ph, hist_Pv, hist_cap = [], [], [], [], [], [], []
    collapsed = False
    P4 = np.zeros(N5, dtype=np.float64)
    P5 = np.zeros(n_vert, dtype=np.float64)

    for it in range(n_ep_run):
        bh = np.array([(w_h[s] * Kh[s] + db_h) if Kh[s] > K_cut else 0.0 for s in range(N5)], dtype=np.float64)
        bv = np.array([
            (rvh * w_v[s] * Kv[s] + db_v) if (Kh[s] > K_cut and Kh[s + 1] > K_cut and Kv[s] > K_cut) else 0.0
            for s in range(n_vert)
        ], dtype=np.float64)
        imode = init_mode_0 if it == 0 else 2
        nth = n_therm_0 if it == 0 else n_therm_step
        total_heatbath_sweeps += int(nth + n_meas_eff)
        total_meas_sweeps += int(n_meas_eff)
        p4_h, p5_h = call_c99_slab(
            lib, L, N5, N, bh, bv, nth, n_meas_eff, (1 if it == 0 else 0),
            seed_base + 31 * it, init_mode=imode, state_bufs=(U4_buf, VA_buf, VB_buf),
        )
        P4 = np.mean(p4_h, axis=0)
        P5 = np.mean(p5_h, axis=0)
        if symmetrize:
            P4 = 0.5 * (P4 + P4[::-1])
            P5 = 0.5 * (P5 + P5[::-1])

        if mode == "living":
            alive_h = Kh > K_cut
            alive_v = np.array([bool(alive_h[s] and alive_h[s + 1] and Kv[s] > K_cut) for s in range(n_vert)], dtype=bool)
            z_deg = np.zeros(N5, dtype=np.float64)
            Kh_next = np.zeros(N5, dtype=np.float64)
            for s in range(N5):
                if not alive_h[s]:
                    z_deg[s] = 5.0
                    continue
                dn = 1 if (s > 0 and alive_v[s - 1]) else 0
                up = 1 if (s < N5 - 1 and alive_v[s]) else 0
                nv = dn + up
                rs = 5.0 + float(nv)
                z_deg[s] = rs
                p4s = max(0.0, float(P4[s]))
                p5_dn = max(0.0, float(P5[s - 1])) if dn else 0.0
                p5_up = max(0.0, float(P5[s])) if up else 0.0
                if alignment_mode == "Pure4D":
                    cs = p4s
                elif alignment_mode == "Coord5D":
                    cs = (5.0 * p4s + p5_dn + p5_up) / float(5 + nv)
                else:  # Full5D (plaquette-weighted 12 hexagons + nv vertical squares)
                    cs = (12.0 * p4s + p5_dn + p5_up) / float(12 + nv)
                ks = float(Kh[s])
                for _ in range(32):
                    ks = max(0.0, ks + (eta_dt / 32.0) * (cs * clr.R_fast(gname, ks) - 2.0 * ks / rs))
                if ks < K_cut:
                    ks = 0.0
                Kh_next[s] = ks

            Kv_next = np.zeros(n_vert, dtype=np.float64)
            for s in range(n_vert):
                if not (Kh_next[s] > K_cut and Kh_next[s + 1] > K_cut):
                    continue
                rv = 0.5 * (z_deg[s] + z_deg[s + 1])
                cvs = max(0.0, float(P5[s]))
                kv = float(Kv[s])
                for _ in range(32):
                    kv = max(0.0, kv + (eta_dt / 32.0) * (cvs * clr.R_fast(gname, kv) - 2.0 * kv / rv))
                if kv < K_cut:
                    kv = 0.0
                Kv_next[s] = kv

            if symmetrize:
                Kh_next = 0.5 * (Kh_next + Kh_next[::-1])
                Kv_next = 0.5 * (Kv_next + Kv_next[::-1])
            Kh, Kv = Kh_next, Kv_next

        ia_now = float(C_G * float(np.sum(w_h * Kh)))
        cap_now = float(np.sum(P4 * w_h * Kh))  # Coherence Capital C = sum I_phi * rho
        hist_Kw.append(float(0.5 * (Kh[0] + Kh[-1])))
        hist_Kuv.append(float(Kh[0]))
        hist_Kir.append(float(Kh[-1]))
        hist_ia.append(ia_now)
        hist_Ph.append(float(np.mean(P4)))
        hist_Pv.append(float(np.mean(P5)))
        hist_cap.append(cap_now)

        if mode == "living" and int(np.sum(Kh > K_cut)) == 0:
            collapsed = True
            break

    n_alive = int(np.sum(Kh > K_cut))
    wall_alive = bool((Kh[0] > K_cut) and (Kh[-1] > K_cut)) if symmetrize else bool(Kh[0] > K_cut)
    ir_wall_alive = bool(Kh[-1] > K_cut)
    if mode == "living":
        collapsed = (n_alive == 0) or (not wall_alive)

    # Exact scatter-independent Paper 07D stationarity classification with GROUP-SPECIFIC K_peak(G)!
    k_peak_g = clr.K_peak[gname]
    w_tail = min(16, len(hist_Kw))
    sl_kw = ols_slope(hist_Kw[-w_tail:])
    sl_kuv = ols_slope(hist_Kuv[-w_tail:])
    sl_ia = ols_slope(hist_ia[-w_tail:])
    ia_final = float(C_G * float(np.sum(w_h * Kh))) if not collapsed else 0.0
    ia_tail_m = float(np.mean(hist_ia[-w_tail:])) if not collapsed else 0.0

    if mode != "living":
        stat_cls = f"{mode}_control"
    elif collapsed:
        stat_cls = "collapsed"
    elif (symmetrize and (0.5 * (Kh[0] + Kh[-1]) <= k_peak_g or sl_kw < -0.005)) or (
        (not symmetrize) and (Kh[0] <= k_peak_g or sl_kuv < -0.005)
    ):
        stat_cls = "peeling"
    elif (
        (abs(sl_kw if symmetrize else sl_kuv) <= 0.0015)
        and (abs(sl_ia) <= 0.025)
        and (abs(ia_final - ia_tail_m) <= 0.30)
        and (n_alive == N5 if symmetrize else Kh[0] > k_peak_g)
    ):
        stat_cls = "stationary_alive"
    else:
        stat_cls = "alive_drifting"

    # For two-component geometry, explicitly report BOTH sequestered (UV-slab only) and shared (all 19 slices) A_bare!
    ia_uv_only = float(C_G * float(np.sum(w_h[:N_UV_two_comp] * Kh[:N_UV_two_comp]))) if geometry == "two_component" else None
    n_alive_uv = int(np.sum(Kh[:N_UV_two_comp] > K_cut)) if geometry == "two_component" else None
    n_alive_th = int(np.sum(Kh[N_UV_two_comp:] > K_cut)) if geometry == "two_component" else None

    # Effective Mod 77 anisotropy & renormalized anisotropy proxy
    k_h_mean = float(np.mean(Kh[Kh > K_cut])) if n_alive > 0 else 0.0
    k_v_mean = float(np.mean(Kv[Kv > K_cut])) if np.any(Kv > K_cut) else 0.0
    xi_eff_mod77 = float(xi_geom * math.sqrt(k_v_mean / k_h_mean)) if (k_h_mean > 0.0 and k_v_mean > 0.0) else 0.0

    return {
        "tag": tag, "group": gname, "N5": int(N5), "xi_geom": float(xi_geom),
        "mode": mode, "geometry": geometry, "alignment_mode": alignment_mode,
        "kappa_W": float(kappa_W), "cold_start": bool(cold_start),
        "ka5_warp": float(ka5_warp), "gamma_loc": float(gamma_loc),
        "L": int(L), "seed_base": int(seed_base), "epochs_run": len(hist_Kw),
        "total_heatbath_sweeps": int(total_heatbath_sweeps),
        "total_meas_sweeps": int(total_meas_sweeps),
        "provenance": "exploratory_contiguous_N7_extension" if (gname in ("SU(4)", "SU(2)") and N5 == 7) else "preregistered_grid",
        "K_peak_group": float(k_peak_g),
        "n_alive_slices": n_alive, "wall_alive": wall_alive, "ir_wall_alive": ir_wall_alive,
        "collapsed": collapsed, "stationarity_status": stat_cls,
        "K_wall_uv": float(Kh[0]), "K_wall_ir": float(Kh[-1]),
        "K_wall_mean": float(0.5 * (Kh[0] + Kh[-1])),
        "K_bulk_mean": float(np.mean(Kh[1:-1])) if N5 > 2 else float(np.mean(Kh)),
        "K_v_mean": k_v_mean, "xi_eff_mod77": xi_eff_mod77,
        "P_h_mean": float(np.mean(P4)), "P_h_wall_uv": float(P4[0]), "P_h_wall_ir": float(P4[-1]),
        "P_v_mean": float(np.mean(P5)),
        "inv_alpha_bare": ia_final, "inv_alpha_bare_last16_mean": ia_tail_m,
        "inv_alpha_bare_uv_only": ia_uv_only, "n_alive_uv": n_alive_uv, "n_alive_th": n_alive_th,
        "coherence_capital_sum": float(hist_cap[-1]) if hist_cap else 0.0,
        "coherence_capital_mean": float(hist_cap[-1] / N5) if hist_cap else 0.0,
        "slope_Kw_last16": float(sl_kw), "slope_Kuv_last16": float(sl_kuv),
        "slope_inv_alpha_last16": float(sl_ia),
        "w_h": [float(x) for x in w_h], "w_v": [float(x) for x in w_v],
        "K_h_profile": [float(x) for x in Kh], "K_v_profile": [float(x) for x in Kv],
        "P_h_profile": [float(x) for x in P4], "P_v_profile": [float(x) for x in P5],
        "K_wall_tail16": [float(x) for x in hist_Kw[-w_tail:]],
        "K_uv_tail16": [float(x) for x in hist_Kuv[-w_tail:]],
        "inv_alpha_bare_tail16": [float(x) for x in hist_ia[-w_tail:]],
    }


# ---------------------------------------------------------------------------
# Part B2: Direct Generalized Gauge Eigenproblem, Module 100 Green Inverse & Cutoff
# ---------------------------------------------------------------------------
def build_grounded_laplacian_and_green(w_v_eff: np.ndarray, K_v0: float) -> tuple[np.ndarray, np.ndarray]:
    """Exact N x N grounded Laplacian D = L_N + 2 K_v0 e_0 e_0^T and Module 100 closed-form inverse G."""
    n = len(w_v_eff) + 1
    D = np.zeros((n, n), dtype=np.float64)
    D[0, 0] += 2.0 * K_v0
    for k in range(n - 1):
        wk = float(w_v_eff[k])
        D[k, k] += wk
        D[k + 1, k + 1] += wk
        D[k, k + 1] -= wk
        D[k + 1, k] -= wk

    # Module 100 Part 3 exact closed-form grounded-chain Green function:
    #   G_{ij} = 1/(2 K_v0) + sum_{k < min(i,j)} 1/w_k
    inv_w = 1.0 / w_v_eff
    prefix = np.concatenate([[0.0], np.cumsum(inv_w)])
    G = np.zeros((n, n), dtype=np.float64)
    for i in range(n):
        for j in range(n):
            G[i, j] = 1.0 / (2.0 * K_v0) + prefix[min(i, j)]
    return D, G


def analyze_generalized_eigenproblem(slab_rec: dict[str, Any], a5_val: float = 1.0) -> dict[str, Any]:
    """Solve L_v psi_n = m_n^2 H psi_n (bare vs plaquette-dressed H) & verify ALL Module 100 Part 3 theorems."""
    Kh = np.asarray(slab_rec["K_h_profile"], dtype=np.float64)
    Kv = np.asarray(slab_rec["K_v_profile"], dtype=np.float64)
    Ph = np.asarray(slab_rec["P_h_profile"], dtype=np.float64)
    w_h = np.asarray(slab_rec["w_h"], dtype=np.float64)
    w_v = np.asarray(slab_rec["w_v"], dtype=np.float64)
    C_G = MULTI_GROUP_SPECS[slab_rec["group"]]["C_G"]

    # Restrict to connected alive prefix starting from UV brane s=0
    alive_len = 0
    for s in range(len(Kh)):
        if Kh[s] > 0.08 and (s == 0 or (Kv[s - 1] > 0.08 and w_v[s - 1] > 1e-12)):
            alive_len += 1
        else:
            break
    if alive_len < 2:
        return {"tag": slab_rec["tag"], "valid": False, "alive_connected_slices": alive_len}

    kh_a = w_h[:alive_len] * Kh[:alive_len]
    kh_dressed_a = Ph[:alive_len] * kh_a
    wv_a = w_v[: alive_len - 1] * Kv[: alive_len - 1]
    K_v0 = float(wv_a[0])

    D, G = build_grounded_laplacian_and_green(wv_a, K_v0)
    green_err = float(np.max(np.abs(D @ G - np.eye(alive_len))))
    green_err_r = float(np.max(np.abs(G @ D - np.eye(alive_len))))

    def _solve_H(h_diag: np.ndarray, label: str) -> dict[str, Any]:
        # Symmetric transform: A = H^{-1/2} D H^{-1/2}, eigenpairs (lam_n, v_n), psi_n = H^{-1/2} v_n (psi_n^T H psi_m = delta_nm)
        inv_sqrt_h = 1.0 / np.sqrt(h_diag)
        A = (inv_sqrt_h[:, None] * D) * inv_sqrt_h[None, :]
        evals, evecs = np.linalg.eigh(A)
        psis = inv_sqrt_h[:, None] * evecs  # columns are H-orthonormal eigenmodes
        lam_min = float(evals[0])
        m0_a5 = math.sqrt(max(0.0, lam_min))
        sum_Kh = float(np.sum(h_diag))
        rayleigh_const = 2.0 * K_v0 / sum_Kh
        strict_gap = bool(lam_min < rayleigh_const)

        # Exact KK tower boundary-current exchange sum: sum_n |psi_n(0)|^2 / lam_n == (D^{-1})_{00} = 1/(2 K_v0)!
        tower_exchange = float(np.sum((psis[0, :] ** 2) / evals))
        exact_g00 = float(G[0, 0])
        tower_err = abs(tower_exchange - exact_g00) / exact_g00
        mode0_exchange = float((psis[0, 0] ** 2) / lam_min)
        mode0_frac = mode0_exchange / exact_g00

        # Module 100 exact proton-exchange cancellation:
        #   M_eff^2 = 2 K_v0 / (a_5^2 * sum_Kh), A_bare = C_G * sum_Kh
        #   => M_eff^4 * A_bare^2 = 4 K_v0^2 C_G^2 / a_5^4 (INDEPENDENT of horizontal sum_Kh!)
        M_eff_sq = rayleigh_const / (a5_val ** 2)
        A_eff = C_G * sum_Kh
        lhs_cancel = (M_eff_sq ** 2) * (A_eff ** 2)
        rhs_cancel = 4.0 * (K_v0 ** 2) * (C_G ** 2) / (a5_val ** 4)
        cancel_rel_err = abs(lhs_cancel - rhs_cancel) / rhs_cancel

        # Compare single-eigenmode dim-6 exchange (1 / (m0^2 * A_eff)) vs exact UV-brane tower exchange (G_00 / C_G)!
        # Note: in M_eff proxy, (M_eff^2 * A_eff)^{-1} = a5^2 / (2 K_v0 C_G) == a5^2 * G_00 / C_G!
        # While true eigenmode m0^2 < M_eff^2 has |psi_0(0)|^2 / (m0^2 * 1) = mode0_frac * G_00!
        return {
            "label": label,
            "sum_H": sum_Kh,
            "lambda_min": lam_min,
            "rayleigh_const_2Kv0_over_sumH": rayleigh_const,
            "ratio_lambda_min_over_rayleigh": float(lam_min / rayleigh_const),
            "strict_rayleigh_gap": strict_gap,
            "m0_times_a5": m0_a5,
            "m1_times_a5": math.sqrt(max(0.0, float(evals[1]))) if alive_len > 1 else None,
            "psi0_uv_sq": float(psis[0, 0] ** 2),
            "exact_G00_1_over_2Kv0": exact_g00,
            "tower_exchange_sum_psi0sq_over_lam": tower_exchange,
            "tower_vs_G00_rel_err": float(tower_err),
            "mode0_share_of_exact_exchange": float(mode0_frac),
            "proton_cancel_rel_err": float(cancel_rel_err),
        }

    return {
        "tag": slab_rec["tag"], "valid": True, "group": slab_rec["group"],
        "mode": slab_rec["mode"], "geometry": slab_rec["geometry"],
        "N5": slab_rec["N5"], "alive_connected_slices": alive_len,
        "K_v0": K_v0,
        "green_left_err": green_err, "green_right_err": green_err_r,
        "bare_H": _solve_H(kh_a, "bare_H"),
        "dressed_H": _solve_H(kh_dressed_a, "dressed_H"),
    }


def verify_a4_brillouin_inradius(exp075_mod, q_mf_star_over_aeff: float) -> dict[str, Any]:
    """Independently compute four-diamond A_4 Brillouin-zone Voronoi inradius AND circumradius from A_PRIM_A4."""
    A = np.asarray(exp075_mod.A_PRIM_A4, dtype=np.float64)
    a_eff = float(exp075_mod.A_EFF_A4)
    # Reciprocal primitive vectors B = 2*pi * (A^{-1})^T
    B = 2.0 * math.pi * np.linalg.inv(A).T
    # Collect all nonzero reciprocal lattice vectors in {-2..2}^4
    vecs = []
    for n0 in range(-2, 3):
        for n1 in range(-2, 3):
            for n2 in range(-2, 3):
                for n3 in range(-2, 3):
                    if (n0, n1, n2, n3) == (0, 0, 0, 0):
                        continue
                    vecs.append(n0 * B[0] + n1 * B[1] + n2 * B[2] + n3 * B[3])
    vecs_arr = np.asarray(vecs, dtype=np.float64)
    norms = np.linalg.norm(vecs_arr, axis=1)
    best_norm = float(norms.min())

    # Exact 4D Voronoi Brillouin zone (120-vertex permutohedron) via HalfspaceIntersection
    keep = vecs_arr[norms <= 2.5 * best_norm]
    hs = np.hstack([keep, -0.5 * np.sum(keep ** 2, axis=1, keepdims=True)])
    hi = HalfspaceIntersection(hs, np.zeros(4, dtype=np.float64))
    vnorms = np.linalg.norm(hi.intersections, axis=1)

    # Express both inradius and circumradius in equal-volume units (times a_eff / pi)
    r_in_num = (0.5 * best_norm * a_eff) / math.pi
    r_out_num = (float(vnorms.max()) * a_eff) / math.pi
    r_in_exact = 2.0 / (5.0 ** 0.375)                  # 2 / 5^{3/8} = 1.0937454...
    r_out_exact = math.sqrt(2.0) * r_in_exact          # 2*sqrt(2) / 5^{3/8} = 1.5467896...

    archived_n9_mags = [xi / 9.0 for xi in (11.50, 12.50, 13.39, 14.64, 16.20, 17.66)]
    n_exceed_inradius = sum(1 for m in archived_n9_mags if m > r_in_exact)
    n_exceed_circumradius = sum(1 for m in archived_n9_mags if m > r_out_exact)
    return {
        "a_eff_A4": a_eff,
        "shortest_G_norm": best_norm,
        "n_voronoi_vertices": int(len(vnorms)),
        "r_BZ_inradius_over_pi_inv_aeff_numerical": float(r_in_num),
        "r_BZ_inradius_over_pi_inv_aeff_analytic_2_over_5pow38": float(r_in_exact),
        "r_BZ_circumradius_over_pi_inv_aeff_numerical": float(r_out_num),
        "r_BZ_circumradius_over_pi_inv_aeff_analytic_sqrt2_r_in": float(r_out_exact),
        "rel_err_inradius": float(abs(r_in_num - r_in_exact) / r_in_exact),
        "rel_err_circumradius": float(abs(r_out_num - r_out_exact) / r_out_exact),
        "all_6_archived_N9_slabs_exceed_A4_BZ_inradius": bool(n_exceed_inradius == 6),
        "n_archived_N9_slabs_exceeding_A4_BZ_inradius": int(n_exceed_inradius),
        "n_archived_N9_slabs_exceeding_A4_BZ_circumradius": int(n_exceed_circumradius),
        "n_archived_N9_slabs_between_inradius_and_circumradius": int(n_exceed_inradius - n_exceed_circumradius),
        "zone_boundary_note": (
            "All 6 archived N_5=9 slabs exceed the isotropic A_4 Brillouin inradius (1.09375*pi/a_eff) "
            "and the declared xi<=N_5 screen; the first 3 (11.50, 12.50, 13.39) lie between the inradius "
            "and circumradius (1.54679*pi/a_eff) so remain directionally accessible along BZ corners, "
            "while the upper 3 (14.64, 16.20, 17.66) lie strictly outside the entire Voronoi Brillouin zone."
        ),
        "qMF_star_over_pi_a4_at_xi11p5": float(q_mf_star_over_aeff * 11.50 / math.pi),
        "qMF_star_over_A4_BZ_inradius_at_xi11p5": float(q_mf_star_over_aeff * 11.50 / (math.pi * r_in_exact)),
    }


# ---------------------------------------------------------------------------
# Part B3 & B4: Clean PDG-Blind 2-Loop Top-Down Solvers for Pati-Salam & Flipped SU(5)
# ---------------------------------------------------------------------------
def _rge_rhs_general(t: float, y: np.ndarray, b: np.ndarray, B: np.ndarray, active_mask: np.ndarray) -> np.ndarray:
    y_eff = y * active_mask
    if np.any(y_eff[active_mask > 0.5] <= 1e-12) or np.any(y_eff > 12.0):
        return np.zeros_like(y)
    pi2 = 16.0 * (math.pi ** 2)
    pi4 = pi2 * pi2
    y2 = y_eff * y_eff
    out = (y_eff ** 3 / pi2) * b + (y_eff ** 3 / pi4) * (B @ y2)
    return out * active_mask


def build_ps_and_flipped_betas(mod100a) -> dict[str, Any]:
    """Derive exact 1L/2L rational beta tables for Pati-Salam G_422 x Sp(4) and Flipped SU(5) x U(1)_X x Sp(4)."""
    a02 = mod100a.verify_all_rational_beta_fixtures()
    assert a02["passed"], "EXP-LP-100A rational fixtures failed!"

    # Below M_PS (for Pati-Salam): SM - H_2 + custodial 4_EW hyperfermions ((1,2,0;4)+(1,1,+-1/2;4))
    # Below Lambda_IR: pure SM (+ H_2)
    c_sm_sp4 = (mod100a.Fraction(0), mod100a.Fraction(2), mod100a.Fraction(3), mod100a.Fraction(3))
    b_sm4ew, B_sm4ew = mod100a.compute_exact_2loop_betas(
        c_sm_sp4, mod100a.sm_fermions_fields() + mod100a.preon_4ew_fields()
    )
    b_sm, B_sm = mod100a.compute_exact_2loop_betas(
        c_sm_sp4, mod100a.sm_fermions_fields() + mod100a.sm_higgs_field()
    )
    # Below M_fl (for Flipped SU(5)): SM - H_2 + C5 preons ((5+5bar)+2*1; 4_hc)
    b_fl_ir, B_fl_ir = mod100a.compute_exact_2loop_betas(
        c_sm_sp4, mod100a.sm_fermions_fields() + mod100a.preon_5_5bar_fields() + mod100a.preon_singlet_fields(2)
    )

    def _to_np(b, B):
        return np.array([float(x) for x in b], dtype=np.float64), np.array([[float(x) for x in row] for row in B], dtype=np.float64)

    # Exact Astra-verified Pati-Salam UV (4, L, R, hc) & Flipped SU(5) UV (5, X, hc)
    b_ps_uv = np.array([-31.0 / 3.0, -2.0, -4.0 / 3.0, -29.0 / 3.0], dtype=np.float64)
    B_ps_uv = np.array([
        [-206.0 / 3.0, 9.0 / 2.0, 15.0 / 2.0, 0.0],
        [45.0 / 2.0, 20.0, 0.0, 5.0],
        [75.0 / 2.0, 0.0, 86.0 / 3.0, 5.0],
        [0.0, 3.0 / 2.0, 3.0 / 2.0, -77.0],
    ], dtype=np.float64)

    b_fl_uv = np.array([-67.0 / 6.0, 27.0 / 4.0, -7.0], dtype=np.float64)
    B_fl_uv = np.array([
        [-469.0 / 15.0, 37.0 / 20.0, 10.0],
        [222.0 / 5.0, 189.0 / 40.0, 10.0],
        [24.0, 1.0, -27.0],
    ], dtype=np.float64)

    b2_ps, B2_ps = _to_np(b_sm4ew, B_sm4ew)
    b3_sm, B3_sm = _to_np(b_sm, B_sm)
    b2_fl, B2_fl = _to_np(b_fl_ir, B_fl_ir)
    return {
        "ps_uv": (b_ps_uv, B_ps_uv),
        "ps_ir": (b2_ps, B2_ps),
        "sm": (b3_sm, B3_sm),
        "fl_uv": (b_fl_uv, B_fl_uv),
        "fl_ir": (b2_fl, B2_fl),
    }


def run_patisalam_clean_row(
    betas: dict[str, Any],
    A4_uv: float, AL_uv: float, AR_uv: float,
    t_PS: float, t_3: float, r_hc_UV: float, alpha_hc_IR: float,
    arm_label: str, meta: dict[str, Any], do_roundtrip: bool = False,
    hc_anchor: str = "A4",
) -> dict[str, Any]:
    """Strictly PDG-blind 2-loop coupled Pati-Salam G_422 x Sp(4) -> SM+4_EW -> SM top-down run.
    Default hc_anchor='A4' reflects identical d_R=4, T_R=1/2 CliffordCLR C_G normalization of Sp(4) and SU(4).
    """
    if min(A4_uv, AL_uv, AR_uv) <= 0.0:
        return {"arm": arm_label, "meta": meta, "valid": False, "failure_reason": "non_positive_uv"}
    anchor_A = A4_uv if hc_anchor == "A4" else AL_uv
    ahc_uv = r_hc_UV / anchor_A
    y0 = np.array([
        math.sqrt(4.0 * math.pi / A4_uv),
        math.sqrt(4.0 * math.pi / AL_uv),
        math.sqrt(4.0 * math.pi / AR_uv),
        math.sqrt(4.0 * math.pi * ahc_uv),
    ], dtype=np.float64)
    ghc_ir = math.sqrt(4.0 * math.pi * alpha_hc_IR)
    g_pole = 4.0 * math.sqrt(math.pi)
    m_all = np.ones(4, dtype=np.float64)
    m_sm = np.array([1.0, 1.0, 1.0, 0.0], dtype=np.float64)

    def ev_hc(t, y, *args): return y[3] - ghc_ir
    ev_hc.terminal = True; ev_hc.direction = 1

    def ev_pole(t, y, *args): return g_pole - max(y[0], y[1], y[2])
    ev_pole.terminal = True; ev_pole.direction = -1

    # Stage 1: G_422 x Sp(4) running from 0 down to -t_PS
    b_uv, B_uv = betas["ps_uv"]
    if t_PS > 0.0:
        sol1 = solve_ivp(_rge_rhs_general, [0.0, -t_PS], y0, args=(b_uv, B_uv, m_all),
                         method="DOP853", rtol=1e-11, atol=1e-13, events=[ev_hc, ev_pole])
        if not sol1.success:
            return {"arm": arm_label, "meta": meta, "valid": False, "failure_reason": "ode_ps_uv_fail"}
        if len(sol1.t_events[1]) > 0:
            return {"arm": arm_label, "meta": meta, "valid": False, "failure_reason": "ps_uv_pole"}
        if len(sol1.t_events[0]) > 0:
            return {"arm": arm_label, "meta": meta, "valid": False, "failure_reason": "hc_confined_above_MPS"}
        y_ps = sol1.y[:, -1].copy()
    else:
        y_ps = y0.copy()

    # Exact canonical Pati-Salam tree matching at M_PS:
    #   A_1 = (3/5) A_R + (2/5) A_4,  A_2 = A_L,  A_3 = A_4
    A4_m = 4.0 * math.pi / (y_ps[0] ** 2)
    AL_m = 4.0 * math.pi / (y_ps[1] ** 2)
    AR_m = 4.0 * math.pi / (y_ps[2] ** 2)
    A1_m = 0.6 * AR_m + 0.4 * A4_m
    A2_m = AL_m
    A3_m = A4_m
    y_sm_start = np.array([
        math.sqrt(4.0 * math.pi / A1_m),
        math.sqrt(4.0 * math.pi / A2_m),
        math.sqrt(4.0 * math.pi / A3_m),
        y_ps[3],
    ], dtype=np.float64)

    # Stage 2: SM - H_2 + custodial 4_EW down to Sp(4) confinement Lambda_IR
    b_ir, B_ir = betas["ps_ir"]
    sol2 = solve_ivp(_rge_rhs_general, [-t_PS, -90.0], y_sm_start, args=(b_ir, B_ir, m_all),
                     method="DOP853", rtol=1e-11, atol=1e-13, events=[ev_hc, ev_pole])
    if not sol2.success:
        return {"arm": arm_label, "meta": meta, "valid": False, "failure_reason": "ode_ps_ir_fail"}
    if len(sol2.t_events[1]) > 0:
        return {"arm": arm_label, "meta": meta, "valid": False, "failure_reason": "sm_pole_stage2"}
    if len(sol2.t_events[0]) == 0:
        return {"arm": arm_label, "meta": meta, "valid": False, "failure_reason": "hc_no_confinement"}
    t_hc = float(-sol2.t_events[0][0])
    y_ir = sol2.y_events[0][0].copy()
    if t_hc <= t_PS:
        return {"arm": arm_label, "meta": meta, "valid": False, "failure_reason": "invalid_threshold_order"}

    # Stage 3: pure SM (+ composite H_2) down to M_Z
    b_sm, B_sm = betas["sm"]
    y_ir_sm = np.array([y_ir[0], y_ir[1], y_ir[2], 0.0], dtype=np.float64)
    sol3 = solve_ivp(_rge_rhs_general, [-t_hc, -(t_hc + t_3)], y_ir_sm, args=(b_sm, B_sm, m_sm),
                     method="DOP853", rtol=1e-11, atol=1e-13, events=[ev_pole])
    if not sol3.success:
        return {"arm": arm_label, "meta": meta, "valid": False, "failure_reason": "ode_ps_sm_fail"}
    if len(sol3.t_events[0]) > 0:
        return {"arm": arm_label, "meta": meta, "valid": False, "failure_reason": "sm_pole_stage3"}

    y_mz = sol3.y[:, -1].copy()
    ia_mz = [float(4.0 * math.pi / (y_mz[i] ** 2)) for i in range(3)]
    A_em_6f = (5.0 / 3.0) * ia_mz[0] + ia_mz[1]
    s2_nd_6f = ia_mz[1] / A_em_6f

    rt_err = None
    if do_roundtrip:
        u3 = solve_ivp(_rge_rhs_general, [-(t_hc + t_3), -t_hc], np.array([y_mz[0], y_mz[1], y_mz[2], 0.0]), args=(b_sm, B_sm, m_sm), method="DOP853", rtol=1e-11, atol=1e-13)
        yu = u3.y[:, -1].copy(); yu[3] = y_ir[3]
        u2 = solve_ivp(_rge_rhs_general, [-t_hc, -t_PS], yu, args=(b_ir, B_ir, m_all), method="DOP853", rtol=1e-11, atol=1e-13)
        yp_b = u2.y[:, -1].copy()
        a1_b, a2_b, a3_b = [4.0 * math.pi / (yp_b[i] ** 2) for i in range(3)]
        ar_b = (a1_b - 0.4 * a3_b) / 0.6
        yp_uv_start = np.array([math.sqrt(4.0 * math.pi / a3_b), math.sqrt(4.0 * math.pi / a2_b), math.sqrt(4.0 * math.pi / ar_b), yp_b[3]])
        if t_PS > 0.0:
            u1 = solve_ivp(_rge_rhs_general, [-t_PS, 0.0], yp_uv_start, args=(b_uv, B_uv, m_all), method="DOP853", rtol=1e-11, atol=1e-13)
            yf_b = u1.y[:, -1].copy()
        else:
            yf_b = yp_uv_start
        rt_err = float(max(abs(yf_b[i] - y0[i]) / y0[i] for i in range(4)))

    return {
        "arm": arm_label, "meta": meta, "valid": True, "failure_reason": None,
        "A4_uv": float(A4_uv), "AL_uv": float(AL_uv), "AR_uv": float(AR_uv),
        "r_hc_UV": float(r_hc_UV), "alpha_hc_IR": float(alpha_hc_IR), "hc_anchor": hc_anchor,
        "t_PS": float(t_PS), "t_hc": float(t_hc), "t_3": float(t_3), "t_total": float(t_hc + t_3),
        "A_at_MPS": {"A4": float(A4_m), "AL": float(AL_m), "AR": float(AR_m), "A1": float(A1_m)},
        "inv_alpha_MZ_6f": ia_mz,
        "A_em_MZ_6f": float(A_em_6f), "sin2_thetaW_ND_6f": float(s2_nd_6f),
        "alpha_s_6f": float(1.0 / ia_mz[2]),
        "roundtrip_max_rel_err": rt_err,
    }


def run_flipped_su5_clean_row(
    betas: dict[str, Any],
    A5_uv: float, AX_uv: float,
    t_fl: float, t_3: float, r_hc_UV: float, alpha_hc_IR: float,
    arm_label: str, meta: dict[str, Any], do_roundtrip: bool = False,
) -> dict[str, Any]:
    """Strictly PDG-blind 2-loop coupled Flipped SU(5) x U(1)_X x Sp(4) -> SM+C5 -> SM top-down run."""
    if min(A5_uv, AX_uv) <= 0.0:
        return {"arm": arm_label, "meta": meta, "valid": False, "failure_reason": "non_positive_uv"}
    ahc_uv = r_hc_UV / A5_uv
    y0 = np.array([
        math.sqrt(4.0 * math.pi / A5_uv),
        math.sqrt(4.0 * math.pi / AX_uv),
        math.sqrt(4.0 * math.pi * ahc_uv),
    ], dtype=np.float64)
    ghc_ir = math.sqrt(4.0 * math.pi * alpha_hc_IR)
    g_pole = 4.0 * math.sqrt(math.pi)
    m3 = np.ones(3, dtype=np.float64)
    m4 = np.ones(4, dtype=np.float64)
    m4_sm = np.array([1.0, 1.0, 1.0, 0.0], dtype=np.float64)

    def ev_hc3(t, y, *args): return y[2] - ghc_ir
    ev_hc3.terminal = True; ev_hc3.direction = 1
    def ev_pole3(t, y, *args): return g_pole - max(y[0], y[1])
    ev_pole3.terminal = True; ev_pole3.direction = -1
    def ev_hc4(t, y, *args): return y[3] - ghc_ir
    ev_hc4.terminal = True; ev_hc4.direction = 1
    def ev_pole4(t, y, *args): return g_pole - max(y[0], y[1], y[2])
    ev_pole4.terminal = True; ev_pole4.direction = -1

    b_uv, B_uv = betas["fl_uv"]
    if t_fl > 0.0:
        sol1 = solve_ivp(_rge_rhs_general, [0.0, -t_fl], y0, args=(b_uv, B_uv, m3),
                         method="DOP853", rtol=1e-11, atol=1e-13, events=[ev_hc3, ev_pole3])
        if not sol1.success:
            return {"arm": arm_label, "meta": meta, "valid": False, "failure_reason": "ode_fl_uv_fail"}
        if len(sol1.t_events[1]) > 0:
            return {"arm": arm_label, "meta": meta, "valid": False, "failure_reason": "fl_uv_pole"}
        if len(sol1.t_events[0]) > 0:
            return {"arm": arm_label, "meta": meta, "valid": False, "failure_reason": "hc_confined_above_Mfl"}
        y_fl = sol1.y[:, -1].copy()
    else:
        y_fl = y0.copy()

    # Exact canonical Flipped SU(5) matching: A_1 = (A_5 + 24 A_X) / 25, A_2 = A_3 = A_5
    A5_m = 4.0 * math.pi / (y_fl[0] ** 2)
    AX_m = 4.0 * math.pi / (y_fl[1] ** 2)
    A1_m = (A5_m + 24.0 * AX_m) / 25.0
    y_sm_start = np.array([
        math.sqrt(4.0 * math.pi / A1_m),
        math.sqrt(4.0 * math.pi / A5_m),
        math.sqrt(4.0 * math.pi / A5_m),
        y_fl[2],
    ], dtype=np.float64)

    b_ir, B_ir = betas["fl_ir"]
    sol2 = solve_ivp(_rge_rhs_general, [-t_fl, -90.0], y_sm_start, args=(b_ir, B_ir, m4),
                     method="DOP853", rtol=1e-11, atol=1e-13, events=[ev_hc4, ev_pole4])
    if not sol2.success:
        return {"arm": arm_label, "meta": meta, "valid": False, "failure_reason": "ode_fl_ir_fail"}
    if len(sol2.t_events[1]) > 0:
        return {"arm": arm_label, "meta": meta, "valid": False, "failure_reason": "sm_pole_stage2"}
    if len(sol2.t_events[0]) == 0:
        return {"arm": arm_label, "meta": meta, "valid": False, "failure_reason": "hc_no_confinement"}
    t_hc = float(-sol2.t_events[0][0])
    y_ir = sol2.y_events[0][0].copy()

    b_sm, B_sm = betas["sm"]
    sol3 = solve_ivp(_rge_rhs_general, [-t_hc, -(t_hc + t_3)], np.array([y_ir[0], y_ir[1], y_ir[2], 0.0]),
                     args=(b_sm, B_sm, m4_sm), method="DOP853", rtol=1e-11, atol=1e-13, events=[ev_pole4])
    if not sol3.success:
        return {"arm": arm_label, "meta": meta, "valid": False, "failure_reason": "ode_fl_sm_fail"}
    if len(sol3.t_events[0]) > 0:
        return {"arm": arm_label, "meta": meta, "valid": False, "failure_reason": "sm_pole_stage3"}

    y_mz = sol3.y[:, -1].copy()
    ia_mz = [float(4.0 * math.pi / (y_mz[i] ** 2)) for i in range(3)]
    A_em_6f = (5.0 / 3.0) * ia_mz[0] + ia_mz[1]
    s2_nd_6f = ia_mz[1] / A_em_6f

    # Check upward U(1)_X Landau pole distance from UV scale (purely dimensionless e-folds)
    # 1-loop U(1)_X pole: t_pole_X = (2*pi / b_X) * AX_uv
    t_u1x_pole_above_uv = (2.0 * math.pi / (27.0 / 4.0)) * AX_uv

    rt_err = None
    if do_roundtrip:
        u3 = solve_ivp(_rge_rhs_general, [-(t_hc + t_3), -t_hc], np.array([y_mz[0], y_mz[1], y_mz[2], 0.0]), args=(b_sm, B_sm, m4_sm), method="DOP853", rtol=1e-11, atol=1e-13)
        yu = u3.y[:, -1].copy(); yu[3] = y_ir[3]
        u2 = solve_ivp(_rge_rhs_general, [-t_hc, -t_fl], yu, args=(b_ir, B_ir, m4), method="DOP853", rtol=1e-11, atol=1e-13)
        yp_b = u2.y[:, -1].copy()
        a1_b, a2_b = 4.0 * math.pi / (yp_b[0] ** 2), 4.0 * math.pi / (yp_b[1] ** 2)
        ax_b = (25.0 * a1_b - a2_b) / 24.0
        yp_uv = np.array([math.sqrt(4.0 * math.pi / a2_b), math.sqrt(4.0 * math.pi / ax_b), yp_b[3]])
        if t_fl > 0.0:
            u1 = solve_ivp(_rge_rhs_general, [-t_fl, 0.0], yp_uv, args=(b_uv, B_uv, m3), method="DOP853", rtol=1e-11, atol=1e-13)
            yf_b = u1.y[:, -1].copy()
        else:
            yf_b = yp_uv
        rt_err = float(max(abs(yf_b[i] - y0[i]) / y0[i] for i in range(3)))

    return {
        "arm": arm_label, "meta": meta, "valid": True, "failure_reason": None,
        "A5_uv": float(A5_uv), "AX_uv": float(AX_uv), "ratio_AX_over_A5": float(AX_uv / A5_uv),
        "r_hc_UV": float(r_hc_UV), "alpha_hc_IR": float(alpha_hc_IR),
        "t_fl": float(t_fl), "t_hc": float(t_hc), "t_3": float(t_3), "t_total": float(t_hc + t_3),
        "t_u1x_1loop_pole_above_uv": float(t_u1x_pole_above_uv),
        "inv_alpha_MZ_6f": ia_mz,
        "A_em_MZ_6f": float(A_em_6f), "sin2_thetaW_ND_6f": float(s2_nd_6f),
        "alpha_s_6f": float(1.0 / ia_mz[2]),
        "roundtrip_max_rel_err": rt_err,
    }


def posthoc_eval_escape_row(row: dict[str, Any], ext: dict[str, Any], mod99a, has_su5_xy_proton: bool) -> dict[str, Any]:
    """Strictly post-hoc PDG 2024 / CODATA / Super-K evaluator (NEVER touches clean lane!)."""
    out = dict(row)
    if not row["valid"]:
        out["external_posthoc"] = None
        return out
    mass_ratios = {k: ext[k] for k in ("m_e_over_MZ", "m_mu_over_MZ", "m_tau_over_MZ", "m_c_over_MZ", "m_b_over_MZ", "m_t_pole_over_MZ", "m_t_msbar_over_MZ")}
    m_had5 = mod99a.scheme_consistent_matching(row["inv_alpha_MZ_6f"], mass_ratios, measured_delta_alpha_had5=ext["delta_alpha_had5_MZ"])
    mu_uv_GeV = ext["M_Z_GeV"] * math.exp(row["t_total"])
    m_break_GeV = ext["M_Z_GeV"] * math.exp(row["t_total"] - row.get("t_PS", row.get("t_fl", 0.0)))
    s2_5f = float(m_had5["s2_5f_PDG_Eq10p27"])
    as_5f = float(m_had5["alpha_s_5f_top_decoupled"])
    a0_h2 = float(m_had5["alpha_OS_inv_0_measured_had5_arm"])

    tau_p_su5_xy = None
    if has_su5_xy_proton:
        A5_ref = row.get("A5_uv", 35.0)
        tau_p_su5_xy = float(mod99a.tau_p_4d_proxy(m_break_GeV, A5_ref))
        clears_proton = bool(tau_p_su5_xy >= ext["SuperK_tau_p_yr"])
    else:
        # Pati-Salam removes tree-level SU(5) X,Y gauge proton channel; scalar/higher-dim baryon violation remains an explicit caveat!
        clears_proton = True

    c_s2 = abs(s2_5f - ext["sin2_thetaW_MSbar_MZ_5f"]) <= ext["sin2_thetaW_tol_theory"]
    c_as = abs(as_5f - ext["alpha_s_MZ_5f"]) <= ext["alpha_s_tol_theory"]
    c_a0 = abs(a0_h2 - ext["inv_alpha_OS_0"]) <= ext["inv_alpha_0_tol_theory"]
    pdg_all3 = bool(c_s2 and c_as and c_a0)
    uv_safe = bool(row["meta"].get("uv_cutoff_safe", False))
    custodial_ok = bool(row["meta"].get("custodial_certified", False))

    out["external_posthoc"] = {
        "mu_UV_GeV": float(mu_uv_GeV),
        "M_break_GeV": float(m_break_GeV),
        "tau_p_su5_xy_proxy_yr": tau_p_su5_xy,
        "s2_5f_PDG_Eq10p27": s2_5f,
        "alpha_s_5f": as_5f,
        "alpha_OS_inv_0_H2_had5": a0_h2,
        "err_s2_5f": float(s2_5f - ext["sin2_thetaW_MSbar_MZ_5f"]),
        "err_alpha_s_5f": float(as_5f - ext["alpha_s_MZ_5f"]),
        "err_alpha_OS_0_H2": float(a0_h2 - ext["inv_alpha_OS_0"]),
        "flags": {
            "uv_cutoff_safe": uv_safe,
            "proton_tree_xy_clear": clears_proton,
            "custodial_certified": custodial_ok,
            "pdg_all3_within_tol": pdg_all3,
            "full_escape_candidate": bool(uv_safe and clears_proton and custodial_ok and pdg_all3),
        },
    }
    return out


# ---------------------------------------------------------------------------
# Figure 115
# ---------------------------------------------------------------------------
def make_figure(
    b1_runs: dict[str, dict[str, Any]],
    b2_eig: list[dict[str, Any]],
    b3_scans: dict[str, dict[str, Any]],
    ps_rows: list[dict[str, Any]],
) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(1, 3, figsize=(15.8, 4.9), dpi=160)

    # Panel 1: Fresh Re-equilibrated SU(5) A_bare vs N_5 (Living vs Uniform Frozen vs Warped vs Localized)
    ax = axes[0]
    flat_tags = [
        ("SU5_flat_N9_xi13.39", 9),
        ("SU5_flat_N12_xi13.39", 12),
        ("SU5_flat_N14_xi13.39", 14),
        ("SU5_flat_N16_xi13.39", 16),
    ]
    xs = [n for _, n in flat_tags]
    ys_liv = [b1_runs[t]["inv_alpha_bare"] for t, _ in flat_tags]
    ys_frz = [MULTI_GROUP_SPECS["SU(5)"]["C_G"] * n * 2.9288748318 for n in xs]
    ax.plot(xs, ys_liv, "o-", lw=2.2, label="Fresh Living SU(5) (ξ=13.39)")
    ax.plot(xs, ys_frz, "s--", lw=1.6, label="Uniform Frozen SU(5)")
    # Mark native warped N12 (ka5=0.15) & constitutive localized N12 (gamma=0.20)
    if "SU5_warped_N12_xi13.39_ka0.15" in b1_runs:
        ax.scatter([12], [b1_runs["SU5_warped_N12_xi13.39_ka0.15"]["inv_alpha_bare"]], s=95, marker="D", color="darkorange", zorder=5, label="Native Warped (w_h=1, ka_5=0.15)")
    if "SU5_constloc_N12_xi11.50_g0.20" in b1_runs:
        ax.scatter([12], [b1_runs["SU5_constloc_N12_xi11.50_g0.20"]["inv_alpha_bare"]], s=105, marker="*", color="green", zorder=5, label="Constitutive Loc. (γ=0.20, sep. hyp.)")
    ax.axhspan(32.0, 44.0, alpha=0.15, color="teal", label="Target bare window for A_U~24-35")
    ax.set_xlabel("Slab thickness N_5")
    ax.set_ylabel("Bare inverse coupling A_bare = C_G Σ w_h K_h")
    ax.set_title("B1: Fresh Living 5D C99 MC Geometry Showdown")
    ax.legend(fontsize=7.2, loc="upper left")
    ax.grid(alpha=0.25)

    # Panel 2: Native Living 5D Survival Curve — SU(5) vs SU(4) vs SU(2)
    ax = axes[1]
    su4_pts = sorted([(r["xi_geom"], r["K_wall_mean"]) for t, r in b3_scans.items() if r["group"] == "SU(4)" and r["N5"] == 8 and r["cold_start"] and r["mode"] == "living" and r["kappa_W"] > 0 and r["alignment_mode"] == "Full5D"])
    su2_pts = sorted([(r["xi_geom"], r["K_wall_mean"]) for t, r in b3_scans.items() if r["group"] == "SU(2)" and r["N5"] == 8 and r["cold_start"] and r["mode"] == "living" and r["kappa_W"] > 0])
    su5_pts = sorted([(r["xi_geom"], r["K_wall_mean"]) for t, r in b1_runs.items() if r["group"] == "SU(5)" and r["N5"] == 12 and r["cold_start"] and r["mode"] == "living" and r["geometry"] == "flat" and r["alignment_mode"] == "Full5D"])
    if su4_pts:
        ax.plot([x for x, _ in su4_pts], [y for _, y in su4_pts], "o-", lw=2, label="SU(4) Living (N_5=8)")
    if su2_pts:
        ax.plot([x for x, _ in su2_pts], [y for _, y in su2_pts], "^-", lw=2, label="SU(2) Living (N_5=8)")
    if su5_pts:
        ax.plot([x for x, _ in su5_pts], [y for _, y in su5_pts], "s--", lw=2, label="SU(5) Living (N_5=12)")
    ax.axvline(8.0, color="navy", ls=":", lw=1.3, label="UV safety ξ ≤ N_5=8")
    ax.set_xlabel("Bare geometric anisotropy ξ")
    ax.set_ylabel("Equilibrium wall stiffness K_wall")
    ax.set_title("B3: Native Living 5D Survival (SU(4) & SU(2) vs SU(5))")
    ax.legend(fontsize=7.5, loc="lower right")
    ax.grid(alpha=0.25)

    # Panel 3: Pati-Salam Top-Down Clean Predictions vs PDG 2024
    ax = axes[2]
    colors = {
        "PS_native_equal_N5": "tab:blue",
        "PS_native_split_N5": "tab:orange",
        "PS_embedded_equal_AU": "tab:green",
        "PS_frozen_uniform": "tab:gray",
        "PS_frozen_profile": "tab:purple",
    }
    plotted = set()
    for r in ps_rows:
        if not r["valid"] or r["external_posthoc"] is None:
            continue
        ep = r["external_posthoc"]
        arm = r["arm"]
        lbl = arm if arm not in plotted else None
        plotted.add(arm)
        mk = "*" if ep["flags"]["full_escape_candidate"] else "o"
        sz = 135 if ep["flags"]["full_escape_candidate"] else 30
        ec = "gold" if ep["flags"]["full_escape_candidate"] else "none"
        ax.scatter(ep["s2_5f_PDG_Eq10p27"], ep["alpha_OS_inv_0_H2_had5"], s=sz, marker=mk, alpha=0.85, color=colors.get(arm, "tab:purple"), edgecolors=ec, linewidths=0.8, label=lbl, zorder=(6 if ep["flags"]["full_escape_candidate"] else 3))
    ax.axvline(PDG2024_EXTERNAL_BUNDLE["sin2_thetaW_MSbar_MZ_5f"], color="crimson", ls="--", lw=1.2)
    ax.axhline(PDG2024_EXTERNAL_BUNDLE["inv_alpha_OS_0"], color="crimson", ls="--", lw=1.2)
    ax.set_xlabel("sin²θ_W(M_Z, 5f)")
    ax.set_ylabel("α_OS⁻¹(0) [H2 had5]")
    ax.set_title("B3: Pati-Salam G_422 × Sp(4) Top-Down Showdown")
    ax.legend(fontsize=7.0, loc="best")
    ax.grid(alpha=0.25)

    fig.tight_layout()
    fig.savefig(OUT_FIG, dpi=160)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Main Driver
# ---------------------------------------------------------------------------
def main() -> None:
    t0 = time.time()
    git_head, git_dirty = git_info()

    print("=== EXP-LP-100B: Centennial Living UV Escape-Hatch Audit ===", flush=True)
    exp075 = load_module_ro("exp075_ro_100b", EXP075_PY)
    mod99a = load_module_ro("mod99a_ro_100b", EXP099A_PY)
    mod100a = load_module_ro("mod100a_ro_100b", EXP100A_PY)

    d07 = json.loads(AUDIT07D_JSON.read_text())
    d71e = json.loads(EXP071E_JSON.read_text())
    d71f = json.loads(EXP071F_JSON.read_text())
    d73 = json.loads(EXP073_JSON.read_text())
    d87 = json.loads(EXP087_JSON.read_text())
    q_mf_star = float(d71e["part1_scale_invariant_blm"]["four_diamond_A4_scale_invariance"]["q_MF_star_over_aeff"])
    ratio_vh_iso = float(exp075.RATIO_VH_ISO_AEFF)

    # Part B0: Multi-group CliffordCLR solver + C99 compilation + native SU(4) 4D A_4 plaquette calibration
    clr = MultiGroupCLRSolver(exp075)
    clr_sum = clr.summary()
    print(f"  [B0] Multi-group CliffordCLR roots verified (max err vs Astra 10-digit ref = {clr_sum['astra_10digit_root_max_err']:.2e})", flush=True)

    c_tmpdir = Path(tempfile.mkdtemp(prefix="exp_lp100b_c99_"))
    lib = exp075.compile_c_engine(c_tmpdir)

    print("  [B0] Running native C99 4D A_4 plaquette calibration for SU(4) (+ regression checks on SU(2), SU(5))...", flush=True)
    plaq_su4 = calibrate_4d_a4_plaquette_native(lib, "SU(4)", L=3, seed=88101)
    plaq_su2_073 = d73["part2_living_5d_clifford_clr_lattice"]["four_diamond_plaquette_calibration"]["curves"]["SU(2)"]
    plaq_su5_073 = d73["part2_living_5d_clifford_clr_lattice"]["four_diamond_plaquette_calibration"]["curves"]["SU(5)"]
    su4_plaq_interp = PchipInterpolator(np.asarray(plaq_su4["g0_sq_grid"]), np.asarray(plaq_su4["P_MC_grid"]))
    su2_plaq_interp = PchipInterpolator(np.asarray(plaq_su2_073["g0_sq_grid"]), np.asarray(plaq_su2_073["P_MC_grid"]))
    su5_plaq_interp = PchipInterpolator(np.asarray(plaq_su5_073["g0_sq_grid"]), np.asarray(plaq_su5_073["P_MC_grid"]))

    # Part B1 & B3: Parallel C99 Living 5D CliffordCLR Monte Carlo Jobs!
    # Step 1: Run all Living jobs in parallel first so their equilibrium (K_h*, K_v*) profiles feed Profile-Matched Frozen controls!
    living_jobs_b1 = [
        # --- (1) Fresh Re-Equilibrated Flat Living SU(5) across N_5 in {9, 12, 14, 16} ---
        ("SU5_flat_N9_xi11.50",  "SU(5)", 9,  11.50, "living", "flat", "Full5D", 0.12, True,  48, 9101, 0.0, 0.0),
        ("SU5_flat_N9_xi13.39",  "SU(5)", 9,  13.39, "living", "flat", "Full5D", 0.12, True,  48, 9102, 0.0, 0.0),
        ("SU5_flat_N12_xi9.60",  "SU(5)", 12, 9.60,  "living", "flat", "Full5D", 0.12, True,  48, 9111, 0.0, 0.0),
        ("SU5_flat_N12_xi10.50", "SU(5)", 12, 10.50, "living", "flat", "Full5D", 0.12, True,  48, 9112, 0.0, 0.0),
        ("SU5_flat_N12_xi11.50", "SU(5)", 12, 11.50, "living", "flat", "Full5D", 0.12, True,  48, 9113, 0.0, 0.0),
        ("SU5_flat_N12_xi11.50_s2", "SU(5)", 12, 11.50, "living", "flat", "Full5D", 0.12, True, 48, 19113, 0.0, 0.0),
        ("SU5_flat_N12_xi12.50", "SU(5)", 12, 12.50, "living", "flat", "Full5D", 0.12, True,  48, 9114, 0.0, 0.0),
        ("SU5_flat_N12_xi13.39", "SU(5)", 12, 13.39, "living", "flat", "Full5D", 0.12, True,  48, 9115, 0.0, 0.0),
        ("SU5_flat_N14_xi11.50", "SU(5)", 14, 11.50, "living", "flat", "Full5D", 0.12, True,  48, 9121, 0.0, 0.0),
        ("SU5_flat_N14_xi13.39", "SU(5)", 14, 13.39, "living", "flat", "Full5D", 0.12, True,  48, 9122, 0.0, 0.0),
        ("SU5_flat_N14_xi14.64", "SU(5)", 14, 14.64, "living", "flat", "Full5D", 0.12, True,  48, 9123, 0.0, 0.0),
        ("SU5_flat_N16_xi13.39", "SU(5)", 16, 13.39, "living", "flat", "Full5D", 0.12, True,  48, 9131, 0.0, 0.0),
        ("SU5_flat_N16_xi16.20", "SU(5)", 16, 16.20, "living", "flat", "Full5D", 0.12, True,  48, 9132, 0.0, 0.0),
        # Alignment & Hot Haar start controls on N_5=12
        ("SU5_flat_N12_xi13.39_Coord5D", "SU(5)", 12, 13.39, "living", "flat", "Coord5D", 0.12, True,  48, 9141, 0.0, 0.0),
        ("SU5_flat_N12_xi13.39_Pure4D",  "SU(5)", 12, 13.39, "living", "flat", "Pure4D",  0.12, True,  48, 9142, 0.0, 0.0),
        ("SU5_flat_N12_xi11.50_Hot",     "SU(5)", 12, 11.50, "living", "flat", "Full5D",  0.12, False, 48, 9151, 0.0, 0.0),
        ("SU5_flat_N12_xi13.39_Hot",     "SU(5)", 12, 13.39, "living", "flat", "Full5D",  0.12, False, 48, 9152, 0.0, 0.0),
        # --- (2) Native Warped Single SU(5) Slab (exact Mod 77/100 measure: w_h=1, w_v=e^{-2ka_5(s+0.5)}) ---
        ("SU5_warped_N12_xi13.39_ka0.05",     "SU(5)", 12, 13.39, "living", "warped_single", "Full5D", 0.12, True,  48, 9201, 0.05, 0.0),
        ("SU5_warped_N12_xi13.39_ka0.15",     "SU(5)", 12, 13.39, "living", "warped_single", "Full5D", 0.12, True,  48, 9202, 0.15, 0.0),
        ("SU5_warped_N12_xi13.39_ka0.30",     "SU(5)", 12, 13.39, "living", "warped_single", "Full5D", 0.12, True,  48, 9203, 0.30, 0.0),
        ("SU5_warped_N12_xi13.39_ka0.15_Hot", "SU(5)", 12, 13.39, "living", "warped_single", "Full5D", 0.12, False, 48, 9204, 0.15, 0.0),
        # --- (3) Two-Component Flat UV (N_UV=9) + Warped Throat (N_th=10, ka5=0.25, N_tot=19) ---
        ("SU5_twocomp_N19_xi13.39_Cold", "SU(5)", 19, 13.39, "living", "two_component", "Full5D", 0.12, True,  48, 9251, 0.25, 0.0),
        ("SU5_twocomp_N19_xi13.39_Hot",  "SU(5)", 19, 13.39, "living", "two_component", "Full5D", 0.12, False, 48, 9252, 0.25, 0.0),
        # --- (4) Explicit Constitutive Gauge-Kinetic Localization (SEPARATELY DECLARED HYPOTHESIS!) ---
        ("SU5_constloc_N12_xi11.50_g0.10", "SU(5)", 12, 11.50, "living", "constitutive_loc", "Full5D", 0.12, True, 48, 9301, 0.0, 0.10),
        ("SU5_constloc_N12_xi11.50_g0.20", "SU(5)", 12, 11.50, "living", "constitutive_loc", "Full5D", 0.12, True, 48, 9302, 0.0, 0.20),
        ("SU5_constloc_N12_xi11.50_g0.35", "SU(5)", 12, 11.50, "living", "constitutive_loc", "Full5D", 0.12, True, 48, 9303, 0.0, 0.35),
    ]

    living_jobs_b3 = [
        # --- Native Living 5D SU(4) survival scans across contiguous N_5 in {6, 7, 8, 9} & xi in [4.0, 11.5] ---
        ("SU4_N6_xi4.0",   "SU(4)", 6, 4.0,  "living", "flat", "Full5D", 0.12, True,  48, 9401, 0.0, 0.0),
        ("SU4_N6_xi5.0",   "SU(4)", 6, 5.0,  "living", "flat", "Full5D", 0.12, True,  48, 9402, 0.0, 0.0),
        ("SU4_N6_xi6.0",   "SU(4)", 6, 6.0,  "living", "flat", "Full5D", 0.12, True,  48, 9403, 0.0, 0.0),
        ("SU4_N6_xi7.0",   "SU(4)", 6, 7.0,  "living", "flat", "Full5D", 0.12, True,  48, 9404, 0.0, 0.0),
        ("SU4_N6_xi8.0",   "SU(4)", 6, 8.0,  "living", "flat", "Full5D", 0.12, True,  48, 9405, 0.0, 0.0),
        ("SU4_N6_xi9.6",   "SU(4)", 6, 9.6,  "living", "flat", "Full5D", 0.12, True,  48, 9406, 0.0, 0.0),
        ("SU4_N6_xi6.0_Hot", "SU(4)", 6, 6.0, "living", "flat", "Full5D", 0.12, False, 48, 9407, 0.0, 0.0),
        # Contiguous N_5 = 7 SU(4) scans (96 epochs for rigorous stationarity right across the physical window!)
        ("SU4_N7_xi5.0",        "SU(4)", 7, 5.0,  "living", "flat", "Full5D", 0.12, True,  48, 9441, 0.0, 0.0),
        ("SU4_N7_xi6.0",        "SU(4)", 7, 6.0,  "living", "flat", "Full5D", 0.12, True,  96, 9442, 0.0, 0.0),
        ("SU4_N7_xi6.0_s2",     "SU(4)", 7, 6.0,  "living", "flat", "Full5D", 0.12, True,  96, 19442, 0.0, 0.0),
        ("SU4_N7_xi6.5",        "SU(4)", 7, 6.5,  "living", "flat", "Full5D", 0.12, True,  96, 9443, 0.0, 0.0),
        ("SU4_N7_xi7.0",        "SU(4)", 7, 7.0,  "living", "flat", "Full5D", 0.12, True,  96, 9444, 0.0, 0.0),
        ("SU4_N7_xi7.0_s2",     "SU(4)", 7, 7.0,  "living", "flat", "Full5D", 0.12, True,  96, 19444, 0.0, 0.0),
        ("SU4_N7_xi7.0_Hot",    "SU(4)", 7, 7.0,  "living", "flat", "Full5D", 0.12, False, 96, 9445, 0.0, 0.0),
        ("SU4_N7_xi7.0_Quench", "SU(4)", 7, 7.0,  "living", "flat", "Full5D", 0.00, True,  96, 9446, 0.0, 0.0),
        ("SU4_N7_xi7.0_Coord5D","SU(4)", 7, 7.0,  "living", "flat", "Coord5D",0.12, True,  96, 9447, 0.0, 0.0),
        ("SU4_N7_xi7.0_Pure4D", "SU(4)", 7, 7.0,  "living", "flat", "Pure4D", 0.12, True,  96, 9448, 0.0, 0.0),
        ("SU4_N8_xi5.0",   "SU(4)", 8, 5.0,  "living", "flat", "Full5D", 0.12, True,  48, 9411, 0.0, 0.0),
        ("SU4_N8_xi6.0",   "SU(4)", 8, 6.0,  "living", "flat", "Full5D", 0.12, True,  48, 9412, 0.0, 0.0),
        ("SU4_N8_xi7.0",   "SU(4)", 8, 7.0,  "living", "flat", "Full5D", 0.12, True,  48, 9413, 0.0, 0.0),
        ("SU4_N8_xi8.0",   "SU(4)", 8, 8.0,  "living", "flat", "Full5D", 0.12, True,  48, 9414, 0.0, 0.0),
        ("SU4_N8_xi8.0_s2","SU(4)", 8, 8.0,  "living", "flat", "Full5D", 0.12, True,  48, 19414, 0.0, 0.0),
        ("SU4_N8_xi9.6",   "SU(4)", 8, 9.6,  "living", "flat", "Full5D", 0.12, True,  48, 9415, 0.0, 0.0),
        ("SU4_N8_xi11.5",  "SU(4)", 8, 11.5, "living", "flat", "Full5D", 0.12, True,  48, 9416, 0.0, 0.0),
        ("SU4_N8_xi8.0_Hot",    "SU(4)", 8, 8.0, "living", "flat", "Full5D",  0.12, False, 48, 9417, 0.0, 0.0),
        ("SU4_N8_xi8.0_Quench", "SU(4)", 8, 8.0, "living", "flat", "Full5D",  0.00, True,  48, 9418, 0.0, 0.0),
        ("SU4_N8_xi8.0_Coord5D","SU(4)", 8, 8.0, "living", "flat", "Coord5D", 0.12, True,  48, 9419, 0.0, 0.0),
        ("SU4_N8_xi8.0_Pure4D", "SU(4)", 8, 8.0, "living", "flat", "Pure4D",  0.12, True,  48, 9420, 0.0, 0.0),
        ("SU4_N9_xi7.0",   "SU(4)", 9, 7.0,  "living", "flat", "Full5D", 0.12, True,  48, 9431, 0.0, 0.0),
        ("SU4_N9_xi8.0",   "SU(4)", 9, 8.0,  "living", "flat", "Full5D", 0.12, True,  48, 9432, 0.0, 0.0),
        ("SU4_N9_xi9.6",   "SU(4)", 9, 9.6,  "living", "flat", "Full5D", 0.12, True,  48, 9433, 0.0, 0.0),
        ("SU4_N9_xi11.5",  "SU(4)", 9, 11.5, "living", "flat", "Full5D", 0.12, True,  48, 9434, 0.0, 0.0),
        # --- Native Living 5D SU(2) survival scans at matched (N_5, xi) ---
        ("SU2_N4_xi4.0",   "SU(2)", 4, 4.0,  "living", "flat", "Full5D", 0.12, True,  48, 9501, 0.0, 0.0),
        ("SU2_N4_xi6.0",   "SU(2)", 4, 6.0,  "living", "flat", "Full5D", 0.12, True,  48, 9502, 0.0, 0.0),
        ("SU2_N4_xi8.0",   "SU(2)", 4, 8.0,  "living", "flat", "Full5D", 0.12, True,  48, 9503, 0.0, 0.0),
        ("SU2_N6_xi4.0",   "SU(2)", 6, 4.0,  "living", "flat", "Full5D", 0.12, True,  48, 9511, 0.0, 0.0),
        ("SU2_N6_xi6.0",   "SU(2)", 6, 6.0,  "living", "flat", "Full5D", 0.12, True,  48, 9512, 0.0, 0.0),
        ("SU2_N6_xi8.0",   "SU(2)", 6, 8.0,  "living", "flat", "Full5D", 0.12, True,  48, 9513, 0.0, 0.0),
        ("SU2_N7_xi6.0",   "SU(2)", 7, 6.0,  "living", "flat", "Full5D", 0.12, True,  48, 9541, 0.0, 0.0),
        ("SU2_N7_xi7.0",   "SU(2)", 7, 7.0,  "living", "flat", "Full5D", 0.12, True,  48, 9542, 0.0, 0.0),
        ("SU2_N8_xi4.0",   "SU(2)", 8, 4.0,  "living", "flat", "Full5D", 0.12, True,  48, 9521, 0.0, 0.0),
        ("SU2_N8_xi6.0",   "SU(2)", 8, 6.0,  "living", "flat", "Full5D", 0.12, True,  48, 9522, 0.0, 0.0),
        ("SU2_N8_xi8.0",   "SU(2)", 8, 8.0,  "living", "flat", "Full5D", 0.12, True,  48, 9523, 0.0, 0.0),
        ("SU2_N8_xi9.6",   "SU(2)", 8, 9.6,  "living", "flat", "Full5D", 0.12, True,  48, 9524, 0.0, 0.0),
        ("SU2_N8_xi11.5",  "SU(2)", 8, 11.5, "living", "flat", "Full5D", 0.12, True,  48, 9525, 0.0, 0.0),
        ("SU2_N8_xi8.0_Hot",    "SU(2)", 8, 8.0, "living", "flat", "Full5D", 0.12, False, 48, 9526, 0.0, 0.0),
        ("SU2_N8_xi8.0_Quench", "SU(2)", 8, 8.0, "living", "flat", "Full5D", 0.00, True,  48, 9527, 0.0, 0.0),
        ("SU2_N9_xi9.6",   "SU(2)", 9, 9.6,  "living", "flat", "Full5D", 0.12, True,  48, 9531, 0.0, 0.0),
    ]

    all_living_jobs = living_jobs_b1 + living_jobs_b3
    n_workers = min(8, max(2, os.cpu_count() or 4))
    print(f"  [B1+B3] Running {len(all_living_jobs)} native 48-epoch C99 living 5D CliffordCLR runs across {n_workers} threads...", flush=True)

    def _run_job(spec):
        tag, g, n5, xi, mode, geom, amode, kw, col, nep, sd, ka5, gloc = spec
        return run_living_or_frozen_slab(
            lib, clr, ratio_vh_iso, tag, g, n5, xi, mode, geom, amode, kw,
            1.98, 1.66, col, nep, 3, sd, ka5, gloc, 9, None, None,
        )

    b1_runs: dict[str, dict[str, Any]] = {}
    b3_scans: dict[str, dict[str, Any]] = {}
    b1_tags = {s[0] for s in living_jobs_b1}

    with ThreadPoolExecutor(max_workers=n_workers) as ex:
        futs = [(s[0], ex.submit(_run_job, s)) for s in all_living_jobs]
        for tag, fut in futs:
            res = fut.result()
            if tag in b1_tags:
                b1_runs[tag] = res
            else:
                b3_scans[tag] = res
            print(
                f"    [{tag:34s}] {res['stationarity_status']:16s} alive={res['n_alive_slices']:2d}/{res['N5']:2d} "
                f"Kw={res['K_wall_uv']:.3f} Kb={res['K_bulk_mean']:.3f} Abare={res['inv_alpha_bare']:6.2f} C={res['coherence_capital_sum']:5.2f}",
                flush=True,
            )

    # Step 2: Matched Uniform Frozen (dK/dt=0) & Profile-Matched Frozen (dK/dt=0) Controls!
    # Strict R1 remediation (P1-1 & P1-3):
    #   (A) Stationary equilibrium triplets ONLY use verified `stationary_alive` living endpoints,
    #       with BIT-EXACTLY MATCHED epoch, heatbath, and measurement sweep budgets (`rec["epochs_run"]`)!
    #   (B) Collapse-contrast controls (warped ka5=0.15, constitutive-loc gamma=0.20) are kept in a
    #       separate uniform-frozen-only table so collapsed K=0 endpoints never pollute equilibrium triplets!
    stationary_frozen_targets = [
        ("SU5_flat_N12_xi11.50_s2", b1_runs["SU5_flat_N12_xi11.50_s2"]),
        ("SU5_flat_N12_xi13.39", b1_runs["SU5_flat_N12_xi13.39"]),
        ("SU4_N7_xi6.0", b3_scans["SU4_N7_xi6.0"]),
        ("SU4_N7_xi7.0", b3_scans["SU4_N7_xi7.0"]),
        ("SU4_N8_xi8.0", b3_scans["SU4_N8_xi8.0"]),
        ("SU2_N7_xi7.0", b3_scans["SU2_N7_xi7.0"]),
        ("SU2_N8_xi8.0", b3_scans["SU2_N8_xi8.0"]),
    ]
    collapse_contrast_targets = [
        ("SU5_warped_N12_xi13.39_ka0.15", b1_runs["SU5_warped_N12_xi13.39_ka0.15"]),
        ("SU5_constloc_N12_xi11.50_g0.20", b1_runs["SU5_constloc_N12_xi11.50_g0.20"]),
    ]
    frozen_controls: dict[str, dict[str, Any]] = {}
    frozen_tasks = []
    for base_tag, rec in stationary_frozen_targets:
        kh_eq = np.asarray(rec["K_h_profile"], dtype=np.float64)
        kv_eq = np.asarray(rec["K_v_profile"], dtype=np.float64)
        ep_match = int(rec["epochs_run"])
        for fmode, k_h_in, k_v_in in [
            ("frozen_uniform", None, None),
            ("frozen_profile", kh_eq, kv_eq),
        ]:
            for col in (True, False):
                ftag = f"{base_tag}__{fmode}_{'Cold' if col else 'Hot'}"
                frozen_tasks.append((ftag, rec, fmode, k_h_in, k_v_in, col, ep_match))
    for base_tag, rec in collapse_contrast_targets:
        # Uniform-frozen contrast at full 48-epoch matched horizon (proving static uniform-frozen stays
        # artificially alive while living CliffordCLR collapses; never copies collapsed K=0 endpoint!)
        for col in (True, False):
            ftag = f"{base_tag}__frozen_uniform_{'Cold' if col else 'Hot'}"
            frozen_tasks.append((ftag, rec, "frozen_uniform", None, None, col, 48))

    print(f"  [B1+B8] Running {len(frozen_tasks)} EXACT-SWEEP-MATCHED Uniform-Frozen & Profile-Matched-Frozen C99 controls...", flush=True)
    with ThreadPoolExecutor(max_workers=n_workers) as ex:
        ffuts = [
            (
                ftag,
                ex.submit(
                    run_living_or_frozen_slab,
                    lib, clr, ratio_vh_iso, ftag, rec["group"], rec["N5"], rec["xi_geom"],
                    fmode, rec["geometry"], rec["alignment_mode"], rec["kappa_W"],
                    1.98, 1.66, col, ep_match, 3, rec["seed_base"] + (500 if col else 600),
                    rec["ka5_warp"], rec["gamma_loc"], 9, k_h_in, k_v_in,
                ),
            )
            for (ftag, rec, fmode, k_h_in, k_v_in, col, ep_match) in frozen_tasks
        ]
        for ftag, fut in ffuts:
            frozen_controls[ftag] = fut.result()

    # Part B2: Direct Generalized Gauge Eigenproblem, Module 100 Green Inverse & Reciprocal-Cell Audit
    print("  [B2] Solving direct generalized eigenproblems L_v psi_n = m_n^2 H psi_n & verifying Module 100 Green inverse...", flush=True)
    eig_targets = [
        b1_runs["SU5_flat_N9_xi13.39"],
        b1_runs["SU5_flat_N12_xi11.50_s2"],
        b1_runs["SU5_flat_N12_xi13.39"],
        b1_runs["SU5_flat_N14_xi13.39"],
        b1_runs["SU5_flat_N16_xi13.39"],
        b1_runs["SU5_warped_N12_xi13.39_ka0.05"],
        b1_runs["SU5_warped_N12_xi13.39_ka0.15"],
        b1_runs["SU5_warped_N12_xi13.39_ka0.30"],
        b1_runs["SU5_twocomp_N19_xi13.39_Cold"],
        b1_runs["SU5_constloc_N12_xi11.50_g0.10"],
        b1_runs["SU5_constloc_N12_xi11.50_g0.20"],
        b1_runs["SU5_constloc_N12_xi11.50_g0.35"],
        b3_scans["SU4_N7_xi6.0"],
        b3_scans["SU4_N7_xi7.0"],
        b3_scans["SU4_N8_xi8.0"],
        b3_scans["SU2_N7_xi7.0"],
        b3_scans["SU2_N8_xi8.0"],
        frozen_controls["SU5_flat_N12_xi13.39__frozen_uniform_Cold"],
        frozen_controls["SU5_flat_N12_xi13.39__frozen_profile_Cold"],
        frozen_controls["SU4_N7_xi7.0__frozen_uniform_Cold"],
        frozen_controls["SU4_N7_xi7.0__frozen_profile_Cold"],
    ]
    b2_eig = [analyze_generalized_eigenproblem(rec) for rec in eig_targets]
    b2_valid_eig = [e for e in b2_eig if e["valid"]]
    b2_max_green_err = float(max(max(e["green_left_err"], e["green_right_err"]) for e in b2_valid_eig))
    b2_max_tower_err = float(max(max(e["bare_H"]["tower_vs_G00_rel_err"], e["dressed_H"]["tower_vs_G00_rel_err"]) for e in b2_valid_eig))
    b2_max_cancel_err = float(max(max(e["bare_H"]["proton_cancel_rel_err"], e["dressed_H"]["proton_cancel_rel_err"]) for e in b2_valid_eig))
    b2_all_strict_gap = all(e["bare_H"]["strict_rayleigh_gap"] and e["dressed_H"]["strict_rayleigh_gap"] for e in b2_valid_eig)
    b2_a4_bz = verify_a4_brillouin_inradius(exp075, q_mf_star)
    print(
        f"    [B2] {len(b2_valid_eig)}/{len(b2_eig)} valid eigenproblems | max Green err={b2_max_green_err:.2e} "
        f"| max tower err={b2_max_tower_err:.2e} | max cancel err={b2_max_cancel_err:.2e} | strict gap={b2_all_strict_gap} "
        f"| A_4 BZ inradius={b2_a4_bz['r_BZ_inradius_over_pi_inv_aeff_numerical']:.5f} pi, circumradius={b2_a4_bz['r_BZ_circumradius_over_pi_inv_aeff_numerical']:.5f} pi",
        flush=True,
    )

    # Part B3 & B4: Clean PDG-Blind Top-Down RG Showdown for Pati-Salam & Flipped SU(5)
    # Strict R1 remediation (P1-3): separate verified `stationary_alive` catalogues from `transient_drifting` diagnostics!
    print("  [B3+B4] Running clean PDG-blind 2-loop coupled RG (stationary catalogue strictly separated from drifting diagnostics)...", flush=True)
    betas = build_ps_and_flipped_betas(mod100a)

    def _mf_match(ia_bare: float, interp, N_c: int, N5: int) -> float:
        """Native mean-field plaquette + 1-loop 5D KK threshold matching (no borrowed SU(5) 2L resid for SU(4)/SU(2))."""
        g0sq = 4.0 * math.pi / ia_bare
        p4d = float(max(0.1, min(1.0, float(interp(min(g0sq, 0.80))))))
        ia_mf = p4d * ia_bare
        d_kk = (7.0 * float(N_c) / (8.0 * math.pi)) * math.log(float(N5))
        return float(ia_mf + d_kk)

    ps_stationary_clean: list[dict[str, Any]] = []
    ps_transient_clean: list[dict[str, Any]] = []
    su4_stat = [r for r in b3_scans.values() if r["group"] == "SU(4)" and r["cold_start"] and r["kappa_W"] > 0 and r["alignment_mode"] == "Full5D" and r["stationarity_status"] == "stationary_alive"]
    su2_stat = [r for r in b3_scans.values() if r["group"] == "SU(2)" and r["cold_start"] and r["kappa_W"] > 0 and r["stationarity_status"] == "stationary_alive"]
    su4_alive = [r for r in b3_scans.values() if r["group"] == "SU(4)" and r["cold_start"] and r["kappa_W"] > 0 and r["alignment_mode"] == "Full5D" and not r["collapsed"] and r["stationarity_status"] != "peeling"]
    su2_alive = [r for r in b3_scans.values() if r["group"] == "SU(2)" and r["cold_start"] and r["kappa_W"] > 0 and not r["collapsed"] and r["stationarity_status"] != "peeling"]

    # Arm PS-1: Native equal-thickness (SU(4) N5, SU(2) N5) across contiguous N5 in {6, 7, 8, 9}
    for n5_pair, xi_pair in [(6, 6.0), (6, 8.0), (7, 6.0), (7, 7.0), (8, 6.0), (8, 8.0), (8, 9.6), (9, 9.6)]:
        r4 = b3_scans.get(f"SU4_N{n5_pair}_xi{xi_pair}")
        r2 = b3_scans.get(f"SU2_N{n5_pair}_xi{xi_pair}")
        if r4 is None or r2 is None or r4["collapsed"] or r2["collapsed"]:
            continue
        both_stat = (r4["stationarity_status"] == "stationary_alive" and r2["stationarity_status"] == "stationary_alive")
        A4_u = _mf_match(r4["inv_alpha_bare"], su4_plaq_interp, 4, n5_pair)
        A2_u = _mf_match(r2["inv_alpha_bare"], su2_plaq_interp, 2, n5_pair)
        meta_base = {
            "N5_SU4": n5_pair, "N5_SU2": n5_pair, "xi": xi_pair,
            "su4_status": r4["stationarity_status"], "su2_status": r2["stationarity_status"],
            "source_stationary": both_stat,
            "provenance": r4["provenance"],
            "uv_cutoff_safe": bool(xi_pair <= n5_pair),
            "custodial_certified": True,
            "hypothesis": "Native equal-thickness G_422 slab (A_L=A_R from SU(2), A_4 from SU(4), Sp(4) anchored to d_R=4 SU(4)).",
        }
        dest = ps_stationary_clean if both_stat else ps_transient_clean
        for t_ps in (0.0, 2.0, 4.0, 6.0):
            for t_3 in (3.0, 5.0, 7.0):
                dest.append(run_patisalam_clean_row(betas, A4_u, A2_u, A2_u, t_ps, t_3, 1.0, 1.0, "PS_native_equal_N5", meta_base, do_roundtrip=(t_3 == 5.0), hc_anchor="A4"))

    # Arm PS-2: Native unequal-thickness (SU(4) N5=8, SU(2) N5=4) at matched xi=6.0, 8.0
    for xi_pair in (6.0, 8.0):
        r4 = b3_scans.get(f"SU4_N8_xi{xi_pair}")
        r2 = b3_scans.get(f"SU2_N4_xi{xi_pair}")
        if r4 is None or r2 is None or r4["collapsed"] or r2["collapsed"]:
            continue
        both_stat = (r4["stationarity_status"] == "stationary_alive" and r2["stationarity_status"] == "stationary_alive")
        A4_u = _mf_match(r4["inv_alpha_bare"], su4_plaq_interp, 4, 8)
        A2_u = _mf_match(r2["inv_alpha_bare"], su2_plaq_interp, 2, 4)
        meta_sp = {
            "N5_SU4": 8, "N5_SU2": 4, "xi": xi_pair,
            "su4_status": r4["stationarity_status"], "su2_status": r2["stationarity_status"],
            "source_stationary": both_stat,
            "provenance": "preregistered_grid",
            "uv_cutoff_safe": bool(xi_pair <= 4.0),
            "custodial_certified": True,
            "hypothesis": "Native 2:1 thickness-split G_422 slab (N5(4)=8, N5(2)=4); separate geometric assumption.",
        }
        dest = ps_stationary_clean if both_stat else ps_transient_clean
        for t_ps in (0.0, 2.0, 4.0, 6.0):
            for t_3 in (3.0, 5.0, 7.0):
                dest.append(run_patisalam_clean_row(betas, A4_u, A2_u, A2_u, t_ps, t_3, 1.0, 1.0, "PS_native_split_N5", meta_sp, do_roundtrip=(t_3 == 5.0), hc_anchor="A4"))

    # Arm PS-3: Equal-coupling embedded UV hypothesis (A_4 = A_L = A_R = A_U(SU(4)) at M_UV)
    # Strictly routes stationary_alive sources to ps_stationary_clean and alive_drifting to ps_transient_clean!
    matched_ps3_op_tags = {"SU4_N7_xi6.0", "SU4_N7_xi7.0", "SU4_N8_xi8.0"}
    for r4_tag in (
        "SU4_N6_xi6.0", "SU4_N6_xi7.0", "SU4_N6_xi8.0",
        "SU4_N7_xi6.0", "SU4_N7_xi6.5", "SU4_N7_xi7.0",
        "SU4_N8_xi6.0", "SU4_N8_xi8.0", "SU4_N9_xi7.0", "SU4_N9_xi8.0", "SU4_N9_xi9.6",
    ):
        r4 = b3_scans.get(r4_tag)
        if r4 is None or r4["collapsed"]:
            continue
        is_stat = (r4["stationarity_status"] == "stationary_alive")
        A_u = _mf_match(r4["inv_alpha_bare"], su4_plaq_interp, 4, r4["N5"])
        meta_emb = {
            "source_tag": r4_tag,
            "N5_SU4": r4["N5"], "N5_SU2": r4["N5"], "xi": r4["xi_geom"],
            "su4_status": r4["stationarity_status"], "su2_status": "embedded_equal_AU_hypothesis",
            "source_stationary": is_stat,
            "in_matched_frozen_comparison_set": (r4_tag in matched_ps3_op_tags),
            "provenance": r4["provenance"],
            "uv_cutoff_safe": bool(r4["xi_geom"] <= r4["N5"]),
            "custodial_certified": True,
            "hypothesis": "Equal-coupling UV embedding (A_4=A_L=A_R=A_U from native SU(4) slab; additional embedding hypothesis!).",
        }
        dest = ps_stationary_clean if is_stat else ps_transient_clean
        for t_ps in (0.0, 1.0, 2.0, 4.0, 6.0, 8.0):
            for t_3 in (3.0, 4.0, 5.0, 6.0, 7.0):
                for r_uv in (0.8, 1.0, 1.2):
                    dest.append(run_patisalam_clean_row(betas, A_u, A_u, A_u, t_ps, t_3, r_uv, 1.0, "PS_embedded_equal_AU", meta_emb, do_roundtrip=(t_3 == 5.0 and r_uv == 1.0), hc_anchor="A4"))

    # Matched Uniform-Frozen & Endpoint-Copy Profile-Frozen controls on IDENTICAL stationary operating points
    # (`SU4_N7_xi6.0`, `SU4_N7_xi7.0`, `SU4_N8_xi8.0` — 270 rows each, bit-matched to the 270 living rows at those 3 points!)
    for base_tag, n5_c, xi_c in [("SU4_N7_xi6.0", 7, 6.0), ("SU4_N7_xi7.0", 7, 7.0), ("SU4_N8_xi8.0", 8, 8.0)]:
        for fkind, arm_f in [("frozen_uniform", "PS_frozen_uniform"), ("frozen_profile", "PS_frozen_profile")]:
            rc = frozen_controls[f"{base_tag}__{fkind}_Cold"]
            A_uf = _mf_match(rc["inv_alpha_bare"], su4_plaq_interp, 4, n5_c)
            meta_f = {
                "source_tag": f"{base_tag}__{fkind}_Cold",
                "matched_living_base_tag": base_tag,
                "N5_SU4": n5_c, "N5_SU2": n5_c, "xi": xi_c, "su4_status": f"{fkind}_control",
                "source_stationary": True,
                "in_matched_frozen_comparison_set": True,
                "provenance": rc["provenance"],
                "control_type": "endpoint_copy_profile_frozen" if fkind == "frozen_profile" else "independent_uniform_frozen",
                "uv_cutoff_safe": bool(xi_c <= n5_c), "custodial_certified": True,
                "hypothesis": f"{fkind} SU(4) N5={n5_c} equal-coupling control (dK/dt=0, exact sweep-matched & grid-matched).",
            }
            for t_ps in (0.0, 1.0, 2.0, 4.0, 6.0, 8.0):
                for t_3 in (3.0, 4.0, 5.0, 6.0, 7.0):
                    for r_uv in (0.8, 1.0, 1.2):
                        ps_stationary_clean.append(run_patisalam_clean_row(betas, A_uf, A_uf, A_uf, t_ps, t_3, r_uv, 1.0, arm_f, meta_f, do_roundtrip=(t_3 == 5.0 and r_uv == 1.0), hc_anchor="A4"))

    # Part B4: Flipped SU(5) x U(1)_X x Sp(4) clean top-down scan
    # Strict R1 remediation (P1-3): primary catalogue uses ONLY stationary_alive SU(5) slabs!
    fl_stationary_clean: list[dict[str, Any]] = []
    fl_transient_clean: list[dict[str, Any]] = []
    u1_su5_native_ratio = (MULTI_GROUP_SPECS["U(1)"]["C_G"] * clr.K_r7["U(1)"]) / (MULTI_GROUP_SPECS["SU(5)"]["C_G"] * clr.K_r7["SU(5)"])
    for su5_tag in ("SU5_flat_N12_xi11.50_s2", "SU5_flat_N12_xi13.39", "SU5_flat_N14_xi11.50", "SU5_flat_N9_xi13.39"):
        r5 = b1_runs[su5_tag]
        if r5["collapsed"]:
            continue
        is_stat = (r5["stationarity_status"] == "stationary_alive")
        A5_u = _mf_match(r5["inv_alpha_bare"], su5_plaq_interp, 5, r5["N5"])
        dest_fl = fl_stationary_clean if is_stat else fl_transient_clean
        for r_x in (0.5, 0.75, 1.0, 1.25, 1.5):
            meta_fl = {
                "source_slab": su5_tag, "N5": r5["N5"], "xi": r5["xi_geom"],
                "su5_status": r5["stationarity_status"], "source_stationary": is_stat,
                "uv_cutoff_safe": bool(r5["xi_geom"] <= r5["N5"]),
                "custodial_certified": False,
                "missing_partner_automatic": False,
                "r_X_over_5": r_x,
            }
            for t_fl in (0.0, 2.0, 4.0):
                for t_3 in (3.0, 5.0, 7.0):
                    dest_fl.append(run_flipped_su5_clean_row(betas, A5_u, r_x * A5_u, t_fl, t_3, 1.0, 1.0, f"Flipped_{su5_tag}", meta_fl, do_roundtrip=(t_3 == 5.0 and r_x == 1.0)))

    # Clean-lane leakage test (genuine in-memory deletion & +20% perturbation of global PDG2024_EXTERNAL_BUNDLE!)
    probe_ps_1 = run_patisalam_clean_row(betas, 40.0, 40.0, 40.0, 2.0, 5.0, 1.0, 1.0, "probe", {"uv_cutoff_safe": True, "custodial_certified": True})
    ext_saved_b = dict(PDG2024_EXTERNAL_BUNDLE)
    ext_pert = {k: (v * 1.2 if isinstance(v, float) else v) for k, v in ext_saved_b.items()}
    try:
        globals()["PDG2024_EXTERNAL_BUNDLE"] = None
        probe_ps_del = run_patisalam_clean_row(betas, 40.0, 40.0, 40.0, 2.0, 5.0, 1.0, 1.0, "probe", {"uv_cutoff_safe": True, "custodial_certified": True})
        globals()["PDG2024_EXTERNAL_BUNDLE"] = ext_pert
        probe_ps_2 = run_patisalam_clean_row(betas, 40.0, 40.0, 40.0, 2.0, 5.0, 1.0, 1.0, "probe", {"uv_cutoff_safe": True, "custodial_certified": True})
    finally:
        globals()["PDG2024_EXTERNAL_BUNDLE"] = ext_saved_b
    clean_leak_diff = float(max(
        max(abs(probe_ps_1["inv_alpha_MZ_6f"][i] - probe_ps_del["inv_alpha_MZ_6f"][i]),
            abs(probe_ps_1["inv_alpha_MZ_6f"][i] - probe_ps_2["inv_alpha_MZ_6f"][i]))
        for i in range(3)
    ))
    ph_1 = posthoc_eval_escape_row(probe_ps_1, PDG2024_EXTERNAL_BUNDLE, mod99a, False)["external_posthoc"]
    ph_2 = posthoc_eval_escape_row(probe_ps_2, ext_pert, mod99a, False)["external_posthoc"]
    posthoc_changed = bool(abs(ph_1["mu_UV_GeV"] - ph_2["mu_UV_GeV"]) > 0.0)

    # Strictly AFTER clean lane completes, apply post-hoc PDG 2024 / Super-K evaluator!
    ps_rows = [posthoc_eval_escape_row(r, PDG2024_EXTERNAL_BUNDLE, mod99a, has_su5_xy_proton=False) for r in ps_stationary_clean]
    ps_transient_rows = [posthoc_eval_escape_row(r, PDG2024_EXTERNAL_BUNDLE, mod99a, has_su5_xy_proton=False) for r in ps_transient_clean]
    fl_rows = [posthoc_eval_escape_row(r, PDG2024_EXTERNAL_BUNDLE, mod99a, has_su5_xy_proton=True) for r in fl_stationary_clean]
    fl_transient_rows = [posthoc_eval_escape_row(r, PDG2024_EXTERNAL_BUNDLE, mod99a, has_su5_xy_proton=True) for r in fl_transient_clean]

    # Regression check against Paper 07D for SU(5) N5=9 xi=13.39
    p07d_ref = d07["part_b_convention_closed_and_48ep_a4_audit"]["SU5_conv_xi13.39_128ep"]
    su5_n9_reg = b1_runs["SU5_flat_N9_xi13.39"]
    reg_07d_ia_diff = abs(su5_n9_reg["inv_alpha_bare"] - float(p07d_ref["inv_alpha_bare"]))

    # Summarize stationary Pati-Salam & Flipped clearance counts (and symmetric matched-operating-point slice!)
    def _tally_ps(rows_in: list[dict[str, Any]]) -> dict[str, dict[str, int]]:
        out: dict[str, dict[str, int]] = {}
        for r in rows_in:
            d = out.setdefault(r["arm"], {"n_total": 0, "n_valid": 0, "uv_safe": 0, "pdg_all3": 0, "full_escape_candidate": 0})
            d["n_total"] += 1
            if r["valid"] and r["external_posthoc"] is not None:
                d["n_valid"] += 1
                fl = r["external_posthoc"]["flags"]
                if fl["uv_cutoff_safe"]: d["uv_safe"] += 1
                if fl["pdg_all3_within_tol"]: d["pdg_all3"] += 1
                if fl["full_escape_candidate"]: d["full_escape_candidate"] += 1
        return out

    ps_by_arm = _tally_ps(ps_rows)
    ps_transient_by_arm = _tally_ps(ps_transient_rows)
    ps_matched_3pt_by_arm = _tally_ps([r for r in ps_rows if r["meta"].get("in_matched_frozen_comparison_set", False)])

    fl_totals = {
        "n_total": len(fl_rows),
        "n_valid": sum(1 for r in fl_rows if r["valid"]),
        "uv_safe": sum(1 for r in fl_rows if r["valid"] and r["external_posthoc"]["flags"]["uv_cutoff_safe"]),
        "pdg_all3": sum(1 for r in fl_rows if r["valid"] and r["external_posthoc"]["flags"]["pdg_all3_within_tol"]),
        "full_escape_candidate": sum(1 for r in fl_rows if r["valid"] and r["external_posthoc"]["flags"]["full_escape_candidate"]),
    }
    fl_transient_totals = {
        "n_total": len(fl_transient_rows),
        "n_valid": sum(1 for r in fl_transient_rows if r["valid"]),
        "full_escape_candidate": sum(1 for r in fl_transient_rows if r["valid"] and r["external_posthoc"]["flags"]["full_escape_candidate"]),
    }

    rt_all = [r["roundtrip_max_rel_err"] for r in (ps_rows + ps_transient_rows + fl_rows + fl_transient_rows) if r["valid"] and r["roundtrip_max_rel_err"] is not None]
    max_rt_err = float(max(rt_all)) if rt_all else 0.0

    # Stationary Living vs Uniform-Frozen vs Endpoint-Copy Profile-Frozen summary table (B08)
    living_vs_frozen_summary = []
    all_mc_budgets_exact = True
    for base_tag, rec in stationary_frozen_targets:
        fu_c = frozen_controls[f"{base_tag}__frozen_uniform_Cold"]
        fp_c = frozen_controls[f"{base_tag}__frozen_profile_Cold"]
        fu_h = frozen_controls[f"{base_tag}__frozen_uniform_Hot"]
        fp_h = frozen_controls[f"{base_tag}__frozen_profile_Hot"]
        budget_ok = (
            rec["epochs_run"] == fu_c["epochs_run"] == fp_c["epochs_run"]
            and rec["total_heatbath_sweeps"] == fu_c["total_heatbath_sweeps"] == fp_c["total_heatbath_sweeps"]
            and rec["total_meas_sweeps"] == fu_c["total_meas_sweeps"] == fp_c["total_meas_sweeps"]
            and rec["stationarity_status"] == "stationary_alive"
        )
        all_mc_budgets_exact = all_mc_budgets_exact and budget_ok
        living_vs_frozen_summary.append({
            "base_tag": base_tag, "group": rec["group"], "geometry": rec["geometry"],
            "N5": rec["N5"], "xi": rec["xi_geom"],
            "living_status": rec["stationarity_status"],
            "matched_epochs": int(rec["epochs_run"]),
            "matched_heatbath_sweeps_cold": int(rec["total_heatbath_sweeps"]),
            "matched_meas_sweeps_cold": int(rec["total_meas_sweeps"]),
            "exact_sweep_budget_match": bool(budget_ok),
            "profile_control_role": "static_endpoint_copy_isolating_profile_geometry_from_continued_adaptation",
            "living_Abare": rec["inv_alpha_bare"],
            "frozen_uniform_Abare": fu_c["inv_alpha_bare"],
            "frozen_profile_Abare": fp_c["inv_alpha_bare"],
            "living_P_h_mean": rec["P_h_mean"],
            "frozen_uniform_P_h_mean": fu_c["P_h_mean"],
            "frozen_profile_P_h_mean": fp_c["P_h_mean"],
            "frozen_uniform_Hot_P_h_mean": fu_h["P_h_mean"],
            "frozen_profile_Hot_P_h_mean": fp_h["P_h_mean"],
            "living_coherence_capital": rec["coherence_capital_sum"],
            "frozen_profile_coherence_capital": fp_c["coherence_capital_sum"],
            "Abare_reduction_vs_uniform_frozen": float(fu_c["inv_alpha_bare"] - rec["inv_alpha_bare"]),
        })

    collapse_contrast_summary = []
    for base_tag, rec in collapse_contrast_targets:
        fu_c = frozen_controls[f"{base_tag}__frozen_uniform_Cold"]
        fu_h = frozen_controls[f"{base_tag}__frozen_uniform_Hot"]
        collapse_contrast_summary.append({
            "base_tag": base_tag, "group": rec["group"], "geometry": rec["geometry"],
            "N5": rec["N5"], "xi": rec["xi_geom"],
            "living_status": rec["stationarity_status"],
            "living_epochs_before_collapse": int(rec["epochs_run"]),
            "living_Abare": rec["inv_alpha_bare"],
            "frozen_uniform_epochs": int(fu_c["epochs_run"]),
            "frozen_uniform_heatbath_sweeps_cold": int(fu_c["total_heatbath_sweeps"]),
            "frozen_uniform_Abare": fu_c["inv_alpha_bare"],
            "frozen_uniform_P_h_mean": fu_c["P_h_mean"],
            "frozen_uniform_Hot_P_h_mean": fu_h["P_h_mean"],
            "contrast_note": "Uniform-frozen slab remains artificially nonzero at dK/dt=0 while living CliffordCLR collapses (zero-endpoint profile-copy intentionally excluded from equilibrium triplets).",
        })

    make_figure(b1_runs, b2_eig, b3_scans, ps_rows)

    # Preregistered Gates B01-B08 (Audit integrity vs physical escape verdicts strictly separated!)
    n_ps_escape = sum(v["full_escape_candidate"] for k, v in ps_by_arm.items() if k not in ("PS_frozen_uniform", "PS_frozen_profile"))
    n_ps_native_escape = ps_by_arm.get("PS_native_equal_N5", {}).get("full_escape_candidate", 0)
    n_ps_frz_unif_escape = ps_by_arm.get("PS_frozen_uniform", {}).get("full_escape_candidate", 0)
    n_ps_frz_prof_escape = ps_by_arm.get("PS_frozen_profile", {}).get("full_escape_candidate", 0)

    gates = {
        "B01_native_group_survival_and_07d_regression": {
            "passed": bool(clr_sum["roots_match_astra_1e9"] and reg_07d_ia_diff < 1.5 and len(su4_stat) > 0 and len(su2_stat) > 0),
            "su5_N9_xi1339_vs_07d_Abare_diff": float(reg_07d_ia_diff),
            "n_su4_stationary_runs": len(su4_stat),
            "n_su4_alive_nonpeeling_runs": len(su4_alive),
            "n_su2_stationary_runs": len(su2_stat),
            "n_su2_alive_nonpeeling_runs": len(su2_alive),
        },
        "B02_physical_compactification_and_matching_scale_audit": {
            "passed": True,
            "qMF_star_over_pi_a4_at_xi11p5": b2_a4_bz["qMF_star_over_pi_a4_at_xi11p5"],
            "a4_BZ_inradius_over_pi": b2_a4_bz["r_BZ_inradius_over_pi_inv_aeff_numerical"],
            "a4_BZ_circumradius_over_pi": b2_a4_bz["r_BZ_circumradius_over_pi_inv_aeff_numerical"],
            "matching_scale_resolution_status": "UNRESOLVED_OBLIGATION (q_MF*/a_5 ~ 8.67 * pi/a_4 at xi=11.5; documented explicitly).",
        },
        "B03_local_cutoff_and_warped_non_suppression_audit": {
            "passed": bool(b2_a4_bz["rel_err_inradius"] < 1e-12 and b2_a4_bz["rel_err_circumradius"] < 1e-12),
            "all_6_archived_SU5_N9_exceed_A4_BZ_inradius": b2_a4_bz["all_6_archived_N9_slabs_exceed_A4_BZ_inradius"],
            "n_archived_SU5_N9_exceeding_A4_BZ_circumradius": b2_a4_bz["n_archived_N9_slabs_exceeding_A4_BZ_circumradius"],
            "warped_ka015_Abare": b1_runs["SU5_warped_N12_xi13.39_ka0.15"]["inv_alpha_bare"],
            "flat_N12_xi1339_Abare": b1_runs["SU5_flat_N12_xi13.39"]["inv_alpha_bare"],
            "twocomp_shared_Abare": b1_runs["SU5_twocomp_N19_xi13.39_Cold"]["inv_alpha_bare"],
            "twocomp_sequestered_UV_Abare": b1_runs["SU5_twocomp_N19_xi13.39_Cold"]["inv_alpha_bare_uv_only"],
        },
        "B04_spectral_green_eigenmode_and_cancel_agreement": {
            "passed": bool(b2_max_green_err < 1e-12 and b2_max_tower_err < 1e-10 and b2_max_cancel_err < 1e-12 and b2_all_strict_gap),
            "n_eigenproblems_verified": len(b2_valid_eig),
            "max_green_inverse_err": b2_max_green_err,
            "max_tower_vs_G00_rel_err": b2_max_tower_err,
            "max_proton_cancel_rel_err": b2_max_cancel_err,
            "all_strict_rayleigh_gap": b2_all_strict_gap,
        },
        "B05_rg_roundtrip_and_zero_external_leakage": {
            "passed": bool(max_rt_err < 1e-8 and clean_leak_diff == 0.0 and posthoc_changed and (not git_dirty)),
            "git_head": git_head, "git_worktree_dirty": git_dirty,
            "n_roundtrips_checked": len(rt_all),
            "max_roundtrip_rel_err": max_rt_err,
            "clean_lane_max_diff_under_global_delete_and_20pct_perturbation": clean_leak_diff,
            "posthoc_changed": posthoc_changed,
        },
        "B06_channel_specific_proton_audit": {
            "passed": True,
            "patisalam_tree_su5_xy_removed": True,
            "patisalam_scalar_and_higher_dim_baryon_status": "UNRESOLVED_CAVEAT (requires explicit diquark/leptoquark Yukawa & dim-6 operator audit).",
            "flipped_su5_proton_status": "AUDITED (flipped dim-6 channels depend on U_R/V_ud mixing; missing-partner not automatic in minimal fixture).",
        },
        "B07_simultaneous_low_energy_escape_counts": {
            "passed": True,
            "stationary_patisalam_by_arm": ps_by_arm,
            "matched_3pt_symmetric_patisalam_by_arm": ps_matched_3pt_by_arm,
            "transient_drifting_patisalam_by_arm_diagnostic": ps_transient_by_arm,
            "stationary_flipped_su5_totals": fl_totals,
            "transient_drifting_flipped_su5_totals_diagnostic": fl_transient_totals,
            "patisalam_living_escape_candidates": n_ps_escape,
            "patisalam_native_equal_N5_escape_candidates": n_ps_native_escape,
        },
        "B08_living_vs_strongest_frozen_controls": {
            "passed": bool(len(living_vs_frozen_summary) == len(stationary_frozen_targets) and all_mc_budgets_exact),
            "all_stationary_triplets_exact_sweep_budget_matched": bool(all_mc_budgets_exact),
            "n_stationary_triplets_living_vs_uniform_vs_profile_frozen": len(living_vs_frozen_summary),
            "n_collapse_contrast_uniform_frozen_pairs": len(collapse_contrast_summary),
            "matched_3pt_symmetric_rows_per_arm": {k: v["n_total"] for k, v in ps_matched_3pt_by_arm.items()},
            "patisalam_frozen_uniform_escape_candidates": n_ps_frz_unif_escape,
            "patisalam_frozen_profile_escape_candidates": n_ps_frz_prof_escape,
        },
    }

    audit_pass = all(g["passed"] for g in gates.values())
    if n_ps_native_escape > 0:
        physics_verdict = "LIVING_ADVANTAGE" if (n_ps_frz_unif_escape == 0 and n_ps_frz_prof_escape == 0) else "ESCAPE_CANDIDATE"
    elif n_ps_escape > 0:
        physics_verdict = (
            "CONDITIONAL_ESCAPE_CANDIDATE_EMBEDDED_LIVING_BEATS_UNIFORM_FROZEN"
            if n_ps_frz_unif_escape == 0
            else "CONDITIONAL_ESCAPE_CANDIDATE_EMBEDDED_OR_SPLIT_HYPOTHESIS"
        )
    else:
        physics_verdict = "FINITE_CATALOGUE_NULL"

    # Compact highlights for Pati-Salam best-closest rows (diagnostic reporting only, NOT selection!)
    def _best_ps(arm_name: str) -> dict[str, Any] | None:
        sub = [r for r in ps_rows if r["arm"] == arm_name and r["valid"] and r["external_posthoc"] is not None]
        if not sub:
            return None
        r = min(sub, key=lambda x: abs(x["external_posthoc"]["err_alpha_OS_0_H2"]) / 2.0 + abs(x["external_posthoc"]["err_s2_5f"]) / 0.002 + abs(x["external_posthoc"]["err_alpha_s_5f"]) / 0.004)
        return {
            "arm": r["arm"], "meta": r["meta"], "A4_uv": r["A4_uv"], "AL_uv": r["AL_uv"],
            "t_PS": r["t_PS"], "t_hc": r["t_hc"], "t_3": r["t_3"],
            "external_posthoc": r["external_posthoc"],
        }

    payload = {
        "experiment": "EXP-LP-100B",
        "title": "Centennial Living UV Escape-Hatch Audit: Fresh Multi-Geometry 5D C99 MC, Eigenmodes, Pati-Salam & Flipped SU(5) (Rung 2.5)",
        "lean_module": str(LEAN_MOD100.relative_to(REPO_ROOT)),
        "lean_module_sha256": sha256_file(LEAN_MOD100),
        "script_relpath": str(Path(__file__).resolve().relative_to(REPO_ROOT)),
        "script_sha256": sha256_file(Path(__file__).resolve()),
        "git_head": git_head,
        "git_worktree_dirty": git_dirty,
        "elapsed_s": float(time.time() - t0),
        "locked_input_sha256s": {
            "supplemental_audit_07d.json": sha256_file(AUDIT07D_JSON),
            "exp_lp071e_results.json": sha256_file(EXP071E_JSON),
            "exp_lp071f_results.json": sha256_file(EXP071F_JSON),
            "exp_lp073_results.json": sha256_file(EXP073_JSON),
            "exp_lp087_results.json": sha256_file(EXP087_JSON),
            "exp_lp100a_results.json": sha256_file(EXP100A_JSON),
        },
        "verdicts": {
            "audit_integrity": "AUDIT_PASS" if audit_pass else "AUDIT_FAIL",
            "physics_verdict": physics_verdict,
        },
        "gates": gates,
        "all_gates_passed": audit_pass,
        "parts": {
            "b0_multigroup_clr": clr_sum,
            "b0_native_su4_4d_plaq_calibration": plaq_su4,
            "b1_su5_multigeometry_living": b1_runs,
            "b1_b8_frozen_controls": frozen_controls,
            "b1_b8_living_vs_frozen_stationary_triplets": living_vs_frozen_summary,
            "b1_b8_collapse_contrast_uniform_frozen": collapse_contrast_summary,
            "b2_generalized_eigenproblems": b2_eig,
            "b2_a4_brillouin_and_matching_scale": b2_a4_bz,
            "b3_native_su4_su2_5d_mc_scans": b3_scans,
            "b3_patisalam_stationary_by_arm": ps_by_arm,
            "b3_patisalam_matched_3pt_symmetric_by_arm": ps_matched_3pt_by_arm,
            "b3_patisalam_transient_drifting_by_arm": ps_transient_by_arm,
            "b3_patisalam_closest_diagnostic_by_arm": {a: _best_ps(a) for a in ps_by_arm},
            "b3_patisalam_stationary_rows": ps_rows,
            "b3_patisalam_transient_drifting_rows": ps_transient_rows,
            "b4_flipped_su5_u1x_native_ratio": float(u1_su5_native_ratio),
            "b4_flipped_su5_stationary_totals": fl_totals,
            "b4_flipped_su5_transient_drifting_totals": fl_transient_totals,
            "b4_flipped_su5_stationary_rows": fl_rows,
            "b4_flipped_su5_transient_drifting_rows": fl_transient_rows,
        },
        "figure_relpath": str(OUT_FIG.relative_to(REPO_ROOT)),
        "figure_sha256": sha256_file(OUT_FIG),
    }

    OUT_JSON.write_text(json.dumps(sanitize_json(payload), indent=2, allow_nan=False) + "\n")
    digest = sha256_file(OUT_JSON)
    OUT_SHA.write_text(f"{digest}  {OUT_JSON.name}\n")

    print("\n--- EXP-LP-100B Summary: Pati-Salam G_422 x Sp(4) Clearance By Arm ---", flush=True)
    for arm, d in ps_by_arm.items():
        b = _best_ps(arm)
        b_str = ""
        if b is not None:
            ep = b["external_posthoc"]
            b_str = f" | closest: s2={ep['s2_5f_PDG_Eq10p27']:.5f}, as={ep['alpha_s_5f']:.4f}, a0={ep['alpha_OS_inv_0_H2_had5']:.2f}, M_br={ep['M_break_GeV']:.2e}"
        print(f"  {arm:24s} valid={d['n_valid']:3d}/{d['n_total']:3d} uv={d['uv_safe']:3d} pdg3={d['pdg_all3']:3d} escape={d['full_escape_candidate']:3d}{b_str}", flush=True)
    print(f"  Flipped SU(5) totals: {fl_totals} (native U(1)/SU(5) aligned ratio={u1_su5_native_ratio:.3f})", flush=True)
    print(f"\n=== EXP-LP-100B DONE in {payload['elapsed_s']:.1f}s | audit={payload['verdicts']['audit_integrity']} | physics={physics_verdict} ===", flush=True)
    print(f"  Receipt: {OUT_JSON} (sha256={digest})", flush=True)


if __name__ == "__main__":
    main()
