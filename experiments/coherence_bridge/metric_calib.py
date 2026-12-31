"""CB-006 disjoint per-block 3D XY operating-point, microscopic helicity-modulus,
and 3x3 bond-alignment susceptibility calibration at collapse-free t_near=1.04 / t_far=1.25."""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import ctypes
import math
from typing import Any

import mpmath as mp
import numpy as np

from metric_engine import make_philox_key

L_BOX = 24
N_BLOCKS = 16
T_NEAR = 1.04
T_LO = 1.00
T_HI = 1.08
T_FAR = 1.25

# Disjoint Stage 1 calibration schedule (6 sub-chains x 200 snaps = 1200 snaps/block)
CALIB_NEAR_SUBCHAINS = 6
CALIB_NEAR_THERM = 160
CALIB_NEAR_MEAS = 200
CALIB_NEAR_STRIDE = 4
CALIB_NEAR_OR = 2

CALIB_BRACKET_SUBCHAINS = 2
CALIB_BRACKET_THERM = 160
CALIB_BRACKET_MEAS = 200
CALIB_BRACKET_STRIDE = 4

CALIB_FAR_SUBCHAINS = 2
CALIB_FAR_THERM = 140
CALIB_FAR_MEAS = 160
CALIB_FAR_STRIDE = 4

# Strictly separated Fourier fit band vs held-out validation band in D_lat(q)
FIT_D_MAX = 2.5
VAL_D_MIN = 2.5
VAL_D_MAX = 5.0


def mp_F_and_derivs(K: float) -> tuple[float, float, float, float]:
    """Exact thread-safe 55-digit (R, F, F', F'') at r = 6 where F(K) = K / (3 R_U1(K))."""
    ctx = mp.mp.clone()
    ctx.dps = 55
    x = ctx.mpf(K)
    R = ctx.besseli(1, x) / ctx.besseli(0, x)
    Rp = 1 - R / x - R * R
    Rpp = -Rp / x + R / (x * x) - 2 * R * Rp
    T = x / R
    Tp = (R - x * Rp) / (R * R)
    Tpp = (-x * Rpp * R - 2 * Rp * (R - x * Rp)) / (R ** 3)
    return float(R), float(T / 3), float(Tp / 3), float(Tpp / 3)


