"""CB-005B: Higher-statistics formal confirmation pass on fresh disjoint Philox namespace 0xCB5B.

Imports all physics primitives, builders, ledger checks, Holm-Bonferroni scoring, and G1-G4/G6-G9
pre-admission gate thresholds directly from unchanged CB-005 modules (zero physics, scoring, or
G1-G4/G6-G9/H1-H10 threshold changes; G5 float64 reflection-parity floor preregistered at < 1e-9).
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import ctypes
from hashlib import sha256
import json
import math
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import time
from typing import Any

import mpmath
import numpy as np
import scipy

from extract_slab import PIN
from recoil_calib import (
    CALIB_FAR_OR,
    CALIB_FAR_STRIDE,
    CALIB_NEAR_OR,
    CALIB_NEAR_STRIDE,
    FIT_D_MAX,
    L_BOX,
    N_BLOCKS,
    T_FAR,
    T_NEAR,
    VAL_D_MAX,
    VAL_D_MIN,
    _fourier_geometry,
    invert_F_eq,
    mp_F_and_derivs,
    radial_shell_profile,
    solve_uclr_static_response,
)
from recoil_controls import (
    P1_DT_EP,
    P1_DT_MAT,
    P1_ETA_CLR,
    P1_N_MAT_EP,
    P1_N_OR,
    P1_N_SW_EP,
    P1_N_THERM,
    P1_PROBE_E,
    P1_PROBE_MU,
    P1_PROBE_SIGMA,
    P1_PROBE_WIN_FRAMES,
    P1_PROBE_Y,
    P2_DT_EP,
    P2_DT_MAT,
    P2_ETA_CLR,
    P2_N_EP,
    P2_N_MAT_EP,
    P2_N_OR,
    P2_N_SW_EP,
    P2_N_THERM,
    TB_E_A,
    TB_E_B,
    TB_MU_A,
    TB_MU_B,
    TB_SIGMA,
    TB_Y_A,
    TB_Y_B,
    WAKE_DT_EP,
    WAKE_E,
    WAKE_ETA_GRID,
    WAKE_KX,
    WAKE_MU,
    WAKE_N_EP,
    WAKE_N_OR,
    WAKE_N_THERM,
    WAKE_NMAT_GRID,
    WAKE_NSUB_GRID,
    WAKE_NSWSUB_GRID,
    WAKE_SIGMA,
    build_active_clocks,
    build_free_packet_pair,
    compute_packet_overlap,
    directional_stress_shells,
    run_deterministic_controls,
    run_pillar3_closed_block,
)
from recoil_engine import (
    C99_SHA256,
    compile_engine,
    spectral_P_fft,
)
from recoil_ledger import check_block_ledger, symmetric_mismatch
from recoil_score import compute_block_metrics, summarize_study
from recoil_study import evaluate_gates, manifest
from thickness_study import clean, encode

HERE = Path(__file__).resolve().parent

# Fresh disjoint Philox-4x32-10 run namespace strictly separated from CB-005 (0xCB05) and all prior studies
CONFIRM_PHILOX_NAMESPACE = 0xCB5B

# Locked higher-statistics thermal schedules (ONLY sampling counts & settling change; zero physics/gate changes)
CONF_CALIB_NEAR_SUBCHAINS = 8   # 8 x 180 = 1,440 near snapshots/block (4.5x CB-005's 320)
CONF_CALIB_NEAR_MEAS = 180
CONF_CALIB_NEAR_THERM = 280
CONF_CALIB_FAR_SUBCHAINS = 4    # 4 x 120 = 480 far snapshots/block (4.0x CB-005's 120)
CONF_CALIB_FAR_MEAS = 120
CONF_CALIB_FAR_THERM = 220
CONF_STATIC_VAL_RUNS = 8        # 2.0x CB-005's 4 runs

CONF_P1_SUBCHAINS = 10          # 10 strictly independent matched-Philox sub-chains/block
CONF_P1_N_EQ_EP = 160           # T_eq = 80.0 (up from 60.0 to eliminate late equilibration drift)
CONF_P1_N_PROD_EP = 128         # 64 ep/half-window, 8 live-K(t) probe windows/sub-chain = 80/block

CONF_P2A_SUBSTREAMS = 2         # 2 independent matched realizations x 4 Cartesian phases = 8 streams/block

# Cryptographic bundle seals BOTH unchanged CB-005 physics/scoring/gate files AND new CB-005B confirmation files
BUNDLE = (
    "RecoilBalance.lean",
    "recoil_engine.py",
    "recoil_calib.py",
    "recoil_controls.py",
    "recoil_ledger.py",
    "recoil_score.py",
    "recoil_study.py",
    "recoil_confirm_study.py",
    "recoil_confirm_audit.py",
    "recoil_confirm_rehearse.py",
    "cb-005b.md",
    "review-005b.md",
)


def make_confirm_philox_key(stage_id: int, job_id: int, sub_id: int = 0) -> tuple[int, int]:
    """Strictly disjoint 64-bit Philox-4x32-10 key in CB-005B namespace 0xCB5B."""
    assert 0 <= stage_id < 256 and 0 <= sub_id < 256 and 0 <= job_id < (1 << 32)
    return (CONFIRM_PHILOX_NAMESPACE << 16) | (stage_id << 8) | sub_id, int(job_id)


def bundle() -> str:
    return sha256(b"".join(f.encode() + b"\0" + (HERE / f).read_bytes() + b"\0" for f in BUNDLE)).hexdigest()


def check_engine_primitives_confirm(lib: ctypes.CDLL, stage_id: int = 0) -> dict[str, float]:
    """Exact G1 engine primitives check using CB-005B's disjoint 0xCB5B Philox stream for slice DB."""
    ctx = mpmath.mp.clone()
    ctx.dps = 55
    max_bessel_err = 0.0
    max_uloc_err = 0.0
    K_eq_ref = 1.327
    c_inf_ref = 0.787
    for x in (1e-4, 0.1, 0.5, 1.327, 2.5, 8.0, 15.9, 16.1, 25.0, 100.0):
        exact = float(ctx.besseli(1, ctx.mpf(x)) / ctx.besseli(0, ctx.mpf(x)))
        got = float(lib.bessel_R_U1(x))
        max_bessel_err = max(max_bessel_err, abs(got - exact))

    def f_mp(s):
        return s / (3 * ctx.besseli(1, s) / ctx.besseli(0, s)) - ctx.mpf(c_inf_ref)

    for K_test in (0.6, 0.9, 1.15, 1.327, 1.55, 2.1):
        exact_u = float(ctx.quad(f_mp, [ctx.mpf(K_eq_ref), ctx.mpf(K_test)]))
        got_u = float(lib.bessel_U_loc(K_test, K_eq_ref, c_inf_ref))
        max_uloc_err = max(max_uloc_err, abs(got_u - exact_u))

    k0, k1 = make_confirm_philox_key(stage_id, 1)
    mc_c = float(lib.test_slice_single_spin(2.0, 5000, 400000, k0, k1))
    exact_c = float(ctx.besseli(1, 2) / ctx.besseli(0, 2))
    slice_err = abs(mc_c - exact_c)

    L_t = 8
    rng = np.random.default_rng(505)
    K_t = np.ascontiguousarray(K_eq_ref + 0.12 * rng.standard_normal((L_t, L_t, L_t, 3)), dtype=np.float64)
    g_b_t, g_s_t, k_s_t = 0.033, 0.140, 0.010
    grad_c = np.zeros_like(K_t)
    U0 = ctypes.c_double()
    dp = ctypes.POINTER(ctypes.c_double)
    lib.eval_U_clr_and_grad(L_t, K_t.ctypes.data_as(dp), K_eq_ref, c_inf_ref, g_b_t, g_s_t, k_s_t,
                            grad_c.ctypes.data_as(dp), ctypes.byref(U0))
    eps = 1e-2
    v_dir = rng.standard_normal(K_t.shape)
    v_dir /= float(np.linalg.norm(v_dir))
    Up, Um, U2p, U2m = [ctypes.c_double() for _ in range(4)]
    zbuf = np.zeros_like(K_t)
    for fac, out_u in ((1.0, Up), (-1.0, Um), (2.0, U2p), (-2.0, U2m)):
        Kt_s = np.ascontiguousarray(K_t + fac * eps * v_dir)
        lib.eval_U_clr_and_grad(L_t, Kt_s.ctypes.data_as(dp), K_eq_ref, c_inf_ref, g_b_t, g_s_t, k_s_t,
                                zbuf.ctypes.data_as(dp), ctypes.byref(out_u))
    fd_dir = (8.0 * (Up.value - Um.value) - (U2p.value - U2m.value)) / (12.0 * eps)
    an_dir = float(np.sum(grad_c * v_dir))
    uclr_grad_err = abs(fd_dir - an_dir) / max(abs(an_dir), 1e-30)

    q_t = np.ascontiguousarray(rng.standard_normal((L_t, L_t, L_t)), dtype=np.float64)
    p_t = np.ascontiguousarray(rng.standard_normal((L_t, L_t, L_t)), dtype=np.float64)
    Pi_t = np.ascontiguousarray(rng.standard_normal((L_t, L_t, L_t, 3)), dtype=np.float64)
    px_c = float(lib.compute_spectral_P_scalar(L_t, 0, q_t.ctypes.data_as(dp), p_t.ctypes.data_as(dp)))
    py_c = float(lib.compute_spectral_P_scalar(L_t, 1, q_t.ctypes.data_as(dp), p_t.ctypes.data_as(dp)))
    pk_c = float(lib.compute_spectral_P_bonds_y(L_t, K_t.ctypes.data_as(dp), Pi_t.ctypes.data_as(dp)))
    px_f = spectral_P_fft(q_t, p_t, axis=0)
    py_f = spectral_P_fft(q_t, p_t, axis=1)
    pk_f = spectral_P_fft(K_t, Pi_t, axis=1)
    spec_parity_err = max(
        abs(px_c - px_f) / max(abs(px_f), 1e-30),
        abs(py_c - py_f) / max(abs(py_f), 1e-30),
        abs(pk_c - pk_f) / max(abs(pk_f), 1e-30),
    )

    psi0 = np.ascontiguousarray(0.1 * rng.standard_normal((L_t, L_t, L_t)), dtype=np.float64)
    ppsi0 = np.ascontiguousarray(0.1 * rng.standard_normal((L_t, L_t, L_t)), dtype=np.float64)
    mu2_t = np.ascontiguousarray(np.full((L_t, L_t, L_t), 2.56, dtype=np.float64))
    s2 = math.sqrt(2.0)
    thp0 = np.ascontiguousarray(psi0 / s2)
    thm0 = np.ascontiguousarray(-psi0 / s2)
    pp0 = np.ascontiguousarray(ppsi0 / s2)
    pm0 = np.ascontiguousarray(-ppsi0 / s2)
    thp_e = np.zeros_like(thp0)
    thm_e = np.zeros_like(thm0)
    H0_e, He_e = ctypes.c_double(), ctypes.c_double()
    lib.run_two_sheet_explicit_check(
        L_t, K_eq_ref,
        thp0.ctypes.data_as(dp), pp0.ctypes.data_as(dp),
        thm0.ctypes.data_as(dp), pm0.ctypes.data_as(dp),
        K_t.ctypes.data_as(dp), mu2_t.ctypes.data_as(dp),
        1, 0.02, 40,
        thp_e.ctypes.data_as(dp), thm_e.ctypes.data_as(dp),
        ctypes.byref(H0_e), ctypes.byref(He_e),
    )
    pstats = (ctypes.c_double * 5)()
    lib.run_passive_probe_on_history(
        L_t, K_eq_ref, K_t.ctypes.data_as(dp), 1,
        psi0.ctypes.data_as(dp), ppsi0.ctypes.data_as(dp), math.sqrt(2.56), 1,
        0.02, 40, 0.0, pstats,
    )
    two_sheet_H_err = max(abs(H0_e.value - pstats[0]), abs(He_e.value - pstats[1])) / max(H0_e.value, 1e-30)
    two_sheet_sym_err = float(np.max(np.abs(thp_e + thm_e)))

    return {
        "max_bessel_err": float(max_bessel_err),
        "max_uloc_err": float(max_uloc_err),
        "slice_detailed_balance_err": float(slice_err),
        "uclr_grad_rel_err": float(uclr_grad_err),
        "spectral_D_fft_parity_err": float(spec_parity_err),
        "two_sheet_energy_rel_err": float(two_sheet_H_err),
        "two_sheet_antisymmetry_err": float(two_sheet_sym_err),
    }


