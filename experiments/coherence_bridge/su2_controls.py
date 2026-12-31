"""CB-008 physical controls:
  - Pillar I (`V1_su2_substrate`): 3D SU(2) ≅ S³ operating-point, 3x3-generator helicity
    modulus, delta_SU2, 3x3 bond-alignment susceptibility U_CLR^{SU(2)}, and near/far bowls.
  - Pillar II (`V2_su2_coadjoint_gravity`): Nodal finite-width (b = 3.4) Bilayer & Cubic AFM
    light/massive bending + matched strict 6-source-bond-excluded vacuum-exterior control +
    staggered Yukawa ruler & rest clock on SU(2) point-star bowls, plus matched 8-seed 3-arm
    (+ probe-feedback-on twin) live continuing-CLR SU(2) passage (G5).
  - Pillar III (`V3_gravitating_skyrmion`): Unpinned 4-way active Tolman split on live SU(2)
    thermal lattice (live Spin(3) radiation, live Spin(3) clock, self-bound 3D S³ Skyrmion H_0,
    equal-energy H_K4 control), exterior-impact (b = 7.0) extended-source bending around the
    Skyrmion's own self-carved SU(2) bowl, 4-way source decomposition, 4-arm conformal
    diagnostic, two-way alternating mutual co-relaxation, and fixed-volume continuum refinement.
  - Pillar IV (`V4_su2_closed_recoil`): Closed translation-equivariant Rodrigues-Yoshida-4
    2:1 circular-centroid recoil (H7) & coherent bath wake-momentum transfer (H8) coupled
    exclusively to CB-008's calibrated SU(2) nonlinear Bessel U_CLR^{SU(2)}(K) potential.

Disjoint Philox-4x32-10 namespace: `0xCB08`.
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import ctypes
import math
from typing import Any

import mpmath as mp
import numpy as np

from metric_calib import (
    FIT_D_MAX,
    VAL_D_MAX,
    VAL_D_MIN,
    _fourier_geometry,
    extract_shell_profile,
    make_star_mask,
    solve_uclr_static_response,
)
from metric_engine import embed_bowl, project_scalar_canonical, site_mean_3d
from spin_controls import (
    BATH_COH_E,
    BATH_DT,
    BATH_PULSE_AMP,
    BATH_STEPS,
    D_CLK,
    D_MASS_BI,
    D_MASS_CUBIC,
    D_RULER,
    DT_BI,
    DT_CUB,
    IMPACT_B,
    J_CUBIC,
    J_PAR,
    J_PERP,
    KX_BI_MASS,
    KX_BI_NULL,
    KX_CUB_MASS,
    KX_CUB_NULL,
    NX_FLY,
    NY_FLY,
    NZ_FLY,
    R_CUT,
    TB_DT,
    TB_STEPS,
    TB_Y_A,
    TB_Y_B,
    TWIN_BI_MASS,
    TWIN_BI_NULL,
    TWIN_CUB_MASS,
    TWIN_CUB_NULL,
    _run_bilayer_one,
    _run_cubic_one,
    build_active_spin_sources,
    build_bilayer_flying_packet,
    build_closed_spin_twobody_pairs,
    build_cubic_afm_flying_packet,
    build_scalar_4arm_packet,
    build_scalar_cubic_matched_packet,
    run_g3_uniform_dispersion_suite,
    run_ruler_and_clock_block,
)
from spin_engine import uv_to_bilayer_spins
from su2_engine import make_cb08_philox_key

# ---------------------------------------------------------------------------
# Locked CB-008 physical & numerical constants
# ---------------------------------------------------------------------------
L_BOX = 24
N_BLOCKS = 16

T_NEAR = 2.90
T_LO = 2.75
T_HI = 3.10
T_FAR = 5.00

H_BOWL = 0.001
# Equilibration: tau_lin ~ 17.6 epochs at eta_dt=1.8 => 180 discard epochs ~ 10.2 tau_lin (< 4e-5 transient)
BOWL_SCHED = dict(n_therm0=60, n_epochs=360, n_discard=180, sweeps_per_ep=4, n_or=2, eta_dt=1.8)

CALIB_NEAR_SUBCHAINS = 4
CALIB_NEAR_THERM = 100
CALIB_NEAR_MEAS = 150
CALIB_NEAR_STRIDE = 3
CALIB_NEAR_OR = 2

CALIB_BRACKET_SUBCHAINS = 2
CALIB_BRACKET_THERM = 100
CALIB_BRACKET_MEAS = 120
CALIB_BRACKET_STRIDE = 3

CALIB_FAR_SUBCHAINS = 2
CALIB_FAR_THERM = 80
CALIB_FAR_MEAS = 100
CALIB_FAR_STRIDE = 3

# Compact massive 3D S³ topological Skyrmion & unpinned active Tolman source parameters
SKY_E4 = 24.0
SKY_M2 = 0.14
SKY_R0 = 3.8
SKY_RELAX_STEPS = 2400
SKY_RELAX_DT = 0.0035
ACT_E0 = 0.05
ACT_DT_SPIN = 0.04
ACT_SPIN_SUB = 4
SKY_IMPACT_B = 7.0
SKY_CORE_RCUT = 5.0


# ---------------------------------------------------------------------------
# 1. Exact 55-digit SU(2) Bessel Reference & Inversion
# ---------------------------------------------------------------------------

def mp_F_su2_and_derivs(K: float) -> tuple[float, float, float, float]:
    """Exact thread-safe 55-digit (R_SU2, F_SU2, F'_SU2, F''_SU2) at r = 6 where
    R_SU2(K) = I_2(2K)/I_1(2K) and F_SU2(K) = K / (3 R_SU2(K))."""
    ctx = mp.mp.clone()
    ctx.dps = 55
    k = ctx.mpf(K)
    x = 2 * k
    I1 = ctx.besseli(1, x)
    I2 = ctx.besseli(2, x)
    R = I2 / I1
    # dR/dx = 1 - 3*R/x - R^2 => dR/dk = 2*(1 - R^2) - 3*R/k
    Rp = 2 * (1 - R * R) - 3 * R / k
    Rpp = -4 * R * Rp - 3 * (Rp * k - R) / (k * k)
    T = k / R
    Tp = (R - k * Rp) / (R * R)
    Tpp = (-k * Rpp * R - 2 * Rp * (R - k * Rp)) / (R ** 3)
    return float(R), float(T / 3), float(Tp / 3), float(Tpp / 3)


def invert_F_su2_eq(c_target: float) -> float:
    """Solve F_SU2(K) = K / (3 R_SU2(K)) = c_target on K > 0 for c_target > 2/3 to < 1e-14."""
    if c_target <= 2.0 / 3.0 + 1e-14:
        return 0.0
    lo, hi = 1e-7, max(2.0, 3.5 * c_target)
    while mp_F_su2_and_derivs(hi)[1] < c_target:
        hi *= 2.0
    for _ in range(74):
        mid = 0.5 * (lo + hi)
        if mp_F_su2_and_derivs(mid)[1] < c_target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


# ---------------------------------------------------------------------------
# 2. Pillar I: Disjoint Per-Block 3D SU(2) Calibration & Susceptibility U_CLR^{SU(2)}
# ---------------------------------------------------------------------------

def _sample_su2_regime_no_snaps(
    ulib: ctypes.CDLL,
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
    dp = ctypes.POINTER(ctypes.c_double)
    c_l, cp_l, vs_l = [], [], []
    ups_arr, j2_arr = [], []
    sd_calls, sd_bad, sd_cap, sd_err = 0, 0, 0, 0.0
    for sc in range(n_sub):
        k0, k1 = make_cb08_philox_key(stage_id, block_id, sub_id=sub_base + sc)
        cm, cp, vs = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
        ux = (ctypes.c_double * 3)()
        cx = (ctypes.c_double * 3)()
        j2 = (ctypes.c_double * 3)()
        sd = (ctypes.c_double * 4)()
        ulib.sample_su2_calib_and_helicity(
            L, t_val, n_therm, n_meas, stride, n_or, k0, k1,
            None, ctypes.byref(cm), ctypes.byref(cp), ctypes.byref(vs), ux, cx, j2, sd,
        )
        c_l.append(float(cm.value))
        cp_l.append(float(cp.value))
        vs_l.append(float(vs.value))
        ups_arr.append([float(ux[a]) for a in range(3)])
        j2_arr.append([float(j2[a]) for a in range(3)])
        sd_calls += int(sd[0]); sd_bad += int(sd[1]); sd_cap += int(sd[2])
        sd_err = max(sd_err, float(sd[3]))

    c_m = float(np.mean(c_l))
    cp_m = float(np.mean(cp_l))
    K_eq = invert_F_su2_eq(c_m)
    R_eq, F_eq, Fp_eq, Fpp_eq = mp_F_su2_and_derivs(K_eq)
    beta_eq = t_val / (2.0 * K_eq)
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
        "drift_gap_q0": float(Fp_eq - 2.0 * beta_eq * cp_m),
        "ups_over_2K_xyz": [float(v) for v in ups_dir],
        "ups_over_2K_mean": ups_mean,
        "ups_isotropy_rel_err": iso_err,
        "J2_over_Ns_mean": float(np.mean(j2_arr)),
        "slice_diag": {
            "n_calls": sd_calls,
            "n_bad_bracket": sd_bad,
            "n_iter_cap": sd_cap,
            "max_root_err": sd_err,
        },
    }


def calibrate_su2_block_operating_point(
    ulib: ctypes.CDLL,
    block_id: int,
    stage_id: int = 1,
    L: int = L_BOX,
) -> dict[str, Any]:
    """Disjoint per-block 3D SU(2) calibration: t_near=2.90 + 3x3 susceptibility U_CLR^{SU(2)},
    helicity brackets t_lo=2.75 / t_hi=3.10 -> delta_SU2, and t_far=5.00."""
    dp = ctypes.POINTER(ctypes.c_double)
    Ns = L * L * L
    D_lat, w_vec, w_norm2, half_phase = _fourier_geometry(L)

    c_l, cp_l, vs_l, ups_arr, j2_arr = [], [], [], [], []
    cov_sum = np.zeros((L, L, L, 3, 3), dtype=np.float64)
    total_snaps = 0
    sd_calls, sd_bad, sd_cap, sd_err = 0, 0, 0, 0.0

    for sc in range(CALIB_NEAR_SUBCHAINS):
        k0, k1 = make_cb08_philox_key(stage_id, block_id, sub_id=sc)
        snaps = np.empty((CALIB_NEAR_MEAS, L, L, L, 3), dtype=np.float64)
        cm, cp, vs = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
        ux = (ctypes.c_double * 3)()
        cx = (ctypes.c_double * 3)()
        j2 = (ctypes.c_double * 3)()
        sd = (ctypes.c_double * 4)()
        ulib.sample_su2_calib_and_helicity(
            L, T_NEAR, CALIB_NEAR_THERM, CALIB_NEAR_MEAS, CALIB_NEAR_STRIDE, CALIB_NEAR_OR,
            k0, k1, snaps.ctypes.data_as(dp), ctypes.byref(cm), ctypes.byref(cp), ctypes.byref(vs),
            ux, cx, j2, sd,
        )
        c_l.append(float(cm.value))
        cp_l.append(float(cp.value))
        vs_l.append(float(vs.value))
        ups_arr.append([float(ux[a]) for a in range(3)])
        j2_arr.append([float(j2[a]) for a in range(3)])
        sd_calls += int(sd[0]); sd_bad += int(sd[1]); sd_cap += int(sd[2])
        sd_err = max(sd_err, float(sd[3]))

        dc = snaps - float(cm.value)
        ft = np.fft.fftn(dc, axes=(1, 2, 3)) * half_phase[None, :, :, :, :]
        cov_sum += np.einsum("mxyza,mxyzb->xyzab", ft, np.conj(ft)).real
        total_snaps += CALIB_NEAR_MEAS

    c_near = float(np.mean(c_l))
    c_near_se = float(np.std(c_l, ddof=1) / math.sqrt(len(c_l))) if len(c_l) > 1 else 0.0
    cp_near = float(np.mean(cp_l))
    vs_near = float(np.mean(vs_l))
    K_eq_near = invert_F_su2_eq(c_near)
    R_near, F_near, Fp_near, Fpp_near = mp_F_su2_and_derivs(K_eq_near)
    beta_near = T_NEAR / (2.0 * K_eq_near)
    drift_gap_near = Fp_near - 2.0 * beta_near * cp_near
    ups_dir_near = np.mean(np.array(ups_arr, dtype=np.float64), axis=0)
    ups_near = float(np.mean(ups_dir_near))
    ups_iso_near = float(np.max(np.abs(ups_dir_near - ups_near)) / max(abs(ups_near), 1e-30))

    # Exact SU(2) 3x3 susceptibility chi(q) = (2 * beta_near / (M * N)) * cov_sum
    chi_q = (2.0 * beta_near / (float(total_snaps) * float(Ns))) * cov_sum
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
    xi_su2 = float(math.sqrt(kappa_eff / max(m_0, 1e-12)))

    lam_w_all = 1.0 - D_lat / 12.0
    D_iso_mod = (Fp_near - g_b) + (-g_s + k_s * D_lat) * lam_w_all
    D_aniso_mod = Fp_near - g_b

    def _band_stats(mask: np.ndarray) -> dict[str, float]:
        d_vals = np.round(D_lat[mask], 8)
        iso_e, iso_m, ani_e, crs = D_iso_emp[mask], D_iso_mod[mask], D_aniso_emp[mask], cross_norm[mask]
        uniq = np.unique(d_vals)
        sh_ie = np.array([float(np.mean(iso_e[d_vals == u])) for u in uniq])
        sh_im = np.array([float(np.mean(iso_m[d_vals == u])) for u in uniq])
        sh_ae = np.array([float(np.mean(ani_e[d_vals == u])) for u in uniq])
        sh_cr = np.array([float(np.mean(crs[d_vals == u])) for u in uniq])
        return {
            "n_shells": int(len(uniq)),
            "iso_rel_rms": float(np.sqrt(np.mean((sh_im - sh_ie) ** 2)) / max(np.sqrt(np.mean(sh_ie ** 2)), 1e-30)),
            "iso_max_rel": float(np.max(np.abs(sh_im - sh_ie) / np.maximum(np.abs(sh_ie), 1e-30))),
            "aniso_rel_rms": float(np.sqrt(np.mean((D_aniso_mod - sh_ae) ** 2)) / max(np.sqrt(np.mean(sh_ae ** 2)), 1e-30)),
            "mean_cross_residual": float(np.mean(sh_cr)),
        }

    fit_stats = _band_stats(fit_mask)
    val_stats = _band_stats(val_mask)

    lo_d = _sample_su2_regime_no_snaps(
        ulib, L, T_LO, stage_id, block_id, 40,
        CALIB_BRACKET_SUBCHAINS, CALIB_BRACKET_THERM, CALIB_BRACKET_MEAS, CALIB_BRACKET_STRIDE, CALIB_NEAR_OR,
    )
    hi_d = _sample_su2_regime_no_snaps(
        ulib, L, T_HI, stage_id, block_id, 60,
        CALIB_BRACKET_SUBCHAINS, CALIB_BRACKET_THERM, CALIB_BRACKET_MEAS, CALIB_BRACKET_STRIDE, CALIB_NEAR_OR,
    )
    d_ln_ups = math.log(hi_d["ups_over_2K_mean"]) - math.log(lo_d["ups_over_2K_mean"])
    delta_su2_fixed_beta = float(d_ln_ups / math.log(T_HI / T_LO))
    delta_su2_eq_path = float(d_ln_ups / (math.log(hi_d["K_eq"]) - math.log(lo_d["K_eq"])))

    far_d = _sample_su2_regime_no_snaps(
        ulib, L, T_FAR, stage_id, block_id, 100,
        CALIB_FAR_SUBCHAINS, CALIB_FAR_THERM, CALIB_FAR_MEAS, CALIB_FAR_STRIDE, CALIB_NEAR_OR,
    )

    total_bad = sd_bad + lo_d["slice_diag"]["n_bad_bracket"] + hi_d["slice_diag"]["n_bad_bracket"] + far_d["slice_diag"]["n_bad_bracket"]
    total_cap = sd_cap + lo_d["slice_diag"]["n_iter_cap"] + hi_d["slice_diag"]["n_iter_cap"] + far_d["slice_diag"]["n_iter_cap"]
    max_rerr = max(sd_err, lo_d["slice_diag"]["max_root_err"], hi_d["slice_diag"]["max_root_err"], far_d["slice_diag"]["max_root_err"])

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
            "ups_over_2K_xyz": [float(v) for v in ups_dir_near],
            "ups_over_2K_mean": ups_near,
            "ups_isotropy_rel_err": ups_iso_near,
            "J2_over_Ns_mean": float(np.mean(j2_arr)),
            "g_b": g_b,
            "g_s": g_s,
            "k_s": k_s,
            "m_0": m_0,
            "kappa_eff": kappa_eff,
            "m_K": m_K,
            "xi_su2": xi_su2,
            "v_K": float(math.sqrt(kappa_eff / m_K)),
            "D_aniso_mod": float(D_aniso_mod),
            "fit_band_stats": fit_stats,
            "heldout_band_stats": val_stats,
            "slice_diag": {
                "n_calls": sd_calls,
                "n_bad_bracket": total_bad,
                "n_iter_cap": total_cap,
                "max_root_err": max_rerr,
            },
        },
        "helicity_lo": lo_d,
        "helicity_hi": hi_d,
        "delta_SU2_fixed_beta": delta_su2_fixed_beta,
        "delta_SU2_eq_path": delta_su2_eq_path,
        "far": far_d,
    }


# ---------------------------------------------------------------------------
# 3. Pillar I & II: SU(2) Point-Star Living Bowls (Near vs Far) & Pure-Vacuum Gravity
# ---------------------------------------------------------------------------

def _make_point_star_g3_dirmajor(L: int, h_star: float = H_BOWL) -> np.ndarray:
    g = np.zeros((3, L, L, L), dtype=np.float64)
    g[0, 0, 0, 0] = h_star; g[0, L - 1, 0, 0] = h_star
    g[1, 0, 0, 0] = h_star; g[1, 0, L - 1, 0] = h_star
    g[2, 0, 0, 0] = h_star; g[2, 0, 0, L - 1] = h_star
    return np.ascontiguousarray(g)


def _run_su2_bowl_from_g3(
    ulib: ctypes.CDLL,
    mlib: ctypes.CDLL,
    op: dict[str, Any],
    g3_dm: np.ndarray | None,
    stage_id: int,
    block_id: int,
    sub_id: int,
    sched: dict[str, Any] = BOWL_SCHED,
    L: int = L_BOX,
) -> dict[str, Any]:
    dp = ctypes.POINTER(ctypes.c_double)
    k0, k1 = make_cb08_philox_key(stage_id, block_id, sub_id=sub_id)
    K_mean = np.zeros((L, L, L, 3), dtype=np.float64)
    diag = np.zeros(10, dtype=np.float64)
    ulib.run_su2_living_bowl(
        L, op["beta_eq"], op["K_eq"], op["c_mean"],
        g3_dm.ctypes.data_as(dp) if g3_dm is not None else None,
        sched["n_therm0"], sched["n_epochs"], sched["n_discard"],
        sched["sweeps_per_ep"], sched["n_or"], sched["eta_dt"],
        k0, k1, K_mean.ctypes.data_as(dp), diag.ctypes.data_as(dp),
    )
    K_oh = np.zeros_like(K_mean)
    mlib.project_oh_3d(L, K_mean.ctypes.data_as(dp), K_oh.ctypes.data_as(dp))
    K_sc = project_scalar_canonical(K_oh)
    dK_tot = float(diag[1])
    h1, h2 = float(diag[2]), float(diag[3])
    stat_rel = abs(h2 - h1) / max(abs(dK_tot), 1e-30)
    return {
        "K_mean": K_mean,
        "K_oh": K_oh,
        "K_sc_phys": K_sc,
        "min_K": float(diag[0]),
        "dK_tot": dK_tot,
        "dK_first_half": h1,
        "dK_second_half": h2,
        "stationarity_rel": float(stat_rel),
        "max_step_tail": float(diag[4]),
        "slice_diag": {
            "n_calls": int(diag[5]),
            "n_bad_bracket": int(diag[6]),
            "n_iter_cap": int(diag[7]),
            "max_root_err": float(diag[8]),
        },
    }


def prepare_su2_point_star_bowls(
    ulib: ctypes.CDLL,
    mlib: ctypes.CDLL,
    calib: dict[str, Any],
    block_id: int,
    stage_id: int = 2,
    L: int = L_BOX,
) -> dict[str, Any]:
    """Grow collapse-free SU(2) point-star living bowls at t_near=2.90 and t_far=5.00,
    plus U_CLR^{SU(2)} linear static-vs-thermal bowl verification."""
    g_star = _make_point_star_g3_dirmajor(L, H_BOWL)
    b_near = _run_su2_bowl_from_g3(ulib, mlib, calib["near"], g_star, stage_id, block_id, sub_id=0, L=L)
    b_far = _run_su2_bowl_from_g3(ulib, mlib, calib["far"], g_star, stage_id, block_id, sub_id=1, L=L)
    amp = float(b_near["dK_tot"] / max(b_far["dK_tot"], 1e-30))

    # Compare weak static U_CLR^{SU(2)} prediction against live thermal SU(2) bowl!
    op = calib["near"]
    g_xyz_d = np.transpose(g_star, (1, 2, 3, 0)).copy()
    dK_uclr = solve_uclr_static_response(g_xyz_d, op["Fp_eq"], op["g_b"], op["g_s"], op["k_s"])
    dK_uclr_tot = float(-np.sum(dK_uclr))
    uclr_vs_thermal_rel = float(abs(dK_uclr_tot - b_near["dK_tot"]) / max(abs(b_near["dK_tot"]), 1e-30))

    # Radial profile of normalized bond depression (K_eq - K_sc) / K_eq
    prof_r = extract_shell_profile((op["K_eq"] - b_near["K_sc_phys"]) / op["K_eq"], max_shell=10)
    return {
        "near": b_near,
        "far": b_far,
        "amp_near_over_far": amp,
        "dK_uclr_static_tot": dK_uclr_tot,
        "uclr_vs_thermal_rel": uclr_vs_thermal_rel,
        "radial_profile_near": prof_r,
    }


def _run_matched_minkg_fly(
    slib: ctypes.CDLL,
    pkt_cm: dict[str, Any],
    Kx: np.ndarray,
    Ky: np.ndarray,
    Kz: np.ndarray,
    dt: float,
    t_end: float,
) -> float:
    dp = ctypes.POINTER(ctypes.c_double)
    Nx, Ny, Nz = Kx.shape
    ones = np.ones_like(Kx)
    zeros = np.zeros_like(Kx)
    x0, y0 = Nx // 2, Ny // 2
    planes = (ctypes.c_int * 3)(x0 - 13, x0 + 12, x0 + 18)
    n_steps = int(round((t_end - pkt_cm["t0"]) / dt))
    S_c, ST_c, SY_c = [(ctypes.c_double * 3)() for _ in range(3)]
    H0_c, He_c, Px0_c, dPy_c = [ctypes.c_double() for _ in range(4)]
    slib.run_scalar_4arm_fly(
        Nx, Ny, Nz, pkt_cm["q0"].ctypes.data_as(dp), pkt_cm["p0"].ctypes.data_as(dp),
        ones.ctypes.data_as(dp), Kx.ctypes.data_as(dp), Ky.ctypes.data_as(dp), Kz.ctypes.data_as(dp),
        zeros.ctypes.data_as(dp), pkt_cm["t0"], dt, n_steps, planes, y0,
        S_c, ST_c, SY_c, ctypes.byref(H0_c), ctypes.byref(He_c), ctypes.byref(Px0_c), ctypes.byref(dPy_c),
    )
    return float(-float(dPy_c.value) / float(Px0_c.value))


def run_su2_star_gravity_block(
    slib: ctypes.CDLL,
    mlib: ctypes.CDLL,
    calib: dict[str, Any],
    star_bowls: dict[str, Any],
    pkts_star: dict[str, Any],
    sub_workers: int = 1,
) -> dict[str, Any]:
    """Pillar II (`V2_su2_coadjoint_gravity`): H2a Bilayer, H2b Cubic AFM vs matched Min-KG,
    matched strict 6-source-bond-excluded vacuum-exterior control, and H3 Staggered Yukawa ruler
    + Spin(3) rest clock on SU(2) point-star bowl."""
    op = calib["near"]
    K_sc = star_bowls["near"]["K_sc_phys"]
    Kx, Ky, Kz, Ss = embed_bowl(mlib, K_sc, op["K_eq"], NX_FLY, NY_FLY, NZ_FLY, R_CUT)
    Kx, Ky, Kz, Ss = [np.ascontiguousarray(a, dtype=np.float64) for a in (Kx, Ky, Kz, Ss)]

    # Strict vacuum-exterior control: restore ONLY the 6 origin-star source bonds to K_eq
    K_sc_ext = K_sc.copy()
    L = K_sc_ext.shape[0]
    K_sc_ext[0, 0, 0, 0] = op["K_eq"]; K_sc_ext[L - 1, 0, 0, 0] = op["K_eq"]
    K_sc_ext[0, 0, 0, 1] = op["K_eq"]; K_sc_ext[0, L - 1, 0, 1] = op["K_eq"]
    K_sc_ext[0, 0, 0, 2] = op["K_eq"]; K_sc_ext[0, 0, L - 1, 2] = op["K_eq"]
    Kx_e, Ky_e, Kz_e, Ss_e = embed_bowl(mlib, K_sc_ext, op["K_eq"], NX_FLY, NY_FLY, NZ_FLY, R_CUT)
    Kx_e, Ky_e, Kz_e, Ss_e = [np.ascontiguousarray(a, dtype=np.float64) for a in (Kx_e, Ky_e, Kz_e, Ss_e)]

    jobs = {
        "bi_liv": lambda: _run_bilayer_one(slib, pkts_star["bi_null"], Kx, Ky, Kz, Ss, 0, DT_BI, TWIN_BI_NULL[1], run_tangent=True),
        "bi_frz": lambda: _run_bilayer_one(slib, pkts_star["bi_null"], Kx, Ky, Kz, Ss, 1, DT_BI, TWIN_BI_NULL[1], run_tangent=False),
        "bi_bor": lambda: _run_bilayer_one(slib, pkts_star["bi_null"], Kx, Ky, Kz, Ss, 2, DT_BI, TWIN_BI_NULL[1], run_tangent=False),
        "bi_mass_liv": lambda: _run_bilayer_one(slib, pkts_star["bi_mass"], Kx, Ky, Kz, Ss, 0, DT_BI, TWIN_BI_MASS[1], run_tangent=True),
        "bi_mass_frz": lambda: _run_bilayer_one(slib, pkts_star["bi_mass"], Kx, Ky, Kz, Ss, 1, DT_BI, TWIN_BI_MASS[1], run_tangent=False),
        "cub_null": lambda: _run_cubic_one(slib, pkts_star["cub_null"], Kx, Ky, Kz, Ss, DT_CUB, TWIN_CUB_NULL[1]),
        "cub_mass": lambda: _run_cubic_one(slib, pkts_star["cub_mass"], Kx, Ky, Kz, Ss, DT_CUB, TWIN_CUB_MASS[1]),
        "minkg_null": lambda: _run_matched_minkg_fly(slib, pkts_star["minkg_null"], Kx, Ky, Kz, DT_CUB, TWIN_CUB_NULL[1]),
        "ext6_bi_liv": lambda: _run_bilayer_one(slib, pkts_star["bi_null"], Kx_e, Ky_e, Kz_e, Ss_e, 0, DT_BI, TWIN_BI_NULL[1], run_tangent=True),
        "ext6_bi_frz": lambda: _run_bilayer_one(slib, pkts_star["bi_null"], Kx_e, Ky_e, Kz_e, Ss_e, 1, DT_BI, TWIN_BI_NULL[1], run_tangent=False),
        "ext6_bi_bor": lambda: _run_bilayer_one(slib, pkts_star["bi_null"], Kx_e, Ky_e, Kz_e, Ss_e, 2, DT_BI, TWIN_BI_NULL[1], run_tangent=False),
        "ext6_cub_null": lambda: _run_cubic_one(slib, pkts_star["cub_null"], Kx_e, Ky_e, Kz_e, Ss_e, DT_CUB, TWIN_CUB_NULL[1]),
        "ext6_minkg_null": lambda: _run_matched_minkg_fly(slib, pkts_star["minkg_null"], Kx_e, Ky_e, Kz_e, DT_CUB, TWIN_CUB_NULL[1]),
        "ruler_clk": lambda: run_ruler_and_clock_block(slib, mlib, calib, star_bowls["near"]),
    }
    if sub_workers > 1:
        with ThreadPoolExecutor(max_workers=sub_workers) as ex:
            futs = {k: ex.submit(fn) for k, fn in jobs.items()}
            res = {k: f.result() for k, f in futs.items()}
    else:
        res = {k: fn() for k, fn in jobs.items()}

    bi_liv, bi_frz, bi_bor = res["bi_liv"], res["bi_frz"], res["bi_bor"]
    bi_mass_liv, bi_mass_frz = res["bi_mass_liv"], res["bi_mass_frz"]
    cub_null, cub_mass, minkg_null, ruler_clk = res["cub_null"], res["cub_mass"], res["minkg_null"], res["ruler_clk"]
    e_bl, e_bf, e_bb = res["ext6_bi_liv"], res["ext6_bi_frz"], res["ext6_bi_bor"]
    e_cn, e_mk = res["ext6_cub_null"], res["ext6_minkg_null"]
    return {
        "bilayer_null_living": bi_liv,
        "bilayer_null_frozen": bi_frz,
        "bilayer_null_borrowed": bi_bor,
        "bilayer_mass_living": bi_mass_liv,
        "bilayer_mass_frozen": bi_mass_frz,
        "cubic_null": cub_null,
        "cubic_mass": cub_mass,
        "minkg_matched_null": float(minkg_null),
        "liv_over_frz": float(bi_liv["deflect_nl"] / max(bi_frz["deflect_nl"], 1e-30)),
        "liv_over_abs_bor": float(bi_liv["deflect_nl"] / max(abs(bi_bor["deflect_nl"]), 1e-30)),
        "mass_over_null_bi": float(bi_mass_liv["deflect_nl"] / max(bi_liv["deflect_nl"], 1e-30)),
        "cub_over_minkg": float(cub_null["deflect_nl"] / max(minkg_null, 1e-30)),
        "mass_over_null_cub": float(cub_mass["deflect_nl"] / max(cub_null["deflect_nl"], 1e-30)),
        "exterior_6bond_excluded": {
            "bilayer_null_living": e_bl,
            "bilayer_null_frozen": e_bf,
            "bilayer_null_borrowed": e_bb,
            "cubic_null": e_cn,
            "minkg_matched_null": float(e_mk),
            "liv_over_frz": float(e_bl["deflect_nl"] / max(e_bf["deflect_nl"], 1e-30)),
            "liv_over_abs_bor": float(e_bl["deflect_nl"] / max(abs(e_bb["deflect_nl"]), 1e-30)),
            "cub_over_minkg": float(e_cn["deflect_nl"] / max(e_mk, 1e-30)),
            "source_overlap_frac_bi_liv": float(1.0 - e_bl["deflect_nl"] / max(bi_liv["deflect_nl"], 1e-30)),
            "source_overlap_frac_cub": float(1.0 - e_cn["deflect_nl"] / max(cub_null["deflect_nl"], 1e-30)),
        },
        "ruler_clock": ruler_clk,
    }


# ---------------------------------------------------------------------------
# 4. Pillar III: Real Gravitating 3D S³ Skyrmion + Unpinned Active Tolman + Bending
# ---------------------------------------------------------------------------

def build_canonical_skyrmion(
    ulib: ctypes.CDLL,
    L: int = L_BOX,
    e4: float = SKY_E4,
    m2: float = SKY_M2,
    R0: float = SKY_R0,
    eps_asym: float = 0.0,
    n_steps: int = SKY_RELAX_STEPS,
    dt: float = SKY_RELAX_DT,
    K_eq: float = 1.25,
    K3_dm: np.ndarray | None = None,
    q_init: np.ndarray | None = None,
) -> dict[str, Any]:
    dp = ctypes.POINTER(ctypes.c_double)
    q_out = np.zeros((L, L, L, 4), dtype=np.float64)
    diag = np.zeros(24, dtype=np.float64)
    ulib.relax_su2_skyrmion(
        L, e4, m2, R0, eps_asym, n_steps, dt, K_eq,
        K3_dm.ctypes.data_as(dp) if K3_dm is not None else None,
        q_init.ctypes.data_as(dp) if q_init is not None else None,
        q_out.ctypes.data_as(dp), diag.ctypes.data_as(dp),
    )
    return {
        "L": int(L),
        "e4": float(e4),
        "m2": float(m2),
        "R0": float(R0),
        "q": q_out,
        "E2": float(diag[0]),
        "E4": float(diag[1]),
        "E0": float(diag[2]),
        "E_tot": float(diag[3]),
        "act_0": float(diag[4]),
        "act_1": float(diag[5]),
        "vir_res": float(diag[6]),
        "max_proj_grad": float(diag[7]),
        "min_adm": float(diag[8]),
        "B_t1_diags": [int(round(diag[9 + k])) for k in range(4)],
        "B_t2_diags": [int(round(diag[13 + k])) for k in range(4)],
        "com": [float(diag[17]), float(diag[18]), float(diag[19])],
        "com_norm": float(diag[20]),
        "act_K4": float(diag[21]),
    }


def compute_skyrmion_sources_for_Keq(
    ulib: ctypes.CDLL,
    sky: dict[str, Any],
    K_eq: float,
    E_target: float = ACT_E0,
    eps_override: float | None = None,
    K3_dm: np.ndarray | None = None,
) -> dict[str, Any]:
    dp = ctypes.POINTER(ctypes.c_double)
    L = sky["L"]
    eps_coup = (E_target / sky["E_tot"]) if eps_override is None else float(eps_override)
    g_phys = np.zeros((3, L, L, L), dtype=np.float64)
    g_k4 = np.zeros((3, L, L, L), dtype=np.float64)
    diag = np.zeros(16, dtype=np.float64)
    ulib.eval_su2_skyrmion_sources(
        L, sky["e4"], sky["m2"], eps_coup, K_eq,
        sky["q"].ctypes.data_as(dp),
        K3_dm.ctypes.data_as(dp) if K3_dm is not None else None,
        g_phys.ctypes.data_as(dp), g_k4.ctypes.data_as(dp), diag.ctypes.data_as(dp),
    )
    return {
        "eps_coup": float(eps_coup),
        "g_phys": g_phys,
        "g_k4": g_k4,
        "H0": float(diag[0]),
        "HK4": float(diag[1]),
        "Kg_phys": float(diag[2]),
        "Kg_k4": float(diag[3]),
        "euler_err_phys": float(diag[4]),
        "euler_err_k4": float(diag[5]),
        "enc_rmid_5": float(diag[6]),
        "enc_rmid_6": float(diag[7]),
        "enc_rmid_7": float(diag[8]),
        "enc_rmid_8": float(diag[9]),
        "E2_scaled": float(diag[10]),
        "E4_scaled": float(diag[11]),
        "E0_scaled": float(diag[12]),
        "g_sum_phys": float(diag[13]),
        "act_0_eval": float(diag[14]),
        "act_K4_eval": float(diag[15]),
    }


def run_su2_skyrmion_active_and_bending_block(
    ulib: ctypes.CDLL,
    slib: ctypes.CDLL,
    mlib: ctypes.CDLL,
    calib: dict[str, Any],
    sky_ref: dict[str, Any],
    spin_srcs: dict[str, tuple[np.ndarray, np.ndarray]],
    pkts_sky: dict[str, Any],
    block_id: int,
    stage_id: int = 3,
    L: int = L_BOX,
    sub_workers: int = 1,
) -> dict[str, Any]:
    """Pillar III (`V3_gravitating_skyrmion`):
      - H5: 5 CRN-matched unpinned live SU(2) thermal chains at identical E_0 = 0.05
            (live Spin(3) radiation, live Spin(3) clock, 3D S³ Skyrmion H_0, equal-energy H_K4, fb_off).
      - H6a, H6b: Exterior-impact (b = 7.0, 89.1% midpoint-enclosed, ZERO pinned star!) bending
            around the Skyrmion's OWN self-carved SU(2) living bowl!"""
    dp = ctypes.POINTER(ctypes.c_double)
    op = calib["near"]
    K_eq = op["K_eq"]

    sky_src = compute_skyrmion_sources_for_Keq(ulib, sky_ref, K_eq, E_target=ACT_E0)

    # All 5 sources use identical Philox key (stage_id, block_id, sub_id=0) for exact CRN pairing!
    k0, k1 = make_cb08_philox_key(stage_id, block_id, sub_id=0)

    def _run_spin_active(sa0: np.ndarray, sb0: np.ndarray, Dz: float) -> dict[str, Any]:
        Km = np.zeros((L, L, L, 3), dtype=np.float64)
        dg = np.zeros(14, dtype=np.float64)
        ulib.run_su2_active_spin_chain(
            L, op["beta_eq"], K_eq, op["c_mean"], J_PAR, J_PERP, Dz,
            sa0.ctypes.data_as(dp), sb0.ctypes.data_as(dp),
            BOWL_SCHED["n_therm0"], BOWL_SCHED["n_epochs"], BOWL_SCHED["n_discard"],
            BOWL_SCHED["sweeps_per_ep"], BOWL_SCHED["n_or"], BOWL_SCHED["eta_dt"],
            ACT_DT_SPIN, ACT_SPIN_SUB, 1, k0, k1, Km.ctypes.data_as(dp), dg.ctypes.data_as(dp),
        )
        dKt, h1, h2 = float(dg[0]), float(dg[7]), float(dg[8])
        return {
            "dK_tot": dKt,
            "dK_first_half": h1,
            "dK_second_half": h2,
            "Kg_mean": float(dg[1]),
            "E_mean": float(dg[2]),
            "euler_err_max": float(dg[3]),
            "jump_err_max": float(dg[4]),
            "min_K": float(dg[5]),
            "norm_err": float(dg[6]),
            "stationarity_rel": float(abs(h2 - h1) / max(abs(dKt), 1e-30)),
            "max_step_tail": float(dg[13]),
            "slice_diag": {
                "n_calls": int(dg[9]),
                "n_bad_bracket": int(dg[10]),
                "n_iter_cap": int(dg[11]),
                "max_root_err": float(dg[12]),
            },
        }

    act_jobs = {
        "rad": lambda: _run_spin_active(spin_srcs["rad"][0], spin_srcs["rad"][1], 0.0),
        "clk": lambda: _run_spin_active(spin_srcs["rest"][0], spin_srcs["rest"][1], D_MASS_BI),
        "sky": lambda: _run_su2_bowl_from_g3(ulib, mlib, op, sky_src["g_phys"], stage_id, block_id, sub_id=0, L=L),
        "k4": lambda: _run_su2_bowl_from_g3(ulib, mlib, op, sky_src["g_k4"], stage_id, block_id, sub_id=0, L=L),
        "fb0": lambda: _run_su2_bowl_from_g3(ulib, mlib, op, None, stage_id, block_id, sub_id=0, L=L),
    }
    if sub_workers > 1:
        with ThreadPoolExecutor(max_workers=sub_workers) as ex:
            futs = {k: ex.submit(fn) for k, fn in act_jobs.items()}
            ares = {k: f.result() for k, f in futs.items()}
    else:
        ares = {k: fn() for k, fn in act_jobs.items()}
    rad_res, clk_res, sky_bowl, k4_bowl, fb0_bowl = ares["rad"], ares["clk"], ares["sky"], ares["k4"], ares["fb0"]

    dK_rad = rad_res["dK_tot"]
    dK_clk = clk_res["dK_tot"]
    dK_sky = sky_bowl["dK_tot"]
    dK_k4 = k4_bowl["dK_tot"]

    # Direct light & massive bending around the Skyrmion's OWN self-carved SU(2) bowl at b = 7.0!
    Kx, Ky, Kz, Ss = embed_bowl(mlib, sky_bowl["K_sc_phys"], K_eq, NX_FLY, NY_FLY, NZ_FLY, R_CUT)
    Kx, Ky, Kz, Ss = [np.ascontiguousarray(a, dtype=np.float64) for a in (Kx, Ky, Kz, Ss)]

    bend_jobs = {
        "bi_liv": lambda: _run_bilayer_one(slib, pkts_sky["bi_null"], Kx, Ky, Kz, Ss, 0, DT_BI, TWIN_BI_NULL[1], run_tangent=True),
        "bi_frz": lambda: _run_bilayer_one(slib, pkts_sky["bi_null"], Kx, Ky, Kz, Ss, 1, DT_BI, TWIN_BI_NULL[1], run_tangent=False),
        "bi_bor": lambda: _run_bilayer_one(slib, pkts_sky["bi_null"], Kx, Ky, Kz, Ss, 2, DT_BI, TWIN_BI_NULL[1], run_tangent=False),
        "bi_mass": lambda: _run_bilayer_one(slib, pkts_sky["bi_mass"], Kx, Ky, Kz, Ss, 0, DT_BI, TWIN_BI_MASS[1], run_tangent=True),
        "cub_null": lambda: _run_cubic_one(slib, pkts_sky["cub_null"], Kx, Ky, Kz, Ss, DT_CUB, TWIN_CUB_NULL[1]),
        "minkg_null": lambda: _run_matched_minkg_fly(slib, pkts_sky["minkg_null"], Kx, Ky, Kz, DT_CUB, TWIN_CUB_NULL[1]),
    }
    if sub_workers > 1:
        with ThreadPoolExecutor(max_workers=sub_workers) as ex:
            futs = {k: ex.submit(fn) for k, fn in bend_jobs.items()}
            bres = {k: f.result() for k, f in futs.items()}
    else:
        bres = {k: fn() for k, fn in bend_jobs.items()}
    bi_liv, bi_frz, bi_bor, bi_mass, cub_null, minkg_null = (
        bres["bi_liv"], bres["bi_frz"], bres["bi_bor"], bres["bi_mass"], bres["cub_null"], bres["minkg_null"]
    )

    return {
        "sky_source_diag": {
            "H0": sky_src["H0"],
            "HK4": sky_src["HK4"],
            "euler_err_phys": sky_src["euler_err_phys"],
            "euler_err_k4": sky_src["euler_err_k4"],
            "enc_rmid_5": sky_src["enc_rmid_5"],
            "enc_rmid_7": sky_src["enc_rmid_7"],
            "act_0_eval": sky_src["act_0_eval"],
            "act_K4_eval": sky_src["act_K4_eval"],
        },
        "active": {
            "rad": rad_res,
            "clk": clk_res,
            "sky": {k: v for k, v in sky_bowl.items() if not isinstance(v, np.ndarray)},
            "k4_ctrl": {k: v for k, v in k4_bowl.items() if not isinstance(v, np.ndarray)},
            "fb_off": {k: v for k, v in fb0_bowl.items() if not isinstance(v, np.ndarray)},
            "all_four_positive": bool(dK_rad > 0.0 and dK_clk > 0.0 and dK_sky > 0.0 and dK_k4 > 0.0),
            "rad_over_sky": float(dK_rad / max(dK_sky, 1e-30)),
            "rad_over_clk": float(dK_rad / max(dK_clk, 1e-30)),
            "rad_over_k4": float(dK_rad / max(dK_k4, 1e-30)),
            "pred_rad_over_sky": float(1.0 / sky_src["act_0_eval"]),
            "pred_rad_over_k4": float(1.0 / sky_src["act_K4_eval"]),
        },
        "sky_bowl_arrays": {
            "K_mean": sky_bowl["K_mean"],
            "K_sc_phys": sky_bowl["K_sc_phys"],
        },
        "bending_b7": {
            "bilayer_null_living": bi_liv,
            "bilayer_null_frozen": bi_frz,
            "bilayer_null_borrowed": bi_bor,
            "bilayer_mass_living": bi_mass,
            "cubic_null": cub_null,
            "minkg_matched_null": float(minkg_null),
            "liv_over_frz": float(bi_liv["deflect_nl"] / max(bi_frz["deflect_nl"], 1e-30)),
            "liv_over_abs_bor": float(bi_liv["deflect_nl"] / max(abs(bi_bor["deflect_nl"]), 1e-30)),
            "mass_over_null_bi": float(bi_mass["deflect_nl"] / max(bi_liv["deflect_nl"], 1e-30)),
            "cub_over_minkg": float(cub_null["deflect_nl"] / max(minkg_null, 1e-30)),
        },
    }


# ---------------------------------------------------------------------------
# 5. Pillar IV: Closed Spin(3) + Calibrated SU(2) U_CLR^{SU(2)} Recoil (H7, H8)
# ---------------------------------------------------------------------------

def build_su2_h8_pulse_fields(L: int = L_BOX, Dz: float = D_MASS_BI) -> dict[str, tuple[np.ndarray, np.ndarray]]:
    """Non-aliasing CB-008 H8 traveling pulse strictly inside m_y in {2, 3} (cubic beat 3+3+3=9 < 12=L/2)."""
    q1 = 2.0 * math.pi * np.fft.fftfreq(L)
    qx, qy, qz = np.meshgrid(q1, q1, q1, indexing="ij")
    kap2 = 4.0 * (np.sin(0.5 * qx) ** 2 + np.sin(0.5 * qy) ** 2 + np.sin(0.5 * qz) ** 2)
    A = Dz + J_PAR * kap2
    B = 2.0 * J_PERP + A
    om = np.sqrt(A * B)
    out: dict[str, tuple[np.ndarray, np.ndarray]] = {}
    for label, sgn in (("fwd", +1), ("bwd", -1)):
        pk = np.zeros((L, L, L), dtype=np.complex128)
        for ix in range(-2, 3):
            for iz in range(-2, 3):
                w_xz = math.exp(-0.25 * (ix * ix + iz * iz))
                for m_y in (2, 3):
                    w_y = 1.0 if m_y == 3 else 0.5
                    pk[ix % L, (sgn * m_y) % L, iz % L] = w_xz * w_y
        nx = np.real(np.fft.ifftn(pk))
        my_f = np.real(np.fft.ifftn((-1j * om / B) * pk))
        sc = BATH_PULSE_AMP / max(float(np.max(np.abs(nx))), 1e-30)
        out[label] = (nx * sc, my_f * sc)
    return out


def make_su2_h8_coherent_bath(
    seed: int,
    L: int = L_BOX,
    Dz: float = D_MASS_BI,
    E_bath: float = BATH_COH_E,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Low-k band-limited coherent Spin(3) bath strictly inside |m_x|, |m_y|, |m_z| <= 1
    (disjoint from H8 pulse band m_y in {2, 3, 4}, zero cubic Nyquist overlap)."""
    rng = np.random.default_rng(seed)
    q1 = 2.0 * math.pi * np.fft.fftfreq(L)
    qx, qy, qz = np.meshgrid(q1, q1, q1, indexing="ij")
    kap2 = 4.0 * (np.sin(0.5 * qx) ** 2 + np.sin(0.5 * qy) ** 2 + np.sin(0.5 * qz) ** 2)
    A = Dz + J_PAR * kap2
    B = 2.0 * J_PERP + A
    om = np.sqrt(A * B)
    nx_k = np.zeros((L, L, L), dtype=np.complex128)
    ny_k = np.zeros((L, L, L), dtype=np.complex128)
    mx_k = np.zeros((L, L, L), dtype=np.complex128)
    my_k = np.zeros((L, L, L), dtype=np.complex128)
    for ix in range(-1, 2):
        for iy in range(-1, 2):
            for iz in range(-1, 2):
                if ix == 0 and iy == 0 and iz == 0:
                    continue
                i, j, k = ix % L, iy % L, iz % L
                ph1 = np.exp(1j * rng.uniform(0.0, 2.0 * math.pi))
                ph2 = np.exp(1j * rng.uniform(0.0, 2.0 * math.pi))
                a1 = rng.rayleigh(1.0) / math.sqrt(float(A[i, j, k]))
                a2 = rng.rayleigh(1.0) / math.sqrt(float(A[i, j, k]))
                nx_k[i, j, k] = a1 * ph1
                my_k[i, j, k] = (-1j * om[i, j, k] / B[i, j, k]) * a1 * ph1
                ny_k[i, j, k] = a2 * ph2
                mx_k[i, j, k] = (+1j * om[i, j, k] / B[i, j, k]) * a2 * ph2
    nx = np.real(np.fft.ifftn(nx_k))
    my_f = np.real(np.fft.ifftn(my_k))
    ny = np.real(np.fft.ifftn(ny_k))
    mx_f = np.real(np.fft.ifftn(mx_k))
    E_lin = float(np.sum(
        A * (np.abs(np.fft.fftn(nx)) ** 2 + np.abs(np.fft.fftn(ny)) ** 2)
        + B * (np.abs(np.fft.fftn(mx_f)) ** 2 + np.abs(np.fft.fftn(my_f)) ** 2)
    )) / (L ** 3)
    sc = math.sqrt(E_bath / max(E_lin, 1e-30))
    return nx * sc, ny * sc, mx_f * sc, my_f * sc


def _run_su2_closed_pair(
    ulib: ctypes.CDLL,
    op: dict[str, float],
    pair: dict[str, Any],
    dt: float = TB_DT,
    n_steps: int = TB_STEPS,
    order4: int = 1,
    return_end: bool = False,
    yA_ref: float = TB_Y_A,
    yB_ref: float = TB_Y_B,
) -> dict[str, Any]:
    dp = ctypes.POINTER(ctypes.c_double)
    L = L_BOX
    K0 = np.full((3, L, L, L), op["K_eq"], dtype=np.float64)
    Pi0 = np.zeros_like(K0)
    ser = np.zeros((n_steps + 1, 18), dtype=np.float64)
    SA_e = np.empty_like(pair["SA"])
    SB_e = np.empty_like(pair["SB"])
    K_e = np.empty_like(K0)
    Pi_e = np.empty_like(Pi0)
    ulib.run_su2_closed_y4_3d(
        L, 2, op["K_eq"], op["c_mean"], op["g_b"], op["g_s"], op["k_s"], op["m_K"],
        J_PAR, J_PERP, pair["Dz"].ctypes.data_as(dp),
        pair["SA"].ctypes.data_as(dp), pair["SB"].ctypes.data_as(dp),
        K0.ctypes.data_as(dp), Pi0.ctypes.data_as(dp),
        None, yA_ref, yB_ref, dt, n_steps, order4, ser.ctypes.data_as(dp),
        SA_e.ctypes.data_as(dp), SB_e.ctypes.data_as(dp),
        K_e.ctypes.data_as(dp), Pi_e.ctypes.data_as(dp),
    )
    # Instantaneous-Hamiltonian live-K3 energy centroids (initial & terminal) for both flavors
    SA0_v = pair["SA"].reshape(2, L, L, L, 3)
    SB0_v = pair["SB"].reshape(2, L, L, L, 3)
    SAe_v = SA_e.reshape(2, L, L, L, 3)
    SBe_v = SB_e.reshape(2, L, L, L, 3)
    live_c = {}
    for fl, yref in ((0, yA_ref), (1, yB_ref)):
        e0, c0 = ctypes.c_double(), ctypes.c_double()
        ee, ce = ctypes.c_double(), ctypes.c_double()
        sa0_f = np.ascontiguousarray(SA0_v[fl])
        sb0_f = np.ascontiguousarray(SB0_v[fl])
        sae_f = np.ascontiguousarray(SAe_v[fl])
        sbe_f = np.ascontiguousarray(SBe_v[fl])
        ulib.eval_su2_live_energy_centroid(
            L, K0.ctypes.data_as(dp), op["K_eq"], sa0_f.ctypes.data_as(dp), sb0_f.ctypes.data_as(dp),
            J_PAR, J_PERP, float(pair["Dz"][fl]), yref, ctypes.byref(e0), ctypes.byref(c0),
        )
        ulib.eval_su2_live_energy_centroid(
            L, K_e.ctypes.data_as(dp), op["K_eq"], sae_f.ctypes.data_as(dp), sbe_f.ctypes.data_as(dp),
            J_PAR, J_PERP, float(pair["Dz"][fl]), yref, ctypes.byref(ee), ctypes.byref(ce),
        )
        live_c[fl] = (float(e0.value), float(ee.value), float(ce.value - c0.value))

    H_s = ser[:, 1]
    H0 = float(H_s[0])
    dH_rel = float(np.max(np.abs(H_s - H0)) / max(abs(H0), 1e-30))
    PA, PB, PK = ser[:, 2], ser[:, 3], ser[:, 4]
    P_mat = PA + PB
    P_tot = P_mat + PK
    max_P_mat = float(np.max(np.abs(P_mat - P_mat[0])))
    max_P_tot = float(np.max(np.abs(P_tot - P_tot[0])))
    max_P_ind = float(max(np.max(np.abs(PA - PA[0])), np.max(np.abs(PB - PB[0]))))
    dyA_pos = float(ser[-1, 7] - ser[0, 7])
    dyB_pos = float(ser[-1, 8] - ser[0, 8])
    dyA_live = float(live_c[0][2])
    dyB_live = float(live_c[1][2])
    EA0, EB0 = float(ser[0, 9]), float(ser[0, 10])
    out: dict[str, Any] = {
        "H0": H0,
        "EA0": EA0,
        "EB0": EB0,
        "E_live_A0": live_c[0][0],
        "E_live_A_end": live_c[0][1],
        "E_live_B0": live_c[1][0],
        "E_live_B_end": live_c[1][1],
        "max_rel_dH": dH_rel,
        "dyA_pos": dyA_pos,
        "dyB_pos": dyB_pos,
        "recoil_ratio_pos": abs(dyA_pos) / max(abs(dyB_pos), 1e-30),
        "dyA_live_E": dyA_live,
        "dyB_live_E": dyB_live,
        "recoil_ratio_live_E": abs(dyA_live) / max(abs(dyB_live), 1e-30),
        "recoil_ratio_p_over_E0": abs(float(PA[-1]) / max(EA0, 1e-30)) / max(abs(float(PB[-1]) / max(EB0, 1e-30)), 1e-30),
        "attractive_mom_signs": bool(PA[-1] > 0.0 and PB[-1] < 0.0),
        "attractive_pos_signs": bool(dyA_pos > 0.0 and dyB_pos < 0.0),
        "live_E_opposite_signs": bool(dyA_live < 0.0 and dyB_live > 0.0),
        "attractive_signs": bool(dyA_pos > 0.0 and dyB_pos < 0.0 and PA[-1] > 0.0 and PB[-1] < 0.0),
        "PA_end": float(PA[-1]),
        "PB_end": float(PB[-1]),
        "PK_end": float(PK[-1]),
        "max_P_mat": max_P_mat,
        "max_P_tot": max_P_tot,
        "max_P_ind": max_P_ind,
        "closure_gain": max_P_mat / max(max_P_tot, 1e-30),
        "norm_closed_res": max_P_tot / max(max_P_ind, 1e-30),
        "min_K": float(np.min(ser[:, 11])),
        "max_norm_err": float(np.max(ser[:, 12])),
        "min_pole": float(np.min(ser[:, 13])),
        "max_nyq": float(np.max(ser[:, 14])),
        "max_s_hi": float(np.max(ser[:, 15])),
        "max_dK_hi": float(np.max(ser[:, 16])),
        "max_Pi_hi": float(np.max(ser[:, 17])),
        "overlap": float(pair["overlap"]),
    }
    if return_end:
        out["end_state"] = (SA_e, SB_e, K_e, Pi_e)
    return out


def _run_su2_bath_prep(
    ulib: ctypes.CDLL,
    op: dict[str, float],
    nx: np.ndarray,
    ny: np.ndarray,
    mx_f: np.ndarray,
    my_f: np.ndarray,
    mask: Any,
    m_K_override: float | None = None,
    n_steps: int = BATH_STEPS,
    dt: float = BATH_DT,
    Dz: float = D_MASS_BI,
    eval_pdot: bool = True,
) -> dict[str, float]:
    dp = ctypes.POINTER(ctypes.c_double)
    L = L_BOX
    ax, ay = nx + mx_f, ny + my_f
    bx, by = -nx + mx_f, -ny + my_f
    SA, SB = uv_to_bilayer_spins(ax, ay, by, bx)
    K0 = np.full((3, L, L, L), op["K_eq"], dtype=np.float64)
    Pi0 = np.zeros_like(K0)
    Dz_a = np.array([Dz], dtype=np.float64)
    ser = np.zeros((n_steps + 1, 18), dtype=np.float64)
    m_K = op["m_K"] if m_K_override is None else m_K_override
    SA_e = np.empty_like(SA) if eval_pdot else None
    SB_e = np.empty_like(SB) if eval_pdot else None
    K_e = np.empty_like(K0) if eval_pdot else None
    Pi_e = np.empty_like(Pi0) if eval_pdot else None
    ulib.run_su2_closed_y4_3d(
        L, 1, op["K_eq"], op["c_mean"], op["g_b"], op["g_s"], op["k_s"], m_K,
        J_PAR, J_PERP, Dz_a.ctypes.data_as(dp),
        SA.ctypes.data_as(dp), SB.ctypes.data_as(dp), K0.ctypes.data_as(dp), Pi0.ctypes.data_as(dp),
        mask, 0.0, 0.0, dt, n_steps, 1, ser.ctypes.data_as(dp),
        SA_e.ctypes.data_as(dp) if eval_pdot else None,
        SB_e.ctypes.data_as(dp) if eval_pdot else None,
        K_e.ctypes.data_as(dp) if eval_pdot else None,
        Pi_e.ctypes.data_as(dp) if eval_pdot else None,
    )
    pdot_rel = 0.0
    if eval_pdot:
        Pt, Pds, Pdb, Pdt = [ctypes.c_double() for _ in range(4)]
        ulib.eval_su2_closed_Pdot_residual(
            L, 1, op["K_eq"], op["c_mean"], op["g_b"], op["g_s"], op["k_s"], m_K,
            J_PAR, J_PERP, Dz_a.ctypes.data_as(dp),
            SA_e.ctypes.data_as(dp), SB_e.ctypes.data_as(dp), K_e.ctypes.data_as(dp), Pi_e.ctypes.data_as(dp),
            ctypes.byref(Pt), ctypes.byref(Pds), ctypes.byref(Pdb), ctypes.byref(Pdt),
        )
        pdot_rel = float(abs(Pdt.value) / max(abs(Pds.value) + abs(Pdb.value), 1e-30))
    P_tot = ser[:, 2] + ser[:, 4]
    dP_tot = float(np.max(np.abs(P_tot - P_tot[0])))
    H0 = float(ser[0, 1])
    dH_rel = float(np.max(np.abs(ser[:, 1] - H0)) / max(abs(H0), 1e-30))
    return {
        "H0": H0,
        "max_rel_dH": dH_rel,
        "P_pulse0": float(ser[0, 5]),
        "dP_pulse": float(ser[-1, 5] - ser[0, 5]),
        "dP_comp": float(ser[-1, 6] - ser[0, 6]),
        "dP_bond": float(ser[-1, 4] - ser[0, 4]),
        "max_dP_tot": dP_tot,
        "pdot_rel_res": pdot_rel,
        "min_K": float(np.min(ser[:, 11])),
        "max_norm_err": float(np.max(ser[:, 12])),
        "min_pole": float(np.min(ser[:, 13])),
        "max_nyq": float(np.max(ser[:, 14])),
        "max_s_hi": float(np.max(ser[:, 15])),
        "max_dK_hi": float(np.max(ser[:, 16])),
        "max_Pi_hi": float(np.max(ser[:, 17])),
    }


def run_su2_closed_recoil_block(
    ulib: ctypes.CDLL,
    calib: dict[str, Any],
    twobody_pairs: dict[str, Any],
    pulses: dict[str, tuple[np.ndarray, np.ndarray]],
    block_id: int,
    stage_id: int = 4,
) -> dict[str, Any]:
    """Pillar IV (`V4_su2_closed_recoil`): H7 two-flavor 2:1 recoil + H8 pulse-to-living-SU(2)-bond
    momentum transfer in non-aliasing coherent bath using calibrated SU(2) U_CLR^{SU(2)}(K) potential."""
    dp = ctypes.POINTER(ctypes.c_double)
    op = calib["near"]
    L = L_BOX

    h7_eq = _run_su2_closed_pair(ulib, op, twobody_pairs["equal_comp"], return_end=True)
    SA_e, SB_e, K_e, Pi_e = h7_eq.pop("end_state")
    Pt, Pds, Pdb, Pdt = [ctypes.c_double() for _ in range(4)]
    ulib.eval_su2_closed_Pdot_residual(
        L, 2, op["K_eq"], op["c_mean"], op["g_b"], op["g_s"], op["k_s"], op["m_K"],
        J_PAR, J_PERP, twobody_pairs["equal_comp"]["Dz"].ctypes.data_as(dp),
        SA_e.ctypes.data_as(dp), SB_e.ctypes.data_as(dp), K_e.ctypes.data_as(dp), Pi_e.ctypes.data_as(dp),
        ctypes.byref(Pt), ctypes.byref(Pds), ctypes.byref(Pdb), ctypes.byref(Pdt),
    )
    h7_eq["pdot_rel_res"] = float(abs(Pdt.value) / max(abs(Pds.value) + abs(Pdb.value), 1e-30))
    h7_mix = _run_su2_closed_pair(ulib, op, twobody_pairs["mixed_comp"], return_end=False)

    # Non-aliasing orthogonal pulse-band partition m_y in {2, 3, 4} (bath strictly inside |m_a| <= 1)
    mask = (ctypes.c_int * (L // 2 + 1))(*[1 if m in (2, 3, 4) else 0 for m in range(L // 2 + 1)])
    seed_coh = (0xCB08 << 16) + stage_id * 1000 + block_id * 10 + 1
    bnx, bny, bmx, bmy = make_su2_h8_coherent_bath(seed_coh, L=L, Dz=D_MASS_BI, E_bath=BATH_COH_E)
    p_fwd_nx, p_fwd_my = pulses["fwd"]
    p_bwd_nx, p_bwd_my = pulses["bwd"]
    zeros = np.zeros_like(bnx)

    r_bo = _run_su2_bath_prep(ulib, op, bnx, bny, bmx, bmy, mask, eval_pdot=True)
    r_fw = _run_su2_bath_prep(ulib, op, bnx + p_fwd_nx, bny, bmx, bmy + p_fwd_my, mask, eval_pdot=True)
    r_bw = _run_su2_bath_prep(ulib, op, bnx + p_bwd_nx, bny, bmx, bmy + p_bwd_my, mask, eval_pdot=True)
    r_po = _run_su2_bath_prep(ulib, op, p_fwd_nx, zeros, zeros, p_fwd_my, mask, eval_pdot=True)
    r_fb = _run_su2_bath_prep(ulib, op, bnx + p_fwd_nx, bny, bmx, bmy + p_fwd_my, mask, m_K_override=1e12, eval_pdot=False)

    anti_dP_pulse = 0.5 * ((r_fw["dP_pulse"] - r_bo["dP_pulse"]) - (r_bw["dP_pulse"] - r_bo["dP_pulse"]))
    anti_dP_comp = 0.5 * ((r_fw["dP_comp"] - r_bo["dP_comp"]) - (r_bw["dP_comp"] - r_bo["dP_comp"]))
    anti_dP_bond = 0.5 * ((r_fw["dP_bond"] - r_bo["dP_bond"]) - (r_bw["dP_bond"] - r_bo["dP_bond"]))
    bath_excess_dP = float(anti_dP_pulse - r_po["dP_pulse"])
    uptake_bal = float(abs(anti_dP_pulse + anti_dP_comp + anti_dP_bond) / max(abs(anti_dP_pulse), 1e-30))
    fb_off_bond_ratio = float(abs(r_fb["dP_bond"]) / max(abs(r_fw["dP_bond"]), 1e-30))
    gain_h8 = float(
        max(abs(r_fw["dP_bond"]), abs(r_bw["dP_bond"]))
        / max(max(r_fw["max_dP_tot"], r_bw["max_dP_tot"]), 1e-30)
    )
    h8 = {
        "bath_only": r_bo,
        "fwd": r_fw,
        "bwd": r_bw,
        "pulse_only": r_po,
        "fb_off": r_fb,
        "anti_dP_pulse": float(anti_dP_pulse),
        "anti_dP_comp": float(anti_dP_comp),
        "anti_dP_bond": float(anti_dP_bond),
        "pulse_only_dP": float(r_po["dP_pulse"]),
        "bath_excess_dP": bath_excess_dP,
        "uptake_balance": uptake_bal,
        "fb_off_bond_ratio": fb_off_bond_ratio,
        "closure_gain": gain_h8,
        "max_pdot_res": max(r_bo["pdot_rel_res"], r_fw["pdot_rel_res"], r_bw["pdot_rel_res"], r_po["pdot_rel_res"]),
        "max_nyq": max(r_bo["max_nyq"], r_fw["max_nyq"], r_bw["max_nyq"], r_po["max_nyq"]),
        "max_s_hi": max(r_bo["max_s_hi"], r_fw["max_s_hi"], r_bw["max_s_hi"], r_po["max_s_hi"]),
        "max_rel_dH": max(r_bo["max_rel_dH"], r_fw["max_rel_dH"], r_bw["max_rel_dH"], r_po["max_rel_dH"], r_fb["max_rel_dH"]),
        "min_K": min(r_bo["min_K"], r_fw["min_K"], r_bw["min_K"], r_po["min_K"]),
        "min_pole": min(r_bo["min_pole"], r_fw["min_pole"], r_bw["min_pole"], r_po["min_pole"]),
        "max_norm_err": max(r_bo["max_norm_err"], r_fw["max_norm_err"], r_bw["max_norm_err"], r_po["max_norm_err"]),
    }
    return {"h7_equal_comp": h7_eq, "h7_mixed_comp": h7_mix, "h8_coherent": h8}


# ---------------------------------------------------------------------------
# 6. Deterministic Integrity Controls (G1..G9, Stage 5 / 95)
# ---------------------------------------------------------------------------

def run_deterministic_controls_008(
    ulib: ctypes.CDLL,
    slib: ctypes.CDLL,
    mlib: ctypes.CDLL,
    ref_calib: dict[str, Any],
    ref_star_bowl: dict[str, Any],
    ref_sky_bowl: dict[str, Any],
    sky_ref: dict[str, Any],
    spin_srcs: dict[str, tuple[np.ndarray, np.ndarray]],
    twobody_pairs: dict[str, Any],
    stage_id: int = 5,
    max_workers: int = 8,
) -> dict[str, Any]:
    """Comprehensive deterministic integrity checks for G1, G3, G4, G5, G6, G7, G8, G9."""
    dp = ctypes.POINTER(ctypes.c_double)
    op = ref_calib["near"]
    K_eq = op["K_eq"]
    L = L_BOX

    # ---- G1: Bessel R_SU2/F_SU2 vs 55-digit mpmath, fixed-field slice moments, U_CLR FD, Y4 equiv, Pdot FD ----
    K_grid = np.array([1e-4, 0.1, 0.5, 1.0, K_eq, 1.9530934823, 3.5, 8.0, 12.0, 25.0], dtype=np.float64)
    R_c = np.zeros_like(K_grid)
    F_c = np.zeros_like(K_grid)
    ulib.eval_su2_bessel_table(len(K_grid), K_grid.ctypes.data_as(dp), R_c.ctypes.data_as(dp), F_c.ctypes.data_as(dp))
    bessel_max_err = 0.0
    for idx_k, kv in enumerate(K_grid):
        R_m, F_m, _, _ = mp_F_su2_and_derivs(float(kv))
        bessel_max_err = max(bessel_max_err, abs(float(R_c[idx_k]) - R_m), abs(float(F_c[idx_k]) - F_m))

    slice_moments = {}
    slice_max_z = 0.0
    slice_bad_tot = 0
    slice_cap_tot = 0
    slice_max_rerr = 0.0
    for a_val in (0.5, 2.0, 5.0, 15.0):
        sd = np.zeros(10, dtype=np.float64)
        k0, k1 = make_cb08_philox_key(stage_id, 100 + int(round(a_val * 10)), sub_id=0)
        ulib.verify_su2_slice_moments(a_val, 1000, 200000, k0, k1, sd.ctypes.data_as(dp))
        z1 = abs(float(sd[0] - sd[1])) / max(float(sd[2]), 1e-30)
        z2 = abs(float(sd[3] - sd[4])) / max(float(sd[5]), 1e-30)
        slice_max_z = max(slice_max_z, z1, z2)
        slice_bad_tot += int(sd[7])
        slice_cap_tot += int(sd[8])
        slice_max_rerr = max(slice_max_rerr, float(sd[9]))
        slice_moments[f"a_{a_val:.1f}"] = {
            "Ew": float(sd[0]), "Ew_exact": float(sd[1]), "z_w": float(z1),
            "Ew2": float(sd[3]), "Ew2_exact": float(sd[4]), "z_w2": float(z2),
            "n_bad_bracket": int(sd[7]), "n_iter_cap": int(sd[8]), "max_root_err": float(sd[9]),
        }

    # U_CLR^{SU(2)} gradient vs central FD (max-norm scaled direction => < 1e-9 precision)
    rng_g1 = np.random.default_rng(0xCB0801)
    K_test = K_eq + 0.02 * rng_g1.standard_normal((3, L, L, L))
    dK_dir = rng_g1.standard_normal((3, L, L, L))
    dK_dir /= float(np.max(np.abs(dK_dir)))
    U0 = ctypes.c_double()
    gU0 = np.zeros_like(K_test)
    ulib.eval_su2_uclr_grad(L, K_eq, op["c_mean"], op["g_b"], op["g_s"], op["k_s"],
                            K_test.ctypes.data_as(dp), ctypes.byref(U0), gU0.ctypes.data_as(dp))
    eps_fd = 1e-5
    Up, Um = ctypes.c_double(), ctypes.c_double()
    Kp = np.ascontiguousarray(K_test + eps_fd * dK_dir)
    Km = np.ascontiguousarray(K_test - eps_fd * dK_dir)
    ulib.eval_su2_uclr_grad(L, K_eq, op["c_mean"], op["g_b"], op["g_s"], op["k_s"], Kp.ctypes.data_as(dp), ctypes.byref(Up), None)
    ulib.eval_su2_uclr_grad(L, K_eq, op["c_mean"], op["g_b"], op["g_s"], op["k_s"], Km.ctypes.data_as(dp), ctypes.byref(Um), None)
    fd_dir = (Up.value - Um.value) / (2.0 * eps_fd)
    an_dir = float(np.sum(gU0 * dK_dir))
    uclr_grad_fd_err = float(abs(fd_dir - an_dir) / max(abs(an_dir), 1e-30))

    # Lambert norm check & exact flying-probe tangent vs centered nonlinear FD on small scaled bowl
    ax_l, ay_l = 0.08 * rng_g1.standard_normal((L, L, L)), 0.08 * rng_g1.standard_normal((L, L, L))
    bx_l, by_l = 0.08 * rng_g1.standard_normal((L, L, L)), 0.08 * rng_g1.standard_normal((L, L, L))
    SA_l, SB_l = uv_to_bilayer_spins(ax_l, ay_l, by_l, bx_l)
    lambert_norm_err = float(max(
        np.max(np.abs(np.linalg.norm(SA_l, axis=-1) - 1.0)),
        np.max(np.abs(np.linalg.norm(SB_l, axis=-1) - 1.0)),
    ))
    Kx_t, Ky_t, Kz_t, Ss_t = [np.ascontiguousarray(a, dtype=np.float64) for a in embed_bowl(mlib, ref_star_bowl["K_sc_phys"], K_eq, NX_FLY, NY_FLY, NZ_FLY, R_CUT)]
    pkt_bi_t = build_bilayer_flying_packet(KX_BI_NULL, 0.0, TWIN_BI_NULL[0], b=IMPACT_B)
    pkt_bi_mt = build_bilayer_flying_packet(KX_BI_MASS, D_MASS_BI, TWIN_BI_MASS[0], b=IMPACT_B)
    pkt_cub_t = build_cubic_afm_flying_packet(KX_CUB_NULL, 0.0, TWIN_CUB_NULL[0], b=IMPACT_B)
    pkt_cub_mt = build_cubic_afm_flying_packet(KX_CUB_MASS, D_MASS_CUBIC, TWIN_CUB_MASS[0], b=IMPACT_B)
    ep_t = 0.25
    Kx_tp = np.ascontiguousarray(1.0 + ep_t * (Kx_t - 1.0))
    Ky_tp = np.ascontiguousarray(1.0 + ep_t * (Ky_t - 1.0))
    Kz_tp = np.ascontiguousarray(1.0 + ep_t * (Kz_t - 1.0))
    Ss_tp = np.ascontiguousarray(1.0 + ep_t * (Ss_t - 1.0))
    Kx_tm = np.ascontiguousarray(1.0 - ep_t * (Kx_t - 1.0))
    Ky_tm = np.ascontiguousarray(1.0 - ep_t * (Ky_t - 1.0))
    Kz_tm = np.ascontiguousarray(1.0 - ep_t * (Kz_t - 1.0))
    Ss_tm = np.ascontiguousarray(1.0 - ep_t * (Ss_t - 1.0))
    with ThreadPoolExecutor(max_workers=min(max_workers, 8)) as ex:
        f_rbp = ex.submit(_run_bilayer_one, slib, pkt_bi_t, Kx_tp, Ky_tp, Kz_tp, Ss_tp, 0, DT_BI, TWIN_BI_NULL[1], 0, True)
        f_rbm = ex.submit(_run_bilayer_one, slib, pkt_bi_t, Kx_tm, Ky_tm, Kz_tm, Ss_tm, 0, DT_BI, TWIN_BI_NULL[1], 0, False)
        f_rbmp = ex.submit(_run_bilayer_one, slib, pkt_bi_mt, Kx_tp, Ky_tp, Kz_tp, Ss_tp, 0, DT_BI, TWIN_BI_MASS[1], 0, True)
        f_rbmm = ex.submit(_run_bilayer_one, slib, pkt_bi_mt, Kx_tm, Ky_tm, Kz_tm, Ss_tm, 0, DT_BI, TWIN_BI_MASS[1], 0, False)
        f_rcp = ex.submit(_run_cubic_one, slib, pkt_cub_t, Kx_tp, Ky_tp, Kz_tp, Ss_tp, DT_CUB, TWIN_CUB_NULL[1])
        f_rcm = ex.submit(_run_cubic_one, slib, pkt_cub_t, Kx_tm, Ky_tm, Kz_tm, Ss_tm, DT_CUB, TWIN_CUB_NULL[1])
        f_rcmp = ex.submit(_run_cubic_one, slib, pkt_cub_mt, Kx_tp, Ky_tp, Kz_tp, Ss_tp, DT_CUB, TWIN_CUB_MASS[1])
        f_rcmm = ex.submit(_run_cubic_one, slib, pkt_cub_mt, Kx_tm, Ky_tm, Kz_tm, Ss_tm, DT_CUB, TWIN_CUB_MASS[1])
        rb_p, rb_m = f_rbp.result(), f_rbm.result()
        rbm_p, rbm_m = f_rbmp.result(), f_rbmm.result()
        rc_p, rc_m = f_rcp.result(), f_rcm.result()
        rcm_p, rcm_m = f_rcmp.result(), f_rcmm.result()
    bilayer_tangent_fd_err = float(abs(0.5 * (rb_p["deflect_nl"] - rb_m["deflect_nl"]) - rb_p["deflect_tan"]) / max(abs(rb_p["deflect_tan"]), 1e-30))
    bilayer_mass_tangent_fd_err = float(abs(0.5 * (rbm_p["deflect_nl"] - rbm_m["deflect_nl"]) - rbm_p["deflect_tan"]) / max(abs(rbm_p["deflect_tan"]), 1e-30))
    cubic_tangent_fd_err = float(abs(0.5 * (rc_p["deflect_nl"] - rc_m["deflect_nl"]) - rc_p["deflect_tan"]) / max(abs(rc_p["deflect_tan"]), 1e-30))
    cubic_mass_tangent_fd_err = float(abs(0.5 * (rcm_p["deflect_nl"] - rcm_m["deflect_nl"]) - rcm_p["deflect_tan"]) / max(abs(rcm_p["deflect_tan"]), 1e-30))

    # Y4 exact 1-site y-translation equivariance (reshape (2, L, L, L, 3) -> roll y axis=2!)
    SA_t, SB_t = twobody_pairs["equal_comp"]["SA"], twobody_pairs["equal_comp"]["SB"]
    SA_sh = np.ascontiguousarray(np.roll(SA_t.reshape(2, L, L, L, 3), 1, axis=2).reshape(2 * L, L, L, 3))
    SB_sh = np.ascontiguousarray(np.roll(SB_t.reshape(2, L, L, L, 3), 1, axis=2).reshape(2 * L, L, L, 3))
    K_t0 = np.full((3, L, L, L), K_eq, dtype=np.float64)
    Pi_t0 = np.zeros_like(K_t0)
    Dz_t = twobody_pairs["equal_comp"]["Dz"]
    ser_a = np.zeros((3, 18), dtype=np.float64)
    ser_b = np.zeros((3, 18), dtype=np.float64)
    SA_e1, SB_e1, K_e1, Pi_e1 = [np.empty_like(a) for a in (SA_t, SB_t, K_t0, Pi_t0)]
    SA_e2, SB_e2, K_e2, Pi_e2 = [np.empty_like(a) for a in (SA_sh, SB_sh, K_t0, Pi_t0)]
    ulib.run_su2_closed_y4_3d(
        L, 2, K_eq, op["c_mean"], op["g_b"], op["g_s"], op["k_s"], op["m_K"],
        J_PAR, J_PERP, Dz_t.ctypes.data_as(dp), SA_t.ctypes.data_as(dp), SB_t.ctypes.data_as(dp),
        K_t0.ctypes.data_as(dp), Pi_t0.ctypes.data_as(dp), None, TB_Y_A, TB_Y_B, TB_DT, 2, 1,
        ser_a.ctypes.data_as(dp), SA_e1.ctypes.data_as(dp), SB_e1.ctypes.data_as(dp),
        K_e1.ctypes.data_as(dp), Pi_e1.ctypes.data_as(dp),
    )
    ulib.run_su2_closed_y4_3d(
        L, 2, K_eq, op["c_mean"], op["g_b"], op["g_s"], op["k_s"], op["m_K"],
        J_PAR, J_PERP, Dz_t.ctypes.data_as(dp), SA_sh.ctypes.data_as(dp), SB_sh.ctypes.data_as(dp),
        K_t0.ctypes.data_as(dp), Pi_t0.ctypes.data_as(dp), None, TB_Y_A + 1.0, TB_Y_B + 1.0, TB_DT, 2, 1,
        ser_b.ctypes.data_as(dp), SA_e2.ctypes.data_as(dp), SB_e2.ctypes.data_as(dp),
        K_e2.ctypes.data_as(dp), Pi_e2.ctypes.data_as(dp),
    )
    y4_trans_equiv = float(max(
        np.max(np.abs(np.roll(SA_e1.reshape(2, L, L, L, 3), 1, axis=2) - SA_e2.reshape(2, L, L, L, 3))),
        np.max(np.abs(np.roll(SB_e1.reshape(2, L, L, L, 3), 1, axis=2) - SB_e2.reshape(2, L, L, L, 3))),
        np.max(np.abs(np.roll(K_e1, 1, axis=2) - K_e2)),
        np.max(np.abs(np.roll(Pi_e1, 1, axis=2) - Pi_e2)),
    ))
    # Continuous Pdot vs central time FD on dynamically evolved nonzero-momentum + nonzero-(dK, Pi) state!
    p_fwd_nx, p_fwd_my = build_su2_h8_pulse_fields(L, Dz=D_MASS_BI)["fwd"]
    SA_p0, SB_p0 = uv_to_bilayer_spins(p_fwd_nx, np.zeros_like(p_fwd_nx), p_fwd_my, -p_fwd_nx)
    y_p = np.arange(L, dtype=np.float64)
    K_p0 = np.ascontiguousarray(
        K_eq + 0.02 * np.sin(2.0 * math.pi * y_p / float(L) + 0.5)[None, None, :, None] * np.ones((3, L, L, L))
    )
    SA_p1, SB_p1, K_p1, Pi_p1 = [np.empty_like(a) for a in (SA_p0, SB_p0, K_p0, Pi_t0)]
    Dz_1 = np.array([D_MASS_BI], dtype=np.float64)
    ser_w = np.zeros((4, 18), dtype=np.float64)
    ulib.run_su2_closed_y4_3d(
        L, 1, K_eq, op["c_mean"], op["g_b"], op["g_s"], op["k_s"], op["m_K"],
        J_PAR, J_PERP, Dz_1.ctypes.data_as(dp), SA_p0.ctypes.data_as(dp), SB_p0.ctypes.data_as(dp),
        K_p0.ctypes.data_as(dp), Pi_t0.ctypes.data_as(dp), None, 0.0, 0.0, TB_DT, 3, 1,
        ser_w.ctypes.data_as(dp), SA_p1.ctypes.data_as(dp), SB_p1.ctypes.data_as(dp),
        K_p1.ctypes.data_as(dp), Pi_p1.ctypes.data_as(dp),
    )
    Pt, Pds, Pdb, Pdt = [ctypes.c_double() for _ in range(4)]
    ulib.eval_su2_closed_Pdot_residual(
        L, 1, K_eq, op["c_mean"], op["g_b"], op["g_s"], op["k_s"], op["m_K"],
        J_PAR, J_PERP, Dz_1.ctypes.data_as(dp), SA_p1.ctypes.data_as(dp), SB_p1.ctypes.data_as(dp),
        K_p1.ctypes.data_as(dp), Pi_p1.ctypes.data_as(dp),
        ctypes.byref(Pt), ctypes.byref(Pds), ctypes.byref(Pdb), ctypes.byref(Pdt),
    )
    h_p = 1e-4
    ser_p = np.zeros((2, 18), dtype=np.float64)
    ser_m = np.zeros((2, 18), dtype=np.float64)
    ulib.run_su2_closed_y4_3d(
        L, 1, K_eq, op["c_mean"], op["g_b"], op["g_s"], op["k_s"], op["m_K"],
        J_PAR, J_PERP, Dz_1.ctypes.data_as(dp), SA_p1.ctypes.data_as(dp), SB_p1.ctypes.data_as(dp),
        K_p1.ctypes.data_as(dp), Pi_p1.ctypes.data_as(dp), None, 0.0, 0.0, h_p, 1, 1,
        ser_p.ctypes.data_as(dp), None, None, None, None,
    )
    ulib.run_su2_closed_y4_3d(
        L, 1, K_eq, op["c_mean"], op["g_b"], op["g_s"], op["k_s"], op["m_K"],
        J_PAR, J_PERP, Dz_1.ctypes.data_as(dp), SA_p1.ctypes.data_as(dp), SB_p1.ctypes.data_as(dp),
        K_p1.ctypes.data_as(dp), Pi_p1.ctypes.data_as(dp), None, 0.0, 0.0, -h_p, 1, 1,
        ser_m.ctypes.data_as(dp), None, None, None, None,
    )
    pdot_spin_fd = float((ser_p[1, 2] - ser_m[1, 2]) / (2.0 * h_p))
    pdot_bond_fd = float((ser_p[1, 4] - ser_m[1, 4]) / (2.0 * h_p))
    pdot_fd_err = float(
        (abs(pdot_spin_fd - Pds.value) + abs(pdot_bond_fd - Pdb.value))
        / max(abs(Pds.value) + abs(Pdb.value), 1e-30)
    )

    # ---- G3: Uniform bilayer + cubic AFM dispersion & opposite quartic sign ----
    g3_disp = run_g3_uniform_dispersion_suite(slib)
    # Add uniform cubic AFM stiffness slope check (s_lo=0.98 vs s_hi=1.02 at kx=2*pi/16, exact slope=1.0)
    L_c3 = 16
    xs_c3 = np.arange(L_c3, dtype=np.float64)
    Xc3, Yc3, Zc3 = np.meshgrid(xs_c3, xs_c3, xs_c3, indexing="ij")
    eta_c3 = np.where(((Xc3.astype(int) + Yc3.astype(int) + Zc3.astype(int)) % 2) == 0, 1.0, -1.0)
    kx_c3 = 2.0 * math.pi / float(L_c3)
    kap2_c3 = 4.0 * math.sin(0.5 * kx_c3) ** 2

    def _cub_omega_s(s_val: float) -> float:
        Ac = J_CUBIC * s_val * kap2_c3
        Bc = (12.0 - kap2_c3) * J_CUBIC * s_val
        om_ex = math.sqrt(Ac * Bc)
        amp = 1e-4
        sx0 = eta_c3 * amp * np.cos(kx_c3 * Xc3)
        sy0 = np.zeros_like(sx0)
        sz0 = eta_c3 * np.sqrt(np.maximum(1.0 - sx0 * sx0, 0.0))
        S0 = np.ascontiguousarray(np.stack([sx0, sy0, sz0], axis=-1), dtype=np.float64)
        Ks = np.full((L_c3, L_c3, L_c3), s_val, dtype=np.float64)
        T = 4.0 * (2.0 * math.pi / om_ex)
        dt_c = 0.01
        nst = int(round(T / dt_c))
        S_e = np.empty_like(S0)
        H0, He, Hd, ne, Px0, dPy = [ctypes.c_double() for _ in range(6)]
        slib.run_spin_cubic_afm_fly(
            L_c3, L_c3, L_c3, S0.ctypes.data_as(dp), Ks.ctypes.data_as(dp), Ks.ctypes.data_as(dp), Ks.ctypes.data_as(dp),
            J_CUBIC, 0.0, 1, 0.0, dt_c, nst, None, L_c3 // 2, None, None, None,
            ctypes.byref(H0), ctypes.byref(He), ctypes.byref(Hd), ctypes.byref(ne),
            ctypes.byref(Px0), ctypes.byref(dPy), S_e.ctypes.data_as(dp),
        )
        nx_e = float(np.mean(eta_c3 * S_e[..., 0] * np.cos(kx_c3 * Xc3)) * 2.0)
        my_e = float(np.mean(S_e[..., 1] * np.cos(kx_c3 * Xc3)) * 2.0)
        dphi = math.atan2(-(Bc / om_ex) * my_e, nx_e)
        return float((4.0 * 2.0 * math.pi + dphi) / (nst * dt_c))

    cub_slope_num = math.log(_cub_omega_s(1.02) / _cub_omega_s(0.98)) / math.log(1.02 / 0.98)
    cub_slope_err = abs(cub_slope_num - 1.0)
    g3_disp["cubic_slope_row"] = {
        "k_use": kx_c3,
        "slope_num": float(cub_slope_num),
        "slope_an": 1.0,
        "abs_err": float(cub_slope_err),
    }
    g3_disp["max_slope_err"] = float(max(float(g3_disp["max_slope_err"]), cub_slope_err))

    # ---- G4: Independent directional FD of g_e (Skyrmion H_0, H_K4, live rad/clk) & 0.5x linearity ----
    rng_g4 = np.random.default_rng(0xCB0804)
    dK_g4 = rng_g4.standard_normal((3, L, L, L))
    dK_g4 /= float(np.max(np.abs(dK_g4)))
    K_base_g4 = np.ascontiguousarray(K_eq + 0.01 * rng_g4.standard_normal((3, L, L, L)))
    src_base = compute_skyrmion_sources_for_Keq(ulib, sky_ref, K_eq, E_target=ACT_E0, K3_dm=K_base_g4)
    eps_g4 = 1e-5
    src_p = compute_skyrmion_sources_for_Keq(ulib, sky_ref, K_eq, E_target=ACT_E0, eps_override=src_base["eps_coup"],
                                             K3_dm=np.ascontiguousarray(K_base_g4 + eps_g4 * dK_g4))
    src_m = compute_skyrmion_sources_for_Keq(ulib, sky_ref, K_eq, E_target=ACT_E0, eps_override=src_base["eps_coup"],
                                             K3_dm=np.ascontiguousarray(K_base_g4 - eps_g4 * dK_g4))
    fd_h0 = (src_p["H0"] - src_m["H0"]) / (2.0 * eps_g4)
    an_h0 = float(np.sum(src_base["g_phys"] * dK_g4))
    fd_hk4 = (src_p["HK4"] - src_m["HK4"]) / (2.0 * eps_g4)
    an_hk4 = float(np.sum(src_base["g_k4"] * dK_g4))
    sky_g_fd_err = float(abs(fd_h0 - an_h0) / max(abs(an_h0), 1e-30))
    k4_g_fd_err = float(abs(fd_hk4 - an_hk4) / max(abs(an_hk4), 1e-30))
    src_uni = compute_skyrmion_sources_for_Keq(ulib, sky_ref, K_eq, E_target=ACT_E0)
    k4_equal_energy_err = float(abs(src_uni["HK4"] - src_uni["H0"]) / max(abs(src_uni["H0"]), 1e-30))

    # Directional FD check on live Spin(3) radiation & evolved resting clock g_e (Astra P1 #2!)
    spin_fd_errs = {}
    for sname, src_key, Dz_s in (("rad", "rad", 0.0), ("clk", "rest", D_MASS_BI)):
        sa_s = np.ascontiguousarray(spin_srcs[src_key][0].copy())
        sb_s = np.ascontiguousarray(spin_srcs[src_key][1].copy())
        if sname == "clk":
            # Evolve resting clock 10 steps so E_perp & g_e are genuinely nonzero!
            ulib.step_su2_bilayer_uniform(L, sa_s.ctypes.data_as(dp), sb_s.ctypes.data_as(dp), J_PAR, J_PERP, Dz_s, 0.04, 10)
        g_sp = np.zeros((3, L, L, L), dtype=np.float64)
        E_sp0, E_spp, E_spm = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
        ulib.eval_su2_bilayer_g_and_E(
            L, K_base_g4.ctypes.data_as(dp), K_eq, sa_s.ctypes.data_as(dp), sb_s.ctypes.data_as(dp),
            J_PAR, J_PERP, Dz_s, g_sp.ctypes.data_as(dp), ctypes.byref(E_sp0),
        )
        ulib.eval_su2_bilayer_g_and_E(
            L, np.ascontiguousarray(K_base_g4 + eps_g4 * dK_g4).ctypes.data_as(dp), K_eq,
            sa_s.ctypes.data_as(dp), sb_s.ctypes.data_as(dp), J_PAR, J_PERP, Dz_s, None, ctypes.byref(E_spp),
        )
        ulib.eval_su2_bilayer_g_and_E(
            L, np.ascontiguousarray(K_base_g4 - eps_g4 * dK_g4).ctypes.data_as(dp), K_eq,
            sa_s.ctypes.data_as(dp), sb_s.ctypes.data_as(dp), J_PAR, J_PERP, Dz_s, None, ctypes.byref(E_spm),
        )
        fd_s = (E_spp.value - E_spm.value) / (2.0 * eps_g4)
        an_s = float(np.sum(g_sp * dK_g4))
        spin_fd_errs[sname] = float(abs(fd_s - an_s) / max(abs(an_s), 1e-30))

    # 0.5x E_0 active Tolman linearity on SU(2) (CRN-paired with fb_off subtraction, parallel!)
    with ThreadPoolExecutor(max_workers=min(max_workers, 3)) as ex:
        f_s1 = ex.submit(_run_su2_bowl_from_g3, ulib, mlib, op, src_uni["g_phys"], stage_id, 1, 10, BOWL_SCHED, L)
        f_sh = ex.submit(_run_su2_bowl_from_g3, ulib, mlib, op, 0.5 * src_uni["g_phys"], stage_id, 1, 10, BOWL_SCHED, L)
        f_s0 = ex.submit(_run_su2_bowl_from_g3, ulib, mlib, op, None, stage_id, 1, 10, BOWL_SCHED, L)
        b_sky_1, b_sky_half, b_sky_off = f_s1.result(), f_sh.result(), f_s0.result()
    half_E0_ratio = float((b_sky_half["dK_tot"] - b_sky_off["dK_tot"]) / max(b_sky_1["dK_tot"] - b_sky_off["dK_tot"], 1e-30))
    half_E0_rel_err = float(abs(half_E0_ratio - 0.5) / 0.5)
    g4_aux_slice = {
        "n_calls": int(sum(bw["slice_diag"]["n_calls"] for bw in (b_sky_1, b_sky_half, b_sky_off))),
        "n_bad_bracket": int(sum(bw["slice_diag"]["n_bad_bracket"] for bw in (b_sky_1, b_sky_half, b_sky_off))),
        "n_iter_cap": int(sum(bw["slice_diag"]["n_iter_cap"] for bw in (b_sky_1, b_sky_half, b_sky_off))),
        "max_root_err": float(max(bw["slice_diag"]["max_root_err"] for bw in (b_sky_1, b_sky_half, b_sky_off))),
    }

    # ---- G5: Matched 8-seed 3-arm (+ Arm D feedback-on) live continuing-CLR SU(2) ensemble + anti-bowl + half-dt ----
    pkt_bi_g5 = build_bilayer_flying_packet(KX_BI_NULL, 0.0, TWIN_BI_NULL[0], b=IMPACT_B)
    pkt_cub_g5 = build_cubic_afm_flying_packet(KX_CUB_NULL, 0.0, TWIN_CUB_NULL[0], b=IMPACT_B)
    g_star_L = _make_point_star_g3_dirmajor(L, H_BOWL)
    nst_bi = int(round((TWIN_BI_NULL[1] - pkt_bi_g5["t0"]) / DT_BI))

    def _run_g5_seed(s_idx: int) -> np.ndarray:
        k0_s, k1_s = make_cb08_philox_key(stage_id, 1, sub_id=20 + s_idx)
        dg = np.zeros(24, dtype=np.float64)
        ulib.run_su2_live_passage_3arm(
            L, NX_FLY, NY_FLY, NZ_FLY, op["beta_eq"], K_eq, op["c_mean"], g_star_L.ctypes.data_as(dp), R_CUT,
            pkt_bi_g5["SA0"].ctypes.data_as(dp), pkt_bi_g5["SB0"].ctypes.data_as(dp),
            J_PAR, J_PERP, 0.0, DT_BI, nst_bi, 10, 200, 4, 2, 1.8, k0_s, k1_s, dg.ctypes.data_as(dp),
        )
        return dg

    with ThreadPoolExecutor(max_workers=min(max_workers, 8)) as ex:
        g5_rows = list(ex.map(_run_g5_seed, range(8)))

    A_l = [float(d[0]) for d in g5_rows]
    B_l = [float(d[1]) for d in g5_rows]
    C_l = [float(d[2]) for d in g5_rows]
    D_l = [float(d[3]) for d in g5_rows]
    mA, mB, mC, mD = float(np.mean(A_l)), float(np.mean(B_l)), float(np.mean(C_l)), float(np.mean(D_l))

    # Anti-bowl sign flip & half-dt convergence on ref_star_bowl (parallel!)
    Kx_s, Ky_s, Kz_s, Ss_s = embed_bowl(mlib, ref_star_bowl["K_sc_phys"], K_eq, NX_FLY, NY_FLY, NZ_FLY, R_CUT)
    Kx_s, Ky_s, Kz_s, Ss_s = [np.ascontiguousarray(a, dtype=np.float64) for a in (Kx_s, Ky_s, Kz_s, Ss_s)]
    K_anti = 2.0 * K_eq - ref_star_bowl["K_sc_phys"]
    Kx_a, Ky_a, Kz_a, Ss_a = embed_bowl(mlib, K_anti, K_eq, NX_FLY, NY_FLY, NZ_FLY, R_CUT)
    Kx_a, Ky_a, Kz_a, Ss_a = [np.ascontiguousarray(a, dtype=np.float64) for a in (Kx_a, Ky_a, Kz_a, Ss_a)]
    with ThreadPoolExecutor(max_workers=min(max_workers, 5)) as ex:
        f_bp = ex.submit(_run_bilayer_one, slib, pkt_bi_g5, Kx_s, Ky_s, Kz_s, Ss_s, 0, DT_BI, TWIN_BI_NULL[1], 0, False)
        f_bn = ex.submit(_run_bilayer_one, slib, pkt_bi_g5, Kx_a, Ky_a, Kz_a, Ss_a, 0, DT_BI, TWIN_BI_NULL[1], 0, False)
        f_bh = ex.submit(_run_bilayer_one, slib, pkt_bi_g5, Kx_s, Ky_s, Kz_s, Ss_s, 0, 0.5 * DT_BI, TWIN_BI_NULL[1], 0, False)
        f_cp = ex.submit(_run_cubic_one, slib, pkt_cub_g5, Kx_s, Ky_s, Kz_s, Ss_s, DT_CUB, TWIN_CUB_NULL[1])
        f_ch = ex.submit(_run_cubic_one, slib, pkt_cub_g5, Kx_s, Ky_s, Kz_s, Ss_s, 0.5 * DT_CUB, TWIN_CUB_NULL[1])
        bi_pos, bi_neg, bi_hdt, cub_pos, cub_hdt = f_bp.result(), f_bn.result(), f_bh.result(), f_cp.result(), f_ch.result()

    g5_res = {
        "n_live_seeds": 8,
        "defl_live_A_seeds": A_l,
        "defl_frozen_avg_C_seeds": C_l,
        "mean_live_A": mA,
        "mean_replay_B": mB,
        "mean_frozen_avg_C": mC,
        "mean_live_fb_on_D": mD,
        "max_replay_rel_err": float(max(float(d[4]) for d in g5_rows)),
        "ens_live_vs_frozen_avg_rel_err": float(abs(mA - mC) / max(abs(mC), 1e-30)),
        "per_seed_scatter_rel": float(np.std(np.array(A_l) - np.array(C_l), ddof=1) / max(abs(mC), 1e-30)),
        "ens_fb_on_vs_off_rel_err": float(abs(mD - mA) / max(abs(mA), 1e-30)),
        "mean_W_signed_rel_A": float(np.mean([float(d[7]) for d in g5_rows])),
        "max_W_abs_rel_A": float(max(float(d[8]) for d in g5_rows)),
        "max_dH_step_A": float(max(float(d[9]) for d in g5_rows)),
        "max_dH_rel_frozen_C": float(max(float(d[10]) for d in g5_rows)),
        "min_K_live": float(min(float(d[11]) for d in g5_rows)),
        "max_step_live": float(max(float(d[12]) for d in g5_rows)),
        "norm_err_live": float(max(float(d[13]) for d in g5_rows)),
        "jump_err_fb_on_D": float(max(float(d[14]) for d in g5_rows)),
        "min_K_fb_on_D": float(min(float(d[15]) for d in g5_rows)),
        "slice_bad_bracket": int(sum(int(d[16]) for d in g5_rows)),
        "slice_max_root_err": float(max(float(d[17]) for d in g5_rows)),
        "slice_iter_cap": int(sum(int(d[20]) for d in g5_rows)),
        "slice_n_calls": int(sum(int(d[21]) for d in g5_rows)),
        "anti_bowl_ratio": float(bi_neg["deflect_nl"] / max(bi_pos["deflect_nl"], 1e-30)),
        "bilayer_half_dt_rel_err": float(abs(bi_hdt["deflect_nl"] - bi_pos["deflect_nl"]) / max(abs(bi_pos["deflect_nl"]), 1e-30)),
        "cubic_half_dt_rel_err": float(abs(cub_hdt["deflect_nl"] - cub_pos["deflect_nl"]) / max(abs(cub_pos["deflect_nl"]), 1e-30)),
    }

    # ---- G6: 3-mesh topology + fixed-volume continuum refinement + non-spherical (parallel!) ----
    a_ref = 0.75
    with ThreadPoolExecutor(max_workers=min(max_workers, 3)) as ex:
        f_fv = ex.submit(build_canonical_skyrmion, ulib, 32, SKY_E4, SKY_M2, SKY_R0, 0.0, 2600, 0.0035, K_eq)
        f_ct = ex.submit(build_canonical_skyrmion, ulib, 32, SKY_E4 / (a_ref ** 2), SKY_M2 * (a_ref ** 2), SKY_R0 / a_ref, 0.0, 3200, 0.0022, K_eq)
        f_as = ex.submit(build_canonical_skyrmion, ulib, 24, SKY_E4, SKY_M2, SKY_R0, 0.15, 2800, 0.0035, K_eq)
        sky_L32_fv, sky_L32_cont, sky_asym = f_fv.result(), f_ct.result(), f_as.result()
    asym_E_rel_err = float(abs(sky_asym["E_tot"] - sky_ref["E_tot"]) / max(sky_ref["E_tot"], 1e-30))

    # True alternating two-way mutual co-relaxation: q^(0) -> g^(0) -> K^(1) -> q^(1) -> g^(1) -> K^(2) -> q^(2)
    eps_fixed = ACT_E0 / sky_ref["E_tot"]
    src0 = compute_skyrmion_sources_for_Keq(ulib, sky_ref, K_eq, eps_override=eps_fixed)
    bowl_it1 = _run_su2_bowl_from_g3(ulib, mlib, op, src0["g_phys"], stage_id, 1, sub_id=30, L=L)
    K1_dm = np.ascontiguousarray(np.transpose(bowl_it1["K_mean"], (3, 0, 1, 2)))
    q1 = build_canonical_skyrmion(ulib, L=L, e4=SKY_E4, m2=SKY_M2, R0=SKY_R0, n_steps=1000, dt=0.0030,
                                  K_eq=K_eq, K3_dm=K1_dm, q_init=sky_ref["q"])
    src1 = compute_skyrmion_sources_for_Keq(ulib, q1, K_eq, eps_override=eps_fixed, K3_dm=K1_dm)
    bowl_it2 = _run_su2_bowl_from_g3(ulib, mlib, op, src1["g_phys"], stage_id, 1, sub_id=30, L=L)
    K2_dm = np.ascontiguousarray(np.transpose(bowl_it2["K_mean"], (3, 0, 1, 2)))
    q2 = build_canonical_skyrmion(ulib, L=L, e4=SKY_E4, m2=SKY_M2, R0=SKY_R0, n_steps=1000, dt=0.0030,
                                  K_eq=K_eq, K3_dm=K2_dm, q_init=q1["q"])
    src2 = compute_skyrmion_sources_for_Keq(ulib, q2, K_eq, eps_override=eps_fixed, K3_dm=K2_dm)

    pkt_b7 = build_bilayer_flying_packet(KX_BI_NULL, 0.0, TWIN_BI_NULL[0], b=SKY_IMPACT_B)
    Kx1, Ky1, Kz1, Ss1 = [np.ascontiguousarray(a, dtype=np.float64) for a in embed_bowl(mlib, bowl_it1["K_sc_phys"], K_eq, NX_FLY, NY_FLY, NZ_FLY, R_CUT)]
    Kx2, Ky2, Kz2, Ss2 = [np.ascontiguousarray(a, dtype=np.float64) for a in embed_bowl(mlib, bowl_it2["K_sc_phys"], K_eq, NX_FLY, NY_FLY, NZ_FLY, R_CUT)]
    d_it1 = _run_bilayer_one(slib, pkt_b7, Kx1, Ky1, Kz1, Ss1, 0, DT_BI, TWIN_BI_NULL[1], run_tangent=False)["deflect_nl"]
    d_it2 = _run_bilayer_one(slib, pkt_b7, Kx2, Ky2, Kz2, Ss2, 0, DT_BI, TWIN_BI_NULL[1], run_tangent=False)["deflect_nl"]

    corelax_res = {
        "eps_fixed": float(eps_fixed),
        "H0_flat": float(src0["H0"]),
        "H0_it1": float(src1["H0"]),
        "H0_it2": float(src2["H0"]),
        "binding_shift_dE": float(src2["H0"] - src0["H0"]),
        "binding_shift_rel": float((src2["H0"] - src0["H0"]) / max(src0["H0"], 1e-30)),
        "E_step12_rel_diff": float(abs(src2["H0"] - src1["H0"]) / max(src1["H0"], 1e-30)),
        "dK_tot_it1": float(bowl_it1["dK_tot"]),
        "dK_tot_it2": float(bowl_it2["dK_tot"]),
        "dK_step12_rel_diff": float(abs(bowl_it2["dK_tot"] - bowl_it1["dK_tot"]) / max(abs(bowl_it1["dK_tot"]), 1e-30)),
        "defl_b7_it1": float(d_it1),
        "defl_b7_it2": float(d_it2),
        "defl_step12_rel_diff": float(abs(d_it2 - d_it1) / max(abs(d_it1), 1e-30)),
        "max_proj_grad_it2": float(q2["max_proj_grad"]),
        "com_norm_it2": float(q2["com_norm"]),
        "B_t1_it2": q2["B_t1_diags"],
        "B_t2_it2": q2["B_t2_diags"],
        "min_adm_it2": float(q2["min_adm"]),
    }

    # 4-way matched Skyrmion source decomposition at b = 7.0 (bond-midpoint radius r_mid <= 5.0 vs > 5.0 + matched point star)
    g_full = src0["g_phys"].copy()
    g_core = np.zeros_like(g_full)
    g_tail = np.zeros_like(g_full)
    half_L = 0.5 * float(L)
    for x in range(L):
        dx = float(x if x <= L // 2 else x - L)
        for y in range(L):
            dy = float(y if y <= L // 2 else y - L)
            for z in range(L):
                dz = float(z if z <= L // 2 else z - L)
                for mu in range(3):
                    mx = dx + (0.5 if mu == 0 else 0.0)
                    my = dy + (0.5 if mu == 1 else 0.0)
                    mz = dz + (0.5 if mu == 2 else 0.0)
                    if mx > half_L: mx -= L
                    if mx < -half_L: mx += L
                    if my > half_L: my -= L
                    if my < -half_L: my += L
                    if mz > half_L: mz -= L
                    if mz < -half_L: mz += L
                    rmid = math.sqrt(mx * mx + my * my + mz * mz)
                    if rmid <= SKY_CORE_RCUT:
                        g_core[mu, x, y, z] = g_full[mu, x, y, z]
                    else:
                        g_tail[mu, x, y, z] = g_full[mu, x, y, z]
    g_star_eq = _make_point_star_g3_dirmajor(L, float(np.sum(g_full) / 6.0))

    def _run_decomp_one(gsrc: np.ndarray) -> dict[str, Any]:
        bw = _run_su2_bowl_from_g3(ulib, mlib, op, gsrc, stage_id, 1, sub_id=31, L=L)
        Kxd, Kyd, Kzd, Ssd = [np.ascontiguousarray(a, dtype=np.float64) for a in embed_bowl(mlib, bw["K_sc_phys"], K_eq, NX_FLY, NY_FLY, NZ_FLY, R_CUT)]
        dl = _run_bilayer_one(slib, pkt_b7, Kxd, Kyd, Kzd, Ssd, 0, DT_BI, TWIN_BI_NULL[1], run_tangent=False)["deflect_nl"]
        df = _run_bilayer_one(slib, pkt_b7, Kxd, Kyd, Kzd, Ssd, 1, DT_BI, TWIN_BI_NULL[1], run_tangent=False)["deflect_nl"]
        db = _run_bilayer_one(slib, pkt_b7, Kxd, Kyd, Kzd, Ssd, 2, DT_BI, TWIN_BI_NULL[1], run_tangent=False)["deflect_nl"]
        return {
            "g_sum": float(np.sum(gsrc)),
            "dK_tot": float(bw["dK_tot"]),
            "defl_liv": float(dl),
            "defl_frz": float(df),
            "defl_bor": float(db),
            "liv_over_frz": float(dl / df) if abs(df) > 1e-30 else 0.0,
            "slice_diag": bw["slice_diag"],
        }

    with ThreadPoolExecutor(max_workers=min(max_workers, 4)) as ex:
        f_dec = {
            dname: ex.submit(_run_decomp_one, gsrc)
            for dname, gsrc in (("full", g_full), ("core_rmid_le_5", g_core), ("tail_rmid_gt_5", g_tail), ("matched_point_star", g_star_eq))
        }
        decomp = {dname: fut.result() for dname, fut in f_dec.items()}
    g6_slice_list = [bowl_it1["slice_diag"], bowl_it2["slice_diag"]] + [
        decomp[dname].pop("slice_diag") for dname in ("full", "core_rmid_le_5", "tail_rmid_gt_5", "matched_point_star")
    ]
    g6_aux_slice = {
        "n_calls": int(sum(sd["n_calls"] for sd in g6_slice_list)),
        "n_bad_bracket": int(sum(sd["n_bad_bracket"] for sd in g6_slice_list)),
        "n_iter_cap": int(sum(sd["n_iter_cap"] for sd in g6_slice_list)),
        "max_root_err": float(max(sd["max_root_err"] for sd in g6_slice_list)),
    }
    sup_res_dK = float(abs((decomp["core_rmid_le_5"]["dK_tot"] + decomp["tail_rmid_gt_5"]["dK_tot"]) - decomp["full"]["dK_tot"]) / max(abs(decomp["full"]["dK_tot"]), 1e-30))
    sup_res_defl = float(abs((decomp["core_rmid_le_5"]["defl_liv"] + decomp["tail_rmid_gt_5"]["defl_liv"]) - decomp["full"]["defl_liv"]) / max(abs(decomp["full"]["defl_liv"]), 1e-30))
    decomp["superposition_dK_rel_err"] = sup_res_dK
    decomp["superposition_defl_rel_err"] = sup_res_defl
    decomp["core_share_of_defl"] = float(decomp["core_rmid_le_5"]["defl_liv"] / max(abs(decomp["full"]["defl_liv"]), 1e-30))
    decomp["tail_share_of_defl"] = float(decomp["tail_rmid_gt_5"]["defl_liv"] / max(abs(decomp["full"]["defl_liv"]), 1e-30))

    # Embedding taper & box-size sensitivity on ref_sky_bowl:
    #   (1) R_CUT = 10.5 vs 11.5 (strictly inside L/2 = 12 native half-width) on 96x48x48
    #   (2) 112x56x56 vs 96x48x48 box at R_CUT = 11.5
    #   (3) R_CUT = 13.5 vs 11.5 on 112x56x56 (corners of [-12, 11]^3 cube, clipped to |dx|,|dy|,|dz| < L/2 = 12)
    Kx_r115, Ky_r115, Kz_r115, Ss_r115 = [np.ascontiguousarray(a, dtype=np.float64) for a in embed_bowl(mlib, ref_sky_bowl["K_sc_phys"], K_eq, NX_FLY, NY_FLY, NZ_FLY, 11.5)]
    Kx_r105, Ky_r105, Kz_r105, Ss_r105 = [np.ascontiguousarray(a, dtype=np.float64) for a in embed_bowl(mlib, ref_sky_bowl["K_sc_phys"], K_eq, NX_FLY, NY_FLY, NZ_FLY, 10.5)]
    pkt_b7_big = build_bilayer_flying_packet(KX_BI_NULL, 0.0, TWIN_BI_NULL[0], b=SKY_IMPACT_B, Nx=112, Ny=56, Nz=56)
    Kx_big, Ky_big, Kz_big, Ss_big = [np.ascontiguousarray(a, dtype=np.float64) for a in embed_bowl(mlib, ref_sky_bowl["K_sc_phys"], K_eq, 112, 56, 56, 11.5)]
    Kx_b135, Ky_b135, Kz_b135, Ss_b135 = [np.ascontiguousarray(a, dtype=np.float64) for a in embed_bowl(mlib, ref_sky_bowl["K_sc_phys"], K_eq, 112, 56, 56, 13.5)]
    with ThreadPoolExecutor(max_workers=min(max_workers, 4)) as ex:
        f_115 = ex.submit(_run_bilayer_one, slib, pkt_b7, Kx_r115, Ky_r115, Kz_r115, Ss_r115, 0, DT_BI, TWIN_BI_NULL[1], 0, False)
        f_105 = ex.submit(_run_bilayer_one, slib, pkt_b7, Kx_r105, Ky_r105, Kz_r105, Ss_r105, 0, DT_BI, TWIN_BI_NULL[1], 0, False)
        f_big = ex.submit(_run_bilayer_one, slib, pkt_b7_big, Kx_big, Ky_big, Kz_big, Ss_big, 0, DT_BI, TWIN_BI_NULL[1], 0, False)
        f_135 = ex.submit(_run_bilayer_one, slib, pkt_b7_big, Kx_b135, Ky_b135, Kz_b135, Ss_b135, 0, DT_BI, TWIN_BI_NULL[1], 0, False)
        d_r115 = f_115.result()["deflect_nl"]
        d_r105 = f_105.result()["deflect_nl"]
        d_big = f_big.result()["deflect_nl"]
        d_b135 = f_135.result()["deflect_nl"]
    taper_sens = {
        "defl_R115_96": float(d_r115),
        "defl_R105_96": float(d_r105),
        "defl_R115_112": float(d_big),
        "defl_R135_112": float(d_b135),
        "taper_105_vs_115_rel": float(abs(d_r105 - d_r115) / max(abs(d_r115), 1e-30)),
        "box_112_vs_96_rel": float(abs(d_big - d_r115) / max(abs(d_r115), 1e-30)),
        "taper_135_vs_115_big_rel": float(abs(d_b135 - d_big) / max(abs(d_big), 1e-30)),
    }

    # ---- G7: 4-arm conformal mechanism diagnostic on the Skyrmion bowl at b = 7.0 ----
    pkt_sc_b7 = build_scalar_4arm_packet(KX_BI_NULL, TWIN_BI_NULL[0], b=SKY_IMPACT_B)
    a_s = np.power(Ss_r115, -0.5)
    # Exact conformal transform w_e = K_e * sqrt(s_i * s_j) and V_i = (1/a_i) sum_j w_ij (a_j - a_i)
    wx = Kx_r115 * np.sqrt(Ss_r115 * np.roll(Ss_r115, -1, axis=0))
    wy = Ky_r115 * np.sqrt(Ss_r115 * np.roll(Ss_r115, -1, axis=1))
    wz = Kz_r115 * np.sqrt(Ss_r115 * np.roll(Ss_r115, -1, axis=2))
    Vi = (
        wx * (np.roll(a_s, -1, axis=0) - a_s) + np.roll(wx, 1, axis=0) * (np.roll(a_s, 1, axis=0) - a_s)
        + wy * (np.roll(a_s, -1, axis=1) - a_s) + np.roll(wy, 1, axis=1) * (np.roll(a_s, 1, axis=1) - a_s)
        + wz * (np.roll(a_s, -1, axis=2) - a_s) + np.roll(wz, 1, axis=2) * (np.roll(a_s, 1, axis=2) - a_s)
    ) / a_s
    ones_f = np.ones_like(Kx_r115)
    zeros_f = np.zeros_like(Kx_r115)
    x0_f, y0_f = NX_FLY // 2, NY_FLY // 2
    pl_f = (ctypes.c_int * 3)(x0_f - 13, x0_f + 12, x0_f + 18)
    nst_sc = int(round((TWIN_BI_NULL[1] - pkt_sc_b7["t0"]) / DT_BI))
    arms_sky = {}
    for aname, M_a, Kx_a_, Ky_a_, Kz_a_, V_a, q0_a, p0_a in (
        ("arm0_weighted", Ss_r115, Kx_r115, Ky_r115, Kz_r115, zeros_f, pkt_sc_b7["q0"], pkt_sc_b7["p0"]),
        ("arm1_conformal_exact", ones_f, wx, wy, wz, Vi, np.ascontiguousarray(a_s * pkt_sc_b7["q0"]), np.ascontiguousarray(pkt_sc_b7["p0"] / a_s)),
        ("arm2_minkg_plus_Vi", ones_f, Kx_r115, Ky_r115, Kz_r115, Vi, pkt_sc_b7["q0"], pkt_sc_b7["p0"]),
        ("arm3_minkg", ones_f, Kx_r115, Ky_r115, Kz_r115, zeros_f, pkt_sc_b7["q0"], pkt_sc_b7["p0"]),
    ):
        Sc, STc, SYc = [(ctypes.c_double * 3)() for _ in range(3)]
        H0c, Hec, Px0c, dPyc = [ctypes.c_double() for _ in range(4)]
        slib.run_scalar_4arm_fly(
            NX_FLY, NY_FLY, NZ_FLY, q0_a.ctypes.data_as(dp), p0_a.ctypes.data_as(dp),
            np.ascontiguousarray(M_a).ctypes.data_as(dp), np.ascontiguousarray(Kx_a_).ctypes.data_as(dp),
            np.ascontiguousarray(Ky_a_).ctypes.data_as(dp), np.ascontiguousarray(Kz_a_).ctypes.data_as(dp),
            np.ascontiguousarray(V_a).ctypes.data_as(dp), pkt_sc_b7["t0"], DT_BI, nst_sc, pl_f, y0_f,
            Sc, STc, SYc, ctypes.byref(H0c), ctypes.byref(Hec), ctypes.byref(Px0c), ctypes.byref(dPyc),
        )
        arms_sky[aname] = float(-dPyc.value / Px0c.value)
    conformal_sky_err = float(abs(arms_sky["arm1_conformal_exact"] - arms_sky["arm0_weighted"]) / max(abs(arms_sky["arm0_weighted"]), 1e-30))
    arms_sky["arm1_vs_arm0_rel_err"] = conformal_sky_err
    arms_sky["arm0_over_arm3"] = float(arms_sky["arm0_weighted"] / max(abs(arms_sky["arm3_minkg"]), 1e-30))

    # ---- G8 & G9: Closed SU(2) Y4 order-4 step-halving, time reversal, +12-site shift, single-packet zero-drift, Nyquist aliasing ----
    eq_p = twobody_pairs["equal_comp"]
    r_dt = _run_su2_closed_pair(ulib, op, eq_p, dt=TB_DT, n_steps=40, order4=1, return_end=True)
    r_dt2 = _run_su2_closed_pair(ulib, op, eq_p, dt=0.5 * TB_DT, n_steps=80, order4=1, return_end=False)
    order4_gain = float(r_dt["max_rel_dH"] / max(r_dt2["max_rel_dH"], 1e-30))

    # Time reversal
    SA_f, SB_f, K_f, Pi_f = r_dt["end_state"]
    ser_rev = np.zeros((41, 18), dtype=np.float64)
    SA_r, SB_r, K_r, Pi_r = [np.empty_like(a) for a in (SA_f, SB_f, K_f, Pi_f)]
    ulib.run_su2_closed_y4_3d(
        L, 2, K_eq, op["c_mean"], op["g_b"], op["g_s"], op["k_s"], op["m_K"],
        J_PAR, J_PERP, eq_p["Dz"].ctypes.data_as(dp),
        SA_f.ctypes.data_as(dp), SB_f.ctypes.data_as(dp), K_f.ctypes.data_as(dp), Pi_f.ctypes.data_as(dp),
        None, TB_Y_A, TB_Y_B, -TB_DT, 40, 1, ser_rev.ctypes.data_as(dp),
        SA_r.ctypes.data_as(dp), SB_r.ctypes.data_as(dp), K_r.ctypes.data_as(dp), Pi_r.ctypes.data_as(dp),
    )
    time_rev_err = float(max(
        np.max(np.abs(SA_r - eq_p["SA"])), np.max(np.abs(SB_r - eq_p["SB"])),
        np.max(np.abs(K_r - K_eq)), np.max(np.abs(Pi_r)),
    ))

    # +12-site periodic y-translation invariance on full production t=5.0 H7 trajectory
    eq_p_sh = {
        "SA": np.ascontiguousarray(np.roll(eq_p["SA"].reshape(2, L, L, L, 3), 12, axis=2).reshape(2 * L, L, L, 3)),
        "SB": np.ascontiguousarray(np.roll(eq_p["SB"].reshape(2, L, L, L, 3), 12, axis=2).reshape(2 * L, L, L, 3)),
        "Dz": eq_p["Dz"],
        "overlap": eq_p["overlap"],
    }
    r_full = _run_su2_closed_pair(ulib, op, eq_p, dt=TB_DT, n_steps=TB_STEPS, order4=1)
    r_full_sh = _run_su2_closed_pair(ulib, op, eq_p_sh, dt=TB_DT, n_steps=TB_STEPS, order4=1,
                                     yA_ref=(TB_Y_A + 12.0) % L, yB_ref=(TB_Y_B + 12.0) % L)
    shift12_dy_err = float(max(abs(r_full_sh["dyA_pos"] - r_full["dyA_pos"]), abs(r_full_sh["dyB_pos"] - r_full["dyB_pos"])))
    shift12_ratio_err = float(abs(r_full_sh["recoil_ratio_pos"] - r_full["recoil_ratio_pos"]))

    # Isolated single-packet zero-drift
    SA_iso = np.ascontiguousarray(eq_p["SA"][:1])
    SB_iso = np.ascontiguousarray(eq_p["SB"][:1])
    K0_iso = np.full((3, L, L, L), K_eq, dtype=np.float64)
    Pi0_iso = np.zeros_like(K0_iso)
    ser_iso = np.zeros((TB_STEPS + 1, 18), dtype=np.float64)
    ulib.run_su2_closed_y4_3d(
        L, 1, K_eq, op["c_mean"], op["g_b"], op["g_s"], op["k_s"], op["m_K"],
        J_PAR, J_PERP, np.array([eq_p["Dz"][0]], dtype=np.float64).ctypes.data_as(dp),
        SA_iso.ctypes.data_as(dp), SB_iso.ctypes.data_as(dp), K0_iso.ctypes.data_as(dp), Pi0_iso.ctypes.data_as(dp),
        None, TB_Y_A, TB_Y_B, TB_DT, TB_STEPS, 1, ser_iso.ctypes.data_as(dp), None, None, None, None,
    )
    iso_P_drift = float(np.max(np.abs(ser_iso[:, 2])))

    # Positive Nyquist-aliasing fixture (G9): reflection-asymmetric, momentum-carrying high-k wave
    # -> genuinely resolved dP_mat >> 1e-5, nyq > 1e-2, degraded closure < 20x!
    y_idx = np.arange(L, dtype=np.float64)
    k5 = 2.0 * math.pi * 5.0 / float(L)
    k7 = 2.0 * math.pi * 7.0 / float(L)
    nx_a = (0.08 * ((-1.0) ** y_idx + 0.6 * np.cos(k5 * y_idx) + 0.5 * np.sin(k7 * y_idx)))[None, :, None] * np.ones((L, L, L))
    ny_a = (0.05 * (0.4 * np.cos(k7 * y_idx)))[None, :, None] * np.ones((L, L, L))
    my_a = (0.04 * (0.6 * np.sin(k5 * y_idx) - 0.5 * np.cos(k7 * y_idx) + 0.3 * ((-1.0) ** y_idx)))[None, :, None] * np.ones((L, L, L))
    SA_nyq, SB_nyq = uv_to_bilayer_spins(nx_a, ny_a + my_a, -ny_a + my_a, -nx_a)
    ser_nyq = np.zeros((41, 18), dtype=np.float64)
    ulib.run_su2_closed_y4_3d(
        L, 1, K_eq, op["c_mean"], op["g_b"], op["g_s"], op["k_s"], op["m_K"],
        J_PAR, J_PERP, np.array([D_MASS_BI], dtype=np.float64).ctypes.data_as(dp),
        SA_nyq.ctypes.data_as(dp), SB_nyq.ctypes.data_as(dp), K0_iso.ctypes.data_as(dp), Pi0_iso.ctypes.data_as(dp),
        None, 0.0, 0.0, TB_DT, 40, 1, ser_nyq.ctypes.data_as(dp), None, None, None, None,
    )
    P_nyq_mat = ser_nyq[:, 2]
    P_nyq_tot = ser_nyq[:, 2] + ser_nyq[:, 4]
    nyq_max_dP_mat = float(np.max(np.abs(P_nyq_mat - P_nyq_mat[0])))
    nyq_max_dP_tot = float(np.max(np.abs(P_nyq_tot - P_nyq_tot[0])))
    nyq_alias_gain = float(nyq_max_dP_mat / max(nyq_max_dP_tot, 1e-30))
    nyq_alias_occ = float(np.max(ser_nyq[:, 14]))

    return {
        "g1_primitives": {
            "bessel_max_err": float(bessel_max_err),
            "slice_moments": slice_moments,
            "slice_max_z": float(slice_max_z),
            "slice_bad_bracket_tot": int(slice_bad_tot),
            "slice_iter_cap_tot": int(slice_cap_tot),
            "slice_max_root_err": float(slice_max_rerr),
            "uclr_grad_fd_err": uclr_grad_fd_err,
            "lambert_norm_err": lambert_norm_err,
            "bilayer_tangent_fd_err": bilayer_tangent_fd_err,
            "bilayer_mass_tangent_fd_err": bilayer_mass_tangent_fd_err,
            "cubic_tangent_fd_err": cubic_tangent_fd_err,
            "cubic_mass_tangent_fd_err": cubic_mass_tangent_fd_err,
            "y4_1site_trans_equiv": y4_trans_equiv,
            "pdot_fd_err": pdot_fd_err,
        },
        "g3_dispersion": g3_disp,
        "g4_active_ctrl": {
            "sky_g_dir_fd_err": sky_g_fd_err,
            "k4_g_dir_fd_err": k4_g_fd_err,
            "rad_g_dir_fd_err": spin_fd_errs["rad"],
            "clk_g_dir_fd_err": spin_fd_errs["clk"],
            "k4_equal_energy_rel_err": k4_equal_energy_err,
            "half_E0_ratio": half_E0_ratio,
            "half_E0_rel_err": half_E0_rel_err,
            "aux_slice_diag": g4_aux_slice,
        },
        "g5_live_passage": g5_res,
        "g6_skyrmion": {
            "mesh_L24_a100": {k: v for k, v in sky_ref.items() if k != "q"},
            "mesh_L32_a100_fv": {k: v for k, v in sky_L32_fv.items() if k != "q"},
            "mesh_L32_a075_cont": {k: v for k, v in sky_L32_cont.items() if k != "q"},
            "cont_vir_shrink_ratio": float(abs(sky_L32_cont["act_0"] - 0.5) / max(abs(sky_ref["act_0"] - 0.5), 1e-30)),
            "asym_E_rel_err": asym_E_rel_err,
            "asym_B_t1": sky_asym["B_t1_diags"],
            "asym_min_adm": float(sky_asym["min_adm"]),
            "two_way_corelax": corelax_res,
            "source_decomposition_b7": decomp,
            "taper_and_box_sensitivity": taper_sens,
            "aux_slice_diag": g6_aux_slice,
        },
        "g7_conformal_skyrmion": arms_sky,
        "g8_closed_y4": {
            "order4_step_halving_gain": order4_gain,
            "time_reversal_err": time_rev_err,
            "shift12_dy_err": shift12_dy_err,
            "shift12_ratio_err": shift12_ratio_err,
            "isolated_single_P_drift": iso_P_drift,
        },
        "g9_aliasing_fixture": {
            "max_dP_mat": nyq_max_dP_mat,
            "max_dP_tot": nyq_max_dP_tot,
            "nyq_occ": nyq_alias_occ,
            "closure_gain": nyq_alias_gain,
        },
    }
