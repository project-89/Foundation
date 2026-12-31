"""CB-011 Confirmatory Study Driver & Clean-Git Auditor:
Free-Body 3D Topological Knot Repulsive Surfing, Closed Knot-Plus-Bond Recoil,
and Two-Reservoir Non-Equilibrium Heat-Engine Thermodynamics.

Usage:
  python3 experiments/physics/coherence_bridge/surf_study.py --rehearsal --workers 2
  python3 experiments/physics/coherence_bridge/surf_study.py --confirmatory --workers 8 --require-clean-git
  python3 experiments/physics/coherence_bridge/surf_study.py --audit-only --out-dir receipts/cb-011 --require-clean-git
"""
from __future__ import annotations

import argparse
import concurrent.futures
import ctypes
import hashlib
import json
import math
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

import mpmath as mp
import numpy as np

BRIDGE_DIR = Path(__file__).resolve().parent
if str(BRIDGE_DIR) not in sys.path:
    sys.path.insert(0, str(BRIDGE_DIR))

import su2_controls as su2c
import su2_engine as su2e
import surf_engine as se

# ---------------------------------------------------------------------------
# Locked CB-011 Constants & Disjoint Namespace
# ---------------------------------------------------------------------------
L_BOX = 24
T_NEAR = 3.20
T_FAR = 5.00

SKY_HEAVY_E4 = 24.0
SKY_HEAVY_M2 = 0.14
SKY_HEAVY_R0 = 3.8

SKY_MED_E4 = 16.0
SKY_MED_M2 = 0.14
SKY_MED_R0 = 3.4

# Unified L=24 two-reservoir geometry (cold core centered at (0, L-4, 0) = (0, 20, 0),
# free test Skyrmion released at (0, 0, 0))
CORE_CX, CORE_CY, CORE_CZ = 0, L_BOX - 4, 0
DIP_COLD_CY, DIP_WARM_CY = L_BOX - 4, 4
CORE_RC = 3.0       # 123 cold sites
DIP_RC = 2.4        # 57 sites per dipole lobe (exact zero-monopole sum Delta_beta == 0!)
EXT_R_MIN = 3.5
EXT_R_MAX = 6.5
REM_R_MIN = 9.0

# NESS & calorimetry schedules (P0.1 permanent stationary NESS basin at t_near=3.20)
CLR_ETA = 0.45
LIVE_CYC_PER_EP = 1     # 1 symmetric (RB, BR) cycle = 2 sweeps per CLR epoch
LIVE_EQ_EP = 260        # 260 epochs = 520 equilibration sweeps (converged even for heating delta=-0.06!)
LIVE_PROD_EP = 80       # 80 epochs = 160 production sweeps (split into two 40-epoch half-windows)
CAL_EQ_CYC = 120        # 120 symmetric (RB, BR) cycles = 240 warm-up sweeps
CAL_PROD_CYC = 400      # 400 symmetric (RB, BR) cycles = 800 production sweeps

# Calibration schedule (fresh 0xCB11F000 keys)
CALIB_SUB = 2
CALIB_THERM = 80
CALIB_MEAS = 100
CALIB_STRIDE = 2
CALIB_OR = 2

# NESS Skyrmion-source cloaking parameters
SKY_SRC_E0 = 25.0
DELTA_BASE = 0.06
DELTA_DOUBLE = 0.12
DELTA_CLOAK = 0.06
DELTA_OVER = 0.12

# Pillar 1 free release & traveling wave
FREE_DT = 0.02
FREE_STEPS = 400        # T = 8.0
TRAV_DT = 0.025
TRAV_STEPS = 960        # T = 24.0
TRAV_CHK_STEP = 840     # T = 21.0
TRAV_AMP = 0.06
TRAV_YOFF = 4.5
TRAV_SIGMA = 3.5

# Pillar 2 closed canonical recoil (phenomenological bond elasticity; divisible by 3 for exact L=24->32 T_phys=4.80!)
MU_K = 4.0
KAPPA_K = 0.5
CLOSED_DT = 0.01
CLOSED_STEPS = 480      # T_phys = 4.80 (L=32 uses 640 steps at dt=0.01 -> T_phys = 640*0.01*3/4 = 4.80 exact!)

STAGES_CONF = {"calib": 11, "live": 12, "calor": 13, "extra": 14}
STAGES_REH  = {"calib": 91, "live": 92, "calor": 93, "extra": 94}
STAGE_DET   = 99

BUNDLE_FILES = [
    "cb-011.md",
    "SurfingThermodynamics.lean",
    "surf_engine.py",
    "surf_study.py",
    "su2_engine.py",
    "su2_controls.py",
]

# ---------------------------------------------------------------------------
# Strict JSON, SHA-256, Lean Companion & Provenance Helpers
# ---------------------------------------------------------------------------
def _sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _write_json_strict(path: Path, payload: Any) -> str:
    txt = json.dumps(payload, indent=2, sort_keys=True, allow_nan=False) + "\n"
    if "/Users/" in txt:
        raise RuntimeError(f"Refusing to write host /Users/ path into {path.name}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(txt, encoding="utf-8")
    digest = hashlib.sha256(txt.encode("utf-8")).hexdigest()
    (path.parent / f"{path.name}.sha256").write_text(f"{digest}  {path.name}\n", encoding="utf-8")
    return digest


def _all_finite(obj: Any) -> bool:
    if isinstance(obj, bool) or obj is None or isinstance(obj, str):
        return True
    if isinstance(obj, (int, np.integer)):
        return True
    if isinstance(obj, (float, np.floating)):
        return math.isfinite(float(obj))
    if isinstance(obj, dict):
        return all(_all_finite(v) for v in obj.values())
    if isinstance(obj, (list, tuple)):
        return all(_all_finite(v) for v in obj)
    return False


def _git_info() -> tuple[str, bool]:
    head = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=str(BRIDGE_DIR), text=True
    ).strip()
    st = subprocess.check_output(
        ["git", "status", "--porcelain", "--", "."], cwd=str(BRIDGE_DIR), text=True
    ).strip()
    return head, bool(st)


def check_lean_companion_cb11() -> dict[str, Any]:
    lean_p = BRIDGE_DIR / "SurfingThermodynamics.lean"
    log_p = BRIDGE_DIR / "receipts" / "lean-011.log"
    txt = log_p.read_text(encoding="utf-8") if log_p.exists() else ""
    n_ax = sum(1 for ln in txt.splitlines() if "depends on axioms:" in ln)
    zero_sorry = ("sorryAx" not in txt) and ("sorry" not in txt.lower())
    zero_err = ("error:" not in txt.lower()) and ("warning:" not in txt.lower())
    zero_host = "/Users/" not in txt
    ok = lean_p.exists() and log_p.exists() and n_ax == 19 and zero_sorry and zero_err and zero_host
    return {
        "lean_file": "SurfingThermodynamics.lean",
        "lean_sha256": _sha256_file(lean_p) if lean_p.exists() else "",
        "log_file": "receipts/lean-011.log",
        "log_sha256": _sha256_file(log_p) if log_p.exists() else "",
        "n_verified_theorems": n_ax,
        "zero_sorry": zero_sorry,
        "zero_error": zero_err,
        "zero_host_paths": zero_host,
        "ok": ok,
    }


def capture_pre_run_provenance() -> dict[str, Any]:
    head, dirty = _git_info()
    file_hashes = {fn: _sha256_file(BRIDGE_DIR / fn) for fn in BUNDLE_FILES}
    h = hashlib.sha256()
    for fn in sorted(file_hashes):
        h.update(f"{fn}:{file_hashes[fn]}\n".encode("utf-8"))
    return {
        "bridge_rel_dir": "06_intelligence/coherence_lattice/experiments/physics/coherence_bridge",
        "namespace": f"0x{se.CB11_NS:08X}",
        "git_head": head,
        "git_dirty": dirty,
        "c99_sha256": se.C99_SHA256,
        "bundle_file_sha256": file_hashes,
        "pre_run_bundle_sha256": h.hexdigest(),
        "lean_companion": check_lean_companion_cb11(),
    }


def _dp(a: np.ndarray | None) -> ctypes.POINTER(ctypes.c_double):
    return a.ctypes.data_as(ctypes.POINTER(ctypes.c_double)) if a is not None else ctypes.POINTER(ctypes.c_double)()


def _ip(a: np.ndarray) -> ctypes.POINTER(ctypes.c_int):
    return a.ctypes.data_as(ctypes.POINTER(ctypes.c_int))


# ---------------------------------------------------------------------------
# Geometry & Mask Helpers
# ---------------------------------------------------------------------------
def build_sphere_mask(L: int, cx: int, cy: int, cz: int, Rc: float) -> np.ndarray:
    m = np.zeros((L, L, L), dtype=np.int32)
    for x in range(L):
        dx = min(abs(x - cx), L - abs(x - cx))
        for y in range(L):
            dy = min(abs(y - cy), L - abs(y - cy))
            for z in range(L):
                dz = min(abs(z - cz), L - abs(z - cz))
                if dx * dx + dy * dy + dz * dz <= Rc * Rc:
                    m[x, y, z] = 1
    return np.ascontiguousarray(m.reshape(-1), dtype=np.int32)


def build_shell_indices(L: int, cx: int, cy: int, cz: int, cold_mask: np.ndarray) -> dict[str, np.ndarray]:
    """Disjoint bond index masks:
      - core: BOTH endpoints in cold_mask
      - ext:  NEITHER endpoint in cold_mask AND midpoint r in (EXT_R_MIN, EXT_R_MAX]
      - rem:  NEITHER endpoint in cold_mask AND midpoint r >= REM_R_MIN
    """
    cm = cold_mask.reshape(L, L, L)
    N = L * L * L
    core_idx, ext_idx, rem_idx = [], [], []
    for d in range(3):
        for x in range(L):
            for y in range(L):
                for z in range(L):
                    xn = (x + (d == 0)) % L
                    yn = (y + (d == 1)) % L
                    zn = (z + (d == 2)) % L
                    e = d * N + (x * L + y) * L + z
                    c1, c2 = int(cm[x, y, z]), int(cm[xn, yn, zn])
                    if c1 and c2:
                        core_idx.append(e)
                    elif (not c1) and (not c2):
                        xf = x + 0.5 * (d == 0)
                        yf = y + 0.5 * (d == 1)
                        zf = z + 0.5 * (d == 2)
                        dx = ((xf - cx + 0.5 * L) % L) - 0.5 * L
                        dy = ((yf - cy + 0.5 * L) % L) - 0.5 * L
                        dz = ((zf - cz + 0.5 * L) % L) - 0.5 * L
                        r = math.sqrt(dx * dx + dy * dy + dz * dz)
                        if EXT_R_MIN < r <= EXT_R_MAX:
                            ext_idx.append(e)
                        elif r >= REM_R_MIN:
                            rem_idx.append(e)
    return {
        "core": np.array(core_idx, dtype=np.int64),
        "ext": np.array(ext_idx, dtype=np.int64),
        "rem": np.array(rem_idx, dtype=np.int64),
    }


def make_analytic_s3(L: int, mode: str, amp: float = 0.06, y_off: float = 4.5, sigma: float = 3.5) -> np.ndarray:
    """Smooth analytic s3_dm[3*L^3] centered around Skyrmion at (0, 0, 0)."""
    s3 = np.ones((3, L, L, L), dtype=np.float64)
    coords = np.arange(L, dtype=np.float64)
    inv2s2 = 1.0 / (2.0 * sigma * sigma)
    for d in range(3):
        X, Y, Z = np.meshgrid(coords, coords, coords, indexing="ij")
        if d == 0: X = X + 0.5
        elif d == 1: Y = Y + 0.5
        else: Z = Z + 0.5
        def r2(cy: float) -> np.ndarray:
            dx = (X + 0.5 * L) % L - 0.5 * L
            dy = (Y - cy + 0.5 * L) % L - 0.5 * L
            dz = (Z + 0.5 * L) % L - 0.5 * L
            return dx * dx + dy * dy + dz * dz
        if mode == "antibowl":
            s3[d] = 1.0 + amp * np.exp(-r2(-y_off) * inv2s2)
        elif mode == "bowl":
            s3[d] = 1.0 - amp * np.exp(-r2(-y_off) * inv2s2)
        elif mode == "dipole_pos":
            s3[d] = 1.0 + amp * (np.exp(-r2(-y_off) * inv2s2) - np.exp(-r2(+y_off) * inv2s2))
        elif mode == "dipole_neg":
            s3[d] = 1.0 - amp * (np.exp(-r2(-y_off) * inv2s2) - np.exp(-r2(+y_off) * inv2s2))
        else:
            raise ValueError(f"Unknown mode {mode}")
    return np.ascontiguousarray(s3.reshape(-1), dtype=np.float64)