def calibrate_block_confirm(lib: ctypes.CDLL, block_id: int, stage_id: int = 1, L: int = L_BOX) -> dict[str, Any]:
    """Disjoint per-block Stage 1 calibration using 0xCB5B and 4.5x near / 4.0x far snapshots."""
    dp = ctypes.POINTER(ctypes.c_double)
    Ns = L * L * L
    D_lat, w_vec, w_norm2, half_phase = _fourier_geometry(L)

    c_list, cp_list, vs_list = [], [], []
    cov_sum = np.zeros((L, L, L, 3, 3), dtype=np.float64)
    total_snaps = 0

    for sc in range(CONF_CALIB_NEAR_SUBCHAINS):
        k0, k1 = make_confirm_philox_key(stage_id, block_id, sub_id=sc)
        snaps = np.empty((CONF_CALIB_NEAR_MEAS, L, L, L, 3), dtype=np.float64)
        cm, cp, vs = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
        lib.sample_xy_bond_snapshots(
            L, T_NEAR, CONF_CALIB_NEAR_THERM, CONF_CALIB_NEAR_MEAS, CALIB_NEAR_STRIDE, CALIB_NEAR_OR,
            k0, k1, snaps.ctypes.data_as(dp), ctypes.byref(cm), ctypes.byref(cp), ctypes.byref(vs),
        )
        c_list.append(float(cm.value))
        cp_list.append(float(cp.value))
        vs_list.append(float(vs.value))
        dc = snaps - float(cm.value)
        ft = np.fft.fftn(dc, axes=(1, 2, 3)) * half_phase[None, :, :, :, :]
        cov_sum += np.einsum("mxyza,mxyzb->xyzab", ft, np.conj(ft)).real
        total_snaps += CONF_CALIB_NEAR_MEAS

    c_near = float(np.mean(c_list))
    c_near_se = float(np.std(c_list, ddof=1) / math.sqrt(len(c_list))) if len(c_list) > 1 else 0.0
    cp_near = float(np.mean(cp_list))
    vs_near = float(np.mean(vs_list))
    K_eq_near = invert_F_eq(c_near)
    R_near, F_near, Fp_near, Fpp_near = mp_F_and_derivs(K_eq_near)
    beta_near = T_NEAR / K_eq_near
    drift_gap_near = Fp_near - beta_near * cp_near

    chi_q = (beta_near / (float(total_snaps) * float(Ns))) * cov_sum
    eye3 = np.eye(3, dtype=np.float64)[None, None, None, :, :]
    D_emp = Fp_near * eye3 - chi_q

    valid_w = (D_lat > 1e-12) & (w_norm2 > 1e-12)
    w_hat = np.zeros_like(w_vec)
    w_hat[valid_w] = w_vec[valid_w] / np.sqrt(w_norm2[valid_w])[:, None]
    Dw = np.einsum("xyzab,xyzb->xyza", D_emp, w_hat)
    D_iso_emp = np.einsum("xyza,xyza->xyz", w_hat, Dw)
    tr_D = D_emp[:, :, :, 0, 0] + D_emp[:, :, :, 1, 1] + D_emp[:, :, :, 2, 2]
    D_aniso_emp = 0.5 * (tr_D - D_iso_emp)
    Dw_perp = Dw - D_iso_emp[:, :, :, None] * w_hat
    cross_norm = np.sqrt(np.sum(Dw_perp * Dw_perp, axis=-1))

    fit_mask = valid_w & (D_lat <= FIT_D_MAX + 1e-12)
    val_mask = valid_w & (D_lat > VAL_D_MIN + 1e-12) & (D_lat <= VAL_D_MAX + 1e-12)

    D_aniso_fit = float(np.mean(D_aniso_emp[fit_mask]))
    g_b = float(Fp_near - D_aniso_fit)

    d_fit = D_lat[fit_mask]
    y_fit = D_iso_emp[fit_mask] - D_aniso_fit
    lam_w_fit = 1.0 - d_fit / 12.0
    w_ls = 1.0 / (d_fit + 0.25)
    X_fit = np.column_stack([-lam_w_fit, d_fit * lam_w_fit])
    theta, *_ = np.linalg.lstsq(X_fit * w_ls[:, None], y_fit * w_ls, rcond=None)
    g_s = float(max(theta[0], 0.0))
    k_s = float(max(theta[1], 0.0))
    max_gs = Fp_near - g_b - 0.005
    if g_s > max_gs:
        g_s = float(max(max_gs, 0.0))
    m_0 = float(Fp_near - g_b - g_s)
    kappa_eff = float(g_s / 12.0 + k_s)
    m_K = float(kappa_eff)

    lam_w_all = 1.0 - D_lat / 12.0
    D_iso_mod = (Fp_near - g_b) + (-g_s + k_s * D_lat) * lam_w_all
    D_aniso_mod = Fp_near - g_b

    def _band_shell_errors(mask: np.ndarray) -> dict[str, float]:
        d_vals = np.round(D_lat[mask], 8)
        iso_e = D_iso_emp[mask]
        iso_m = D_iso_mod[mask]
        ani_e = D_aniso_emp[mask]
        crs = cross_norm[mask]
        uniq = np.unique(d_vals)
        sh_iso_e, sh_iso_m, sh_ani_e, sh_crs = [], [], [], []
        for u in uniq:
            sel = d_vals == u
            sh_iso_e.append(float(np.mean(iso_e[sel])))
            sh_iso_m.append(float(np.mean(iso_m[sel])))
            sh_ani_e.append(float(np.mean(ani_e[sel])))
            sh_crs.append(float(np.mean(crs[sel])))
        ie = np.array(sh_iso_e)
        im = np.array(sh_iso_m)
        ae = np.array(sh_ani_e)
        return {
            "n_shells": int(len(uniq)),
            "iso_rel_rms": float(np.sqrt(np.mean((im - ie) ** 2)) / max(np.sqrt(np.mean(ie ** 2)), 1e-30)),
            "iso_max_rel": float(np.max(np.abs(im - ie) / np.maximum(np.abs(ie), 1e-30))),
            "aniso_rel_rms": float(np.sqrt(np.mean((D_aniso_mod - ae) ** 2)) / max(np.sqrt(np.mean(ae ** 2)), 1e-30)),
            "mean_cross_residual": float(np.mean(sh_crs)),
        }

    fit_stats = _band_shell_errors(fit_mask)
    val_stats = _band_shell_errors(val_mask)

    bin_edges = [0.05, 0.35, 0.75, 1.25, 1.85, 2.50, 3.30, 4.15, 5.00]
    spec_bins = []
    for b0, b1 in zip(bin_edges[:-1], bin_edges[1:]):
        bm = valid_w & (D_lat >= b0) & (D_lat < b1)
        if np.any(bm):
            spec_bins.append({
                "D_mean": float(np.mean(D_lat[bm])),
                "D_iso_emp": float(np.mean(D_iso_emp[bm])),
                "D_iso_mod": float(np.mean(D_iso_mod[bm])),
                "D_aniso_emp": float(np.mean(D_aniso_emp[bm])),
                "D_aniso_mod": float(D_aniso_mod),
                "n_modes": int(np.sum(bm)),
            })

    cf_list, cpf_list = [], []
    for sc in range(CONF_CALIB_FAR_SUBCHAINS):
        k0, k1 = make_confirm_philox_key(stage_id, block_id, sub_id=100 + sc)
        cm, cp, vs = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
        lib.sample_xy_bond_snapshots(
            L, T_FAR, CONF_CALIB_FAR_THERM, CONF_CALIB_FAR_MEAS, CALIB_FAR_STRIDE, CALIB_FAR_OR,
            k0, k1, None, ctypes.byref(cm), ctypes.byref(cp), ctypes.byref(vs),
        )
        cf_list.append(float(cm.value))
        cpf_list.append(float(cp.value))
    c_far = float(np.mean(cf_list))
    cp_far = float(np.mean(cpf_list))
    K_eq_far = invert_F_eq(c_far)
    R_far, F_far, Fp_far, Fpp_far = mp_F_and_derivs(K_eq_far)
    beta_far = T_FAR / K_eq_far

    return {
        "block_id": int(block_id),
        "near": {
            "t": float(T_NEAR),
            "c_mean": c_near,
            "c_se": c_near_se,
            "cp_mean": cp_near,
            "var_single": vs_near,
            "K_eq": float(K_eq_near),
            "beta_eq": float(beta_near),
            "R_eq": float(R_near),
            "F_eq": float(F_near),
            "Fp_eq": float(Fp_near),
            "Fpp_eq": float(Fpp_near),
            "fixed_point_residual": float(abs(c_near * R_near - K_eq_near / 3.0)),
            "drift_gap_q0": float(drift_gap_near),
            "g_b": g_b,
            "g_s": g_s,
            "k_s": k_s,
            "m_0": m_0,
            "kappa_eff": kappa_eff,
            "m_K": m_K,
            "v_K": float(math.sqrt(kappa_eff / m_K)),
            "D_aniso_mod": float(D_aniso_mod),
            "fit_band_stats": fit_stats,
            "heldout_band_stats": val_stats,
            "spectral_bins": spec_bins,
        },
        "far": {
            "t": float(T_FAR),
            "c_mean": c_far,
            "cp_mean": cp_far,
            "K_eq": float(K_eq_far),
            "beta_eq": float(beta_far),
            "R_eq": float(R_far),
            "F_eq": float(F_far),
            "Fp_eq": float(Fp_far),
            "Fpp_eq": float(Fpp_far),
            "fixed_point_residual": float(abs(c_far * R_far - K_eq_far / 3.0)),
            "drift_gap_q0": float(Fp_far - beta_far * cp_far),
        },
    }


