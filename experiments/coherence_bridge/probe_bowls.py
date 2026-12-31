"""CB-004 self-contained 3D living U(1) XY + CliffordCLR bowl calibration, generation, and stress decomposition."""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import ctypes
import math
from typing import Any

import mpmath as mp
import numpy as np

from probe_engine import (
    make_philox_key,
    project_scalar_canonical,
    site_mean_3d,
    smooth_endpoint_average,
)

L_BOWL = 24
H_SOURCE = 0.001
N_BLOCKS = 16
REGIME_T = {"near": 0.96, "far": 1.20}
BOWL_SCHEDULE = {
    "near": dict(n_therm0=120, n_epochs=800, n_discard=400, sweeps_per_ep=6, n_or=2, eta_dt=2.0),
    "far":  dict(n_therm0=120, n_epochs=800, n_discard=400, sweeps_per_ep=6, n_or=2, eta_dt=2.0),
}


def mp_F_and_derivs(K: float) -> tuple[float, float, float, float]:
    """Exact 55-digit (R, F, F', F'') at r = 6 where F(K) = K / (3 R_U1(K))."""
    with mp.workdps(55):
        x = mp.mpf(K)
        R = mp.besseli(1, x) / mp.besseli(0, x)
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


def make_star_mask(L: int = L_BOWL, amp: float = H_SOURCE) -> np.ndarray:
    """Single 6-bond origin star source mask on periodic L^3."""
    mask = np.zeros((L, L, L, 3), dtype=np.float64)
    mask[0, 0, 0, 0] = amp
    mask[L - 1, 0, 0, 0] = amp
    mask[0, 0, 0, 1] = amp
    mask[0, L - 1, 0, 1] = amp
    mask[0, 0, 0, 2] = amp
    mask[0, 0, L - 1, 2] = amp
    return np.ascontiguousarray(mask.reshape(-1), dtype=np.float64)


def calibrate_uniform_operating_points(
    lib: ctypes.CDLL,
    stage_id: int = 1,
    n_chains: int = 16,
    n_therm: int = 200,
    n_meas: int = 160,
    stride: int = 4,
    n_or: int = 2,
    max_workers: int = 8,
) -> dict[str, dict[str, float]]:
    """Fresh independent L = 24 uniform 3D XY calibration of (c_mean, K_eq, beta_eq, drift_gap)."""
    dp = ctypes.POINTER(ctypes.c_double)
    out: dict[str, dict[str, float]] = {}
    for r_idx, (rname, t_val) in enumerate(REGIME_T.items()):
        def _chain(cid: int) -> tuple[float, float, float]:
            k0, k1 = make_philox_key(stage_id, cid, sub_id=r_idx)
            cm, cp, vs = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
            lib.run_uniform_xy_calib(
                L_BOWL, t_val, n_therm, n_meas, stride, n_or, k0, k1,
                ctypes.byref(cm), ctypes.byref(cp), ctypes.byref(vs),
            )
            return float(cm.value), float(cp.value), float(vs.value)

        with ThreadPoolExecutor(max_workers=max_workers) as pool:
            rows = list(pool.map(_chain, range(n_chains)))
        c_vals = np.array([r[0] for r in rows], dtype=np.float64)
        cp_vals = np.array([r[1] for r in rows], dtype=np.float64)
        vs_vals = np.array([r[2] for r in rows], dtype=np.float64)
        c_mean = float(np.mean(c_vals))
        c_se = float(np.std(c_vals, ddof=1) / math.sqrt(n_chains)) if n_chains > 1 else 0.0
        cp_mean = float(np.mean(cp_vals))
        vs_mean = float(np.mean(vs_vals))
        K_eq = invert_F_eq(c_mean)
        R_eq, F_eq, Fp_eq, Fpp_eq = mp_F_and_derivs(K_eq)
        beta_eq = t_val / K_eq
        fp_residual = abs(c_mean * R_eq - K_eq / 3.0)
        drift_gap = Fp_eq - beta_eq * cp_mean
        out[rname] = {
            "t": float(t_val),
            "c_mean": c_mean,
            "c_se": c_se,
            "cp_mean": cp_mean,
            "var_single": vs_mean,
            "K_eq": float(K_eq),
            "beta_eq": float(beta_eq),
            "R_eq": float(R_eq),
            "F_eq": float(F_eq),
            "Fp_eq": float(Fp_eq),
            "Fpp_eq": float(Fpp_eq),
            "fixed_point_residual": float(fp_residual),
            "drift_gap": float(drift_gap),
            "positive_stable_branch": bool(K_eq > 0.5 and fp_residual < 1e-13 and drift_gap > 0.0),
        }
    return out


