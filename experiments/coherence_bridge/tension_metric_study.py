"""CB-015 Provenance-Bound Driver & Clean-Git Audit Engine (v2.0.2):
Closed Living-Lattice Stress-Energy, Vilenkin-Tolman Tension-Sphere Benchmark,
and True 1/r Fluidized Metric Coupling.

Usage:
  python3 tension_metric_study.py --rehearsal --out-dir receipts/cb-015-rehearsal-v7 --workers 4
  python3 tension_metric_study.py --confirmatory --out-dir receipts/cb-015 --workers 8 --require-clean-git
  python3 tension_metric_study.py --audit-only receipts/cb-015 --require-clean-git
"""
from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import math
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

import numpy as np
from scipy.optimize import brentq
from scipy.special import ive
from scipy.stats import binomtest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import tension_metric_engine as eng  # noqa: E402

SCHEMA_VERSION = "cb-015-v2.0.2"
BUNDLE_FILES = [
    "cb-015.md",
    "LivingTensionSphereAndMetricBridge.lean",
    "receipts/lean-015.log",
    "tension_metric_engine.py",
    "tension_metric_study.py",
]

# Fixed physical parameters (v2.0.2)
L_BOX = 32
BETA_AMB = 0.38
ETA_DT = 0.25
N_THERM = 180
N_PROD = 160
R_SRC_P1 = 2.5
G_EFF_P1 = 0.020
G_EFF_P3 = 0.00080
R_SPHERE = 7.5
R_HOLLOW_IN = 4.0
R_HOLLOW_OUT = 7.5
HOLLOW_AMP = 0.12
ALPHA0_P3 = 0.80
SKY_E4 = 16.0
SKY_M2 = 0.14
SKY_R0 = 3.4
SKY_RELAX_STEPS = 3200
SKY_RELAX_DT = 0.0025
DT_BEAM = 0.016
NSTEPS_FAR = 625       # T = 10.0 (x0 = 11.0, actual x_cent ~ 18.4 at finite waist)
NSTEPS_P3_FULL = 1600  # T = 25.6 (x0 = 7.0 -> actual x_cent ~ 24.77 > x_exit = 23.07, cleanly exited sphere!)
K0_BEAM = 2.0 * math.pi * 8.0 / L_BOX  # pi/2
TIMELIKE_DT = 0.10
TIMELIKE_STEPS = 120   # T = 12.0 symplectic Velocity-Verlet geodesic release


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compute_bundle_digests() -> tuple[dict[str, str], str]:
    digests: dict[str, str] = {}
    h = hashlib.sha256()
    for rel in BUNDLE_FILES:
        p = HERE / rel
        d = sha256_file(p)
        digests[rel] = d
        h.update(f"{rel}:{d}\n".encode("utf-8"))
    return digests, h.hexdigest()


def git_info() -> tuple[str, bool]:
    head = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=str(HERE), text=True
    ).strip()
    st = subprocess.check_output(
        ["git", "status", "--porcelain", "--", str(HERE)], cwd=str(HERE), text=True
    ).strip()
    return head, (len(st) == 0)


def write_json_with_sidecar(path: Path, payload: dict[str, Any]) -> str:
    text = json.dumps(payload, indent=2, sort_keys=True) + "\n"
    path.write_text(text, encoding="utf-8")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    (path.parent / f"{path.name}.sha256").write_text(f"{digest}  {path.name}\n", encoding="utf-8")
    return digest


def verify_json_sidecar(path: Path) -> tuple[bool, str]:
    sc = path.parent / f"{path.name}.sha256"
    if not path.exists() or not sc.exists():
        return False, "missing"
    expected = sc.read_text(encoding="utf-8").strip().split()[0]
    actual = sha256_file(path)
    return (actual == expected), actual


def R_su2_py(K: float) -> float:
    return float(ive(2, 2.0 * K) / ive(1, 2.0 * K)) if K > 1e-12 else 0.5 * K


def leb26_equilibrium_ref(beta: float) -> list[float]:
    if abs(beta - 0.38) < 1e-9:
        return [8.899266250764146, 8.68284214858325, 8.576200549311745]
    K_u = brentq(lambda K: R_su2_py(K) * R_su2_py(2.0 * beta * K) - K / 13.0, 0.5, 13.0)
    return [K_u, K_u, K_u]


def grid_coords(L: int) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    g = np.arange(L, dtype=np.float64) - 0.5 * L
    X, Y, Z = np.meshgrid(g, g, g, indexing="ij")
    R = np.sqrt(X * X + Y * Y + Z * Z)
    return X, Y, Z, R


def radial_profile(field: np.ndarray, R: np.ndarray, r_max: int) -> np.ndarray:
    out = np.zeros(r_max + 1, dtype=np.float64)
    for r in range(r_max + 1):
        mask = (R >= r - 0.5) & (R < r + 0.5)
        out[r] = float(np.mean(field[mask])) if np.any(mask) else 0.0
    return out


def run_bath_py(
    L: int, beta_site: np.ndarray, g_site: np.ndarray | None, zone_mask: np.ndarray | None,
    K_init3: list[float], freeze_K: int, k0: int, k1: int,
    n_therm: int = N_THERM, n_prod: int = N_PROD,
) -> dict[str, Any]:
    lib = eng.get_cb15_lib()
    N = L * L * L
    dp = ctypes.POINTER(ctypes.c_double)
    ip = ctypes.POINTER(ctypes.c_int)
    b_arr = np.ascontiguousarray(beta_site.ravel(), dtype=np.float64)
    g_arr = np.ascontiguousarray(g_site.ravel(), dtype=np.float64) if g_site is not None else None
    z_arr = np.ascontiguousarray(zone_mask.ravel(), dtype=np.int32) if zone_mask is not None else None
    k3 = np.ascontiguousarray(K_init3, dtype=np.float64)
    s_out = np.zeros(N, dtype=np.float64)
    u_out = np.zeros(N, dtype=np.float64)
    td_out = np.zeros(3 * N, dtype=np.float64)
    tgd_out = np.zeros(3 * N, dtype=np.float64)
    to_out = np.zeros(3 * N, dtype=np.float64)
    diag20 = np.zeros(20, dtype=np.float64)
    lib.run_lebedev26_living_bath_cb15(
        L,
        b_arr.ctypes.data_as(dp),
        g_arr.ctypes.data_as(dp) if g_arr is not None else ctypes.cast(0, dp),
        z_arr.ctypes.data_as(ip) if z_arr is not None else ctypes.cast(0, ip),
        k3.ctypes.data_as(dp),
        ETA_DT, n_therm, n_prod, freeze_K,
        ctypes.c_uint32(k0 & 0xFFFFFFFF), ctypes.c_uint32(k1 & 0xFFFFFFFF),
        s_out.ctypes.data_as(dp), u_out.ctypes.data_as(dp),
        td_out.ctypes.data_as(dp), tgd_out.ctypes.data_as(dp), to_out.ctypes.data_as(dp),
        diag20.ctypes.data_as(dp),
    )
    return {
        "s": s_out.reshape(L, L, L),
        "u": u_out.reshape(L, L, L),
        "T_diag": td_out.reshape(L, L, L, 3),
        "T_grad_diag": tgd_out.reshape(L, L, L, 3),
        "T_off": to_out.reshape(L, L, L, 3),
        "diag20": diag20,
    }


def run_gw_beam_py(
    L: int, s_site: np.ndarray, h_init: np.ndarray, pi_init: np.ndarray,
    dt: float, n_steps: int, living_inertia: int = 1, return_final: bool = False,
) -> dict[str, Any]:
    lib = eng.get_cb15_lib()
    dp = ctypes.POINTER(ctypes.c_double)
    s_arr = np.ascontiguousarray(s_site.ravel(), dtype=np.float64)
    h_arr = np.ascontiguousarray(h_init.ravel(), dtype=np.float64)
    p_arr = np.ascontiguousarray(pi_init.ravel(), dtype=np.float64)
    diag5 = np.zeros(5, dtype=np.float64)
    h_out = np.zeros_like(h_arr) if return_final else None
    p_out = np.zeros_like(p_arr) if return_final else None
    lib.run_gw_curved_beam_cb15(
        L, s_arr.ctypes.data_as(dp), living_inertia,
        h_arr.ctypes.data_as(dp), p_arr.ctypes.data_as(dp),
        dt, n_steps, diag5.ctypes.data_as(dp),
        h_out.ctypes.data_as(dp) if return_final else ctypes.cast(0, dp),
        p_out.ctypes.data_as(dp) if return_final else ctypes.cast(0, dp),
    )
    res = {
        "D_in": float(diag5[0]),
        "dE_rel": float(diag5[1]),
        "E0": float(diag5[2]),
        "E1": float(diag5[3]),
        "x_cent": float(diag5[4]),
    }
    if return_final:
        res["non_tt_h"] = eng.non_tt_l2_fraction_cb15(L, h_out.reshape(6, L, L, L))
        res["non_tt_pi"] = eng.non_tt_l2_fraction_cb15(L, p_out.reshape(6, L, L, L))
    return res


def run_light_beam_py(
    L: int, s_site: np.ndarray, u_init: np.ndarray, v_init: np.ndarray,
    dt: float, n_steps: int, living_inertia: int = 1,
) -> dict[str, float]:
    lib = eng.get_cb15_lib()
    dp = ctypes.POINTER(ctypes.c_double)
    s_arr = np.ascontiguousarray(s_site.ravel(), dtype=np.float64)
    u_arr = np.ascontiguousarray(u_init.ravel(), dtype=np.float64)
    v_arr = np.ascontiguousarray(v_init.ravel(), dtype=np.float64)
    diag5 = np.zeros(5, dtype=np.float64)
    lib.run_light_curved_beam_cb15(
        L, s_arr.ctypes.data_as(dp), living_inertia,
        u_arr.ctypes.data_as(dp), v_arr.ctypes.data_as(dp),
        dt, n_steps, diag5.ctypes.data_as(dp),
    )
    return {
        "D_in": float(diag5[0]),
        "dE_rel": float(diag5[1]),
        "E0": float(diag5[2]),
        "E1": float(diag5[3]),
        "x_cent": float(diag5[4]),
    }


def relax_skyrmion_py(
    L: int = L_BOX, e4: float = SKY_E4, m2: float = SKY_M2, R0: float = SKY_R0,
    n_steps: int = SKY_RELAX_STEPS, step_dt: float = SKY_RELAX_DT,
) -> dict[str, Any]:
    lib = eng.get_cb15_lib()
    N = L * L * L
    dp = ctypes.POINTER(ctypes.c_double)
    e0 = np.zeros(N, dtype=np.float64)
    e2 = np.zeros(N, dtype=np.float64)
    e4_arr = np.zeros(N, dtype=np.float64)
    diag7 = np.zeros(7, dtype=np.float64)
    lib.relax_skyrmion_cb15(
        L, e4, m2, R0, n_steps, step_dt,
        e0.ctypes.data_as(dp), e2.ctypes.data_as(dp), e4_arr.ctypes.data_as(dp),
        diag7.ctypes.data_as(dp),
    )
    e0_3 = e0.reshape(L, L, L)
    e2_3 = e2.reshape(L, L, L)
    e4_3 = e4_arr.reshape(L, L, L)
    rho = e0_3 + e2_3 + e4_3
    trP = -e2_3 + e4_3 - 3.0 * e0_3
    return {
        "e0": e0_3, "e2": e2_3, "e4": e4_3, "rho": rho, "trP": trP,
        "e_norm": rho / float(np.sum(rho)),
        "E_tot": float(diag7[0]), "max_grad": float(diag7[1]), "B": int(round(diag7[2])),
        "E0": float(diag7[3]), "E2": float(diag7[4]), "E4": float(diag7[5]),
        "sum_raw": float(diag7[6]),
        "rel_err": abs(float(diag7[6]) - float(diag7[0])) / max(abs(float(diag7[0])), 1e-30),
    }