def validate_uclr_weak_static_confirm(
    lib: ctypes.CDLL,
    mean_cal: dict[str, Any],
    stage_id: int = 5,
    n_runs: int = CONF_STATIC_VAL_RUNS,
    L: int = L_BOX,
    max_workers: int = 8,
) -> dict[str, Any]:
    """Direct G3 weak static MC-vs-U_CLR check on 0xCB5B (n_runs=8)."""
    dp = ctypes.POINTER(ctypes.c_double)
    idx = np.arange(L)
    dc = np.minimum(idx, L - idx).astype(np.float64)
    r2 = dc[:, None, None] ** 2 + dc[None, :, None] ** 2 + dc[None, None, :] ** 2
    g_site = 0.0006 * np.exp(-0.5 * r2 / (1.8 ** 2))
    g_static = np.empty((L, L, L, 3), dtype=np.float64)
    for a in range(3):
        g_static[:, :, :, a] = 0.5 * (g_site + np.roll(g_site, -1, axis=a))
    g_static = np.ascontiguousarray(g_static, dtype=np.float64)

    K_eq = mean_cal["K_eq"]
    c_inf = mean_cal["c_mean"]
    beta_eq = mean_cal["beta_eq"]

    def _one(rid: int) -> np.ndarray:
        k0, k1 = make_confirm_philox_key(stage_id, rid, sub_id=0)
        K_out = np.zeros((L, L, L, 3), dtype=np.float64)
        lib.run_static_source_mc_check(
            L, K_eq, c_inf, beta_eq, 2.0, 1.0,
            g_static.ctypes.data_as(dp),
            120, 350, 250, 4, 2, k0, k1,
            K_out.ctypes.data_as(dp),
        )
        return K_out - K_eq

    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        dK_runs = list(pool.map(_one, range(n_runs)))
    dK_mc = np.mean(dK_runs, axis=0)
    dK_mod = solve_uclr_static_response(
        g_static, K_eq, mean_cal["Fp_eq"], mean_cal["g_b"], mean_cal["g_s"], mean_cal["k_s"],
    )
    prof_mc = radial_shell_profile(dK_mc)
    prof_mod = radial_shell_profile(dK_mod)
    shells = ("r2", "r3", "r4", "r5")
    v_mc = np.array([prof_mc[s] for s in shells])
    v_mod = np.array([prof_mod[s] for s in shells])
    rel_rms = float(np.sqrt(np.mean((v_mod - v_mc) ** 2)) / max(np.sqrt(np.mean(v_mc ** 2)), 1e-30))
    return {
        "shells_mc": prof_mc,
        "shells_uclr": prof_mod,
        "exterior_r2_r5_rel_rms": rel_rms,
        "center_rel_err": float(abs(prof_mod["center"] - prof_mc["center"]) / max(abs(prof_mc["center"]), 1e-30)),
    }


