"""CB-012A Confirmatory Study Driver & Clean-Git Auditor:
Matched Zero-Drive Resolution of Living-Lattice Dipole Surfing Symmetry.

Usage:
  python3 experiments/physics/coherence_bridge/dipole_sym_study.py --rehearsal --workers 2
  python3 experiments/physics/coherence_bridge/dipole_sym_study.py --confirmatory --workers 8 --require-clean-git
  python3 experiments/physics/coherence_bridge/dipole_sym_study.py --audit-only --out-dir experiments/physics/coherence_bridge/receipts/cb-012a --require-clean-git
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

import numpy as np
from scipy import stats

BRIDGE_DIR = Path(__file__).resolve().parent
if str(BRIDGE_DIR) not in sys.path:
    sys.path.insert(0, str(BRIDGE_DIR))

import su2_controls as su2c
import su2_engine as su2e
import surf_engine as se
import surf_study as ss

# ---------------------------------------------------------------------------
# Locked CB-012A Constants & Fresh Disjoint Philox-4x32-10 Namespace
# ---------------------------------------------------------------------------
CB12A_NS = 0xCB12A000

L_BOX = ss.L_BOX                  # 24
T_NEAR = ss.T_NEAR                # 3.20
T_FAR = ss.T_FAR                  # 5.00
DELTA_BASE = ss.DELTA_BASE        # 0.06

SKY_HEAVY_E4 = ss.SKY_HEAVY_E4    # 24.0
SKY_HEAVY_M2 = ss.SKY_HEAVY_M2    # 0.14
SKY_HEAVY_R0 = ss.SKY_HEAVY_R0    # 3.8

CORE_CX, CORE_CZ = ss.CORE_CX, ss.CORE_CZ
DIP_COLD_CY, DIP_WARM_CY = ss.DIP_COLD_CY, ss.DIP_WARM_CY
DIP_RC = ss.DIP_RC                # 2.4 (57 sites per lobe)

CLR_ETA = ss.CLR_ETA              # 0.45
LIVE_CYC_PER_EP = ss.LIVE_CYC_PER_EP
LIVE_EQ_EP = ss.LIVE_EQ_EP        # 260
LIVE_PROD_EP = ss.LIVE_PROD_EP    # 80

CALIB_SUB = ss.CALIB_SUB          # 2
CALIB_THERM = ss.CALIB_THERM      # 80
CALIB_MEAS = ss.CALIB_MEAS        # 100
CALIB_STRIDE = ss.CALIB_STRIDE    # 2
CALIB_OR = ss.CALIB_OR            # 2

FREE_DT = ss.FREE_DT              # 0.02
FREE_STEPS = ss.FREE_STEPS        # 400 (T = 8.0)

# Locked CB-012A statistical parameters
N_CONF_BLOCKS = 32
N_REH_BLOCKS = 2
EPS_SYM = 0.15
NEAR_OVER_FAR_MIN = 1.5
RHO_DRIFT_MIN = 0.5
ALPHA_HOLM = 0.05

STAGES_CONF = {"calib": 11, "live": 12}
STAGES_REH = {"calib": 91, "live": 92}
STAGE_DET = 99

BUNDLE_FILES = [
    "cb-012a.md",
    "dipole_sym_study.py",
    "surf_engine.py",
    "surf_study.py",
    "su2_engine.py",
    "su2_controls.py",
]


def make_cb12a_philox_key(stage: int, block_id: int, sub_id: int = 0) -> tuple[int, int]:
    """Deterministic disjoint Philox-4x32-10 key pair in namespace 0xCB12A000."""
    k0 = (CB12A_NS ^ ((int(stage) & 0xFF) << 12) ^ (int(block_id) & 0xFFF)) & 0xFFFFFFFF
    k1 = (
        0x9E3779B9
        ^ ((int(stage) & 0xFFFF) << 16)
        ^ ((int(block_id) & 0xFF) << 8)
        ^ (int(sub_id) & 0xFF)
    ) & 0xFFFFFFFF
    return k0, k1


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


def _verify_sidecar(path: Path) -> bool:
    sc = path.parent / f"{path.name}.sha256"
    if not (path.exists() and sc.exists()):
        return False
    expected = sc.read_text(encoding="utf-8").strip().split()[0]
    return _sha256_file(path) == expected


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


def capture_pre_run_provenance() -> dict[str, Any]:
    head, dirty = _git_info()
    file_hashes = {fn: _sha256_file(BRIDGE_DIR / fn) for fn in BUNDLE_FILES}
    h = hashlib.sha256()
    for fn in sorted(file_hashes):
        h.update(f"{fn}:{file_hashes[fn]}\n".encode("utf-8"))
    return {
        "bridge_rel_dir": "06_intelligence/coherence_lattice/experiments/physics/coherence_bridge",
        "namespace": f"0x{CB12A_NS:08X}",
        "git_head": head,
        "git_dirty": dirty,
        "c99_sha256": se.C99_SHA256,
        "bundle_file_sha256": file_hashes,
        "pre_run_bundle_sha256": h.hexdigest(),
    }


def _dp(a: np.ndarray | None) -> ctypes.POINTER(ctypes.c_double):
    return a.ctypes.data_as(ctypes.POINTER(ctypes.c_double)) if a is not None else ctypes.POINTER(ctypes.c_double)()


def _ip(a: np.ndarray) -> ctypes.POINTER(ctypes.c_int):
    return a.ctypes.data_as(ctypes.POINTER(ctypes.c_int))


def build_lobe_bond_indices(L: int, lobe_mask: np.ndarray) -> np.ndarray:
    """Bond indices with BOTH endpoints inside lobe_mask."""
    lm = lobe_mask.reshape(L, L, L)
    N = L * L * L
    idx = []
    for d in range(3):
        for x in range(L):
            for y in range(L):
                for z in range(L):
                    xn = (x + (d == 0)) % L
                    yn = (y + (d == 1)) % L
                    zn = (z + (d == 2)) % L
                    if int(lm[x, y, z]) and int(lm[xn, yn, zn]):
                        idx.append(d * N + (x * L + y) * L + z)
    return np.array(idx, dtype=np.int64)


# ---------------------------------------------------------------------------
# Deterministic Verification Suite (Stage 99)
# ---------------------------------------------------------------------------
def run_deterministic_suite(
    slib: ctypes.CDLL, ulib: ctypes.CDLL
) -> tuple[dict[str, Any], dict[str, Any]]:
    t0 = time.time()
    L = L_BOX
    M3 = 3 * L * L * L

    sky_h = su2c.build_canonical_skyrmion(
        ulib, L=L, e4=SKY_HEAVY_E4, m2=SKY_HEAVY_M2, R0=SKY_HEAVY_R0, n_steps=3200, dt=0.0035
    )
    qh = np.ascontiguousarray(sky_h["q"].reshape(-1), dtype=np.float64)

    def _free_s3(s3: np.ndarray) -> dict[str, float]:
        d10 = np.zeros(10, dtype=np.float64)
        slib.run_free_skyrmion_cb11(L, SKY_HEAVY_E4, SKY_HEAVY_M2, _dp(s3), 1, _dp(qh), FREE_DT, FREE_STEPS, _dp(d10))
        return {
            "dy": float(d10[2]),
            "P_fd": float(d10[3]),
            "P_sp": float(d10[4]),
            "dH_rel": float(d10[5]),
            "max_ne": float(d10[6]),
            "B0": int(round(d10[7])),
            "Be": int(round(d10[8])),
            "T_kin": float(d10[9]),
        }

    s_flat = np.ones(M3, dtype=np.float64)
    flat_run = _free_s3(s_flat)

    s_an_p = ss.make_analytic_s3(L, "dipole_pos", amp=DELTA_BASE, y_off=4.5, sigma=3.5)
    s_an_m = ss.make_analytic_s3(L, "dipole_neg", amp=DELTA_BASE, y_off=4.5, sigma=3.5)
    an_p = _free_s3(s_an_p)
    an_m = _free_s3(s_an_m)
    an_mirror_err = abs(an_p["dy"] + an_m["dy"]) / max(abs(an_p["dy"]), 1e-30)

    dip_cold = ss.build_sphere_mask(L, CORE_CX, DIP_COLD_CY, CORE_CZ, DIP_RC)
    dip_warm = ss.build_sphere_mask(L, CORE_CX, DIP_WARM_CY, CORE_CZ, DIP_RC)
    n_cold, n_warm = int(dip_cold.sum()), int(dip_warm.sum())
    beta_diff_sum = float(np.sum(DELTA_BASE * dip_cold - DELTA_BASE * dip_warm))

    det_payload = {
        "namespace": f"0x{CB12A_NS:08X}",
        "stage": STAGE_DET,
        "wall_seconds": round(time.time() - t0, 2),
        "skyrmion_heavy": {
            "e4": SKY_HEAVY_E4,
            "m2": SKY_HEAVY_M2,
            "R0": SKY_HEAVY_R0,
            "E_tot": float(sky_h["E_tot"]),
            "E2": float(sky_h["E2"]),
            "E4": float(sky_h["E4"]),
            "E0": float(sky_h["E0"]),
            "max_proj_grad": float(sky_h["max_proj_grad"]),
            "B_t1_diags": sky_h["B_t1_diags"],
            "B_t2_diags": sky_h["B_t2_diags"],
        },
        "dipole_masks": {
            "n_cold_sites": n_cold,
            "n_warm_sites": n_warm,
            "exact_zero_monopole_sum": beta_diff_sum,
            "n_cold_bonds": int(len(build_lobe_bond_indices(L, dip_cold))),
            "n_warm_bonds": int(len(build_lobe_bond_indices(L, dip_warm))),
        },
        "flat_null": flat_run,
        "analytic_dipole_pos": an_p,
        "analytic_dipole_neg": an_m,
        "analytic_mirror_rel_err": float(an_mirror_err),
    }
    return det_payload, sky_h


# ---------------------------------------------------------------------------
# Per-Block Independent Runner (6 Living Arms + 3 Paired Frozen-K Controls)
# ---------------------------------------------------------------------------
def run_one_block(
    block_id: int,
    stages: dict[str, int],
    sky_h: dict[str, Any],
    provenance: dict[str, Any],
    mode: str,
) -> dict[str, Any]:
    t0 = time.time()
    build_dir = Path(tempfile.gettempdir()) / f"cb12a_build_{se.C99_SHA256[:12]}"
    slib = se.compile_surf_engine(build_dir)
    ulib = su2e.compile_su2_engine(build_dir)

    L = L_BOX
    N = L * L * L
    M3 = 3 * N
    qh = np.ascontiguousarray(sky_h["q"].reshape(-1), dtype=np.float64)

    # 1. Per-block independent calibration at t_near=3.20 and t_far=5.00 in 0xCB12A000
    c_d = ctypes.c_double
    calibs: dict[str, dict[str, float]] = {}
    for r_idx, (rname, t_val) in enumerate([("near", T_NEAR), ("far", T_FAR)]):
        c_vals = []
        for sub in range(CALIB_SUB):
            cm, cp, vs = c_d(), c_d(), c_d()
            ux, cx3, j2 = (c_d * 3)(), (c_d * 3)(), (c_d * 3)()
            sd = (c_d * 4)()
            k0, k1 = make_cb12a_philox_key(stages["calib"], block_id, r_idx * 10 + sub)
            ulib.sample_su2_calib_and_helicity(
                L, t_val, CALIB_THERM, CALIB_MEAS, CALIB_STRIDE, CALIB_OR,
                k0, k1, None, ctypes.byref(cm), ctypes.byref(cp), ctypes.byref(vs), ux, cx3, j2, sd,
            )
            c_vals.append(float(cm.value))
        c_m = float(np.mean(c_vals))
        K_eq = float(su2c.invert_F_su2_eq(c_m))
        _, F6, Fp6, Fpp6 = su2c.mp_F_su2_and_derivs(K_eq)
        calibs[rname] = {
            "t_val": float(t_val),
            "c_m": c_m,
            "K_eq": K_eq,
            "beta_eq": float(t_val / K_eq),
            "c_inf": float(F6),
            "Fp6": float(Fp6),
            "Fpp6": float(Fpp6),
        }

    # 2. Exact CB-011 zero-monopole dipole masks
    dip_cold = ss.build_sphere_mask(L, CORE_CX, DIP_COLD_CY, CORE_CZ, DIP_RC)
    dip_warm = ss.build_sphere_mask(L, CORE_CX, DIP_WARM_CY, CORE_CZ, DIP_RC)
    dip_union = np.ascontiguousarray((dip_cold | dip_warm).astype(np.int32))
    cold_bonds = build_lobe_bond_indices(L, dip_cold)
    warm_bonds = build_lobe_bond_indices(L, dip_warm)
    assert int(dip_cold.sum()) == int(dip_warm.sum()) == 57

    beta_n, Kn_eq = calibs["near"]["beta_eq"], calibs["near"]["K_eq"]
    beta_f, Kf_eq = calibs["far"]["beta_eq"], calibs["far"]["K_eq"]

    sb_n0 = np.full(N, beta_n, dtype=np.float64)
    sb_np = np.ascontiguousarray(beta_n * (1.0 + DELTA_BASE * dip_cold - DELTA_BASE * dip_warm), dtype=np.float64)
    sb_nm = np.ascontiguousarray(beta_n * (1.0 - DELTA_BASE * dip_cold + DELTA_BASE * dip_warm), dtype=np.float64)
    sb_f0 = np.full(N, beta_f, dtype=np.float64)
    sb_fp = np.ascontiguousarray(beta_f * (1.0 + DELTA_BASE * dip_cold - DELTA_BASE * dip_warm), dtype=np.float64)
    sb_fm = np.ascontiguousarray(beta_f * (1.0 - DELTA_BASE * dip_cold + DELTA_BASE * dip_warm), dtype=np.float64)

    for arr, beq in [(sb_np, beta_n), (sb_nm, beta_n), (sb_fp, beta_f), (sb_fm, beta_f)]:
        assert abs(float(np.sum(arr - beq))) < 1e-12

    def _run_bath(reg: str, sub_tag: int, sb: np.ndarray, living_k: int) -> dict[str, Any]:
        K_eq = calibs[reg]["K_eq"]
        eta_use = CLR_ETA if living_k else 0.0
        k0, k1 = make_cb12a_philox_key(stages["live"], block_id, sub_tag)
        K_mean = np.zeros(M3, dtype=np.float64)
        K_h1 = np.zeros(M3, dtype=np.float64)
        c_mean = np.zeros(M3, dtype=np.float64)
        d20 = np.zeros(20, dtype=np.float64)
        slib.run_two_reservoir_su2_cb11(
            L, K_eq, eta_use, LIVE_CYC_PER_EP, LIVE_EQ_EP, LIVE_PROD_EP, living_k,
            _dp(sb), _ip(dip_union), _dp(None), _dp(None), k0, k1,
            _dp(K_mean), _dp(K_h1), _dp(c_mean), _dp(d20),
        )
        K_h2 = 2.0 * K_mean - K_h1
        s_mean = K_mean / K_eq
        s_h1 = K_h1 / K_eq
        s_h2 = K_h2 / K_eq
        lobe_diff = float(np.mean(s_mean[cold_bonds]) - np.mean(s_mean[warm_bonds]))
        lobe_diff_h1 = float(np.mean(s_h1[cold_bonds]) - np.mean(s_h1[warm_bonds]))
        lobe_diff_h2 = float(np.mean(s_h2[cold_bonds]) - np.mean(s_h2[warm_bonds]))
        return {
            "K_mean": K_mean,
            "c_mean": c_mean,
            "min_K": float(d20[12]),
            "max_K": float(d20[13]),
            "max_fl_sweep_err": float(d20[6]),
            "max_q_norm_err": float(d20[19]),
            "lobe_diff": lobe_diff,
            "lobe_diff_h1": lobe_diff_h1,
            "lobe_diff_h2": lobe_diff_h2,
            "max_K_dev_from_eq": float(np.max(np.abs(K_mean - K_eq))),
        }

    def _free_on_s3(s3: np.ndarray) -> dict[str, float]:
        s3c = np.ascontiguousarray(s3, dtype=np.float64)
        d10 = np.zeros(10, dtype=np.float64)
        slib.run_free_skyrmion_cb11(L, SKY_HEAVY_E4, SKY_HEAVY_M2, _dp(s3c), 1, _dp(qh), FREE_DT, FREE_STEPS, _dp(d10))
        return {
            "dy": float(d10[2]),
            "P_fd": float(d10[3]),
            "P_sp": float(d10[4]),
            "dH_rel": float(d10[5]),
            "max_ne": float(d10[6]),
            "B0": int(round(d10[7])),
            "Be": int(round(d10[8])),
            "T_kin": float(d10[9]),
        }

    # 3. Six Living CliffordCLR Dipole Arms (CRN sub_tag=3 NEAR, sub_tag=4 FAR)
    b_n0 = _run_bath("near", 3, sb_n0, living_k=1)
    b_np = _run_bath("near", 3, sb_np, living_k=1)
    b_nm = _run_bath("near", 3, sb_nm, living_k=1)
    b_f0 = _run_bath("far", 4, sb_f0, living_k=1)
    b_fp = _run_bath("far", 4, sb_fp, living_k=1)
    b_fm = _run_bath("far", 4, sb_fm, living_k=1)

    r_n0 = _free_on_s3(b_n0["K_mean"] / Kn_eq)
    r_np = _free_on_s3(b_np["K_mean"] / Kn_eq)
    r_nm = _free_on_s3(b_nm["K_mean"] / Kn_eq)
    r_f0 = _free_on_s3(b_f0["K_mean"] / Kf_eq)
    r_fp = _free_on_s3(b_fp["K_mean"] / Kf_eq)
    r_fm = _free_on_s3(b_fm["K_mean"] / Kf_eq)

    # 4. Paired Frozen-K (living_K=0, dK/dt=0) Causal Controls at NEAR (CRN sub_tag=3)
    frz_0 = _run_bath("near", 3, sb_n0, living_k=0)
    frz_p = _run_bath("near", 3, sb_np, living_k=0)
    frz_m = _run_bath("near", 3, sb_nm, living_k=0)

    r_frz_direct_p = _free_on_s3(frz_p["K_mean"] / Kn_eq)

    c0_bar = float(np.mean(frz_0["c_mean"]))
    denom_ff = calibs["near"]["Fp6"] * Kn_eq
    s_ff_0 = 1.0 + (frz_0["c_mean"] - c0_bar) / denom_ff
    s_ff_p = 1.0 + (frz_p["c_mean"] - c0_bar) / denom_ff
    s_ff_m = 1.0 + (frz_m["c_mean"] - c0_bar) / denom_ff
    min_s_ff = float(min(np.min(s_ff_0), np.min(s_ff_p), np.min(s_ff_m)))

    r_ff_0 = _free_on_s3(s_ff_0)
    r_ff_p = _free_on_s3(s_ff_p)
    r_ff_m = _free_on_s3(s_ff_m)

    # 5. Per-block raw & corrected observables
    d0n, dpn, dmn = r_n0["dy"], r_np["dy"], r_nm["dy"]
    d0f, dpf, dmf = r_f0["dy"], r_fp["dy"], r_fm["dy"]

    xpn = dpn - d0n
    xmn = dmn - d0n
    xpf = dpf - d0f
    xmf = dmf - d0f
    r_dip = xpn + xmn
    denom_sym = max(abs(xpn), abs(xmn))
    s_b = (r_dip / denom_sym) if denom_sym > 1e-12 else 0.0

    xpn_ff = r_ff_p["dy"] - r_ff_0["dy"]
    xmn_ff = r_ff_m["dy"] - r_ff_0["dy"]

    # Retained original CB-011 H1c unsubtracted companion metrics
    cb11_sym_err = abs(dpn + dmn) / max(0.5 * (abs(dpn) + abs(dmn)), 1e-30)
    cb11_near_over_far = (dpn / dpf) if dpf > 0.0 else None
    cb11_h1c_pass = bool(
        dpn > 0.25
        and dmn < -0.25
        and cb11_sym_err < 0.25
        and (cb11_near_over_far is not None and cb11_near_over_far > 2.2)
    )

    all_baths_live = [b_n0, b_np, b_nm, b_f0, b_fp, b_fm]
    all_baths_frz = [frz_0, frz_p, frz_m]
    all_free = [r_n0, r_np, r_nm, r_f0, r_fp, r_fm, r_frz_direct_p, r_ff_0, r_ff_p, r_ff_m]

    def _strip(b: dict[str, Any]) -> dict[str, Any]:
        return {k: v for k, v in b.items() if k not in ("K_mean", "c_mean")}

    return {
        "block_id": block_id,
        "mode": mode,
        "namespace": f"0x{CB12A_NS:08X}",
        "stages": stages,
        "pre_run_bundle_sha256": provenance["pre_run_bundle_sha256"],
        "git_head": provenance["git_head"],
        "wall_seconds": round(time.time() - t0, 2),
        "calibration": calibs,
        "baths": {
            "near_dip_0": _strip(b_n0),
            "near_dip_p": _strip(b_np),
            "near_dip_m": _strip(b_nm),
            "far_dip_0": _strip(b_f0),
            "far_dip_p": _strip(b_fp),
            "far_dip_m": _strip(b_fm),
            "near_frz_0": _strip(frz_0),
            "near_frz_p": _strip(frz_p),
            "near_frz_m": _strip(frz_m),
        },
        "free_runs": {
            "near_dip_0": r_n0,
            "near_dip_p": r_np,
            "near_dip_m": r_nm,
            "far_dip_0": r_f0,
            "far_dip_p": r_fp,
            "far_dip_m": r_fm,
            "near_frz_direct_p": r_frz_direct_p,
            "near_ff_0": r_ff_0,
            "near_ff_p": r_ff_p,
            "near_ff_m": r_ff_m,
        },
        "observables": {
            "d0_near": float(d0n),
            "dp_near": float(dpn),
            "dm_near": float(dmn),
            "d0_far": float(d0f),
            "dp_far": float(dpf),
            "dm_far": float(dmf),
            "x_p_near": float(xpn),
            "x_m_near": float(xmn),
            "x_p_far": float(xpf),
            "x_m_far": float(xmf),
            "r_dip": float(r_dip),
            "denom_sym": float(denom_sym),
            "s_b": float(s_b),
            "unsub_sum": float(dpn + dmn),
            "v_mse_reduction": float(0.5 * (dpn + dmn) ** 2 - r_dip ** 2),
            "x_p_near_ff": float(xpn_ff),
            "x_m_near_ff": float(xmn_ff),
            "live_over_ff_p": float(xpn / xpn_ff) if xpn_ff > 1e-9 else None,
            "live_over_ff_m": float(xmn / xmn_ff) if xmn_ff < -1e-9 else None,
            "cb11_unsub_sym_err": float(cb11_sym_err),
            "cb11_unsub_near_over_far": float(cb11_near_over_far) if cb11_near_over_far is not None else None,
            "cb11_h1c_pass": cb11_h1c_pass,
        },
        "integrity": {
            "min_K_live": float(min(b["min_K"] for b in all_baths_live)),
            "max_fl_sweep_err": float(max(b["max_fl_sweep_err"] for b in all_baths_live + all_baths_frz)),
            "max_q_norm_err": float(max(b["max_q_norm_err"] for b in all_baths_live + all_baths_frz)),
            "max_sky_norm_err": float(max(r["max_ne"] for r in all_free)),
            "all_B_preserved": bool(all(r["B0"] == -1 and r["Be"] == -1 for r in all_free)),
            "max_frz_K_dev": float(max(b["max_K_dev_from_eq"] for b in all_baths_frz)),
            "abs_dy_frz_direct": float(abs(r_frz_direct_p["dy"])),
            "min_s_ff": min_s_ff,
        },
    }


# ---------------------------------------------------------------------------
# Exact Statistical Engine (Exact Wilcoxon + IUT Max-P + Fisher-z + Holm-6)
# ---------------------------------------------------------------------------
def _exact_wilcoxon(vals: np.ndarray, alternative: str) -> tuple[float, float]:
    """Exact Wilcoxon signed-rank test (zero_method='wilcox', method='exact')."""
    arr = np.asarray(vals, dtype=np.float64)
    if np.all(arr == 0.0):
        return 0.0, 1.0
    res = stats.wilcoxon(arr, alternative=alternative, zero_method="wilcox", method="exact")
    return float(res.statistic), float(res.pvalue)


def _fisher_z_gt(x: np.ndarray, y: np.ndarray, rho0: float = RHO_DRIFT_MIN) -> dict[str, Any]:
    """One-sided Fisher-z test of H0: rho <= rho0 vs H1: rho > rho0 (strictly finite JSON outputs)."""
    n = len(x)
    sx, sy = float(np.std(x, ddof=1)), float(np.std(y, ddof=1))
    if n < 4 or sx <= 1e-15 or sy <= 1e-15:
        return {"n": n, "r": None, "z": None, "p": 1.0, "n_lt_4": n < 4}
    r = float(np.corrcoef(x, y)[0, 1])
    if r >= 1.0 - 1e-15:
        return {"n": n, "r": 1.0, "z": 1.0e6, "p": 0.0, "n_lt_4": False}
    if r <= -1.0 + 1e-15:
        return {"n": n, "r": -1.0, "z": -1.0e6, "p": 1.0, "n_lt_4": False}
    z = math.sqrt(float(n - 3)) * (math.atanh(r) - math.atanh(rho0))
    p = 0.5 * math.erfc(z / math.sqrt(2.0))
    return {"n": n, "r": r, "z": float(z), "p": float(p), "n_lt_4": False}


def _holm_adjust(pvals: list[float]) -> list[float]:
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    adj = [0.0] * m
    running_max = 0.0
    for rank, idx in enumerate(order):
        val = min(1.0, (m - rank) * pvals[idx])
        running_max = max(running_max, val)
        adj[idx] = running_max
    return adj


def _exact_binom_gt_half(k: int, n: int) -> float:
    return float(stats.binomtest(k, n, p=0.5, alternative="greater").pvalue)


def _sym_drift(h1_vals: list[float], h2_vals: list[float]) -> float:
    m1, m2 = float(np.mean(h1_vals)), float(np.mean(h2_vals))
    return abs(m1 - m2) / max(0.5 * (abs(m1) + abs(m2)), 1e-12)


def _desc(vals: list[float] | np.ndarray) -> dict[str, float]:
    a = np.asarray(vals, dtype=np.float64)
    n = len(a)
    sd = float(np.std(a, ddof=1)) if n > 1 else 0.0
    return {
        "n": int(n),
        "mean": float(np.mean(a)),
        "median": float(np.median(a)),
        "sd": sd,
        "se": float(sd / math.sqrt(n)) if n > 0 else 0.0,
        "min": float(np.min(a)),
        "max": float(np.max(a)),
    }


def analyze_and_audit(
    out_dir: Path,
    mode: str,
    provenance: dict[str, Any],
    require_clean_git: bool,
    write_summary: bool = True,
    expected_git_head: str | None = None,
) -> dict[str, Any]:
    expected_n = N_CONF_BLOCKS if mode == "confirmatory" else N_REH_BLOCKS
    expected_stages = STAGES_CONF if mode == "confirmatory" else STAGES_REH
    ref_git_head = expected_git_head or provenance["git_head"]

    det_path = out_dir / "deterministic.json"
    det_sidecar_ok = _verify_sidecar(det_path)
    det = json.loads(det_path.read_text(encoding="utf-8"))

    blocks_dir = out_dir / "blocks"
    block_files = sorted(blocks_dir.glob("block_*.json"))
    blocks: list[dict[str, Any]] = []
    sidecars_ok = det_sidecar_ok
    for bf in block_files:
        sidecars_ok = sidecars_ok and _verify_sidecar(bf)
        blocks.append(json.loads(bf.read_text(encoding="utf-8")))
    blocks.sort(key=lambda b: int(b["block_id"]))

    n = len(blocks)
    ids_ok = [int(b["block_id"]) for b in blocks] == list(range(1, expected_n + 1))
    prov_ok = all(
        b.get("namespace") == f"0x{CB12A_NS:08X}"
        and b.get("mode") == mode
        and b.get("stages") == expected_stages
        and b.get("pre_run_bundle_sha256") == provenance["pre_run_bundle_sha256"]
        and b.get("git_head") == ref_git_head
        for b in blocks
    )
    clean_git_ok = (not provenance["git_dirty"]) if require_clean_git else True
    finite_ok = _all_finite(det) and _all_finite(blocks)

    # Deterministic checks (matching CB-011 canonical tolerances)
    sky = det["skyrmion_heavy"]
    dy_flat = float(det["flat_null"]["dy"])
    det_ok = (
        sky["max_proj_grad"] < 2e-6
        and all(v == -1 for v in sky["B_t1_diags"])
        and all(v == -1 for v in sky["B_t2_diags"])
        and abs(dy_flat) < 1e-4
        and det["flat_null"]["dH_rel"] < 1e-11
        and det["analytic_mirror_rel_err"] < 1e-3
        and det["dipole_masks"]["n_cold_sites"] == 57
        and det["dipole_masks"]["n_warm_sites"] == 57
        and abs(det["dipole_masks"]["exact_zero_monopole_sum"]) < 1e-12
    )

    # Stochastic block checks
    min_K_all = min(b["integrity"]["min_K_live"] for b in blocks) if n > 0 else 0.0
    max_fl_all = max(b["integrity"]["max_fl_sweep_err"] for b in blocks) if n > 0 else 1.0
    max_qn_all = max(b["integrity"]["max_q_norm_err"] for b in blocks) if n > 0 else 1.0
    max_sn_all = max(b["integrity"]["max_sky_norm_err"] for b in blocks) if n > 0 else 1.0
    all_B_ok = all(b["integrity"]["all_B_preserved"] for b in blocks) if n > 0 else False
    max_frz_K_dev = max(b["integrity"]["max_frz_K_dev"] for b in blocks) if n > 0 else 1.0
    max_frz_dy = max(b["integrity"]["abs_dy_frz_direct"] for b in blocks) if n > 0 else 1.0
    max_frz_dy_diff_flat = (
        max(abs(float(b["free_runs"]["near_frz_direct_p"]["dy"]) - dy_flat) for b in blocks)
        if n > 0 else 1.0
    )
    min_s_ff_all = min(b["integrity"]["min_s_ff"] for b in blocks) if n > 0 else 0.0
    min_denom_sym = min(b["observables"]["denom_sym"] for b in blocks) if n > 0 else 0.0

    # Paired, equilibrium-subtracted ensemble half-window stationarity on dipole lobe stiffness contrast
    drifts = {}
    for arm, zarm in (
        ("near_dip_p", "near_dip_0"),
        ("near_dip_m", "near_dip_0"),
        ("far_dip_p", "far_dip_0"),
        ("far_dip_m", "far_dip_0"),
    ):
        h1 = [b["baths"][arm]["lobe_diff_h1"] - b["baths"][zarm]["lobe_diff_h1"] for b in blocks]
        h2 = [b["baths"][arm]["lobe_diff_h2"] - b["baths"][zarm]["lobe_diff_h2"] for b in blocks]
        drifts[arm] = _sym_drift(h1, h2) if n > 0 else 1.0
    stationarity_ok = all(v < 0.08 for v in drifts.values())

    g0_checks = {
        "n_blocks_exact": n == expected_n and ids_ok,
        "provenance_and_namespace_match": prov_ok and det.get("namespace") == f"0x{CB12A_NS:08X}",
        "sidecars_sha256_valid": sidecars_ok,
        "clean_git_if_required": clean_git_ok,
        "all_finite": finite_ok,
        "deterministic_suite_ok": det_ok,
        "collapse_free_min_K_gt_0p40": min_K_all > 0.40,
        "spin_first_law_lt_1e-7": max_fl_all < 1e-7,
        "spin_and_sky_norm_lt_1e-12": max_qn_all < 1e-12 and max_sn_all < 1e-12,
        "topology_B_minus1_all": all_B_ok,
        "frozen_K_direct_null_ok": (
            max_frz_K_dev < 1e-14 and max_frz_dy_diff_flat < 1e-12 and max_frz_dy < 1e-4
        ),
        "feed_forward_positive_s": min_s_ff_all > 0.25,
        "sym_denom_nonzero": min_denom_sym > 1e-12,
        "paired_dipole_ness_stationarity_lt_0p08": stationarity_ok,
    }
    g0_pass = all(g0_checks.values())

    # Recompute all primary observables directly from raw free_runs!
    d0n = np.array([b["free_runs"]["near_dip_0"]["dy"] for b in blocks], dtype=np.float64)
    dpn = np.array([b["free_runs"]["near_dip_p"]["dy"] for b in blocks], dtype=np.float64)
    dmn = np.array([b["free_runs"]["near_dip_m"]["dy"] for b in blocks], dtype=np.float64)
    d0f = np.array([b["free_runs"]["far_dip_0"]["dy"] for b in blocks], dtype=np.float64)
    dpf = np.array([b["free_runs"]["far_dip_p"]["dy"] for b in blocks], dtype=np.float64)
    dmf = np.array([b["free_runs"]["far_dip_m"]["dy"] for b in blocks], dtype=np.float64)

    xpn = dpn - d0n
    xmn = dmn - d0n
    xpf = dpf - d0f
    xmf = dmf - d0f
    r_dip = xpn + xmn
    denom_sym = np.maximum(np.abs(xpn), np.abs(xmn))
    s_b = np.where(denom_sym > 1e-12, r_dip / np.maximum(denom_sym, 1e-30), 0.0)
    unsub_sum = dpn + dmn
    v_mse = 0.5 * (unsub_sum ** 2) - (r_dip ** 2)

    xpn_ff = np.array([b["free_runs"]["near_ff_p"]["dy"] - b["free_runs"]["near_ff_0"]["dy"] for b in blocks], dtype=np.float64)
    xmn_ff = np.array([b["free_runs"]["near_ff_m"]["dy"] - b["free_runs"]["near_ff_0"]["dy"] for b in blocks], dtype=np.float64)

    # Exact M = 7 unified Holm-Bonferroni family (splitting G5a CRN correlation vs G5b signed-rank location)
    w_g1, p1 = _exact_wilcoxon(xpn, "greater")
    w_g2, p2 = _exact_wilcoxon(-xmn, "greater")

    w_u1, p_u1 = _exact_wilcoxon(xpf, "greater")
    w_u2, p_u2 = _exact_wilcoxon(-xmf, "greater")
    w_u3, p_u3 = _exact_wilcoxon(xpn - NEAR_OVER_FAR_MIN * xpf, "greater")
    w_u4, p_u4 = _exact_wilcoxon((-xmn) - NEAR_OVER_FAR_MIN * (-xmf), "greater")
    p3 = max(p_u1, p_u2, p_u3, p_u4)

    w_lo, p_lo = _exact_wilcoxon(s_b + EPS_SYM, "greater")
    w_hi, p_hi = _exact_wilcoxon(EPS_SYM - s_b, "greater")
    p4 = max(p_lo, p_hi)

    fz_p = _fisher_z_gt(dpn, d0n, RHO_DRIFT_MIN)
    fz_m = _fisher_z_gt(dmn, d0n, RHO_DRIFT_MIN)
    p5a = max(fz_p["p"], fz_m["p"])

    # Exact signed-rank location test on per-block v_b = 0.5*(dp+dm)^2 - r_dip^2 (MSE/var ratios descriptive)
    w_mse, p5b = _exact_wilcoxon(v_mse, "greater")

    w_g6, p6 = _exact_wilcoxon(s_b, "two-sided")

    raw_ps = [p1, p2, p3, p4, p5a, p5b, p6]
    holm_ps = _holm_adjust(raw_ps)
    med_s = float(np.median(s_b))

    gates_m7 = {
        "G1_cooling_push": {
            "wilcoxon_stat": w_g1,
            "p_raw": p1,
            "p_holm": holm_ps[0],
            "passed": bool(holm_ps[0] < ALPHA_HOLM),
        },
        "G2_warming_pull": {
            "wilcoxon_stat": w_g2,
            "p_raw": p2,
            "p_holm": holm_ps[1],
            "passed": bool(holm_ps[1] < ALPHA_HOLM),
        },
        "G3_far_pos_and_near_over_far": {
            "components": {
                "u1_x_p_far_gt_0": {"stat": w_u1, "p_raw": p_u1},
                "u2_neg_x_m_far_gt_0": {"stat": w_u2, "p_raw": p_u2},
                "u3_x_p_near_gt_1p5_far": {"stat": w_u3, "p_raw": p_u3},
                "u4_neg_x_m_near_gt_1p5_far": {"stat": w_u4, "p_raw": p_u4},
            },
            "p_raw": p3,
            "p_holm": holm_ps[2],
            "passed": bool(holm_ps[2] < ALPHA_HOLM),
        },
        "G4_signed_symmetry_tost": {
            "eps_sym": EPS_SYM,
            "components": {
                "lower_s_plus_eps_gt_0": {"stat": w_lo, "p_raw": p_lo},
                "upper_eps_minus_s_gt_0": {"stat": w_hi, "p_raw": p_hi},
            },
            "p_raw": p4,
            "p_holm": holm_ps[3],
            "passed": bool(holm_ps[3] < ALPHA_HOLM),
        },
        "G5a_crn_drift_correlation": {
            "rho_0": RHO_DRIFT_MIN,
            "components": {
                "fisher_z_dp_d0": fz_p,
                "fisher_z_dm_d0": fz_m,
            },
            "p_raw": p5a,
            "p_holm": holm_ps[4],
            "passed": bool(holm_ps[4] < ALPHA_HOLM),
        },
        "G5b_squared_residual_location": {
            "wilcoxon_stat": w_mse,
            "p_raw": p5b,
            "p_holm": holm_ps[5],
            "passed": bool(holm_ps[5] < ALPHA_HOLM),
        },
        "G6_intrinsic_asymmetry": {
            "wilcoxon_stat": w_g6,
            "p_raw": p6,
            "p_holm": holm_ps[6],
            "median_s_b": med_s,
            "abs_median_ge_eps": bool(abs(med_s) >= EPS_SYM),
            "passed_two_sided": bool(holm_ps[6] < ALPHA_HOLM),
        },
    }

    # Retained original CB-011 H1c companion score (non-gating)
    cb11_flags = [
        bool(
            dpn[i] > 0.25
            and dmn[i] < -0.25
            and (abs(dpn[i] + dmn[i]) / max(0.5 * (abs(dpn[i]) + abs(dmn[i])), 1e-30)) < 0.25
            and dpf[i] > 0.0
            and (dpn[i] / dpf[i]) > 2.2
        )
        for i in range(n)
    ]
    k_cb11 = sum(cb11_flags)
    cb11_companion = {
        "k_pass": int(k_cb11),
        "n": int(n),
        "p_binom_one_sided": _exact_binom_gt_half(k_cb11, n) if n > 0 else 1.0,
        "corr_dp_dm_unsub": float(np.corrcoef(dpn, dmn)[0, 1]) if n >= 2 else None,
        "var_ratio_rdip_over_unsub": (
            float(np.var(r_dip, ddof=1) / np.var(unsub_sum, ddof=1))
            if (n >= 2 and np.var(unsub_sum, ddof=1) > 1e-18) else None
        ),
        "mse_ratio_rdip_over_unsub": (
            float(np.mean(r_dip ** 2) / np.mean(unsub_sum ** 2))
            if (n > 0 and np.mean(unsub_sum ** 2) > 1e-18) else None
        ),
    }

    # Mutually exclusive verdict determination
    if mode == "rehearsal":
        smoke_ok = bool(
            g0_pass
            and np.all(xpn > 0.0)
            and np.all(xmn < 0.0)
            and np.all(xpf > 0.0)
            and np.all(xmf < 0.0)
        )
        verdict = "REHEARSAL_PASS" if smoke_ok else "REHEARSAL_FAIL"
    else:
        if not g0_pass:
            verdict = "INTEGRITY_HOLD"
        elif (
            gates_m7["G1_cooling_push"]["passed"]
            and gates_m7["G2_warming_pull"]["passed"]
            and gates_m7["G3_far_pos_and_near_over_far"]["passed"]
            and gates_m7["G4_signed_symmetry_tost"]["passed"]
            and gates_m7["G5a_crn_drift_correlation"]["passed"]
            and gates_m7["G5b_squared_residual_location"]["passed"]
        ):
            verdict = "DRIFT_RESOLVED"
        elif (
            gates_m7["G1_cooling_push"]["passed"]
            and gates_m7["G2_warming_pull"]["passed"]
            and gates_m7["G3_far_pos_and_near_over_far"]["passed"]
            and gates_m7["G5a_crn_drift_correlation"]["passed"]
            and (not gates_m7["G4_signed_symmetry_tost"]["passed"])
            and gates_m7["G6_intrinsic_asymmetry"]["passed_two_sided"]
            and gates_m7["G6_intrinsic_asymmetry"]["abs_median_ge_eps"]
        ):
            verdict = "INTRINSIC_ASYMMETRY"
        else:
            verdict = "INCONCLUSIVE"

    mean_xpn = float(np.mean(xpn))
    mean_xmn = float(np.mean(xmn))
    mean_xpf = float(np.mean(xpf))
    mean_xmf = float(np.mean(xmf))
    mean_xpn_ff = float(np.mean(xpn_ff))
    mean_xmn_ff = float(np.mean(xmn_ff))

    summary = {
        "experiment_id": "CB-012A",
        "mode": mode,
        "verdict": verdict,
        "provenance": provenance,
        "g0_global": {
            "passed": g0_pass,
            "checks": g0_checks,
            "stationarity_drifts": drifts,
            "metrics": {
                "min_K_live": min_K_all,
                "max_fl_sweep_err": max_fl_all,
                "max_q_norm_err": max_qn_all,
                "max_sky_norm_err": max_sn_all,
                "max_frz_K_dev": max_frz_K_dev,
                "max_frz_dy": max_frz_dy,
                "max_frz_dy_diff_flat": max_frz_dy_diff_flat,
                "min_s_ff": min_s_ff_all,
            },
        },
        "holm_m7": gates_m7,
        "cb11_unsubtracted_companion": cb11_companion,
        "diagnostics": {
            "d0_near": _desc(d0n),
            "dp_near": _desc(dpn),
            "dm_near": _desc(dmn),
            "d0_far": _desc(d0f),
            "dp_far": _desc(dpf),
            "dm_far": _desc(dmf),
            "x_p_near": _desc(xpn),
            "x_m_near": _desc(xmn),
            "x_p_far": _desc(xpf),
            "x_m_far": _desc(xmf),
            "r_dip": _desc(r_dip),
            "s_b": _desc(s_b),
            "abs_s_b": _desc(np.abs(s_b)),
            "unsub_sum": _desc(unsub_sum),
            "v_mse_reduction": _desc(v_mse),
            "x_p_near_ff": _desc(xpn_ff),
            "x_m_near_ff": _desc(xmn_ff),
            "mean_ratio_near_over_far_p": float(mean_xpn / mean_xpf) if mean_xpf > 1e-12 else None,
            "mean_ratio_near_over_far_m": float(mean_xmn / mean_xmf) if mean_xmf < -1e-12 else None,
            "mean_live_over_ff_p": float(mean_xpn / mean_xpn_ff) if mean_xpn_ff > 1e-12 else None,
            "mean_live_over_ff_m": float(mean_xmn / mean_xmn_ff) if mean_xmn_ff < -1e-12 else None,
        },
        "deterministic": det,
    }
    if write_summary:
        _write_json_strict(out_dir / "summary.json", summary)
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    g = parser.add_mutually_exclusive_group(required=True)
    g.add_argument("--rehearsal", action="store_true", help="Run N=2 disjoint rehearsal dry-run")
    g.add_argument("--confirmatory", action="store_true", help="Run N=32 locked confirmatory study")
    g.add_argument("--audit-only", action="store_true", help="Re-verify and re-score existing receipts (read-only)")
    parser.add_argument("--out-dir", type=Path, default=None, help="Output directory for receipts")
    parser.add_argument("--workers", type=int, default=4, help="Parallel worker processes")
    parser.add_argument("--require-clean-git", action="store_true", help="Fail if coherence_bridge git tree is dirty")
    args = parser.parse_args()

    provenance = capture_pre_run_provenance()
    if args.require_clean_git and provenance["git_dirty"]:
        raise RuntimeError("Refusing to run with --require-clean-git on dirty coherence_bridge tree!")

    if args.audit_only:
        if args.out_dir is None:
            raise ValueError("--audit-only requires --out-dir")
        sum_path = args.out_dir / "summary.json"
        if not _verify_sidecar(sum_path):
            raise RuntimeError("summary.json sidecar SHA-256 verification failed!")
        existing = json.loads(sum_path.read_text(encoding="utf-8"))
        mode = existing["mode"]
        archived_prov = existing["provenance"]
        archived_clean_ok = (not bool(archived_prov.get("git_dirty", True))) if args.require_clean_git else True
        archived_bundle_ok = (
            archived_prov.get("pre_run_bundle_sha256") == provenance["pre_run_bundle_sha256"]
            and archived_prov.get("c99_sha256") == provenance["c99_sha256"]
            and archived_prov.get("namespace") == provenance["namespace"]
        )
        recomp = analyze_and_audit(
            args.out_dir,
            mode,
            provenance,
            args.require_clean_git,
            write_summary=False,
            expected_git_head=archived_prov["git_head"],
        )
        # Canonical full-summary comparison (substituting archived checkout git_head/git_dirty separately from current checkout validation)
        recomp_cmp = json.loads(json.dumps(recomp, sort_keys=True))
        recomp_cmp["provenance"] = archived_prov
        full_exact_match = (
            json.dumps(recomp_cmp, sort_keys=True, allow_nan=False)
            == json.dumps(existing, sort_keys=True, allow_nan=False)
        )
        p_max_diff = max(
            abs(recomp["holm_m7"][k]["p_holm"] - existing["holm_m7"][k]["p_holm"])
            for k in recomp["holm_m7"]
        )
        print(
            f"CB-012A READ-ONLY AUDIT ({mode}): verdict={recomp['verdict']} "
            f"G0={recomp['g0_global']['passed']} archived_clean={archived_clean_ok} "
            f"archived_bundle_ok={archived_bundle_ok} full_exact_match={full_exact_match} "
            f"max_p_holm_diff={p_max_diff:.2e}"
        )
        if not (
            full_exact_match
            and archived_clean_ok
            and archived_bundle_ok
            and p_max_diff < 1e-12
            and recomp["g0_global"]["passed"]
        ):
            sys.exit(1)
        return

    mode = "confirmatory" if args.confirmatory else "rehearsal"
    stages = STAGES_CONF if mode == "confirmatory" else STAGES_REH
    n_blocks = N_CONF_BLOCKS if mode == "confirmatory" else N_REH_BLOCKS
    out_dir = args.out_dir or (BRIDGE_DIR / "receipts" / ("cb-012a" if mode == "confirmatory" else "cb-012a-rehearsal"))
    out_dir.mkdir(parents=True, exist_ok=True)
    blocks_dir = out_dir / "blocks"
    blocks_dir.mkdir(parents=True, exist_ok=True)

    build_dir = Path(tempfile.gettempdir()) / f"cb12a_build_{se.C99_SHA256[:12]}"
    slib = se.compile_surf_engine(build_dir)
    ulib = su2e.compile_su2_engine(build_dir)

    print(f"[CB-012A] Starting {mode} (N={n_blocks}, workers={args.workers}, ns=0x{CB12A_NS:08X})")
    det, sky_h = run_deterministic_suite(slib, ulib)
    _write_json_strict(out_dir / "deterministic.json", det)
    print(
        f"[CB-012A] Stage 99 deterministic complete in {det['wall_seconds']}s: "
        f"sky_grad={det['skyrmion_heavy']['max_proj_grad']:.2e}, "
        f"flat_dy={det['flat_null']['dy']:.2e}, an_mirror_err={det['analytic_mirror_rel_err']:.2e}"
    )

    todo = []
    for bid in range(1, n_blocks + 1):
        bf = blocks_dir / f"block_{bid:02d}.json"
        if bf.exists() and _verify_sidecar(bf):
            prev = json.loads(bf.read_text(encoding="utf-8"))
            if (
                prev.get("pre_run_bundle_sha256") == provenance["pre_run_bundle_sha256"]
                and prev.get("git_head") == provenance["git_head"]
                and prev.get("mode") == mode
                and prev.get("stages") == stages
            ):
                print(f"[CB-012A] Resuming verified block {bid:02d}/{n_blocks:02d}")
                continue
        todo.append(bid)

    t_blocks = time.time()
    n_done = n_blocks - len(todo)
    if todo:
        with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as ex:
            futs = {
                ex.submit(run_one_block, bid, stages, sky_h, provenance, mode): bid
                for bid in todo
            }
            for fut in concurrent.futures.as_completed(futs):
                bid = futs[fut]
                rec = fut.result()
                bf = blocks_dir / f"block_{bid:02d}.json"
                _write_json_strict(bf, rec)
                n_done += 1
                # Zero interim peeking during confirmatory runs: emit ONLY block ID, completion count, and elapsed time!
                print(
                    f"[CB-012A] Completed {n_done:02d}/{n_blocks:02d} "
                    f"(block_id={bid:02d}, wall={rec['wall_seconds']:.1f}s)"
                )

    summary = analyze_and_audit(out_dir, mode, provenance, args.require_clean_git)
    print(
        f"[CB-012A] COMPLETE ({mode}) in {time.time() - t_blocks:.1f}s: "
        f"verdict={summary['verdict']} G0={summary['g0_global']['passed']}"
    )
    if mode == "confirmatory":
        for k, v in summary["holm_m7"].items():
            print(f"  {k}: p_raw={v['p_raw']:.3e} p_holm={v['p_holm']:.3e}")


if __name__ == "__main__":
    main()
