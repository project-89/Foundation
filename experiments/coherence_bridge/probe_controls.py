"""CB-004 probes, clocks, resting free-fall, exact Born/discrete-GR comparators, and live continuing-CLR runners."""
from __future__ import annotations

import ctypes
import math
from typing import Any

import numpy as np
from scipy.optimize import brentq

from probe_bowls import H_SOURCE, L_BOWL, make_star_mask
from probe_engine import embed_bowl, make_philox_key

# Locked flying-probe periodic geometry (z-odd single-y-lobe Hermite-Gaussian: zero y-mirror, z=0 origin node)
NX_FLY, NY_FLY, NZ_FLY = 104, 56, 56
X0_FLY, Y0_FLY, Z0_FLY = NX_FLY // 2, NY_FLY // 2, NZ_FLY // 2
R_CUT = 11.5
IMPACT_B = 4.2
Z_NODE_OFFSET = 3.2
SIGMA_X = 5.0
SIGMA_W = 2.0
AMP_PRIM = 1e-4
DT_FLY = 0.05
PLANES_REL = (-13, 12, 18)  # downstream planes strictly outside R_cut = 11.5
VG_TARGET_MASS = 0.430
KX_NULL = 1.10
MU_LIGHT = 1.45
MU_HEAVY = 1.70
T_WINDOW_NULL = (-34.0, 40.0)
T_WINDOW_MASS = (-62.0, 68.0)

# Compact 32^3 periodic geometry for resting free-fall WEP and bound defect clocks
N_COMP = 32
C0_COMP = N_COMP // 2
FF_OFFSET_Y = 4.5
FF_SIGMA = 3.0
FF_MU_1 = 1.60
FF_MU_2 = 2.80
FF_T_END = 5.5
FF_DT = 0.025

# Identical-eigenvector bound material defect clocks at (0, 4, 0) vs far reference (0, 16, 0)
CLK_OFFSET_Y = 4
CLK_FAR_OFFSET_Y = 16
CLK_A_MU = (0.0, 7.5)    # bond-rich (~81.3% bond energy)
CLK_B_MU = (9.0, 16.5)   # rung-rich (~29.6% bond energy, H_B = H_A + 9 I in flat/fixed!)
CLK_SHIFT = 9.0
CLK_DT = 0.04
CLK_T_END = 80.0

# Live continuing dK/dt != 0 CLR passage parameters (cadence 24 * 0.05 = 1.20 time units)
LIVE_CLR_STRIDE = 24
LIVE_PRE_EPOCHS = 12
LIVE_SWEEPS_PER_EP = 4
LIVE_N_OR = 2
LIVE_ETA_DT = 0.05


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
    D = 4.0 * (np.sin(0.5 * qx)[:, None, None] ** 2
               + np.sin(0.5 * qy)[None, :, None] ** 2
               + np.sin(0.5 * qz)[None, None, :] ** 2)
    w2 = mu * mu + D
    return pk, qx, D, w2


def spectral_packet_stats(kx: float, mu: float) -> dict[str, float]:
    """Exact 3D spectral group velocity vg, kinetic fraction f_m, and C_N / C_F moments."""
    pk, qx, D, w2 = _zodd_spectrum(kx, mu)
    W = np.abs(pk) ** 2
    w = np.sqrt(w2)
    sin_x = np.sin(qx)[:, None, None]
    cos_x = np.cos(qx)[:, None, None]
    E_w = W * w2
    E_tot = float(np.sum(E_w))
    vg_eff = float(np.sum(W * w * sin_x) / E_tot)
    fm = float(np.sum(W * D) / E_tot)
    vx = np.divide(sin_x, w, out=np.zeros_like(w), where=w > 1e-15)
    mask = (qx > 1e-12)[:, None, None] & (vx > 1e-6)
    CN = np.where(mask, 2.0 - cos_x / np.maximum(vx * vx, 1e-12), 0.0)
    CF = np.where(mask, 2.0 - D * cos_x / np.maximum(sin_x * sin_x, 1e-12), 0.0)
    slow_frac = float(np.sum(E_w[vx < 0.20]) / E_tot)
    return {
        "kx": float(kx),
        "mu": float(mu),
        "vg_eff": vg_eff,
        "kinetic_fraction_fm": fm,
        "slow_tail_frac_lt_0p2": slow_frac,
        "mean_CN": float(np.sum(E_w * CN) / E_tot),
        "mean_CF": float(np.sum(E_w * CF) / E_tot),
    }