def extract_spherical_stress(
    X: np.ndarray, Y: np.ndarray, Z: np.ndarray, R: np.ndarray,
    dT_diag: np.ndarray, dT_off: np.ndarray, du: np.ndarray, r_box: int = 12,
) -> dict[str, Any]:
    """Compute exact spherical-shell radial & tangential stress projections and conditional
    static tangential-hoop support reconstruction (NOT a dynamical model of support rest mass,
    actuator energy, or reservoir momentum exchange)."""
    nz = R > 1e-12
    invR = np.where(nz, 1.0 / np.where(nz, R, 1.0), 0.0)
    rx, ry, rz = X * invR, Y * invR, Z * invR
    trT = dT_diag[..., 0] + dT_diag[..., 1] + dT_diag[..., 2]
    pr_3d = (
        rx * rx * dT_diag[..., 0] + ry * ry * dT_diag[..., 1] + rz * rz * dT_diag[..., 2]
        + 2.0 * (rx * ry * dT_off[..., 0] + rx * rz * dT_off[..., 1] + ry * rz * dT_off[..., 2])
    )
    pr_3d = np.where(nz, pr_3d, trT / 3.0)
    pt_3d = 0.5 * (trT - pr_3d)

    pr_sh = np.zeros(r_box + 1, dtype=np.float64)
    pt_sh = np.zeros(r_box, dtype=np.float64)
    u_sh = np.zeros(r_box, dtype=np.float64)
    w_sh = np.zeros(r_box, dtype=np.float64)
    for n in range(r_box):
        r_lo, r_hi = float(n), float(n + 1)
        w_sh[n] = (r_hi ** 3 - r_lo ** 3) / 3.0
        mask = (R >= r_lo) & (R < r_hi)
        if np.any(mask):
            pr_sh[n] = float(np.mean(pr_3d[mask]))
            pt_sh[n] = float(np.mean(pt_3d[mask]))
            u_sh[n] = float(np.mean(du[mask]))

    pr_boundary = pr_sh[r_box - 1]
    pr_closed = np.zeros(r_box + 1, dtype=np.float64)
    for n in range(r_box):
        pr_closed[n] = pr_sh[n] - pr_boundary * ((float(n) / float(r_box)) ** 2)
    pr_closed[r_box] = 0.0

    trP_open = 0.0
    trP_closed = 0.0
    pt_closed = np.zeros(r_box, dtype=np.float64)
    pt_sup = np.zeros(r_box, dtype=np.float64)
    M_rest_shell = 0.0
    for n in range(r_box):
        r_lo, r_hi = float(n), float(n + 1)
        trP_open += 4.0 * math.pi * w_sh[n] * (pr_sh[n] + 2.0 * pt_sh[n])
        target_flux = (r_hi ** 3) * pr_closed[n + 1] - (r_lo ** 3) * pr_closed[n]
        pt_closed[n] = 0.5 * (target_flux / w_sh[n] - pr_closed[n])
        pt_sup[n] = pt_closed[n] - pt_sh[n]
        trP_closed += 4.0 * math.pi * w_sh[n] * (pr_closed[n] + 2.0 * pt_closed[n])
        M_rest_shell += 4.0 * math.pi * w_sh[n] * u_sh[n]

    return {
        "trP_open": float(trP_open),
        "trP_closed": float(trP_closed),
        "M_rest_excess": float(M_rest_shell),
        "pr_sh": pr_sh[:r_box].tolist(),
        "pt_sh": pt_sh.tolist(),
        "pt_sup": pt_sup.tolist(),
    }


def build_modulated_tension_sphere_3d(
    L: int, R_arr: np.ndarray, R_sph: float, alpha0: float,
    s_ratio_3d: np.ndarray | None = None,
) -> dict[str, Any]:
    """Construct WEC/DEC-checked 3D filled tension sphere (rho = 1 on r <= R_sph)
    constitutively modulated by smooth even-polynomial fit to radial living stiffness ratio f(s)."""
    if s_ratio_3d is None:
        coeffs = np.array([1.0, 0.0, 0.0], dtype=np.float64)
    else:
        mask_in = R_arr <= R_sph
        s_in = R_arr[mask_in] / R_sph
        y_in = s_ratio_3d[mask_in]
        A = np.column_stack([np.ones_like(s_in), s_in ** 2, s_in ** 4])
        coeffs, _, _, _ = np.linalg.lstsq(A, y_in, rcond=None)

    c0, c2, c4 = float(coeffs[0]), float(coeffs[1]), float(coeffs[2])
    s = R_arr / R_sph
    inside = s <= 1.0
    s2 = np.where(inside, s * s, 1.0)
    f_val = c0 + c2 * s2 + c4 * (s2 * s2)
    sf_prime = 2.0 * c2 * s2 + 4.0 * c4 * (s2 * s2)

    one_m_s2 = np.where(inside, 1.0 - s2, 0.0)
    rho = np.where(inside, 1.0, 0.0)
    pr = np.where(inside, -alpha0 * f_val * (one_m_s2 ** 2), 0.0)
    spr = np.where(inside, -alpha0 * (sf_prime * (one_m_s2 ** 2) - 4.0 * s2 * f_val * one_m_s2), 0.0)
    pt = np.where(inside, pr + 0.5 * spr, 0.0)
    trP = pr + 2.0 * pt
    rho_act = rho + trP

    def m_act_1d(sv: float) -> float:
        fv = c0 + c2 * (sv ** 2) + c4 * (sv ** 4)
        return (sv ** 3) * (1.0 / 3.0 - alpha0 * fv * ((1.0 - sv * sv) ** 2))

    def m_opt_1d(sv: float) -> float:
        fv = c0 + c2 * (sv ** 2) + c4 * (sv ** 4)
        return (sv ** 3) * (2.0 / 3.0 - alpha0 * fv * ((1.0 - sv * sv) ** 2))

    def g_turn(sv: float) -> float:
        fv = c0 + c2 * (sv ** 2) + c4 * (sv ** 4)
        return 1.0 / 3.0 - alpha0 * fv * ((1.0 - sv * sv) ** 2)

    if g_turn(0.0) < 0.0 and g_turn(1.0) > 0.0:
        s_star = float(brentq(g_turn, 0.0, 1.0))
    else:
        s_star = 0.0

    pr_in = pr[inside]
    pt_in = pt[inside]
    min_wec_r = float(np.min(1.0 + pr_in))
    min_wec_t = float(np.min(1.0 + pt_in))
    max_dec_r = float(np.max(np.abs(pr_in)))
    max_dec_t = float(np.max(np.abs(pt_in)))
    wec_dec_ok = (min_wec_r >= 0.0) and (min_wec_t >= 0.0) and (max_dec_r <= 1.0) and (max_dec_t <= 1.0)

    sum_rho = float(np.sum(rho))
    sum_act = float(np.sum(rho_act))
    voxel_laue_rel = abs(sum_act - sum_rho) / max(sum_rho, 1e-30)

    return {
        "rho": rho, "pr": pr, "pt": pt, "trP": trP, "rho_act": rho_act,
        "coeffs": [c0, c2, c4],
        "s_star": s_star,
        "m_act_half": float(m_act_1d(0.5)),
        "m_opt_half": float(m_opt_1d(0.5)),
        "m_act_edge": float(m_act_1d(1.0)),
        "wec_dec_ok": bool(wec_dec_ok),
        "min_wec_r": min_wec_r, "min_wec_t": min_wec_t,
        "max_dec_r": max_dec_r, "max_dec_t": max_dec_t,
        "sum_rho": sum_rho, "sum_act": sum_act,
        "voxel_laue_rel": float(voxel_laue_rel),
    }


def build_hollow_shell_3d(
    R_arr: np.ndarray, R_in: float = R_HOLLOW_IN, R_out: float = R_HOLLOW_OUT,
    amp: float = HOLLOW_AMP, target_mass: float | None = None,
) -> dict[str, Any]:
    """Smooth C^2 self-balanced WEC+DEC-compliant hollow spherical tension shell on [R_in, R_out]:
       rho = scale * sin^2(pi u),  pr = -amp * scale * sin^4(pi u),  pt = pr + 0.5 * r * dpr/dr.
    Since sin^3(pi u) / sin^2(pi u) = sin(pi u) is bounded everywhere, |pr| <= rho and |pt| <= rho
    hold pointwise at 100% of occupied shell sites for amp = 0.12."""
    in_shell = (R_arr > R_in) & (R_arr < R_out)
    u = np.where(in_shell, (R_arr - R_in) / (R_out - R_in), 0.0)
    s_u = np.where(in_shell, np.sin(np.pi * u), 0.0)
    c_u = np.where(in_shell, np.cos(np.pi * u), 0.0)
    rho_raw = s_u ** 2
    scale = (target_mass / float(np.sum(rho_raw))) if (target_mass is not None) else 1.0
    rho = scale * rho_raw
    pr = np.where(in_shell, -amp * scale * (s_u ** 4), 0.0)
    dpr_dr = np.where(in_shell, -amp * scale * 4.0 * (s_u ** 3) * c_u * (np.pi / (R_out - R_in)), 0.0)
    pt = np.where(in_shell, pr + 0.5 * R_arr * dpr_dr, 0.0)
    trP = pr + 2.0 * pt
    rho_act = rho + trP

    occ = rho > 0.0
    min_wec_r = float(np.min((rho + pr)[occ]))
    min_wec_t = float(np.min((rho + pt)[occ]))
    max_dec_r = float(np.max(np.abs(pr[occ]) / rho[occ]))
    max_dec_t = float(np.max(np.abs(pt[occ]) / rho[occ]))
    wec_dec_ok = (min_wec_r >= 0.0) and (min_wec_t >= 0.0) and (max_dec_r <= 1.0) and (max_dec_t <= 1.0)

    return {
        "rho": rho, "pr": pr, "pt": pt, "trP": trP, "rho_act": rho_act,
        "sum_rho": float(np.sum(rho)),
        "wec_dec_ok": bool(wec_dec_ok),
        "min_wec_r": min_wec_r, "min_wec_t": min_wec_t,
        "max_dec_r": max_dec_r, "max_dec_t": max_dec_t,
    }


def measure_radial_accel(Phi: np.ndarray, X: np.ndarray, Y: np.ndarray, Z: np.ndarray, R: np.ndarray, r_tgt: float) -> float:
    """Shell-averaged timelike radial acceleration a_r = +dPhi/dr (> 0 OUTWARD repulsive, < 0 INWARD attractive)."""
    gx = 0.5 * (np.roll(Phi, -1, axis=0) - np.roll(Phi, 1, axis=0))
    gy = 0.5 * (np.roll(Phi, -1, axis=1) - np.roll(Phi, 1, axis=1))
    gz = 0.5 * (np.roll(Phi, -1, axis=2) - np.roll(Phi, 1, axis=2))
    nz = R > 1e-12
    invR = np.where(nz, 1.0 / np.where(nz, R, 1.0), 0.0)
    dPhi_dr = (gx * X + gy * Y + gz * Z) * invR
    mask = (R >= r_tgt - 0.5) & (R < r_tgt + 0.5)
    return float(np.mean(dPhi_dr[mask]))


def release_timelike_geodesic(
    Phi: np.ndarray, r0: float, dt: float = TIMELIKE_DT, n_steps: int = TIMELIKE_STEPS,
) -> float:
    """Real-time symplectic Velocity-Verlet release from rest of 6 symmetric massive test particles
    at radius r0 along (+/-x, +/-y, +/-z) under a = +grad(Phi) (trilinear interpolation).
    Returns mean radial displacement Delta r = r(T) - r0 (> 0 OUTWARD repulsive, < 0 INWARD attractive)."""
    L = Phi.shape[0]
    gx = 0.5 * (np.roll(Phi, -1, axis=0) - np.roll(Phi, 1, axis=0))
    gy = 0.5 * (np.roll(Phi, -1, axis=1) - np.roll(Phi, 1, axis=1))
    gz = 0.5 * (np.roll(Phi, -1, axis=2) - np.roll(Phi, 1, axis=2))

    def interp3(arr: np.ndarray, x: float, y: float, z: float) -> float:
        fx = (x + 0.5 * L) % L
        fy = (y + 0.5 * L) % L
        fz = (z + 0.5 * L) % L
        ix = int(math.floor(fx)) % L
        iy = int(math.floor(fy)) % L
        iz = int(math.floor(fz)) % L
        tx = fx - math.floor(fx)
        ty = fy - math.floor(fy)
        tz = fz - math.floor(fz)
        ix1 = (ix + 1) % L
        iy1 = (iy + 1) % L
        iz1 = (iz + 1) % L
        c00 = arr[ix, iy, iz] * (1.0 - tx) + arr[ix1, iy, iz] * tx
        c10 = arr[ix, iy1, iz] * (1.0 - tx) + arr[ix1, iy1, iz] * tx
        c01 = arr[ix, iy, iz1] * (1.0 - tx) + arr[ix1, iy, iz1] * tx
        c11 = arr[ix, iy1, iz1] * (1.0 - tx) + arr[ix1, iy1, iz1] * tx
        c0 = c00 * (1.0 - ty) + c10 * ty
        c1 = c01 * (1.0 - ty) + c11 * ty
        return float(c0 * (1.0 - tz) + c1 * tz)

    dirs = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    drs = []
    for dx, dy, dz in dirs:
        pos = np.array([r0 * dx, r0 * dy, r0 * dz], dtype=np.float64)
        vel = np.zeros(3, dtype=np.float64)
        acc = np.array([interp3(gx, pos[0], pos[1], pos[2]),
                        interp3(gy, pos[0], pos[1], pos[2]),
                        interp3(gz, pos[0], pos[1], pos[2])], dtype=np.float64)
        for _ in range(n_steps):
            vel += 0.5 * dt * acc
            pos += dt * vel
            acc = np.array([interp3(gx, pos[0], pos[1], pos[2]),
                            interp3(gy, pos[0], pos[1], pos[2]),
                            interp3(gz, pos[0], pos[1], pos[2])], dtype=np.float64)
            vel += 0.5 * dt * acc
        drs.append(float(np.linalg.norm(pos) - r0))
    return float(np.mean(drs))


def fit_yukawa_source_free(prof_ds: np.ndarray, r_lo: int = 3, r_hi: int = 6) -> tuple[float, float]:
    """Fit nonlocal Yukawa decay ln(r * |ds(r)|) = a - m_K * r on strictly source-free shells r_lo..r_hi."""
    rs = np.arange(r_lo, r_hi + 1, dtype=np.float64)
    vals = np.abs(prof_ds[r_lo : r_hi + 1])
    if np.any(vals <= 1e-15):
        return 0.0, 0.0
    ys = np.log(rs * vals)
    slope, intercept = np.polyfit(rs, ys, 1)
    m_K = float(-slope)
    pred = intercept + slope * rs
    ss_res = float(np.sum((ys - pred) ** 2))
    ss_tot = float(np.sum((ys - np.mean(ys)) ** 2))
    r2 = float(1.0 - ss_res / max(ss_tot, 1e-30))
    return m_K, r2


