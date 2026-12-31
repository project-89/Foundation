#!/usr/bin/env python3
"""CB-012B Provenance-Bound Study Driver & Clean-Git Auditor (v2.0.1):
Finite-Temperature Multi-Reservoir Living-Bond Thermodynamics, Cyclic Active-Cloak
Refrigeration & Surfing Work Bounds, and Quenched-Landscape 3D Knot Surfing.

Modes:
  --rehearsal            Disjoint 2-block mechanical/control smoke run (stages 91..93)
  --confirmatory         Locked 16-block confirmatory campaign (stages 11..13, auto clean-Git)
  --audit-only           Read-only cryptographic & full canonical statistical/verdict audit
  --require-clean-git    Abort if `experiments/physics/coherence_bridge/` has uncommitted edits
  --out-dir PATH         Custom receipt directory (default: receipts/cb-012b or cb-012b-rehearsal-v201)
  --workers K            Parallel worker pool for independent blocks (default: 6)

Zero edits to CB-001..CB-013. Disjoint Philox-4x32-10 namespace: `0xCB12B000`.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import ctypes
from hashlib import sha256
import json
import math
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time
from typing import Any

import numpy as np
from scipy.special import i0e, i1e
from scipy.stats import binomtest, wilcoxon

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import su2_controls as su2c  # noqa: E402
import su2_engine as su2e  # noqa: E402
import thermo_engine as te  # noqa: E402

EXPERIMENT_ID = "CB-012B"
PROTOCOL_VERSION = "2.0.1"
NAMESPACE_HEX = "0xCB12B000"
STAGES_CONF = {"p1_ness": 11, "p2_cyc": 12, "p3_sky": 13}
STAGES_REH = {"p1_ness": 91, "p2_cyc": 92, "p3_sky": 93}
STAGE_DET = 99
ALPHA_FAMILY = 0.05

BUNDLE_REL_FILES = [
    "cb-012b.md",
    "LivingBondThermodynamics.lean",
    "receipts/lean-012b.log",
    "thermo_engine.py",
    "thermo_study.py",
    "su2_engine.py",
    "su2_controls.py",
]

# --- Pillar 1 & 3 Locked Parameters (L = 24 periodic 3D cubic lattice) ---
L_BOX = 24
CORE_CX, CORE_CY, CORE_CZ = 0, L_BOX - 4, 0
CORE_RC = 3.0
EXT_R_MIN = 3.5
EXT_R_MAX = 6.5
REM_R_MIN = 9.0

BETA_NEAR = 2.30
BETA_FAR = 5.00
KAPPA_ELASTIC = 0.50
KAPPA_MICRO = 0.00
KAPPA_CB13_SENS = [0.0, 0.003117, 0.10, 0.50]

K_INIT_NEAR = 1.09
K_INIT_FAR = 1.72
K_INIT_MICRO = 1.71

P1_EQ_CYC = 200
P1_PROD_CYC = 360

DELTA_HALF = 0.05
DELTA_BASE = 0.10
SKY_SRC_E0 = 40.0

# --- Pillar 2 Locked Parameters (L = 8 periodic 3D cubic lattice) ---
L_CYC = 8
CYC_N_RAMP = 16
CYC_SW_STEP = 18
CYC_N_WARM = 4
CYC_N_PROD = 8

DELTA_REF = 0.06
DELTA_ENG = 0.35
DELTA_MATCH = 0.16
LAM_HI_NEAR = 0.80
LAM_HI_MICRO_REF = 1.00
LAM_HI_MICRO_ENG = 1.80
LAM_HI_MATCH = 1.20

BETA_3B_H = 2.30
BETA_3B_M = 2.55
BETA_3B_C = 3.20
LAM_3B_LO = 0.00
LAM_3B_MID = 0.70
LAM_3B_HI = 1.00

# --- Pillar 3 Locked Skyrmion Parameters ---
SKY_E4 = 24.0
SKY_M2 = 0.14
SKY_R0 = 3.8
SKY_DT = 0.02
SKY_STEPS = 400
F_LOAD_WORK = 0.45
F_LOAD_OVER = 3.50

# Lean 4 expected theorems (all 20 in v2.0.0)
LEAN_EXPECTED_THEOREMS = [
    "joint_two_reservoir_clausius",
    "joint_ness_second_law_nonneg",
    "joint_ness_second_law_strict_pos",
    "equilibrium_zero_entropy_production",
    "path_kl_divergence_nonneg",
    "cloak_refrigeration_dissipation_identity",
    "cloak_refrigeration_power_bound",
    "cloak_cop_carnot_bound",
    "carnot_cop_gt_one_iff",
    "net_surfing_work_dissipation_identity",
    "net_surfing_work_two_bath_bound",
    "purely_thermal_surfing_carnot_bound",
    "net_surfing_work_multibath_identity",
    "net_surfing_work_multibath_bound",
    "refrigerate_then_surf_finite_endpoint_identity",
    "refrigerate_then_surf_closure_identity",
    "refrigerate_then_surf_zero_free_work",
    "refrigerate_then_surf_strict_dissipation_gap",
    "clifford_clr_gradient_flow_identity",
    "clifford_clr_mobility_pos",
]


# =============================================================================
# 0. Provenance, Strict JSON, Geometry & Statistical Helpers
# =============================================================================

def _dp(arr: np.ndarray | None) -> Any:
    if arr is None:
        return ctypes.POINTER(ctypes.c_double)()
    return arr.ctypes.data_as(ctypes.POINTER(ctypes.c_double))


def _ip(arr: np.ndarray | None) -> Any:
    if arr is None:
        return ctypes.POINTER(ctypes.c_int)()
    return arr.ctypes.data_as(ctypes.POINTER(ctypes.c_int))


def _sha256_file(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def _safe_pos_ratio(num: float | None, den: float | None) -> float | None:
    if num is None or den is None:
        return None
    if not (math.isfinite(num) and math.isfinite(den)) or den <= 0.0:
        return None
    return float(num / den)


def compute_bundle_provenance() -> dict[str, Any]:
    file_hashes: dict[str, str] = {}
    h_all = sha256()
    for rel in BUNDLE_REL_FILES:
        p = HERE / rel
        d = _sha256_file(p)
        file_hashes[rel] = d
        h_all.update(f"{rel}:{d}\n".encode("utf-8"))
    return {
        "bundle_files": list(BUNDLE_REL_FILES),
        "file_sha256": file_hashes,
        "pre_run_bundle_sha256": h_all.hexdigest(),
        "c99_sha256": te.C99_SHA256,
    }


def _git_info() -> tuple[str, bool]:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=str(HERE), text=True).strip()
    st = subprocess.check_output(["git", "status", "--porcelain", "--", "."], cwd=str(HERE), text=True).strip()
    return head, (len(st) > 0)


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


def _write_json_strict(path: Path, payload: Any) -> str:
    if not _all_finite(payload):
        raise RuntimeError(f"Non-finite number encountered before writing {path.name}")
    txt = json.dumps(payload, indent=2, sort_keys=True, allow_nan=False) + "\n"
    if "/Users/" in txt:
        raise RuntimeError(f"Refusing to write host /Users/ path into {path.name}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(txt, encoding="utf-8")
    digest = sha256(txt.encode("utf-8")).hexdigest()
    (path.parent / f"{path.name}.sha256").write_text(f"{digest}  {path.name}\n", encoding="utf-8")
    return digest


def _verify_sidecar(path: Path) -> bool:
    sc = path.parent / f"{path.name}.sha256"
    if not (path.exists() and sc.exists()):
        return False
    expected = sc.read_text(encoding="utf-8").strip().split()[0]
    return _sha256_file(path) == expected


def _strip_lean_comments(src: str) -> str:
    src = re.sub(r"/-.*?-/", "", src, flags=re.S)
    src = re.sub(r"--[^\n]*", "", src)
    return src


def verify_lean_receipt() -> dict[str, Any]:
    log_path = HERE / "receipts" / "lean-012b.log"
    lean_path = HERE / "LivingBondThermodynamics.lean"
    if not (log_path.exists() and lean_path.exists()):
        return {"ok": False, "reason": "missing lean file or receipt"}
    txt = log_path.read_text(encoding="utf-8")
    lean_body = _strip_lean_comments(lean_path.read_text(encoding="utf-8"))
    has_sorry = ("sorryAx" in txt) or bool(re.search(r"\bsorry\b", lean_body))
    found = [t for t in LEAN_EXPECTED_THEOREMS if f"CoherenceBridge.LivingBondThermodynamics.{t}" in txt]
    return {
        "ok": (not has_sorry) and (len(found) == len(LEAN_EXPECTED_THEOREMS)),
        "verified_theorems": len(found),
        "expected_theorems": len(LEAN_EXPECTED_THEOREMS),
        "has_sorry": has_sorry,
        "lean_sha256": _sha256_file(lean_path),
        "log_sha256": _sha256_file(log_path),
    }


def _exact_wood_moments(kappa: float) -> tuple[float, float]:
    m1 = float(i0e(kappa) / i1e(kappa) - 2.0 / kappa)
    m2 = float(1.0 - 3.0 * m1 / kappa)
    return m1, m2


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


def roll_skyrmion_g3(g_3N: np.ndarray, L: int, cy_target: int) -> np.ndarray:
    return np.ascontiguousarray(np.roll(g_3N.reshape(3, L, L, L), cy_target, axis=2).reshape(-1), dtype=np.float64)


def make_analytic_antibowl(L: int, amp: float = 0.06, y_off: float = 4.5, sigma: float = 3.5) -> np.ndarray:
    s3 = np.ones((3, L, L, L), dtype=np.float64)
    coords = np.arange(L, dtype=np.float64)
    inv2s2 = 1.0 / (2.0 * sigma * sigma)
    for d in range(3):
        X, Y, Z = np.meshgrid(coords, coords, coords, indexing="ij")
        if d == 0:
            X = X + 0.5
        elif d == 1:
            Y = Y + 0.5
        else:
            Z = Z + 0.5
        dx = (X + 0.5 * L) % L - 0.5 * L
        dy = (Y + y_off + 0.5 * L) % L - 0.5 * L
        dz = (Z + 0.5 * L) % L - 0.5 * L
        s3[d] = 1.0 + amp * np.exp(-(dx * dx + dy * dy + dz * dz) * inv2s2)
    return np.ascontiguousarray(s3.reshape(-1), dtype=np.float64)


def _parse_p1_diag(d24: np.ndarray, mode: int) -> dict[str, Any]:
    nonrecip = (mode == 1)
    return {
        "thermo_status": "inapplicable_nonreciprocal_intervention" if nonrecip else "hamiltonian_ldb",
        "QC_q_cyc": float(d24[0]), "QC_K_cyc": float(d24[1]),
        "QH_q_cyc": float(d24[2]), "QH_K_cyc": float(d24[3]),
        "JQ_q_cyc": float(d24[4]), "JQ_K_cyc": float(d24[5]), "JQ_tot_cyc": float(d24[6]),
        "Sigma_med_cyc": None if nonrecip else float(d24[7]),
        "Sigma_flow_cyc": None if nonrecip else float(d24[8]),
        "clausius_err": None if nonrecip else float(d24[9]),
        "max_fl_err": None if nonrecip else float(d24[10]),
        "dH_cyc": None if nonrecip else float(d24[11]), "JQ_h1": float(d24[12]), "JQ_h2": float(d24[13]),
        "min_K_mean": float(d24[14]), "max_K_mean": float(d24[15]),
        "min_K_inst": float(d24[16]), "max_K_inst": float(d24[17]),
        "max_q_norm_err": float(d24[18]), "acc_k": float(d24[19]),
        "beta_C": float(d24[20]), "beta_H": float(d24[21]),
        "P_rev_cyc": None if nonrecip else float(d24[22]),
        "QH_tot_cyc": float(d24[23]),
    }


def _parse_p2_2b(d16: np.ndarray, mode: str) -> dict[str, Any]:
    Qc, Qh, Won, Wext = float(d16[0]), float(d16[1]), float(d16[2]), float(d16[3])
    dH_cyc = float(d16[4])
    bC, bH = float(d16[13]), float(d16[14])
    T_c, T_h = 1.0 / bC, 1.0 / bH
    W_maint = Won if mode == "fridge" else 0.0
    W_load = Wext if mode == "engine" else 0.0
    published_fl_err = abs((Qc + Qh + W_maint - W_load) - dH_cyc)
    K_lo, K_hi = float(d16[8]), float(d16[9])
    out: dict[str, Any] = {
        "machine_role": mode,
        "Q_c": Qc, "Q_h": Qh, "W_on": Won, "W_maint": W_maint, "W_load": W_load,
        "dH_cyc": dH_cyc, "Sigma_med": float(d16[5]), "Sigma_flow": float(d16[6]),
        "max_fl_err": float(d16[7]), "published_fl_err": float(published_fl_err),
        "K_lo": K_lo, "K_hi": K_hi, "K_cyc_min": float(min(K_lo, K_hi)),
        "dK_cyc": float(d16[10]), "frac_K_lt_02": float(d16[11]),
        "max_q_norm_err": float(d16[12]),
        "beta_C": bC, "beta_H": bH, "half_window_W_drift": float(d16[15]),
    }
    if mode == "fridge":
        cop_c = T_c / (T_h - T_c)
        out["COP"] = _safe_pos_ratio(Qc, W_maint)
        out["COP_Carnot"] = cop_c
        out["P_cloak_min_rev"] = Qc * (T_h / T_c - 1.0)
        out["fridge_id_err"] = abs((W_maint - Qc * (T_h / T_c - 1.0)) - T_h * out["Sigma_flow"])
    else:
        eta_c = 1.0 - T_c / T_h
        out["eta"] = _safe_pos_ratio(W_load, Qh)
        out["eta_Carnot"] = eta_c
        out["W_load_max_rev"] = Qh * eta_c
        out["engine_id_err"] = abs((Qh * eta_c - W_load) - T_c * out["Sigma_flow"])
    return out


def _parse_p2_3b(d16: np.ndarray) -> dict[str, Any]:
    Qc, Qm, Qh, W_load, dH_cyc = float(d16[0]), float(d16[1]), float(d16[2]), float(d16[3]), float(d16[4])
    return {
        "Q_c": Qc, "Q_m": Qm, "Q_h": Qh,
        "W_load": W_load, "dH_cyc": dH_cyc,
        "Sigma_med": float(d16[5]), "Sigma_flow": float(d16[6]),
        "rhs_multibath_bound": float(d16[7]), "multibath_id_err": float(d16[8]),
        "max_fl_err": float(d16[9]),
        "published_fl_err": float(abs((Qc + Qm + Qh - W_load) - dH_cyc)),
        "Kmean_min": float(d16[10]), "max_q_norm_err": float(d16[11]),
        "beta_C": float(d16[12]), "beta_M": float(d16[13]), "beta_H": float(d16[14]),
        "margin_bound_minus_W": float(d16[15]),
    }


def _parse_p2_mixed(d16: np.ndarray) -> dict[str, Any]:
    Qc, Qh, Wm, Wl, dH_cyc = float(d16[0]), float(d16[1]), float(d16[2]), float(d16[3]), float(d16[4])
    return {
        "Q_c": Qc, "Q_h": Qh, "W_maint": Wm, "W_load": Wl,
        "dH_cyc": dH_cyc, "Sigma_med": float(d16[5]), "Sigma_flow": float(d16[6]),
        "rhs_two_bath_bound": float(d16[7]), "mixed_id_err": float(d16[8]),
        "max_fl_err": float(d16[9]),
        "published_fl_err": float(abs((Qc + Qh + Wm - Wl) - dH_cyc)),
        "Kmean_min": float(d16[10]), "max_q_norm_err": float(d16[11]),
        "beta_C": float(d16[12]), "beta_H": float(d16[13]),
        "W_net": float(d16[14]), "margin_bound_minus_Wnet": float(d16[15]),
    }


def _parse_sky(d12: np.ndarray) -> dict[str, Any]:
    return {
        "y0": float(d12[0]), "ye": float(d12[1]), "dy": float(d12[2]),
        "Vload0": float(d12[3]), "Vloade": float(d12[4]), "W_load_sky": float(d12[5]),
        "dH_rel": float(d12[6]), "max_ne": float(d12[7]),
        "B0": int(round(float(d12[8]))), "Be": int(round(float(d12[9]))),
        "T_kin": float(d12[10]), "W0_norm": float(d12[11]),
    }


def _compute_coupled_closure(m_ref: dict[str, Any], m_eng: dict[str, Any], beta_h: float, delta: float) -> dict[str, Any]:
    Q_rej_R = -float(m_ref["Q_h"])
    alpha_scale = _safe_pos_ratio(Q_rej_R, float(m_eng["Q_h"]))
    if alpha_scale is None:
        return {
            "Q_rej_R": float(Q_rej_R),
            "alpha_scale": None,
            "W_maint_R": float(m_ref["W_maint"]),
            "W_load_coupled": None,
            "recovery_fraction": None,
            "closure_id_err": 1e9,
        }
    W_load_coupled = alpha_scale * float(m_eng["W_load"])
    T_c_m = 1.0 / (beta_h * (1.0 + delta))
    T_h_m = 1.0 / beta_h
    # Exact Lean 4 `refrigerate_then_surf_finite_endpoint_identity` check
    lhs_cl = (float(m_ref["W_maint"]) - float(m_ref["dH_cyc"])) - (
        W_load_coupled + alpha_scale * float(m_eng["dH_cyc"])
    )
    rhs_cl = T_c_m * (float(m_ref["Sigma_med"]) + alpha_scale * float(m_eng["Sigma_med"])) + (
        1.0 - T_c_m / T_h_m
    ) * (Q_rej_R - alpha_scale * float(m_eng["Q_h"]))
    return {
        "Q_rej_R": float(Q_rej_R),
        "alpha_scale": float(alpha_scale),
        "W_maint_R": float(m_ref["W_maint"]),
        "W_load_coupled": float(W_load_coupled),
        "recovery_fraction": _safe_pos_ratio(W_load_coupled, float(m_ref["W_maint"])),
        "closure_id_err": float(abs(lhs_cl - rhs_cl)),
    }


def _holm_adjust(raw_p: dict[str, float]) -> dict[str, float]:
    keys = sorted(raw_p.keys(), key=lambda k: (raw_p[k], k))
    m = len(keys)
    adj: dict[str, float] = {}
    running = 0.0
    for idx, k in enumerate(keys):
        val = min(1.0, (m - idx) * float(raw_p[k]))
        running = max(running, val)
        adj[k] = running
    return adj


def _wilcoxon_one_sided_gt(vals: list[float]) -> float:
    arr = np.array(vals, dtype=np.float64)
    if np.all(arr == 0.0):
        return 1.0
    res = wilcoxon(arr, zero_method="wilcox", alternative="greater", method="exact")
    return float(res.pvalue)


def _sym_drift(h1: float, h2: float) -> float:
    denom = max(0.5 * (abs(h1) + abs(h2)), 1e-12)
    return abs(h2 - h1) / denom


def _tstat_zero(vals: list[float]) -> float | None:
    arr = np.array(vals, dtype=np.float64)
    if len(arr) < 2:
        return None
    sd = float(np.std(arr, ddof=1))
    if sd <= 1e-15:
        return 0.0 if abs(float(np.mean(arr))) <= 1e-15 else None
    return float(np.mean(arr) / (sd / math.sqrt(len(arr))))


# =============================================================================
# 1. Stage 99 Deterministic & Fixed-Key Control Suite
# =============================================================================

def run_stage99(
    tlib: ctypes.CDLL, ulib: ctypes.CDLL, cache_binding: dict[str, Any]
) -> tuple[dict[str, Any], dict[str, Any]]:
    t0 = time.time()

    # 1. Dense off-grid U_clr Hermite table (h = 0.002) vs true 16-pt composite Gauss-Legendre
    offgrid_pts: list[float] = []
    # Exact bin midpoints (j*0.002 + 0.001) & quarter-points (j*0.002 + 0.0005 / 0.0015)
    for base in [0.02, 0.024, 0.05, 0.10, 0.25, 0.50, 0.75, 1.00, 1.38, 1.75, 2.50, 4.00, 8.00, 15.00, 19.496]:
        offgrid_pts.extend([base + 0.0005, base + 0.0010, base + 0.0015])
    # Irrational-shifted log-spaced points across (0.02, 19.5)
    for lv in np.geomspace(0.022, 19.45, 32):
        kv = float(lv) + (math.pi * 1e-4)
        if 0.02 < kv < 19.5:
            offgrid_pts.append(kv)
    u_rel_errs = []
    u_abs_errs = []
    for kv in offgrid_pts:
        u_fast = float(tlib.U_clr_fast_cb12b(kv))
        u_dir = float(tlib.U_clr_direct_gl_cb12b(kv))
        ae = abs(u_fast - u_dir)
        u_abs_errs.append(ae)
        u_rel_errs.append(ae / max(abs(u_dir), 1.0))
    max_u_rel_err = float(max(u_rel_errs))
    max_u_abs_err = float(max(u_abs_errs))

    # 2. Wood (1994) S^3 Gibbs sampler unit check
    wood_rows = []
    for idx_k, kap in enumerate([0.5, 2.0, 5.0, 15.0, 30.0]):
        k0, k1 = te.make_cb12b_philox_key(STAGE_DET, 0, idx_k + 1)
        out7 = np.zeros(7, dtype=np.float64)
        tlib.verify_wood_s3_sampler_cb12b(kap, 131072, k0, k1, _dp(out7))
        m1_ex, m2_ex = _exact_wood_moments(kap)
        z_err = abs(float(out7[0]) - m1_ex) / max(float(out7[6]), 1e-12)
        wood_rows.append({
            "kappa": kap, "mean_t": float(out7[0]), "exact_m1": m1_ex, "z_err": float(z_err),
            "m2_abs_err": abs(float(out7[1]) - m2_ex),
            "max_orth_mean": float(out7[2]), "max_orth_var_err": float(out7[3]),
            "max_orth_cov": float(out7[4]), "max_norm_err": float(out7[5]),
        })

    # 3. MALA-CLR (mobility M(K) = eta * R_SU2(K)) vs Symmetric MH equilibrium equivalence (L=8)
    k0_m, k1_m = te.make_cb12b_philox_key(STAGE_DET, 0, 20)
    k0_r, k1_r = te.make_cb12b_philox_key(STAGE_DET, 0, 21)
    out_mala = np.zeros(8, dtype=np.float64)
    out_rw = np.zeros(8, dtype=np.float64)
    tlib.verify_mala_clr_equiv_cb12b(8, 3.0, 0.50, 0.35, 0.12, 1, 150, 400, k0_m, k1_m, _dp(out_mala))
    tlib.verify_mala_clr_equiv_cb12b(8, 3.0, 0.50, 0.35, 0.12, 0, 150, 400, k0_r, k1_r, _dp(out_rw))
    mala_rel_diff_K = abs(float(out_mala[0]) - float(out_rw[0])) / max(float(out_rw[0]), 1e-12)
    mala_rel_diff_c = abs(float(out_mala[1]) - float(out_rw[1])) / max(float(out_rw[1]), 1e-12)
    mala_check = {
        "K_mala": float(out_mala[0]), "K_rw": float(out_rw[0]), "rel_diff_K": float(mala_rel_diff_K),
        "c_mala": float(out_mala[1]), "c_rw": float(out_rw[1]), "rel_diff_c": float(mala_rel_diff_c),
        "fl_mala": float(out_mala[2]), "fl_rw": float(out_rw[2]),
        "acc_mala": float(out_mala[3]), "acc_rw": float(out_rw[3]),
    }

    # 4. Paired living + frozen-K kappa_K sensitivity band across CB-013 -> CB-011 (L=16, beta=5.0)
    mask16 = build_sphere_mask(16, 0, 12, 0, 2.5)
    sh16 = build_shell_indices(16, 0, 12, 0, mask16)
    M3_16 = 3 * 16**3
    kappa_sens = []
    for ik, kap in enumerate(KAPPA_CB13_SENS):
        k0_s, k1_s = te.make_cb12b_philox_key(STAGE_DET, 0, 40 + ik)
        Km0, cm0, d0 = np.zeros(M3_16), np.zeros(M3_16), np.zeros(24)
        Kmp, cmp_, dp_ = np.zeros(M3_16), np.zeros(M3_16), np.zeros(24)
        tlib.run_living_two_bath_ness_cb12b(
            16, BETA_FAR, 0.0, kap, 2, K_INIT_FAR, 80, 160, _ip(mask16), _dp(None),
            k0_s, k1_s, _dp(Km0), _dp(None), _dp(None), _dp(cm0), _dp(d0)
        )
        tlib.run_living_two_bath_ness_cb12b(
            16, BETA_FAR, DELTA_BASE, kap, 2, K_INIT_FAR, 80, 160, _ip(mask16), _dp(None),
            k0_s, k1_s, _dp(Kmp), _dp(None), _dp(None), _dp(cmp_), _dp(dp_)
        )
        p0, pp = _parse_p1_diag(d0, 2), _parse_p1_diag(dp_, 2)
        Keq = float(np.mean(Km0[sh16["rem"]]))
        G_core = (
            (float(np.mean(Kmp[sh16["core"]])) - float(np.mean(Kmp[sh16["rem"]])))
            - (float(np.mean(Km0[sh16["core"]])) - Keq)
        ) / Keq

        # Paired strict frozen-K comparator at identical (k0_s, k1_s, K_clamp=Keq)
        Kf0, cf0, df0 = np.zeros(M3_16), np.zeros(M3_16), np.zeros(24)
        Kfp, cfp, dfp = np.zeros(M3_16), np.zeros(M3_16), np.zeros(24)
        tlib.run_living_two_bath_ness_cb12b(
            16, BETA_FAR, 0.0, kap, 0, Keq, 80, 160, _ip(mask16), _dp(None),
            k0_s, k1_s, _dp(Kf0), _dp(None), _dp(None), _dp(cf0), _dp(df0)
        )
        tlib.run_living_two_bath_ness_cb12b(
            16, BETA_FAR, DELTA_BASE, kap, 0, Keq, 80, 160, _ip(mask16), _dp(None),
            k0_s, k1_s, _dp(Kfp), _dp(None), _dp(None), _dp(cfp), _dp(dfp)
        )
        pf0, pfp = _parse_p1_diag(df0, 0), _parse_p1_diag(dfp, 0)
        G_core_frz = (
            (float(np.mean(Kfp[sh16["core"]])) - float(np.mean(Kfp[sh16["rem"]])))
            - (float(np.mean(Kf0[sh16["core"]])) - float(np.mean(Kf0[sh16["rem"]])))
        ) / Keq
        kappa_sens.append({
            "kappa_K": float(kap), "K_eq": Keq,
            "G_core_paired": float(G_core), "G_core_frz": float(G_core_frz),
            "JQ_q": pp["JQ_q_cyc"], "JQ_K": pp["JQ_K_cyc"], "JQ_tot": pp["JQ_tot_cyc"],
            "JQ_frz_q": pfp["JQ_q_cyc"], "JQ_frz_K": pfp["JQ_K_cyc"], "JQ_frz_tot": pfp["JQ_tot_cyc"],
            "Sigma_flow": pp["Sigma_flow_cyc"], "Sigma_flow_frz": pfp["Sigma_flow_cyc"],
            "max_fl_err": max(p0["max_fl_err"], pp["max_fl_err"], pf0["max_fl_err"], pfp["max_fl_err"]),
            "clausius_err": max(p0["clausius_err"], pp["clausius_err"], pf0["clausius_err"], pfp["clausius_err"]),
            "min_K_mean": min(p0["min_K_mean"], pp["min_K_mean"], pf0["min_K_mean"], pfp["min_K_mean"]),
        })

    # 5. Canonical Heavy B=-1 Skyrmion & deterministic periodic-load controls
    sky_h = su2c.build_canonical_skyrmion(
        ulib, L=L_BOX, e4=SKY_E4, m2=SKY_M2, R0=SKY_R0, n_steps=3200, dt=0.0035
    )
    qh = np.ascontiguousarray(sky_h["q"].reshape(-1), dtype=np.float64)
    s_flat = np.ones(3 * L_BOX**3, dtype=np.float64)
    s_anti = make_analytic_antibowl(L_BOX, amp=0.06, y_off=4.5, sigma=3.5)

    def _run_sky_det(s3: np.ndarray, fload: float) -> dict[str, Any]:
        d12 = np.zeros(12, dtype=np.float64)
        tlib.run_loaded_skyrmion_cb12b(L_BOX, SKY_E4, SKY_M2, fload, _dp(s3), 1, _dp(qh), SKY_DT, SKY_STEPS, _dp(d12))
        return _parse_sky(d12)

    sky_flat_0 = _run_sky_det(s_flat, 0.0)
    sky_flat_load = _run_sky_det(s_flat, F_LOAD_WORK)
    sky_flat_over = _run_sky_det(s_flat, F_LOAD_OVER)
    sky_anti_0 = _run_sky_det(s_anti, 0.0)
    sky_anti_load = _run_sky_det(s_anti, F_LOAD_WORK)
    sky_anti_over = _run_sky_det(s_anti, F_LOAD_OVER)

    # Skyrmion bond source for Pillar 1 cloaking arm (precomputed once deterministically)
    sky_src_raw = su2c.compute_skyrmion_sources_for_Keq(ulib, sky_h, K_INIT_NEAR, E_target=SKY_SRC_E0)
    g_sky_shifted = roll_skyrmion_g3(
        np.ascontiguousarray(sky_src_raw["g_phys"].reshape(-1), dtype=np.float64), L_BOX, CORE_CY
    )

    lean_info = verify_lean_receipt()
    stage99_payload = {
        "stage_id": STAGE_DET,
        "cache_binding": cache_binding,
        "elapsed_s": float(time.time() - t0),
        "lean_companion": lean_info,
        "u_clr_n_points": len(offgrid_pts),
        "u_clr_max_rel_err": max_u_rel_err,
        "u_clr_max_abs_err": max_u_abs_err,
        "wood_s3_checks": wood_rows,
        "mala_clr_equivalence": mala_check,
        "kappa_K_sensitivity": kappa_sens,
        "skyrmion_canonical": {
            "max_proj_grad": float(sky_h["max_proj_grad"]),
            "B_t1_diags": [int(x) for x in sky_h["B_t1_diags"]],
            "B_t2_diags": [int(x) for x in sky_h["B_t2_diags"]],
            "E_tot": float(sky_h["E_tot"]),
            "g_sky_sum": float(np.sum(g_sky_shifted)),
            "g_sky_max": float(np.max(g_sky_shifted)),
        },
        "skyrmion_load_controls": {
            "flat_zero": sky_flat_0,
            "flat_loaded": sky_flat_load,
            "flat_overloaded": sky_flat_over,
            "antibowl_zero": sky_anti_0,
            "antibowl_loaded": sky_anti_load,
            "antibowl_overloaded": sky_anti_over,
        },
    }
    runtime_assets = {
        "qh": qh,
        "g_sky_shifted": g_sky_shifted,
    }
    return stage99_payload, runtime_assets


# =============================================================================
# 2. Independent Stochastic Block Worker (All 3 Pillars)
# =============================================================================

def run_single_block(
    block_id: int,
    stages: dict[str, int],
    qh: np.ndarray,
    g_sky_shifted: np.ndarray,
    cache_binding: dict[str, Any],
) -> dict[str, Any]:
    t0 = time.time()
    tlib = te.compile_thermo_engine()

    M3 = 3 * L_BOX**3
    cold_mask = build_sphere_mask(L_BOX, CORE_CX, CORE_CY, CORE_CZ, CORE_RC)
    shells = build_shell_indices(L_BOX, CORE_CX, CORE_CY, CORE_CZ, cold_mask)

    # -------------------------------------------------------------------------
    # PILLAR 1: Finite-T Multi-Reservoir Living (q, K) NESS Calorimetry (L=24)
    # -------------------------------------------------------------------------
    def _run_p1(
        beta_h: float, delta: float, kappa_K: float, mode: int, K_clamp: float,
        sub_tag: int, g_src: np.ndarray | None = None, keep_K: bool = False
    ) -> dict[str, Any]:
        k0, k1 = te.make_cb12b_philox_key(stages["p1_ness"], block_id, sub_tag)
        Km = np.zeros(M3, dtype=np.float64)
        Kh1 = np.zeros(M3, dtype=np.float64)
        Kh2 = np.zeros(M3, dtype=np.float64)
        cm = np.zeros(M3, dtype=np.float64)
        d24 = np.zeros(24, dtype=np.float64)
        tlib.run_living_two_bath_ness_cb12b(
            L_BOX, beta_h, delta, kappa_K, mode, K_clamp,
            P1_EQ_CYC, P1_PROD_CYC, _ip(cold_mask), _dp(g_src),
            k0, k1, _dp(Km), _dp(Kh1), _dp(Kh2), _dp(cm), _dp(d24)
        )
        diag = _parse_p1_diag(d24, mode)
        res: dict[str, Any] = {
            "diag": diag,
            "K_core": float(np.mean(Km[shells["core"]])),
            "K_ext": float(np.mean(Km[shells["ext"]])),
            "K_rem": float(np.mean(Km[shells["rem"]])),
            "K_core_h1": float(np.mean(Kh1[shells["core"]])),
            "K_rem_h1": float(np.mean(Kh1[shells["rem"]])),
            "K_ext_h1": float(np.mean(Kh1[shells["ext"]])),
            "K_core_h2": float(np.mean(Kh2[shells["core"]])),
            "K_rem_h2": float(np.mean(Kh2[shells["rem"]])),
            "K_ext_h2": float(np.mean(Kh2[shells["ext"]])),
            "c_core": float(np.mean(cm[shells["core"]])),
            "c_rem": float(np.mean(cm[shells["rem"]])),
        }
        if keep_K:
            res["_K_mean"] = Km
        return res

    # NEAR regime (beta=2.30, kappa_K=0.50, CRN sub_tag=1)
    near_00 = _run_p1(BETA_NEAR, 0.0, KAPPA_ELASTIC, 2, K_INIT_NEAR, 1, keep_K=True)
    Keq_near = near_00["K_rem"]
    near_p5 = _run_p1(BETA_NEAR, +DELTA_HALF, KAPPA_ELASTIC, 2, K_INIT_NEAR, 1)
    near_p10 = _run_p1(BETA_NEAR, +DELTA_BASE, KAPPA_ELASTIC, 2, K_INIT_NEAR, 1, keep_K=True)
    near_m10 = _run_p1(BETA_NEAR, -DELTA_BASE, KAPPA_ELASTIC, 2, K_INIT_NEAR, 1)

    near_frz_00 = _run_p1(BETA_NEAR, 0.0, KAPPA_ELASTIC, 0, Keq_near, 1)
    near_frz_p5 = _run_p1(BETA_NEAR, +DELTA_HALF, KAPPA_ELASTIC, 0, Keq_near, 1)
    near_frz_p10 = _run_p1(BETA_NEAR, +DELTA_BASE, KAPPA_ELASTIC, 0, Keq_near, 1)
    near_frz_m10 = _run_p1(BETA_NEAR, -DELTA_BASE, KAPPA_ELASTIC, 0, Keq_near, 1)

    near_1w_00 = _run_p1(BETA_NEAR, 0.0, KAPPA_ELASTIC, 1, Keq_near, 1, keep_K=True)
    near_1w_p10 = _run_p1(BETA_NEAR, +DELTA_BASE, KAPPA_ELASTIC, 1, Keq_near, 1, keep_K=True)

    # Note: for g_sky_shifted with frozen K == Keq_near, sum_e g_e K_e is an additive constant,
    # so near_frz_00 and near_frz_p10 are the exact strict frozen-K comparators for sky_only & sky_cloak.
    sky_only = _run_p1(BETA_NEAR, 0.0, KAPPA_ELASTIC, 2, K_INIT_NEAR, 1, g_src=g_sky_shifted, keep_K=True)
    sky_cloak = _run_p1(BETA_NEAR, +DELTA_BASE, KAPPA_ELASTIC, 2, K_INIT_NEAR, 1, g_src=g_sky_shifted, keep_K=True)

    # FAR regime (beta=5.00, kappa_K=0.50, CRN sub_tag=2)
    far_00 = _run_p1(BETA_FAR, 0.0, KAPPA_ELASTIC, 2, K_INIT_FAR, 2, keep_K=True)
    Keq_far = far_00["K_rem"]
    far_p10 = _run_p1(BETA_FAR, +DELTA_BASE, KAPPA_ELASTIC, 2, K_INIT_FAR, 2, keep_K=True)
    far_frz_00 = _run_p1(BETA_FAR, 0.0, KAPPA_ELASTIC, 0, Keq_far, 2)
    far_frz_p10 = _run_p1(BETA_FAR, +DELTA_BASE, KAPPA_ELASTIC, 0, Keq_far, 2)

    # CB13_MICRO regime (beta=5.00, kappa_K=0.00, CRN sub_tag=3 — pure zero-bare-kappa_K)
    micro_00 = _run_p1(BETA_FAR, 0.0, KAPPA_MICRO, 2, K_INIT_MICRO, 3)
    Keq_micro = micro_00["K_rem"]
    micro_p10 = _run_p1(BETA_FAR, +DELTA_BASE, KAPPA_MICRO, 2, K_INIT_MICRO, 3)
    micro_frz_00 = _run_p1(BETA_FAR, 0.0, KAPPA_MICRO, 0, Keq_micro, 3)
    micro_frz_p10 = _run_p1(BETA_FAR, +DELTA_BASE, KAPPA_MICRO, 0, Keq_micro, 3)

    # Compute paired Pillar 1 observables (strictly fail-closed ratios)
    def _paired_G(arm: dict[str, Any], base: dict[str, Any], Keq: float, region: str) -> float:
        return ((arm[f"K_{region}"] - arm["K_rem"]) - (base[f"K_{region}"] - base["K_rem"])) / Keq

    def _paired_G_half(arm: dict[str, Any], base: dict[str, Any], Keq: float, region: str, h: str) -> float:
        return ((arm[f"K_{region}_{h}"] - arm[f"K_rem_{h}"]) - (base[f"K_{region}_{h}"] - base[f"K_rem_{h}"])) / Keq

    G_core_near = _paired_G(near_p10, near_00, Keq_near, "core")
    G_ext_near = _paired_G(near_p10, near_00, Keq_near, "ext")
    G_core_near_h1 = _paired_G_half(near_p10, near_00, Keq_near, "core", "h1")
    G_core_near_h2 = _paired_G_half(near_p10, near_00, Keq_near, "core", "h2")
    G_ext_near_h1 = _paired_G_half(near_p10, near_00, Keq_near, "ext", "h1")
    G_ext_near_h2 = _paired_G_half(near_p10, near_00, Keq_near, "ext", "h2")

    G_core_1w = _paired_G(near_1w_p10, near_1w_00, Keq_near, "core")
    G_core_frz = _paired_G(near_frz_p10, near_frz_00, Keq_near, "core")
    G_core_far = _paired_G(far_p10, far_00, Keq_far, "core")
    G_ext_far = _paired_G(far_p10, far_00, Keq_far, "ext")
    G_core_micro = _paired_G(micro_p10, micro_00, Keq_micro, "core")
    G_ext_sky_only = _paired_G(sky_only, near_00, Keq_near, "ext")
    G_ext_sky_cloak = _paired_G(sky_cloak, near_00, Keq_near, "ext")

    JQ_cv_n5 = near_p5["diag"]["JQ_tot_cyc"] - near_00["diag"]["JQ_tot_cyc"]
    JQ_cv_n10 = near_p10["diag"]["JQ_tot_cyc"] - near_00["diag"]["JQ_tot_cyc"]
    JQ_cv_n10_h1 = near_p10["diag"]["JQ_h1"] - near_00["diag"]["JQ_h1"]
    JQ_cv_n10_h2 = near_p10["diag"]["JQ_h2"] - near_00["diag"]["JQ_h2"]
    JQ_cv_frz_n10 = near_frz_p10["diag"]["JQ_tot_cyc"] - near_frz_00["diag"]["JQ_tot_cyc"]
    JQ_cv_far10 = far_p10["diag"]["JQ_tot_cyc"] - far_00["diag"]["JQ_tot_cyc"]
    JQ_cv_frz_far10 = far_frz_p10["diag"]["JQ_tot_cyc"] - far_frz_00["diag"]["JQ_tot_cyc"]

    Prev_cv_n5 = DELTA_HALF * JQ_cv_n5
    Prev_cv_n10 = DELTA_BASE * JQ_cv_n10
    rho_near = _safe_pos_ratio(JQ_cv_n10, JQ_cv_frz_n10)
    rho_far = _safe_pos_ratio(JQ_cv_far10, JQ_cv_frz_far10)
    L_core_near = _safe_pos_ratio((G_core_near / DELTA_BASE) ** 2, rho_near) if G_core_near > 0.0 else None
    L_core_far = _safe_pos_ratio((G_core_far / DELTA_BASE) ** 2, rho_far) if G_core_far > 0.0 else None
    L_core_near_over_far = _safe_pos_ratio(L_core_near, L_core_far)

    # -------------------------------------------------------------------------
    # PILLAR 2: Real Microscopic Cyclic Living-Bond Machines (L = 8)
    # -------------------------------------------------------------------------
    def _run_cyc2(
        beta_h: float, delta: float, lam_hi: float, kap: float, liv: int, mode_i: int,
        K0: float, sub_tag: int
    ) -> dict[str, Any]:
        k0, k1 = te.make_cb12b_philox_key(stages["p2_cyc"], block_id, sub_tag)
        out16 = np.zeros(16, dtype=np.float64)
        tlib.run_cyclic_machine_2bath_cb12b(
            L_CYC, beta_h, delta, 0.0, lam_hi, kap, liv, mode_i,
            CYC_N_RAMP, CYC_SW_STEP, CYC_N_WARM, CYC_N_PROD, K0, k0, k1, _dp(out16)
        )
        return _parse_p2_2b(out16, "fridge" if mode_i == 0 else "engine")

    # 2A: Uniform-Bath Stirling Refrigerator (COP > 1, delta=0.06, COP_C = 16.67)
    ref_near_liv = _run_cyc2(BETA_NEAR, DELTA_REF, LAM_HI_NEAR, KAPPA_ELASTIC, 1, 0, Keq_near, 1)
    ref_near_frz = _run_cyc2(BETA_NEAR, DELTA_REF, LAM_HI_NEAR, KAPPA_ELASTIC, 0, 0, Keq_near, 1)
    ref_near_Kmean = 0.5 * (ref_near_liv["K_lo"] + ref_near_liv["K_hi"])
    ref_near_frz_Kmean = _run_cyc2(BETA_NEAR, DELTA_REF, LAM_HI_NEAR, KAPPA_ELASTIC, 0, 0, ref_near_Kmean, 1)
    ref_micro_liv = _run_cyc2(BETA_FAR, DELTA_REF, LAM_HI_MICRO_REF, KAPPA_MICRO, 1, 0, Keq_micro, 2)
    ref_micro_frz = _run_cyc2(BETA_FAR, DELTA_REF, LAM_HI_MICRO_REF, KAPPA_MICRO, 0, 0, Keq_micro, 2)

    # 2B: Purely Thermal Heat Engine (W_maint = 0, delta=0.35, eta_C = 0.2593)
    eng_near_liv = _run_cyc2(BETA_NEAR, DELTA_ENG, LAM_HI_NEAR, KAPPA_ELASTIC, 1, 1, Keq_near, 3)
    eng_near_frz = _run_cyc2(BETA_NEAR, DELTA_ENG, LAM_HI_NEAR, KAPPA_ELASTIC, 0, 1, Keq_near, 3)
    eng_near_Kmean = 0.5 * (eng_near_liv["K_lo"] + eng_near_liv["K_hi"])
    eng_near_frz_Kmean = _run_cyc2(BETA_NEAR, DELTA_ENG, LAM_HI_NEAR, KAPPA_ELASTIC, 0, 1, eng_near_Kmean, 3)
    eng_micro_liv = _run_cyc2(BETA_FAR, DELTA_ENG, LAM_HI_MICRO_ENG, KAPPA_MICRO, 1, 1, Keq_micro, 4)
    eng_micro_frz = _run_cyc2(BETA_FAR, DELTA_ENG, LAM_HI_MICRO_ENG, KAPPA_MICRO, 0, 1, Keq_micro, 4)

    # 2C: Matched-Temperature Rescaled Refrigerate-Then-Surf Accounting Closure (delta=0.16) + Frozen Twins
    m_ref_liv = _run_cyc2(BETA_NEAR, DELTA_MATCH, LAM_HI_MATCH, KAPPA_ELASTIC, 1, 0, Keq_near, 5)
    m_eng_liv = _run_cyc2(BETA_NEAR, DELTA_MATCH, LAM_HI_MATCH, KAPPA_ELASTIC, 1, 1, Keq_near, 6)
    coupled_closure = _compute_coupled_closure(m_ref_liv, m_eng_liv, BETA_NEAR, DELTA_MATCH)

    m_ref_frz = _run_cyc2(BETA_NEAR, DELTA_MATCH, LAM_HI_MATCH, KAPPA_ELASTIC, 0, 0, Keq_near, 5)
    m_eng_frz = _run_cyc2(BETA_NEAR, DELTA_MATCH, LAM_HI_MATCH, KAPPA_ELASTIC, 0, 1, Keq_near, 6)
    coupled_closure_frz = _compute_coupled_closure(m_ref_frz, m_eng_frz, BETA_NEAR, DELTA_MATCH)

    # 2D-Mixed: Single-trajectory compound mixed cycle (W_maint > 0 AND W_load > 0) + Frozen Twin
    k0_mx, k1_mx = te.make_cb12b_philox_key(stages["p2_cyc"], block_id, 7)
    out_mx_liv = np.zeros(16, dtype=np.float64)
    out_mx_frz = np.zeros(16, dtype=np.float64)
    tlib.run_cyclic_mixed_2bath_cb12b(
        L_CYC, BETA_NEAR, DELTA_MATCH, 0.0, LAM_HI_MATCH, KAPPA_ELASTIC, 1,
        CYC_N_RAMP, CYC_SW_STEP, CYC_N_WARM, CYC_N_PROD, Keq_near, k0_mx, k1_mx, _dp(out_mx_liv)
    )
    tlib.run_cyclic_mixed_2bath_cb12b(
        L_CYC, BETA_NEAR, DELTA_MATCH, 0.0, LAM_HI_MATCH, KAPPA_ELASTIC, 0,
        CYC_N_RAMP, CYC_SW_STEP, CYC_N_WARM, CYC_N_PROD, Keq_near, k0_mx, k1_mx, _dp(out_mx_frz)
    )
    cyc_mixed_liv = _parse_p2_mixed(out_mx_liv)
    cyc_mixed_frz = _parse_p2_mixed(out_mx_frz)

    # 2D-3Bath: Non-degenerate 3-reservoir living (q, K) heat engine (T_c < T_m < T_h) + Frozen Twin
    k0_3b, k1_3b = te.make_cb12b_philox_key(stages["p2_cyc"], block_id, 8)
    out_3b_liv = np.zeros(16, dtype=np.float64)
    out_3b_frz = np.zeros(16, dtype=np.float64)
    tlib.run_cyclic_machine_3bath_cb12b(
        L_CYC, BETA_3B_H, BETA_3B_M, BETA_3B_C, LAM_3B_LO, LAM_3B_MID, LAM_3B_HI, KAPPA_ELASTIC,
        1, CYC_N_RAMP // 2, CYC_SW_STEP, CYC_N_WARM, CYC_N_PROD, Keq_near, k0_3b, k1_3b, _dp(out_3b_liv)
    )
    tlib.run_cyclic_machine_3bath_cb12b(
        L_CYC, BETA_3B_H, BETA_3B_M, BETA_3B_C, LAM_3B_LO, LAM_3B_MID, LAM_3B_HI, KAPPA_ELASTIC,
        0, CYC_N_RAMP // 2, CYC_SW_STEP, CYC_N_WARM, CYC_N_PROD, Keq_near, k0_3b, k1_3b, _dp(out_3b_frz)
    )
    cyc_3bath_liv = _parse_p2_3b(out_3b_liv)
    cyc_3bath_frz = _parse_p2_3b(out_3b_frz)

    # -------------------------------------------------------------------------
    # PILLAR 3: Quenched-Landscape 3D B=-1 Skyrmion Load Surfing on Pillar 1 NESS
    # -------------------------------------------------------------------------
    def _run_sky(K_field: np.ndarray, Keq: float, fload: float) -> dict[str, Any]:
        s3 = np.ascontiguousarray(K_field / Keq, dtype=np.float64)
        d12 = np.zeros(12, dtype=np.float64)
        tlib.run_loaded_skyrmion_cb12b(
            L_BOX, SKY_E4, SKY_M2, fload, _dp(s3), 1, _dp(qh), SKY_DT, SKY_STEPS, _dp(d12)
        )
        return _parse_sky(d12)

    s_flat_K = np.full(M3, Keq_near, dtype=np.float64)
    sky_n0_free = _run_sky(near_00["_K_mean"], Keq_near, 0.0)
    sky_n10_free = _run_sky(near_p10["_K_mean"], Keq_near, 0.0)
    sky_n10_load = _run_sky(near_p10["_K_mean"], Keq_near, F_LOAD_WORK)
    sky_n10_over = _run_sky(near_p10["_K_mean"], Keq_near, F_LOAD_OVER)
    sky_frz_load = _run_sky(s_flat_K, Keq_near, F_LOAD_WORK)
    sky_frz_over = _run_sky(s_flat_K, Keq_near, F_LOAD_OVER)
    sky_n0_load = _run_sky(near_00["_K_mean"], Keq_near, F_LOAD_WORK)
    sky_1w_load = _run_sky(near_1w_p10["_K_mean"], Keq_near, F_LOAD_WORK)
    sky_f0_free = _run_sky(far_00["_K_mean"], Keq_far, 0.0)
    sky_f10_free = _run_sky(far_p10["_K_mean"], Keq_far, 0.0)
    sky_f10_load = _run_sky(far_p10["_K_mean"], Keq_far, F_LOAD_WORK)
    sky_sk0_free = _run_sky(sky_only["_K_mean"], Keq_near, 0.0)
    sky_skc_free = _run_sky(sky_cloak["_K_mean"], Keq_near, 0.0)

    dy_free_near = sky_n10_free["dy"] - sky_n0_free["dy"]
    dy_free_far = sky_f10_free["dy"] - sky_f0_free["dy"]
    dy_sky_only = sky_sk0_free["dy"] - sky_n0_free["dy"]
    dy_sky_cloak = sky_skc_free["dy"] - sky_n0_free["dy"]
    L_dy_near = _safe_pos_ratio((dy_free_near / DELTA_BASE) ** 2, rho_near) if dy_free_near > 0.0 else None
    L_dy_far = _safe_pos_ratio((dy_free_far / DELTA_BASE) ** 2, rho_far) if dy_free_far > 0.0 else None
    L_dy_near_over_far = _safe_pos_ratio(L_dy_near, L_dy_far)
    L_W_near = (
        _safe_pos_ratio((sky_n10_load["W_load_sky"] / DELTA_BASE) ** 2, rho_near)
        if sky_n10_load["W_load_sky"] > 0.0
        else None
    )
    cloak_supp_frac = (
        float(1.0 - abs(dy_sky_cloak) / abs(dy_sky_only)) if abs(dy_sky_only) > 0.0 else None
    )

    def _strip(d: dict[str, Any]) -> dict[str, Any]:
        return {k: v for k, v in d.items() if not k.startswith("_")}

    block_payload = {
        "block_id": int(block_id),
        "cache_binding": cache_binding,
        "elapsed_s": float(time.time() - t0),
        "p1_ness": {
            "Keq_near": float(Keq_near), "Keq_far": float(Keq_far), "Keq_micro": float(Keq_micro),
            "arms": {
                "near_00": _strip(near_00), "near_p5": _strip(near_p5),
                "near_p10": _strip(near_p10), "near_m10": _strip(near_m10),
                "near_frz_00": _strip(near_frz_00), "near_frz_p5": _strip(near_frz_p5),
                "near_frz_p10": _strip(near_frz_p10), "near_frz_m10": _strip(near_frz_m10),
                "near_1w_00": _strip(near_1w_00), "near_1w_p10": _strip(near_1w_p10),
                "sky_only": _strip(sky_only), "sky_cloak": _strip(sky_cloak),
                "far_00": _strip(far_00), "far_p10": _strip(far_p10),
                "far_frz_00": _strip(far_frz_00), "far_frz_p10": _strip(far_frz_p10),
                "micro_00": _strip(micro_00), "micro_p10": _strip(micro_p10),
                "micro_frz_00": _strip(micro_frz_00), "micro_frz_p10": _strip(micro_frz_p10),
            },
            "derived": {
                "G_core_near": float(G_core_near), "G_ext_near": float(G_ext_near),
                "G_core_near_h1": float(G_core_near_h1), "G_core_near_h2": float(G_core_near_h2),
                "G_ext_near_h1": float(G_ext_near_h1), "G_ext_near_h2": float(G_ext_near_h2),
                "G_core_1w_ff": float(G_core_1w), "G_core_frz": float(G_core_frz),
                "live_over_1w_ff": _safe_pos_ratio(G_core_near, G_core_1w),
                "G_core_far": float(G_core_far), "G_ext_far": float(G_ext_far),
                "G_core_micro": float(G_core_micro),
                "G_ext_sky_only": float(G_ext_sky_only), "G_ext_sky_cloak": float(G_ext_sky_cloak),
                "JQ_cv_n5": float(JQ_cv_n5), "JQ_cv_n10": float(JQ_cv_n10),
                "JQ_cv_n10_h1": float(JQ_cv_n10_h1), "JQ_cv_n10_h2": float(JQ_cv_n10_h2),
                "JQ_cv_frz_n10": float(JQ_cv_frz_n10),
                "JQ_cv_far10": float(JQ_cv_far10), "JQ_cv_frz_far10": float(JQ_cv_frz_far10),
                "Prev_cv_n5": float(Prev_cv_n5), "Prev_cv_n10": float(Prev_cv_n10),
                "JQ_cv_ratio_n10_over_n5": _safe_pos_ratio(JQ_cv_n10, JQ_cv_n5),
                "Prev_cv_ratio_n10_over_n5": _safe_pos_ratio(Prev_cv_n10, Prev_cv_n5),
                "rho_near": rho_near, "rho_far": rho_far,
                "L_core_near": L_core_near, "L_core_far": L_core_far,
                "L_core_near_over_far": L_core_near_over_far,
            },
        },
        "p2_cycles": {
            "ref_near_liv": ref_near_liv, "ref_near_frz": ref_near_frz,
            "ref_near_frz_Kmean": ref_near_frz_Kmean,
            "ref_micro_liv": ref_micro_liv, "ref_micro_frz": ref_micro_frz,
            "eng_near_liv": eng_near_liv, "eng_near_frz": eng_near_frz,
            "eng_near_frz_Kmean": eng_near_frz_Kmean,
            "eng_micro_liv": eng_micro_liv, "eng_micro_frz": eng_micro_frz,
            "matched_ref_liv": m_ref_liv, "matched_eng_liv": m_eng_liv,
            "coupled_closure": coupled_closure,
            "matched_ref_frz": m_ref_frz, "matched_eng_frz": m_eng_frz,
            "coupled_closure_frz": coupled_closure_frz,
            "mixed_2bath_liv": cyc_mixed_liv, "mixed_2bath_frz": cyc_mixed_frz,
            "three_bath_liv": cyc_3bath_liv, "three_bath_frz": cyc_3bath_frz,
        },
        "p3_skyrmion": {
            "runs": {
                "near_00_free": sky_n0_free, "near_p10_free": sky_n10_free,
                "near_p10_loaded": sky_n10_load, "near_p10_overloaded": sky_n10_over,
                "flat_frz_loaded": sky_frz_load, "flat_frz_overloaded": sky_frz_over,
                "near_00_loaded": sky_n0_load, "near_1w_ff_loaded": sky_1w_load,
                "far_00_free": sky_f0_free, "far_p10_free": sky_f10_free,
                "far_p10_loaded": sky_f10_load,
                "sky_only_free": sky_sk0_free, "sky_cloak_free": sky_skc_free,
            },
            "derived": {
                "dy_free_near": float(dy_free_near), "dy_free_far": float(dy_free_far),
                "dy_loaded_near": float(sky_n10_load["dy"]),
                "W_load_sky_live": float(sky_n10_load["W_load_sky"]),
                "W_load_sky_1w_ff": float(sky_1w_load["W_load_sky"]),
                "W_load_sky_frz": float(sky_frz_load["W_load_sky"]),
                "W_load_sky_frz_over": float(sky_frz_over["W_load_sky"]),
                "W_load_sky_near00": float(sky_n0_load["W_load_sky"]),
                "W_load_sky_over": float(sky_n10_over["W_load_sky"]),
                "W_load_sky_far": float(sky_f10_load["W_load_sky"]),
                "W_live_over_1w_ff": _safe_pos_ratio(sky_n10_load["W_load_sky"], sky_1w_load["W_load_sky"]),
                "dy_sky_only": float(dy_sky_only), "dy_sky_cloak": float(dy_sky_cloak),
                "cloak_suppression_frac": cloak_supp_frac,
                "L_dy_near": L_dy_near, "L_dy_far": L_dy_far,
                "L_dy_near_over_far": L_dy_near_over_far,
                "L_W_near": L_W_near,
            },
        },
    }
    return block_payload


# =============================================================================
# 3. Canonical Integrity Gates (G0_global), Unified Holm Family (M=12), & Verdicts
# =============================================================================

def evaluate_study(
    mode: str,
    stage99: dict[str, Any],
    blocks: list[dict[str, Any]],
    clean_git: bool,
    sidecars_ok: bool,
    cache_binding_ok: bool,
) -> dict[str, Any]:
    N = len(blocks)
    expected_n = 16 if mode == "confirmatory" else 2

    # --- G0_global checks ---
    g0: dict[str, bool] = {}
    g0["exact_block_count"] = (N == expected_n) and ([b["block_id"] for b in blocks] == list(range(1, expected_n + 1)))
    g0["clean_git_confirmatory"] = (clean_git if mode == "confirmatory" else True)
    g0["all_finite"] = _all_finite(stage99) and _all_finite(blocks)
    g0["sidecars_and_cache_binding"] = bool(sidecars_ok and cache_binding_ok)
    g0["lean_companion_verified"] = bool(stage99["lean_companion"]["ok"])
    g0["u_clr_hermite_exact"] = (
        int(stage99.get("u_clr_n_points", 0)) >= 60 and float(stage99["u_clr_max_rel_err"]) < 1e-12
    )
    g0["wood_s3_sampler"] = all(
        (r["z_err"] < 4.5) and (r["m2_abs_err"] < 0.01)
        and (r["max_orth_mean"] < 0.015) and (r["max_orth_var_err"] < 0.015)
        and (r["max_orth_cov"] < 0.015) and (r["max_norm_err"] < 1e-12)
        for r in stage99["wood_s3_checks"]
    )
    mc = stage99["mala_clr_equivalence"]
    g0["mala_clr_equivalence"] = (
        mc["rel_diff_K"] < 0.015 and mc["rel_diff_c"] < 0.015
        and mc["fl_mala"] < 1e-10 and mc["fl_rw"] < 1e-10
    )
    g0["kappa_K_sensitivity_ok"] = all(
        (r["max_fl_err"] < 1e-9) and (r["clausius_err"] < 1e-10)
        and (r["min_K_mean"] > 0.40)
        and (abs(r["JQ_frz_K"]) < 1e-15) and (abs(r["G_core_frz"]) < 1e-14)
        for r in stage99["kappa_K_sensitivity"]
    )
    sc = stage99["skyrmion_canonical"]
    slc = stage99["skyrmion_load_controls"]
    g0["skyrmion_det_controls"] = (
        sc["max_proj_grad"] < 2e-6
        and all(b == -1 for b in sc["B_t1_diags"])
        and all(b == -1 for b in sc["B_t2_diags"])
        and abs(slc["flat_zero"]["dy"]) < 1e-4
        and slc["flat_zero"]["dH_rel"] < 1e-11
        and slc["flat_loaded"]["W_load_sky"] < -0.01
        and slc["flat_overloaded"]["W_load_sky"] < -0.50
        and slc["antibowl_loaded"]["W_load_sky"] > 0.01
        and slc["antibowl_overloaded"]["W_load_sky"] < -0.10
        and all(
            v["dH_rel"] < 1e-6 and v["max_ne"] < 1e-12 and v["B0"] == -1 and v["Be"] == -1
            for v in slc.values()
        )
    )

    # Pillar 1 stochastic integrity
    p1_fl_max = 0.0
    p1_cl_max = 0.0
    p1_ne_max = 0.0
    p1_min_Km = 1e9
    p1_frz_ok = True
    p1_1w_status_ok = True
    for b in blocks:
        for aname, arm in b["p1_ness"]["arms"].items():
            d = arm["diag"]
            if "1w" in aname:
                if not (
                    d.get("thermo_status") == "inapplicable_nonreciprocal_intervention"
                    and d["max_fl_err"] is None
                    and d["clausius_err"] is None
                    and d["Sigma_med_cyc"] is None
                    and d["Sigma_flow_cyc"] is None
                    and d["P_rev_cyc"] is None
                    and d["dH_cyc"] is None
                ):
                    p1_1w_status_ok = False
            else:
                if d.get("thermo_status") != "hamiltonian_ldb":
                    p1_1w_status_ok = False
                p1_fl_max = max(p1_fl_max, float(d["max_fl_err"]))
                p1_cl_max = max(p1_cl_max, float(d["clausius_err"]))
            p1_ne_max = max(p1_ne_max, float(d["max_q_norm_err"]))
            p1_min_Km = min(p1_min_Km, float(d["min_K_mean"]))
            if "_frz_" in aname:
                if abs(float(d["JQ_K_cyc"])) > 1e-15 or abs(float(arm["K_core"]) - float(arm["K_rem"])) > 1e-14:
                    p1_frz_ok = False
    g0["p1_first_law_and_clausius"] = (
        (p1_fl_max < 1e-9) and (p1_cl_max < 1e-10) and (p1_ne_max < 1e-12) and p1_1w_status_ok
    )
    g0["p1_collapse_free_and_frozen_null"] = (p1_min_Km > 0.40) and p1_frz_ok

    eq_tol = 0.60 / math.sqrt(max(N, 1))
    jq0_near_vals = [b["p1_ness"]["arms"]["near_00"]["diag"]["JQ_tot_cyc"] for b in blocks]
    jq0_far_vals = [b["p1_ness"]["arms"]["far_00"]["diag"]["JQ_tot_cyc"] for b in blocks]
    jq0_micro_vals = [b["p1_ness"]["arms"]["micro_00"]["diag"]["JQ_tot_cyc"] for b in blocks]
    mean_jq0_near = float(np.mean(jq0_near_vals))
    mean_jq0_far = float(np.mean(jq0_far_vals))
    mean_jq0_micro = float(np.mean(jq0_micro_vals))
    g0["p1_equilibrium_nulls"] = (
        abs(mean_jq0_near) < eq_tol and abs(mean_jq0_far) < eq_tol and abs(mean_jq0_micro) < eq_tol
    )

    p1_dh_tol = 2.50 / math.sqrt(max(N, 1))
    p1_stationarity_arms = ["near_00", "near_p5", "near_p10", "near_m10", "far_00", "far_p10", "micro_00", "micro_p10"]
    p1_mean_dH_by_arm = {
        a: float(np.mean([b["p1_ness"]["arms"][a]["diag"]["dH_cyc"] for b in blocks]))
        for a in p1_stationarity_arms
    }
    p1_max_abs_mean_dH = max(abs(v) for v in p1_mean_dH_by_arm.values())
    g0["p1_endpoint_stationarity"] = p1_max_abs_mean_dH < p1_dh_tol

    mean_Ge_h1 = float(np.mean([b["p1_ness"]["derived"]["G_ext_near_h1"] for b in blocks]))
    mean_Ge_h2 = float(np.mean([b["p1_ness"]["derived"]["G_ext_near_h2"] for b in blocks]))
    drift_Gc = _sym_drift(
        float(np.mean([b["p1_ness"]["derived"]["G_core_near_h1"] for b in blocks])),
        float(np.mean([b["p1_ness"]["derived"]["G_core_near_h2"] for b in blocks])),
    )
    drift_Ge = _sym_drift(mean_Ge_h1, mean_Ge_h2)
    abs_diff_Ge = abs(mean_Ge_h2 - mean_Ge_h1)
    drift_JQ = _sym_drift(
        float(np.mean([b["p1_ness"]["derived"]["JQ_cv_n10_h1"] for b in blocks])),
        float(np.mean([b["p1_ness"]["derived"]["JQ_cv_n10_h2"] for b in blocks])),
    )
    sqrt_N = math.sqrt(max(N, 1))
    g0["p1_half_window_stationarity"] = (
        (drift_Gc < 0.80 / sqrt_N)
        and (abs_diff_Ge < 0.032 / sqrt_N)
        and (drift_JQ < 0.60 / sqrt_N)
    )

    # Pillar 2 stochastic integrity (all living AND frozen twins)
    p2_fl_max = 0.0
    p2_pub_fl_max = 0.0
    p2_ne_max = 0.0
    p2_id_max = 0.0
    p2_min_K_cyc = 1e9
    p2_max_frac_lt02 = 0.0
    p2_max_hw_drift = 0.0
    p2_frz_ok = True
    p2_2bath_names = [
        "ref_near_liv", "ref_near_frz", "ref_near_frz_Kmean",
        "ref_micro_liv", "ref_micro_frz",
        "eng_near_liv", "eng_near_frz", "eng_near_frz_Kmean",
        "eng_micro_liv", "eng_micro_frz",
        "matched_ref_liv", "matched_ref_frz",
        "matched_eng_liv", "matched_eng_frz",
    ]
    p2_multi_names = ["mixed_2bath_liv", "mixed_2bath_frz", "three_bath_liv", "three_bath_frz"]
    for b in blocks:
        p2 = b["p2_cycles"]
        for mname in p2_2bath_names:
            m = p2[mname]
            p2_fl_max = max(p2_fl_max, float(m["max_fl_err"]))
            p2_pub_fl_max = max(p2_pub_fl_max, float(m["published_fl_err"]))
            p2_ne_max = max(p2_ne_max, float(m["max_q_norm_err"]))
            p2_min_K_cyc = min(p2_min_K_cyc, float(m["K_cyc_min"]))
            p2_max_frac_lt02 = max(p2_max_frac_lt02, float(m["frac_K_lt_02"]))
            p2_max_hw_drift = max(p2_max_hw_drift, float(m["half_window_W_drift"]))
            if "fridge_id_err" in m:
                p2_id_max = max(p2_id_max, float(m["fridge_id_err"]))
            if "engine_id_err" in m:
                p2_id_max = max(p2_id_max, float(m["engine_id_err"]))
            if "_frz" in mname and abs(float(m["dK_cyc"])) > 1e-15:
                p2_frz_ok = False
        p2_id_max = max(
            p2_id_max,
            float(p2["coupled_closure"]["closure_id_err"]),
            float(p2["coupled_closure_frz"]["closure_id_err"]),
            float(p2["mixed_2bath_liv"]["mixed_id_err"]),
            float(p2["mixed_2bath_frz"]["mixed_id_err"]),
            float(p2["three_bath_liv"]["multibath_id_err"]),
            float(p2["three_bath_frz"]["multibath_id_err"]),
        )
        for mname in p2_multi_names:
            m = p2[mname]
            p2_fl_max = max(p2_fl_max, float(m["max_fl_err"]))
            p2_pub_fl_max = max(p2_pub_fl_max, float(m["published_fl_err"]))
            p2_ne_max = max(p2_ne_max, float(m["max_q_norm_err"]))
            p2_min_K_cyc = min(p2_min_K_cyc, float(m["Kmean_min"]))
    g0["p2_cycles_first_law_and_identities"] = (
        (p2_fl_max < 1e-9) and (p2_pub_fl_max < 1e-9) and (p2_id_max < 1e-10)
        and (p2_ne_max < 1e-12) and (p2_min_K_cyc > 0.40) and p2_frz_ok
    )

    p2_periodic_spec = [
        ("ref_near_liv", "Q_c"), ("ref_micro_liv", "Q_c"),
        ("eng_near_liv", "Q_h"), ("eng_micro_liv", "Q_h"),
        ("matched_ref_liv", "Q_c"), ("matched_eng_liv", "Q_h"),
        ("mixed_2bath_liv", "Q_h"), ("three_bath_liv", "Q_h"),
    ]
    p2_rel_dH_by_machine: dict[str, float] = {}
    for mname, qkey in p2_periodic_spec:
        mdh = float(np.mean([b["p2_cycles"][mname]["dH_cyc"] for b in blocks]))
        mq = float(np.mean([b["p2_cycles"][mname][qkey] for b in blocks]))
        p2_rel_dH_by_machine[mname] = abs(mdh) / max(abs(mq), 1.0)
    p2_max_rel_mean_dH = max(p2_rel_dH_by_machine.values())
    g0["p2_periodic_stationarity"] = p2_max_rel_mean_dH < 0.05

    # Pillar 3 stochastic integrity
    p3_ok = True
    p3_max_dH = 0.0
    p3_max_ne = 0.0
    for b in blocks:
        for r in b["p3_skyrmion"]["runs"].values():
            p3_max_dH = max(p3_max_dH, float(r["dH_rel"]))
            p3_max_ne = max(p3_max_ne, float(r["max_ne"]))
            if r["dH_rel"] >= 1e-6 or r["max_ne"] >= 1e-12 or r["B0"] != -1 or r["Be"] != -1:
                p3_ok = False
    g0["p3_skyrmion_invariants"] = p3_ok

    G0_global = all(g0.values())

    # --- Unified Distribution-Free Holm-Bonferroni Family (M = 12, exact binomtest + IUT) ---
    def _eval_iut_gate(subclauses: dict[str, list[bool]]) -> dict[str, Any]:
        sub_stats: dict[str, Any] = {}
        p_max = 0.0
        for sname, flags in subclauses.items():
            k = int(sum(1 for f in flags if f))
            p = float(binomtest(k, N, p=0.5, alternative="greater").pvalue)
            sub_stats[sname] = {"pass_count": k, "n": N, "p_raw": p}
            p_max = max(p_max, p)
        conj_flags = [all(subclauses[s][i] for s in subclauses) for i in range(N)]
        return {
            "conjunction_pass_count": int(sum(1 for f in conj_flags if f)),
            "n": N,
            "p_raw_iut": float(p_max),
            "subclauses": sub_stats,
        }

    gates_spec: dict[str, dict[str, list[bool]]] = {
        "H1a_living_second_law_and_bond_heat_channel": {
            "cool_JQ_q_pos": [b["p1_ness"]["arms"]["near_p10"]["diag"]["JQ_q_cyc"] > 0.0 for b in blocks],
            "cool_JQ_K_pos": [b["p1_ness"]["arms"]["near_p10"]["diag"]["JQ_K_cyc"] > 0.0 for b in blocks],
            "cool_JQ_tot_pos": [b["p1_ness"]["arms"]["near_p10"]["diag"]["JQ_tot_cyc"] > 0.0 for b in blocks],
            "cool_Sigma_pos": [
                (b["p1_ness"]["arms"]["near_p10"]["diag"]["Sigma_flow_cyc"] is not None)
                and (b["p1_ness"]["arms"]["near_p10"]["diag"]["Sigma_flow_cyc"] > 0.0)
                for b in blocks
            ],
            "heat_JQ_tot_neg": [b["p1_ness"]["arms"]["near_m10"]["diag"]["JQ_tot_cyc"] < 0.0 for b in blocks],
            "heat_Sigma_pos": [
                (b["p1_ness"]["arms"]["near_m10"]["diag"]["Sigma_flow_cyc"] is not None)
                and (b["p1_ness"]["arms"]["near_m10"]["diag"]["Sigma_flow_cyc"] > 0.0)
                for b in blocks
            ],
        },
        "H1b_linear_conductance_and_cb13_micro_ness": {
            "JQ_cv_linear": [
                (b["p1_ness"]["derived"]["JQ_cv_n5"] > 0.0)
                and (b["p1_ness"]["derived"]["JQ_cv_ratio_n10_over_n5"] is not None)
                and (1.55 <= b["p1_ness"]["derived"]["JQ_cv_ratio_n10_over_n5"] <= 2.45)
                for b in blocks
            ],
            "Prev_cv_quad": [
                (b["p1_ness"]["derived"]["Prev_cv_n5"] > 0.0)
                and (b["p1_ness"]["derived"]["Prev_cv_ratio_n10_over_n5"] is not None)
                and (3.10 <= b["p1_ness"]["derived"]["Prev_cv_ratio_n10_over_n5"] <= 4.90)
                for b in blocks
            ],
            "micro_JQ_pos": [b["p1_ness"]["arms"]["micro_p10"]["diag"]["JQ_tot_cyc"] > 0.0 for b in blocks],
            "micro_Sigma_pos": [
                (b["p1_ness"]["arms"]["micro_p10"]["diag"]["Sigma_flow_cyc"] is not None)
                and (b["p1_ness"]["arms"]["micro_p10"]["diag"]["Sigma_flow_cyc"] > 0.0)
                for b in blocks
            ],
            "micro_G_core_pos": [b["p1_ness"]["derived"]["G_core_micro"] > 0.0 for b in blocks],
        },
        "H1c_two_way_living_amplification_and_exterior_halo": {
            "oneway_ff_pos": [b["p1_ness"]["derived"]["G_core_1w_ff"] > 0.0 for b in blocks],
            "live_beats_1w_ff": [b["p1_ness"]["derived"]["G_core_near"] > 1.25 * b["p1_ness"]["derived"]["G_core_1w_ff"] for b in blocks],
            "ext_halo_pos": [b["p1_ness"]["derived"]["G_ext_near"] > 0.002 for b in blocks],
            "far_G_pos": [
                (b["p1_ness"]["derived"]["G_core_far"] > 0.0)
                and (b["p1_ness"]["derived"]["rho_near"] is not None) and (b["p1_ness"]["derived"]["rho_near"] > 0.0)
                and (b["p1_ness"]["derived"]["rho_far"] is not None) and (b["p1_ness"]["derived"]["rho_far"] > 0.0)
                for b in blocks
            ],
            "leverage_near_over_far": [
                (b["p1_ness"]["derived"]["L_core_near_over_far"] is not None)
                and (b["p1_ness"]["derived"]["L_core_near_over_far"] > 4.0)
                for b in blocks
            ],
        },
        "H1d_living_skyrmion_cloak_calorimetry": {
            "cloak_JQ_pos": [b["p1_ness"]["arms"]["sky_cloak"]["diag"]["JQ_tot_cyc"] > 0.0 for b in blocks],
            "cloak_JQ_K_pos": [b["p1_ness"]["arms"]["sky_cloak"]["diag"]["JQ_K_cyc"] > 0.0 for b in blocks],
            "cloak_Sigma_pos": [
                (b["p1_ness"]["arms"]["sky_cloak"]["diag"]["Sigma_flow_cyc"] is not None)
                and (b["p1_ness"]["arms"]["sky_cloak"]["diag"]["Sigma_flow_cyc"] > 0.0)
                for b in blocks
            ],
            "sky_only_softens": [b["p1_ness"]["derived"]["G_ext_sky_only"] < 0.0 for b in blocks],
            "cloak_suppresses_ext": [b["p1_ness"]["derived"]["G_ext_sky_cloak"] > b["p1_ness"]["derived"]["G_ext_sky_only"] for b in blocks],
        },
        "H2a_living_refrigerator_cop_gt_one": {
            "near_Qc_pos": [b["p2_cycles"]["ref_near_liv"]["Q_c"] > 0.0 for b in blocks],
            "near_Wm_pos": [b["p2_cycles"]["ref_near_liv"]["W_maint"] > 0.0 for b in blocks],
            "near_Sig_pos": [b["p2_cycles"]["ref_near_liv"]["Sigma_flow"] > 0.0 for b in blocks],
            "near_COP_band": [
                (b["p2_cycles"]["ref_near_liv"]["COP"] is not None)
                and (1.0 < b["p2_cycles"]["ref_near_liv"]["COP"] <= b["p2_cycles"]["ref_near_liv"]["COP_Carnot"])
                for b in blocks
            ],
            "near_K_breathes": [b["p2_cycles"]["ref_near_liv"]["dK_cyc"] > 0.15 for b in blocks],
            "near_Sig_live_gt_frz": [b["p2_cycles"]["ref_near_liv"]["Sigma_flow"] > b["p2_cycles"]["ref_near_frz"]["Sigma_flow"] for b in blocks],
            "micro_COP_band": [
                (b["p2_cycles"]["ref_micro_liv"]["Q_c"] > 0.0)
                and (b["p2_cycles"]["ref_micro_liv"]["W_maint"] > 0.0)
                and (b["p2_cycles"]["ref_micro_liv"]["Sigma_flow"] > 0.0)
                and (b["p2_cycles"]["ref_micro_liv"]["COP"] is not None)
                and (1.0 < b["p2_cycles"]["ref_micro_liv"]["COP"] <= b["p2_cycles"]["ref_micro_liv"]["COP_Carnot"])
                for b in blocks
            ],
        },
        "H2b_thermal_surfing_engine_and_living_work_gain": {
            "near_W_pos": [
                (b["p2_cycles"]["eng_near_liv"]["Q_h"] > 0.0)
                and (b["p2_cycles"]["eng_near_liv"]["W_load"] > 0.0)
                for b in blocks
            ],
            "near_Sig_pos": [b["p2_cycles"]["eng_near_liv"]["Sigma_flow"] > 0.0 for b in blocks],
            "near_eta_band": [
                (b["p2_cycles"]["eng_near_liv"]["eta"] is not None)
                and (0.0 < b["p2_cycles"]["eng_near_liv"]["eta"] <= b["p2_cycles"]["eng_near_liv"]["eta_Carnot"])
                for b in blocks
            ],
            "near_K_breathes": [b["p2_cycles"]["eng_near_liv"]["dK_cyc"] > 0.10 for b in blocks],
            "near_W_live_gt_frz": [b["p2_cycles"]["eng_near_liv"]["W_load"] > b["p2_cycles"]["eng_near_frz"]["W_load"] for b in blocks],
            "micro_K_breathes": [b["p2_cycles"]["eng_micro_liv"]["dK_cyc"] > 0.10 for b in blocks],
            "micro_W_and_eta": [
                (b["p2_cycles"]["eng_micro_liv"]["Q_h"] > 0.0)
                and (b["p2_cycles"]["eng_micro_liv"]["W_load"] > 0.0)
                and (b["p2_cycles"]["eng_micro_liv"]["Sigma_flow"] > 0.0)
                and (b["p2_cycles"]["eng_micro_liv"]["eta"] is not None)
                and (0.0 < b["p2_cycles"]["eng_micro_liv"]["eta"] <= b["p2_cycles"]["eng_micro_liv"]["eta_Carnot"])
                and (b["p2_cycles"]["eng_micro_liv"]["W_load"] > b["p2_cycles"]["eng_micro_frz"]["W_load"])
                for b in blocks
            ],
        },
        "H2c_combined_refrigerate_then_surf_closure": {
            "matched_fridge_ok": [
                (b["p2_cycles"]["matched_ref_liv"]["Q_c"] > 0.0)
                and (b["p2_cycles"]["matched_ref_liv"]["W_maint"] > 0.0)
                and (b["p2_cycles"]["matched_ref_liv"]["COP"] is not None)
                and (b["p2_cycles"]["matched_ref_liv"]["COP"] > 1.0)
                and (b["p2_cycles"]["matched_ref_liv"]["Sigma_flow"] > 0.0)
                for b in blocks
            ],
            "matched_engine_ok": [
                (b["p2_cycles"]["matched_eng_liv"]["Q_h"] > 0.0)
                and (b["p2_cycles"]["matched_eng_liv"]["W_load"] > 0.0)
                and (b["p2_cycles"]["matched_eng_liv"]["eta"] is not None)
                and (b["p2_cycles"]["matched_eng_liv"]["eta"] > 0.0)
                and (b["p2_cycles"]["matched_eng_liv"]["Sigma_flow"] > 0.0)
                for b in blocks
            ],
            "zero_free_work_strict": [
                (b["p2_cycles"]["coupled_closure"]["W_load_coupled"] is not None)
                and (0.0 < b["p2_cycles"]["coupled_closure"]["W_load_coupled"] < b["p2_cycles"]["coupled_closure"]["W_maint_R"])
                for b in blocks
            ],
        },
        "H2d_mixed_driven_load_and_three_bath_bound": {
            "mixed_work_signs": [
                (b["p2_cycles"]["mixed_2bath_liv"]["W_maint"] > 0.0)
                and (b["p2_cycles"]["mixed_2bath_liv"]["W_load"] > 0.0)
                and (b["p2_cycles"]["mixed_2bath_liv"]["Sigma_flow"] > 0.0)
                for b in blocks
            ],
            "mixed_bound_holds": [b["p2_cycles"]["mixed_2bath_liv"]["margin_bound_minus_Wnet"] > 0.0 for b in blocks],
            "three_bath_work_pos": [
                (b["p2_cycles"]["three_bath_liv"]["W_load"] > 0.0)
                and (b["p2_cycles"]["three_bath_liv"]["Sigma_flow"] > 0.0)
                for b in blocks
            ],
            "three_bath_Qm_pos": [b["p2_cycles"]["three_bath_liv"]["Q_m"] > 20.0 for b in blocks],
            "three_bath_bound_holds": [b["p2_cycles"]["three_bath_liv"]["margin_bound_minus_W"] > 0.0 for b in blocks],
        },
        "H3a_free_and_loaded_skyrmion_work_extraction": {
            "free_dy_pos": [b["p3_skyrmion"]["derived"]["dy_free_near"] > 0.08 for b in blocks],
            "loaded_dy_pos": [b["p3_skyrmion"]["derived"]["dy_loaded_near"] > 0.04 for b in blocks],
            "loaded_W_pos": [b["p3_skyrmion"]["derived"]["W_load_sky_live"] > 0.015 for b in blocks],
            "frz_flat_falls": [b["p3_skyrmion"]["derived"]["W_load_sky_frz"] < -0.015 for b in blocks],
            "overload_reverses": [
                (b["p3_skyrmion"]["runs"]["near_p10_overloaded"]["dy"] < -0.05)
                and (b["p3_skyrmion"]["derived"]["W_load_sky_over"] < -0.10)
                for b in blocks
            ],
        },
        "H3b_living_over_oneway_ff_load_work_amplification": {
            "live_beats_1w_ff": [
                b["p3_skyrmion"]["derived"]["W_load_sky_live"]
                > max(0.015, 1.25 * max(b["p3_skyrmion"]["derived"]["W_load_sky_1w_ff"], 0.0))
                for b in blocks
            ],
        },
        "H3c_near_over_far_load_work_and_leverage": {
            "W_near_beats_far": [
                b["p3_skyrmion"]["derived"]["W_load_sky_live"]
                > max(0.015, 3.0 * max(b["p3_skyrmion"]["derived"]["W_load_sky_far"], 0.0))
                for b in blocks
            ],
            "dy_far_pos": [
                (b["p3_skyrmion"]["derived"]["dy_free_far"] > 0.0)
                and (b["p1_ness"]["derived"]["rho_near"] is not None) and (b["p1_ness"]["derived"]["rho_near"] > 0.0)
                and (b["p1_ness"]["derived"]["rho_far"] is not None) and (b["p1_ness"]["derived"]["rho_far"] > 0.0)
                for b in blocks
            ],
            "dy_near_over_far": [
                b["p3_skyrmion"]["derived"]["dy_free_near"] > 2.5 * b["p3_skyrmion"]["derived"]["dy_free_far"]
                for b in blocks
            ],
            "leverage_near_over_far": [
                (b["p3_skyrmion"]["derived"]["L_dy_near_over_far"] is not None)
                and (b["p3_skyrmion"]["derived"]["L_dy_near_over_far"] > 6.0)
                for b in blocks
            ],
        },
        "H3d_living_skyrmion_cloaking_displacement_suppression": {
            "sky_only_pulls": [b["p3_skyrmion"]["derived"]["dy_sky_only"] < -0.05 for b in blocks],
            "cloak_shifts_up": [
                b["p3_skyrmion"]["derived"]["dy_sky_cloak"] > b["p3_skyrmion"]["derived"]["dy_sky_only"]
                for b in blocks
            ],
            "cloak_suppresses": [
                abs(b["p3_skyrmion"]["derived"]["dy_sky_cloak"]) < 0.70 * abs(b["p3_skyrmion"]["derived"]["dy_sky_only"])
                for b in blocks
            ],
        },
    }

    gate_results: dict[str, Any] = {}
    raw_p_map: dict[str, float] = {}
    for gname, subs in gates_spec.items():
        res = _eval_iut_gate(subs)
        gate_results[gname] = res
        raw_p_map[gname] = res["p_raw_iut"]

    holm_p = _holm_adjust(raw_p_map)
    for gname in gate_results:
        gate_results[gname]["p_holm"] = float(holm_p[gname])
        gate_results[gname]["pass_holm"] = bool(holm_p[gname] < ALPHA_FAMILY)

    p1_keys = [
        "H1a_living_second_law_and_bond_heat_channel",
        "H1b_linear_conductance_and_cb13_micro_ness",
        "H1c_two_way_living_amplification_and_exterior_halo",
        "H1d_living_skyrmion_cloak_calorimetry",
    ]
    p2_keys = [
        "H2a_living_refrigerator_cop_gt_one",
        "H2b_thermal_surfing_engine_and_living_work_gain",
        "H2c_combined_refrigerate_then_surf_closure",
        "H2d_mixed_driven_load_and_three_bath_bound",
    ]
    p3_keys = [
        "H3a_free_and_loaded_skyrmion_work_extraction",
        "H3b_living_over_oneway_ff_load_work_amplification",
        "H3c_near_over_far_load_work_and_leverage",
        "H3d_living_skyrmion_cloaking_displacement_suppression",
    ]

    if mode == "rehearsal":
        all_reh_pass = all(gate_results[g]["conjunction_pass_count"] == N for g in gate_results)
        verdicts = {
            "mode_verdict": "REHEARSAL_PASS" if (G0_global and all_reh_pass) else "REHEARSAL_FAIL",
            "V1_living_ness_calorimetry": "REHEARSAL_NON_SCORING",
            "V2_cyclic_machines_and_closure": "REHEARSAL_NON_SCORING",
            "V3_living_knot_load_surfing": "REHEARSAL_NON_SCORING",
            "OVERALL": "REHEARSAL_PASS" if (G0_global and all_reh_pass) else "REHEARSAL_FAIL",
        }
    else:
        def _pv(keys: list[str]) -> str:
            if not G0_global:
                return "INTEGRITY_HOLD"
            return "PASS" if all(gate_results[k]["pass_holm"] for k in keys) else "FAIL"

        v1, v2, v3 = _pv(p1_keys), _pv(p2_keys), _pv(p3_keys)
        overall = "INTEGRITY_HOLD" if not G0_global else ("PASS" if (v1 == v2 == v3 == "PASS") else "PARTIAL_OR_FAIL")
        verdicts = {
            "V1_living_ness_calorimetry": v1,
            "V2_cyclic_machines_and_closure": v2,
            "V3_living_knot_load_surfing": v3,
            "OVERALL": overall,
        }

    def _stat(vals: list[float | None]) -> dict[str, float] | None:
        if any(v is None for v in vals):
            return None
        arr = np.array(vals, dtype=np.float64)
        se = float(np.std(arr, ddof=1) / math.sqrt(len(arr))) if len(arr) > 1 else 0.0
        return {
            "mean": float(np.mean(arr)), "se": se,
            "min": float(np.min(arr)), "max": float(np.max(arr)),
            "median": float(np.median(arr)),
        }

    aggregates = {
        "p1_integrity": {
            "max_fl_err": float(p1_fl_max), "max_clausius_err": float(p1_cl_max),
            "max_q_norm_err": float(p1_ne_max), "min_K_mean": float(p1_min_Km),
            "mean_JQ0_near": mean_jq0_near, "mean_JQ0_far": mean_jq0_far, "mean_JQ0_micro": mean_jq0_micro,
            "JQ0_tstat_near": _tstat_zero(jq0_near_vals),
            "JQ0_tstat_far": _tstat_zero(jq0_far_vals),
            "JQ0_tstat_micro": _tstat_zero(jq0_micro_vals),
            "eq_null_tol": float(eq_tol),
            "p1_dH_tol": float(p1_dh_tol),
            "p1_max_abs_mean_dH": float(p1_max_abs_mean_dH),
            "p1_mean_dH_by_arm": p1_mean_dH_by_arm,
            "drift_G_core_near": float(drift_Gc), "drift_G_ext_near": float(drift_Ge),
            "abs_diff_G_ext_near": float(abs_diff_Ge), "drift_JQ_cv_near": float(drift_JQ),
            "hw_tol_G_core": float(0.80 / sqrt_N), "hw_tol_G_ext_abs": float(0.032 / sqrt_N),
            "hw_tol_JQ": float(0.60 / sqrt_N),
        },
        "p2_integrity": {
            "max_fl_err": float(p2_fl_max), "max_published_fl_err": float(p2_pub_fl_max),
            "max_id_err": float(p2_id_max), "max_q_norm_err": float(p2_ne_max),
            "min_K_cyc_mean": float(p2_min_K_cyc),
            "max_frac_K_lt_02": float(p2_max_frac_lt02),
            "max_half_window_W_drift": float(p2_max_hw_drift),
            "max_rel_mean_dH": float(p2_max_rel_mean_dH),
            "rel_mean_dH_by_machine": p2_rel_dH_by_machine,
        },
        "p3_integrity": {
            "max_dH_rel": float(p3_max_dH), "max_ne": float(p3_max_ne),
        },
        "p1_summary": {
            "Keq_near": _stat([b["p1_ness"]["Keq_near"] for b in blocks]),
            "Keq_far": _stat([b["p1_ness"]["Keq_far"] for b in blocks]),
            "Keq_micro": _stat([b["p1_ness"]["Keq_micro"] for b in blocks]),
            "G_core_near": _stat([b["p1_ness"]["derived"]["G_core_near"] for b in blocks]),
            "G_core_1w_ff": _stat([b["p1_ness"]["derived"]["G_core_1w_ff"] for b in blocks]),
            "live_over_1w_ff": _stat([b["p1_ness"]["derived"]["live_over_1w_ff"] for b in blocks]),
            "G_ext_near": _stat([b["p1_ness"]["derived"]["G_ext_near"] for b in blocks]),
            "G_core_far": _stat([b["p1_ness"]["derived"]["G_core_far"] for b in blocks]),
            "G_core_micro": _stat([b["p1_ness"]["derived"]["G_core_micro"] for b in blocks]),
            "JQ_q_near_p10": _stat([b["p1_ness"]["arms"]["near_p10"]["diag"]["JQ_q_cyc"] for b in blocks]),
            "JQ_K_near_p10": _stat([b["p1_ness"]["arms"]["near_p10"]["diag"]["JQ_K_cyc"] for b in blocks]),
            "JQ_tot_near_p10": _stat([b["p1_ness"]["arms"]["near_p10"]["diag"]["JQ_tot_cyc"] for b in blocks]),
            "JQ_tot_near_m10": _stat([b["p1_ness"]["arms"]["near_m10"]["diag"]["JQ_tot_cyc"] for b in blocks]),
            "JQ_tot_near_frz_m10": _stat([b["p1_ness"]["arms"]["near_frz_m10"]["diag"]["JQ_tot_cyc"] for b in blocks]),
            "Sigma_near_p10": _stat([b["p1_ness"]["arms"]["near_p10"]["diag"]["Sigma_flow_cyc"] for b in blocks]),
            "Sigma_med_near_p10": _stat([b["p1_ness"]["arms"]["near_p10"]["diag"]["Sigma_med_cyc"] for b in blocks]),
            "Sigma_near_m10": _stat([b["p1_ness"]["arms"]["near_m10"]["diag"]["Sigma_flow_cyc"] for b in blocks]),
            "JQ_cv_ratio_n10_over_n5": _stat([b["p1_ness"]["derived"]["JQ_cv_ratio_n10_over_n5"] for b in blocks]),
            "Prev_cv_ratio_n10_over_n5": _stat([b["p1_ness"]["derived"]["Prev_cv_ratio_n10_over_n5"] for b in blocks]),
            "rho_near": _stat([b["p1_ness"]["derived"]["rho_near"] for b in blocks]),
            "rho_far": _stat([b["p1_ness"]["derived"]["rho_far"] for b in blocks]),
            "L_core_near_over_far": _stat([b["p1_ness"]["derived"]["L_core_near_over_far"] for b in blocks]),
            "G_ext_sky_only": _stat([b["p1_ness"]["derived"]["G_ext_sky_only"] for b in blocks]),
            "G_ext_sky_cloak": _stat([b["p1_ness"]["derived"]["G_ext_sky_cloak"] for b in blocks]),
            "JQ_tot_micro_p10": _stat([b["p1_ness"]["arms"]["micro_p10"]["diag"]["JQ_tot_cyc"] for b in blocks]),
            "JQ_K_micro_p10": _stat([b["p1_ness"]["arms"]["micro_p10"]["diag"]["JQ_K_cyc"] for b in blocks]),
        },
        "p2_summary": {
            "ref_near_Qc_liv": _stat([b["p2_cycles"]["ref_near_liv"]["Q_c"] for b in blocks]),
            "ref_near_Qc_frz": _stat([b["p2_cycles"]["ref_near_frz"]["Q_c"] for b in blocks]),
            "ref_near_Qc_frz_Kmean": _stat([b["p2_cycles"]["ref_near_frz_Kmean"]["Q_c"] for b in blocks]),
            "ref_near_Wm_liv": _stat([b["p2_cycles"]["ref_near_liv"]["W_maint"] for b in blocks]),
            "ref_near_COP_liv": _stat([b["p2_cycles"]["ref_near_liv"]["COP"] for b in blocks]),
            "ref_near_COP_frz": _stat([b["p2_cycles"]["ref_near_frz"]["COP"] for b in blocks]),
            "ref_near_COP_frz_Kmean": _stat([b["p2_cycles"]["ref_near_frz_Kmean"]["COP"] for b in blocks]),
            "ref_near_dK_liv": _stat([b["p2_cycles"]["ref_near_liv"]["dK_cyc"] for b in blocks]),
            "ref_micro_COP_liv": _stat([b["p2_cycles"]["ref_micro_liv"]["COP"] for b in blocks]),
            "ref_micro_COP_frz": _stat([b["p2_cycles"]["ref_micro_frz"]["COP"] for b in blocks]),
            "eng_near_W_liv": _stat([b["p2_cycles"]["eng_near_liv"]["W_load"] for b in blocks]),
            "eng_near_W_frz": _stat([b["p2_cycles"]["eng_near_frz"]["W_load"] for b in blocks]),
            "eng_near_W_frz_Kmean": _stat([b["p2_cycles"]["eng_near_frz_Kmean"]["W_load"] for b in blocks]),
            "eng_near_eta_liv": _stat([b["p2_cycles"]["eng_near_liv"]["eta"] for b in blocks]),
            "eng_near_eta_frz": _stat([b["p2_cycles"]["eng_near_frz"]["eta"] for b in blocks]),
            "eng_near_eta_frz_Kmean": _stat([b["p2_cycles"]["eng_near_frz_Kmean"]["eta"] for b in blocks]),
            "eng_near_dK_liv": _stat([b["p2_cycles"]["eng_near_liv"]["dK_cyc"] for b in blocks]),
            "eng_micro_W_liv": _stat([b["p2_cycles"]["eng_micro_liv"]["W_load"] for b in blocks]),
            "eng_micro_W_frz": _stat([b["p2_cycles"]["eng_micro_frz"]["W_load"] for b in blocks]),
            "eng_micro_dK_liv": _stat([b["p2_cycles"]["eng_micro_liv"]["dK_cyc"] for b in blocks]),
            "eng_micro_eta_liv": _stat([b["p2_cycles"]["eng_micro_liv"]["eta"] for b in blocks]),
            "eng_micro_eta_frz": _stat([b["p2_cycles"]["eng_micro_frz"]["eta"] for b in blocks]),
            "matched_ref_COP_liv": _stat([b["p2_cycles"]["matched_ref_liv"]["COP"] for b in blocks]),
            "matched_ref_COP_frz": _stat([b["p2_cycles"]["matched_ref_frz"]["COP"] for b in blocks]),
            "matched_eng_eta_liv": _stat([b["p2_cycles"]["matched_eng_liv"]["eta"] for b in blocks]),
            "matched_eng_eta_frz": _stat([b["p2_cycles"]["matched_eng_frz"]["eta"] for b in blocks]),
            "coupled_W_maint_liv": _stat([b["p2_cycles"]["coupled_closure"]["W_maint_R"] for b in blocks]),
            "coupled_W_load_liv": _stat([b["p2_cycles"]["coupled_closure"]["W_load_coupled"] for b in blocks]),
            "coupled_recovery_liv": _stat([b["p2_cycles"]["coupled_closure"]["recovery_fraction"] for b in blocks]),
            "coupled_recovery_frz": _stat([b["p2_cycles"]["coupled_closure_frz"]["recovery_fraction"] for b in blocks]),
            "mixed_W_net_liv": _stat([b["p2_cycles"]["mixed_2bath_liv"]["W_net"] for b in blocks]),
            "mixed_W_net_frz": _stat([b["p2_cycles"]["mixed_2bath_frz"]["W_net"] for b in blocks]),
            "mixed_margin_liv": _stat([b["p2_cycles"]["mixed_2bath_liv"]["margin_bound_minus_Wnet"] for b in blocks]),
            "three_bath_Qm_liv": _stat([b["p2_cycles"]["three_bath_liv"]["Q_m"] for b in blocks]),
            "three_bath_Qh_liv": _stat([b["p2_cycles"]["three_bath_liv"]["Q_h"] for b in blocks]),
            "three_bath_W_load_liv": _stat([b["p2_cycles"]["three_bath_liv"]["W_load"] for b in blocks]),
            "three_bath_W_load_frz": _stat([b["p2_cycles"]["three_bath_frz"]["W_load"] for b in blocks]),
            "three_bath_rhs_liv": _stat([b["p2_cycles"]["three_bath_liv"]["rhs_multibath_bound"] for b in blocks]),
            "three_bath_margin_liv": _stat([b["p2_cycles"]["three_bath_liv"]["margin_bound_minus_W"] for b in blocks]),
        },
        "p3_summary": {
            "dy_free_near": _stat([b["p3_skyrmion"]["derived"]["dy_free_near"] for b in blocks]),
            "dy_free_far": _stat([b["p3_skyrmion"]["derived"]["dy_free_far"] for b in blocks]),
            "dy_loaded_near": _stat([b["p3_skyrmion"]["derived"]["dy_loaded_near"] for b in blocks]),
            "W_load_sky_live": _stat([b["p3_skyrmion"]["derived"]["W_load_sky_live"] for b in blocks]),
            "W_load_sky_1w_ff": _stat([b["p3_skyrmion"]["derived"]["W_load_sky_1w_ff"] for b in blocks]),
            "W_load_sky_1w_ff_pos_count": int(sum(1 for b in blocks if b["p3_skyrmion"]["derived"]["W_load_sky_1w_ff"] > 0.0)),
            "W_live_over_1w_ff": _stat([b["p3_skyrmion"]["derived"]["W_live_over_1w_ff"] for b in blocks]),
            "W_load_sky_frz": _stat([b["p3_skyrmion"]["derived"]["W_load_sky_frz"] for b in blocks]),
            "W_load_sky_frz_over": _stat([b["p3_skyrmion"]["derived"]["W_load_sky_frz_over"] for b in blocks]),
            "W_load_sky_near00": _stat([b["p3_skyrmion"]["derived"]["W_load_sky_near00"] for b in blocks]),
            "W_load_sky_over": _stat([b["p3_skyrmion"]["derived"]["W_load_sky_over"] for b in blocks]),
            "W_load_sky_far": _stat([b["p3_skyrmion"]["derived"]["W_load_sky_far"] for b in blocks]),
            "L_dy_near_over_far": _stat([b["p3_skyrmion"]["derived"]["L_dy_near_over_far"] for b in blocks]),
            "L_W_near": _stat([b["p3_skyrmion"]["derived"]["L_W_near"] for b in blocks]),
            "dy_sky_only": _stat([b["p3_skyrmion"]["derived"]["dy_sky_only"] for b in blocks]),
            "dy_sky_cloak": _stat([b["p3_skyrmion"]["derived"]["dy_sky_cloak"] for b in blocks]),
            "cloak_suppression_frac": _stat([b["p3_skyrmion"]["derived"]["cloak_suppression_frac"] for b in blocks]),
        },
        "descriptive_wilcoxon_p": {
            "G_core_live_gt_1w": _wilcoxon_one_sided_gt(
                [b["p1_ness"]["derived"]["G_core_near"] - b["p1_ness"]["derived"]["G_core_1w_ff"] for b in blocks]
            ),
            "ref_Qc_live_gt_frz": _wilcoxon_one_sided_gt(
                [b["p2_cycles"]["ref_near_liv"]["Q_c"] - b["p2_cycles"]["ref_near_frz"]["Q_c"] for b in blocks]
            ),
            "eng_W_live_gt_frz": _wilcoxon_one_sided_gt(
                [b["p2_cycles"]["eng_near_liv"]["W_load"] - b["p2_cycles"]["eng_near_frz"]["W_load"] for b in blocks]
            ),
            "eng_W_live_gt_frz_Kmean": _wilcoxon_one_sided_gt(
                [b["p2_cycles"]["eng_near_liv"]["W_load"] - b["p2_cycles"]["eng_near_frz_Kmean"]["W_load"] for b in blocks]
            ),
            "coupled_Wmaint_gt_Wload": (
                _wilcoxon_one_sided_gt([
                    b["p2_cycles"]["coupled_closure"]["W_maint_R"] - b["p2_cycles"]["coupled_closure"]["W_load_coupled"]
                    for b in blocks
                ])
                if all(b["p2_cycles"]["coupled_closure"]["W_load_coupled"] is not None for b in blocks)
                else 1.0
            ),
            "sky_W_live_gt_1w": _wilcoxon_one_sided_gt(
                [b["p3_skyrmion"]["derived"]["W_load_sky_live"] - b["p3_skyrmion"]["derived"]["W_load_sky_1w_ff"] for b in blocks]
            ),
        },
    }

    return {
        "G0_global": bool(G0_global),
        "G0_checks": g0,
        "holm_family": gate_results,
        "verdicts": verdicts,
        "aggregates": aggregates,
    }


# =============================================================================
# 4. CLI Driver (--rehearsal, --confirmatory, --audit-only)
# =============================================================================

def run_audit_only(out_dir: Path, require_clean_git: bool) -> int:
    head, dirty = _git_info()
    if require_clean_git and dirty:
        print("CB012B_AUDIT_FAIL: working tree under experiments/physics/coherence_bridge/ is dirty", file=sys.stderr)
        return 2
    sum_path = out_dir / "summary.json"
    st99_path = out_dir / "stage99.json"
    if not (sum_path.exists() and st99_path.exists()):
        print(f"CB012B_AUDIT_FAIL: missing summary.json or stage99.json in {out_dir}", file=sys.stderr)
        return 2
    summary = json.loads(sum_path.read_text(encoding="utf-8"))
    stage99 = json.loads(st99_path.read_text(encoding="utf-8"))
    mode = summary["mode"]
    n_blocks = int(summary["n_blocks"])
    exp_binding = summary["cache_binding"]

    sidecars_ok = _verify_sidecar(sum_path) and _verify_sidecar(st99_path)
    no_host_paths = ("/Users/" not in sum_path.read_text(encoding="utf-8")) and ("/Users/" not in st99_path.read_text(encoding="utf-8"))
    cache_ok = (stage99.get("cache_binding") == exp_binding)

    blocks = []
    for bid in range(1, n_blocks + 1):
        bp = out_dir / f"block_{bid:02d}.json"
        if not bp.exists():
            print(f"CB012B_AUDIT_FAIL: missing {bp.name}", file=sys.stderr)
            return 2
        sidecars_ok = sidecars_ok and _verify_sidecar(bp)
        raw_txt = bp.read_text(encoding="utf-8")
        no_host_paths = no_host_paths and ("/Users/" not in raw_txt)
        bd = json.loads(raw_txt)
        cache_ok = cache_ok and (bd.get("cache_binding") == exp_binding)
        blocks.append(bd)

    prov_now = compute_bundle_provenance()
    bundle_matches_disk = (prov_now["pre_run_bundle_sha256"] == summary["provenance"]["pre_run_bundle_sha256"])

    recomp = evaluate_study(
        mode=mode, stage99=stage99, blocks=blocks,
        clean_git=bool(summary["provenance"]["clean_git_at_run"]),
        sidecars_ok=sidecars_ok, cache_binding_ok=cache_ok,
    )
    max_p_diff = max(
        abs(recomp["holm_family"][g]["p_holm"] - summary["evaluation"]["holm_family"][g]["p_holm"])
        for g in recomp["holm_family"]
    )
    eval_exact_match = (recomp == summary["evaluation"])
    exact_match = (
        eval_exact_match
        and max_p_diff == 0.0
        and bundle_matches_disk
        and sidecars_ok and no_host_paths and cache_ok
    )
    print(json.dumps({
        "audit": "CB012B_AUDIT_OK" if exact_match else "CB012B_AUDIT_FAIL",
        "mode": mode, "n_blocks": n_blocks,
        "git_head_now": head, "clean_git_now": (not dirty),
        "clean_git_at_run": bool(summary["provenance"]["clean_git_at_run"]),
        "bundle_matches_disk": bundle_matches_disk,
        "eval_exact_match": eval_exact_match,
        "sidecars_ok": sidecars_ok, "no_host_paths": no_host_paths,
        "cache_binding_ok": cache_ok, "max_p_holm_diff": max_p_diff,
        "full_exact_match": exact_match,
        "G0_global": recomp["G0_global"],
        "verdicts": recomp["verdicts"],
    }, indent=2, sort_keys=True))
    return 0 if exact_match else 1


def main() -> int:
    ap = argparse.ArgumentParser(description="CB-012B Living-Bond Thermodynamics Study Driver (v2.0.1)")
    grp = ap.add_mutually_exclusive_group(required=True)
    grp.add_argument("--rehearsal", action="store_true")
    grp.add_argument("--confirmatory", action="store_true")
    grp.add_argument("--audit-only", type=str, metavar="DIR")
    ap.add_argument("--require-clean-git", action="store_true")
    ap.add_argument("--out-dir", type=str, default=None)
    ap.add_argument("--workers", type=int, default=6)
    args = ap.parse_args()

    if args.audit_only:
        return run_audit_only(Path(args.audit_only), args.require_clean_git)

    mode = "confirmatory" if args.confirmatory else "rehearsal"
    n_blocks = 16 if mode == "confirmatory" else 2
    stages = STAGES_CONF if mode == "confirmatory" else STAGES_REH
    out_dir = Path(args.out_dir) if args.out_dir else (HERE / "receipts" / ("cb-012b" if mode == "confirmatory" else "cb-012b-rehearsal-v201"))

    head, dirty = _git_info()
    require_clean = args.require_clean_git or (mode == "confirmatory")
    if require_clean and dirty:
        print("ABORT: --confirmatory / --require-clean-git refused on dirty experiments/physics/coherence_bridge/ tree!", file=sys.stderr)
        return 2

    out_dir.mkdir(parents=True, exist_ok=True)
    prov = compute_bundle_provenance()
    cache_binding = {
        "experiment": EXPERIMENT_ID,
        "protocol_version": PROTOCOL_VERSION,
        "namespace": NAMESPACE_HEX,
        "mode": mode,
        "stages": stages,
        "pre_run_bundle_sha256": prov["pre_run_bundle_sha256"],
        "c99_sha256": prov["c99_sha256"],
    }

    t_wall0 = time.time()
    c99_cache = Path(tempfile.gettempdir()) / "cb012b_c99_cache"
    tlib = te.compile_thermo_engine(c99_cache)
    ulib = su2e.compile_su2_engine(c99_cache)

    st99_path = out_dir / "stage99.json"
    print(f"[{EXPERIMENT_ID} v{PROTOCOL_VERSION} {mode}] Running Stage 99 deterministic & fixed-key controls...", flush=True)
    stage99, assets = run_stage99(tlib, ulib, cache_binding)
    _write_json_strict(st99_path, stage99)
    print(
        f"[{EXPERIMENT_ID} v{PROTOCOL_VERSION} {mode}] Stage 99 complete in {stage99['elapsed_s']:.1f}s "
        f"(Lean ok={stage99['lean_companion']['ok']}, U_err={stage99['u_clr_max_rel_err']:.2e} over {stage99['u_clr_n_points']} pts)",
        flush=True,
    )

    blocks_by_id: dict[int, dict[str, Any]] = {}
    todo_ids: list[int] = []
    for bid in range(1, n_blocks + 1):
        bp = out_dir / f"block_{bid:02d}.json"
        if bp.exists() and _verify_sidecar(bp):
            bd = json.loads(bp.read_text(encoding="utf-8"))
            if bd.get("cache_binding") == cache_binding:
                blocks_by_id[bid] = bd
                print(f"[{EXPERIMENT_ID} {mode}] Reused provenance-bound block {bid:02d}/{n_blocks:02d}", flush=True)
                continue
        todo_ids.append(bid)

    if todo_ids:
        with ProcessPoolExecutor(max_workers=min(args.workers, len(todo_ids))) as ex:
            futs = {
                ex.submit(run_single_block, bid, stages, assets["qh"], assets["g_sky_shifted"], cache_binding): bid
                for bid in todo_ids
            }
            done_cnt = len(blocks_by_id)
            for fut in as_completed(futs):
                bid = futs[fut]
                bd = fut.result()
                _write_json_strict(out_dir / f"block_{bid:02d}.json", bd)
                blocks_by_id[bid] = bd
                done_cnt += 1
                print(
                    f"[{EXPERIMENT_ID} {mode}] Completed block {bid:02d} ({done_cnt:02d}/{n_blocks:02d}) in {bd['elapsed_s']:.1f}s",
                    flush=True,
                )

    blocks = [blocks_by_id[bid] for bid in range(1, n_blocks + 1)]
    sidecars_ok = _verify_sidecar(st99_path) and all(
        _verify_sidecar(out_dir / f"block_{bid:02d}.json") for bid in range(1, n_blocks + 1)
    )
    evaluation = evaluate_study(
        mode=mode, stage99=stage99, blocks=blocks,
        clean_git=(not dirty), sidecars_ok=sidecars_ok, cache_binding_ok=True,
    )

    summary = {
        "experiment": EXPERIMENT_ID,
        "protocol_version": PROTOCOL_VERSION,
        "namespace": NAMESPACE_HEX,
        "mode": mode,
        "n_blocks": n_blocks,
        "stages": stages,
        "wall_seconds": float(time.time() - t_wall0),
        "cache_binding": cache_binding,
        "provenance": {
            "git_head": head,
            "clean_git_at_run": (not dirty),
            **prov,
        },
        "evaluation": evaluation,
    }
    _write_json_strict(out_dir / "summary.json", summary)
    print(
        f"[{EXPERIMENT_ID} v{PROTOCOL_VERSION} {mode}] Done in {summary['wall_seconds']:.1f}s | "
        f"G0={evaluation['G0_global']} | Verdicts={evaluation['verdicts']}",
        flush=True,
    )
    return 0 if evaluation["G0_global"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