def calibrate_flying_species() -> dict[str, dict[str, Any]]:
    """Solve exact 3D matched carrier wavenumbers kx1, kx2 for VG_TARGET_MASS."""
    kx1 = brentq(lambda k: spectral_packet_stats(k, MU_LIGHT)["vg_eff"] - VG_TARGET_MASS, 0.20, 1.35, xtol=1e-10)
    kx2 = brentq(lambda k: spectral_packet_stats(k, MU_HEAVY)["vg_eff"] - VG_TARGET_MASS, 0.20, 1.35, xtol=1e-10)
    raw = [
        ("null",       KX_NULL, 0.0,      True,  T_WINDOW_NULL[0], T_WINDOW_NULL[1]),
        ("mass_light", kx1,     MU_LIGHT, True,  T_WINDOW_MASS[0], T_WINDOW_MASS[1]),
        ("mass_heavy", kx2,     MU_HEAVY, True,  T_WINDOW_MASS[0], T_WINDOW_MASS[1]),
        ("fix_light",  kx1,     MU_LIGHT, False, T_WINDOW_MASS[0], T_WINDOW_MASS[1]),
        ("fix_heavy",  kx2,     MU_HEAVY, False, T_WINDOW_MASS[0], T_WINDOW_MASS[1]),
    ]
    out: dict[str, dict[str, Any]] = {}
    for name, kx, mu, native, t0, t1 in raw:
        st = spectral_packet_stats(kx, mu)
        st.update(name=name, native=native, t0=float(t0), t1=float(t1))
        out[name] = st
    return out


def build_flying_packet(kx: float, mu: float, t0: float, dt: float = DT_FLY,
                        amp: float = AMP_PRIM, Nx: int = NX_FLY, Ny: int = NY_FLY,
                        Nz: int = NZ_FLY) -> tuple[np.ndarray, np.ndarray]:
    """Back-propagate the prescribed x=x0 z-odd single-y-lobe waist using exact Verlet dispersion."""
    pk, _, _, w2 = _zodd_spectrum(kx, mu, Nx=Nx, Ny=Ny, Nz=Nz)
    w = np.sqrt(w2)
    wv = (2.0 / dt) * np.arcsin(0.5 * dt * w)
    ph = np.exp(-1j * wv * t0)
    vf = -1j * np.sin(wv * dt) / dt
    th = np.ascontiguousarray(amp * np.real(np.fft.ifftn(pk * ph)), dtype=np.float64)
    p = np.ascontiguousarray(amp * np.real(np.fft.ifftn(pk * ph * vf)), dtype=np.float64)
    return th, p