def invert_F_eq(c_target: float) -> float:
    """Solve F(K) = K / (3 R_U1(K)) = c_target on K > 0 for c_target > 2/3 to < 1e-14."""
    if c_target <= 2.0 / 3.0 + 1e-14:
        return 0.0
    lo, hi = 1e-8, max(2.0, 3.5 * c_target)
    while mp_F_and_derivs(hi)[1] < c_target:
        hi *= 2.0
    for _ in range(74):
        mid = 0.5 * (lo + hi)
        if mp_F_and_derivs(mid)[1] < c_target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def _fourier_geometry(L: int) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Return (D_lat[L,L,L], w_vec[L,L,L,3], w_norm2[L,L,L], half_phase[L,L,L,3])."""
    q1 = 2.0 * math.pi * np.fft.fftfreq(L)
    qx, qy, qz = np.meshgrid(q1, q1, q1, indexing="ij")
    D_lat = 2.0 * (3.0 - np.cos(qx) - np.cos(qy) - np.cos(qz))
    wx, wy, wz = np.cos(0.5 * qx), np.cos(0.5 * qy), np.cos(0.5 * qz)
    w_vec = np.stack([wx, wy, wz], axis=-1)
    w_norm2 = wx * wx + wy * wy + wz * wz
    half_phase = np.stack([np.exp(-0.5j * qx), np.exp(-0.5j * qy), np.exp(-0.5j * qz)], axis=-1)
    return D_lat, w_vec, w_norm2, half_phase


def _sample_regime_no_snaps(
    lib: ctypes.CDLL,
    L: int,
    t_val: float,
    stage_id: int,
    block_id: int,
    sub_base: int,
    n_sub: int,
    n_therm: int,
    n_meas: int,
    stride: int,
    n_or: int,
) -> dict[str, Any]:
    """Sample uniform 3D XY operating point and directional helicity modulus without snapshot arrays."""
    dp = ctypes.POINTER(ctypes.c_double)
    c_l, cp_l, vs_l = [], [], []
    ups_arr, c_xyz_arr, j2_arr = [], [], []
    for sc in range(n_sub):
        k0, k1 = make_philox_key(stage_id, block_id, sub_id=sub_base + sc)
        cm, cp, vs = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
        ux = (ctypes.c_double * 3)()
        cx = (ctypes.c_double * 3)()
        j2 = (ctypes.c_double * 3)()
        lib.sample_xy_calib_and_helicity(
            L, t_val, n_therm, n_meas, stride, n_or, k0, k1,
            None, ctypes.byref(cm), ctypes.byref(cp), ctypes.byref(vs), ux, cx, j2,
        )
        c_l.append(float(cm.value))
        cp_l.append(float(cp.value))
        vs_l.append(float(vs.value))
        ups_arr.append([float(ux[a]) for a in range(3)])
        c_xyz_arr.append([float(cx[a]) for a in range(3)])
        j2_arr.append([float(j2[a]) for a in range(3)])
    c_m = float(np.mean(c_l))
    cp_m = float(np.mean(cp_l))
    K_eq = invert_F_eq(c_m)
    R_eq, F_eq, Fp_eq, Fpp_eq = mp_F_and_derivs(K_eq)
    beta_eq = t_val / K_eq
    ups_dir = np.mean(np.array(ups_arr, dtype=np.float64), axis=0)
    ups_mean = float(np.mean(ups_dir))
    iso_err = float(np.max(np.abs(ups_dir - ups_mean)) / max(abs(ups_mean), 1e-30))
    return {
        "t": float(t_val),
        "c_mean": c_m,
        "cp_mean": cp_m,
        "var_single": float(np.mean(vs_l)),
        "K_eq": float(K_eq),
        "beta_eq": float(beta_eq),
        "R_eq": float(R_eq),
        "F_eq": float(F_eq),
        "Fp_eq": float(Fp_eq),
        "Fpp_eq": float(Fpp_eq),
        "fixed_point_residual": float(abs(c_m * R_eq - K_eq / 3.0)),
        "drift_gap_q0": float(Fp_eq - beta_eq * cp_m),
        "ups_over_K_xyz": [float(v) for v in ups_dir],
        "ups_over_K_mean": ups_mean,
        "ups_isotropy_rel_err": iso_err,
        "J2_over_Ns_mean": float(np.mean(j2_arr)),
        "subchain_ups_over_K": [float(np.mean(r)) for r in ups_arr],
    }


def calibrate_block_operating_point(
    lib: ctypes.CDLL,
    block_id: int,
    stage_id: int = 1,
    L: int = L_BOX,
    n_sub_near: int = CALIB_NEAR_SUBCHAINS,
    n_meas_near: int = CALIB_NEAR_MEAS,
    n_therm_near: int = CALIB_NEAR_THERM,
    stride_near: int = CALIB_NEAR_STRIDE,
    n_or: int = CALIB_NEAR_OR,
) -> dict[str, Any]:
    """Disjoint per-block calibration of near (t=1.04), helicity brackets (t=1.00, 1.08),
    far (t=1.25), exact 3x3 bond susceptibility U_CLR, and microscopic delta_XY."""
    dp = ctypes.POINTER(ctypes.c_double)
    Ns = L * L * L
    D_lat, w_vec, w_norm2, half_phase = _fourier_geometry(L)

    # 1. Near (t = 1.04) with full 3x3 Fourier covariance + directional helicity modulus
    c_list, cp_list, vs_list = [], [], []
    ups_arr, j2_arr = [], []
    cov_sum = np.zeros((L, L, L, 3, 3), dtype=np.float64)
    total_snaps = 0

    for sc in range(n_sub_near):
        k0, k1 = make_philox_key(stage_id, block_id, sub_id=sc)
        snaps = np.empty((n_meas_near, L, L, L, 3), dtype=np.float64)
        cm, cp, vs = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
        ux = (ctypes.c_double * 3)()
        cx = (ctypes.c_double * 3)()
        j2 = (ctypes.c_double * 3)()
        lib.sample_xy_calib_and_helicity(
            L, T_NEAR, n_therm_near, n_meas_near, stride_near, n_or, k0, k1,
            snaps.ctypes.data_as(dp), ctypes.byref(cm), ctypes.byref(cp), ctypes.byref(vs),
            ux, cx, j2,
        )
        c_list.append(float(cm.value))
        cp_list.append(float(cp.value))
        vs_list.append(float(vs.value))
        ups_arr.append([float(ux[a]) for a in range(3)])
        j2_arr.append([float(j2[a]) for a in range(3)])

        dc = snaps - float(cm.value)
        ft = np.fft.fftn(dc, axes=(1, 2, 3)) * half_phase[None, :, :, :, :]
        cov_sum += np.einsum("mxyza,mxyzb->xyzab", ft, np.conj(ft)).real
        total_snaps += n_meas_near

    c_near = float(np.mean(c_list))
    c_near_se = float(np.std(c_list, ddof=1) / math.sqrt(len(c_list))) if len(c_list) > 1 else 0.0
    cp_near = float(np.mean(cp_list))
    vs_near = float(np.mean(vs_list))
    K_eq_near = invert_F_eq(c_near)
    R_near, F_near, Fp_near, Fpp_near = mp_F_and_derivs(K_eq_near)
    beta_near = T_NEAR / K_eq_near
    drift_gap_near = Fp_near - beta_near * cp_near
    ups_dir_near = np.mean(np.array(ups_arr, dtype=np.float64), axis=0)
    ups_near = float(np.mean(ups_dir_near))
    ups_iso_near = float(np.max(np.abs(ups_dir_near - ups_near)) / max(abs(ups_near), 1e-30))

    # Empirical 3x3 susceptibility and Hessian D_emp(q) = F' I - chi(q)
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
        iso_e, iso_m, ani_e, crs = D_iso_emp[mask], D_iso_mod[mask], D_aniso_emp[mask], cross_norm[mask]
        uniq = np.unique(d_vals)
        sh_ie, sh_im, sh_ae, sh_cr = [], [], [], []
        for u in uniq:
            sel = d_vals == u
            sh_ie.append(float(np.mean(iso_e[sel])))
            sh_im.append(float(np.mean(iso_m[sel])))
            sh_ae.append(float(np.mean(ani_e[sel])))
            sh_cr.append(float(np.mean(crs[sel])))
        ie, im, ae = np.array(sh_ie), np.array(sh_im), np.array(sh_ae)
        return {
            "n_shells": int(len(uniq)),
            "iso_rel_rms": float(np.sqrt(np.mean((im - ie) ** 2)) / max(np.sqrt(np.mean(ie ** 2)), 1e-30)),
            "iso_max_rel": float(np.max(np.abs(im - ie) / np.maximum(np.abs(ie), 1e-30))),
            "aniso_rel_rms": float(np.sqrt(np.mean((D_aniso_mod - ae) ** 2)) / max(np.sqrt(np.mean(ae ** 2)), 1e-30)),
            "mean_cross_residual": float(np.mean(sh_cr)),
        }

    fit_stats = _band_shell_errors(fit_mask)
    val_stats = _band_shell_errors(val_mask)

    # 2. Helicity bracketing points t_lo = 1.00 (sub_base=40) and t_hi = 1.08 (sub_base=60)
    lo_d = _sample_regime_no_snaps(
        lib, L, T_LO, stage_id, block_id, 40,
        CALIB_BRACKET_SUBCHAINS, CALIB_BRACKET_THERM, CALIB_BRACKET_MEAS, CALIB_BRACKET_STRIDE, n_or,
    )
    hi_d = _sample_regime_no_snaps(
        lib, L, T_HI, stage_id, block_id, 60,
        CALIB_BRACKET_SUBCHAINS, CALIB_BRACKET_THERM, CALIB_BRACKET_MEAS, CALIB_BRACKET_STRIDE, n_or,
    )
    # Exact fixed-beta microscopic logarithmic secant delta_XY^(beta) = d ln(Ups/K) / d ln(t)
    # (since t = beta * K, holding beta = beta_near fixed gives d ln K |_beta == d ln t identically!)
    # plus equilibrium-path secant delta_XY^(eq) = d ln(Ups/K) / d ln K_eq as diagnostic.
    d_ln_ups = math.log(hi_d["ups_over_K_mean"]) - math.log(lo_d["ups_over_K_mean"])
    delta_xy_fixed_beta = float(d_ln_ups / math.log(T_HI / T_LO))
    delta_xy_eq_path = float(d_ln_ups / (math.log(hi_d["K_eq"]) - math.log(lo_d["K_eq"])))

    # 3. Far operating point t_far = 1.25 (sub_base=100)
    far_d = _sample_regime_no_snaps(
        lib, L, T_FAR, stage_id, block_id, 100,
        CALIB_FAR_SUBCHAINS, CALIB_FAR_THERM, CALIB_FAR_MEAS, CALIB_FAR_STRIDE, n_or,
    )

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
            "ups_over_K_xyz": [float(v) for v in ups_dir_near],
            "ups_over_K_mean": ups_near,
            "ups_isotropy_rel_err": ups_iso_near,
            "J2_over_Ns_mean": float(np.mean(j2_arr)),
            "subchain_ups_over_K": [float(np.mean(r)) for r in ups_arr],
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
        },
        "helicity_lo": lo_d,
        "helicity_hi": hi_d,
        "delta_XY_fixed_beta": delta_xy_fixed_beta,
        "delta_XY_eq_path": delta_xy_eq_path,
        "far": far_d,
    }


def solve_uclr_static_response(
    g_static: np.ndarray,
    Fp_eq: float,
    g_b: float,
    g_s: float,
    k_s: float,
) -> np.ndarray:
    """Exact 3x3 Fourier linear-response solution dK = -D_model(q)^{-1} g_static(q) on periodic L^3."""
    L = g_static.shape[0]
    D_lat, w_vec, w_norm2, half_phase = _fourier_geometry(L)
    gt = np.fft.fftn(g_static, axes=(0, 1, 2)) * half_phase
    a_aniso = Fp_eq - g_b
    beta_q = -g_s + k_s * D_lat
    lam_w = w_norm2 / 3.0
    denom = a_aniso + beta_q * lam_w
    w_dot_g = np.einsum("xyza,xyza->xyz", w_vec, gt)
    coeff = (beta_q / (3.0 * a_aniso * denom)) * w_dot_g
    dkt = -(gt / a_aniso - coeff[:, :, :, None] * w_vec)
    return np.fft.ifftn(dkt * np.conj(half_phase), axes=(0, 1, 2)).real


def make_star_mask(L: int = L_BOX, amp: float = 0.001) -> np.ndarray:
    """6-bond origin star source mask on periodic L^3."""
    mask = np.zeros((L, L, L, 3), dtype=np.float64)
    mask[0, 0, 0, 0] = amp
    mask[L - 1, 0, 0, 0] = amp
    mask[0, 0, 0, 1] = amp
    mask[0, L - 1, 0, 1] = amp
    mask[0, 0, 0, 2] = amp
    mask[0, 0, L - 1, 2] = amp
    return np.ascontiguousarray(mask.reshape(-1), dtype=np.float64)


def extract_shell_profile(dK_L: np.ndarray, max_shell: int = 8) -> dict[str, float]:
    """Mean normalized bond depression by integer midpoint shell radius."""
    L = dK_L.shape[0]
    buckets: dict[int, list[float]] = {s: [] for s in range(0, max_shell + 1)}
    for x in range(L):
        rx = x if x <= L // 2 else x - L
        for y in range(L):
            ry = y if y <= L // 2 else y - L
            for z in range(L):
                rz = z if z <= L // 2 else z - L
                for a, (mx, my, mz) in ((0, (rx + 0.5, ry, rz)), (1, (rx, ry + 0.5, rz)), (2, (rx, ry, rz + 0.5))):
                    r = math.sqrt(mx * mx + my * my + mz * mz)
                    sh = 0 if r < 0.75 else int(round(r))
                    if sh in buckets:
                        buckets[sh].append(float(dK_L[x, y, z, a]))
    out = {"core": float(np.mean(buckets[0]))}
    for s in range(1, max_shell + 1):
        if buckets[s]:
            out[f"shell_{s}"] = float(np.mean(buckets[s]))
    return out


def validate_uclr_weak_static_source(
    lib: ctypes.CDLL,
    calibs: list[dict[str, Any]],
    stage_id: int = 6,
    h_star: float = 0.00060,
    n_runs: int = 8,
    max_workers: int = 8,
) -> dict[str, Any]:
    """Cross-check calibrated U_CLR linear static response against live 3D XY + CLR
    across n_runs independent collapse-free realizations at t_near = 1.04."""
    L = L_BOX
    Nb = 3 * L * L * L
    dp = ctypes.POINTER(ctypes.c_double)
    K_eq = float(np.mean([c["near"]["K_eq"] for c in calibs]))
    c_inf = float(np.mean([c["near"]["c_mean"] for c in calibs]))
    beta_eq = T_NEAR / K_eq
    Fp_eq = float(np.mean([c["near"]["Fp_eq"] for c in calibs]))
    g_b = float(np.mean([c["near"]["g_b"] for c in calibs]))
    g_s = float(np.mean([c["near"]["g_s"] for c in calibs]))
    k_s = float(np.mean([c["near"]["k_s"] for c in calibs]))

    src = make_star_mask(L, h_star)
    g_static = src.reshape(L, L, L, 3)
    dK_pred = solve_uclr_static_response(g_static, Fp_eq, g_b, g_s, k_s)
    sh_pred = extract_shell_profile(-dK_pred / K_eq, max_shell=4)

    def _one(rid: int) -> tuple[np.ndarray, float]:
        k0, k1 = make_philox_key(stage_id, rid, sub_id=200)
        Km = np.zeros(Nb, dtype=np.float64)
        Ke = np.zeros(Nb, dtype=np.float64)
        Kl = np.zeros(Nb, dtype=np.float64)
        Kf = np.zeros(Nb, dtype=np.float64)
        mk_all, mk_tail, ms = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
        ts = np.zeros(180, dtype=np.float64)
        lib.run_living_3d_sim(
            L, beta_eq, K_eq, c_inf, src.ctypes.data_as(dp),
            120, 360, 180, 6, 2, 2.0, k0, k1,
            Km.ctypes.data_as(dp), Ke.ctypes.data_as(dp), Kl.ctypes.data_as(dp),
            Kf.ctypes.data_as(dp), ctypes.byref(mk_all), ctypes.byref(mk_tail), ctypes.byref(ms), ts.ctypes.data_as(dp),
        )
        return Km.reshape(L, L, L, 3), float(mk_all.value)

    with ThreadPoolExecutor(max_workers=min(max_workers, n_runs)) as pool:
        res = list(pool.map(_one, range(n_runs)))
    K_live_mean = np.mean([r[0] for r in res], axis=0)
    min_Ks = [r[1] for r in res]
    sh_live = extract_shell_profile((K_eq - K_live_mean) / K_eq, max_shell=4)

    core_err = abs(sh_pred["core"] - sh_live["core"]) / max(abs(sh_live["core"]), 1e-30)
    sh1_err = abs(sh_pred["shell_1"] - sh_live["shell_1"]) / max(abs(sh_live["shell_1"]), 1e-30)
    sh2_err = abs(sh_pred["shell_2"] - sh_live["shell_2"]) / max(abs(sh_live["shell_2"]), 1e-30)
    return {
        "n_runs": int(n_runs),
        "h_star": float(h_star),
        "K_eq_mean": K_eq,
        "min_K_per_run": min_Ks,
        "min_K_overall": float(min(min_Ks)),
        "any_collapse_lt_1p25": bool(min(min_Ks) < 1.25),
        "shells_pred": sh_pred,
        "shells_live": sh_live,
        "core_rel_err": float(core_err),
        "shell_1_rel_err": float(sh1_err),
        "shell_2_rel_err": float(sh2_err),
    }


def calibrate_all_blocks(
    lib: ctypes.CDLL,
    block_ids: list[int],
    stage_id: int = 1,
    max_workers: int = 8,
) -> list[dict[str, Any]]:
    """Run disjoint per-block calibrations across block_ids in parallel."""
    with ThreadPoolExecutor(max_workers=min(max_workers, len(block_ids))) as pool:
        return list(pool.map(lambda b: calibrate_block_operating_point(lib, b, stage_id=stage_id), block_ids))
