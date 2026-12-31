"""CB-007 physical controls, operating-point calibration, living bowls, microscopic Spin(3)
bilayer & single staggered cubic AFM flying probes, staggered Yukawa ruler & rest clocks,
unpinned active Spin(3) Tolman sources, 4-arm conformal graph rescaling, 1D wall & 3D LP-094
living Skyrmion suites, and closed Rodrigues-Yoshida-4 two-flavor / coherent / thermal bath runs.

Disjoint Philox-4x32-10 namespace: `0xCB07` (strictly disjoint from CB-001..CB-006B).
"""
from __future__ import annotations

import ctypes
import math
from typing import Any

import numpy as np

from metric_calib import (
    L_BOX,
    T_FAR,
    T_HI,
    T_LO,
    T_NEAR,
    CALIB_BRACKET_MEAS,
    CALIB_BRACKET_STRIDE,
    CALIB_BRACKET_SUBCHAINS,
    CALIB_BRACKET_THERM,
    CALIB_FAR_MEAS,
    CALIB_FAR_STRIDE,
    CALIB_FAR_SUBCHAINS,
    CALIB_FAR_THERM,
    CALIB_NEAR_MEAS,
    CALIB_NEAR_OR,
    CALIB_NEAR_STRIDE,
    CALIB_NEAR_SUBCHAINS,
    CALIB_NEAR_THERM,
    FIT_D_MAX,
    VAL_D_MAX,
    VAL_D_MIN,
    _fourier_geometry,
    extract_shell_profile,
    invert_F_eq,
    make_star_mask,
    mp_F_and_derivs,
    solve_uclr_static_response,
)
from metric_engine import embed_bowl, project_scalar_canonical, site_mean_3d
from spin_engine import make_cb07_philox_key, uv_to_bilayer_spins

# ---------------------------------------------------------------------------
# Locked CB-007 physical & numerical constants
# ---------------------------------------------------------------------------
N_BLOCKS = 16
H_BOWL = 0.001
BOWL_SCHED = dict(n_therm0=120, n_epochs=800, n_discard=400, sweeps_per_ep=6, n_or=2, eta_dt=2.0)

# Microscopic Spin(3) bilayer parameters (c_0 = sqrt(2 * J_par * J_perp) = 1.0)
J_PAR = 1.0 / 11.0
J_PERP = 5.5
D_MASS_BI = 0.22               # D / P = 0.04 => exact gamma_D = 1 + D^2/(2 P(P+D)) = 1.00076923
D_MASS_HI = 2.20               # D / P = 0.40 => exact gamma_D = 1.05714286 (G3 dispersion sweep)
D_RULER = 0.09 * J_PAR         # D_r / J_par = 0.09 => long-wavelength staggered Yukawa ruler
D_CLK = 0.022                  # D_clk / P = 0.004 => rest-clock slope P/(2P+D) = 0.499002

# Single staggered 3D cubic AFM parameters (ZERO bilayer, ZERO dimer parameter, c_0 = 1.0)
J_CUBIC = 1.0 / math.sqrt(12.0)
D_MASS_CUBIC = 0.14            # D_c / (6 J_c) = 0.08083

# Flying-probe box & wavepacket geometry (even dimensions for cubic stride-2 sublattice FFT)
NX_FLY, NY_FLY, NZ_FLY = 96, 48, 48
R_CUT = 11.5
IMPACT_B = 3.4
Z_NODE_OFFSET = 3.2
SIGMA_X = 5.0
SIGMA_W = 2.0
AMP_SPIN = 2e-4
PLANES_REL = (-13, 12, 18)

DT_BI = 0.08
KX_BI_NULL = 1.10
TWIN_BI_NULL = (-24.0, 32.0)   # 700 steps
KX_BI_MASS = 1.06
TWIN_BI_MASS = (-40.0, 52.0)   # 1150 steps

DT_CUB = 0.04
KX_CUB_NULL = 0.80
TWIN_CUB_NULL = (-28.0, 38.0)  # 1650 steps
KX_CUB_MASS = 0.75
TWIN_CUB_MASS = (-40.0, 52.0)  # 2300 steps

# Unpinned Active Tolman Spin(3) Sources (H5)
ACT_E0 = 0.012
ACT_THERM0 = 60
ACT_EQ_EP = 60
ACT_PROD_EP = 60
ACT_N_MAT = 20
ACT_DT_MAT = 0.025
ACT_N_SW = 3
ACT_N_OR = 2
ACT_ETA_DT = 0.45

# Pillar IIa (1D wall) & IIb (3D LP-094 living Skyrmion) deterministic suites
WALL_D_Z = 0.0012              # w0 = sqrt(J_PAR / 0.0012) = 8.70 sites (wv >= 6.2 sites at beta=0.7!)
WALL_BETAS = (0.0, 0.3, 0.5, 0.7)
WALL_DT = 0.02
WALL_STEPS = 450

SKY_CMODE = 0                  # Unified u == 1 primary (LP-094)
SKY_R = 6.0
SKY_W2 = 2.0 / 3.0
SKY_E4_RATIO = 12.0
SKY_R_INIT = 3.8
SKY_DT = 0.015

# Pillar III (Closed Rodrigues-Yoshida-4: H7 two-flavor recoil, H8a coherent bath, H8b thermal bath)
TB_SIGMA = 2.20
TB_Y_A = 7.0
TB_Y_B = 17.0
TB_E_A = 0.020
TB_E_B = 0.040
TB_D_EQ = 0.22
TB_MIX_E = 0.020
TB_MIX_D_A = 0.08
TB_MIX_D_B = 0.22
TB_DT = 0.02
TB_STEPS = 250                 # t_end = 5.0

BATH_DT = 0.02
BATH_STEPS = 150               # t_end = 3.0
BATH_PULSE_AMP = 0.06
BATH_COH_E = 0.08
BATH_THERM_T = 2.0e-6
BATH_PULSE_MODES = (3, 4, 5)   # orthogonal to coherent bath |m_y| <= 2 and strictly < L/4 = 6!


# ---------------------------------------------------------------------------
# 1. Disjoint 0xCB07 Per-Block 3D XY + Bessel CLR Calibration & Living Bowls
# ---------------------------------------------------------------------------

def _sample_regime_cb07(
    mlib: ctypes.CDLL,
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
    keep_snaps: bool = False,
) -> tuple[dict[str, Any], np.ndarray | None]:
    dp = ctypes.POINTER(ctypes.c_double)
    c_l, cp_l, vs_l = [], [], []
    ups_arr, c_xyz_arr, j2_arr = [], [], []
    snaps_all = []
    Nb = 3 * L * L * L
    for sc in range(n_sub):
        k0, k1 = make_cb07_philox_key(stage_id, block_id, sub_id=sub_base + sc)
        cm, cp, vs = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
        ux = (ctypes.c_double * 3)()
        cx = (ctypes.c_double * 3)()
        j2 = (ctypes.c_double * 3)()
        sn = np.empty((n_meas, L, L, L, 3), dtype=np.float64) if keep_snaps else None
        mlib.sample_xy_calib_and_helicity(
            L, t_val, n_therm, n_meas, stride, n_or, k0, k1,
            sn.ctypes.data_as(dp) if sn is not None else None,
            ctypes.byref(cm), ctypes.byref(cp), ctypes.byref(vs), ux, cx, j2,
        )
        c_l.append(float(cm.value))
        cp_l.append(float(cp.value))
        vs_l.append(float(vs.value))
        ups_arr.append([float(ux[a]) for a in range(3)])
        c_xyz_arr.append([float(cx[a]) for a in range(3)])
        j2_arr.append([float(j2[a]) for a in range(3)])
        if sn is not None:
            snaps_all.append(sn.reshape(n_meas, Nb))
    c_m = float(np.mean(c_l))
    cp_m = float(np.mean(cp_l))
    K_eq = invert_F_eq(c_m)
    R_eq, F_eq, Fp_eq, Fpp_eq = mp_F_and_derivs(K_eq)
    beta_eq = t_val / K_eq
    ups_dir = np.mean(np.array(ups_arr, dtype=np.float64), axis=0)
    ups_mean = float(np.mean(ups_dir))
    iso_err = float(np.max(np.abs(ups_dir - ups_mean)) / max(abs(ups_mean), 1e-30))
    info = {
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
    }
    sn_cat = np.concatenate(snaps_all, axis=0) if keep_snaps else None
    return info, sn_cat


def calibrate_cb07_block_operating_point(
    mlib: ctypes.CDLL,
    block_id: int,
    stage_id: int = 1,
    L: int = L_BOX,
) -> dict[str, Any]:
    """Disjoint 0xCB07 per-block operating point, 3x3 susceptibility, and calibrated Bessel U_CLR(K)."""
    near, snaps = _sample_regime_cb07(
        mlib, L, T_NEAR, stage_id, block_id, 0,
        CALIB_NEAR_SUBCHAINS, CALIB_NEAR_THERM, CALIB_NEAR_MEAS, CALIB_NEAR_STRIDE, CALIB_NEAR_OR,
        keep_snaps=True,
    )
    lo, _ = _sample_regime_cb07(
        mlib, L, T_LO, stage_id, block_id, 32,
        CALIB_BRACKET_SUBCHAINS, CALIB_BRACKET_THERM, CALIB_BRACKET_MEAS, CALIB_BRACKET_STRIDE, CALIB_NEAR_OR,
    )
    hi, _ = _sample_regime_cb07(
        mlib, L, T_HI, stage_id, block_id, 48,
        CALIB_BRACKET_SUBCHAINS, CALIB_BRACKET_THERM, CALIB_BRACKET_MEAS, CALIB_BRACKET_STRIDE, CALIB_NEAR_OR,
    )
    far, _ = _sample_regime_cb07(
        mlib, L, T_FAR, stage_id, block_id, 64,
        CALIB_FAR_SUBCHAINS, CALIB_FAR_THERM, CALIB_FAR_MEAS, CALIB_FAR_STRIDE, CALIB_NEAR_OR,
    )
    # 3x3 bond-alignment susceptibility Hessian fit matching CB-006 exact Fourier convention
    assert snaps is not None
    N_sn = snaps.shape[0]
    sn5 = snaps.reshape(N_sn, L, L, L, 3)
    sn5 = sn5 - np.mean(sn5, axis=(0, 1, 2, 3), keepdims=True)
    D_lat, w_vec, w_norm2, half_phase = _fourier_geometry(L)
    S_acc = np.zeros((L, L, L, 3, 3), dtype=np.complex128)
    for m in range(N_sn):
        fk = np.fft.fftn(sn5[m], axes=(0, 1, 2)) * half_phase
        S_acc += fk[..., :, None] * np.conj(fk[..., None, :])
    beta_eq = near["beta_eq"]
    Fp_near = near["Fp_eq"]
    chi_q = (beta_eq / (float(N_sn) * float(L ** 3))) * np.real(S_acc)
    eye3 = np.eye(3, dtype=np.float64)[None, None, None, :, :]
    D_emp = Fp_near * eye3 - chi_q
    valid_w = (D_lat > 1e-12) & (w_norm2 > 1e-12)
    w_hat = np.zeros_like(w_vec)
    w_hat[valid_w] = w_vec[valid_w] / np.sqrt(w_norm2[valid_w])[:, None]
    Dw = np.einsum("xyzab,xyzb->xyza", D_emp, w_hat)
    D_iso_emp = np.einsum("xyza,xyza->xyz", w_hat, Dw)
    tr_D = D_emp[:, :, :, 0, 0] + D_emp[:, :, :, 1, 1] + D_emp[:, :, :, 2, 2]
    D_aniso_emp = 0.5 * (tr_D - D_iso_emp)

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
    val_rms = float(
        np.sqrt(np.mean((D_iso_mod[val_mask] - D_iso_emp[val_mask]) ** 2))
        / max(np.sqrt(np.mean(D_iso_emp[val_mask] ** 2)), 1e-30)
    )
    near["g_b"] = g_b
    near["g_s"] = g_s
    near["k_s"] = k_s
    near["m_0"] = m_0
    near["kappa_eff"] = kappa_eff
    near["m_K"] = m_K
    near["v_K"] = float(math.sqrt(kappa_eff / m_K))
    near["heldout_iso_rel_rms"] = val_rms
    near["d_ln_ups_d_ln_t"] = float((math.log(hi["ups_over_K_mean"]) - math.log(lo["ups_over_K_mean"])) / (math.log(T_HI) - math.log(T_LO)))
    return {
        "block_id": int(block_id),
        "stage_id": int(stage_id),
        "near": near,
        "lo": lo,
        "hi": hi,
        "far": far,
    }