def run_flying_probe(
    lib: ctypes.CDLL,
    th0: np.ndarray,
    p0: np.ndarray,
    Kpack: tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray],
    mu: float,
    native: bool,
    t0: float,
    t1: float,
    dt: float = DT_FLY,
    planes_rel: tuple[int, int, int] = PLANES_REL,
    compute_ehren: bool = True,
    linear_mode: int = 0,
) -> dict[str, float]:
    """Run one full 3D periodic flying probe trajectory and extract momentum, centroid, transit, and ledger."""
    Nx, Ny, Nz = th0.shape
    x0, y0 = Nx // 2, Ny // 2
    Kx, Ky, Kz, Ml = Kpack
    has_rung = 1 if mu > 0.0 else 0
    Rs = (mu * mu) * (Ml if native else np.ones_like(Ml)) if has_rung else np.zeros_like(Ml)
    n_steps = int(round((t1 - t0) / dt))
    pl = (ctypes.c_int * 3)(x0 + planes_rel[0], x0 + planes_rel[1], x0 + planes_rel[2])
    S, ST, SY = [(ctypes.c_double * 3)() for _ in range(3)]
    H0, He, dr, drm, Px0, Pxe, Py0, Pye, Fb, Fr, yc0, yce = [ctypes.c_double() for _ in range(12)]
    dp = ctypes.POINTER(ctypes.c_double)
    lib.run_periodic_probe(
        Nx, Ny, Nz,
        np.ascontiguousarray(th0).ctypes.data_as(dp), np.ascontiguousarray(p0).ctypes.data_as(dp),
        np.ascontiguousarray(Kx).ctypes.data_as(dp), np.ascontiguousarray(Ky).ctypes.data_as(dp),
        np.ascontiguousarray(Kz).ctypes.data_as(dp), np.ascontiguousarray(Rs).ctypes.data_as(dp),
        has_rung, t0, dt, n_steps, linear_mode, pl, y0,
        S, ST, SY, ctypes.byref(H0), ctypes.byref(He), ctypes.byref(dr), ctypes.byref(drm),
        ctypes.byref(Px0), ctypes.byref(Pxe), ctypes.byref(Py0), ctypes.byref(Pye),
        ctypes.byref(Fb) if compute_ehren else None, ctypes.byref(Fr) if compute_ehren else None,
        ctypes.byref(yc0), ctypes.byref(yce), None, None, None,
    )
    Sl = [float(S[i]) for i in range(3)]
    STl = [float(ST[i]) for i in range(3)]
    SYl = [float(SY[i]) for i in range(3)]
    T = [STl[i] / Sl[i] for i in range(3)]
    Y = [SYl[i] / Sl[i] for i in range(3)]
    dx_exit = float(planes_rel[2] - planes_rel[1])
    dPy = float(Pye.value - Py0.value)
    ehren_res = abs(dPy - (Fb.value + Fr.value)) if compute_ehren else 0.0
    return {
        "H0": float(H0.value),
        "Hend": float(He.value),
        "max_rel_H_drift": float(dr.value),
        "max_rel_Hmod_drift": float(drm.value),
        "Px0": float(Px0.value),
        "Px_end": float(Pxe.value),
        "Py0": float(Py0.value),
        "Py_end": float(Pye.value),
        "dPy": dPy,
        "vg_eff": float(Px0.value / H0.value),
        "daP": float(dPy / Px0.value),
        "daY": float((Y[2] - Y[1]) / dx_exit),
        "transit_T": float(T[2] - T[0]),
        "flux_ratio": float(Sl[2] / Sl[0]),
        "S2_over_H0": float(Sl[2] / H0.value),
        "F_bond_y": float(Fb.value),
        "F_rung_y": float(Fr.value),
        "ehren_abs_residual": float(ehren_res),
        "ehren_rel_residual": float(ehren_res / max(abs(dPy), 1e-30)) if compute_ehren else 0.0,
        "S_tot": Sl,
        "ST": STl,
        "SY": SYl,
    }