def compute_directional_stress_quadrupole(K_L: np.ndarray, K_inf: float) -> dict[str, float]:
    """Compute canonical scalar projection K_scalar = A^T (A A^T)^+ A K, exact site-mean residual,
    and exterior directional stress quadrupole Q_aniso = sum (3 cos^2 - 1)(dK_real - dK_sc) / sum dK_real
    on midpoint radii r in [1.5, 6.5]."""
    L = K_L.shape[0]
    Kn = K_L / K_inf
    K_sc = project_scalar_canonical(Kn)
    K_sm = smooth_endpoint_average(Kn)
    s_orig = site_mean_3d(Kn)
    site_mean_err = float(np.max(np.abs(site_mean_3d(K_sc) - s_orig)))
    smooth_mean_err = float(np.max(np.abs(site_mean_3d(K_sm) - s_orig)))

    dK_real = 1.0 - Kn
    dK_sc = 1.0 - K_sc
    dK_sm = 1.0 - K_sm

    # Precompute radial mask & cos^2(theta_e) once per L
    num_real = 0.0
    num_res = 0.0
    num_sm_res = 0.0
    den_ext = 0.0
    ext_real_sq = 0.0
    ext_res_sq = 0.0
    for x in range(L):
        rx = x if x <= L // 2 else x - L
        for y in range(L):
            ry = y if y <= L // 2 else y - L
            for z in range(L):
                rz = z if z <= L // 2 else z - L
                for a, (mx, my, mz) in ((0, (rx + 0.5, ry, rz)), (1, (rx, ry + 0.5, rz)), (2, (rx, ry, rz + 0.5))):
                    r2 = mx * mx + my * my + mz * mz
                    dr = float(dK_real[x, y, z, a])
                    ds = float(dK_sc[x, y, z, a])
                    dm = float(dK_sm[x, y, z, a])
                    if r2 >= 1.44:
                        ext_real_sq += dr * dr
                        ext_res_sq += (dr - ds) * (dr - ds)
                    if 2.25 <= r2 <= 42.25:
                        m_a = (mx, my, mz)[a]
                        p2 = 3.0 * (m_a * m_a) / r2 - 1.0
                        num_real += p2 * dr
                        num_res += p2 * (dr - ds)
                        num_sm_res += p2 * (dr - dm)
                        den_ext += dr
    return {
        "site_mean_preservation_err": site_mean_err,
        "smooth_site_mean_err": smooth_mean_err,
        "min_K_scalar_norm": float(np.min(K_sc)),
        "ext_non_scalar_l2_frac": float(math.sqrt(ext_res_sq / max(ext_real_sq, 1e-30))),
        "Q_aniso_residual": float(num_res / max(abs(den_ext), 1e-30)),
        "Q_aniso_total": float(num_real / max(abs(den_ext), 1e-30)),
        "Q_aniso_vs_smooth": float(num_sm_res / max(abs(den_ext), 1e-30)),
    }


def extract_shell_profile(dK_L: np.ndarray, max_shell: int = 8) -> dict[str, float]:
    """Mean normalized depression by integer midpoint shell radius floor(r + 0.5)."""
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