def run_stage99(ns: int) -> dict[str, Any]:
    """Deterministic Stage 99 G0 integrity, algebraic, PDE, and benchmark verification."""
    t0 = time.time()
    lib = eng.get_cb15_lib()
    dp = ctypes.POINTER(ctypes.c_double)

    # 1. Wood S^3 sampler check with strictly disjoint rehearsal/confirmatory keys
    wood_rows = []
    wood_ok = True
    for idx_k, kappa in enumerate([0.5, 2.0, 8.0, 20.0]):
        out7 = np.zeros(7, dtype=np.float64)
        wood_k0 = (ns ^ 0x00007000) | idx_k
        lib.verify_wood_s3_sampler_cb15(
            kappa, 60000, ctypes.c_uint32(wood_k0), ctypes.c_uint32(0x13579BDF),
            out7.ctypes.data_as(dp),
        )
        ex_m1 = R_su2_py(0.5 * kappa)
        z_err = abs(float(out7[0]) - ex_m1) / max(float(out7[6]), 1e-12)
        ok = (z_err < 4.5) and (float(out7[5]) < 1e-13) and (float(out7[2]) < 0.01)
        wood_ok = wood_ok and ok
        wood_rows.append({
            "kappa": kappa, "exact_m1": ex_m1, "mean_t": float(out7[0]),
            "z_err": float(z_err), "max_norm_err": float(out7[5]), "max_orth_mean": float(out7[2]),
            "k0_hex": f"0x{wood_k0:08X}",
        })

    # 2. U_CLR quadrature check (5-point derivative with h=0.002 on and off table knots)
    K_pts = np.linspace(0.2007, 14.0007, 139, dtype=np.float64)
    u_out4 = np.zeros(4, dtype=np.float64)
    lib.verify_uclr_table_cb15(len(K_pts), K_pts.ctypes.data_as(dp), u_out4.ctypes.data_as(dp))
    uclr_check = {
        "max_val_err": float(u_out4[0]),
        "max_der_err": float(u_out4[1]),
        "min_hbond": float(u_out4[2]),
        "h_min_bond": float(u_out4[3]),
    }

    # 3. Fluidized PPN gamma vs solid shear m_s^2, periodic FFT residual, open-kernel direct sum,
    #    analytic continuum 1/r fit, and fixed-lapse 2.000x / 0.667x beam benchmark
    X32, Y32, Z32, R32 = grid_coords(L_BOX)
    w_comp = np.where(R32 < R_SRC_P1, (1.0 - (R32 / R_SRC_P1) ** 2) ** 2, 0.0)
    ppn_rows = {}
    max_fft_res = 0.0
    for ms2 in [0.0, 0.5, 1.0, 2.0]:
        Phi, Psi, res = eng.solve_fluidized_metric_fft(w_comp, G_EFF_P1, ms2=ms2)
        max_fft_res = max(max_fft_res, res)
        k2_t, kap_t, rho_t, phi_t = 0.75, 1.2, 0.4, 0.35
        psi_opt = ((2.0 - ms2) / (2.0 + ms2)) * phi_t
        E_opt = kap_t * k2_t * (2.0 * psi_opt**2 - 4.0 * phi_t * psi_opt + ms2 * (phi_t + psi_opt)**2) + rho_t * phi_t
        E_p = kap_t * k2_t * (2.0 * (psi_opt + 1e-4)**2 - 4.0 * phi_t * (psi_opt + 1e-4) + ms2 * (phi_t + psi_opt + 1e-4)**2) + rho_t * phi_t
        E_m = kap_t * k2_t * (2.0 * (psi_opt - 1e-4)**2 - 4.0 * phi_t * (psi_opt - 1e-4) + ms2 * (phi_t + psi_opt - 1e-4)**2) + rho_t * phi_t
        gamma_meas = float(np.sum(Psi * Phi) / np.sum(Phi * Phi))
        gamma_pred = (2.0 - ms2) / (2.0 + ms2)
        ppn_rows[f"ms2_{ms2:.1f}"] = {
            "gamma_meas": gamma_meas, "gamma_pred": gamma_pred,
            "abs_err": abs(gamma_meas - gamma_pred),
            "is_strict_min": bool((E_p > E_opt) and (E_m > E_opt)),
            "fft_res": res,
        }

    # Direct summation check of open Hockney-Eastwood convolution at 6 test sites
    phi_open_w = eng.convolve_open_1overr(w_comp)
    nz_idx = np.argwhere(w_comp > 0.0)
    nz_vals = w_comp[w_comp > 0.0]
    max_direct_err = 0.0
    for pt in [(16, 16, 16), (16, 18, 16), (16, 20, 16), (16, 25, 16), (20, 22, 19), (24, 16, 16)]:
        d2 = (nz_idx[:, 0] - pt[0])**2 + (nz_idx[:, 1] - pt[1])**2 + (nz_idx[:, 2] - pt[2])**2
        dist = np.sqrt(d2.astype(np.float64))
        kern = np.where(dist > 0.5, 1.0 / (4.0 * np.pi * np.where(dist > 0.5, dist, 1.0)), 0.252731009859)
        direct_v = float(np.sum(kern * nz_vals))
        err = abs(direct_v - float(phi_open_w[pt])) / max(abs(direct_v), 1e-30)
        max_direct_err = max(max_direct_err, err)

    # Analytic continuum 1/r fit on exterior r = 3..14 using exact shell-voxel mean of 1/(4*pi*R)
    prof_phi_w = radial_profile(phi_open_w, R32, 14)
    M_w = float(np.sum(w_comp))
    y_ext = prof_phi_w[3:15]
    x_cont = np.array([
        M_w * float(np.mean(1.0 / (4.0 * math.pi * R32[(R32 >= r - 0.5) & (R32 < r + 0.5)])))
        for r in range(3, 15)
    ], dtype=np.float64)
    r2_continuum_1overr = float(1.0 - np.sum((y_ext - x_cont) ** 2) / max(float(np.sum((y_ext - np.mean(y_ext)) ** 2)), 1e-30))
    rel_continuum_r8 = abs(float(prof_phi_w[8]) - float(x_cont[5])) / max(abs(float(x_cont[5])), 1e-30)

    # Deterministic fixed-lapse Einstein doubling (2.000x) and rigid-shear ms2=1 (0.667x) beam check at b=9
    Ph_fl, Ps_fl = eng.solve_linearized_gr_open(w_comp, None, 0.040, ms2=0.0)
    Ph_m1, Ps_m1 = eng.solve_linearized_gr_open(w_comp, None, 0.040, ms2=1.0)
    s_flat = np.ones((L_BOX, L_BOX, L_BOX), dtype=np.float64)
    hp9, pp9 = eng.build_tt_projected_beam_cb15(L_BOX, 11.0, 16.0 + 9.0, 16.0, 1.8, 1.4, K0_BEAM, "plus", 0.01)
    f9 = run_gw_beam_py(L_BOX, s_flat, hp9, pp9, DT_BEAM, NSTEPS_FAR, 1)
    b9_fl = run_gw_beam_py(L_BOX, np.exp(-(Ph_fl + Ps_fl)), hp9, pp9, DT_BEAM, NSTEPS_FAR, 1)
    b9_nw = run_gw_beam_py(L_BOX, np.exp(-Ph_fl), hp9, pp9, DT_BEAM, NSTEPS_FAR, 1)
    b9_m1 = run_gw_beam_py(L_BOX, np.exp(-(Ph_m1 + Ps_m1)), hp9, pp9, DT_BEAM, NSTEPS_FAR, 1)
    fixed_lapse_doubling = (b9_fl["D_in"] - f9["D_in"]) / max(abs(b9_nw["D_in"] - f9["D_in"]), 1e-12)
    fixed_lapse_ms1_ratio = (b9_m1["D_in"] - f9["D_in"]) / max(abs(b9_fl["D_in"] - f9["D_in"]), 1e-12)

    # 4. Filled tension-sphere true-linearized-GR benchmark (alpha = 1.0, 0.30, 0.80) + L=32 vs L=48
    ts_a1 = build_modulated_tension_sphere_3d(L_BOX, R32, R_SPHERE, 1.0, None)
    ts_sub = build_modulated_tension_sphere_3d(L_BOX, R32, R_SPHERE, 0.30, None)
    ts_base = build_modulated_tension_sphere_3d(L_BOX, R32, R_SPHERE, ALPHA0_P3, None)
    dust_32 = build_modulated_tension_sphere_3d(L_BOX, R32, R_SPHERE, 0.0, None)

    Phi_ts32, Psi_ts32 = eng.solve_linearized_gr_open(ts_base["rho"], ts_base["trP"], G_EFF_P3, ms2=0.0)
    Phi_du32, Psi_du32 = eng.solve_linearized_gr_open(dust_32["rho"], dust_32["trP"], G_EFF_P3, ms2=0.0)
    a_in_ts32 = measure_radial_accel(Phi_ts32, X32, Y32, Z32, R32, 3.0)
    a_in_du32 = measure_radial_accel(Phi_du32, X32, Y32, Z32, R32, 3.0)
    a_out_ts32 = measure_radial_accel(Phi_ts32, X32, Y32, Z32, R32, 11.0)
    a_out_du32 = measure_radial_accel(Phi_du32, X32, Y32, Z32, R32, 11.0)
    ext_match_32 = abs(a_out_ts32 - a_out_du32) / max(abs(a_out_du32), 1e-30)

    dr_in_ts32 = release_timelike_geodesic(Phi_ts32, 2.5)
    dr_in_du32 = release_timelike_geodesic(Phi_du32, 2.5)
    dr_out_ts32 = release_timelike_geodesic(Phi_ts32, 11.0)
    dr_out_du32 = release_timelike_geodesic(Phi_du32, 11.0)
    dr_ext_match_32 = abs(dr_out_ts32 - dr_out_du32) / max(abs(dr_out_du32), 1e-30)

    # True-GR full-transit null rays (b = 2.5, x0 = 7.0, T = 25.6, x_cent ~ 24.77 > x_exit = 23.07) & far-exterior b=10.5, 11.5
    sm_ts32 = np.exp(-(Phi_ts32 + Psi_ts32))
    sm_du32 = np.exp(-(Phi_du32 + Psi_du32))
    hp_f, pp_f = eng.build_tt_projected_beam_cb15(L_BOX, 7.0, 16.0 + 2.5, 16.0, 1.4, 1.2, K0_BEAM, "plus", 0.01)
    hx_f, px_f = eng.build_tt_projected_beam_cb15(L_BOX, 7.0, 16.0 + 2.5, 16.0, 1.4, 1.2, K0_BEAM, "cross", 0.01)
    ul_f, vl_f = eng.build_light_beam_cb15(L_BOX, 7.0, 16.0 + 2.5, 16.0, 1.4, 1.2, K0_BEAM, 0.01)
    fp_f = run_gw_beam_py(L_BOX, s_flat, hp_f, pp_f, DT_BEAM, NSTEPS_P3_FULL, 1)
    fx_f = run_gw_beam_py(L_BOX, s_flat, hx_f, px_f, DT_BEAM, NSTEPS_P3_FULL, 1)
    fl_f = run_light_beam_py(L_BOX, s_flat, ul_f, vl_f, DT_BEAM, NSTEPS_P3_FULL, 1)
    gp_ts = run_gw_beam_py(L_BOX, sm_ts32, hp_f, pp_f, DT_BEAM, NSTEPS_P3_FULL, 1, return_final=True)
    gx_ts = run_gw_beam_py(L_BOX, sm_ts32, hx_f, px_f, DT_BEAM, NSTEPS_P3_FULL, 1)
    gl_ts = run_light_beam_py(L_BOX, sm_ts32, ul_f, vl_f, DT_BEAM, NSTEPS_P3_FULL, 1)
    gp_du = run_gw_beam_py(L_BOX, sm_du32, hp_f, pp_f, DT_BEAM, NSTEPS_P3_FULL, 1)
    gl_du = run_light_beam_py(L_BOX, sm_du32, ul_f, vl_f, DT_BEAM, NSTEPS_P3_FULL, 1)

    D_full_gwp_ts = gp_ts["D_in"] - fp_f["D_in"]
    D_full_gwx_ts = gx_ts["D_in"] - fx_f["D_in"]
    D_full_light_ts = gl_ts["D_in"] - fl_f["D_in"]
    D_full_gwp_du = gp_du["D_in"] - fp_f["D_in"]
    D_full_light_du = gl_du["D_in"] - fl_f["D_in"]

    # Far-exterior static benchmark b = 10.5 and 11.5
    ext_static = {}
    for b_tag, b_val in [("b105", 10.5), ("b115", 11.5)]:
        hp_o, pp_o = eng.build_tt_projected_beam_cb15(L_BOX, 11.0, 16.0 + b_val, 16.0, 1.8, 1.2, K0_BEAM, "plus", 0.01)
        f_o = run_gw_beam_py(L_BOX, s_flat, hp_o, pp_o, DT_BEAM, NSTEPS_FAR, 1)
        r_ts = run_gw_beam_py(L_BOX, sm_ts32, hp_o, pp_o, DT_BEAM, NSTEPS_FAR, 1)
        r_du = run_gw_beam_py(L_BOX, sm_du32, hp_o, pp_o, DT_BEAM, NSTEPS_FAR, 1)
        dt_v = r_ts["D_in"] - f_o["D_in"]
        dd_v = r_du["D_in"] - f_o["D_in"]
        ext_static[b_tag] = {
            "ts": dt_v, "dust": dd_v, "rel_err": abs(dt_v - dd_v) / max(abs(dd_v), 1e-12),
            "x_cent": r_ts["x_cent"],
        }

    # L=48 convergence check
    L48 = 48
    X48, Y48, Z48, R48 = grid_coords(L48)
    ts_48 = build_modulated_tension_sphere_3d(L48, R48, 1.5 * R_SPHERE, ALPHA0_P3, None)
    dust_48 = build_modulated_tension_sphere_3d(L48, R48, 1.5 * R_SPHERE, 0.0, None)
    Phi_ts48, _ = eng.solve_linearized_gr_open(ts_48["rho"], ts_48["trP"], G_EFF_P3, ms2=0.0)
    Phi_du48, _ = eng.solve_linearized_gr_open(dust_48["rho"], dust_48["trP"], G_EFF_P3, ms2=0.0)
    a_out_ts48 = measure_radial_accel(Phi_ts48, X48, Y48, Z48, R48, 16.5)
    a_out_du48 = measure_radial_accel(Phi_du48, X48, Y48, Z48, R48, 16.5)
    ext_match_48 = abs(a_out_ts48 - a_out_du48) / max(abs(a_out_du48), 1e-30)

    # 5. WEC+DEC-compliant smooth hollow-shell vacuum core null (R_in=4.0, R_out=7.5)
    hollow_32 = build_hollow_shell_3d(R32, R_in=R_HOLLOW_IN, R_out=R_HOLLOW_OUT, amp=HOLLOW_AMP, target_mass=dust_32["sum_rho"])
    Phi_hol, _ = eng.solve_linearized_gr_open(hollow_32["rho"], hollow_32["trP"], G_EFF_P3, ms2=0.0)
    a_in_hol = measure_radial_accel(Phi_hol, X32, Y32, Z32, R32, 2.5)
    a_out_hol = measure_radial_accel(Phi_hol, X32, Y32, Z32, R32, 11.0)
    dr_in_hol = release_timelike_geodesic(Phi_hol, 2.5)
    dr_out_hol = release_timelike_geodesic(Phi_hol, 11.0)
    hol_in_a_ratio = abs(a_in_hol) / max(abs(a_in_ts32), 1e-30)
    hol_in_dr_ratio = abs(dr_in_hol) / max(abs(dr_in_ts32), 1e-30)
    hol_ext_match = abs(a_out_hol - a_out_du32) / max(abs(a_out_du32), 1e-30)

    # 6. Full-energy Skyrmion relaxation & continuum-dilation trace
    sky = relax_skyrmion_py(L=L_BOX)
    core_mask = R32 <= 2.5
    skin_mask = (R32 >= 3.5) & (R32 <= 7.5)
    sky_core_trP = float(np.sum(sky["trP"][core_mask]))
    sky_skin_trP = float(np.sum(sky["trP"][skin_mask]))

    # 7. Conditional static tangential-hoop support reconstruction identity on synthetic stress
    syn_Td = np.zeros((L_BOX, L_BOX, L_BOX, 3), dtype=np.float64)
    syn_To = np.zeros((L_BOX, L_BOX, L_BOX, 3), dtype=np.float64)
    syn_Td[..., 0] = -0.5 * np.exp(-0.5 * (R32 / 3.0) ** 2)
    syn_Td[..., 1] = -0.5 * np.exp(-0.5 * (R32 / 3.0) ** 2)
    syn_Td[..., 2] = -0.5 * np.exp(-0.5 * (R32 / 3.0) ** 2)
    syn_laue = extract_spherical_stress(X32, Y32, Z32, R32, syn_Td, syn_To, np.exp(-0.5 * (R32 / 3.0) ** 2))

    # 8. Entry P_TT pure-gauge invariance & energy/centroid conservation
    hp_pg, pp_pg = eng.build_tt_projected_beam_cb15(L_BOX, 7.0, 16.0 + 2.5, 16.0, 1.4, 1.2, K0_BEAM, "plus", 0.01, 0.05)
    gp_pg = run_gw_beam_py(L_BOX, sm_ts32, hp_pg, pp_pg, DT_BEAM, NSTEPS_P3_FULL, 1)
    gauge_diff = abs(gp_ts["D_in"] - gp_pg["D_in"])

    return {
        "elapsed_sec": time.time() - t0,
        "wood_s3_ok": bool(wood_ok),
        "wood_s3_rows": wood_rows,
        "uclr_check": uclr_check,
        "ppn_rows": ppn_rows,
        "max_fft_res": float(max_fft_res),
        "open_kernel_check": {
            "max_direct_sum_rel_err": float(max_direct_err),
            "r2_continuum_1overr": float(r2_continuum_1overr),
            "rel_continuum_r8": float(rel_continuum_r8),
            "fixed_lapse_doubling_b9": float(fixed_lapse_doubling),
            "fixed_lapse_ms1_ratio_b9": float(fixed_lapse_ms1_ratio),
            "b9_x_cent": float(b9_fl["x_cent"]),
        },
        "tension_sphere_gr_benchmark": {
            "alpha1_m_half": ts_a1["m_act_half"],
            "alpha1_m_half_err": abs(ts_a1["m_act_half"] - (-11.0 / 384.0)),
            "alpha1_m_edge": ts_a1["m_act_edge"],
            "alpha1_m_edge_err": abs(ts_a1["m_act_edge"] - (1.0 / 3.0)),
            "alpha1_s_star": ts_a1["s_star"],
            "alpha1_s_star_err": abs(ts_a1["s_star"] - math.sqrt(1.0 - 1.0 / math.sqrt(3.0))),
            "alpha1_wec_dec_ok": ts_a1["wec_dec_ok"],
            "sub_alpha030_s_star": ts_sub["s_star"],
            "sub_alpha030_m_half": ts_sub["m_act_half"],
            "base_alpha080_s_star": ts_base["s_star"],
            "base_alpha080_s_star_err": abs(ts_base["s_star"] - math.sqrt(1.0 - 1.0 / math.sqrt(3.0 * ALPHA0_P3))),
            "base_alpha080_m_act_half_err": abs(ts_base["m_act_half"] - (-7.0 / 480.0)),
            "base_alpha080_m_opt_half_err": abs(ts_base["m_opt_half"] - (13.0 / 480.0)),
            "base_alpha080_wec_dec_ok": ts_base["wec_dec_ok"],
            "L32_a_in_ts": a_in_ts32,
            "L32_a_in_dust": a_in_du32,
            "L32_a_out_ts": a_out_ts32,
            "L32_a_out_dust": a_out_du32,
            "L32_ext_match_rel": float(ext_match_32),
            "L48_ext_match_rel": float(ext_match_48),
            "L32_dr_in_ts": dr_in_ts32,
            "L32_dr_in_dust": dr_in_du32,
            "L32_dr_out_ts": dr_out_ts32,
            "L32_dr_out_dust": dr_out_du32,
            "L32_dr_ext_match_rel": float(dr_ext_match_32),
            "D_full_gwp_ts": D_full_gwp_ts,
            "D_full_gwx_ts": D_full_gwx_ts,
            "D_full_light_ts": D_full_light_ts,
            "D_full_gwp_dust": D_full_gwp_du,
            "D_full_light_dust": D_full_light_du,
            "full_x_cent": float(gp_ts["x_cent"]),
            "ext_static": ext_static,
            "L32_voxel_laue_rel": ts_base["voxel_laue_rel"],
            "L48_voxel_laue_rel": ts_48["voxel_laue_rel"],
        },
        "hollow_shell_null": {
            "R_in": R_HOLLOW_IN, "R_out": R_HOLLOW_OUT, "amp": HOLLOW_AMP,
            "wec_dec_ok": hollow_32["wec_dec_ok"],
            "min_wec_r": hollow_32["min_wec_r"], "min_wec_t": hollow_32["min_wec_t"],
            "max_dec_r": hollow_32["max_dec_r"], "max_dec_t": hollow_32["max_dec_t"],
            "a_in_hollow": a_in_hol, "a_in_filled": a_in_ts32,
            "dr_in_hollow": dr_in_hol, "dr_in_filled": dr_in_ts32,
            "dr_out_hollow": dr_out_hol,
            "in_a_ratio": float(hol_in_a_ratio),
            "in_dr_ratio": float(hol_in_dr_ratio),
            "ext_match_rel": float(hol_ext_match),
        },
        "skyrmion": {
            "B": sky["B"], "E_tot": sky["E_tot"], "E0": sky["E0"], "E2": sky["E2"], "E4": sky["E4"],
            "rel_err": sky["rel_err"], "max_grad": sky["max_grad"],
            "core_trP_sum": sky_core_trP, "skin_trP_sum": sky_skin_trP,
            "continuum_virial_residual": sky["E2"] - sky["E4"] + 3.0 * sky["E0"],
        },
        "conditional_support_synthetic": {
            "trP_open": syn_laue["trP_open"],
            "trP_closed": syn_laue["trP_closed"],
        },
        "beam_gauge_check": {
            "D_clean": gp_ts["D_in"], "D_pg": gp_pg["D_in"],
            "gauge_diff": float(gauge_diff),
            "dE_rel": gp_ts["dE_rel"],
            "non_tt_h": gp_ts["non_tt_h"],
            "non_tt_pi": gp_ts["non_tt_pi"],
            "x_cent": gp_ts["x_cent"],
        },
    }