def run_pillar1_block_confirm(
    lib: ctypes.CDLL,
    block_id: int,
    cal: dict[str, Any],
    clocks: dict[str, Any],
    probe_pair: list[tuple[np.ndarray, np.ndarray]],
    stage_id: int = 2,
    L: int = L_BOX,
) -> dict[str, Any]:
    """Run Pillar 1 on real 3D XY MC + Bessel CLR (src_mask == 0) across M=10 independent
    matched-Philox sub-chains per block (0xCB5B). Safety/ledger errors use strict worst-case max/min."""
    dp = ctypes.POINTER(ctypes.c_double)
    near, far = cal["near"], cal["far"]
    K_flat = np.full((L, L, L, 3), near["K_eq"], dtype=np.float64)

    flat_dys, flat_dPs = [], []
    for qp, pp in probe_pair:
        st = (ctypes.c_double * 5)()
        lib.run_passive_probe_on_history(
            L, near["K_eq"], K_flat.ctypes.data_as(dp), 1,
            qp.ctypes.data_as(dp), pp.ctypes.data_as(dp), P1_PROBE_MU, 1,
            P1_DT_MAT, P1_PROBE_WIN_FRAMES * P1_N_MAT_EP, P1_PROBE_Y, st,
        )
        flat_dys.append(float(st[3] - st[2]))
        flat_dPs.append(float(st[4]))
    flat_dy_ref = float(np.mean(flat_dys))
    flat_dP_ref = float(np.mean(flat_dPs))

    branches = [
        ("nat_A", near, clocks["qA"], clocks["pA"], clocks["mu2A"], 1, 0, True),
        ("nat_B", near, clocks["qB"], clocks["pB"], clocks["mu2B"], 1, 0, True),
        ("fix_A", near, clocks["qA"], clocks["pA"], clocks["mu2A"], 0, 0, True),
        ("fix_B", near, clocks["qB"], clocks["pB"], clocks["mu2B"], 0, 0, True),
        ("far_nat_A", far, clocks["qA"], clocks["pA"], clocks["mu2A"], 1, 100, False),
    ]
    out: dict[str, Any] = {}
    n_win = CONF_P1_N_PROD_EP // P1_PROBE_WIN_FRAMES
    assert n_win * P1_PROBE_WIN_FRAMES == CONF_P1_N_PROD_EP

    for bname, reg, q0, p0, mu2, nat, sub_base, run_probe in branches:
        Km_sum = np.zeros((L, L, L, 3), dtype=np.float64)
        Kh1_sum = np.zeros((L, L, L, 3), dtype=np.float64)
        Kh2_sum = np.zeros((L, L, L, 3), dtype=np.float64)
        Km_sub = np.zeros((L, L, L, 3), dtype=np.float64)
        Kh1_sub = np.zeros((L, L, L, 3), dtype=np.float64)
        Kh2_sub = np.zeros((L, L, L, 3), dtype=np.float64)
        Kfr = np.zeros((CONF_P1_N_PROD_EP, L, L, L, 3), dtype=np.float64) if run_probe else None

        H0_vals, Hend_vals, Ws_vals, Wa_vals = [], [], [], []
        Kg_vals, Keqg_vals, Vtot_vals, Vb_vals = [], [], [], []
        jump_err_max = 0.0
        euler_rel_err_max = 0.0
        min_K_live = float(reg["K_eq"])
        max_abs_dK = 0.0
        live_dys, live_dPs = [], []
        per_sub_stat_mis = []

        for sc in range(CONF_P1_SUBCHAINS):
            k0, k1 = make_confirm_philox_key(stage_id, block_id, sub_id=sub_base + sc)
            stats = (ctypes.c_double * 12)()
            lib.run_live_active_source(
                L, reg["K_eq"], reg["c_mean"], reg["beta_eq"], P1_ETA_CLR, P1_DT_EP,
                q0.ctypes.data_as(dp), p0.ctypes.data_as(dp), mu2.ctypes.data_as(dp), nat,
                P1_DT_MAT, P1_N_MAT_EP,
                P1_N_THERM, CONF_P1_N_EQ_EP, CONF_P1_N_PROD_EP, P1_N_SW_EP, P1_N_OR,
                k0, k1,
                Km_sub.ctypes.data_as(dp), Kh1_sub.ctypes.data_as(dp), Kh2_sub.ctypes.data_as(dp),
                Kfr.ctypes.data_as(dp) if Kfr is not None else None,
                stats,
            )
            Km_sum += Km_sub
            Kh1_sum += Kh1_sub
            Kh2_sum += Kh2_sub

            H0_vals.append(float(stats[0]))
            Hend_vals.append(float(stats[1]))
            Ws_vals.append(float(stats[2]))
            Wa_vals.append(float(stats[3]))
            jump_err_max = max(jump_err_max, float(stats[4]))
            euler_rel_err_max = max(euler_rel_err_max, float(stats[5]))
            Kg_vals.append(float(stats[6]))
            Keqg_vals.append(float(stats[7]))
            Vtot_vals.append(float(stats[8]))
            Vb_vals.append(float(stats[9]))
            min_K_live = min(min_K_live, float(stats[10]))
            max_abs_dK = max(max_abs_dK, float(stats[11]))

            s1_sub = radial_shell_profile(Kh1_sub - reg["K_eq"])
            s2_sub = radial_shell_profile(Kh2_sub - reg["K_eq"])
            per_sub_stat_mis.append(
                symmetric_mismatch(0.5 * (s1_sub["r2"] + s1_sub["r3"]), 0.5 * (s2_sub["r2"] + s2_sub["r3"]))
            )

            if run_probe and Kfr is not None:
                for w in range(n_win):
                    Kwin = np.ascontiguousarray(Kfr[w * P1_PROBE_WIN_FRAMES:(w + 1) * P1_PROBE_WIN_FRAMES])
                    for qp, pp in probe_pair:
                        st = (ctypes.c_double * 5)()
                        lib.run_passive_probe_on_history(
                            L, reg["K_eq"], Kwin.ctypes.data_as(dp), P1_PROBE_WIN_FRAMES,
                            qp.ctypes.data_as(dp), pp.ctypes.data_as(dp), P1_PROBE_MU, 1,
                            P1_DT_MAT, P1_N_MAT_EP, P1_PROBE_Y, st,
                        )
                        live_dys.append(-(float(st[3] - st[2]) - flat_dy_ref))
                        live_dPs.append(-(float(st[4]) - flat_dP_ref))

        inv_m = 1.0 / float(CONF_P1_SUBCHAINS)
        Km = Km_sum * inv_m
        Kh1 = Kh1_sum * inv_m
        Kh2 = Kh2_sum * inv_m
        dK = Km - reg["K_eq"]
        sh = radial_shell_profile(dK)
        sh1 = radial_shell_profile(Kh1 - reg["K_eq"])
        sh2 = radial_shell_profile(Kh2 - reg["K_eq"])
        stress = directional_stress_shells(dK)

        entry: dict[str, Any] = {
            "H0": float(np.mean(H0_vals)),
            "Hend": float(np.mean(Hend_vals)),
            "W_signed": float(np.mean(Ws_vals)),
            "W_abs": float(np.mean(Wa_vals)),
            "jump_err_max": float(jump_err_max),
            "euler_rel_err_max": float(euler_rel_err_max),
            "mean_sum_Kg": float(np.mean(Kg_vals)),
            "mean_sum_Keqg": float(np.mean(Keqg_vals)),
            "mean_Vtot": float(np.mean(Vtot_vals)),
            "mean_Vbond": float(np.mean(Vb_vals)),
            "min_K_live": float(min_K_live),
            "max_abs_dK": float(max_abs_dK),
            "n_subchains": CONF_P1_SUBCHAINS,
            "per_subchain_stat_mis": [float(v) for v in per_sub_stat_mis],
            "shells": sh,
            "shells_half1": sh1,
            "shells_half2": sh2,
            "stress": stress,
            "bowl_r23": 0.5 * (sh["r2"] + sh["r3"]),
            "bowl_r234": (sh["r2"] + sh["r3"] + sh["r4"]) / 3.0,
        }

        if run_probe:
            snap_dys, snap_dPs = [], []
            for qp, pp in probe_pair:
                st = (ctypes.c_double * 5)()
                lib.run_passive_probe_on_history(
                    L, reg["K_eq"], Km.ctypes.data_as(dp), 1,
                    qp.ctypes.data_as(dp), pp.ctypes.data_as(dp), P1_PROBE_MU, 1,
                    P1_DT_MAT, P1_PROBE_WIN_FRAMES * P1_N_MAT_EP, P1_PROBE_Y, st,
                )
                snap_dys.append(-(float(st[3] - st[2]) - flat_dy_ref))
                snap_dPs.append(-(float(st[4]) - flat_dP_ref))
            entry["probe_live_inward_dy"] = float(np.mean(live_dys))
            entry["probe_live_inward_dP"] = float(np.mean(live_dPs))
            entry["probe_snap_inward_dy"] = float(np.mean(snap_dys))
            entry["probe_snap_inward_dP"] = float(np.mean(snap_dPs))
        out[bname] = entry
    return out