def run_flying_born_comparator(
    lib: ctypes.CDLL,
    th0: np.ndarray,
    p0: np.ndarray,
    Kpack: tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray],
    mu: float,
    native: bool,
    bond_scale: float,
    t0: float,
    t1: float,
    dt: float = DT_FLY,
    planes_rel: tuple[int, int, int] = PLANES_REL,
) -> dict[str, float]:
    """Exact discrete 3D first-order Born forward prediction for scalar (bond_scale=1) or discrete GR (bond_scale=2)."""
    Nx, Ny, Nz = th0.shape
    x0, y0 = Nx // 2, Ny // 2
    Kx, Ky, Kz, Ml = Kpack
    dKx = np.ascontiguousarray(Kx - 1.0, dtype=np.float64)
    dKy = np.ascontiguousarray(Ky - 1.0, dtype=np.float64)
    dKz = np.ascontiguousarray(Kz - 1.0, dtype=np.float64)
    dM = np.ascontiguousarray(Ml - 1.0, dtype=np.float64)
    rung_scale = 1.0 if (native and mu > 0.0) else 0.0
    n_steps = int(round((t1 - t0) / dt))
    pl = (ctypes.c_int * 3)(x0 + planes_rel[0], x0 + planes_rel[1], x0 + planes_rel[2])
    S0, ST0, SY0, dS, dST, dSY = [(ctypes.c_double * 3)() for _ in range(6)]
    H0, Px0, dPy = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
    dp = ctypes.POINTER(ctypes.c_double)
    lib.run_periodic_born(
        Nx, Ny, Nz,
        np.ascontiguousarray(th0).ctypes.data_as(dp), np.ascontiguousarray(p0).ctypes.data_as(dp),
        dKx.ctypes.data_as(dp), dKy.ctypes.data_as(dp), dKz.ctypes.data_as(dp), dM.ctypes.data_as(dp),
        mu * mu, bond_scale, rung_scale, t0, dt, n_steps, pl, y0,
        S0, ST0, SY0, dS, dST, dSY, ctypes.byref(H0), ctypes.byref(Px0), ctypes.byref(dPy),
    )
    # First-order shifts: d(ST/S) = (dST * S0 - ST0 * dS) / S0^2, d(SY/S) = (dSY * S0 - SY0 * dS) / S0^2
    dT_pl = [(dST[i] * S0[i] - ST0[i] * dS[i]) / (S0[i] * S0[i]) for i in range(3)]
    dY_pl = [(dSY[i] * S0[i] - SY0[i] * dS[i]) / (S0[i] * S0[i]) for i in range(3)]
    dx_exit = float(planes_rel[2] - planes_rel[1])
    return {
        "daP_born": float(dPy.value / Px0.value),
        "daY_born": float((dY_pl[2] - dY_pl[1]) / dx_exit),
        "dT_born": float(dT_pl[2] - dT_pl[0]),
        "H0": float(H0.value),
        "Px0": float(Px0.value),
    }


def build_resting_freefall_packets(N: int = N_COMP, y_off: float = FF_OFFSET_Y,
                                   sigma: float = FF_SIGMA, amp: float = AMP_PRIM) -> dict[float, list[tuple[np.ndarray, np.ndarray]]]:
    """Quadrature-averaged (cos & sin) matched Gaussian rest packets at (0, y_off, 0) for mu1, mu2."""
    c0 = N // 2
    xs = (np.arange(N) - c0).astype(np.float64)
    ys = (np.arange(N) - c0).astype(np.float64)
    zs = (np.arange(N) - c0).astype(np.float64)
    G = np.exp(-0.5 * (xs / sigma) ** 2)[:, None, None] * np.exp(-0.5 * ((ys - y_off) / sigma) ** 2)[None, :, None] * np.exp(-0.5 * (zs / sigma) ** 2)[None, None, :]
    G = np.ascontiguousarray(G / np.linalg.norm(G), dtype=np.float64)
    # Flat kinetic-equivalent effective frequency omega_eff = sqrt(<G | L_0 | G>)
    dG2 = float(np.sum((np.roll(G, -1, 0) - G) ** 2 + (np.roll(G, -1, 1) - G) ** 2 + (np.roll(G, -1, 2) - G) ** 2))
    out: dict[float, list[tuple[np.ndarray, np.ndarray]]] = {}
    for mu in (FF_MU_1, FF_MU_2):
        w_eff = math.sqrt(mu * mu + dG2)
        th_cos = np.ascontiguousarray(amp * G, dtype=np.float64)
        p_cos = np.zeros_like(th_cos)
        th_sin = np.zeros_like(th_cos)
        p_sin = np.ascontiguousarray(amp * w_eff * G, dtype=np.float64)
        out[mu] = [(th_cos, p_cos), (th_sin, p_sin)]
    return out