def prepare_cb07_living_bowl(
    mlib: ctypes.CDLL,
    calib: dict[str, Any],
    stage_id: int = 2,
    h_source: float = H_BOWL,
    L: int = L_BOX,
) -> dict[str, Any]:
    """Generate collapse-free living 3D XY + Bessel CLR bowl on 0xCB07 keys + O_h projection."""
    dp = ctypes.POINTER(ctypes.c_double)
    op = calib["near"]
    K_eq, beta_eq, c_inf = op["K_eq"], op["beta_eq"], op["c_mean"]
    Nb = 3 * L * L * L
    src_mask = make_star_mask(L, h_source)
    K_mean = np.zeros(Nb, dtype=np.float64)
    K_early = np.zeros(Nb, dtype=np.float64)
    K_late = np.zeros(Nb, dtype=np.float64)
    K_final = np.zeros(Nb, dtype=np.float64)
    tail_len = BOWL_SCHED["n_epochs"] - BOWL_SCHED["n_discard"]
    tail_ser = np.zeros(tail_len, dtype=np.float64)
    min_all, min_tail, max_step = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
    k0, k1 = make_cb07_philox_key(stage_id, calib["block_id"], sub_id=0)
    mlib.run_living_3d_sim(
        L, beta_eq, K_eq, c_inf, src_mask.ctypes.data_as(dp),
        BOWL_SCHED["n_therm0"], BOWL_SCHED["n_epochs"], BOWL_SCHED["n_discard"],
        BOWL_SCHED["sweeps_per_ep"], BOWL_SCHED["n_or"], BOWL_SCHED["eta_dt"], k0, k1,
        K_mean.ctypes.data_as(dp), K_early.ctypes.data_as(dp), K_late.ctypes.data_as(dp),
        K_final.ctypes.data_as(dp), ctypes.byref(min_all), ctypes.byref(min_tail),
        ctypes.byref(max_step), tail_ser.ctypes.data_as(dp),
    )
    K_oh = np.zeros(Nb, dtype=np.float64)
    mlib.project_oh_3d(L, K_mean.ctypes.data_as(dp), K_oh.ctypes.data_as(dp))
    K_mean_4 = K_mean.reshape(L, L, L, 3)
    K_oh_4 = K_oh.reshape(L, L, L, 3)
    K_sc_phys = project_scalar_canonical(K_oh_4)
    # Stationarity & anisotropy diagnostics
    d_early_late = float(np.linalg.norm(K_late - K_early) / max(np.linalg.norm(K_mean - K_eq), 1e-30))
    d_aniso = float(np.linalg.norm(K_oh_4 - K_sc_phys) / max(np.linalg.norm(K_oh_4 - K_eq), 1e-30))
    prof = extract_shell_profile(K_sc_phys - K_eq)
    return {
        "block_id": int(calib["block_id"]),
        "K_mean": K_mean_4,
        "K_oh": K_oh_4,
        "K_sc_phys": K_sc_phys,
        "K_final": K_final.reshape(L, L, L, 3),
        "min_K_all": float(min_all.value),
        "min_K_tail": float(min_tail.value),
        "max_step_tail": float(max_step.value),
        "dK_center": float(site_mean_3d(K_sc_phys)[0, 0, 0] - K_eq),
        "dK_total_sum": float(np.sum(K_eq - K_mean)),
        "stationarity_rel": d_early_late,
        "scalar_proj_aniso_rel": d_aniso,
        "shell_profile": prof,
        "tail_series": tail_ser,
    }


# ---------------------------------------------------------------------------
# 2. Pillar I (H1, H2, H3, G3): Microscopic Spin(3) Bilayer & Cubic AFM Probes
# ---------------------------------------------------------------------------

def build_bilayer_flying_packet(
    kx: float,
    D_z: float,
    t0: float,
    Nx: int = NX_FLY,
    Ny: int = NY_FLY,
    Nz: int = NZ_FLY,
    J_par: float = J_PAR,
    J_perp: float = J_PERP,
    amp: float = AMP_SPIN,
    b: float = IMPACT_B,
    bz: float = Z_NODE_OFFSET,
) -> dict[str, Any]:
    """Exact positive-frequency right-moving Spin(3) bilayer wavepacket (SA0, SB0, tangent ax0..by0)."""
    x0, y0, z0 = Nx // 2, Ny // 2, Nz // 2
    xs = (np.arange(Nx) - x0).astype(np.float64)
    ys = (np.arange(Ny) - y0).astype(np.float64)
    zs = (np.arange(Nz) - z0).astype(np.float64)
    gx = np.exp(-0.5 * (xs / SIGMA_X) ** 2) * np.exp(1j * kx * xs)
    gy = np.exp(-0.5 * ((ys - b) / SIGMA_W) ** 2)
    gz = np.exp(-0.5 * ((zs - bz) / SIGMA_W) ** 2) - np.exp(-0.5 * ((zs + bz) / SIGMA_W) ** 2)
    pk = np.fft.fftn(gx[:, None, None] * gy[None, :, None] * gz[None, None, :])
    qx = 2.0 * math.pi * np.fft.fftfreq(Nx)
    qy = 2.0 * math.pi * np.fft.fftfreq(Ny)
    qz = 2.0 * math.pi * np.fft.fftfreq(Nz)
    pk[~((qx > 1e-12) & (qx < math.pi - 1e-12)), :, :] = 0.0
    kap2 = 4.0 * (
        np.sin(0.5 * qx)[:, None, None] ** 2
        + np.sin(0.5 * qy)[None, :, None] ** 2
        + np.sin(0.5 * qz)[None, None, :] ** 2
    )
    A = D_z + J_par * kap2
    B = 2.0 * J_perp + A
    om = np.sqrt(np.maximum(A * B, 0.0))
    ph = np.exp(-1j * om * t0)
    ok = np.abs(pk) > 0.0
    nx = np.real(np.fft.ifftn(np.where(ok, pk * ph, 0.0)))
    my = np.real(np.fft.ifftn(np.where(ok, (-1j * om / np.maximum(B, 1e-15)) * pk * ph, 0.0)))
    sc = amp / max(float(np.max(np.abs(nx))), 1e-30)
    nx *= sc
    my *= sc
    ax0 = np.ascontiguousarray(nx, dtype=np.float64)
    ay0 = np.ascontiguousarray(my, dtype=np.float64)
    bx0 = np.ascontiguousarray(-nx, dtype=np.float64)
    by0 = np.ascontiguousarray(my, dtype=np.float64)
    SA0, SB0 = uv_to_bilayer_spins(ax0, ay0, by0, bx0)
    w = np.abs(pk) ** 2
    w_sum = float(np.sum(w))
    dom_dq = 2.0 * J_par * (J_perp + A) * np.sin(qx)[:, None, None] / np.where(om > 1e-12, om, 1.0)
    vg = float(np.sum(w * np.where(ok, dom_dq, 0.0)) / w_sum)
    om_mean = float(np.sum(w * om) / w_sum)
    return {
        "SA0": SA0, "SB0": SB0,
        "ax0": ax0, "ay0": ay0, "bx0": bx0, "by0": by0,
        "kx": float(kx), "D_z": float(D_z), "t0": float(t0),
        "vg": vg, "omega_mean": om_mean,
    }


def build_cubic_afm_flying_packet(
    kx: float,
    D_c: float,
    t0: float,
    Nx: int = NX_FLY,
    Ny: int = NY_FLY,
    Nz: int = NZ_FLY,
    J_c: float = J_CUBIC,
    amp: float = AMP_SPIN,
    b: float = IMPACT_B,
    bz: float = Z_NODE_OFFSET,
) -> dict[str, Any]:
    """Exact positive-frequency right-moving single staggered cubic AFM packet (dimer-parameter-free)."""
    x0, y0, z0 = Nx // 2, Ny // 2, Nz // 2
    xs = (np.arange(Nx) - x0).astype(np.float64)
    ys = (np.arange(Ny) - y0).astype(np.float64)
    zs = (np.arange(Nz) - z0).astype(np.float64)
    gx = np.exp(-0.5 * (xs / SIGMA_X) ** 2) * np.exp(1j * kx * xs)
    gy = np.exp(-0.5 * ((ys - b) / SIGMA_W) ** 2)
    gz = np.exp(-0.5 * ((zs - bz) / SIGMA_W) ** 2) - np.exp(-0.5 * ((zs + bz) / SIGMA_W) ** 2)
    pk = np.fft.fftn(gx[:, None, None] * gy[None, :, None] * gz[None, None, :])
    qx = 2.0 * math.pi * np.fft.fftfreq(Nx)
    qy = 2.0 * math.pi * np.fft.fftfreq(Ny)
    qz = 2.0 * math.pi * np.fft.fftfreq(Nz)
    pk[~((qx > 1e-12) & (qx < 0.5 * math.pi - 1e-12)), :, :] = 0.0
    kap2 = 4.0 * (
        np.sin(0.5 * qx)[:, None, None] ** 2
        + np.sin(0.5 * qy)[None, :, None] ** 2
        + np.sin(0.5 * qz)[None, None, :] ** 2
    )
    Ac = D_c + J_c * kap2
    Bc = 12.0 * J_c + D_c - J_c * kap2
    om = np.sqrt(np.maximum(Ac * Bc, 0.0))
    ph = np.exp(-1j * om * t0)
    ok = (np.abs(pk) > 0.0) & (Bc > 1e-12)
    nx = np.real(np.fft.ifftn(np.where(ok, pk * ph, 0.0)))
    my = np.real(np.fft.ifftn(np.where(ok, (-1j * om / np.where(ok, Bc, 1.0)) * pk * ph, 0.0)))
    sc = amp / max(float(np.max(np.abs(nx))), 1e-30)
    nx *= sc
    my *= sc
    eta = np.where(((np.arange(Nx)[:, None, None] + np.arange(Ny)[None, :, None] + np.arange(Nz)[None, None, :]) % 2) == 0, 1.0, -1.0)
    sx0 = np.ascontiguousarray(eta * nx, dtype=np.float64)
    sy0 = np.ascontiguousarray(my, dtype=np.float64)
    sz0 = eta * np.sqrt(np.maximum(1.0 - sx0 * sx0 - sy0 * sy0, 0.0))
    S0 = np.ascontiguousarray(np.stack([sx0, sy0, sz0], axis=-1), dtype=np.float64)
    w = np.abs(pk) ** 2
    w_sum = float(np.sum(w))
    dom_dq = 2.0 * J_c * (6.0 * J_c - J_c * kap2) * np.sin(qx)[:, None, None] / np.where(om > 1e-12, om, 1.0)
    vg = float(np.sum(w * np.where(ok, dom_dq, 0.0)) / w_sum)
    om_mean = float(np.sum(w * om) / w_sum)
    return {
        "S0": S0, "sx0": sx0, "sy0": sy0,
        "kx": float(kx), "D_c": float(D_c), "t0": float(t0),
        "vg": vg, "omega_mean": om_mean,
    }


def build_scalar_4arm_packet(
    kx: float = KX_BI_NULL,
    t0: float = TWIN_BI_NULL[0],
    Nx: int = NX_FLY,
    Ny: int = NY_FLY,
    Nz: int = NZ_FLY,
    amp: float = 1e-4,
    b: float = IMPACT_B,
    bz: float = Z_NODE_OFFSET,
) -> dict[str, Any]:
    x0, y0, z0 = Nx // 2, Ny // 2, Nz // 2
    xs = (np.arange(Nx) - x0).astype(np.float64)
    ys = (np.arange(Ny) - y0).astype(np.float64)
    zs = (np.arange(Nz) - z0).astype(np.float64)
    gx = np.exp(-0.5 * (xs / SIGMA_X) ** 2) * np.exp(1j * kx * xs)
    gy = np.exp(-0.5 * ((ys - b) / SIGMA_W) ** 2)
    gz = np.exp(-0.5 * ((zs - bz) / SIGMA_W) ** 2) - np.exp(-0.5 * ((zs + bz) / SIGMA_W) ** 2)
    pk = np.fft.fftn(gx[:, None, None] * gy[None, :, None] * gz[None, None, :])
    qx = 2.0 * math.pi * np.fft.fftfreq(Nx)
    qy = 2.0 * math.pi * np.fft.fftfreq(Ny)
    qz = 2.0 * math.pi * np.fft.fftfreq(Nz)
    pk[~((qx > 1e-12) & (qx < math.pi - 1e-12)), :, :] = 0.0
    kap2 = 4.0 * (
        np.sin(0.5 * qx)[:, None, None] ** 2
        + np.sin(0.5 * qy)[None, :, None] ** 2
        + np.sin(0.5 * qz)[None, None, :] ** 2
    )
    om = np.sqrt(np.maximum(kap2, 0.0))
    ph = np.exp(-1j * om * t0)
    q0 = np.real(np.fft.ifftn(pk * ph))
    p0 = np.real(np.fft.ifftn(-1j * om * pk * ph))
    sc = amp / max(float(np.max(np.abs(q0))), 1e-30)
    return {
        "q0": np.ascontiguousarray(q0 * sc, dtype=np.float64),
        "p0": np.ascontiguousarray(p0 * sc, dtype=np.float64),
        "t0": float(t0),
    }


