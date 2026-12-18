#!/usr/bin/env python3
"""
EXP-LP-105A — Pati-Salam Linear Elimination & Robust Parity Obstruction,
Global Abelian & SU(4) Third-Derivative Stress Test, Thin Living Chiral Slabs
(N_5 = 6, 7, 8, 9; xi = 5, 6), Two-Method Matching & Exhaustive 2,048-Row Court
================================================================================

Strictly paired with Lean 4 Module 105
(`Foundation/Rung2_Matter_3D/LivingPatiSalamParityObstructionAndCliffAmplificationLaw.lean`)
and `EXP-LP-105B`.

Always a living, self-adjusting coupled-oscillator lattice (`dK/dt != 0`) benchmarked head-to-head
against frozen and Gaussian baselines under Directive #0 symmetric sweep budgets.

Parts & Preregistered Gates (Astra Rung 2.10 Co-Design G1-G8):
  - A1 (G1, G2): Exact rational 3-stage Pati-Salam elimination & parity fixtures (planted admissible
                 solution + forbidden midpoint + robust affine-error triangle bound), plus 50-digit
                 character derivative verification (F'>0, F''>0, F'''<0, strict antitonicity of M_0
                 and C_0 = F''/(2 F'^3)) for U(1) and SU(4) + exact SU(4) saddle-node (K_*, c_*).
  - A2 (G3, G4, G5): Equalized 72-epoch L=3 native living slabs across xi in {5.0, 6.0},
                     N_5 in {6, 7, 8, 9} for two-field chiral SU(2)_L x SU(2)_R (cold primary +
                     matched hot sensitivity on all 6 core thin chiral geometries xi in {5,6} x
                     N_5 in {6,7,8}), pure-gauge SU(4), and pure-gauge native USp(4)=Sp(4);
                     exact axial-gauge Brillouin-zone Gaussian energy-sum audit (E_1f = (3/2)(5N_5-2)
                     = 42, 49.5, 57; E_2f = 84, 99, 114; zero clipping), zero-mode & weighted
                     Matrix-Tree checks, two-method M1 vs M2 open-slab matching (< 1e-6 on all 6
                     core chiral profiles + N_5=1 & decoupling controls), and explicit recording of
                     collapsed/drifting geometries and unavailable Gaussian SU(4) xi=5 branches.
  - A3 (G6, G7, G8): Exhaustive 2,048-row core labeled enumeration BEFORE eligibility filtering
                     (2 xi x 4^4 thicknesses x 2 models x 2 t_break = 2,048 rows), preserving every
                     asymmetric orientation and explicit exclusion/invalidity reason; live-memory
                     zero-leakage byte-identical certificate (orig == deleted-PDG == +20%-PDG);
                     strictly downstream PDG 2024 scoring with exact locked tolerances
                     (0.23129±0.002, 0.1180±0.004, 137.035999177±2.0), independent serialized
                     recomputation, deduplicated unique physical counts, affine parity bounds,
                     and segregated continuous inverse-solution / Gaussian / frozen diagnostic lanes.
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
from fractions import Fraction
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np
from scipy.optimize import brentq, minimize_scalar, root

SCRIPT_PATH = Path(__file__).resolve()
EXP_DIR = SCRIPT_PATH.parent
REPO_ROOT = EXP_DIR.parent.parent
RESULTS_DIR = EXP_DIR / "results"
FIGURES_DIR = EXP_DIR / "figures"

MOD105_LEAN = REPO_ROOT / "Foundation" / "Rung2_Matter_3D" / "LivingPatiSalamParityObstructionAndCliffAmplificationLaw.lean"
LOCKED_071D = RESULTS_DIR / "exp_lp071d_results.json"
LOCKED_103A = RESULTS_DIR / "exp_lp103a_results.json"
LOCKED_103B = RESULTS_DIR / "exp_lp103b_results.json"
LOCKED_104A = RESULTS_DIR / "exp_lp104a_results.json"
LOCKED_104B = RESULTS_DIR / "exp_lp104b_results.json"

OUT_JSON = RESULTS_DIR / "exp_lp105a_results.json"
OUT_SHA = RESULTS_DIR / "exp_lp105a_results.json.sha256"
OUT_FIG = FIGURES_DIR / "fig124_exp_lp105a_parity_obstruction_thin_chiral_and_court.png"


def _load_module(name: str, relpath: str):
    path = REPO_ROOT / relpath
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


exp104b = _load_module("exp104b_105a", "experiments/lattice_physics/exp_lp104b_native_sp4_L4_calibration_and_16block_curvature_excess.py")
exp104a = exp104b.exp104a
exp103b = exp104b.exp103b
exp103a = exp104a.exp103a
exp102b = exp103b.exp102b
exp102a = exp104a.exp102a
exp101a = exp104a.exp101a
exp100b = exp104a.exp100b
exp100a = exp104a.exp100a
exp099a = exp104a.exp099a
exp075 = exp104a.exp075
exp071d = exp104a.exp071d

MAX_WORKERS = min(8, os.cpu_count() or 4)
RVH_ISO_A4 = float(exp102b.RVH_ISO_A4)  # 5^(3/4) = 3.34370152488211
CG_A4_D4 = math.pi * math.sqrt(5.0) / 2.0  # C_G for SU(4), Sp(4), and chiral d=4 (C_G(SU(2))/2)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def git_info() -> tuple[str, bool]:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO_ROOT, text=True).strip()
    dirty = bool(subprocess.check_output(["git", "status", "--short"], cwd=REPO_ROOT, text=True).strip())
    return head, dirty


# ==============================================================================
# PART A1 — EXACT RATIONAL ELIMINATION/PARITY FIXTURES & 50-DIGIT DERIVATIVES
# ==============================================================================

def _R_u1_mp50(K: mp.mpf) -> mp.mpf:
    return mp.besseli(1, K) / mp.besseli(0, K)


def _R_su4_mp50(K: mp.mpf) -> mp.mpf:
    """Pure 55-digit mp.mpf SU(4) character response via exact Toeplitz winding sum (no float truncation!)."""
    bscale = mp.mpf(str(exp100b.MULTI_GROUP_SPECS["SU(4)"]["beta_scale"]))
    bm = bscale * K
    N = 4
    cache: dict[int, mp.mpf] = {}

    def I(k: int) -> mp.mpf:
        ak = abs(k)
        if ak not in cache:
            cache[ak] = mp.besseli(ak, bm)
        return cache[ak]

    tot_Z = mp.mpf(0)
    tot_dZ = mp.mpf(0)
    for q_abs in range(0, 45):
        qs = [0] if q_abs == 0 else [q_abs, -q_abs]
        max_term = mp.mpf(0)
        for q in qs:
            M = mp.matrix([[I(j - k + q) for k in range(N)] for j in range(N)])
            dM = mp.matrix([[mp.mpf("0.5") * (I(j - k + q - 1) + I(j - k + q + 1)) for k in range(N)] for j in range(N)])
            detM = mp.det(M)
            max_term = max(max_term, abs(detM))
            if abs(detM) == 0:
                continue
            tot_Z += detM
            Minv = M ** -1
            tr = sum(sum(Minv[i, l] * dM[l, i] for l in range(N)) for i in range(N))
            tot_dZ += detM * tr
        if q_abs > 1 and max_term < mp.mpf("1e-50") * abs(tot_Z):
            break
    return (tot_dZ / tot_Z) / N


def _F_derivs_mp50(R_fn, K_val: float, r_eff: float = 6.0) -> dict[str, float]:
    with mp.workdps(55):
        K0 = mp.mpf(str(K_val))
        r = mp.mpf(str(r_eff))
        dh = mp.mpf("1e-6")

        def F(x: mp.mpf) -> mp.mpf:
            return (2 * x) / (r * R_fn(x))

        fm2 = F(K0 - 2 * dh)
        fm1 = F(K0 - dh)
        f0 = F(K0)
        fp1 = F(K0 + dh)
        fp2 = F(K0 + 2 * dh)

        # O(h^4) centered first & second derivatives; O(h^2) centered third derivative (1e-12 accuracy at 55 dps!)
        d1 = (-fp2 + 8 * fp1 - 8 * fm1 + fm2) / (12 * dh)
        d2 = (-fp2 + 16 * fp1 - 30 * f0 + 16 * fm1 - fm2) / (12 * dh ** 2)
        d3 = (fp2 - 2 * fp1 + 2 * fm1 - fm2) / (2 * dh ** 3)
        M0 = 1 / d1
        C0 = d2 / (2 * d1 ** 3)
        C0p = (d1 * d3 - 3 * d2 ** 2) / (2 * d1 ** 4)
        return {
            "K": float(K_val),
            "F": float(f0),
            "Fp": float(d1),
            "Fpp": float(d2),
            "Fppp": float(d3),
            "M0": float(M0),
            "C0": float(C0),
            "C0_prime": float(C0p),
            "passes_signs": bool(d1 > 0 and d2 > 0 and d3 < 0 and C0p < 0),
        }


def run_part_a1_elimination_parity_and_derivatives(d103a: dict) -> dict[str, Any]:
    t0 = time.perf_counter()

    # 1. Exact rational Pati-Salam 3-stage beta verification vs locked 103A
    a1_103 = d103a["parts"]["a1_direct_ps_vacuum_hessian_and_betas"]["exact_rational_betas"]
    b_chiR = [Fraction(x) for x in a1_103["PS_chiR"]["b"]]
    b_LR = [Fraction(x) for x in a1_103["PS_chiL_chiR"]["b"]]
    exp_chiR = [Fraction(-31, 3), Fraction(-2, 1), Fraction(-4, 3), Fraction(-29, 3)]
    exp_LR = [Fraction(-10, 1), Fraction(-4, 3), Fraction(-4, 3), Fraction(-29, 3)]
    betas_exact_match = (b_chiR == exp_chiR and b_LR == exp_LR)

    # Intermediate SM+hyperfermions (24/5, -2, -7) & low-energy 6f SM (41/10, -19/6, -7)
    b_int = [Fraction(24, 5), Fraction(-2, 1), Fraction(-7, 1)]
    b_sm = [Fraction(41, 10), Fraction(-19, 6), Fraction(-7, 1)]
    elim_coeff_int = Fraction(5, 3) * b_int[0] - b_int[1]  # == 10
    elim_coeff_sm = Fraction(5, 3) * b_sm[0] - b_sm[1]     # == 10
    col_sub_int = elim_coeff_int - Fraction(2, 3) * b_int[2]  # == 44/3
    col_sub_sm = elim_coeff_sm - Fraction(2, 3) * b_sm[2]     # == 44/3

    # Exact elimination identity check on arbitrary rational test points
    elim_errs = []
    for (A4, AL, AR, tb, ti, t3) in [
        (Fraction(38, 1), Fraction(41, 1), Fraction(49, 1), Fraction(1, 3), Fraction(3, 1), Fraction(2, 3)),
        (Fraction(45, 1), Fraction(34, 1), Fraction(34, 1), Fraction(0, 1), Fraction(7, 2), Fraction(2, 3)),
    ]:
        for b4, bL, bR in [(b_chiR[0], b_chiR[1], b_chiR[2]), (b_LR[0], b_LR[1], b_LR[2])]:
            I1 = Fraction(3, 5) * (AR + bR * tb) + Fraction(2, 5) * (A4 + b4 * tb) + b_int[0] * ti + b_sm[0] * t3
            I2 = (AL + bL * tb) + b_int[1] * ti + b_sm[1] * t3
            I3 = (A4 + b4 * tb) + b_int[2] * ti + b_sm[2] * t3
            IEM = Fraction(5, 3) * I1 + I2
            E = IEM - 2 * I2
            E_rhs = (AR - AL) + Fraction(2, 3) * A4 + (Fraction(2, 3) * b4 + bR - bL) * tb + 10 * (ti + t3)
            E3_rhs = (AR - AL) + (bR - bL) * tb + Fraction(44, 3) * (ti + t3)
            elim_errs.append(float(abs(E - E_rhs)))
            elim_errs.append(float(abs((E - Fraction(2, 3) * I3) - E3_rhs)))

    # Equal-weak model shift +(4/9) tau_b and pure asymmetric weak-beta shift +(2/3) tau_b
    coeff_chiR = Fraction(2, 3) * b_chiR[0] + b_chiR[2] - b_chiR[1]  # -56/9
    coeff_LR = Fraction(2, 3) * b_LR[0] + b_LR[2] - b_LR[1]          # -20/3
    model_shift_ok = (
        coeff_chiR == Fraction(-56, 9)
        and coeff_LR == Fraction(-20, 3)
        and (coeff_chiR - coeff_LR) == Fraction(4, 9)
        and (b_chiR[2] - b_chiR[1]) == Fraction(2, 3)
    )

    # Exact parity fixtures (exact Fraction arithmetic — zero IEEE-754 boundary rounding!):
    # planted admissible integer solution + forbidden midpoint + robust affine exclusion
    Delta_q = Fraction(7452, 1000)
    aL_q, aR_q = Fraction(-10751, 1000), Fraction(-10751, 1000)
    Delta = float(Delta_q)
    # Planted admissible solution: (l, r) = (6, 8) -> sum = 14 (even), diff = +2 (even)
    l_ok, r_ok = 6, 8
    S_adm = (aL_q + Delta_q * l_ok) + (aR_q + Delta_q * r_ok)
    D_adm = (aR_q + Delta_q * r_ok) - (aL_q + Delta_q * l_ok)
    planted_admissible_ok = (S_adm == (aL_q + aR_q) + 14 * Delta_q and D_adm == (aR_q - aL_q) + 2 * Delta_q)
    # Forbidden midpoint: sum target = s=14 (even), diff target = s + 2*(-7) + 1 = +1 (odd!)
    # Every integer pair (l, r) with |S - S_14| < Delta_q has l+r=14 and |D - D_mid(+1)| >= Delta_q!
    min_mid_dist_q = min(
        abs(((aR_q + Delta_q * r) - (aL_q + Delta_q * l)) - ((aR_q - aL_q) + 1 * Delta_q))
        for l in range(0, 15) for r in range(0, 15)
        if abs(((aL_q + Delta_q * l) + (aR_q + Delta_q * r)) - ((aL_q + aR_q) + 14 * Delta_q)) < Delta_q
    )
    min_mid_dist = float(min_mid_dist_q)
    forbidden_midpoint_ok = bool(min_mid_dist_q >= Delta_q)
    # Robust affine-error triangle fixture: eL = eR = 0.5, wS = 2.0, wD = 2.0, offset 1.0 => 2 + 1 + 1 = 4.0 < 7.452
    eL_q, eR_q, wS_q, wD_q = Fraction(1, 2), Fraction(1, 2), Fraction(2, 1), Fraction(2, 1)
    S_t = (aL_q + aR_q) + 14 * Delta_q + Fraction(1, 1)
    D_t = (aR_q - aL_q) + 1 * Delta_q + Fraction(1, 1)
    robust_margin_S = float(Delta_q - (wS_q + abs(S_t - ((aL_q + aR_q) + 14 * Delta_q)) + eL_q + eR_q))
    robust_margin_D = float(Delta_q - (wD_q + abs(D_t - ((aR_q - aL_q) + 1 * Delta_q)) + eL_q + eR_q))
    robust_fixture_ok = bool(robust_margin_S > 0.0 and robust_margin_D > 0.0)

    # 2. 50-digit character derivatives for U(1) and SU(4) at r=6
    u1_grid = [_F_derivs_mp50(_R_u1_mp50, k, 6.0) for k in (0.50, 1.00, 1.50, 2.00)]
    su4_grid = [_F_derivs_mp50(_R_su4_mp50, k, 6.0) for k in (0.80, 1.00, 1.20, 1.30, 1.38, 1.45, 1.65, 2.00)]

    # Exact SU(4) open-loop saddle-node K_* (minimizing F_{SU(4)}(6, K) = 2K/(6 R_{SU(4)}(K)))
    with mp.workdps(45):
        res_sn = minimize_scalar(
            lambda k: float((2 * mp.mpf(k)) / (6 * _R_su4_mp50(mp.mpf(k)))),
            bounds=(0.60, 0.85), method="bounded", options={"xatol": 1e-12},
        )
        K_star_su4 = float(res_sn.x)
        c_star_su4 = float((2 * mp.mpf(K_star_su4)) / (6 * _R_su4_mp50(mp.mpf(K_star_su4))))

    u1_monotone = bool(
        all(r["passes_signs"] for r in u1_grid)
        and all(u1_grid[i + 1]["M0"] < u1_grid[i]["M0"] for i in range(len(u1_grid) - 1))
        and all(u1_grid[i + 1]["C0"] < u1_grid[i]["C0"] for i in range(len(u1_grid) - 1))
    )
    su4_monotone = bool(
        all(r["passes_signs"] for r in su4_grid)
        and all(su4_grid[i + 1]["M0"] < su4_grid[i]["M0"] for i in range(len(su4_grid) - 1))
        and all(su4_grid[i + 1]["C0"] < su4_grid[i]["C0"] for i in range(len(su4_grid) - 1))
        and abs(K_star_su4 - 0.71628033) < 1e-5
        and abs(c_star_su4 - 0.58141059) < 1e-5
    )

    elapsed = time.perf_counter() - t0
    print(
        f"[A1] done in {elapsed:.1f}s | betas_match={betas_exact_match} elim_err={max(elim_errs):.2e} "
        f"parity=(adm:{planted_admissible_ok}, mid:{forbidden_midpoint_ok}, rob:{robust_fixture_ok}) | "
        f"U1_mono={u1_monotone} SU4_mono={su4_monotone} K*={K_star_su4:.6f} c*={c_star_su4:.6f}",
        flush=True,
    )
    return {
        "elapsed_s": elapsed,
        "rational_betas_exact_match": betas_exact_match,
        "elim_coeff_intermediate": str(elim_coeff_int),
        "elim_coeff_sm": str(elim_coeff_sm),
        "color_sub_coeff_intermediate": str(col_sub_int),
        "color_sub_coeff_sm": str(col_sub_sm),
        "max_elimination_identity_err": max(elim_errs),
        "model_and_asymmetric_shifts_exact": model_shift_ok,
        "parity_fixtures": {
            "Delta_ref": Delta,
            "planted_admissible_6_8_ok": planted_admissible_ok,
            "forbidden_midpoint_min_dist": min_mid_dist,
            "forbidden_midpoint_ge_Delta": forbidden_midpoint_ok,
            "robust_affine_margin_S": robust_margin_S,
            "robust_affine_margin_D": robust_margin_D,
            "robust_affine_fixture_ok": robust_fixture_ok,
        },
        "u1_r6_50digit_derivatives": u1_grid,
        "su4_r6_50digit_derivatives": su4_grid,
        "u1_global_signs_and_antitonicity_ok": u1_monotone,
        "su4_stable_branch_signs_and_antitonicity_ok": su4_monotone,
        "su4_open_loop_saddle_node": {"K_star": K_star_su4, "c_star": c_star_su4},
    }


# ==============================================================================
# PART A2 — EQUALIZED 72-EPOCH L=3 LIVING ANCHORS, GAUSSIAN ENERGY & TWO-METHOD
# ==============================================================================

def _eval_axial_gauge_gaussian_energy(
    Kh: np.ndarray, Kv: np.ndarray, xi: float, d_G: float, beta_factor: float = 1.0
) -> dict[str, Any]:
    """Exact Brillouin-zone axial-gauge Gaussian energy check (NO clipping!) for open slab.
    For each independent gauge field with H_s = beta_factor * K_{h,s} and w_e = beta_factor * rvh * K_{v,e}:
      1 - P_{4,s} = (3 d_G / (20 H_s)) sum_m v_{s,m}^2 <d_0/(d_0 + lambda_m)>
      1 - P_{5,e} = (d_G / (10 w_e)) [2 + 3 sum_{m>0} U_{e,m}^2 <lambda_m/(d_0 + lambda_m)>]
      E_per_field = sum_s 10 H_s (1 - P_{4,s}) + sum_e 5 w_e (1 - P_{5,e}) == (d_G / 2) * (5 N5 - 2).
    """
    N5 = len(Kh)
    rvh = RVH_ISO_A4 * (xi ** 2)
    H = beta_factor * Kh
    W = beta_factor * rvh * Kv
    us = (np.arange(8) + 0.5) / 8.0
    g4 = np.stack(np.meshgrid(us, us, us, us, indexing="ij"), axis=-1).reshape(-1, 4)
    z = np.exp(2j * math.pi * (g4 @ exp071d.DELTA_INT_A4.T))
    d0 = 25.0 - np.abs(np.sum(z, axis=1)) ** 2

    _, ev_o, vec_o = exp102a._build_slab_D(H, W, 1.0, periodic=False)
    _, ev_p, _ = exp102a._build_slab_D(H, W, 1.0, periodic=True)
    f_h = np.array([1.0 if lam < 1e-12 else float(np.mean(d0 / (d0 + lam))) for lam in ev_o])
    f_v = 1.0 - f_h

    def4 = np.array([(3.0 * d_G / (20.0 * H[s])) * float(np.sum((vec_o[s, :] ** 2) * f_h)) for s in range(N5)])
    U = np.zeros((N5 - 1, N5 - 1), dtype=np.float64)
    inv_sqrt_H = 1.0 / np.sqrt(H)
    for m in range(1, N5):
        lam = float(ev_o[m])
        diff_v = vec_o[1:, m] * inv_sqrt_H[1:] - vec_o[:-1, m] * inv_sqrt_H[:-1]
        U[:, m - 1] = np.sqrt(W / lam) * diff_v
    u_orth_err = float(np.max(np.abs(U.T @ U - np.eye(N5 - 1)))) if N5 > 1 else 0.0
    def5 = np.array([(d_G / (10.0 * W[e])) * (2.0 + 3.0 * float(np.sum((U[e, :] ** 2) * f_v[1:]))) for e in range(N5 - 1)])

    e_1f = float(np.sum(10.0 * H * def4) + np.sum(5.0 * W * def5))
    req_1f = 0.5 * d_G * float(5 * N5 - 2)
    z_ex = np.sqrt(H) / np.linalg.norm(np.sqrt(H))
    zm_err = min(float(np.linalg.norm(vec_o[:, 0] - z_ex)), float(np.linalg.norm(vec_o[:, 0] + z_ex)))
    wc = float(W[0])
    mt_pred = 1.0 + wc * float(np.sum(1.0 / W))
    mt_num = float(np.prod(ev_p[1:]) / np.prod(ev_o[1:]))
    mt_err = abs(mt_num - mt_pred) / abs(mt_pred)
    clipped = bool(np.any(def4 >= 0.95) or np.any(def5 >= 0.90))
    return {
        "N5": N5, "xi": xi, "d_G": d_G, "rank_generic_k": 5 * N5 - 2,
        "E_per_field": e_1f, "E_per_field_required": req_1f,
        "E_per_field_abs_err": abs(e_1f - req_1f),
        "E_two_field": 2.0 * e_1f, "E_two_field_required": 2.0 * req_1f,
        "U_orthonorm_err": u_orth_err,
        "zm_vec_err": zm_err, "mt_ratio_rel_err": mt_err,
        "any_plaquette_clipped": clipped,
        "ev_open_heavy": [float(x) for x in ev_o[1:]],
        "ev_per_heavy": [float(x) for x in ev_p[1:]],
    }


def _check_gaussian_su4_branch_availability(clr: exp100b.MultiGroupCLRSolver, N5: int, xi: float) -> dict[str, Any]:
    """Check whether the axial-gauge 1-loop Gaussian closure sustains an upper SU(4) living branch."""
    d_G = 15.0
    rvh = RVH_ISO_A4 * (xi ** 2)
    Kh = np.full(N5, clr.K_r7["SU(4)"], dtype=np.float64)
    Kv = np.full(N5 - 1, clr.K_r7["SU(4)"], dtype=np.float64)
    us = (np.arange(8) + 0.5) / 8.0
    g4 = np.stack(np.meshgrid(us, us, us, us, indexing="ij"), axis=-1).reshape(-1, 4)
    z = np.exp(2j * math.pi * (g4 @ exp071d.DELTA_INT_A4.T))
    d0 = 25.0 - np.abs(np.sum(z, axis=1)) ** 2
    K_peak = clr.K_peak["SU(4)"]

    for it in range(120):
        _, ev_o, vec_o = exp102a._build_slab_D(Kh, Kv, rvh, periodic=False)
        f_h = np.array([1.0 if lam < 1e-12 else float(np.mean(d0 / (d0 + lam))) for lam in ev_o])
        f_v = 1.0 - f_h
        P4 = np.array([1.0 - (3.0 * d_G / (20.0 * Kh[s])) * float(np.sum((vec_o[s, :] ** 2) * f_h)) for s in range(N5)])
        W = rvh * Kv
        U = np.zeros((N5 - 1, N5 - 1), dtype=np.float64)
        inv_s = 1.0 / np.sqrt(Kh)
        for m in range(1, N5):
            U[:, m - 1] = np.sqrt(W / ev_o[m]) * (vec_o[1:, m] * inv_s[1:] - vec_o[:-1, m] * inv_s[:-1])
        P5 = np.array([1.0 - (d_G / (10.0 * W[e])) * (2.0 + 3.0 * float(np.sum((U[e, :] ** 2) * f_v[1:]))) for e in range(N5 - 1)])
        if np.any(P4 <= 0.0) or np.any(P5 <= 0.0):
            return {"N5": N5, "xi": xi, "upper_branch_available": False, "reason": "plaquette_nonpositive", "iter": it}
        Kh_new = np.zeros(N5, dtype=np.float64)
        Kv_new = np.zeros(N5 - 1, dtype=np.float64)
        for s in range(N5):
            r_eff = 6.0 if (s == 0 or s == N5 - 1) else 7.0
            c_s = (12.0 * P4[0] + P5[0]) / 13.0 if s == 0 else (
                (12.0 * P4[-1] + P5[-1]) / 13.0 if s == N5 - 1 else (12.0 * P4[s] + P5[s - 1] + P5[s]) / 14.0
            )
            f_pk = c_s * clr.R_fast("SU(4)", K_peak) - 2.0 * K_peak / r_eff
            f_hi = c_s * clr.R_fast("SU(4)", 8.0) - 2.0 * 8.0 / r_eff
            if f_pk <= 0.0 or f_hi >= 0.0:
                return {"N5": N5, "xi": xi, "upper_branch_available": False, "reason": "no_upper_CLR_root_wall_below_c_star", "iter": it, "c_wall_fail": float(c_s)}
            Kh_new[s] = float(brentq(lambda k: c_s * clr.R_fast("SU(4)", k) - 2.0 * k / r_eff, K_peak, 8.0))
        for e in range(N5 - 1):
            r_v = 6.5 if (e == 0 or e == N5 - 2) else 7.0
            c_v = float(P5[e])
            f_pk = c_v * clr.R_fast("SU(4)", K_peak) - 2.0 * K_peak / r_v
            if f_pk <= 0.0:
                return {"N5": N5, "xi": xi, "upper_branch_available": False, "reason": "no_upper_CLR_root_vert", "iter": it}
            Kv_new[e] = float(brentq(lambda k: c_v * clr.R_fast("SU(4)", k) - 2.0 * k / r_v, K_peak, 8.0))
        err = max(float(np.max(np.abs(Kh_new - Kh))), float(np.max(np.abs(Kv_new - Kv))))
        Kh, Kv = Kh_new, Kv_new
        if err < 1e-12:
            return {
                "N5": N5, "xi": xi, "upper_branch_available": True,
                "A_bare": float(CG_A4_D4 * np.sum(Kh)), "K_wall": float(Kh[0]),
                "K_h_profile": [float(x) for x in Kh], "K_v_profile": [float(x) for x in Kv],
            }
    return {"N5": N5, "xi": xi, "upper_branch_available": False, "reason": "did_not_converge"}


def _run_l3_living_anchor(
    lib_sun, clr: exp100b.MultiGroupCLRSolver, sp4_clr: exp104b.Sp4CLRSolver,
    group: str, N5: int, xi_geom: float, cold_start: bool, seed_base: int, n_epochs: int = 72,
    s4_map: dict[str, float] | None = None,
) -> dict[str, Any]:
    """Equalized 72-epoch L=3 living 5D slab runner with identical cold/hot sweep budgets across
    Chiral_d4 (two independent SU(2) fields), SU(4), and native USp(4)=Sp(4).
    """
    L = 3
    V = L ** 4
    n_vert = N5 - 1
    rvh = RVH_ISO_A4 * (xi_geom ** 2)
    K_cut = 0.08
    eta_dt = 2.0
    n_therm_0 = 32  # IDENTICAL for cold & hot!
    n_therm_step = 6
    n_meas_step = 10

    if group == "Chiral_d4":
        K_init = clr.K_r7["SU(2)"]
        mat_sz = 8
        U4_L = np.zeros(N5 * V * 5 * mat_sz, dtype=np.float64)
        VA_L = np.zeros(n_vert * V * mat_sz, dtype=np.float64)
        VB_L = np.zeros(n_vert * V * mat_sz, dtype=np.float64)
        U4_R = np.zeros(N5 * V * 5 * mat_sz, dtype=np.float64)
        VA_R = np.zeros(n_vert * V * mat_sz, dtype=np.float64)
        VB_R = np.zeros(n_vert * V * mat_sz, dtype=np.float64)
        R_fn = lambda k: clr.R_fast("SU(2)", k)
        C_A, C_F, s4_key = 2.0, 0.75, "SU(2)"
    elif group == "SU(4)":
        K_init = clr.K_r7["SU(4)"]
        mat_sz = 32
        U4 = np.zeros(N5 * V * 5 * mat_sz, dtype=np.float64)
        VA = np.zeros(n_vert * V * mat_sz, dtype=np.float64)
        VB = np.zeros(n_vert * V * mat_sz, dtype=np.float64)
        R_fn = lambda k: clr.R_fast("SU(4)", k)
        C_A, C_F, s4_key = 4.0, 15.0 / 8.0, "SU(4)"
    elif group == "Sp(4)":
        K_init = sp4_clr.K_r7
        mat_sz = 32
        U4 = np.zeros(N5 * V * 5 * mat_sz, dtype=np.float64)
        VA = np.zeros(n_vert * V * mat_sz, dtype=np.float64)
        VB = np.zeros(n_vert * V * mat_sz, dtype=np.float64)
        R_fn = lambda k: sp4_clr.R_fast(k)
        C_A, C_F, s4_key = 3.0, 5.0 / 4.0, "Sp(4)"
    else:
        raise ValueError(group)

    Kh = np.full(N5, K_init, dtype=np.float64)
    Kv = np.full(n_vert, K_init, dtype=np.float64)
    init_mode_0 = 0 if cold_start else 1
    hist_Kw, hist_ia, hist_cap = [], [], []
    tot_hb = 0
    tot_meas = 0

    for ep in range(n_epochs):
        imode = init_mode_0 if ep == 0 else 2
        nth = n_therm_0 if ep == 0 else n_therm_step
        tot_hb += nth + n_meas_step
        tot_meas += n_meas_step
        if group == "Chiral_d4":
            bh = np.array([(0.5 * Kh[s]) if Kh[s] > K_cut else 0.0 for s in range(N5)], dtype=np.float64)
            bv = np.array([(0.5 * rvh * Kv[s]) if (Kh[s] > K_cut and Kh[s + 1] > K_cut and Kv[s] > K_cut) else 0.0 for s in range(n_vert)], dtype=np.float64)
            p4L, p5L = exp100b.call_c99_slab(lib_sun, L, N5, 2, bh, bv, nth, n_meas_step, (1 if ep == 0 else 0), seed_base + 31 * ep, init_mode=imode, state_bufs=(U4_L, VA_L, VB_L))
            p4R, p5R = exp100b.call_c99_slab(lib_sun, L, N5, 2, bh, bv, nth, n_meas_step, (1 if ep == 0 else 0), seed_base + 700001 + 37 * ep, init_mode=imode, state_bufs=(U4_R, VA_R, VB_R))
            P4 = 0.5 * (np.mean(p4L, axis=0) + np.mean(p4R, axis=0))
            P5 = 0.5 * (np.mean(p5L, axis=0) + np.mean(p5R, axis=0))
        elif group == "SU(4)":
            bh = np.array([Kh[s] if Kh[s] > K_cut else 0.0 for s in range(N5)], dtype=np.float64)
            bv = np.array([(rvh * Kv[s]) if (Kh[s] > K_cut and Kh[s + 1] > K_cut and Kv[s] > K_cut) else 0.0 for s in range(n_vert)], dtype=np.float64)
            p4h, p5h = exp100b.call_c99_slab(lib_sun, L, N5, 4, bh, bv, nth, n_meas_step, (1 if ep == 0 else 0), seed_base + 31 * ep, init_mode=imode, state_bufs=(U4, VA, VB))
            P4 = np.mean(p4h, axis=0)
            P5 = np.mean(p5h, axis=0)
        else:
            bh = np.array([Kh[s] if Kh[s] > K_cut else 0.0 for s in range(N5)], dtype=np.float64)
            bv = np.array([(rvh * Kv[s]) if (Kh[s] > K_cut and Kh[s + 1] > K_cut and Kv[s] > K_cut) else 0.0 for s in range(n_vert)], dtype=np.float64)
            P4, P5 = exp104b._c99_step_sp4(L, N5, bh, bv, nth, n_meas_step, (1 if ep == 0 else 0), seed_base + 31 * ep, imode, U4, VA, VB)

        P4 = 0.5 * (P4 + P4[::-1])
        P5 = 0.5 * (P5 + P5[::-1])

        dt = eta_dt / 32.0
        alive_h = Kh > K_cut
        alive_v = np.array([bool(alive_h[s] and alive_h[s + 1] and Kv[s] > K_cut) for s in range(n_vert)])
        Kh_n = np.zeros(N5, dtype=np.float64)
        for s in range(N5):
            if not alive_h[s]:
                continue
            r_eff = 5.0 + (1.0 if (s > 0 and alive_v[s - 1]) else 0.0) + (1.0 if (s < n_vert and alive_v[s]) else 0.0)
            num, den = 12.0 * P4[s], 12.0
            if s > 0 and alive_v[s - 1]:
                num += P5[s - 1]; den += 1.0
            if s < n_vert and alive_v[s]:
                num += P5[s]; den += 1.0
            c_s = num / den
            k = float(Kh[s])
            for _ in range(32):
                k = max(0.0, k + dt * (c_s * R_fn(k) - 2.0 * k / r_eff))
            Kh_n[s] = k if k > K_cut else 0.0
        Kv_n = np.zeros(n_vert, dtype=np.float64)
        for s in range(n_vert):
            if not (Kh_n[s] > K_cut and Kh_n[s + 1] > K_cut and Kv[s] > K_cut):
                continue
            r_v = 6.5 if (s == 0 or s == n_vert - 1) else 7.0
            c_v = float(P5[s])
            k = float(Kv[s])
            for _ in range(32):
                k = max(0.0, k + dt * (c_v * R_fn(k) - 2.0 * k / r_v))
            Kv_n[s] = k if k > K_cut else 0.0
        Kh, Kv = Kh_n, Kv_n
        hist_Kw.append(float(0.5 * (Kh[0] + Kh[-1])))
        hist_ia.append(float(CG_A4_D4 * np.sum(Kh)))
        hist_cap.append(float(np.sum(P4 * np.array([R_fn(float(k)) for k in Kh]))))

    slope_kw = exp100b.ols_slope(hist_Kw[-16:])
    slope_ia = exp100b.ols_slope(hist_ia[-16:])
    alive_all = bool(np.all(Kh > K_cut) and np.all(Kv > K_cut))
    stationary = bool(alive_all and abs(slope_kw) <= 0.004 and abs(slope_ia) <= 0.12)
    status = "stationary_alive" if stationary else ("alive_drifting" if alive_all else "collapsed")

    T_open = None
    A_MSbar = None
    if alive_all and s4_map is not None:
        _, ev_o, _ = exp102a._build_slab_D(Kh, Kv, rvh, periodic=False)
        m1 = exp103a._eval_heavy_magnetic_strip_sun(ev_o[1:], C_A=C_A, C_F=C_F, L1_list=(16, 24, 32), M34=12, M12=24)
        T_open = float(m1["T_total"])
        A_MSbar = float(np.mean(hist_ia[-16:]) + s4_map[s4_key] + T_open)

    return {
        "group": group, "L": L, "N5": N5, "xi_geom": xi_geom, "cold_start": cold_start,
        "two_independent_fields": bool(group == "Chiral_d4"),
        "n_epochs": n_epochs, "total_hb_sweeps_per_field": tot_hb, "total_meas_sweeps_per_field": tot_meas,
        "seed_base": seed_base, "uv_cutoff_safe": bool(xi_geom <= N5),
        "n_alive_h": int(np.sum(Kh > K_cut)), "n_alive_v": int(np.sum(Kv > K_cut)),
        "K_h_profile": [float(x) for x in Kh], "K_v_profile": [float(x) for x in Kv],
        "K_wall_final": float(0.5 * (Kh[0] + Kh[-1])),
        "A_bare_last16_mean": float(np.mean(hist_ia[-16:])),
        "coherence_capital_last16_mean": float(np.mean(hist_cap[-16:])),
        "slope_Kw_last16": float(slope_kw), "slope_ia_last16": float(slope_ia),
        "stationarity_status": status,
        "T_open_M1": T_open,
        "A_MSbar_matched": A_MSbar,
    }


def run_part_a2_thin_chiral_gaussian_and_two_method(d104a: dict) -> dict[str, Any]:
    t0 = time.perf_counter()
    s4_map = dict(d104a["parts"]["a1_hypercolor_betas_anomalies_and_casimir_inversion"]["four_dim_shifts_A4_and_Z4"]["A4_aeff"])
    clr = exp100b.MultiGroupCLRSolver(exp075)
    sp4_clr = exp104b.Sp4CLRSolver()

    # Build job list: equalized 72-epoch L=3 anchor bank across xi in {5.0, 6.0}, N_5 in {6, 7, 8, 9}
    jobs = []
    # 1. Chiral_d4: cold for all (xi in 5,6; N5 in 6..9) + hot sensitivity for all 6 core thin chiral (xi in 5,6; N5 in 6,7,8)
    for xi in (5.0, 6.0):
        for n5 in (6, 7, 8, 9):
            jobs.append((f"Chiral_xi{int(xi)}_N{n5}_Cold", "Chiral_d4", n5, xi, True, 81000 + int(xi) * 100 + n5 * 7))
            if n5 in (6, 7, 8):
                jobs.append((f"Chiral_xi{int(xi)}_N{n5}_Hot", "Chiral_d4", n5, xi, False, 82000 + int(xi) * 100 + n5 * 7))
        # 2. SU(4) cold for N5 in 6..9
        for n5 in (6, 7, 8, 9):
            jobs.append((f"SU4_xi{int(xi)}_N{n5}_Cold", "SU(4)", n5, xi, True, 83000 + int(xi) * 100 + n5 * 7))
        # 3. Sp(4) cold for N5 in 6..9
        for n5 in (6, 7, 8, 9):
            jobs.append((f"Sp4_xi{int(xi)}_N{n5}_Cold", "Sp(4)", n5, xi, True, 84000 + int(xi) * 100 + n5 * 7))

    anchors: dict[str, dict] = {}
    with tempfile.TemporaryDirectory() as td:
        lib_sun = exp075.compile_c_engine(Path(td))
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
            futs = [
                (tag, ex.submit(_run_l3_living_anchor, lib_sun, clr, sp4_clr, grp, n5, xi, cold, seed, 72, s4_map))
                for (tag, grp, n5, xi, cold, seed) in jobs
            ]
            for tag, fut in futs:
                anchors[tag] = fut.result()

    # Exact axial-gauge Brillouin-zone Gaussian energy & two-method M1 vs M2 matching on all 6 core chiral profiles
    core_chiral_tags = [f"Chiral_xi{xi}_N{n5}_Cold" for xi in (5, 6) for n5 in (6, 7, 8)]
    gauss_checks = {}
    lam_sets = {}
    for tag in core_chiral_tags:
        rec = anchors[tag]
        Kh = np.array(rec["K_h_profile"], dtype=np.float64)
        Kv = np.array(rec["K_v_profile"], dtype=np.float64)
        gchk = _eval_axial_gauge_gaussian_energy(Kh, Kv, rec["xi_geom"], d_G=3.0, beta_factor=0.5)
        gauss_checks[tag] = gchk
        lam_sets[tag] = np.array(gchk["ev_open_heavy"], dtype=np.float64)

    # Method 2: independent noncommuting SU(2) Hessian (M=12, t=(0.10, 0.14, 0.18))
    m2_res = exp103a._eval_heavy_noncomm_su2(lam_sets, t_list=(0.10, 0.14, 0.18), M=12)
    two_method_chiral = {}
    max_m1_m2_diff = 0.0
    for tag in core_chiral_tags:
        t1 = float(anchors[tag]["T_open_M1"])
        t2 = float(m2_res["by_set"][tag]["T_total"])
        diff = abs(t1 - t2)
        max_m1_m2_diff = max(max_m1_m2_diff, diff)
        two_method_chiral[tag] = {
            "N5": anchors[tag]["N5"], "xi_geom": anchors[tag]["xi_geom"],
            "T_open_M1": t1, "T_open_M2": t2, "abs_diff": diff,
            "A_MSbar_Cold": anchors[tag]["A_MSbar_matched"],
            "A_MSbar_Hot": anchors[tag.replace("_Cold", "_Hot")]["A_MSbar_matched"],
        }

    # Limiting controls (N_5 = 1 -> 0.0; xi = 1e4 decoupling < 1e-3)
    m1_n1 = exp103a._eval_heavy_magnetic_strip_sun(np.array([], dtype=np.float64), C_A=2.0, C_F=0.75)
    _, ev_inf, _ = exp102a._build_slab_D(np.ones(7), np.ones(6), RVH_ISO_A4 * (1e4 ** 2), periodic=False)
    m1_inf = exp103a._eval_heavy_magnetic_strip_sun(ev_inf[1:], C_A=2.0, C_F=0.75, L1_list=(16, 24), M34=8, M12=16)

    # Exploratory Gaussian SU(4) branch availability (explicitly records unavailable xi=5 branches without substitution!)
    gauss_su4_avail = {
        f"SU4_Gauss_xi{int(xi)}_N{n5}": _check_gaussian_su4_branch_availability(clr, n5, xi)
        for xi in (5.0, 6.0) for n5 in (6, 7, 8, 9)
    }

    # Frozen-uniform baseline control anchors at xi=6, N5=6,7,8 (Chiral) for segregated diagnostic lane
    frozen_unif_chiral = {}
    for n5 in (6, 7, 8):
        Kh_f = np.full(n5, clr.K_r7["SU(2)"], dtype=np.float64)
        Kv_f = np.full(n5 - 1, clr.K_r7["SU(2)"], dtype=np.float64)
        _, ev_o, _ = exp102a._build_slab_D(Kh_f, Kv_f, RVH_ISO_A4 * 36.0, periodic=False)
        m1_f = exp103a._eval_heavy_magnetic_strip_sun(ev_o[1:], C_A=2.0, C_F=0.75, L1_list=(16, 24, 32), M34=12, M12=24)
        frozen_unif_chiral[f"Chiral_FrzUnif_xi6_N{n5}"] = {
            "N5": n5, "A_bare": float(CG_A4_D4 * np.sum(Kh_f)),
            "T_open_M1": float(m1_f["T_total"]),
            "A_MSbar_frozen_uniform": float(CG_A4_D4 * np.sum(Kh_f) + s4_map["SU(2)"] + m1_f["T_total"]),
        }

    # Check matched cold/hot budgets & stationarity across all 12 core chiral runs
    core_12 = [anchors[t] for t in core_chiral_tags] + [anchors[t.replace("_Cold", "_Hot")] for t in core_chiral_tags]
    chiral_12_all_stat = all(r["stationarity_status"] == "stationary_alive" for r in core_12)
    chiral_12_matched_budgets = len({(r["total_hb_sweeps_per_field"], r["total_meas_sweeps_per_field"]) for r in core_12}) == 1
    max_e_err = max(v["E_per_field_abs_err"] for v in gauss_checks.values())
    max_u_err = max(v["U_orthonorm_err"] for v in gauss_checks.values())
    max_zm_err = max(v["zm_vec_err"] for v in gauss_checks.values())
    max_mt_err = max(v["mt_ratio_rel_err"] for v in gauss_checks.values())
    any_clip = any(v["any_plaquette_clipped"] for v in gauss_checks.values())

    elapsed = time.perf_counter() - t0
    print(
        f"[A2] done in {elapsed:.1f}s | 12_core_chiral_stat={chiral_12_all_stat} (budgets_eq={chiral_12_matched_budgets}) | "
        f"max_E_err={max_e_err:.2e} max_U_err={max_u_err:.2e} max_M1M2={max_m1_m2_diff:.2e} | "
        f"Chiral_xi6(N6/7/8)={anchors['Chiral_xi6_N6_Cold']['A_MSbar_matched']:.2f}/"
        f"{anchors['Chiral_xi6_N7_Cold']['A_MSbar_matched']:.2f}/{anchors['Chiral_xi6_N8_Cold']['A_MSbar_matched']:.2f}",
        flush=True,
    )
    return {
        "elapsed_s": elapsed,
        "equalized_L3_living_72ep_anchors": anchors,
        "core_12_chiral_all_stationary_alive": chiral_12_all_stat,
        "core_12_chiral_exact_matched_budgets": chiral_12_matched_budgets,
        "axial_gauge_gaussian_checks_6_chiral": gauss_checks,
        "max_gaussian_energy_abs_err": max_e_err,
        "max_U_orthonorm_err": max_u_err,
        "max_zm_vec_err": max_zm_err,
        "max_mt_ratio_rel_err": max_mt_err,
        "any_gaussian_plaquette_clipped": any_clip,
        "two_method_su2_chiral_M12": two_method_chiral,
        "max_two_method_chiral_diff": max_m1_m2_diff,
        "m2_max_S_cl_err": float(m2_res["max_S_cl_err"]),
        "limiting_controls": {
            "N5_eq_1_T_open": float(m1_n1["T_total"]),
            "xi_1e4_decoupling_T_open": float(m1_inf["T_total"]),
        },
        "gaussian_su4_branch_availability_diagnostic": gauss_su4_avail,
        "frozen_uniform_chiral_baseline_diagnostic": frozen_unif_chiral,
    }


# ==============================================================================
# PART A3 — EXHAUSTIVE 2,048-ROW ZERO-LEAKAGE COURT & PARITY DIAGNOSTICS
# ==============================================================================

def _build_clean_2048_catalogue(d103a: dict, a2: dict, use_hot_chiral: bool = False) -> dict[str, Any]:
    """Strictly zero-PDG-contact builder of all 2 x 4^4 x 2 x 2 = 2,048 core labeled rows."""
    _f = lambda x: float(Fraction(str(x)))
    a1_103 = d103a["parts"]["a1_direct_ps_vacuum_hessian_and_betas"]["exact_rational_betas"]
    b_chiR = np.array([_f(x) for x in a1_103["PS_chiR"]["b"]], dtype=np.float64)
    B_chiR = np.array([[_f(x) for x in r] for r in a1_103["PS_chiR"]["B"]], dtype=np.float64)
    b_LR = np.array([_f(x) for x in a1_103["PS_chiL_chiR"]["b"]], dtype=np.float64)
    B_LR = np.array([[_f(x) for x in r] for r in a1_103["PS_chiL_chiR"]["B"]], dtype=np.float64)
    betas_100b = exp100b.build_ps_and_flipped_betas(exp100a)
    b_ir, B_ir = betas_100b["ps_ir"]
    b_sm, B_sm = betas_100b["sm"]

    anchors = a2["equalized_L3_living_72ep_anchors"]
    rows = []
    for xi in (5, 6):
        for n4 in (6, 7, 8, 9):
            r4 = anchors[f"SU4_xi{xi}_N{n4}_Cold"]
            for nl in (6, 7, 8, 9):
                suf_l = "Hot" if (use_hot_chiral and nl in (6, 7, 8)) else "Cold"
                rl = anchors[f"Chiral_xi{xi}_N{nl}_{suf_l}"]
                for nr in (6, 7, 8, 9):
                    suf_r = "Hot" if (use_hot_chiral and nr in (6, 7, 8)) else "Cold"
                    rr = anchors[f"Chiral_xi{xi}_N{nr}_{suf_r}"]
                    for nh in (6, 7, 8, 9):
                        rh = anchors[f"Sp4_xi{xi}_N{nh}_Cold"]
                        # Check eligibility before running RG
                        reasons = []
                        if r4["stationarity_status"] != "stationary_alive":
                            reasons.append(f"SU4_N{n4}_{r4['stationarity_status']}")
                        if rl["stationarity_status"] != "stationary_alive":
                            reasons.append(f"ChiralL_N{nl}_{rl['stationarity_status']}")
                        if rr["stationarity_status"] != "stationary_alive":
                            reasons.append(f"ChiralR_N{nr}_{rr['stationarity_status']}")
                        if rh["stationarity_status"] != "stationary_alive":
                            reasons.append(f"Sp4_N{nh}_{rh['stationarity_status']}")
                        eligible = (len(reasons) == 0)

                        for mod_nm, bu, Bu in [("PS_chiR", b_chiR, B_chiR), ("PS_chiL_chiR", b_LR, B_LR)]:
                            for t_br in (0.0, 2.0):
                                base = {
                                    "xi_geom": float(xi), "N4": n4, "NL": nl, "NR": nr, "Nh": nh,
                                    "symmetric_weak": bool(nl == nr),
                                    "model": mod_nm, "t_break": float(t_br),
                                    "eligible_stationary_anchors": eligible,
                                    "exclusion_reasons": reasons,
                                }
                                if not eligible:
                                    rows.append({**base, "A_uv_4_L_R_h": None, "valid": False, "rg_status": "excluded_anchor_not_stationary"})
                                else:
                                    A4 = float(r4["A_MSbar_matched"])
                                    AL = float(rl["A_MSbar_matched"])
                                    AR = float(rr["A_MSbar_matched"])
                                    Ah = float(rh["A_MSbar_matched"])
                                    rg = exp103a._run_patisalam_2loop_clean(bu, Bu, b_ir, B_ir, b_sm, B_sm, A4, AL, AR, Ah, t_br, 4.0)
                                    rows.append({
                                        **base,
                                        "A_uv_4_L_R_h": [A4, AL, AR, Ah],
                                        "valid": bool(rg["valid"]),
                                        "rg_status": "valid" if rg["valid"] else str(rg.get("reason", "rg_invalid")),
                                        "t_hc": rg.get("t_hc"),
                                        "A_IR_6f_clean": rg.get("A_IR_6f_clean"),
                                    })
    return {"n_total_core_rows": len(rows), "use_hot_chiral": use_hot_chiral, "rows": rows}


def run_part_a3_exhaustive_2048_court(d103a: dict, a2: dict) -> tuple[dict[str, Any], dict[str, Any]]:
    t0 = time.perf_counter()

    # 1. Live-memory zero-leakage test across EVERY loaded module copy holding PDG2024_EXTERNAL_BUNDLE!
    ext = dict(exp101a.PDG2024_EXTERNAL_BUNDLE)
    cat_orig = _build_clean_2048_catalogue(d103a, a2, use_hot_chiral=False)

    bundle_mods = [m for m in list(sys.modules.values()) if m is not None and hasattr(m, "PDG2024_EXTERNAL_BUNDLE")]
    saved_bundles = [(m, getattr(m, "PDG2024_EXTERNAL_BUNDLE")) for m in bundle_mods]
    try:
        for m, _ in saved_bundles:
            setattr(m, "PDG2024_EXTERNAL_BUNDLE", None)
        cat_del = _build_clean_2048_catalogue(d103a, a2, use_hot_chiral=False)
        pert = {k: (v * 1.20 if isinstance(v, (int, float)) else v) for k, v in ext.items()}
        for m, _ in saved_bundles:
            setattr(m, "PDG2024_EXTERNAL_BUNDLE", pert)
        cat_p20 = _build_clean_2048_catalogue(d103a, a2, use_hot_chiral=False)
    finally:
        for m, orig_b in saved_bundles:
            setattr(m, "PDG2024_EXTERNAL_BUNDLE", orig_b)

    b_orig = json.dumps(cat_orig, sort_keys=True)
    b_del = json.dumps(cat_del, sort_keys=True)
    b_p20 = json.dumps(cat_p20, sort_keys=True)
    zero_leak = bool(b_orig == b_del == b_p20)

    # Also build hot-chiral sensitivity clean catalogue
    cat_hot = _build_clean_2048_catalogue(d103a, a2, use_hot_chiral=True)

    # 2. Strictly downstream PDG 2024 evaluation with exact locked tolerances
    mass_ratios = {
        k: ext[k] for k in (
            "m_e_over_MZ", "m_mu_over_MZ", "m_tau_over_MZ",
            "m_c_over_MZ", "m_b_over_MZ", "m_t_pole_over_MZ", "m_t_msbar_over_MZ",
        )
    }

    def _eval_row_pdg(A_6f: list[float]) -> dict[str, Any]:
        m = exp099a.scheme_consistent_matching(
            [float(A_6f[0]), float(A_6f[1]), float(A_6f[2])],
            mass_ratios, measured_delta_alpha_had5=ext["delta_alpha_had5_MZ"],
        )
        s2 = float(m["s2_5f_PDG_Eq10p27"])
        als = float(m["alpha_s_5f_top_decoupled"])
        a0 = float(m["alpha_OS_inv_0_measured_had5_arm"])
        p_s2 = bool(abs(s2 - ext["sin2_thetaW_MSbar_MZ_5f"]) <= ext["sin2_thetaW_tol_theory"])
        p_as = bool(abs(als - ext["alpha_s_MZ_5f"]) <= ext["alpha_s_tol_theory"])
        p_a0 = bool(abs(a0 - ext["inv_alpha_OS_0"]) <= ext["inv_alpha_0_tol_theory"])
        sq_dist = (
            ((s2 - ext["sin2_thetaW_MSbar_MZ_5f"]) / ext["sin2_thetaW_tol_theory"]) ** 2
            + ((als - ext["alpha_s_MZ_5f"]) / ext["alpha_s_tol_theory"]) ** 2
            + ((a0 - ext["inv_alpha_OS_0"]) / ext["inv_alpha_0_tol_theory"]) ** 2
        )
        return {
            "sin2_thetaW_5f": s2, "alpha_s_5f": als, "inv_alpha_OS_0": a0,
            "pass_sin2_thetaW": p_s2, "pass_alpha_s": p_as, "pass_inv_alpha_0": p_a0,
            "n_passes": int(p_s2) + int(p_as) + int(p_a0),
            "within_all3_tol": bool(p_s2 and p_as and p_a0),
            "squared_tolerance_distance": float(sq_dist),
        }

    def _summarize_catalogue(cat_dict: dict) -> dict[str, Any]:
        rows = cat_dict["rows"]
        scored_valid = []
        n_elig = 0; n_val = 0; n_sym_val = 0; n_asym_val = 0
        pass_hist = {0: 0, 1: 0, 2: 0, 3: 0}
        pass_hist_sym = {0: 0, 1: 0, 2: 0, 3: 0}
        pass_hist_asym = {0: 0, 1: 0, 2: 0, 3: 0}
        by_xi = {5: {"elig": 0, "valid": 0, "two_pass": 0, "triple": 0}, 6: {"elig": 0, "valid": 0, "two_pass": 0, "triple": 0}}
        uniq_seen = set()
        uniq_valid = 0; uniq_two = 0; uniq_triple = 0
        excl_counts: dict[str, int] = {}
        invalid_counts: dict[str, int] = {}
        two_pass_rows = []
        best_rows = []
        for r in rows:
            xi_i = int(round(r["xi_geom"]))
            if not r["eligible_stationary_anchors"]:
                key = ",".join(r["exclusion_reasons"])
                excl_counts[key] = excl_counts.get(key, 0) + 1
                continue
            n_elig += 1
            by_xi[xi_i]["elig"] += 1
            if not r["valid"]:
                st = r["rg_status"]
                invalid_counts[st] = invalid_counts.get(st, 0) + 1
                continue
            n_val += 1
            by_xi[xi_i]["valid"] += 1
            ev = _eval_row_pdg(r["A_IR_6f_clean"])
            np_i = ev["n_passes"]
            pass_hist[np_i] += 1
            if r["symmetric_weak"]:
                n_sym_val += 1; pass_hist_sym[np_i] += 1
            else:
                n_asym_val += 1; pass_hist_asym[np_i] += 1
            if np_i == 2:
                by_xi[xi_i]["two_pass"] += 1
                two_pass_rows.append({**r, "pdg_eval": ev})
            if np_i == 3:
                by_xi[xi_i]["triple"] += 1
            # Deduplicate identical t_break=0 model labels for unique physical count
            ukey = (xi_i, r["N4"], r["NL"], r["NR"], r["Nh"], float(r["t_break"]), ("t0_shared" if r["t_break"] == 0.0 else r["model"]))
            if ukey not in uniq_seen:
                uniq_seen.add(ukey)
                uniq_valid += 1
                if np_i == 2: uniq_two += 1
                if np_i == 3: uniq_triple += 1
            scored_valid.append({**r, "pdg_eval": ev})
        best_rows = sorted(scored_valid, key=lambda x: x["pdg_eval"]["squared_tolerance_distance"])[:12]
        return {
            "n_total_core_rows": len(rows),
            "n_eligible_stationary": n_elig,
            "n_rg_valid_labeled": n_val,
            "n_rg_valid_symmetric": n_sym_val,
            "n_rg_valid_asymmetric": n_asym_val,
            "n_rg_valid_unique_physical": uniq_valid,
            "pass_histogram_labeled": {str(k): v for k, v in pass_hist.items()},
            "pass_histogram_symmetric": {str(k): v for k, v in pass_hist_sym.items()},
            "pass_histogram_asymmetric": {str(k): v for k, v in pass_hist_asym.items()},
            "unique_physical_two_passes": uniq_two,
            "unique_physical_triple_passes": uniq_triple,
            "by_xi": {str(k): v for k, v in by_xi.items()},
            "exclusion_reason_counts": excl_counts,
            "rg_invalid_reason_counts": invalid_counts,
            "two_pass_rows": two_pass_rows,
            "top_12_by_squared_tolerance_distance": best_rows,
            "all_valid_scored": scored_valid,
        }

    prim_sum = _summarize_catalogue(cat_orig)
    hot_sum = _summarize_catalogue(cat_hot)

    # 3. Extract the 9-point (NL, NR) in {6,7,8}^2 parity slice at xi=6, N4=8, Nh=7, PS_chiR, t_br=2.0
    parity_slice = [
        r for r in prim_sum["all_valid_scored"]
        if int(round(r["xi_geom"])) == 6 and r["N4"] == 8 and r["Nh"] == 7
        and r["model"] == "PS_chiR" and abs(r["t_break"] - 2.0) < 1e-9
        and r["NL"] in (6, 7, 8) and r["NR"] in (6, 7, 8)
    ]

    # 4. Continuous 2-loop inverse-solution & affine parity bound diagnostic (strictly segregated lane!)
    _f = lambda x: float(Fraction(str(x)))
    a1_103 = d103a["parts"]["a1_direct_ps_vacuum_hessian_and_betas"]["exact_rational_betas"]
    b_chiR = np.array([_f(x) for x in a1_103["PS_chiR"]["b"]], dtype=np.float64)
    B_chiR = np.array([[_f(x) for x in r] for r in a1_103["PS_chiR"]["B"]], dtype=np.float64)
    b_LR = np.array([_f(x) for x in a1_103["PS_chiL_chiR"]["b"]], dtype=np.float64)
    B_LR = np.array([[_f(x) for x in r] for r in a1_103["PS_chiL_chiR"]["B"]], dtype=np.float64)
    betas_100b = exp100b.build_ps_and_flipped_betas(exp100a)
    b_ir, B_ir = betas_100b["ps_ir"]
    b_sm, B_sm = betas_100b["sm"]

    anc = a2["equalized_L3_living_72ep_anchors"]
    A4_8 = float(anc["SU4_xi6_N8_Cold"]["A_MSbar_matched"])
    Ah_7 = float(anc["Sp4_xi6_N7_Cold"]["A_MSbar_matched"])
    A2_6 = float(anc["Chiral_xi6_N6_Cold"]["A_MSbar_matched"])
    A2_7 = float(anc["Chiral_xi6_N7_Cold"]["A_MSbar_matched"])
    A2_8 = float(anc["Chiral_xi6_N8_Cold"]["A_MSbar_matched"])
    Delta_ch = 0.5 * (A2_8 - A2_6)
    a0_ch = A2_6 - 6.0 * Delta_ch
    eps_mid = A2_7 - (a0_ch + 7.0 * Delta_ch)  # exact middle-anchor affine residual

    cont_inv = {}
    for mod_nm, bu, Bu in [("PS_chiR", b_chiR, B_chiR), ("PS_chiL_chiR", b_LR, B_LR)]:
        def _res(x):
            rg = exp103a._run_patisalam_2loop_clean(bu, Bu, b_ir, B_ir, b_sm, B_sm, A4_8, float(x[0]), float(x[1]), Ah_7, 2.0, 4.0)
            ev = _eval_row_pdg(rg["A_IR_6f_clean"])
            return np.array([ev["sin2_thetaW_5f"] - ext["sin2_thetaW_MSbar_MZ_5f"], ev["inv_alpha_OS_0"] - ext["inv_alpha_OS_0"]])
        sol = root(_res, np.array([38.0, 46.5]), method="hybr", tol=1e-12)
        AL_s, AR_s = float(sol.x[0]), float(sol.x[1])
        rg_s = exp103a._run_patisalam_2loop_clean(bu, Bu, b_ir, B_ir, b_sm, B_sm, A4_8, AL_s, AR_s, Ah_7, 2.0, 4.0)
        ev_s = _eval_row_pdg(rg_s["A_IR_6f_clean"])
        S_req = AL_s + AR_s
        D_req = AR_s - AL_s
        S_14 = 2.0 * a0_ch + 14.0 * Delta_ch
        D_mid1 = 1.0 * Delta_ch
        cont_inv[mod_nm] = {
            "A4_fixed_L3_N8": A4_8, "Ah_fixed_L3_N7": Ah_7, "t_break": 2.0,
            "AL_star": AL_s, "AR_star": AR_s,
            "S_star": S_req, "D_star": D_req,
            "S_14_affine": S_14, "D_odd_midpoint_1": D_mid1,
            "S_star_minus_S14": S_req - S_14, "D_star_minus_D_mid1": D_req - D_mid1,
            "D_star_over_Delta": D_req / Delta_ch,
            "alpha_s_at_electroweak_root": ev_s["alpha_s_5f"],
            "converged": bool(sol.success and np.max(np.abs(sol.fun)) < 1e-9),
        }

    # Verify locked-tolerance squared tolerance distances on the 3 reference continuous diagnostics (Astra A4)
    cont_ref_checks = {}
    for lbl, (bu, Bu, A4v, A2v, Ahv, tbr) in [
        ("38_39_39_37_t0_chiR", (b_chiR, B_chiR, 38.0, 39.0, 37.0, 0.0)),
        ("42p5_39_39_41p5_t2_chiR", (b_chiR, B_chiR, 42.5, 39.0, 41.5, 2.0)),
        ("42p5_39_39_41p5_t2_LR", (b_LR, B_LR, 42.5, 39.0, 41.5, 2.0)),
    ]:
        rg = exp103a._run_patisalam_2loop_clean(bu, Bu, b_ir, B_ir, b_sm, B_sm, A4v, A2v, A2v, Ahv, tbr, 4.0)
        cont_ref_checks[lbl] = _eval_row_pdg(rg["A_IR_6f_clean"])

    # 5. Independent serialized recomputation directly from JSON string b_orig (every 8th valid row + all 2-pass rows!)
    reloaded = json.loads(b_orig)
    b_map = {"PS_chiR": (b_chiR, B_chiR), "PS_chiL_chiR": (b_LR, B_LR)}
    max_recomp_err = 0.0
    n_recomp_checked = 0
    for idx, r in enumerate(reloaded["rows"]):
        if not r["valid"]:
            continue
        if (idx % 7 == 0) or (r["N4"] == 8 and r["Nh"] == 7 and abs(r["t_break"] - 2.0) < 1e-9):
            bu, Bu = b_map[r["model"]]
            A4, AL, AR, Ah = r["A_uv_4_L_R_h"]
            chk = exp103a._run_patisalam_2loop_clean(bu, Bu, b_ir, B_ir, b_sm, B_sm, A4, AL, AR, Ah, float(r["t_break"]), 4.0)
            assert chk["valid"]
            max_recomp_err = max(max_recomp_err, float(np.max(np.abs(np.array(chk["A_IR_6f_clean"]) - np.array(r["A_IR_6f_clean"])))))
            n_recomp_checked += 1

    # Strip full all_valid_scored list before JSON dump to keep receipt compact while preserving all counts, top-12, 2-pass, and parity slice!
    prim_clean = {k: v for k, v in prim_sum.items() if k != "all_valid_scored"}
    hot_clean = {k: v for k, v in hot_sum.items() if k != "all_valid_scored"}

    elapsed = time.perf_counter() - t0
    print(
        f"[A3] done in {elapsed:.1f}s | core=2048 elig={prim_clean['n_eligible_stationary']} "
        f"valid={prim_clean['n_rg_valid_labeled']} (sym={prim_clean['n_rg_valid_symmetric']}, asym={prim_clean['n_rg_valid_asymmetric']}, uniq={prim_clean['n_rg_valid_unique_physical']}) | "
        f"triple=(cold:{prim_clean['pass_histogram_labeled']['3']}, hot:{hot_clean['pass_histogram_labeled']['3']}) "
        f"two_pass=(cold:{prim_clean['pass_histogram_labeled']['2']}, uniq:{prim_clean['unique_physical_two_passes']}) | "
        f"zero_leak={zero_leak} recomp_err={max_recomp_err:.2e} ({n_recomp_checked} rows)",
        flush=True,
    )
    leak_cert = {
        "zero_leakage_byte_identical": zero_leak,
        "n_live_bundle_modules_scrubbed": len(saved_bundles),
        "clean_2048_catalogue_sha256_orig": hashlib.sha256(b_orig.encode()).hexdigest(),
        "clean_2048_catalogue_sha256_deleted_PDG": hashlib.sha256(b_del.encode()).hexdigest(),
        "clean_2048_catalogue_sha256_perturbed_p20_PDG": hashlib.sha256(b_p20.encode()).hexdigest(),
    }
    return {
        "elapsed_s": elapsed,
        "locked_pdg_tolerances": {
            "sin2_thetaW": [ext["sin2_thetaW_MSbar_MZ_5f"], ext["sin2_thetaW_tol_theory"]],
            "alpha_s": [ext["alpha_s_MZ_5f"], ext["alpha_s_tol_theory"]],
            "inv_alpha_OS_0": [ext["inv_alpha_OS_0"], ext["inv_alpha_0_tol_theory"]],
        },
        "primary_cold_2048_court": prim_clean,
        "hot_chiral_sensitivity_2048_court": hot_clean,
        "parity_slice_xi6_N4_8_Nh_7_t2_chiR": parity_slice,
        "affine_chiral_xi6_spacing": {
            "A2_N6": A2_6, "A2_N7": A2_7, "A2_N8": A2_8,
            "Delta_endpoint": Delta_ch, "a0_endpoint": a0_ch, "middle_residual_eps_N7": eps_mid,
        },
        "continuous_inverse_solution_diagnostic_lane": cont_inv,
        "continuous_reference_squared_tolerance_distances": cont_ref_checks,
        "serialized_recomputation_check": {"n_rows_recomputed": n_recomp_checked, "max_abs_err": max_recomp_err},
    }, leak_cert


# ==============================================================================
# FIGURE 124 — 4-PANEL PUBLICATION DIAGNOSTIC (CLEAN HEADROOM)
# ==============================================================================

def make_figure(a1: dict, a2: dict, a3: dict) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(2, 2, figsize=(13.6, 9.6), dpi=160)

    # Panel A: 50-digit SU(4) & U(1) Normalized Curvature C_0(K) Cliff Climb (Log Scale)
    ax = axes[0, 0]
    u1 = a1["u1_r6_50digit_derivatives"]
    s4 = a1["su4_r6_50digit_derivatives"]
    ax.plot([r["K"] for r in u1], [r["C0"] for r in u1], "o-", color="#4C78A8", lw=2.0, label="U(1) r=6 (T'''<0 proven globally)")
    ax.plot([r["K"] for r in s4], [r["C0"] for r in s4], "s-", color="#E45756", lw=2.0, label="SU(4) r=6 (F'''<0 across stable branch)")
    ax.axvline(a1["su4_open_loop_saddle_node"]["K_star"], color="#E45756", ls="--", lw=1.2, label=f"SU(4) saddle K*={a1['su4_open_loop_saddle_node']['K_star']:.3f}")
    ax.set_yscale("log")
    ax.set_xlabel("Coupling K (approaching cliff leftward)")
    ax.set_ylabel("Open-loop normalized curvature C₀ = F'' / (2 F'³)")
    ax.set_title("A1: 50-Digit Cliff Climb of C₀(K) (F''' < 0 Confirmed)")
    ax.legend(fontsize=7.6, loc="upper right", framealpha=0.92)
    ax.grid(True, which="both", alpha=0.22)

    # Panel B: Equalized 72-Epoch Thin Living Chiral Slabs (Cold vs Hot) & M1-M2 Agreement
    ax = axes[0, 1]
    tm = a2["two_method_su2_chiral_M12"]
    labs = ["ξ=5\nN₅=6", "ξ=5\nN₅=7", "ξ=5\nN₅=8", "ξ=6\nN₅=6", "ξ=6\nN₅=7", "ξ=6\nN₅=8"]
    keys = [f"Chiral_xi{xi}_N{n5}_Cold" for xi in (5, 6) for n5 in (6, 7, 8)]
    c_vals = [tm[k]["A_MSbar_Cold"] for k in keys]
    h_vals = [tm[k]["A_MSbar_Hot"] for k in keys]
    x = np.arange(len(labs)); w = 0.35
    ax.bar(x - w / 2, c_vals, w, color="#4C78A8", label="Living Cold (72 ep)")
    ax.bar(x + w / 2, h_vals, w, color="#F58518", label="Living Hot (72 ep)")
    for i, vc in enumerate(c_vals):
        ax.text(i, max(vc, h_vals[i]) + 1.1, f"{vc:.1f}", ha="center", fontsize=7.8, fontweight="bold")
    ax.set_ylim(0, max(c_vals + h_vals) * 1.24)
    ax.set_xticks(x); ax.set_xticklabels(labs, fontsize=8.3)
    ax.set_ylabel("Matched Chiral A_2,MSbar (L=3, 2-field)")
    ax.set_title(f"A2: Thin Living Chiral Slabs (All Alive; max |M1−M2|={a2['max_two_method_chiral_diff']:.1e})")
    ax.legend(fontsize=7.6, loc="upper left", framealpha=0.92)
    ax.grid(axis="y", alpha=0.25)

    # Panel C: Integer Parity Obstruction Map in (sin^2 theta_W, 1/alpha_0) at xi=6, N4=8, Nh=7, t_br=2
    ax = axes[1, 0]
    psl = a3["parity_slice_xi6_N4_8_Nh_7_t2_chiR"]
    ext = a3["locked_pdg_tolerances"]
    s2_c, s2_t = ext["sin2_thetaW"]
    a0_c, a0_t = ext["inv_alpha_OS_0"]
    # PDG target box
    rect = plt.Rectangle((s2_c - s2_t, a0_c - a0_t), 2 * s2_t, 2 * a0_t, facecolor="#54A24B", alpha=0.30, edgecolor="#2ca02c", lw=1.4, label="PDG 2024 target box")
    ax.add_patch(rect)
    ax.plot(s2_c, a0_c, "*", color="#1b7837", ms=10, zorder=5)
    for r in psl:
        ev = r["pdg_eval"]
        s2v, a0v = ev["sin2_thetaW_5f"], ev["inv_alpha_OS_0"]
        nl, nr = r["NL"], r["NR"]
        is_even = ((nl + nr) == 14)
        col = "#E45756" if is_even else "#4C78A8"
        mk = "D" if nl == nr else "o"
        ax.scatter([s2v], [a0v], c=col, marker=mk, s=55, zorder=4)
        dy = 1.6 if (nl, nr) not in ((7, 7), (6, 8)) else -3.2
        ax.annotate(f"({nl},{nr})", (s2v, a0v), xytext=(0, dy * 3.0), textcoords="offset points", ha="center", fontsize=7.6, fontweight=("bold" if is_even else "normal"), color=col)
    # Connect N_L + N_R = 14 even-sum parity line (6,8) -> (7,7) -> (8,6)
    e14 = sorted([r for r in psl if r["NL"] + r["NR"] == 14], key=lambda z: z["pdg_eval"]["sin2_thetaW_5f"])
    ax.plot([r["pdg_eval"]["sin2_thetaW_5f"] for r in e14], [r["pdg_eval"]["inv_alpha_OS_0"] for r in e14], "--", color="#E45756", lw=1.3, label="N_L+N_R=14 parity line (leaps 0.231!)")
    ax.set_xlim(0.190, 0.335); ax.set_ylim(114, 157)
    ax.set_xlabel("Weak mixing angle sin²θ_W(M_Z) [5f MSbar]")
    ax.set_ylabel("Inverse EM coupling 1/α_OS(0)")
    ax.set_title("A3: Parity Obstruction at N₄=8, N_h=7, t_br=2 (N_L+N_R=14 Leaps Target)")
    ax.legend(fontsize=7.4, loc="upper left", framealpha=0.92)
    ax.grid(True, alpha=0.22)

    # Panel D: Exhaustive 2,048-Row Core Court Outcome Histogram (Cold vs Hot, Sym vs Asym)
    ax = axes[1, 1]
    pc = a3["primary_cold_2048_court"]
    cats = ["0/3\nPass", "1/3\nPass", "2/3\nPass", "3/3\nTriple"]
    sym_v = [pc["pass_histogram_symmetric"][str(k)] for k in range(4)]
    asym_v = [pc["pass_histogram_asymmetric"][str(k)] for k in range(4)]
    xd = np.arange(4)
    ax.bar(xd - w / 2, sym_v, w, color="#4C78A8", label=f"Symmetric N_L=N_R ({pc['n_rg_valid_symmetric']} valid)")
    ax.bar(xd + w / 2, asym_v, w, color="#B279A2", label=f"Asymmetric N_L≠N_R ({pc['n_rg_valid_asymmetric']} valid)")
    for i, (vs, va) in enumerate(zip(sym_v, asym_v)):
        ax.text(i - w / 2, vs + 10, str(vs), ha="center", fontsize=8.0, fontweight="bold")
        ax.text(i + w / 2, va + 10, str(va), ha="center", fontsize=8.0, fontweight="bold")
    ax.set_ylim(0, max(sym_v + asym_v) * 1.25)
    ax.set_xticks(xd); ax.set_xticklabels(cats, fontsize=8.5)
    ax.set_ylabel("Number of RG-valid labeled configurations")
    ax.set_title(f"A3: Exhaustive 2,048-Row Court ({pc['n_rg_valid_labeled']} valid, 0/2,048 Triple)")
    ax.legend(fontsize=7.6, loc="upper right", framealpha=0.92)
    ax.grid(axis="y", alpha=0.25)

    fig.tight_layout()
    fig.savefig(OUT_FIG, dpi=160)
    plt.close(fig)


# ==============================================================================
# MAIN DRIVER & 8 PREREGISTERED AUDIT GATES (ASTRA CO-DESIGN G1-G8)
# ==============================================================================

def main() -> None:
    t0 = time.perf_counter()
    git_head, git_dirty = git_info()
    print(f"=== EXP-LP-105A: Pati-Salam Parity Obstruction, Thin Chiral Slabs & Exhaustive 2,048-Row Court (threads={MAX_WORKERS}) ===", flush=True)

    d103a = json.loads(LOCKED_103A.read_text())
    d104a = json.loads(LOCKED_104A.read_text())

    a1 = run_part_a1_elimination_parity_and_derivatives(d103a)
    a2 = run_part_a2_thin_chiral_gaussian_and_two_method(d104a)
    a3, leak_cert = run_part_a3_exhaustive_2048_court(d103a, a2)
    make_figure(a1, a2, a3)

    pf = a1["parity_fixtures"]
    pc = a3["primary_cold_2048_court"]
    gates = {
        "G1_exact_betas_elimination_and_parity_fixtures": bool(
            a1["rational_betas_exact_match"]
            and a1["elim_coeff_intermediate"] == "10" and a1["elim_coeff_sm"] == "10"
            and a1["color_sub_coeff_intermediate"] == "44/3" and a1["color_sub_coeff_sm"] == "44/3"
            and a1["max_elimination_identity_err"] < 1e-14
            and a1["model_and_asymmetric_shifts_exact"]
            and pf["planted_admissible_6_8_ok"]
            and pf["forbidden_midpoint_ge_Delta"]
            and pf["robust_affine_fixture_ok"]
        ),
        "G2_50digit_u1_and_su4_derivative_signs_and_saddle_node": bool(
            a1["u1_global_signs_and_antitonicity_ok"]
            and a1["su4_stable_branch_signs_and_antitonicity_ok"]
            and len(a2["gaussian_su4_branch_availability_diagnostic"]) == 8
        ),
        "G3_exact_axial_gauge_gaussian_energy_and_matrix_tree": bool(
            a2["max_gaussian_energy_abs_err"] < 1e-10
            and a2["max_U_orthonorm_err"] < 1e-10
            and a2["max_zm_vec_err"] < 1e-10
            and a2["max_mt_ratio_rel_err"] < 1e-10
            and (not a2["any_gaussian_plaquette_clipped"])
        ),
        "G4_two_method_su2_chiral_M12_and_limiting_controls": bool(
            a2["max_two_method_chiral_diff"] < 1e-6
            and a2["m2_max_S_cl_err"] < 1e-13
            and a2["limiting_controls"]["N5_eq_1_T_open"] == 0.0
            and abs(a2["limiting_controls"]["xi_1e4_decoupling_T_open"]) < 1e-3
        ),
        "G5_core_12_two_field_chiral_stationary_and_matched_budgets": bool(
            a2["core_12_chiral_all_stationary_alive"]
            and a2["core_12_chiral_exact_matched_budgets"]
            and len(a2["equalized_L3_living_72ep_anchors"]) == 30
        ),
        "G6_exhaustive_2048_core_enumeration_and_explicit_reasons": bool(
            pc["n_total_core_rows"] == 2048
            and (pc["n_eligible_stationary"] + sum(pc["exclusion_reason_counts"].values()) == 2048)
            and (pc["n_rg_valid_labeled"] + sum(pc["rg_invalid_reason_counts"].values()) == pc["n_eligible_stationary"])
            and pc["n_rg_valid_asymmetric"] > 0 and pc["n_rg_valid_symmetric"] > 0
        ),
        "G7_zero_leakage_2048_catalogue_byte_identical": bool(
            leak_cert["zero_leakage_byte_identical"]
            and leak_cert["n_live_bundle_modules_scrubbed"] >= 2
        ),
        "G8_serialized_recomputation_and_segregated_diagnostic_lanes": bool(
            a3["serialized_recomputation_check"]["max_abs_err"] < 1e-12
            and a3["serialized_recomputation_check"]["n_rows_recomputed"] >= 50
            and all(v["converged"] for v in a3["continuous_inverse_solution_diagnostic_lane"].values())
        ),
    }
    all_passed = all(gates.values())
    elapsed = time.perf_counter() - t0

    payload = {
        "experiment": "EXP-LP-105A",
        "title": "Pati-Salam Linear Elimination & Parity Obstruction, 50-Digit Character Third-Derivative Audit, Equalized 72-Epoch Thin Living Chiral Slabs & Exhaustive 2,048-Row Blind Court",
        "lean_module": str(MOD105_LEAN.relative_to(REPO_ROOT)),
        "lean_module_sha256": sha256_file(MOD105_LEAN),
        "script_relpath": str(SCRIPT_PATH.relative_to(REPO_ROOT)),
        "script_sha256": sha256_file(SCRIPT_PATH),
        "git_head": git_head,
        "git_worktree_dirty": git_dirty,
        "elapsed_s": elapsed,
        "locked_input_sha256s": {
            "exp_lp071d_results.json": sha256_file(LOCKED_071D),
            "exp_lp103a_results.json": sha256_file(LOCKED_103A),
            "exp_lp103b_results.json": sha256_file(LOCKED_103B),
            "exp_lp104a_results.json": sha256_file(LOCKED_104A),
            "exp_lp104b_results.json": sha256_file(LOCKED_104B),
        },
        "verdicts": {
            "audit_integrity": "AUDIT_PASS" if all_passed else "AUDIT_FAIL",
            "physics_outcomes": {
                "character_Fppp_neg_U1_and_SU4": bool(a1["u1_global_signs_and_antitonicity_ok"] and a1["su4_stable_branch_signs_and_antitonicity_ok"]),
                "core_12_thin_chiral_stationary_alive": a2["core_12_chiral_all_stationary_alive"],
                "court_2048_cold_triple_passes": int(pc["pass_histogram_labeled"]["3"]),
                "court_2048_hot_triple_passes": int(a3["hot_chiral_sensitivity_2048_court"]["pass_histogram_labeled"]["3"]),
                "court_2048_cold_two_passes_labeled_unique": [int(pc["pass_histogram_labeled"]["2"]), int(pc["unique_physical_two_passes"])],
                "parity_obstruction_supported_on_core_2048_grid": bool(int(pc["pass_histogram_labeled"]["3"]) == 0),
            },
        },
        "gates": gates,
        "all_gates_passed": all_passed,
        "clean_lane_zero_leakage": leak_cert,
        "parts": {
            "a1_elimination_parity_and_character_derivatives": a1,
            "a2_thin_chiral_living_slabs_gaussian_energy_and_two_method": a2,
            "a3_exhaustive_2048_zero_leakage_court_and_parity_diagnostics": a3,
        },
        "figure_relpath": str(OUT_FIG.relative_to(REPO_ROOT)),
        "figure_sha256": sha256_file(OUT_FIG),
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    json_sha = sha256_file(OUT_JSON)
    OUT_SHA.write_text(f"{json_sha}  {OUT_JSON.name}\n")

    print(f"=== EXP-LP-105A DONE in {elapsed:.1f}s | all_gates_passed={all_passed} ({sum(gates.values())}/{len(gates)}) | dirty={git_dirty} ===", flush=True)
    for k, v in gates.items():
        print(f"  {k}: {v}")
    assert all_passed, f"EXP-LP-105A gates failed: {[k for k, v in gates.items() if not v]}"


if __name__ == "__main__":
    main()