def generate_living_bowl_block(
    lib: ctypes.CDLL,
    regime: str,
    op: dict[str, float],
    block_id: int,
    stage_id: int,
    schedule: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Generate ONE independent paired-CRN L = 24 living bowl block with raw & O_h-projected fields."""
    sched = schedule or BOWL_SCHEDULE[regime]
    L = L_BOWL
    Nb = 3 * L * L * L
    dp = ctypes.POINTER(ctypes.c_double)
    src = make_star_mask(L, H_SOURCE)
    k0, k1 = make_philox_key(stage_id, block_id, sub_id=0)

    K_mean = np.zeros(Nb, dtype=np.float64)
    K_early = np.zeros(Nb, dtype=np.float64)
    K_late = np.zeros(Nb, dtype=np.float64)
    K_final = np.zeros(Nb, dtype=np.float64)
    min_K = ctypes.c_double()
    max_step = ctypes.c_double()
    tail_len = sched["n_epochs"] - sched["n_discard"]
    tail_series = np.zeros(tail_len, dtype=np.float64)

    lib.run_living_3d_sim(
        L, op["beta_eq"], op["K_eq"], op["c_mean"],
        src.ctypes.data_as(dp), None,
        sched["n_therm0"], sched["n_epochs"], sched["n_discard"],
        sched["sweeps_per_ep"], sched["n_or"], sched["eta_dt"],
        k0, k1,
        K_mean.ctypes.data_as(dp), K_early.ctypes.data_as(dp), K_late.ctypes.data_as(dp),
        K_final.ctypes.data_as(dp), ctypes.byref(min_K), ctypes.byref(max_step),
        tail_series.ctypes.data_as(dp),
    )

    K_sym = np.zeros(Nb, dtype=np.float64)
    lib.project_oh_3d(L, K_mean.ctypes.data_as(dp), K_sym.ctypes.data_as(dp))

    K_raw_4 = K_mean.reshape(L, L, L, 3)
    K_sym_4 = K_sym.reshape(L, L, L, 3)
    K_early_4 = K_early.reshape(L, L, L, 3)
    K_late_4 = K_late.reshape(L, L, L, 3)
    K_final_4 = K_final.reshape(L, L, L, 3)

    ts = np.arange(tail_len, dtype=np.float64)
    tail_slope = float(np.polyfit(ts, tail_series, 1)[0])
    dK_norm_sym = (op["K_eq"] - K_sym_4) / op["K_eq"]
    shells = extract_shell_profile(dK_norm_sym, max_shell=8)
    early_shells = extract_shell_profile((op["K_eq"] - K_early_4) / op["K_eq"], max_shell=4)
    late_shells = extract_shell_profile((op["K_eq"] - K_late_4) / op["K_eq"], max_shell=4)
    stress = compute_directional_stress_quadrupole(K_sym_4, op["K_eq"])
    stress_raw = compute_directional_stress_quadrupole(K_raw_4, op["K_eq"])

    return {
        "regime": regime,
        "block": int(block_id),
        "philox_key": [int(k0), int(k1)],
        "K_eq": float(op["K_eq"]),
        "c_mean": float(op["c_mean"]),
        "beta_eq": float(op["beta_eq"]),
        "min_K_tail": float(min_K.value),
        "max_step_tail": float(max_step.value),
        "tail_meanK_slope": tail_slope,
        "early_shell_1_to_3_mean": float(np.mean([early_shells[f"shell_{i}"] for i in (1, 2, 3)])),
        "late_shell_1_to_3_mean": float(np.mean([late_shells[f"shell_{i}"] for i in (1, 2, 3)])),
        "stationary_alive": bool(float(min_K.value) > 0.5 and abs(tail_slope) < 1e-4),
        "shells": shells,
        "stress_sym": stress,
        "stress_raw": stress_raw,
        "K_raw": K_raw_4,
        "K_sym": K_sym_4,
        "K_final": K_final_4,
    }


def generate_bowl_ensemble(
    lib: ctypes.CDLL,
    ops: dict[str, dict[str, float]],
    n_blocks: int = N_BLOCKS,
    max_workers: int = 8,
) -> dict[str, list[dict[str, Any]]]:
    """Generate independent paired-CRN L = 24 near and far living bowl ensembles in one shared worker pool."""
    jobs = [("near", 2, b) for b in range(n_blocks)] + [("far", 3, b) for b in range(n_blocks)]
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        results = list(pool.map(
            lambda j: generate_living_bowl_block(lib, j[0], ops[j[0]], j[2], j[1]),
            jobs,
        ))
    return {
        "near": results[:n_blocks],
        "far": results[n_blocks:],
    }