def build_scalar_cubic_matched_packet(
    kx: float = KX_CUB_NULL,
    t0: float = TWIN_CUB_NULL[0],
    Nx: int = NX_FLY,
    Ny: int = NY_FLY,
    Nz: int = NZ_FLY,
    amp: float = 1e-4,
    b: float = IMPACT_B,
    bz: float = Z_NODE_OFFSET,
) -> dict[str, Any]:
    """Minimal-KG scalar packet wavelength- & support-matched to cubic AFM null (kx=0.80, 0<qx<pi/2, t0=-28)."""
    x0, y0, z0 = Nx // 2, Ny // 2, Nz // 2
    xs = (np.arange(Nx) - x0).astype(np.float64)
    ys = (np.arange(Ny) - y0).astype(np.float64)
    zs = (np.arange(Nz) - z0).astype(np.float64)
    gx = np.exp(-0.5 * (xs / SIGMA_X) ** 2) * np.exp(1j * kx * xs)
    gy = np.exp(-0.5 * ((ys - b) / SIGMA_W) ** 2)
    gz = np.exp(-0.5 * ((zs - bz) / SIGMA_W) ** 2) - np.exp(-0.5 * ((zs + bz) / SIGMA_W) ** 2)
    pk = np.fft.fftn(gx[:, None, None] * gy[None, :, None] * gz[None, None, :])
    qx = 2.0 * math.pi * np.fft.fftfreq(Nx)
    qy = 2.0 * math.pi * np.fft.fftfreq(Ny)
    qz = 2.0 * math.pi * np.fft.fftfreq(Nz)
    pk[~((qx > 1e-12) & (qx < 0.5 * math.pi - 1e-12)), :, :] = 0.0
    kap2 = 4.0 * (
        np.sin(0.5 * qx)[:, None, None] ** 2
        + np.sin(0.5 * qy)[None, :, None] ** 2
        + np.sin(0.5 * qz)[None, None, :] ** 2
    )
    om = np.sqrt(np.maximum(kap2, 0.0))
    ph = np.exp(-1j * om * t0)
    q0 = np.real(np.fft.ifftn(pk * ph))
    p0 = np.real(np.fft.ifftn(-1j * om * pk * ph))
    sc = amp / max(float(np.max(np.abs(q0))), 1e-30)
    return {
        "q0": np.ascontiguousarray(q0 * sc, dtype=np.float64),
        "p0": np.ascontiguousarray(p0 * sc, dtype=np.float64),
        "kx": float(kx),
        "t0": float(t0),
    }


def _run_bilayer_one(
    slib: ctypes.CDLL,
    pkt: dict[str, Any],
    Kx: np.ndarray,
    Ky: np.ndarray,
    Kz: np.ndarray,
    Ss: np.ndarray,
    branch: int,
    dt: float,
    t1: float,
    order4: int = 0,
    run_tangent: bool = True,
) -> dict[str, float]:
    dp = ctypes.POINTER(ctypes.c_double)
    Nx, Ny, Nz = Kx.shape
    x0, y0 = Nx // 2, Ny // 2
    planes = (ctypes.c_int * 3)(x0 + PLANES_REL[0], x0 + PLANES_REL[1], x0 + PLANES_REL[2])
    n_steps = int(round((t1 - pkt["t0"]) / dt))
    S, ST, SY = [(ctypes.c_double * 3)() for _ in range(3)]
    H0, He, Hd, ne, Px0, dPy = [ctypes.c_double() for _ in range(6)]
    slib.run_spin_bilayer_fly(
        Nx, Ny, Nz, pkt["SA0"].ctypes.data_as(dp), pkt["SB0"].ctypes.data_as(dp),
        Kx.ctypes.data_as(dp), Ky.ctypes.data_as(dp), Kz.ctypes.data_as(dp), Ss.ctypes.data_as(dp),
        J_PAR, J_PERP, pkt["D_z"], branch, order4, pkt["t0"], dt, n_steps, planes, y0,
        S, ST, SY, ctypes.byref(H0), ctypes.byref(He), ctypes.byref(Hd), ctypes.byref(ne),
        ctypes.byref(Px0), ctypes.byref(dPy), None, None,
    )
    defl_nl = -float(dPy.value) / max(float(Px0.value), 1e-30)
    defl_tan = 0.0
    if run_tangent:
        Pxt, dPyt = ctypes.c_double(), ctypes.c_double()
        dKx = np.ascontiguousarray(Kx - 1.0)
        dKy = np.ascontiguousarray(Ky - 1.0)
        dKz = np.ascontiguousarray(Kz - 1.0)
        dSs = np.ascontiguousarray(Ss - 1.0)
        slib.run_spin_bilayer_tangent(
            Nx, Ny, Nz, pkt["ax0"].ctypes.data_as(dp), pkt["ay0"].ctypes.data_as(dp),
            pkt["bx0"].ctypes.data_as(dp), pkt["by0"].ctypes.data_as(dp),
            dKx.ctypes.data_as(dp), dKy.ctypes.data_as(dp), dKz.ctypes.data_as(dp), dSs.ctypes.data_as(dp),
            J_PAR, J_PERP, pkt["D_z"], branch, order4, dt, n_steps, ctypes.byref(Pxt), ctypes.byref(dPyt),
        )
        defl_tan = -float(dPyt.value) / max(float(Pxt.value), 1e-30)
    S_en, S_ex = float(S[0]), float(S[1])
    t_trans = (float(ST[1]) / max(S_ex, 1e-30)) - (float(ST[0]) / max(S_en, 1e-30))
    return {
        "deflect_nl": defl_nl,
        "deflect_tan": defl_tan,
        "nl_over_tan": defl_nl / defl_tan if abs(defl_tan) > 1e-18 else 0.0,
        "t_trans": t_trans,
        "S_en": S_en,
        "S_ex": S_ex,
        "S_ratio": S_ex / max(S_en, 1e-30),
        "dH_rel": float(Hd.value),
        "norm_err": float(ne.value),
        "Px0": float(Px0.value),
    }


def _run_cubic_one(
    slib: ctypes.CDLL,
    pkt: dict[str, Any],
    Kx: np.ndarray,
    Ky: np.ndarray,
    Kz: np.ndarray,
    Ss: np.ndarray,
    dt: float,
    t1: float,
    order4: int = 0,
) -> dict[str, float]:
    dp = ctypes.POINTER(ctypes.c_double)
    Nx, Ny, Nz = Kx.shape
    x0, y0 = Nx // 2, Ny // 2
    planes = (ctypes.c_int * 3)(x0 + PLANES_REL[0], x0 + PLANES_REL[1], x0 + PLANES_REL[2])
    n_steps = int(round((t1 - pkt["t0"]) / dt))
    S, ST, SY = [(ctypes.c_double * 3)() for _ in range(3)]
    H0, He, Hd, ne, Px0, dPy = [ctypes.c_double() for _ in range(6)]
    slib.run_spin_cubic_afm_fly(
        Nx, Ny, Nz, pkt["S0"].ctypes.data_as(dp),
        Kx.ctypes.data_as(dp), Ky.ctypes.data_as(dp), Kz.ctypes.data_as(dp),
        J_CUBIC, pkt["D_c"], order4, pkt["t0"], dt, n_steps, planes, y0,
        S, ST, SY, ctypes.byref(H0), ctypes.byref(He), ctypes.byref(Hd), ctypes.byref(ne),
        ctypes.byref(Px0), ctypes.byref(dPy), None,
    )
    Pxt, dPyt = ctypes.c_double(), ctypes.c_double()
    dKx = np.ascontiguousarray(Kx - 1.0)
    dKy = np.ascontiguousarray(Ky - 1.0)
    dKz = np.ascontiguousarray(Kz - 1.0)
    dSs = np.ascontiguousarray(Ss - 1.0)
    slib.run_spin_cubic_afm_tangent(
        Nx, Ny, Nz, pkt["sx0"].ctypes.data_as(dp), pkt["sy0"].ctypes.data_as(dp),
        dKx.ctypes.data_as(dp), dKy.ctypes.data_as(dp), dKz.ctypes.data_as(dp), dSs.ctypes.data_as(dp),
        J_CUBIC, pkt["D_c"], order4, dt, n_steps, ctypes.byref(Pxt), ctypes.byref(dPyt),
    )
    S_en, S_ex = float(S[0]), float(S[1])
    t_trans = (float(ST[1]) / max(S_ex, 1e-30)) - (float(ST[0]) / max(S_en, 1e-30))
    defl_nl = -float(dPy.value) / max(float(Px0.value), 1e-30)
    defl_tan = -float(dPyt.value) / max(float(Pxt.value), 1e-30)
    return {
        "deflect_nl": defl_nl,
        "deflect_tan": defl_tan,
        "nl_over_tan": defl_nl / defl_tan if abs(defl_tan) > 1e-18 else 0.0,
        "t_trans": t_trans,
        "S_en": S_en,
        "S_ex": S_ex,
        "S_ratio": S_ex / max(S_en, 1e-30),
        "dH_rel": float(Hd.value),
        "norm_err": float(ne.value),
        "Px0": float(Px0.value),
    }