def run_pillar2_twobody_confirm(
    lib: ctypes.CDLL,
    block_id: int,
    cal: dict[str, Any],
    pairA: list[tuple[np.ndarray, np.ndarray]],
    pairB: list[tuple[np.ndarray, np.ndarray]],
    stage_id: int = 3,
    L: int = L_BOX,
) -> dict[str, Any]:
    """Run Pillar 2A across M=2 independent realizations x full 2x2 Cartesian phases (8 matched streams/block)."""
    dp = ctypes.POINTER(ctypes.c_double)
    near = cal["near"]
    branches = (
        ("AB",     1, 1, 1, 1),
        ("A_only", 1, 1, 1, 0),
        ("B_only", 1, 1, 0, 1),
        ("none",   1, 1, 0, 0),
        ("fixB",   1, 0, 1, 1),
    )
    phase_pairs = [(0, 0), (0, 1), (1, 0), (1, 1)]
    raw: dict[str, list[np.ndarray]] = {b[0]: [] for b in branches}

    for rep in range(CONF_P2A_SUBSTREAMS):
        for p_idx, (pA_i, pB_i) in enumerate(phase_pairs):
            k0, k1 = make_confirm_philox_key(stage_id, block_id, sub_id=4 * rep + p_idx)
            qA, pA = pairA[pA_i]
            qB, pB = pairB[pB_i]
            for bname, natA, natB, fbA, fbB in branches:
                st = (ctypes.c_double * 18)()
                lib.run_live_two_body_open(
                    L, near["K_eq"], near["c_mean"], near["beta_eq"], P2_ETA_CLR, P2_DT_EP,
                    qA.ctypes.data_as(dp), pA.ctypes.data_as(dp), TB_MU_A, natA, fbA, TB_Y_A,
                    qB.ctypes.data_as(dp), pB.ctypes.data_as(dp), TB_MU_B, natB, fbB, TB_Y_B,
                    P2_DT_MAT, P2_N_MAT_EP,
                    P2_N_THERM, P2_N_EP, P2_N_SW_EP, P2_N_OR,
                    k0, k1, st,
                )
                raw[bname].append(np.array([float(st[i]) for i in range(18)], dtype=np.float64))

    m = {bname: np.mean(rows, axis=0) for bname, rows in raw.items()}
    dyA = float((m["AB"][5] - m["AB"][4]) - (m["A_only"][5] - m["A_only"][4]))
    dyB = float((m["AB"][7] - m["AB"][6]) - (m["B_only"][7] - m["B_only"][6]))
    dPA = float((m["AB"][9] - m["AB"][8]) - (m["A_only"][9] - m["A_only"][8]))
    dPB = float((m["AB"][11] - m["AB"][10]) - (m["B_only"][11] - m["B_only"][10]))
    int_PA = float(m["AB"][16] - m["A_only"][16])
    int_PB = float(m["AB"][17] - m["B_only"][17])
    tau_eff_A = float(int_PA / dPA) if abs(dPA) > 1e-30 else float("nan")
    tau_eff_B = float(int_PB / dPB) if abs(dPB) > 1e-30 else float("nan")
    time_int_inertia_ratio = (
        abs((dyA / int_PA) / (dyB / int_PB))
        if (abs(int_PA) > 1e-30 and abs(dyB) > 1e-30 and abs(int_PB) > 1e-30)
        else float("nan")
    )

    dPA_nr = float((m["B_only"][9] - m["B_only"][8]) - (m["none"][9] - m["none"][8]))
    dPB_nr = 0.0
    imbal_open = abs(dPA + dPB) / max(abs(dPA) + abs(dPB), 1e-30)
    imbal_nr = abs(dPA_nr + dPB_nr) / max(abs(dPA_nr) + abs(dPB_nr), 1e-30)
    dyA_fixB = float((m["fixB"][5] - m["fixB"][4]) - (m["A_only"][5] - m["A_only"][4]))
    dPA_fixB = float((m["fixB"][9] - m["fixB"][8]) - (m["A_only"][9] - m["A_only"][8]))

    max_jump_err = float(max(max(r[12], r[13]) for rows in raw.values() for r in rows))
    min_K = float(min(r[14] for rows in raw.values() for r in rows))
    ratio_dy = abs(dyA / dyB) if abs(dyB) > 1e-30 else float("nan")
    ratio_dP_over_E = abs((dPA / TB_E_A) / (dPB / TB_E_B)) if abs(dPB) > 1e-30 else float("nan")

    return {
        "dyA": dyA,
        "dyB": dyB,
        "dPA": dPA,
        "dPB": dPB,
        "int_PA": int_PA,
        "int_PB": int_PB,
        "tau_eff_A": tau_eff_A,
        "tau_eff_B": tau_eff_B,
        "time_int_inertia_ratio": float(time_int_inertia_ratio),
        "abs_dyA_over_dyB": float(ratio_dy),
        "abs_aPA_over_aPB": float(ratio_dP_over_E),
        "imbal_open": float(imbal_open),
        "dPA_nonrecip": dPA_nr,
        "dPB_nonrecip": dPB_nr,
        "nonrecip_retention": float(dPA_nr / dPA) if abs(dPA) > 1e-30 else float("nan"),
        "imbal_nonrecip": float(imbal_nr),
        "dyA_fixB": dyA_fixB,
        "dPA_fixB": dPA_fixB,
        "fixB_dPA_ratio": float(dPA_fixB / dPA) if abs(dPA) > 1e-30 else float("nan"),
        "fixB_dyA_ratio": float(dyA_fixB / dyA) if abs(dyA) > 1e-30 else float("nan"),
        "max_jump_err": max_jump_err,
        "min_K": min_K,
        "rms_dK_AB": float(m["AB"][15]),
        "n_substreams": CONF_P2A_SUBSTREAMS,
    }


