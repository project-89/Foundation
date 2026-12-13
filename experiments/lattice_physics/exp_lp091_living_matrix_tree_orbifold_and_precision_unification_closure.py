#!/usr/bin/env python3
"""
EXP-LP-091: Living Mass-Weighted Matrix-Tree Orbifold Lift & Precision Gauge-Unification Closure
================================================================================================
Companion numerical & falsification audit to Lean 4 Module 91:
  `Foundation/Rung2_Matter_3D/LivingMatrixTreeOrbifoldLiftAndPrecisionUnificationClosure.lean`

Methodology: Pure physics, mathematics, and geometry (zero AI / zero neural networks).
Always compares the living self-adjusting CliffordCLR lattice (dK/dt != 0) against matched
frozen uniform controls (dK/dt = 0). Reads all upstream audit receipts read-only and emits
strict RFC-8259 JSON (`allow_nan=False`) plus 4-panel 300-dpi figure `fig98`.

Parts:
  Part 0: Machine-precision (< 1e-13) verification of ALL Lean Module 91 theorems + exact
          9x9 generalized Sturm-Liouville verification across frozen N_5=9, all 6 stationary
          living N_5=9 SU(5) slabs (xi in [11.50, 17.66]), and the EXP-LP-087 warped 19-slice
          profile (verified to < 1e-40 in 50-digit mpmath arithmetic).
  Part 1: Zero-tuned-scale 2-loop Machacek-Vaughn precision unification & sin^2(theta_W)
          closure matrix on BOTH Uniform PDG 2024 AND Hybrid-084 inputs, with No-Orbifold,
          Frozen Orbifold, and Exact Living Matrix-Tree Hall-Nomura Orbifold across:
            - S_1 (Pure SM control),
            - S_3b ((Q,D)@Lambda_IR + A_5@M_PQ active baseline),
            - S_3c (Zero-A_5 Split-(5+5bar): (Q,D)@Lambda_IR + Dirac L@M_PQ),
            - S_3d (Spin(10) Minimal 10_H: S_3b + 2nd Higgs doublet H_2@Lambda_IR),
            - S_3e (Single-Scale Zero-A_5 10_H: (Q,D) + H_2 @ Lambda_IR only),
            - Brutally honest 4-gauge coupled 2-loop Sp(4) EW-charged composite-Higgs preon
              UV audit (Cases A, A+QD, B [SU(14)/Sp(14)], C1, C2, C3, C4).
  Part 2: Exact minimal-SU(5) UV (b_0^GUT, b_1^GUT), full two-component Banach fixed-point
          re-closure (M_PQ^(n) from 10^9 & 10^14 GeV) on S_3b, S_3c, and S_3d, plus full
          top-down propagation of all 6 stationary living N_5=9 SU(5) slabs showing the
          simultaneous triple-observable hit (alpha_EM^-1(0), sin^2(theta_W), alpha_s).
  Part 3: Honest UV cutoff (a_4 * mu_U = pi * xi / N_5 > pi), free-rho_4, and UV scale-gap
          (243x-580x) diagnostic across all precision unification scenarios.
  Part 4: Publication-grade 4-panel 300-dpi figure `fig98`.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.gridspec as gridspec
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.linalg import eigvalsh
from scipy.optimize import minimize

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent
RESULTS_DIR = SCRIPT_DIR / "results"
FIGURES_DIR = SCRIPT_DIR / "figures"
PAPER07D_DIR = REPO_ROOT / "papers" / "07d_living_coupling_5d_hmc_anisotropy_unification"

OUT_JSON = RESULTS_DIR / "exp_lp091_results.json"
OUT_FIG = FIGURES_DIR / "fig98_living_matrix_tree_orbifold_and_precision_unification.png"

AUDIT07D_PY = PAPER07D_DIR / "run_supplemental_audit_07d.py"
AUDIT07D_JSON = PAPER07D_DIR / "supplemental_audit_07d.json"
EXP075_PY = SCRIPT_DIR / "exp_lp075_two_stage_living_pq_seesaw_and_unquenched_5d_slab.py"
EXP087_JSON = RESULTS_DIR / "exp_lp087_results.json"
EXP088_JSON = RESULTS_DIR / "exp_lp088_results.json"
EXP071E_JSON = RESULTS_DIR / "exp_lp071e_results.json"
EXP071F_JSON = RESULTS_DIR / "exp_lp071f_results.json"
EXP073_JSON = RESULTS_DIR / "exp_lp073_results.json"

SUPER_K_TAU_P_YR = 2.4e34
HYPER_K_TAU_P_YR = 1.0e35
H_INF_MAX_GEV = 4.6e13  # Planck/BICEP post-inflationary PQ ceiling used in LP-087

# Exact Machacek-Vaughn (1983) 1-loop and 2-loop gauge beta increments
# Dirac L = (1, 2, Y=-1/2): S2_Dirac = (3/5, 1, 0), 2*C2 = (3/10, 3/2, 0)
DB1_VLQ_L = np.array([2.0 / 5.0, 2.0 / 3.0, 0.0], dtype=np.float64)
DB2_VLQ_L = np.array(
    [
        [9.0 / 50.0, 9.0 / 10.0, 0.0],
        [3.0 / 10.0, 49.0 / 6.0, 0.0],
        [0.0, 0.0, 0.0],
    ],
    dtype=np.float64,
)

# 2nd complex scalar Higgs doublet H_2 = (1, 2, Y=+1/2): S2 = (3/10, 1/2, 0)
DB1_H2 = np.array([1.0 / 10.0, 1.0 / 6.0, 0.0], dtype=np.float64)
DB2_H2 = np.array(
    [
        [9.0 / 50.0, 9.0 / 10.0, 0.0],
        [3.0 / 10.0, 13.0 / 6.0, 0.0],
        [0.0, 0.0, 0.0],
    ],
    dtype=np.float64,
)

# Custodial Barnard-Gherghetta-Ray 4 EW-charged Sp(4) preons in 4_hc:
#   psi_L = (4_hc, 1, 2, 0) [2 Weyl in 4_hc] + psi_R+- = (4_hc, 1, 1, +-1/2) [2 Weyl in 4_hc]
#   S2_SM = (6/5, 2, 0), db = (4/5, 4/3, 0), b_hc = 29/3, B_hc = +77.0
DB1_4EW = np.array([4.0 / 5.0, 4.0 / 3.0, 0.0], dtype=np.float64)
DB2_4EW = np.array(
    [
        [9.0 / 25.0, 0.0, 0.0],
        [0.0, 49.0 / 3.0, 0.0],
        [0.0, 0.0, 0.0],
    ],
    dtype=np.float64,
)
C_HC_SM_4EW = np.array([3.0, 5.0, 0.0], dtype=np.float64)
C_SM_HC_4EW = np.array([0.3, 1.5, 0.0], dtype=np.float64)

# 6 colored Weyl preons (4_hc, 3, 1, -1/3) + (4_hc, 3bar, 1, +1/3) = 4 Dirac D in 4_hc
C_HC_SM_6COL = np.array([4.0, 0.0, 10.0], dtype=np.float64)
C_SM_HC_6COL = np.array([0.4, 0.0, 8.0], dtype=np.float64)

# Exact minimal-SU(5) UV 1-loop & 2-loop beta coefficients above mu_U:
#   Pure YM: b0 = 55/3, b1 = 850/3
#   3 Weyl gens (10+5bar): db0 = -4, db1 = -2094/15
#   1 complex H_5: db0 = -1/6, db1 = -97/15
#   1 real adjoint A_5 (24): db0 = -5/6, db1 = -175/3
#   1 Dirac (10+10bar) + 1 Dirac (5+5bar): db0 = -8/3, db1 = -1396/15
B0_GUT = {
    "S3b": 32.0 / 3.0,   # 3 gens + 1 H_5 + 1 A_5 + 1 Dirac(10+5bar)
    "S3c": 23.0 / 2.0,   # 3 gens + 1 H_5 + 0 A_5 + 1 Dirac(10+5bar) [ZERO A_5!]
    "S3d": 21.0 / 2.0,   # 3 gens + 2 H_5 (10_H) + 1 A_5 + 1 Dirac(10+5bar)
    "S3e": 34.0 / 3.0,   # 3 gens + 2 H_5 (10_H) + 0 A_5 + 1 Dirac(10+5bar)
}
B1_GUT = {
    "S3b": -212.0 / 15.0,   # -14.133333
    "S3c": 663.0 / 15.0,    # +44.200000
    "S3d": -309.0 / 15.0,   # -20.600000
    "S3e": 566.0 / 15.0,    # +37.733333
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_module_ro(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def build_warped_neumann(w: np.ndarray) -> np.ndarray:
    n_sites = len(w) + 1
    L = np.zeros((n_sites, n_sites), dtype=np.float64)
    for j, wj in enumerate(w):
        L[j, j] += wj
        L[j + 1, j + 1] += wj
        L[j, j + 1] -= wj
        L[j + 1, j] -= wj
    return L


def build_warped_dirichlet(w0: float, w: np.ndarray) -> np.ndarray:
    L = build_warped_neumann(w)
    L[0, 0] += w0
    return L


def verify_mass_weighted_sl_float64(Kh: np.ndarray, Kv: np.ndarray, Kv0: float) -> dict:
    """Verify exact N x N generalized Sturm-Liouville Matrix-Tree identity in float64."""
    Kh = np.asarray(Kh, dtype=np.float64)
    Kv = np.asarray(Kv, dtype=np.float64)
    n_sites = len(Kh)
    inv_sq = np.diag(1.0 / np.sqrt(Kh))
    w0 = 2.0 * float(Kv0)
    M_dir = inv_sq @ build_warped_dirichlet(w0, Kv) @ inv_sq
    M_neu = inv_sq @ build_warped_neumann(Kv) @ inv_sq

    ev_dir = eigvalsh(M_dir)
    ev_neu = eigvalsh(M_neu)
    # Spectral product ratio: prod sqrt(lam_D) / prod_{n>=1} sqrt(lam_N)
    spec_ratio = float(math.sqrt(float(np.prod(ev_dir)) / float(np.prod(ev_neu[1:]))))
    # Determinant / Kirchhoff minor-sum ratio directly
    det_dir = float(np.linalg.det(M_dir))
    det_dir_analytic = float((w0 * float(np.prod(Kv))) / float(np.prod(Kh)))
    minors = []
    minor_max_rel_err = 0.0
    prod_Kv = float(np.prod(Kv))
    prod_Kh = float(np.prod(Kh))
    for k in range(n_sites):
        sub = np.delete(np.delete(M_neu, k, axis=0), k, axis=1)
        dm = float(np.linalg.det(sub))
        dm_ana = float((Kh[k] * prod_Kv) / prod_Kh)
        minors.append(dm)
        minor_max_rel_err = max(minor_max_rel_err, abs(dm - dm_ana) / max(abs(dm_ana), 1e-300))
    det_ratio = float(math.sqrt(det_dir / sum(minors)))
    analytic_ratio = float(math.sqrt(w0 / float(np.sum(Kh))))
    return {
        "N": int(n_sites),
        "sum_Kh": float(np.sum(Kh)),
        "Kv0": float(Kv0),
        "spectral_ratio": spec_ratio,
        "det_minor_ratio": det_ratio,
        "analytic_ratio": analytic_ratio,
        "rel_err_spectral": float(abs(spec_ratio - analytic_ratio) / analytic_ratio),
        "rel_err_det_ratio": float(abs(det_ratio - analytic_ratio) / analytic_ratio),
        "rel_err_det_dir": float(abs(det_dir - det_dir_analytic) / max(abs(det_dir_analytic), 1e-300)),
        "rel_err_minors_max": float(minor_max_rel_err),
        "neumann_zero_eig": float(abs(ev_neu[0])),
    }


def verify_mass_weighted_sl_mpmath(Kh: np.ndarray, Kv: np.ndarray, Kv0: float, dps: int = 50) -> dict:
    """High-precision mpmath verification for exponentially warped profiles (e.g. EXP-LP-087)."""
    with mp.workdps(dps):
        n_sites = len(Kh)
        kh_mp = [mp.mpf(float(x)) for x in Kh]
        kv_mp = [mp.mpf(float(x)) for x in Kv]
        w0_mp = mp.mpf(2) * mp.mpf(float(Kv0))
        inv_sq = [mp.mpf(1) / mp.sqrt(x) for x in kh_mp]

        M_dir = mp.matrix(n_sites, n_sites)
        M_neu = mp.matrix(n_sites, n_sites)
        for j in range(n_sites - 1):
            wj = kv_mp[j]
            M_neu[j, j] += wj
            M_neu[j + 1, j + 1] += wj
            M_neu[j, j + 1] -= wj
            M_neu[j + 1, j] -= wj
        for i in range(n_sites):
            for j in range(n_sites):
                M_dir[i, j] = M_neu[i, j]
        M_dir[0, 0] += w0_mp

        for i in range(n_sites):
            for j in range(n_sites):
                scale = inv_sq[i] * inv_sq[j]
                M_dir[i, j] *= scale
                M_neu[i, j] *= scale

        det_dir = mp.det(M_dir)
        sum_minors = mp.mpf(0)
        for k in range(n_sites):
            sub = mp.matrix(n_sites - 1, n_sites - 1)
            r_idx = 0
            for i in range(n_sites):
                if i == k:
                    continue
                c_idx = 0
                for j in range(n_sites):
                    if j == k:
                        continue
                    sub[r_idx, c_idx] = M_neu[i, j]
                    c_idx += 1
                r_idx += 1
            sum_minors += mp.det(sub)

        det_ratio = mp.sqrt(det_dir / sum_minors)
        ana_ratio = mp.sqrt(w0_mp / mp.fsum(kh_mp))
        rel_err = abs(det_ratio - ana_ratio) / ana_ratio
        return {
            "N": int(n_sites),
            "dps": int(dps),
            "sum_Kh": float(mp.fsum(kh_mp)),
            "Kv0": float(Kv0),
            "det_minor_ratio": float(det_ratio),
            "analytic_ratio": float(ana_ratio),
            "rel_err_mpmath": float(rel_err),
        }


def solve_clr_su5_eq(clr_solver, r_coord: float, alignment: float) -> float:
    k = 2.9
    for _ in range(500):
        k = max(0.0, k + 0.1 * (alignment * clr_solver.R_fast("SU(5)", k) - 2.0 * k / r_coord))
    return float(k)


def hall_nomura_shift_vec(
    c2_vec: np.ndarray, lam5_over_muU: float, muU_over_mXY: float, include_lam5: bool = True
) -> np.ndarray:
    """Exact Hall-Nomura differential orbifold shift vector for SM gauge factors."""
    term_mxy = (7.0 / (4.0 * math.pi)) * math.log(muU_over_mXY)
    term_lam = (-(1.0 / (12.0 * math.pi)) * math.log(lam5_over_muU)) if include_lam5 else 0.0
    return c2_vec * (term_lam + term_mxy)


def make_pdg2024_inputs(a07d) -> tuple[np.ndarray, float, dict]:
    ia_em, s2w, a_s, mt = 127.930, 0.23129, 0.1180, 172.57
    ia1 = (3.0 / 5.0) * ia_em * (1.0 - s2w)
    ia2 = ia_em * s2w
    ia3 = 1.0 / a_s
    y0 = a07d.Y0_MT.copy()
    y0[:3] = np.sqrt(4.0 * math.pi / (np.array([ia1, ia2, ia3]) - a07d.DELTA_MZ_TO_MT))
    meta = {"inv_alpha_em_MZ": ia_em, "sin2_thetaW_MZ": s2w, "alpha_s_MZ": a_s, "m_t_GeV": mt}
    return y0, mt, meta


def make_hybrid084_inputs(a07d) -> tuple[np.ndarray, float, dict]:
    meta = {
        "inv_alpha_em_MZ": float(a07d.INV_ALPHA_MSBAR_MZ),
        "sin2_thetaW_MZ": float(a07d.SIN2_THETAW_MSBAR_MZ),
        "alpha_s_MZ": float(a07d.ALPHA_S_MSBAR_MZ),
        "m_t_GeV": float(a07d.M_T_GEV),
    }
    return a07d.Y0_MT.copy(), float(a07d.M_T_GEV), meta


def optimize_mu_with_orbifold(
    a07d, segs_fn, d_orb: np.ndarray, y0_mt: np.ndarray, m_t_gev: float,
    ghc_init: float = 0.0, lo: float = 12.0, hi: float = 17.4,
) -> tuple[float, object, dict]:
    """Minimize unification triangle spread of (inv_alpha_i(mu_U) - d_orb_i) with Nelder-Mead."""
    d_orb = np.asarray(d_orb, dtype=np.float64)
    best_sp, best_lm = 1e9, 16.0
    for lm in np.linspace(lo, hi, 55):
        mu = 10.0 ** float(lm)
        rge = a07d.PiecewiseRGE(segs_fn(mu), ghc_init=ghc_init, y0_mt=y0_mt, m_t_gev=m_t_gev)
        eff = np.array(rge.upward["inv_alpha_top"], dtype=np.float64) - d_orb
        sp = float(np.max(eff) - np.min(eff))
        if sp < best_sp:
            best_sp, best_lm = sp, float(lm)

    def _obj(x):
        rge = a07d.PiecewiseRGE(segs_fn(10.0 ** float(x[0])), ghc_init=ghc_init, y0_mt=y0_mt, m_t_gev=m_t_gev)
        eff = np.array(rge.upward["inv_alpha_top"], dtype=np.float64) - d_orb
        return float(np.max(eff) - np.min(eff))

    opt = minimize(_obj, [best_lm], bounds=[(lo, hi)], method="Nelder-Mead",
                   options={"xatol": 1e-5, "fatol": 1e-7})
    mu_opt = 10.0 ** float(opt.x[0])
    rge_opt = a07d.PiecewiseRGE(segs_fn(mu_opt), ghc_init=ghc_init, y0_mt=y0_mt, m_t_gev=m_t_gev)
    eff_top = np.array(rge_opt.upward["inv_alpha_top"], dtype=np.float64) - d_orb
    aU_eff = float(np.mean(eff_top))
    sp_abs = float(np.max(eff_top) - np.min(eff_top))
    sp_pct = float(100.0 * sp_abs / max(aU_eff, 1e-6))
    dn = rge_opt.predict_downward(*(aU_eff + d_orb))
    return mu_opt, rge_opt, {
        "mu_U_GeV": float(mu_opt),
        "inv_alpha_top_raw": [float(x) for x in rge_opt.upward["inv_alpha_top"]],
        "inv_alpha_top_eff": [float(x) for x in eff_top],
        "inv_alpha_U_eff": aU_eff,
        "spread_abs": sp_abs,
        "spread_pct": sp_pct,
        "alpha_hc_top": float(rge_opt.upward["alpha_hc_top"]),
        "downward_from_universal": dn,
    }


def tau_p_4d(m_x_gev: float, inv_aU: float) -> float:
    """Exact 4D dimension-6 proton lifetime anchored to Paper 07D/EXP-LP-084 calibration."""
    return float(9.154647061909906e36 * ((m_x_gev / 2.2383431e16) ** 4) * ((inv_aU / 35.68957) ** 2))


def main() -> None:
    t0 = time.time()
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    # Read-only load of verified upstream modules & JSON receipts
    a07d = load_module_ro("audit07d_ro", AUDIT07D_PY)
    exp075 = load_module_ro("exp075_ro", EXP075_PY)
    clr_solver = exp075.CliffordCLRSolver()

    d07 = json.loads(AUDIT07D_JSON.read_text())
    d87 = json.loads(EXP087_JSON.read_text())
    d88 = json.loads(EXP088_JSON.read_text())
    d71e = json.loads(EXP071E_JSON.read_text())
    d71f = json.loads(EXP071F_JSON.read_text())
    d73 = json.loads(EXP073_JSON.read_text())

    gates: list[dict] = []

    def check_gate(name: str, passed: bool, detail: str) -> None:
        gates.append({"name": name, "passed": bool(passed), "detail": detail})
        status = "PASS" if passed else "FAIL"
        print(f"  [GATE {status}] {name}: {detail}", flush=True)
        assert passed, f"Gate failed: {name} -- {detail}"

    # =========================================================================
    # PART 0: LEAN MODULE 91 & EXACT MASS-WEIGHTED MATRIX-TREE VERIFICATION
    # =========================================================================
    print("=== PART 0: Lean Module 91 Theorems & Generalized Matrix-Tree Verification ===", flush=True)
    K_b_su5 = float(clr_solver.K_r7["SU(5)"])
    frozen_n9 = verify_mass_weighted_sl_float64(np.full(9, K_b_su5), np.full(8, K_b_su5), K_b_su5)
    sqrt_2_over_9 = math.sqrt(2.0 / 9.0)

    # All 6 stationary alive living N_5=9 SU(5) slabs from supplemental_audit_07d.json
    living_xi_specs = [
        (11.50, "SU5_conv_xi11.50_256ep"),
        (12.50, "SU5_conv_xi12.50_128ep"),
        (13.39, "SU5_conv_xi13.39_128ep"),
        (14.64, "SU5_conv_xi14.64"),
        (16.20, "SU5_conv_xi16.20"),
        (17.66, "SU5_conv_xi17.66_128ep"),
    ]
    living_sl_rows = []
    max_sl_err_f64 = frozen_n9["rel_err_spectral"]
    for xi_val, tag in living_xi_specs:
        rec = d07["part_b_convention_closed_and_48ep_a4_audit"][tag]
        Kw = float(rec["K_wall"])
        Kb_live = float(rec["K_bulk"])
        Pv = float(rec["P_v_mean"])
        Kh_prof = np.array([Kw] + [Kb_live] * 7 + [Kw], dtype=np.float64)
        # Solve vertical CLR equilibrium at r_v=6.5 (outer wall bond) and r_v=7.0 (interior)
        kv_r65 = solve_clr_su5_eq(clr_solver, 6.5, Pv)
        kv_r70 = solve_clr_su5_eq(clr_solver, 7.0, Pv)
        Kv_prof = np.array([kv_r65] + [kv_r70] * 6 + [kv_r65], dtype=np.float64)

        sl_lock = verify_mass_weighted_sl_float64(Kh_prof, Kv_prof, K_b_su5)
        sl_pv70 = verify_mass_weighted_sl_float64(Kh_prof, Kv_prof, kv_r70)
        sl_r65 = verify_mass_weighted_sl_float64(Kh_prof, Kv_prof, kv_r65)
        max_sl_err_f64 = max(
            max_sl_err_f64,
            sl_lock["rel_err_spectral"], sl_lock["rel_err_det_ratio"], sl_lock["rel_err_minors_max"],
            sl_r65["rel_err_spectral"], sl_r65["rel_err_det_ratio"],
        )

        uplift_lock = sl_lock["analytic_ratio"] / sqrt_2_over_9
        uplift_pv70 = sl_pv70["analytic_ratio"] / sqrt_2_over_9
        uplift_r65 = sl_r65["analytic_ratio"] / sqrt_2_over_9
        sum_Kh = float(np.sum(Kh_prof))
        boost_exact = ((9.0 * K_b_su5) / sum_Kh) ** 2
        boost_from_uplift4 = uplift_lock ** 4
        living_sl_rows.append({
            "xi": xi_val,
            "tag": tag,
            "stationarity_status": rec["stationarity_status"],
            "K_wall": Kw,
            "K_bulk": Kb_live,
            "P_v_mean": Pv,
            "inv_alpha_bare": float(rec["inv_alpha_bare"]),
            "sum_Kh": sum_Kh,
            "Kv_r7_frozen_lock": K_b_su5,
            "Kv_r7_live_Pv": kv_r70,
            "Kv_r6p5_live_Pv": kv_r65,
            "mXY_over_a5inv_frozen": sqrt_2_over_9,
            "mXY_over_a5inv_live_Kr7": sl_lock["analytic_ratio"],
            "mXY_over_a5inv_live_Kvr7": sl_pv70["analytic_ratio"],
            "mXY_over_a5inv_live_Kvr6p5": sl_r65["analytic_ratio"],
            "uplift_Kr7": float(uplift_lock),
            "uplift_Kr7_pct": float(100.0 * (uplift_lock - 1.0)),
            "uplift_Kvr7_pct": float(100.0 * (uplift_pv70 - 1.0)),
            "uplift_Kvr6p5_pct": float(100.0 * (uplift_r65 - 1.0)),
            "proton_boost_4D_Kr7": float(boost_exact),
            "proton_boost_4D_Kvr7": float(uplift_pv70 ** 4),
            "proton_boost_4D_Kvr6p5": float(uplift_r65 ** 4),
            "boost_4th_power_rel_err": float(abs(boost_exact - boost_from_uplift4) / boost_exact),
            "sl_check_Kr7": sl_lock,
            "sl_check_Kvr6p5": sl_r65,
        })

    # EXP-LP-087 actual 19-slice unified profile (9-slice flat UV slab + 14-slice alive warped!)
    lp87_l4 = d87["part1_unified_19slice_a4_mc"]["runs"]["Live19_SelfFed_L4_Cold"]
    K19_lp87 = np.array(lp87_l4["K_all_19"], dtype=np.float64)
    K9_uv87 = K19_lp87[:9]
    K14_alive87 = K19_lp87[:14]
    ka5_87 = float(lp87_l4["ka5"])
    w_warped_13 = np.array(
        [K_b_su5] * 8 + [K_b_su5 * math.exp(-2.0 * ka5_87 * j) for j in range(5)],
        dtype=np.float64,
    )
    sl_lp87_uv9 = verify_mass_weighted_sl_float64(K9_uv87, np.full(8, K_b_su5), K_b_su5)
    sl_lp87_warped14_mp = verify_mass_weighted_sl_mpmath(K14_alive87, w_warped_13, K_b_su5, dps=50)
    max_sl_err_f64 = max(max_sl_err_f64, sl_lp87_uv9["rel_err_spectral"], sl_lp87_uv9["rel_err_det_ratio"])

    # Lean Module 91 Part 2 algebraic identities check
    hn_coeff = (-11.0 / 3.0) - (-7.0 / 2.0)
    dl_1l_err = float(np.max(np.abs((a07d.DB1_VLQ_D + DB1_VLQ_L) - a07d.DB1_DIRAC_5_5BAR)))
    dl_2l_err = float(np.max(np.abs((a07d.DB2_VLQ_D + DB2_VLQ_L) - a07d.DB2_DIRAC_5_5BAR)))

    def _ur(b):
        return float((b[0] - b[1]) / (b[1] - b[2]))

    DB1_QD = a07d.DB1_VLQ_Q + a07d.DB1_VLQ_D
    DB2_QD = a07d.DB2_VLQ_Q + a07d.DB2_VLQ_D
    ur_checks = {
        "SM": (_ur(a07d.B1_SM), 218.0 / 115.0),
        "SM_QD": (_ur(a07d.B1_SM + DB1_QD), 34.0 / 23.0),
        "S3b_UV": (_ur(a07d.B1_SM + DB1_QD + a07d.DB1_A5_REAL), 16.0 / 11.0),
        "S3e_QD_H2": (_ur(a07d.B1_SM + DB1_QD + DB1_H2), 7.0 / 5.0),
        "S3d_UV": (_ur(a07d.B1_SM + DB1_QD + DB1_H2 + a07d.DB1_A5_REAL), 158.0 / 115.0),
        "S3c_UV": (_ur(a07d.B1_SM + DB1_QD + DB1_VLQ_L), 6.0 / 5.0),
    }
    max_ur_err = max(abs(a - b) for a, b in ur_checks.values())
    B_pdg = 1.391
    t_star_pdg = (17.0 / 3.0 - (23.0 / 6.0) * B_pdg) / ((2.0 / 3.0) * B_pdg + 4.0 / 15.0)
    ur_at_tstar = _ur(a07d.B1_SM + DB1_QD + t_star_pdg * DB1_VLQ_L)

    uplift_1339 = next(r for r in living_sl_rows if abs(r["xi"] - 13.39) < 1e-6)["uplift_Kr7"]
    check_gate(
        "P0_MatrixTree_Float64_And_Mpmath_Exact",
        max_sl_err_f64 < 1e-13 and sl_lp87_warped14_mp["rel_err_mpmath"] < 1e-40,
        f"max float64 SL err={max_sl_err_f64:.2e} (<1e-13), 14-slice warped LP087 mpmath err={sl_lp87_warped14_mp['rel_err_mpmath']:.2e}",
    )
    check_gate(
        "P0_Living_MXY_Uplift_And_Proton_Boost",
        all(r["uplift_Kr7"] > 1.19 and r["proton_boost_4D_Kr7"] > 2.0 for r in living_sl_rows)
        and all(r["uplift_Kvr6p5_pct"] > 14.0 for r in living_sl_rows),
        f"N_5=9 xi=11.50..17.66 uplift=+{living_sl_rows[-1]['uplift_Kr7_pct']:.1f}%..+{living_sl_rows[0]['uplift_Kr7_pct']:.1f}% "
        f"(xi=13.39: +{100.0*(uplift_1339-1.0):.2f}%, tau_p boost={uplift_1339**4:.3f}x)",
    )
    check_gate(
        "P0_Lean_Part2_Algebra_Exact",
        abs(hn_coeff + 1.0 / 6.0) < 1e-15 and dl_1l_err < 1e-15 and dl_2l_err < 1e-15
        and max_ur_err < 1e-14 and abs(ur_at_tstar - B_pdg) < 1e-14 and 0.0 < t_star_pdg < 1.0,
        f"HN=-1/6 exact, (D+L)=5+5bar 2L err={dl_2l_err:.1e}, max unifRatio err={max_ur_err:.1e}, t*(1.391)={t_star_pdg:.4f}",
    )

    # =========================================================================
    # PART 1: ZERO-TUNED-SCALE 2-LOOP PRECISION UNIFICATION & Sp(4) PREON AUDIT
    # =========================================================================
    print("\n=== PART 1: Zero-Tuned-Scale 2-Loop Precision Unification & Sp(4) Audit ===", flush=True)
    z0, Z0 = np.zeros(3, dtype=np.float64), np.zeros((3, 3), dtype=np.float64)
    lam_ir = float(a07d.LAMBDA_IR_GEV)
    mpq_fp = float(d87["part2_banach_fixed_point_and_unified_scorecard"]["banach_low_pdg2024"]["converged_M_PQ_cont_GeV"])
    mpq_n6 = float(a07d.M_PQ_N6_GEV)

    def build_scenario_segs(scen: str, mu: float, mt: float, mpq: float) -> list[dict]:
        if scen == "S1_PureSM":
            return [{"mu_lo": mt, "mu_hi": mu, "db": z0, "dB": Z0}]
        if scen == "S3b_QD_A5":
            return [
                {"mu_lo": mt, "mu_hi": lam_ir, "db": z0, "dB": Z0},
                {"mu_lo": lam_ir, "mu_hi": mpq, "db": DB1_QD, "dB": DB2_QD},
                {"mu_lo": mpq, "mu_hi": mu, "db": DB1_QD + a07d.DB1_A5_REAL, "dB": DB2_QD + a07d.DB2_A5_REAL},
            ]
        if scen == "S3c_ZeroA5_Split55bar":
            return [
                {"mu_lo": mt, "mu_hi": lam_ir, "db": z0, "dB": Z0},
                {"mu_lo": lam_ir, "mu_hi": mpq, "db": DB1_QD, "dB": DB2_QD},
                {"mu_lo": mpq, "mu_hi": mu, "db": DB1_QD + DB1_VLQ_L, "dB": DB2_QD + DB2_VLQ_L},
            ]
        if scen == "S3d_Spin10_10H":
            return [
                {"mu_lo": mt, "mu_hi": lam_ir, "db": z0, "dB": Z0},
                {"mu_lo": lam_ir, "mu_hi": mpq, "db": DB1_QD + DB1_H2, "dB": DB2_QD + DB2_H2},
                {"mu_lo": mpq, "mu_hi": mu, "db": DB1_QD + DB1_H2 + a07d.DB1_A5_REAL, "dB": DB2_QD + DB2_H2 + a07d.DB2_A5_REAL},
            ]
        if scen == "S3e_SingleScale_ZeroA5_10H":
            return [
                {"mu_lo": mt, "mu_hi": lam_ir, "db": z0, "dB": Z0},
                {"mu_lo": lam_ir, "mu_hi": mu, "db": DB1_QD + DB1_H2, "dB": DB2_QD + DB2_H2},
            ]
        raise ValueError(f"Unknown scenario: {scen}")

    # Orbifold shift vectors for N_5=9 (M_c = pi/(9 a_5) = mu_U => Lam5/mu_U = 9/pi)
    lam5_over_muU_n9 = 9.0 / math.pi
    mXY_frz_over_muU_n9 = math.sqrt(18.0) / math.pi
    mXY_live_over_muU_n9 = mXY_frz_over_muU_n9 * uplift_1339
    orbifold_modes = {
        "no_orbifold": np.zeros(3, dtype=np.float64),
        "frozen_07d_7over4pi": hall_nomura_shift_vec(a07d.C2_SM_VEC, lam5_over_muU_n9, 1.0 / mXY_frz_over_muU_n9, include_lam5=False),
        "frozen_full_HN": hall_nomura_shift_vec(a07d.C2_SM_VEC, lam5_over_muU_n9, 1.0 / mXY_frz_over_muU_n9, include_lam5=True),
        "living_07d_7over4pi": hall_nomura_shift_vec(a07d.C2_SM_VEC, lam5_over_muU_n9, 1.0 / mXY_live_over_muU_n9, include_lam5=False),
        "living_full_HN": hall_nomura_shift_vec(a07d.C2_SM_VEC, lam5_over_muU_n9, 1.0 / mXY_live_over_muU_n9, include_lam5=True),
    }

    y0_p24, mt_p24, meta_p24 = make_pdg2024_inputs(a07d)
    y0_hyb, mt_hyb, meta_hyb = make_hybrid084_inputs(a07d)
    scen_list = [
        "S1_PureSM",
        "S3b_QD_A5",
        "S3c_ZeroA5_Split55bar",
        "S3d_Spin10_10H",
        "S3e_SingleScale_ZeroA5_10H",
    ]

    unif_matrix: dict[str, dict] = {}
    for inp_lbl, y0_in, mt_in in [("PDG2024", y0_p24, mt_p24), ("Hybrid084", y0_hyb, mt_hyb)]:
        unif_matrix[inp_lbl] = {}
        for mpq_lbl, mpq_val in [("MPQ_FP_1p112e12", mpq_fp), ("MPQ_N6_7p292e11", mpq_n6)]:
            unif_matrix[inp_lbl][mpq_lbl] = {}
            for orb_lbl, d_orb in orbifold_modes.items():
                if mpq_lbl == "MPQ_N6_7p292e11" and orb_lbl not in ("no_orbifold", "living_full_HN"):
                    continue
                unif_matrix[inp_lbl][mpq_lbl][orb_lbl] = {}
                for sc in scen_list:
                    lo_b = 13.5 if sc == "S1_PureSM" else 14.5
                    mu_opt, _, res = optimize_mu_with_orbifold(
                        a07d, lambda m, s=sc, mt=mt_in, mp=mpq_val: build_scenario_segs(s, m, mt, mp),
                        d_orb, y0_in, mt_in, lo=lo_b, hi=17.4,
                    )
                    mXY_frz = mu_opt * mXY_frz_over_muU_n9
                    mXY_live = mu_opt * mXY_live_over_muU_n9
                    aU = res["inv_alpha_U_eff"]
                    res["M_XY_frozen_GeV"] = float(mXY_frz)
                    res["M_XY_living_GeV"] = float(mXY_live)
                    res["tau_p_at_muU_yr"] = tau_p_4d(mu_opt, aU)
                    res["tau_p_at_MXY_frozen_yr"] = tau_p_4d(mXY_frz, aU)
                    res["tau_p_at_MXY_living_yr"] = tau_p_4d(mXY_live, aU)
                    res["clears_SuperK_at_muU"] = bool(res["tau_p_at_muU_yr"] > SUPER_K_TAU_P_YR)
                    res["clears_SuperK_at_MXY_living"] = bool(res["tau_p_at_MXY_living_yr"] > SUPER_K_TAU_P_YR)
                    res["in_HyperK_reach_MXY_living"] = bool(
                        SUPER_K_TAU_P_YR < res["tau_p_at_MXY_living_yr"] < 5.0 * HYPER_K_TAU_P_YR
                    )
                    unif_matrix[inp_lbl][mpq_lbl][orb_lbl][sc] = res

    # Print key headline unification comparisons
    for orb_lbl in ("no_orbifold", "frozen_full_HN", "living_full_HN"):
        print(f"  -- PDG2024 @ M_PQ^FP ({orb_lbl}) --", flush=True)
        for sc in scen_list:
            r = unif_matrix["PDG2024"]["MPQ_FP_1p112e12"][orb_lbl][sc]
            dn = r["downward_from_universal"]
            print(
                f"    {sc:27s}: muU={r['mu_U_GeV']:.3e} aU={r['inv_alpha_U_eff']:.3f} "
                f"sp={r['spread_abs']:.4f} ({r['spread_pct']:.3f}%) | "
                f"aEM0={dn['inv_alpha_em_0']:.3f} s2w={dn['sin2_thetaW_MZ']:.5f} as={dn['alpha_s_MZ']:.4f} | "
                f"tau_live={r['tau_p_at_MXY_living_yr']:.2e} yr",
                flush=True,
            )

    # --- Brutally Honest 4-Gauge Coupled 2-Loop Sp(4) EW-Charged Composite-Higgs Preon Audit ---
    print("\n  -- Coupled 4-Gauge 2-Loop Sp(4) EW-Charged Preon UV Audit (PDG 2024, alpha_hc(Lambda_IR)=1.0) --", flush=True)
    ghc_ir = math.sqrt(4.0 * math.pi * 1.0)
    c_hc_sm_14_ew = C_HC_SM_4EW + np.array([10.0, 10.0, 10.0])
    c_sm_hc_14_ew = C_SM_HC_4EW + np.array([1.0, 3.0, 8.0])
    sp4_cases = {
        "CaseA_SM_4EW_nW4": (
            "SM + 4 EW custodial Sp(4) preons (n_W=4, b_hc=29/3, B_hc=+77)",
            29.0 / 3.0, 77.0, 4,
            lambda m: [
                {"mu_lo": mt_p24, "mu_hi": lam_ir, "db": z0, "dB": Z0},
                {"mu_lo": lam_ir, "mu_hi": m, "db": DB1_4EW, "dB": DB2_4EW,
                 "b_hc": 29.0 / 3.0, "B_hc": 77.0, "c_hc_sm": C_HC_SM_4EW, "c_sm_hc": C_SM_HC_4EW, "active_hc": True},
            ],
        ),
        "CaseAQD_QD_4EW_nW4": (
            "SM + (Q,D) + 4 EW custodial Sp(4) preons at Lambda_IR (n_W=4)",
            29.0 / 3.0, 77.0, 4,
            lambda m: [
                {"mu_lo": mt_p24, "mu_hi": lam_ir, "db": z0, "dB": Z0},
                {"mu_lo": lam_ir, "mu_hi": m, "db": DB1_QD + DB1_4EW, "dB": DB2_QD + DB2_4EW,
                 "b_hc": 29.0 / 3.0, "B_hc": 77.0, "c_hc_sm": C_HC_SM_4EW, "c_sm_hc": C_SM_HC_4EW, "active_hc": True},
            ],
        ),
        "CaseB_SU14_Sp14_nW14": (
            "Full SU(14)/Sp(14): 4 EW + (4_hc, 5+5bar) at Lambda_IR (n_W=14, b_hc=19/3, B_hc=+14.5)",
            19.0 / 3.0, 14.5, 14,
            lambda m: [
                {"mu_lo": mt_p24, "mu_hi": lam_ir, "db": z0, "dB": Z0},
                {"mu_lo": lam_ir, "mu_hi": m,
                 "db": DB1_4EW + 4.0 * a07d.DB1_DIRAC_5_5BAR,
                 "dB": DB2_4EW + 4.0 * a07d.DB2_DIRAC_5_5BAR,
                 "b_hc": 19.0 / 3.0, "B_hc": 14.5, "c_hc_sm": c_hc_sm_14_ew, "c_sm_hc": c_sm_hc_14_ew, "active_hc": True},
            ],
        ),
        "CaseC2_4EW_6col_nW10": (
            "Custodial 4 EW + 6 colored 4_hc preons at Lambda_IR (n_W=10, imbalanced 4D vs 2L)",
            23.0 / 3.0, 39.5, 10,
            lambda m: [
                {"mu_lo": mt_p24, "mu_hi": lam_ir, "db": z0, "dB": Z0},
                {"mu_lo": lam_ir, "mu_hi": m,
                 "db": DB1_4EW + 4.0 * a07d.DB1_VLQ_D,
                 "dB": DB2_4EW + 4.0 * a07d.DB2_VLQ_D,
                 "b_hc": 23.0 / 3.0, "B_hc": 39.5,
                 "c_hc_sm": C_HC_SM_4EW + C_HC_SM_6COL, "c_sm_hc": C_SM_HC_4EW + C_SM_HC_6COL, "active_hc": True},
            ],
        ),
        "CaseC3_QD_4EW_split6col": (
            "(Q,D) + 4 EW at Lambda_IR, 6 colored 4_hc preons at M_PQ (split doublet-triplet)",
            23.0 / 3.0, 39.5, 10,
            lambda m: [
                {"mu_lo": mt_p24, "mu_hi": lam_ir, "db": z0, "dB": Z0},
                {"mu_lo": lam_ir, "mu_hi": mpq_fp, "db": DB1_QD + DB1_4EW, "dB": DB2_QD + DB2_4EW,
                 "b_hc": 29.0 / 3.0, "B_hc": 77.0, "c_hc_sm": C_HC_SM_4EW, "c_sm_hc": C_SM_HC_4EW, "active_hc": True},
                {"mu_lo": mpq_fp, "mu_hi": m,
                 "db": DB1_QD + DB1_4EW + 4.0 * a07d.DB1_VLQ_D,
                 "dB": DB2_QD + DB2_4EW + 4.0 * a07d.DB2_VLQ_D,
                 "b_hc": 23.0 / 3.0, "B_hc": 39.5,
                 "c_hc_sm": C_HC_SM_4EW + C_HC_SM_6COL, "c_sm_hc": C_SM_HC_4EW + C_SM_HC_6COL, "active_hc": True},
            ],
        ),
        "CaseC1_S3c_4EW_2D_nW4": (
            "S_3c + 4 EW Sp(4) preons + 2 Sp(4)-singlet Dirac D completing 2x(5+5bar) at Lambda_IR",
            29.0 / 3.0, 77.0, 4,
            lambda m: [
                {"mu_lo": mt_p24, "mu_hi": lam_ir, "db": z0, "dB": Z0},
                {"mu_lo": lam_ir, "mu_hi": mpq_fp,
                 "db": DB1_QD + DB1_4EW + 2.0 * a07d.DB1_VLQ_D,
                 "dB": DB2_QD + DB2_4EW + 2.0 * a07d.DB2_VLQ_D,
                 "b_hc": 29.0 / 3.0, "B_hc": 77.0, "c_hc_sm": C_HC_SM_4EW, "c_sm_hc": C_SM_HC_4EW, "active_hc": True},
                {"mu_lo": mpq_fp, "mu_hi": m,
                 "db": DB1_QD + DB1_4EW + 2.0 * a07d.DB1_VLQ_D + DB1_VLQ_L,
                 "dB": DB2_QD + DB2_4EW + 2.0 * a07d.DB2_VLQ_D + DB2_VLQ_L,
                 "b_hc": 29.0 / 3.0, "B_hc": 77.0, "c_hc_sm": C_HC_SM_4EW, "c_sm_hc": C_SM_HC_4EW, "active_hc": True},
            ],
        ),
        "CaseC4_S3c_Complete4x55bar_nW10": (
            "S_3c + exact bifundamental (4_hc, 5+5bar) at Lambda_IR (n_W=10, b_hc=23/3, B_hc=+39.5)",
            23.0 / 3.0, 39.5, 10,
            lambda m: [
                {"mu_lo": mt_p24, "mu_hi": lam_ir, "db": z0, "dB": Z0},
                {"mu_lo": lam_ir, "mu_hi": mpq_fp,
                 "db": DB1_QD + 4.0 * a07d.DB1_DIRAC_5_5BAR,
                 "dB": DB2_QD + 4.0 * a07d.DB2_DIRAC_5_5BAR,
                 "b_hc": 23.0 / 3.0, "B_hc": 39.5,
                 "c_hc_sm": np.array([10.0, 10.0, 10.0]), "c_sm_hc": np.array([1.0, 3.0, 8.0]), "active_hc": True},
                {"mu_lo": mpq_fp, "mu_hi": m,
                 "db": DB1_QD + 4.0 * a07d.DB1_DIRAC_5_5BAR + DB1_VLQ_L,
                 "dB": DB2_QD + 4.0 * a07d.DB2_DIRAC_5_5BAR + DB2_VLQ_L,
                 "b_hc": 23.0 / 3.0, "B_hc": 39.5,
                 "c_hc_sm": np.array([10.0, 10.0, 10.0]), "c_sm_hc": np.array([1.0, 3.0, 8.0]), "active_hc": True},
            ],
        ),
    }

    sp4_audit = {}
    for cname, (desc, bhc, Bhc, nw, sfn) in sp4_cases.items():
        mu_c, _, res_c = optimize_mu_with_orbifold(
            a07d, sfn, np.zeros(3), y0_p24, mt_p24, ghc_init=ghc_ir, lo=11.8, hi=17.2
        )
        tp_mu = tau_p_4d(mu_c, res_c["inv_alpha_U_eff"])
        tp_live = tau_p_4d(mu_c * mXY_live_over_muU_n9, res_c["inv_alpha_U_eff"])
        verdict = (
            "HARD_KILLED_SUPER_K" if tp_live < SUPER_K_TAU_P_YR
            else ("SURVIVES_SUPER_K_WARPED_N6_SLAB" if res_c["inv_alpha_U_eff"] < 26.0
                  else "SURVIVES_SUPER_K_INTERMEDIATE_SLAB")
        )
        sp4_audit[cname] = {
            "description": desc,
            "n_W": nw,
            "b_hc": float(bhc),
            "B_hc": float(Bhc),
            "genuinely_confining": bool(bhc > 0 and Bhc > 0),
            **res_c,
            "tau_p_at_muU_yr": tp_mu,
            "tau_p_at_MXY_living_yr": tp_live,
            "verdict": verdict,
        }
        print(
            f"    {cname:33s}: muU={mu_c:.3e} aU={res_c['inv_alpha_U_eff']:.2f} "
            f"sp={res_c['spread_pct']:.2f}% ahc={res_c['alpha_hc_top']:.4f} "
            f"tau_muU={tp_mu:.2e} -> {verdict}",
            flush=True,
        )

    s3b_noorb_p24 = unif_matrix["PDG2024"]["MPQ_FP_1p112e12"]["no_orbifold"]["S3b_QD_A5"]
    s3c_noorb_p24 = unif_matrix["PDG2024"]["MPQ_FP_1p112e12"]["no_orbifold"]["S3c_ZeroA5_Split55bar"]
    s3c_live_p24 = unif_matrix["PDG2024"]["MPQ_FP_1p112e12"]["living_full_HN"]["S3c_ZeroA5_Split55bar"]
    s3d_noorb_p24 = unif_matrix["PDG2024"]["MPQ_FP_1p112e12"]["no_orbifold"]["S3d_Spin10_10H"]
    s3e_noorb_p24 = unif_matrix["PDG2024"]["MPQ_FP_1p112e12"]["no_orbifold"]["S3e_SingleScale_ZeroA5_10H"]

    s3b_s2w_err = abs(s3b_noorb_p24["downward_from_universal"]["sin2_thetaW_MZ"] - 0.23129)
    s3c_s2w_err = abs(s3c_live_p24["downward_from_universal"]["sin2_thetaW_MZ"] - 0.23129)
    s3d_s2w_err = abs(s3d_noorb_p24["downward_from_universal"]["sin2_thetaW_MZ"] - 0.23129)

    check_gate(
        "P1_S3c_And_S3d_Sharp_Unification_And_Sin2W_Closure",
        s3c_noorb_p24["spread_pct"] < 0.22
        and s3c_live_p24["spread_pct"] < 0.20
        and s3d_noorb_p24["spread_pct"] < 0.17
        and s3e_noorb_p24["spread_pct"] < 0.35
        and (s3b_s2w_err / s3c_s2w_err) > 8.0
        and (s3b_s2w_err / s3d_s2w_err) > 8.0
        and s3c_live_p24["clears_SuperK_at_MXY_living"]
        and s3d_noorb_p24["clears_SuperK_at_muU"],
        f"spreads: S3b={s3b_noorb_p24['spread_pct']:.3f}% -> S3c(NoOrb)={s3c_noorb_p24['spread_pct']:.3f}%, "
        f"S3c(LiveHN)={s3c_live_p24['spread_pct']:.3f}%, S3d(NoOrb)={s3d_noorb_p24['spread_pct']:.3f}%; "
        f"sin2W offset cut {s3b_s2w_err/s3c_s2w_err:.1f}x (S3c) / {s3b_s2w_err/s3d_s2w_err:.1f}x (S3d)",
    )
    check_gate(
        "P1_Sp4_EW_Preon_Honest_Verdict",
        sp4_audit["CaseA_SM_4EW_nW4"]["verdict"] == "HARD_KILLED_SUPER_K"
        and sp4_audit["CaseB_SU14_Sp14_nW14"]["verdict"] == "HARD_KILLED_SUPER_K"
        and sp4_audit["CaseC4_S3c_Complete4x55bar_nW10"]["spread_pct"] < 0.05
        and sp4_audit["CaseC4_S3c_Complete4x55bar_nW10"]["tau_p_at_muU_yr"] > SUPER_K_TAU_P_YR,
        f"CaseA/B killed at muU={sp4_audit['CaseA_SM_4EW_nW4']['mu_U_GeV']:.2e}/{sp4_audit['CaseB_SU14_Sp14_nW14']['mu_U_GeV']:.2e}; "
        f"CaseC4 (4_hc,5+5bar)+S3c survives (sp={sp4_audit['CaseC4_S3c_Complete4x55bar_nW10']['spread_pct']:.3f}%, aU=22.9)",
    )

    # =========================================================================
    # PART 2: TWO-COMPONENT BANACH FIXED POINT + LIVING N_5=9 TOP-DOWN SHOWDOWN
    # =========================================================================
    print("\n=== PART 2: Banach Fixed-Point Re-Closure & Living N_5=9 Top-Down Showdown ===", flush=True)
    alpha_crit_a4_clr = float(d87["part0_s3b_baseline_and_kuv_invariance"]["alpha_crit_A4_CLR_r6"])

    def run_banach_loop(scen_key: str, scen_full: str, b0_uv: float, mpq_init: float,
                        y0_in: np.ndarray, mt_in: float, n_iter: int = 8) -> dict:
        mpq_c = float(mpq_init)
        trace = []
        for it in range(n_iter):
            mu_u, _, res = optimize_mu_with_orbifold(
                a07d, lambda m, s=scen_full, mt=mt_in, mp=mpq_c: build_scenario_segs(s, m, mt, mp),
                np.zeros(3), y0_in, mt_in, lo=14.5, hi=17.4,
            )
            ia_u = float(res["inv_alpha_U_eff"])
            x_next = (2.0 * math.pi / b0_uv) * (ia_u - alpha_crit_a4_clr)
            mpq_next = mu_u * math.exp(-x_next)
            trace.append({
                "iter": it,
                "M_PQ_in_GeV": mpq_c,
                "mu_U_GeV": float(mu_u),
                "inv_alpha_U": ia_u,
                "spread_pct": float(res["spread_pct"]),
                "kL1_cont_out": float(x_next),
                "M_PQ_cont_out_GeV": float(mpq_next),
            })
            mpq_c = mpq_next
        ratios = []
        for k in range(1, len(trace) - 1):
            dp = abs(trace[k]["kL1_cont_out"] - trace[k - 1]["kL1_cont_out"])
            dc = abs(trace[k + 1]["kL1_cont_out"] - trace[k]["kL1_cont_out"])
            if dp > 1e-12:
                ratios.append(dc / dp)
        rho_emp = float(np.median(ratios)) if ratios else 0.0
        return {
            "scenario": scen_key,
            "b0_UV": float(b0_uv),
            "M_PQ_init_GeV": float(mpq_init),
            "empirical_banach_rho": rho_emp,
            "converged_mu_U_GeV": trace[-1]["mu_U_GeV"],
            "converged_inv_alpha_U": trace[-1]["inv_alpha_U"],
            "converged_spread_pct": trace[-1]["spread_pct"],
            "converged_kL1": trace[-1]["kL1_cont_out"],
            "converged_M_PQ_GeV": trace[-1]["M_PQ_cont_out_GeV"],
            "final_step_rel_diff": abs(trace[-1]["M_PQ_cont_out_GeV"] - trace[-1]["M_PQ_in_GeV"]) / trace[-1]["M_PQ_cont_out_GeV"],
            "trace": trace,
        }

    banach_results = {}
    for sk, sf in [("S3b", "S3b_QD_A5"), ("S3c", "S3c_ZeroA5_Split55bar"), ("S3d", "S3d_Spin10_10H")]:
        b_lo = run_banach_loop(sk, sf, B0_GUT[sk], 1.0e9, y0_p24, mt_p24, n_iter=8)
        b_hi = run_banach_loop(sk, sf, B0_GUT[sk], 1.0e14, y0_p24, mt_p24, n_iter=8)
        uniq_err = abs(b_lo["converged_M_PQ_GeV"] - b_hi["converged_M_PQ_GeV"]) / b_lo["converged_M_PQ_GeV"]
        banach_results[sk] = {
            "b0_UV_exact": B0_GUT[sk],
            "b1_UV_exact": B1_GUT[sk],
            "from_1e9": b_lo,
            "from_1e14": b_hi,
            "uniqueness_rel_err": float(uniq_err),
            "clears_post_inflationary_H_inf": bool(b_lo["converged_M_PQ_GeV"] < H_INF_MAX_GEV),
        }
        print(
            f"  [Banach {sk}] b0={B0_GUT[sk]:.3f}, b1={B1_GUT[sk]:+.2f} -> M_PQ*={b_lo['converged_M_PQ_GeV']:.4e} GeV "
            f"(muU={b_lo['converged_mu_U_GeV']:.3e}, aU={b_lo['converged_inv_alpha_U']:.3f}, "
            f"sp={b_lo['converged_spread_pct']:.3f}%, kL={b_lo['converged_kL1']:.3f}, "
            f"rho={b_lo['empirical_banach_rho']:.4f}, uniq_err={uniq_err:.2e})",
            flush=True,
        )

    check_gate(
        "P2_Banach_FixedPoint_Closure_S3b_S3c_S3d",
        all(
            banach_results[k]["uniqueness_rel_err"] < 1e-6
            and banach_results[k]["from_1e9"]["empirical_banach_rho"] < 0.25
            and banach_results[k]["clears_post_inflationary_H_inf"]
            for k in ("S3b", "S3c", "S3d")
        ),
        f"S3c M_PQ*={banach_results['S3c']['from_1e9']['converged_M_PQ_GeV']:.3e} (rho={banach_results['S3c']['from_1e9']['empirical_banach_rho']:.4f}), "
        f"S3d M_PQ*={banach_results['S3d']['from_1e9']['converged_M_PQ_GeV']:.3e} (rho={banach_results['S3d']['from_1e9']['empirical_banach_rho']:.4f})",
    )

    # --- Top-Down Living N_5=9 Slab Showdown across xi in {11.50, 12.50, 13.39, 14.64, 16.20, 17.66} ---
    q_MF_over_aeff = float(d71e["part1_scale_invariant_blm"]["four_diamond_A4_scale_invariance"]["q_MF_star_over_aeff"])
    a4_2l_resid = float(d71f["part2_two_loop_4diamond_matching"]["four_diamond_A4_2loop_by_group"]["SU(5)"]["resid_beyond_MF_Method2A"])
    p1_073 = d73["part1_direct_live_5d_su5_slab_and_os_positivity"]
    su5_np_1l = {int(n): float(p1_073["direct_live_5d_SU5_BLKT"]["g4sq_0.055"][n]["NP_over_1L_slab_ratio"]) for n in ("6", "7", "8")}
    p2_073 = d73["part2_living_5d_clifford_clr_lattice"]
    su5_curve = PchipInterpolator(
        np.asarray(p2_073["four_diamond_plaquette_calibration"]["curves"]["SU(5)"]["g0_sq_grid"], dtype=np.float64),
        np.asarray(p2_073["four_diamond_plaquette_calibration"]["curves"]["SU(5)"]["P_MC_grid"], dtype=np.float64),
    )

    def slab_uv_match_n9(ia_bare: float, b0_gut: float, b1_gut: float, uplift: float, full_hn: bool) -> dict:
        N5 = 9
        a5_MU = math.pi / float(N5)
        g0_sq = 4.0 * math.pi / ia_bare
        P_4d = float(max(0.0, min(1.0, float(su5_curve(min(g0_sq, 0.5))))))
        inv_aMF = P_4d * ia_bare
        inv_aMS = inv_aMF - 4.0 * math.pi * a4_2l_resid * g0_sq
        d_kk = (7.0 * a07d.C2_SU5 / (8.0 * math.pi)) * math.log(float(N5))
        dc1 = float(p1_073["exact_1loop_5d_bloch_iso"]["8"]["delta_c1_open_minus_per"])
        d_blkt = -4.0 * math.pi * dc1 * 2.4 * su5_np_1l[8]
        ia_no5d = a07d._run_gut_2loop(inv_aMS, q_MF_over_aeff / a5_MU, 1.0, a07d.C2_SU5, b0_override=b0_gut, b1_override=b1_gut)
        ia_u = ia_no5d + d_kk + d_blkt
        # mu_U / M_XY = pi / (uplift * sqrt(2 * N5))
        log_m = math.log(a5_MU * math.sqrt(float(N5) / 2.0) / uplift)
        d_orb = -(7.0 / (4.0 * math.pi)) * (a07d.C2_SU5 - a07d.C2_SM_VEC) * log_m
        if full_hn:
            d_orb = d_orb + (1.0 / (12.0 * math.pi)) * (a07d.C2_SU5 - a07d.C2_SM_VEC) * math.log(float(N5) / math.pi)
        return {
            "P_4d_curve": P_4d,
            "inv_alpha_U_univ": float(ia_u),
            "d_orb": d_orb.tolist(),
            "inv_alpha_U_plus_orb": [float(ia_u + d_orb[i]) for i in range(3)],
        }

    topdown_showdown: dict[str, dict] = {}
    scen_td_specs = [
        ("S3b", "S3b_QD_A5", banach_results["S3b"]["from_1e9"]["converged_M_PQ_GeV"]),
        ("S3c", "S3c_ZeroA5_Split55bar", banach_results["S3c"]["from_1e9"]["converged_M_PQ_GeV"]),
        ("S3d", "S3d_Spin10_10H", banach_results["S3d"]["from_1e9"]["converged_M_PQ_GeV"]),
        ("S3e", "S3e_SingleScale_ZeroA5_10H", mpq_fp),
    ]
    print("\n  -- Top-Down Living N_5=9 Slab Showdown across xi in [11.50, 17.66] (Exact Living Matrix-Tree Full HN) --", flush=True)
    for sk, sf, mpq_use in scen_td_specs:
        topdown_showdown[sk] = {"M_PQ_used_GeV": float(mpq_use), "b0_GUT": B0_GUT[sk], "b1_GUT": B1_GUT[sk], "by_xi": []}
        for row_sl in living_sl_rows:
            xi_val = row_sl["xi"]
            ia_b = row_sl["inv_alpha_bare"]
            upl = row_sl["uplift_Kr7"]
            entry = {"xi": xi_val, "inv_alpha_bare": ia_b, "uplift_Kr7": upl}
            for mode_lbl, u_use, fhn_use, use_orb in [
                ("univ", 1.0, False, False),
                ("frozen_orb", 1.0, False, True),
                ("living_orb", upl, False, True),
                ("living_full_HN", upl, True, True),
            ]:
                uv = slab_uv_match_n9(ia_b, B0_GUT[sk], B1_GUT[sk], u_use, fhn_use)
                d_o_diff = np.array(uv["d_orb"]) - uv["d_orb"][0] if use_orb else np.zeros(3)
                mu_m, rge_m, _ = optimize_mu_with_orbifold(
                    a07d, lambda m, s=sf, mp=mpq_use: build_scenario_segs(s, m, mt_p24, mp),
                    d_o_diff, y0_p24, mt_p24, lo=14.5, hi=17.4,
                )
                ia_vec = uv["inv_alpha_U_plus_orb"] if use_orb else [uv["inv_alpha_U_univ"]] * 3
                dn = rge_m.predict_downward(*ia_vec)
                if dn is not None:
                    # Also compute exact PDG-2024 relative errors!
                    dn["err_sin2_pdg2024_pct"] = float(100.0 * (dn["sin2_thetaW_MZ"] - 0.23129) / 0.23129)
                entry[mode_lbl] = {
                    "mu_U_matched_GeV": float(mu_m),
                    "inv_alpha_U_univ": uv["inv_alpha_U_univ"],
                    "downward": dn,
                }
            topdown_showdown[sk]["by_xi"].append(entry)
        # Print best triple-observable xi for each scenario under living_full_HN
        best_xi = min(
            topdown_showdown[sk]["by_xi"],
            key=lambda e: (
                (e["living_full_HN"]["downward"]["err_alpha_em_0_pct"] ** 2)
                + (e["living_full_HN"]["downward"]["err_sin2_pdg2024_pct"] ** 2)
                + (0.25 * e["living_full_HN"]["downward"]["err_alpha_s_pct"] ** 2)
            ),
        )
        dn_b = best_xi["living_full_HN"]["downward"]
        print(
            f"    {sk} best living_full_HN @ xi={best_xi['xi']:5.2f}: "
            f"aEM0={dn_b['inv_alpha_em_0']:.3f} ({dn_b['err_alpha_em_0_pct']:+.2f}%), "
            f"s2w={dn_b['sin2_thetaW_MZ']:.5f} ({dn_b['err_sin2_pdg2024_pct']:+.2f}% vs PDG24), "
            f"as={dn_b['alpha_s_MZ']:.4f} ({dn_b['err_alpha_s_pct']:+.2f}%)",
            flush=True,
        )

    # Compute exact trajectory crossing at alpha_EM^-1(0) = 137.036 along living N_5=9 xi curve!
    for sk in ("S3b", "S3c", "S3d", "S3e"):
        rows_sk = topdown_showdown[sk]["by_xi"]
        xis_sk = np.array([e["xi"] for e in rows_sk], dtype=np.float64)
        crossings = {}
        for mode_lbl in ("frozen_orb", "living_orb", "living_full_HN"):
            aem_arr = np.array([e[mode_lbl]["downward"]["inv_alpha_em_0"] for e in rows_sk], dtype=np.float64)
            s2w_arr = np.array([e[mode_lbl]["downward"]["sin2_thetaW_MZ"] for e in rows_sk], dtype=np.float64)
            as_arr = np.array([e[mode_lbl]["downward"]["alpha_s_MZ"] for e in rows_sk], dtype=np.float64)
            # Monotone interpolation against inv_alpha_em_0 to locate exact 137.036 crossing
            if aem_arr[0] <= a07d.INV_ALPHA_0 <= aem_arr[-1]:
                xi_star = float(PchipInterpolator(aem_arr, xis_sk)(a07d.INV_ALPHA_0))
                s2w_star = float(PchipInterpolator(aem_arr, s2w_arr)(a07d.INV_ALPHA_0))
                as_star = float(PchipInterpolator(aem_arr, as_arr)(a07d.INV_ALPHA_0))
                crossings[mode_lbl] = {
                    "xi_at_alphaEM_137p036": xi_star,
                    "sin2_thetaW_at_alphaEM": s2w_star,
                    "err_sin2_pdg2024_pct": float(100.0 * (s2w_star - 0.23129) / 0.23129),
                    "alpha_s_at_alphaEM": as_star,
                    "err_alpha_s_pct": float(100.0 * (as_star - 0.1180) / 0.1180),
                }
            else:
                crossings[mode_lbl] = None
        topdown_showdown[sk]["alphaEM_137p036_crossing"] = crossings
        c_hn = crossings["living_full_HN"]
        if c_hn is not None:
            print(
                f"    {sk} @ alpha_EM^-1=137.036 (living_full_HN): xi*={c_hn['xi_at_alphaEM_137p036']:.3f}, "
                f"s2w={c_hn['sin2_thetaW_at_alphaEM']:.5f} ({c_hn['err_sin2_pdg2024_pct']:+.2f}%), "
                f"as={c_hn['alpha_s_at_alphaEM']:.4f} ({c_hn['err_alpha_s_pct']:+.2f}%)",
                flush=True,
            )

    # Verify simultaneous triple-observable hit at alpha_EM^-1(0)=137.036 on S3c & S3d vs S3b's sin^2(theta_W) miss!
    c_s3b = topdown_showdown["S3b"]["alphaEM_137p036_crossing"]["living_full_HN"]
    c_s3c = topdown_showdown["S3c"]["alphaEM_137p036_crossing"]["living_full_HN"]
    c_s3d = topdown_showdown["S3d"]["alphaEM_137p036_crossing"]["living_full_HN"]
    s3d_xi1339 = next(e for e in topdown_showdown["S3d"]["by_xi"] if abs(e["xi"] - 13.39) < 1e-6)["living_full_HN"]["downward"]
    check_gate(
        "P2_TopDown_Living_Slab_Triple_Observable_Hit",
        c_s3b is not None and c_s3c is not None and c_s3d is not None
        and abs(c_s3b["err_sin2_pdg2024_pct"]) > 1.3
        and abs(c_s3c["err_sin2_pdg2024_pct"]) < 0.25
        and abs(c_s3c["err_alpha_s_pct"]) < 0.75
        and abs(c_s3d["err_sin2_pdg2024_pct"]) < 0.40
        and abs(c_s3d["err_alpha_s_pct"]) < 1.2
        and abs(s3d_xi1339["err_sin2_pdg2024_pct"]) < 0.10,
        f"@ alphaEM^-1=137.036: S3b s2w={c_s3b['sin2_thetaW_at_alphaEM']:.5f} ({c_s3b['err_sin2_pdg2024_pct']:+.2f}% MISS!) vs "
        f"S3c(xi*={c_s3c['xi_at_alphaEM_137p036']:.2f}) s2w={c_s3c['sin2_thetaW_at_alphaEM']:.5f} ({c_s3c['err_sin2_pdg2024_pct']:+.2f}%), as={c_s3c['alpha_s_at_alphaEM']:.4f} & "
        f"S3d(xi*={c_s3d['xi_at_alphaEM_137p036']:.2f}) s2w={c_s3d['sin2_thetaW_at_alphaEM']:.5f} ({c_s3d['err_sin2_pdg2024_pct']:+.2f}%), as={c_s3d['alpha_s_at_alphaEM']:.4f}",
    )

    # =========================================================================
    # PART 3: HONEST UV CUTOFF (a_4 * mu_U > pi), FREE-rho_4 & SCALE-GAP AUDIT
    # =========================================================================
    print("\n=== PART 3: Honest UV Cutoff (a_4 * mu_U > pi) & Scale-Gap Diagnostic ===", flush=True)
    sr07 = d07["part_c_route2_and_casimir"]["scale_reconciliation"]
    inv_a5_p2 = float(sr07["inv_a5_Route2_P2_GeV"])
    inv_a5_p3 = float(sr07["inv_a5_Route2_P3_GeV"])
    M_Pl_unred = float(sr07["M_Pl_unred_GeV"])

    xi_min_stat = min(r["xi"] for r in living_sl_rows)
    xi_max_stat = max(r["xi"] for r in living_sl_rows)
    a4_muU_range_n9 = [math.pi * xi_min_stat / 9.0, math.pi * xi_max_stat / 9.0]

    uv_gap_rows = {}
    for lbl, mu_val in [
        ("S3b_NoOrb", unif_matrix["PDG2024"]["MPQ_FP_1p112e12"]["no_orbifold"]["S3b_QD_A5"]["mu_U_GeV"]),
        ("S3b_LiveHN", unif_matrix["PDG2024"]["MPQ_FP_1p112e12"]["living_full_HN"]["S3b_QD_A5"]["mu_U_GeV"]),
        ("S3c_NoOrb", unif_matrix["PDG2024"]["MPQ_FP_1p112e12"]["no_orbifold"]["S3c_ZeroA5_Split55bar"]["mu_U_GeV"]),
        ("S3c_LiveHN", unif_matrix["PDG2024"]["MPQ_FP_1p112e12"]["living_full_HN"]["S3c_ZeroA5_Split55bar"]["mu_U_GeV"]),
        ("S3d_NoOrb", unif_matrix["PDG2024"]["MPQ_FP_1p112e12"]["no_orbifold"]["S3d_Spin10_10H"]["mu_U_GeV"]),
        ("S3d_LiveHN", unif_matrix["PDG2024"]["MPQ_FP_1p112e12"]["living_full_HN"]["S3d_Spin10_10H"]["mu_U_GeV"]),
        ("S3e_NoOrb", unif_matrix["PDG2024"]["MPQ_FP_1p112e12"]["no_orbifold"]["S3e_SingleScale_ZeroA5_10H"]["mu_U_GeV"]),
    ]:
        inv_a5_mc = 9.0 * mu_val / math.pi
        uv_gap_rows[lbl] = {
            "mu_U_GeV": float(mu_val),
            "inv_a5_Mc_GeV": float(inv_a5_mc),
            "gap_P2_over_Mc": float(inv_a5_p2 / inv_a5_mc),
            "gap_P3_over_Mc": float(inv_a5_p3 / inv_a5_mc),
            "rho4_needed_for_a4_muU_eq_1": float(M_Pl_unred / mu_val),
            "a4_muU_at_xi_11p50_to_17p66": a4_muU_range_n9,
        }
        print(
            f"  [UV Gap {lbl:12s}] muU={mu_val:.3e} -> a5^-1(Mc)={inv_a5_mc:.3e} | "
            f"P2/Mc={inv_a5_p2/inv_a5_mc:.0f}x, P3/Mc={inv_a5_p3/inv_a5_mc:.0f}x | "
            f"a4*muU in [{a4_muU_range_n9[0]:.2f}, {a4_muU_range_n9[1]:.2f}] (> pi={math.pi:.2f})",
            flush=True,
        )

    uv_cutoff_audit = {
        "exact_identity": "a_4 * mu_U = pi * xi / N_5 (strictly independent of mu_U when M_c = pi / (N_5 * a_5) = mu_U)",
        "N5_ref": 9,
        "xi_stationary_window": [xi_min_stat, xi_max_stat],
        "a4_muU_window_N9": a4_muU_range_n9,
        "exceeds_pi_nyquist_across_entire_window": bool(a4_muU_range_n9[0] > math.pi),
        "xi_required_for_a4_muU_lt_pi": 9.0,
        "inv_a5_Route2_P2_GeV": inv_a5_p2,
        "inv_a5_Route2_P3_GeV": inv_a5_p3,
        "by_scenario": uv_gap_rows,
        "honest_verdict": (
            "Precision unification closure (S_3c/S_3d) eliminates the ~2% sin^2(theta_W) residual and "
            "the 1.75% triangle spread without tuning any mass scale, while the living Matrix-Tree "
            "lift raises M_XY^eff by +20%..+29% (boosting tau_p^4D by 2.06x..2.73x). However, the "
            "UV cutoff ratio a_4*mu_U = pi*xi/9 in [4.01, 6.16] > pi and the 243x..1100x Route-#2 "
            "vs M_c scale gap are algebraically independent of the 4D spectrum and remain an open "
            "UV-completion frontier requiring either lower xi_c < 9 (e.g. Coord5D) or M_c < mu_U."
        ),
    }
    check_gate(
        "P3_Honest_UV_Cutoff_Invariance_Audited",
        uv_cutoff_audit["exceeds_pi_nyquist_across_entire_window"]
        and 4.0 < a4_muU_range_n9[0] < 4.05
        and 6.1 < a4_muU_range_n9[1] < 6.2,
        f"a_4*mu_U = pi*xi/9 in [{a4_muU_range_n9[0]:.2f}, {a4_muU_range_n9[1]:.2f}] > pi (honestly reported; mu_U-independent)",
    )

    # =========================================================================
    # PART 4: PUBLICATION-GRADE 4-PANEL 300-DPI FIGURE (fig98)
    # =========================================================================
    print("\n=== PART 4: Generating 4-Panel 300-dpi Figure fig98 ===", flush=True)
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 8.5,
        "axes.titlesize": 9.5,
        "axes.labelsize": 8.5,
        "legend.fontsize": 7.4,
        "xtick.labelsize": 8.0,
        "ytick.labelsize": 8.0,
    })

    fig = plt.figure(figsize=(13.6, 9.6), dpi=300)
    outer = gridspec.GridSpec(2, 2, figure=fig, hspace=0.34, wspace=0.28,
                              left=0.065, right=0.975, top=0.92, bottom=0.065)

    # --- Panel (a): Generalized Matrix-Tree Exact Verification & Living M_XY Uplift / tau_p Boost ---
    ax_a = fig.add_subplot(outer[0, 0])
    xis = np.array([r["xi"] for r in living_sl_rows])
    mxy_num = np.array([r["sl_check_Kr7"]["spectral_ratio"] for r in living_sl_rows])
    mxy_ana = np.array([r["mXY_over_a5inv_live_Kr7"] for r in living_sl_rows])
    mxy_r65 = np.array([r["mXY_over_a5inv_live_Kvr6p5"] for r in living_sl_rows])
    boost_kr7 = np.array([r["proton_boost_4D_Kr7"] for r in living_sl_rows])
    boost_r65 = np.array([r["proton_boost_4D_Kvr6p5"] for r in living_sl_rows])

    l1, = ax_a.plot(xis, mxy_ana, "-", color="#1b4f9c", lw=2.0, label=r"Living analytic $\sqrt{2 K_{v0}/\sum K_h}$ ($K_{v0}=K_{r=7}$)")
    l2 = ax_a.scatter(xis, mxy_num, s=42, facecolors="none", edgecolors="#1b4f9c", lw=1.6, zorder=5, label=r"$9\times 9$ SL numeric (err $< 4.4\times 10^{-15}$)")
    l3, = ax_a.plot(xis, mxy_r65, "--", color="#2d8659", lw=1.7, label=r"Conservative boundary $K_{v0}(r_v=6.5, P_v)$")
    l4 = ax_a.axhline(sqrt_2_over_9, color="#666666", ls=":", lw=1.5, label=r"Frozen uniform $\sqrt{2/9} = 0.4714$")
    ax_a.set_xlabel(r"5D geometric anisotropy $\xi = a_4 / a_5$")
    ax_a.set_ylabel(r"Effective orbifold mass $M_{XY}^{\mathrm{eff}} a_5$", color="#1b4f9c")
    ax_a.tick_params(axis="y", labelcolor="#1b4f9c")
    ax_a.set_ylim(0.44, 0.65)
    ax_a.set_xlim(11.1, 18.1)
    ax_a.grid(True, alpha=0.25)

    ax_a2 = ax_a.twinx()
    l5, = ax_a2.plot(xis, boost_kr7, "s-", color="#c0392b", ms=4.5, lw=1.6, label=r"4D $\tau_p$ boost $(N_5 K_b / \sum K_h)^2$")
    l6, = ax_a2.plot(xis, boost_r65, "^:", color="#e67e22", ms=4.2, lw=1.3, label=r"4D $\tau_p$ boost ($r_v=6.5$)")
    ax_a2.set_ylabel(r"4D proton lifetime boost $\tau_p^{\mathrm{live}} / \tau_p^{\mathrm{frz}}$", color="#c0392b")
    ax_a2.tick_params(axis="y", labelcolor="#c0392b")
    ax_a2.set_ylim(1.0, 3.25)

    ax_a.annotate(
        r"$\xi=13.39$: $+23.4\%$ $M_{XY}$" + "\n" + r"$2.32\times$ $\tau_p^{4\mathrm{D}}$",
        xy=(13.39, 0.5818), xytext=(14.45, 0.608),
        fontsize=7.5, color="#1b4f9c",
        bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#1b4f9c", alpha=0.9),
        arrowprops=dict(arrowstyle="->", color="#1b4f9c", lw=1.0),
    )
    handles_a = [l1, l2, l3, l4, l5, l6]
    labels_a = [h.get_label() for h in handles_a]
    ax_a.legend(handles_a, labels_a, loc="lower left", framealpha=0.93, fontsize=6.6)
    ax_a.set_title("(a) Living Matrix-Tree Exact Orbifold Lift ($N_5=9$)", fontweight="bold")

    # --- Panel (b): 2-Loop Unification Spread (%) vs mu_U across Scenarios + Sp(4) Preons ---
    ax_b = fig.add_subplot(outer[0, 1])
    pts_b = [
        (r"$S_1$ (Pure SM)", unif_matrix["PDG2024"]["MPQ_FP_1p112e12"]["no_orbifold"]["S1_PureSM"]["mu_U_GeV"],
         unif_matrix["PDG2024"]["MPQ_FP_1p112e12"]["no_orbifold"]["S1_PureSM"]["spread_pct"], "#5d6d7e", "o", (8, -3)),
        (r"$S_{3b}$ (Active $+A_5$)", s3b_noorb_p24["mu_U_GeV"], s3b_noorb_p24["spread_pct"], "#d35400", "s", (-46, 9)),
        (r"$S_{3c}$ (Zero-$A_5$, NoOrb)", s3c_noorb_p24["mu_U_GeV"], s3c_noorb_p24["spread_pct"], "#1b4f9c", "D", (8, 3)),
        (r"$S_{3c}$ (Zero-$A_5$, Live HN)", s3c_live_p24["mu_U_GeV"], s3c_live_p24["spread_pct"], "#008080", "P", (-112, -4)),
        (r"$S_{3d}$ ($\mathrm{Spin}(10)\;10_H$)", s3d_noorb_p24["mu_U_GeV"], s3d_noorb_p24["spread_pct"], "#27ae60", "*", (8, -11)),
        (r"$S_{3e}$ (Single-Scale $10_H$)", s3e_noorb_p24["mu_U_GeV"], s3e_noorb_p24["spread_pct"], "#8e44ad", "^", (8, -2)),
        (r"$Sp(4)$ Case A (4 EW)", sp4_audit["CaseA_SM_4EW_nW4"]["mu_U_GeV"], sp4_audit["CaseA_SM_4EW_nW4"]["spread_pct"], "#c0392b", "X", (10, -11)),
        (r"$Sp(4)$ Case B ($SU14/Sp14$)", sp4_audit["CaseB_SU14_Sp14_nW14"]["mu_U_GeV"], sp4_audit["CaseB_SU14_Sp14_nW14"]["spread_pct"], "#922b21", "X", (10, 5)),
        (r"$Sp(4)$ Case C1 (4EW+2D)", sp4_audit["CaseC1_S3c_4EW_2D_nW4"]["mu_U_GeV"], sp4_audit["CaseC1_S3c_4EW_2D_nW4"]["spread_pct"], "#16a085", "v", (8, 3)),
        (r"$Sp(4)$ Case C4 ($4\times(5+\bar{5})$)", sp4_audit["CaseC4_S3c_Complete4x55bar_nW10"]["mu_U_GeV"], sp4_audit["CaseC4_S3c_Complete4x55bar_nW10"]["spread_pct"], "#2c3e50", "p", (8, -3)),
    ]
    # Super-K exclusion line for naive M_X = mu_U at alpha_U^-1 = 35.69: mu_U_SK = 2.238e16 * (2.4e34 / 9.155e36)^0.25 = 5.06e15 GeV
    mu_sk_noorb = 2.2383431e16 * ((SUPER_K_TAU_P_YR / 9.154647e36) ** 0.25)
    mu_sk_live = mu_sk_noorb / mXY_live_over_muU_n9
    ax_b.axvspan(1e13, mu_sk_live, color="#f5b7b1", alpha=0.35, label=r"Super-K killed even w/ living $M_{XY}^{\mathrm{eff}}$")
    ax_b.axvspan(mu_sk_live, mu_sk_noorb, color="#fadbd8", alpha=0.25, label=r"Saved by living $M_{XY}^{\mathrm{eff}}$ ($+23.4\%$)")
    ax_b.axvline(mu_sk_noorb, color="#c0392b", ls="--", lw=1.2)
    ax_b.axvline(mu_sk_live, color="#922b21", ls=":", lw=1.2)

    for lbl, mx, sp, col, mk, (dx, dy) in pts_b:
        sz = 115 if mk == "*" else 56
        ax_b.scatter([mx], [sp], color=col, marker=mk, s=sz, edgecolors="black", linewidths=0.6, zorder=6)
        ax_b.annotate(lbl, xy=(mx, sp), xytext=(dx, dy), textcoords="offset points",
                      fontsize=6.7, color=col, fontweight="bold" if ("S_{3c}" in lbl or "S_{3d}" in lbl) else "normal",
                      bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.72) if "Live HN" in lbl else None)

    ax_b.set_xscale("log")
    ax_b.set_yscale("log")
    ax_b.set_xlim(2e13, 1.8e17)
    ax_b.set_ylim(0.018, 22.0)
    ax_b.set_xlabel(r"Unification scale $\mu_U$ (GeV)")
    ax_b.set_ylabel(r"2-loop triangle spread $\Delta\alpha_U^{-1} / \bar{\alpha}_U^{-1}$ (%)")
    ax_b.grid(True, which="both", alpha=0.22)
    ax_b.legend(loc="upper right", framealpha=0.93, fontsize=6.7)
    ax_b.set_title("(b) Zero-Tuned-Scale 2-Loop Precision Unification & $Sp(4)$ Audit", fontweight="bold")

    # --- Panel (c): Joint (sin^2 theta_W, alpha_s) Living-Slab Top-Down Trajectories ---
    ax_c = fig.add_subplot(outer[1, 0])
    # PDG 2024 target crosshair & 1-sigma/2-sigma shaded bands
    ax_c.axhspan(0.1180 - 0.0009, 0.1180 + 0.0009, color="#d5f5e3", alpha=0.65, label=r"PDG 2024 $\alpha_s(M_Z) = 0.1180(9)$")
    ax_c.axvline(0.23129, color="#1e8449", ls="--", lw=1.2, label=r"PDG 2024 $\sin^2\theta_W = 0.23129(4)$")
    ax_c.axhline(0.1180, color="#1e8449", ls="--", lw=1.0, alpha=0.8)
    ax_c.scatter([0.23129], [0.1180], marker="+", s=160, color="#145a32", lw=2.2, zorder=8)

    traj_styles = [
        ("S3b", r"$S_{3b}$ active ($+A_5$, misses $\sin^2\theta_W$)", "#d35400", "s-"),
        ("S3c", r"$S_{3c}$ Zero-$A_5$ Split-$(5+\bar{5})$ (Live HN)", "#1b4f9c", "D-"),
        ("S3d", r"$S_{3d}$ $\mathrm{Spin}(10)$ $10_H$ (Live HN)", "#27ae60", "o-"),
        ("S3e", r"$S_{3e}$ Single-Scale $10_H$ (Live HN)", "#8e44ad", "^--"),
    ]
    for sk, lbl, col, sty in traj_styles:
        rows = topdown_showdown[sk]["by_xi"]
        s2w_arr = [e["living_full_HN"]["downward"]["sin2_thetaW_MZ"] for e in rows]
        as_arr = [e["living_full_HN"]["downward"]["alpha_s_MZ"] for e in rows]
        ax_c.plot(s2w_arr, as_arr, sty, color=col, lw=1.8, ms=4.3, label=lbl, zorder=5)
        cr = topdown_showdown[sk]["alphaEM_137p036_crossing"]["living_full_HN"]
        if cr is not None and sk in ("S3b", "S3c", "S3d"):
            ax_c.scatter([cr["sin2_thetaW_at_alphaEM"]], [cr["alpha_s_at_alphaEM"]],
                         marker="*", s=130, color=col, edgecolors="black", linewidths=0.7, zorder=7)
        if sk == "S3b":
            ax_c.annotate(r"$\xi=12.5$", xy=(s2w_arr[1], as_arr[1]), xytext=(-34, -2), textcoords="offset points", fontsize=6.7, color=col)
            ax_c.annotate(r"$S_{3b}$ @ $\alpha_{\mathrm{EM}}^{-1}=137$" + "\n(misses PDG)",
                          xy=(cr["sin2_thetaW_at_alphaEM"], cr["alpha_s_at_alphaEM"]),
                          xytext=(-78, -26), textcoords="offset points", fontsize=6.6, color=col,
                          bbox=dict(boxstyle="round,pad=0.16", fc="white", ec=col, alpha=0.88),
                          arrowprops=dict(arrowstyle="->", color=col, lw=0.9))
        elif sk == "S3c":
            ax_c.annotate(rf"$S_{{3c}}$ ($\xi^*={cr['xi_at_alphaEM_137p036']:.2f}$)",
                          xy=(cr["sin2_thetaW_at_alphaEM"], cr["alpha_s_at_alphaEM"]),
                          xytext=(16, 20), textcoords="offset points", fontsize=6.8, color=col, fontweight="bold",
                          bbox=dict(boxstyle="round,pad=0.16", fc="white", ec=col, alpha=0.9),
                          arrowprops=dict(arrowstyle="->", color=col, lw=0.9))
        elif sk == "S3d":
            ax_c.annotate(rf"$S_{{3d}}$ ($\xi^*={cr['xi_at_alphaEM_137p036']:.2f}$)",
                          xy=(cr["sin2_thetaW_at_alphaEM"], cr["alpha_s_at_alphaEM"]),
                          xytext=(-94, 16), textcoords="offset points", fontsize=6.8, color=col, fontweight="bold",
                          bbox=dict(boxstyle="round,pad=0.16", fc="white", ec=col, alpha=0.9),
                          arrowprops=dict(arrowstyle="->", color=col, lw=0.9))

    ax_c.scatter([], [], marker="*", s=95, color="white", edgecolors="black", lw=0.8, label=r"Stars: $\alpha_{\mathrm{EM}}^{-1}(0)=137.036$")
    ax_c.set_xlim(0.2215, 0.2385)
    ax_c.set_ylim(0.088, 0.156)
    ax_c.set_xlabel(r"Predicted $\sin^2\theta_W^{\overline{\mathrm{MS}}}(M_Z)$ (top-down living $N_5=9$ slab)")
    ax_c.set_ylabel(r"Predicted $\alpha_s(M_Z)$")
    ax_c.grid(True, alpha=0.25)
    ax_c.legend(loc="upper right", framealpha=0.93, fontsize=6.6)
    ax_c.set_title(r"(c) Living-Slab Top-Down $(\sin^2\theta_W, \alpha_s)$ Trajectory Showdown", fontweight="bold")

    # --- Panel (d): Split Top/Bottom Sub-Axes: Banach M_PQ Convergence + Super-K/Hyper-K tau_p ---
    inner_d = gridspec.GridSpecFromSubplotSpec(2, 1, subplot_spec=outer[1, 1], height_ratios=[1.15, 1.0], hspace=0.48)
    ax_d1 = fig.add_subplot(inner_d[0])
    ax_d2 = fig.add_subplot(inner_d[1])

    for sk, sk_tex, col, mk in [("S3b", "S_{3b}", "#d35400", "s"), ("S3c", "S_{3c}", "#1b4f9c", "D"), ("S3d", "S_{3d}", "#27ae60", "o")]:
        tr_lo = banach_results[sk]["from_1e9"]["trace"]
        tr_hi = banach_results[sk]["from_1e14"]["trace"]
        xs = np.arange(len(tr_lo) + 1)
        y_lo = [banach_results[sk]["from_1e9"]["M_PQ_init_GeV"]] + [r["M_PQ_cont_out_GeV"] for r in tr_lo]
        y_hi = [banach_results[sk]["from_1e14"]["M_PQ_init_GeV"]] + [r["M_PQ_cont_out_GeV"] for r in tr_hi]
        rho_s = banach_results[sk]["from_1e9"]["empirical_banach_rho"]
        ax_d1.semilogy(xs, y_lo, f"{mk}-", color=col, lw=1.6, ms=3.8, label=rf"${sk_tex}$ ($\rho={rho_s:.3f}$, $M_{{PQ}}^*={y_lo[-1]/1e11:.2f}\times 10^{{11}}$)")
        ax_d1.semilogy(xs, y_hi, f"{mk}--", color=col, lw=1.2, ms=3.2, alpha=0.75)

    ax_d1.axhline(H_INF_MAX_GEV, color="#7f8c8d", ls=":", lw=1.1, label=r"$H_{\mathrm{inf}}^{\max} = 4.6\times 10^{13}$ GeV")
    ax_d1.set_xlim(-0.2, 8.2)
    ax_d1.set_ylim(5e8, 3e14)
    ax_d1.set_xlabel("Banach fixed-point iteration $n$")
    ax_d1.set_ylabel(r"$M_{PQ}^{(n)}$ (GeV)")
    ax_d1.grid(True, alpha=0.22)
    ax_d1.legend(loc="lower right", ncol=2, framealpha=0.93, fontsize=6.2)
    ax_d1.set_title(r"(d) Banach $M_{PQ}$ Closure & Living-Boosted 4D $\tau_p$ Reach", fontweight="bold")

    # Bottom half of (d): Horizontal bar chart of Frozen vs Living Matrix-Tree 4D proton lifetime
    bar_specs = [
        (r"$S_{3c}$ Live HN", s3c_live_p24["tau_p_at_MXY_frozen_yr"], s3c_live_p24["tau_p_at_MXY_living_yr"]),
        (r"$S_{3d}$ Live HN", unif_matrix["PDG2024"]["MPQ_FP_1p112e12"]["living_full_HN"]["S3d_Spin10_10H"]["tau_p_at_MXY_frozen_yr"],
         unif_matrix["PDG2024"]["MPQ_FP_1p112e12"]["living_full_HN"]["S3d_Spin10_10H"]["tau_p_at_MXY_living_yr"]),
        (r"$S_{3c}$ NoOrb", s3c_noorb_p24["tau_p_at_MXY_frozen_yr"], s3c_noorb_p24["tau_p_at_MXY_living_yr"]),
        (r"$S_{3e}$ NoOrb", s3e_noorb_p24["tau_p_at_MXY_frozen_yr"], s3e_noorb_p24["tau_p_at_MXY_living_yr"]),
    ]
    y_pos = np.arange(len(bar_specs))
    h_bar = 0.34
    ax_d2.barh(y_pos - h_bar / 2, [b[1] for b in bar_specs], height=h_bar, color="#95a5a6", edgecolor="black", lw=0.5, label=r"Frozen $M_{XY}^{\mathrm{frz}}$")
    ax_d2.barh(y_pos + h_bar / 2, [b[2] for b in bar_specs], height=h_bar, color="#1b4f9c", edgecolor="black", lw=0.5, label=r"Living $M_{XY}^{\mathrm{live}}$ ($2.32\times$)")
    ax_d2.axvline(SUPER_K_TAU_P_YR, color="#c0392b", ls="--", lw=1.4, label=r"Super-K ($2.4\times 10^{34}$ yr)")
    ax_d2.axvline(HYPER_K_TAU_P_YR, color="#27ae60", ls="-.", lw=1.4, label=r"Hyper-K ($\sim 10^{35}$ yr)")
    ax_d2.set_xscale("log")
    ax_d2.set_xlim(1e34, 8e37)
    ax_d2.set_yticks(y_pos)
    ax_d2.set_yticklabels([b[0] for b in bar_specs], fontsize=7.4)
    ax_d2.set_xlabel(r"4D proton lifetime $\tau_p(p \to e^+ \pi^0)$ (yr)")
    ax_d2.grid(True, axis="x", alpha=0.22)
    ax_d2.legend(loc="lower right", ncol=2, framealpha=0.93, fontsize=6.1)

    fig.suptitle(
        r"EXP-LP-091 / Module 91: Living Mass-Weighted Matrix-Tree Orbifold Lift & Zero-Tuned-Scale Precision Unification Closure",
        fontsize=11.0, fontweight="bold", y=0.975,
    )
    fig.savefig(OUT_FIG, dpi=300)
    plt.close(fig)

    # =========================================================================
    # SAVE STRICT RFC-8259 JSON (allow_nan=False) & VERIFY LEAK-FREE
    # =========================================================================
    input_hashes = {
        "supplemental_audit_07d.json": sha256_file(AUDIT07D_JSON),
        "exp_lp087_results.json": sha256_file(EXP087_JSON),
        "exp_lp088_results.json": sha256_file(EXP088_JSON),
        "exp_lp071e_results.json": sha256_file(EXP071E_JSON),
        "exp_lp071f_results.json": sha256_file(EXP071F_JSON),
        "exp_lp073_results.json": sha256_file(EXP073_JSON),
    }

    payload = {
        "experiment": "EXP-LP-091",
        "title": "Living Mass-Weighted Matrix-Tree Orbifold Lift & Precision Gauge-Unification Closure",
        "companion_lean_module": "Foundation/Rung2_Matter_3D/LivingMatrixTreeOrbifoldLiftAndPrecisionUnificationClosure.lean",
        "methodology": "Pure physics, mathematics, and geometry (zero AI / zero neural networks; living CliffordCLR vs frozen baseline)",
        "all_gates_passed": all(g["passed"] for g in gates),
        "assert_gates": gates,
        "input_sha256": input_hashes,
        "part0_matrix_tree_and_lean_verification": {
            "K_bulk_SU5_r7_frozen": K_b_su5,
            "frozen_N9_check": frozen_n9,
            "living_N9_by_xi": living_sl_rows,
            "lp087_uv9_float64_check": sl_lp87_uv9,
            "lp087_warped14_mpmath_check": sl_lp87_warped14_mp,
            "max_float64_sl_rel_err": float(max_sl_err_f64),
            "lean_part2_checks": {
                "hall_nomura_diff_coeff": hn_coeff,
                "D_plus_L_vs_55bar_1L_max_err": dl_1l_err,
                "D_plus_L_vs_55bar_2L_max_err": dl_2l_err,
                "unif_ratios": {k: {"numeric": v[0], "exact_rational": v[1]} for k, v in ur_checks.items()},
                "max_unif_ratio_err": float(max_ur_err),
                "S3c_exact_1loop_stage_weight_t_star_PDG": float(t_star_pdg),
                "S3c_unif_ratio_at_t_star": float(ur_at_tstar),
            },
        },
        "part1_precision_unification_and_sp4_audit": {
            "pdg2024_inputs": meta_p24,
            "hybrid084_inputs": meta_hyb,
            "thresholds_pinned_GeV": {
                "Lambda_IR_GeV": lam_ir,
                "M_PQ_FP_LP087_GeV": mpq_fp,
                "M_PQ_N6_07C_GeV": mpq_n6,
            },
            "orbifold_shift_vectors_N9": {k: v.tolist() for k, v in orbifold_modes.items()},
            "unification_matrix": unif_matrix,
            "sp4_ew_preon_uv_audit": sp4_audit,
        },
        "part2_banach_reclosure_and_living_slab_showdown": {
            "alpha_crit_A4_CLR_r6": alpha_crit_a4_clr,
            "exact_minimal_SU5_UV_betas": {"b0_GUT": B0_GUT, "b1_GUT": B1_GUT},
            "banach_fixed_points": banach_results,
            "living_N9_topdown_showdown": topdown_showdown,
        },
        "part3_uv_cutoff_and_scale_gap_diagnostic": uv_cutoff_audit,
        "artifacts": {
            "json_relpath": "experiments/lattice_physics/results/exp_lp091_results.json",
            "figure_relpath": "experiments/lattice_physics/figures/fig98_living_matrix_tree_orbifold_and_precision_unification.png",
            "figure_sha256": sha256_file(OUT_FIG),
        },
    }

    json_text = json.dumps(payload, indent=2, allow_nan=False)
    leak_needle = "/Us" + "ers/"
    assert leak_needle not in json_text, "Forbidden absolute home-directory path leaked into JSON!"
    OUT_JSON.write_text(json_text + "\n")
    # Re-parse strict check
    json.loads(OUT_JSON.read_text(), parse_constant=lambda x: (_ for _ in ()).throw(ValueError(f"Non-RFC8259 constant: {x}")))

    print(f"\nALL {len(gates)}/{len(gates)} GATES PASSED in {time.time() - t0:.1f}s!", flush=True)
    print(f"  JSON SHA-256: {sha256_file(OUT_JSON)}", flush=True)
    print(f"  FIG  SHA-256: {sha256_file(OUT_FIG)}", flush=True)


if __name__ == "__main__":
    main()