def _run_block_worker(args_tuple: tuple[int, int, np.ndarray]) -> tuple[int, dict[str, Any]]:
    blk, ns, sky_e_norm = args_tuple
    t0 = time.time()
    X, Y, Z, R = grid_coords(L_BOX)
    K3 = leb26_equilibrium_ref(BETA_AMB)

    # Exact bath profiles (identical deterministic landscapes; disjoint Philox thermal stream per world)
    beta_zero = np.full((L_BOX, L_BOX, L_BOX), BETA_AMB, dtype=np.float64)

    # Pillar 1: strictly compact-support C^2 warm core (IDENTICALLY ZERO for r >= R_SRC_P1 = 2.5!)
    w_p1 = np.where(R < R_SRC_P1, (1.0 - (R / R_SRC_P1) ** 2) ** 2, 0.0)
    beta_p1 = BETA_AMB - 0.11 * w_p1

    # Pillar 2: clean collapse-free 2-bath warm core (zone 1: r < 4.5, beta_h = 0.30) in ambient (zone 2: r >= 4.5, beta_0 = 0.38)
    zone_p2 = np.where(R < 4.5, 1, 2).astype(np.int32)
    beta_p2 = np.where(zone_p2 == 1, 0.30, BETA_AMB).astype(np.float64)
    T_0_p2 = 1.0 / BETA_AMB
    T_h_p2 = 1.0 / 0.30

    # Pillar 3: interior cooling / warming profiles
    beta_p3_cool = BETA_AMB + 0.10 * np.exp(-0.5 * (R / 4.0) ** 2)
    beta_p3_warm = BETA_AMB - 0.08 * np.exp(-0.5 * (R / 4.0) ** 2)

    g_sky = 6.0 * sky_e_norm

    # True Common Random Numbers (CRN): within world blk, ALL arms share the exact thermal stream
    k0_blk = (ns ^ (blk << 8)) & 0xFFFFFFFF
    k1_blk = ((blk * 0x9E3779B1 + 0x243F6A88) & 0xFFFFFFFF)

    b_zero_L = run_bath_py(L_BOX, beta_zero, None, zone_p2, K3, 0, k0_blk, k1_blk)
    b_zero_F = run_bath_py(L_BOX, beta_zero, None, zone_p2, K3, 1, k0_blk, k1_blk)
    b_p1_L = run_bath_py(L_BOX, beta_p1, None, None, K3, 0, k0_blk, k1_blk)
    b_p1_F = run_bath_py(L_BOX, beta_p1, None, None, K3, 1, k0_blk, k1_blk)
    b_p2_L = run_bath_py(L_BOX, beta_p2, None, zone_p2, K3, 0, k0_blk, k1_blk)
    b_p2_F = run_bath_py(L_BOX, beta_p2, None, zone_p2, K3, 1, k0_blk, k1_blk)
    b_sky_L = run_bath_py(L_BOX, beta_zero, g_sky, None, K3, 0, k0_blk, k1_blk)
    b_sky_F = run_bath_py(L_BOX, beta_zero, g_sky, None, K3, 1, k0_blk, k1_blk)
    b_p3c_L = run_bath_py(L_BOX, beta_p3_cool, None, None, K3, 0, k0_blk, k1_blk)
    b_p3c_F = run_bath_py(L_BOX, beta_p3_cool, None, None, K3, 1, k0_blk, k1_blk)
    b_p3w_L = run_bath_py(L_BOX, beta_p3_warm, None, None, K3, 0, k0_blk, k1_blk)
    b_p3w_F = run_bath_py(L_BOX, beta_p3_warm, None, None, K3, 1, k0_blk, k1_blk)

    all_baths = [b_zero_L, b_zero_F, b_p1_L, b_p1_F, b_p2_L, b_p2_F,
                 b_sky_L, b_sky_F, b_p3c_L, b_p3c_F, b_p3w_L, b_p3w_F]
    min_K = min(float(b["diag20"][6]) for b in all_baths)
    max_K = max(float(b["diag20"][7]) for b in all_baths)
    max_ne = max(float(b["diag20"][8]) for b in all_baths)
    max_first_law_err = max(float(b["diag20"][16]) for b in [b_zero_L, b_zero_F, b_p2_L, b_p2_F])
    max_half_drift = max(
        abs(float(b["diag20"][18]) - float(b["diag20"][17])) / max(abs(float(b["diag20"][17])), 1e-12)
        for b in [b_zero_L, b_zero_F, b_p2_L, b_p2_F]
    )

    # =================== PILLAR 1: NONLOCAL YUKAWA SCREENING VS FLUIDIZED 1/r ===================
    ds_p1_L = b_p1_L["s"] - b_zero_L["s"]
    ds_p1_F = b_p1_F["s"] - b_zero_F["s"]
    du_p1_L = b_p1_L["u"] - b_zero_L["u"]
    du_p1_F = b_p1_F["u"] - b_zero_F["u"]

    prof_ds_L = radial_profile(ds_p1_L, R, 14)
    prof_ds_F = radial_profile(ds_p1_F, R, 14)
    m_K_live, r2_yuk_live = fit_yukawa_source_free(prof_ds_L, 3, 6)

    # Pressureless open-space linearized GR metric sourced by pure lattice energy excess du_p1
    Phi_p1_L, Psi_p1_L = eng.solve_linearized_gr_open(du_p1_L, None, G_EFF_P1, ms2=0.0)
    Phi_p1_F, Psi_p1_F = eng.solve_linearized_gr_open(du_p1_F, None, G_EFF_P1, ms2=0.0)
    prof_Phi_L = radial_profile(Phi_p1_L, R, 14)

    phi_norm_r8 = abs(float(prof_Phi_L[8])) / max(abs(float(prof_Phi_L[0])), 1e-30)
    ds_norm_r7 = abs(float(prof_ds_L[7])) / max(abs(float(prof_ds_L[0])), 1e-30)
    ds_norm_r8 = abs(float(prof_ds_L[8])) / max(abs(float(prof_ds_L[0])), 1e-30)
    tail_ratio_r8 = phi_norm_r8 / max(ds_norm_r8, 1e-12)

    s_flat = np.ones((L_BOX, L_BOX, L_BOX), dtype=np.float64)
    s_met_p1_L = np.exp(-(Phi_p1_L + Psi_p1_L))
    s_met_p1_F = np.exp(-(Phi_p1_F + Psi_p1_F))
    s_yukawa_p1_L = np.clip(b_p1_L["s"] / np.maximum(b_zero_L["s"], 0.1), 0.2, 5.0)
    # Amplitude-matched scalar K-bowl control (matching exact core speed drop at origin!)
    core_drop_met = float(1.0 - s_met_p1_L[16, 16, 16])
    core_drop_yuk = float(1.0 - s_yukawa_p1_L[16, 16, 16])
    scale_amp = core_drop_met / max(abs(core_drop_yuk), 1e-12)
    s_yukawa_amp_matched = np.clip(1.0 + scale_amp * (s_yukawa_p1_L - 1.0), 0.2, 5.0)

    max_dE = 0.0
    max_non_tt = 0.0
    p1_beams: dict[str, float] = {}
    for b_val in [7.0, 9.0, 11.0]:
        hp, pp = eng.build_tt_projected_beam_cb15(L_BOX, 11.0, 16.0 + b_val, 16.0, 1.8, 1.4, K0_BEAM, "plus", 0.01)
        f_ref = run_gw_beam_py(L_BOX, s_flat, hp, pp, DT_BEAM, NSTEPS_FAR, 1)
        r_L = run_gw_beam_py(L_BOX, s_met_p1_L, hp, pp, DT_BEAM, NSTEPS_FAR, 1, return_final=(b_val == 9.0))
        max_dE = max(max_dE, f_ref["dE_rel"], r_L["dE_rel"])
        if b_val == 9.0:
            max_non_tt = max(max_non_tt, r_L["non_tt_h"], r_L["non_tt_pi"])
        p1_beams[f"gwp_L_b{int(b_val)}"] = r_L["D_in"] - f_ref["D_in"]

        if b_val == 9.0:
            r_F = run_gw_beam_py(L_BOX, s_met_p1_F, hp, pp, DT_BEAM, NSTEPS_FAR, 1)
            r_Y = run_gw_beam_py(L_BOX, s_yukawa_p1_L, hp, pp, DT_BEAM, NSTEPS_FAR, 1)
            r_Ym = run_gw_beam_py(L_BOX, s_yukawa_amp_matched, hp, pp, DT_BEAM, NSTEPS_FAR, 1)
            max_dE = max(max_dE, r_F["dE_rel"], r_Y["dE_rel"], r_Ym["dE_rel"])
            p1_beams["gwp_F_b9"] = r_F["D_in"] - f_ref["D_in"]
            p1_beams["gwp_yukawa_b9"] = r_Y["D_in"] - f_ref["D_in"]
            p1_beams["gwp_yukawa_matched_b9"] = r_Ym["D_in"] - f_ref["D_in"]

            hx, px = eng.build_tt_projected_beam_cb15(L_BOX, 11.0, 16.0 + 9.0, 16.0, 1.8, 1.4, K0_BEAM, "cross", 0.01)
            fx_ref = run_gw_beam_py(L_BOX, s_flat, hx, px, DT_BEAM, NSTEPS_FAR, 1)
            rx_L = run_gw_beam_py(L_BOX, s_met_p1_L, hx, px, DT_BEAM, NSTEPS_FAR, 1)
            max_dE = max(max_dE, fx_ref["dE_rel"], rx_L["dE_rel"])
            p1_beams["gwx_L_b9"] = rx_L["D_in"] - fx_ref["D_in"]

            ul, vl = eng.build_light_beam_cb15(L_BOX, 11.0, 16.0 + 9.0, 16.0, 1.8, 1.4, K0_BEAM, 0.01)
            fl_ref = run_light_beam_py(L_BOX, s_flat, ul, vl, DT_BEAM, NSTEPS_FAR, 1)
            rl_L = run_light_beam_py(L_BOX, s_met_p1_L, ul, vl, DT_BEAM, NSTEPS_FAR, 1)
            rl_F = run_light_beam_py(L_BOX, s_met_p1_F, ul, vl, DT_BEAM, NSTEPS_FAR, 1)
            rl_Y = run_light_beam_py(L_BOX, s_yukawa_p1_L, ul, vl, DT_BEAM, NSTEPS_FAR, 1)
            max_dE = max(max_dE, fl_ref["dE_rel"], rl_L["dE_rel"], rl_F["dE_rel"], rl_Y["dE_rel"])
            p1_beams["light_L_b9"] = rl_L["D_in"] - fl_ref["D_in"]
            p1_beams["light_F_b9"] = rl_F["D_in"] - fl_ref["D_in"]
            p1_beams["light_yukawa_b9"] = rl_Y["D_in"] - fl_ref["D_in"]

    # =================== PILLAR 2: PURE HILBERT STRESS, BOUNDARY HEAT & SKYRMION ===================
    laue_L = extract_spherical_stress(
        X, Y, Z, R,
        b_p2_L["T_diag"] - b_zero_L["T_diag"],
        b_p2_L["T_off"] - b_zero_L["T_off"],
        b_p2_L["u"] - b_zero_L["u"],
        r_box=12,
    )
    laue_F = extract_spherical_stress(
        X, Y, Z, R,
        b_p2_F["T_diag"] - b_zero_F["T_diag"],
        b_p2_F["T_off"] - b_zero_F["T_off"],
        b_p2_F["u"] - b_zero_F["u"],
        r_box=12,
    )
    grad_L = extract_spherical_stress(
        X, Y, Z, R,
        b_p2_L["T_grad_diag"] - b_zero_L["T_grad_diag"],
        b_p2_L["T_off"] - b_zero_L["T_off"],
        b_p2_L["u"] - b_zero_L["u"],
        r_box=12,
    )

    # Exact antisymmetric direct boundary spin-bond heat current crossing r = 4.5 (ZERO q_clr routing!)
    J_cross_zero_L = float(b_zero_L["diag20"][13])
    J_cross_zero_F = float(b_zero_F["diag20"][13])
    J_cross_warm_L = float(b_p2_L["diag20"][13])
    J_cross_warm_F = float(b_p2_F["diag20"][13])
    # Exact 2-bath Carnot reversible maintenance power P_rev = (1 - T_0 / T_h) * J_cross (Lean Theorem 8)
    P_rev_warm_L = (1.0 - T_0_p2 / T_h_p2) * J_cross_warm_L
    P_rev_warm_F = (1.0 - T_0_p2 / T_h_p2) * J_cross_warm_F

    # Exact enclosed radial mean density rho_enc(r) for r = 1..8 (honest gradient vs full potential stress!)
    chi_grad_shells = []
    chi_tot_shells = []
    for r_end in range(1, 9):
        rho_enc = float(np.mean(b_p2_L["u"][R < float(r_end)]))
        chi_grad_shells.append(abs(grad_L["pr_sh"][r_end - 1]) / max(rho_enc / 3.0, 1e-12))
        chi_tot_shells.append(abs(laue_L["pr_sh"][r_end - 1]) / max(rho_enc / 3.0, 1e-12))
    chi_grad_enclosed_max = float(max(chi_grad_shells))
    chi_tot_enclosed_max = float(max(chi_tot_shells))

    # Full-energy Skyrmion response in living vs consistent open-loop frozen bath
    dU_sky_L = float(np.sum(b_sky_L["u"] - b_zero_L["u"]))
    dU_sky_F = float(np.sum(b_sky_F["u"] - b_zero_F["u"]))
    ds_sky_ctr_L = float(radial_profile(b_sky_L["s"] - b_zero_L["s"], R, 2)[0])
    ds_sky_ctr_F = float(radial_profile(b_sky_F["s"] - b_zero_F["s"], R, 2)[0])

    # =================== PILLAR 3: TRUE LINEARIZED GR TENSION SPHERE + LIVING CONTROL ===================
    s_rat_base_L = b_zero_L["s"] / float(np.mean(b_zero_L["s"]))
    s_rat_base_F = b_zero_F["s"] / float(np.mean(b_zero_F["s"]))
    s_rat_cool_L = b_p3c_L["s"] / float(np.mean(b_zero_L["s"]))
    s_rat_cool_F = b_p3c_F["s"] / float(np.mean(b_zero_F["s"]))
    s_rat_warm_L = b_p3w_L["s"] / float(np.mean(b_zero_L["s"]))
    s_rat_warm_F = b_p3w_F["s"] / float(np.mean(b_zero_F["s"]))

    ts_bL = build_modulated_tension_sphere_3d(L_BOX, R, R_SPHERE, ALPHA0_P3, s_rat_base_L)
    ts_bF = build_modulated_tension_sphere_3d(L_BOX, R, R_SPHERE, ALPHA0_P3, s_rat_base_F)
    ts_cL = build_modulated_tension_sphere_3d(L_BOX, R, R_SPHERE, ALPHA0_P3, s_rat_cool_L)
    ts_cF = build_modulated_tension_sphere_3d(L_BOX, R, R_SPHERE, ALPHA0_P3, s_rat_cool_F)
    ts_wL = build_modulated_tension_sphere_3d(L_BOX, R, R_SPHERE, ALPHA0_P3, s_rat_warm_L)
    ts_wF = build_modulated_tension_sphere_3d(L_BOX, R, R_SPHERE, ALPHA0_P3, s_rat_warm_F)
    dust = build_modulated_tension_sphere_3d(L_BOX, R, R_SPHERE, 0.0, None)

    wec_dec_all = all(x["wec_dec_ok"] for x in [ts_bL, ts_bF, ts_cL, ts_cF, ts_wL, ts_wF])

    def solve_gr_ts(ts_dict: dict[str, Any]) -> tuple[np.ndarray, np.ndarray]:
        Ph, Ps = eng.solve_linearized_gr_open(ts_dict["rho"], ts_dict["trP"], G_EFF_P3, ms2=0.0)
        return Ph, np.exp(-(Ph + Ps))

    Ph_bL, sm_bL = solve_gr_ts(ts_bL)
    Ph_bF, sm_bF = solve_gr_ts(ts_bF)
    Ph_cL, sm_cL = solve_gr_ts(ts_cL)
    Ph_cF, sm_cF = solve_gr_ts(ts_cF)
    Ph_wL, sm_wL = solve_gr_ts(ts_wL)
    Ph_wF, sm_wF = solve_gr_ts(ts_wF)
    Ph_du, sm_du = solve_gr_ts(dust)

    # Real-time symplectic timelike geodesic release at r0 = 2.5 (OUTWARD > 0!)
    dr_tl_bL = release_timelike_geodesic(Ph_bL, 2.5)
    dr_tl_bF = release_timelike_geodesic(Ph_bF, 2.5)
    dr_tl_cL = release_timelike_geodesic(Ph_cL, 2.5)
    dr_tl_cF = release_timelike_geodesic(Ph_cF, 2.5)
    dr_tl_wL = release_timelike_geodesic(Ph_wL, 2.5)
    dr_tl_wF = release_timelike_geodesic(Ph_wF, 2.5)
    a_in_bL = measure_radial_accel(Ph_bL, X, Y, Z, R, 3.0)
    a_in_cL = measure_radial_accel(Ph_cL, X, Y, Z, R, 3.0)
    a_in_wL = measure_radial_accel(Ph_wL, X, Y, Z, R, 3.0)

    # Full-transit null rays (b = 2.5, x0 = 7.0, T = 25.6, exiting past x_exit = 23.07): strictly INWARD > 0, weaker than dust!
    hp_f, pp_f = eng.build_tt_projected_beam_cb15(L_BOX, 7.0, 16.0 + 2.5, 16.0, 1.4, 1.2, K0_BEAM, "plus", 0.01)
    ul_f, vl_f = eng.build_light_beam_cb15(L_BOX, 7.0, 16.0 + 2.5, 16.0, 1.4, 1.2, K0_BEAM, 0.01)

    fp_f = run_gw_beam_py(L_BOX, s_flat, hp_f, pp_f, DT_BEAM, NSTEPS_P3_FULL, 1)
    fl_f = run_light_beam_py(L_BOX, s_flat, ul_f, vl_f, DT_BEAM, NSTEPS_P3_FULL, 1)

    rb_pL = run_gw_beam_py(L_BOX, sm_bL, hp_f, pp_f, DT_BEAM, NSTEPS_P3_FULL, 1, return_final=True)
    rb_pF = run_gw_beam_py(L_BOX, sm_bF, hp_f, pp_f, DT_BEAM, NSTEPS_P3_FULL, 1)
    rb_lL = run_light_beam_py(L_BOX, sm_bL, ul_f, vl_f, DT_BEAM, NSTEPS_P3_FULL, 1)
    rb_lF = run_light_beam_py(L_BOX, sm_bF, ul_f, vl_f, DT_BEAM, NSTEPS_P3_FULL, 1)
    rd_p = run_gw_beam_py(L_BOX, sm_du, hp_f, pp_f, DT_BEAM, NSTEPS_P3_FULL, 1)
    rd_l = run_light_beam_py(L_BOX, sm_du, ul_f, vl_f, DT_BEAM, NSTEPS_P3_FULL, 1)

    rc_pL = run_gw_beam_py(L_BOX, sm_cL, hp_f, pp_f, DT_BEAM, NSTEPS_P3_FULL, 1, return_final=True)
    rc_pF = run_gw_beam_py(L_BOX, sm_cF, hp_f, pp_f, DT_BEAM, NSTEPS_P3_FULL, 1)
    rc_lL = run_light_beam_py(L_BOX, sm_cL, ul_f, vl_f, DT_BEAM, NSTEPS_P3_FULL, 1)
    rc_lF = run_light_beam_py(L_BOX, sm_cF, ul_f, vl_f, DT_BEAM, NSTEPS_P3_FULL, 1)

    rw_pL = run_gw_beam_py(L_BOX, sm_wL, hp_f, pp_f, DT_BEAM, NSTEPS_P3_FULL, 1)
    rw_pF = run_gw_beam_py(L_BOX, sm_wF, hp_f, pp_f, DT_BEAM, NSTEPS_P3_FULL, 1)
    rw_lL = run_light_beam_py(L_BOX, sm_wL, ul_f, vl_f, DT_BEAM, NSTEPS_P3_FULL, 1)
    rw_lF = run_light_beam_py(L_BOX, sm_wF, ul_f, vl_f, DT_BEAM, NSTEPS_P3_FULL, 1)

    max_non_tt = max(max_non_tt, rb_pL["non_tt_h"], rb_pL["non_tt_pi"], rc_pL["non_tt_h"], rc_pL["non_tt_pi"])
    for rr in [fp_f, fl_f, rb_pL, rb_pF, rb_lL, rb_lF, rd_p, rd_l, rc_pL, rc_pF, rc_lL, rc_lF, rw_pL, rw_pF, rw_lL, rw_lF]:
        max_dE = max(max_dE, rr["dE_rel"])

    # Far-exterior lock check under active cooling (b = 10.5)
    hp_o, pp_o = eng.build_tt_projected_beam_cb15(L_BOX, 11.0, 16.0 + 10.5, 16.0, 1.8, 1.2, K0_BEAM, "plus", 0.01)
    f_o = run_gw_beam_py(L_BOX, s_flat, hp_o, pp_o, DT_BEAM, NSTEPS_FAR, 1)
    rc_o = run_gw_beam_py(L_BOX, sm_cL, hp_o, pp_o, DT_BEAM, NSTEPS_FAR, 1)
    rd_o = run_gw_beam_py(L_BOX, sm_du, hp_o, pp_o, DT_BEAM, NSTEPS_FAR, 1)
    max_dE = max(max_dE, f_o["dE_rel"], rc_o["dE_rel"], rd_o["dE_rel"])
    ext_cool_b105 = rc_o["D_in"] - f_o["D_in"]
    ext_dust_b105 = rd_o["D_in"] - f_o["D_in"]

    res = {
        "block": blk,
        "elapsed_sec": time.time() - t0,
        "stability": {
            "min_K": min_K, "max_K": max_K, "max_ne": max_ne,
            "max_dE_rel": max_dE, "max_non_tt_L2": max_non_tt,
            "max_first_law_err": max_first_law_err,
            "max_half_drift": max_half_drift,
            "wec_dec_all_ok": bool(wec_dec_all),
        },
        "pillar1": {
            "ds0_live": float(prof_ds_L[0]),
            "ds0_frz": float(prof_ds_F[0]),
            "dU_p1_live": float(np.sum(du_p1_L)),
            "dU_p1_frz": float(np.sum(du_p1_F)),
            "m_K_live": float(m_K_live),
            "r2_yuk_live": float(r2_yuk_live),
            "ds_norm_r7_live": float(ds_norm_r7),
            "ds_norm_r8_live": float(ds_norm_r8),
            "phi_norm_r8_live": float(phi_norm_r8),
            "tail_ratio_r8": float(tail_ratio_r8),
            "core_drop_met": float(core_drop_met),
            "core_drop_yuk": float(core_drop_yuk),
            "beams": p1_beams,
        },
        "pillar2": {
            "trP_open_live": laue_L["trP_open"],
            "trP_open_frz": laue_F["trP_open"],
            "trP_closed_live": laue_L["trP_closed"],
            "trP_closed_frz": laue_F["trP_closed"],
            "M_rest_excess_live": laue_L["M_rest_excess"],
            "M_rest_excess_frz": laue_F["M_rest_excess"],
            "J_cross_zero_live": J_cross_zero_L,
            "J_cross_zero_frz": J_cross_zero_F,
            "J_cross_warm_live": J_cross_warm_L,
            "J_cross_warm_frz": J_cross_warm_F,
            "P_rev_warm_live": float(P_rev_warm_L),
            "P_rev_warm_frz": float(P_rev_warm_F),
            "chi_grad_enclosed_max": chi_grad_enclosed_max,
            "chi_tot_enclosed_max": chi_tot_enclosed_max,
            "dU_sky_live": dU_sky_L,
            "dU_sky_frz": dU_sky_F,
            "ds_sky_ctr_live": ds_sky_ctr_L,
            "ds_sky_ctr_frz": ds_sky_ctr_F,
        },
        "pillar3": {
            "s_star_base_live": ts_bL["s_star"],
            "s_star_base_frz": ts_bF["s_star"],
            "s_star_cool_live": ts_cL["s_star"],
            "s_star_cool_frz": ts_cF["s_star"],
            "s_star_warm_live": ts_wL["s_star"],
            "s_star_warm_frz": ts_wF["s_star"],
            "dr_tl_base_live": dr_tl_bL,
            "dr_tl_base_frz": dr_tl_bF,
            "dr_tl_cool_live": dr_tl_cL,
            "dr_tl_cool_frz": dr_tl_cF,
            "dr_tl_warm_live": dr_tl_wL,
            "dr_tl_warm_frz": dr_tl_wF,
            "a_in_base_live": a_in_bL,
            "a_in_cool_live": a_in_cL,
            "a_in_warm_live": a_in_wL,
            "D_full_gwp_base_live": rb_pL["D_in"] - fp_f["D_in"],
            "D_full_gwp_base_frz": rb_pF["D_in"] - fp_f["D_in"],
            "D_full_light_base_live": rb_lL["D_in"] - fl_f["D_in"],
            "D_full_light_base_frz": rb_lF["D_in"] - fl_f["D_in"],
            "D_full_gwp_dust": rd_p["D_in"] - fp_f["D_in"],
            "D_full_light_dust": rd_l["D_in"] - fl_f["D_in"],
            "D_full_gwp_cool_live": rc_pL["D_in"] - fp_f["D_in"],
            "D_full_gwp_cool_frz": rc_pF["D_in"] - fp_f["D_in"],
            "D_full_light_cool_live": rc_lL["D_in"] - fl_f["D_in"],
            "D_full_light_cool_frz": rc_lF["D_in"] - fl_f["D_in"],
            "D_full_gwp_warm_live": rw_pL["D_in"] - fp_f["D_in"],
            "D_full_gwp_warm_frz": rw_pF["D_in"] - fp_f["D_in"],
            "D_full_light_warm_live": rw_lL["D_in"] - fl_f["D_in"],
            "D_full_light_warm_frz": rw_lF["D_in"] - fl_f["D_in"],
            "ext_cool_b105": float(ext_cool_b105),
            "ext_dust_b105": float(ext_dust_b105),
        },
    }
    return blk, res