def make_weak_linear_ramp_s3(L: int, slope: float) -> np.ndarray:
    """Smooth periodic 1D ramp along y: s(y) = 1 + slope * f(y) where f(y) = y for |y| <= 6,
    smoothly returning via cubic/cosine outside |y| > 6 so gradient at Skyrmion core |y|<=6 is exact `slope`."""
    # Use smooth Fourier-filtered sawtooth or exact C^1 piecewise profile on [-L/2, L/2):
    # f(y) = y for |y| <= 6; for 6 < |y| <= 12, f(y) = sgn(y) * (6 - 6*(|y|-6)/6 * ...):
    # Simplest exact C^1 symmetric return: for y in [6, 12], f(y) = 6 * cos(pi*(y-6)/12) ? Wait: derivative at 6 is 0 != 1.
    # Exact C^1 match at y=6 (f=6, f'=1) and y=12 (f=0, f'=-2): cubic polynomial on u = (y-6)/6 in [0,1]:
    # p(u) = 6*(1 - 3 u^2 + 2 u^3) + 6*(u - 2 u^2 + u^3) = 6*(1 + u - 5 u^2 + 3 u^3) -> p(0)=6, p'(0)=6 (df/dy=1), p(1)=0, p'(1)=0!
    def f_y(y_arr: np.ndarray) -> np.ndarray:
        ym = ((y_arr + 0.5 * L) % L) - 0.5 * L
        ay = np.abs(ym)
        sgn = np.sign(ym)
        u = np.clip((ay - 6.0) / (0.5 * L - 6.0), 0.0, 1.0)
        p = 6.0 * (1.0 + u - 5.0 * u * u + 3.0 * u * u * u)
        return np.where(ay <= 6.0, ym, sgn * p)

    s3 = np.ones((3, L, L, L), dtype=np.float64)
    ys = np.arange(L, dtype=np.float64)
    for d in range(3):
        yv = ys + (0.5 if d == 1 else 0.0)
        fy = f_y(yv)
        s3[d] = 1.0 + slope * fy[None, :, None]
    return np.ascontiguousarray(s3.reshape(-1), dtype=np.float64)


def lowpass_filter_s3(L: int, ds3: np.ndarray, k_mode_cut: int = 3) -> np.ndarray:
    """Isotropic 3D FFT low-pass filter on ds3[3, L, L, L] keeping modes |m| <= k_mode_cut."""
    arr = ds3.reshape(3, L, L, L)
    freqs = np.fft.fftfreq(L) * L  # integer modes in [-L/2, L/2)
    KX, KY, KZ = np.meshgrid(freqs, freqs, freqs, indexing="ij")
    mask = (KX * KX + KY * KY + KZ * KZ) <= (k_mode_cut * k_mode_cut + 1e-9)
    out = np.empty_like(arr)
    for d in range(3):
        F = np.fft.fftn(arr[d])
        out[d] = np.fft.ifftn(F * mask).real
    return np.ascontiguousarray(out.reshape(-1), dtype=np.float64)


def shift_y_field(arr: np.ndarray, L: int, shift: int, is_q: bool) -> np.ndarray:
    if is_q:
        return np.ascontiguousarray(np.roll(arr.reshape(L, L, L, 4), shift, axis=1).reshape(-1), dtype=np.float64)
    return np.ascontiguousarray(np.roll(arr.reshape(3, L, L, L), shift, axis=2).reshape(-1), dtype=np.float64)


def roll_skyrmion_g3(g_3N: np.ndarray, L: int, cy_target: int) -> np.ndarray:
    """Shift a Skyrmion bond source centered at (0,0,0) to (0, cy_target, 0)."""
    return np.ascontiguousarray(np.roll(g_3N.reshape(3, L, L, L), cy_target, axis=2).reshape(-1), dtype=np.float64)