def run_resting_freefall(
    lib: ctypes.CDLL,
    ff_pkts: dict[float, list[tuple[np.ndarray, np.ndarray]]],
    Kpack: tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray],
    mu: float,
    native: bool,
    t_end: float = FF_T_END,
    dt: float = FF_DT,
) -> dict[str, float]:
    """Quadrature-averaged resting free-fall measurement (centroid drop dy and Ehrenfest acceleration a_Ehren)."""
    Kx, Ky, Kz, Ml = Kpack
    N = Kx.shape[0]
    c0 = N // 2
    Rs = (mu * mu) * (Ml if native else np.ones_like(Ml))
    n_steps = int(round(t_end / dt))
    dp = ctypes.POINTER(ctypes.c_double)
    dys, a_ehs, fbs, frs, ehrs, drifts, mdrifts = [], [], [], [], [], [], []
    for th0, p0 in ff_pkts[mu]:
        H0, He, dr, drm, Px0, Pxe, Py0, Pye, Fb, Fr, yc0, yce = [ctypes.c_double() for _ in range(12)]
        lib.run_periodic_probe(
            N, N, N,
            th0.ctypes.data_as(dp), p0.ctypes.data_as(dp),
            np.ascontiguousarray(Kx).ctypes.data_as(dp), np.ascontiguousarray(Ky).ctypes.data_as(dp),
            np.ascontiguousarray(Kz).ctypes.data_as(dp), np.ascontiguousarray(Rs).ctypes.data_as(dp),
            1, 0.0, dt, n_steps, 0, None, c0,
            None, None, None, ctypes.byref(H0), ctypes.byref(He), ctypes.byref(dr), ctypes.byref(drm),
            ctypes.byref(Px0), ctypes.byref(Pxe), ctypes.byref(Py0), ctypes.byref(Pye),
            ctypes.byref(Fb), ctypes.byref(Fr), ctypes.byref(yc0), ctypes.byref(yce),
            None, None, None,
        )
        dPy = float(Pye.value - Py0.value)
        dys.append(float(yce.value - yc0.value))
        a_ehs.append(dPy / (float(H0.value) * t_end))
        fbs.append(float(Fb.value))
        frs.append(float(Fr.value))
        ehrs.append(abs(dPy - (Fb.value + Fr.value)) / max(abs(dPy), 1e-30))
        drifts.append(float(dr.value))
        mdrifts.append(float(drm.value))
    return {
        "dy": float(np.mean(dys)),
        "a_ehren": float(np.mean(a_ehs)),
        "F_bond_mean": float(np.mean(fbs)),
        "F_rung_mean": float(np.mean(frs)),
        "max_ehren_rel_err": float(np.max(ehrs)),
        "max_rel_H_drift": float(np.max(drifts)),
        "max_rel_Hmod_drift": float(np.max(mdrifts)),
    }