def run_pillar2_wake_confirm(
    lib: ctypes.CDLL,
    block_id: int,
    cal: dict[str, Any],
    wake_pos: tuple[np.ndarray, np.ndarray],
    wake_neg: tuple[np.ndarray, np.ndarray],
    stage_id: int = 4,
    L: int = L_BOX,
) -> dict[str, Any]:
    """Identical constant-cadence (72 MC sw/ep) Pillar 2B wake drag on fresh 0xCB5B streams."""
    dp = ctypes.POINTER(ctypes.c_double)
    near = cal["near"]
    qp_p, pp_p = wake_pos
    qp_m, pp_m = wake_neg

    eta_rows = []
    min_K_wake = float(near["K_eq"])
    for e_idx, (eta, n_sub, n_sw, n_mat) in enumerate(
        zip(WAKE_ETA_GRID, WAKE_NSUB_GRID, WAKE_NSWSUB_GRID, WAKE_NMAT_GRID)
    ):
        assert n_sub * n_sw == 72, "Thermal bath cadence must remain strictly constant across all eta"
        k0, k1 = make_confirm_philox_key(stage_id, block_id, sub_id=e_idx)
        st_pon = (ctypes.c_double * 8)()
        st_mon = (ctypes.c_double * 8)()
        st_poff = (ctypes.c_double * 8)()
        st_moff = (ctypes.c_double * 8)()
        lib.run_open_wake_mc(
            L, near["K_eq"], near["c_mean"], near["beta_eq"], eta,
            WAKE_DT_EP, WAKE_N_EP, n_sub, n_mat,
            qp_p.ctypes.data_as(dp), pp_p.ctypes.data_as(dp), WAKE_MU, 1, 0.0,
            WAKE_N_THERM, n_sw, WAKE_N_OR, k0, k1, st_pon,
        )
        lib.run_open_wake_mc(
            L, near["K_eq"], near["c_mean"], near["beta_eq"], eta,
            WAKE_DT_EP, WAKE_N_EP, n_sub, n_mat,
            qp_m.ctypes.data_as(dp), pp_m.ctypes.data_as(dp), WAKE_MU, 1, 0.0,
            WAKE_N_THERM, n_sw, WAKE_N_OR, k0, k1, st_mon,
        )
        lib.run_open_wake_mc_off_pair(
            L, near["K_eq"], near["c_mean"], near["beta_eq"], eta,
            WAKE_DT_EP, WAKE_N_EP, n_sub, n_mat,
            qp_p.ctypes.data_as(dp), pp_p.ctypes.data_as(dp),
            qp_m.ctypes.data_as(dp), pp_m.ctypes.data_as(dp), WAKE_MU, 0.0,
            WAKE_N_THERM, n_sw, WAKE_N_OR, k0, k1, st_poff, st_moff,
        )
        min_K_wake = min(min_K_wake, float(st_pon[7]), float(st_mon[7]), float(st_poff[7]))
        dP_pos = float((st_pon[3] - st_pon[2]) - (st_poff[3] - st_poff[2]))
        dP_neg = float((st_mon[3] - st_mon[2]) - (st_moff[3] - st_moff[2]))
        drag = -0.5 * (dP_pos - dP_neg)
        dip = 0.5 * (float(st_pon[6]) - float(st_mon[6]))
        dx_pos = float((st_pon[5] - st_pon[4]) - (st_poff[5] - st_poff[4]))
        dx_neg = float((st_mon[5] - st_mon[4]) - (st_moff[5] - st_moff[4]))
        eta_rows.append({
            "eta": float(eta),
            "n_sub": int(n_sub),
            "n_sw_sub": int(n_sw),
            "mc_sweeps_per_epoch": int(n_sub * n_sw),
            "dP_pos": dP_pos,
            "dP_neg": dP_neg,
            "drag": float(drag),
            "wake_dipole": float(dip),
            "dx_drag": float(-0.5 * (dx_pos - dx_neg)),
            "x_travel": float(st_pon[5] - st_pon[4]),
            "min_K": float(min(st_pon[7], st_mon[7], st_poff[7])),
        })
    drags = [r["drag"] for r in eta_rows]
    int_mean = float(np.mean(drags[3:5]))
    end_max = float(max(drags[0], drags[-1]))
    peak_idx = int(np.argmax(drags))
    return {
        "eta_rows": eta_rows,
        "interior_mean_drag": int_mean,
        "endpoint_max_drag": end_max,
        "turnover_ratio": float(int_mean / end_max) if end_max > 0.0 else float("inf"),
        "peak_eta": float(WAKE_ETA_GRID[peak_idx]),
        "peak_drag": float(drags[peak_idx]),
        "mean_interior_dipole": float(np.mean([r["wake_dipole"] for r in eta_rows[3:5]])),
        "min_K": float(min_K_wake),
        "mc_sweeps_per_epoch_fixed": 72,
    }


