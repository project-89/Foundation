"""CB-006 physical observables, living bowls, unified dual vs lapse flying/resting probes,
fixed-coordinate clocks, independent physical Yukawa-screening ruler, unpinned Tolman
active sources (bound clocks + wall-free packets), closed 3-flow Yoshida-4 recoil, and controls."""
from __future__ import annotations

import ctypes
import math
from typing import Any

import numpy as np
from scipy.optimize import brentq

from metric_calib import L_BOX, extract_shell_profile, make_star_mask
from metric_engine import embed_bowl, make_philox_key, project_scalar_canonical, site_mean_3d

# 1. Living bowl preparation schedule at collapse-free t_near = 1.04
H_BOWL = 0.001
BOWL_SCHED = dict(n_therm0=120, n_epochs=800, n_discard=400, sweeps_per_ep=6, n_or=2, eta_dt=2.0)

# 2. Flying-probe geometry (locked from disjoint pilot: rock-solid opposite-sign H4 + WEP H3)
NX_FLY, NY_FLY, NZ_FLY = 104, 56, 56
R_CUT = 11.5
IMPACT_B = 3.4
Z_NODE_OFFSET = 3.2
SIGMA_X = 5.0
SIGMA_W = 2.0
AMP_PRIM = 1e-4
DT_FLY = 0.05
PLANES_REL = (-13, 12, 18)
KX_NULL = 1.10
KX_HEAVY = 1.13
MU_LIGHT = 1.30
MU_HEAVY = 1.57
T_WINDOW_NULL = (-34.0, 54.0)
T_WINDOW_MASS = (-58.0, 84.0)

# 3. Resting free-fall WEP and 11^3-in-32^3 bound defect clocks
N_COMP = 32
FF_OFFSET_Y = 4.5
FF_SIGMA = 3.5
FF_MU_1 = 2.40
FF_MU_2 = 3.60
FF_T_END = 5.5
FF_DT = 0.025

CLK_OFFSET_Y = 4
CLK_FAR_OFFSET_Y = 16
CLK_A_MU = (0.0, 7.5)
CLK_B_MU = (9.0, 16.5)
CLK_DT = 0.04
CLK_T_END = 80.0

# 4. Independent physical Yukawa-screening ruler (H7)
RULER_MU_UNIF = 0.30
RULER_MU_BOWL = 1.00
RULER_CLK_MU = 1.60
RULER_DT = 0.025
RULER_T_END = 36.0

# 5. Unpinned (src_mask == 0) active living 3D XY + Bessel CLR Tolman sources (H8, H9)
ACT_E0 = 0.012
ACT_SUBCHAINS = 2       # 2 quadrature-paired (cos, sin) chains = 4 trajectories per source/block
ACT_THERM0 = 80
ACT_EQ_EP = 70
ACT_PROD_EP = 80
ACT_N_MAT = 20
ACT_DT_MAT = 0.025
ACT_N_SW = 3
ACT_N_OR = 2
ACT_ETA_DT = 0.45

WF_SIGMA = 2.0
WF_MU_HEAVY = 2.80
WF_PROD_EP = 24
WF_N_MAT = 16

# 6. Autonomous closed 3-flow Strang-Yoshida-4 two-body recoil (H10)
TB_SIGMA = 2.20
TB_Y_A = 7
TB_Y_B = 17
TB_E_A = 0.040
TB_E_B = 0.080
TB_MU_EQ = 2.80
TB_MIX_E = 0.040
TB_MIX_MU_A = 0.80
TB_MIX_MU_B = 2.80
TB_DT = 0.016
TB_T_END_EQ = 8.0
TB_T_END_MIX = 6.0
TB_MEAS_STRIDE = 25


# ---------------------------------------------------------------------------
# Flying packet spectral calibration & construction
# ---------------------------------------------------------------------------

def _zodd_spectrum(kx: float, mu: float, Nx: int = NX_FLY, Ny: int = NY_FLY, Nz: int = NZ_FLY,
                   b: float = IMPACT_B, bz: float = Z_NODE_OFFSET,
                   sx: float = SIGMA_X, sw: float = SIGMA_W) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    x0, y0, z0 = Nx // 2, Ny // 2, Nz // 2
    xs = (np.arange(Nx) - x0).astype(np.float64)
    ys = (np.arange(Ny) - y0).astype(np.float64)
    zs = (np.arange(Nz) - z0).astype(np.float64)
    gx = np.exp(-0.5 * (xs / sx) ** 2) * np.exp(1j * kx * xs)
    gy = np.exp(-0.5 * ((ys - b) / sw) ** 2)
    gz = np.exp(-0.5 * ((zs - bz) / sw) ** 2) - np.exp(-0.5 * ((zs + bz) / sw) ** 2)
    psi0 = gx[:, None, None] * gy[None, :, None] * gz[None, None, :]
    pk = np.fft.fftn(psi0)
    qx = 2.0 * math.pi * np.fft.fftfreq(Nx)
    qy = 2.0 * math.pi * np.fft.fftfreq(Ny)
    qz = 2.0 * math.pi * np.fft.fftfreq(Nz)
    pk[~((qx > 1e-12) & (qx < math.pi - 1e-12)), :, :] = 0.0
    D = 4.0 * (
        np.sin(0.5 * qx)[:, None, None] ** 2
        + np.sin(0.5 * qy)[None, :, None] ** 2
        + np.sin(0.5 * qz)[None, None, :] ** 2
    )
    w2 = mu * mu + D
    return pk, qx, D, w2


def spectral_packet_stats(kx: float, mu: float) -> dict[str, float]:
    pk, qx, D, w2 = _zodd_spectrum(kx, mu)
    W = np.abs(pk) ** 2
    w = np.sqrt(w2)
    sin_x = np.sin(qx)[:, None, None]
    E_w = W * w2
    E_tot = float(np.sum(E_w))
    vg_eff = float(np.sum(W * w * sin_x) / E_tot)
    fm = float(np.sum(W * D) / E_tot)
    vx = np.divide(sin_x, w, out=np.zeros_like(w), where=w > 1e-15)
    slow_frac = float(np.sum(E_w[vx < 0.20]) / E_tot)
    return {"kx": float(kx), "mu": float(mu), "vg_eff": vg_eff, "kinetic_fraction_fm": fm, "slow_tail_frac": slow_frac}


def calibrate_flying_species() -> dict[str, dict[str, Any]]:
    """Exact 3D matched-speed calibration anchoring mass_light (mu=1.30) to mass_heavy (kx=1.13, mu=1.57)."""
    st_h = spectral_packet_stats(KX_HEAVY, MU_HEAVY)
    vg_target = st_h["vg_eff"]
    kx_l = brentq(lambda k: spectral_packet_stats(k, MU_LIGHT)["vg_eff"] - vg_target, 0.20, 1.45, xtol=1e-11)
    specs = {}
    for name, kx, mu, t0, t1 in [
        ("null", KX_NULL, 0.0, T_WINDOW_NULL[0], T_WINDOW_NULL[1]),
        ("mass_light", kx_l, MU_LIGHT, T_WINDOW_MASS[0], T_WINDOW_MASS[1]),
        ("mass_heavy", KX_HEAVY, MU_HEAVY, T_WINDOW_MASS[0], T_WINDOW_MASS[1]),
    ]:
        st = spectral_packet_stats(kx, mu)
        st.update(name=name, t0=float(t0), t1=float(t1))
        specs[name] = st
    return specs


def build_flying_packet(kx: float, mu: float, t0: float, dt: float = DT_FLY,
                        amp: float = AMP_PRIM) -> tuple[np.ndarray, np.ndarray]:
    pk, _, _, w2 = _zodd_spectrum(kx, mu)
    w = np.sqrt(w2)
    wv = (2.0 / dt) * np.arcsin(0.5 * dt * w)
    ph = np.exp(-1j * wv * t0)
    vf = -1j * np.sin(wv * dt) / dt
    th = np.ascontiguousarray(amp * np.real(np.fft.ifftn(pk * ph)), dtype=np.float64)
    p = np.ascontiguousarray(amp * np.real(np.fft.ifftn(pk * ph * vf)), dtype=np.float64)
    return th, p


# ---------------------------------------------------------------------------
# 1. Living bowl generation on L = 24 at collapse-free t_near = 1.04
# ---------------------------------------------------------------------------