def build_identical_eigenvector_clocks(N: int = N_COMP, dy_off: int = CLK_OFFSET_Y) -> dict[str, Any]:
    """Build 11^3 Dirichlet bound eigenmode shared identically by Clock A (0.0, 7.5) and Clock B (9.0, 16.5),
    embedded into the periodic N^3 box (approximate periodic eigenmode with boundary leak < 4e-7; exact L_B = L_A + 9 I)."""
    S = 11
    ch = S // 2
    n = S ** 3
    H = np.zeros((n, n), dtype=np.float64)

    def idx(x: int, y: int, z: int) -> int:
        return (x * S + y) * S + z

    for x in range(S):
        for y in range(S):
            for z in range(S):
                k = idx(x, y, z)
                H[k, k] = 6.0 + (CLK_A_MU[0] if (x == ch and y == ch and z == ch) else CLK_A_MU[1])
                for dx, dy, dz in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
                    nx, ny, nz = x + dx, y + dy, z + dz
                    if 0 <= nx < S and 0 <= ny < S and 0 <= nz < S:
                        H[k, idx(nx, ny, nz)] = -1.0
    evals, evecs = np.linalg.eigh(H)
    lamA = float(evals[0])
    lamB = lamA + CLK_SHIFT
    v0 = evecs[:, 0].reshape(S, S, S)
    bnd_leak = float(np.sum(v0 ** 2) - np.sum(v0[1:-1, 1:-1, 1:-1] ** 2))
    r_rms = math.sqrt(sum(((x - ch) ** 2 + (y - ch) ** 2 + (z - ch) ** 2) * float(v0[x, y, z] ** 2)
                          for x in range(S) for y in range(S) for z in range(S)))
    rung_A = sum((CLK_A_MU[0] if (x == ch and y == ch and z == ch) else CLK_A_MU[1]) * float(v0[x, y, z] ** 2)
                 for x in range(S) for y in range(S) for z in range(S))
    bond_E = lamA - rung_A

    c0 = N // 2
    ox, oy, oz = c0, (c0 + dy_off) % N, c0
    G = np.zeros((N, N, N), dtype=np.float64)
    for x in range(S):
        for y in range(S):
            for z in range(S):
                G[(ox + x - ch) % N, (oy + y - ch) % N, (oz + z - ch) % N] = v0[x, y, z]
    G = np.ascontiguousarray(G, dtype=np.float64)
    RpA = np.full((N, N, N), CLK_A_MU[1], dtype=np.float64)
    RpA[ox, oy, oz] = CLK_A_MU[0]
    RpB = np.full((N, N, N), CLK_B_MU[1], dtype=np.float64)
    RpB[ox, oy, oz] = CLK_B_MU[0]
    return {
        "G": G,
        "RpA": RpA,
        "RpB": RpB,
        "lamA": lamA,
        "lamB": lamB,
        "wA": math.sqrt(lamA),
        "wB": math.sqrt(lamB),
        "bond_frac_A": float(bond_E / lamA),
        "bond_frac_B": float(bond_E / lamB),
        "exact_fixed_ratio": float(lamB / lamA),
        "r_rms": float(r_rms),
        "bnd_leak": bnd_leak,
        "center": (ox, oy, oz),
    }


def clock_rayleigh_prediction(clk: dict[str, Any], which: str,
                              Kpack: tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray],
                              native: bool) -> float:
    """Exact first-order reference-state Rayleigh prediction d(ln w) = <v0 | dL | v0> / (2 lambda)."""
    Kx, Ky, Kz, Ml = Kpack
    G = clk["G"]
    Rp = clk["RpA"] if which == "A" else clk["RpB"]
    lam = clk["lamA"] if which == "A" else clk["lamB"]
    dE_bond = float(np.sum(
        (Kx - 1.0) * (np.roll(G, -1, 0) - G) ** 2
        + (Ky - 1.0) * (np.roll(G, -1, 1) - G) ** 2
        + (Kz - 1.0) * (np.roll(G, -1, 2) - G) ** 2
    ))
    dE_rung = float(np.sum(Rp * (Ml - 1.0) * (G ** 2))) if native else 0.0
    return 0.5 * (dE_bond + dE_rung) / lam