def is_all_finite(obj: Any) -> bool:
    if isinstance(obj, bool):
        return True
    if isinstance(obj, (int, float)):
        return math.isfinite(float(obj))
    if isinstance(obj, dict):
        return all(is_all_finite(v) for v in obj.values())
    if isinstance(obj, list):
        return all(is_all_finite(v) for v in obj)
    return True


def evaluate_all(stage99: dict[str, Any], blocks: list[dict[str, Any]]) -> dict[str, Any]:
    N = len(blocks)
    ts = stage99["tension_sphere_gr_benchmark"]
    hol = stage99["hollow_shell_null"]
    sky = stage99["skyrmion"]
    bg = stage99["beam_gauge_check"]
    uc = stage99["uclr_check"]
    okc = stage99["open_kernel_check"]

    jc_zero_L = float(np.mean([b["pillar2"]["J_cross_zero_live"] for b in blocks]))
    jc_zero_F = float(np.mean([b["pillar2"]["J_cross_zero_frz"] for b in blocks]))
    jc_warm_L = float(np.mean([b["pillar2"]["J_cross_warm_live"] for b in blocks]))
    jc_warm_F = float(np.mean([b["pillar2"]["J_cross_warm_frz"] for b in blocks]))

    # Amplitude-matched fluidized-vs-Yukawa far-field ratio across all blocks
    min_amp_matched_reach = min(
        abs(b["pillar1"]["beams"]["gwp_L_b9"]) / max(abs(b["pillar1"]["beams"]["gwp_yukawa_matched_b9"]), 1e-12)
        for b in blocks
    )

    # 14 Deterministic / Algebraic / PDE / Integrity Gates (G0_global)
    g0_checks = {
        "g0_wood_s3_sampler": bool(stage99["wood_s3_ok"]),
        "g0_u_clr_quadrature": bool(
            uc["max_val_err"] < 1e-11 and uc["max_der_err"] < 1e-11 and uc["min_hbond"] >= -1e-13
        ),
        "g0_fluidized_ppn_and_poisson_kernels": bool(
            stage99["max_fft_res"] < 1e-12
            and all(r["abs_err"] < 1e-12 and r["is_strict_min"] for r in stage99["ppn_rows"].values())
            and okc["max_direct_sum_rel_err"] < 1e-13
            and okc["r2_continuum_1overr"] > 0.999
            and okc["rel_continuum_r8"] < 0.01
            and (1.95 < okc["fixed_lapse_doubling_b9"] < 2.05)
            and (0.64 < okc["fixed_lapse_ms1_ratio_b9"] < 0.70)
        ),
        "g0_tension_sphere_gr_timelike_and_null_benchmark": bool(
            ts["alpha1_m_half_err"] < 1e-12
            and ts["alpha1_m_edge_err"] < 1e-12
            and ts["alpha1_s_star_err"] < 1e-10
            and ts["alpha1_wec_dec_ok"]
            and ts["sub_alpha030_s_star"] == 0.0
            and ts["sub_alpha030_m_half"] > 0.0
            and ts["base_alpha080_s_star_err"] < 1e-10
            and ts["base_alpha080_m_act_half_err"] < 1e-12
            and ts["base_alpha080_m_opt_half_err"] < 1e-12
            and ts["base_alpha080_wec_dec_ok"]
            and ts["L32_a_in_ts"] > 0.0
            and ts["L32_a_in_dust"] < 0.0
            and ts["L32_dr_in_ts"] > 0.02
            and ts["L32_dr_in_dust"] < -0.02
            and ts["L32_dr_ext_match_rel"] < 0.02
            and ts["L32_ext_match_rel"] < 0.02
            and ts["L48_ext_match_rel"] < ts["L32_ext_match_rel"]
            and (0.0 < ts["D_full_gwp_ts"] < 0.93 * ts["D_full_gwp_dust"])
            and (0.0 < ts["D_full_light_ts"] < 0.93 * ts["D_full_light_dust"])
            and abs(ts["D_full_gwx_ts"] - ts["D_full_gwp_ts"]) / max(abs(ts["D_full_gwp_ts"]), 1e-12) < 0.05
            and ts["ext_static"]["b105"]["rel_err"] < 0.02
            and ts["ext_static"]["b115"]["rel_err"] < 0.02
        ),
        "g0_hollow_shell_wec_dec_null": bool(
            hol["wec_dec_ok"]
            and hol["in_a_ratio"] < 0.02
            and hol["in_dr_ratio"] < 0.02
            and hol["ext_match_rel"] < 0.02
        ),
        "g0_skyrmion_full_energy": bool(
            sky["B"] == -1 and sky["rel_err"] < 1e-11
            and sky["core_trP_sum"] > 0.0 and sky["skin_trP_sum"] < 0.0
        ),
        "g0_conditional_support_laue_identity": bool(
            abs(stage99["conditional_support_synthetic"]["trP_open"]) > 1.0
            and abs(stage99["conditional_support_synthetic"]["trP_closed"]) < 1e-12
            and max(abs(b["pillar2"]["trP_closed_live"]) for b in blocks) < 1e-11
            and max(abs(b["pillar2"]["trP_closed_frz"]) for b in blocks) < 1e-11
        ),
        "g0_beam_energy_gauge_and_centroid": bool(
            bg["gauge_diff"] < 1e-13
            and bg["dE_rel"] < 1e-4
            and max(b["stability"]["max_dE_rel"] for b in blocks) < 1e-4
            and max(b["stability"]["max_non_tt_L2"] for b in blocks) < 0.15
            and (17.0 < okc["b9_x_cent"] < 21.5)
            and (23.5 < ts["full_x_cent"] < 27.0)
        ),
        "g0_first_law_and_equilibration": bool(
            max(b["stability"]["max_first_law_err"] for b in blocks) < 1e-6
            and max(b["stability"]["max_half_drift"] for b in blocks) < 0.005
        ),
        "g0_zero_drive_boundary_heat_null": bool(
            jc_warm_L > 0.0 and jc_warm_F > 0.0
            and abs(jc_zero_L) < 0.05 * jc_warm_L
            and abs(jc_zero_F) < 0.05 * jc_warm_F
        ),
        "g0_living_bath_collapse_free": bool(
            min(b["stability"]["min_K"] for b in blocks) > 2.0
            and max(b["stability"]["max_ne"] for b in blocks) < 1e-12
        ),
        "g0_wec_dec_all_blocks": bool(all(b["stability"]["wec_dec_all_ok"] for b in blocks)),
        "g0_amplitude_matched_reach_check": bool(min_amp_matched_reach > 15.0),
        "g0_all_finite": False,  # updated after desc is constructed so derived summaries are verified too!
    }

    # Evaluate M = 5 PURELY STOCHASTIC hypotheses per world (ZERO deterministic duplicates!)
    def eval_H1a(b: dict[str, Any]) -> dict[str, bool]:
        p1 = b["pillar1"]
        return {
            "living_beats_openloop_core_stiffness_and_energy": bool(
                abs(p1["ds0_live"]) > 1.25 * abs(p1["ds0_frz"])
                and p1["dU_p1_live"] > 1.30 * p1["dU_p1_frz"]
            ),
            "source_free_nonlocal_yukawa_screening": bool(
                p1["m_K_live"] > 0.80
                and p1["r2_yuk_live"] > 0.90
                and p1["ds_norm_r7_live"] < 0.005
            ),
            "fluidized_tail_gt_10x_yukawa_at_r8": bool(p1["tail_ratio_r8"] > 10.0),
        }

    def eval_H1b(b: dict[str, Any]) -> dict[str, bool]:
        bm = b["pillar1"]["beams"]
        d7, d9, d11 = bm["gwp_L_b7"], bm["gwp_L_b9"], bm["gwp_L_b11"]
        eq_pol = (abs(bm["gwx_L_b9"] - d9) / max(abs(d9), 1e-12) < 0.05) and (
            abs(bm["light_L_b9"] - d9) / max(abs(d9), 1e-12) < 0.05
        )
        yuk_gwp = abs(d9) / max(abs(bm["gwp_yukawa_b9"]), 1e-12)
        yuk_lgt = abs(bm["light_L_b9"]) / max(abs(bm["light_yukawa_b9"]), 1e-12)
        return {
            "monotone_far_falloff_and_eq_pol": bool((d7 > d9 > d11 > 0.0) and eq_pol),
            "fluidized_beats_yukawa_15x_gw_and_light": bool((yuk_gwp > 15.0) and (yuk_lgt > 15.0)),
            "living_beats_openloop_gw_and_light_130": bool(
                (d9 > 1.30 * bm["gwp_F_b9"]) and (bm["light_L_b9"] > 1.30 * bm["light_F_b9"])
            ),
        }

    def eval_H2a(b: dict[str, Any]) -> dict[str, bool]:
        p2 = b["pillar2"]
        return {
            "living_amplifies_negative_hilbert_stress": bool(
                p2["trP_open_frz"] < 0.0
                and p2["trP_open_live"] < 1.50 * p2["trP_open_frz"]
                and (p2["trP_open_live"] - p2["trP_open_frz"]) < -800.0
            ),
            "positive_direct_boundary_heat_and_carnot_power": bool(
                p2["J_cross_warm_live"] > 5.0
                and p2["J_cross_warm_frz"] > 5.0
                and p2["P_rev_warm_live"] > 1.0
            ),
        }

    def eval_H2b(b: dict[str, Any]) -> dict[str, bool]:
        p2 = b["pillar2"]
        return {
            "skyrmion_living_beats_openloop_energy_and_stiffness": bool(
                p2["dU_sky_frz"] > 0.0
                and p2["dU_sky_live"] > 5.0 * p2["dU_sky_frz"]
                and abs(p2["ds_sky_ctr_live"]) > 1.25 * abs(p2["ds_sky_ctr_frz"])
            ),
            "bond_gradient_tension_honestly_sub_relativistic": bool(
                0.0 < p2["chi_grad_enclosed_max"] < 0.50
            ),
        }

    def eval_H3(b: dict[str, Any]) -> dict[str, bool]:
        p3 = b["pillar3"]
        # Turning radius shifts
        ds_cL = p3["s_star_cool_live"] - p3["s_star_base_live"]
        ds_cF = p3["s_star_cool_frz"] - p3["s_star_base_frz"]
        ds_wL = p3["s_star_base_live"] - p3["s_star_warm_live"]
        ds_wF = p3["s_star_base_frz"] - p3["s_star_warm_frz"]
        # Timelike symplectic geodesic outward displacement shifts (r0 = 2.5)
        ddr_cL = p3["dr_tl_cool_live"] - p3["dr_tl_base_live"]
        ddr_cF = p3["dr_tl_cool_frz"] - p3["dr_tl_base_frz"]
        ddr_wL = p3["dr_tl_base_live"] - p3["dr_tl_warm_live"]
        ddr_wF = p3["dr_tl_base_frz"] - p3["dr_tl_warm_frz"]
        # Gauge-invariant full-transit null focusing shifts (0 < D_cool < D_base < D_warm < D_dust)
        dD_cL = p3["D_full_gwp_base_live"] - p3["D_full_gwp_cool_live"]
        dD_cF = p3["D_full_gwp_base_frz"] - p3["D_full_gwp_cool_frz"]
        dD_wL = p3["D_full_gwp_warm_live"] - p3["D_full_gwp_base_live"]
        dD_wF = p3["D_full_gwp_warm_frz"] - p3["D_full_gwp_base_frz"]
        dDl_cL = p3["D_full_light_base_live"] - p3["D_full_light_cool_live"]
        dDl_cF = p3["D_full_light_base_frz"] - p3["D_full_light_cool_frz"]
        dDl_wL = p3["D_full_light_warm_live"] - p3["D_full_light_base_live"]
        dDl_wF = p3["D_full_light_warm_frz"] - p3["D_full_light_base_frz"]
        m_cool105 = abs(p3["ext_cool_b105"] - p3["ext_dust_b105"]) / max(abs(p3["ext_dust_b105"]), 1e-12)
        return {
            "cool_expands_timelike_and_weakens_null_living_gt_openloop": bool(
                p3["dr_tl_cool_live"] > p3["dr_tl_base_live"] > 0.0
                and ds_cL > 1.20 * ds_cF > 0.0
                and ddr_cL > 1.20 * ddr_cF > 0.0
                and (0.0 < p3["D_full_gwp_cool_live"] < p3["D_full_gwp_base_live"] < p3["D_full_gwp_dust"])
                and (0.0 < p3["D_full_light_cool_live"] < p3["D_full_light_base_live"] < p3["D_full_light_dust"])
                and dD_cL > 1.20 * dD_cF > 0.0
                and dDl_cL > 1.20 * dDl_cF > 0.0
                and p3["ext_cool_b105"] > 0.010 and m_cool105 < 0.02
            ),
            "warm_shrinks_timelike_and_strengthens_null_living_gt_openloop": bool(
                p3["dr_tl_base_live"] > p3["dr_tl_warm_live"] > 0.0
                and ds_wL > 1.20 * ds_wF > 0.0
                and ddr_wL > 1.20 * ddr_wF > 0.0
                and (0.0 < p3["D_full_gwp_base_live"] < p3["D_full_gwp_warm_live"] < p3["D_full_gwp_dust"])
                and (0.0 < p3["D_full_light_base_live"] < p3["D_full_light_warm_live"] < p3["D_full_light_dust"])
                and dD_wL > 1.20 * dD_wF > 0.0
                and dDl_wL > 1.20 * dDl_wF > 0.0
            ),
        }

    eval_map = {
        "H1a_p1_nonlocal_yukawa_screening_and_living_core_amp": eval_H1a,
        "H1b_p1_living_amplification_of_1overr_far_field_lensing": eval_H1b,
        "H2a_p2_living_hilbert_stress_and_direct_boundary_heat_flux": eval_H2a,
        "H2b_p2_skyrmion_living_feedback_and_bond_gradient_tension_ratio": eval_H2b,
        "H3_p3_living_control_of_gr_timelike_repulsion_and_null_weakening": eval_H3,
    }

    hyp_raw: dict[str, dict[str, Any]] = {}
    for name, fn in eval_map.items():
        per_block = [fn(b) for b in blocks]
        sub_names = list(per_block[0].keys())
        sub_counts = {sn: sum(1 for row in per_block if row[sn]) for sn in sub_names}
        k_pass = sum(1 for row in per_block if all(row.values()))
        p_raw = float(binomtest(k_pass, N, 0.5, alternative="greater").pvalue)
        hyp_raw[name] = {
            "k": k_pass, "N": N, "subtest_counts": sub_counts, "p_raw": p_raw,
        }

    # Unified M = 5 step-down Holm-Bonferroni
    names_sorted = sorted(hyp_raw.keys(), key=lambda nm: hyp_raw[nm]["p_raw"])
    M = len(names_sorted)
    running_max = 0.0
    for rank, nm in enumerate(names_sorted):
        adj = min(1.0, hyp_raw[nm]["p_raw"] * (M - rank))
        running_max = max(running_max, adj)
        hyp_raw[nm]["p_holm"] = float(running_max)
        hyp_raw[nm]["pass"] = bool(running_max < 0.05)

    def m_sd(vals: list[float]) -> dict[str, float]:
        arr = np.asarray(vals, dtype=np.float64)
        return {
            "mean": float(np.mean(arr)),
            "sd": float(np.std(arr, ddof=1)) if len(arr) > 1 else 0.0,
        }

    desc = {
        "p1_ds0_live": m_sd([b["pillar1"]["ds0_live"] for b in blocks]),
        "p1_ds0_frz": m_sd([b["pillar1"]["ds0_frz"] for b in blocks]),
        "p1_dU_live": m_sd([b["pillar1"]["dU_p1_live"] for b in blocks]),
        "p1_dU_frz": m_sd([b["pillar1"]["dU_p1_frz"] for b in blocks]),
        "p1_m_K_live": m_sd([b["pillar1"]["m_K_live"] for b in blocks]),
        "p1_r2_yuk_live": m_sd([b["pillar1"]["r2_yuk_live"] for b in blocks]),
        "p1_ds_norm_r7_live": m_sd([b["pillar1"]["ds_norm_r7_live"] for b in blocks]),
        "p1_tail_ratio_r8": m_sd([b["pillar1"]["tail_ratio_r8"] for b in blocks]),
        "p1_gwp_L_b7": m_sd([b["pillar1"]["beams"]["gwp_L_b7"] for b in blocks]),
        "p1_gwp_L_b9": m_sd([b["pillar1"]["beams"]["gwp_L_b9"] for b in blocks]),
        "p1_gwp_L_b11": m_sd([b["pillar1"]["beams"]["gwp_L_b11"] for b in blocks]),
        "p1_gwx_L_b9": m_sd([b["pillar1"]["beams"]["gwx_L_b9"] for b in blocks]),
        "p1_gwp_F_b9": m_sd([b["pillar1"]["beams"]["gwp_F_b9"] for b in blocks]),
        "p1_gwp_yukawa_b9": m_sd([b["pillar1"]["beams"]["gwp_yukawa_b9"] for b in blocks]),
        "p1_gwp_yukawa_matched_b9": m_sd([b["pillar1"]["beams"]["gwp_yukawa_matched_b9"] for b in blocks]),
        "p1_light_L_b9": m_sd([b["pillar1"]["beams"]["light_L_b9"] for b in blocks]),
        "p1_light_F_b9": m_sd([b["pillar1"]["beams"]["light_F_b9"] for b in blocks]),
        "p1_min_amp_matched_reach": float(min_amp_matched_reach),
        "p2_trP_open_live": m_sd([b["pillar2"]["trP_open_live"] for b in blocks]),
        "p2_trP_open_frz": m_sd([b["pillar2"]["trP_open_frz"] for b in blocks]),
        "p2_max_abs_trP_closed": float(max(abs(b["pillar2"]["trP_closed_live"]) for b in blocks)),
        "p2_J_cross_zero_live": m_sd([b["pillar2"]["J_cross_zero_live"] for b in blocks]),
        "p2_J_cross_zero_frz": m_sd([b["pillar2"]["J_cross_zero_frz"] for b in blocks]),
        "p2_J_cross_warm_live": m_sd([b["pillar2"]["J_cross_warm_live"] for b in blocks]),
        "p2_J_cross_warm_frz": m_sd([b["pillar2"]["J_cross_warm_frz"] for b in blocks]),
        "p2_P_rev_warm_live": m_sd([b["pillar2"]["P_rev_warm_live"] for b in blocks]),
        "p2_P_rev_warm_frz": m_sd([b["pillar2"]["P_rev_warm_frz"] for b in blocks]),
        "p2_chi_grad_enclosed_max": m_sd([b["pillar2"]["chi_grad_enclosed_max"] for b in blocks]),
        "p2_chi_tot_enclosed_max": m_sd([b["pillar2"]["chi_tot_enclosed_max"] for b in blocks]),
        "p2_dU_sky_live": m_sd([b["pillar2"]["dU_sky_live"] for b in blocks]),
        "p2_dU_sky_frz": m_sd([b["pillar2"]["dU_sky_frz"] for b in blocks]),
        "p2_ds_sky_ctr_live": m_sd([b["pillar2"]["ds_sky_ctr_live"] for b in blocks]),
        "p2_ds_sky_ctr_frz": m_sd([b["pillar2"]["ds_sky_ctr_frz"] for b in blocks]),
        "p3_s_star_base_live": m_sd([b["pillar3"]["s_star_base_live"] for b in blocks]),
        "p3_s_star_cool_live": m_sd([b["pillar3"]["s_star_cool_live"] for b in blocks]),
        "p3_s_star_cool_frz": m_sd([b["pillar3"]["s_star_cool_frz"] for b in blocks]),
        "p3_s_star_warm_live": m_sd([b["pillar3"]["s_star_warm_live"] for b in blocks]),
        "p3_s_star_warm_frz": m_sd([b["pillar3"]["s_star_warm_frz"] for b in blocks]),
        "p3_dr_tl_base_live": m_sd([b["pillar3"]["dr_tl_base_live"] for b in blocks]),
        "p3_dr_tl_cool_live": m_sd([b["pillar3"]["dr_tl_cool_live"] for b in blocks]),
        "p3_dr_tl_cool_frz": m_sd([b["pillar3"]["dr_tl_cool_frz"] for b in blocks]),
        "p3_dr_tl_warm_live": m_sd([b["pillar3"]["dr_tl_warm_live"] for b in blocks]),
        "p3_dr_tl_warm_frz": m_sd([b["pillar3"]["dr_tl_warm_frz"] for b in blocks]),
        "p3_D_full_gwp_base_live": m_sd([b["pillar3"]["D_full_gwp_base_live"] for b in blocks]),
        "p3_D_full_gwp_dust": m_sd([b["pillar3"]["D_full_gwp_dust"] for b in blocks]),
        "p3_D_full_gwp_cool_live": m_sd([b["pillar3"]["D_full_gwp_cool_live"] for b in blocks]),
        "p3_D_full_gwp_cool_frz": m_sd([b["pillar3"]["D_full_gwp_cool_frz"] for b in blocks]),
        "p3_D_full_gwp_warm_live": m_sd([b["pillar3"]["D_full_gwp_warm_live"] for b in blocks]),
        "p3_D_full_gwp_warm_frz": m_sd([b["pillar3"]["D_full_gwp_warm_frz"] for b in blocks]),
        "p3_D_full_light_base_live": m_sd([b["pillar3"]["D_full_light_base_live"] for b in blocks]),
        "p3_D_full_light_dust": m_sd([b["pillar3"]["D_full_light_dust"] for b in blocks]),
        "p3_D_full_light_cool_live": m_sd([b["pillar3"]["D_full_light_cool_live"] for b in blocks]),
        "p3_D_full_light_cool_frz": m_sd([b["pillar3"]["D_full_light_cool_frz"] for b in blocks]),
        "p3_D_full_light_warm_live": m_sd([b["pillar3"]["D_full_light_warm_live"] for b in blocks]),
        "p3_D_full_light_warm_frz": m_sd([b["pillar3"]["D_full_light_warm_frz"] for b in blocks]),
        "p3_ext_cool_b105": m_sd([b["pillar3"]["ext_cool_b105"] for b in blocks]),
        "p3_ext_dust_b105": m_sd([b["pillar3"]["ext_dust_b105"] for b in blocks]),
        "min_K_all": float(min(b["stability"]["min_K"] for b in blocks)),
        "max_K_all": float(max(b["stability"]["max_K"] for b in blocks)),
        "max_first_law_err": float(max(b["stability"]["max_first_law_err"] for b in blocks)),
        "max_half_drift": float(max(b["stability"]["max_half_drift"] for b in blocks)),
        "max_non_tt_L2": float(max(b["stability"]["max_non_tt_L2"] for b in blocks)),
        "max_dE_rel": float(max(b["stability"]["max_dE_rel"] for b in blocks)),
    }

    g0_checks["g0_all_finite"] = bool(
        is_all_finite(stage99) and is_all_finite(blocks) and is_all_finite(hyp_raw) and is_all_finite(desc)
    )
    G0_global = all(g0_checks.values())

    v1 = "PASS" if (G0_global
                    and hyp_raw["H1a_p1_nonlocal_yukawa_screening_and_living_core_amp"]["pass"]
                    and hyp_raw["H1b_p1_living_amplification_of_1overr_far_field_lensing"]["pass"]) else "FAIL"
    v2 = "PASS" if (G0_global
                    and hyp_raw["H2a_p2_living_hilbert_stress_and_direct_boundary_heat_flux"]["pass"]
                    and hyp_raw["H2b_p2_skyrmion_living_feedback_and_bond_gradient_tension_ratio"]["pass"]) else "FAIL"
    v3 = "PASS" if (G0_global
                    and hyp_raw["H3_p3_living_control_of_gr_timelike_repulsion_and_null_weakening"]["pass"]) else "FAIL"

    return {
        "G0_global": bool(G0_global),
        "G0_checks": g0_checks,
        "hypotheses": hyp_raw,
        "verdicts": {
            "V1_p1_yukawa_screening_and_living_1overr_amplification": v1,
            "V2_p2_living_hilbert_stress_heat_flux_and_skyrmion_feedback": v2,
            "V3_p3_living_control_of_gr_timelike_repulsion_and_null_weakening": v3,
        },
        "descriptive_means": desc,
    }


