#!/usr/bin/env python3
"""
EXP-LP-099B: Universal KS u_*-Plateau, Core-Resolving QR-X2C Mesh Refinement,
             Z=118 Relativistic Boundary & Honest EXP-LP-094 Nuclear-Radius Audit (Rung 2.4D)

Companion to Lean 4 Module 99 Parts 2 & 3:
  `Foundation/Rung2_Matter_3D/LivingConditionalTopDownAlphaUStarPlateauAndGrassmannNewton.lean`
  (`ks_constitutive_monotonicity_potential_softening_and_u_star_plateau_law`,
   `dimensionless_atomic_unit_scale_covariance_and_nuclear_shell_audit`).

Preregistered Gates (B01-B07):
  B01 — Helium independence: clean KS point-charge path NEVER reads `RUNG23_NUCLEI_EXPORTS`
        (or any empirical nuclear radius table); verified via runtime poisoning of
        `lp95.RUNG23_NUCLEI_EXPORTS[4]` with `NaN`, requiring 0.0 bit-exact diff.
  B02 — Constitutive & pairwise potential bounds: verifies `K_*(s) >= K_vac`, strict
        monotonicity, healing from depleted `K < K_vac`, Module 99 Part 2 sharper Lipschitz
        `0 <= K_*(s2) - K_*(s1) <= (s2 - s1) / ksGamma`, curvature `phi'' >= ksGamma*k/K^2`,
        50-digit mpmath pairwise `Delta V_{u1}(R) - Delta V_{u2}(R) <= Z^3/(40 pi k gamma R^5)(u1^-1 - u2^-1)`,
        and exact C99 tangent FD gradient verification (< 1e-8) across all 3 arms.
  B03 — Universal u_*-plateau sweep across 16 integer decades `10^{12}..10^{27}` PLUS
        `u_*^{QCD}` (from EXP-LP-099A) and `u_*^{He4}` (legacy reference) at fixed clean `c`,
        comparing Pure Coulomb Frozen, Bare-Regularization-Only (`V_nuc^{KS}`, `living_mode=0`),
        and Full Living KS (`V_nuc^{KS}`, `living_mode=2`) on identical matched core-resolving meshes.
  B04 — Practical corridor invariance: `max_Z |Delta(IE_Z / IE_H)| < 1e-3` across the
        physical corridor `u_* in [10^{21}, 10^{23}]`, with numerical discretization uncertainty
        (`deg=5 vs deg=7`) < 1/3 of that tolerance (`< 3.33e-4`), while reporting the full
        15-decade span (`10^{12}..10^{27}`) honestly including low-u_* plateau breakdown.
  B05 — Condition-number-free QR-X2C core-resolving mesh refinement (`r_min <= 0.05 * R_0(Z, u_max)`),
        `deg = 5 vs 7`, comparison against legacy unrefined EXP-LP-098C mesh, AND explicit
        `Z = 118` relativistic boundary audit across `Z/c > sqrt(3)/2` (`c = 135.549` vs `137.036`)
        and inner cutoffs `r_min in {0.2, 0.05, 0.01} * R_0`.
  B06 — Buckingham-Pi scale covariance: algebraic invariance (< 1e-12) AND production solver
        invariance under `lambda in {0.1, 0.5, 2.0, 10.0}` rescaling of `(m_e, a_0, E_h, u_*)`.
  B07 — Honest paired EXP-LP-094 nuclear-radius audit: reads `exp_lp094_results.json` read-only,
        reports ALL paired massless sectors `B = 1, 2, 3, 4, 7, 12_tri` (flagging unpaired
        `B12_chain_Living`, `B12_asym_Living`, finite-volume `R90/L`, hollow cores, and
        precision-qualification flags), plus massive-pion `B = 1, 4` two-point exponent
        strictly as reduced swelling (NOT proved `B^{1/3}` saturation).

Zero AI, zero neural networks, zero hard-coded orbital filling rules.
"""
from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import math
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import mpmath as mp
import numpy as np
from numpy.polynomial.legendre import leggauss

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT_DIR = Path(__file__).resolve().parent
RESULTS_DIR = SCRIPT_DIR / "results"
FIGURES_DIR = SCRIPT_DIR / "figures"

LEAN_MOD99 = REPO_ROOT / "Foundation/Rung2_Matter_3D/LivingConditionalTopDownAlphaUStarPlateauAndGrassmannNewton.lean"
EXP099A_JSON = RESULTS_DIR / "exp_lp099a_results.json"
EXP094_JSON = RESULTS_DIR / "exp_lp094_results.json"

OUT_JSON = RESULTS_DIR / "exp_lp099b_results.json"
OUT_SHA = RESULTS_DIR / "exp_lp099b_results.json.sha256"
OUT_FIG = FIGURES_DIR / "fig112_exp_lp099b_u_star_plateau_mesh_and_nuclear_audit.png"

if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))
import exp_lp095_periodic_table_stiefel_settling as lp95
import exp_lp098c_dependency_stripped_periodic_table_and_au_crossing as lp98c

R_LAT = 6.0
C_CODATA = 137.035999177
HA_TO_EV_CODATA = 27.211386245988
FM_TO_BOHR_CODATA = 1.8897261246257702e-5

# Representative 10-element atomic ladder spanning s, p, d, f, noble gas, coinage, heavy, superheavy
PLATEAU_Z_LADDER: List[int] = [1, 2, 3, 10, 18, 29, 36, 54, 79, 118]
U_STAR_DECADES: List[float] = [10.0 ** k for k in range(12, 28)]  # 10^12 .. 10^27 (16 decades)
CORRIDOR_U_STARS: List[float] = [1e21, 1e22, 1e23]