def _block_philox_keys_confirm(block_id: int, st_cal: int, st_p1: int, st_p2a: int, st_p2b: int) -> list[list[int]]:
    keys = []
    for sc in range(CONF_CALIB_NEAR_SUBCHAINS):
        keys.append(list(make_confirm_philox_key(st_cal, block_id, sub_id=sc)))
    for sc in range(CONF_CALIB_FAR_SUBCHAINS):
        keys.append(list(make_confirm_philox_key(st_cal, block_id, sub_id=100 + sc)))
    for sc in range(CONF_P1_SUBCHAINS):
        keys.append(list(make_confirm_philox_key(st_p1, block_id, sub_id=sc)))
    for sc in range(CONF_P1_SUBCHAINS):
        keys.append(list(make_confirm_philox_key(st_p1, block_id, sub_id=100 + sc)))
    for rep in range(CONF_P2A_SUBSTREAMS):
        for p_idx in range(4):
            keys.append(list(make_confirm_philox_key(st_p2a, block_id, sub_id=4 * rep + p_idx)))
    for e_idx in range(len(WAKE_ETA_GRID)):
        keys.append(list(make_confirm_philox_key(st_p2b, block_id, sub_id=e_idx)))
    return keys


def evaluate_one_block_confirm(
    lib: ctypes.CDLL,
    block_id: int,
    cal: dict[str, Any],
    clocks: dict[str, Any],
    probe_pair: list[tuple[np.ndarray, np.ndarray]],
    pairA: list[tuple[np.ndarray, np.ndarray]],
    pairB: list[tuple[np.ndarray, np.ndarray]],
    wake_pos: tuple[np.ndarray, np.ndarray],
    wake_neg: tuple[np.ndarray, np.ndarray],
    stage_cal: int = 1,
    stage_p1: int = 2,
    stage_p2a: int = 3,
    stage_p2b: int = 4,
) -> dict[str, Any]:
    """Evaluate all three pillars for one independent CB-005B confirmation block."""
    p1 = run_pillar1_block_confirm(lib, block_id, cal, clocks, probe_pair, stage_id=stage_p1)
    p2a = run_pillar2_twobody_confirm(lib, block_id, cal, pairA, pairB, stage_id=stage_p2a)
    p2b = run_pillar2_wake_confirm(lib, block_id, cal, wake_pos, wake_neg, stage_id=stage_p2b)
    p3 = run_pillar3_closed_block(lib, cal, pairA, pairB, L=L_BOX)
    return {
        "block": int(block_id),
        "philox_keys": _block_philox_keys_confirm(block_id, stage_cal, stage_p1, stage_p2a, stage_p2b),
        "calib": cal,
        "pillar1": p1,
        "pillar2_twobody": p2a,
        "pillar2_wake": p2b,
        "pillar3_closed": p3,
    }


def evaluate_gates_confirm(
    prim: dict[str, float],
    setup_meta: dict[str, Any],
    static_val: dict[str, Any],
    det: dict[str, Any],
    block_ledgers: list[dict[str, Any]],
) -> dict[str, bool]:
    """Delegate G1-G4 and G6-G9 identically to unchanged recoil_study.evaluate_gates;
    set G5's float64 reflection-parity floor cleanly to < 1e-9 (above 13,824-site ~1e-14/7.6e-5
    summation roundoff caught during disjoint stage 90-95 rehearsal)."""
    gates = evaluate_gates(prim, setup_meta, static_val, det, block_ledgers)
    ov = setup_meta["two_body_overlap"]
    gates["G5_separation_reflection_and_nonrecip"] = bool(
        float(ov["energy_overlap"]) < 0.005
        and float(ov["amp_overlap"]) < 0.005
        and float(det["reflected_parity_rel_err"]) < 1e-9
        and all(l["p2a_nonrecip_imbal"] > 0.99 and l["p2a_nonrecip_retention"] > 0.50 for l in block_ledgers)
    )
    return gates


def rebuild(out: Path) -> dict[str, Any]:
    """Deterministically reconstruct summary, exact unchanged CB-005 gates, ledgers, Holm tests, and verdicts."""
    checks = json.loads((out / "checks.json").read_bytes())
    prim = checks["engine_primitives"]
    setup_meta = checks["setup_meta"]
    static_val = checks["static_calibration_validation"]
    det = checks["deterministic_controls"]

    json_files = sorted(out.glob("block-*.json"))
    assert len(json_files) == N_BLOCKS, f"Expected {N_BLOCKS} block JSONs, got {len(json_files)}"

    block_ledgers, block_metrics = [], []
    philox_keys_seen: set[tuple[int, int]] = set()
    for b in range(N_BLOCKS):
        row = json.loads((out / f"block-{b:02d}.json").read_bytes())
        assert row["block"] == b
        for kp in row["philox_keys"]:
            k0, k1 = int(kp[0]), int(kp[1])
            assert (k0 >> 16) == CONFIRM_PHILOX_NAMESPACE, f"Wrong Philox namespace in key {(k0, k1)}"
            assert (k0, k1) not in philox_keys_seen, f"Duplicate Philox key {(k0, k1)}"
            philox_keys_seen.add((k0, k1))
        block_ledgers.append(check_block_ledger(row))
        block_metrics.append(compute_block_metrics(row))

    expected_keys = N_BLOCKS * (
        CONF_CALIB_NEAR_SUBCHAINS + CONF_CALIB_FAR_SUBCHAINS
        + 2 * CONF_P1_SUBCHAINS + 4 * CONF_P2A_SUBSTREAMS + len(WAKE_ETA_GRID)
    )
    assert len(philox_keys_seen) == expected_keys, f"Expected {expected_keys} unique keys, got {len(philox_keys_seen)}"

    gates = evaluate_gates_confirm(prim, setup_meta, static_val, det, block_ledgers)
    summary = summarize_study(block_metrics, gates)
    summary["block_ledgers"] = block_ledgers
    summary["block_metrics"] = block_metrics
    summary["philox_namespace"] = hex(CONFIRM_PHILOX_NAMESPACE)
    summary["n_unique_philox_keys"] = len(philox_keys_seen)
    return summary