def generate_living_bowl_block(
    lib: ctypes.CDLL,
    op_near: dict[str, float],
    block_id: int,
    stage_id: int = 2,
    schedule: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Generate ONE independent paired-CRN L=24 living bowl block at t_near=1.04."""
    sched = schedule or BOWL_SCHED
    L = L_BOX
    Nb = 3 * L * L * L
    dp = ctypes.POINTER(ctypes.c_double)
    src = make_star_mask(L, H_BOWL)
    k0, k1 = make_philox_key(stage_id, block_id, sub_id=0)

    K_mean = np.zeros(Nb, dtype=np.float64)
    K_early = np.zeros(Nb, dtype=np.float64)
    K_late = np.zeros(Nb, dtype=np.float64)
    K_final = np.zeros(Nb, dtype=np.float64)
    min_K_all = ctypes.c_double()
    min_K_tail = ctypes.c_double()
    max_step = ctypes.c_double()
    tail_len = sched["n_epochs"] - sched["n_discard"]
    tail_series = np.zeros(tail_len, dtype=np.float64)

    lib.run_living_3d_sim(
        L, op_near["beta_eq"], op_near["K_eq"], op_near["c_mean"], src.ctypes.data_as(dp),
        sched["n_therm0"], sched["n_epochs"], sched["n_discard"],
        sched["sweeps_per_ep"], sched["n_or"], sched["eta_dt"], k0, k1,
        K_mean.ctypes.data_as(dp), K_early.ctypes.data_as(dp), K_late.ctypes.data_as(dp),
        K_final.ctypes.data_as(dp), ctypes.byref(min_K_all), ctypes.byref(min_K_tail),
        ctypes.byref(max_step), tail_series.ctypes.data_as(dp),
    )

    K_sym = np.zeros(Nb, dtype=np.float64)
    lib.project_oh_3d(L, K_mean.ctypes.data_as(dp), K_sym.ctypes.data_as(dp))

    K_eq = op_near["K_eq"]
    K_raw_4 = K_mean.reshape(L, L, L, 3)
    K_sym_4 = K_sym.reshape(L, L, L, 3)
    K_early_4 = K_early.reshape(L, L, L, 3)
    K_late_4 = K_late.reshape(L, L, L, 3)

    sh_sym = extract_shell_profile((K_eq - K_sym_4) / K_eq, max_shell=8)
    sh_e = extract_shell_profile((K_eq - K_early_4) / K_eq, max_shell=3)
    sh_l = extract_shell_profile((K_eq - K_late_4) / K_eq, max_shell=3)
    early_13 = float(np.mean([sh_e["shell_1"], sh_e["shell_2"], sh_e["shell_3"]]))
    late_13 = float(np.mean([sh_l["shell_1"], sh_l["shell_2"], sh_l["shell_3"]]))
    stat_mis = abs(late_13 - early_13) / max(abs(0.5 * (late_13 + early_13)), 1e-30)

    # Canonical scalar projection preserving exact site means
    K_sc_norm = project_scalar_canonical(K_sym_4 / K_eq)
    site_err = float(np.max(np.abs(site_mean_3d(K_sc_norm) - site_mean_3d(K_sym_4 / K_eq))))

    return {
        "block": int(block_id),
        "philox_key": [int(k0), int(k1)],
        "K_eq": float(K_eq),
        "min_K_all": float(min_K_all.value),
        "min_K_tail": float(min_K_tail.value),
        "max_step_tail": float(max_step.value),
        "early_shell_1_to_3": early_13,
        "late_shell_1_to_3": late_13,
        "stationarity_rel_mismatch": float(stat_mis),
        "site_mean_preservation_err": site_err,
        "shells": sh_sym,
        "K_raw": K_raw_4,
        "K_sym": K_sym_4,
        "K_sc_phys": K_sc_norm * K_eq,
        "K_final": K_final.reshape(L, L, L, 3),
    }


# ---------------------------------------------------------------------------
# 2. Unified Flying Probe + Exact Discrete Tangents (H2, H3, H4)
# ---------------------------------------------------------------------------

def run_flying_probe_one(
    lib: ctypes.CDLL,
    th0: np.ndarray,
    p0: np.ndarray,
    Kpack: tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray],
    mu: float,
    is_dual: bool,
    t0: float,
    t1: float,
    dt: float = DT_FLY,
    planes_rel: tuple[int, int, int] = PLANES_REL,
    linear_mode: int = 0,
) -> dict[str, Any]:
    Nx, Ny, Nz = th0.shape
    x0, y0 = Nx // 2, Ny // 2
    Kx, Ky, Kz, Ssite = Kpack
    has_r = 1 if mu > 0.0 else 0
    Rs = np.ascontiguousarray((mu * mu) * (np.ones_like(Ssite) if is_dual else Ssite) if has_r else np.zeros_like(Ssite))
    n_steps = int(round((t1 - t0) / dt))
    pl = (ctypes.c_int * 3)(x0 + planes_rel[0], x0 + planes_rel[1], x0 + planes_rel[2])
    S, ST, SY = [(ctypes.c_double * 3)() for _ in range(3)]
    H0, He, dr, drm, Px0, dPy = [ctypes.c_double() for _ in range(6)]
    dp = ctypes.POINTER(ctypes.c_double)
    lib.run_probe_unified(
        Nx, Ny, Nz,
        th0.ctypes.data_as(dp), p0.ctypes.data_as(dp),
        np.ascontiguousarray(Kx).ctypes.data_as(dp), np.ascontiguousarray(Ky).ctypes.data_as(dp),
        np.ascontiguousarray(Kz).ctypes.data_as(dp), np.ascontiguousarray(Ssite).ctypes.data_as(dp),
        Rs.ctypes.data_as(dp), 1 if is_dual else 0, has_r, linear_mode,
        t0, dt, n_steps, pl, y0,
        S, ST, SY, ctypes.byref(H0), ctypes.byref(He), ctypes.byref(dr), ctypes.byref(drm),
        ctypes.byref(Px0), ctypes.byref(dPy), None, None, None, None,
    )
    Sl = [float(S[i]) for i in range(3)]
    T = [float(ST[i]) / Sl[i] for i in range(3)]
    Y = [float(SY[i]) / Sl[i] for i in range(3)]
    return {
        "H0": float(H0.value),
        "He": float(He.value),
        "max_rel_H_drift": float(dr.value),
        "max_rel_Hmod_drift": float(drm.value),
        "Px0": float(Px0.value),
        "daP": float(dPy.value / Px0.value),
        "daY": float((Y[2] - Y[1]) / (planes_rel[2] - planes_rel[1])),
        "T12": float(T[1] - T[0]),
        "T18": float(T[2] - T[0]),
        "flux_ratio": float(Sl[2] / Sl[0]),
        "S_tot": Sl,
    }


def run_flying_tangent_one(
    lib: ctypes.CDLL,
    th0: np.ndarray,
    p0: np.ndarray,
    Kpack: tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray],
    mu: float,
    mode: str,
    t0: float,
    t1: float,
    dt: float = DT_FLY,
    planes_rel: tuple[int, int, int] = PLANES_REL,
) -> dict[str, float]:
    """Exact discrete KDK tangent around flat s=1 for mode in {'dual', 'lapse', 'legacy_2b'}."""
    Nx, Ny, Nz = th0.shape
    x0, y0 = Nx // 2, Ny // 2
    Kx, Ky, Kz, Ssite = Kpack
    dKx = np.ascontiguousarray(Kx - 1.0, dtype=np.float64)
    dKy = np.ascontiguousarray(Ky - 1.0, dtype=np.float64)
    dKz = np.ascontiguousarray(Kz - 1.0, dtype=np.float64)
    dS = np.ascontiguousarray(Ssite - 1.0, dtype=np.float64)
    has_r = 1.0 if mu > 0.0 else 0.0
    if mode == "dual":
        ks, bs, rs = 1.0, 1.0, 0.0
    elif mode == "lapse":
        ks, bs, rs = 0.0, 1.0, has_r
    elif mode == "legacy_2b":
        ks, bs, rs = 0.0, 2.0, has_r
    else:
        raise ValueError(mode)
    n_steps = int(round((t1 - t0) / dt))
    pl = (ctypes.c_int * 3)(x0 + planes_rel[0], x0 + planes_rel[1], x0 + planes_rel[2])
    S0, ST0, SY0, dSo, dSTo, dSYo = [(ctypes.c_double * 3)() for _ in range(6)]
    Px0, dPy = ctypes.c_double(), ctypes.c_double()
    dp = ctypes.POINTER(ctypes.c_double)
    lib.run_tangent_unified(
        Nx, Ny, Nz,
        th0.ctypes.data_as(dp), p0.ctypes.data_as(dp),
        dKx.ctypes.data_as(dp), dKy.ctypes.data_as(dp), dKz.ctypes.data_as(dp), dS.ctypes.data_as(dp),
        mu * mu, ks, bs, rs, t0, dt, n_steps, pl, y0,
        S0, ST0, SY0, dSo, dSTo, dSYo, ctypes.byref(Px0), ctypes.byref(dPy),
    )
    dT = [(float(dSTo[i]) * float(S0[i]) - float(ST0[i]) * float(dSo[i])) / (float(S0[i]) ** 2) for i in range(3)]
    dY = [(float(dSYo[i]) * float(S0[i]) - float(SY0[i]) * float(dSo[i])) / (float(S0[i]) ** 2) for i in range(3)]
    return {
        "daP": float(dPy.value / Px0.value),
        "daY": float((dY[2] - dY[1]) / (planes_rel[2] - planes_rel[1])),
        "dT12": float(dT[1] - dT[0]),
        "dT18": float(dT[2] - dT[0]),
    }


def build_flat_flying_baselines(
    lib: ctypes.CDLL,
    species: dict[str, dict[str, Any]],
) -> tuple[dict[str, tuple[np.ndarray, np.ndarray]], dict[str, dict[str, Any]]]:
    """Pre-build packets and exact flat baselines ONCE in parallel (identical for dual and lapse)."""
    from concurrent.futures import ThreadPoolExecutor

    ones = np.ones((NX_FLY, NY_FLY, NZ_FLY), dtype=np.float64)
    K_flat = (ones, ones, ones, ones)
    packets: dict[str, tuple[np.ndarray, np.ndarray]] = {}
    for name, sp in species.items():
        packets[name] = build_flying_packet(sp["kx"], sp["mu"], sp["t0"], dt=DT_FLY)

    def _run_flat(item):
        name, sp = item
        th0, p0 = packets[name]
        return name, run_flying_probe_one(lib, th0, p0, K_flat, sp["mu"], True, sp["t0"], sp["t1"], dt=DT_FLY)

    with ThreadPoolExecutor(max_workers=len(species)) as pool:
        flats = dict(pool.map(_run_flat, species.items()))
    return packets, flats


def run_flying_block(
    lib: ctypes.CDLL,
    bowl: dict[str, Any],
    species: dict[str, dict[str, Any]],
    packets: dict[str, tuple[np.ndarray, np.ndarray]],
    flats: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    """Run paired dual vs lapse flying probes + all three exact discrete tangents on ONE living bowl."""
    Kpack = embed_bowl(lib, bowl["K_sc_phys"], bowl["K_eq"], NX_FLY, NY_FLY, NZ_FLY, R_CUT)
    out: dict[str, Any] = {}
    for name, sp in species.items():
        th0, p0 = packets[name]
        fl = flats[name]
        mu, t0, t1 = sp["mu"], sp["t0"], sp["t1"]
        r_dual = run_flying_probe_one(lib, th0, p0, Kpack, mu, True, t0, t1, dt=DT_FLY)
        r_lapse = run_flying_probe_one(lib, th0, p0, Kpack, mu, False, t0, t1, dt=DT_FLY)
        t_dual = run_flying_tangent_one(lib, th0, p0, Kpack, mu, "dual", t0, t1, dt=DT_FLY)
        t_lapse = run_flying_tangent_one(lib, th0, p0, Kpack, mu, "lapse", t0, t1, dt=DT_FLY)
        t_leg2b = run_flying_tangent_one(lib, th0, p0, Kpack, mu, "legacy_2b", t0, t1, dt=DT_FLY)
        out[name] = {
            "dual": {
                "daP": r_dual["daP"] - fl["daP"],
                "daY": r_dual["daY"] - fl["daY"],
                "dT12": r_dual["T12"] - fl["T12"],
                "dT18": r_dual["T18"] - fl["T18"],
                "flux_ratio": r_dual["flux_ratio"],
                "max_rel_H_drift": r_dual["max_rel_H_drift"],
                "max_rel_Hmod_drift": r_dual["max_rel_Hmod_drift"],
            },
            "lapse": {
                "daP": r_lapse["daP"] - fl["daP"],
                "daY": r_lapse["daY"] - fl["daY"],
                "dT12": r_lapse["T12"] - fl["T12"],
                "dT18": r_lapse["T18"] - fl["T18"],
                "flux_ratio": r_lapse["flux_ratio"],
                "max_rel_H_drift": r_lapse["max_rel_H_drift"],
                "max_rel_Hmod_drift": r_lapse["max_rel_Hmod_drift"],
            },
            "born_dual": t_dual,
            "born_lapse": t_lapse,
            "born_legacy_2b": t_leg2b,
        }
    return out


# ---------------------------------------------------------------------------
# 3. Resting Free-Fall WEP (H5) & Fixed-Coordinate 11^3 Bound Clocks (H6)
# ---------------------------------------------------------------------------

def build_resting_freefall_packets() -> dict[float, list[tuple[np.ndarray, np.ndarray]]]:
    N = N_COMP
    c0 = N // 2
    xs = (np.arange(N) - c0).astype(np.float64)
    ys = (np.arange(N) - c0 - FF_OFFSET_Y).astype(np.float64)
    zs = (np.arange(N) - c0).astype(np.float64)
    env = np.exp(-0.5 * (xs[:, None, None] ** 2 + ys[None, :, None] ** 2 + zs[None, None, :] ** 2) / (FF_SIGMA ** 2))
    env /= np.linalg.norm(env)
    q_cos = np.ascontiguousarray(AMP_PRIM * env, dtype=np.float64)
    z_arr = np.zeros_like(q_cos)
    out = {}
    for mu in (FF_MU_1, FF_MU_2):
        # Quadrature pair: (q, 0) and (0, mu * q)
        p_sin = np.ascontiguousarray(mu * q_cos, dtype=np.float64)
        out[mu] = [(q_cos, z_arr), (z_arr, p_sin)]
    return out


def run_freefall_block(
    lib: ctypes.CDLL,
    bowl: dict[str, Any],
    ff_packets: dict[float, list[tuple[np.ndarray, np.ndarray]]],
) -> dict[str, Any]:
    """Paired dual vs lapse resting free-fall WEP on 32^3 with flat subtraction."""
    N = N_COMP
    y0 = N // 2
    Kpack = embed_bowl(lib, bowl["K_sc_phys"], bowl["K_eq"], N, N, N, R_CUT)
    ones = np.ones((N, N, N), dtype=np.float64)
    Kflat = (ones, ones, ones, ones)
    n_steps = int(round(FF_T_END / FF_DT))
    dp = ctypes.POINTER(ctypes.c_double)

    def _run_pair(kp, mu, is_dual):
        dy_list, dPy_list = [], []
        for q0, p0 in ff_packets[mu]:
            Kx, Ky, Kz, Ssite = kp
            Rs = np.ascontiguousarray((mu * mu) * (ones if is_dual else Ssite))
            H0, He, dr, drm, Px0, dPy, yc0, yce = [ctypes.c_double() for _ in range(8)]
            lib.run_probe_unified(
                N, N, N, q0.ctypes.data_as(dp), p0.ctypes.data_as(dp),
                Kx.ctypes.data_as(dp), Ky.ctypes.data_as(dp), Kz.ctypes.data_as(dp),
                Ssite.ctypes.data_as(dp), Rs.ctypes.data_as(dp),
                1 if is_dual else 0, 1, 0, 0.0, FF_DT, n_steps, None, y0,
                None, None, None, ctypes.byref(H0), ctypes.byref(He), ctypes.byref(dr), ctypes.byref(drm),
                ctypes.byref(Px0), ctypes.byref(dPy), ctypes.byref(yc0), ctypes.byref(yce), None, None,
            )
            dy_list.append(float(yce.value - yc0.value))
            dPy_list.append(float(dPy.value / H0.value))
        return float(np.mean(dy_list)), float(np.mean(dPy_list))

    out: dict[str, Any] = {}
    for tag, is_dual in [("dual", True), ("lapse", False)]:
        d1_b, p1_b = _run_pair(Kpack, FF_MU_1, is_dual)
        d1_f, p1_f = _run_pair(Kflat, FF_MU_1, is_dual)
        d2_b, p2_b = _run_pair(Kpack, FF_MU_2, is_dual)
        d2_f, p2_f = _run_pair(Kflat, FF_MU_2, is_dual)
        a1 = 2.0 * (d1_b - d1_f) / (FF_T_END ** 2)
        a2 = 2.0 * (d2_b - d2_f) / (FF_T_END ** 2)
        out[tag] = {
            "a_m1": a1,
            "a_m2": a2,
            "wep_ratio": float(a2 / a1) if abs(a1) > 1e-30 else 0.0,
            "wep_rel_diff": float(abs(a2 - a1) / max(abs(0.5 * (a1 + a2)), 1e-30)),
            "dPy_over_H_m1": p1_b - p1_f,
            "dPy_over_H_m2": p2_b - p2_f,
        }
    return out


def build_bound_clock_eigenvector() -> dict[str, Any]:
    """Exact 11^3 Dirichlet ground eigenvector shared by Clock A (bond-rich) and Clock B (rung-rich)."""
    M = 11
    ch = M // 2
    n3 = M ** 3
    # Assemble sparse-like exact 11^3 Dirichlet Laplacian + central defect via power/lanczos
    from scipy.sparse import lil_matrix
    from scipy.sparse.linalg import eigsh

    H = lil_matrix((n3, n3), dtype=np.float64)
    def _id(x, y, z): return (x * M + y) * M + z
    for x in range(M):
        for y in range(M):
            for z in range(M):
                k = _id(x, y, z)
                H[k, k] = 6.0 + (CLK_A_MU[0] if (x == ch and y == ch and z == ch) else CLK_A_MU[1])
                for dx, dy, dz in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)):
                    nx, ny, nz = x + dx, y + dy, z + dz
                    if 0 <= nx < M and 0 <= ny < M and 0 <= nz < M:
                        H[k, _id(nx, ny, nz)] = -1.0
    # Deterministic starting vector for bit-exact cross-process ARPACK replay
    cc = np.arange(M, dtype=np.float64) - ch
    v0_init = np.exp(-0.25 * (cc[:, None, None] ** 2 + cc[None, :, None] ** 2 + cc[None, None, :] ** 2)).reshape(-1)
    vals, vecs = eigsh(H.tocsr(), k=1, which="SM", v0=v0_init, tol=1e-13)
    lamA = float(vals[0])
    v = vecs[:, 0].reshape(M, M, M)
    if v[ch, ch, ch] < 0.0:
        v = -v
    v /= np.linalg.norm(v)
    # Compute exact bond vs rung fraction of v on 11^3 Dirichlet
    e_rung_A = float(np.sum(np.where((np.arange(M)[:,None,None]==ch)&(np.arange(M)[None,:,None]==ch)&(np.arange(M)[None,None,:]==ch), CLK_A_MU[0], CLK_A_MU[1]) * (v ** 2)))
    e_bond = lamA - e_rung_A
    lamB = lamA + (CLK_B_MU[0] - CLK_A_MU[0])
    fA = float(e_bond / lamA)
    fB = float(e_bond / lamB)
    return {
        "v11": v,
        "lamA": lamA,
        "lamB": lamB,
        "wA": math.sqrt(lamA),
        "wB": math.sqrt(lamB),
        "fA": fA,
        "fB": fB,
        "exact_dual_split_ratio": float((1.0 + fA) / (1.0 + fB)),
    }


def _extract_osc_frequency(sig: np.ndarray, dt: float) -> float:
    """High-precision frequency estimator from cos(w*t) projection via Hann-windowed parabolic FFT + cosine LS."""
    n = len(sig)
    t = np.arange(n, dtype=np.float64) * dt
    win = np.hanning(n)
    spec = np.abs(np.fft.rfft(sig * win))
    k_pk = int(np.argmax(spec[1:]) + 1)
    # 3-point parabolic refinement around FFT peak
    if 1 <= k_pk < len(spec) - 1:
        y0, y1, y2 = math.log(max(spec[k_pk - 1], 1e-30)), math.log(max(spec[k_pk], 1e-30)), math.log(max(spec[k_pk + 1], 1e-30))
        dk = 0.5 * (y0 - y2) / (y0 - 2.0 * y1 + y2)
    else:
        dk = 0.0
    w_init = 2.0 * math.pi * (k_pk + dk) / (n * dt)
    # 1D golden-section refinement of nonlinear least-squares fit a*cos(w*t) + b*sin(w*t)
    def _res(w: float) -> float:
        c, s = np.cos(w * t), np.sin(w * t)
        A = np.column_stack([c, s])
        coef, *_ = np.linalg.lstsq(A, sig, rcond=None)
        r = sig - A @ coef
        return float(np.dot(r, r))
    dw = 2.0 * math.pi / (n * dt) * 0.25
    lo, hi = w_init - dw, w_init + dw
    gr = (math.sqrt(5.0) - 1.0) / 2.0
    for _ in range(42):
        m1 = hi - gr * (hi - lo)
        m2 = lo + gr * (hi - lo)
        if _res(m1) < _res(m2):
            hi = m2
        else:
            lo = m1
    return 0.5 * (lo + hi)


def run_clocks_block(
    lib: ctypes.CDLL,
    bowl: dict[str, Any],
    clk_meta: dict[str, Any],
) -> dict[str, Any]:
    """Fixed-coordinate 11^3-in-32^3 Clocks A & B at near (y=+4) vs far (y=+16) in BOTH dual and lapse,
    plus generalized Rayleigh quotient verification."""
    N = N_COMP
    c0 = N // 2
    M = 11
    mh = M // 2
    v11 = clk_meta["v11"]
    Kpack = embed_bowl(lib, bowl["K_sc_phys"], bowl["K_eq"], N, N, N, R_CUT)
    Kx, Ky, Kz, Ssite = Kpack
    n_steps = int(round(CLK_T_END / CLK_DT))
    dp = ctypes.POINTER(ctypes.c_double)

    def _embed_clock(y_off: int, mu_pair: tuple[float, float]) -> tuple[np.ndarray, np.ndarray]:
        cy = (c0 + y_off) % N
        v32 = np.zeros((N, N, N), dtype=np.float64)
        mu2 = np.full((N, N, N), mu_pair[1], dtype=np.float64)
        mu2[c0, cy, c0] = mu_pair[0]
        for dx in range(-mh, mh + 1):
            for dy in range(-mh, mh + 1):
                for dz in range(-mh, mh + 1):
                    v32[(c0 + dx) % N, (cy + dy) % N, (c0 + dz) % N] = v11[dx + mh, dy + mh, dz + mh]
        return np.ascontiguousarray(v32), np.ascontiguousarray(mu2)

    def _rayleigh_shift(v32: np.ndarray, mu2: np.ndarray, lam: float, is_dual: bool) -> float:
        dx = np.roll(v32, -1, 0) - v32
        dy = np.roll(v32, -1, 1) - v32
        dz = np.roll(v32, -1, 2) - v32
        dL = float(np.sum((Kx - 1.0) * dx * dx + (Ky - 1.0) * dy * dy + (Kz - 1.0) * dz * dz))
        if is_dual:
            # rho = 1/Ssite => delta rho = -(Ssite - 1), d(ln w) = dL/(2*lam) + 0.5 * <v, (Ssite-1) v>
            return dL / (2.0 * lam) + 0.5 * float(np.sum((Ssite - 1.0) * v32 * v32))
        else:
            dR = float(np.sum((Ssite - 1.0) * mu2 * v32 * v32))
            return (dL + dR) / (2.0 * lam)

    out: dict[str, Any] = {}
    for tag, is_dual in [("dual", True), ("lapse", False)]:
        shifts, ray_shifts = {}, {}
        for cname, mpair, lam in [("A", CLK_A_MU, clk_meta["lamA"]), ("B", CLK_B_MU, clk_meta["lamB"])]:
            freqs = {}
            for pos, y_off in [("near", CLK_OFFSET_Y), ("far", CLK_FAR_OFFSET_Y)]:
                v32, mu2 = _embed_clock(y_off, mpair)
                q0 = np.ascontiguousarray(AMP_PRIM * v32)
                p0 = np.zeros_like(q0)
                Rs = np.ascontiguousarray(mu2 if is_dual else (mu2 * Ssite))
                proj = np.zeros(n_steps + 1, dtype=np.float64)
                H0, He, dr, drm = [ctypes.c_double() for _ in range(4)]
                lib.run_probe_unified(
                    N, N, N, q0.ctypes.data_as(dp), p0.ctypes.data_as(dp),
                    Kx.ctypes.data_as(dp), Ky.ctypes.data_as(dp), Kz.ctypes.data_as(dp),
                    Ssite.ctypes.data_as(dp), Rs.ctypes.data_as(dp),
                    1 if is_dual else 0, 1, 0, 0.0, CLK_DT, n_steps, None, c0,
                    None, None, None, ctypes.byref(H0), ctypes.byref(He), ctypes.byref(dr), ctypes.byref(drm),
                    None, None, None, None, v32.ctypes.data_as(dp), proj.ctypes.data_as(dp),
                )
                freqs[pos] = _extract_osc_frequency(proj, CLK_DT)
                if pos == "near":
                    ray_near = _rayleigh_shift(v32, mu2, lam, is_dual)
                else:
                    ray_far = _rayleigh_shift(v32, mu2, lam, is_dual)
            shifts[cname] = float((freqs["near"] - freqs["far"]) / freqs["far"])
            ray_shifts[cname] = float(ray_near - ray_far)
        split = float(shifts["A"] / shifts["B"]) if abs(shifts["B"]) > 1e-30 else 0.0
        ray_split = float(ray_shifts["A"] / ray_shifts["B"]) if abs(ray_shifts["B"]) > 1e-30 else 0.0
        out[tag] = {
            "shift_A": shifts["A"],
            "shift_B": shifts["B"],
            "split_ratio": split,
            "rayleigh_shift_A": ray_shifts["A"],
            "rayleigh_shift_B": ray_shifts["B"],
            "rayleigh_split_ratio": ray_split,
            "rayleigh_rel_err": float(abs(split - ray_split) / max(abs(ray_split), 1e-30)),
        }
    return out


# ---------------------------------------------------------------------------
# 4. Independent Physical Yukawa-Screening Ruler & Operational c_local (H7)
# ---------------------------------------------------------------------------

def run_physical_ruler_block(
    lib: ctypes.CDLL,
    calib: dict[str, Any],
    bowl: dict[str, Any],
    L: int = L_BOX,
) -> dict[str, Any]:
    """H7 non-tautological physical ruler:
    1) Solve independent static massive Yukawa species (mu_r = 0.30) on uniform living-calibrated
       shifts s_lo = K_lo/K_near, 1.0, s_hi = K_hi/K_near via exact 3D CG (< 1e-13) -> fit ell_ruler(s).
    2) Independently measure separate rest clock w_rest(s) and massless wave speed c_coord(s) in time
       domain via run_probe_unified (ZERO modification to propagation Hamiltonian!).
    3) Compute operational local speed of light c_local = (c_coord/c0) / ((ell_ruler/ell0)*(w_rest/w0)).
    4) Also measure local Yukawa screening contraction inside the real spatially varying living bowl."""
    dp = ctypes.POINTER(ctypes.c_double)
    s_lo = float(calib["helicity_lo"]["K_eq"] / calib["near"]["K_eq"])
    s_hi = float(calib["helicity_hi"]["K_eq"] / calib["near"]["K_eq"])
    s_vals = {"lo": s_lo, "ref": 1.0, "hi": s_hi}

    # Planar sheet source at x = 0 on periodic L^3 (exact 1D Yukawa profile in 3D solver)
    rhs_plane = np.zeros((L, L, L), dtype=np.float64)
    rhs_plane[0, :, :] = 1.0
    rhs_plane = np.ascontiguousarray(rhs_plane)

    # Rest clock (uniform mode k=0, mu = RULER_CLK_MU) and low-k massless wave (kx = 2*pi/L, mu=0)
    n_steps = int(round(RULER_T_END / RULER_DT))
    v_unif = np.full((L, L, L), 1.0 / math.sqrt(L ** 3), dtype=np.float64)
    xs = np.arange(L, dtype=np.float64)
    k1 = 2.0 * math.pi / float(L)
    v_wave = np.cos(k1 * xs)[:, None, None] * np.ones((1, L, L), dtype=np.float64)
    v_wave /= np.linalg.norm(v_wave)
    v_wave = np.ascontiguousarray(v_wave)
    q_clk0 = np.ascontiguousarray(AMP_PRIM * v_unif)
    q_wav0 = np.ascontiguousarray(AMP_PRIM * v_wave)
    z0 = np.zeros_like(q_clk0)

    out: dict[str, Any] = {"s_lo": s_lo, "s_hi": s_hi}
    max_cg_res = 0.0
    for tag, is_dual in [("dual", True), ("lapse", False)]:
        ell_d, wclk_d, cwav_d = {}, {}, {}
        for sk, sv in s_vals.items():
            Karr = np.full((L, L, L), sv, dtype=np.float64)
            Meff = np.ones((L, L, L), dtype=np.float64) if is_dual else Karr
            sol = np.zeros((L, L, L), dtype=np.float64)
            rres = ctypes.c_double()
            iters = ctypes.c_int()
            lib.solve_yukawa_3d_cg(
                L, Karr.ctypes.data_as(dp), Karr.ctypes.data_as(dp), Karr.ctypes.data_as(dp),
                Meff.ctypes.data_as(dp), RULER_MU_UNIF ** 2, rhs_plane.ctypes.data_as(dp),
                2000, 1e-13, sol.ctypes.data_as(dp), ctypes.byref(rres), ctypes.byref(iters),
            )
            max_cg_res = max(max_cg_res, float(rres.value))
            G1 = np.mean(sol, axis=(1, 2))
            kaps = [math.acosh(max(1.0, (G1[x - 1] + G1[x + 1]) / (2.0 * G1[x]))) for x in range(2, L // 2 - 2)]
            ell_d[sk] = 1.0 / float(np.mean(kaps))

            # Independent rest clock time-domain measurement
            Rs_clk = np.full((L, L, L), (RULER_CLK_MU ** 2) * (1.0 if is_dual else sv), dtype=np.float64)
            proj_c = np.zeros(n_steps + 1, dtype=np.float64)
            H0, He, dr, drm = [ctypes.c_double() for _ in range(4)]
            lib.run_probe_unified(
                L, L, L, q_clk0.ctypes.data_as(dp), z0.ctypes.data_as(dp),
                Karr.ctypes.data_as(dp), Karr.ctypes.data_as(dp), Karr.ctypes.data_as(dp),
                Karr.ctypes.data_as(dp), Rs_clk.ctypes.data_as(dp),
                1 if is_dual else 0, 1, 0, 0.0, RULER_DT, n_steps, None, L // 2,
                None, None, None, ctypes.byref(H0), ctypes.byref(He), ctypes.byref(dr), ctypes.byref(drm),
                None, None, None, None, v_unif.ctypes.data_as(dp), proj_c.ctypes.data_as(dp),
            )
            wclk_d[sk] = _extract_osc_frequency(proj_c, RULER_DT)

            # Independent massless propagating wave speed measurement (k = 2*pi/L)
            Rs_z = np.zeros((L, L, L), dtype=np.float64)
            proj_w = np.zeros(n_steps + 1, dtype=np.float64)
            lib.run_probe_unified(
                L, L, L, q_wav0.ctypes.data_as(dp), z0.ctypes.data_as(dp),
                Karr.ctypes.data_as(dp), Karr.ctypes.data_as(dp), Karr.ctypes.data_as(dp),
                Karr.ctypes.data_as(dp), Rs_z.ctypes.data_as(dp),
                1 if is_dual else 0, 0, 0, 0.0, RULER_DT, n_steps, None, L // 2,
                None, None, None, ctypes.byref(H0), ctypes.byref(He), ctypes.byref(dr), ctypes.byref(drm),
                None, None, None, None, v_wave.ctypes.data_as(dp), proj_w.ctypes.data_as(dp),
            )
            cwav_d[sk] = _extract_osc_frequency(proj_w, RULER_DT) / (2.0 * math.sin(0.5 * k1))

        d_lns = math.log(s_hi / s_lo)
        slope_ruler = math.log(ell_d["hi"] / ell_d["lo"]) / d_lns
        slope_wclk = math.log(wclk_d["hi"] / wclk_d["lo"]) / d_lns
        slope_cwav = math.log(cwav_d["hi"] / cwav_d["lo"]) / d_lns
        # Fixed-coordinate apparent speed shift vs measured physical-ruler local speed shift
        c_fixed_lo = (cwav_d["lo"] / cwav_d["ref"]) / (wclk_d["lo"] / wclk_d["ref"])
        c_local_lo = c_fixed_lo / (ell_d["lo"] / ell_d["ref"])
        c_fixed_hi = (cwav_d["hi"] / cwav_d["ref"]) / (wclk_d["hi"] / wclk_d["ref"])
        c_local_hi = c_fixed_hi / (ell_d["hi"] / ell_d["ref"])
        slope_c_fixed = math.log(c_fixed_hi / c_fixed_lo) / d_lns
        slope_c_local = math.log(c_local_hi / c_local_lo) / d_lns

        kap0 = 1.0 / ell_d["ref"]
        exact_lat_slope = math.tanh(0.5 * kap0) / kap0 if is_dual else 0.0
        out[tag] = {
            "ell_ref": ell_d["ref"],
            "slope_ruler": float(slope_ruler),
            "exact_lat_ruler_slope": float(exact_lat_slope),
            "ruler_slope_rel_err": float(abs(slope_ruler - exact_lat_slope) / max(exact_lat_slope, 1.0)),
            "slope_wclk": float(slope_wclk),
            "slope_cwav": float(slope_cwav),
            "slope_c_fixed": float(slope_c_fixed),
            "slope_c_local": float(slope_c_local),
            "c_local_lo": float(c_local_lo),
            "c_local_hi": float(c_local_hi),
            "c_fixed_lo": float(c_fixed_lo),
            "c_fixed_hi": float(c_fixed_hi),
        }

    # Spatially varying real living bowl ruler test (point source at bowl center (0,0,0), mu_r = 0.60)
    Kn = bowl["K_sc_phys"] / bowl["K_eq"]
    Kx_b = np.ascontiguousarray(Kn[..., 0])
    Ky_b = np.ascontiguousarray(Kn[..., 1])
    Kz_b = np.ascontiguousarray(Kn[..., 2])
    Ss_b = np.ascontiguousarray(site_mean_3d(Kn))
    ones = np.ones((L, L, L), dtype=np.float64)
    rhs_pt = np.zeros((L, L, L), dtype=np.float64)
    rhs_pt[0, 0, 0] = 1.0
    bowl_ruler = {}
    for tag, is_dual in [("dual", True), ("lapse", False)]:
        sol_b, sol_f = np.zeros((L, L, L), dtype=np.float64), np.zeros((L, L, L), dtype=np.float64)
        rb, rf = ctypes.c_double(), ctypes.c_double()
        ib, if_ = ctypes.c_int(), ctypes.c_int()
        Mb = ones if is_dual else Ss_b
        lib.solve_yukawa_3d_cg(L, Kx_b.ctypes.data_as(dp), Ky_b.ctypes.data_as(dp), Kz_b.ctypes.data_as(dp),
                               Mb.ctypes.data_as(dp), RULER_MU_BOWL ** 2, rhs_pt.ctypes.data_as(dp),
                               2000, 1e-13, sol_b.ctypes.data_as(dp), ctypes.byref(rb), ctypes.byref(ib))
        lib.solve_yukawa_3d_cg(L, ones.ctypes.data_as(dp), ones.ctypes.data_as(dp), ones.ctypes.data_as(dp),
                               ones.ctypes.data_as(dp), RULER_MU_BOWL ** 2, rhs_pt.ctypes.data_as(dp),
                               2000, 1e-13, sol_f.ctypes.data_as(dp), ctypes.byref(rf), ctypes.byref(if_))
        max_cg_res = max(max_cg_res, float(rb.value), float(rf.value))
        # Normalized decay ratio G(r=2)/G(r=1) along axes -> shorter screening length gives SMALLER ratio
        r1_b = float(np.mean([sol_b[1,0,0], sol_b[L-1,0,0], sol_b[0,1,0], sol_b[0,L-1,0], sol_b[0,0,1], sol_b[0,0,L-1]]))
        r2_b = float(np.mean([sol_b[2,0,0], sol_b[L-2,0,0], sol_b[0,2,0], sol_b[0,L-2,0], sol_b[0,0,2], sol_b[0,0,L-2]]))
        r1_f = float(np.mean([sol_f[1,0,0], sol_f[L-1,0,0], sol_f[0,1,0], sol_f[0,L-1,0], sol_f[0,0,1], sol_f[0,0,L-1]]))
        r2_f = float(np.mean([sol_f[2,0,0], sol_f[L-2,0,0], sol_f[0,2,0], sol_f[0,L-2,0], sol_f[0,0,2], sol_f[0,0,L-2]]))
        # Effective local screening length ell_eff = 1 / (-ln((2*G(2)) / (1*G(1)))) (3D Yukawa r*G(r) ~ exp(-r/ell))
        ell_b = 1.0 / (-math.log((2.0 * r2_b) / r1_b))
        ell_f = 1.0 / (-math.log((2.0 * r2_f) / r1_f))
        bowl_ruler[tag] = {"ell_bowl": ell_b, "ell_flat": ell_f, "frac_contraction": float((ell_b - ell_f) / ell_f)}

    out["bowl_local_ruler"] = bowl_ruler
    out["max_cg_rel_residual"] = float(max_cg_res)
    return out


# ---------------------------------------------------------------------------
# 5. Unpinned (src_mask == 0) Live 3D XY + CLR Tolman Active Sources (H8, H9)
# ---------------------------------------------------------------------------

def _one_minus_cos_np(d: np.ndarray) -> np.ndarray:
    """Cancellation-free 1 - cos(d) = 2 * sin^2(d / 2) matching C99 one_minus_cos()."""
    s = np.sin(0.5 * d)
    return 2.0 * s * s


def _sym_flat_energy_density(q: np.ndarray, p: np.ndarray, mu2_site: np.ndarray) -> np.ndarray:
    """Exact symmetric flat-Hamiltonian site energy density matching the C99 engine."""
    dxp = np.roll(q, -1, 0) - q
    dxm = q - np.roll(q, 1, 0)
    dyp = np.roll(q, -1, 1) - q
    dym = q - np.roll(q, 1, 1)
    dzp = np.roll(q, -1, 2) - q
    dzm = q - np.roll(q, 1, 2)
    eb = 0.5 * (
        _one_minus_cos_np(dxp) + _one_minus_cos_np(dxm)
        + _one_minus_cos_np(dyp) + _one_minus_cos_np(dym)
        + _one_minus_cos_np(dzp) + _one_minus_cos_np(dzm)
    )
    return 0.5 * (p * p) + mu2_site * _one_minus_cos_np(q) + eb


def _normalize_flat_nonlinear_state(q_dir: np.ndarray, p_dir: np.ndarray, mu2_site: np.ndarray,
                                    E_target: float) -> tuple[np.ndarray, np.ndarray, float]:
    """Scale (q_dir, p_dir) so exact flat nonlinear energy H_flat(s*q, s*p) = E_target to < 1e-13
    using cancellation-free 2*sin^2(d/2) matching C99 one_minus_cos()."""
    def _H(scale: float) -> float:
        q = scale * q_dir
        p = scale * p_dir
        T = 0.5 * float(np.sum(p * p))
        dx = np.roll(q, -1, 0) - q
        dy = np.roll(q, -1, 1) - q
        dz = np.roll(q, -1, 2) - q
        Vb = float(np.sum(_one_minus_cos_np(dx) + _one_minus_cos_np(dy) + _one_minus_cos_np(dz)))
        Vr = float(np.sum(mu2_site * _one_minus_cos_np(q)))
        return T + Vb + Vr

    H1 = _H(1.0)
    s0 = math.sqrt(E_target / max(H1, 1e-30))
    lo, hi = 0.5 * s0, 2.0 * s0
    while _H(hi) < E_target:
        hi *= 2.0
    s_opt = brentq(lambda s: _H(s) - E_target, lo, hi, xtol=1e-15, rtol=1e-15)
    q_out = np.ascontiguousarray(s_opt * q_dir)
    p_out = np.ascontiguousarray(s_opt * p_dir)
    H_exact = float(np.sum(_sym_flat_energy_density(q_out, p_out, mu2_site)))
    err = abs(H_exact - E_target) / E_target
    return q_out, p_out, float(err)


def build_active_sources(clk_meta: dict[str, Any], L: int = L_BOX, E0: float = ACT_E0) -> dict[str, Any]:
    """Build exact flat nonlinear-normalized quadrature pairs for:
    - Bound Clocks A (fA=0.8135) and B (fB=0.2961) centered at (0,0,0) on L=24
    - Compact wall-free zero-defect packets: massless (mu=0, f_b=1.0) vs heavy resting (mu=2.8, f_b=0.043)"""
    M = 11
    mh = M // 2
    v11 = clk_meta["v11"]
    vL = np.zeros((L, L, L), dtype=np.float64)
    for dx in range(-mh, mh + 1):
        for dy in range(-mh, mh + 1):
            for dz in range(-mh, mh + 1):
                vL[dx % L, dy % L, dz % L] = v11[dx + mh, dy + mh, dz + mh]
    mu2A = np.full((L, L, L), CLK_A_MU[1], dtype=np.float64); mu2A[0, 0, 0] = CLK_A_MU[0]
    mu2B = np.full((L, L, L), CLK_B_MU[1], dtype=np.float64); mu2B[0, 0, 0] = CLK_B_MU[0]
    zL = np.zeros((L, L, L), dtype=np.float64)

    qA_c, pA_c, eAc = _normalize_flat_nonlinear_state(vL, zL, mu2A, E0)
    qA_s, pA_s, eAs = _normalize_flat_nonlinear_state(zL, vL, mu2A, E0)
    qB_c, pB_c, eBc = _normalize_flat_nonlinear_state(vL, zL, mu2B, E0)
    qB_s, pB_s, eBs = _normalize_flat_nonlinear_state(zL, vL, mu2B, E0)

    # Compact wall-free zero-defect Gaussian packets (uniform mu2_site!)
    xs = np.arange(L)
    rx = np.where(xs <= L // 2, xs, xs - L)
    r2 = rx[:, None, None] ** 2 + rx[None, :, None] ** 2 + rx[None, None, :] ** 2
    env = np.exp(-0.5 * r2 / (WF_SIGMA ** 2))
    env /= np.linalg.norm(env)
    env_rad = env - float(np.mean(env))
    env_rad /= np.linalg.norm(env_rad)

    mu2_zero = np.zeros((L, L, L), dtype=np.float64)
    mu2_heavy = np.full((L, L, L), WF_MU_HEAVY ** 2, dtype=np.float64)
    qR_c, pR_c, eRc = _normalize_flat_nonlinear_state(env_rad, zL, mu2_zero, E0)
    qR_s, pR_s, eRs = _normalize_flat_nonlinear_state(zL, env_rad, mu2_zero, E0)
    qM_c, pM_c, eMc = _normalize_flat_nonlinear_state(env, zL, mu2_heavy, E0)
    qM_s, pM_s, eMs = _normalize_flat_nonlinear_state(zL, env, mu2_heavy, E0)

    # Exact spectral bond fraction f_b for heavy wall-free packet
    q1 = 2.0 * math.pi * np.fft.fftfreq(L)
    D3 = 4.0 * (np.sin(0.5 * q1)[:, None, None] ** 2 + np.sin(0.5 * q1)[None, :, None] ** 2 + np.sin(0.5 * q1)[None, None, :] ** 2)
    fk = np.abs(np.fft.fftn(env)) ** 2
    fk /= np.sum(fk)
    fb_heavy_wf = float(np.sum(fk * D3 / (D3 + WF_MU_HEAVY ** 2)))

    return {
        "E0": float(E0),
        "clkA": {"pairs": [(qA_c, pA_c), (qA_s, pA_s)], "mu2": mu2A, "f_b": clk_meta["fA"]},
        "clkB": {"pairs": [(qB_c, pB_c), (qB_s, pB_s)], "mu2": mu2B, "f_b": clk_meta["fB"]},
        "wf_rad": {"pairs": [(qR_c, pR_c), (qR_s, pR_s)], "mu2": mu2_zero, "f_b": 1.0},
        "wf_heavy": {"pairs": [(qM_c, pM_c), (qM_s, pM_s)], "mu2": mu2_heavy, "f_b": fb_heavy_wf},
        "wf_pred_tolman_ratio": float(2.0 / (1.0 + fb_heavy_wf)),
        "max_launch_norm_err": float(max(eAc, eAs, eBc, eBs, eRc, eRs, eMc, eMs)),
    }


def _run_active_quad_ensemble(
    lib: ctypes.CDLL,
    op: dict[str, float],
    src_def: dict[str, Any],
    is_dual: bool,
    fb_on: bool,
    stage_id: int,
    block_id: int,
    sub_base: int,
    n_sub: int,
    n_eq: int,
    n_prod: int,
    n_mat: int,
) -> dict[str, Any]:
    L = L_BOX
    Nb = 3 * L * L * L
    dp = ctypes.POINTER(ctypes.c_double)
    K_eq = op["K_eq"]
    mu2 = src_def["mu2"]

    K_acc = np.zeros(Nb, dtype=np.float64)
    Ke_acc = np.zeros(Nb, dtype=np.float64)
    Kl_acc = np.zeros(Nb, dtype=np.float64)
    dK_tot_series = np.zeros(n_eq + n_prod, dtype=np.float64)
    Kg_series = np.zeros(n_eq + n_prod, dtype=np.float64)

    euler_max, jump_max, min_K_all, max_g_all = 0.0, 0.0, K_eq, 0.0
    sKg_l, sH_l, sT_l, sVb_l, sVr_l, W_abs_l = [], [], [], [], [], []
    n_tot = 0

    for sc in range(n_sub):
        for ph_idx, (q0, p0) in enumerate(src_def["pairs"]):
            k0, k1 = make_philox_key(stage_id, block_id, sub_id=sub_base + 2 * sc + ph_idx)
            Km = np.zeros(Nb, dtype=np.float64)
            Ke = np.zeros(Nb, dtype=np.float64)
            Kl = np.zeros(Nb, dtype=np.float64)
            dks = np.zeros(n_eq + n_prod, dtype=np.float64)
            kgs = np.zeros(n_eq + n_prod, dtype=np.float64)
            st = np.zeros(12, dtype=np.float64)
            lib.run_active_source_living(
                L, op["beta_eq"], K_eq, op["c_mean"],
                q0.ctypes.data_as(dp), p0.ctypes.data_as(dp), mu2.ctypes.data_as(dp),
                1 if is_dual else 0, 1 if fb_on else 0,
                ACT_THERM0, n_eq, n_prod, n_mat, ACT_DT_MAT, ACT_N_SW, ACT_N_OR, ACT_ETA_DT,
                k0, k1, Km.ctypes.data_as(dp), Ke.ctypes.data_as(dp), Kl.ctypes.data_as(dp),
                dks.ctypes.data_as(dp), kgs.ctypes.data_as(dp), st.ctypes.data_as(dp),
            )
            K_acc += Km; Ke_acc += Ke; Kl_acc += Kl
            dK_tot_series += dks; Kg_series += kgs
            sKg_l.append(float(st[0])); sH_l.append(float(st[1])); sT_l.append(float(st[2]))
            sVb_l.append(float(st[3])); sVr_l.append(float(st[4]))
            euler_max = max(euler_max, float(st[5]))
            jump_max = max(jump_max, float(st[6]))
            W_abs_l.append(float(st[8]))
            min_K_all = min(min_K_all, float(st[9]))
            max_g_all = max(max_g_all, float(st[10]))
            n_tot += 1

    K_m = (K_acc / n_tot).reshape(L, L, L, 3)
    K_e = (Ke_acc / n_tot).reshape(L, L, L, 3)
    K_l = (Kl_acc / n_tot).reshape(L, L, L, 3)
    dK_norm_total = float(np.sum((K_eq - K_m) / K_eq))
    dK_e_tot = float(np.sum((K_eq - K_e) / K_eq))
    dK_l_tot = float(np.sum((K_eq - K_l) / K_eq))
    sh = extract_shell_profile((K_eq - K_m) / K_eq, max_shell=4)
    # Localized radial depression sum (core + shells 1..3)
    loc_dep = float(sh["core"] + sh["shell_1"] + sh["shell_2"] + sh["shell_3"])
    stat_mis = abs(dK_l_tot - dK_e_tot) / max(abs(0.5 * (dK_l_tot + dK_e_tot)), 1e-30)

    return {
        "dK_norm_total": dK_norm_total,
        "dK_loc_shells_0_3": loc_dep,
        "dK_norm_final_series": float(-dK_tot_series[-1] / (n_tot * K_eq)),
        "dK_norm_time_int": float(-np.sum(dK_tot_series) / (n_tot * K_eq)),
        "Kg_time_int": float(np.sum(Kg_series) / n_tot),
        "mean_sum_Kg": float(np.mean(sKg_l)),
        "mean_H": float(np.mean(sH_l)),
        "mean_T": float(np.mean(sT_l)),
        "mean_Vb": float(np.mean(sVb_l)),
        "mean_Vr": float(np.mean(sVr_l)),
        "Kg_over_H": float(np.mean(sKg_l) / max(np.mean(sH_l), 1e-30)),
        "euler_rel_err_max": float(euler_max),
        "jump_work_rel_err_max": float(jump_max),
        "W_abs_mean": float(np.mean(W_abs_l)),
        "min_K_live": float(min_K_all),
        "max_g_ep": float(max_g_all),
        "stationarity_rel_mismatch": float(stat_mis),
        "shells": sh,
    }


def run_active_tolman_block(
    lib: ctypes.CDLL,
    calib: dict[str, Any],
    sources: dict[str, Any],
    block_id: int,
    stage_near: int = 3,
    stage_far: int = 4,
) -> dict[str, Any]:
    """Run H8 (bound clocks A/B + wall-free massless/heavy packets in dual & lapse) and H9 (near vs far)."""
    op_n, op_f = calib["near"], calib["far"]

    # Matched-Philox sub_base=0 for bound clocks at near (so A, B, dual, lapse share exact same thermal noise!)
    clkA_dual = _run_active_quad_ensemble(lib, op_n, sources["clkA"], True, True, stage_near, block_id, 0, ACT_SUBCHAINS, ACT_EQ_EP, ACT_PROD_EP, ACT_N_MAT)
    clkB_dual = _run_active_quad_ensemble(lib, op_n, sources["clkB"], True, True, stage_near, block_id, 0, ACT_SUBCHAINS, ACT_EQ_EP, ACT_PROD_EP, ACT_N_MAT)
    clkA_lapse = _run_active_quad_ensemble(lib, op_n, sources["clkA"], False, True, stage_near, block_id, 0, ACT_SUBCHAINS, ACT_EQ_EP, ACT_PROD_EP, ACT_N_MAT)
    clkB_lapse = _run_active_quad_ensemble(lib, op_n, sources["clkB"], False, True, stage_near, block_id, 0, ACT_SUBCHAINS, ACT_EQ_EP, ACT_PROD_EP, ACT_N_MAT)

    # Far operating point (t_far = 1.25) for H9 collapse-free living amplification
    clkA_far = _run_active_quad_ensemble(lib, op_f, sources["clkA"], True, True, stage_far, block_id, 0, ACT_SUBCHAINS, ACT_EQ_EP, ACT_PROD_EP, ACT_N_MAT)

    # Wall-free zero-defect short-time packets (matched-Philox sub_base=20 across rad, heavy, and fb_off!)
    wf_null = _run_active_quad_ensemble(lib, op_n, sources["wf_rad"], True, False, stage_near, block_id, 20, ACT_SUBCHAINS, 0, WF_PROD_EP, WF_N_MAT)
    wf_rad_dual = _run_active_quad_ensemble(lib, op_n, sources["wf_rad"], True, True, stage_near, block_id, 20, ACT_SUBCHAINS, 0, WF_PROD_EP, WF_N_MAT)
    wf_hvy_dual = _run_active_quad_ensemble(lib, op_n, sources["wf_heavy"], True, True, stage_near, block_id, 20, ACT_SUBCHAINS, 0, WF_PROD_EP, WF_N_MAT)
    wf_rad_lapse = _run_active_quad_ensemble(lib, op_n, sources["wf_rad"], False, True, stage_near, block_id, 20, ACT_SUBCHAINS, 0, WF_PROD_EP, WF_N_MAT)
    wf_hvy_lapse = _run_active_quad_ensemble(lib, op_n, sources["wf_heavy"], False, True, stage_near, block_id, 20, ACT_SUBCHAINS, 0, WF_PROD_EP, WF_N_MAT)

    # Subtract matched no-feedback thermal drift for clean wall-free response
    wf_dr_dual = wf_rad_dual["dK_norm_time_int"] - wf_null["dK_norm_time_int"]
    wf_dh_dual = wf_hvy_dual["dK_norm_time_int"] - wf_null["dK_norm_time_int"]
    wf_dr_lapse = wf_rad_lapse["dK_norm_time_int"] - wf_null["dK_norm_time_int"]
    wf_dh_lapse = wf_hvy_lapse["dK_norm_time_int"] - wf_null["dK_norm_time_int"]

    return {
        "clkA_dual": clkA_dual,
        "clkB_dual": clkB_dual,
        "clkA_lapse": clkA_lapse,
        "clkB_lapse": clkB_lapse,
        "clkA_far": clkA_far,
        "clk_dual_ratio_total": float(clkA_dual["dK_norm_total"] / max(clkB_dual["dK_norm_total"], 1e-30)),
        "clk_dual_ratio_loc": float(clkA_dual["dK_loc_shells_0_3"] / max(clkB_dual["dK_loc_shells_0_3"], 1e-30)),
        "clk_lapse_ratio_total": float(clkA_lapse["dK_norm_total"] / max(clkB_lapse["dK_norm_total"], 1e-30)),
        "clk_lapse_ratio_loc": float(clkA_lapse["dK_loc_shells_0_3"] / max(clkB_lapse["dK_loc_shells_0_3"], 1e-30)),
        "near_over_far_amp_total": float(clkA_dual["dK_norm_total"] / max(clkA_far["dK_norm_total"], 1e-30)),
        "near_over_far_amp_loc": float(clkA_dual["dK_loc_shells_0_3"] / max(clkA_far["dK_loc_shells_0_3"], 1e-30)),
        "wf_null": wf_null,
        "wf_rad_dual": wf_rad_dual,
        "wf_hvy_dual": wf_hvy_dual,
        "wf_rad_lapse": wf_rad_lapse,
        "wf_hvy_lapse": wf_hvy_lapse,
        "wf_null_dK_int": float(wf_null["dK_norm_time_int"]),
        "wf_dual_dK_rad": float(wf_dr_dual),
        "wf_dual_dK_hvy": float(wf_dh_dual),
        "wf_dual_ratio": float(wf_dr_dual / max(wf_dh_dual, 1e-30)),
        "wf_lapse_ratio": float(wf_dr_lapse / max(wf_dh_lapse, 1e-30)),
        "wf_dual_Kg_ratio": float(wf_rad_dual["Kg_time_int"] / max(wf_hvy_dual["Kg_time_int"], 1e-30)),
    }


# ---------------------------------------------------------------------------
# 6. Autonomous Closed 3-Flow Strang-Yoshida-4 Two-Body Recoil (H10)
# ---------------------------------------------------------------------------

def _make_gaussian_packet(L: int, y_center: float, sigma: float, mu: float, E_target: float) -> tuple[np.ndarray, np.ndarray, np.ndarray, float]:
    xs = np.arange(L)
    rx = np.where(xs <= L // 2, xs, xs - L)
    dy = ((np.arange(L) - y_center + L / 2) % L) - L / 2
    r2 = rx[:, None, None] ** 2 + dy[None, :, None] ** 2 + rx[None, None, :] ** 2
    env = np.exp(-0.5 * r2 / (sigma ** 2))
    env /= np.linalg.norm(env)
    mu2 = np.full((L, L, L), mu * mu, dtype=np.float64)
    # Launch with balanced half-kinetic/half-potential phase? Pure q launch (p=0) is time-reversal symmetric & zero P0!
    z = np.zeros((L, L, L), dtype=np.float64)
    q0, p0, nerr = _normalize_flat_nonlinear_state(env, z, mu2, E_target)
    return q0, p0, mu2, nerr


def build_closed_twobody_pairs(L: int = L_BOX) -> dict[str, Any]:
    qA1, pA1, muA1, eA1 = _make_gaussian_packet(L, TB_Y_A, TB_SIGMA, TB_MU_EQ, TB_E_A)
    qB1, pB1, muB1, eB1 = _make_gaussian_packet(L, TB_Y_B, TB_SIGMA, TB_MU_EQ, TB_E_B)
    # Exact symmetric flat-Hamiltonian launch energy-density overlap <eA, eB> / (||eA|| ||eB||)
    edA1 = _sym_flat_energy_density(qA1, pA1, muA1)
    edB1 = _sym_flat_energy_density(qB1, pB1, muB1)
    ov_eq = float(np.sum(edA1 * edB1) / math.sqrt(float(np.sum(edA1 ** 2)) * float(np.sum(edB1 ** 2))))

    qA2, pA2, muA2, eA2 = _make_gaussian_packet(L, TB_Y_A, TB_SIGMA, TB_MIX_MU_A, TB_MIX_E)
    qB2, pB2, muB2, eB2 = _make_gaussian_packet(L, TB_Y_B, TB_SIGMA, TB_MIX_MU_B, TB_MIX_E)
    edA2 = _sym_flat_energy_density(qA2, pA2, muA2)
    edB2 = _sym_flat_energy_density(qB2, pB2, muB2)
    ov_mix = float(np.sum(edA2 * edB2) / math.sqrt(float(np.sum(edA2 ** 2)) * float(np.sum(edB2 ** 2))))
    return {
        "equal_comp": {"qA": qA1, "pA": pA1, "mu2A": muA1, "qB": qB1, "pB": pB1, "mu2B": muB1, "overlap": ov_eq},
        "mixed_comp": {"qA": qA2, "pA": pA2, "mu2A": muA2, "qB": qB2, "pB": pB2, "mu2B": muB2, "overlap": ov_mix},
        "max_norm_err": float(max(eA1, eB1, eA2, eB2)),
    }


def _run_closed_y4_one(
    lib: ctypes.CDLL,
    op_n: dict[str, float],
    pair: dict[str, Any],
    dt: float,
    t_end: float,
    return_end_state: bool = False,
) -> dict[str, Any]:
    L = L_BOX
    Nb = 3 * L * L * L
    dp = ctypes.POINTER(ctypes.c_double)
    ip = ctypes.POINTER(ctypes.c_int)
    n_steps = int(round(t_end / dt))
    # Explicit uniform measurement cadence (every TB_MEAS_STRIDE=25 steps plus final step);
    # all 8 spectral occupancies are evaluated at EVERY recorded measurement step!
    meas = list(range(0, n_steps + 1, TB_MEAS_STRIDE))
    if meas[-1] != n_steps:
        meas.append(n_steps)
    n_meas = len(meas)
    meas_arr = (ctypes.c_int * n_meas)(*meas)
    series = np.zeros((n_meas, 22), dtype=np.float64)
    K0 = np.full(Nb, op_n["K_eq"], dtype=np.float64)
    Pi0 = np.zeros(Nb, dtype=np.float64)

    end_bufs = [np.zeros(L ** 3, dtype=np.float64) for _ in range(4)] + [np.zeros(Nb, dtype=np.float64) for _ in range(2)] if return_end_state else [None] * 6
    ptrs = [b.ctypes.data_as(dp) if b is not None else None for b in end_bufs]

    lib.run_closed_dual_y4(
        L, op_n["K_eq"], op_n["c_mean"], op_n["g_b"], op_n["g_s"], op_n["k_s"], op_n["m_K"],
        pair["qA"].ctypes.data_as(dp), pair["pA"].ctypes.data_as(dp), pair["mu2A"].ctypes.data_as(dp),
        pair["qB"].ctypes.data_as(dp), pair["pB"].ctypes.data_as(dp), pair["mu2B"].ctypes.data_as(dp),
        K0.ctypes.data_as(dp), Pi0.ctypes.data_as(dp),
        dt, n_steps, meas_arr, n_meas, 1, series.ctypes.data_as(dp), *ptrs,
    )

    H_s = series[:, 1]
    H0 = float(H_s[0])
    max_rel_dH = float(np.max(np.abs(H_s - H0)) / max(abs(H0), 1e-30))
    yA_s, yB_s = series[:, 5], series[:, 6]
    # Periodic signed displacement from initial yA, yB
    def _wrap_d(a, a0):
        d = a - a0
        return ((d + L / 2.0) % L) - L / 2.0
    dyA = float(_wrap_d(yA_s[-1], yA_s[0]))
    dyB = float(_wrap_d(yB_s[-1], yB_s[0]))
    PA, PB, PK = series[:, 7], series[:, 8], series[:, 9]
    RV, RB = series[:, 10], series[:, 11]
    P_mat = PA + PB
    P_tot = PA + PB + PK
    P_tot0 = float(P_tot[0])

    # Max matter-only imbalance vs max total closed momentum residual
    max_P_mat = float(np.max(np.abs(P_mat - P_mat[0])))
    max_P_tot = float(np.max(np.abs(P_tot - P_tot0)))
    max_P_ind = float(max(np.max(np.abs(PA - PA[0])), np.max(np.abs(PB - PB[0]))))
    gain = float(max_P_mat / max(max_P_tot, 1e-30))
    norm_res = float(max_P_tot / max(max_P_ind, 1e-30))
    # Exact signed-stage spectral residual check: (P_tot - P_tot0) - (R_V + R_B)
    exact_res = float(np.max(np.abs((P_tot - P_tot0) - (RV + RB))))

    HA0, HB0 = float(series[0, 2]), float(series[0, 3])
    vel_ratio = float(abs(PA[-1] / HA0) / max(abs(PB[-1] / HB0), 1e-30))
    res = {
        "H0": H0,
        "HA0": HA0,
        "HB0": HB0,
        "max_rel_dH": max_rel_dH,
        "dyA": dyA,
        "dyB": dyB,
        "recoil_ratio_abs": float(abs(dyA) / max(abs(dyB), 1e-30)),
        "vel_recoil_ratio_abs": vel_ratio,
        "attractive_signs": bool(dyA > 0.0 and dyB < 0.0 and PA[-1] > 0.0 and PB[-1] < 0.0),
        "PA_end": float(PA[-1]),
        "PB_end": float(PB[-1]),
        "PK_end": float(PK[-1]),
        "max_P_mat_imbalance": max_P_mat,
        "max_P_tot_residual": max_P_tot,
        "max_P_individual": max_P_ind,
        "closure_gain": gain,
        "norm_closed_residual": norm_res,
        "RV_end": float(RV[-1]),
        "RB_end": float(RB[-1]),
        "exact_stage_residual_err": exact_res,
        "max_dK": float(np.max(series[:, 12])),
        "min_K": float(np.min(series[:, 13])),
        "occ_q_nyq": float(np.max(series[:, 14])),
        "occ_q_hi": float(np.max(series[:, 15])),
        "occ_p_nyq": float(np.max(series[:, 16])),
        "occ_p_hi": float(np.max(series[:, 17])),
        "occ_dK_nyq": float(np.max(series[:, 18])),
        "occ_dK_hi": float(np.max(series[:, 19])),
        "occ_Pi_nyq": float(np.max(series[:, 20])),
        "occ_Pi_hi": float(np.max(series[:, 21])),
    }
    if return_end_state:
        res["end_state"] = end_bufs
    return res


def run_closed_recoil_block(
    lib: ctypes.CDLL,
    calib: dict[str, Any],
    tb_pairs: dict[str, Any],
) -> dict[str, Any]:
    """Run H10 primary equal-composition 2:1 recoil + secondary mixed-composition closure."""
    op_n = calib["near"]
    r_eq = _run_closed_y4_one(lib, op_n, tb_pairs["equal_comp"], TB_DT, TB_T_END_EQ, return_end_state=False)
    r_mix = _run_closed_y4_one(lib, op_n, tb_pairs["mixed_comp"], TB_DT, TB_T_END_MIX, return_end_state=False)
    return {"equal_comp": r_eq, "mixed_comp": r_mix}


# ---------------------------------------------------------------------------
# 7. Deterministic Integrity Controls (G5, G6, G7, G8, G9)
# ---------------------------------------------------------------------------

def run_deterministic_controls(
    lib: ctypes.CDLL,
    calib0: dict[str, Any],
    bowl0: dict[str, Any],
    species: dict[str, dict[str, Any]],
    packets: dict[str, tuple[np.ndarray, np.ndarray]],
    flats: dict[str, dict[str, Any]],
    clk_meta: dict[str, Any],
    sources: dict[str, Any],
    tb_pairs: dict[str, Any],
    stage_ctrl: int = 5,
    max_workers: int = 8,
) -> dict[str, Any]:
    """Run all deterministic numerical, symmetry, live-passage, ablation, box-convergence,
    step-halving, time-reversal, and kinetic-aliasing positive controls in parallel."""
    from concurrent.futures import ThreadPoolExecutor

    dp = ctypes.POINTER(ctypes.c_double)
    op_n = calib0["near"]
    K_eq = op_n["K_eq"]

    Kpack0 = embed_bowl(lib, bowl0["K_sc_phys"], K_eq, NX_FLY, NY_FLY, NZ_FLY, R_CUT)
    Kanti = (2.0 - Kpack0[0], 2.0 - Kpack0[1], 2.0 - Kpack0[2], 2.0 - Kpack0[3])
    sp_n, sp_h = species["null"], species["mass_heavy"]
    ones_f = np.ones((NX_FLY, NY_FLY, NZ_FLY), dtype=np.float64)
    dt_h = 0.5 * DT_FLY
    th_h2, p_h2 = build_flying_packet(sp_h["kx"], sp_h["mu"], sp_h["t0"], dt=dt_h)
    t1_ext = 96.0
    src_star = make_star_mask(L_BOX, H_BOWL)
    K_init_src = np.ascontiguousarray(bowl0["K_final"].reshape(-1), dtype=np.float64)
    K_init_off = np.full(3 * L_BOX ** 3, K_eq, dtype=np.float64)
    src_half = build_active_sources(clk_meta, L=L_BOX, E0=0.5 * ACT_E0)

    def _live_one(sname: str, btag: str) -> dict[str, float]:
        sp = species[sname]
        th0, p0 = packets[sname]
        n_st = int(round((sp["t1"] - sp["t0"]) / DT_FLY))
        x0, y0 = NX_FLY // 2, NY_FLY // 2
        pl = (ctypes.c_int * 3)(x0 + PLANES_REL[0], x0 + PLANES_REL[1], x0 + PLANES_REL[2])
        k0, k1 = make_philox_key(stage_ctrl, 0 if sname == "null" else 1, sub_id=10)
        Ki = K_init_src if btag == "src_on" else K_init_off
        sm = src_star if btag == "src_on" else None
        S, ST, SY = [(ctypes.c_double * 3)() for _ in range(3)]
        H0, He, Px0, dPy, Ws, Wa, jerr, mk, mstep = [ctypes.c_double() for _ in range(9)]
        lib.run_live_passage_unified(
            L_BOX, NX_FLY, NY_FLY, NZ_FLY,
            Ki.ctypes.data_as(dp), op_n["beta_eq"], K_eq, op_n["c_mean"],
            sm.ctypes.data_as(dp) if sm is not None else None, R_CUT,
            th0.ctypes.data_as(dp), p0.ctypes.data_as(dp), sp["mu"], 1, 1,
            sp["t0"], DT_FLY, n_st, 24, 12, 4, 2, 0.05, k0, k1, pl, y0,
            S, ST, SY, ctypes.byref(H0), ctypes.byref(He), ctypes.byref(Px0), ctypes.byref(dPy),
            ctypes.byref(Ws), ctypes.byref(Wa), ctypes.byref(jerr), ctypes.byref(mk), ctypes.byref(mstep),
        )
        return {
            "daP": float(dPy.value / Px0.value),
            "T18": float(ST[2] / S[2] - ST[0] / S[0]),
            "W_abs": float(Wa.value),
            "jump_err_max": float(jerr.value),
            "min_K_live": float(mk.value),
            "max_dK_step": float(mstep.value),
        }

    def _ruler_L32() -> float:
        s_lo, s_hi = float(calib0["helicity_lo"]["K_eq"] / K_eq), float(calib0["helicity_hi"]["K_eq"] / K_eq)
        L32 = 32
        rhs32 = np.zeros((L32, L32, L32), dtype=np.float64); rhs32[0, :, :] = 1.0
        ell32 = {}
        for sk, sv in [("lo", s_lo), ("hi", s_hi)]:
            Ka = np.full((L32, L32, L32), sv, dtype=np.float64)
            Me = np.ones((L32, L32, L32), dtype=np.float64)
            sol = np.zeros((L32, L32, L32), dtype=np.float64)
            rr, it = ctypes.c_double(), ctypes.c_int()
            lib.solve_yukawa_3d_cg(L32, Ka.ctypes.data_as(dp), Ka.ctypes.data_as(dp), Ka.ctypes.data_as(dp),
                                   Me.ctypes.data_as(dp), RULER_MU_UNIF ** 2, rhs32.ctypes.data_as(dp),
                                   2000, 1e-13, sol.ctypes.data_as(dp), ctypes.byref(rr), ctypes.byref(it))
            G1 = np.mean(sol, axis=(1, 2))
            ell32[sk] = 1.0 / float(np.mean([math.acosh(max(1.0, (G1[x-1]+G1[x+1])/(2*G1[x]))) for x in range(2, L32//2 - 2)]))
        return float(math.log(ell32["hi"] / ell32["lo"]) / math.log(s_hi / s_lo))

    def _y4_suite() -> tuple[dict[str, float], dict[str, float]]:
        r_dt1 = _run_closed_y4_one(lib, op_n, tb_pairs["equal_comp"], TB_DT, 4.0, return_end_state=True)
        r_dt2 = _run_closed_y4_one(lib, op_n, tb_pairs["equal_comp"], 0.5 * TB_DT, 4.0, return_end_state=False)
        order4_gain = float(r_dt1["max_rel_dH"] / max(r_dt2["max_rel_dH"], 1e-30))
        qAe, pAe, qBe, pBe, Ke, Pie = r_dt1["end_state"]
        pair_rev = {
            "qA": np.ascontiguousarray(qAe.reshape(L_BOX, L_BOX, L_BOX)),
            "pA": np.ascontiguousarray((-pAe).reshape(L_BOX, L_BOX, L_BOX)),
            "mu2A": tb_pairs["equal_comp"]["mu2A"],
            "qB": np.ascontiguousarray(qBe.reshape(L_BOX, L_BOX, L_BOX)),
            "pB": np.ascontiguousarray((-pBe).reshape(L_BOX, L_BOX, L_BOX)),
            "mu2B": tb_pairs["equal_comp"]["mu2B"],
        }
        n_st_rev = int(round(4.0 / TB_DT))
        m_rev = (ctypes.c_int * 2)(0, n_st_rev)
        ser_rev = np.zeros((2, 22), dtype=np.float64)
        back = [np.zeros(L_BOX ** 3, dtype=np.float64) for _ in range(4)] + [np.zeros(3 * L_BOX ** 3, dtype=np.float64) for _ in range(2)]
        lib.run_closed_dual_y4(
            L_BOX, op_n["K_eq"], op_n["c_mean"], op_n["g_b"], op_n["g_s"], op_n["k_s"], op_n["m_K"],
            pair_rev["qA"].ctypes.data_as(dp), pair_rev["pA"].ctypes.data_as(dp), pair_rev["mu2A"].ctypes.data_as(dp),
            pair_rev["qB"].ctypes.data_as(dp), pair_rev["pB"].ctypes.data_as(dp), pair_rev["mu2B"].ctypes.data_as(dp),
            Ke.ctypes.data_as(dp), (-Pie).ctypes.data_as(dp),
            TB_DT, n_st_rev, m_rev, 2, 0, ser_rev.ctypes.data_as(dp),
            *[b.ctypes.data_as(dp) for b in back],
        )
        rev_err = float(max(
            np.max(np.abs(back[0] - tb_pairs["equal_comp"]["qA"].reshape(-1))),
            np.max(np.abs(-back[1] - tb_pairs["equal_comp"]["pA"].reshape(-1))),
            np.max(np.abs(back[2] - tb_pairs["equal_comp"]["qB"].reshape(-1))),
            np.max(np.abs(-back[3] - tb_pairs["equal_comp"]["pB"].reshape(-1))),
            np.max(np.abs(back[4] - K_eq)),
            np.max(np.abs(-back[5])),
        ))
        idx_ref = (-np.arange(L_BOX)) % L_BOX
        pair_ref = {
            "qA": np.ascontiguousarray(tb_pairs["equal_comp"]["qA"][:, idx_ref, :]),
            "pA": np.ascontiguousarray(tb_pairs["equal_comp"]["pA"][:, idx_ref, :]),
            "mu2A": tb_pairs["equal_comp"]["mu2A"],
            "qB": np.ascontiguousarray(tb_pairs["equal_comp"]["qB"][:, idx_ref, :]),
            "pB": np.ascontiguousarray(tb_pairs["equal_comp"]["pB"][:, idx_ref, :]),
            "mu2B": tb_pairs["equal_comp"]["mu2B"],
        }
        r_ref = _run_closed_y4_one(lib, op_n, pair_ref, TB_DT, 4.0, return_end_state=False)
        ref_parity_err = float(max(
            abs(r_dt1["dyA"] + r_ref["dyA"]) / max(abs(r_dt1["dyA"]), 1e-30),
            abs(r_dt1["PA_end"] + r_ref["PA_end"]) / max(abs(r_dt1["PA_end"]), 1e-30),
        ))
        # Kinetic-aliasing positive control
        ys_a = np.arange(L_BOX, dtype=np.float64)
        q_al = np.broadcast_to(0.02 * np.sin(2.0 * math.pi * 2 * ys_a[None, :, None] / L_BOX), (L_BOX, L_BOX, L_BOX)).copy()
        p_al = np.broadcast_to(0.05 * np.cos(2.0 * math.pi * 9 * ys_a[None, :, None] / L_BOX), (L_BOX, L_BOX, L_BOX)).copy()
        z_al = np.zeros((L_BOX, L_BOX, L_BOX), dtype=np.float64)
        mu_al = np.full((L_BOX, L_BOX, L_BOX), 1.5 ** 2, dtype=np.float64)
        K_al = np.full((L_BOX, L_BOX, L_BOX, 3), K_eq, dtype=np.float64)
        K_al[..., 1] += 0.04 * np.sin(2.0 * math.pi * 6 * ys_a[None, :, None] / L_BOX)
        Pi_al = np.zeros_like(K_al)
        m_al = (ctypes.c_int * 2)(0, 20)
        ser_al = np.zeros((2, 22), dtype=np.float64)
        lib.run_closed_dual_y4(
            L_BOX, op_n["K_eq"], op_n["c_mean"], op_n["g_b"], op_n["g_s"], op_n["k_s"], op_n["m_K"],
            q_al.ctypes.data_as(dp), p_al.ctypes.data_as(dp), mu_al.ctypes.data_as(dp),
            z_al.ctypes.data_as(dp), z_al.ctypes.data_as(dp), mu_al.ctypes.data_as(dp),
            K_al.reshape(-1).ctypes.data_as(dp), Pi_al.reshape(-1).ctypes.data_as(dp),
            0.02, 20, m_al, 2, 1, ser_al.ctypes.data_as(dp), None, None, None, None, None, None,
        )
        P_al0 = float(ser_al[0, 7] + ser_al[0, 8] + ser_al[0, 9])
        P_al1 = float(ser_al[1, 7] + ser_al[1, 8] + ser_al[1, 9])
        RV_al, RB_al = float(ser_al[1, 10]), float(ser_al[1, 11])
        return (
            {
                "dt_primary_max_rel_dH": float(r_dt1["max_rel_dH"]),
                "dt_half_max_rel_dH": float(r_dt2["max_rel_dH"]),
                "order4_improvement": order4_gain,
                "time_reversal_err": rev_err,
                "reflection_parity_err": ref_parity_err,
            },
            {
                "abs_dP_total": float(abs(P_al1 - P_al0)),
                "abs_RV": float(abs(RV_al)),
                "abs_RB": float(abs(RB_al)),
                "exact_residual_err": float(abs((P_al1 - P_al0) - (RV_al + RB_al))),
                "occ_p_hi": float(ser_al[0, 17]),
            },
        )

    # Dispatch all 17 independent deterministic control jobs across max_workers cores!
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        f_np = pool.submit(run_flying_probe_one, lib, *packets["null"], Kpack0, 0.0, True, sp_n["t0"], sp_n["t1"], DT_FLY)
        f_nn = pool.submit(run_flying_probe_one, lib, *packets["null"], Kanti, 0.0, True, sp_n["t0"], sp_n["t1"], DT_FLY)
        f_hp = pool.submit(run_flying_probe_one, lib, *packets["mass_heavy"], Kpack0, sp_h["mu"], True, sp_h["t0"], sp_h["t1"], DT_FLY)
        f_hn = pool.submit(run_flying_probe_one, lib, *packets["mass_heavy"], Kanti, sp_h["mu"], True, sp_h["t0"], sp_h["t1"], DT_FLY)
        f_flh2 = pool.submit(run_flying_probe_one, lib, th_h2, p_h2, (ones_f, ones_f, ones_f, ones_f), sp_h["mu"], True, sp_h["t0"], sp_h["t1"], dt_h)
        f_h2d = pool.submit(run_flying_probe_one, lib, th_h2, p_h2, Kpack0, sp_h["mu"], True, sp_h["t0"], sp_h["t1"], dt_h)
        f_h2l = pool.submit(run_flying_probe_one, lib, th_h2, p_h2, Kpack0, sp_h["mu"], False, sp_h["t0"], sp_h["t1"], dt_h)
        f_flext = pool.submit(run_flying_probe_one, lib, *packets["mass_heavy"], (ones_f, ones_f, ones_f, ones_f), sp_h["mu"], True, sp_h["t0"], t1_ext, DT_FLY)
        f_extd = pool.submit(run_flying_probe_one, lib, *packets["mass_heavy"], Kpack0, sp_h["mu"], True, sp_h["t0"], t1_ext, DT_FLY)
        f_extl = pool.submit(run_flying_probe_one, lib, *packets["mass_heavy"], Kpack0, sp_h["mu"], False, sp_h["t0"], t1_ext, DT_FLY)
        f_ln_on = pool.submit(_live_one, "null", "src_on")
        f_ln_off = pool.submit(_live_one, "null", "src_off")
        f_lh_on = pool.submit(_live_one, "mass_heavy", "src_on")
        f_lh_off = pool.submit(_live_one, "mass_heavy", "src_off")
        f_rul32 = pool.submit(_ruler_L32)
        f_ab_off = pool.submit(_run_active_quad_ensemble, lib, op_n, sources["clkA"], True, False, stage_ctrl, 0, 40, 1, 60, 60, ACT_N_MAT)
        f_ab_on = pool.submit(_run_active_quad_ensemble, lib, op_n, sources["clkA"], True, True, stage_ctrl, 0, 40, 1, 60, 60, ACT_N_MAT)
        f_ab_half = pool.submit(_run_active_quad_ensemble, lib, op_n, src_half["clkA"], True, True, stage_ctrl, 0, 40, 1, 60, 60, ACT_N_MAT)
        f_y4 = pool.submit(_y4_suite)

        r_n_pos, r_n_neg = f_np.result(), f_nn.result()
        r_h_pos, r_h_neg = f_hp.result(), f_hn.result()
        fl_h2, r_h2_d, r_h2_l = f_flh2.result(), f_h2d.result(), f_h2l.result()
        fl_hext, r_hext_d, r_hext_l = f_flext.result(), f_extd.result(), f_extl.result()
        live_res = {}
        for sname, fon, foff in [("null", f_ln_on, f_ln_off), ("mass_heavy", f_lh_on, f_lh_off)]:
            bon, boff = fon.result(), foff.result()
            live_res[sname] = {
                "daP_live": bon["daP"] - boff["daP"],
                "dT18_live": bon["T18"] - boff["T18"],
                "W_abs": bon["W_abs"],
                "jump_err_max": max(bon["jump_err_max"], boff["jump_err_max"]),
                "min_K_live": min(bon["min_K_live"], boff["min_K_live"]),
                "max_dK_step": bon["max_dK_step"],
            }
        ruler_L32_slope = f_rul32.result()
        abl_off, abl_on, abl_half = f_ab_off.result(), f_ab_on.result(), f_ab_half.result()
        y4_int, ka_ctrl = f_y4.result()

    daP_np = r_n_pos["daP"] - flats["null"]["daP"]
    daP_nn = r_n_neg["daP"] - flats["null"]["daP"]
    daP_hp = r_h_pos["daP"] - flats["mass_heavy"]["daP"]
    daP_hn = r_h_neg["daP"] - flats["mass_heavy"]["daP"]
    return {
        "flying_controls": {
            "anti_bowl_null_err": float(abs(daP_np + daP_nn) / max(abs(daP_np), 1e-30)),
            "anti_bowl_heavy_err": float(abs(daP_hp + daP_hn) / max(abs(daP_hp), 1e-30)),
            "dt_half_heavy_daP_err": float(abs((r_h2_d["daP"] - fl_h2["daP"]) - daP_hp) / max(abs(daP_hp), 1e-30)),
            "dt_half_heavy_signs_ok": bool(
                (r_h2_l["T12"] - fl_h2["T12"]) < 0.0 and (r_h2_l["T18"] - fl_h2["T18"]) < 0.0
                and (r_h2_d["T12"] - fl_h2["T12"]) > 0.0 and (r_h2_d["T18"] - fl_h2["T18"]) > 0.0
            ),
            "ext_window_heavy_signs_ok": bool(
                (r_hext_l["T12"] - fl_hext["T12"]) < 0.0 and (r_hext_l["T18"] - fl_hext["T18"]) < 0.0
                and (r_hext_d["T12"] - fl_hext["T12"]) > 0.0 and (r_hext_d["T18"] - fl_hext["T18"]) > 0.0
            ),
            "live_passage": live_res,
        },
        "ruler_box_conv": {"L32_dual_ruler_slope": ruler_L32_slope},
        "active_ablation": {
            "fb_off_dK_total": float(abl_off["dK_norm_total"]),
            "fb_on_dK_total": float(abl_on["dK_norm_total"]),
            "fb_half_dK_total": float(abl_half["dK_norm_total"]),
            "amp_scaling_1x_over_0p5x": float(abl_on["dK_norm_total"] / max(abl_half["dK_norm_total"], 1e-30)),
        },
        "yoshida4_integrity": y4_int,
        "kinetic_aliasing_positive_control": ka_ctrl,
    }
