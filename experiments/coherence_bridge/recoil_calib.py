"""CB-005 disjoint per-block 3D XY operating-point & 3x3 bond-alignment susceptibility calibration."""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import ctypes
import math
from typing import Any

import mpmath as mp
import numpy as np

from recoil_engine import make_philox_key

L_BOX = 24
N_BLOCKS = 16
T_NEAR = 0.96
T_FAR = 1.20

# Disjoint Stage 1 calibration schedule (4 independent sub-chains per block for near)
CALIB_NEAR_SUBCHAINS = 4
CALIB_NEAR_THERM = 220
CALIB_NEAR_MEAS = 80
CALIB_NEAR_STRIDE = 6
CALIB_NEAR_OR = 2

CALIB_FAR_SUBCHAINS = 2
CALIB_FAR_THERM = 180
CALIB_FAR_MEAS = 60
CALIB_FAR_STRIDE = 5
CALIB_FAR_OR = 2

# Strictly separated Fourier fit band vs held-out validation band (in D_lat(q) = 2*(3 - sum cos q_a))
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
    wx = np.cos(0.5 * qx)
    wy = np.cos(0.5 * qy)
    wz = np.cos(0.5 * qz)
    w_vec = np.stack([wx, wy, wz], axis=-1)
    w_norm2 = wx * wx + wy * wy + wz * wz
    half_phase = np.stack([np.exp(-0.5j * qx), np.exp(-0.5j * qy), np.exp(-0.5j * qz)], axis=-1)
    return D_lat, w_vec, w_norm2, half_phase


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
    """Disjoint per-block calibration of near (t=0.96) + far (t=1.20) operating points
    and 3x3 half-bond-shifted 3D XY bond-alignment susceptibility U_CLR parameters (g_b, g_s, k_s).
    Each block uses strictly disjoint Philox keys (stage_id, block_id, sub_id)."""
    dp = ctypes.POINTER(ctypes.c_double)
    Ns = L * L * L
    D_lat, w_vec, w_norm2, half_phase = _fourier_geometry(L)

    # 1. Near (t = 0.96): accumulate exact 3x3 Fourier covariance across independent sub-chains
    c_list, cp_list, vs_list = [], [], []
    cov_sum = np.zeros((L, L, L, 3, 3), dtype=np.float64)
    total_snaps = 0

    for sc in range(n_sub_near):
        k0, k1 = make_philox_key(stage_id, block_id, sub_id=sc)
        snaps = np.empty((n_meas_near, L, L, L, 3), dtype=np.float64)
        cm, cp, vs = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
        lib.sample_xy_bond_snapshots(
            L, T_NEAR, n_therm_near, n_meas_near, stride_near, n_or, k0, k1,
            snaps.ctypes.data_as(dp), ctypes.byref(cm), ctypes.byref(cp), ctypes.byref(vs),
        )
        c_list.append(float(cm.value))
        cp_list.append(float(cp.value))
        vs_list.append(float(vs.value))

        # Exact half-bond-shifted 3D FFT of bond alignments (mean-subtracted per sub-chain)
        dc = snaps - float(cm.value)
        ft = np.fft.fftn(dc, axes=(1, 2, 3)) * half_phase[None, :, :, :, :]
        # Accumulate Re(ft_a * conj(ft_b)) over all snapshots in this sub-chain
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

    # Empirical 3x3 susceptibility chi(q) = beta_eq * <c~(q) c~*(q)> / Ns, and Hessian D_emp(q) = F' I - chi(q)
    chi_q = (beta_near / (float(total_snaps) * float(Ns))) * cov_sum
    eye3 = np.eye(3, dtype=np.float64)[None, None, None, :, :]
    D_emp = Fp_near * eye3 - chi_q

    # Project onto exact w(q) isotropic direction and 2D orthogonal shear subspace
    valid_w = (D_lat > 1e-12) & (w_norm2 > 1e-12)
    w_hat = np.zeros_like(w_vec)
    w_hat[valid_w] = w_vec[valid_w] / np.sqrt(w_norm2[valid_w])[:, None]

    # D_iso_emp(q) = w_hat^T D_emp w_hat; D_aniso_emp(q) = 0.5 * (Tr(D_emp) - D_iso_emp)
    Dw = np.einsum("xyzab,xyzb->xyza", D_emp, w_hat)
    D_iso_emp = np.einsum("xyza,xyza->xyz", w_hat, Dw)
    tr_D = D_emp[:, :, :, 0, 0] + D_emp[:, :, :, 1, 1] + D_emp[:, :, :, 2, 2]
    D_aniso_emp = 0.5 * (tr_D - D_iso_emp)
    # Off-diagonal mixing residual ||(I - w_hat w_hat^T) D_emp w_hat||
    Dw_perp = Dw - D_iso_emp[:, :, :, None] * w_hat
    cross_norm = np.sqrt(np.sum(Dw_perp * Dw_perp, axis=-1))

    # Group by unique D_lat shells (exact O_h degeneracy shells, rounded to 1e-9)
    fit_mask = valid_w & (D_lat <= FIT_D_MAX + 1e-12)
    val_mask = valid_w & (D_lat > VAL_D_MIN + 1e-12) & (D_lat <= VAL_D_MAX + 1e-12)

    # Fit g_b strictly on fit_mask (D_aniso_model = F' - g_b = const)
    D_aniso_fit = float(np.mean(D_aniso_emp[fit_mask]))
    g_b = float(Fp_near - D_aniso_fit)

    # Fit (g_s, k_s) via exact linear least squares on fit_mask:
    #   D_iso_model(q) - D_aniso_fit = (-g_s + k_s * D_lat) * (1 - D_lat / 12)
    # Weight each unique shell equally OR by shell multiplicity (using mode-level LS weights naturally by variance!)
    # Wait: small-q shells have fewer modes (multiplicity 6, 12, 8) while large-q shells have 48+.
    # Weight by 1 / (D_lat + 0.25) so low-q long-range physics (m_0 & kappa_eff) is resolved cleanly!
    d_fit = D_lat[fit_mask]
    y_fit = D_iso_emp[fit_mask] - D_aniso_fit
    lam_w_fit = 1.0 - d_fit / 12.0  # equals w_norm2 / 3 identically
    w_ls = 1.0 / (d_fit + 0.25)
    X_fit = np.column_stack([-lam_w_fit, d_fit * lam_w_fit])
    Xw = X_fit * w_ls[:, None]
    theta, *_ = np.linalg.lstsq(Xw, y_fit * w_ls, rcond=None)
    g_s = float(max(theta[0], 0.0))
    k_s = float(max(theta[1], 0.0))
    # Enforce strict positive-definiteness margin m_0 = F' - g_b - g_s >= 0.005
    max_gs = Fp_near - g_b - 0.005
    if g_s > max_gs:
        g_s = float(max(max_gs, 0.0))
    m_0 = float(Fp_near - g_b - g_s)
    kappa_eff = float(g_s / 12.0 + k_s)
    # Assumed inertial completion: unit-wave-speed matched m_K = kappa_eff (v_K = 1.0)
    m_K = float(kappa_eff)

    # Evaluate model predictions on fit band AND strictly held-out validation band (2.5 < D_lat <= 5.0)
    lam_w_all = 1.0 - D_lat / 12.0
    D_iso_mod = (Fp_near - g_b) + (-g_s + k_s * D_lat) * lam_w_all
    D_aniso_mod = Fp_near - g_b

    def _band_shell_errors(mask: np.ndarray) -> dict[str, float]:
        """Compute shell-averaged relative RMS errors on unique D_lat shells inside mask."""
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
        iso_rel_rms = float(np.sqrt(np.mean((im - ie) ** 2)) / max(np.sqrt(np.mean(ie ** 2)), 1e-30))
        ani_rel_rms = float(np.sqrt(np.mean((D_aniso_mod - ae) ** 2)) / max(np.sqrt(np.mean(ae ** 2)), 1e-30))
        iso_max_rel = float(np.max(np.abs(im - ie) / np.maximum(np.abs(ie), 1e-30)))
        return {
            "n_shells": int(len(uniq)),
            "iso_rel_rms": iso_rel_rms,
            "iso_max_rel": iso_max_rel,
            "aniso_rel_rms": ani_rel_rms,
            "mean_cross_residual": float(np.mean(sh_crs)),
        }

    fit_stats = _band_shell_errors(fit_mask)
    val_stats = _band_shell_errors(val_mask)

    # Also record a compact 8-bin radial spectral profile for diagnostics & plots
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

    # 2. Far (t = 1.20) operating point (sub_id = 100 + sc, strictly disjoint from near sub_ids!)
    cf_list, cpf_list = [], []
    for sc in range(CALIB_FAR_SUBCHAINS):
        k0, k1 = make_philox_key(stage_id, block_id, sub_id=100 + sc)
        cm, cp, vs = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
        lib.sample_xy_bond_snapshots(
            L, T_FAR, CALIB_FAR_THERM, CALIB_FAR_MEAS, CALIB_FAR_STRIDE, n_or, k0, k1,
            None, ctypes.byref(cm), ctypes.byref(cp), ctypes.byref(vs),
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


def solve_uclr_static_response(
    g_static: np.ndarray,
    K_eq: float,
    Fp_eq: float,
    g_b: float,
    g_s: float,
    k_s: float,
) -> np.ndarray:
    """Exact 3x3 Fourier linear-response solution dK = -D_model(q)^{-1} g_static(q) on periodic L^3."""
    L = g_static.shape[0]
    D_lat, w_vec, w_norm2, half_phase = _fourier_geometry(L)
    # Half-bond-shifted FFT of g_static
    gt = np.fft.fftn(g_static, axes=(0, 1, 2)) * half_phase
    a_aniso = Fp_eq - g_b
    # D_model(q) = a_aniso * I_3 + beta_q * (w w^T / 3)
    # Sherman-Morrison exact inverse on each mode q:
    #   D^{-1} = (1/a) I - (beta_q / (3 a (a + beta_q * w_norm2 / 3))) * w w^T
    beta_q = -g_s + k_s * D_lat
    lam_w = w_norm2 / 3.0
    denom = a_aniso + beta_q * lam_w
    w_dot_g = np.einsum("xyza,xyza->xyz", w_vec, gt)
    coeff = (beta_q / (3.0 * a_aniso * denom)) * w_dot_g
    dkt = -(gt / a_aniso - coeff[:, :, :, None] * w_vec)
    dK = np.fft.ifftn(dkt * np.conj(half_phase), axes=(0, 1, 2)).real
    return dK


def radial_shell_profile(dK: np.ndarray, shells: tuple[int, ...] = (1, 2, 3, 4, 5, 6)) -> dict[str, float]:
    """Compute exact site-averaged exterior bowl depth (-mean(A dK)) at integer distance shells r."""
    L = dK.shape[0]
    # Site mean of -dK (positive depth for stiffness bowl K < K_eq)
    s = -(
        dK[:, :, :, 0] + np.roll(dK[:, :, :, 0], 1, axis=0)
        + dK[:, :, :, 1] + np.roll(dK[:, :, :, 1], 1, axis=1)
        + dK[:, :, :, 2] + np.roll(dK[:, :, :, 2], 1, axis=2)
    ) / 6.0
    idx = np.arange(L)
    dc = np.minimum(idx, L - idx)
    r2 = dc[:, None, None] ** 2 + dc[None, :, None] ** 2 + dc[None, None, :] ** 2
    out: dict[str, float] = {"center": float(s[0, 0, 0])}
    for r in shells:
        mask = (r2 >= (r - 0.5) ** 2) & (r2 < (r + 0.5) ** 2)
        out[f"r{r}"] = float(np.mean(s[mask]))
    return out


def validate_uclr_weak_static_source(
    lib: ctypes.CDLL,
    mean_cal: dict[str, Any],
    stage_id: int = 5,
    n_runs: int = 4,
    L: int = L_BOX,
    max_workers: int = 4,
) -> dict[str, Any]:
    """Direct G3 validation: place a weak static Gaussian bond source g_static on periodic L^3,
    run real 3D XY MC + Bessel CLR to static equilibrium, and compare exterior radial bowl
    against exact linear response of the calibrated 3x3 U_CLR(K) (zero reuse of CB-004!)."""
    dp = ctypes.POINTER(ctypes.c_double)
    idx = np.arange(L)
    dc = np.minimum(idx, L - idx).astype(np.float64)
    r2 = dc[:, None, None] ** 2 + dc[None, :, None] ** 2 + dc[None, None, :] ** 2
    # Smooth O_h-symmetric weak static bond source (peak 0.0006 -> pure linear-response regime)
    g_site = 0.0006 * np.exp(-0.5 * r2 / (1.8 ** 2))
    g_static = np.empty((L, L, L, 3), dtype=np.float64)
    for a in range(3):
        g_static[:, :, :, a] = 0.5 * (g_site + np.roll(g_site, -1, axis=a))
    g_static = np.ascontiguousarray(g_static, dtype=np.float64)

    K_eq = mean_cal["K_eq"]
    c_inf = mean_cal["c_mean"]
    beta_eq = mean_cal["beta_eq"]

    def _one(rid: int) -> np.ndarray:
        k0, k1 = make_philox_key(stage_id, rid, sub_id=0)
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


def calibrate_all_blocks(
    lib: ctypes.CDLL,
    n_blocks: int = N_BLOCKS,
    stage_id: int = 1,
    max_workers: int = 8,
) -> list[dict[str, Any]]:
    """Run disjoint Stage 1 calibration independently for all n_blocks blocks in parallel."""
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        return list(pool.map(lambda b: calibrate_block_operating_point(lib, b, stage_id=stage_id), range(n_blocks)))


if __name__ == "__main__":
    from tempfile import TemporaryDirectory
    import time
    from recoil_engine import compile_engine

    t0 = time.time()
    with TemporaryDirectory() as tmp:
        lib = compile_engine(tmp)
        cals = calibrate_all_blocks(lib, n_blocks=4, stage_id=9, max_workers=4)
        t1 = time.time()
        for c in cals:
            n = c["near"]
            print(
                f"blk {c['block_id']}: K_eq={n['K_eq']:.4f} F'={n['Fp_eq']:.4f} "
                f"g_b={n['g_b']:.4f} g_s={n['g_s']:.4f} k_s={n['k_s']:.5f} m0={n['m_0']:.5f} "
                f"(q0={n['drift_gap_q0']:.5f}) "
                f"fit_iso={n['fit_band_stats']['iso_rel_rms']:.4f} "
                f"val_iso={n['heldout_band_stats']['iso_rel_rms']:.4f} "
                f"val_ani={n['heldout_band_stats']['aniso_rel_rms']:.4f}"
            )
        mean_near = {
            k: float(np.mean([c["near"][k] for c in cals]))
            for k in ("K_eq", "c_mean", "beta_eq", "Fp_eq", "g_b", "g_s", "k_s", "m_0", "kappa_eff", "m_K")
        }
        st_chk = validate_uclr_weak_static_source(lib, mean_near, stage_id=9, n_runs=4)
        print(f"Elapsed calib(4 blks): {t1-t0:.2f}s | Weak static MC vs U_CLR:", st_chk)