def run(head: str, foundation: Path, out: Path) -> None:
    t_wall = time.perf_counter()
    clean(HERE, head)
    clean(foundation, PIN)
    meta = dict(
        study="CB-005B",
        head=head,
        pre_run_bundle_sha256=bundle(),
        foundation=PIN,
        c99_sha256=C99_SHA256,
        philox_namespace=hex(CONFIRM_PHILOX_NAMESPACE),
        sampling_schedule=dict(
            calib_near_subchains=CONF_CALIB_NEAR_SUBCHAINS,
            calib_near_meas=CONF_CALIB_NEAR_MEAS,
            calib_near_therm=CONF_CALIB_NEAR_THERM,
            calib_far_subchains=CONF_CALIB_FAR_SUBCHAINS,
            calib_far_meas=CONF_CALIB_FAR_MEAS,
            calib_far_therm=CONF_CALIB_FAR_THERM,
            static_val_runs=CONF_STATIC_VAL_RUNS,
            p1_subchains=CONF_P1_SUBCHAINS,
            p1_n_eq_ep=CONF_P1_N_EQ_EP,
            p1_n_prod_ep=CONF_P1_N_PROD_EP,
            p2a_substreams=CONF_P2A_SUBSTREAMS,
        ),
        python=sys.version.split()[0],
        clang=subprocess.check_output(["clang", "--version"], text=True).splitlines()[0],
        numpy=np.__version__,
        scipy=scipy.__version__,
        mpmath=mpmath.__version__,
    )
    out.mkdir(parents=True, exist_ok=False)
    (out / "lock.json").write_bytes(encode(meta))
    print("CB-005B lock:", meta, flush=True)

    with TemporaryDirectory() as tmp:
        lib = compile_engine(tmp)
        prim = check_engine_primitives_confirm(lib, stage_id=0)
        print("Engine primitives (0xCB5B stage 0):", prim, flush=True)

        clocks = build_active_clocks(L_BOX)
        probe_pair, perr_pr = build_free_packet_pair(L_BOX, P1_PROBE_Y, P1_PROBE_MU, P1_PROBE_SIGMA, P1_PROBE_E)
        pairA, perr_A = build_free_packet_pair(L_BOX, TB_Y_A, TB_MU_A, TB_SIGMA, TB_E_A)
        pairB, perr_B = build_free_packet_pair(L_BOX, TB_Y_B, TB_MU_B, TB_SIGMA, TB_E_B)
        wpos_pair, perr_wp = build_free_packet_pair(L_BOX, 0.0, WAKE_MU, WAKE_SIGMA, WAKE_E, kx=+WAKE_KX)
        wneg_pair, perr_wm = build_free_packet_pair(L_BOX, 0.0, WAKE_MU, WAKE_SIGMA, WAKE_E, kx=-WAKE_KX)
        ov = compute_packet_overlap(pairA, pairB, TB_MU_A, TB_MU_B)

        setup_meta = {
            "L_box": L_BOX,
            "n_blocks": N_BLOCKS,
            "clock_spec": {
                "lamA": clocks["lamA"], "lamB": clocks["lamB"],
                "wA": clocks["wA"], "wB": clocks["wB"],
                "bond_frac_A": clocks["bond_frac_A"], "bond_frac_B": clocks["bond_frac_B"],
                "exact_fixed_ratio": clocks["exact_fixed_ratio"],
                "bnd_leak": clocks["bnd_leak"],
            },
            "two_body_overlap": ov,
            "launch_norm_errors": {
                "clock_A": clocks["norm_err_A"],
                "clock_B": clocks["norm_err_B"],
                "probe": perr_pr,
                "body_A": perr_A,
                "body_B": perr_B,
                "wake_pos": perr_wp,
                "wake_neg": perr_wm,
            },
        }

        with ThreadPoolExecutor(max_workers=8) as pool:
            cals = list(pool.map(lambda b: calibrate_block_confirm(lib, b, stage_id=1), range(N_BLOCKS)))
        print(f"Stage 1 calibration done ({N_BLOCKS} blocks x 1,440 snaps, {time.perf_counter() - t_wall:.1f}s)", flush=True)

        mean_near = {
            k: float(np.mean([c["near"][k] for c in cals]))
            for k in ("K_eq", "c_mean", "beta_eq", "Fp_eq", "g_b", "g_s", "k_s", "m_0", "kappa_eff", "m_K")
        }
        static_val = validate_uclr_weak_static_confirm(lib, mean_near, stage_id=5, n_runs=CONF_STATIC_VAL_RUNS, max_workers=8)
        print(f"G3 weak static MC-vs-U_CLR (8 runs) rel_rms={static_val['exterior_r2_r5_rel_rms']:.4f} ({time.perf_counter() - t_wall:.1f}s)", flush=True)

        det = run_deterministic_controls(lib, mean_near, pairA, pairB, wpos_pair[0], wneg_pair[0])
        print(f"Deterministic controls done ({time.perf_counter() - t_wall:.1f}s)", flush=True)

        checks_payload = {
            "engine_primitives": prim,
            "setup_meta": setup_meta,
            "mean_near_calibration": mean_near,
            "static_calibration_validation": static_val,
            "deterministic_controls": det,
        }
        (out / "checks.json").write_bytes(encode(checks_payload))

        def _run_blk(b: int) -> dict[str, Any]:
            return evaluate_one_block_confirm(
                lib, b, cals[b], clocks, probe_pair, pairA, pairB, wpos_pair[0], wneg_pair[0],
                stage_cal=1, stage_p1=2, stage_p2a=3, stage_p2b=4,
            )

        with ThreadPoolExecutor(max_workers=8) as pool:
            rows = list(pool.map(_run_blk, range(N_BLOCKS)))
        for b, row in enumerate(rows):
            (out / f"block-{b:02d}.json").write_bytes(encode(row))
            print(f"Recorded block-{b:02d} ({time.perf_counter() - t_wall:.1f}s)", flush=True)

    summary = rebuild(out)
    (out / "summary.json").write_bytes(encode(summary))
    clean(HERE, head)
    clean(foundation, PIN)
    (out / "SHA256SUMS").write_text(manifest(out))
    print("CB-005B gates:", summary["gates"], flush=True)
    print("CB-005B verdicts:", summary["verdicts"], flush=True)
    print(f"Total elapsed: {time.perf_counter() - t_wall:.1f}s", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "verify":
        out = Path(sys.argv[2])
        meta = json.loads((out / "lock.json").read_bytes())
        assert meta["pre_run_bundle_sha256"] == bundle() and meta["foundation"] == PIN
        assert meta["c99_sha256"] == C99_SHA256
        assert meta["philox_namespace"] == hex(CONFIRM_PHILOX_NAMESPACE)
        assert manifest(out) == (out / "SHA256SUMS").read_text()
        assert encode(rebuild(out)) == (out / "summary.json").read_bytes()
        print("Verified CB-005B bundle digest, SHA256SUMS, all 16 blocks, 736 unique 0xCB5B keys, 9 gates, 10 Holm tests, and 3 verdicts.")
    else:
        run(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]))