def run_flying_and_conformal_block(
    slib: ctypes.CDLL,
    mlib: ctypes.CDLL,
    calib: dict[str, Any],
    bowl: dict[str, Any],
    pkts: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    """Run H1 (bilayer null), H2 (bilayer massive), H3 (cubic AFM null & mass), and H6 (4-arm conformal)."""
    dp = ctypes.POINTER(ctypes.c_double)
    K_eq = calib["near"]["K_eq"]
    Kx, Ky, Kz, Ss = embed_bowl(mlib, bowl["K_sc_phys"], K_eq, NX_FLY, NY_FLY, NZ_FLY, R_CUT)
    Kx = np.ascontiguousarray(Kx, dtype=np.float64)
    Ky = np.ascontiguousarray(Ky, dtype=np.float64)
    Kz = np.ascontiguousarray(Kz, dtype=np.float64)
    Ss = np.ascontiguousarray(Ss, dtype=np.float64)

    # H1: Bilayer null across living (0), frozen-dimer (1), borrowed-dimer (2)
    h1 = {
        bname: _run_bilayer_one(slib, pkts["bi_null"], Kx, Ky, Kz, Ss, br, DT_BI, TWIN_BI_NULL[1], run_tangent=(br == 0))
        for bname, br in (("living", 0), ("frozen", 1), ("borrowed", 2))
    }
    # H2: Bilayer massive (D/P = 0.04) across living (0), frozen (1), borrowed (2)
    h2 = {
        bname: _run_bilayer_one(slib, pkts["bi_mass"], Kx, Ky, Kz, Ss, br, DT_BI, TWIN_BI_MASS[1], run_tangent=(br == 0))
        for bname, br in (("living", 0), ("frozen", 1), ("borrowed", 2))
    }
    # H3: Dimer-parameter-free single staggered cubic AFM (null & massive)
    h3 = {
        "null": _run_cubic_one(slib, pkts["cub_null"], Kx, Ky, Kz, Ss, DT_CUB, TWIN_CUB_NULL[1]),
        "mass": _run_cubic_one(slib, pkts["cub_mass"], Kx, Ky, Kz, Ss, DT_CUB, TWIN_CUB_MASS[1]),
    }

    # H6 (V2c): 4-arm conformal graph rescaling (a_i = s_i^(-1/2))
    sp4 = pkts["scalar_4arm"]
    q0, p0 = sp4["q0"], sp4["p0"]
    ones = np.ones((NX_FLY, NY_FLY, NZ_FLY), dtype=np.float64)
    zeros = np.zeros_like(ones)
    a = 1.0 / np.sqrt(Ss)
    wx = np.ascontiguousarray(Kx / (a * np.roll(a, -1, 0)))
    wy = np.ascontiguousarray(Ky / (a * np.roll(a, -1, 1)))
    wz = np.ascontiguousarray(Kz / (a * np.roll(a, -1, 2)))
    Vs = np.ascontiguousarray((
        wx * (np.roll(a, -1, 0) - a) + np.roll(wx, 1, 0) * (np.roll(a, 1, 0) - a)
        + wy * (np.roll(a, -1, 1) - a) + np.roll(wy, 1, 1) * (np.roll(a, 1, 1) - a)
        + wz * (np.roll(a, -1, 2) - a) + np.roll(wz, 1, 2) * (np.roll(a, 1, 2) - a)
    ) / a)
    x0, y0 = NX_FLY // 2, NY_FLY // 2
    planes = (ctypes.c_int * 3)(x0 + PLANES_REL[0], x0 + PLANES_REL[1], x0 + PLANES_REL[2])
    nst4 = int(round((TWIN_BI_NULL[1] - sp4["t0"]) / DT_BI))
    h6 = {}
    for aname, qa, pa, Mk, Wx, Wy, Wz, Vv in (
        ("arm0_Z_s",    q0, p0, Ss, Kx, Ky, Kz, zeros),
        ("arm1_exact",  np.ascontiguousarray(a * q0), np.ascontiguousarray(p0 / a), ones, wx, wy, wz, Vs),
        ("arm2_min_Vi", q0, p0, ones, Kx, Ky, Kz, Vs),
        ("arm3_min_KG", q0, p0, ones, Kx, Ky, Kz, zeros),
    ):
        S, ST, SY = [(ctypes.c_double * 3)() for _ in range(3)]
        H0, He, Px0, dPy = [ctypes.c_double() for _ in range(4)]
        slib.run_scalar_4arm_fly(
            NX_FLY, NY_FLY, NZ_FLY, qa.ctypes.data_as(dp), pa.ctypes.data_as(dp),
            Mk.ctypes.data_as(dp), Wx.ctypes.data_as(dp), Wy.ctypes.data_as(dp), Wz.ctypes.data_as(dp), Vv.ctypes.data_as(dp),
            sp4["t0"], DT_BI, nst4, planes, y0, S, ST, SY, ctypes.byref(H0), ctypes.byref(He), ctypes.byref(Px0), ctypes.byref(dPy),
        )
        h6[aname] = {
            "deflect": -float(dPy.value) / max(float(Px0.value), 1e-30),
            "dH_rel": abs(float(He.value - H0.value)) / max(abs(float(H0.value)), 1e-30),
        }
    # H3 matched minimal-KG scalar comparator (exact same kx=0.80, 0<qx<pi/2, dt=DT_CUB, TWIN_CUB_NULL)
    spc = pkts["scalar_cubic_matched"]
    nst_cm = int(round((TWIN_CUB_NULL[1] - spc["t0"]) / DT_CUB))
    S_c, ST_c, SY_c = [(ctypes.c_double * 3)() for _ in range(3)]
    H0_c, He_c, Px0_c, dPy_c = [ctypes.c_double() for _ in range(4)]
    slib.run_scalar_4arm_fly(
        NX_FLY, NY_FLY, NZ_FLY, spc["q0"].ctypes.data_as(dp), spc["p0"].ctypes.data_as(dp),
        ones.ctypes.data_as(dp), Kx.ctypes.data_as(dp), Ky.ctypes.data_as(dp), Kz.ctypes.data_as(dp), zeros.ctypes.data_as(dp),
        spc["t0"], DT_CUB, nst_cm, planes, y0, S_c, ST_c, SY_c,
        ctypes.byref(H0_c), ctypes.byref(He_c), ctypes.byref(Px0_c), ctypes.byref(dPy_c),
    )
    arm3_matched = -float(dPy_c.value) / max(float(Px0_c.value), 1e-30)
    h3["arm3_matched"] = {
        "deflect": arm3_matched,
        "dH_rel": abs(float(He_c.value - H0_c.value)) / max(abs(float(H0_c.value)), 1e-30),
    }

    arm0 = h6["arm0_Z_s"]["deflect"]
    arm1 = h6["arm1_exact"]["deflect"]
    arm2 = h6["arm2_min_Vi"]["deflect"]
    arm3 = h6["arm3_min_KG"]["deflect"]
    h6["arm1_vs_arm0_rel_err"] = abs(arm1 - arm0) / max(abs(arm0), 1e-30)
    h6["arm0_over_arm3"] = arm0 / max(arm3, 1e-30)
    h6["arm2_over_arm3"] = arm2 / max(arm3, 1e-30)
    h6["vi_restore_frac"] = (arm2 - arm3) / max(arm0 - arm3, 1e-30)
    return {
        "h1": h1,
        "h2": h2,
        "h3": h3,
        "h6": h6,
        "h1_liv_over_frz": h1["living"]["deflect_nl"] / max(h1["frozen"]["deflect_nl"], 1e-30),
        "h1_liv_over_bor": h1["living"]["deflect_nl"] / max(abs(h1["borrowed"]["deflect_nl"]), 1e-30),
        "h2_mass_over_null": h2["living"]["deflect_nl"] / max(h1["living"]["deflect_nl"], 1e-30),
        "h3_null_over_matched": h3["null"]["deflect_nl"] / max(arm3_matched, 1e-30),
        "h3_null_over_arm3_diag": h3["null"]["deflect_nl"] / max(arm3, 1e-30),
        "h3_mass_over_null": h3["mass"]["deflect_nl"] / max(h3["null"]["deflect_nl"], 1e-30),
    }


# ---------------------------------------------------------------------------
# 3. H4: Microscopic Staggered Static Yukawa Ruler & Local Rest Clock Closure
# ---------------------------------------------------------------------------

def _measure_yukawa_ruler(
    mlib: ctypes.CDLL,
    L: int,
    Kx: np.ndarray,
    Ky: np.ndarray,
    Kz: np.ndarray,
    Meff: np.ndarray,
    mu2: float,
) -> tuple[float, float]:
    """Solve (-div(K grad) + Meff * mu2) G = delta(x=0) planar source and extract exact periodic cosh kappa."""
    dp = ctypes.POINTER(ctypes.c_double)
    rhs = np.zeros((L, L, L), dtype=np.float64)
    rhs[0, :, :] = 1.0
    sol = np.zeros_like(rhs)
    rel_res = ctypes.c_double()
    iters = ctypes.c_int()
    mlib.solve_yukawa_3d_cg(
        L, Kx.ctypes.data_as(dp), Ky.ctypes.data_as(dp), Kz.ctypes.data_as(dp),
        Meff.ctypes.data_as(dp), mu2, rhs.ctypes.data_as(dp), 4000, 1e-13,
        sol.ctypes.data_as(dp), ctypes.byref(rel_res), ctypes.byref(iters),
    )
    G1 = np.mean(sol, axis=(1, 2))
    kaps = [math.acosh(max(1.0, (G1[x - 1] + G1[x + 1]) / (2.0 * G1[x]))) for x in range(2, L // 2 - 2)]
    return float(np.mean(kaps)), float(rel_res.value)


def _measure_rest_clock_omega(slib: ctypes.CDLL, s_val: float, D_clk: float = D_CLK) -> float:
    """Measure microscopic Spin(3) bilayer k=0 rest-clock precession frequency at uniform stiffness s_val."""
    dp = ctypes.POINTER(ctypes.c_double)
    L = 4
    amp = 1e-4
    ax0 = np.full((L, L, L), amp, dtype=np.float64)
    ay0 = np.zeros((L, L, L), dtype=np.float64)
    SA0, SB0 = uv_to_bilayer_spins(ax0, ay0, ay0, -ax0)
    Ks = np.full((L, L, L), s_val, dtype=np.float64)
    om_est = math.sqrt(D_clk * (2.0 * J_PERP * s_val + D_clk))
    # Integrate exactly 6 full oscillation periods and extract unwrapped phase frequency from SA_end, SB_end
    T_end = 6.0 * (2.0 * math.pi / om_est)
    dt = 0.02
    n_steps = int(round(T_end / dt))
    T_act = n_steps * dt
    SA_end = np.empty_like(SA0)
    SB_end = np.empty_like(SB0)
    H0, He, Hd, ne, Px0, dPy = [ctypes.c_double() for _ in range(6)]
    slib.run_spin_bilayer_fly(
        L, L, L, SA0.ctypes.data_as(dp), SB0.ctypes.data_as(dp),
        Ks.ctypes.data_as(dp), Ks.ctypes.data_as(dp), Ks.ctypes.data_as(dp), Ks.ctypes.data_as(dp),
        J_PAR, J_PERP, D_clk, 0, 1, 0.0, dt, n_steps, None, 2,
        None, None, None, ctypes.byref(H0), ctypes.byref(He), ctypes.byref(Hd), ctypes.byref(ne),
        ctypes.byref(Px0), ctypes.byref(dPy), SA_end.ctypes.data_as(dp), SB_end.ctypes.data_as(dp),
    )
    # n_x = 0.5*(SA_x - SB_x) = amp * cos(om * T), m_y = 0.5*(SA_y + SB_y) = -(amp * om / (2 P s + D)) * sin(om * T)
    nx_e = float(0.5 * (SA_end[0, 0, 0, 0] - SB_end[0, 0, 0, 0]))
    my_e = float(0.5 * (SA_end[0, 0, 0, 1] + SB_end[0, 0, 0, 1]))
    B_loc = 2.0 * J_PERP * s_val + D_clk
    om_scale = math.sqrt(D_clk * B_loc)
    # Exact phase near 6 * 2*pi
    dphi = math.atan2(-(B_loc / om_scale) * my_e, nx_e)
    phi_tot = 6.0 * 2.0 * math.pi + dphi
    return float(phi_tot / T_act)


def run_ruler_and_clock_block(
    slib: ctypes.CDLL,
    mlib: ctypes.CDLL,
    calib: dict[str, Any],
    bowl: dict[str, Any],
) -> dict[str, Any]:
    """H4: Staggered static susceptibility Yukawa ruler (D_r/J=0.09, L=24 & L=32) + Spin(3) rest clock."""
    op = calib["near"]
    K_eq = op["K_eq"]
    s_center = float(site_mean_3d(bowl["K_sc_phys"])[0, 0, 0] / K_eq)
    ln_s = math.log(s_center)

    # Uniform local s_center vs s = 1.0 ruler on L=24 and L=32 (living M_eff=1 vs frozen-dimer M_eff=s)
    mu2_r = D_RULER / J_PAR       # 0.09
    mu2_hvy = D_MASS_BI / J_PAR   # 2.42 (finite-scale heavy-species diagnostic)
    res_L = {}
    for L_r in (24, 32):
        ones = np.ones((L_r, L_r, L_r), dtype=np.float64)
        s_arr = np.full((L_r, L_r, L_r), s_center, dtype=np.float64)
        k_flat, r0 = _measure_yukawa_ruler(mlib, L_r, ones, ones, ones, ones, mu2_r)
        k_liv, r1 = _measure_yukawa_ruler(mlib, L_r, s_arr, s_arr, s_arr, ones, mu2_r)
        k_frz, r2 = _measure_yukawa_ruler(mlib, L_r, s_arr, s_arr, s_arr, s_arr, mu2_r)
        # Note: L_phys = 1/kappa_eff => d ln(L_phys) / d ln(s) = -d ln(kappa) / d ln(s) -> +0.5 for living!
        slope_liv = -math.log(k_liv / k_flat) / ln_s
        slope_frz = -math.log(k_frz / k_flat) / ln_s
        res_L[L_r] = {
            "kappa_flat": k_flat,
            "kappa_liv": k_liv,
            "kappa_frz": k_frz,
            "slope_liv": slope_liv,
            "slope_frz": slope_frz,
            "max_cg_res": max(r0, r1, r2),
        }
    # Heavy-species finite-scale diagnostic on L=24
    ones24 = np.ones((24, 24, 24), dtype=np.float64)
    s24 = np.full((24, 24, 24), s_center, dtype=np.float64)
    kh0, _ = _measure_yukawa_ruler(mlib, 24, ones24, ones24, ones24, ones24, mu2_hvy)
    kh1, _ = _measure_yukawa_ruler(mlib, 24, s24, s24, s24, ones24, mu2_hvy)
    slope_heavy_diag = -math.log(kh1 / kh0) / ln_s

    # Local Spin(3) bilayer rest-clock frequency shift at s_center vs s=1.0
    om_flat = _measure_rest_clock_omega(slib, 1.0, D_CLK)
    om_bowl = _measure_rest_clock_omega(slib, s_center, D_CLK)
    clock_slope = math.log(om_bowl / om_flat) / ln_s
    # Local coordinate light speed c_coord = s; physical local light speed c_local = c_coord * (L_phys / dt_clock)
    # d ln(c_local) / d ln(s) = 1.0 - slope_liv - clock_slope!
    # Wait: dt_phys ~ om_bowl / om_flat ~ s^(+clock_slope), dx_phys ~ kappa_bowl / kappa_flat ~ s^(-slope_liv)
    # Wait: check sign! As s decreases (soft bowl):
    # - coordinate speed slows: c_coord(s) = s
    # - physical clock slows: dtau / dt = omega(s) / omega(1) = s^(+0.5)
    # - physical ruler shrinks in coordinate units (MORE physical steps per coordinate step): dL_phys / dx = kappa(s) / kappa(1) = s^(-0.5)!
    # - THEREFORE c_local = (dL_phys / dtau) = c_coord * (kappa(s)/kappa(1)) / (omega(s)/omega(1)) = s * s^(-0.5) / s^(+0.5) = 1.000!!
    c_local_24 = s_center * (res_L[24]["kappa_liv"] / res_L[24]["kappa_flat"]) / (om_bowl / om_flat)
    c_local_32 = s_center * (res_L[32]["kappa_liv"] / res_L[32]["kappa_flat"]) / (om_bowl / om_flat)
    c_local_slope_err_32 = abs(1.0 - res_L[32]["slope_liv"] - clock_slope)
    return {
        "s_center": s_center,
        "L24": res_L[24],
        "L32": res_L[32],
        "slope_heavy_diag": slope_heavy_diag,
        "om_flat": om_flat,
        "om_bowl": om_bowl,
        "clock_slope": clock_slope,
        "c_local_24": c_local_24,
        "c_local_32": c_local_32,
        "c_local_slope_err_32": c_local_slope_err_32,
        "c_local_slope_err_24": abs(1.0 - res_L[24]["slope_liv"] - clock_slope),
    }


# ---------------------------------------------------------------------------
# 4. H5: Unpinned Active Tolman Spin(3) Sources on Living 3D XY + Bessel CLR
# ---------------------------------------------------------------------------

def normalize_spin_bilayer_energy(
    nx: np.ndarray,
    my: np.ndarray,
    D_z: float,
    E_target: float,
    ny: np.ndarray | None = None,
    mx: np.ndarray | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Scale (nx, ny, mx, my) so exact nonlinear Spin(3) bilayer energy equals E_target to < 1e-13."""
    ny0 = np.zeros_like(nx) if ny is None else ny
    mx0 = np.zeros_like(nx) if mx is None else mx

    def _E(sc: float) -> float:
        ax = sc * (nx + mx0)
        ay = sc * (ny0 + my)
        bx = sc * (-nx + mx0)
        by = sc * (-ny0 + my)
        SA, SB = uv_to_bilayer_spins(ax, ay, by, bx)
        dA = np.sum((np.roll(SA, -1, 0) - SA) ** 2 + (np.roll(SA, -1, 1) - SA) ** 2 + (np.roll(SA, -1, 2) - SA) ** 2)
        dB = np.sum((np.roll(SB, -1, 0) - SB) ** 2 + (np.roll(SB, -1, 1) - SB) ** 2 + (np.roll(SB, -1, 2) - SB) ** 2)
        Ep = 0.5 * J_PAR * float(dA + dB)
        Ec = 0.5 * J_PERP * float(np.sum((SA + SB) ** 2))
        Ea = 0.5 * D_z * float(np.sum(SA[..., 0] ** 2 + SA[..., 1] ** 2 + SB[..., 0] ** 2 + SB[..., 1] ** 2))
        return Ep + Ec + Ea

    lo, hi = 1e-7, 0.5
    while _E(hi) < E_target and hi < 1.5:
        hi *= 1.5
    for _ in range(64):
        mid = 0.5 * (lo + hi)
        if _E(mid) < E_target:
            lo = mid
        else:
            hi = mid
    sc = 0.5 * (lo + hi)
    ax = sc * (nx + mx0)
    ay = sc * (ny0 + my)
    bx = sc * (-nx + mx0)
    by = sc * (-ny0 + my)
    return uv_to_bilayer_spins(ax, ay, by, bx)


def build_active_spin_sources(L: int = L_BOX, E0: float = ACT_E0) -> dict[str, tuple[np.ndarray, np.ndarray]]:
    xs = np.arange(L, dtype=np.float64)
    X, _, _ = np.meshgrid(xs, xs, xs, indexing="ij")
    k_rad = 2.0 * math.pi * 2.0 / L
    kap2 = 4.0 * math.sin(0.5 * k_rad) ** 2
    A_r = J_PAR * kap2
    B_r = 2.0 * J_PERP + A_r
    om_r = math.sqrt(A_r * B_r)
    nx_r = np.cos(k_rad * X)
    my_r = (om_r / B_r) * np.sin(k_rad * X)
    SA_rad, SB_rad = normalize_spin_bilayer_energy(nx_r, my_r, 0.0, E0)
    SA_rest, SB_rest = normalize_spin_bilayer_energy(np.ones((L, L, L)), np.zeros((L, L, L)), D_MASS_BI, E0)
    return {"rad": (SA_rad, SB_rad), "rest": (SA_rest, SB_rest)}


def run_active_tolman_block(
    slib: ctypes.CDLL,
    calib: dict[str, Any],
    sources: dict[str, tuple[np.ndarray, np.ndarray]],
    stage_id: int = 3,
) -> dict[str, Any]:
    """H5: Unpinned living 3D XY + Bessel CLR active Tolman ratio for microscopic Spin(3) sources."""
    dp = ctypes.POINTER(ctypes.c_double)
    op = calib["near"]
    K_eq, beta, c_inf = op["K_eq"], op["beta_eq"], op["c_mean"]
    k0, k1 = make_cb07_philox_key(stage_id, calib["block_id"], sub_id=0)
    runs = {}
    for name, stype, Dz, br, fb in (
        ("rad_liv",  "rad",  0.0,       0, 1),
        ("rest_liv", "rest", D_MASS_BI, 0, 1),
        ("rad_frz",  "rad",  0.0,       1, 1),
        ("rest_frz", "rest", D_MASS_BI, 1, 1),
        ("fb_off",   "rad",  0.0,       0, 0),
    ):
        SA0, SB0 = sources[stype]
        outs = [ctypes.c_double() for _ in range(7)]
        slib.run_spin_active_living_3d(
            L_BOX, beta, K_eq, c_inf, SA0.ctypes.data_as(dp), SB0.ctypes.data_as(dp),
            J_PAR, J_PERP, Dz, br, fb, ACT_DT_MAT, ACT_N_MAT, ACT_THERM0, ACT_EQ_EP, ACT_PROD_EP,
            ACT_N_SW, ACT_N_OR, ACT_ETA_DT, k0, k1,
            *[ctypes.byref(x) for x in outs], None,
        )
        runs[name] = {
            "dK_tot": float(outs[0].value),
            "Kg": float(outs[1].value),
            "E_mean": float(outs[2].value),
            "euler_err": float(outs[3].value),
            "jump_err": float(outs[4].value),
            "min_K": float(outs[5].value),
            "norm_err": float(outs[6].value),
        }
    base = runs["fb_off"]["dK_tot"]
    dK_rl = runs["rad_liv"]["dK_tot"] - base
    dK_sl = runs["rest_liv"]["dK_tot"] - base
    dK_rf = runs["rad_frz"]["dK_tot"] - base
    dK_sf = runs["rest_frz"]["dK_tot"] - base
    ratio_liv = dK_rl / max(dK_sl, 1e-30)
    ratio_frz = dK_rf / max(dK_sf, 1e-30)
    return {
        "runs": runs,
        "dK_rad_liv_net": dK_rl,
        "dK_rest_liv_net": dK_sl,
        "dK_rad_frz_net": dK_rf,
        "dK_rest_frz_net": dK_sf,
        "ratio_liv": ratio_liv,
        "ratio_frz": ratio_frz,
        "ratio_diff": ratio_liv - ratio_frz,
        "target_liv": 2.0 + D_MASS_BI / J_PERP,
        "target_frz": 1.0 / (1.0 + D_MASS_BI / (2.0 * J_PERP)),
        "max_euler_err": max(r["euler_err"] for r in runs.values()),
        "max_jump_err": max(r["jump_err"] for r in runs.values()),
        "min_K_all": min(r["min_K"] for r in runs.values()),
        "max_norm_err": max(r["norm_err"] for r in runs.values()),
    }


# ---------------------------------------------------------------------------
# 5. Pillar III (H7, H8a, H8b): Closed Spin(3) + Calibrated Bessel U_CLR(K)
# ---------------------------------------------------------------------------

def build_closed_spin_twobody_pairs(L: int = L_BOX) -> dict[str, Any]:
    """Two-flavor localized Spin(3) wavepacket pairs (equal-comp 2:1 & mixed-comp) with zero initial P."""
    rx = np.where(np.arange(L) <= L // 2, np.arange(L), np.arange(L) - L).astype(np.float64)

    def _mk(yc: float, E_tgt: float, Dz: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        dy = ((np.arange(L) - yc + L / 2.0) % L) - L / 2.0
        env = np.exp(-0.5 * (rx[:, None, None] ** 2 + dy[None, :, None] ** 2 + rx[None, None, :] ** 2) / (TB_SIGMA ** 2))
        SA, SB = normalize_spin_bilayer_energy(env, np.zeros_like(env), Dz, E_tgt)
        return SA, SB, env * env

    SA_A1, SB_A1, wA1 = _mk(TB_Y_A, TB_E_A, TB_D_EQ)
    SA_B1, SB_B1, wB1 = _mk(TB_Y_B, TB_E_B, TB_D_EQ)
    ov1 = float(np.sum(wA1 * wB1) / math.sqrt(float(np.sum(wA1 ** 2)) * float(np.sum(wB1 ** 2))))

    SA_A2, SB_A2, wA2 = _mk(TB_Y_A, TB_MIX_E, TB_MIX_D_A)
    SA_B2, SB_B2, wB2 = _mk(TB_Y_B, TB_MIX_E, TB_MIX_D_B)
    ov2 = float(np.sum(wA2 * wB2) / math.sqrt(float(np.sum(wA2 ** 2)) * float(np.sum(wB2 ** 2))))
    return {
        "equal_comp": {
            "SA": np.ascontiguousarray(np.concatenate([SA_A1, SA_B1], axis=0)),
            "SB": np.ascontiguousarray(np.concatenate([SB_A1, SB_B1], axis=0)),
            "Dz": np.array([TB_D_EQ, TB_D_EQ], dtype=np.float64),
            "overlap": ov1,
        },
        "mixed_comp": {
            "SA": np.ascontiguousarray(np.concatenate([SA_A2, SA_B2], axis=0)),
            "SB": np.ascontiguousarray(np.concatenate([SB_A2, SB_B2], axis=0)),
            "Dz": np.array([TB_MIX_D_A, TB_MIX_D_B], dtype=np.float64),
            "overlap": ov2,
        },
    }


def _run_closed_pair_one(
    slib: ctypes.CDLL,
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
    SA_e = np.empty_like(pair["SA"]) if return_end else None
    SB_e = np.empty_like(pair["SB"]) if return_end else None
    K_e = np.empty_like(K0) if return_end else None
    Pi_e = np.empty_like(Pi0) if return_end else None
    slib.run_spin_closed_y4_3d(
        L, 2, op["K_eq"], op["c_mean"], op["g_b"], op["g_s"], op["k_s"], op["m_K"],
        J_PAR, J_PERP, pair["Dz"].ctypes.data_as(dp),
        pair["SA"].ctypes.data_as(dp), pair["SB"].ctypes.data_as(dp),
        K0.ctypes.data_as(dp), Pi0.ctypes.data_as(dp),
        None, yA_ref, yB_ref, dt, n_steps, order4, ser.ctypes.data_as(dp),
        SA_e.ctypes.data_as(dp) if return_end else None,
        SB_e.ctypes.data_as(dp) if return_end else None,
        K_e.ctypes.data_as(dp) if return_end else None,
        Pi_e.ctypes.data_as(dp) if return_end else None,
    )
    H_s = ser[:, 1]
    H0 = float(H_s[0])
    dH_rel = float(np.max(np.abs(H_s - H0)) / max(abs(H0), 1e-30))
    PA, PB, PK = ser[:, 2], ser[:, 3], ser[:, 4]
    P_mat = PA + PB
    P_tot = P_mat + PK
    max_P_mat = float(np.max(np.abs(P_mat - P_mat[0])))
    max_P_tot = float(np.max(np.abs(P_tot - P_tot[0])))
    max_P_ind = float(max(np.max(np.abs(PA - PA[0])), np.max(np.abs(PB - PB[0]))))
    dyA = float(ser[-1, 7] - ser[0, 7])
    dyB = float(ser[-1, 8] - ser[0, 8])
    EA0, EB0 = float(ser[0, 9]), float(ser[0, 10])
    out = {
        "H0": H0,
        "EA0": EA0,
        "EB0": EB0,
        "max_rel_dH": dH_rel,
        "dyA": dyA,
        "dyB": dyB,
        "recoil_ratio_disp": abs(dyA) / max(abs(dyB), 1e-30),
        "recoil_ratio_vel": abs(float(PA[-1]) / max(EA0, 1e-30)) / max(abs(float(PB[-1]) / max(EB0, 1e-30)), 1e-30),
        "attractive_signs": bool(dyA > 0.0 and dyB < 0.0 and PA[-1] > 0.0 and PB[-1] < 0.0),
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


def _build_bath_pulse_fields(L: int = L_BOX, Dz: float = D_MASS_BI) -> dict[str, tuple[np.ndarray, np.ndarray]]:
    q1 = 2.0 * math.pi * np.fft.fftfreq(L)
    qx, qy, qz = np.meshgrid(q1, q1, q1, indexing="ij")
    kap2 = 4.0 * (np.sin(0.5 * qx) ** 2 + np.sin(0.5 * qy) ** 2 + np.sin(0.5 * qz) ** 2)
    A = Dz + J_PAR * kap2
    B = 2.0 * J_PERP + A
    om = np.sqrt(A * B)
    out = {}
    for label, sgn in (("fwd", +1), ("bwd", -1)):
        pk = np.zeros((L, L, L), dtype=np.complex128)
        for ix in range(-2, 3):
            for iz in range(-2, 3):
                w_xz = math.exp(-0.25 * (ix * ix + iz * iz))
                for m_y in (3, 4):
                    w_y = 1.0 if m_y == 4 else 0.5
                    pk[ix % L, (sgn * m_y) % L, iz % L] = w_xz * w_y
        nx = np.real(np.fft.ifftn(pk))
        my_f = np.real(np.fft.ifftn((-1j * om / B) * pk))
        sc = BATH_PULSE_AMP / max(float(np.max(np.abs(nx))), 1e-30)
        out[label] = (nx * sc, my_f * sc)
    return out


def _make_coherent_spin_bath(seed: int, L: int = L_BOX, Dz: float = D_MASS_BI, E_bath: float = BATH_COH_E) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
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
    for ix in range(-2, 3):
        for iy in range(-2, 3):
            for iz in range(-2, 3):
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


def _make_thermal_spin_bath(seed: int, L: int = L_BOX, Dz: float = D_MASS_BI, T_bath: float = BATH_THERM_T) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Genuine full-Brillouin-zone classical Boltzmann equipartition across ALL L^3 spin modes."""
    rng = np.random.default_rng(seed)
    q1 = 2.0 * math.pi * np.fft.fftfreq(L)
    qx, qy, qz = np.meshgrid(q1, q1, q1, indexing="ij")
    kap2 = 4.0 * (np.sin(0.5 * qx) ** 2 + np.sin(0.5 * qy) ** 2 + np.sin(0.5 * qz) ** 2)
    A = Dz + J_PAR * kap2
    B = 2.0 * J_PERP + A
    g1 = rng.standard_normal((L, L, L))
    g2 = rng.standard_normal((L, L, L))
    g3 = rng.standard_normal((L, L, L))
    g4 = rng.standard_normal((L, L, L))
    nx = np.real(np.fft.ifftn(np.fft.fftn(g1) * np.sqrt(0.5 * T_bath / A)))
    ny = np.real(np.fft.ifftn(np.fft.fftn(g2) * np.sqrt(0.5 * T_bath / A)))
    mx_f = np.real(np.fft.ifftn(np.fft.fftn(g3) * np.sqrt(0.5 * T_bath / B)))
    my_f = np.real(np.fft.ifftn(np.fft.fftn(g4) * np.sqrt(0.5 * T_bath / B)))
    return nx, ny, mx_f, my_f


def _run_bath_prep(
    slib: ctypes.CDLL,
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
    slib.run_spin_closed_y4_3d(
        L, 1, op["K_eq"], op["c_mean"], op["g_b"], op["g_s"], op["k_s"], m_K,
        J_PAR, J_PERP, Dz_a.ctypes.data_as(dp),
        SA.ctypes.data_as(dp), SB.ctypes.data_as(dp), K0.ctypes.data_as(dp), Pi0.ctypes.data_as(dp),
        mask, 0.0, 0.0, dt, n_steps, 1, ser.ctypes.data_as(dp), None, None, None, None,
    )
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
        "min_K": float(np.min(ser[:, 11])),
        "max_norm_err": float(np.max(ser[:, 12])),
        "min_pole": float(np.min(ser[:, 13])),
        "max_nyq": float(np.max(ser[:, 14])),
        "max_s_hi": float(np.max(ser[:, 15])),
        "max_dK_hi": float(np.max(ser[:, 16])),
        "max_Pi_hi": float(np.max(ser[:, 17])),
    }


def run_pillar3_block(
    slib: ctypes.CDLL,
    calib: dict[str, Any],
    tb_pairs: dict[str, Any],
    bath_pulses: dict[str, tuple[np.ndarray, np.ndarray]],
    stage_id: int = 4,
) -> dict[str, Any]:
    """Run H7 (2-flavor recoil), H8a (coherent bath 5-prep), and H8b (full-BZ thermal bath 3-prep)."""
    op = calib["near"]
    bid = int(calib["block_id"])
    # H7: equal-comp 2:1 + mixed-comp control
    h7_eq = _run_closed_pair_one(slib, op, tb_pairs["equal_comp"])
    h7_mix = _run_closed_pair_one(slib, op, tb_pairs["mixed_comp"])

    # Deterministic disjoint NumPy PCG64 seeds derived from 0xCB07 namespace (non-overlapping)
    seed_coh = (0xCB07 << 16) + stage_id * 1000 + bid * 10 + 1
    seed_thm = (0xCB07 << 16) + stage_id * 1000 + bid * 10 + 2
    mask = (ctypes.c_int * (L_BOX // 2 + 1))(*[1 if m in BATH_PULSE_MODES else 0 for m in range(L_BOX // 2 + 1)])
    px_p, pmy_p = bath_pulses["fwd"]
    px_m, pmy_m = bath_pulses["bwd"]
    z0 = np.zeros_like(px_p)

    # H8a: Coherent band-limited bath (5 matched preparations, NO filtering during evolution)
    bx, by, bmx, bmy = _make_coherent_spin_bath(seed_coh)
    h8a_preps = {
        "bath_only":  _run_bath_prep(slib, op, bx, by, bmx, bmy, mask),
        "fwd":        _run_bath_prep(slib, op, bx + px_p, by, bmx, bmy + pmy_p, mask),
        "bwd":        _run_bath_prep(slib, op, bx + px_m, by, bmx, bmy + pmy_m, mask),
        "pulse_only": _run_bath_prep(slib, op, px_p, z0, z0, pmy_p, mask),
        "fb_off":     _run_bath_prep(slib, op, bx + px_p, by, bmx, bmy + pmy_p, mask, m_K_override=1e12),
    }
    anti_dp_coh = 0.5 * (
        (h8a_preps["fwd"]["dP_pulse"] - h8a_preps["bath_only"]["dP_pulse"])
        - (h8a_preps["bwd"]["dP_pulse"] - h8a_preps["bath_only"]["dP_pulse"])
    )
    anti_up_coh = 0.5 * (
        (h8a_preps["fwd"]["dP_comp"] + h8a_preps["fwd"]["dP_bond"] - h8a_preps["bath_only"]["dP_comp"] - h8a_preps["bath_only"]["dP_bond"])
        - (h8a_preps["bwd"]["dP_comp"] + h8a_preps["bwd"]["dP_bond"] - h8a_preps["bath_only"]["dP_comp"] - h8a_preps["bath_only"]["dP_bond"])
    )
    dP_tot_coh = max(h8a_preps["fwd"]["max_dP_tot"], h8a_preps["bwd"]["max_dP_tot"])
    closure_coh = abs(anti_dp_coh) / max(dP_tot_coh, 1e-30)
    fb_off_ratio = abs(h8a_preps["fb_off"]["dP_pulse"] - h8a_preps["bath_only"]["dP_pulse"]) / max(abs(anti_dp_coh), 1e-30)
    # Wait: in fb_off, direct nonlinear Spin(3) self-interaction between pulse and bath ALSO occurs at O(amp^4),
    # whereas bond-mediated transfer occurs via K! Measure exact bond-mediated contrast via fb_off_bond_P!
    fb_off_bond_ratio = abs(h8a_preps["fb_off"]["dP_bond"]) / max(abs(h8a_preps["fwd"]["dP_bond"]), 1e-30)

    # H8b: Genuine full-Brillouin-zone classical Boltzmann thermal bath (3 matched preparations)
    tx, ty, tmx, tmy = _make_thermal_spin_bath(seed_thm)
    h8b_preps = {
        "bath_only": _run_bath_prep(slib, op, tx, ty, tmx, tmy, mask),
        "fwd":       _run_bath_prep(slib, op, tx + px_p, ty, tmx, tmy + pmy_p, mask),
        "bwd":       _run_bath_prep(slib, op, tx + px_m, ty, tmx, tmy + pmy_m, mask),
    }
    anti_dp_thm = 0.5 * (
        (h8b_preps["fwd"]["dP_pulse"] - h8b_preps["bath_only"]["dP_pulse"])
        - (h8b_preps["bwd"]["dP_pulse"] - h8b_preps["bath_only"]["dP_pulse"])
    )
    anti_up_thm = 0.5 * (
        (h8b_preps["fwd"]["dP_comp"] + h8b_preps["fwd"]["dP_bond"] - h8b_preps["bath_only"]["dP_comp"] - h8b_preps["bath_only"]["dP_bond"])
        - (h8b_preps["bwd"]["dP_comp"] + h8b_preps["bwd"]["dP_bond"] - h8b_preps["bath_only"]["dP_comp"] - h8b_preps["bath_only"]["dP_bond"])
    )
    dP_tot_thm = max(h8b_preps["fwd"]["max_dP_tot"], h8b_preps["bwd"]["max_dP_tot"])
    closure_thm = abs(anti_dp_thm) / max(dP_tot_thm, 1e-30)
    s_hi_coh = max(h8a_preps["fwd"]["max_s_hi"], h8a_preps["bwd"]["max_s_hi"])
    s_hi_thm = max(h8b_preps["fwd"]["max_s_hi"], h8b_preps["bwd"]["max_s_hi"])

    pulse_only_dP = float(h8a_preps["pulse_only"]["dP_pulse"])
    bath_excess_coh = anti_dp_coh - pulse_only_dP
    bath_excess_thm = anti_dp_thm - pulse_only_dP

    return {
        "h7_eq": h7_eq,
        "h7_mix": h7_mix,
        "h8a": {
            "preps": h8a_preps,
            "E_bath": float(h8a_preps["bath_only"]["H0"]),
            "pulse_only_dP": pulse_only_dP,
            "anti_dP_pulse": anti_dp_coh,
            "bath_excess_dP": bath_excess_coh,
            "anti_uptake": anti_up_coh,
            "uptake_balance_err": abs(anti_dp_coh + anti_up_coh) / max(abs(anti_dp_coh), 1e-30),
            "max_dP_tot": dP_tot_coh,
            "closure_gain": closure_coh,
            "fb_off_ratio": fb_off_ratio,
            "fb_off_bond_ratio": fb_off_bond_ratio,
            "max_s_hi": s_hi_coh,
            "max_nyq": max(p["max_nyq"] for p in h8a_preps.values()),
            "max_rel_dH": max(p["max_rel_dH"] for p in h8a_preps.values()),
            "min_pole": min(p["min_pole"] for p in h8a_preps.values()),
            "min_K": min(p["min_K"] for p in h8a_preps.values()),
            "max_norm_err": max(p["max_norm_err"] for p in h8a_preps.values()),
        },
        "h8b": {
            "preps": h8b_preps,
            "E_bath": float(h8b_preps["bath_only"]["H0"]),
            "pulse_only_dP": pulse_only_dP,
            "anti_dP_pulse": anti_dp_thm,
            "bath_excess_dP": bath_excess_thm,
            "anti_uptake": anti_up_thm,
            "max_dP_tot": dP_tot_thm,
            "closure_gain": closure_thm,
            "umklapp_drift_ratio_vs_coh": dP_tot_thm / max(dP_tot_coh, 1e-30),
            "s_hi_ratio_vs_coh": s_hi_thm / max(s_hi_coh, 1e-30),
            "max_s_hi": s_hi_thm,
            "max_nyq": max(p["max_nyq"] for p in h8b_preps.values()),
            "max_rel_dH": max(p["max_rel_dH"] for p in h8b_preps.values()),
            "min_pole": min(p["min_pole"] for p in h8b_preps.values()),
            "min_K": min(p["min_K"] for p in h8b_preps.values()),
            "max_norm_err": max(p["max_norm_err"] for p in h8b_preps.values()),
        },
    }


# ---------------------------------------------------------------------------
# 6. Deterministic Suites: V2a (1D Walls), V2b (3D Skyrmions), G3, G5, G8, G9
# ---------------------------------------------------------------------------

def run_v2a_wall_suite(slib: ctypes.CDLL) -> dict[str, Any]:
    """V2a: Deterministic 1D Spin(3) Néel domain-wall virial & boosted (1 + beta^2)/2 law (L=128, 256)."""
    rows = []
    for L_w in (224, 256):
        for beta_v in WALL_BETAS:
            outs = [ctypes.c_double() for _ in range(11)]
            slib.run_spin_wall_1d(
                L_w, J_PAR, J_PERP, WALL_D_Z, beta_v, WALL_DT, WALL_STEPS,
                *[ctypes.byref(x) for x in outs],
            )
            pred = 0.5 * (1.0 + beta_v * beta_v)
            rows.append({
                "L": int(L_w),
                "beta": float(beta_v),
                "grad_rest": float(outs[0].value),
                "E_rest": float(outs[1].value),
                "active_rest": float(outs[2].value),
                "E_boost0": float(outs[3].value),
                "E_boost_end": float(outs[4].value),
                "dH_rel": float(outs[5].value),
                "active_mean": float(outs[6].value),
                "active_pred": pred,
                "active_abs_err": abs(float(outs[6].value) - pred),
                "v_meas": float(outs[7].value),
                "v_abs_err": abs(float(outs[7].value) - beta_v),
                "sep_drift": float(outs[8].value),
                "rad_frac": float(outs[9].value),
                "norm_err": float(outs[10].value),
            })
    l256 = [r for r in rows if r["L"] == 256]
    return {
        "w0_sites": math.sqrt(J_PAR / WALL_D_Z),
        "rows": rows,
        "max_rest_grad": max(r["grad_rest"] for r in rows),
        "max_rest_virial_err": max(abs(r["active_rest"] - 0.5) for r in rows),
        "max_active_err_256": max(r["active_abs_err"] for r in l256),
        "max_v_err_256": max(r["v_abs_err"] for r in l256),
        "max_sep_drift_256": max(r["sep_drift"] for r in l256),
        "max_rad_frac_256": max(r["rad_frac"] for r in l256),
        "max_dH_rel": max(r["dH_rel"] for r in rows),
        "max_norm_err": max(r["norm_err"] for r in rows),
    }


def run_v2b_skyrmion_suite(slib: ctypes.CDLL) -> dict[str, Any]:
    """V2b: Deterministic 3D LP-094 living S^3 Skyrmion suite (L=24, L=32, & non-spherical eps=0.15)."""
    dp = ctypes.POINTER(ctypes.c_double)
    keys = [
        "E_tot", "E2", "E4", "D_clr", "vir_res", "Q0_over_E", "Q1_over_E",
        "Q1_minus_Q0_err", "id0_err", "id1_err", "B0", "B_all_ok", "min_adm",
        "R90", "hold_drift", "minK_over_Kvac", "rel_gap", "an_x", "an_y", "an_z",
        "Kvac", "Dlam_over_E", "B_tgt2",
    ]
    cases = {}
    for cname, L_s, eps_a, n_st, n_h in (
        ("L24_iso",  24, 0.0,  380, 50),
        ("L32_iso",  32, 0.0,  460, 50),
        ("L24_asym", 24, 0.15, 420, 50),
    ):
        diag = np.zeros(24, dtype=np.float64)
        slib.relax_living_skyrmion_3d(
            L_s, SKY_CMODE, SKY_R, SKY_W2, SKY_E4_RATIO, SKY_R_INIT, eps_a, n_st, SKY_DT, n_h,
            diag.ctypes.data_as(dp),
        )
        c = {k: float(diag[i]) for i, k in enumerate(keys)}
        c["aniso_spread"] = float(max(abs(c["an_x"] - c["an_y"]), abs(c["an_y"] - c["an_z"]), abs(c["an_z"] - c["an_x"])))
        cases[cname] = c
    return {
        "cases": cases,
        "vir_res_L24": cases["L24_iso"]["vir_res"],
        "vir_res_L32": cases["L32_iso"]["vir_res"],
        "vir_shrinks_with_L": bool(cases["L32_iso"]["vir_res"] < cases["L24_iso"]["vir_res"]),
        "max_id_err": max(max(c["id0_err"], c["id1_err"], c["Q1_minus_Q0_err"]) for c in cases.values()),
        "all_B_minus1_ok": bool(all(int(round(c["B0"])) == -1 and c["B_all_ok"] == 1.0 and c["min_adm"] > 0.5 for c in cases.values())),
        "max_hold_drift": max(c["hold_drift"] for c in cases.values()),
        "asym_converges_E_err": abs(cases["L24_asym"]["E_tot"] - cases["L24_iso"]["E_tot"]) / cases["L24_iso"]["E_tot"],
    }


def run_g3_uniform_dispersion_suite(slib: ctypes.CDLL) -> dict[str, Any]:
    """G3: Uniform Spin(3) dispersion sweep across D/P in {0, 0.04, 0.40} + cubic AFM opposite quartic sign."""
    dp = ctypes.POINTER(ctypes.c_double)
    L = 16
    s_lo, s_hi = 0.98, 1.02
    d_ln_s = math.log(s_hi / s_lo)

    def _bi_omega(s_val: float, kx: float, D_z: float, br: int) -> float:
        xs = np.arange(L, dtype=np.float64)
        X, _, _ = np.meshgrid(xs, xs, xs, indexing="ij")
        kap2 = 4.0 * math.sin(0.5 * kx) ** 2
        Pl = J_PERP * s_val if br == 0 else (J_PERP if br == 1 else J_PERP / s_val)
        Dl = D_z if br == 0 else (D_z * s_val if br == 1 else D_z * s_val * s_val)
        A = Dl + J_PAR * s_val * kap2
        B = 2.0 * Pl + A
        om_ex = math.sqrt(A * B)
        amp = 1e-4
        nx = amp * np.cos(kx * X)
        my = np.zeros_like(nx)
        SA0, SB0 = uv_to_bilayer_spins(nx, my, my, -nx)
        Ks = np.full((L, L, L), s_val, dtype=np.float64)
        T = 4.0 * (2.0 * math.pi / om_ex)
        dt = 0.02
        nst = int(round(T / dt))
        SA_e, SB_e = np.empty_like(SA0), np.empty_like(SB0)
        H0, He, Hd, ne, Px0, dPy = [ctypes.c_double() for _ in range(6)]
        slib.run_spin_bilayer_fly(
            L, L, L, SA0.ctypes.data_as(dp), SB0.ctypes.data_as(dp),
            Ks.ctypes.data_as(dp), Ks.ctypes.data_as(dp), Ks.ctypes.data_as(dp), Ks.ctypes.data_as(dp),
            J_PAR, J_PERP, D_z, br, 1, 0.0, dt, nst, None, L // 2,
            None, None, None, ctypes.byref(H0), ctypes.byref(He), ctypes.byref(Hd), ctypes.byref(ne),
            ctypes.byref(Px0), ctypes.byref(dPy), SA_e.ctypes.data_as(dp), SB_e.ctypes.data_as(dp),
        )
        nx_e = float(np.mean(0.5 * (SA_e[..., 0] - SB_e[..., 0]) * np.cos(kx * X)) * 2.0)
        my_e = float(np.mean(0.5 * (SA_e[..., 1] + SB_e[..., 1]) * np.cos(kx * X)) * 2.0)
        dphi = math.atan2(-(B / om_ex) * my_e, nx_e)
        return float((4.0 * 2.0 * math.pi + dphi) / (nst * dt))

    kx_test = 2.0 * math.pi * 1.0 / L
    bilayer_rows = []
    for D_z in (0.0, D_MASS_BI, D_MASS_HI):
        for bname, br in (("living", 0), ("frozen", 1), ("borrowed", 2)):
            # k = 0 rest-frequency slope for massive; k = kx_test phase-speed slope for D=0 & massive
            k_use = kx_test if D_z == 0.0 else 0.0
            o_lo = _bi_omega(s_lo, k_use, D_z, br)
            o_hi = _bi_omega(s_hi, k_use, D_z, br)
            slope_num = math.log(o_hi / o_lo) / d_ln_s
            kap2 = 4.0 * math.sin(0.5 * k_use) ** 2
            # Exact analytic d ln(omega) / d ln(s) at s = 1
            if br == 0:
                A0 = D_z + J_PAR * kap2
                B0 = 2.0 * J_PERP + A0
                slope_an = 0.5 * ((J_PAR * kap2) / A0 + (2.0 * J_PERP + J_PAR * kap2) / B0)
            elif br == 1:
                A0 = D_z + J_PAR * kap2
                B0 = 2.0 * J_PERP + A0
                slope_an = 0.5 * (1.0 + A0 / B0)
            else:
                A0 = D_z + J_PAR * kap2
                B0 = 2.0 * J_PERP + A0
                dA = 2.0 * D_z + J_PAR * kap2
                dB = -2.0 * J_PERP + dA
                slope_an = 0.5 * (dA / A0 + dB / B0)
            bilayer_rows.append({
                "D_over_P": D_z / J_PERP,
                "branch": bname,
                "k_use": k_use,
                "slope_num": slope_num,
                "slope_an": slope_an,
                "abs_err": abs(slope_num - slope_an),
            })

    # Numerically measure opposite-sign quartic dispersion via actual C99 evolution (order4=1, dt=0.01)
    def _cub_omega(kx: float) -> float:
        xs = np.arange(L, dtype=np.float64)
        X, Y, Z = np.meshgrid(xs, xs, xs, indexing="ij")
        eta = np.where(((X.astype(int) + Y.astype(int) + Z.astype(int)) % 2) == 0, 1.0, -1.0)
        kap2 = 4.0 * math.sin(0.5 * kx) ** 2
        Ac = J_CUBIC * kap2
        Bc = 12.0 * J_CUBIC - J_CUBIC * kap2
        om_ex = math.sqrt(Ac * Bc)
        amp = 1e-4
        sx0 = eta * amp * np.cos(kx * X)
        sy0 = np.zeros_like(sx0)
        sz0 = eta * np.sqrt(np.maximum(1.0 - sx0 * sx0, 0.0))
        S0 = np.ascontiguousarray(np.stack([sx0, sy0, sz0], axis=-1), dtype=np.float64)
        Ks = np.ones((L, L, L), dtype=np.float64)
        T = 4.0 * (2.0 * math.pi / om_ex)
        dt = 0.01
        nst = int(round(T / dt))
        S_e = np.empty_like(S0)
        H0, He, Hd, ne, Px0, dPy = [ctypes.c_double() for _ in range(6)]
        slib.run_spin_cubic_afm_fly(
            L, L, L, S0.ctypes.data_as(dp), Ks.ctypes.data_as(dp), Ks.ctypes.data_as(dp), Ks.ctypes.data_as(dp),
            J_CUBIC, 0.0, 1, 0.0, dt, nst, None, L // 2, None, None, None,
            ctypes.byref(H0), ctypes.byref(He), ctypes.byref(Hd), ctypes.byref(ne),
            ctypes.byref(Px0), ctypes.byref(dPy), S_e.ctypes.data_as(dp),
        )
        nx_e = float(np.mean(eta * S_e[..., 0] * np.cos(kx * X)) * 2.0)
        my_e = float(np.mean(S_e[..., 1] * np.cos(kx * X)) * 2.0)
        dphi = math.atan2(-(Bc / om_ex) * my_e, nx_e)
        return float((4.0 * 2.0 * math.pi + dphi) / (nst * dt))

    k1 = 2.0 * math.pi * 1.0 / L
    k2 = 2.0 * math.pi * 2.0 / L
    kap1, kap2_v = 4.0 * math.sin(0.5 * k1) ** 2, 4.0 * math.sin(0.5 * k2) ** 2
    om_bi1, om_bi2 = _bi_omega(1.0, k1, 0.0, 0), _bi_omega(1.0, k2, 0.0, 0)
    om_cub1, om_cub2 = _cub_omega(k1), _cub_omega(k2)
    bi_c1_sq, bi_c2_sq = (om_bi1 ** 2) / kap1, (om_bi2 ** 2) / kap2_v
    cub_c1_sq, cub_c2_sq = (om_cub1 ** 2) / kap1, (om_cub2 ** 2) / kap2_v
    bi_delta_an = (J_PAR ** 2) * (kap2_v - kap1)
    cub_delta_an = -(J_CUBIC ** 2) * (kap2_v - kap1)
    bi_delta_num = bi_c2_sq - bi_c1_sq
    cub_delta_num = cub_c2_sq - cub_c1_sq
    max_quartic_rel_err = max(
        abs(bi_delta_num - bi_delta_an) / abs(bi_delta_an),
        abs(cub_delta_num - cub_delta_an) / abs(cub_delta_an),
    )
    return {
        "bilayer_rows": bilayer_rows,
        "max_slope_err": max(r["abs_err"] for r in bilayer_rows),
        "gamma_D_004_exact": 1.0 + (D_MASS_BI ** 2) / (2.0 * J_PERP * (J_PERP + D_MASS_BI)),
        "gamma_D_040_exact": 1.0 + (D_MASS_HI ** 2) / (2.0 * J_PERP * (J_PERP + D_MASS_HI)),
        "bilayer_quartic_delta": bi_delta_num,       # numerically measured POSITIVE (+J^2)
        "cubic_quartic_delta": cub_delta_num,        # numerically measured NEGATIVE (-Jc^2)
        "bilayer_quartic_delta_an": bi_delta_an,
        "cubic_quartic_delta_an": cub_delta_an,
        "max_quartic_rel_err": max_quartic_rel_err,
        "opposite_quartic_sign": bool(bi_delta_num > 0.0 and cub_delta_num < 0.0 and max_quartic_rel_err < 1e-3),
    }


def run_deterministic_controls_007(
    slib: ctypes.CDLL,
    mlib: ctypes.CDLL,
    calib0: dict[str, Any],
    bowl0: dict[str, Any],
    pkts: dict[str, dict[str, Any]],
    tb_pairs: dict[str, Any],
    stage_ctrl: int = 5,
    h7_eq0: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Run G4 linearity, G5 live continuing-CLR passage + dt/2 + anti-bowl, G8 order-4 + time-reversal,
    and G9 continuous Pdot + positive aliasing fixture."""
    dp = ctypes.POINTER(ctypes.c_double)
    op = calib0["near"]
    K_eq, beta, c_inf = op["K_eq"], op["beta_eq"], op["c_mean"]

    # 1. G4: Active Tolman 0.5x E0 linearity scaling check
    src_half = build_active_spin_sources(L_BOX, E0=0.5 * ACT_E0)
    src_full = build_active_spin_sources(L_BOX, E0=ACT_E0)
    k0_4, k1_4 = make_cb07_philox_key(stage_ctrl, 0, sub_id=1)
    dK_lin = {}
    for tag, src_d, fb in (("full", src_full["rad"], 1), ("half", src_half["rad"], 1), ("off", src_full["rad"], 0)):
        outs = [ctypes.c_double() for _ in range(7)]
        slib.run_spin_active_living_3d(
            L_BOX, beta, K_eq, c_inf, src_d[0].ctypes.data_as(dp), src_d[1].ctypes.data_as(dp),
            J_PAR, J_PERP, 0.0, 0, fb, ACT_DT_MAT, ACT_N_MAT, ACT_THERM0, ACT_EQ_EP, ACT_PROD_EP,
            ACT_N_SW, ACT_N_OR, ACT_ETA_DT, k0_4, k1_4, *[ctypes.byref(x) for x in outs], None,
        )
        dK_lin[tag] = float(outs[0].value)
    lin_ratio = (dK_lin["half"] - dK_lin["off"]) / max(dK_lin["full"] - dK_lin["off"], 1e-30)

    # 2. G5: Live continuing-CLR (dK/dt != 0) bilayer null passage + anti-bowl + dt/2 convergence
    Kx, Ky, Kz, Ss = embed_bowl(mlib, bowl0["K_sc_phys"], K_eq, NX_FLY, NY_FLY, NZ_FLY, R_CUT)
    Kx = np.ascontiguousarray(Kx, dtype=np.float64)
    Ky = np.ascontiguousarray(Ky, dtype=np.float64)
    Kz = np.ascontiguousarray(Kz, dtype=np.float64)
    Ss = np.ascontiguousarray(Ss, dtype=np.float64)
    # Anti-bowl (2 - K)
    Kxa, Kya, Kza, Ssa = np.ascontiguousarray(2.0 - Kx), np.ascontiguousarray(2.0 - Ky), np.ascontiguousarray(2.0 - Kz), np.ascontiguousarray(2.0 - Ss)
    r_ref = _run_bilayer_one(slib, pkts["bi_null"], Kx, Ky, Kz, Ss, 0, DT_BI, TWIN_BI_NULL[1], run_tangent=False)
    r_anti = _run_bilayer_one(slib, pkts["bi_null"], Kxa, Kya, Kza, Ssa, 0, DT_BI, TWIN_BI_NULL[1], run_tangent=False)
    r_half = _run_bilayer_one(slib, pkts["bi_null"], Kx, Ky, Kz, Ss, 0, 0.5 * DT_BI, TWIN_BI_NULL[1], run_tangent=False)
    # Live continuing-CLR passage (dK/dt != 0) over actively evolving K3_L (direction-major!)
    K_init_dm = np.ascontiguousarray(np.transpose(bowl0["K_final"], (3, 0, 1, 2)), dtype=np.float64)
    src_mask_dm = np.ascontiguousarray(np.transpose(make_star_mask(L_BOX, H_BOWL).reshape(L_BOX, L_BOX, L_BOX, 3), (3, 0, 1, 2)), dtype=np.float64)
    x0, y0 = NX_FLY // 2, NY_FLY // 2
    planes = (ctypes.c_int * 3)(x0 + PLANES_REL[0], x0 + PLANES_REL[1], x0 + PLANES_REL[2])
    nst_live = int(round((TWIN_BI_NULL[1] - pkts["bi_null"]["t0"]) / DT_BI))
    S, ST, SY = [(ctypes.c_double * 3)() for _ in range(3)]
    lv_outs = [ctypes.c_double() for _ in range(10)]
    k0_5, k1_5 = make_cb07_philox_key(stage_ctrl, 0, sub_id=2)
    slib.run_spin_live_passage(
        L_BOX, NX_FLY, NY_FLY, NZ_FLY, K_init_dm.ctypes.data_as(dp), beta, K_eq, c_inf,
        src_mask_dm.ctypes.data_as(dp), R_CUT,
        pkts["bi_null"]["SA0"].ctypes.data_as(dp), pkts["bi_null"]["SB0"].ctypes.data_as(dp),
        J_PAR, J_PERP, 0.0, 0, 1, pkts["bi_null"]["t0"], DT_BI, nst_live,
        56, 20, 4, 2, 0.5, k0_5, k1_5, planes, y0, S, ST, SY, *[ctypes.byref(x) for x in lv_outs],
    )
    defl_live = -float(lv_outs[3].value) / max(float(lv_outs[2].value), 1e-30)
    # Also run cubic AFM half-dt check on null
    rc_ref = _run_cubic_one(slib, pkts["cub_null"], Kx, Ky, Kz, Ss, DT_CUB, TWIN_CUB_NULL[1])
    rc_half = _run_cubic_one(slib, pkts["cub_null"], Kx, Ky, Kz, Ss, 0.5 * DT_CUB, TWIN_CUB_NULL[1])

    # 3. G8: Closed Y4 step-halving order-4 check (dt vs dt/2) & exact time-reversal (+dt then -dt)
    eq_p = tb_pairs["equal_comp"]
    g8_dt = _run_closed_pair_one(slib, op, eq_p, dt=0.04, n_steps=40, order4=1, return_end=True)
    g8_dt2 = _run_closed_pair_one(slib, op, eq_p, dt=0.02, n_steps=80, order4=1, return_end=False)
    order4_gain = g8_dt["max_rel_dH"] / max(g8_dt2["max_rel_dH"], 1e-30)
    # Exact time reversal from end state of g8_dt back by -dt for 40 steps
    SA_e, SB_e, K_e, Pi_e = g8_dt["end_state"]
    SA_b, SB_b, K_b, Pi_b = np.empty_like(SA_e), np.empty_like(SB_e), np.empty_like(K_e), np.empty_like(Pi_e)
    ser_b = np.zeros((41, 18), dtype=np.float64)
    slib.run_spin_closed_y4_3d(
        L_BOX, 2, op["K_eq"], op["c_mean"], op["g_b"], op["g_s"], op["k_s"], op["m_K"],
        J_PAR, J_PERP, eq_p["Dz"].ctypes.data_as(dp),
        SA_e.ctypes.data_as(dp), SB_e.ctypes.data_as(dp), K_e.ctypes.data_as(dp), Pi_e.ctypes.data_as(dp),
        None, TB_Y_A, TB_Y_B, -0.04, 40, 1, ser_b.ctypes.data_as(dp),
        SA_b.ctypes.data_as(dp), SB_b.ctypes.data_as(dp), K_b.ctypes.data_as(dp), Pi_b.ctypes.data_as(dp),
    )
    K0_eq = np.full((3, L_BOX, L_BOX, L_BOX), op["K_eq"], dtype=np.float64)
    trev_err = float(max(
        np.max(np.abs(SA_b - eq_p["SA"])),
        np.max(np.abs(SB_b - eq_p["SB"])),
        np.max(np.abs(K_b - K0_eq)),
        np.max(np.abs(Pi_b)),
    ))
    # H7 translation-invariance check (+12 site shift along y on the full production H7 window t=5.0)
    # and isolated single-packet zero-drift check
    h7_ref = _run_closed_pair_one(slib, op, eq_p, dt=TB_DT, n_steps=TB_STEPS, order4=1) if h7_eq0 is None else h7_eq0
    SA_sh12 = np.ascontiguousarray(
        np.roll(eq_p["SA"].reshape(2, L_BOX, L_BOX, L_BOX, 3), 12, axis=2).reshape(2 * L_BOX, L_BOX, L_BOX, 3)
    )
    SB_sh12 = np.ascontiguousarray(
        np.roll(eq_p["SB"].reshape(2, L_BOX, L_BOX, L_BOX, 3), 12, axis=2).reshape(2 * L_BOX, L_BOX, L_BOX, 3)
    )
    eq_sh12 = {"SA": SA_sh12, "SB": SB_sh12, "Dz": eq_p["Dz"], "overlap": eq_p["overlap"]}
    g8_tr = _run_closed_pair_one(
        slib, op, eq_sh12, dt=TB_DT, n_steps=TB_STEPS, order4=1, return_end=False,
        yA_ref=(TB_Y_A + 12.0) % L_BOX, yB_ref=(TB_Y_B + 12.0) % L_BOX,
    )
    h7_trans_dy_err = max(abs(g8_tr["dyA"] - h7_ref["dyA"]), abs(g8_tr["dyB"] - h7_ref["dyB"]))
    h7_trans_disp_err = abs(g8_tr["recoil_ratio_disp"] - h7_ref["recoil_ratio_disp"])
    vac_A = np.zeros((L_BOX, L_BOX, L_BOX, 3), dtype=np.float64)
    vac_A[..., 2] = 1.0
    vac_B = np.zeros((L_BOX, L_BOX, L_BOX, 3), dtype=np.float64)
    vac_B[..., 2] = -1.0
    iso_pair = {
        "SA": np.ascontiguousarray(np.concatenate([eq_p["SA"][:L_BOX], vac_A], axis=0)),
        "SB": np.ascontiguousarray(np.concatenate([eq_p["SB"][:L_BOX], vac_B], axis=0)),
        "Dz": eq_p["Dz"],
        "overlap": 0.0,
    }
    g8_iso = _run_closed_pair_one(slib, op, iso_pair, dt=0.04, n_steps=40, order4=1, return_end=False)
    h7_iso_dy_max = abs(g8_iso["dyA"])
    h7_iso_P_max = abs(g8_iso["PA_end"])

    # 4. G9: Continuous Pdot_tot check on smooth H7 end-state + POSITIVE ALIASING FIXTURE (deliberate Nyquist mode)
    Pt, Pds, Pdb, Pdt = [ctypes.c_double() for _ in range(4)]
    slib.eval_spin_closed_Pdot_residual(
        L_BOX, 2, op["K_eq"], op["c_mean"], op["g_b"], op["g_s"], op["k_s"], op["m_K"],
        J_PAR, J_PERP, eq_p["Dz"].ctypes.data_as(dp),
        SA_e.ctypes.data_as(dp), SB_e.ctypes.data_as(dp), K_e.ctypes.data_as(dp), Pi_e.ctypes.data_as(dp),
        ctypes.byref(Pt), ctypes.byref(Pds), ctypes.byref(Pdb), ctypes.byref(Pdt),
    )
    smooth_pdot_rel = abs(float(Pdt.value)) / max(abs(float(Pds.value)) + abs(float(Pdb.value)), 1e-30)

    # Positive aliasing fixture: high-k Nyquist-adjacent modes m_y in {10, 11, 12} -> MUST trigger high nyq & low closure!
    q1 = 2.0 * math.pi * np.fft.fftfreq(L_BOX)
    _, Y_g, _ = np.meshgrid(np.arange(L_BOX), np.arange(L_BOX), np.arange(L_BOX), indexing="ij")
    al_nx = 0.04 * (np.cos(2.0 * math.pi * 11 * Y_g / L_BOX) + 0.8 * np.cos(2.0 * math.pi * 12 * Y_g / L_BOX))
    al_my = 0.015 * np.sin(2.0 * math.pi * 10 * Y_g / L_BOX)
    al_SA, al_SB = uv_to_bilayer_spins(al_nx, al_my, al_my, -al_nx)
    al_K0 = np.full((3, L_BOX, L_BOX, L_BOX), op["K_eq"], dtype=np.float64)
    al_K0[1] += 0.03 * np.cos(2.0 * math.pi * 11 * Y_g / L_BOX)
    al_Pi0 = np.zeros_like(al_K0)
    al_ser = np.zeros((41, 18), dtype=np.float64)
    Dz1 = np.array([D_MASS_BI], dtype=np.float64)
    slib.run_spin_closed_y4_3d(
        L_BOX, 1, op["K_eq"], op["c_mean"], op["g_b"], op["g_s"], op["k_s"], op["m_K"],
        J_PAR, J_PERP, Dz1.ctypes.data_as(dp),
        al_SA.ctypes.data_as(dp), al_SB.ctypes.data_as(dp), al_K0.ctypes.data_as(dp), al_Pi0.ctypes.data_as(dp),
        None, 0.0, 0.0, 0.02, 40, 1, al_ser.ctypes.data_as(dp), None, None, None, None,
    )
    al_Ptot = al_ser[:, 2] + al_ser[:, 4]
    al_Pspin = al_ser[:, 2]
    al_closure = float(np.max(np.abs(al_Pspin - al_Pspin[0])) / max(np.max(np.abs(al_Ptot - al_Ptot[0])), 1e-30))
    al_nyq = float(np.max(al_ser[:, 14]))
    al_hi = float(max(np.max(al_ser[:, 15]), np.max(al_ser[:, 16])))

    # Validate static weak-source U_CLR(K) prediction vs actual thermal living bowl0 (G2)
    star_4d = make_star_mask(L_BOX, H_BOWL).reshape(L_BOX, L_BOX, L_BOX, 3)
    dK_uclr_pred = solve_uclr_static_response(star_4d, op["Fp_eq"], op["g_b"], op["g_s"], op["k_s"])
    dK_bowl_sum = float(np.sum(K_eq - bowl0["K_oh"]))
    dK_pred_sum = float(np.sum(-dK_uclr_pred))
    uclr_static_rel = abs(dK_pred_sum - dK_bowl_sum) / max(abs(dK_bowl_sum), 1e-30)

    return {
        "g2_uclr_q0_match_err": uclr_static_rel,
        "g4_half_E0_ratio": lin_ratio,
        "g5_live_deflect": defl_live,
        "g5_ref_deflect": r_ref["deflect_nl"],
        "g5_live_over_ref": defl_live / max(r_ref["deflect_nl"], 1e-30),
        "g5_live_jump_err": float(lv_outs[6].value),
        "g5_live_min_K": float(lv_outs[7].value),
        "g5_live_max_step": float(lv_outs[8].value),
        "g5_live_norm_err": float(lv_outs[9].value),
        "g5_anti_over_ref": r_anti["deflect_nl"] / max(r_ref["deflect_nl"], 1e-30),
        "g5_bi_half_dt_rel_err": abs(r_half["deflect_nl"] - r_ref["deflect_nl"]) / max(abs(r_ref["deflect_nl"]), 1e-30),
        "g5_cub_half_dt_rel_err": abs(rc_half["deflect_nl"] - rc_ref["deflect_nl"]) / max(abs(rc_ref["deflect_nl"]), 1e-30),
        "g8_order4_gain": order4_gain,
        "g8_trev_err": trev_err,
        "g8_h7_trans_dy_err": h7_trans_dy_err,
        "g8_h7_trans_disp_err": h7_trans_disp_err,
        "g8_h7_iso_dy_max": h7_iso_dy_max,
        "g8_h7_iso_P_max": h7_iso_P_max,
        "g9_smooth_Pdot_rel": smooth_pdot_rel,
        "g9_alias_fixture_nyq": al_nyq,
        "g9_alias_fixture_hi": al_hi,
        "g9_alias_fixture_closure": al_closure,
    }