def run_bound_clock(
    lib: ctypes.CDLL,
    clk: dict[str, Any],
    which: str,
    Kpack: tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray],
    native: bool,
    dt: float = CLK_DT,
    t_end: float = CLK_T_END,
    amp: float = AMP_PRIM,
) -> dict[str, float]:
    """Run bound material defect clock dynamically and apply Astra's exact Verlet inversion w = (2/dt) sin(w_tilde dt / 2)."""
    Kx, Ky, Kz, Ml = Kpack
    N = Kx.shape[0]
    G = clk["G"]
    Rp = clk["RpA"] if which == "A" else clk["RpB"]
    w0 = clk["wA"] if which == "A" else clk["wB"]
    Rs = Rp * (Ml if native else np.ones_like(Ml))
    n_steps = int(round(t_end / dt))
    pq = np.zeros(n_steps + 1, dtype=np.float64)
    pp = np.zeros(n_steps + 1, dtype=np.float64)
    H0, He, dr, drm = ctypes.c_double(), ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
    dp = ctypes.POINTER(ctypes.c_double)
    th0 = np.ascontiguousarray(amp * G, dtype=np.float64)
    p0 = np.zeros_like(th0)
    lib.run_periodic_probe(
        N, N, N,
        th0.ctypes.data_as(dp), p0.ctypes.data_as(dp),
        np.ascontiguousarray(Kx).ctypes.data_as(dp), np.ascontiguousarray(Ky).ctypes.data_as(dp),
        np.ascontiguousarray(Kz).ctypes.data_as(dp), np.ascontiguousarray(Rs).ctypes.data_as(dp),
        1, 0.0, dt, n_steps, 0, None, N // 2,
        None, None, None, ctypes.byref(H0), ctypes.byref(He), ctypes.byref(dr), ctypes.byref(drm),
        None, None, None, None, None, None, None, None,
        G.ctypes.data_as(dp), pq.ctypes.data_as(dp), pp.ctypes.data_as(dp),
    )
    ts = np.arange(n_steps + 1, dtype=np.float64) * dt
    sl = ts >= 10.0
    ph = np.unwrap(np.arctan2(-pp / w0, pq))
    w_verlet = float(np.polyfit(ts[sl], ph[sl], 1)[0])
    w_true = (2.0 / dt) * math.sin(0.5 * w_verlet * dt)
    ray = clock_rayleigh_prediction(clk, which, Kpack, native)
    return {
        "w_verlet": w_verlet,
        "w_true": float(w_true),
        "rayleigh_pred": float(ray),
        "max_rel_H_drift": float(dr.value),
        "max_rel_Hmod_drift": float(drm.value),
    }


def run_homogeneous_local_speed_calibration(lib: ctypes.CDLL, clk: dict[str, Any]) -> list[dict[str, float]]:
    """CB-002 Clock.lean reconciliation: verify c_local = c_coord(K) / nu_clock(K) = 1.0000 across K in {0.95, 1.00, 1.05}."""
    N = N_COMP
    rows = []
    # Reference flat values
    K1 = (np.ones((N, N, N)), np.ones((N, N, N)), np.ones((N, N, N)), np.ones((N, N, N)))
    wA_ref = run_bound_clock(lib, clk, "A", K1, True)["w_true"]
    wB_ref = run_bound_clock(lib, clk, "B", K1, True)["w_true"]
    for K_val in (0.95, 1.00, 1.05):
        Kp = (np.full((N, N, N), K_val), np.full((N, N, N), K_val), np.full((N, N, N), K_val), np.full((N, N, N), K_val))
        wA = run_bound_clock(lib, clk, "A", Kp, True)["w_true"]
        wB = run_bound_clock(lib, clk, "B", Kp, True)["w_true"]
        wA_fix = run_bound_clock(lib, clk, "A", Kp, False)["w_true"]
        c_coord = math.sqrt(K_val)
        rows.append({
            "K_hom": float(K_val),
            "c_coord_rel": float(c_coord),
            "nu_A_nat_rel": float(wA / wA_ref),
            "nu_B_nat_rel": float(wB / wB_ref),
            "nu_A_fix_rel": float(wA_fix / wA_ref),
            "c_local_nat_A": float(c_coord / (wA / wA_ref)),
            "c_local_nat_B": float(c_coord / (wB / wB_ref)),
            "c_local_fix_A": float(c_coord / (wA_fix / wA_ref)),
            "nat_B_over_A_ratio_err": float(abs((wB / wA) - (wB_ref / wA_ref)) / (wB_ref / wA_ref)),
        })
    return rows