# ---------------------------------------------------------------------------
# Deterministic Stage (Stage 99): G0 Wood Check, Canonical Skyrmions, G1 & G2 Controls
# ---------------------------------------------------------------------------
def run_deterministic_suite(
    slib: ctypes.CDLL, ulib: ctypes.CDLL
) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    t0 = time.time()
    # 1. Wood (1994) S^3 sampler verification (G0)
    wood_rows = []
    n_wood = 131072
    for idx_k, kap in enumerate([0.5, 2.0, 5.0, 15.0, 30.0]):
        k0, k1 = se.make_cb11_philox_key(STAGE_DET, 0, idx_k + 1)
        out7 = np.zeros(7, dtype=np.float64)
        slib.verify_wood_s3_sampler_cb11(kap, n_wood, k0, k1, _dp(out7))
        exact_m1 = float(mp.besseli(2, kap) / mp.besseli(1, kap))
        exact_m2 = 1.0 - 3.0 * exact_m1 / kap
        z_err = abs(float(out7[0]) - exact_m1) / max(float(out7[6]), 1e-12)
        wood_rows.append({
            "kappa": kap,
            "mean_t": float(out7[0]),
            "exact_m1": exact_m1,
            "z_err": float(z_err),
            "mean_t2": float(out7[1]),
            "exact_m2": exact_m2,
            "m2_abs_err": abs(float(out7[1]) - exact_m2),
            "max_orth_mean": float(out7[2]),
            "max_orth_var_err": float(out7[3]),
            "max_orth_cov": float(out7[4]),
            "max_norm_err": float(out7[5]),
        })

    # 2. Relax canonical Heavy (e4=24) & Medium (e4=16) B=-1 Skyrmions tightly (grad < 1e-6)
    sky_h = su2c.build_canonical_skyrmion(
        ulib, L=L_BOX, e4=SKY_HEAVY_E4, m2=SKY_HEAVY_M2, R0=SKY_HEAVY_R0, n_steps=3200, dt=0.0035
    )
    sky_m = su2c.build_canonical_skyrmion(
        ulib, L=L_BOX, e4=SKY_MED_E4, m2=SKY_MED_M2, R0=SKY_MED_R0, n_steps=6000, dt=0.0025
    )
    qh = np.ascontiguousarray(sky_h["q"].reshape(-1), dtype=np.float64)
    qm = np.ascontiguousarray(sky_m["q"].reshape(-1), dtype=np.float64)

    # 3. Pillar 1 Deterministic Mechanical Controls (G1)
    s_flat = np.ones(3 * L_BOX**3, dtype=np.float64)
    s_anti = make_analytic_s3(L_BOX, "antibowl", amp=0.06, y_off=4.5, sigma=3.5)
    s_bowl = make_analytic_s3(L_BOX, "bowl", amp=0.06, y_off=4.5, sigma=3.5)

    def _run_free(q0: np.ndarray, e4v: float, m2v: float, s3: np.ndarray, liv: int, dt: float = FREE_DT, nst: int = FREE_STEPS) -> dict[str, float]:
        d10 = np.zeros(10, dtype=np.float64)
        slib.run_free_skyrmion_cb11(L_BOX, e4v, m2v, _dp(s3), liv, _dp(q0), dt, nst, _dp(d10))
        return {
            "dy": float(d10[2]), "P_fd": float(d10[3]), "P_sp": float(d10[4]),
            "dH_rel": float(d10[5]), "max_ne": float(d10[6]),
            "B0": int(round(d10[7])), "Be": int(round(d10[8])), "T_kin": float(d10[9]),
        }

    flat_h = _run_free(qh, SKY_HEAVY_E4, SKY_HEAVY_M2, s_flat, 1)
    flat_m = _run_free(qm, SKY_MED_E4, SKY_MED_M2, s_flat, 1)

    # Paired Living-Inertia DiD on identical Gaussian anti-bowl vs bowl (Astra P1.2)
    anti_liv = _run_free(qh, SKY_HEAVY_E4, SKY_HEAVY_M2, s_anti, 1)
    bowl_liv = _run_free(qh, SKY_HEAVY_E4, SKY_HEAVY_M2, s_bowl, 1)
    anti_frz = _run_free(qh, SKY_HEAVY_E4, SKY_HEAVY_M2, s_anti, 0)
    bowl_frz = _run_free(qh, SKY_HEAVY_E4, SKY_HEAVY_M2, s_bowl, 0)
    did_inertia = (abs(anti_liv["dy"]) - abs(bowl_liv["dy"])) - (abs(anti_frz["dy"]) - abs(bowl_frz["dy"]))

    # Exact spectral translational inertias M_y = sum |D_y^spec q|^2 for Heavy & Medium
    ky = 2.0 * np.pi * np.fft.fftfreq(L_BOX)
    ky[L_BOX // 2] = 0.0
    dqy_h = np.fft.ifft(1j * ky[None, :, None, None] * np.fft.fft(sky_h["q"], axis=1), axis=1).real
    dqy_m = np.fft.ifft(1j * ky[None, :, None, None] * np.fft.fft(sky_m["q"], axis=1), axis=1).real
    M_spec_heavy = float(np.sum(dqy_h * dqy_h))
    M_spec_med = float(np.sum(dqy_m * dqy_m))

    # Weak linear-ramp rigid-soliton analytical check via exact canonical momentum acceleration
    # a_mom = (P_sp(ramp-) - P_sp(ramp+)) / (2 * M_spec_y * T_ramp) (avoids pion-tail centroid tilt)
    ramp_slope = 0.002
    s_rp = make_weak_linear_ramp_s3(L_BOX, +ramp_slope)
    s_rm = make_weak_linear_ramp_s3(L_BOX, -ramp_slope)
    T_ramp = 1.0
    rh_p = _run_free(qh, SKY_HEAVY_E4, SKY_HEAVY_M2, s_rp, 1, dt=0.01, nst=100)
    rh_m = _run_free(qh, SKY_HEAVY_E4, SKY_HEAVY_M2, s_rm, 1, dt=0.01, nst=100)
    rm_p = _run_free(qm, SKY_MED_E4, SKY_MED_M2, s_rp, 1, dt=0.01, nst=100)
    rm_m = _run_free(qm, SKY_MED_E4, SKY_MED_M2, s_rm, 1, dt=0.01, nst=100)
    coeff_h_num = (rh_m["P_sp"] - rh_p["P_sp"]) / (2.0 * M_spec_heavy * T_ramp * ramp_slope)
    coeff_m_num = (rm_m["P_sp"] - rm_p["P_sp"]) / (2.0 * M_spec_med * T_ramp * ramp_slope)
    coeff_h_dy = (rh_m["dy"] - rh_p["dy"]) / (T_ramp * T_ramp * ramp_slope)
    coeff_m_dy = (rm_m["dy"] - rm_p["dy"]) / (T_ramp * T_ramp * ramp_slope)
    coeff_h_th = 1.5 * (1.0 + 2.0 * sky_h["E0"] / sky_h["E2"])
    coeff_m_th = 1.5 * (1.0 + 2.0 * sky_m["E0"] / sky_m["E2"])

    # Midpoint-corrected T=24.0 traveling-wave kinematic surfing + W_drive dt/2 convergence (Astra P0.2 & P1.3)
    def _run_trav(vw: float, dt: float, nst: int, chk: int) -> dict[str, float]:
        d12 = np.zeros(12, dtype=np.float64)
        slib.run_traveling_wave_cb11(
            L_BOX, SKY_HEAVY_E4, SKY_HEAVY_M2, TRAV_AMP, TRAV_YOFF, TRAV_SIGMA, vw,
            _dp(qh), dt, nst, chk, _dp(d12)
        )
        T_rigid_ref = float(d12[1] * d12[1]) / (2.0 * M_spec_heavy)
        return {
            "v_wave": vw, "dt": dt,
            "dy": float(d12[0]), "P_end": float(d12[1]), "P_T21": float(d12[2]),
            "T_kin": float(d12[3]), "T_rigid_rest_ref": T_rigid_ref,
            "T_kin_over_rigid_ref": float(d12[3]) / max(T_rigid_ref, 1e-30),
            "dH_minus_W": float(d12[4]), "W_drive": float(d12[5]),
            "H0": float(d12[6]), "He": float(d12[7]), "max_ne": float(d12[8]),
            "B0": int(round(d12[9])), "Be": int(round(d12[10])), "rel_wave_pos": float(d12[11]),
        }

    trav_fwd = _run_trav(+0.18, TRAV_DT, TRAV_STEPS, TRAV_CHK_STEP)
    trav_fwd_hdt = _run_trav(+0.18, 0.5 * TRAV_DT, 2 * TRAV_STEPS, 2 * TRAV_CHK_STEP)
    trav_stat = _run_trav(0.0, TRAV_DT, TRAV_STEPS, TRAV_CHK_STEP)
    trav_bwd = _run_trav(-0.18, TRAV_DT, TRAV_STEPS, TRAV_CHK_STEP)
    trav_work_conv = abs(trav_fwd["dH_minus_W"]) / max(abs(trav_fwd_hdt["dH_minus_W"]), 1e-30)

    # 4. Pillar 2 Deterministic Controls (G2): shift equivariance, kappa_K sensitivity, L=24 vs L=32 spatial refinement
    K_ref = 1.251
    _, F6_ref, _, _ = su2c.mp_F_su2_and_derivs(K_ref)
    c_inf_ref = float(F6_ref)
    s_dip_p = make_analytic_s3(L_BOX, "dipole_pos", amp=0.06, y_off=4.5, sigma=3.5)

    def _run_closed(L_cur: int, q0: np.ndarray, e4v: float, m2v: float, s3: np.ndarray,
                    Keq: float, cinf: float, muK: float, kapK: float, v_scale: float, frz: int, dt: float, nst: int) -> dict[str, float]:
        K0 = np.ascontiguousarray(Keq * s3, dtype=np.float64)
        d16 = np.zeros(16, dtype=np.float64)
        slib.run_closed_recoil_cb11(
            L_cur, e4v, m2v, Keq, cinf, muK, kapK, v_scale, frz, _dp(q0), _dp(K0), dt, nst, _dp(d16)
        )
        peak_p = float(d16[4])
        max_pt = float(d16[5])
        return {
            "dy": float(d16[0]), "Ps_sp": float(d16[1]), "PK_sp": float(d16[2]), "Ptot_sp": float(d16[3]),
            "peak_Ps_sp": peak_p, "max_Ptot_sp": max_pt,
            "spec_rel_res": max_pt / max(peak_p, 1e-30),
            "spec_closure_gain": peak_p / max(max_pt, 1e-30),
            "Ps_fd": float(d16[6]), "PK_fd": float(d16[7]), "max_Ptot_fd": float(d16[8]),
            "Ps_sp_0": float(d16[9]), "PK_sp_0": float(d16[10]),
            "max_dH_rel": float(d16[11]), "max_ne": float(d16[12]),
            "B0": int(round(d16[13])), "Be": int(round(d16[14])),
        }

    base_dip = _run_closed(L_BOX, qh, SKY_HEAVY_E4, SKY_HEAVY_M2, s_dip_p, K_ref, c_inf_ref, MU_K, KAPPA_K, 1.0, 0, CLOSED_DT, CLOSED_STEPS)
    qh_sh = shift_y_field(qh, L_BOX, 6, is_q=True)
    sd_sh = shift_y_field(s_dip_p, L_BOX, 6, is_q=False)
    sh_dip = _run_closed(L_BOX, qh_sh, SKY_HEAVY_E4, SKY_HEAVY_M2, sd_sh, K_ref, c_inf_ref, MU_K, KAPPA_K, 1.0, 0, CLOSED_DT, CLOSED_STEPS)
    shift_eq_err = max(
        abs(base_dip["dy"] - sh_dip["dy"]),
        abs(base_dip["Ps_sp"] - sh_dip["Ps_sp"]),
        abs(base_dip["PK_sp"] - sh_dip["PK_sp"]),
    )

    kap_sens = {}
    for kv in [0.25, 0.5, 1.0]:
        kap_sens[f"k_{kv:.2f}"] = _run_closed(L_BOX, qh, SKY_HEAVY_E4, SKY_HEAVY_M2, s_anti, K_ref, c_inf_ref, MU_K, kv, 1.0, 0, CLOSED_DT, CLOSED_STEPS)

    # Consistent continuum-nondimensionalized spatial refinement L=24 vs L=32 (Astra R1 P1.1):
    # a = 24/32 = 3/4, lam = 4/3; e4 -> e4*lam^2, m2 -> m2*a^2, V_CLR -> a^2*V_CLR, mu_K & kappa_K UNCHANGED,
    # t_phys = a * t_lat => nst_32 = 640 at dt_32 = 0.01 gives EXACT T_phys = 4.800000 on both lattices!
    lam = 32.0 / 24.0
    a_lat = 24.0 / 32.0
    sky_32 = su2c.build_canonical_skyrmion(
        ulib, L=32, e4=SKY_HEAVY_E4 * lam * lam, m2=SKY_HEAVY_M2 * a_lat * a_lat,
        R0=SKY_HEAVY_R0 * lam, n_steps=10000, dt=0.0020
    )
    q32 = np.ascontiguousarray(sky_32["q"].reshape(-1), dtype=np.float64)
    s_anti_32 = make_analytic_s3(32, "antibowl", amp=0.06, y_off=4.5 * lam, sigma=3.5 * lam)
    res_24 = kap_sens["k_0.50"]
    res_32 = _run_closed(
        32, q32, SKY_HEAVY_E4 * lam * lam, SKY_HEAVY_M2 * a_lat * a_lat,
        s_anti_32, K_ref, c_inf_ref, MU_K, KAPPA_K, a_lat * a_lat, 0, CLOSED_DT, int(round(CLOSED_STEPS * lam))
    )

    det_payload = {
        "wall_seconds": round(time.time() - t0, 2),
        "wood_s3_verification": wood_rows,
        "skyrmion_heavy": {
            "e4": SKY_HEAVY_E4, "m2": SKY_HEAVY_M2, "R0": SKY_HEAVY_R0,
            "E_tot": sky_h["E_tot"], "E2": sky_h["E2"], "E4": sky_h["E4"], "E0": sky_h["E0"],
            "M_spec_y": M_spec_heavy, "max_proj_grad": sky_h["max_proj_grad"],
            "B_t1_diags": sky_h["B_t1_diags"], "B_t2_diags": sky_h["B_t2_diags"],
        },
        "skyrmion_med": {
            "e4": SKY_MED_E4, "m2": SKY_MED_M2, "R0": SKY_MED_R0,
            "E_tot": sky_m["E_tot"], "E2": sky_m["E2"], "E4": sky_m["E4"], "E0": sky_m["E0"],
            "M_spec_y": M_spec_med, "max_proj_grad": sky_m["max_proj_grad"],
            "B_t1_diags": sky_m["B_t1_diags"], "B_t2_diags": sky_m["B_t2_diags"],
        },
        "p1_controls": {
            "flat_heavy": flat_h, "flat_med": flat_m,
            "anti_liv": anti_liv, "bowl_liv": bowl_liv, "anti_frz": anti_frz, "bowl_frz": bowl_frz,
            "did_inertia": float(did_inertia),
            "weak_ramp": {
                "slope": ramp_slope,
                "coeff_heavy_num": float(coeff_h_num), "coeff_heavy_dy_diag": float(coeff_h_dy),
                "coeff_heavy_th": float(coeff_h_th),
                "heavy_rel_err": abs(coeff_h_num - coeff_h_th) / coeff_h_th,
                "coeff_med_num": float(coeff_m_num), "coeff_med_dy_diag": float(coeff_m_dy),
                "coeff_med_th": float(coeff_m_th),
                "med_rel_err": abs(coeff_m_num - coeff_m_th) / coeff_m_th,
                "ratio_num": float(coeff_m_num / coeff_h_num),
                "ratio_th": float(coeff_m_th / coeff_h_th),
                "ratio_rel_err": abs((coeff_m_num / coeff_h_num) - (coeff_m_th / coeff_h_th)) / (coeff_m_th / coeff_h_th),
                "runs": {"heavy_pos": rh_p, "heavy_neg": rh_m, "med_pos": rm_p, "med_neg": rm_m},
            },
            "traveling_wave": {
                "fwd": trav_fwd, "fwd_half_dt": trav_fwd_hdt,
                "static": trav_stat, "bwd": trav_bwd,
                "work_conv_ratio": float(trav_work_conv),
            },
        },
        "p2_controls": {
            "init_P_sky_0": base_dip["Ps_sp_0"], "init_P_K_0": base_dip["PK_sp_0"],
            "base_dip": base_dip, "shift6_dip": sh_dip,
            "shift6_equivariance_err": float(shift_eq_err),
            "kappa_sensitivity": kap_sens,
            "spatial_refinement": {
                "T_phys": CLOSED_STEPS * CLOSED_DT,
                "L24_spec_rel_res": res_24["spec_rel_res"],
                "L32_spec_rel_res": res_32["spec_rel_res"],
                "L32_over_L24_res_ratio": res_32["spec_rel_res"] / max(res_24["spec_rel_res"], 1e-30),
                "L32_closure_gain": res_32["spec_closure_gain"],
                "L32_B0": res_32["B0"],
                "L32_B_end": res_32["Be"],
                "L32_max_ne": res_32["max_ne"],
                "L32_sky_grad": sky_32["max_proj_grad"],
            },
        },
    }
    return det_payload, sky_h, sky_m


# ---------------------------------------------------------------------------
# Per-Block Independent Stochastic Runner (Unified L=24 Box across Pillars 1-3)
# ---------------------------------------------------------------------------
def _parse_tr_diag(d20: np.ndarray) -> dict[str, float]:
    return {
        "Q_C_cyc": float(d20[0]), "Q_H_cyc": float(d20[1]), "J_Q_cyc": float(d20[2]),
        "Sigma_med_cyc": float(d20[3]), "Sigma_flow_cyc": float(d20[4]),
        "clausius_err": float(d20[5]), "max_fl_sweep_err": float(d20[6]),
        "dE_prod_cyc": float(d20[7]),
        "J_Q_h1": float(d20[8]), "J_Q_h2": float(d20[9]),
        "K_core_h1": float(d20[10]), "K_core_h2": float(d20[11]),
        "min_K": float(d20[12]), "max_K": float(d20[13]),
        "W_K_ep": float(d20[14]), "dU_clr_ep": float(d20[15]), "dH_joint_clr_ep": float(d20[16]),
        "beta_C_mean": float(d20[17]), "beta_H_mean": float(d20[18]), "max_q_norm_err": float(d20[19]),
    }


def run_one_block(
    block_id: int,
    stages: dict[str, int],
    sky_h: dict[str, Any],
    sky_m: dict[str, Any],
    provenance: dict[str, Any],
    mode: str,
) -> dict[str, Any]:
    t0 = time.time()
    build_dir = Path(tempfile.gettempdir()) / f"cb11_build_{se.C99_SHA256[:12]}"
    slib = se.compile_surf_engine(build_dir)
    ulib = su2e.compile_su2_engine(build_dir)

    L = L_BOX
    N = L * L * L
    M3 = 3 * N
    qh = np.ascontiguousarray(sky_h["q"].reshape(-1), dtype=np.float64)
    qm = np.ascontiguousarray(sky_m["q"].reshape(-1), dtype=np.float64)

    # 1. Fresh 0xCB11F000 per-block L=24 equilibrium calibration at t_near=2.90 and t_far=5.00
    c_d = ctypes.c_double
    calibs: dict[str, dict[str, float]] = {}
    for r_idx, (rname, t_val) in enumerate([("near", T_NEAR), ("far", T_FAR)]):
        c_vals = []
        for sub in range(CALIB_SUB):
            cm, cp, vs = c_d(), c_d(), c_d()
            ux, cx3, j2 = (c_d * 3)(), (c_d * 3)(), (c_d * 3)()
            sd = (c_d * 4)()
            k0, k1 = se.make_cb11_philox_key(stages["calib"], block_id, r_idx * 10 + sub)
            ulib.sample_su2_calib_and_helicity(
                L, t_val, CALIB_THERM, CALIB_MEAS, CALIB_STRIDE, CALIB_OR,
                k0, k1, None, ctypes.byref(cm), ctypes.byref(cp), ctypes.byref(vs), ux, cx3, j2, sd
            )
            c_vals.append(float(cm.value))
        c_m = float(np.mean(c_vals))
        K_eq = float(su2c.invert_F_su2_eq(c_m))
        R6, F6, Fp6, Fpp6 = su2c.mp_F_su2_and_derivs(K_eq)
        calibs[rname] = {
            "t_val": t_val, "c_m": c_m, "K_eq": K_eq,
            "beta_eq": float(t_val / K_eq), "T_H": float(K_eq / t_val),
            "c_inf": float(F6), "Fp6": float(Fp6), "Fpp6": float(Fpp6),
        }

    # 2. Disjoint reservoir geometry masks
    cold_core = build_sphere_mask(L, CORE_CX, CORE_CY, CORE_CZ, CORE_RC)
    shells = build_shell_indices(L, CORE_CX, CORE_CY, CORE_CZ, cold_core)
    dip_cold = build_sphere_mask(L, CORE_CX, DIP_COLD_CY, CORE_CZ, DIP_RC)
    dip_warm = build_sphere_mask(L, CORE_CX, DIP_WARM_CY, CORE_CZ, DIP_RC)
    dip_union = np.ascontiguousarray((dip_cold | dip_warm).astype(np.int32))
    assert int(dip_cold.sum()) == int(dip_warm.sum()), "Dipole lobes must have exact equal site count!"

    def _run_ness_and_cal(
        reg: str, delta: float, sub_tag: int, do_cal: bool = True, do_unif: bool = False,
        g_src: np.ndarray | None = None, custom_beta: np.ndarray | None = None, custom_mask: np.ndarray | None = None,
    ) -> dict[str, Any]:
        cal = calibs[reg]
        K_eq, beta_eq = cal["K_eq"], cal["beta_eq"]
        mask = custom_mask if custom_mask is not None else cold_core
        sb = custom_beta if custom_beta is not None else np.where(mask == 1, beta_eq * (1.0 + delta), beta_eq).astype(np.float64)
        k0_l, k1_l = se.make_cb11_philox_key(stages["live"], block_id, sub_tag)
        K_ness = np.zeros(M3, dtype=np.float64)
        K_h1 = np.zeros(M3, dtype=np.float64)
        c_live = np.zeros(M3, dtype=np.float64)
        d3a = np.zeros(20, dtype=np.float64)
        slib.run_two_reservoir_su2_cb11(
            L, K_eq, CLR_ETA, LIVE_CYC_PER_EP, LIVE_EQ_EP, LIVE_PROD_EP, 1,
            _dp(sb), _ip(mask), _dp(g_src), _dp(None), k0_l, k1_l, _dp(K_ness), _dp(K_h1), _dp(c_live), _dp(d3a)
        )
        K_h2 = 2.0 * K_ness - K_h1
        s_ness = K_ness / K_eq
        s_h1 = K_h1 / K_eq
        s_h2 = K_h2 / K_eq
        core_m = float(np.mean(s_ness[shells["core"]]))
        ext_m = float(np.mean(s_ness[shells["ext"]]))
        rem_m = float(np.mean(s_ness[shells["rem"]]))
        out: dict[str, Any] = {
            "K_ness": K_ness,
            "stage3a": _parse_tr_diag(d3a),
            "core_minus_rem": core_m - rem_m,
            "ext_minus_rem": ext_m - rem_m,
            "core_minus_rem_h1": float(np.mean(s_h1[shells["core"]]) - np.mean(s_h1[shells["rem"]])),
            "core_minus_rem_h2": float(np.mean(s_h2[shells["core"]]) - np.mean(s_h2[shells["rem"]])),
            "ext_minus_rem_h1": float(np.mean(s_h1[shells["ext"]]) - np.mean(s_h1[shells["rem"]])),
            "ext_minus_rem_h2": float(np.mean(s_h2[shells["ext"]]) - np.mean(s_h2[shells["rem"]])),
        }
        if do_cal:
            k0_c, k1_c = se.make_cb11_philox_key(stages["calor"], block_id, sub_tag)
            K_dum = np.zeros(M3, dtype=np.float64)
            c_dum = np.zeros(M3, dtype=np.float64)
            d3b = np.zeros(20, dtype=np.float64)
            slib.run_two_reservoir_su2_cb11(
                L, K_eq, 0.0, 1, CAL_EQ_CYC, CAL_PROD_CYC, 0,
                _dp(sb), _ip(mask), _dp(g_src), _dp(K_ness), k0_c, k1_c, _dp(K_dum), _dp(None), _dp(c_dum), _dp(d3b)
            )
            out["stage3b"] = _parse_tr_diag(d3b)
            out["P_rev_cyc"] = cal["T_H"] * out["stage3b"]["Sigma_flow_cyc"]
        if do_unif:
            # CRN-paired key (same sub_tag as stage3b) for paired prepared/uniform benchmark!
            k0_u, k1_u = se.make_cb11_philox_key(stages["calor"], block_id, sub_tag)
            K_dum = np.zeros(M3, dtype=np.float64)
            c_unif = np.zeros(M3, dtype=np.float64)
            d3u = np.zeros(20, dtype=np.float64)
            slib.run_two_reservoir_su2_cb11(
                L, K_eq, 0.0, 1, CAL_EQ_CYC, CAL_PROD_CYC, 0,
                _dp(sb), _ip(mask), _dp(None), _dp(None), k0_u, k1_u, _dp(K_dum), _dp(None), _dp(c_unif), _dp(d3u)
            )
            out["uniform_bench"] = _parse_tr_diag(d3u)
            out["c_unif_core_minus_rem"] = float(np.mean(c_unif[shells["core"]]) - np.mean(c_unif[shells["rem"]]))
        return out

    # 3. Run Unified Pillar 3 + Pillar 1 Two-Reservoir NESS Arms (CRN-paired per regime!)
    # CRN pairing: use SAME sub_tag=1 for NEAR dB in {0, +0.06, +0.12, -0.06} and sub_tag=2 for FAR!
    near_00 = _run_ness_and_cal("near", 0.00, 1, do_cal=True, do_unif=True)
    near_p6 = _run_ness_and_cal("near", +DELTA_BASE, 1, do_cal=True, do_unif=True)
    near_p12 = _run_ness_and_cal("near", +DELTA_DOUBLE, 1, do_cal=True, do_unif=True)
    near_m6 = _run_ness_and_cal("near", -DELTA_BASE, 1, do_cal=True, do_unif=False)

    far_00 = _run_ness_and_cal("far", 0.00, 2, do_cal=True, do_unif=True)
    far_p6 = _run_ness_and_cal("far", +DELTA_BASE, 2, do_cal=True, do_unif=True)
    far_p12 = _run_ness_and_cal("far", +DELTA_DOUBLE, 2, do_cal=True, do_unif=True)

    # Balanced zero-monopole living thermal dipoles (exact sum Delta_beta == 0!)
    beta_n = calibs["near"]["beta_eq"]
    beta_f = calibs["far"]["beta_eq"]
    sb_dip_np = beta_n * (1.0 + DELTA_BASE * dip_cold - DELTA_BASE * dip_warm)
    sb_dip_nm = beta_n * (1.0 - DELTA_BASE * dip_cold + DELTA_BASE * dip_warm)
    sb_dip_fp = beta_f * (1.0 + DELTA_BASE * dip_cold - DELTA_BASE * dip_warm)
    assert abs(float(np.sum(sb_dip_np - beta_n))) < 1e-12
    near_dip_p = _run_ness_and_cal("near", DELTA_BASE, 3, do_cal=False, custom_beta=sb_dip_np, custom_mask=dip_union)
    near_dip_m = _run_ness_and_cal("near", DELTA_BASE, 3, do_cal=False, custom_beta=sb_dip_nm, custom_mask=dip_union)
    far_dip_p  = _run_ness_and_cal("far",  DELTA_BASE, 4, do_cal=False, custom_beta=sb_dip_fp, custom_mask=dip_union)

    # NESS Cloaked Skyrmion Arms (g_sky centered at (0, 20, 0) = CORE_CY, E_target = 25.0, CRN-paired tag=1 with near_00!)
    sky_src_0 = su2c.compute_skyrmion_sources_for_Keq(ulib, sky_h, calibs["near"]["K_eq"], E_target=SKY_SRC_E0)
    g_sky_shifted = roll_skyrmion_g3(np.ascontiguousarray(sky_src_0["g_phys"].reshape(-1), dtype=np.float64), L, CORE_CY)
    sky_only = _run_ness_and_cal("near", 0.00, 1, do_cal=False, g_src=g_sky_shifted)
    sky_cloak = _run_ness_and_cal("near", +DELTA_CLOAK, 1, do_cal=True, g_src=g_sky_shifted)
    sky_over = _run_ness_and_cal("near", +DELTA_OVER, 1, do_cal=False, g_src=g_sky_shifted)

    # 4. Pillar 1 Free-Skyrmion Releases Directly on Grown Living Thermal Fields!
    def _free_on_K(q0: np.ndarray, e4v: float, m2v: float, K_arr: np.ndarray, K_eq: float) -> dict[str, float]:
        s3 = np.ascontiguousarray(K_arr / K_eq, dtype=np.float64)
        d10 = np.zeros(10, dtype=np.float64)
        slib.run_free_skyrmion_cb11(L, e4v, m2v, _dp(s3), 1, _dp(q0), FREE_DT, FREE_STEPS, _dp(d10))
        return {
            "dy": float(d10[2]), "P_fd": float(d10[3]), "P_sp": float(d10[4]),
            "dH_rel": float(d10[5]), "max_ne": float(d10[6]),
            "B0": int(round(d10[7])), "Be": int(round(d10[8])), "T_kin": float(d10[9]),
        }

    Kn_eq, Kf_eq = calibs["near"]["K_eq"], calibs["far"]["K_eq"]
    f_h_n0  = _free_on_K(qh, SKY_HEAVY_E4, SKY_HEAVY_M2, near_00["K_ness"], Kn_eq)
    f_h_np6 = _free_on_K(qh, SKY_HEAVY_E4, SKY_HEAVY_M2, near_p6["K_ness"], Kn_eq)
    f_h_nm6 = _free_on_K(qh, SKY_HEAVY_E4, SKY_HEAVY_M2, near_m6["K_ness"], Kn_eq)
    f_h_f0  = _free_on_K(qh, SKY_HEAVY_E4, SKY_HEAVY_M2, far_00["K_ness"], Kf_eq)
    f_h_fp6 = _free_on_K(qh, SKY_HEAVY_E4, SKY_HEAVY_M2, far_p6["K_ness"], Kf_eq)
    f_h_dnp = _free_on_K(qh, SKY_HEAVY_E4, SKY_HEAVY_M2, near_dip_p["K_ness"], Kn_eq)
    f_h_dnm = _free_on_K(qh, SKY_HEAVY_E4, SKY_HEAVY_M2, near_dip_m["K_ness"], Kn_eq)
    f_h_dfp = _free_on_K(qh, SKY_HEAVY_E4, SKY_HEAVY_M2, far_dip_p["K_ness"], Kf_eq)

    f_m_n0  = _free_on_K(qm, SKY_MED_E4, SKY_MED_M2, near_00["K_ness"], Kn_eq)
    f_m_np6 = _free_on_K(qm, SKY_MED_E4, SKY_MED_M2, near_p6["K_ness"], Kn_eq)
    f_m_dnp = _free_on_K(qm, SKY_MED_E4, SKY_MED_M2, near_dip_p["K_ness"], Kn_eq)

    f_h_sk0 = _free_on_K(qh, SKY_HEAVY_E4, SKY_HEAVY_M2, sky_only["K_ness"], Kn_eq)
    f_h_skc = _free_on_K(qh, SKY_HEAVY_E4, SKY_HEAVY_M2, sky_cloak["K_ness"], Kn_eq)
    f_h_sko = _free_on_K(qh, SKY_HEAVY_E4, SKY_HEAVY_M2, sky_over["K_ness"], Kn_eq)

    # Paired zero-bias subtracted displacements & momenta
    dy_h_near = f_h_np6["dy"] - f_h_n0["dy"]
    P_h_near  = f_h_np6["P_sp"] - f_h_n0["P_sp"]
    dy_h_warm = f_h_nm6["dy"] - f_h_n0["dy"]
    dy_h_far  = f_h_fp6["dy"] - f_h_f0["dy"]
    P_h_far   = f_h_fp6["P_sp"] - f_h_f0["P_sp"]
    dy_m_near = f_m_np6["dy"] - f_m_n0["dy"]
    dy_h_sk0  = f_h_sk0["dy"] - f_h_n0["dy"]
    dy_h_skc  = f_h_skc["dy"] - f_h_n0["dy"]
    dy_h_sko  = f_h_sko["dy"] - f_h_n0["dy"]

    # 5. Pillar 2 Closed Canonical H(q, p, K, Pi) Recoil (using this block's own calibrated K_eq, c_inf!)
    c_inf_n = calibs["near"]["c_inf"]
    def _closed_arm(s3: np.ndarray, frz: int, dt: float = CLOSED_DT, nst: int = CLOSED_STEPS) -> dict[str, float]:
        K0 = np.ascontiguousarray(Kn_eq * s3, dtype=np.float64)
        d16 = np.zeros(16, dtype=np.float64)
        slib.run_closed_recoil_cb11(
            L, SKY_HEAVY_E4, SKY_HEAVY_M2, Kn_eq, c_inf_n, MU_K, KAPPA_K, 1.0, frz,
            _dp(qh), _dp(K0), dt, nst, _dp(d16)
        )
        pk = float(d16[4]); mp_s = float(d16[5])
        return {
            "dy": float(d16[0]), "Ps_sp": float(d16[1]), "PK_sp": float(d16[2]), "Ptot_sp": float(d16[3]),
            "peak_Ps_sp": pk, "max_Ptot_sp": mp_s,
            "spec_rel_res": mp_s / max(pk, 1e-30),
            "spec_closure_gain": pk / max(mp_s, 1e-30),
            "Ps_fd": float(d16[6]), "PK_fd": float(d16[7]), "max_Ptot_fd": float(d16[8]),
            "max_dH_rel": float(d16[11]), "max_ne": float(d16[12]),
            "B0": int(round(d16[13])), "Be": int(round(d16[14])),
        }

    s_an_anti = make_analytic_s3(L, "antibowl", amp=0.06, y_off=4.5, sigma=3.5)
    s_an_bowl = make_analytic_s3(L, "bowl", amp=0.06, y_off=4.5, sigma=3.5)
    s_an_dipp = make_analytic_s3(L, "dipole_pos", amp=0.06, y_off=4.5, sigma=3.5)
    s_an_dipm = make_analytic_s3(L, "dipole_neg", amp=0.06, y_off=4.5, sigma=3.5)

    # Exact registered low-pass-filtered thermally grown NESS anti-bowl LP(K_+0.06) for H2d & paired stochastic H2c! (Astra P1.2 & P1.4)
    s_grown_lp = np.ascontiguousarray(lowpass_filter_s3(L, near_p6["K_ness"] / Kn_eq, k_mode_cut=3), dtype=np.float64)

    c_anti = _closed_arm(s_an_anti, 0)
    c_anti_hdt = _closed_arm(s_an_anti, 0, dt=0.5 * CLOSED_DT, nst=2 * CLOSED_STEPS)
    c_bowl = _closed_arm(s_an_bowl, 0)
    c_dipp = _closed_arm(s_an_dipp, 0)
    c_dipm = _closed_arm(s_an_dipm, 0)
    c_frz  = _closed_arm(s_grown_lp, 1)   # Paired stochastic frozen-K kill-switch on this block's LP(K_+0.06)!
    c_grown = _closed_arm(s_grown_lp, 0)

    # 6. Assemble Pillar 3 paired contrasts, feed-forward control & transport-normalized leverage!
    G_core_n6  = near_p6["core_minus_rem"] - near_00["core_minus_rem"]
    G_ext_n6   = near_p6["ext_minus_rem"]  - near_00["ext_minus_rem"]
    G_core_n12 = near_p12["core_minus_rem"] - near_00["core_minus_rem"]
    G_core_nm6 = near_m6["core_minus_rem"] - near_00["core_minus_rem"]
    G_core_f6  = far_p6["core_minus_rem"]  - far_00["core_minus_rem"]
    G_ext_f6   = far_p6["ext_minus_rem"]   - far_00["ext_minus_rem"]
    G_core_f12 = far_p12["core_minus_rem"] - far_00["core_minus_rem"]

    # Feed-forward non-living controls at NEAR & FAR: dK_ff = dc_clamped / F'_6(K_eq)
    dc_ff_n6 = near_p6["c_unif_core_minus_rem"] - near_00["c_unif_core_minus_rem"]
    G_core_ff_n6 = (dc_ff_n6 / calibs["near"]["Fp6"]) / Kn_eq
    dc_ff_f6 = far_p6["c_unif_core_minus_rem"] - far_00["c_unif_core_minus_rem"]
    G_core_ff_f6 = (dc_ff_f6 / calibs["far"]["Fp6"]) / Kf_eq

    # CRN-paired excess-current estimator: J_Q^cv(delta) = J_Q(delta) - J_Q(0).
    # In the stationary regime reversibility implies E_stat[J_Q(0)] = 0, so CRN subtraction
    # reduces shared boundary-fluctuation variance while raw unsubtracted values are logged alongside.
    Jn0 = near_00["stage3b"]["J_Q_cyc"]; Jun0 = near_00["uniform_bench"]["J_Q_cyc"]
    Jn6 = near_p6["stage3b"]["J_Q_cyc"]; Jun6 = near_p6["uniform_bench"]["J_Q_cyc"]
    Jn12 = near_p12["stage3b"]["J_Q_cyc"]
    Jnm6 = near_m6["stage3b"]["J_Q_cyc"]
    Jf0 = far_00["stage3b"]["J_Q_cyc"];  Juf0 = far_00["uniform_bench"]["J_Q_cyc"]
    Jf6 = far_p6["stage3b"]["J_Q_cyc"];  Juf6 = far_p6["uniform_bench"]["J_Q_cyc"]
    Jf12 = far_p12["stage3b"]["J_Q_cyc"]

    Jn6_cv = Jn6 - Jn0; Jun6_cv = Jun6 - Jun0
    Jn12_cv = Jn12 - Jn0
    Jnm6_cv = Jnm6 - Jn0
    Jf6_cv = Jf6 - Jf0; Juf6_cv = Juf6 - Juf0
    Jf12_cv = Jf12 - Jf0
    Jskc_cv = sky_cloak["stage3b"]["J_Q_cyc"] - Jn0

    Pn6_cv = DELTA_BASE * Jn6_cv
    Pn12_cv = DELTA_DOUBLE * Jn12_cv
    Pf6_cv = DELTA_BASE * Jf6_cv
    Pf12_cv = DELTA_DOUBLE * Jf12_cv
    Pskc_cv = DELTA_CLOAK * Jskc_cv

    # Transport-normalized dimensionless leverage L = (X / delta)^2 / (J_ness^cv / J_unif^cv) (Astra P1.5)
    rho_n6 = (Jn6_cv / Jun6_cv) if (Jn6_cv > 0 and Jun6_cv > 0) else None
    rho_f6 = (Jf6_cv / Juf6_cv) if (Jf6_cv > 0 and Juf6_cv > 0) else None
    rho_n6_raw = (Jn6 / Jun6) if (Jn6 > 0 and Jun6 > 0) else None
    rho_f6_raw = (Jf6 / Juf6) if (Jf6 > 0 and Juf6 > 0) else None
    L_core_n = ((G_core_n6 / DELTA_BASE) ** 2 / rho_n6) if (rho_n6 and rho_n6 > 0 and G_core_n6 > 0) else None
    L_core_f = ((G_core_f6 / DELTA_BASE) ** 2 / rho_f6) if (rho_f6 and rho_f6 > 0 and G_core_f6 > 0) else None
    L_core_ratio = (L_core_n / L_core_f) if (L_core_n and L_core_f and L_core_f > 0) else None

    L_dy_n = ((dy_h_near / DELTA_BASE) ** 2 / rho_n6) if (rho_n6 and rho_n6 > 0 and dy_h_near > 0) else None
    L_dy_f = ((dy_h_far / DELTA_BASE) ** 2 / rho_f6) if (rho_f6 and rho_f6 > 0 and dy_h_far > 0) else None
    L_dy_ratio = (L_dy_n / L_dy_f) if (L_dy_n and L_dy_f and L_dy_f > 0) else None

    Pn6 = near_p6["P_rev_cyc"]; Pf6 = far_p6["P_rev_cyc"]
    proto_bench_cv_ratio = (
        ((dy_h_near ** 2 / Pn6_cv) / (dy_h_far ** 2 / Pf6_cv))
        if (dy_h_near > 0 and dy_h_far > 0 and Pn6_cv > 0 and Pf6_cv > 0) else None
    )
    proto_bench_raw_ratio = (
        ((dy_h_near ** 2 / Pn6) / (dy_h_far ** 2 / Pf6))
        if (dy_h_near > 0 and dy_h_far > 0 and Pn6 > 0 and Pf6 > 0) else None
    )

    # Strip large K_ness arrays before JSON serialization
    def _strip(rec: dict[str, Any]) -> dict[str, Any]:
        return {k: v for k, v in rec.items() if k != "K_ness"}

    all_free = [f_h_n0, f_h_np6, f_h_nm6, f_h_f0, f_h_fp6, f_h_dnp, f_h_dnm, f_h_dfp,
                f_m_n0, f_m_np6, f_m_dnp, f_h_sk0, f_h_skc, f_h_sko]
    all_closed = [c_anti, c_anti_hdt, c_bowl, c_dipp, c_dipm, c_frz, c_grown]
    all_ness = [near_00, near_p6, near_p12, near_m6, far_00, far_p6, far_p12,
                near_dip_p, near_dip_m, far_dip_p, sky_only, sky_cloak, sky_over]

    return {
        "block_id": block_id,
        "mode": mode,
        "namespace": f"0x{se.CB11_NS:08X}",
        "stages": stages,
        "pre_run_bundle_sha256": provenance["pre_run_bundle_sha256"],
        "git_head": provenance["git_head"],
        "wall_seconds": round(time.time() - t0, 2),
        "calibration": calibs,
        "pillar1": {
            "runs": {
                "heavy_near_0": f_h_n0, "heavy_near_p6": f_h_np6, "heavy_near_m6": f_h_nm6,
                "heavy_far_0": f_h_f0, "heavy_far_p6": f_h_fp6,
                "heavy_dip_near_p": f_h_dnp, "heavy_dip_near_m": f_h_dnm, "heavy_dip_far_p": f_h_dfp,
                "med_near_0": f_m_n0, "med_near_p6": f_m_np6, "med_dip_near_p": f_m_dnp,
                "heavy_sky_only": f_h_sk0, "heavy_sky_cloak": f_h_skc, "heavy_sky_over": f_h_sko,
            },
            "summary": {
                "dy_paired_near": float(dy_h_near), "P_paired_near": float(P_h_near),
                "dy_paired_warm": float(dy_h_warm),
                "dy_paired_far": float(dy_h_far), "P_paired_far": float(P_h_far),
                "dy_near_over_far": float(dy_h_near / dy_h_far) if dy_h_far > 0 else None,
                "P_near_over_far": float(P_h_near / P_h_far) if P_h_far > 0 else None,
                "dy_dip_near_p": float(f_h_dnp["dy"]), "dy_dip_near_m": float(f_h_dnm["dy"]),
                "dy_dip_far_p": float(f_h_dfp["dy"]),
                "dip_sym_err": float(abs(f_h_dnp["dy"] + f_h_dnm["dy"]) / max(0.5 * (abs(f_h_dnp["dy"]) + abs(f_h_dnm["dy"])), 1e-30)),
                "dip_near_over_far": float(f_h_dnp["dy"] / f_h_dfp["dy"]) if f_h_dfp["dy"] > 0 else None,
                "dy_med_near": float(dy_m_near), "dy_med_dip": float(f_m_dnp["dy"]),
                "dy_med_over_heavy_anti": float(dy_m_near / dy_h_near) if dy_h_near > 0 else None,
                "dy_sky_only": float(dy_h_sk0), "dy_sky_cloak": float(dy_h_skc), "dy_sky_over": float(dy_h_sko),
                "sky_cloak_supp_pct": float(100.0 * (1.0 - abs(dy_h_skc) / abs(dy_h_sk0))) if dy_h_sk0 < 0 else None,
                "thermal_concavity_ratio": float(abs(G_core_nm6) / G_core_n6) if G_core_n6 > 0 else None,
                "max_norm_err": max(r["max_ne"] for r in all_free),
                "all_B_preserved": all(r["B0"] == -1 and r["Be"] == -1 for r in all_free),
            },
        },
        "pillar2": {
            "runs": {
                "anti": c_anti, "anti_half_dt": c_anti_hdt, "bowl": c_bowl,
                "dipole_pos": c_dipp, "dipole_neg": c_dipm, "frozen_K": c_frz,
                "grown_ness_lp": c_grown,
            },
            "summary": {
                "dt_conv_ratio": float(c_anti["max_dH_rel"] / max(c_anti_hdt["max_dH_rel"], 1e-30)),
                "dipole_mirror_err": float(
                    max(
                        abs(c_dipp["dy"] + c_dipm["dy"]) / max(abs(c_dipp["dy"]), 1e-30),
                        abs(c_dipp["Ps_sp"] + c_dipm["Ps_sp"]) / max(abs(c_dipp["Ps_sp"]), 1e-30),
                        abs(c_dipp["PK_sp"] + c_dipm["PK_sp"]) / max(abs(c_dipp["PK_sp"]), 1e-30),
                    )
                ),
                "max_norm_err": max(r["max_ne"] for r in all_closed),
                "all_B_preserved": all(r["B0"] == -1 and r["Be"] == -1 for r in all_closed),
            },
        },
        "pillar3": {
            "arms": {
                "near_00": _strip(near_00), "near_p6": _strip(near_p6),
                "near_p12": _strip(near_p12), "near_m6": _strip(near_m6),
                "far_00": _strip(far_00), "far_p6": _strip(far_p6), "far_p12": _strip(far_p12),
                "sky_only": _strip(sky_only), "sky_cloak": _strip(sky_cloak), "sky_over": _strip(sky_over),
            },
            "summary": {
                "G_core_n6": float(G_core_n6), "G_ext_n6": float(G_ext_n6),
                "G_core_n12": float(G_core_n12), "G_core_nm6": float(G_core_nm6),
                "G_core_f6": float(G_core_f6), "G_ext_f6": float(G_ext_f6), "G_core_f12": float(G_core_f12),
                "G_core_ff_n6": float(G_core_ff_n6),
                "G_core_ff_f6": float(G_core_ff_f6),
                "live_over_ff_n6": float(G_core_n6 / G_core_ff_n6) if G_core_ff_n6 > 0 else None,
                "live_over_ff_f6": float(G_core_f6 / G_core_ff_f6) if G_core_ff_f6 > 0 else None,
                "J_Q_n0": float(Jn0),
                "J_Q_n6": float(Jn6), "J_Q_n12": float(Jn12), "J_Q_nm6": float(Jnm6),
                "J_Q_f0": float(Jf0),
                "J_Q_f6": float(Jf6), "J_Q_f12": float(Jf12),
                "J_Q_cv_n6": float(Jn6_cv), "J_Q_cv_n12": float(Jn12_cv), "J_Q_cv_nm6": float(Jnm6_cv),
                "J_Q_cv_f6": float(Jf6_cv), "J_Q_cv_f12": float(Jf12_cv),
                "J_Q_ratio_n": float(Jn12_cv / Jn6_cv) if Jn6_cv > 0 else None,
                "J_Q_ratio_f": float(Jf12_cv / Jf6_cv) if Jf6_cv > 0 else None,
                "J_Q_ratio_n_raw": float(Jn12 / Jn6) if Jn6 > 0 else None,
                "J_Q_ratio_f_raw": float(Jf12 / Jf6) if Jf6 > 0 else None,
                "P_rev_n6": float(Pn6), "P_rev_n12": float(near_p12["P_rev_cyc"]),
                "P_rev_f6": float(Pf6), "P_rev_f12": float(far_p12["P_rev_cyc"]),
                "P_rev_cv_n6": float(Pn6_cv), "P_rev_cv_n12": float(Pn12_cv),
                "P_rev_cv_f6": float(Pf6_cv), "P_rev_cv_f12": float(Pf12_cv),
                "P_rev_ratio_n": float(Pn12_cv / Pn6_cv) if Pn6_cv > 0 else None,
                "P_rev_ratio_f": float(Pf12_cv / Pf6_cv) if Pf6_cv > 0 else None,
                "Sigma_n6": float(near_p6["stage3b"]["Sigma_flow_cyc"]),
                "Sigma_nm6": float(near_m6["stage3b"]["Sigma_flow_cyc"]),
                "rho_n6": float(rho_n6) if rho_n6 is not None else None,
                "rho_f6": float(rho_f6) if rho_f6 is not None else None,
                "rho_n6_raw": float(rho_n6_raw) if rho_n6_raw is not None else None,
                "rho_f6_raw": float(rho_f6_raw) if rho_f6_raw is not None else None,
                "L_core_n": float(L_core_n) if L_core_n is not None else None,
                "L_core_f": float(L_core_f) if L_core_f is not None else None,
                "L_core_near_over_far": float(L_core_ratio) if L_core_ratio is not None else None,
                "L_dy_near_over_far": float(L_dy_ratio) if L_dy_ratio is not None else None,
                "proto_dy2_over_Prev_cv_ratio": float(proto_bench_cv_ratio) if proto_bench_cv_ratio is not None else None,
                "proto_dy2_over_Prev_raw_ratio": float(proto_bench_raw_ratio) if proto_bench_raw_ratio is not None else None,
                "sky_cloak_J_Q": float(sky_cloak["stage3b"]["J_Q_cyc"]),
                "sky_cloak_J_Q_cv": float(Jskc_cv),
                "sky_cloak_Sigma": float(sky_cloak["stage3b"]["Sigma_flow_cyc"]),
                "sky_cloak_P_rev": float(sky_cloak["P_rev_cyc"]),
                "sky_cloak_P_rev_cv": float(Pskc_cv),
                "G_ext_sky_only": float(sky_only["ext_minus_rem"] - near_00["ext_minus_rem"]),
                "G_ext_sky_cloak": float(sky_cloak["ext_minus_rem"] - near_00["ext_minus_rem"]),
                "min_K_all": min(r["stage3a"]["min_K"] for r in all_ness),
                "max_fl_sweep_err": max(
                    max(r["stage3b"]["max_fl_sweep_err"] for r in [near_00, near_p6, near_p12, near_m6, far_00, far_p6, far_p12, sky_cloak]),
                    max(r["uniform_bench"]["max_fl_sweep_err"] for r in [near_00, near_p6, near_p12, far_00, far_p6, far_p12]),
                ),
                "max_clausius_err": max(
                    max(r["stage3b"]["clausius_err"] for r in [near_00, near_p6, near_p12, near_m6, far_00, far_p6, far_p12, sky_cloak]),
                    max(r["uniform_bench"]["clausius_err"] for r in [near_00, near_p6, near_p12, far_00, far_p6, far_p12]),
                ),
                "max_q_norm_err": max(
                    max(r["stage3a"]["max_q_norm_err"] for r in all_ness),
                    max(r["stage3b"]["max_q_norm_err"] for r in [near_00, near_p6, near_p12, near_m6, far_00, far_p6, far_p12, sky_cloak]),
                    max(r["uniform_bench"]["max_q_norm_err"] for r in [near_00, near_p6, near_p12, far_00, far_p6, far_p12]),
                ),
            },
        },
    }


def _worker_block(args: tuple[int, dict[str, int], dict[str, Any], dict[str, Any], dict[str, Any], str, str]) -> tuple[int, float]:
    bid, stages, sky_h, sky_m, prov, mode, out_dir_s = args
    bdir = Path(out_dir_s) / "blocks"
    bpath = bdir / f"block_{bid:02d}.json"
    if bpath.exists():
        old = json.loads(bpath.read_text(encoding="utf-8"))
        if (
            old.get("pre_run_bundle_sha256") != prov["pre_run_bundle_sha256"]
            or old.get("git_head") != prov["git_head"]
            or old.get("mode") != mode
            or old.get("stages") != stages
        ):
            raise RuntimeError(f"Refusing to resume block {bid}: provenance/mode/stage mismatch!")
        return bid, float(old.get("wall_seconds", 0.0))
    res = run_one_block(bid, stages, sky_h, sky_m, prov, mode)
    _write_json_strict(bpath, res)
    return bid, float(res["wall_seconds"])


# ---------------------------------------------------------------------------
# Decoupled Gates, Holm-Bonferroni Scorer & Auditor
# ---------------------------------------------------------------------------
def _exact_sign_p(k: int, n: int) -> float:
    return float(sum(math.comb(n, i) for i in range(k, n + 1)) / (2 ** n))


def _holm_adjust(raw_ps: list[float]) -> list[float]:
    m = len(raw_ps)
    order = sorted(range(m), key=lambda i: raw_ps[i])
    adj = [0.0] * m
    prev = 0.0
    for rank, idx in enumerate(order):
        val = min(1.0, max(prev, raw_ps[idx] * (m - rank)))
        adj[idx] = val
        prev = val
    return adj


# Two-sided 95% Student-t critical values by df = n - 1
_T_CRIT_95 = {
    1: 12.7062047364, 2: 4.3026527299, 3: 3.1824463053, 4: 2.7764451052,
    5: 2.5705818366, 6: 2.4469118488, 7: 2.3646242510, 8: 2.3060041350,
    9: 2.2621571627, 10: 2.2281388520, 11: 2.2009851601, 12: 2.1788128297,
    13: 2.1603686565, 14: 2.1447866879, 15: 2.1314495456, 16: 2.1199052992,
}


def _stats(vals: list[float | None]) -> dict[str, float] | None:
    clean = [float(v) for v in vals if v is not None and math.isfinite(float(v))]
    if not clean:
        return None
    a = np.array(clean, dtype=np.float64)
    m = float(np.mean(a))
    sd = float(np.std(a, ddof=1)) if len(clean) > 1 else 0.0
    se = sd / math.sqrt(len(clean)) if len(clean) > 1 else 0.0
    t_crit = _T_CRIT_95.get(len(clean) - 1, 1.9599639845) if len(clean) > 1 else 0.0
    return {
        "n": len(clean),
        "mean": m,
        "sd": sd,
        "se": se,
        "ci95_lo": m - t_crit * se,
        "ci95_hi": m + t_crit * se,
        "min": float(np.min(a)),
        "max": float(np.max(a)),
    }


def evaluate_and_audit(
    out_dir: Path,
    require_clean_git: bool = False,
) -> dict[str, Any]:
    det_path = out_dir / "deterministic.json"
    bdir = out_dir / "blocks"
    det = json.loads(det_path.read_text(encoding="utf-8"))
    block_files = sorted(bdir.glob("block_*.json"))
    if not block_files:
        raise RuntimeError(f"No block files found in {bdir}")
    blocks = [json.loads(p.read_text(encoding="utf-8")) for p in block_files]
    n = len(blocks)
    mode = blocks[0]["mode"]
    expected_n = 16 if mode == "confirmatory" else 2
    expected_stages = STAGES_CONF if mode == "confirmatory" else STAGES_REH

    # Check sidecars
    sidecars_ok = True
    for p in [det_path] + block_files:
        sc = p.parent / f"{p.name}.sha256"
        if not sc.exists():
            sidecars_ok = False
        else:
            want = sc.read_text(encoding="utf-8").strip().split()[0]
            if want != _sha256_file(p):
                sidecars_ok = False

    # Check current Git cleanliness if requested (note: allow audit against archived provenance too!)
    cur_head, cur_dirty = _git_info()
    prov = det["provenance"]
    clean_git_ok = (not cur_dirty) and (not prov["git_dirty"]) if require_clean_git else True

    zero_host = ("/Users/" not in det_path.read_text(encoding="utf-8")) and all(
        "/Users/" not in p.read_text(encoding="utf-8") for p in block_files
    )

    # Wood (1994) G0 check
    wood_ok = all(
        r["z_err"] < 4.5 and r["m2_abs_err"] < 0.01 and r["max_orth_mean"] < 0.015
        and r["max_orth_var_err"] < 0.015 and r["max_orth_cov"] < 0.015 and r["max_norm_err"] < 1e-13
        for r in det["wood_s3_verification"]
    )
    sky_init_ok = (
        det["skyrmion_heavy"]["max_proj_grad"] < 2e-6
        and all(b == -1 for b in det["skyrmion_heavy"]["B_t1_diags"] + det["skyrmion_heavy"]["B_t2_diags"])
        and det["skyrmion_med"]["max_proj_grad"] < 2e-6
        and all(b == -1 for b in det["skyrmion_med"]["B_t1_diags"] + det["skyrmion_med"]["B_t2_diags"])
    )
    p1c = det["p1_controls"]
    p2c = det["p2_controls"]
    tw = p1c["traveling_wave"]

    # Complete deterministic trajectory collection for G0 norm & topology enforcement (Astra P1.5)
    det_trajs = [
        p1c["flat_heavy"], p1c["flat_med"], p1c["anti_liv"], p1c["bowl_liv"],
        p1c["anti_frz"], p1c["bowl_frz"],
        p1c["weak_ramp"]["runs"]["heavy_pos"], p1c["weak_ramp"]["runs"]["heavy_neg"],
        p1c["weak_ramp"]["runs"]["med_pos"], p1c["weak_ramp"]["runs"]["med_neg"],
        tw["fwd"], tw["fwd_half_dt"], tw["static"], tw["bwd"],
        p2c["base_dip"], p2c["shift6_dip"],
        *p2c["kappa_sensitivity"].values(),
    ]

    # G0_global
    g0_checks = {
        "exact_block_ids": [b["block_id"] for b in blocks] == list(range(1, expected_n + 1)),
        "exact_namespace_and_stages": all(
            b["namespace"] == f"0x{se.CB11_NS:08X}" and b["stages"] == expected_stages for b in blocks
        ),
        "block_provenance_bound": all(
            b["pre_run_bundle_sha256"] == prov["pre_run_bundle_sha256"] and b["git_head"] == prov["git_head"]
            for b in blocks
        ),
        "all_finite": _all_finite(det) and all(_all_finite(b) for b in blocks),
        "zero_host_paths": zero_host,
        "sidecars_ok": sidecars_ok,
        "clean_git_if_required": clean_git_ok,
        "lean_companion_ok": bool(prov["lean_companion"]["ok"]),
        "wood_sampler_ok": wood_ok,
        "skyrmion_init_ok": sky_init_ok,
        "s3_norm_ok": (
            all(r["max_ne"] < 1e-12 for r in det_trajs)
            and p2c["spatial_refinement"]["L32_max_ne"] < 1e-12
            and all(
                b["pillar1"]["summary"]["max_norm_err"] < 1e-12
                and b["pillar2"]["summary"]["max_norm_err"] < 1e-12
                and b["pillar3"]["summary"]["max_q_norm_err"] < 1e-12
                for b in blocks
            )
        ),
        "topology_B_minus1_everywhere": (
            all(r["B0"] == -1 and r["Be"] == -1 for r in det_trajs)
            and p2c["spatial_refinement"]["L32_B0"] == -1
            and p2c["spatial_refinement"]["L32_B_end"] == -1
            and all(b["pillar1"]["summary"]["all_B_preserved"] and b["pillar2"]["summary"]["all_B_preserved"] for b in blocks)
        ),
    }
    g0_pass = all(g0_checks.values())

    # G1_free_surfing
    wr = p1c["weak_ramp"]
    g1_checks = {
        "flat_nulls_motionless": (
            abs(p1c["flat_heavy"]["dy"]) < 1e-4 and p1c["flat_heavy"]["dH_rel"] < 1e-11
            and abs(p1c["flat_med"]["dy"]) < 1e-4 and p1c["flat_med"]["dH_rel"] < 1e-11
        ),
        "paired_living_inertia_did_pos": p1c["did_inertia"] > 0.010,
        "weak_ramp_analytical_ok": (
            wr["heavy_rel_err"] < 0.10 and wr["med_rel_err"] < 0.10 and wr["ratio_rel_err"] < 0.05
        ),
        "traveling_wave_work_and_surfing_ok": (
            tw["work_conv_ratio"] >= 3.5
            and tw["fwd"]["dy"] > tw["static"]["dy"] > tw["bwd"]["dy"]
            and tw["fwd"]["P_end"] > tw["static"]["P_end"] > tw["bwd"]["P_end"]
            and tw["fwd"]["T_kin"] > tw["static"]["T_kin"] > tw["bwd"]["T_kin"]
            and tw["static"]["P_end"] < tw["static"]["P_T21"]
        ),
        "collapse_free_living_fields": all(b["pillar3"]["summary"]["min_K_all"] > 0.40 for b in blocks),
    }
    g1_pass = all(g1_checks.values())

    # G2_closed_recoil
    g2_checks = {
        "init_zero_momentum": abs(p2c["init_P_sky_0"]) < 1e-12 and abs(p2c["init_P_K_0"]) < 1e-12,
        "integer_shift_equivariance": p2c["shift6_equivariance_err"] < 1e-11,
        "spatial_refinement_L32_beats_L24": (
            p2c["spatial_refinement"]["L32_sky_grad"] < 2e-6
            and p2c["spatial_refinement"]["L32_spec_rel_res"] < p2c["spatial_refinement"]["L24_spec_rel_res"]
        ),
        "kappa_sensitivity_all_close": all(
            v["spec_closure_gain"] > 1000.0 and v["Be"] == -1 for v in p2c["kappa_sensitivity"].values()
        ),
    }
    g2_pass = all(g2_checks.values())

    # G3_noneq_heat_engine (Astra R1 P0.1: gate PAIRED equilibrium-subtracted half-window stationarity across all key arms!)
    def _sym_drift(h1: float, h2: float) -> float:
        return abs(h2 - h1) / max(0.5 * (abs(h1) + abs(h2)), 1e-12)

    def _paired_drift(arm: str, ref: str, field: str) -> float:
        h1 = float(np.mean([b["pillar3"]["arms"][arm][f"{field}_h1"] - b["pillar3"]["arms"][ref][f"{field}_h1"] for b in blocks]))
        h2 = float(np.mean([b["pillar3"]["arms"][arm][f"{field}_h2"] - b["pillar3"]["arms"][ref][f"{field}_h2"] for b in blocks]))
        return _sym_drift(h1, h2)

    mean_jq_n0 = float(np.mean([b["pillar3"]["summary"]["J_Q_n0"] for b in blocks]))
    mean_jq_f0 = float(np.mean([b["pillar3"]["summary"]["J_Q_f0"] for b in blocks]))
    mean_dE_n6 = float(np.mean([b["pillar3"]["arms"]["near_p6"]["stage3b"]["dE_prod_cyc"] for b in blocks]))
    mean_dE_f6 = float(np.mean([b["pillar3"]["arms"]["far_p6"]["stage3b"]["dE_prod_cyc"] for b in blocks]))
    mean_dE_cv_n6 = float(np.mean([
        b["pillar3"]["arms"]["near_p6"]["stage3b"]["dE_prod_cyc"] - b["pillar3"]["arms"]["near_00"]["stage3b"]["dE_prod_cyc"]
        for b in blocks
    ]))
    mean_dE_cv_f6 = float(np.mean([
        b["pillar3"]["arms"]["far_p6"]["stage3b"]["dE_prod_cyc"] - b["pillar3"]["arms"]["far_00"]["stage3b"]["dE_prod_cyc"]
        for b in blocks
    ]))
    jq_cv_h1 = float(np.mean([
        b["pillar3"]["arms"]["near_p6"]["stage3b"]["J_Q_h1"] - b["pillar3"]["arms"]["near_00"]["stage3b"]["J_Q_h1"]
        for b in blocks
    ]))
    jq_cv_h2 = float(np.mean([
        b["pillar3"]["arms"]["near_p6"]["stage3b"]["J_Q_h2"] - b["pillar3"]["arms"]["near_00"]["stage3b"]["J_Q_h2"]
        for b in blocks
    ]))
    drift_gc_np6 = _paired_drift("near_p6", "near_00", "core_minus_rem")
    drift_gc_nm6 = _paired_drift("near_m6", "near_00", "core_minus_rem")
    drift_ge_np6 = _paired_drift("near_p6", "near_00", "ext_minus_rem")
    drift_gc_fp6 = _paired_drift("far_p6", "far_00", "core_minus_rem")
    drift_ge_sk0 = _paired_drift("sky_only", "near_00", "ext_minus_rem")
    drift_ge_skc = _paired_drift("sky_cloak", "near_00", "ext_minus_rem")
    drift_jq_cv = _sym_drift(jq_cv_h1, jq_cv_h2)

    # Preregistered empirical equilibrium-null & bulk-energy tolerances scaling with 1/sqrt(n):
    # null_bound = 0.35/sqrt(n) (0.247 at n=2, 0.0875 at n=16); dE_bound = 0.60/sqrt(n) (0.424 at n=2, 0.150 at n=16).
    null_bound = 0.35 / math.sqrt(float(n))
    dE_bound = 0.60 / math.sqrt(float(n))
    g3_checks = {
        "per_sweep_first_law_ok": all(b["pillar3"]["summary"]["max_fl_sweep_err"] < 1e-7 for b in blocks),
        "clausius_rearrangement_exact": all(b["pillar3"]["summary"]["max_clausius_err"] < 1e-10 for b in blocks),
        "equilibrium_null_zero_current": abs(mean_jq_n0) < null_bound and abs(mean_jq_f0) < null_bound,
        "paired_ness_stationarity_ok": (
            drift_gc_np6 < 0.08 and drift_gc_nm6 < 0.08 and drift_ge_np6 < 0.15
            and drift_gc_fp6 < 0.08 and drift_ge_sk0 < 0.08 and drift_ge_skc < 0.08
        ),
        "calorimetry_current_and_energy_stationarity_ok": (
            drift_jq_cv < 0.15
            and abs(mean_dE_n6) < dE_bound and abs(mean_dE_f6) < dE_bound
            and abs(mean_dE_cv_n6) < 0.05 and abs(mean_dE_cv_f6) < 0.05
        ),
        "collapse_free": all(b["pillar3"]["summary"]["min_K_all"] > 0.40 for b in blocks),
    }
    g3_stationarity_diag = {
        "drift_G_core_n6": drift_gc_np6, "drift_G_core_nm6": drift_gc_nm6,
        "drift_G_ext_n6": drift_ge_np6, "drift_G_core_f6": drift_gc_fp6,
        "drift_G_ext_sky_only": drift_ge_sk0, "drift_G_ext_sky_cloak": drift_ge_skc,
        "drift_J_Q_cv_n6": drift_jq_cv,
        "mean_dE_prod_cyc_n6": mean_dE_n6, "mean_dE_prod_cyc_f6": mean_dE_f6,
        "mean_dE_cv_n6": mean_dE_cv_n6, "mean_dE_cv_f6": mean_dE_cv_f6,
        "dE_bound": dE_bound,
        "mean_J_Q_n0": mean_jq_n0, "mean_J_Q_f0": mean_jq_f0, "null_bound": null_bound,
    }
    g3_pass = all(g3_checks.values())

    # Evaluate 15 hypotheses (3 decoupled families of m = 5, Holm alpha = 0.05; rehearsal requires k==n)
    def _eval_family(specs: list[tuple[str, list[bool]]], gate_ok: bool) -> dict[str, Any]:
        raw_ps = [_exact_sign_p(sum(flags), n) for _, flags in specs]
        adj_ps = _holm_adjust(raw_ps)
        hyps = {}
        for i, (hname, flags) in enumerate(specs):
            k = sum(flags)
            passed = (k == n) if mode == "rehearsal" else (adj_ps[i] < 0.05)
            hyps[hname] = {"k_pass": k, "n": n, "p_raw": raw_ps[i], "p_holm": adj_ps[i], "passed": passed}
        all_h = all(v["passed"] for v in hyps.values())
        return {
            "gate_ok": bool(g0_pass and gate_ok),
            "all_hypotheses_pass": all_h,
            "verdict": "PASS" if (g0_pass and gate_ok and all_h) else "FAIL",
            "hypotheses": hyps,
        }

    # Pillar 1 family
    p1_specs = [
        ("H1a_ness_antibowl_repulsion", [
            b["pillar1"]["summary"]["dy_paired_near"] > 0.15
            and b["pillar1"]["summary"]["P_paired_near"] > 3.0
            and b["pillar1"]["summary"]["dy_paired_warm"] < -0.15
            for b in blocks
        ]),
        ("H1b_living_near_over_far_repulsion", [
            (b["pillar1"]["summary"]["dy_near_over_far"] is not None and b["pillar1"]["summary"]["dy_near_over_far"] > 2.2)
            and (b["pillar1"]["summary"]["P_near_over_far"] is not None and b["pillar1"]["summary"]["P_near_over_far"] > 2.2)
            for b in blocks
        ]),
        ("H1c_living_dipole_bidirectional_surfing", [
            b["pillar1"]["summary"]["dy_dip_near_p"] > 0.25
            and b["pillar1"]["summary"]["dy_dip_near_m"] < -0.25
            and b["pillar1"]["summary"]["dip_sym_err"] < 0.25
            and (b["pillar1"]["summary"]["dip_near_over_far"] is not None and b["pillar1"]["summary"]["dip_near_over_far"] > 2.2)
            for b in blocks
        ]),
        ("H1d_two_mass_common_repulsion", [
            b["pillar1"]["summary"]["dy_paired_near"] > 0.15
            and b["pillar1"]["summary"]["dy_med_near"] > 0.15
            and b["pillar1"]["summary"]["dy_dip_near_p"] > 0.25
            and b["pillar1"]["summary"]["dy_med_dip"] > 0.25
            and (b["pillar1"]["summary"]["dy_med_over_heavy_anti"] is not None
                 and 0.80 <= b["pillar1"]["summary"]["dy_med_over_heavy_anti"] <= 1.30)
            for b in blocks
        ]),
        ("H1e_thermal_concavity_and_ness_cloak_flip", [
            (b["pillar1"]["summary"]["thermal_concavity_ratio"] is not None and b["pillar1"]["summary"]["thermal_concavity_ratio"] > 1.0)
            and b["pillar1"]["summary"]["dy_sky_only"] < -0.05
            and abs(b["pillar1"]["summary"]["dy_sky_cloak"]) < 0.55 * abs(b["pillar1"]["summary"]["dy_sky_only"])
            and b["pillar1"]["summary"]["dy_sky_over"] > 0.05
            for b in blocks
        ]),
    ]

    # Pillar 2 family
    p2_specs = [
        ("H2a_closed_antibowl_recoil_closure", [
            b["pillar2"]["runs"]["anti"]["dy"] > 0.05
            and b["pillar2"]["runs"]["anti"]["Ps_sp"] > 1.5
            and b["pillar2"]["runs"]["anti"]["PK_sp"] < -1.5
            and b["pillar2"]["runs"]["anti"]["spec_closure_gain"] > 10000.0
            for b in blocks
        ]),
        ("H2b_closed_bowl_and_dipole_mirror", [
            b["pillar2"]["runs"]["bowl"]["dy"] < -0.05
            and b["pillar2"]["runs"]["bowl"]["Ps_sp"] < -1.5
            and b["pillar2"]["runs"]["bowl"]["PK_sp"] > 1.5
            and b["pillar2"]["runs"]["bowl"]["spec_closure_gain"] > 10000.0
            and b["pillar2"]["runs"]["dipole_pos"]["Ps_sp"] > 1.5
            and b["pillar2"]["runs"]["dipole_pos"]["PK_sp"] < -1.5
            and b["pillar2"]["runs"]["dipole_pos"]["spec_closure_gain"] > 10000.0
            and b["pillar2"]["runs"]["dipole_neg"]["Ps_sp"] < -1.5
            and b["pillar2"]["runs"]["dipole_neg"]["PK_sp"] > 1.5
            and b["pillar2"]["runs"]["dipole_neg"]["spec_closure_gain"] > 10000.0
            and b["pillar2"]["summary"]["dipole_mirror_err"] < 1e-3
            for b in blocks
        ]),
        ("H2c_frozen_K_support_killswitch", [
            b["pillar2"]["runs"]["frozen_K"]["Ps_sp"] > 1.2
            and abs(b["pillar2"]["runs"]["frozen_K"]["PK_sp"]) < 1e-14
            and 0.999 <= b["pillar2"]["runs"]["frozen_K"]["spec_closure_gain"] <= 1.001
            for b in blocks
        ]),
        ("H2d_grown_ness_antibowl_closed_recoil", [
            b["pillar2"]["runs"]["grown_ness_lp"]["dy"] > 0.04
            and b["pillar2"]["runs"]["grown_ness_lp"]["Ps_sp"] > 1.2
            and b["pillar2"]["runs"]["grown_ness_lp"]["PK_sp"] < -1.2
            and b["pillar2"]["runs"]["grown_ness_lp"]["spec_closure_gain"] > 5000.0
            and b["pillar2"]["runs"]["grown_ness_lp"]["max_dH_rel"] < 1e-5
            for b in blocks
        ]),
        ("H2e_symplectic_dt2_and_topology", [
            3.85 <= b["pillar2"]["summary"]["dt_conv_ratio"] <= 4.15
            and b["pillar2"]["runs"]["anti"]["max_dH_rel"] < 1e-5
            and b["pillar2"]["summary"]["all_B_preserved"]
            for b in blocks
        ]),
    ]

    # Pillar 3 family
    p3_specs = [
        ("H3a_second_law_both_polarities", [
            b["pillar3"]["summary"]["J_Q_n6"] > 0.0
            and b["pillar3"]["summary"]["J_Q_cv_n6"] > 0.05
            and b["pillar3"]["summary"]["Sigma_n6"] > 0.0
            and b["pillar3"]["summary"]["P_rev_n6"] > 0.0
            and b["pillar3"]["summary"]["J_Q_nm6"] < 0.0
            and b["pillar3"]["summary"]["J_Q_cv_nm6"] < -0.05
            and b["pillar3"]["summary"]["Sigma_nm6"] > 0.0
            for b in blocks
        ]),
        ("H3b_linear_current_and_quadratic_benchmark", [
            (b["pillar3"]["summary"]["J_Q_ratio_n"] is not None and 1.75 <= b["pillar3"]["summary"]["J_Q_ratio_n"] <= 2.25)
            and (b["pillar3"]["summary"]["J_Q_ratio_f"] is not None and 1.75 <= b["pillar3"]["summary"]["J_Q_ratio_f"] <= 2.25)
            and (b["pillar3"]["summary"]["P_rev_ratio_n"] is not None and 3.50 <= b["pillar3"]["summary"]["P_rev_ratio_n"] <= 4.50)
            and (b["pillar3"]["summary"]["P_rev_ratio_f"] is not None and 3.50 <= b["pillar3"]["summary"]["P_rev_ratio_f"] <= 4.50)
            for b in blocks
        ]),
        ("H3c_disjoint_exterior_shell_and_feedforward_causal", [
            b["pillar3"]["summary"]["G_ext_n6"] > 0.0002
            and (b["pillar3"]["summary"]["live_over_ff_n6"] is not None and b["pillar3"]["summary"]["live_over_ff_n6"] > 1.30)
            and (b["pillar3"]["summary"]["live_over_ff_f6"] is not None
                 and b["pillar3"]["summary"]["live_over_ff_n6"] > b["pillar3"]["summary"]["live_over_ff_f6"])
            for b in blocks
        ]),
        ("H3d_transport_normalized_living_leverage", [
            (b["pillar3"]["summary"]["L_core_near_over_far"] is not None and b["pillar3"]["summary"]["L_core_near_over_far"] > 5.0)
            and (b["pillar3"]["summary"]["L_dy_near_over_far"] is not None and b["pillar3"]["summary"]["L_dy_near_over_far"] > 5.0)
            for b in blocks
        ]),
        ("H3e_ness_cloaked_skyrmion_calorimetry", [
            b["pillar3"]["summary"]["sky_cloak_J_Q"] > 0.0
            and b["pillar3"]["summary"]["sky_cloak_J_Q_cv"] > 0.02
            and b["pillar3"]["summary"]["sky_cloak_Sigma"] > 0.0
            and b["pillar3"]["summary"]["sky_cloak_P_rev"] > 0.0
            and b["pillar3"]["summary"]["G_ext_sky_cloak"] > b["pillar3"]["summary"]["G_ext_sky_only"]
            for b in blocks
        ]),
    ]

    v1 = _eval_family(p1_specs, g1_pass)
    v2 = _eval_family(p2_specs, g2_pass)
    v3 = _eval_family(p3_specs, g3_pass)
    overall = "PASS" if (v1["verdict"] == "PASS" and v2["verdict"] == "PASS" and v3["verdict"] == "PASS") else "FAIL"

    # Aggregates
    agg = {
        "pillar1": {
            k: _stats([b["pillar1"]["summary"][k] for b in blocks])
            for k in [
                "dy_paired_near", "P_paired_near", "dy_paired_warm", "dy_paired_far",
                "dy_near_over_far", "P_near_over_far", "dy_dip_near_p", "dy_dip_near_m",
                "dip_sym_err", "dip_near_over_far", "dy_med_near", "dy_med_over_heavy_anti",
                "dy_sky_only", "dy_sky_cloak", "dy_sky_over", "sky_cloak_supp_pct", "thermal_concavity_ratio",
            ]
        },
        "pillar2": {
            "anti_dy": _stats([b["pillar2"]["runs"]["anti"]["dy"] for b in blocks]),
            "anti_Ps_sp": _stats([b["pillar2"]["runs"]["anti"]["Ps_sp"] for b in blocks]),
            "anti_PK_sp": _stats([b["pillar2"]["runs"]["anti"]["PK_sp"] for b in blocks]),
            "anti_closure_gain": _stats([b["pillar2"]["runs"]["anti"]["spec_closure_gain"] for b in blocks]),
            "anti_fd_max_Ptot": _stats([b["pillar2"]["runs"]["anti"]["max_Ptot_fd"] for b in blocks]),
            "dipole_closure_gain": _stats([b["pillar2"]["runs"]["dipole_pos"]["spec_closure_gain"] for b in blocks]),
            "dipole_mirror_err": _stats([b["pillar2"]["summary"]["dipole_mirror_err"] for b in blocks]),
            "frozen_closure_gain": _stats([b["pillar2"]["runs"]["frozen_K"]["spec_closure_gain"] for b in blocks]),
            "grown_ness_dy": _stats([b["pillar2"]["runs"]["grown_ness_lp"]["dy"] for b in blocks]),
            "grown_ness_closure_gain": _stats([b["pillar2"]["runs"]["grown_ness_lp"]["spec_closure_gain"] for b in blocks]),
            "dt_conv_ratio": _stats([b["pillar2"]["summary"]["dt_conv_ratio"] for b in blocks]),
            "anti_max_dH_rel": _stats([b["pillar2"]["runs"]["anti"]["max_dH_rel"] for b in blocks]),
        },
        "pillar3": {
            k: _stats([b["pillar3"]["summary"][k] for b in blocks])
            for k in [
                "G_core_n6", "G_ext_n6", "G_core_n12", "G_core_nm6", "G_core_f6", "G_ext_f6",
                "G_core_ff_n6", "G_core_ff_f6", "live_over_ff_n6", "live_over_ff_f6",
                "J_Q_n0", "J_Q_n6", "J_Q_n12", "J_Q_nm6", "J_Q_f0", "J_Q_f6", "J_Q_f12",
                "J_Q_cv_n6", "J_Q_cv_n12", "J_Q_cv_nm6", "J_Q_cv_f6", "J_Q_cv_f12",
                "J_Q_ratio_n", "J_Q_ratio_f", "J_Q_ratio_n_raw", "J_Q_ratio_f_raw",
                "P_rev_n6", "P_rev_n12", "P_rev_f6", "P_rev_cv_n6", "P_rev_cv_n12", "P_rev_cv_f6",
                "P_rev_ratio_n", "P_rev_ratio_f",
                "Sigma_n6", "Sigma_nm6", "rho_n6", "rho_f6", "rho_n6_raw", "rho_f6_raw",
                "L_core_near_over_far", "L_dy_near_over_far",
                "proto_dy2_over_Prev_cv_ratio", "proto_dy2_over_Prev_raw_ratio",
                "sky_cloak_J_Q", "sky_cloak_J_Q_cv", "sky_cloak_Sigma", "sky_cloak_P_rev", "sky_cloak_P_rev_cv",
                "G_ext_sky_only", "G_ext_sky_cloak",
            ]
        },
        "stage3a_clr_exchange": {
            "near_00_W_K_ep": _stats([b["pillar3"]["arms"]["near_00"]["stage3a"]["W_K_ep"] for b in blocks]),
            "near_00_dU_clr_ep": _stats([b["pillar3"]["arms"]["near_00"]["stage3a"]["dU_clr_ep"] for b in blocks]),
            "near_00_dH_joint_ep": _stats([b["pillar3"]["arms"]["near_00"]["stage3a"]["dH_joint_clr_ep"] for b in blocks]),
            "near_p6_W_K_ep": _stats([b["pillar3"]["arms"]["near_p6"]["stage3a"]["W_K_ep"] for b in blocks]),
            "near_p6_dU_clr_ep": _stats([b["pillar3"]["arms"]["near_p6"]["stage3a"]["dU_clr_ep"] for b in blocks]),
            "near_p6_dH_joint_ep": _stats([b["pillar3"]["arms"]["near_p6"]["stage3a"]["dH_joint_clr_ep"] for b in blocks]),
        },
    }

    return {
        "experiment": "CB-011",
        "mode": mode,
        "n_blocks": n,
        "provenance": prov,
        "gates": {
            "G0_global": {"passed": g0_pass, "checks": g0_checks},
            "G1_free_surfing": {"passed": g1_pass, "checks": g1_checks},
            "G2_closed_recoil": {"passed": g2_pass, "checks": g2_checks},
            "G3_noneq_heat_engine": {"passed": g3_pass, "checks": g3_checks, "stationarity_diagnostics": g3_stationarity_diag},
        },
        "pillars": {
            "V1_free_knot_surfing": v1,
            "V2_closed_surfing_recoil": v2,
            "V3_noneq_heat_engine": v3,
        },
        "overall_verdict": overall,
        "aggregates": agg,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="CB-011 Study Driver & Auditor")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--rehearsal", action="store_true")
    g.add_argument("--confirmatory", action="store_true")
    g.add_argument("--audit-only", action="store_true")
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--out-dir", type=str, default=None)
    ap.add_argument("--require-clean-git", action="store_true")
    args = ap.parse_args()

    if args.audit_only:
        if not args.out_dir:
            raise SystemExit("--audit-only requires --out-dir")
        out_dir = Path(args.out_dir)
        if not out_dir.is_absolute():
            out_dir = BRIDGE_DIR / out_dir
        sum_path = out_dir / "summary.json"
        if not sum_path.exists():
            raise SystemExit(f"Missing {sum_path}")
        existing = json.loads(sum_path.read_text(encoding="utf-8"))
        recomp = evaluate_and_audit(out_dir, require_clean_git=args.require_clean_git)
        if args.require_clean_git and not recomp["gates"]["G0_global"]["checks"]["clean_git_if_required"]:
            raise SystemExit("AUDIT FAIL: coherence_bridge Git working tree is dirty (--require-clean-git)")
        # Verify exact summary recomputation and sidecar
        sc = out_dir / "summary.json.sha256"
        assert sc.exists() and sc.read_text(encoding="utf-8").strip().split()[0] == _sha256_file(sum_path), "summary.json sidecar mismatch!"
        assert json.dumps(existing, sort_keys=True, allow_nan=False) == json.dumps(recomp, sort_keys=True, allow_nan=False), "Recomputed summary.json mismatch!"
        g = recomp["gates"]
        p = recomp["pillars"]
        print(
            f"CB011_AUDIT_OK mode={recomp['mode']} n={recomp['n_blocks']} "
            f"G0={g['G0_global']['passed']} G1={g['G1_free_surfing']['passed']} "
            f"G2={g['G2_closed_recoil']['passed']} G3={g['G3_noneq_heat_engine']['passed']} "
            f"V1={p['V1_free_knot_surfing']['verdict']} V2={p['V2_closed_surfing_recoil']['verdict']} "
            f"V3={p['V3_noneq_heat_engine']['verdict']} OVERALL={recomp['overall_verdict']}"
        )
        return

    mode = "confirmatory" if args.confirmatory else "rehearsal"
    n_blocks = 16 if args.confirmatory else 2
    stages = STAGES_CONF if args.confirmatory else STAGES_REH
    out_dir = Path(args.out_dir) if args.out_dir else (BRIDGE_DIR / "receipts" / ("cb-011" if args.confirmatory else "cb-011-rehearsal"))
    if not out_dir.is_absolute():
        out_dir = BRIDGE_DIR / out_dir

    # Capture immutable pre-run provenance BEFORE creating any output files!
    prov = capture_pre_run_provenance()
    if args.require_clean_git and prov["git_dirty"]:
        raise SystemExit("REFUSED: coherence_bridge Git tree is dirty under --require-clean-git!")
    if not prov["lean_companion"]["ok"]:
        raise SystemExit(f"REFUSED: Lean 4 companion check failed: {prov['lean_companion']}")

    print(
        f"CB-011 starting ({mode}, N={n_blocks}, workers={args.workers}, "
        f"HEAD={prov['git_head'][:10]}, dirty={prov['git_dirty']}, bundle={prov['pre_run_bundle_sha256'][:12]})",
        flush=True,
    )
    t_all = time.time()

    build_dir = Path(tempfile.gettempdir()) / f"cb11_build_{se.C99_SHA256[:12]}"
    slib = se.compile_surf_engine(build_dir)
    ulib = su2e.compile_su2_engine(build_dir)

    det_payload, sky_h, sky_m = run_deterministic_suite(slib, ulib)
    det_payload["provenance"] = prov
    _write_json_strict(out_dir / "deterministic.json", det_payload)
    print(f"  [deterministic stage 99] done in {det_payload['wall_seconds']:.1f}s", flush=True)

    tasks = [(bid, stages, sky_h, sky_m, prov, mode, str(out_dir)) for bid in range(1, n_blocks + 1)]
    if args.workers <= 1:
        for t in tasks:
            bid, ws = _worker_block(t)
            print(f"  [block {bid:02d}/{n_blocks}] done in {ws:.1f}s", flush=True)
    else:
        with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as ex:
            futs = {ex.submit(_worker_block, t): t[0] for t in tasks}
            for f in concurrent.futures.as_completed(futs):
                bid, ws = f.result()
                print(f"  [block {bid:02d}/{n_blocks}] done in {ws:.1f}s", flush=True)

    summary = evaluate_and_audit(out_dir, require_clean_git=False)
    _write_json_strict(out_dir / "summary.json", summary)
    g = summary["gates"]
    p = summary["pillars"]
    print(
        f"CB-011 complete in {time.time() - t_all:.1f}s: "
        f"G0={g['G0_global']['passed']} G1={g['G1_free_surfing']['passed']} "
        f"G2={g['G2_closed_recoil']['passed']} G3={g['G3_noneq_heat_engine']['passed']} | "
        f"V1={p['V1_free_knot_surfing']['verdict']} V2={p['V2_closed_surfing_recoil']['verdict']} "
        f"V3={p['V3_noneq_heat_engine']['verdict']} | OVERALL={summary['overall_verdict']}",
        flush=True,
    )


if __name__ == "__main__":
    main()