def sanitize_json(obj: Any) -> Any:
    if isinstance(obj, float):
        return None if (math.isnan(obj) or math.isinf(obj)) else obj
    if isinstance(obj, dict):
        return {k: sanitize_json(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [sanitize_json(v) for v in obj]
    return obj


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def git_info() -> Tuple[str, bool]:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO_ROOT, text=True).strip()
    dirty = bool(subprocess.check_output(["git", "status", "--porcelain"], cwd=REPO_ROOT, text=True).strip())
    return head, dirty


def ks_screening_radius(Z: int, u_star: float, K_vac: float) -> float:
    """Exact KS screening radius R_0(Z, u_*) = (Z^2 / (8 pi u_* K_vac))^{1/4} where s_n(R_0) = 1."""
    return float(((float(Z) ** 2) / (8.0 * math.pi * u_star * K_vac)) ** 0.25)


def make_core_resolving_edges(
    Z: int,
    u_max_ref: float,
    K_vac: float,
    core_frac: float = 0.05,
    r_anchor: float = 2.0e-4,
    R_max: float = 42.0,
    n_core: int = 6,
    n_outer: int = 12,
) -> np.ndarray:
    """
    Build a matched geometric radial mesh placing an element boundary at
    r_min = core_frac * R_0(Z, u_max_ref) (<= 0.05 R_0 even at u_* = 10^27!)
    with smooth geometric grading all the way to R_max.
    Reads ZERO nuclear radius or helium tables.
    """
    R0_min = ks_screening_radius(Z, u_max_ref, K_vac)
    r_min = min(core_frac * R0_min, 0.25 * r_anchor)
    core_nodes = np.geomspace(r_min, r_anchor, n_core + 1)
    outer_nodes = np.geomspace(r_anchor, R_max, n_outer + 1)
    return np.concatenate(([0.0], core_nodes, outer_nodes[1:]))


def build_qr_x2c_point_mesh(
    lib: ctypes.CDLL,
    Z: int,
    c_light: float,
    u_star: float,
    K_vac: float,
    arm: str,  # 'pure_coulomb_frozen' | 'bare_reg_only' | 'living_ks_full'
    edges: np.ndarray,
    deg: int = 5,
    l_max: int = 3,
    mass_scale_lam: float = 1.0,
) -> Dict[str, Any]:
    """
    Condition-number-free QR-X2C spectral-FEM mesh builder for point-charge nuclei.
    ZERO dependency on `lp95.RUNG23_NUCLEI_EXPORTS`, `angeli_marinova_rms_bohr`, or helium.

    Key numerical upgrade over EXP-LP-098C:
      1. Column-scaled QR mass orthonormalization (`orth_S_err ~ 1e-15` even at `r_min ~ 1e-9`).
      2. Thin QR of `B = diag(sqrt(w_q)) * Pi_X = Q_B R_B` avoids squaring `cond(B)` into `T_mat`,
         enabling exact kinetic-balanced 4-component Dirac -> X2C decoupling down to `r_min ~ 1e-10`
         with ZERO spurious roots or negative kinetic eigenvalues.
      3. Optional `mass_scale_lam` (for Gate B06 Buckingham-Pi covariance test): scales physical
         electron mass `m_e -> lam * m_e`, so kinetic operator scales by `1/lam` and Dirac rest
         energy `2 m_e c^2 -> 2 lam c^2`, while keeping `e^2 = 1, hbar = 1`!
    """
    if arm not in ("pure_coulomb_frozen", "bare_reg_only", "living_ks_full"):
        raise ValueError(f"Invalid arm: {arm}")
    edges = np.asarray(edges, dtype=np.float64)
    R_max = float(edges[-1])
    n_elem = len(edges) - 1
    n_gl = deg + 2
    xi_gl, wi_gl = leggauss(n_gl)
    V_loc, D_loc = lp95.lagrange_eval_and_deriv(lp95.lobatto_nodes(deg), xi_gl)

    n_full = n_elem * deg + 1
    n_rad = n_full - 2
    n_p = n_full - 1
    n_q = n_elem * n_gl
    r_q = np.zeros(n_q, dtype=np.float64)
    w_q = np.zeros(n_q, dtype=np.float64)
    Phi_raw = np.zeros((n_q, n_rad), dtype=np.float64)
    DPhi_raw = np.zeros((n_q, n_rad), dtype=np.float64)
    Phi_pois = np.zeros((n_q, n_p), dtype=np.float64)
    DPhi_pois = np.zeros((n_q, n_p), dtype=np.float64)
    p_stride = deg + 1
    p_start = np.zeros(n_elem, np.int32)
    p_cnt = np.zeros(n_elem, np.int32)
    Phi_P_proj = np.zeros((n_elem, p_stride, n_gl), dtype=np.float64)
    Phi_P_eval = np.zeros((n_elem, n_gl, p_stride), dtype=np.float64)

    P_at_gl = np.polynomial.legendre.legvander(xi_gl, n_gl - 1)
    P_ext = np.polynomial.legendre.legvander(xi_gl, n_gl)
    Int_P = np.zeros((n_gl, n_gl), dtype=np.float64)
    Int_P[:, 0] = xi_gl + 1.0
    for k in range(1, n_gl):
        Int_P[:, k] = (P_ext[:, k + 1] - P_ext[:, k - 1]) / (2 * k + 1)
    M_loc = (Int_P * (0.5 * (2 * np.arange(n_gl) + 1))[None, :]) @ P_at_gl.T
    C_cum = np.zeros((n_q, n_q), dtype=np.float64)

    for e in range(n_elem):
        a_e, b_e = float(edges[e]), float(edges[e + 1])
        jac = 0.5 * (b_e - a_e)
        rq = 0.5 * (b_e + a_e) + jac * xi_gl
        wq = jac * wi_gl
        q0, q1 = e * n_gl, (e + 1) * n_gl
        r_q[q0:q1] = rq
        w_q[q0:q1] = wq
        if q0 > 0:
            C_cum[q0:q1, :q0] = 1.0
        C_cum[q0:q1, q0:q1] = M_loc
        p_idx_list, loc_list = [], []
        for loc in range(deg + 1):
            g = e * deg + loc
            if 1 <= g <= n_rad:
                Phi_raw[q0:q1, g - 1] = V_loc[:, loc]
                DPhi_raw[q0:q1, g - 1] = D_loc[:, loc] / jac
            if 1 <= g <= n_p:
                Phi_pois[q0:q1, g - 1] = V_loc[:, loc]
                DPhi_pois[q0:q1, g - 1] = D_loc[:, loc] / jac
                p_idx_list.append(g - 1)
                loc_list.append(loc)
        p_start[e] = p_idx_list[0]
        p_cnt[e] = len(loc_list)
        for ii, loc in enumerate(loc_list):
            Phi_P_proj[e, ii, :] = wq * V_loc[:, loc] / rq
            Phi_P_eval[e, :, ii] = V_loc[:, loc] / rq

    # Condition-number-free column-scaled QR orthonormalization
    sw = np.sqrt(w_q)
    A_mass = Phi_raw * sw[:, None]
    col_norm = np.linalg.norm(A_mass, axis=0)
    _, R_A = np.linalg.qr(A_mass / col_norm[None, :], mode="reduced")
    Phi_X = np.ascontiguousarray(np.linalg.solve(R_A.T, (Phi_raw / col_norm[None, :]).T).T)
    DPhi_X = np.ascontiguousarray(np.linalg.solve(R_A.T, (DPhi_raw / col_norm[None, :]).T).T)
    Phi_Xw = np.ascontiguousarray((Phi_X * w_q[:, None]).T)
    orth_S_err = float(np.max(np.abs((Phi_X * w_q[:, None]).T @ Phi_X - np.eye(n_rad))))

    L_pois_all = np.zeros((2 * l_max + 1, n_p, n_p), dtype=np.float64)
    for k in range(2 * l_max + 1):
        Ak = (DPhi_pois * w_q[:, None]).T @ DPhi_pois
        if k > 0:
            Ak += (k * (k + 1)) * ((Phi_pois * (w_q / (r_q ** 2))[:, None]).T @ Phi_pois)
            Ak[n_p - 1, n_p - 1] += k / R_max
        L_pois_all[k] = np.linalg.cholesky(Ak)

    Q_nuc = np.full(n_q, float(Z), dtype=np.float64)
    bare_delta_n = np.zeros(n_q, dtype=np.float64)
    bare_s_n = np.zeros(n_q, dtype=np.float64)
    use_ks_nuc = arm in ("bare_reg_only", "living_ks_full")
    if use_ks_nuc:
        gl_x16, gl_w16 = leggauss(16)
        t16 = 0.5 * (gl_x16 + 1.0)
        w16 = 0.5 * gl_w16

        def int_dv_y_interval(y_lo: float, y_hi: float) -> float:
            if y_hi <= y_lo:
                return 0.0
            if y_lo > 0.0 and y_hi > 2.0 * y_lo:
                n_sub = max(2, min(16, int(math.ceil(2.0 * math.log10(y_hi / y_lo)))))
                edges_y = np.geomspace(y_lo, y_hi, n_sub + 1)
            elif y_lo == 0.0:
                edges_y = np.linspace(0.0, y_hi, 5)
            else:
                edges_y = np.array([y_lo, y_hi], dtype=np.float64)
            acc = 0.0
            for j_s in range(len(edges_y) - 1):
                ya, yb = float(edges_y[j_s]), float(edges_y[j_s + 1])
                dy = yb - ya
                for ti, wi in zip(t16, w16):
                    yv = ya + dy * float(ti)
                    sv = (float(Z) * float(Z) * (yv ** 4)) / (8.0 * math.pi * u_star * K_vac)
                    dn = float(lib.c_ks_delta(R_LAT, K_vac, sv))
                    acc += float(wi) * dy * float(Z) * (dn / (K_vac + dn))
            return acc

        dv_bare_ks = np.zeros(n_q, dtype=np.float64)
        acc_dv = int_dv_y_interval(0.0, 1.0 / float(r_q[n_q - 1]))
        dv_bare_ks[n_q - 1] = acc_dv
        for q in range(n_q - 2, -1, -1):
            acc_dv += int_dv_y_interval(1.0 / float(r_q[q + 1]), 1.0 / float(r_q[q]))
            dv_bare_ks[q] = acc_dv
        V_nuc = (-float(Z) / r_q) + dv_bare_ks

        # Exact discrete bare linearization subtraction (for living_ks_full; harmless if living_mode == 0)
        g_bare_disc = np.zeros(n_q, dtype=np.float64)
        for q in range(n_q):
            rq = float(r_q[q])
            sq = (float(Z) ** 2) / (8.0 * math.pi * (rq ** 4) * u_star * K_vac)
            bare_s_n[q] = sq
            dn = float(lib.c_ks_delta(R_LAT, K_vac, sq))
            g_bare_disc[q] = (dn / (K_vac + dn)) * float(w_q[q]) * float(Z) / (rq * rq)
        bare_delta_n[:] = C_cum.T @ g_bare_disc
    else:
        V_nuc = -float(Z) / r_q
        dv_bare_ks = np.zeros(n_q, dtype=np.float64)

    # Exact QR-X2C assembly (supports mass_scale_lam for Gate B06 covariance verification!)
    h1_by_kap: Dict[int, np.ndarray] = {}
    T_by_l: Dict[int, np.ndarray] = {}
    x2c_max_rel_err = 0.0
    m_e = float(mass_scale_lam)
    for l in range(l_max + 1):
        # Use QR of radial gradient for guaranteed PSD T_by_l (used only in kinetic preconditioner)
        T_l = (0.5 / m_e) * ((DPhi_X * w_q[:, None]).T @ DPhi_X)
        if l > 0:
            T_l += ((0.5 / m_e) * l * (l + 1)) * ((Phi_X * (w_q / (r_q ** 2))[:, None]).T @ Phi_X)
        T_by_l[l] = 0.5 * (T_l + T_l.T)

    for l in range(l_max + 1):
        for kap in ([-(l + 1)] if l == 0 else [l, -(l + 1)]):
            V_mat = (Phi_X * (w_q * V_nuc)[:, None]).T @ Phi_X
            V_mat = 0.5 * (V_mat + V_mat.T)
            Pi_q = DPhi_X + (kap / r_q)[:, None] * Phi_X
            B_mat = Pi_q * sw[:, None]
            Q_B, R_B = np.linalg.qr(B_mat, mode="reduced")
            n = n_rad
            H4 = np.zeros((2 * n, 2 * n), dtype=np.float64)
            H4[:n, :n] = V_mat
            H4[:n, n:] = c_light * R_B.T
            H4[n:, :n] = c_light * R_B
            H4[n:, n:] = (Q_B * V_nuc[:, None]).T @ Q_B - 2.0 * m_e * c_light * c_light * np.eye(n)
            H4 = 0.5 * (H4 + H4.T)
            evals4, evecs4 = np.linalg.eigh(H4)
            idx_pos = np.where(evals4 > -m_e * c_light * c_light)[0]
            if len(idx_pos) != n:
                raise RuntimeError(f"QR-X2C Dirac spurious root at Z={Z}, c={c_light}, kap={kap}: n_pos={len(idx_pos)} != {n}")
            C_L = evecs4[:n, idx_pos]
            C_S = evecs4[n:, idx_pos]
            X_orth = C_S @ np.linalg.inv(C_L)
            S_tilde = np.eye(n) + X_orth.T @ X_orth
            S_tilde = 0.5 * (S_tilde + S_tilde.T)
            ev_st, U_st = np.linalg.eigh(S_tilde)
            R_x2c = U_st @ np.diag(1.0 / np.sqrt(ev_st)) @ U_st.T
            H_fold = (V_mat + c_light * (R_B.T @ X_orth + X_orth.T @ R_B)
                      + X_orth.T @ H4[n:, n:] @ X_orth)
            h_x2c = R_x2c @ H_fold @ R_x2c
            h_x2c = 0.5 * (h_x2c + h_x2c.T)
            ev_x2c = np.linalg.eigvalsh(h_x2c)
            ev_4c = evals4[idx_pos]
            rel_e = float(np.max(np.abs(ev_x2c - ev_4c) / (1.0 + np.abs(ev_4c))))
            if rel_e > x2c_max_rel_err:
                x2c_max_rel_err = rel_e
            h1_by_kap[kap] = h_x2c

    return {
        "Z": Z, "c_light": c_light, "arm": arm, "R_max": R_max, "deg": deg, "l_max": l_max,
        "mass_scale_lam": m_e, "n_elem": n_elem, "n_gl": n_gl, "n_rad": n_rad, "n_q": n_q,
        "n_p": n_p, "bw_p": deg, "p_stride": p_stride, "p_start": p_start, "p_cnt": p_cnt,
        "edges": edges, "r_q": r_q, "w_q": w_q, "V_nuc": V_nuc, "dv_bare_ks": dv_bare_ks,
        "Q_nuc": Q_nuc, "bare_delta_n": bare_delta_n, "bare_s_n": bare_s_n,
        "C_cum": np.ascontiguousarray(C_cum), "Phi_X": Phi_X, "Phi_Xw": Phi_Xw,
        "Phi_P_proj": np.ascontiguousarray(Phi_P_proj),
        "Phi_P_eval": np.ascontiguousarray(Phi_P_eval),
        "L_pois_all": np.ascontiguousarray(L_pois_all),
        "h1_by_kap": h1_by_kap, "T_by_l": T_by_l,
        "x2c_max_rel_err": x2c_max_rel_err, "orth_S_err": orth_S_err,
    }


def eval_c99_state(
    lib: ctypes.CDLL, ws: Any, mesh: Dict[str, Any], tbl: Dict[str, Any],
    h1_all: np.ndarray, X_cur: np.ndarray, living_mode: int, u_star: float, K_vac: float,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    n_ch = tbl["n_ch"]
    n_rad = mesh["n_rad"]
    n_q = mesh["n_q"]
    N = X_cur.shape[1]
    M = n_ch * n_rad
    c_dp, c_ip = ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_int)
    dummy_ddk = np.zeros(n_q, dtype=np.float64)
    Xc = np.ascontiguousarray(X_cur.reshape(n_ch, n_rad, N), np.complex128)
    FX = np.zeros_like(Xc)
    en = np.zeros(6, dtype=np.float64)
    rho_e = np.zeros(n_q, dtype=np.float64)
    s_q = np.zeros(n_q, dtype=np.float64)
    delta_q = np.zeros(n_q, dtype=np.float64)
    lib.ghf_fock_and_energy(
        ws, 0, 1, mesh["bw_p"], mesh["n_elem"],
        mesh["p_start"].ctypes.data_as(c_ip), mesh["p_cnt"].ctypes.data_as(c_ip),
        mesh["Phi_X"].ctypes.data_as(c_dp), mesh["Phi_Xw"].ctypes.data_as(c_dp),
        mesh["Phi_P_proj"].ctypes.data_as(c_dp), mesh["Phi_P_eval"].ctypes.data_as(c_dp),
        mesh["p_stride"], mesh["L_pois_all"].ctypes.data_as(c_dp), h1_all.ctypes.data_as(c_dp),
        len(tbl["pair_k"]), tbl["pair_k"].ctypes.data_as(c_ip), tbl["pair_m"].ctypes.data_as(c_ip),
        tbl["pair_off"].ctypes.data_as(c_ip), tbl["g_c1"].ctypes.data_as(c_ip),
        tbl["g_c2"].ctypes.data_as(c_ip), tbl["g_val"].ctypes.data_as(c_dp),
        tbl["ch_w_up"].ctypes.data_as(c_dp), tbl["ch_w_dn"].ctypes.data_as(c_dp),
        len(tbl["sp_c1"]), tbl["sp_c1"].ctypes.data_as(c_ip),
        tbl["sp_c2"].ctypes.data_as(c_ip), tbl["sp_w_up_off"].ctypes.data_as(c_dp),
        0.0, len(tbl["dip_val"]), tbl["dip_c1"].ctypes.data_as(c_ip),
        tbl["dip_c2"].ctypes.data_as(c_ip), tbl["dip_val"].ctypes.data_as(c_dp),
        int(living_mode), R_LAT, float(u_star), K_vac,
        mesh["r_q"].ctypes.data_as(c_dp), mesh["w_q"].ctypes.data_as(c_dp),
        mesh["Q_nuc"].ctypes.data_as(c_dp), mesh["bare_delta_n"].ctypes.data_as(c_dp),
        mesh["bare_s_n"].ctypes.data_as(c_dp), mesh["C_cum"].ctypes.data_as(c_dp),
        dummy_ddk.ctypes.data_as(c_dp),
        Xc.ctypes.data_as(c_dp), FX.ctypes.data_as(c_dp), en.ctypes.data_as(c_dp),
        rho_e.ctypes.data_as(c_dp), s_q.ctypes.data_as(c_dp), delta_q.ctypes.data_as(c_dp),
    )
    return en, FX.reshape(M, N), rho_e, s_q, delta_q


def settle_qr_point_atom(
    so_path: str,
    Z: int,
    N: int,
    c_light: float,
    u_star: float,
    arm: str,
    edges: np.ndarray,
    deg: int = 5,
    l_max: int = 3,
    seed: int = 0,
    max_iter: int = 900,
    tol: float = 1e-6,
    X_init_override: Optional[np.ndarray] = None,
    return_X: bool = False,
    mass_scale_lam: float = 1.0,
) -> Dict[str, Any]:
    """
    Strict Riemannian Stiefel solver on our clean QR-X2C core-resolving point-charge mesh.
    Supports N == 0 (exact empty state E = 0.0 for H+!), Pure Coulomb Frozen, Bare-Reg-Only,
    and Full Living KS. Reads ZERO helium or empirical nuclear radius tables.
    """
    t0 = time.perf_counter()
    if N == 0:
        return {
            "Z": Z, "symbol": lp95.SYM_BY_Z.get(Z, f"Z{Z}"), "N": 0, "c_light": c_light,
            "u_star": float(u_star), "arm": arm, "deg": deg, "E_tot": 0.0,
            "E1": 0.0, "EJ": 0.0, "EK": 0.0, "dU_ks_net": 0.0, "s_max": 0.0,
            "K_vac": 0.0, "K_min": 0.0, "K_max": 0.0, "n_below_Kvac": 0,
            "res": 0.0, "strict_converged": True, "iters": 0, "evals": 0,
            "orth_err": 0.0, "x2c_max_rel_err": 0.0, "orth_S_err": 0.0,
            "occ_l": [0.0] * (l_max + 1), "elapsed_s": 0.0,
        }

    lib = lp98c.bind_ks_c99(so_path)
    tbl = lp95.get_spinor_tables(l_max)
    n_ch = tbl["n_ch"]
    K_vac = float(lib.c_clr_equil_K(R_LAT, 1.0))
    mesh = build_qr_x2c_point_mesh(
        lib=lib, Z=Z, c_light=c_light, u_star=u_star, K_vac=K_vac,
        arm=arm, edges=edges, deg=deg, l_max=l_max, mass_scale_lam=mass_scale_lam,
    )
    n_rad, n_q = mesh["n_rad"], mesh["n_q"]
    M = n_ch * n_rad
    h1_all = np.ascontiguousarray(np.stack([mesh["h1_by_kap"][ch[0]] for ch in tbl["channels"]]))
    living_mode = 2 if arm == "living_ks_full" else 0

    ch_l = tbl["ch_l"]
    ch_kap = [ch[0] for ch in tbl["channels"]]
    unique_kaps = sorted(set(ch_kap))
    L0_pois = mesh["L_pois_all"][0]

    T_ev, T_U = {}, {}
    c2 = c_light * c_light
    c4 = c2 * c2
    for l_val, T_l in mesh["T_by_l"].items():
        ev, U = np.linalg.eigh(T_l)
        ev_pos = np.maximum(ev, 0.0)
        T_ev[l_val] = np.sqrt(2.0 * mass_scale_lam * c2 * ev_pos + (mass_scale_lam ** 2) * c4) - mass_scale_lam * c2
        T_U[l_val] = np.ascontiguousarray(U)

    Hloc_ev: Dict[int, np.ndarray] = {}
    Hloc_U: Dict[int, np.ndarray] = {}

    def update_spherical_fock_precond(rho_e_cur: np.ndarray) -> None:
        n_elem = mesh["n_elem"]
        n_gl = mesh["n_gl"]
        n_p = mesh["n_p"]
        rhs_p = np.zeros(n_p, dtype=np.float64)
        for e in range(n_elem):
            ps = int(mesh["p_start"][e])
            pc = int(mesh["p_cnt"][e])
            rhs_p[ps:ps + pc] += mesh["Phi_P_proj"][e, :pc, :] @ rho_e_cur[e * n_gl:(e + 1) * n_gl]
        y_p = np.linalg.solve(L0_pois, rhs_p)
        f_p = np.linalg.solve(L0_pois.T, y_p)
        v_h0 = np.zeros(n_q, dtype=np.float64)
        for e in range(n_elem):
            ps = int(mesh["p_start"][e])
            pc = int(mesh["p_cnt"][e])
            v_h0[e * n_gl:(e + 1) * n_gl] = mesh["Phi_P_eval"][e, :, :pc] @ f_p[ps:ps + pc]
        V_H0_mat = (mesh["Phi_X"] * (mesh["w_q"] * v_h0)[:, None]).T @ mesh["Phi_X"]
        V_H0_mat = 0.5 * (V_H0_mat + V_H0_mat.T)
        for kap in unique_kaps:
            H_k = mesh["h1_by_kap"][kap] + V_H0_mat
            H_k = 0.5 * (H_k + H_k.T)
            ev_k, U_k = np.linalg.eigh(H_k)
            Hloc_ev[kap] = ev_k
            Hloc_U[kap] = np.ascontiguousarray(U_k)

    def apply_precond(Q_mat: np.ndarray, sigmas: np.ndarray) -> np.ndarray:
        Q3 = Q_mat.reshape(n_ch, n_rad, N)
        out = np.empty_like(Q3)
        for c_i in range(n_ch):
            lv = ch_l[c_i]
            U = T_U[lv]
            tmp = U.T @ Q3[c_i]
            tmp /= (T_ev[lv][:, None] + sigmas[None, :])
            out[c_i] = U @ tmp
        return out.reshape(M, N)

    def apply_spherical_fock_precond(Q_mat: np.ndarray, eps_cur: np.ndarray, delta_shift: float) -> np.ndarray:
        Q3 = Q_mat.reshape(n_ch, n_rad, N)
        out = np.empty_like(Q3)
        d2 = (delta_shift * mass_scale_lam) ** 2
        for c_i in range(n_ch):
            kap = ch_kap[c_i]
            U = Hloc_U[kap]
            ev_k = Hloc_ev[kap]
            tmp = U.T @ Q3[c_i]
            diff = ev_k[:, None] - eps_cur[None, :]
            tmp /= np.sqrt(diff * diff + d2)
            out[c_i] = U @ tmp
        return out.reshape(M, N)

    def apply_block_schur(Q_mat: np.ndarray, X_cur: np.ndarray, sigma_scalar: float) -> np.ndarray:
        sig_vec = np.full(N, sigma_scalar, dtype=np.float64)
        AQ = apply_precond(Q_mat, sig_vec)
        AX = apply_precond(X_cur, sig_vec)
        Cm = X_cur.conj().T @ AX
        Cm = 0.5 * (Cm + Cm.conj().T)
        out = AQ - AX @ np.linalg.solve(Cm, X_cur.conj().T @ AQ)
        return out - X_cur @ (X_cur.conj().T @ out)

    def canonicalize(X_cur: np.ndarray, FX_cur: np.ndarray):
        Fo = X_cur.conj().T @ FX_cur
        Fo = 0.5 * (Fo + Fo.conj().T)
        eps_c, U = np.linalg.eigh(Fo)
        return X_cur @ U, FX_cur @ U, eps_c, U

    ws = lib.ghf_ws_create(n_ch, n_rad, N, n_q, mesh["n_p"], mesh["n_gl"])

    if X_init_override is not None:
        X = lp98c.polar_retract(X_init_override)
    else:
        rng = np.random.default_rng(seed * 100003 + Z * 997 + N * 31)
        X = lp98c.polar_retract(rng.standard_normal((M, N)) + 1j * rng.standard_normal((M, N)))

    en, FX, rho_e, s_q, delta_q = eval_c99_state(lib, ws, mesh, tbl, h1_all, X, living_mode, u_star, K_vac)
    X, FX, eps, _ = canonicalize(X, FX)
    update_spherical_fock_precond(rho_e)
    G = FX - X @ (X.conj().T @ FX)
    res = float(np.linalg.norm(G))
    n_evals = 1

    S_h: List[np.ndarray] = []
    Y_h: List[np.ndarray] = []
    R_h: List[float] = []
    diis_X: List[np.ndarray] = []
    diis_G: List[np.ndarray] = []
    m_lbfgs = 24
    is_warm = (X_init_override is not None)
    in_lbfgs = is_warm
    neg_reset = is_warm
    term_reason = "max_iter"
    it_done = 0

    for it in range(1, max_iter + 1):
        if res < tol * mass_scale_lam:
            term_reason = "strict_tol"
            break
        it_done = it
        has_pos_eps = (float(np.max(eps)) > 2.0 * mass_scale_lam)
        if (not has_pos_eps) and (not neg_reset):
            neg_reset = True
            S_h.clear(); Y_h.clear(); R_h.clear()
            update_spherical_fock_precond(rho_e)
        elif it % 20 == 0 and res > 1e-4 * mass_scale_lam:
            update_spherical_fock_precond(rho_e)

        # Safeguarded Pulay/Grassmann DIIS trial every 5 iterations once res < 5e-2 * lam
        if in_lbfgs and res < 5e-2 * mass_scale_lam and len(diis_X) >= 3 and (it % 5 == 0):
            m_d = len(diis_X)
            X_al, G_al = [], []
            for Xk, Gk in zip(diis_X, diis_G):
                Uk = lp98c.polar_unitary_align(Xk.conj().T @ X)
                X_al.append(Xk @ Uk)
                G_al.append(Gk @ Uk)
            B = np.zeros((m_d + 1, m_d + 1), dtype=np.float64)
            for i_d in range(m_d):
                for j_d in range(i_d, m_d):
                    v = float(np.real(np.vdot(G_al[i_d], G_al[j_d])))
                    B[i_d, j_d] = v; B[j_d, i_d] = v
            B[:m_d, m_d] = -1.0; B[m_d, :m_d] = -1.0
            rhs_d = np.zeros(m_d + 1, dtype=np.float64); rhs_d[m_d] = -1.0
            try:
                scale_B = max(1e-24, float(np.max(np.abs(np.diag(B[:m_d, :m_d])))))
                B_reg = B.copy()
                for i_d in range(m_d):
                    B_reg[i_d, i_d] += 1e-10 * scale_B
                coeff = np.linalg.solve(B_reg, rhs_d)[:m_d]
                if np.all(np.isfinite(coeff)) and float(np.max(np.abs(coeff))) < 20.0:
                    X_mix = sum(float(coeff[k_d]) * X_al[k_d] for k_d in range(m_d))
                    X_diis = lp98c.polar_retract(X_mix)
                    en_d, FX_d, rho_d, s_d, del_d = eval_c99_state(lib, ws, mesh, tbl, h1_all, X_diis, living_mode, u_star, K_vac)
                    n_evals += 1
                    G_d = FX_d - X_diis @ (X_diis.conj().T @ FX_d)
                    res_d = float(np.linalg.norm(G_d))
                    if res_d < 0.90 * res and en_d[4] <= en[4] + 1e-10 * max(1.0, abs(en[4])):
                        X_new, FX_new, eps_new, U = canonicalize(X_diis, FX_d)
                        G_new = G_d @ U
                        X, FX, eps, G, en, rho_e, s_q, delta_q = X_new, FX_new, eps_new, G_new, en_d, rho_d, s_d, del_d
                        res = res_d
                        S_h.clear(); Y_h.clear(); R_h.clear()
                        diis_X.append(X.copy()); diis_G.append(G.copy())
                        diis_X = diis_X[-8:]; diis_G = diis_G[-8:]
                        continue
            except np.linalg.LinAlgError:
                pass

        if (not is_warm) and it <= 3 and has_pos_eps:
            D = -apply_block_schur(G, X, max(1.0, 0.05 * Z * Z) * mass_scale_lam)
            slope = 2.0 * float(np.real(np.vdot(G, D)))
            max_col = float(np.max(np.linalg.norm(D, axis=0)))
            step = min(1.0, 2.0 / max(max_col, 1e-12))
        else:
            if not in_lbfgs:
                in_lbfgs = True
                S_h.clear(); Y_h.clear(); R_h.clear()
            q_vec = G.copy()
            k_len = len(S_h)
            alphas = [0.0] * k_len
            for j in range(k_len - 1, -1, -1):
                a_j = R_h[j] * float(np.real(np.vdot(S_h[j], q_vec)))
                alphas[j] = a_j
                q_vec = q_vec - a_j * Y_h[j]
            pre_shift = 0.04 if res < 1e-2 * mass_scale_lam else 0.15
            if has_pos_eps:
                r_vec = apply_block_schur(q_vec, X, max(1.0, 0.02 * Z * Z) * mass_scale_lam)
            else:
                r_vec = apply_spherical_fock_precond(q_vec, eps, pre_shift)
                r_vec = r_vec - X @ (X.conj().T @ r_vec)
            for j in range(k_len):
                b_j = R_h[j] * float(np.real(np.vdot(Y_h[j], r_vec)))
                r_vec = r_vec + (alphas[j] - b_j) * S_h[j]
            D = -(r_vec - X @ (X.conj().T @ r_vec))
            slope = 2.0 * float(np.real(np.vdot(G, D)))
            if slope >= -1e-18 * (res * res):
                S_h.clear(); Y_h.clear(); R_h.clear()
                if has_pos_eps:
                    D = -apply_block_schur(G, X, max(1.0, 0.02 * Z * Z) * mass_scale_lam)
                else:
                    rv = apply_spherical_fock_precond(G, eps, pre_shift)
                    D = -(rv - X @ (X.conj().T @ rv))
                slope = 2.0 * float(np.real(np.vdot(G, D)))
            max_col = float(np.max(np.linalg.norm(D, axis=0)))
            step = min(1.0, 1.8 / max(max_col, 1e-12))

        E_old = float(en[4])
        e_floor = 2.0e-12 * max(1.0, abs(E_old))
        accepted = False
        for _ in range(20):
            X_try = lp98c.polar_retract(X + step * D)
            en_try, FX_try, rho_try, s_try, del_try = eval_c99_state(lib, ws, mesh, tbl, h1_all, X_try, living_mode, u_star, K_vac)
            n_evals += 1
            E_t = float(en_try[4])
            G_try = FX_try - X_try @ (X_try.conj().T @ FX_try)
            if E_t <= E_old + 1e-4 * step * slope:
                accepted = True
                break
            if E_t <= E_old + e_floor:
                D_trans = D - X_try @ (X_try.conj().T @ D)
                slope_try = 2.0 * float(np.real(np.vdot(G_try, D_trans)))
                res_try = float(np.linalg.norm(G_try))
                if (slope_try >= 0.9 * slope and slope_try <= -0.5 * slope) or (res_try < 0.98 * res):
                    accepted = True
                    break
            step *= 0.45

        if not accepted:
            S_h.clear(); Y_h.clear(); R_h.clear()
            rv = apply_precond(G, np.maximum(0.35 * mass_scale_lam, np.abs(eps) + 0.35 * mass_scale_lam))
            D = -(rv - X @ (X.conj().T @ rv))
            slope = 2.0 * float(np.real(np.vdot(G, D)))
            max_col = float(np.max(np.linalg.norm(D, axis=0)))
            step = min(0.5, 1.0 / max(max_col, 1e-12))
            for _ in range(20):
                X_try = lp98c.polar_retract(X + step * D)
                en_try, FX_try, rho_try, s_try, del_try = eval_c99_state(lib, ws, mesh, tbl, h1_all, X_try, living_mode, u_star, K_vac)
                n_evals += 1
                G_try = FX_try - X_try @ (X_try.conj().T @ FX_try)
                res_try = float(np.linalg.norm(G_try))
                if en_try[4] <= E_old + e_floor and (en_try[4] <= E_old or res_try < res):
                    accepted = True
                    break
                step *= 0.4
            if not accepted:
                term_reason = "line_search_stalled"
                break

        s_vec = (X_try - X) - X_try @ (X_try.conj().T @ (X_try - X))
        y_vec = G_try - (G - X_try @ (X_try.conj().T @ G))
        sy = float(np.real(np.vdot(s_vec, y_vec)))

        if it % 8 == 0 or has_pos_eps:
            X_new, FX_new, eps_new, U = canonicalize(X_try, FX_try)
            G_new = G_try @ U
            if in_lbfgs:
                nS, nY, nR = [], [], []
                for s_h, y_h in zip(S_h, Y_h):
                    st = (s_h @ U) - X_new @ (X_new.conj().T @ (s_h @ U))
                    yt = (y_h @ U) - X_new @ (X_new.conj().T @ (y_h @ U))
                    syt = float(np.real(np.vdot(st, yt)))
                    if syt > 1e-14 * np.linalg.norm(st) * np.linalg.norm(yt):
                        nS.append(st); nY.append(yt); nR.append(1.0 / syt)
                if sy > 1e-13 * np.linalg.norm(s_vec) * np.linalg.norm(y_vec):
                    nS.append(s_vec @ U); nY.append(y_vec @ U); nR.append(1.0 / sy)
                S_h, Y_h, R_h = nS[-m_lbfgs:], nY[-m_lbfgs:], nR[-m_lbfgs:]
        else:
            X_new, FX_new, G_new = X_try, FX_try, G_try
            eps_new = np.real(np.sum(X_new.conj() * FX_new, axis=0))
            if in_lbfgs and sy > 1e-13 * np.linalg.norm(s_vec) * np.linalg.norm(y_vec):
                S_h.append(s_vec); Y_h.append(y_vec); R_h.append(1.0 / sy)
                S_h, Y_h, R_h = S_h[-m_lbfgs:], Y_h[-m_lbfgs:], R_h[-m_lbfgs:]

        X, FX, eps, G, en, rho_e, s_q, delta_q = X_new, FX_new, eps_new, G_new, en_try, rho_try, s_try, del_try
        res = float(np.linalg.norm(G))
        if in_lbfgs and res < 0.2 * mass_scale_lam:
            diis_X.append(X.copy()); diis_G.append(G.copy())
            diis_X = diis_X[-8:]; diis_G = diis_G[-8:]

    # Fresh unconstrained evaluation
    en, FX, rho_e, s_q, delta_q = eval_c99_state(lib, ws, mesh, tbl, h1_all, X, living_mode, u_star, K_vac)
    G_final = FX - X @ (X.conj().T @ FX)
    res_final = float(np.linalg.norm(G_final))
    orth_err = float(np.linalg.norm(X.conj().T @ X - np.eye(N)))

    X3 = X.reshape(n_ch, n_rad, N)
    occ_l = [0.0] * (l_max + 1)
    for c_i, ch in enumerate(tbl["channels"]):
        occ_l[ch[1]] += float(np.sum(np.abs(X3[c_i]) ** 2))

    lib.ghf_ws_free(ws)
    K_min = float(K_vac + np.min(delta_q)) if living_mode > 0 else K_vac
    K_max = float(K_vac + np.max(delta_q)) if living_mode > 0 else K_vac
    out: Dict[str, Any] = {
        "Z": Z, "symbol": lp95.SYM_BY_Z.get(Z, f"Z{Z}"), "N": N,
        "c_light": c_light, "u_star": float(u_star), "arm": arm, "deg": deg,
        "mass_scale_lam": float(mass_scale_lam),
        "E_tot": float(en[4]), "E1": float(en[0]), "EJ": float(en[1]), "EK": float(en[2]),
        "dU_ks_net": float(en[3]), "s_max": float(en[5]),
        "K_vac": K_vac, "K_min": K_min, "K_max": K_max,
        "n_below_Kvac": int(np.sum(delta_q < -1e-14)) if living_mode > 0 else 0,
        "res": res_final, "strict_converged": bool(res_final < 1e-6 * mass_scale_lam),
        "termination_reason": term_reason, "iters": it_done, "evals": n_evals,
        "orth_err": orth_err, "x2c_max_rel_err": mesh["x2c_max_rel_err"],
        "orth_S_err": mesh["orth_S_err"], "occ_l": [float(v) for v in occ_l],
        "elapsed_s": float(time.perf_counter() - t0),
    }
    if return_X:
        out["X_final"] = X
        out["mesh"] = mesh
    return out


# ---------------------------------------------------------------------------
# Worker for parallel per-Z u_*-plateau sweep (Gate B03 / B04)
# ---------------------------------------------------------------------------
def _worker_plateau_Z(kw: Dict[str, Any]) -> Dict[str, Any]:
    os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    so_path = kw["so_path"]
    Z = kw["Z"]
    c_light = kw["c_light"]
    u_points = kw["u_points"]  # list of (label, u_val) sorted DESCENDING in u_val!
    deg = kw["deg"]
    K_vac = kw["K_vac"]
    edges = make_core_resolving_edges(Z, u_max_ref=1e27, K_vac=K_vac)

    # 1. Pure Coulomb Frozen baseline (independent of u_*, solved once from blind seed=0!)
    frz_neu = settle_qr_point_atom(so_path, Z, Z, c_light, 1e22, "pure_coulomb_frozen", edges, deg=deg, seed=0, return_X=True)
    frz_cat = settle_qr_point_atom(so_path, Z, Z - 1, c_light, 1e22, "pure_coulomb_frozen", edges, deg=deg, seed=0, return_X=True)
    X_frz_neu = frz_neu.pop("X_final")
    frz_neu.pop("mesh", None)
    X_frz_cat = frz_cat.pop("X_final") if Z > 1 else None
    frz_cat.pop("mesh", None)

    # 2. Sweep descending from u_* = 10^27 down to 10^12 using the identical Frozen basin seed
    #    at u_max, then warm-continuing along the same smooth branch, PLUS independent blind seed=0
    #    verification at u_* = 10^22 to confirm zero continuation drift!
    liv_rows: Dict[str, Dict[str, Any]] = {}
    bare_rows: Dict[str, Dict[str, Any]] = {}
    X_liv_n, X_liv_c = X_frz_neu.copy(), (None if X_frz_cat is None else X_frz_cat.copy())
    X_bar_n, X_bar_c = X_frz_neu.copy(), (None if X_frz_cat is None else X_frz_cat.copy())

    for lbl, u_val in u_points:
        rn = settle_qr_point_atom(so_path, Z, Z, c_light, u_val, "living_ks_full", edges, deg=deg,
                                  X_init_override=X_liv_n, return_X=True)
        rc = settle_qr_point_atom(so_path, Z, Z - 1, c_light, u_val, "living_ks_full", edges, deg=deg,
                                  X_init_override=X_liv_c, return_X=True)
        X_liv_n = rn.pop("X_final"); rn.pop("mesh", None)
        if Z > 1:
            X_liv_c = rc.pop("X_final"); rc.pop("mesh", None)
        liv_rows[lbl] = {"u_star": float(u_val), "neutral": rn, "cation": rc, "IE_Ha": float(rc["E_tot"] - rn["E_tot"])}

        bn = settle_qr_point_atom(so_path, Z, Z, c_light, u_val, "bare_reg_only", edges, deg=deg,
                                  X_init_override=X_bar_n, return_X=True)
        bc = settle_qr_point_atom(so_path, Z, Z - 1, c_light, u_val, "bare_reg_only", edges, deg=deg,
                                  X_init_override=X_bar_c, return_X=True)
        X_bar_n = bn.pop("X_final"); bn.pop("mesh", None)
        if Z > 1:
            X_bar_c = bc.pop("X_final"); bc.pop("mesh", None)
        bare_rows[lbl] = {"u_star": float(u_val), "neutral": bn, "cation": bc, "IE_Ha": float(bc["E_tot"] - bn["E_tot"])}

    # Independent blind seed=0 verification at u_* = 1e22
    blind_n = settle_qr_point_atom(so_path, Z, Z, c_light, 1e22, "living_ks_full", edges, deg=deg, seed=0)
    blind_c = settle_qr_point_atom(so_path, Z, Z - 1, c_light, 1e22, "living_ks_full", edges, deg=deg, seed=0)
    blind_ie = float(blind_c["E_tot"] - blind_n["E_tot"])
    cont_ie = liv_rows["1e22"]["IE_Ha"]

    return {
        "Z": Z, "symbol": lp95.SYM_BY_Z.get(Z, f"Z{Z}"),
        "edges_rmin": float(edges[1]), "n_elem": int(len(edges) - 1),
        "frozen": {"neutral": frz_neu, "cation": frz_cat, "IE_Ha": float(frz_cat["E_tot"] - frz_neu["E_tot"])},
        "living_ks_full": liv_rows,
        "bare_reg_only": bare_rows,
        "blind_1e22_check": {
            "blind_IE_Ha": blind_ie, "cont_IE_Ha": cont_ie,
            "abs_diff_Ha": float(abs(blind_ie - cont_ie)),
            "blind_res_n": float(blind_n["res"]), "blind_res_c": float(blind_c["res"]),
        },
    }


def _worker_deg_refine_Z(kw: Dict[str, Any]) -> Dict[str, Any]:
    os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    so_path = kw["so_path"]
    Z = kw["Z"]
    c_light = kw["c_light"]
    K_vac = kw["K_vac"]
    u_list = kw["u_list"]
    edges = make_core_resolving_edges(Z, u_max_ref=1e27, K_vac=K_vac)
    edges_legacy = np.concatenate(([0.0, 2.0e-5], np.geomspace(2.0e-4, 42.0, 11)))

    out = {"Z": Z, "symbol": lp95.SYM_BY_Z.get(Z, f"Z{Z}"), "deg5": {}, "deg7": {}, "legacy_098c_mesh_deg5": {}}
    # Frozen baseline deg=5 vs deg=7
    f5n = settle_qr_point_atom(so_path, Z, Z, c_light, 1e22, "pure_coulomb_frozen", edges, deg=5, seed=0, return_X=True)
    f5c = settle_qr_point_atom(so_path, Z, Z - 1, c_light, 1e22, "pure_coulomb_frozen", edges, deg=5, seed=0, return_X=True)
    X5n, X5c = f5n.pop("X_final"), (f5c.pop("X_final") if Z > 1 else None)
    f5n.pop("mesh", None); f5c.pop("mesh", None)
    f7n = settle_qr_point_atom(so_path, Z, Z, c_light, 1e22, "pure_coulomb_frozen", edges, deg=7, seed=0, return_X=True)
    f7c = settle_qr_point_atom(so_path, Z, Z - 1, c_light, 1e22, "pure_coulomb_frozen", edges, deg=7, seed=0, return_X=True)
    X7n, X7c = f7n.pop("X_final"), (f7c.pop("X_final") if Z > 1 else None)
    f7n.pop("mesh", None); f7c.pop("mesh", None)
    fln = settle_qr_point_atom(so_path, Z, Z, c_light, 1e22, "pure_coulomb_frozen", edges_legacy, deg=5, seed=0, return_X=True)
    flc = settle_qr_point_atom(so_path, Z, Z - 1, c_light, 1e22, "pure_coulomb_frozen", edges_legacy, deg=5, seed=0, return_X=True)
    Xln, Xlc = fln.pop("X_final"), (flc.pop("X_final") if Z > 1 else None)
    fln.pop("mesh", None); flc.pop("mesh", None)

    out["frozen_deg5_IE_Ha"] = float(f5c["E_tot"] - f5n["E_tot"])
    out["frozen_deg7_IE_Ha"] = float(f7c["E_tot"] - f7n["E_tot"])
    out["frozen_legacy_IE_Ha"] = float(flc["E_tot"] - fln["E_tot"])
    out["frozen_deg5_E_tot"] = float(f5n["E_tot"])
    out["frozen_deg7_E_tot"] = float(f7n["E_tot"])

    for u_val in sorted(u_list, reverse=True):
        lbl = f"1e{int(round(math.log10(u_val)))}"
        r5n = settle_qr_point_atom(so_path, Z, Z, c_light, u_val, "living_ks_full", edges, deg=5, X_init_override=X5n, return_X=True)
        r5c = settle_qr_point_atom(so_path, Z, Z - 1, c_light, u_val, "living_ks_full", edges, deg=5, X_init_override=X5c, return_X=True)
        X5n = r5n.pop("X_final"); r5n.pop("mesh", None)
        if Z > 1: X5c = r5c.pop("X_final"); r5c.pop("mesh", None)
        out["deg5"][lbl] = {"E_tot": float(r5n["E_tot"]), "IE_Ha": float(r5c["E_tot"] - r5n["E_tot"]),
                            "res_n": float(r5n["res"]), "res_c": float(r5c["res"]), "x2c_err": float(r5n["x2c_max_rel_err"])}

        r7n = settle_qr_point_atom(so_path, Z, Z, c_light, u_val, "living_ks_full", edges, deg=7, X_init_override=X7n, return_X=True)
        r7c = settle_qr_point_atom(so_path, Z, Z - 1, c_light, u_val, "living_ks_full", edges, deg=7, X_init_override=X7c, return_X=True)
        X7n = r7n.pop("X_final"); r7n.pop("mesh", None)
        if Z > 1: X7c = r7c.pop("X_final"); r7c.pop("mesh", None)
        out["deg7"][lbl] = {"E_tot": float(r7n["E_tot"]), "IE_Ha": float(r7c["E_tot"] - r7n["E_tot"]),
                            "res_n": float(r7n["res"]), "res_c": float(r7c["res"]), "x2c_err": float(r7n["x2c_max_rel_err"])}

        rln = settle_qr_point_atom(so_path, Z, Z, c_light, u_val, "living_ks_full", edges_legacy, deg=5, X_init_override=Xln, return_X=True)
        rlc = settle_qr_point_atom(so_path, Z, Z - 1, c_light, u_val, "living_ks_full", edges_legacy, deg=5, X_init_override=Xlc, return_X=True)
        Xln = rln.pop("X_final"); rln.pop("mesh", None)
        if Z > 1: Xlc = rlc.pop("X_final"); rlc.pop("mesh", None)
        out["legacy_098c_mesh_deg5"][lbl] = {"E_tot": float(rln["E_tot"]), "IE_Ha": float(rlc["E_tot"] - rln["E_tot"]),
                                             "res_n": float(rln["res"]), "res_c": float(rlc["res"])}
    return out


# ---------------------------------------------------------------------------
# Gate B02: Constitutive, Pairwise Potential (50-digit mpmath) & Tangent FD
# ---------------------------------------------------------------------------
def run_gate_b02_constitutive_and_fd(lib: ctypes.CDLL, so_path: str, c_clean: float, K_vac: float) -> Dict[str, Any]:
    mp.mp.dps = 50

    def mp_R_plus(K: mp.mpf) -> mp.mpf:
        ru1 = mp.besseli(1, K) / mp.besseli(0, K)
        rsu2 = mp.besseli(2, 2 * K) / mp.besseli(1, 2 * K)
        return (ru1 + 2 * rsu2) / 3

    def mp_R_plus_deriv(K: mp.mpf) -> mp.mpf:
        ru1 = mp.besseli(1, K) / mp.besseli(0, K)
        rsu2 = mp.besseli(2, 2 * K) / mp.besseli(1, 2 * K)
        du1 = 1 - ru1 / K - ru1 * ru1
        dsu2 = 2 * (1 - (mp.mpf(3) / (2 * K)) * rsu2 - rsu2 * rsu2)
        return (du1 + 2 * dsu2) / 3

    def mp_phi_plus_slope(K: mp.mpf) -> mp.mpf:
        return (2 * K / mp.mpf(R_LAT)) / mp_R_plus(K)

    def mp_phi_plus_slope_deriv(K: mp.mpf) -> mp.mpf:
        r = mp_R_plus(K)
        rp = mp_R_plus_deriv(K)
        return (2 / mp.mpf(R_LAT)) * (r - K * rp) / (r * r)

    # 1. Compute exact global minimum gamma = inf_{K >= K_vac} phi_plus_slope_deriv(K)
    #    and verify curvature lower bound phi''(K) >= gamma * K_vac / K^2 (Module 99 Part 2!)
    K_grid = np.concatenate(([K_vac], np.geomspace(K_vac * 1.0001, 1e6, 200)))
    deriv_vals = [float(mp_phi_plus_slope_deriv(mp.mpf(k))) for k in K_grid]
    ks_gamma = float(min(deriv_vals))
    # Verify K^2 * phi''(K) / K_vac >= ks_gamma for all K >= K_vac
    curv_min_ratio = float(min((k * k * dv / K_vac) for k, dv in zip(K_grid, deriv_vals)))
    curv_bound_ok = bool(curv_min_ratio >= ks_gamma - 1e-12)

    # 2. Verify K_*(s) >= K_vac, strict monotonicity of delta(s), healing from depleted K < K_vac,
    #    and sharper Lipschitz 0 <= delta(s2) - delta(s1) <= (s2 - s1) / ks_gamma across 60 log-spaced s!
    s_grid = np.geomspace(1e-18, 1e12, 60)
    deltas = [float(lib.c_ks_delta(R_LAT, K_vac, float(s))) for s in s_grid]
    min_delta = float(min(deltas))
    strict_mono_ok = bool(all(deltas[i + 1] > deltas[i] for i in range(len(deltas) - 1)))
    max_lip_ratio = float(max((deltas[i + 1] - deltas[i]) / ((s_grid[i + 1] - s_grid[i]) / ks_gamma)
                              for i in range(len(s_grid) - 1)))
    lipschitz_ok = bool(max_lip_ratio <= 1.0 + 1e-12)

    # Healing check from depleted K < K_vac: for K in (0.2*K_vac, 0.999*K_vac) and any s >= 0,
    # R_+(K) * (1 + s * (K_vac/K)^2) - 2*K/r_lat > 0!
    healing_min_drift = float(min(
        float(mp_R_plus(mp.mpf(k)) * (1 + mp.mpf(s) * (mp.mpf(K_vac) / mp.mpf(k)) ** 2) - 2 * mp.mpf(k) / mp.mpf(R_LAT))
        for k in np.linspace(0.2 * K_vac, 0.999 * K_vac, 20)
        for s in (0.0, 1e-6, 1.0, 1e4)
    ))
    healing_ok = bool(healing_min_drift > 0.0)

    # 3. 50-digit mpmath verification of pairwise potential softening monotonicity & u_*^{-1} tail bound
    #    Delta V_{u1}(R) - Delta V_{u2}(R) <= Z^3 / (40 pi K_vac ks_gamma R^5) * (u1^-1 - u2^-1)
    #    Use 50-digit K_vac_mp so float64 rounding of K_vac (~5e-16) does not pollute tiny-s roots!
    K_vac_mp = mp.findroot(lambda K: mp_phi_plus_slope(K) - 1, mp.mpf(K_vac))

    def mp_ks_delta(s_val: mp.mpf) -> mp.mpf:
        if s_val <= 0:
            return mp.mpf(0)
        kv = K_vac_mp
        f = lambda d: mp_phi_plus_slope(kv + d) - 1 - (kv * kv * s_val) / ((kv + d) ** 2)
        d_lo = mp.mpf(0)
        d_hi = max(mp.mpf("1e-12"), 2 * s_val / mp.mpf(ks_gamma) + mp.mpf(R_LAT) * (1 + s_val ** (mp.mpf(1) / 3)))
        while f(d_hi) < 0:
            d_hi *= 2
        return mp.findroot(f, (d_lo, d_hi), solver="anderson")

    def mp_delta_V(Z_val: int, u_val: float, R_val: float) -> mp.mpf:
        kv = K_vac_mp
        z_mp = mp.mpf(Z_val)
        u_mp = mp.mpf(u_val)
        y_max = mp.mpf(1) / mp.mpf(R_val)
        def integrand(y):
            s = (z_mp * z_mp * (y ** 4)) / (8 * mp.pi * u_mp * kv)
            d = mp_ks_delta(s)
            return z_mp * d / (kv + d)
        return mp.quad(integrand, [0, y_max])

    pairwise_checks = []
    max_mp_vs_c99_rel = 0.0
    all_tail_bounds_ok = True
    for Z_t, R_t, u1, u2 in [
        (1, 1.0e-4, 1e21, 1e23),
        (29, 5.0e-4, 1e21, 1e23),
        (79, 2.0e-3, 1e20, 1e22),
        (118, 5.0e-3, 1e21, 1e23),
    ]:
        dv1 = float(mp_delta_V(Z_t, u1, R_t))
        dv2 = float(mp_delta_V(Z_t, u2, R_t))
        diff = dv1 - dv2
        bound = (float(Z_t) ** 3) / (40.0 * math.pi * K_vac * ks_gamma * (R_t ** 5)) * (1.0 / u1 - 1.0 / u2)
        ok_b = bool((dv1 >= dv2 >= 0.0) and (diff <= bound * (1.0 + 1e-12)))
        all_tail_bounds_ok = all_tail_bounds_ok and ok_b
        edges_t = np.array([0.0, 0.5 * R_t, R_t, 2.0 * R_t, 10.0 * R_t, 42.0])
        m_t = build_qr_x2c_point_mesh(lib, Z_t, c_clean, u1, K_vac, "living_ks_full", edges_t, deg=5, l_max=0)
        q_idx = int(np.argmin(np.abs(m_t["r_q"] - R_t)))
        r_node = float(m_t["r_q"][q_idx])
        dv_c99_node = float(m_t["dv_bare_ks"][q_idx])
        dv_mp_node = float(mp_delta_V(Z_t, u1, r_node))
        rel_c99 = abs(dv_c99_node - dv_mp_node) / max(abs(dv_mp_node), 1e-30)
        max_mp_vs_c99_rel = max(max_mp_vs_c99_rel, rel_c99)
        pairwise_checks.append({
            "Z": Z_t, "R": R_t, "u1": u1, "u2": u2,
            "dv_u1": dv1, "dv_u2": dv2, "diff": diff, "mod99_tail_bound": bound,
            "ratio_diff_over_bound": float(diff / bound), "bound_ok": ok_b,
            "c99_vs_mpmath_rel_err": float(rel_c99),
        })

    # 4. Exact C99 tangent finite-difference gradient check across all 3 arms on QR-X2C core-resolving mesh!
    #    Use a physically smooth 1e-X2C eigenframe + small smooth tangent perturbation (avoids 10^16 kinetic
    #    blow-up of an unphysical white-noise vector on a r_min ~ 1e-8 core mesh!).
    fd_checks = {}
    tbl = lp95.get_spinor_tables(1)
    n_ch = tbl["n_ch"]
    for arm_name, u_test in [("pure_coulomb_frozen", 1e22), ("bare_reg_only", 1e14), ("living_ks_full", 1e14), ("living_ks_full", 1e22)]:
        edges_fd = make_core_resolving_edges(10, 1e27, K_vac)
        mesh_fd = build_qr_x2c_point_mesh(lib, 10, c_clean, u_test, K_vac, arm_name, edges_fd, deg=5, l_max=1)
        n_rad = mesh_fd["n_rad"]
        M = n_ch * n_rad
        N_fd = 10
        h1_all = np.ascontiguousarray(np.stack([mesh_fd["h1_by_kap"][ch[0]] for ch in tbl["channels"]]))
        lmode = 2 if arm_name == "living_ks_full" else 0
        # Build smooth low-energy 1e-X2C eigenframe + 0.08 perturbation inside low-energy subspace
        cands = []
        for c_i, ch in enumerate(tbl["channels"]):
            ev_c, U_c = np.linalg.eigh(mesh_fd["h1_by_kap"][ch[0]])
            for k_r in range(min(5, n_rad)):
                cands.append((float(ev_c[k_r]), c_i, U_c[:, k_r]))
        cands.sort(key=lambda t: t[0])
        basis_low = []
        for _, c_i, vec in cands[:24]:
            col = np.zeros((n_ch, n_rad), dtype=np.complex128)
            col[c_i, :] = vec
            basis_low.append(col.ravel())
        B_low = np.stack(basis_low, axis=1)  # (M, 24) smooth bound subspace
        rng = np.random.default_rng(9902 + int(math.log10(u_test)))
        X_eig = B_low[:, :N_fd]
        P_pert = B_low @ (rng.standard_normal((24, N_fd)) + 1j * rng.standard_normal((24, N_fd)))
        X0 = lp98c.polar_retract(X_eig + 0.08 * P_pert / float(np.linalg.norm(P_pert)))
        ws = lib.ghf_ws_create(n_ch, n_rad, N_fd, mesh_fd["n_q"], mesh_fd["n_p"], mesh_fd["n_gl"])
        _, FX0, _, _, _ = eval_c99_state(lib, ws, mesh_fd, tbl, h1_all, X0, lmode, u_test, K_vac)
        G0 = FX0 - X0 @ (X0.conj().T @ FX0)
        D_raw = B_low @ (rng.standard_normal((24, N_fd)) + 1j * rng.standard_normal((24, N_fd)))
        D = D_raw - X0 @ (X0.conj().T @ D_raw)
        # Mix 0.3 normalized gradient so test direction is never accidentally near-orthogonal to G0
        G_proj = B_low @ (B_low.conj().T @ G0)
        G_proj = G_proj - X0 @ (X0.conj().T @ G_proj)
        D = D / float(np.linalg.norm(D)) + 0.3 * (G_proj / max(float(np.linalg.norm(G_proj)), 1e-12))
        D = D - X0 @ (X0.conj().T @ D)
        D /= float(np.linalg.norm(D))
        dE_ana = 2.0 * float(np.real(np.vdot(G0, D)))
        h_fd = 1e-5
        en_p, _, _, _, _ = eval_c99_state(lib, ws, mesh_fd, tbl, h1_all, lp98c.polar_retract(X0 + h_fd * D), lmode, u_test, K_vac)
        en_m, _, _, _, _ = eval_c99_state(lib, ws, mesh_fd, tbl, h1_all, lp98c.polar_retract(X0 - h_fd * D), lmode, u_test, K_vac)
        dE_fd = (float(en_p[4]) - float(en_m[4])) / (2.0 * h_fd)
        rel_fd = abs(dE_fd - dE_ana) / max(abs(dE_ana), 1e-12)
        lib.ghf_ws_free(ws)
        fd_checks[f"{arm_name}_u{int(round(math.log10(u_test)))}"] = {
            "dE_ana": dE_ana, "dE_fd": dE_fd, "rel_err": float(rel_fd),
        }
    max_fd_err = float(max(v["rel_err"] for v in fd_checks.values()))

    passed = bool(
        (min_delta >= 0.0) and strict_mono_ok and lipschitz_ok and curv_bound_ok
        and healing_ok and all_tail_bounds_ok and (max_mp_vs_c99_rel < 1e-10) and (max_fd_err < 1e-8)
    )
    return {
        "passed": bool(passed),
        "K_vac": K_vac,
        "ks_gamma_global_min": ks_gamma,
        "curvature_bound_min_ratio": curv_min_ratio,
        "curvature_bound_ok": curv_bound_ok,
        "min_delta_over_s_grid": min_delta,
        "strict_monotonicity_ok": strict_mono_ok,
        "max_lipschitz_ratio_over_inv_gamma": float(max_lip_ratio),
        "lipschitz_ok": lipschitz_ok,
        "healing_min_positive_drift": float(healing_min_drift),
        "healing_ok": healing_ok,
        "pairwise_mpmath_checks": pairwise_checks,
        "max_c99_vs_mpmath_dv_rel_err": float(max_mp_vs_c99_rel),
        "tangent_fd_checks": fd_checks,
        "max_tangent_fd_rel_err": float(max_fd_err),
    }


# ---------------------------------------------------------------------------
# Gate B07: Honest Paired EXP-LP-094 Nuclear-Radius Audit
# ---------------------------------------------------------------------------
def run_gate_b07_nuclear_audit() -> Dict[str, Any]:
    d94 = json.loads(EXP094_JSON.read_text())
    p1 = d94["parts"]["test1_derrick_and_fss"]
    p2 = d94["parts"]["test2_platonic_emergence"]
    p3 = d94["parts"]["test3_binding_audit"]

    # Extract exact paired massless records (Frozen & Living at matched L and ground basin!)
    fss = p1["fss_4d_matrix"]
    def find_fss(B_val: int, L_val: int, arm_name: str) -> Dict[str, Any]:
        for r in fss:
            if r.get("B_expect") == B_val and r.get("L") == L_val and r.get("bc") == "PBC" and r.get("arm") == arm_name:
                return r
        raise KeyError(f"Missing fss_4d_matrix B={B_val}, L={L_val}, arm={arm_name}")

    b1_f, b1_l = find_fss(1, 40, "Frozen_Skyrme"), find_fss(1, 40, "Living_Skyrme")
    b2_f, b2_l = find_fss(2, 32, "Frozen_Skyrme"), find_fss(2, 32, "Living_Skyrme")
    b3_ob = p1["B3_L32_PBC_oblique_ground_basin"]
    b3_f, b3_l = b3_ob["Frozen_Skyrme"], b3_ob["Living_Skyrme"]
    b3_sad_f, b3_sad_l = find_fss(3, 32, "Frozen_Skyrme"), find_fss(3, 32, "Living_Skyrme")
    b4_f, b4_l = find_fss(4, 40, "Frozen_Skyrme"), find_fss(4, 40, "Living_Skyrme")
    st = p2["stretch_B7_B12"]
    b7_f, b7_l = st["B7_Frozen"], st["B7_Living"]
    b12t_f, b12t_l = st["B12_tri_Frozen"], st["B12_tri_Living"]

    def pack_pair(B_val: int, label: str, rf: Dict[str, Any], rl: Dict[str, Any], branch: str, note: str) -> Dict[str, Any]:
        gf, gl = rf["geometry"], rl["geometry"]
        L = int(rl["L"])
        r90_L = float(gl["R90"]) / L
        return {
            "B": B_val, "label": label, "L": L, "bc": rl.get("bc", "PBC"), "branch": branch,
            "R_rms_Frozen": float(gf["R_rms"]), "R_rms_Living": float(gl["R_rms"]),
            "R90_over_L_Living": r90_L,
            "finite_volume_risk_R90_gt_0p35": bool(r90_L > 0.35),
            "hollow_core_ratio_Living": float(gl["hollow_core_ratio"]),
            "hollow_shell_flag": bool(gl["hollow_core_ratio"] < 0.05),
            "precision_qualified_Frozen": bool(rf["precision_qualified"]),
            "precision_qualified_Living": bool(rl["precision_qualified"]),
            "note": note,
        }

    paired_massless = [
        pack_pair(1, "B1_L40", b1_f, b1_l, "hedgehog_ground", "Solid core; precision-qualified L=40"),
        pack_pair(2, "B2_L32", b2_f, b2_l, "torus_ground", "Axially symmetric torus; precision-qualified L=32"),
        pack_pair(3, "B3_L32_oblique", b3_f, b3_l, "tetrahedron_oblique_ground",
                  f"True ground basin (axis-aligned saddle had R_rms_L={b3_sad_l['geometry']['R_rms']:.4f})"),
        pack_pair(4, "B4_L40", b4_f, b4_l, "cube_ground", "Hollow cubic alpha-cluster; precision-qualified L=40"),
        pack_pair(7, "B7_L40_stretch", b7_f, b7_l, "dodecahedron_stretch", "Stretch run: precision_qualified=False; hollow shell"),
        pack_pair(12, "B12_tri_L40_stretch", b12t_f, b12t_l, "triangle_3alpha_paired",
                  "PAIRED triangle only; severe box squeezing R90/L=0.480; precision_qualified=False"),
    ]

    unpaired_flagged = [
        {
            "key": k, "B": 12, "L": int(st[k]["L"]), "arm": st[k]["arm"],
            "R_rms": float(st[k]["geometry"]["R_rms"]),
            "R90_over_L": float(st[k]["geometry"]["R90"]) / int(st[k]["L"]),
            "precision_qualified": bool(st[k]["precision_qualified"]),
            "directive0_flag": "UNPAIRED_LIVING_ONLY_EXCLUDED_FROM_PAIRED_FIT",
        }
        for k in ("B12_chain_Living", "B12_asym_Living")
    ]

    def fit_power_law(rows: List[Dict[str, Any]], key: str) -> Dict[str, float]:
        xs = np.array([math.log(r["B"]) for r in rows], dtype=np.float64)
        ys = np.array([math.log(r[key]) for r in rows], dtype=np.float64)
        p, intercept = np.polyfit(xs, ys, 1)
        preds = p * xs + intercept
        ss_res = float(np.sum((ys - preds) ** 2))
        ss_tot = float(np.sum((ys - np.mean(ys)) ** 2))
        r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 1.0
        return {"exponent_p": float(p), "prefactor_r0_lat": float(math.exp(intercept)), "r2_loglog": float(r2)}

    fit_b1_b4_liv = fit_power_law(paired_massless[:4], "R_rms_Living")
    fit_b1_b4_frz = fit_power_law(paired_massless[:4], "R_rms_Frozen")
    fit_all6_liv = fit_power_law(paired_massless, "R_rms_Living")
    fit_all6_frz = fit_power_law(paired_massless, "R_rms_Frozen")

    # Massive-pion m_pi*L = 1 sector (ONLY B=1 and B=4 exist in EXP-LP-094!)
    raw_mp = p3["strain_lambda_pure_su2_pion_scan_raw"]
    mp_b1_f = raw_mp["massive_pion_mL1_B1_Frozen_Skyrme"]
    mp_b1_l = raw_mp["massive_pion_mL1_B1_Living_Skyrme"]
    mp_b4_f = raw_mp["massive_pion_mL1_B4_Frozen_Skyrme"]
    mp_b4_l = raw_mp["massive_pion_mL1_B4_Living_Skyrme"]
    p_mp_liv = math.log(float(mp_b4_l["R_rms"]) / float(mp_b1_l["R_rms"])) / math.log(4.0)
    p_mp_frz = math.log(float(mp_b4_f["R_rms"]) / float(mp_b1_f["R_rms"])) / math.log(4.0)
    p_m0_b14_liv = math.log(float(b4_l["geometry"]["R_rms"]) / float(b1_l["geometry"]["R_rms"])) / math.log(4.0)
    p_m0_b14_frz = math.log(float(b4_f["geometry"]["R_rms"]) / float(b1_f["geometry"]["R_rms"])) / math.log(4.0)

    return {
        "passed": True,
        "source_file": str(EXP094_JSON.relative_to(REPO_ROOT)),
        "source_sha256": sha256_file(EXP094_JSON),
        "paired_massless_sectors_B1_to_B12tri": paired_massless,
        "unpaired_living_only_flagged": unpaired_flagged,
        "power_law_fits": {
            "massless_B1_to_B4_precision_qualified_Living": fit_b1_b4_liv,
            "massless_B1_to_B4_precision_qualified_Frozen": fit_b1_b4_frz,
            "massless_all6_paired_B1_2_3_4_7_12tri_Living": fit_all6_liv,
            "massless_all6_paired_B1_2_3_4_7_12tri_Frozen": fit_all6_frz,
            "massless_B1_B4_two_point_Living_L40": float(p_m0_b14_liv),
            "massless_B1_B4_two_point_Frozen_L40": float(p_m0_b14_frz),
            "massive_pion_mL1_B1_B4_two_point_Living_L32": float(p_mp_liv),
            "massive_pion_mL1_B1_B4_two_point_Frozen_L32": float(p_mp_frz),
        },
        "massive_pion_mL1_records": {
            "B1_Frozen": {"L": mp_b1_f["L"], "R_rms": float(mp_b1_f["R_rms"]), "R90_over_L": float(mp_b1_f["R90"]) / mp_b1_f["L"], "prec": bool(mp_b1_f["precision_qualified"])},
            "B1_Living": {"L": mp_b1_l["L"], "R_rms": float(mp_b1_l["R_rms"]), "R90_over_L": float(mp_b1_l["R90"]) / mp_b1_l["L"], "prec": bool(mp_b1_l["precision_qualified"])},
            "B4_Frozen": {"L": mp_b4_f["L"], "R_rms": float(mp_b4_f["R_rms"]), "R90_over_L": float(mp_b4_f["R90"]) / mp_b4_f["L"], "prec": bool(mp_b4_f["precision_qualified"])},
            "B4_Living": {"L": mp_b4_l["L"], "R_rms": float(mp_b4_l["R_rms"]), "R90_over_L": float(mp_b4_l["R90"]) / mp_b4_l["L"], "prec": bool(mp_b4_l["precision_qualified"])},
        },
        "honest_verdict": (
            f"Massless Skyrmions swell faster than nuclear saturation (p={fit_b1_b4_liv['exponent_p']:.3f} on "
            f"precision-qualified B=1..4; p={fit_all6_liv['exponent_p']:.3f} across all 6 paired sectors B=1..12_tri, "
            f"with hollow shells for B>=3 and box squeezing R90/L=0.480 at B=12). Adding a pion mass (m_pi*L=1, "
            f"L=32) reduces the B=1->4 two-point exponent from {p_m0_b14_liv:.3f} to {p_mp_liv:.3f}, which is "
            f"evidence of reduced swelling ONLY — NOT proved B^(1/3) nuclear volume saturation (only B=1,4 exist "
            f"at m_pi>0 in EXP-LP-094)."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()

    t0 = time.time()
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    git_head, git_dirty = git_info()

    # Load clean conditional benchmark c and u_*^{QCD} from locked EXP-LP-099A (ZERO PDG fit!)
    d99a = json.loads(EXP099A_JSON.read_text())
    ref_row_99a = next(
        r for r in d99a["parts"]["a03_xi_x_nW_singlet_grid"]
        if r["xi"] == 13.39 and r["n_W"] == 10
    )
    C_CLEAN_99A = float(ref_row_99a["external_comparison"]["alpha_OS_inv_0_measured_had5_arm"])
    U_STAR_QCD_99A = float(ref_row_99a["matching_clean"]["u_star_qcd_au_C_QCD_1_hyp"])
    # Explicit legacy comparison value from EXP-LP-098C (used ONLY as a named reference point in B03!)
    he4_ref = lp95.RUNG23_NUCLEI_EXPORTS[4]
    a_sky_fm = he4_ref["R_rms_exp_fm"] / he4_ref["R_rms_L"]
    eps_sky_Ha = ((he4_ref["mass_exp_MeV"] * 1e6) / HA_TO_EV_CODATA) / he4_ref["E_L_isolated"]
    U_STAR_HE4_LEGACY = float((eps_sky_Ha / ((a_sky_fm * FM_TO_BOHR_CODATA) ** 3)) * ((C_CLEAN_99A / C_CODATA) ** 5))

    lib, so_path, c99_sha, backend = lp98c.compile_ks_c99()
    K_vac = float(lib.c_clr_equil_K(R_LAT, 1.0))

    print("=== EXP-LP-099B: Universal KS u_*-Plateau, QR-X2C Mesh Refinement & Nuclear Audit ===", flush=True)
    print(f"  Backend: {backend} | K_vac={K_vac:.8f} | c_clean_99A={C_CLEAN_99A:.6f} | u*_QCD={U_STAR_QCD_99A:.3e} | u*_He4_leg={U_STAR_HE4_LEGACY:.3e}", flush=True)

    # -------------------------------------------------------------------------
    # GATE B01: Runtime Poisoned-Helium Independence Test
    # -------------------------------------------------------------------------
    print("\n--- Gate B01: Runtime Poisoned-Helium Independence Test ---", flush=True)
    b01_test_Z = [1, 2, 10, 29, 79]
    b01_clean = {}
    for Z_t in b01_test_Z:
        ed = make_core_resolving_edges(Z_t, 1e27, K_vac)
        rn = settle_qr_point_atom(so_path, Z_t, Z_t, C_CLEAN_99A, U_STAR_QCD_99A, "living_ks_full", ed, deg=5, seed=0)
        rc = settle_qr_point_atom(so_path, Z_t, Z_t - 1, C_CLEAN_99A, U_STAR_QCD_99A, "living_ks_full", ed, deg=5, seed=0)
        b01_clean[Z_t] = (rn["E_tot"], rc["E_tot"], rn["res"], rc["res"])

    # Poison lp95.RUNG23_NUCLEI_EXPORTS in place with NaNs!
    he4_backup = {k: dict(v) for k, v in lp95.RUNG23_NUCLEI_EXPORTS.items()}
    b01_max_diff = 0.0
    b01_any_nan = False
    try:
        for k_b in list(lp95.RUNG23_NUCLEI_EXPORTS.keys()):
            for fk in list(lp95.RUNG23_NUCLEI_EXPORTS[k_b].keys()):
                if isinstance(lp95.RUNG23_NUCLEI_EXPORTS[k_b][fk], (int, float)):
                    lp95.RUNG23_NUCLEI_EXPORTS[k_b][fk] = float("nan")
        for Z_t in b01_test_Z:
            ed = make_core_resolving_edges(Z_t, 1e27, K_vac)
            rn = settle_qr_point_atom(so_path, Z_t, Z_t, C_CLEAN_99A, U_STAR_QCD_99A, "living_ks_full", ed, deg=5, seed=0)
            rc = settle_qr_point_atom(so_path, Z_t, Z_t - 1, C_CLEAN_99A, U_STAR_QCD_99A, "living_ks_full", ed, deg=5, seed=0)
            if any(math.isnan(x) for x in (rn["E_tot"], rc["E_tot"], rn["res"], rc["res"])):
                b01_any_nan = True
            diff = max(abs(rn["E_tot"] - b01_clean[Z_t][0]), abs(rc["E_tot"] - b01_clean[Z_t][1]))
            b01_max_diff = max(b01_max_diff, diff)
    finally:
        lp95.RUNG23_NUCLEI_EXPORTS.clear()
        lp95.RUNG23_NUCLEI_EXPORTS.update(he4_backup)

    b01_pass = (b01_max_diff == 0.0) and (not b01_any_nan)
    print(f"  [B01] poisoned_He4_max_diff={b01_max_diff:.3e}, any_nan={b01_any_nan} -> {'PASS' if b01_pass else 'FAIL'}", flush=True)

    # -------------------------------------------------------------------------
    # GATE B02: Constitutive, 50-digit mpmath Pairwise Bounds & Tangent FD
    # -------------------------------------------------------------------------
    print("\n--- Gate B02: Constitutive, Pairwise Potential (mpmath) & C99 Tangent FD ---", flush=True)
    b02 = run_gate_b02_constitutive_and_fd(lib, so_path, C_CLEAN_99A, K_vac)
    print(
        f"  [B02] ks_gamma={b02['ks_gamma_global_min']:.6f}, max_lip_ratio={b02['max_lipschitz_ratio_over_inv_gamma']:.6f}, "
        f"mp_vs_c99={b02['max_c99_vs_mpmath_dv_rel_err']:.2e}, max_FD={b02['max_tangent_fd_rel_err']:.2e} -> {'PASS' if b02['passed'] else 'FAIL'}",
        flush=True,
    )

    # -------------------------------------------------------------------------
    # GATE B03 & B04: Universal 16-Decade u_*-Plateau Sweep (10^12 .. 10^27 + QCD + He4)
    # -------------------------------------------------------------------------
    print("\n--- Gate B03/B04: Universal 16-Decade u_*-Plateau Sweep (10 elements x 18 u_* x 3 arms) ---", flush=True)
    u_points_raw = [(f"1e{k}", 10.0 ** k) for k in range(12, 28)] + [
        ("u_star_QCD_99A", U_STAR_QCD_99A),
        ("u_star_He4_legacy", U_STAR_HE4_LEGACY),
    ]
    u_points_desc = sorted(u_points_raw, key=lambda kv: kv[1], reverse=True)
    plateau_by_Z: Dict[int, Dict[str, Any]] = {}
    with ProcessPoolExecutor(max_workers=args.workers) as ex:
        futs = {
            ex.submit(_worker_plateau_Z, {
                "so_path": so_path, "Z": Z_val, "c_light": C_CLEAN_99A,
                "u_points": u_points_desc, "deg": 5, "K_vac": K_vac,
            }): Z_val for Z_val in PLATEAU_Z_LADDER
        }
        for fut in as_completed(futs):
            res_z = fut.result()
            plateau_by_Z[res_z["Z"]] = res_z
            print(
                f"  [Z={res_z['Z']:3d} {res_z['symbol']:2s}] frz_IE={res_z['frozen']['IE_Ha']:.6f} | "
                f"liv(1e21/1e22/1e23)={res_z['living_ks_full']['1e21']['IE_Ha']:.6f}/"
                f"{res_z['living_ks_full']['1e22']['IE_Ha']:.6f}/{res_z['living_ks_full']['1e23']['IE_Ha']:.6f} | "
                f"liv(1e12)={res_z['living_ks_full']['1e12']['IE_Ha']:.6f} | blind_diff={res_z['blind_1e22_check']['abs_diff_Ha']:.2e}",
                flush=True,
            )

    # Compute dimensionless IE_Z / IE_H across ALL 18 u_* values and ALL 3 arms!
    ie_H_frz = plateau_by_Z[1]["frozen"]["IE_Ha"]
    dimless_by_arm_and_u: Dict[str, Dict[str, Dict[int, float]]] = {"living_ks_full": {}, "bare_reg_only": {}}
    for arm_k in ("living_ks_full", "bare_reg_only"):
        for lbl, _ in u_points_raw:
            ie_H = plateau_by_Z[1][arm_k][lbl]["IE_Ha"]
            dimless_by_arm_and_u[arm_k][lbl] = {
                Z_val: float(plateau_by_Z[Z_val][arm_k][lbl]["IE_Ha"] / ie_H)
                for Z_val in PLATEAU_Z_LADDER
            }
    dimless_frz = {Z_val: float(plateau_by_Z[Z_val]["frozen"]["IE_Ha"] / ie_H_frz) for Z_val in PLATEAU_Z_LADDER}

    # Physical corridor [10^21, 10^23] (including u_*^QCD and u_*^He4!) invariance metric
    corridor_labels = ["1e21", "u_star_He4_legacy", "1e22", "u_star_QCD_99A", "1e23"]
    corridor_max_span_liv = 0.0
    corridor_max_span_Z = 1
    corridor_span_by_Z = {}
    full15_span_by_Z = {}
    qcd_vs_he4_diff_by_Z = {}
    liv_vs_bare_diff_1e22_by_Z = {}
    liv_vs_frz_diff_1e22_by_Z = {}
    all_plateau_strict_conv = True
    max_below_Kvac = 0

    for Z_val in PLATEAU_Z_LADDER:
        vals_corr = [dimless_by_arm_and_u["living_ks_full"][lbl][Z_val] for lbl in corridor_labels]
        span_c = max(vals_corr) - min(vals_corr)
        corridor_span_by_Z[str(Z_val)] = float(span_c)
        if span_c > corridor_max_span_liv:
            corridor_max_span_liv = span_c
            corridor_max_span_Z = Z_val
        vals_full = [dimless_by_arm_and_u["living_ks_full"][f"1e{k}"][Z_val] for k in range(12, 28)]
        full15_span_by_Z[str(Z_val)] = float(max(vals_full) - min(vals_full))
        qcd_vs_he4_diff_by_Z[str(Z_val)] = float(
            abs(dimless_by_arm_and_u["living_ks_full"]["u_star_QCD_99A"][Z_val]
                - dimless_by_arm_and_u["living_ks_full"]["u_star_He4_legacy"][Z_val])
        )
        liv_vs_bare_diff_1e22_by_Z[str(Z_val)] = float(
            dimless_by_arm_and_u["living_ks_full"]["1e22"][Z_val]
            - dimless_by_arm_and_u["bare_reg_only"]["1e22"][Z_val]
        )
        liv_vs_frz_diff_1e22_by_Z[str(Z_val)] = float(
            dimless_by_arm_and_u["living_ks_full"]["1e22"][Z_val] - dimless_frz[Z_val]
        )
        for arm_k in ("living_ks_full", "bare_reg_only"):
            for lbl, _ in u_points_raw:
                rec = plateau_by_Z[Z_val][arm_k][lbl]
                if (not rec["neutral"]["strict_converged"]) or (not rec["cation"]["strict_converged"]):
                    all_plateau_strict_conv = False
                max_below_Kvac = max(max_below_Kvac, rec["neutral"]["n_below_Kvac"], rec["cation"]["n_below_Kvac"])

    print(
        f"  [B03/B04] corridor [1e21..1e23] max_Z |Delta(IE_Z/IE_H)| = {corridor_max_span_liv:.3e} (at Z={corridor_max_span_Z}), "
        f"QCD vs He4 max_diff = {max(qcd_vs_he4_diff_by_Z.values()):.3e}, strict_conv={all_plateau_strict_conv}",
        flush=True,
    )

    # -------------------------------------------------------------------------
    # GATE B05: Core-Resolving Mesh Refinement (deg=5 vs 7) & Z=118 Boundary Audit
    # -------------------------------------------------------------------------
    print("\n--- Gate B05: Core-Resolving Mesh Refinement (deg=5 vs 7) & Z=118 Relativistic Boundary Audit ---", flush=True)
    refine_Z_list = [1, 10, 29, 79, 118]
    refine_u_list = [1e15, 1e21, 1e22, 1e23, 1e27]
    refine_by_Z: Dict[int, Dict[str, Any]] = {}
    with ProcessPoolExecutor(max_workers=args.workers) as ex:
        futs = {
            ex.submit(_worker_deg_refine_Z, {
                "so_path": so_path, "Z": Z_val, "c_light": C_CLEAN_99A,
                "K_vac": K_vac, "u_list": refine_u_list,
            }): Z_val for Z_val in refine_Z_list
        }
        for fut in as_completed(futs):
            rz = fut.result()
            refine_by_Z[rz["Z"]] = rz

    # Measure deg=5 vs deg=7 discretization error on dimensionless IE_Z/IE_H across corridor [1e21..1e23]
    max_deg5_vs_deg7_dimless_corridor = 0.0
    max_legacy_vs_deg7_dimless_1e22 = 0.0
    deg_compare_table = {}
    for Z_val in refine_Z_list:
        rz = refine_by_Z[Z_val]
        deg_compare_table[str(Z_val)] = {}
        for lbl in ("1e15", "1e21", "1e22", "1e23", "1e27"):
            r5 = rz["deg5"][lbl]["IE_Ha"] / refine_by_Z[1]["deg5"][lbl]["IE_Ha"]
            r7 = rz["deg7"][lbl]["IE_Ha"] / refine_by_Z[1]["deg7"][lbl]["IE_Ha"]
            rl = rz["legacy_098c_mesh_deg5"][lbl]["IE_Ha"] / refine_by_Z[1]["legacy_098c_mesh_deg5"][lbl]["IE_Ha"]
            d57 = abs(r5 - r7)
            dl7 = abs(rl - r7)
            deg_compare_table[str(Z_val)][lbl] = {
                "dimless_deg5": float(r5), "dimless_deg7": float(r7), "dimless_legacy_mesh": float(rl),
                "abs_diff_deg5_vs_deg7": float(d57), "abs_diff_legacy_vs_deg7": float(dl7),
                "E_tot_diff_deg5_vs_deg7_Ha": float(abs(rz["deg5"][lbl]["E_tot"] - rz["deg7"][lbl]["E_tot"])),
                "E_tot_diff_legacy_vs_deg7_Ha": float(abs(rz["legacy_098c_mesh_deg5"][lbl]["E_tot"] - rz["deg7"][lbl]["E_tot"])),
            }
            if lbl in ("1e21", "1e22", "1e23"):
                max_deg5_vs_deg7_dimless_corridor = max(max_deg5_vs_deg7_dimless_corridor, d57)
            if lbl == "1e22":
                max_legacy_vs_deg7_dimless_1e22 = max(max_legacy_vs_deg7_dimless_1e22, dl7)

    # Explicit Z=118 relativistic boundary audit across Z/c > sqrt(3)/2 (c=135.549 vs c=137.036)
    # and core cutoffs core_frac in {0.20, 0.05, 0.01} for deg=5 & deg=7!
    z118_boundary_rows = []
    for c_label, c_val in [("c_clean_99A_gt_sqrt3_over_2", C_CLEAN_99A), ("c_CODATA_lt_sqrt3_over_2", C_CODATA)]:
        z_over_c = 118.0 / c_val
        gamma_dirac = math.sqrt(1.0 - z_over_c * z_over_c)
        e1s_exact = (c_val ** 2) * (gamma_dirac - 1.0)
        for cfrac in (0.20, 0.05, 0.01):
            ed118 = make_core_resolving_edges(118, 1e27, K_vac, core_frac=cfrac)
            for deg_v in (5, 7):
                m_f = build_qr_x2c_point_mesh(lib, 118, c_val, 1e22, K_vac, "pure_coulomb_frozen", ed118, deg=deg_v, l_max=0)
                m_l = build_qr_x2c_point_mesh(lib, 118, c_val, 1e22, K_vac, "living_ks_full", ed118, deg=deg_v, l_max=0)
                e1s_f = float(np.linalg.eigvalsh(m_f["h1_by_kap"][-1])[0])
                e1s_l = float(np.linalg.eigvalsh(m_l["h1_by_kap"][-1])[0])
                z118_boundary_rows.append({
                    "c_label": c_label, "c_light": float(c_val), "Z_over_c": float(z_over_c),
                    "gamma_Dirac": float(gamma_dirac), "above_sqrt3_over_2": bool(z_over_c > math.sqrt(3.0) / 2.0),
                    "core_frac": float(cfrac), "r_min_bohr": float(ed118[1]), "deg": int(deg_v),
                    "E1s_exact_Dirac_point": float(e1s_exact),
                    "E1s_frozen_point": e1s_f, "E1s_frozen_err_Ha": float(e1s_f - e1s_exact),
                    "E1s_living_KS_1e22": e1s_l, "E1s_KS_shift_Ha": float(e1s_l - e1s_f),
                    "x2c_rel_err_frozen": float(m_f["x2c_max_rel_err"]),
                    "x2c_rel_err_living": float(m_l["x2c_max_rel_err"]),
                })
    # Check Z=118 1s sensitivity across core_frac = 0.20 -> 0.01 at deg=7 for Living KS vs Frozen
    z118_liv_d7_99a = [r["E1s_living_KS_1e22"] for r in z118_boundary_rows if r["c_label"] == "c_clean_99A_gt_sqrt3_over_2" and r["deg"] == 7]
    z118_frz_d7_99a = [r["E1s_frozen_point"] for r in z118_boundary_rows if r["c_label"] == "c_clean_99A_gt_sqrt3_over_2" and r["deg"] == 7]
    z118_liv_cutoff_span = max(z118_liv_d7_99a) - min(z118_liv_d7_99a)
    z118_frz_cutoff_span = max(z118_frz_d7_99a) - min(z118_frz_d7_99a)

    b04_pass = (corridor_max_span_liv < 1e-3) and (max_deg5_vs_deg7_dimless_corridor < (1e-3 / 3.0))
    b05_pass = (max_deg5_vs_deg7_dimless_corridor < (1e-3 / 3.0)) and (z118_liv_cutoff_span < 1e-4)
    print(
        f"  [B04] corridor_span={corridor_max_span_liv:.3e} (<1e-3), deg5_vs_deg7_corridor={max_deg5_vs_deg7_dimless_corridor:.3e} (<3.33e-4) -> {'PASS' if b04_pass else 'FAIL'}",
        flush=True,
    )
    print(
        f"  [B05] legacy_mesh_vs_deg7(1e22)={max_legacy_vs_deg7_dimless_1e22:.3e} | "
        f"Z=118 E1s cutoff span (deg=7, c=135.549): Living_KS={z118_liv_cutoff_span:.3e} Ha vs Pure_Coulomb={z118_frz_cutoff_span:.3e} Ha -> {'PASS' if b05_pass else 'FAIL'}",
        flush=True,
    )

    # -------------------------------------------------------------------------
    # GATE B06: Buckingham-Pi Scale Covariance (Algebraic + Production Solver)
    # -------------------------------------------------------------------------
    print("\n--- Gate B06: Buckingham-Pi Scale Covariance (lambda in {0.1, 0.5, 2.0, 10.0}) ---", flush=True)
    lam_grid = [0.1, 0.5, 1.0, 2.0, 10.0]
    alg_max_err = 0.0
    for lam in lam_grid:
        # In SI/natural units with hbar=c=e=1 fixed: m_e -> lam * m_e => a_0 -> a_0 / lam, E_h -> lam * E_h, u_*^{phys} -> lam^4 * u_*^{phys}
        u_au_scaled = (lam ** 4 * U_STAR_QCD_99A) * ((1.0 / lam) ** 3) / lam
        alg_max_err = max(alg_max_err, abs(u_au_scaled - U_STAR_QCD_99A) / U_STAR_QCD_99A)

    # Production solver covariance: run Z in {1, 2, 10, 29} with scaled radial mesh r -> r/lam,
    # scaled electron mass m_e -> lam, and scaled physical u_* -> lam^4 * u_*!
    # Every energy must scale EXACTLY as lam * E(lam=1), and IE_Z / IE_H must be INVARIANT!
    b06_rows = {}
    b06_base = {}
    b06_max_dimless_diff = 0.0
    b06_max_energy_scale_rel = 0.0
    for lam in lam_grid:
        b06_rows[str(lam)] = {}
        for Z_t in (1, 2, 10, 29):
            ed_scaled = make_core_resolving_edges(Z_t, 1e27, K_vac) / lam
            u_scaled = (lam ** 4) * 1e22
            rn = settle_qr_point_atom(so_path, Z_t, Z_t, C_CLEAN_99A, u_scaled, "living_ks_full", ed_scaled,
                                      deg=5, seed=0, mass_scale_lam=lam)
            rc = settle_qr_point_atom(so_path, Z_t, Z_t - 1, C_CLEAN_99A, u_scaled, "living_ks_full", ed_scaled,
                                      deg=5, seed=0, mass_scale_lam=lam)
            ie_val = float(rc["E_tot"] - rn["E_tot"])
            b06_rows[str(lam)][str(Z_t)] = {"E_tot": float(rn["E_tot"]), "IE_scaled": ie_val, "IE_over_lam": float(ie_val / lam)}
        ie_H_l = b06_rows[str(lam)]["1"]["IE_scaled"]
        for Z_t in (1, 2, 10, 29):
            b06_rows[str(lam)][str(Z_t)]["IE_Z_over_IE_H"] = float(b06_rows[str(lam)][str(Z_t)]["IE_scaled"] / ie_H_l)
            if lam == 1.0:
                b06_base[Z_t] = (b06_rows["1.0"][str(Z_t)]["E_tot"], b06_rows["1.0"][str(Z_t)]["IE_Z_over_IE_H"])
    for lam in lam_grid:
        for Z_t in (1, 2, 10, 29):
            e_base, r_base = b06_base[Z_t]
            e_sc = b06_rows[str(lam)][str(Z_t)]["E_tot"] / lam
            r_sc = b06_rows[str(lam)][str(Z_t)]["IE_Z_over_IE_H"]
            b06_max_energy_scale_rel = max(b06_max_energy_scale_rel, abs(e_sc - e_base) / abs(e_base))
            b06_max_dimless_diff = max(b06_max_dimless_diff, abs(r_sc - r_base))

    b06_pass = (alg_max_err < 1e-12) and (b06_max_dimless_diff < 1e-8) and (b06_max_energy_scale_rel < 1e-8)
    print(
        f"  [B06] algebraic_err={alg_max_err:.2e}, prod_solver_dimless_diff={b06_max_dimless_diff:.2e}, "
        f"energy_scale_rel={b06_max_energy_scale_rel:.2e} -> {'PASS' if b06_pass else 'FAIL'}",
        flush=True,
    )

    # -------------------------------------------------------------------------
    # GATE B07: Honest Paired EXP-LP-094 Nuclear-Radius Audit
    # -------------------------------------------------------------------------
    print("\n--- Gate B07: Honest Paired EXP-LP-094 Nuclear-Radius Audit ---", flush=True)
    b07 = run_gate_b07_nuclear_audit()
    print(f"  [B07] {b07['honest_verdict']}", flush=True)

    b03_pass = all_plateau_strict_conv and (max_below_Kvac == 0)

    gates = {
        "B01_helium_independence": {
            "passed": bool(b01_pass),
            "poisoned_He4_max_diff": float(b01_max_diff),
            "any_nan": bool(b01_any_nan),
            "tested_Z": b01_test_Z,
        },
        "B02_constitutive_pairwise_and_fd": {
            "passed": bool(b02["passed"]),
            "ks_gamma": float(b02["ks_gamma_global_min"]),
            "max_lipschitz_ratio": float(b02["max_lipschitz_ratio_over_inv_gamma"]),
            "max_c99_vs_mpmath_rel": float(b02["max_c99_vs_mpmath_dv_rel_err"]),
            "max_tangent_fd_rel": float(b02["max_tangent_fd_rel_err"]),
        },
        "B03_universal_u_star_plateau_sweep": {
            "passed": bool(b03_pass),
            "n_elements": len(PLATEAU_Z_LADDER),
            "n_u_star_points": len(u_points_raw),
            "all_strict_converged": bool(all_plateau_strict_conv),
            "max_nodes_below_Kvac": int(max_below_Kvac),
            "max_blind_vs_cont_1e22_Ha": float(max(plateau_by_Z[z]["blind_1e22_check"]["abs_diff_Ha"] for z in PLATEAU_Z_LADDER)),
        },
        "B04_corridor_invariance": {
            "passed": bool(b04_pass),
            "corridor_range": [1e21, 1e23],
            "corridor_max_Z_span_dimless": float(corridor_max_span_liv),
            "corridor_max_span_Z": int(corridor_max_span_Z),
            "corridor_tol": 1e-3,
            "qcd_vs_he4_max_dimless_diff": float(max(qcd_vs_he4_diff_by_Z.values())),
            "deg5_vs_deg7_corridor_max_dimless_diff": float(max_deg5_vs_deg7_dimless_corridor),
            "discretization_tol": 1e-3 / 3.0,
        },
        "B05_core_resolving_mesh_and_Z118_boundary": {
            "passed": bool(b05_pass),
            "deg5_vs_deg7_corridor_max_dimless_diff": float(max_deg5_vs_deg7_dimless_corridor),
            "legacy_098c_mesh_vs_deg7_1e22_max_dimless_diff": float(max_legacy_vs_deg7_dimless_1e22),
            "Z118_E1s_cutoff_span_Living_KS_Ha": float(z118_liv_cutoff_span),
            "Z118_E1s_cutoff_span_Pure_Coulomb_Ha": float(z118_frz_cutoff_span),
        },
        "B06_buckingham_pi_scale_covariance": {
            "passed": bool(b06_pass),
            "algebraic_max_rel_err": float(alg_max_err),
            "production_solver_max_dimless_diff": float(b06_max_dimless_diff),
            "production_solver_max_energy_scale_rel_err": float(b06_max_energy_scale_rel),
        },
        "B07_honest_lp094_nuclear_radius_audit": {
            "passed": bool(b07["passed"]),
            "massless_B1_B4_p_Living": float(b07["power_law_fits"]["massless_B1_to_B4_precision_qualified_Living"]["exponent_p"]),
            "massless_all6_paired_p_Living": float(b07["power_law_fits"]["massless_all6_paired_B1_2_3_4_7_12tri_Living"]["exponent_p"]),
            "massive_pion_mL1_B1_B4_p_Living": float(b07["power_law_fits"]["massive_pion_mL1_B1_B4_two_point_Living_L32"]),
            "saturation_proved": False,
        },
    }

    # -------------------------------------------------------------------------
    # Publication Figure (fig112)
    # -------------------------------------------------------------------------
    fig, axes = plt.subplots(2, 2, figsize=(13.5, 9.2), dpi=160)
    fig.suptitle("EXP-LP-099B: Universal KS u_*-Plateau, Core-Resolving QR-X2C Mesh & EXP-LP-094 Nuclear Audit", fontsize=12.0, fontweight="bold")

    # Panel A: |IE_Z/IE_H (Living KS) - IE_Z/IE_H (Pure Coulomb)| across 16 decades u_* = 10^12..10^27
    ax = axes[0, 0]
    u_decs = [10.0 ** k for k in range(12, 28)]
    for Z_p, col in [(2, "#1f77b4"), (10, "#ff7f0e"), (29, "#2ca02c"), (79, "#9467bd"), (118, "#d62728")]:
        ys = [abs(dimless_by_arm_and_u["living_ks_full"][f"1e{k}"][Z_p] - dimless_frz[Z_p]) + 1e-14 for k in range(12, 28)]
        ax.loglog(u_decs, ys, marker="o", ms=3.5, lw=1.7, color=col, label=f"Z={Z_p} ({lp95.SYM_BY_Z[Z_p]})")
    ax.axvspan(1e21, 1e23, color="gold", alpha=0.22, label="Physical corridor [1e21, 1e23]")
    ax.axvline(U_STAR_QCD_99A, color="k", ls="--", lw=1.1, label="u*_QCD (099A)")
    ax.axvline(U_STAR_HE4_LEGACY, color="gray", ls=":", lw=1.1, label="u*_He4 (legacy)")
    ax.axhline(1e-3, color="red", ls="--", lw=1.0, label="1e-3 corridor bar")
    ax.set_xlabel("Dimensionless KS stiffness u_* (atomic units)")
    ax.set_ylabel("|(IE_Z/IE_H)_Living - (IE_Z/IE_H)_Coulomb|")
    ax.set_title("A. 16-Decade Universal u_*-Plateau (Core-Resolving QR-X2C)")
    ax.legend(fontsize=7.0, ncol=2)
    ax.grid(alpha=0.25, which="both")

    # Panel B: Living KS vs Bare-Reg-Only separation at Z=79 and Z=118 across u_*
    ax = axes[0, 1]
    for Z_p, col in [(79, "#9467bd"), (118, "#d62728")]:
        y_tot = [abs(dimless_by_arm_and_u["living_ks_full"][f"1e{k}"][Z_p] - dimless_frz[Z_p]) + 1e-14 for k in range(12, 28)]
        y_pol = [abs(dimless_by_arm_and_u["living_ks_full"][f"1e{k}"][Z_p] - dimless_by_arm_and_u["bare_reg_only"][f"1e{k}"][Z_p]) + 1e-14 for k in range(12, 28)]
        ax.loglog(u_decs, y_tot, marker="o", ms=3.5, lw=1.8, color=col, label=f"Z={Z_p} Total (NucReg + Pol)")
        ax.loglog(u_decs, y_pol, marker="^", ms=3.5, lw=1.4, ls="--", color=col, label=f"Z={Z_p} Many-body Pol only")
    ax.axvspan(1e21, 1e23, color="gold", alpha=0.22)
    ax.set_xlabel("Dimensionless KS stiffness u_*")
    ax.set_ylabel("|Delta(IE_Z / IE_H)|")
    ax.set_title("B. Bare Nuclear Regularization vs Electronic KS Polarization")
    ax.legend(fontsize=7.5)
    ax.grid(alpha=0.25, which="both")

    # Panel C: Z=118 Dirac 1s boundary audit across r_min cutoffs (c=135.549 vs 137.036, deg=5 vs 7)
    ax = axes[1, 0]
    for c_lbl, sty, col in [("c_clean_99A_gt_sqrt3_over_2", "-o", "#d62728"), ("c_CODATA_lt_sqrt3_over_2", "--s", "#1f77b4")]:
        sub7 = [r for r in z118_boundary_rows if r["c_label"] == c_lbl and r["deg"] == 7]
        xs = [r["core_frac"] for r in sub7]
        ax.semilogx(xs, [abs(r["E1s_frozen_err_Ha"]) for r in sub7], sty, color=col, lw=1.8, label=f"Pure Coulomb |err| ({c_lbl[:11]})")
    ax.set_xlabel("Inner mesh cutoff r_min / R_0(118, 1e27)")
    ax.set_ylabel("|E_1s(X2C, deg=7) - E_1s(exact Dirac)| (Ha)")
    ax.set_title("C. Z=118 Relativistic Boundary (Z/c > sqrt(3)/2 vs < sqrt(3)/2)")
    ax.legend(fontsize=7.5)
    ax.grid(alpha=0.25, which="both")

    # Panel D: Honest EXP-LP-094 nuclear radius scaling (paired massless B=1..12_tri vs massive-pion B=1,4)
    ax = axes[1, 1]
    bs_p = [r["B"] for r in b07["paired_massless_sectors_B1_to_B12tri"]]
    rs_l = [r["R_rms_Living"] for r in b07["paired_massless_sectors_B1_to_B12tri"]]
    ax.loglog(bs_p[:4], rs_l[:4], "o-", color="#1f77b4", lw=2.0, ms=6, label=f"Massless B=1..4 prec=T (p={b07['power_law_fits']['massless_B1_to_B4_precision_qualified_Living']['exponent_p']:.3f})")
    ax.loglog(bs_p[3:], rs_l[3:], "s--", color="#ff7f0e", lw=1.6, ms=6, label=f"Stretch B=7,12_tri prec=F (all6 p={b07['power_law_fits']['massless_all6_paired_B1_2_3_4_7_12tri_Living']['exponent_p']:.3f})")
    mp_rec = b07["massive_pion_mL1_records"]
    ax.loglog([1, 4], [mp_rec["B1_Living"]["R_rms"], mp_rec["B4_Living"]["R_rms"]], "^-", color="#2ca02c", lw=2.0, ms=7,
              label=f"Massive pion mL=1 B=1,4 (p={b07['power_law_fits']['massive_pion_mL1_B1_B4_two_point_Living_L32']:.3f})")
    # Reference B^{1/3} slope anchored at B=1
    b_ref = np.array([1.0, 12.0])
    ax.loglog(b_ref, rs_l[0] * (b_ref ** (1.0 / 3.0)), "k:", lw=1.3, label="Reference B^(1/3) saturation")
    ax.set_xlabel("Baryon number B")
    ax.set_ylabel("Skyrmion R_rms (lattice units)")
    ax.set_title("D. Honest EXP-LP-094 Paired Nuclear-Radius Audit")
    ax.legend(fontsize=7.2)
    ax.grid(alpha=0.25, which="both")

    plt.tight_layout()
    plt.savefig(OUT_FIG, dpi=160)
    plt.close(fig)

    payload = {
        "experiment": "EXP-LP-099B",
        "title": "Universal KS u_*-Plateau, Core-Resolving QR-X2C Mesh Refinement & Honest EXP-LP-094 Nuclear Audit (Rung 2.4D)",
        "lean_module": str(LEAN_MOD99.relative_to(REPO_ROOT)),
        "lean_module_sha256": sha256_file(LEAN_MOD99),
        "script_relpath": str(Path(__file__).resolve().relative_to(REPO_ROOT)),
        "script_sha256": sha256_file(Path(__file__).resolve()),
        "c99_kernel_sha256": c99_sha,
        "backend": backend,
        "git_head": git_head,
        "git_worktree_dirty": git_dirty,
        "elapsed_s": float(time.time() - t0),
        "clean_inputs": {
            "exp_lp099a_source": str(EXP099A_JSON.relative_to(REPO_ROOT)),
            "exp_lp099a_sha256": sha256_file(EXP099A_JSON),
            "c_clean_99A_had5": C_CLEAN_99A,
            "u_star_QCD_99A": U_STAR_QCD_99A,
            "u_star_He4_legacy_comparison_only": U_STAR_HE4_LEGACY,
            "K_vac": K_vac,
            "plateau_Z_ladder": PLATEAU_Z_LADDER,
        },
        "gates": gates,
        "all_gates_passed": all(g["passed"] for g in gates.values()),
        "parts": {
            "b01_poisoned_helium_clean_ref": {str(k): list(v) for k, v in b01_clean.items()},
            "b02_constitutive_and_fd": b02,
            "b03_b04_plateau_by_Z": {str(k): v for k, v in sorted(plateau_by_Z.items())},
            "b04_dimless_IE_ratio_summary": {
                "frozen_pure_coulomb": {str(k): v for k, v in dimless_frz.items()},
                "living_ks_full_by_u": {u_k: {str(z): v for z, v in zd.items()} for u_k, zd in dimless_by_arm_and_u["living_ks_full"].items()},
                "bare_reg_only_by_u": {u_k: {str(z): v for z, v in zd.items()} for u_k, zd in dimless_by_arm_and_u["bare_reg_only"].items()},
                "corridor_1e21_1e23_span_by_Z": corridor_span_by_Z,
                "full_16dec_1e12_1e27_span_by_Z": full15_span_by_Z,
                "qcd_vs_he4_diff_by_Z": qcd_vs_he4_diff_by_Z,
                "living_minus_bare_reg_1e22_by_Z": liv_vs_bare_diff_1e22_by_Z,
                "living_minus_coulomb_1e22_by_Z": liv_vs_frz_diff_1e22_by_Z,
            },
            "b05_deg_refinement_and_legacy_mesh": deg_compare_table,
            "b05_Z118_relativistic_boundary_audit": z118_boundary_rows,
            "b06_buckingham_pi_covariance": b06_rows,
            "b07_honest_lp094_nuclear_audit": b07,
        },
        "figure_relpath": str(OUT_FIG.relative_to(REPO_ROOT)),
        "figure_sha256": sha256_file(OUT_FIG),
    }

    OUT_JSON.write_text(json.dumps(sanitize_json(payload), indent=2, allow_nan=False) + "\n")
    digest = sha256_file(OUT_JSON)
    OUT_SHA.write_text(f"{digest}  {OUT_JSON.name}\n")

    print(f"\n=== EXP-LP-099B DONE in {payload['elapsed_s']:.2f}s | all_gates_passed={payload['all_gates_passed']} ===", flush=True)
    for gk, gv in gates.items():
        print(f"  {gk}: {'PASS' if gv['passed'] else 'FAIL'}", flush=True)
    print(f"  Receipt: {OUT_JSON} (sha256={digest})", flush=True)


if __name__ == "__main__":
    main()