def run_live_clr_passage(
    lib: ctypes.CDLL,
    th0: np.ndarray,
    p0: np.ndarray,
    mu: float,
    native: bool,
    op_near: dict[str, float],
    K_init_L: np.ndarray,
    has_source: bool,
    feedback_on: bool,
    t0: float,
    t1: float,
    k0: int,
    k1: int,
    dt: float = DT_FLY,
    planes_rel: tuple[int, int, int] = PLANES_REL,
) -> dict[str, Any]:
    """Run one genuine live continuing dK/dt != 0 3D XY + CliffordCLR passage with exact B^T backreaction."""
    Nx, Ny, Nz = th0.shape
    x0, y0 = Nx // 2, Ny // 2
    n_steps = int(round((t1 - t0) / dt))
    pl = (ctypes.c_int * 3)(x0 + planes_rel[0], x0 + planes_rel[1], x0 + planes_rel[2])
    src_L = make_star_mask(L_BOWL, H_SOURCE if has_source else 0.0)
    K_in = np.ascontiguousarray(K_init_L.reshape(-1), dtype=np.float64)
    K_fin = np.zeros_like(K_in)
    S, ST, SY = [(ctypes.c_double * 3)() for _ in range(3)]
    H0, He, Ws, Wa, Jerr, Px0, Py0, Pye, minK, maxdK, rmsdK, fb_l2 = [ctypes.c_double() for _ in range(12)]
    dp = ctypes.POINTER(ctypes.c_double)
    lib.run_periodic_live_clr(
        Nx, Ny, Nz,
        np.ascontiguousarray(th0).ctypes.data_as(dp), np.ascontiguousarray(p0).ctypes.data_as(dp),
        mu * mu, 1 if mu > 0.0 else 0, 1 if native else 0,
        L_BOWL, op_near["beta_eq"], op_near["K_eq"], op_near["c_mean"],
        K_in.ctypes.data_as(dp), src_L.ctypes.data_as(dp),
        R_CUT, t0, dt, n_steps,
        LIVE_CLR_STRIDE, LIVE_PRE_EPOCHS, LIVE_SWEEPS_PER_EP, LIVE_N_OR, LIVE_ETA_DT,
        1 if feedback_on else 0, k0, k1, pl, y0,
        S, ST, SY,
        ctypes.byref(H0), ctypes.byref(He), ctypes.byref(Ws), ctypes.byref(Wa), ctypes.byref(Jerr),
        ctypes.byref(Px0), ctypes.byref(Py0), ctypes.byref(Pye),
        ctypes.byref(minK), ctypes.byref(maxdK), ctypes.byref(rmsdK), ctypes.byref(fb_l2),
        K_fin.ctypes.data_as(dp),
    )
    Sl = [float(S[i]) for i in range(3)]
    STl = [float(ST[i]) for i in range(3)]
    SYl = [float(SY[i]) for i in range(3)]
    T = [STl[i] / Sl[i] for i in range(3)]
    Y = [SYl[i] / Sl[i] for i in range(3)]
    dx_exit = float(planes_rel[2] - planes_rel[1])
    dH_obs = float(He.value - H0.value)
    w_err_abs = abs(dH_obs - Ws.value)
    return {
        "has_source": bool(has_source),
        "feedback_on": bool(feedback_on),
        "philox_key": [int(k0), int(k1)],
        "H0": float(H0.value),
        "Hend": float(He.value),
        "dH_observed": dH_obs,
        "W_signed": float(Ws.value),
        "W_abs": float(Wa.value),
        "jump_err_sum": float(Jerr.value),
        "jump_rel_err_H0": float(Jerr.value / max(abs(H0.value), 1e-30)),
        "jump_rel_err_Wabs": float(Jerr.value / max(Wa.value, 1e-30)),
        "work_rel_err_H0": float(w_err_abs / max(abs(H0.value), 1e-30)),
        "work_rel_err_Wabs": float(w_err_abs / max(Wa.value, 1e-18)),
        "Px0": float(Px0.value),
        "dPy": float(Pye.value - Py0.value),
        "daP": float((Pye.value - Py0.value) / Px0.value),
        "daY": float((Y[2] - Y[1]) / dx_exit),
        "transit_T": float(T[2] - T[0]),
        "flux_ratio": float(Sl[2] / Sl[0]),
        "min_K_live": float(minK.value),
        "max_dK_evol": float(maxdK.value),
        "rms_dK_evol": float(rmsdK.value),
        "peak_fb_l2": float(fb_l2.value),
        "K_final_L": K_fin.reshape(L_BOWL, L_BOWL, L_BOWL, 3),
        "S_tot": Sl,
        "ST": STl,
        "SY": SYl,
    }