def audit_directory(out_dir: Path, require_clean_git: bool) -> dict[str, Any]:
    head, clean = git_info()
    if require_clean_git and not clean:
        raise SystemExit("ERROR: --require-clean-git failed (coherence_bridge/ has uncommitted changes).")
    sum_path = out_dir / "summary.json"
    ok_sum, _ = verify_json_sidecar(sum_path)
    summary = json.loads(sum_path.read_text(encoding="utf-8"))
    digests, bundle_sha = compute_bundle_digests()
    bundle_ok = (bundle_sha == summary["pre_run_bundle_sha256"])

    s99_path = out_dir / "stage99.json"
    ok_s99, _ = verify_json_sidecar(s99_path)
    s99 = json.loads(s99_path.read_text(encoding="utf-8"))["results"]

    N = int(summary["n_blocks"])
    blocks = []
    sidecars_ok = ok_sum and ok_s99
    for blk in range(1, N + 1):
        bp = out_dir / f"block_{blk:02d}.json"
        ok_b, _ = verify_json_sidecar(bp)
        sidecars_ok = sidecars_ok and ok_b
        blocks.append(json.loads(bp.read_text(encoding="utf-8"))["results"])

    re_eval = evaluate_all(s99, blocks)
    archived_eval = summary["evaluation"]
    max_p_diff = max(
        abs(re_eval["hypotheses"][k]["p_holm"] - archived_eval["hypotheses"][k]["p_holm"])
        for k in re_eval["hypotheses"]
    )
    exact_match = (re_eval == archived_eval) and sidecars_ok and bundle_ok
    out = {
        "audit_dir": out_dir.name,
        "mode": summary["mode"],
        "n_blocks": N,
        "git_head": head,
        "clean_git_now": clean,
        "bundle_sha256_match": bundle_ok,
        "sidecars_ok": sidecars_ok,
        "full_exact_match": exact_match,
        "max_p_holm_diff": float(max_p_diff),
        "G0_global": re_eval["G0_global"],
        "verdicts": re_eval["verdicts"],
    }
    print(json.dumps(out, indent=2, sort_keys=True))
    if not exact_match:
        raise SystemExit(1)
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rehearsal", action="store_true")
    ap.add_argument("--confirmatory", action="store_true")
    ap.add_argument("--audit-only", type=str, default=None)
    ap.add_argument("--out-dir", type=str, default=None)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--require-clean-git", action="store_true")
    args = ap.parse_args()

    if args.audit_only:
        p = Path(args.audit_only)
        if not p.is_absolute():
            p = Path.cwd() / p
        audit_directory(p, args.require_clean_git)
        return

    if args.rehearsal == args.confirmatory:
        raise SystemExit("Specify exactly one of --rehearsal or --confirmatory (or --audit-only).")

    head, clean = git_info()
    if args.require_clean_git and not clean:
        raise SystemExit("ERROR: --require-clean-git failed (coherence_bridge/ is dirty).")

    mode = "confirmatory" if args.confirmatory else "rehearsal"
    N = 16 if args.confirmatory else 4
    ns = eng.CB15_NS if args.confirmatory else eng.CB15_REH_NS
    out_dir = Path(args.out_dir) if args.out_dir else (HERE / "receipts" / ("cb-015" if args.confirmatory else "cb-015-rehearsal-v7"))
    if not out_dir.is_absolute():
        out_dir = Path.cwd() / out_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    digests, bundle_sha = compute_bundle_digests()
    c99_sha = eng.c99_source_sha256()
    t_start = time.time()

    eng.get_cb15_lib()

    print(f"[CB-015 {SCHEMA_VERSION} {mode}] L={L_BOX}, N={N}, ns=0x{ns:08X}, head={head[:12]}, clean={clean}")
    s99_res = run_stage99(ns)
    write_json_with_sidecar(out_dir / "stage99.json", {
        "schema_version": SCHEMA_VERSION, "experiment_id": "CB-015", "mode": mode,
        "git_head": head, "pre_run_bundle_sha256": bundle_sha, "c99_source_sha256": c99_sha,
        "results": s99_res,
    })
    tsb = s99_res["tension_sphere_gr_benchmark"]
    hol = s99_res["hollow_shell_null"]
    print(f"  [stage99] {s99_res['elapsed_sec']:.2f}s | dr_in TS={tsb['L32_dr_in_ts']:+.5f} DU={tsb['L32_dr_in_dust']:+.5f} HOL={hol['dr_in_hollow']:+.5f} | D_full_gwp TS={tsb['D_full_gwp_ts']:+.5f} DU={tsb['D_full_gwp_dust']:+.5f} | hol_WEC_DEC={hol['wec_dec_ok']}")

    sky_ref = relax_skyrmion_py(L=L_BOX)
    sky_e_norm = sky_ref["e_norm"]

    tasks = [(blk, ns, sky_e_norm) for blk in range(1, N + 1)]
    blocks_map: dict[int, dict[str, Any]] = {}
    with ProcessPoolExecutor(max_workers=args.workers) as ex:
        for blk, bres in ex.map(_run_block_worker, tasks):
            blocks_map[blk] = bres
            write_json_with_sidecar(out_dir / f"block_{blk:02d}.json", {
                "schema_version": SCHEMA_VERSION, "experiment_id": "CB-015", "mode": mode,
                "block": blk, "git_head": head, "pre_run_bundle_sha256": bundle_sha,
                "c99_source_sha256": c99_sha, "results": bres,
            })
            print(f"  [block {blk:02d}/{N}] {bres['elapsed_sec']:.1f}s | mK={bres['pillar1']['m_K_live']:.2f} | p1_b9 L/F={bres['pillar1']['beams']['gwp_L_b9']:.4f}/{bres['pillar1']['beams']['gwp_F_b9']:.4f} | Jcross L/F={bres['pillar2']['J_cross_warm_live']:.2f}/{bres['pillar2']['J_cross_warm_frz']:.2f} | dr_tl b/c/w={bres['pillar3']['dr_tl_base_live']:+.4f}/{bres['pillar3']['dr_tl_cool_live']:+.4f}/{bres['pillar3']['dr_tl_warm_live']:+.4f}")

    blocks = [blocks_map[i] for i in range(1, N + 1)]
    ev = evaluate_all(s99_res, blocks)
    total_s = time.time() - t_start

    summary = {
        "schema_version": SCHEMA_VERSION,
        "experiment_id": "CB-015",
        "mode": mode,
        "n_blocks": N,
        "namespace": f"0x{ns:08X}",
        "git_head": head,
        "clean_git_at_run": clean,
        "pre_run_bundle_sha256": bundle_sha,
        "bundle_file_digests": digests,
        "c99_source_sha256": c99_sha,
        "total_elapsed_sec": total_s,
        "evaluation": ev,
    }
    write_json_with_sidecar(out_dir / "summary.json", summary)
    print(f"\n[CB-015 {SCHEMA_VERSION} {mode} COMPLETE] {total_s:.1f}s | G0={ev['G0_global']} | Verdicts={ev['verdicts']}")
    for k, v in ev["G0_checks"].items():
        if not v:
            print(f"  [G0 FAIL] {k}")
    for hname, hval in ev["hypotheses"].items():
        print(f"  {hname}: {hval['k']}/{hval['N']} p_raw={hval['p_raw']:.3e} p_holm={hval['p_holm']:.3e} sub={hval['subtest_counts']}")


if __name__ == "__main__":
    main()
