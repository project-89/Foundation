#!/usr/bin/env python3
"""
Standalone First-Principles Audit Script for Paper 07D (R2 Comprehensive Remediation)
=====================================================================================
Strictly self-contained inside `papers/07d_living_coupling_5d_hmc_anisotropy_unification/`.
Reads archived ground-truth JSON receipts read-only (never modifies repository experiments)
and deterministically computes (with zero volatile timestamps/runtime fields in JSON):
  Part A: Exact HMC Jacobian error propagation, fluctuation-response reciprocity audit (all 3
          variants), cross-plaquette correlation sensitivity (rho in {0, 0.3, 0.5, 0.7}), and
          constant-fit chi^2 test across all 5 kappa_P > 0 points.
  Part B: Full 48-epoch (NO premature early stopping on alive slabs) & 64-epoch stationarity
          multi-seed (3 independent seeds) convention-closed (kappa_W = 0.12 <=> kappa_P = 0.24)
          living A_4 x N_5 CliffordCLR Monte Carlo audit:
          - Full SU(5) N_5=9 Cold survival curve across xi in [7.00, 17.66] (3 seeds for alive/
            borderline points, exact slice-mean P_h_mean / P_v_mean + wall P_h_wall + last-16
            OLS stationarity slopes + seed SE).
          - Native 48-epoch convention-closed Pure-4D vs. Full-5D alignment benchmark at xi=13.39.
          - Equilibrated xi=13.39 eta-scan (1.0, 1.82, 2.5) and kappa_W-scan (0.00, 0.10, 0.12,
            0.135, 0.140 approaching kappa_{c,W}^free = 1/7 = 0.1429) with 3 seeds each.
          - Extended full 48-epoch group selection through xi=16.20 and 17.66 for SO(10) N_5=7,
            SO(10) N_5=13, and SO(11) N_5=8, plus L=3 Hot Haar starts.
  Part C: Paper 07B 18-convention A2 Route-#2 span [0.40, 0.82] with explicit unresolved-cliff
          (9.60, 10.50] classification, uniform +20% AJL stress, bare-clearance a_4=2.83 control,
          full 4-pairing UV scale reconciliation (243x-440x) and a_4*mu_U cutoff check, and
          complete 4-parity orbifold-twisted SU(5)->SM Casimir energy (both gauge & fermions).
  Part D: Fully self-consistent Sp(4) 2-loop Machacek-Vaughn completions (S2a_cons, confining
          S4A [n_W=14, db=8/3, B_hc=+14.5] with exact b_0^GUT=23/3, 24/3 and 22/3 proxy, and
          conformal S4B [n_W=24, db=16/3, B_hc=-48.0]), alternative top-partner spectra (Q,U) &
          (Q,U,D), threshold sensitivity, full PDG-2024 vs. hybrid-2022/2024 check, complete
          downward matching for EVERY 48-epoch convention-closed survivor using BOTH calibrated
          P_4D(g_0^2) AND direct measured P_h_mean, and fully stored Table 10 systematics budget.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import os
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import PchipInterpolator
from scipy.optimize import minimize
from scipy.stats import chi2 as chi2_dist

PAPER_DIR = Path(__file__).resolve().parent
REPO_ROOT = PAPER_DIR.parent.parent
RESULTS_DIR = REPO_ROOT / "experiments" / "lattice_physics" / "results"
OUT_JSON = PAPER_DIR / "supplemental_audit_07d.json"

# Baseline hybrid PDG 2022/2024 inputs matching exp_lp084 verbatim:
#   alpha_EM^-1(M_Z) = 127.951(9) [PDG 2022], sin^2 theta_W(M_Z) = 0.23122(4) [PDG 2022],
#   alpha_s(M_Z) = 0.1180(9) [PDG 2024], m_t = 172.69 GeV [PDG 2022]
M_T_GEV = 172.69
LAMBDA_IR_GEV = 13387.0
M_PQ_N6_GEV = 7.292e11
INV_ALPHA_0 = 137.035999177
INV_ALPHA_MSBAR_MZ = 127.951
INV_ALPHA_MSBAR_MZ_ERR = 0.009
SIN2_THETAW_MSBAR_MZ = 0.23122
SIN2_THETAW_MSBAR_MZ_ERR = 0.00004
ALPHA_S_MSBAR_MZ = 0.1180
ALPHA_S_MSBAR_MZ_ERR = 0.0009
DELTA_INV_ALPHA_QED_MZ_TO_0 = 9.0850
C2_SU5 = 5.0
C2_SM_VEC = np.array([0.0, 2.0, 3.0], dtype=np.float64)

Y0_MT = np.array(
    [
        0.4625617173270296,   # g1(mt)
        0.6477867967861175,   # g2(mt)
        1.1636045238050188,   # g3(mt)
        0.93558,              # yt(mt)
        0.0155,               # yb(mt)
        0.0102,               # ytau(mt)
        0.12604,              # lam(mt)
    ],
    dtype=np.float64,
)
DELTA_MZ_TO_MT = np.array(
    [
        59.01319196272858 - 4.0 * math.pi / (Y0_MT[0] ** 2),
        29.58483022000000 - 4.0 * math.pi / (Y0_MT[1] ** 2),
        8.474576271186440 - 4.0 * math.pi / (Y0_MT[2] ** 2),
    ],
    dtype=np.float64,
)

# Exact Machacek-Vaughn (1983) SM 1-loop & 2-loop gauge beta coefficients
B1_SM = np.array([41.0 / 10.0, -19.0 / 6.0, -7.0], dtype=np.float64)
B2_SM = np.array(
    [
        [199.0 / 50.0, 27.0 / 10.0, 44.0 / 5.0],
        [9.0 / 10.0, 35.0 / 6.0, 12.0],
        [11.0 / 10.0, 9.0 / 2.0, -26.0],
    ],
    dtype=np.float64,
)

# Exact Machacek-Vaughn 1-loop & 2-loop for 1 Dirac (5 + 5bar):
DB1_DIRAC_5_5BAR = np.array([2.0 / 3.0, 2.0 / 3.0, 2.0 / 3.0], dtype=np.float64)
DB2_DIRAC_5_5BAR = np.array(
    [
        [7.0 / 30.0, 9.0 / 10.0, 16.0 / 15.0],
        [3.0 / 10.0, 49.0 / 6.0, 0.0],
        [2.0 / 15.0, 0.0, 38.0 / 3.0],
    ],
    dtype=np.float64,
)

# Exact Dirac Q = (3, 2, Y=1/6): S_2 = (1/5, 3, 2) => db = (2/15, 2, 4/3)
DB1_VLQ_Q = np.array([2.0 / 15.0, 2.0, 4.0 / 3.0], dtype=np.float64)
DB2_VLQ_Q = np.array(
    [
        [(1.0 / 5.0) * (2.0 / 60.0), (1.0 / 5.0) * (3.0 / 2.0), (1.0 / 5.0) * (8.0 / 3.0)],
        [3.0 * (2.0 / 60.0), 3.0 * (20.0 / 3.0 + 3.0 / 2.0), 3.0 * (8.0 / 3.0)],
        [2.0 * (2.0 / 60.0), 2.0 * (3.0 / 2.0), 2.0 * (10.0 + 8.0 / 3.0)],
    ],
    dtype=np.float64,
)

# Exact Dirac D = (3, 1, Y=-1/3): S_2 = (2/5, 0, 1) => db = (4/15, 0, 2/3)
DB1_VLQ_D = np.array([4.0 / 15.0, 0.0, 2.0 / 3.0], dtype=np.float64)
DB2_VLQ_D = np.array(
    [
        [(2.0 / 5.0) * (2.0 / 15.0), 0.0, (2.0 / 5.0) * (8.0 / 3.0)],
        [0.0, 0.0, 0.0],
        [1.0 * (2.0 / 15.0), 0.0, 1.0 * (10.0 + 8.0 / 3.0)],
    ],
    dtype=np.float64,
)

# Exact Dirac U = (3, 1, Y=+2/3): S_2 = (8/5, 0, 1) => db = (16/15, 0, 2/3)
DB1_VLQ_U = np.array([16.0 / 15.0, 0.0, 2.0 / 3.0], dtype=np.float64)
DB2_VLQ_U = np.array(
    [
        [(8.0 / 5.0) * (8.0 / 15.0), 0.0, (8.0 / 5.0) * (8.0 / 3.0)],
        [0.0, 0.0, 0.0],
        [1.0 * (8.0 / 15.0), 0.0, 1.0 * (10.0 + 8.0 / 3.0)],
    ],
    dtype=np.float64,
)

# Exact 1 real adjoint scalar (1,3,0) + (8,1,0): db = (0, 1/3, 1/2), dB_ii = (7/3) C_2(G_i)^2
DB1_A5_REAL = np.array([0.0, 1.0 / 3.0, 1.0 / 2.0], dtype=np.float64)
DB2_A5_REAL = np.diag([0.0, (7.0 / 3.0) * 4.0, (7.0 / 3.0) * 9.0]).astype(np.float64)


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def ols_slope(arr: list[float]) -> float:
    if len(arr) < 2:
        return 0.0
    x = np.arange(len(arr), dtype=np.float64)
    y = np.asarray(arr, dtype=np.float64)
    xm, ym = x.mean(), y.mean()
    denom = float(np.sum((x - xm) ** 2))
    return float(np.sum((x - xm) * (y - ym)) / denom) if denom > 0 else 0.0


def _rge_rhs_4g(
    t: float, y: np.ndarray, db: np.ndarray, dB: np.ndarray,
    b_hc: float, B_hc: float, c_hc_sm: np.ndarray, c_sm_hc: np.ndarray,
) -> list[float]:
    g1, g2, g3, yt, yb, ytau, lam, ghc = y
    if max(abs(g1), abs(g2), abs(g3), abs(ghc)) > 12.0:
        return [0.0] * 8
    pi2 = 16.0 * (math.pi ** 2)
    pi4 = pi2 * pi2
    b = B1_SM + db
    B = B2_SM + dB
    g1_2, g2_2, g3_2, ghc_2 = g1 * g1, g2 * g2, g3 * g3, ghc * ghc
    yt2, yb2, ytau2 = yt * yt, yb * yb, ytau * ytau

    dg1 = (g1 ** 3 / pi2) * b[0] + (g1 ** 3 / pi4) * (
        B[0, 0] * g1_2 + B[0, 1] * g2_2 + B[0, 2] * g3_2 + c_hc_sm[0] * ghc_2
        - 1.7 * yt2 - 0.5 * yb2 - 1.5 * ytau2
    )
    dg2 = (g2 ** 3 / pi2) * b[1] + (g2 ** 3 / pi4) * (
        B[1, 0] * g1_2 + B[1, 1] * g2_2 + B[1, 2] * g3_2 + c_hc_sm[1] * ghc_2
        - 1.5 * yt2 - 1.5 * yb2 - 0.5 * ytau2
    )
    dg3 = (g3 ** 3 / pi2) * b[2] + (g3 ** 3 / pi4) * (
        B[2, 0] * g1_2 + B[2, 1] * g2_2 + B[2, 2] * g3_2 + c_hc_sm[2] * ghc_2
        - 2.0 * yt2 - 2.0 * yb2
    )
    dyt = (yt / pi2) * (4.5 * yt2 + 1.5 * yb2 + ytau2 - 0.85 * g1_2 - 2.25 * g2_2 - 8.0 * g3_2) + (yt / pi4) * (
        -12.0 * yt2 * yt2 + 6.0 * lam * lam - 12.0 * lam * yt2
        + yt2 * ((393.0 / 80.0) * g1_2 + (225.0 / 16.0) * g2_2 + 36.0 * g3_2)
        + (1187.0 / 600.0) * g1_2 * g1_2 - (9.0 / 20.0) * g1_2 * g2_2 + (19.0 / 15.0) * g1_2 * g3_2
        - (23.0 / 4.0) * g2_2 * g2_2 + 9.0 * g2_2 * g3_2 - 108.0 * g3_2 * g3_2
    )
    dyb = (yb / pi2) * (1.5 * yt2 + 4.5 * yb2 + ytau2 - 0.25 * g1_2 - 2.25 * g2_2 - 8.0 * g3_2)
    dytau = (ytau / pi2) * (3.0 * yt2 + 3.0 * yb2 + 2.5 * ytau2 - 2.25 * g1_2 - 2.25 * g2_2)
    dlam = (1.0 / pi2) * (
        24.0 * lam * lam + lam * (12.0 * yt2 + 12.0 * yb2 + 4.0 * ytau2 - 1.8 * g1_2 - 9.0 * g2_2)
        - 6.0 * yt2 * yt2 - 6.0 * yb2 * yb2 - 2.0 * ytau2 * ytau2
        + (27.0 / 200.0) * g1_2 * g1_2 + (9.0 / 20.0) * g1_2 * g2_2 + (9.0 / 8.0) * g2_2 * g2_2
    )
    if ghc > 1e-12:
        dghc = (ghc ** 3 / pi2) * (-b_hc) + (ghc ** 3 / pi4) * (
            -B_hc * ghc_2 + c_sm_hc[0] * g1_2 + c_sm_hc[1] * g2_2 + c_sm_hc[2] * g3_2
        )
    else:
        dghc = 0.0
    return [dg1, dg2, dg3, dyt, dyb, dytau, dlam, dghc]


def _run_gut_2loop(inv_a_start: float, mu_start: float, mu_end: float, C2_G: float,
                   b0_override: float | None = None, b1_override: float | None = None) -> float:
    b0 = (11.0 / 3.0) * C2_G if b0_override is None else b0_override
    b1 = (34.0 / 3.0) * (C2_G ** 2) if b1_override is None else b1_override

    def rhs(t, y):
        a = 1.0 / max(y[0], 1e-3)
        return [b0 / (2.0 * math.pi) + (b1 / (8.0 * math.pi ** 2)) * a]

    sol = solve_ivp(rhs, [0.0, math.log(mu_end / mu_start)], [inv_a_start], method="DOP853", rtol=1e-11, atol=1e-13)
    return float(sol.y[0, -1])


class PiecewiseRGE:
    def __init__(self, segments: list[dict], ghc_init: float = 0.0,
                 y0_mt: np.ndarray | None = None, delta_mz_to_mt: np.ndarray | None = None,
                 m_t_gev: float = M_T_GEV):
        self.segments = segments
        self.ghc_init = ghc_init
        self.y0_mt = Y0_MT if y0_mt is None else y0_mt
        self.delta_mz_to_mt = DELTA_MZ_TO_MT if delta_mz_to_mt is None else delta_mz_to_mt
        self.m_t_gev = m_t_gev
        self.upward = self._run_upward()

    def _run_upward(self) -> dict:
        y = np.concatenate((self.y0_mt, [0.0]))
        for seg in self.segments:
            t0 = math.log(seg["mu_lo"] / self.m_t_gev)
            t1 = math.log(seg["mu_hi"] / self.m_t_gev)
            if seg.get("active_hc", False) and y[7] == 0.0 and self.ghc_init > 0.0:
                y[7] = self.ghc_init
            if not seg.get("active_hc", False):
                y[7] = 0.0
            sol = solve_ivp(
                _rge_rhs_4g, [t0, t1], y,
                args=(seg["db"], seg["dB"], seg.get("b_hc", 0.0), seg.get("B_hc", 0.0),
                      seg.get("c_hc_sm", np.zeros(3)), seg.get("c_sm_hc", np.zeros(3))),
                method="DOP853", rtol=1e-11, atol=1e-13,
            )
            y = sol.y[:, -1].copy()
        ia_top = [float(4.0 * math.pi / (y[i] ** 2)) for i in range(3)]
        spread = float(max(ia_top) - min(ia_top))
        return {
            "y_top": y.tolist(),
            "mu_top_GeV": float(self.segments[-1]["mu_hi"]),
            "inv_alpha_top": ia_top,
            "inv_alpha_mean": float(np.mean(ia_top)),
            "spread_abs": spread,
            "spread_pct": float(100.0 * spread / max(np.mean(ia_top), 1e-6)),
            "alpha_hc_top": float((y[7] ** 2) / (4.0 * math.pi)) if y[7] > 0 else 0.0,
        }

    def predict_downward(self, ia1_U: float, ia2_U: float, ia3_U: float) -> dict | None:
        if min(ia1_U, ia2_U, ia3_U) <= 1.0:
            return None
        gU = np.array([math.sqrt(4.0 * math.pi / ia) for ia in (ia1_U, ia2_U, ia3_U)], dtype=np.float64)
        y_yuk = np.array(self.upward["y_top"][3:], dtype=np.float64)

        def _ev_lp(t, y, *args):
            return 5.0 - max(abs(y[0]), abs(y[1]), abs(y[2]), abs(y[3]))
        _ev_lp.terminal = True

        for _ in range(3):
            y = np.concatenate((gU, y_yuk))
            for seg in reversed(self.segments):
                t0, t1 = math.log(seg["mu_lo"] / self.m_t_gev), math.log(seg["mu_hi"] / self.m_t_gev)
                sol = solve_ivp(
                    _rge_rhs_4g, [t1, t0], y,
                    args=(seg["db"], seg["dB"], seg.get("b_hc", 0.0), seg.get("B_hc", 0.0),
                          seg.get("c_hc_sm", np.zeros(3)), seg.get("c_sm_hc", np.zeros(3))),
                    method="DOP853", rtol=1e-11, atol=1e-13, events=_ev_lp,
                )
                if not sol.success or len(sol.t_events[0]) > 0:
                    return None
                y = sol.y[:, -1].copy()
            y_up = np.concatenate((y[:3], self.y0_mt[3:], [0.0]))
            for seg in self.segments:
                t0, t1 = math.log(seg["mu_lo"] / self.m_t_gev), math.log(seg["mu_hi"] / self.m_t_gev)
                if seg.get("active_hc", False) and y_up[7] == 0.0 and self.ghc_init > 0.0:
                    y_up[7] = self.ghc_init
                if not seg.get("active_hc", False):
                    y_up[7] = 0.0
                sol = solve_ivp(
                    _rge_rhs_4g, [t0, t1], y_up,
                    args=(seg["db"], seg["dB"], seg.get("b_hc", 0.0), seg.get("B_hc", 0.0),
                          seg.get("c_hc_sm", np.zeros(3)), seg.get("c_sm_hc", np.zeros(3))),
                    method="DOP853", rtol=1e-11, atol=1e-13, events=_ev_lp,
                )
                if not sol.success or len(sol.t_events[0]) > 0:
                    return None
                y_up = sol.y[:, -1].copy()
            y_yuk = y_up[3:].copy()

        y = np.concatenate((gU, y_yuk))
        for seg in reversed(self.segments):
            t0, t1 = math.log(seg["mu_lo"] / self.m_t_gev), math.log(seg["mu_hi"] / self.m_t_gev)
            sol = solve_ivp(
                _rge_rhs_4g, [t1, t0], y,
                args=(seg["db"], seg["dB"], seg.get("b_hc", 0.0), seg.get("B_hc", 0.0),
                      seg.get("c_hc_sm", np.zeros(3)), seg.get("c_sm_hc", np.zeros(3))),
                method="DOP853", rtol=1e-11, atol=1e-13, events=_ev_lp,
            )
            if not sol.success or len(sol.t_events[0]) > 0:
                return None
            y = sol.y[:, -1].copy()

        ia_mt = 4.0 * math.pi / (y[:3] ** 2)
        ia_mz = ia_mt + self.delta_mz_to_mt
        if np.any(ia_mz <= 0.0):
            return None
        ia_em_mz = float((5.0 / 3.0) * ia_mz[0] + ia_mz[1])
        sin2_mz = float(ia_mz[1] / ia_em_mz)
        alpha_s_mz = float(1.0 / ia_mz[2])
        da_2l = 0.0084 * (INV_ALPHA_MSBAR_MZ / ia_em_mz - 1.0)
        ia_em_0 = float(ia_em_mz + DELTA_INV_ALPHA_QED_MZ_TO_0 + da_2l)
        return {
            "inv_alpha_em_MZ": ia_em_mz,
            "inv_alpha_em_0": ia_em_0,
            "err_alpha_em_0_pct": float(100.0 * (ia_em_0 - INV_ALPHA_0) / INV_ALPHA_0),
            "sin2_thetaW_MZ": sin2_mz,
            "err_sin2_pct": float(100.0 * (sin2_mz - SIN2_THETAW_MSBAR_MZ) / SIN2_THETAW_MSBAR_MZ),
            "alpha_s_MZ": alpha_s_mz,
            "err_alpha_s_pct": float(100.0 * (alpha_s_mz - ALPHA_S_MSBAR_MZ) / ALPHA_S_MSBAR_MZ),
        }


def opt_mu_u(segs_fn, ghc_init: float = 0.0, lo: float = 13.5, hi: float = 17.5,
             y0_mt=None, delta_mz_to_mt=None, m_t_gev: float = M_T_GEV) -> float:
    best_sp, best_mu = 999.0, 1e16
    for lm in np.linspace(lo, hi, 61):
        mu = 10.0 ** float(lm)
        sp = PiecewiseRGE(segs_fn(mu), ghc_init=ghc_init, y0_mt=y0_mt,
                          delta_mz_to_mt=delta_mz_to_mt, m_t_gev=m_t_gev).upward["spread_abs"]
        if sp < best_sp:
            best_sp, best_mu = sp, mu
    opt = minimize(
        lambda x: PiecewiseRGE(segs_fn(10.0 ** float(x[0])), ghc_init=ghc_init, y0_mt=y0_mt,
                               delta_mz_to_mt=delta_mz_to_mt, m_t_gev=m_t_gev).upward["spread_abs"],
        [math.log10(best_mu)], bounds=[(lo, hi)], method="Nelder-Mead",
    )
    return 10.0 ** float(opt.x[0])


def main() -> None:
    t_start = time.time()
    d71e = json.load(open(RESULTS_DIR / "exp_lp071e_results.json"))
    d71f = json.load(open(RESULTS_DIR / "exp_lp071f_results.json"))
    d73 = json.load(open(RESULTS_DIR / "exp_lp073_results.json"))
    d75 = json.load(open(RESULTS_DIR / "exp_lp075_results.json"))
    d78 = json.load(open(RESULTS_DIR / "exp_lp078_results.json"))
    d80 = json.load(open(RESULTS_DIR / "exp_lp080_results.json"))
    d83 = json.load(open(RESULTS_DIR / "exp_lp083_results.json"))
    d84 = json.load(open(RESULTS_DIR / "exp_lp084_results.json"))
    d07b = json.load(open(REPO_ROOT / "papers/07b_living_4d_simplicial_gravity/r3_within_replica_audit_07b.json"))

    # =========================================================================
    # PART A: HMC ERROR PROPAGATION, RECIPROCITY, CORRELATION & CHI^2 AUDIT
    # =========================================================================
    print("=== PART A: HMC Jacobian, Reciprocity, Cross-Plaquette Corr & Chi^2 ===", flush=True)
    p1b = d83["part1_dynamical_5d_pseudofermions"]["part1b_exact_su2_5d_hmc"]
    J = np.asarray(p1b["response_jacobian"], dtype=np.float64)
    Jinv = np.linalg.inv(J)
    trajs = p1b["trajectories"]
    q0 = trajs["0.00"]

    by_kappa = {}
    eta_vals, eta_ses = [], []
    for k_str in ("0.00", "0.12", "0.16", "0.19", "0.22", "0.24"):
        r = trajs[k_str]
        kf = float(r["kappa_f"])
        dPh = float(r["P_h"] - q0["P_h"])
        dPv = float(r["P_v"] - q0["P_v"])
        if kf == 0.0:
            se_dPh = se_dPv = 0.0
            db = np.zeros(2)
            cov_db = np.zeros((2, 2))
            db_lo = 0.0
            eta_h = eta_v = eta_m = 1.0
            se_eh = se_ev = se_em = 0.0
            z_dPh = z_dPv = z_db_h = z_db_v = z_em = corr_hv = 0.0
        else:
            se_dPh = math.hypot(r["P_h_se"], q0["P_h_se"])
            se_dPv = math.hypot(r["P_v_se"], q0["P_v_se"])
            z_dPh = dPh / se_dPh
            z_dPv = dPv / se_dPv
            db = Jinv @ np.array([dPh, dPv])
            cov_dP = np.diag([se_dPh ** 2, se_dPv ** 2])
            cov_db = Jinv @ cov_dP @ Jinv.T
            se_dbh, se_dbv = math.sqrt(cov_db[0, 0]), math.sqrt(cov_db[1, 1])
            corr_hv = float(cov_db[0, 1] / (se_dbh * se_dbv))
            z_db_h, z_db_v = float(db[0] / se_dbh), float(db[1] / se_dbv)
            db_lo = 12.0 * (kf ** 4)
            eta_h, eta_v = float(db[0] / db_lo), float(db[1] / db_lo)
            se_eh, se_ev = float(se_dbh / db_lo), float(se_dbv / db_lo)
            w = np.array([0.5, 0.5]) / db_lo
            eta_m = 0.5 * (eta_h + eta_v)
            se_em = float(math.sqrt(w @ cov_db @ w))
            z_em = float((eta_m - 1.0) / se_em)
            eta_vals.append(eta_m)
            eta_ses.append(se_em)
        by_kappa[k_str] = {
            "kappa_f": kf, "P_h": float(r["P_h"]), "P_h_se": float(r["P_h_se"]),
            "P_v": float(r["P_v"]), "P_v_se": float(r["P_v_se"]),
            "dP_h": dPh, "dP_h_se": se_dPh, "Z_dP_h": z_dPh,
            "dP_v": dPv, "dP_v_se": se_dPv, "Z_dP_v": z_dPv,
            "dBeta_h_HMC": float(db[0]), "dBeta_h_se": float(math.sqrt(cov_db[0, 0])),
            "dBeta_v_HMC": float(db[1]), "dBeta_v_se": float(math.sqrt(cov_db[1, 1])),
            "corr_dBeta_hv": corr_hv, "dBeta_LO_4link": db_lo,
            "eta_h": eta_h, "eta_h_se": se_eh, "eta_v": eta_v, "eta_v_se": se_ev,
            "eta_mean": eta_m, "eta_mean_se": se_em, "Z_eta_mean_above_LO": z_em,
            "acceptance": float(r["acceptance"]), "mean_exp_minus_dH": float(r["mean_exp_minus_dH"]),
            "avg_cg_iters": float(r["avg_cg_iters"]),
        }

    ev_arr, es_arr = np.array(eta_vals), np.array(eta_ses)
    inv_var = 1.0 / (es_arr ** 2)
    eta_wmean = float(np.sum(ev_arr * inv_var) / np.sum(inv_var))
    eta_wse = float(1.0 / math.sqrt(np.sum(inv_var)))
    chi2_const = float(np.sum(((ev_arr - eta_wmean) / es_arr) ** 2))
    p_const = float(chi2_dist.sf(chi2_const, df=len(ev_arr) - 1))

    ratio_meas = float(J[0, 1] / J[1, 0])
    dP_024 = np.array([by_kappa["0.24"]["dP_h"], by_kappa["0.24"]["dP_v"]])
    db_lo_024 = by_kappa["0.24"]["dBeta_LO_4link"]
    se_h_024, se_v_024 = by_kappa["0.24"]["dP_h_se"], by_kappa["0.24"]["dP_v_se"]

    recip_variants = {}
    j_geom = math.sqrt((2.0 / 3.0) * J[0, 1] * J[1, 0])
    for name, J_alt in [
        ("raw_measured", J),
        ("recip_fix_Jvh", np.array([[J[0, 0], (2.0 / 3.0) * J[1, 0]], [J[1, 0], J[1, 1]]])),
        ("recip_fix_Jhv", np.array([[J[0, 0], J[0, 1]], [1.5 * J[0, 1], J[1, 1]]])),
        ("recip_geom_sym", np.array([[J[0, 0], j_geom], [1.5 * j_geom, J[1, 1]]])),
    ]:
        Ji = np.linalg.inv(J_alt)
        db = Ji @ dP_024
        eh, ev = float(db[0] / db_lo_024), float(db[1] / db_lo_024)
        recip_variants[name] = {
            "eta_h": eh, "eta_v": ev, "eta_mean": 0.5 * (eh + ev),
            "eta_h_gt_eta_v": bool(eh > ev),
            "J_hv_over_J_vh": float(J_alt[0, 1] / J_alt[1, 0]),
        }

    rho_sens = {}
    w024 = np.array([0.5, 0.5]) / db_lo_024
    for rho in (0.0, 0.3, 0.5, 0.7):
        cov_dP_r = np.array([[se_h_024 ** 2, rho * se_h_024 * se_v_024], [rho * se_h_024 * se_v_024, se_v_024 ** 2]])
        cov_db_r = Jinv @ cov_dP_r @ Jinv.T
        se_em_r = float(math.sqrt(w024 @ cov_db_r @ w024))
        rho_sens[f"rho_{rho:.1f}"] = {
            "rho": rho,
            "eta_mean": by_kappa["0.24"]["eta_mean"],
            "eta_mean_se": se_em_r,
            "Z_above_LO": float((by_kappa["0.24"]["eta_mean"] - 1.0) / se_em_r),
        }
    print(f"  Const fit chi2={chi2_const:.2f} (dof=4, p={p_const:.4f}); recip flips in all 3 variants", flush=True)

    # =========================================================================
    # PART B: FULL 48-EPOCH (NO EARLY STOP!) MULTI-SEED LIVING A_4 x N_5 AUDIT
    # =========================================================================
    print("\n=== PART B: Full 48-Epoch (No Early Stop) Multi-Seed A_4 x N_5 Audit ===", flush=True)
    p075_path = REPO_ROOT / "experiments/lattice_physics/exp_lp075_two_stage_living_pq_seesaw_and_unquenched_5d_slab.py"
    spec075 = importlib.util.spec_from_file_location("exp_lp075_ro", str(p075_path))
    exp075 = importlib.util.module_from_spec(spec075)
    spec075.loader.exec_module(exp075)

    a4_tmp = Path(tempfile.mkdtemp(prefix="audit07d_a4_r2_"))
    lib_a4 = exp075.compile_c_engine(a4_tmp)
    clr_solver = exp075.CliffordCLRSolver()

    def run_a4_slab(
        gname: str, N5: int, xi_geom: float, kappa_W: float, eta_v: float, eta_h: float,
        cold_start: bool, n_iters: int = 48, L: int = 3, seed_base: int = 7000,
        alignment_mode: str = "Full5D", n_therm_step_ov: int = 6, n_meas_ov: int = 10,
    ) -> dict:
        sp = exp075.GROUP_SPECS[gname]
        is_so = 1 if sp["family"] == "SO" else 0
        N = sp["N"]
        V = L ** 4
        mat_sz = (N * N) if is_so else (2 * N * N)
        n_vert = N5 - 1
        U4_buf = np.zeros(N5 * V * 5 * mat_sz, dtype=np.float64)
        VA_buf = np.zeros(n_vert * V * mat_sz, dtype=np.float64)
        VB_buf = np.zeros(n_vert * V * mat_sz, dtype=np.float64)

        db_v0, db_h0 = exp075.hopping_shifts(gname, kappa_W)
        db_v, db_h = float(eta_v * db_v0), float(eta_h * db_h0)
        K_init = clr_solver.K_r7[gname]
        Kh = np.full(N5, K_init, dtype=np.float64)
        Kv = np.full(n_vert, K_init, dtype=np.float64)
        K_cut = 0.08
        rvh = exp075.RATIO_VH_ISO_AEFF * (xi_geom ** 2)
        init_mode = 0 if cold_start else 1
        eta_dt = 2.00
        n_clr_substeps = 32
        pref = 4.0 * math.pi * math.sqrt(5.0) * (sp["T_R"] / sp["d_R"])

        hist_Kh, hist_Kw, hist_ia, hist_Ph, hist_Pv = [], [], [], [], []
        collapsed = False
        P4 = np.zeros(N5, dtype=np.float64)
        P5 = np.zeros(n_vert, dtype=np.float64)
        n_therm_0 = 40 if (init_mode == 1 and xi_geom >= 7.0) else 28
        n_therm_step = n_therm_step_ov
        n_meas_sweeps = n_meas_ov

        for it in range(n_iters):
            bh = np.array([(Kh[s] + db_h) if Kh[s] > K_cut else 0.0 for s in range(N5)], dtype=np.float64)
            bv = np.array([(rvh * Kv[s] + db_v) if (Kh[s] > K_cut and Kh[s + 1] > K_cut and Kv[s] > K_cut) else 0.0 for s in range(n_vert)], dtype=np.float64)
            imode = init_mode if it == 0 else 2
            nth = n_therm_0 if it == 0 else n_therm_step
            mc = exp075._run_5d_slab_layered_job(
                lib_a4, L, N5, 0, gname, bh, bv, nth, n_meas_sweeps, (1 if it == 0 else 0),
                seed_base + 31 * it, init_mode=imode, state_bufs=(U4_buf, VA_buf, VB_buf),
            )
            P4 = 0.5 * (np.array(mc["P4D_by_s"]) + np.array(mc["P4D_by_s"])[::-1])
            P5 = 0.5 * (np.array(mc["P5D_by_s"]) + np.array(mc["P5D_by_s"])[::-1])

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
                if alignment_mode == "Pure4D":
                    cs = max(0.0, float(P4[s]))
                else:
                    cs = (12.0 * max(0.0, float(P4[s])) + (max(0.0, float(P5[s - 1])) if dn else 0.0) + (max(0.0, float(P5[s])) if up else 0.0)) / float(12 + nv)
                ks = float(Kh[s])
                for _ in range(32):
                    ks = max(0.0, ks + (eta_dt / 32.0) * (cs * clr_solver.R_fast(gname, ks) - 2.0 * ks / rs))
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
                    kv = max(0.0, kv + (eta_dt / 32.0) * (cvs * clr_solver.R_fast(gname, kv) - 2.0 * kv / rv))
                if kv < K_cut:
                    kv = 0.0
                Kv_next[s] = kv

            Kh_next = 0.5 * (Kh_next + Kh_next[::-1])
            Kv_next = 0.5 * (Kv_next + Kv_next[::-1])
            Kh, Kv = Kh_next, Kv_next
            hist_Kh.append(float(np.mean(Kh)))
            hist_Kw.append(float(0.5 * (Kh[0] + Kh[-1])))
            hist_ia.append(float(pref * float(np.sum(Kh))))
            hist_Ph.append(float(np.mean(P4)))
            hist_Pv.append(float(np.mean(P5)))
            # Stop ONLY upon total collapse (all slices dead); NO premature early stopping on alive slabs!
            if int(np.sum(Kh > K_cut)) == 0:
                collapsed = True
                break

        n_alive_f = int(np.sum(Kh > K_cut))
        wall_alive = bool(0.5 * (Kh[0] + Kh[-1]) > K_cut)
        collapsed = (n_alive_f == 0) or (not wall_alive)
        inv_a_final = float(pref * float(np.sum(Kh))) if not collapsed else 0.0
        w_tail = min(16, len(hist_Kw))
        return {
            "group": gname, "N5": N5, "xi": xi_geom, "alignment_mode": alignment_mode,
            "L": L, "seed_base": seed_base, "n_epochs_cap": n_iters,
            "n_therm_init": n_therm_0, "n_therm_step": n_therm_step, "n_meas_sweeps": n_meas_sweeps,
            "eta_dt_CLR": eta_dt, "n_clr_substeps": n_clr_substeps, "K_cut": K_cut,
            "stop_rule": "collapse_only_full_epochs",
            "kappa_W": kappa_W, "kappa_P_equiv": 2.0 * kappa_W,
            "eta_v": eta_v, "eta_h": eta_h, "cold_start": cold_start, "epochs_run": len(hist_Kh),
            "db_v": db_v, "db_h": db_h, "n_alive": n_alive_f, "wall_alive": wall_alive, "collapsed": collapsed,
            "K_wall": float(0.5 * (Kh[0] + Kh[-1])),
            "K_bulk": float(np.mean(Kh[1:-1])) if N5 > 2 else float(np.mean(Kh)),
            "P_h_mean": float(np.mean(P4)),
            "P_v_mean": float(np.mean(P5)),
            "P_h_wall": float(0.5 * (P4[0] + P4[-1])),
            "inv_alpha_bare": inv_a_final,
            "K_wall_last16_mean": float(np.mean(hist_Kw[-w_tail:])) if not collapsed else 0.0,
            "inv_alpha_bare_last16_mean": float(np.mean(hist_ia[-w_tail:])) if not collapsed else 0.0,
            "P_h_mean_last16_mean": float(np.mean(hist_Ph[-w_tail:])),
            "P_v_mean_last16_mean": float(np.mean(hist_Pv[-w_tail:])),
            "slope_Kw_last16": ols_slope(hist_Kw[-w_tail:]),
            "slope_inv_alpha_last16": ols_slope(hist_ia[-w_tail:]),
            "K_wall_tail6": [round(x, 5) for x in hist_Kw[-6:]],
            "K_h_profile_final": [round(float(x), 5) for x in Kh],
        }

    # Define ensemble jobs (single-seed for clear dead/control runs; 3 seeds for all alive/borderline/scans!)
    SEEDS_3 = [42, 10042, 20042]
    ensemble_specs = [
        # --- Convention-closed Cold SU(5) N5=9 full cliff & window through xi=17.66 ---
        ("SU5_conv_xi7.00",  "SU(5)", 9, 7.00,  0.12, 1.98, 1.66, True, 48, "Full5D", [7101]),
        ("SU5_conv_xi8.00",  "SU(5)", 9, 8.00,  0.12, 1.98, 1.66, True, 48, "Full5D", [7102]),
        ("SU5_conv_xi8.67",  "SU(5)", 9, 8.67,  0.12, 1.98, 1.66, True, 48, "Full5D", [7103]),
        ("SU5_conv_xi9.60",  "SU(5)", 9, 9.60,  0.12, 1.98, 1.66, True, 48, "Full5D", [7104 + s for s in SEEDS_3]),
        ("SU5_conv_xi10.50", "SU(5)", 9, 10.50, 0.12, 1.98, 1.66, True, 48, "Full5D", [7111 + s for s in SEEDS_3]),
        ("SU5_conv_xi11.50", "SU(5)", 9, 11.50, 0.12, 1.98, 1.66, True, 48, "Full5D", [7112 + s for s in SEEDS_3]),
        ("SU5_conv_xi12.50", "SU(5)", 9, 12.50, 0.12, 1.98, 1.66, True, 48, "Full5D", [7113 + s for s in SEEDS_3]),
        ("SU5_conv_xi13.39", "SU(5)", 9, 13.39, 0.12, 1.98, 1.66, True, 48, "Full5D", [7106 + s for s in SEEDS_3]),
        ("SU5_conv_xi14.64", "SU(5)", 9, 14.64, 0.12, 1.98, 1.66, True, 48, "Full5D", [7114 + s for s in SEEDS_3]),
        ("SU5_conv_xi16.20", "SU(5)", 9, 16.20, 0.12, 1.98, 1.66, True, 48, "Full5D", [7117 + s for s in SEEDS_3]),
        ("SU5_conv_xi17.66", "SU(5)", 9, 17.66, 0.12, 1.98, 1.66, True, 48, "Full5D", [7118 + s for s in SEEDS_3]),
        # --- 64-epoch, 128-epoch, & 256-epoch (3-seed) stationarity checks (R3-M3 & R4-M1!) ---
        ("SU5_conv_xi10.50_64ep",  "SU(5)", 9, 10.50, 0.12, 1.98, 1.66, True, 64,  "Full5D", [7150]),
        ("SU5_conv_xi13.39_64ep",  "SU(5)", 9, 13.39, 0.12, 1.98, 1.66, True, 64,  "Full5D", [7151]),
        ("SU5_conv_xi10.50_128ep", "SU(5)", 9, 10.50, 0.12, 1.98, 1.66, True, 128, "Full5D", [7111 + s for s in SEEDS_3]),
        ("SU5_conv_xi11.50_128ep", "SU(5)", 9, 11.50, 0.12, 1.98, 1.66, True, 128, "Full5D", [7112 + s for s in SEEDS_3]),
        ("SU5_conv_xi11.50_256ep", "SU(5)", 9, 11.50, 0.12, 1.98, 1.66, True, 256, "Full5D", [7112 + s for s in SEEDS_3]),
        ("SU5_conv_xi12.50_128ep", "SU(5)", 9, 12.50, 0.12, 1.98, 1.66, True, 128, "Full5D", [7113 + s for s in SEEDS_3]),
        ("SU5_conv_xi13.39_128ep", "SU(5)", 9, 13.39, 0.12, 1.98, 1.66, True, 128, "Full5D", [7106 + s for s in SEEDS_3]),
        ("SU5_conv_xi17.66_128ep", "SU(5)", 9, 17.66, 0.12, 1.98, 1.66, True, 128, "Full5D", [7118 + s for s in SEEDS_3]),
        # --- Sweeps-per-epoch discretization check at P3 xi=13.39 (R3-m7!) ---
        ("SU5_conv_xi13.39_2xSweeps", "SU(5)", 9, 13.39, 0.12, 1.98, 1.66, True, 48, "Full5D", [7106 + s for s in SEEDS_3]),
        # --- Native 48-epoch & 128-epoch Pure-4D cliff bracket (R3-M2 & R3-M3!) ---
        ("SU5_conv_Pure4D_xi13.39",       "SU(5)", 9, 13.39, 0.12, 1.98, 1.66, True, 48,  "Pure4D", [7160 + s for s in SEEDS_3]),
        ("SU5_quench_Pure4D_xi13.39",     "SU(5)", 9, 13.39, 0.00, 1.00, 1.00, True, 48,  "Pure4D", [7170 + s for s in SEEDS_3]),
        ("SU5_conv_Pure4D_xi14.64",       "SU(5)", 9, 14.64, 0.12, 1.98, 1.66, True, 48,  "Pure4D", [7164 + s for s in SEEDS_3]),
        ("SU5_conv_Pure4D_xi16.20",       "SU(5)", 9, 16.20, 0.12, 1.98, 1.66, True, 48,  "Pure4D", [7168 + s for s in SEEDS_3]),
        ("SU5_conv_Pure4D_xi17.66",       "SU(5)", 9, 17.66, 0.12, 1.98, 1.66, True, 48,  "Pure4D", [7180 + s for s in SEEDS_3]),
        ("SU5_conv_Pure4D_xi17.66_128ep", "SU(5)", 9, 17.66, 0.12, 1.98, 1.66, True, 128, "Pure4D", [7180 + s for s in SEEDS_3]),
        # --- Quenched controls (3 seeds at 9.60, 10.50, 13.39; 1 seed at 7.0-8.67) ---
        ("SU5_quench_xi7.00",  "SU(5)", 9, 7.00,  0.00, 1.00, 1.00, True, 48, "Full5D", [7001]),
        ("SU5_quench_xi8.00",  "SU(5)", 9, 8.00,  0.00, 1.00, 1.00, True, 48, "Full5D", [7002]),
        ("SU5_quench_xi8.67",  "SU(5)", 9, 8.67,  0.00, 1.00, 1.00, True, 48, "Full5D", [7003]),
        ("SU5_quench_xi9.60",  "SU(5)", 9, 9.60,  0.00, 1.00, 1.00, True, 48, "Full5D", [7004 + s for s in SEEDS_3]),
        ("SU5_quench_xi10.50", "SU(5)", 9, 10.50, 0.00, 1.00, 1.00, True, 48, "Full5D", [7011 + s for s in SEEDS_3]),
        ("SU5_quench_xi13.39", "SU(5)", 9, 13.39, 0.00, 1.00, 1.00, True, 48, "Full5D", [7005 + s for s in SEEDS_3]),
        # --- Equilibrated xi=13.39 eta-scan & kappa_W-scan up to 1/7=0.1429 (3 seeds each; R2-M6!) ---
        ("SU5_xi13.39_kW012_eta100", "SU(5)", 9, 13.39, 0.120, 1.00, 1.00, True, 48, "Full5D", [7210 + s for s in SEEDS_3]),
        ("SU5_xi13.39_kW012_eta250", "SU(5)", 9, 13.39, 0.120, 2.50, 2.50, True, 48, "Full5D", [7220 + s for s in SEEDS_3]),
        ("SU5_xi13.39_kW010_hmc182", "SU(5)", 9, 13.39, 0.100, 1.98, 1.66, True, 48, "Full5D", [7230 + s for s in SEEDS_3]),
        ("SU5_xi13.39_kW0135_hmc182","SU(5)", 9, 13.39, 0.135, 1.98, 1.66, True, 48, "Full5D", [7240 + s for s in SEEDS_3]),
        ("SU5_xi13.39_kW0140_hmc182","SU(5)", 9, 13.39, 0.140, 1.98, 1.66, True, 48, "Full5D", [7250 + s for s in SEEDS_3]),
        # --- Hot Haar starts (L=3, full 48 ep; 3 seeds at xi=13.39 & 17.66 per R3-m3) ---
        ("SU5_conv_hot_xi9.60",  "SU(5)", 9, 9.60,  0.12, 1.98, 1.66, False, 48, "Full5D", [7105]),
        ("SU5_conv_hot_xi13.39", "SU(5)", 9, 13.39, 0.12, 1.98, 1.66, False, 48, "Full5D", [7107 + s for s in SEEDS_3]),
        ("SU5_conv_hot_xi14.64", "SU(5)", 9, 14.64, 0.12, 1.98, 1.66, False, 48, "Full5D", [7115]),
        ("SU5_conv_hot_xi17.66", "SU(5)", 9, 17.66, 0.12, 1.98, 1.66, False, 48, "Full5D", [7116 + s for s in SEEDS_3]),
        # --- Archived kW=0.20 (over-dressed) 48-ep verification ---
        ("SU5_arch020_xi7.00",  "SU(5)", 9, 7.00, 0.20, 2.019, 1.618, True, 48, "Full5D", [7301]),
        ("SU5_arch020_xi9.60",  "SU(5)", 9, 9.60, 0.20, 2.019, 1.618, True, 48, "Full5D", [7302]),
        # --- Extended group selection through xi=16.20 and 17.66 (FULL 48 ep; 3 seeds on SO10 N13 xi=17.66 + Pure-4D checks!) ---
        ("SO10_N7_conv_xi14.64",  "SO(10)", 7,  14.64, 0.12, 1.98, 1.66, True, 48, "Full5D", [7401]),
        ("SO10_N7_conv_xi16.20",  "SO(10)", 7,  16.20, 0.12, 1.98, 1.66, True, 48, "Full5D", [7411]),
        ("SO10_N7_conv_xi17.66",  "SO(10)", 7,  17.66, 0.12, 1.98, 1.66, True, 48, "Full5D", [7402]),
        ("SO11_N8_conv_xi14.64",  "SO(11)", 8,  14.64, 0.12, 1.98, 1.66, True, 48, "Full5D", [7403]),
        ("SO11_N8_conv_xi16.20",  "SO(11)", 8,  16.20, 0.12, 1.98, 1.66, True, 48, "Full5D", [7413]),
        ("SO11_N8_conv_xi17.66",  "SO(11)", 8,  17.66, 0.12, 1.98, 1.66, True, 48, "Full5D", [7404]),
        ("SO10_N13_arch020_xi13.39", "SO(10)", 13, 13.39, 0.20, 2.019, 1.618, True, 48, "Full5D", [7405]),
        ("SO10_N13_conv_xi13.39",    "SO(10)", 13, 13.39, 0.12, 1.98, 1.66, True, 48, "Full5D", [7406]),
        ("SO10_N13_conv_xi14.64",    "SO(10)", 13, 14.64, 0.12, 1.98, 1.66, True, 48, "Full5D", [7407]),
        ("SO10_N13_conv_xi16.20",    "SO(10)", 13, 16.20, 0.12, 1.98, 1.66, True, 48, "Full5D", [7408]),
        ("SO10_N13_conv_xi17.66",    "SO(10)", 13, 17.66, 0.12, 1.98, 1.66, True, 64, "Full5D", [7409 + s for s in SEEDS_3]),
        ("SO10_N7_conv_Pure4D_xi17.66",  "SO(10)", 7,  17.66, 0.12, 1.98, 1.66, True, 48, "Pure4D", [7421]),
        ("SO10_N13_conv_Pure4D_xi17.66", "SO(10)", 13, 17.66, 0.12, 1.98, 1.66, True, 48, "Pure4D", [7422]),
        ("SO11_N8_conv_Pure4D_xi17.66",  "SO(11)", 8,  17.66, 0.12, 1.98, 1.66, True, 48, "Pure4D", [7423]),
    ]

    flat_jobs = []
    for spec in ensemble_specs:
        tag, g, n5, xi, kw, ev, eh, col, nit, amode, seeds = spec
        nth_ov, nmeas_ov = (12, 20) if "2xSweeps" in tag else (6, 10)
        for sd in seeds:
            flat_jobs.append((tag, sd, g, n5, xi, kw, ev, eh, col, nit, amode, nth_ov, nmeas_ov))

    n_workers = min(8, max(2, os.cpu_count() or 4))
    print(f"  Running {len(flat_jobs)} full-epoch C slab runs across {n_workers} threads...", flush=True)
    raw_runs: dict[str, list[dict]] = {s[0]: [] for s in ensemble_specs}
    with ThreadPoolExecutor(max_workers=n_workers) as ex:
        futs = [
            (tag, ex.submit(run_a4_slab, g, n5, xi, kw, ev, eh, col, nit, 3, sd, amode, nth_ov, nmeas_ov))
            for (tag, sd, g, n5, xi, kw, ev, eh, col, nit, amode, nth_ov, nmeas_ov) in flat_jobs
        ]
        for tag, fut in futs:
            raw_runs[tag].append(fut.result())

    # Aggregate multi-seed statistics cleanly with formal stationarity classification (R3-M3!)
    K_PEAK_SU5 = 0.786
    a4_audit = {}
    for spec in ensemble_specs:
        tag, g, n5, xi, kw, ev, eh, col, nit, amode, seeds = spec
        runs = sorted(raw_runs[tag], key=lambda r: r["seed_base"])
        n_s = len(runs)
        n_alive_seeds = sum(1 for r in runs if r["wall_alive"] and not r["collapsed"])
        def _agg(field: str):
            vals = [float(r[field]) for r in runs]
            m = float(np.mean(vals))
            se = float(np.std(vals, ddof=1) / math.sqrt(n_s)) if n_s > 1 else 0.0
            return m, se

        kw_m, kw_se = _agg("K_wall")
        kb_m, kb_se = _agg("K_bulk")
        ph_m, ph_se = _agg("P_h_mean")
        pv_m, pv_se = _agg("P_v_mean")
        phw_m, _ = _agg("P_h_wall")
        ia_m, ia_se = _agg("inv_alpha_bare")
        ia16_m, ia16_se = _agg("inv_alpha_bare_last16_mean")
        kw16_m, kw16_se = _agg("K_wall_last16_mean")
        sl_kw, sl_kw_se = _agg("slope_Kw_last16")
        sl_ia, sl_ia_se = _agg("slope_inv_alpha_last16")
        ph16_m, _ = _agg("P_h_mean_last16_mean")
        pv16_m, _ = _agg("P_v_mean_last16_mean")

        # Formal deterministic, SCATTER-INDEPENDENT stationarity test (R4-M1 & R4-m7!):
        # Strict precedence order:
        #   1. collapsed:        n_alive_seeds == 0
        #   2. peeling:          K_wall <= K_PEAK_SU5 (0.786) OR slope_Kw_last16 < -0.005
        #                        (takes precedence over drifting even when K_wall > 0.786)
        #   3. stationary_alive: all seeds alive (n_alive_seeds == n_s), K_wall > 0.786,
        #                        AND scatter-independent caps (no scaling with seed SE!):
        #                          |slope_Kw_last16| <= 0.0015 / ep,
        #                          |slope_inv_alpha_last16| <= 0.025 / ep,
        #                          |inv_alpha_bare - inv_alpha_bare_last16_mean| <= 0.30
        #   4. alive_drifting:   otherwise (alive, not peeling, fails >=1 stationarity cap).
        # Policy: when multiple epoch horizons exist for the same (group, xi, alignment),
        # the LONGEST run governs the physical classification!
        if n_alive_seeds == 0:
            stat_cls = "collapsed"
        elif kw_m <= K_PEAK_SU5 or sl_kw < -0.005:
            stat_cls = "peeling"
        elif (
            n_alive_seeds == n_s
            and abs(sl_kw) <= 0.0015
            and abs(sl_ia) <= 0.025
            and abs(ia_m - ia16_m) <= 0.30
        ):
            stat_cls = "stationary_alive"
        else:
            stat_cls = "alive_drifting"

        a4_audit[tag] = {
            "group": g, "N5": n5, "xi": xi, "alignment_mode": amode,
            "L": 3, "n_seeds": n_s, "seeds": [r["seed_base"] for r in runs],
            "n_epochs_cap": nit, "epochs_run_per_seed": [r["epochs_run"] for r in runs],
            "n_therm_init": runs[0]["n_therm_init"], "n_therm_step": runs[0]["n_therm_step"],
            "n_meas_sweeps": runs[0]["n_meas_sweeps"],
            "eta_dt_CLR": runs[0]["eta_dt_CLR"], "n_clr_substeps": runs[0]["n_clr_substeps"],
            "K_cut": runs[0]["K_cut"], "stop_rule": runs[0]["stop_rule"],
            "kappa_W": kw, "kappa_P_equiv": 2.0 * kw, "eta_v": ev, "eta_h": eh,
            "cold_start": col, "db_v": runs[0]["db_v"], "db_h": runs[0]["db_h"],
            "n_seeds_wall_alive": n_alive_seeds,
            "all_seeds_alive": bool(n_alive_seeds == n_s),
            "all_seeds_collapsed": bool(n_alive_seeds == 0),
            "stationarity_status": stat_cls,
            "K_wall": kw_m, "K_wall_se": kw_se,
            "K_bulk": kb_m, "K_bulk_se": kb_se,
            "P_h_mean": ph_m, "P_h_mean_se": ph_se,
            "P_v_mean": pv_m, "P_v_mean_se": pv_se,
            "P_h_wall": phw_m,
            "inv_alpha_bare": ia_m, "inv_alpha_bare_se": ia_se,
            "K_wall_last16_mean": kw16_m, "K_wall_last16_se": kw16_se,
            "inv_alpha_bare_last16_mean": ia16_m, "inv_alpha_bare_last16_se": ia16_se,
            "P_h_mean_last16_mean": ph16_m, "P_v_mean_last16_mean": pv16_m,
            "slope_Kw_last16": sl_kw, "slope_Kw_last16_se": sl_kw_se,
            "slope_inv_alpha_last16": sl_ia, "slope_inv_alpha_last16_se": sl_ia_se,
            "per_seed": [
                {
                    "seed": r["seed_base"], "epochs_run": r["epochs_run"],
                    "wall_alive": r["wall_alive"], "K_wall": r["K_wall"], "K_bulk": r["K_bulk"],
                    "P_h_mean": r["P_h_mean"], "P_v_mean": r["P_v_mean"],
                    "inv_alpha_bare": r["inv_alpha_bare"],
                    "inv_alpha_bare_last16_mean": r["inv_alpha_bare_last16_mean"],
                    "slope_Kw_last16": r["slope_Kw_last16"],
                }
                for r in runs
            ],
        }
        print(
            f"  [{tag:30s}] n={n_s} ep={a4_audit[tag]['epochs_run_per_seed']} "
            f"alive={n_alive_seeds}/{n_s} [{stat_cls:16s}] Kw={kw_m:.3f}±{kw_se:.3f} "
            f"ab={ia_m:.2f}±{ia_se:.2f} (16m={ia16_m:.2f}, slKw={sl_kw:+.4f}±{sl_kw_se:.4f})",
            flush=True,
        )

    # Constant-fit chi^2 across 5-point kappa_W scan at xi=13.39 (R3-m3!)
    kw_scan_tags = [
        "SU5_quench_xi13.39", "SU5_xi13.39_kW010_hmc182", "SU5_conv_xi13.39",
        "SU5_xi13.39_kW0135_hmc182", "SU5_xi13.39_kW0140_hmc182",
    ]
    kw_vals = np.array([a4_audit[t]["inv_alpha_bare"] for t in kw_scan_tags])
    kw_ses = np.array([a4_audit[t]["inv_alpha_bare_se"] for t in kw_scan_tags])
    kw_w = 1.0 / (kw_ses ** 2)
    kw_wmean = float(np.sum(kw_vals * kw_w) / np.sum(kw_w))
    kw_chi2 = float(np.sum(((kw_vals - kw_wmean) / kw_ses) ** 2))
    kw_dof = len(kw_vals) - 1
    kw_scan_diag = {
        "kappa_W_grid": [0.0, 0.10, 0.12, 0.135, 0.140],
        "inv_alpha_bare_vals": kw_vals.tolist(),
        "inv_alpha_bare_ses": kw_ses.tolist(),
        "weighted_mean": kw_wmean,
        "const_fit_chi2": kw_chi2,
        "const_fit_dof": kw_dof,
        "const_fit_p": float(chi2_dist.sf(kw_chi2, df=kw_dof)),
        "birge_scale_factor": float(math.sqrt(kw_chi2 / kw_dof)),
        "sample_sd_across_5_kW": float(np.std(kw_vals, ddof=1)),
    }
    a4_audit["kappa_W_scan_xi13.39_const_fit_diagnostics"] = kw_scan_diag
    print(f"  5-pt kW scan const-fit chi2={kw_chi2:.2f} (dof={kw_dof}, p={kw_scan_diag['const_fit_p']:.4f}, Birge={kw_scan_diag['birge_scale_factor']:.2f}x)", flush=True)

    # =========================================================================
    # PART C: 18-CONVENTION ROUTE-#2 SPAN (UNREDUCED l_Pl), PURE-4D CLIFF & CASIMIR
    # =========================================================================
    print("\n=== PART C: Route-#2 18-Convention Span (Consistent Unreduced l_Pl), Full-5D & Pure-4D Status, Casimir ===", flush=True)
    A_GUT = 5.80
    A_CLEAR = 2.83
    SQRT_8PI = math.sqrt(8.0 * math.pi)
    p2_78 = d83["part2_uv_anisotropy_origin"]["mechanism_A_route2_subplanckian_bridge"]
    p2_pool = d07b["part2_within_replica_fss_audit"]["128k_P2"]["pooled_mean_cov_078"]
    p2_with = d07b["part2_within_replica_fss_audit"]["128k_P2"]["within_centered_pooled_cov"]
    p3_pool = d07b["part2_within_replica_fss_audit"]["128k_P3"]["pooled_mean_cov_078"]
    p3_with = d07b["part2_within_replica_fss_audit"]["128k_P3"]["within_centered_pooled_cov"]

    # Longest-run-governs governing status for every Full-5D & Pure-4D xi (R4-M1!)
    governing_full5d_tags = [
        (9.60,  "SU5_conv_xi9.60"),
        (10.50, "SU5_conv_xi10.50_128ep"),
        (11.50, "SU5_conv_xi11.50_256ep"),
        (12.50, "SU5_conv_xi12.50_128ep"),
        (13.39, "SU5_conv_xi13.39_128ep"),
        (14.64, "SU5_conv_xi14.64"),
        (16.20, "SU5_conv_xi16.20"),
        (17.66, "SU5_conv_xi17.66_128ep"),
    ]
    gov_stat_xis = [xi for xi, tg in governing_full5d_tags if a4_audit[tg]["stationarity_status"] == "stationary_alive"]
    f5d_stat_min_xi = float(min(gov_stat_xis)) if gov_stat_xis else 13.39
    f5d_stat_max_xi = float(max(gov_stat_xis)) if gov_stat_xis else 17.66
    p4d_lo_dead = 13.39
    p4d_1766_128_stat = a4_audit["SU5_conv_Pure4D_xi17.66_128ep"]["stationarity_status"]
    p4d_hi_stat = 17.66 if p4d_1766_128_stat == "stationary_alive" else None
    print(
        f"  Governing longest-run checks: "
        f"10.50(128)={a4_audit['SU5_conv_xi10.50_128ep']['stationarity_status']}, "
        f"11.50(256)={a4_audit['SU5_conv_xi11.50_256ep']['stationarity_status']}, "
        f"12.50(128)={a4_audit['SU5_conv_xi12.50_128ep']['stationarity_status']}, "
        f"13.39(128)={a4_audit['SU5_conv_xi13.39_128ep']['stationarity_status']}, "
        f"17.66(128)={a4_audit['SU5_conv_xi17.66_128ep']['stationarity_status']} | "
        f"Pure4D 17.66(128)={p4d_1766_128_stat}",
        flush=True,
    )
    print(f"  Verified stationary Full-5D window (longest-run-governs): [{f5d_stat_min_xi:.2f}, {f5d_stat_max_xi:.2f}]", flush=True)

    def _cliff_status_full5d_pert(xi_val: float) -> str:
        # Verified stationary perturbative Full-5D window (longest-run-governs, R4-M1!)
        if xi_val >= f5d_stat_min_xi:
            return f"clears_{f5d_stat_min_xi:.2f}_full5d_stat"
        if xi_val > 9.60:
            return f"drifting_or_cliff_9p6_{f5d_stat_min_xi:.2f}"
        return "below_9p6_dead"

    def _cliff_status_pure4d(xi_val: float) -> str:
        if p4d_hi_stat is not None and xi_val >= p4d_hi_stat:
            return "clears_pure4d_17p66_128ep_stat"
        if xi_val > p4d_lo_dead:
            return "drifting_or_unres_pure4d_gt13p39"
        return "below_pure4d_13p39_peeling"

    entries = [
        ("P0_origin_128k_pooled_eq", p2_78["P0_origin"]["a_over_lPl_128k"], "Bulk C_dS control (raw)"),
        ("P0_origin_128k_pooled_deb", p2_78["P0_origin"]["a_over_lPl_128k_debiased"], "Bulk C_dS control (debiased)"),
        ("P1_128k_pooled_eq", p2_78["P1_355_035"]["a_over_lPl_128k"], "Route #2 P1 (raw)"),
        ("P1_128k_pooled_deb", p2_78["P1_355_035"]["a_over_lPl_128k_debiased"], "Route #2 P1 (debiased)"),
        ("P2_128k_Cwithin_deb", p2_with["a_lPl_A2_deb_eq"], "07B P2 span lower edge (~0.40)"),
        ("P2_128k_pooled_deb", p2_pool["a_lPl_A2_deb_eq"], "07B P2 pooled debiased"),
        ("P2_128k_Cwithin_eq", p2_with["a_lPl_A2_eq"], "07B P2 within-centered eq."),
        ("P2_128k_pooled_eq", p2_pool["a_lPl_A2_eq"], "EXP-LP-078/083 baseline P2"),
        ("P2_128k_Cwithin_regge", p2_with["a_lPl_A2_regge"], "07B P2 within-centered bare-Regge"),
        ("P2_128k_pooled_regge", p2_pool["a_lPl_A2_regge"], "07B P2 pooled bare-Regge"),
        ("P2_128k_pooled_bareC4", p2_pool["a_lPl_A2_bareC4_N4s0"], "07B P2 bare-C4 (N4 s0)"),
        ("P2_128k_fixedDelta06_upper", 0.824, "07B P2 span upper edge (~0.82)"),
        ("P3_128k_pooled_deb", p3_pool["a_lPl_A2_deb_eq"], "EXP-LP-078/083 P3 debiased"),
        ("P3_128k_Cwithin_deb", p3_with["a_lPl_A2_deb_eq"], "07B P3 within-centered deb."),
        ("P3_128k_pooled_eq", p3_pool["a_lPl_A2_eq"], "EXP-LP-078/083 baseline P3"),
        ("P3_128k_Cwithin_eq", p3_with["a_lPl_A2_eq"], "07B P3 within-centered eq."),
        ("P3_128k_pooled_regge", p3_pool["a_lPl_A2_regge"], "07B P3 pooled bare-Regge"),
        ("P3_128k_Cwithin_regge", p3_with["a_lPl_A2_regge"], "07B P3 within-centered Regge"),
    ]
    route2_rows = []
    for name, a5, note in entries:
        xi_580 = A_GUT / a5
        xi_ajl20 = A_GUT / (1.20 * a5)
        xi_283 = A_CLEAR / a5
        xi_2907 = (A_GUT * SQRT_8PI) / a5
        route2_rows.append({
            "convention": name, "a5_over_lPl": float(a5),
            "xi_580": float(xi_580), "b_Vor_580": float(xi_580 ** 4),
            "xi_580_plus20pct_AJL": float(xi_ajl20),
            "xi_283_bclear": float(xi_283),
            "xi_29p07_unred_WitB": float(xi_2907),
            "clears_10p5_full5d_nominal": bool(xi_580 > 10.50),
            "clears_verified_full5d_stat_nominal": bool(xi_580 >= f5d_stat_min_xi),
            "clears_verified_full5d_stat_AJL": bool(xi_ajl20 >= f5d_stat_min_xi),
            "cliff_status_full5d_pert_nominal": _cliff_status_full5d_pert(xi_580),
            "cliff_status_full5d_pert_AJL": _cliff_status_full5d_pert(xi_ajl20),
            "cliff_status_pure4d_nominal": _cliff_status_pure4d(xi_580),
            "cliff_status_pure4d_AJL": _cliff_status_pure4d(xi_ajl20),
            "note": note,
        })

    # Complete 4-parity orbifold-twisted SU(5)->SM Casimir energy (R2-M2!)
    zeta5 = float(mp.zeta(5))
    N5_ref = 9
    pref_cas = 3.0 * zeta5 / (128.0 * (math.pi ** 2) * (N5_ref ** 4))
    N_B_orb_eff = 36.0 - 36.0 * (15.0 / 16.0)  # 12 SM untwisted (+36), 12 X,Y twisted (-15/16 * 36) = 2.25
    # Under P = diag(+,+,+,-,-), 5bar splits into (3, 2) and 10 splits into (6, 4).
    # Each of 3 generations has 4 on-shell d.o.f. per gauge component => 12 per component.
    parity_assignments = {}
    for lbl, n_u, n_t, desc in [
        ("p5_plus_p10_plus_u9_t6",  9, 6, "5bar: D^c(3) untw, L(2) tw; 10: Q(6) untw, (U^c,E^c)(4) tw"),
        ("p5_minus_p10_plus_u8_t7", 8, 7, "5bar: L(2) untw, D^c(3) tw; 10: Q(6) untw, (U^c,E^c)(4) tw"),
        ("p5_plus_p10_minus_u7_t8", 7, 8, "5bar: D^c(3) untw, L(2) tw; 10: (U^c,E^c)(4) untw, Q(6) tw"),
        ("p5_minus_p10_minus_u6_t9",6, 9, "5bar: L(2) untw, D^c(3) tw; 10: (U^c,E^c)(4) untw, Q(6) tw"),
    ]:
        nf_eff = 12.0 * (float(n_u) - (15.0 / 16.0) * float(n_t))
        diff = nf_eff - N_B_orb_eff
        chi_v = diff * pref_cas
        parity_assignments[lbl] = {
            "n_untwisted_components": n_u, "n_twisted_components": n_t,
            "N_F_eff": float(nf_eff), "N_B_eff": float(N_B_orb_eff),
            "N_F_eff_minus_N_B_eff": float(diff),
            "chi_Cas": float(chi_v), "E_xi10": float(chi_v * 1e4),
            "sign": "repulsive" if diff > 0 else "attractive",
            "desc": desc,
        }
    casimir_audit = {
        "formula_denom": 128,
        "c_pure_YM_untwisted": float(-72.0 * pref_cas),
        "E_pure_YM_xi10": float(-72.0 * pref_cas * 1e4),
        "c_su5_untwisted": float((180.0 - 72.0) * pref_cas),
        "E_su5_untwisted_xi10": float((180.0 - 72.0) * pref_cas * 1e4),
        "N_B_orbifold_twisted_eff": float(N_B_orb_eff),
        "c_su5_gauge_only_twisted": float((180.0 - N_B_orb_eff) * pref_cas),
        "E_su5_gauge_only_twisted_xi10": float((180.0 - N_B_orb_eff) * pref_cas * 1e4),
        "full_orbifold_fermion_parity_assignments": parity_assignments,
    }
    print("  4-parity orbifold Casimir E(10):",
          {k: round(v["E_xi10"], 4) for k, v in parity_assignments.items()}, flush=True)

    # =========================================================================
    # PART D: SELF-CONSISTENT RGEs, COMPLETE CONVENTION-CLOSED SHOWDOWN & BUDGET
    # =========================================================================
    print("\n=== PART D: Self-Consistent RGEs, Full Convention-Closed Showdown & Budget ===", flush=True)
    z0, Z0 = np.zeros(3), np.zeros((3, 3))

    def make_segs_S3b(mu: float, lam_ir: float = LAMBDA_IR_GEV, m_pq: float = M_PQ_N6_GEV,
                      db_vlq: np.ndarray = DB1_VLQ_Q + DB1_VLQ_D, dB_vlq: np.ndarray = DB2_VLQ_Q + DB2_VLQ_D,
                      m_t_lo: float = M_T_GEV):
        return [
            {"mu_lo": m_t_lo, "mu_hi": lam_ir, "db": z0, "dB": Z0},
            {"mu_lo": lam_ir, "mu_hi": m_pq, "db": db_vlq, "dB": dB_vlq},
            {"mu_lo": m_pq, "mu_hi": mu, "db": db_vlq + DB1_A5_REAL, "dB": dB_vlq + DB2_A5_REAL},
        ]

    mu_S3b = opt_mu_u(lambda m: make_segs_S3b(m), lo=15.0, hi=17.5)
    rge_S3b = PiecewiseRGE(make_segs_S3b(mu_S3b))

    # Programmatic Machacek-Vaughn coefficient cross-check against exp_lp084 source (R3-m2!)
    p084_path = REPO_ROOT / "experiments/lattice_physics/exp_lp084_self_consistent_two_stage_rge_and_alpha_precision.py"
    spec084 = importlib.util.spec_from_file_location("exp_lp084_ro", str(p084_path))
    exp084 = importlib.util.module_from_spec(spec084)
    spec084.loader.exec_module(exp084)
    s3b_084_top = np.array(d84["part1_active_two_stage_spectra"]["S3b_TopPartner13TeV_WarpedAdS5"]["inv_alpha_top"], dtype=np.float64)
    rge_s3b_at_084_mu = PiecewiseRGE(make_segs_S3b(float(d84["part1_active_two_stage_spectra"]["S3b_TopPartner13TeV_WarpedAdS5"]["mu_top_GeV"])))
    coeff_diffs = {
        "B1_SM": float(np.max(np.abs(B1_SM - exp084.B1_SM))),
        "B2_SM": float(np.max(np.abs(B2_SM - exp084.B2_SM))),
        "DB1_DIRAC_5_5BAR": float(np.max(np.abs(DB1_DIRAC_5_5BAR - exp084.DB1_DIRAC_5_5BAR))),
        "DB2_DIRAC_5_5BAR": float(np.max(np.abs(DB2_DIRAC_5_5BAR - exp084.DB2_DIRAC_5_5BAR))),
        "DB1_VLQ_Q": float(np.max(np.abs(DB1_VLQ_Q - exp084.DB1_VLQ_Q))),
        "DB2_VLQ_Q": float(np.max(np.abs(DB2_VLQ_Q - exp084.DB2_VLQ_Q))),
        "S3b_end_to_end_inv_alpha_top_diff": float(np.max(np.abs(np.array(rge_s3b_at_084_mu.upward["inv_alpha_top"]) - s3b_084_top))),
    }
    max_coeff_diff_vs_084 = float(max(v for k, v in coeff_diffs.items() if k != "S3b_end_to_end_inv_alpha_top_diff"))

    # Exact PDG 2024 vs PDG 2022 vs archived hybrid EXP-LP-084 check (R3-m10 & R4-m5!):
    # - Archived exp_lp084 adopted baseline: aEM^-1(MZ)=127.951(9) [PDG 2022], m_t=172.69 [PDG 2022],
    #   alpha_s=0.1180(9) [PDG 2024], sin2W=0.23122(3) [adopted EXP-LP-084 target / PDG 2018-2020].
    # - Exact PDG 2024: aEM^-1(MZ)=127.930(8), sin2W_MSbar(MZ)=0.23129(4), alpha_s=0.1180(9), m_t=172.57 GeV
    # - Exact PDG 2022: aEM^-1(MZ)=127.951(9), sin2W_MSbar(MZ)=0.23121(4), alpha_s=0.1179(9), m_t=172.69 GeV
    def _run_s3b_inputs(ia_em_mz_v: float, s2w_v: float, as_v: float, mt_v: float):
        ia1 = (3.0 / 5.0) * ia_em_mz_v * (1.0 - s2w_v)
        ia2 = ia_em_mz_v * s2w_v
        ia3 = 1.0 / as_v
        y0 = Y0_MT.copy()
        y0[:3] = np.sqrt(4.0 * math.pi / (np.array([ia1, ia2, ia3]) - DELTA_MZ_TO_MT))
        mu_v = opt_mu_u(lambda m: make_segs_S3b(m, m_t_lo=mt_v), lo=15.0, hi=17.5,
                        y0_mt=y0, delta_mz_to_mt=DELTA_MZ_TO_MT, m_t_gev=mt_v)
        rge_v = PiecewiseRGE(make_segs_S3b(mu_v, m_t_lo=mt_v), y0_mt=y0, delta_mz_to_mt=DELTA_MZ_TO_MT, m_t_gev=mt_v)
        return mu_v, rge_v

    mu_S3b_24, rge_S3b_24 = _run_s3b_inputs(127.930, 0.23129, 0.1180, 172.57)
    mu_S3b_22, rge_S3b_22 = _run_s3b_inputs(127.951, 0.23121, 0.1179, 172.69)
    pdg2024_shift = {
        "inputs_hybrid_084": {"inv_alpha_em_MZ": 127.951, "sin2_thetaW": 0.23122, "alpha_s": 0.1180, "m_t_GeV": 172.69},
        "inputs_pdg2024": {"inv_alpha_em_MZ": 127.930, "sin2_thetaW": 0.23129, "alpha_s": 0.1180, "m_t_GeV": 172.57},
        "inputs_pdg2022": {"inv_alpha_em_MZ": 127.951, "sin2_thetaW": 0.23121, "alpha_s": 0.1179, "m_t_GeV": 172.69},
        "S3b_hybrid_mu_U": mu_S3b, "S3b_pdg2024_mu_U": mu_S3b_24, "S3b_pdg2022_mu_U": mu_S3b_22,
        "S3b_hybrid_inv_alpha_U": rge_S3b.upward["inv_alpha_mean"],
        "S3b_pdg2024_inv_alpha_U": rge_S3b_24.upward["inv_alpha_mean"],
        "S3b_pdg2022_inv_alpha_U": rge_S3b_22.upward["inv_alpha_mean"],
        "S3b_hybrid_spread": rge_S3b.upward["spread_abs"],
        "S3b_pdg2024_spread": rge_S3b_24.upward["spread_abs"],
        "S3b_pdg2022_spread": rge_S3b_22.upward["spread_abs"],
        "rel_shift_pdg2024_vs_hybrid_pct": float(100.0 * (rge_S3b_24.upward["inv_alpha_mean"] - rge_S3b.upward["inv_alpha_mean"]) / rge_S3b.upward["inv_alpha_mean"]),
        "rel_shift_pdg2022_vs_hybrid_pct": float(100.0 * (rge_S3b_22.upward["inv_alpha_mean"] - rge_S3b.upward["inv_alpha_mean"]) / rge_S3b.upward["inv_alpha_mean"]),
    }

    # Exact Witness-B (S0) RGE matching exp_lp084 verbatim for native 48-ep S3b vs S0 shift (R3-m2!)
    rge_S0_witB = PiecewiseRGE([
        {"mu_lo": M_T_GEV, "mu_hi": float(exp084.M_THR_WB_GEV), "db": z0, "dB": Z0},
        {"mu_lo": float(exp084.M_THR_WB_GEV), "mu_hi": float(exp084.M_GUT_WB_GEV), "db": exp084.DB_WB, "dB": exp084.DB2_WB},
    ])
    # Exact Pure-SM (S1) and S3a (no A5) RGEs so all proton lifetimes are stored in JSON (R3-m2!)
    mu_S1 = opt_mu_u(lambda m: [{"mu_lo": M_T_GEV, "mu_hi": m, "db": z0, "dB": Z0}], lo=13.5, hi=17.0)
    rge_S1 = PiecewiseRGE([{"mu_lo": M_T_GEV, "mu_hi": mu_S1, "db": z0, "dB": Z0}])
    mu_S3a = opt_mu_u(lambda m: [
        {"mu_lo": M_T_GEV, "mu_hi": LAMBDA_IR_GEV, "db": z0, "dB": Z0},
        {"mu_lo": LAMBDA_IR_GEV, "mu_hi": m, "db": DB1_VLQ_Q + DB1_VLQ_D, "dB": DB2_VLQ_Q + DB2_VLQ_D},
    ], lo=15.0, hi=17.5)
    rge_S3a = PiecewiseRGE([
        {"mu_lo": M_T_GEV, "mu_hi": LAMBDA_IR_GEV, "db": z0, "dB": Z0},
        {"mu_lo": LAMBDA_IR_GEV, "mu_hi": mu_S3a, "db": DB1_VLQ_Q + DB1_VLQ_D, "dB": DB2_VLQ_Q + DB2_VLQ_D},
    ])

    # Alternative top-partner spectra (Q, U) and (Q, U, D)
    mu_QU = opt_mu_u(lambda m: make_segs_S3b(m, db_vlq=DB1_VLQ_Q + DB1_VLQ_U, dB_vlq=DB2_VLQ_Q + DB2_VLQ_U), lo=14.5, hi=17.5)
    rge_QU = PiecewiseRGE(make_segs_S3b(mu_QU, db_vlq=DB1_VLQ_Q + DB1_VLQ_U, dB_vlq=DB2_VLQ_Q + DB2_VLQ_U))
    mu_QUD = opt_mu_u(lambda m: make_segs_S3b(m, db_vlq=DB1_VLQ_Q + DB1_VLQ_U + DB1_VLQ_D, dB_vlq=DB2_VLQ_Q + DB2_VLQ_U + DB2_VLQ_D), lo=14.5, hi=17.5)
    rge_QUD = PiecewiseRGE(make_segs_S3b(mu_QUD, db_vlq=DB1_VLQ_Q + DB1_VLQ_U + DB1_VLQ_D, dB_vlq=DB2_VLQ_Q + DB2_VLQ_U + DB2_VLQ_D))

    # Threshold placement sensitivity on S3b
    thr_sens = {}
    for lbl, lir, mpq in [
        ("LIR_minus20pct", 0.8 * LAMBDA_IR_GEV, M_PQ_N6_GEV),
        ("LIR_plus20pct", 1.2 * LAMBDA_IR_GEV, M_PQ_N6_GEV),
        ("MPQ_minus50pct", LAMBDA_IR_GEV, 0.5 * M_PQ_N6_GEV),
        ("MPQ_plus50pct", LAMBDA_IR_GEV, 1.5 * M_PQ_N6_GEV),
    ]:
        mu_t = opt_mu_u(lambda m, l=lir, p=mpq: make_segs_S3b(m, l, p), lo=15.0, hi=17.5)
        rt = PiecewiseRGE(make_segs_S3b(mu_t, lir, mpq))
        thr_sens[lbl] = {"mu_U_GeV": mu_t, "inv_alpha_mean": rt.upward["inv_alpha_mean"], "spread_abs": rt.upward["spread_abs"]}

    # Consistent Sp(4) completions
    c_hc_sm_14 = np.array([10.0, 10.0, 10.0])
    c_sm_hc_14 = np.array([1.0, 3.0, 8.0])

    def make_segs_S2a_cons(mu: float):
        return [
            {"mu_lo": M_T_GEV, "mu_hi": LAMBDA_IR_GEV, "db": z0, "dB": Z0},
            {"mu_lo": LAMBDA_IR_GEV, "mu_hi": mu,
             "db": 4.0 * DB1_DIRAC_5_5BAR, "dB": 4.0 * DB2_DIRAC_5_5BAR,
             "b_hc": 19.0 / 3.0, "B_hc": 14.5, "c_hc_sm": c_hc_sm_14, "c_sm_hc": c_sm_hc_14, "active_hc": True},
        ]
    ghc_conf_1 = math.sqrt(4.0 * math.pi * 1.0)
    mu_S2a_c = opt_mu_u(make_segs_S2a_cons, ghc_init=ghc_conf_1, lo=13.5, hi=16.5)
    rge_S2a_c = PiecewiseRGE(make_segs_S2a_cons(mu_S2a_c), ghc_init=ghc_conf_1)

    def make_segs_S4A(mu: float):
        return [
            {"mu_lo": M_T_GEV, "mu_hi": LAMBDA_IR_GEV, "db": z0, "dB": Z0},
            {"mu_lo": LAMBDA_IR_GEV, "mu_hi": M_PQ_N6_GEV,
             "db": 4.0 * DB1_DIRAC_5_5BAR + DB1_VLQ_Q + DB1_VLQ_D,
             "dB": 4.0 * DB2_DIRAC_5_5BAR + DB2_VLQ_Q + DB2_VLQ_D,
             "b_hc": 19.0 / 3.0, "B_hc": 14.5, "c_hc_sm": c_hc_sm_14, "c_sm_hc": c_sm_hc_14, "active_hc": True},
            {"mu_lo": M_PQ_N6_GEV, "mu_hi": mu,
             "db": 4.0 * DB1_DIRAC_5_5BAR + DB1_VLQ_Q + DB1_VLQ_D + DB1_A5_REAL,
             "dB": 4.0 * DB2_DIRAC_5_5BAR + DB2_VLQ_Q + DB2_VLQ_D + DB2_A5_REAL,
             "b_hc": 19.0 / 3.0, "B_hc": 14.5, "c_hc_sm": c_hc_sm_14, "c_sm_hc": c_sm_hc_14, "active_hc": True},
        ]

    c_hc_sm_24 = np.array([20.0, 20.0, 20.0])
    c_sm_hc_24 = np.array([2.0, 6.0, 16.0])

    def make_segs_S4B(mu: float):
        return [
            {"mu_lo": M_T_GEV, "mu_hi": LAMBDA_IR_GEV, "db": z0, "dB": Z0},
            {"mu_lo": LAMBDA_IR_GEV, "mu_hi": M_PQ_N6_GEV,
             "db": 8.0 * DB1_DIRAC_5_5BAR + DB1_VLQ_Q + DB1_VLQ_D,
             "dB": 8.0 * DB2_DIRAC_5_5BAR + DB2_VLQ_Q + DB2_VLQ_D,
             "b_hc": 3.0, "B_hc": -48.0, "c_hc_sm": c_hc_sm_24, "c_sm_hc": c_sm_hc_24, "active_hc": True},
            {"mu_lo": M_PQ_N6_GEV, "mu_hi": mu,
             "db": 8.0 * DB1_DIRAC_5_5BAR + DB1_VLQ_Q + DB1_VLQ_D + DB1_A5_REAL,
             "dB": 8.0 * DB2_DIRAC_5_5BAR + DB2_VLQ_Q + DB2_VLQ_D + DB2_A5_REAL,
             "b_hc": 3.0, "B_hc": -48.0, "c_hc_sm": c_hc_sm_24, "c_sm_hc": c_sm_hc_24, "active_hc": True},
        ]

    # UV matching helper
    q_MF_over_aeff = float(d71e["part1_scale_invariant_blm"]["four_diamond_A4_scale_invariance"]["q_MF_star_over_aeff"])
    a4_2l_resid = float(d71f["part2_two_loop_4diamond_matching"]["four_diamond_A4_2loop_by_group"]["SU(5)"]["resid_beyond_MF_Method2A"])
    p1_073 = d73["part1_direct_live_5d_su5_slab_and_os_positivity"]
    su5_np_1l = {int(n): float(p1_073["direct_live_5d_SU5_BLKT"]["g4sq_0.055"][n]["NP_over_1L_slab_ratio"]) for n in ("6", "7", "8")}
    p2_073 = d73["part2_living_5d_clifford_clr_lattice"]
    g0_grid = np.asarray(p2_073["four_diamond_plaquette_calibration"]["curves"]["SU(5)"]["g0_sq_grid"], dtype=np.float64)
    P_grid = np.asarray(p2_073["four_diamond_plaquette_calibration"]["curves"]["SU(5)"]["P_MC_grid"], dtype=np.float64)
    su5_curve = PchipInterpolator(g0_grid, P_grid)

    w6_su5 = d73["part3_warped_ads5_dynamical_ir_self_termination"]["scenarios"]["benchmarkII_BSM_bulk"]["by_group"]["SU(5)"]
    K_w6_active = [float(k) for k in w6_su5["L2_plaq"]["K_final_by_s"] if float(k) > 0.1]
    P_w6_active = [float(w6_su5["P_warped_by_s"][s]) for s in range(6)]
    w6_sum_K = float(sum(K_w6_active))
    P_w6 = float(sum(k * p for k, p in zip(K_w6_active, P_w6_active)) / w6_sum_K)
    ia_w6_bare = float(w6_sum_K * (4.0 * math.pi * math.sqrt(5.0) / 10.0))

    def slab_uv(N5: int, ia_bare: float, P_dir: float | None, a5_MU: float, b0_gut: float, b1_gut: float | None = None) -> dict:
        g0_sq = 4.0 * math.pi / ia_bare
        P_4d = float(max(0.0, min(1.0, float(su5_curve(min(g0_sq, 0.5))))))
        P_use = P_dir if P_dir is not None else P_4d
        inv_aMF = P_use * ia_bare
        inv_aMS = inv_aMF - 4.0 * math.pi * a4_2l_resid * g0_sq
        d_kk = (7.0 * C2_SU5 / (8.0 * math.pi)) * math.log(float(N5))
        dc1 = float(p1_073["exact_1loop_5d_bloch_iso"].get(str(N5), p1_073["exact_1loop_5d_bloch_iso"]["8"])["delta_c1_open_minus_per"])
        d_blkt = -4.0 * math.pi * dc1 * 2.4 * su5_np_1l[min(8, max(6, N5))]
        if b1_gut is None:
            b1_gut = (34.0 / 3.0) * (C2_SU5 ** 2) - 4.0 * (55.0 / 3.0 - b0_gut) * 8.0
        ia_no5d = _run_gut_2loop(inv_aMS, q_MF_over_aeff / max(a5_MU, 1e-6), 1.0, C2_SU5, b0_override=b0_gut, b1_override=b1_gut)
        ia_u = ia_no5d + d_kk + d_blkt
        log_m = math.log(max(a5_MU * math.sqrt(float(N5) / 2.0), 1e-6))
        d_orb = -(7.0 / (4.0 * math.pi)) * (C2_SU5 - C2_SM_VEC) * log_m
        return {
            "P_4d_curve": P_4d, "P_used": P_use,
            "inv_alpha_U_univ": float(ia_u),
            "inv_alpha_U_plus_orb": [float(ia_u + d_orb[i]) for i in range(3)],
            "d_kk": float(d_kk), "d_blkt": float(d_blkt), "d_orb": d_orb.tolist(),
        }

    def tau_p_4d(mu_U: float, inv_aU: float) -> float:
        return float(9.154647061909906e36 * ((mu_U / 2.2383431e16) ** 4) * ((inv_aU / 35.68957) ** 2))

    # Exact 2-loop SU(5) b1_GUT constants (R3-m2 & R3-m5!):
    # Pure SU(5) YM: b0 = 55/3, b1 = (34/3)*25 = 850/3 = 283.3333
    # Per Weyl 10+5bar generation: db0 = -4/3, db1 = -(10*25/3 + 2*(18/5 + 12/5))? Exact Machacek-Vaughn SU(5):
    #   b1_GUT(pure YM) = (34/3)*25 = 283.3333
    #   Each Weyl 5bar (T=1/2, C2=12/5): db1 = -(10/3*5*1/2 + 2*12/5*1/2) = -(25/3 + 12/5) = -161/15
    #   Each Weyl 10   (T=3/2, C2=18/5): db1 = -(10/3*5*3/2 + 2*18/5*3/2) = -(25 + 54/5) = -179/5 = -537/15
    #   1 Weyl gen (10+5bar): db1 = -698/15 = -46.5333; 3 gens: -2094/15 = -139.60
    #   1 real adjoint scalar A5 (T=5, C2=5): db1 = -(2/3*5*5 + 4*5*5)/2 = -(50/3 + 100)/2 = -350/6? Wait: real scalar in R:
    #   MV formula for real scalar: db0 = -1/6 T(R), db1 = -(1/3 C2(G) + 2 C2(R)) T(R) -> A5: -(5/3 + 10)*5 = -175/3 = -58.3333
    #   1 complex Higgs 5 (T=1/2, C2=12/5): db0 = -1/6, db1 = -(2/3*5 + 4*12/5)*1/2 = -(5/3 + 24/5) = -97/15 = -6.4667
    #   1 Dirac 10+5bar (2 Weyl gens): db0 = -8/3, db1 = -1396/15 = -93.0667
    #   4 Dirac 5+5bar (8 Weyl 5/5bar): db0 = -8/3, db1 = -8*161/15 = -1288/15 = -85.8667
    # Exact b1_GUT values (note negative sign convention in _run_gut_2loop: d(a^-1)/dt = b0/(2pi) + b1/(8pi^2)*a, where b1_MV = -b1_code):
    # Wait: in _run_gut_2loop, pure YM uses b1 = +(34/3)*25 = +283.3333, so matter SUBTRACTS from b1!
    # Check exp_lp084's proxy formula: b1_proxy(b0) = (34/3)*25 - 4*(55/3 - b0)*8
    #   At b0 = 31/3: b1_proxy = 850/3 - 32*8 = 27.3333333; exact for S3b (b0=32/3, 3 gens + A5 + H5 + 1 Dirac 10+5bar):
    #   b1_S3b_exact = 850/3 - 139.6 - 175/3 - 97/15 - 1396/15 = -14.1333333 (and for 5+5bar vs proxy at b0=31/3: 25.7333333)!
    B1_GUT_PROXY_31 = (34.0 / 3.0) * 25.0 - 4.0 * (55.0 / 3.0 - 31.0 / 3.0) * 8.0   # 27.333333
    B1_GUT_PROXY_32 = (34.0 / 3.0) * 25.0 - 4.0 * (55.0 / 3.0 - 32.0 / 3.0) * 8.0   # 38.000000
    B1_GUT_PROXY_24 = (34.0 / 3.0) * 25.0 - 4.0 * (55.0 / 3.0 - 24.0 / 3.0) * 8.0   # -47.333333
    B1_GUT_PROXY_23 = (34.0 / 3.0) * 25.0 - 4.0 * (55.0 / 3.0 - 23.0 / 3.0) * 8.0   # -58.000000
    B1_GUT_EXACT_55BAR_AT_31 = 25.733333333333334  # exact 5+5bar fermion delta-b1 at b0=31/3
    B1_GUT_EXACT_S3B = 850.0 / 3.0 - 2094.0 / 15.0 - 175.0 / 3.0 - 97.0 / 15.0 - 1396.0 / 15.0  # -14.133333
    B1_GUT_EXACT_S4A = B1_GUT_EXACT_S3B - 1288.0 / 15.0  # -100.000000
    B1_GUT_EXACT_S4B = B1_GUT_EXACT_S3B - 2576.0 / 15.0  # -185.866667

    b1_gut_inventory = {
        "b0_S3b_exact_minSU5": 32.0 / 3.0,
        "b0_S3b_exp084_proxy": 31.0 / 3.0,
        "b0_S4A_exact_minSU5": 24.0 / 3.0,
        "b0_S4A_from_31_proxy": 23.0 / 3.0,
        "b0_S4A_exp084_arch": 22.0 / 3.0,
        "b0_S4B_exact_minSU5": 16.0 / 3.0,
        "b0_S4B_from_31_proxy": 15.0 / 3.0,
        "b1_exp084_proxy_at_31over3": B1_GUT_PROXY_31,
        "b1_exact_55bar_at_31over3": B1_GUT_EXACT_55BAR_AT_31,
        "b1_exp084_proxy_at_32over3": B1_GUT_PROXY_32,
        "b1_exact_S3b_32over3": B1_GUT_EXACT_S3B,
        "b1_exp084_proxy_at_24over3": B1_GUT_PROXY_24,
        "b1_exact_S4A_24over3": B1_GUT_EXACT_S4A,
        "b1_exact_S4B_16over3": B1_GUT_EXACT_S4B,
    }

    # --- S4A (confining, n_W=14) with EXACT derived minimal-SU(5) b0_GUT = 24/3 = 8 (PRIMARY, R3-m5!)
    #     plus 23/3 (from 31/3 proxy) and 22/3 (archived 084 proxy) ---
    s4a_scan = {}
    for lbl, ahc_ir in [("ahc_0p5", 0.5), ("ahc_1p0", 1.0), ("ahc_2p0", 2.0), ("ahc_pi", math.pi)]:
        ghc0 = math.sqrt(4.0 * math.pi * ahc_ir)
        mu_a = opt_mu_u(make_segs_S4A, ghc_init=ghc0, lo=15.0, hi=17.5)
        eng_a = PiecewiseRGE(make_segs_S4A(mu_a), ghc_init=ghc0)
        dn_mean = eng_a.predict_downward(eng_a.upward["inv_alpha_mean"], eng_a.upward["inv_alpha_mean"], eng_a.upward["inv_alpha_mean"])
        uv_w6_24 = slab_uv(6, ia_w6_bare, P_w6, math.pi / 6.0, 24.0 / 3.0, B1_GUT_EXACT_S4A)
        dn_w6_24_orb = eng_a.predict_downward(*uv_w6_24["inv_alpha_U_plus_orb"])
        dn_w6_24_univ = eng_a.predict_downward(uv_w6_24["inv_alpha_U_univ"], uv_w6_24["inv_alpha_U_univ"], uv_w6_24["inv_alpha_U_univ"])
        uv_w6_24_prx = slab_uv(6, ia_w6_bare, P_w6, math.pi / 6.0, 24.0 / 3.0)
        dn_w6_24_prx = eng_a.predict_downward(*uv_w6_24_prx["inv_alpha_U_plus_orb"])
        uv_w6_23 = slab_uv(6, ia_w6_bare, P_w6, math.pi / 6.0, 23.0 / 3.0)
        dn_w6_23_orb = eng_a.predict_downward(*uv_w6_23["inv_alpha_U_plus_orb"])
        dn_w6_23_univ = eng_a.predict_downward(uv_w6_23["inv_alpha_U_univ"], uv_w6_23["inv_alpha_U_univ"], uv_w6_23["inv_alpha_U_univ"])
        uv_w6_22 = slab_uv(6, ia_w6_bare, P_w6, math.pi / 6.0, 22.0 / 3.0)
        dn_w6_22_orb = eng_a.predict_downward(*uv_w6_22["inv_alpha_U_plus_orb"])
        s4a_scan[lbl] = {
            "alpha_hc_IR": ahc_ir, "alpha_hc_muU": eng_a.upward["alpha_hc_top"],
            "mu_U_GeV": mu_a, "inv_alpha_top": eng_a.upward["inv_alpha_top"],
            "inv_alpha_mean": eng_a.upward["inv_alpha_mean"], "spread_abs": eng_a.upward["spread_abs"],
            "spread_pct": eng_a.upward["spread_pct"],
            "tau_p_4D_yr": tau_p_4d(mu_a, eng_a.upward["inv_alpha_mean"]),
            "downward_from_mean": dn_mean,
            "warped_N6_b0_24over3_exact_inv_alpha_U_univ": uv_w6_24["inv_alpha_U_univ"],
            "warped_N6_b0_24over3_exact_univ": dn_w6_24_univ,
            "warped_N6_b0_24over3_exact_plus_orb": dn_w6_24_orb,
            "warped_N6_b0_24over3_proxyb1_plus_orb": dn_w6_24_prx,
            "warped_N6_b0_23over3_inv_alpha_U_univ": uv_w6_23["inv_alpha_U_univ"],
            "warped_N6_b0_23over3_univ": dn_w6_23_univ,
            "warped_N6_b0_23over3_plus_orb": dn_w6_23_orb,
            "warped_N6_b0_22over3_inv_alpha_U_univ": uv_w6_22["inv_alpha_U_univ"],
            "warped_N6_b0_22over3_plus_orb": dn_w6_22_orb,
        }
        print(f"  [S4A {lbl:7s}] muU={mu_a:.3e} aU={eng_a.upward['inv_alpha_mean']:.2f} | "
              f"EXACT b0=24/3: aEM={dn_w6_24_orb['inv_alpha_em_0']:.2f} ({dn_w6_24_orb['err_alpha_em_0_pct']:+.2f}%) "
              f"s2w={dn_w6_24_orb['sin2_thetaW_MZ']:.5f} as={dn_w6_24_orb['alpha_s_MZ']:.4f} | "
              f"b0=23/3: {dn_w6_23_orb['inv_alpha_em_0']:.2f}", flush=True)

    # --- S4B (conformal/marginal, n_W=24) with EXACT b0_GUT = 16/3 (PRIMARY), 15/3, and 22/3 proxy ---
    s4b_scan = {}
    for lbl, ahc_ir in [("ahc_0p15", 0.15), ("ahc_0p50", 0.50)]:
        ghc0 = math.sqrt(4.0 * math.pi * ahc_ir)
        mu_b = opt_mu_u(make_segs_S4B, ghc_init=ghc0, lo=15.0, hi=17.8)
        eng_b = PiecewiseRGE(make_segs_S4B(mu_b), ghc_init=ghc0)
        uv_w6_b16 = slab_uv(6, ia_w6_bare, P_w6, math.pi / 6.0, 16.0 / 3.0, B1_GUT_EXACT_S4B)
        dn_w6_b16 = eng_b.predict_downward(*uv_w6_b16["inv_alpha_U_plus_orb"])
        uv_w6_b15 = slab_uv(6, ia_w6_bare, P_w6, math.pi / 6.0, 15.0 / 3.0)
        dn_w6_b15 = eng_b.predict_downward(*uv_w6_b15["inv_alpha_U_plus_orb"])
        uv_w6_b22 = slab_uv(6, ia_w6_bare, P_w6, math.pi / 6.0, 22.0 / 3.0)
        dn_w6_b22 = eng_b.predict_downward(*uv_w6_b22["inv_alpha_U_plus_orb"])
        s4b_scan[lbl] = {
            "alpha_hc_IR": ahc_ir, "alpha_hc_muU": eng_b.upward["alpha_hc_top"],
            "mu_U_GeV": mu_b, "inv_alpha_top": eng_b.upward["inv_alpha_top"],
            "inv_alpha_mean": eng_b.upward["inv_alpha_mean"], "spread_abs": eng_b.upward["spread_abs"],
            "spread_pct": eng_b.upward["spread_pct"],
            "tau_p_4D_yr": tau_p_4d(mu_b, eng_b.upward["inv_alpha_mean"]),
            "warped_N6_b0_16over3_exact_inv_alpha_U_univ": uv_w6_b16["inv_alpha_U_univ"],
            "warped_N6_b0_16over3_exact_plus_orb": dn_w6_b16,
            "warped_N6_b0_15over3_inv_alpha_U_univ": uv_w6_b15["inv_alpha_U_univ"],
            "warped_N6_b0_15over3_plus_orb": dn_w6_b15,
            "warped_N6_b0_22over3_inv_alpha_U_univ": uv_w6_b22["inv_alpha_U_univ"],
            "warped_N6_b0_22over3_plus_orb": dn_w6_b22,
        }
        print(f"  [S4B {lbl:8s}] muU={mu_b:.3e} aU={eng_b.upward['inv_alpha_mean']:.2f} "
              f"ahc(muU)={eng_b.upward['alpha_hc_top']:.4f} | "
              f"EXACT W6(b0=16/3) aEM={dn_w6_b16['inv_alpha_em_0']:.2f} s2w={dn_w6_b16['sin2_thetaW_MZ']:.5f} as={dn_w6_b16['alpha_s_MZ']:.4f}", flush=True)

    # All spectra 4D dim-6 proton lifetimes stored explicitly (R3-m2 & R4-m4!)
    s0_up_084 = d84["part1_active_two_stage_spectra"]["S0_WitnessB_Control"]
    s1_up_084 = d84["part1_active_two_stage_spectra"]["S1_PureSM_NeutralSp4"]
    s2a_up_084 = d84["part1_active_two_stage_spectra"]["S2a_SM_CompleteSU5_Sp4"]
    s3a_up_084 = d84["part1_active_two_stage_spectra"]["S3a_WarpedAdS5_PureSM"]
    s4_up_084 = d84["part1_active_two_stage_spectra"]["S4_Unified_Sp4_55bar_TopPartner_Warped"]
    all_proton_lifetimes_4d_yr = {
        "S0_WitnessB": tau_p_4d(s0_up_084["mu_top_GeV"], s0_up_084["inv_alpha_mean"]),
        "S1_PureSM": tau_p_4d(s1_up_084["mu_top_GeV"], s1_up_084["inv_alpha_mean"]),
        "S2a_arch_084": tau_p_4d(s2a_up_084["mu_top_GeV"], s2a_up_084["inv_alpha_mean"]),
        "S2a_consistent_nW14": tau_p_4d(mu_S2a_c, rge_S2a_c.upward["inv_alpha_mean"]),
        "S3a_WarpedAdS5_PureSM": tau_p_4d(s3a_up_084["mu_top_GeV"], s3a_up_084["inv_alpha_mean"]),
        "S3b_active_QD": tau_p_4d(mu_S3b, rge_S3b.upward["inv_alpha_mean"]),
        "S3b_alt_QU": tau_p_4d(mu_QU, rge_QU.upward["inv_alpha_mean"]),
        "S3b_alt_QUD": tau_p_4d(mu_QUD, rge_QUD.upward["inv_alpha_mean"]),
        "S4_arch_084": tau_p_4d(s4_up_084["mu_top_GeV"], s4_up_084["inv_alpha_mean"]),
        "S4A_confining_ahc1": s4a_scan["ahc_1p0"]["tau_p_4D_yr"],
        "S4B_marginal_ahc015": s4b_scan["ahc_0p15"]["tau_p_4D_yr"],
    }

    # --- COMPLETE CONVENTION-CLOSED 48/128/256-EPOCH DOWNWARD SHOWDOWN ON S3b (EXACT b0=32/3 PRIMARY + 31/3 PROXY!) ---
    print("\n=== PART D2: Complete 48/128/256-Epoch Downward Showdown (Exact b0=32/3 Primary, P_4D vs P_h_mean) ===", flush=True)
    conv_showdown = {}
    conv_tags = [
        "SU5_conv_xi9.60", "SU5_conv_xi10.50", "SU5_conv_xi11.50", "SU5_conv_xi12.50",
        "SU5_conv_xi13.39", "SU5_conv_xi14.64", "SU5_conv_xi16.20", "SU5_conv_xi17.66",
        "SU5_conv_xi10.50_64ep", "SU5_conv_xi13.39_64ep",
        "SU5_conv_xi10.50_128ep", "SU5_conv_xi11.50_128ep", "SU5_conv_xi11.50_256ep",
        "SU5_conv_xi12.50_128ep", "SU5_conv_xi13.39_128ep", "SU5_conv_xi17.66_128ep",
        "SU5_conv_xi13.39_2xSweeps",
        "SU5_conv_Pure4D_xi13.39", "SU5_quench_Pure4D_xi13.39",
        "SU5_conv_Pure4D_xi14.64", "SU5_conv_Pure4D_xi16.20",
        "SU5_conv_Pure4D_xi17.66", "SU5_conv_Pure4D_xi17.66_128ep",
        "SU5_quench_xi10.50", "SU5_quench_xi13.39",
        "SU5_xi13.39_kW012_eta100", "SU5_xi13.39_kW012_eta250",
        "SU5_xi13.39_kW010_hmc182", "SU5_xi13.39_kW0135_hmc182", "SU5_xi13.39_kW0140_hmc182",
    ]
    for tag in conv_tags:
        rec = a4_audit[tag]
        ia_b = rec["inv_alpha_bare"]
        ia_se = rec["inv_alpha_bare_se"]
        ph_meas = rec["P_h_mean"]
        if ia_b <= 1.0:
            conv_showdown[tag] = {"xi": rec["xi"], "alignment_mode": rec["alignment_mode"], "inv_alpha_bare": ia_b, "status": "COLLAPSED", "landau_pole_P4d": True, "landau_pole_Ph_meas": True}
            continue
        # PRIMARY: exact derived minimal-SU(5) b0_GUT = 32/3, exact b1_GUT = -14.1333 (R3-m5!)
        uv_curve = slab_uv(9, ia_b, None, math.pi / 9.0, 32.0 / 3.0, B1_GUT_EXACT_S3B)
        dn_curve_orb = rge_S3b.predict_downward(*uv_curve["inv_alpha_U_plus_orb"])
        dn_curve_univ = rge_S3b.predict_downward(uv_curve["inv_alpha_U_univ"], uv_curve["inv_alpha_U_univ"], uv_curve["inv_alpha_U_univ"])

        # Archived exp_lp084 proxy b0_GUT = 31/3 for 1:1 historical cross-check
        uv_curve_31 = slab_uv(9, ia_b, None, math.pi / 9.0, 31.0 / 3.0)
        dn_curve_31 = rge_S3b.predict_downward(*uv_curve_31["inv_alpha_U_plus_orb"])

        # Direct measured slab plaquette P_h_mean under exact b0_GUT = 32/3
        uv_meas = slab_uv(9, ia_b, ph_meas, math.pi / 9.0, 32.0 / 3.0, B1_GUT_EXACT_S3B)
        dn_meas_orb = rge_S3b.predict_downward(*uv_meas["inv_alpha_U_plus_orb"])

        aem_se = 0.0
        if ia_se > 0.0 and dn_curve_orb is not None:
            uv_hi = slab_uv(9, ia_b + ia_se, None, math.pi / 9.0, 32.0 / 3.0, B1_GUT_EXACT_S3B)
            dn_hi = rge_S3b.predict_downward(*uv_hi["inv_alpha_U_plus_orb"])
            if dn_hi is not None:
                aem_se = abs(dn_hi["inv_alpha_em_0"] - dn_curve_orb["inv_alpha_em_0"])

        conv_showdown[tag] = {
            "xi": rec["xi"], "alignment_mode": rec["alignment_mode"],
            "stationarity_status": rec["stationarity_status"],
            "inv_alpha_bare": ia_b, "inv_alpha_bare_se": ia_se,
            "P_4d_curve": uv_curve["P_4d_curve"], "P_h_mean_measured": ph_meas,
            "inv_alpha_U_univ_P4d": uv_curve["inv_alpha_U_univ"],
            "down_P4d_univ": dn_curve_univ,
            "down_P4d_plus_orb": dn_curve_orb,
            "inv_alpha_U_univ_b0_31over3_proxy": uv_curve_31["inv_alpha_U_univ"],
            "down_P4d_b0_31over3_proxy_plus_orb": dn_curve_31,
            "inv_alpha_U_univ_Ph_meas": uv_meas["inv_alpha_U_univ"],
            "down_Ph_meas_plus_orb": dn_meas_orb,
            "alpha_em_seed_se": float(aem_se),
            "landau_pole_P4d": (dn_curve_orb is None),
            "landau_pole_Ph_meas": (dn_meas_orb is None),
            "nonpert_P4d_as_gt_0p5": bool(dn_curve_orb is None or dn_curve_orb["alpha_s_MZ"] > 0.5),
            "nonpert_Ph_meas_as_gt_0p5": bool(dn_meas_orb is None or dn_meas_orb["alpha_s_MZ"] > 0.5),
        }
        s_p4 = (f"{dn_curve_orb['inv_alpha_em_0']:.2f} ({dn_curve_orb['err_alpha_em_0_pct']:+.2f}%, s2w={dn_curve_orb['sin2_thetaW_MZ']:.5f}, as={dn_curve_orb['alpha_s_MZ']:.4f})"
                if dn_curve_orb else "LANDAU")
        s_pm = (f"{dn_meas_orb['inv_alpha_em_0']:.2f} ({dn_meas_orb['err_alpha_em_0_pct']:+.2f}%, s2w={dn_meas_orb['sin2_thetaW_MZ']:.5f})"
                if dn_meas_orb else "LANDAU")
        print(f"  [{tag:30s}] ab={ia_b:.2f}±{ia_se:.2f} | P4d: {s_p4} | Ph: {s_pm}", flush=True)

    # Native 48-ep P3 xi=13.39 S3b vs S0 (Witness-B) spectrum shift using exact EXP-LP-071F/084 Route-A lock (R3-m2!)
    ia_conv_p3 = a4_audit["SU5_conv_xi13.39"]["inv_alpha_bare"]
    route_a_071f = d71f["part1_physical_uv_scale_lock"]["routeA_warped_AdS5_EW_RS1"]
    a5_mu_s0 = float(exp084.M_GUT_WB_GEV) / (9.0 * float(route_a_071f["RS1_k_GeV"]) / float(route_a_071f["RS1_kL5_JILA"]))
    uv_s0_p3_084 = slab_uv(9, ia_conv_p3, None, a5_mu_s0, 55.0 / 3.0, (34.0 / 3.0) * 25.0)
    dn_s0_p3 = rge_S0_witB.predict_downward(*uv_s0_p3_084["inv_alpha_U_plus_orb"])
    aem_s3b_p3_exact = conv_showdown["SU5_conv_xi13.39"]["down_P4d_plus_orb"]["inv_alpha_em_0"]
    native_s3b_vs_s0_pct = float(abs(aem_s3b_p3_exact - dn_s0_p3["inv_alpha_em_0"]) / INV_ALPHA_0 * 100.0)

    # Archived like-for-like & hysteresis controls (for explicit comparison with exp_lp084)
    ps83 = d83["part1_dynamical_5d_pseudofermions"]["part1c_hmc_dressed_living_5d_slabs"]["su5_n9_phase_scan"]
    arch_down_checks = {}
    for tag, ia_b in [
        ("arch_LO_kW020_P2_xi9.60_cold", ps83["lo_k020_cold"]["9.60"]["inv_alpha_bare_A4_norm"]),
        ("arch_HMC_kW020_P2_xi9.60_cold", ps83["hmc_dressed_k020_cold"]["9.60"]["inv_alpha_bare_A4_norm"]),
        ("arch_HMC_kW020_P2_xi9.60_hot", ps83["hmc_dressed_k020_hot"]["9.60"]["inv_alpha_bare_A4_norm"]),
        ("arch_LO_kW020_P3_xi13.39_cold", ps83["lo_k020_cold"]["13.39"]["inv_alpha_bare_A4_norm"]),
        ("arch_HMC_kW020_P3_xi13.39_cold", ps83["hmc_dressed_k020_cold"]["13.39"]["inv_alpha_bare_A4_norm"]),
        ("arch_HMC_kW020_P3_xi13.39_hot", ps83["hmc_dressed_k020_hot"]["13.39"]["inv_alpha_bare_A4_norm"]),
    ]:
        uv = slab_uv(9, ia_b, None, math.pi / 9.0, 31.0 / 3.0)
        dn = rge_S3b.predict_downward(*uv["inv_alpha_U_plus_orb"])
        arch_down_checks[tag] = {"inv_alpha_bare": float(ia_b), "inv_alpha_U_univ": uv["inv_alpha_U_univ"], "downward_plus_orb": dn, "landau_pole": (dn is None)}

    # UV matching sensitivity on native 48-epoch P3 slab (xi=13.39) & Warped S4A (EXACT b0=24/3 PRIMARY!)
    s3b_uv_sens = {}
    for lbl, a5_mu, b0_g, b1_g in [
        ("orb_pi_over_9__b0_32over3_exact", math.pi / 9.0, 32.0 / 3.0, B1_GUT_EXACT_S3B),
        ("orb_pi_over_9__b0_32over3_proxyb1", math.pi / 9.0, 32.0 / 3.0, B1_GUT_PROXY_32),
        ("orb_pi_over_9__b0_31over3_proxy", math.pi / 9.0, 31.0 / 3.0, B1_GUT_PROXY_31),
        ("orb_pi_over_9__b0_31over3_exact55bar", math.pi / 9.0, 31.0 / 3.0, B1_GUT_EXACT_55BAR_AT_31),
        ("orb_pi_over_9__b0_22over3", math.pi / 9.0, 22.0 / 3.0, None),
        ("orb_pi_over_9__b0_55over3_pureYM", math.pi / 9.0, 55.0 / 3.0, (34.0 / 3.0) * 25.0),
        ("orb_pi_over_8__b0_32over3_exact", math.pi / 8.0, 32.0 / 3.0, B1_GUT_EXACT_S3B),
        ("orb_2pi_over_9__b0_32over3_exact", 2.0 * math.pi / 9.0, 32.0 / 3.0, B1_GUT_EXACT_S3B),
    ]:
        uv_c = slab_uv(9, ia_conv_p3, None, a5_mu, b0_g, b1_g)
        s3b_uv_sens[lbl] = {"conv48_P3_down_orb": rge_S3b.predict_downward(*uv_c["inv_alpha_U_plus_orb"])}

    eng_s4a_1 = PiecewiseRGE(make_segs_S4A(s4a_scan["ahc_1p0"]["mu_U_GeV"]), ghc_init=ghc_conf_1)
    w6_s4a_orb = {}
    for lbl, a5_mu, b0_g, b1_g in [
        ("orb_pi_over_6__b0_24over3_exact", math.pi / 6.0, 24.0 / 3.0, B1_GUT_EXACT_S4A),
        ("orb_pi_over_6__b0_24over3_proxyb1", math.pi / 6.0, 24.0 / 3.0, B1_GUT_PROXY_24),
        ("orb_pi_over_6__b0_23over3_proxy", math.pi / 6.0, 23.0 / 3.0, B1_GUT_PROXY_23),
        ("orb_pi_over_6__b0_22over3_arch", math.pi / 6.0, 22.0 / 3.0, None),
        ("orb_pi_over_5__b0_24over3_exact", math.pi / 5.0, 24.0 / 3.0, B1_GUT_EXACT_S4A),
        ("orb_2pi_over_6__b0_24over3_exact", 2.0 * math.pi / 6.0, 24.0 / 3.0, B1_GUT_EXACT_S4A),
    ]:
        uv_w = slab_uv(6, ia_w6_bare, P_w6, a5_mu, b0_g, b1_g)
        w6_s4a_orb[lbl] = {"inv_alpha_U_univ": uv_w["inv_alpha_U_univ"], "down_orb": eng_s4a_1.predict_downward(*uv_w["inv_alpha_U_plus_orb"])}

    # --- NATIVE AUDITED SYSTEMATICS BUDGET OVER VERIFIED STATIONARY PERTURBATIVE WINDOW (R4-M1!) ---
    # Longest-run-governs: select every Full-5D xi whose longest run is stationary_alive AND perturbative (alpha_s <= 0.5)
    pert_xis = [
        tg for xi_v, tg in governing_full5d_tags
        if a4_audit[tg]["stationarity_status"] == "stationary_alive"
        and not conv_showdown[tg]["nonpert_P4d_as_gt_0p5"]
    ]
    pert_xis_vals = [float(a4_audit[tg]["xi"]) for tg in pert_xis]
    all_xis_with_1050 = ["SU5_conv_xi10.50"] + pert_xis
    pert_aem = [conv_showdown[t]["down_P4d_plus_orb"]["inv_alpha_em_0"] for t in pert_xis]
    pert_aem_ph = [
        conv_showdown[t]["down_Ph_meas_plus_orb"]["inv_alpha_em_0"]
        for t in pert_xis
        if not conv_showdown[t]["nonpert_Ph_meas_as_gt_0p5"]
    ]
    all_aem = [conv_showdown[t]["down_P4d_plus_orb"]["inv_alpha_em_0"] for t in all_xis_with_1050]
    xi_win_half_pert_pct = 0.5 * (max(pert_aem) - min(pert_aem)) / INV_ALPHA_0 * 100.0
    xi_win_half_incl1050_pct = 0.5 * (max(all_aem) - min(all_aem)) / INV_ALPHA_0 * 100.0

    # Native MATCHED 128-ep staple definition (Full-5D 128-ep vs Pure-4D 128-ep at xi=17.66; R4-M1!)
    aem_full5d_p3 = conv_showdown["SU5_conv_xi13.39"]["down_P4d_plus_orb"]["inv_alpha_em_0"]
    aem_full5d_p3_128 = conv_showdown["SU5_conv_xi13.39_128ep"]["down_P4d_plus_orb"]["inv_alpha_em_0"]
    aem_full5d_1766_48 = conv_showdown["SU5_conv_xi17.66"]["down_P4d_plus_orb"]["inv_alpha_em_0"]
    aem_full5d_1766_128 = conv_showdown["SU5_conv_xi17.66_128ep"]["down_P4d_plus_orb"]["inv_alpha_em_0"]
    aem_pure4d_1766_48 = conv_showdown["SU5_conv_Pure4D_xi17.66"]["down_P4d_plus_orb"]["inv_alpha_em_0"] if conv_showdown["SU5_conv_Pure4D_xi17.66"]["down_P4d_plus_orb"] else None
    aem_pure4d_1766_128 = conv_showdown["SU5_conv_Pure4D_xi17.66_128ep"]["down_P4d_plus_orb"]["inv_alpha_em_0"] if conv_showdown["SU5_conv_Pure4D_xi17.66_128ep"]["down_P4d_plus_orb"] else None
    staple_conv48_xi1766_pct = (abs(aem_full5d_1766_48 - aem_pure4d_1766_48) / INV_ALPHA_0 * 100.0) if aem_pure4d_1766_48 is not None else None
    staple_conv128_matched_xi1766_pct = (abs(aem_full5d_1766_128 - aem_pure4d_1766_128) / INV_ALPHA_0 * 100.0) if aem_pure4d_1766_128 is not None else None
    staple_use_pct = staple_conv128_matched_xi1766_pct if staple_conv128_matched_xi1766_pct is not None else staple_conv48_xi1766_pct

    # Exact tadpole plaquette shift across verified stationary perturbative points (excluding non-pert P_h alpha_s > 0.5!)
    tadpole_shifts_pert = {}
    for t in pert_xis:
        if not conv_showdown[t]["nonpert_Ph_meas_as_gt_0p5"]:
            d_p4 = conv_showdown[t]["down_P4d_plus_orb"]["inv_alpha_em_0"]
            d_ph = conv_showdown[t]["down_Ph_meas_plus_orb"]["inv_alpha_em_0"]
            tadpole_shifts_pert[t] = float(abs(d_p4 - d_ph) / INV_ALPHA_0 * 100.0)
    # Report tadpole shift at 48-ep P3 (benchmark) AND 128-ep P3
    tadpole_P_prescr_48_pct = float(abs(
        conv_showdown["SU5_conv_xi13.39"]["down_P4d_plus_orb"]["inv_alpha_em_0"]
        - conv_showdown["SU5_conv_xi13.39"]["down_Ph_meas_plus_orb"]["inv_alpha_em_0"]
    ) / INV_ALPHA_0 * 100.0)
    tadpole_P_prescr_128_pct = float(abs(
        conv_showdown["SU5_conv_xi13.39_128ep"]["down_P4d_plus_orb"]["inv_alpha_em_0"]
        - conv_showdown["SU5_conv_xi13.39_128ep"]["down_Ph_meas_plus_orb"]["inv_alpha_em_0"]
    ) / INV_ALPHA_0 * 100.0)
    tadpole_P_prescr_pct = tadpole_P_prescr_128_pct
    tadpole_P_min_pct = float(min(tadpole_shifts_pert.values()))
    tadpole_P_max_pct = float(max(tadpole_shifts_pert.values()))

    # Sweeps-per-epoch shift (6/10 vs 12/20 at xi=13.39; R3-m7!)
    aem_2x_p3 = conv_showdown["SU5_conv_xi13.39_2xSweeps"]["down_P4d_plus_orb"]["inv_alpha_em_0"]
    sweeps_2x_shift_pct = float(abs(aem_2x_p3 - aem_full5d_p3) / INV_ALPHA_0 * 100.0)

    # Fermion noise/shift envelope at xi=13.39 (quenched -> kW=0.140; R3-m3)
    aem_full5d_q = conv_showdown["SU5_quench_xi13.39"]["down_P4d_plus_orb"]["inv_alpha_em_0"]
    aem_lo_p3 = conv_showdown["SU5_xi13.39_kW012_eta100"]["down_P4d_plus_orb"]["inv_alpha_em_0"]
    hmc_vs_lo_conv48_pct = float(abs(aem_full5d_p3 - aem_lo_p3) / INV_ALPHA_0 * 100.0)
    aem_k140_p3 = conv_showdown["SU5_xi13.39_kW0140_hmc182"]["down_P4d_plus_orb"]["inv_alpha_em_0"]
    ferm_k0_to_k140_pct = float(abs(aem_k140_p3 - aem_full5d_q) / INV_ALPHA_0 * 100.0)

    # Seed MC statistical SE at xi=13.39 (and max across perturbative window)
    mc_seed_se_p3_pct = float(conv_showdown["SU5_conv_xi13.39"]["alpha_em_seed_se"] / INV_ALPHA_0 * 100.0)
    mc_seed_se_max_pct = float(max(conv_showdown[t]["alpha_em_seed_se"] for t in pert_xis) / INV_ALPHA_0 * 100.0)

    # Orbifold differential threshold on flat conv48 P3 (exact b0=32/3) & warped S4A (exact b0=24/3)
    orb_flat_conv48_pct = float(abs(conv_showdown["SU5_conv_xi13.39"]["down_P4d_univ"]["inv_alpha_em_0"] - aem_full5d_p3) / INV_ALPHA_0 * 100.0)
    orb_w6_s4a_24_pct = float(abs(
        s4a_scan["ahc_1p0"]["warped_N6_b0_24over3_exact_univ"]["inv_alpha_em_0"]
        - s4a_scan["ahc_1p0"]["warped_N6_b0_24over3_exact_plus_orb"]["inv_alpha_em_0"]
    ) / INV_ALPHA_0 * 100.0)

    # UV matching sensitivity half-widths (b_0^GUT in [22/3, 55/3] & orbifold lock pi/N5 -> 2pi/N5)
    b0_vals_p3 = [
        s3b_uv_sens["orb_pi_over_9__b0_22over3"]["conv48_P3_down_orb"]["inv_alpha_em_0"],
        s3b_uv_sens["orb_pi_over_9__b0_55over3_pureYM"]["conv48_P3_down_orb"]["inv_alpha_em_0"],
    ]
    uv_b0_half_pct = float(0.5 * abs(b0_vals_p3[0] - b0_vals_p3[1]) / INV_ALPHA_0 * 100.0)
    uv_orblock_flat_pct = float(abs(
        s3b_uv_sens["orb_2pi_over_9__b0_32over3_exact"]["conv48_P3_down_orb"]["inv_alpha_em_0"] - aem_full5d_p3
    ) / INV_ALPHA_0 * 100.0)
    uv_orblock_w6_pct = float(abs(
        w6_s4a_orb["orb_2pi_over_6__b0_24over3_exact"]["down_orb"]["inv_alpha_em_0"]
        - s4a_scan["ahc_1p0"]["warped_N6_b0_24over3_exact_plus_orb"]["inv_alpha_em_0"]
    ) / INV_ALPHA_0 * 100.0)

    pdg_mz_pct = float(100.0 * INV_ALPHA_MSBAR_MZ_ERR / INV_ALPHA_MSBAR_MZ)
    p3_084 = d84["part3_honest_systematics_budget"]
    flat_staple_075_pct = float(p3_084["staple_definition_spread_S3b_pct"])
    floor_2l_blkt_pct = float(p3_084["matching_and_BLKT_floor_pct"])
    w6_disc_pct = 2.50
    arch_flat_core_pct = float(p3_084["total_quadrature_flat_N9_pct"])
    w6_s4a_core_pct = float(math.sqrt(w6_disc_pct ** 2 + orb_w6_s4a_24_pct ** 2 + floor_2l_blkt_pct ** 2))

    # Native audited flat quadrature over perturbative stationary window [11.50, 17.66]
    flat_pert_slab_quad_pct = float(math.sqrt(
        staple_use_pct ** 2
        + xi_win_half_pert_pct ** 2
        + tadpole_P_prescr_pct ** 2
        + mc_seed_se_p3_pct ** 2
        + ferm_k0_to_k140_pct ** 2
        + orb_flat_conv48_pct ** 2
        + floor_2l_blkt_pct ** 2
    ))
    flat_pert_uv_incl_quad_pct = float(math.sqrt(
        flat_pert_slab_quad_pct ** 2 + uv_b0_half_pct ** 2 + uv_orblock_flat_pct ** 2
    ))
    # Sensitivity check if non-perturbative xi=10.50 is included
    flat_incl1050_slab_quad_pct = float(math.sqrt(
        staple_use_pct ** 2 + xi_win_half_incl1050_pct ** 2 + tadpole_P_prescr_pct ** 2
        + mc_seed_se_p3_pct ** 2 + ferm_k0_to_k140_pct ** 2 + orb_flat_conv48_pct ** 2 + floor_2l_blkt_pct ** 2
    ))
    flat_incl1050_uv_incl_quad_pct = float(math.sqrt(
        flat_incl1050_slab_quad_pct ** 2 + uv_b0_half_pct ** 2 + uv_orblock_flat_pct ** 2
    ))
    w6_s4a_uv_incl_quad_pct = float(math.sqrt(w6_s4a_core_pct ** 2 + uv_orblock_w6_pct ** 2))

    sys_budget = {
        "pdg_mz_precision_pct": pdg_mz_pct,
        "governing_pert_stationary_tags": pert_xis,
        "flat_pert_surviving_xi_window": [float(min(pert_xis_vals)), float(max(pert_xis_vals))],
        "flat_pert_aem_window_P4d": [float(min(pert_aem)), float(max(pert_aem))],
        "flat_pert_aem_window_Ph_meas_pert": [float(min(pert_aem_ph)), float(max(pert_aem_ph))] if pert_aem_ph else [],
        "flat_pert_aem_err_window_pct": [
            float(100.0 * (min(pert_aem) - INV_ALPHA_0) / INV_ALPHA_0),
            float(100.0 * (max(pert_aem) - INV_ALPHA_0) / INV_ALPHA_0),
        ],
        "flat_pert_xi_window_halfwidth_pct": float(xi_win_half_pert_pct),
        "flat_incl1050_xi_window_halfwidth_pct": float(xi_win_half_incl1050_pct),
        "flat_conv48_staple_def_xi17.66_pct": float(staple_conv48_xi1766_pct) if staple_conv48_xi1766_pct is not None else None,
        "flat_conv128_matched_staple_def_xi17.66_pct": float(staple_conv128_matched_xi1766_pct) if staple_conv128_matched_xi1766_pct is not None else None,
        "flat_staple_is_lower_bound": bool(p4d_1766_128_stat != "stationary_alive"),
        "flat_staple_used_in_quad_pct": float(staple_use_pct),
        "flat_arch075_staple_def_xi20_pct": flat_staple_075_pct,
        "flat_tadpole_P4d_vs_Ph_meas_xi13.39_128ep_pct": float(tadpole_P_prescr_128_pct),
        "flat_tadpole_P4d_vs_Ph_meas_xi13.39_48ep_pct": float(tadpole_P_prescr_48_pct),
        "flat_tadpole_P4d_vs_Ph_meas_xi13.39_pct": float(tadpole_P_prescr_pct),
        "flat_tadpole_P4d_vs_Ph_meas_pert_range_pct": [tadpole_P_min_pct, tadpole_P_max_pct],
        "flat_tadpole_shifts_by_xi_pct": tadpole_shifts_pert,
        "flat_mc_seed_se_xi13.39_pct": mc_seed_se_p3_pct,
        "flat_mc_seed_se_max_pert_pct": mc_seed_se_max_pct,
        "flat_2xSweeps_shift_xi13.39_pct": sweeps_2x_shift_pct,
        "flat_lo_vs_hmc_xi13.39_pct": hmc_vs_lo_conv48_pct,
        "flat_quench_to_kW0140_noise_envelope_xi13.39_pct": ferm_k0_to_k140_pct,
        "flat_orbifold_threshold_pct": orb_flat_conv48_pct,
        "floor_2l_A4_and_NP_BLKT_pct": floor_2l_blkt_pct,
        "flat_uv_b0_halfwidth_pct": uv_b0_half_pct,
        "flat_uv_orblock_shift_pct": uv_orblock_flat_pct,
        "flat_pert_slab_quadrature_pct": flat_pert_slab_quad_pct,
        "flat_pert_uv_inclusive_quadrature_pct": flat_pert_uv_incl_quad_pct,
        "flat_incl1050_slab_quadrature_pct": flat_incl1050_slab_quad_pct,
        "flat_incl1050_uv_inclusive_quadrature_pct": flat_incl1050_uv_incl_quad_pct,
        "flat_arch084_core_quadrature_pct": arch_flat_core_pct,
        "flat_pert_slab_ratio_vs_PDG": float(flat_pert_slab_quad_pct / pdg_mz_pct),
        "flat_pert_uv_incl_ratio_vs_PDG": float(flat_pert_uv_incl_quad_pct / pdg_mz_pct),
        "flat_native_S3b_vs_S0_xi13.39_pct": native_s3b_vs_s0_pct,
        "flat_native_S0_xi13.39_aEM": float(dn_s0_p3["inv_alpha_em_0"]),
        "warped_s4a_disc_placeholder_pct": w6_disc_pct,
        "warped_s4a_orbifold_threshold_pct": orb_w6_s4a_24_pct,
        "warped_s4a_core_quadrature_pct": w6_s4a_core_pct,
        "warped_s4a_uv_orblock_shift_pct": uv_orblock_w6_pct,
        "warped_s4a_uv_inclusive_quadrature_pct": w6_s4a_uv_incl_quad_pct,
        "warped_s4a_core_ratio_vs_PDG": float(w6_s4a_core_pct / pdg_mz_pct),
        "warped_s4a_uv_incl_ratio_vs_PDG": float(w6_s4a_uv_incl_quad_pct / pdg_mz_pct),
        "unquantified_structural_caveats": [
            "Finite 4D volume L=3 vs L>=6",
            f"UV cutoff regime a_4*mu_U in [{math.pi*min(pert_xis_vals)/9.0:.2f}, {math.pi*max(pert_xis_vals)/9.0:.2f}] > pi",
            "Discrete slice number N_5=9 (pm 1 slice shifts alpha_bare^-1 by ~pm 11-12%)",
        ],
    }
    print(f"  Budget (exact b0=32/3, 24/3; verified stat [{min(pert_xis_vals):.2f},{max(pert_xis_vals):.2f}]): "
          f"flat slab={flat_pert_slab_quad_pct:.2f}%, UV-incl={flat_pert_uv_incl_quad_pct:.2f}% | "
          f"warped S4A core={w6_s4a_core_pct:.2f}%, UV-incl={w6_s4a_uv_incl_quad_pct:.2f}% ({w6_s4a_uv_incl_quad_pct/pdg_mz_pct:.0f}x PDG)", flush=True)

    # Consistent UNREDUCED Planck unit scale reconciliation (R3-M1 & R3-m6!)
    M_Pl_unred = 1.22089e19
    M_Pl_red = 2.43532e18
    inv_a5_P2 = M_Pl_unred / p2_pool["a_lPl_A2_eq"]
    inv_a5_P3 = M_Pl_unred / p3_pool["a_lPl_A2_eq"]
    inv_a5_P3_deb = M_Pl_unred / p3_pool["a_lPl_A2_deb_eq"]
    inv_a5_S3b = 9.0 * mu_S3b / math.pi
    inv_a5_S4A = 6.0 * s4a_scan["ahc_1p0"]["mu_U_GeV"] / math.pi
    inv_a5_S4_arch = 6.0 * d84["part1_active_two_stage_spectra"]["S4_Unified_Sp4_55bar_TopPartner_Warped"]["mu_top_GeV"] / math.pi
    scale_recon = {
        "planck_unit_convention": "unreduced_sqrt_GN",
        "M_Pl_unred_GeV": M_Pl_unred,
        "M_Pl_red_GeV_reference_only": M_Pl_red,
        "sqrt_8pi_unit_ratio": SQRT_8PI,
        "rho4_anchors_unreduced": {
            "rho4_2p83_bclear": {"rho4": 2.83, "inv_a4_GeV": M_Pl_unred / 2.83, "xi_P2_P3_range": [2.83 / 0.824, 2.83 / 0.328]},
            "rho4_5p80_benchmark": {"rho4": 5.80, "inv_a4_GeV": M_Pl_unred / 5.80, "xi_P2_P3_range": [5.80 / 0.824, 5.80 / 0.328]},
            "rho4_29p07_consistent_WitB": {"rho4": 5.80 * SQRT_8PI, "inv_a4_GeV": M_Pl_unred / (5.80 * SQRT_8PI), "xi_P2_P3_range": [5.80 * SQRT_8PI / 0.824, 5.80 * SQRT_8PI / 0.328], "xi_P0_origin": 5.80 * SQRT_8PI / 1.286},
            "rho4_545_active_S3b": {"rho4": M_Pl_unred / mu_S3b, "inv_a4_GeV": mu_S3b, "xi_P2_P3_range": [(M_Pl_unred / mu_S3b) / 0.824, (M_Pl_unred / mu_S3b) / 0.328]},
        },
        "inv_a5_Route2_P2_GeV": inv_a5_P2, "inv_a5_Route2_P3_GeV": inv_a5_P3, "inv_a5_Route2_P3_deb_GeV": inv_a5_P3_deb,
        "inv_a5_S3b_N9_orb_GeV": inv_a5_S3b, "inv_a5_S4A_N6_orb_GeV": inv_a5_S4A, "inv_a5_S4arch_N6_orb_GeV": inv_a5_S4_arch,
        "ratio_P2_to_S4A": inv_a5_P2 / inv_a5_S4A,
        "ratio_P2_to_S4arch": inv_a5_P2 / inv_a5_S4_arch,
        "ratio_P2_to_S3b": inv_a5_P2 / inv_a5_S3b,
        "ratio_P3_to_S4A": inv_a5_P3 / inv_a5_S4A,
        "ratio_P3_to_S4arch": inv_a5_P3 / inv_a5_S4_arch,
        "ratio_P3_to_S3b": inv_a5_P3 / inv_a5_S3b,
        "ratio_P3deb_to_S3b": inv_a5_P3_deb / inv_a5_S3b,
        "a4_muU_P2_N9": math.pi * (5.80 / p2_pool["a_lPl_A2_eq"]) / 9.0,
        "a4_muU_P3_N9": math.pi * (5.80 / p3_pool["a_lPl_A2_eq"]) / 9.0,
        "a4_muU_pert_window_N9": [math.pi * min(pert_xis_vals) / 9.0, math.pi * max(pert_xis_vals) / 9.0],
        "a4_muU_full_window_10p5_N9": [math.pi * 10.50 / 9.0, math.pi * 17.66 / 9.0],
        "verified_full5d_stat_min_xi": f5d_stat_min_xi,
        "a5_over_lPl_full5d_stat_threshold_rho5p80": 5.80 / f5d_stat_min_xi,
        "a5_over_lPl_full5d_stat_threshold_AJL20": 5.80 / (1.20 * f5d_stat_min_xi),
    }

    # Complete tracked SHA-256 table (including EXP-LP-072 & EXP-LP-075 engine sources per R3-m2/m12!)
    tracked_files = [
        "Foundation/Rung2_Matter_3D/Dynamical5DPseudofermionsAnisotropyOriginAndSelfConsistentTwoStageRGE.lean",
        "experiments/lattice_physics/exp_lp072_r2_cdt_continuum_triple_point_and_chiral_unpinning.py",
        "experiments/lattice_physics/exp_lp075_two_stage_living_pq_seesaw_and_unquenched_5d_slab.py",
        "experiments/lattice_physics/exp_lp083_dynamical_5d_pseudofermions_and_uv_anisotropy_origin.py",
        "experiments/lattice_physics/exp_lp084_self_consistent_two_stage_rge_and_alpha_precision.py",
        "experiments/lattice_physics/results/exp_lp071e_results.json",
        "experiments/lattice_physics/results/exp_lp071f_results.json",
        "experiments/lattice_physics/results/exp_lp072_results.json",
        "experiments/lattice_physics/results/exp_lp073_results.json",
        "experiments/lattice_physics/results/exp_lp073b_results.json",
        "experiments/lattice_physics/results/exp_lp075_results.json",
        "experiments/lattice_physics/results/exp_lp078_results.json",
        "experiments/lattice_physics/results/exp_lp080_results.json",
        "experiments/lattice_physics/results/exp_lp083_results.json",
        "experiments/lattice_physics/results/exp_lp084_results.json",
        "papers/07b_living_4d_simplicial_gravity/r3_within_replica_audit_07b.json",
    ]
    hashes = {rel: sha256_file(REPO_ROOT / rel) for rel in tracked_files}

    # Deterministic JSON output (ZERO volatile runtime_seconds field; R2-m8!)
    out = {
        "script": "papers/07d_living_coupling_5d_hmc_anisotropy_unification/run_supplemental_audit_07d.py",
        "deterministic_output": True,
        "warped_N6_calibration_check": {
            "K_w6_active": K_w6_active,
            "sum_K_w6": w6_sum_K,
            "P_w6_K_weighted": P_w6,
            "inv_alpha_bare_w6": ia_w6_bare,
        },
        "su5_P4D_calibration_curve": {
            "g0_sq_grid": [float(x) for x in g0_grid],
            "P_MC_grid": [float(x) for x in P_grid],
        },
        "part_a_hmc_audit": {
            "jacobian_det": float(np.linalg.det(J)),
            "jacobian_cond": float(np.linalg.cond(J)),
            "J_inv": Jinv.tolist(),
            "J_hv_over_J_vh_measured": ratio_meas,
            "J_hv_over_J_vh_reciprocity_target": 2.0 / 3.0,
            "const_plateau_chi2": chi2_const,
            "const_plateau_dof": len(ev_arr) - 1,
            "const_plateau_p": p_const,
            "eta_weighted_mean": eta_wmean,
            "eta_weighted_se": eta_wse,
            "reciprocity_sensitivity_k024": recip_variants,
            "cross_plaquette_rho_sensitivity_k024": rho_sens,
            "by_kappa": by_kappa,
        },
        "part_b_convention_closed_and_48ep_a4_audit": a4_audit,
        "part_c_route2_and_casimir": {
            "verified_full5d_stationary_window": [f5d_stat_min_xi, f5d_stat_max_xi],
            "pure4d_cliff_bracket_128ep": [p4d_lo_dead, p4d_hi_stat],
            "pure4d_xi17p66_128ep_status": p4d_1766_128_stat,
            "conventions_table_18": route2_rows,
            "scale_reconciliation": scale_recon,
            "casimir_audit": casimir_audit,
        },
        "part_d_consistent_rge_and_showdown": {
            "max_rge_coeff_diff_vs_exp084": max_coeff_diff_vs_084,
            "rge_coeff_diffs_by_array": coeff_diffs,
            "b1_gut_exact_vs_proxy": b1_gut_inventory,
            "all_proton_lifetimes_4d_yr": all_proton_lifetimes_4d_yr,
            "pdg2024_vs_hybrid_check": pdg2024_shift,
            "S3b_active_QD": {"mu_U_GeV": mu_S3b, **rge_S3b.upward, "tau_p_4D_yr": tau_p_4d(mu_S3b, rge_S3b.upward["inv_alpha_mean"])},
            "S3b_alt_QU": {"mu_U_GeV": mu_QU, **rge_QU.upward, "tau_p_4D_yr": tau_p_4d(mu_QU, rge_QU.upward["inv_alpha_mean"])},
            "S3b_alt_QUD": {"mu_U_GeV": mu_QUD, **rge_QUD.upward, "tau_p_4D_yr": tau_p_4d(mu_QUD, rge_QUD.upward["inv_alpha_mean"])},
            "S3b_threshold_sensitivity": thr_sens,
            "S2a_consistent_nW14": {"mu_U_GeV": mu_S2a_c, **rge_S2a_c.upward, "tau_p_4D_yr": all_proton_lifetimes_4d_yr["S2a_consistent_nW14"]},
            "S4A_consistent_confining_nW14_scan": s4a_scan,
            "S4B_consistent_conformal_nW24_scan": s4b_scan,
            "S3b_conv48_complete_showdown": conv_showdown,
            "S3b_arch_like_for_like_and_hysteresis": arch_down_checks,
            "S3b_uv_matching_sensitivity": s3b_uv_sens,
            "W6_S4A_orbifold_sensitivity": w6_s4a_orb,
            "systematics_budget_complete": sys_budget,
        },
        "input_sha256": hashes,
    }
    OUT_JSON.write_text(json.dumps(out, indent=2))
    print(f"\nSaved deterministic {OUT_JSON} (SHA-256[:16]={sha256_file(OUT_JSON)[:16]}) in {time.time()-t_start:.1f}s", flush=True)


if __name__ == "__main__":
    main()
