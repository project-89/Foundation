#!/usr/bin/env python3
"""CB-013B Provenance-Bound Study Driver (v1.0.0):
  - Pillar 1: True Live 5D Dynamical Bulk-Plus-Wall Living-Lattice Simulation
    (ZERO frozen bulk, ZERO hand-typed K_perp = 0.5*(K_s + K_{s+1})!) across BOTH:
      (1A) Canonical `4-Diamond x [0..5]` (literal degrees r_wall=6, r_perp_wb=6.5, r_bulk=7)
      (1B) Cartesian `4D-Hypercubic x [0..5]` (Lx=24, Lp=3, L5=6; r_wall=9, r_perp_wb=9.5, r_bulk=10)
    with microscopic Hamiltonian gauge-flux drives A_e, local wall heating, 5D plaquette flux,
    matched live-energy phase-scrambled drives, paired frozen-bulk & frozen-all-K controls,
    and Stage 99 exact-LDB MALA-CLR thermal-bond-noise robustness verification.
  - Pillar 2: Live 5D Operational Equivalence-Principle Geometry directly on each block's live
    equilibrated 5D bulk-plus-wall background: operational 4D horizontal & 5D vertical Yukawa
    rulers, real-time symplectic Verlet rest clocks, (cos, sin) 4D horizontal planar wave speeds,
    real-time Verlet 5D 1st Kaluza-Klein mode frequency, local light-cone isotropy, and exact 5D
    anisotropic wall-to-bulk light-slowing ratio.
  - Pillar 3: Non-Circular Resolution of CB-013 Pillar 3's 5D Curvature-Response Sign Split
    using each block's actual live 5D (K_par, K_perp) profiles, paired frozen-all-K living-only
    subtraction, mandatory Stage 99 L5=1 pure-4D diffeomorphism-invariance control, all three
    diffeomorphism-invariant lattice-measure physical-wall operators (`micro_H_Z_phys | PHYS`,
    `bare_clock | PHYS`, `ep | COORD`), and transparent side-by-side comparators
    (`bare_coord`, `p2_can`, continuum-measure `cov_5d | PHYS`).

Modes:
  --rehearsal            Disjoint 2-block mechanical/control dry-run (stages 91..94)
  --confirmatory         Locked 16-block confirmatory campaign (stages 11..14, auto clean-Git)
  --audit-only           Read-only cryptographic & full canonical statistical/verdict audit
  --require-clean-git    Abort if `experiments/physics/coherence_bridge/` has uncommitted edits
  --out-dir PATH         Optional custom receipt output directory
  --workers K            Parallel worker pool for independent blocks (default: 6)

Zero edits to CB-001..CB-013 or CB-012B. Fresh disjoint Philox namespace: `0xCB13B000`.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import ctypes
from hashlib import sha256
import json
import math
from pathlib import Path
import subprocess
import sys
import time
from typing import Any

import numpy as np
from scipy.optimize import root
from scipy.special import exp1, i0e, i1e
from scipy.stats import binomtest, wilcoxon

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import bulk5d_engine as b5e  # noqa: E402

EXPERIMENT_ID = "CB-013B"
PROTOCOL_VERSION = "2.0.0"
NAMESPACE_HEX = "0xCB13B000"
STAGES_CONF = {"p1_diamond": 11, "p1_hypercubic": 12, "p3_scram": 14}
STAGES_REH = {"p1_diamond": 91, "p1_hypercubic": 92, "p3_scram": 94}
STAGE_DET = 99
ALPHA_FAMILY = 0.05

BUNDLE_REL_FILES = [
    "cb-013b.md",
    "Living5DBulkWall.lean",
    "receipts/lean-013b.log",
    "bulk5d_engine.py",
    "bulk5d_study.py",
]

# --- Pillar 1A locked parameters: 4-Diamond x [0..5] ---
D4_LX, D4_LP, D4_L5 = 12, 3, 6
D4_T = 0.60
D4_DT_HEAT = 0.10
D4_M0_SQ = 0.25
D4_GAMMA_S = 0.80
D4_ETA_CLR = 0.40
D4_DT = 0.04
D4_N_THERM = 1000
D4_N_MEAS = 1500
D4_A_PAR = 0.18
D4_A_PERP = 0.18

# --- Pillar 1B locked parameters: 4D-Hypercubic x [0..5] ---
HC_LX, HC_LP, HC_L5 = 24, 3, 6
HC_T = 0.80
HC_DT_HEAT = 0.15
HC_M0_SQ = 0.25
HC_GAMMA_S = 0.80
HC_ETA_CLR = 0.40
HC_DT = 0.04
HC_N_THERM = 1000
HC_N_MEAS = 1500
HC_M_MODES = 4
HC_EPS_COH = 0.008
HC_EPS_V5D = 0.008  # Equal natural amplitude for 5D plaquette flux

# --- Pillar 2 locked parameters ---
P2_YUK_KAPPA = 0.45
P2_CLK_MU_SQ = 1.00
P2_WAVE_DT = 0.015
P2_WAVE_STEPS = 8000
P2_CLK_DT = 0.005
P2_CLK_STEPS = 8000
P2_KK_DT = 0.005
P2_KK_STEPS = 8000

# --- Pillar 3 locked parameters (dimensionless wall-unit stiffness s = J / K_ref) ---
P3_LX_DEF, P3_NP_DEF, P3_L5_DEF = 24, 8, 6
P3_TAU_UV = 1.0
P3_M2_BOS = 0.15
P3_M2_LICHN = 0.30
P3_M2_CONF = 0.01
P3_PV_M1 = 1.0
P3_AMP_CURV = 0.004
P3_WIDTH_REF = 4.0
P3_PFAST_REF = 4

PRIMARY_PHYS_OPS = ["micro_H_Z_phys", "bare_clock", "ep"]
DIAG_COMP_OPS = ["micro_H_Z_meanclk", "bare_coord", "p2_can", "cov_5d"]
ALL_P3_OPS = PRIMARY_PHYS_OPS + DIAG_COMP_OPS
CH4_SUFFIX = ["hk_bos", "pv_bos", "hk_lichn", "pv_lichn"]


# =============================================================================
# 0. Provenance, Philox Helper, Nonparametric Statistics
# =============================================================================

def philox4x32_10_py(c0: int, c1: int, c2: int, c3: int, k0: int, k1: int) -> tuple[int, int, int, int]:
    M0, M1 = 0xD2511F53, 0xCD9E8D57
    W0, W1 = 0x9E3779B9, 0xBB67AE85
    mask = 0xFFFFFFFF
    x0, x1, x2, x3 = c0 & mask, c1 & mask, c2 & mask, c3 & mask
    kk0, kk1 = k0 & mask, k1 & mask
    for _ in range(10):
        p0 = M0 * x0
        p1 = M1 * x2
        lo0, hi0 = p0 & mask, (p0 >> 32) & mask
        lo1, hi1 = p1 & mask, (p1 >> 32) & mask
        x0 = (hi1 ^ x1 ^ kk0) & mask
        x1 = lo1
        x2 = (hi0 ^ x3 ^ kk1) & mask
        x3 = lo0
        kk0 = (kk0 + W0) & mask
        kk1 = (kk1 + W1) & mask
    return x0, x1, x2, x3


def compute_bundle_sha256() -> tuple[str, dict[str, str]]:
    file_hashes: dict[str, str] = {}
    h = sha256()
    for rel in BUNDLE_REL_FILES:
        p = HERE / rel
        raw = p.read_bytes()
        fh = sha256(raw).hexdigest()
        file_hashes[rel] = fh
        h.update(f"{rel}:{fh}\n".encode("utf-8"))
    return h.hexdigest(), file_hashes


def get_git_state() -> dict[str, Any]:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=HERE, text=True).strip()
    porcelain = subprocess.check_output(
        ["git", "status", "--porcelain", "--", "experiments/physics/coherence_bridge"],
        cwd=HERE.parent.parent.parent,
        text=True,
    ).strip()
    return {"git_head": head, "coherence_bridge_clean": len(porcelain) == 0, "porcelain": porcelain}


def write_json_with_sidecar(path: Path, payload: dict[str, Any]) -> str:
    txt = json.dumps(payload, indent=2, sort_keys=True, allow_nan=False) + "\n"
    assert "/Users/" not in txt, f"Host path leaked into {path.name}"
    path.write_text(txt, encoding="utf-8")
    digest = sha256(txt.encode("utf-8")).hexdigest()
    (path.parent / f"{path.name}.sha256").write_text(f"{digest}  {path.name}\n", encoding="utf-8")
    return digest


def verify_sidecar(path: Path) -> tuple[bool, str]:
    sc = path.parent / f"{path.name}.sha256"
    if not path.exists() or not sc.exists():
        return False, ""
    raw = path.read_bytes()
    actual = sha256(raw).hexdigest()
    expected = sc.read_text(encoding="utf-8").strip().split()[0]
    return actual == expected, actual


def holm_bonferroni(raw_pvals: dict[str, float]) -> dict[str, float]:
    keys = sorted(raw_pvals.keys(), key=lambda k: (raw_pvals[k], k))
    m = len(keys)
    adj: dict[str, float] = {}
    running_max = 0.0
    for idx, k in enumerate(keys):
        val = min(1.0, (m - idx) * float(raw_pvals[k]))
        if val > running_max:
            running_max = val
        adj[k] = running_max
    return adj


def exact_sign_p(vals: list[float] | np.ndarray, alternative: str = "greater") -> float:
    arr = np.asarray(vals, dtype=np.float64)
    if alternative == "greater":
        k_pos = int(np.sum(arr > 0.0))
        n = int(len(arr))
        if n == 0:
            return 1.0
        return float(binomtest(k_pos, n, p=0.5, alternative="greater").pvalue)
    nz = arr[arr != 0.0]
    if len(nz) == 0:
        return 1.0
    k_pos = int(np.sum(nz > 0.0))
    return float(binomtest(k_pos, int(len(nz)), p=0.5, alternative="two-sided").pvalue)


def exact_wilcoxon_p(vals: list[float] | np.ndarray, alternative: str = "two-sided") -> float:
    arr = np.asarray(vals, dtype=np.float64)
    if len(arr) == 0 or np.all(arr == 0.0):
        return 1.0
    res = wilcoxon(arr, zero_method="wilcox", alternative=alternative, method="exact")
    return float(res.pvalue)


def summarize_vec(vals: list[float] | np.ndarray) -> dict[str, float]:
    arr = np.asarray(vals, dtype=np.float64)
    n = len(arr)
    mean = float(np.mean(arr))
    se = float(np.std(arr, ddof=1) / math.sqrt(n)) if n > 1 else 0.0
    return {
        "mean": mean,
        "se": se,
        "median": float(np.median(arr)),
        "min": float(np.min(arr)),
        "max": float(np.max(arr)),
    }


# =============================================================================
# 1. Exact Parameter-Free 1-Loop 5D-BZ Analytical Predictions
# =============================================================================

def solve_4diamond_5d_1loop(
    Lx: int = D4_LX, Lp: int = D4_LP, L5: int = D4_L5,
    T_bulk: float = D4_T, T_wall: float = D4_T, m0_sq: float = D4_M0_SQ,
) -> dict[str, Any]:
    """Exact 1-loop 4-Diamond x [0..L5-1] 5D-BZ self-consistent CliffordCLR equilibrium."""
    kx = 2.0 * np.pi * np.arange(Lx) / Lx
    kp = 2.0 * np.pi * np.arange(Lp) / Lp
    KX, KY, KZ, KW = np.meshgrid(kx, kp, kp, kp, indexing="ij")
    f_abs = np.abs(1.0 + np.exp(-1j * KX) + np.exp(-1j * KY) + np.exp(-1j * KZ) + np.exp(-1j * KW)).ravel()
    kh2_all = np.concatenate([5.0 - f_abs, 5.0 + f_abs])
    vals, cnts = np.unique(np.round(kh2_all, 12), return_counts=True)
    w_bz = cnts.astype(np.float64) / float(np.sum(cnts))

    r_par = np.array([6.0] + [7.0] * (L5 - 2) + [6.0], dtype=np.float64)
    r_perp = np.array([6.5] + [7.0] * (L5 - 3) + [6.5], dtype=np.float64)
    T_l = np.array([T_wall] + [T_bulk] * (L5 - 2) + [T_wall], dtype=np.float64)

    def compute_c(Kp: np.ndarray, Kv: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        L5m = np.zeros((L5, L5), dtype=np.float64)
        for s in range(L5 - 1):
            L5m[s, s] += Kv[s]; L5m[s + 1, s + 1] += Kv[s]
            L5m[s, s + 1] -= Kv[s]; L5m[s + 1, s] -= Kv[s]
        M = np.broadcast_to(L5m, (len(vals), L5, L5)).copy()
        idx = np.arange(L5)
        M[:, idx, idx] += vals[:, None] * Kp[None, :] + m0_sq
        G = np.linalg.inv(M)
        diagG = G[:, idx, idx]
        var_par = (2.0 * T_l / 5.0) * np.sum((w_bz * vals)[:, None] * diagG, axis=0)
        c_par = np.exp(-0.5 * var_par)
        c_perp = np.zeros(L5 - 1, dtype=np.float64)
        for s in range(L5 - 1):
            diffG = G[:, s, s] + G[:, s + 1, s + 1] - 2.0 * G[:, s, s + 1]
            var_v = 0.5 * (T_l[s] + T_l[s + 1]) * float(np.sum(w_bz * diffG))
            c_perp[s] = math.exp(-0.5 * var_v)
        return c_par, c_perp

    x0 = np.concatenate([np.full(L5, 2.5), np.full(L5 - 1, 2.5)])

    def res(x: np.ndarray) -> np.ndarray:
        Kp = np.maximum(x[:L5], 1e-4)
        Kv = np.maximum(x[L5:], 1e-4)
        cp, cv = compute_c(Kp, Kv)
        return np.concatenate([
            cp * (i1e(Kp) / i0e(Kp)) - 2.0 * Kp / r_par,
            cv * (i1e(Kv) / i0e(Kv)) - 2.0 * Kv / r_perp,
        ])

    sol = root(res, x0, tol=1e-13)
    assert sol.success, f"4-Diamond 1-loop solve failed: {sol.message}"
    Kp, Kv = sol.x[:L5], sol.x[L5:]
    cp, cv = compute_c(Kp, Kv)
    return {
        "K_par": [float(v) for v in Kp],
        "K_perp": [float(v) for v in Kv],
        "c_par": [float(v) for v in cp],
        "c_perp": [float(v) for v in cv],
    }


def solve_hypercubic_5d_1loop(
    Lx: int = HC_LX, Lp: int = HC_LP, L5: int = HC_L5,
    T_bulk: float = HC_T, T_wall: float = HC_T, m0_sq: float = HC_M0_SQ,
) -> dict[str, Any]:
    """Exact 1-loop 4D-Hypercubic x [0..L5-1] 5D-BZ self-consistent CliffordCLR equilibrium."""
    kx = 4.0 * np.sin(np.pi * np.arange(Lx) / Lx) ** 2
    kp = 4.0 * np.sin(np.pi * np.arange(Lp) / Lp) ** 2
    KX, KY, KZ, KW = np.meshgrid(kx, kp, kp, kp, indexing="ij")
    kh2_all = (KX + KY + KZ + KW).ravel()
    vals, cnts = np.unique(np.round(kh2_all, 12), return_counts=True)
    w_bz = cnts.astype(np.float64) / float(np.sum(cnts))

    r_par = np.array([9.0] + [10.0] * (L5 - 2) + [9.0], dtype=np.float64)
    r_perp = np.array([9.5] + [10.0] * (L5 - 3) + [9.5], dtype=np.float64)
    T_l = np.array([T_wall] + [T_bulk] * (L5 - 2) + [T_wall], dtype=np.float64)

    def compute_c(Kp: np.ndarray, Kv: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        L5m = np.zeros((L5, L5), dtype=np.float64)
        for s in range(L5 - 1):
            L5m[s, s] += Kv[s]; L5m[s + 1, s + 1] += Kv[s]
            L5m[s, s + 1] -= Kv[s]; L5m[s + 1, s] -= Kv[s]
        M = np.broadcast_to(L5m, (len(vals), L5, L5)).copy()
        idx = np.arange(L5)
        M[:, idx, idx] += vals[:, None] * Kp[None, :] + m0_sq
        G = np.linalg.inv(M)
        diagG = G[:, idx, idx]
        var_par = (T_l / 4.0) * np.sum((w_bz * vals)[:, None] * diagG, axis=0)
        c_par = np.exp(-0.5 * var_par)
        c_perp = np.zeros(L5 - 1, dtype=np.float64)
        for s in range(L5 - 1):
            diffG = G[:, s, s] + G[:, s + 1, s + 1] - 2.0 * G[:, s, s + 1]
            var_v = 0.5 * (T_l[s] + T_l[s + 1]) * float(np.sum(w_bz * diffG))
            c_perp[s] = math.exp(-0.5 * var_v)
        return c_par, c_perp

    x0 = np.concatenate([np.full(L5, 4.0), np.full(L5 - 1, 4.2)])

    def res(x: np.ndarray) -> np.ndarray:
        Kp = np.maximum(x[:L5], 1e-4)
        Kv = np.maximum(x[L5:], 1e-4)
        cp, cv = compute_c(Kp, Kv)
        return np.concatenate([
            cp * (i1e(Kp) / i0e(Kp)) - 2.0 * Kp / r_par,
            cv * (i1e(Kv) / i0e(Kv)) - 2.0 * Kv / r_perp,
        ])

    sol = root(res, x0, tol=1e-13)
    assert sol.success, f"Hypercubic 1-loop solve failed: {sol.message}"
    Kp, Kv = sol.x[:L5], sol.x[L5:]
    cp, cv = compute_c(Kp, Kv)
    return {
        "K_par": [float(v) for v in Kp],
        "K_perp": [float(v) for v in Kv],
        "c_par": [float(v) for v in cp],
        "c_perp": [float(v) for v in cv],
    }


# =============================================================================
# 2. Pillar 1 Live 5D C99 Wrappers & Equal-Living-Energy Matcher
# =============================================================================

def build_coh_drive_profile(Lx: int = HC_LX) -> np.ndarray:
    x = np.arange(Lx, dtype=np.float64)
    return sum(np.cos(2.0 * math.pi * m * x / Lx) for m in range(1, HC_M_MODES + 1)) / math.sqrt(HC_M_MODES)


def build_scram_drive_profile(Lx: int, stage_id: int, block_id: int) -> tuple[np.ndarray, list[float]]:
    k0, k1 = b5e.make_cb13b_philox_key(stage_id, block_id, 0)
    r4 = philox4x32_10_py(0, 0, block_id, 0x5C01, k0, k1)
    phases = [2.0 * math.pi * ((float(v) + 0.5) / 4294967296.0) for v in r4[:HC_M_MODES]]
    x = np.arange(Lx, dtype=np.float64)
    phi = sum(np.cos(2.0 * math.pi * (m + 1) * x / Lx + phases[m]) for m in range(HC_M_MODES)) / math.sqrt(HC_M_MODES)
    return phi, phases


def call_4diamond_5d(
    lib: ctypes.CDLL,
    T_wall: float,
    A_par: float,
    A_perp: float,
    K_init_par: np.ndarray,
    K_init_perp: np.ndarray,
    k0: int, k1: int, stream_id: int,
    alpha_shift: float = 0.0,
    freeze_mode: int = 0,
    mala_clr_bonds: int = 0,
    n_therm: int = D4_N_THERM,
    n_meas: int = D4_N_MEAS,
) -> dict[str, Any]:
    dptr = ctypes.POINTER(ctypes.c_double)
    ki_p = np.ascontiguousarray(K_init_par, dtype=np.float64)
    ki_v = np.ascontiguousarray(K_init_perp, dtype=np.float64)
    Kp = np.zeros(D4_L5, dtype=np.float64)
    Kv = np.zeros(D4_L5 - 1, dtype=np.float64)
    cp = np.zeros(D4_L5, dtype=np.float64)
    cv = np.zeros(D4_L5 - 1, dtype=np.float64)
    diag = np.zeros(4, dtype=np.float64)
    lib.run_live_4diamond_5d(
        D4_LX, D4_LP, D4_L5,
        D4_T, T_wall, D4_M0_SQ, D4_GAMMA_S, D4_ETA_CLR,
        D4_DT, n_therm, n_meas,
        A_par, A_perp, alpha_shift, freeze_mode, mala_clr_bonds,
        ki_p.ctypes.data_as(dptr), ki_v.ctypes.data_as(dptr),
        k0, k1, stream_id,
        Kp.ctypes.data_as(dptr), Kv.ctypes.data_as(dptr),
        cp.ctypes.data_as(dptr), cv.ctypes.data_as(dptr),
        diag.ctypes.data_as(dptr),
    )
    return {
        "Kp_s": Kp, "Kv_s": Kv, "cp_s": cp, "cv_s": cv,
        "min_K": float(diag[0]), "max_K": float(diag[1]),
        "mala_acc_rate": float(diag[2]), "kin_T_bulk": float(diag[3]),
    }


def call_hc5d_flux(
    lib: ctypes.CDLL,
    T_wall_x: np.ndarray,
    A_par_x: np.ndarray,
    A_perp_x: np.ndarray,
    K_init_par: np.ndarray,
    K_init_perp: np.ndarray,
    k0: int, k1: int, stream_id: int,
    pure_gauge_chi: np.ndarray | None = None,
    freeze_mode: int = 0,
    Lx: int = HC_LX,
    Lp: int = HC_LP,
    L5: int = HC_L5,
    n_therm: int = HC_N_THERM,
    n_meas: int = HC_N_MEAS,
) -> dict[str, Any]:
    dptr = ctypes.POINTER(ctypes.c_double)
    Tw = np.ascontiguousarray(T_wall_x, dtype=np.float64)
    Ap = np.ascontiguousarray(A_par_x, dtype=np.float64)
    Av = np.ascontiguousarray(A_perp_x, dtype=np.float64)
    chi = np.zeros(Lx, dtype=np.float64) if pure_gauge_chi is None else np.ascontiguousarray(pure_gauge_chi, dtype=np.float64)
    ki_p = np.ascontiguousarray(K_init_par, dtype=np.float64).reshape(Lx, L5)
    ki_v = np.ascontiguousarray(K_init_perp, dtype=np.float64).reshape(Lx, L5 - 1)

    Kp = np.zeros((Lx, L5), dtype=np.float64)
    cp = np.zeros((Lx, L5), dtype=np.float64)
    Jp = np.zeros((Lx, L5), dtype=np.float64)
    Kv = np.zeros((Lx, L5 - 1), dtype=np.float64)
    cv = np.zeros((Lx, L5 - 1), dtype=np.float64)
    Jv = np.zeros((Lx, L5 - 1), dtype=np.float64)
    diag = np.zeros(6, dtype=np.float64)

    lib.run_live_hc5d_flux(
        Lx, Lp, L5,
        HC_T, Tw.ctypes.data_as(dptr), HC_M0_SQ, HC_GAMMA_S, HC_ETA_CLR,
        HC_DT, n_therm, n_meas,
        Ap.ctypes.data_as(dptr), Av.ctypes.data_as(dptr), chi.ctypes.data_as(dptr),
        freeze_mode,
        ki_p.ctypes.data_as(dptr), ki_v.ctypes.data_as(dptr),
        k0, k1, stream_id,
        Kp.ctypes.data_as(dptr), cp.ctypes.data_as(dptr), Jp.ctypes.data_as(dptr),
        Kv.ctypes.data_as(dptr), cv.ctypes.data_as(dptr), Jv.ctypes.data_as(dptr),
        diag.ctypes.data_as(dptr),
    )
    return {
        "Kp": Kp, "cp": cp, "Jp": Jp,
        "Kv": Kv, "cv": cv, "Jv": Jv,
        "Ew_h": float(diag[0]), "Ew_v": float(diag[1]),
        "min_K": float(diag[2]), "max_K": float(diag[3]),
        "kin_T_wall": float(diag[4]), "kin_T_bulk": float(diag[5]),
    }


def match_scrambled_live_energy(
    lib: ctypes.CDLL,
    Phi_scram: np.ndarray,
    dE_target: float,
    Ew_h_base: float,
    Tw_base: np.ndarray,
    zeros_x: np.ndarray,
    ki_p: np.ndarray,
    ki_v: np.ndarray,
    k0: int, k1: int, stream_id: int,
) -> tuple[dict[str, Any], float, float, int]:
    """Match ACTUAL live 5D microscopic wall excess energy dE_wall(scram) == dE_target via secant."""
    def eval_lam(lam: float) -> tuple[dict[str, Any], float]:
        A_s = lam * math.sqrt(2.0 * HC_EPS_COH) * Phi_scram
        res = call_hc5d_flux(lib, Tw_base, A_s, zeros_x, ki_p, ki_v, k0, k1, stream_id)
        return res, res["Ew_h"] - Ew_h_base

    lam0 = 1.0
    res0, dE0 = eval_lam(lam0)
    err0 = abs(dE0 - dE_target) / abs(dE_target)
    if err0 < 1e-5:
        return res0, lam0, err0, 1

    lam1 = lam0 * math.sqrt(max(0.1, dE_target / max(dE0, 1e-12)))
    res1, dE1 = eval_lam(lam1)
    err1 = abs(dE1 - dE_target) / abs(dE_target)
    best_res, best_lam, best_err = (res1, lam1, err1) if err1 < err0 else (res0, lam0, err0)
    n_eval = 2

    x_prev, y_prev = lam0 * lam0, dE0 - dE_target
    x_curr, y_curr = lam1 * lam1, dE1 - dE_target

    for _ in range(4):
        if best_err < 1e-5:
            break
        denom = y_curr - y_prev
        if abs(denom) < 1e-15:
            break
        x_next = x_curr - y_curr * (x_curr - x_prev) / denom
        if x_next <= 0.05 or x_next > 25.0:
            x_next = x_curr * (dE_target / max(y_curr + dE_target, 1e-12))
        lam_next = math.sqrt(x_next)
        res_n, dE_n = eval_lam(lam_next)
        n_eval += 1
        err_n = abs(dE_n - dE_target) / abs(dE_target)
        if err_n < best_err:
            best_res, best_lam, best_err = res_n, lam_next, err_n
        x_prev, y_prev = x_curr, y_curr
        x_curr, y_curr = x_next, dE_n - dE_target

    return best_res, float(best_lam), float(best_err), n_eval


# =============================================================================
# 3. Pillar 2 Operational 5D Equivalence-Principle Geometry Probe
# =============================================================================

def measure_pillar2_5d_geometry(lib: ctypes.CDLL, Kp_xs: np.ndarray, Kv_xs: np.ndarray) -> dict[str, Any]:
    """Operational 5D clocks, horizontal & vertical Yukawa rulers, real-time Verlet 4D planar
    wave speeds, and real-time Verlet 5D 1st KK mode frequency on live 5D slab background."""
    Lx, L5 = Kp_xs.shape
    dptr = ctypes.POINTER(ctypes.c_double)

    # Layer-mean live profiles (symmetrized across outer walls s=0, L5-1; normalized by bulk center s=2)
    Kp_s = np.mean(Kp_xs, axis=0)
    Kv_s = np.mean(Kv_xs, axis=0)
    K_ref = 0.5 * (Kp_s[L5 // 2 - 1] + Kp_s[L5 // 2])
    s_par = Kp_s / K_ref
    s_perp = Kv_s / K_ref

    # Exact site-averaged 5D living reciprocal inertia Z_raw(s) = (8*Kp + adjacent Kv) / r_s
    Z_raw = np.zeros(L5, dtype=np.float64)
    for s in range(L5):
        tot = 8.0 * Kp_s[s]
        cnt = 8.0
        if s > 0:
            tot += Kv_s[s - 1]; cnt += 1.0
        if s < L5 - 1:
            tot += Kv_s[s]; cnt += 1.0
        Z_raw[s] = tot / cnt
    Z_ref = 0.5 * (Z_raw[L5 // 2 - 1] + Z_raw[L5 // 2])
    Z_liv = Z_raw / Z_ref
    Z_lap = np.ones(L5, dtype=np.float64)

    # 2A. Operational 4D horizontal Yukawa rulers on wall (s=0) & bulk (s=2)
    A1d = np.zeros((Lx, Lx), dtype=np.float64)
    for x in range(Lx):
        A1d[x, x] = 2.0
        A1d[x, (x + 1) % Lx] = -1.0
        A1d[x, (x - 1) % Lx] = -1.0
    rhs1 = np.zeros(Lx, dtype=np.float64); rhs1[0] = 1.0
    yuk_horiz: dict[str, dict[str, float]] = {}
    for tag, s_idx in [("wall", 0), ("bulk", L5 // 2)]:
        G = np.linalg.solve(s_par[s_idx] * A1d + (P2_YUK_KAPPA ** 2) * np.eye(Lx), rhs1)
        ell = 1.0 / math.acosh(0.5 * (G[2] + G[0]) / G[1])
        sqrt_s_op = P2_YUK_KAPPA / math.sqrt(2.0 * (math.cosh(1.0 / ell) - 1.0))
        s_op = sqrt_s_op ** 2
        yuk_horiz[tag] = {
            "ell": float(ell),
            "sqrt_s_op": float(sqrt_s_op),
            "s_op": float(s_op),
            "s_exact": float(s_par[s_idx]),
            "rel_err": float(abs(s_op - s_par[s_idx]) / s_par[s_idx]),
        }

    # 2B. Operational 5D vertical wall-to-bulk Yukawa stiffness s_perp_op(0,1)
    L5m = np.zeros((L5, L5), dtype=np.float64)
    for s in range(L5 - 1):
        L5m[s, s] += s_perp[s]; L5m[s + 1, s + 1] += s_perp[s]
        L5m[s, s + 1] -= s_perp[s]; L5m[s + 1, s] -= s_perp[s]
    rhs5 = np.zeros(L5, dtype=np.float64); rhs5[-1] = 1.0
    G5 = np.linalg.solve(L5m + (P2_YUK_KAPPA ** 2) * np.eye(L5), rhs5)
    s_perp0_op = float((P2_YUK_KAPPA ** 2) * G5[0] / (G5[1] - G5[0]))
    s_perp0_err = abs(s_perp0_op - float(s_perp[0])) / float(s_perp[0])

    # 2C. Real-time symplectic Verlet rest clocks on wall (s=0) & bulk (s=2)
    clk_out: dict[str, float] = {}
    max_H_drift = 0.0
    for mtag, Z_arr in [("liv", Z_liv), ("lap", Z_lap)]:
        for ltag, s_idx in [("wall", 0), ("bulk", L5 // 2)]:
            res = np.zeros(3, dtype=np.float64)
            lib.p2_rest_clock_verlet(float(Z_arr[s_idx]), P2_CLK_MU_SQ, P2_CLK_DT, P2_CLK_STEPS, res.ctypes.data_as(dptr))
            clk_out[f"omega_{ltag}_{mtag}"] = float(res[0])
            max_H_drift = max(max_H_drift, float(res[1]))
    clk_ratio_liv = clk_out["omega_wall_liv"] / clk_out["omega_bulk_liv"]
    clk_ratio_lap = clk_out["omega_wall_lap"] / clk_out["omega_bulk_lap"]
    clk_ratio_pred = math.sqrt(float(Z_liv[0]) / float(Z_liv[L5 // 2]))
    clk_ratio_err = abs(clk_ratio_liv - clk_ratio_pred) / clk_ratio_pred

    # 2D. Real-time symplectic Verlet 4D planar wave speeds (cos, sin avg) on wall & bulk
    wave_out: dict[str, float] = {}
    for mtag, Z_arr in [("liv", Z_liv), ("lap", Z_lap)]:
        for ltag, s_idx in [("wall", 0), ("bulk", L5 // 2)]:
            res = np.zeros(4, dtype=np.float64)
            lib.p2_planar_wave_1d_verlet(
                Lx, float(s_par[s_idx]), float(Z_arr[s_idx]), 1,
                P2_WAVE_DT, P2_WAVE_STEPS, res.ctypes.data_as(dptr),
            )
            wave_out[f"c_{ltag}_{mtag}"] = float(res[0])
            max_H_drift = max(max_H_drift, float(res[2]))

    # Operational local speed of light: c_local = c_prop / (sqrt_s_op * (omega_clock / sqrt(mu_sq)))
    c_local_wall_liv = wave_out["c_wall_liv"] / (yuk_horiz["wall"]["sqrt_s_op"] * (clk_out["omega_wall_liv"] / math.sqrt(P2_CLK_MU_SQ)))
    c_local_bulk_liv = wave_out["c_bulk_liv"] / (yuk_horiz["bulk"]["sqrt_s_op"] * (clk_out["omega_bulk_liv"] / math.sqrt(P2_CLK_MU_SQ)))
    c_local_wall_lap = wave_out["c_wall_lap"] / (yuk_horiz["wall"]["sqrt_s_op"] * (clk_out["omega_wall_lap"] / math.sqrt(P2_CLK_MU_SQ)))

    # Operational wall-to-bulk coordinate light-slowing ratio vs exact 5D anisotropic prediction
    slow_ratio_meas = math.log(wave_out["c_wall_liv"] / wave_out["c_bulk_liv"]) / math.log(wave_out["c_wall_lap"] / wave_out["c_bulk_lap"])
    slow_ratio_pred = 1.0 + math.log(float(Z_liv[0]) / float(Z_liv[L5 // 2])) / math.log(float(s_par[0]) / float(s_par[L5 // 2]))
    slow_ratio_err = abs(slow_ratio_meas - slow_ratio_pred) / abs(slow_ratio_pred)

    # 2E. Real-time symplectic Verlet 5D 1st Kaluza-Klein vertical mode frequency (liv & lap)
    D5_liv = np.diag(np.sqrt(Z_liv)) @ L5m @ np.diag(np.sqrt(Z_liv))
    eigs5, vecs5 = np.linalg.eigh(D5_liv)
    w_kk1_pred_liv = float(math.sqrt(eigs5[1]))
    phi0_kk1 = np.ascontiguousarray(1e-3 * np.sqrt(Z_liv) * vecs5[:, 1], dtype=np.float64)
    res_kk = np.zeros(3, dtype=np.float64)
    lib.p2_kk1_vertical_mode_verlet(
        L5, np.ascontiguousarray(s_perp, dtype=np.float64).ctypes.data_as(dptr),
        np.ascontiguousarray(Z_liv, dtype=np.float64).ctypes.data_as(dptr),
        phi0_kk1.ctypes.data_as(dptr), P2_KK_DT, P2_KK_STEPS, res_kk.ctypes.data_as(dptr),
    )
    w_kk1_meas_liv = float(res_kk[0])
    max_H_drift = max(max_H_drift, float(res_kk[1]))
    w_kk1_err = abs(w_kk1_meas_liv - w_kk1_pred_liv) / w_kk1_pred_liv

    return {
        "s_par": [float(v) for v in s_par],
        "s_perp": [float(v) for v in s_perp],
        "Z_liv": [float(v) for v in Z_liv],
        "yukawa_horiz": yuk_horiz,
        "yukawa_vert_01": {
            "s_perp_op": s_perp0_op,
            "s_perp_exact": float(s_perp[0]),
            "rel_err": float(s_perp0_err),
        },
        "clocks": {
            **clk_out,
            "ratio_liv": float(clk_ratio_liv),
            "ratio_lap": float(clk_ratio_lap),
            "ratio_pred_liv": float(clk_ratio_pred),
            "rel_err_liv": float(clk_ratio_err),
        },
        "waves": {
            **wave_out,
            "c_local_wall_liv": float(c_local_wall_liv),
            "c_local_bulk_liv": float(c_local_bulk_liv),
            "c_local_wall_lap": float(c_local_wall_lap),
            "slow_ratio_meas": float(slow_ratio_meas),
            "slow_ratio_pred": float(slow_ratio_pred),
            "slow_ratio_rel_err": float(slow_ratio_err),
        },
        "kk1_vertical": {
            "omega_meas_liv": w_kk1_meas_liv,
            "omega_pred_liv": w_kk1_pred_liv,
            "rel_err": float(w_kk1_err),
        },
        "max_H_drift": float(max_H_drift),
    }


# =============================================================================
# 4. Pillar 3 Live-Profile 5D Curved-Slab Curvature-Response Evaluator
# =============================================================================

class Slab5DLiveProbe:
    """Quadrature-matched 5D curved-slab effective-action probe accepting full live
    (Lx, L5) horizontal and (Lx, L5-1) vertical stiffness profiles."""

    def __init__(self, Lx: int = P3_LX_DEF, Np: int = P3_NP_DEF, L5: int = P3_L5_DEF, amp: float = P3_AMP_CURV):
        self.Lx = Lx
        self.Np = Np
        self.L5 = L5
        self.N5 = Lx * L5
        self.x = np.arange(Lx, dtype=np.float64)
        ks = 2.0 * np.pi * np.arange(Np) / Np
        k1, k2, k3 = np.meshgrid(
            4.0 * np.sin(ks / 2.0) ** 2,
            4.0 * np.sin(ks / 2.0) ** 2,
            4.0 * np.sin(ks / 2.0) ** 2,
            indexing="ij",
        )
        kp_u, kp_cnt = np.unique(np.round((k1 + k2 + k3).ravel(), 12), return_counts=True)
        self.kp_u = kp_u
        self.kp_w = kp_cnt.astype(np.float64) / float(Np ** 3)

        dx = ((self.x + Lx // 2) % Lx) - Lx // 2
        width = P3_WIDTH_REF * (Lx / 32.0)
        E_env = amp * np.exp(-0.5 * (dx / width) ** 2)
        p_fast = 2.0 * math.pi * max(2, int(round(P3_PFAST_REF * Lx / 32.0))) / Lx
        self.sig_fc = E_env * np.cos(p_fast * self.x)
        self.sig_fs = E_env * np.sin(p_fast * self.x)
        self.sig_sl = E_env / math.sqrt(2.0)
        self.quadrature_identity_err = float(
            np.max(np.abs(0.5 * (self.sig_fc ** 2 + self.sig_fs ** 2) - self.sig_sl ** 2))
        )

        self.geoms: dict[str, tuple[np.ndarray, np.ndarray, float, np.ndarray]] = {}
        for name, sig in [
            ("fc_p", self.sig_fc), ("fc_m", -self.sig_fc),
            ("fs_p", self.sig_fs), ("fs_m", -self.sig_fs),
            ("sl_p", self.sig_sl), ("sl_m", -self.sig_sl),
        ]:
            Om = np.exp(sig)
            R = -6.0 * (np.roll(Om, -1) + np.roll(Om, 1) - 2.0 * Om) / (Om ** 3)
            R_dens = 6.0 * (np.roll(Om, -1) - Om) ** 2
            int_R = float(np.sum((Om ** 4) * R))
            self.geoms[name] = (Om, R, int_R, R_dens)

        def even_intR(pfx: str) -> float:
            return 0.5 * (self.geoms[f"{pfx}_p"][2] + self.geoms[f"{pfx}_m"][2])

        def even_Rdens(pfx: str) -> np.ndarray:
            return 0.5 * (self.geoms[f"{pfx}_p"][3] + self.geoms[f"{pfx}_m"][3])

        self.d_intR = 0.5 * (even_intR("fc") + even_intR("fs")) - even_intR("sl")
        w_R = 0.5 * (even_Rdens("fc") + even_Rdens("fs")) - even_Rdens("sl")
        self.w_R = w_R / float(np.sum(w_R))

    def _compute_site_Z(self, Kp_xs: np.ndarray, Kv_xs: np.ndarray) -> np.ndarray:
        """Exact site-averaged 5D living stiffness Z_{x,s} on 4D-Hypercubic x [0..L5-1]."""
        Lx, L5 = self.Lx, self.L5
        Kh_link = 0.5 * (Kp_xs + np.roll(Kp_xs, -1, axis=0))
        Kh_left = np.roll(Kh_link, 1, axis=0)
        Z = np.zeros((Lx, L5), dtype=np.float64)
        for s in range(L5):
            tot = 6.0 * Kp_xs[:, s] + Kh_link[:, s] + Kh_left[:, s]
            cnt = 8.0
            if s > 0:
                tot = tot + Kv_xs[:, s - 1]; cnt += 1.0
            if s < L5 - 1:
                tot = tot + Kv_xs[:, s]; cnt += 1.0
            Z[:, s] = tot / cnt
        return Z

    def _eval_hk_pv_one(
        self,
        Kp_xs: np.ndarray,
        Kv_xs: np.ndarray,
        op_name: str,
        K_ref: float,
        xi: float,
        m2_light: float,
        stat_sign: float,
        pv_m1_override: float | None = None,
    ) -> tuple[float, float]:
        Lx, L5, N5 = self.Lx, self.L5, self.N5
        # Normalize to dimensionless operational wall stiffness s = J / K_ref
        # so UV cutoffs (tau_UV = 1.0, M1 = 1.0) and masses live strictly in physical wall units!
        sp_xs = Kp_xs / K_ref
        sv_xs = Kv_xs / K_ref
        use_phys_wall = op_name in ("micro_H_Z_phys", "micro_H_Z_meanclk", "bare_clock", "cov_5d")
        if use_phys_wall:
            sw_sym = 0.5 * (sp_xs[:, 0] + sp_xs[:, L5 - 1]) if L5 > 1 else sp_xs[:, 0]
            sqrt_sw = np.sqrt(sw_sym)
        else:
            sqrt_sw = np.ones(Lx, dtype=np.float64)

        Kh_link = 0.5 * (sp_xs + np.roll(sp_xs, -1, axis=0))
        Z_xs = self._compute_site_Z(sp_xs, sv_xs) if op_name in ("micro_H_Z_phys", "micro_H_Z_meanclk") else None
        if op_name == "cov_5d":
            Kv_site = np.ones((Lx, L5), dtype=np.float64)
            if L5 > 1:
                Kv_site[:, 0] = sv_xs[:, 0]
                Kv_site[:, L5 - 1] = sv_xs[:, L5 - 2]
                for s in range(1, L5 - 1):
                    Kv_site[:, s] = 0.5 * (sv_xs[:, s - 1] + sv_xs[:, s])
            Kv_mid_x = 0.5 * (Kv_site + np.roll(Kv_site, -1, axis=0))
        else:
            Kv_site = None
            Kv_mid_x = None

        M1 = P3_PV_M1 if pv_m1_override is None else float(pv_m1_override)
        M2 = 2.0 * M1 - m2_light
        hk_map: dict[str, float] = {}
        pv_map: dict[str, float] = {}

        ix = np.arange(Lx)
        ip = (ix + 1) % Lx
        s_idx = np.arange(L5)
        u_g = (ix[:, None] * L5 + s_idx[None, :]).ravel()
        v_g = (ip[:, None] * L5 + s_idx[None, :]).ravel()
        if L5 > 1:
            s_v = np.arange(L5 - 1)
            u_v = (ix[:, None] * L5 + s_v[None, :]).ravel()
            v_v = (ix[:, None] * L5 + (s_v[None, :] + 1)).ravel()

        for gk, (Om_p, _, _, _) in self.geoms.items():
            Om = sqrt_sw * Om_p
            R = -6.0 * (np.roll(Om, -1) + np.roll(Om, 1) - 2.0 * Om) / (Om ** 3)
            Om2_g = np.broadcast_to((Om ** 2)[:, None], (Lx, L5))
            Om4_g = np.broadcast_to((Om ** 4)[:, None], (Lx, L5))
            A0 = np.zeros((N5, N5), dtype=np.float64)

            if op_name == "cov_5d":
                assert Kv_site is not None and Kv_mid_x is not None
                sqrt_g5 = Om4_g / ((sp_xs ** 2) * np.sqrt(Kv_site))
                wh = ((Om * np.roll(Om, -1))[:, None] / (Kh_link * np.sqrt(Kv_mid_x))).ravel()
                np.add.at(A0, (u_g, u_g), wh); np.add.at(A0, (v_g, v_g), wh)
                A0[u_g, v_g] -= wh; A0[v_g, u_g] -= wh
                if L5 > 1:
                    Kp_mid = 0.5 * (sp_xs[:, :-1] + sp_xs[:, 1:])
                    wv = ((Om[:, None] ** 4) * np.sqrt(sv_xs) / (Kp_mid ** 2)).ravel()
                    np.add.at(A0, (u_v, u_v), wv); np.add.at(A0, (v_v, v_v), wv)
                    A0[u_v, v_v] -= wv; A0[v_v, u_v] -= wv
                if xi != 0.0:
                    A0[np.arange(N5), np.arange(N5)] += (sqrt_g5 * xi * sp_xs * R[:, None]).ravel()
                inv2 = (1.0 / np.sqrt(sqrt_g5)).ravel()
                dk = (sp_xs / Om2_g).ravel()
                B0 = A0 * inv2[:, None] * inv2[None, :]
                ev0 = np.linalg.eigvalsh(B0[None, :, :] + self.kp_u[:, None, None] * np.diag(dk)[None, :, :])
                ev_l, ev_1, ev_2 = ev0 + m2_light, ev0 + M1, ev0 + M2
                tau_u = P3_TAU_UV
            else:
                Kh_use = np.ones((Lx, L5), dtype=np.float64) if op_name == "p2_can" else Kh_link
                wh = (Kh_use * (Om * np.roll(Om, -1))[:, None]).ravel()
                np.add.at(A0, (u_g, u_g), wh); np.add.at(A0, (v_g, v_g), wh)
                A0[u_g, v_g] -= wh; A0[v_g, u_g] -= wh
                if L5 > 1:
                    wv = (sv_xs * (Om[:, None] ** 4)).ravel()
                    np.add.at(A0, (u_v, u_v), wv); np.add.at(A0, (v_v, v_v), wv)
                    A0[u_v, v_v] -= wv; A0[v_v, u_v] -= wv
                if xi != 0.0:
                    curv_k = np.ones((Lx, L5), dtype=np.float64) if op_name == "p2_can" else sp_xs
                    A0[np.arange(N5), np.arange(N5)] += (curv_k * xi * (R * (Om ** 4))[:, None]).ravel()

                if op_name in ("micro_H_Z_phys", "micro_H_Z_meanclk"):
                    assert Z_xs is not None
                    inv2 = (np.sqrt(Z_xs) / Om2_g).ravel()
                    dk = ((Z_xs * sp_xs) / Om2_g).ravel()
                    B0 = A0 * inv2[:, None] * inv2[None, :]
                    M_base = B0[None, :, :] + self.kp_u[:, None, None] * np.diag(dk)[None, :, :]
                    zd = Z_xs.ravel()
                    ev_l = np.linalg.eigvalsh(M_base + np.diag(zd * m2_light)[None, :, :])
                    ev_1 = np.linalg.eigvalsh(M_base + np.diag(zd * M1)[None, :, :])
                    ev_2 = np.linalg.eigvalsh(M_base + np.diag(zd * M2)[None, :, :])
                    Z_wall_x = 0.5 * (Z_xs[:, 0] + Z_xs[:, L5 - 1]) if L5 > 1 else Z_xs[:, 0]
                    if op_name == "micro_H_Z_phys":
                        Z_wall_scale = float(np.sum(self.w_R * Z_wall_x))
                    else:
                        Z_wall_scale = float(np.mean(Z_wall_x))
                    tau_u = P3_TAU_UV / Z_wall_scale
                elif op_name == "ep":
                    inv2 = (1.0 / (np.sqrt(sp_xs) * Om2_g)).ravel()
                    dk = (1.0 / Om2_g).ravel()
                    B0 = A0 * inv2[:, None] * inv2[None, :]
                    ev0 = np.linalg.eigvalsh(B0[None, :, :] + self.kp_u[:, None, None] * np.diag(dk)[None, :, :])
                    ev_l, ev_1, ev_2 = ev0 + m2_light, ev0 + M1, ev0 + M2
                    tau_u = P3_TAU_UV
                elif op_name in ("bare_clock", "bare_coord"):
                    inv2 = (1.0 / Om2_g).ravel()
                    dk = (sp_xs / Om2_g).ravel()
                    B0 = A0 * inv2[:, None] * inv2[None, :]
                    ev0 = np.linalg.eigvalsh(B0[None, :, :] + self.kp_u[:, None, None] * np.diag(dk)[None, :, :])
                    ev_l, ev_1, ev_2 = ev0 + m2_light, ev0 + M1, ev0 + M2
                    tau_u = P3_TAU_UV
                elif op_name == "p2_can":
                    inv2 = (1.0 / Om2_g).ravel()
                    dk = (1.0 / Om2_g).ravel()
                    B0 = A0 * inv2[:, None] * inv2[None, :]
                    ev0 = np.linalg.eigvalsh(B0[None, :, :] + self.kp_u[:, None, None] * np.diag(dk)[None, :, :])
                    ev_l, ev_1, ev_2 = ev0 + m2_light, ev0 + M1, ev0 + M2
                    tau_u = P3_TAU_UV
                else:
                    raise ValueError(f"Unknown op_name={op_name}")

            hk_map[gk] = float(np.dot(self.kp_w, (-stat_sign) * np.sum(exp1(tau_u * ev_l), axis=1)))
            pv_map[gk] = float(np.dot(self.kp_w, stat_sign * np.sum(np.log(ev_l) - 2.0 * np.log(ev_1) + np.log(ev_2), axis=1)))

        def combine(m: dict[str, float]) -> float:
            g_fc = 0.5 * (m["fc_p"] + m["fc_m"])
            g_fs = 0.5 * (m["fs_p"] + m["fs_m"])
            g_sl = 0.5 * (m["sl_p"] + m["sl_m"])
            return -(0.5 * (g_fc + g_fs) - g_sl) / self.d_intR

        return combine(hk_map), combine(pv_map)

    def eval_op_four(self, Kp_xs: np.ndarray, Kv_xs: np.ndarray, op_name: str, K_ref: float, pv_m1_override: float | None = None) -> dict[str, float]:
        hb, pb = self._eval_hk_pv_one(Kp_xs, Kv_xs, op_name, K_ref, 0.0, P3_M2_BOS, +0.5, pv_m1_override=pv_m1_override)
        hl, pl = self._eval_hk_pv_one(Kp_xs, Kv_xs, op_name, K_ref, 0.25, P3_M2_LICHN, -2.0, pv_m1_override=pv_m1_override)
        return {"hk_bos": hb, "pv_bos": pb, "hk_lichn": hl, "pv_lichn": pl}

    def eval_all_ops(self, Kp_xs: np.ndarray, Kv_xs: np.ndarray, K_ref: float, ops: list[str] | None = None) -> dict[str, dict[str, float]]:
        use_ops = ALL_P3_OPS if ops is None else ops
        return {op: self.eval_op_four(Kp_xs, Kv_xs, op, K_ref) for op in use_ops}

    def eval_conformal_ratios(self, Kp_xs: np.ndarray, Kv_xs: np.ndarray, op_name: str, K_ref: float) -> dict[str, float]:
        hb, pb = self._eval_hk_pv_one(Kp_xs, Kv_xs, op_name, K_ref, 0.0, P3_M2_BOS, +0.5)
        hc, pc = self._eval_hk_pv_one(Kp_xs, Kv_xs, op_name, K_ref, 1.0 / 6.0, P3_M2_CONF, +0.5)
        return {
            "hk_ratio": float(hc / hb),
            "pv_ratio": float(pc / pb),
            "F_bos_hk": float(hb),
            "F_bos_pv": float(pb),
        }


# =============================================================================
# 5. Deterministic & Fixed-Key Control Stage (STAGE_DET = 99)
# =============================================================================

def run_stage_99(lib: ctypes.CDLL, meta_bind: dict[str, Any]) -> dict[str, Any]:
    t0 = time.perf_counter()

    # 1. Exact 1-loop 5D-BZ analytical derivations (zero free parameters)
    th_4d = solve_4diamond_5d_1loop()
    th_hc = solve_hypercubic_5d_1loop()

    # 2. Exact L5=1 pure-4D single-layer diffeomorphism-invariance control (uniform K: 3.5 -> 3.6)
    #    Includes ALL operators including p2_can and micro_H_Z_meanclk!
    ev1 = Slab5DLiveProbe(Lx=P3_LX_DEF, Np=P3_NP_DEF, L5=1)
    Kp1_a = np.full((P3_LX_DEF, 1), 3.50, dtype=np.float64)
    Kp1_b = np.full((P3_LX_DEF, 1), 3.60, dtype=np.float64)
    Kv1_e = np.zeros((P3_LX_DEF, 0), dtype=np.float64)
    l5_1_diffeo: dict[str, dict[str, float]] = {}
    for op in ALL_P3_OPS:
        fa = ev1.eval_op_four(Kp1_a, Kv1_e, op, K_ref=3.50)
        fb = ev1.eval_op_four(Kp1_b, Kv1_e, op, K_ref=3.50)
        slopes = {ch: (fb[ch] - fa[ch]) / 0.10 for ch in CH4_SUFFIX}
        l5_1_diffeo[op] = {**slopes, "max_abs_slope": float(max(abs(v) for v in slopes.values()))}
    l5_1_phys_max_err = max(
        l5_1_diffeo[op]["max_abs_slope"]
        for op in ["micro_H_Z_phys", "micro_H_Z_meanclk", "bare_clock", "ep", "p2_can", "cov_5d"]
    )
    l5_1_coord_min_violation = min(abs(l5_1_diffeo["bare_coord"][ch]) for ch in CH4_SUFFIX)

    # 3. Fixed-key C99 live-5D causal controls (disjoint STAGE_DET = 99)
    k0_d, k1_d = b5e.make_cb13b_philox_key(STAGE_DET, 0, 0)
    ki_4d_p = np.array(th_4d["K_par"], dtype=np.float64)
    ki_4d_v = np.array(th_4d["K_perp"], dtype=np.float64)
    ki_hc_p = np.broadcast_to(np.array(th_hc["K_par"], dtype=np.float64)[None, :], (HC_LX, HC_L5)).copy()
    ki_hc_v = np.broadcast_to(np.array(th_hc["K_perp"], dtype=np.float64)[None, :], (HC_LX, HC_L5 - 1)).copy()
    Tw_hc0 = np.full(HC_LX, HC_T, dtype=np.float64)
    zeros_hc = np.zeros(HC_LX, dtype=np.float64)
    Phi_coh = build_coh_drive_profile(HC_LX)
    A_coh = math.sqrt(2.0 * HC_EPS_COH) * Phi_coh

    # 3a. Uniform global phase shift null on live 4-Diamond (theta -> theta + alpha_0, alpha_0 in {+1.23456789, -2.71828183})
    d4_ref = call_4diamond_5d(lib, D4_T, D4_A_PAR, 0.0, ki_4d_p, ki_4d_v, k0_d, k1_d, 1, alpha_shift=0.0, n_therm=300, n_meas=400)
    unif_shift_max_dK = 0.0
    for alpha_0 in (1.23456789, -2.71828183):
        d4_sh = call_4diamond_5d(lib, D4_T, D4_A_PAR, 0.0, ki_4d_p, ki_4d_v, k0_d, k1_d, 1, alpha_shift=alpha_0, n_therm=300, n_meas=400)
        err_p = float(np.max(np.abs(d4_sh["Kp_s"] - d4_ref["Kp_s"])))
        err_v = float(np.max(np.abs(d4_sh["Kv_s"] - d4_ref["Kv_s"])))
        unif_shift_max_dK = max(unif_shift_max_dK, err_p, err_v)

    # 3b. Pure-gauge link transformation null on live 4D-Hypercubic (A_x = chi_x - chi_{x+1}, theta_x -> theta_x + chi_x)
    chi_gauge = 0.35 * np.sin(2.0 * math.pi * np.arange(HC_LX) / HC_LX) - 0.20 * np.cos(4.0 * math.pi * np.arange(HC_LX) / HC_LX)
    hc_ref = call_hc5d_flux(lib, Tw_hc0, zeros_hc, zeros_hc, ki_hc_p, ki_hc_v, k0_d, k1_d, 2, n_therm=300, n_meas=400)
    hc_pg = call_hc5d_flux(lib, Tw_hc0, zeros_hc, zeros_hc, ki_hc_p, ki_hc_v, k0_d, k1_d, 2, pure_gauge_chi=chi_gauge, n_therm=300, n_meas=400)
    pure_gauge_max_dK = float(max(np.max(np.abs(hc_pg["Kp"] - hc_ref["Kp"])), np.max(np.abs(hc_pg["Kv"] - hc_ref["Kv"]))))

    # 3c. Strict frozen-all-K null (freeze_mode = 2 -> dK === 0.0 identically!)
    hc_frz_all = call_hc5d_flux(lib, Tw_hc0, A_coh, zeros_hc, ki_hc_p, ki_hc_v, k0_d, k1_d, 2, freeze_mode=2, n_therm=300, n_meas=400)
    frz_all_max_dK = float(max(np.max(np.abs(hc_frz_all["Kp"] - ki_hc_p)), np.max(np.abs(hc_frz_all["Kv"] - ki_hc_v))))

    # 3d. Strict CB-013 frozen-bulk + hand-typed Kv control (freeze_mode = 1 paired base vs coh)
    hc_fb_base = call_hc5d_flux(lib, Tw_hc0, zeros_hc, zeros_hc, ki_hc_p, ki_hc_v, k0_d, k1_d, 3, freeze_mode=1, n_therm=600, n_meas=800)
    hc_fb_coh = call_hc5d_flux(lib, Tw_hc0, A_coh, zeros_hc, ki_hc_p, ki_hc_v, k0_d, k1_d, 3, freeze_mode=1, n_therm=600, n_meas=800)
    frz_bulk_max_dK_bulk = float(np.max(np.abs(hc_fb_coh["Kp"][:, 1:-1] - hc_fb_base["Kp"][:, 1:-1])))
    dKw_fb = float(0.5 * (np.mean(hc_fb_coh["Kp"][:, 0] - hc_fb_base["Kp"][:, 0]) + np.mean(hc_fb_coh["Kp"][:, -1] - hc_fb_base["Kp"][:, -1])))
    dKv_fb = float(0.5 * (np.mean(hc_fb_coh["Kv"][:, 0] - hc_fb_base["Kv"][:, 0]) + np.mean(hc_fb_coh["Kv"][:, -1] - hc_fb_base["Kv"][:, -1])))
    frz_bulk_alpha_perp = dKv_fb / dKw_fb

    # 3e. Full finite-T exact-LDB MALA-CLR thermal-bond-noise robustness check on 4-Diamond x [0..5]
    mala_base = call_4diamond_5d(lib, D4_T, 0.0, 0.0, ki_4d_p, ki_4d_v, k0_d, k1_d, 4, mala_clr_bonds=1, n_therm=400, n_meas=600)
    mala_heat = call_4diamond_5d(lib, D4_T + D4_DT_HEAT, 0.0, 0.0, ki_4d_p, ki_4d_v, k0_d, k1_d, 4, mala_clr_bonds=1, n_therm=400, n_meas=600)
    mala_Kw = float(0.5 * (mala_base["Kp_s"][0] + mala_base["Kp_s"][-1]))
    mala_Kv = float(0.5 * (mala_base["Kv_s"][0] + mala_base["Kv_s"][-1]))
    mala_Kb = float(0.5 * (mala_base["Kp_s"][2] + mala_base["Kp_s"][3]))
    dKw_mala = float(0.5 * ((mala_heat["Kp_s"][0] - mala_base["Kp_s"][0]) + (mala_heat["Kp_s"][-1] - mala_base["Kp_s"][-1])))
    dKv_mala = float(0.5 * ((mala_heat["Kv_s"][0] - mala_base["Kv_s"][0]) + (mala_heat["Kv_s"][-1] - mala_base["Kv_s"][-1])))
    mala_alpha_perp_heat = dKv_mala / dKw_mala
    mala_hierarchy_ok = (
        (mala_Kw > 1.0)
        and (mala_Kw < mala_Kv < mala_Kb)
        and (mala_base["min_K"] >= 0.05)
        and (0.20 <= mala_base["mala_acc_rate"] <= 0.99)
        and (abs(mala_base["kin_T_bulk"] - D4_T) / D4_T < 0.08)
        and (mala_alpha_perp_heat > 0.0)
    )

    # 4. Pillar 3 deterministic checks on 1-loop 4D-Hypercubic equilibrium background
    ev_def = Slab5DLiveProbe(P3_LX_DEF, P3_NP_DEF, P3_L5_DEF)
    K_ref_def = float(th_hc["K_par"][0])
    # 4a. Exact PV reciprocal-inertia cancellation check (micro_H_Z_phys PV == bare_clock PV to < 1e-6!)
    f_mz_0 = ev_def.eval_op_four(ki_hc_p, ki_hc_v, "micro_H_Z_phys", K_ref_def)
    f_bc_0 = ev_def.eval_op_four(ki_hc_p, ki_hc_v, "bare_clock", K_ref_def)
    pv_det_cancel_err = max(
        abs(f_mz_0["pv_bos"] - f_bc_0["pv_bos"]) / abs(f_bc_0["pv_bos"]),
        abs(f_mz_0["pv_lichn"] - f_bc_0["pv_lichn"]) / abs(f_bc_0["pv_lichn"]),
    )

    # 4b. 4D Conformal Weyl diagnostic at default volume across all 3 primary operators
    conformal_def = {
        op: ev_def.eval_conformal_ratios(ki_hc_p, ki_hc_v, op, K_ref_def)
        for op in PRIMARY_PHYS_OPS
    }

    # 4c. eps -> 0 linearity ladder on localized wall perturbation (eps in {0.004, 0.002, 0.001, 0.0005})
    eps_ladder = [0.004, 0.002, 0.001, 0.0005]
    eps_rows: dict[str, dict[str, dict[str, float]]] = {}
    for ep in eps_ladder:
        dK_loc = -ep * (Phi_coh ** 2) * 3.0  # ~linear local wall softening
        Kp_e = ki_hc_p.copy(); Kv_e = ki_hc_v.copy()
        Kp_e[:, 0] += dK_loc; Kp_e[:, -1] += dK_loc
        Kv_e[:, 0] += 0.02 * dK_loc; Kv_e[:, -1] += 0.02 * dK_loc
        dKe = float(np.sum(ev_def.w_R * dK_loc))
        f0_all = ev_def.eval_all_ops(ki_hc_p, ki_hc_v, K_ref_def, ops=PRIMARY_PHYS_OPS)
        f1_all = ev_def.eval_all_ops(Kp_e, Kv_e, K_ref_def, ops=PRIMARY_PHYS_OPS)
        eps_rows[f"{ep:.4f}"] = {
            op: {ch: (f1_all[op][ch] - f0_all[op][ch]) / dKe for ch in CH4_SUFFIX}
            for op in PRIMARY_PHYS_OPS
        }
    eps_max_rel_spread = max(
        abs(eps_rows["0.0040"][op][ch] - eps_rows["0.0005"][op][ch]) / abs(eps_rows["0.0005"][op][ch])
        for op in PRIMARY_PHYS_OPS for ch in CH4_SUFFIX
    )

    # 4d. Volume & 5D-thickness scaling ((16, 8, 4), (24, 8, 6), (32, 8, 8))
    vol_rows: dict[str, dict[str, dict[str, float]]] = {}
    vol_conformal: dict[str, dict[str, Any]] = {}
    for lx_v, np_v, l5_v in [(16, 8, 4), (24, 8, 6), (32, 8, 8)]:
        vkey = f"{lx_v}x{np_v}x{l5_v}"
        ev_v = Slab5DLiveProbe(lx_v, np_v, l5_v)
        th_v = solve_hypercubic_5d_1loop(Lx=lx_v, Lp=HC_LP, L5=l5_v)
        Kp_v0 = np.broadcast_to(np.array(th_v["K_par"])[None, :], (lx_v, l5_v)).copy()
        Kv_v0 = np.broadcast_to(np.array(th_v["K_perp"])[None, :], (lx_v, l5_v - 1)).copy()
        Phi_v = build_coh_drive_profile(lx_v)
        dK_v = -HC_EPS_COH * (Phi_v ** 2) * 3.0
        Kp_v1 = Kp_v0.copy(); Kv_v1 = Kv_v0.copy()
        Kp_v1[:, 0] += dK_v; Kp_v1[:, -1] += dK_v
        Kv_v1[:, 0] += 0.02 * dK_v; Kv_v1[:, -1] += 0.02 * dK_v
        dKv_eff = float(np.sum(ev_v.w_R * dK_v))
        Kref_v = float(th_v["K_par"][0])
        f0_v = ev_v.eval_all_ops(Kp_v0, Kv_v0, Kref_v, ops=PRIMARY_PHYS_OPS)
        f1_v = ev_v.eval_all_ops(Kp_v1, Kv_v1, Kref_v, ops=PRIMARY_PHYS_OPS)
        vol_rows[vkey] = {
            op: {ch: (f1_v[op][ch] - f0_v[op][ch]) / dKv_eff for ch in CH4_SUFFIX}
            for op in PRIMARY_PHYS_OPS
        }
        vol_conformal[vkey] = {
            op: ev_v.eval_conformal_ratios(Kp_v0, Kv_v0, op, Kref_v)
            for op in PRIMARY_PHYS_OPS
        }

    # 4e. Transparent high-alpha_perp stress sweep (alpha_perp in {0.0, 0.5, 1.0, 1.5, 2.0})
    #     and PV continuum-window diagnostic (M1 in {0.5, 1.0, 2.0, 4.0})!
    alpha_sweep: dict[str, dict[str, dict[str, float]]] = {}
    f0_sw = ev_def.eval_all_ops(ki_hc_p, ki_hc_v, K_ref_def, ops=ALL_P3_OPS)
    for ap_val in [0.0, 0.5, 1.0, 1.5, 2.0]:
        Kp_s = ki_hc_p.copy(); Kv_s = ki_hc_v.copy()
        dKw_u = -0.02 * K_ref_def
        Kp_s[:, 0] += dKw_u; Kp_s[:, -1] += dKw_u
        Kv_s[:, 0] += ap_val * dKw_u; Kv_s[:, -1] += ap_val * dKw_u
        f1_sw = ev_def.eval_all_ops(Kp_s, Kv_s, K_ref_def, ops=ALL_P3_OPS)
        alpha_sweep[f"{ap_val:.1f}"] = {
            op: {ch: (f1_sw[op][ch] - f0_sw[op][ch]) / dKw_u for ch in CH4_SUFFIX}
            for op in ALL_P3_OPS
        }

    pv_m1_window: dict[str, dict[str, dict[str, float]]] = {}
    Kp_m = ki_hc_p.copy(); Kv_m = ki_hc_v.copy()
    dKw_m = -0.02 * K_ref_def
    Kp_m[:, 0] += dKw_m; Kp_m[:, -1] += dKw_m
    Kv_m[:, 0] += 0.02 * dKw_m; Kv_m[:, -1] += 0.02 * dKw_m
    for m1_val in [0.5, 1.0, 2.0, 4.0]:
        row_m: dict[str, dict[str, float]] = {}
        for op in ["bare_clock", "ep"]:
            fa = ev_def.eval_op_four(ki_hc_p, ki_hc_v, op, K_ref_def, pv_m1_override=m1_val)
            fb = ev_def.eval_op_four(Kp_m, Kv_m, op, K_ref_def, pv_m1_override=m1_val)
            row_m[op] = {
                "pv_bos_slope": float((fb["pv_bos"] - fa["pv_bos"]) / dKw_m),
                "pv_lichn_slope": float((fb["pv_lichn"] - fa["pv_lichn"]) / dKw_m),
            }
        pv_m1_window[f"{m1_val:.1f}"] = row_m

    return {
        "stage_id": STAGE_DET,
        "cache_binding": meta_bind,
        "elapsed_s": float(time.perf_counter() - t0),
        "theory_1loop_4diamond": th_4d,
        "theory_1loop_hypercubic": th_hc,
        "l5_1_diffeo_control": {
            "operators": l5_1_diffeo,
            "phys_max_abs_slope": float(l5_1_phys_max_err),
            "coord_min_abs_violation": float(l5_1_coord_min_violation),
        },
        "gauge_and_freeze_controls": {
            "unif_phase_shift_max_dK": float(unif_shift_max_dK),
            "pure_gauge_max_dK": float(pure_gauge_max_dK),
            "frozen_all_K_max_dK": float(frz_all_max_dK),
            "frozen_bulk_max_dK_bulk": float(frz_bulk_max_dK_bulk),
            "frozen_bulk_hand_alpha_perp": float(frz_bulk_alpha_perp),
        },
        "mala_clr_thermal_bond_check": {
            "base_Kp_s": [float(v) for v in mala_base["Kp_s"]],
            "base_Kv_s": [float(v) for v in mala_base["Kv_s"]],
            "K_wall": mala_Kw,
            "K_perp01": mala_Kv,
            "K_bulk": mala_Kb,
            "min_K": mala_base["min_K"],
            "mala_acc_rate": mala_base["mala_acc_rate"],
            "kin_T_bulk": mala_base["kin_T_bulk"],
            "alpha_perp_heat": float(mala_alpha_perp_heat),
            "hierarchy_and_positive_alpha_ok": bool(mala_hierarchy_ok),
        },
        "p3_deterministic_checks": {
            "quadrature_identity_err": float(ev_def.quadrature_identity_err),
            "pv_reciprocal_inertia_cancel_rel_err": float(pv_det_cancel_err),
            "conformal_default": conformal_def,
            "eps_linearity_rows": eps_rows,
            "eps_max_rel_spread": float(eps_max_rel_spread),
            "volume_scaling": vol_rows,
            "volume_conformal": vol_conformal,
            "alpha_perp_stress_sweep": alpha_sweep,
            "pv_m1_continuum_window": pv_m1_window,
        },
    }


# =============================================================================
# 6. Independent Block Worker (Pillar 1 + Pillar 2 + Pillar 3)
# =============================================================================

def run_single_block(
    block_id: int,
    stages: dict[str, int],
    th_4d: dict[str, Any],
    th_hc: dict[str, Any],
    meta_bind: dict[str, Any],
) -> dict[str, Any]:
    t0 = time.perf_counter()
    lib, _ = b5e.load_cb13b_engine()
    ev = Slab5DLiveProbe(P3_LX_DEF, P3_NP_DEF, P3_L5_DEF)

    # -------------------------------------------------------------------------
    # PILLAR 1A: Live 4-Diamond x [0..5] (CRN-paired across 4 physical states)
    # -------------------------------------------------------------------------
    k0_d4, k1_d4 = b5e.make_cb13b_philox_key(stages["p1_diamond"], block_id, 0)
    ki_4d_p = np.array(th_4d["K_par"], dtype=np.float64)
    ki_4d_v = np.array(th_4d["K_perp"], dtype=np.float64)

    d4_base = call_4diamond_5d(lib, D4_T, 0.0, 0.0, ki_4d_p, ki_4d_v, k0_d4, k1_d4, 1)
    d4_hflx = call_4diamond_5d(lib, D4_T, D4_A_PAR, 0.0, ki_4d_p, ki_4d_v, k0_d4, k1_d4, 1)
    d4_heat = call_4diamond_5d(lib, D4_T + D4_DT_HEAT, 0.0, 0.0, ki_4d_p, ki_4d_v, k0_d4, k1_d4, 1)
    d4_pl5d = call_4diamond_5d(lib, D4_T, D4_A_PAR, D4_A_PERP, ki_4d_p, ki_4d_v, k0_d4, k1_d4, 1)

    d4_Kp_th = np.array(th_4d["K_par"], dtype=np.float64)
    d4_Kv_th = np.array(th_4d["K_perp"], dtype=np.float64)
    d4_max_rel_err_Kp = float(np.max(np.abs(d4_base["Kp_s"] - d4_Kp_th) / d4_Kp_th))
    d4_max_rel_err_Kv = float(np.max(np.abs(d4_base["Kv_s"] - d4_Kv_th) / d4_Kv_th))
    d4_Kw0 = float(0.5 * (d4_base["Kp_s"][0] + d4_base["Kp_s"][-1]))
    d4_Kv0 = float(0.5 * (d4_base["Kv_s"][0] + d4_base["Kv_s"][-1]))
    d4_Kb0 = float(0.5 * (d4_base["Kp_s"][2] + d4_base["Kp_s"][3]))
    d4_cw0 = float(0.5 * (d4_base["cp_s"][0] + d4_base["cp_s"][-1]))
    d4_cv0 = float(0.5 * (d4_base["cv_s"][0] + d4_base["cv_s"][-1]))
    d4_cb0 = float(0.5 * (d4_base["cp_s"][2] + d4_base["cp_s"][3]))

    def d4_response(run_d: dict[str, Any]) -> dict[str, float]:
        dKw = float(0.5 * ((run_d["Kp_s"][0] - d4_base["Kp_s"][0]) + (run_d["Kp_s"][-1] - d4_base["Kp_s"][-1])))
        dKv = float(0.5 * ((run_d["Kv_s"][0] - d4_base["Kv_s"][0]) + (run_d["Kv_s"][-1] - d4_base["Kv_s"][-1])))
        dKb1 = float(0.5 * ((run_d["Kp_s"][1] - d4_base["Kp_s"][1]) + (run_d["Kp_s"][-2] - d4_base["Kp_s"][-2])))
        return {
            "dK_wall": dKw,
            "dK_perp01": dKv,
            "dK_bulk1": dKb1,
            "alpha_perp": float(dKv / dKw),
            "pen1": float(dKb1 / dKw),
        }

    p1a = {
        "base_Kp_s": [float(v) for v in d4_base["Kp_s"]],
        "base_Kv_s": [float(v) for v in d4_base["Kv_s"]],
        "base_cp_s": [float(v) for v in d4_base["cp_s"]],
        "base_cv_s": [float(v) for v in d4_base["cv_s"]],
        "K_wall": d4_Kw0, "K_perp01": d4_Kv0, "K_bulk": d4_Kb0,
        "c_wall": d4_cw0, "c_perp01": d4_cv0, "c_bulk": d4_cb0,
        "hierarchy_K_ok": bool(d4_Kw0 < d4_Kv0 < d4_Kb0),
        "hierarchy_c_ok": bool(d4_cw0 < d4_cv0 < d4_cb0),
        "max_rel_err_1loop": float(max(d4_max_rel_err_Kp, d4_max_rel_err_Kv)),
        "horiz_flux": d4_response(d4_hflx),
        "wall_heat": d4_response(d4_heat),
        "plaq_5d": d4_response(d4_pl5d),
        "min_K": float(min(d4_base["min_K"], d4_hflx["min_K"], d4_heat["min_K"], d4_pl5d["min_K"])),
        "max_K": float(max(d4_base["max_K"], d4_hflx["max_K"], d4_heat["max_K"], d4_pl5d["max_K"])),
        "kin_T_bulk": float(d4_base["kin_T_bulk"]),
    }

    # -------------------------------------------------------------------------
    # PILLAR 1B: Live 4D-Hypercubic x [0..5] (Full (x,s) Profiles & Live Energy Match)
    # -------------------------------------------------------------------------
    k0_hc, k1_hc = b5e.make_cb13b_philox_key(stages["p1_hypercubic"], block_id, 0)
    ki_hc_p = np.broadcast_to(np.array(th_hc["K_par"], dtype=np.float64)[None, :], (HC_LX, HC_L5)).copy()
    ki_hc_v = np.broadcast_to(np.array(th_hc["K_perp"], dtype=np.float64)[None, :], (HC_LX, HC_L5 - 1)).copy()
    Tw_base = np.full(HC_LX, HC_T, dtype=np.float64)
    Tw_heat = np.full(HC_LX, HC_T + HC_DT_HEAT, dtype=np.float64)
    zeros_x = np.zeros(HC_LX, dtype=np.float64)

    Phi_coh = build_coh_drive_profile(HC_LX)
    A_coh = math.sqrt(2.0 * HC_EPS_COH) * Phi_coh
    A_v5d = math.sqrt(2.0 * HC_EPS_V5D) * Phi_coh
    Phi_scram, scram_phases = build_scram_drive_profile(HC_LX, stages["p3_scram"], block_id)

    hc_base = call_hc5d_flux(lib, Tw_base, zeros_x, zeros_x, ki_hc_p, ki_hc_v, k0_hc, k1_hc, 1)
    hc_coh = call_hc5d_flux(lib, Tw_base, A_coh, zeros_x, ki_hc_p, ki_hc_v, k0_hc, k1_hc, 1)
    dE_coh_live = hc_coh["Ew_h"] - hc_base["Ew_h"]

    hc_scram, scram_lam, scram_energy_rel_err, scram_n_eval = match_scrambled_live_energy(
        lib, Phi_scram, dE_coh_live, hc_base["Ew_h"], Tw_base, zeros_x, ki_hc_p, ki_hc_v, k0_hc, k1_hc, 1
    )
    hc_heat = call_hc5d_flux(lib, Tw_heat, zeros_x, zeros_x, ki_hc_p, ki_hc_v, k0_hc, k1_hc, 1)
    hc_pl5d = call_hc5d_flux(lib, Tw_base, A_coh, A_v5d, ki_hc_p, ki_hc_v, k0_hc, k1_hc, 1)

    # Paired CB-013 frozen-bulk + hand-typed Kv control initialized at exact block live base
    hc_fb_base = call_hc5d_flux(lib, Tw_base, zeros_x, zeros_x, hc_base["Kp"], hc_base["Kv"], k0_hc, k1_hc, 1, freeze_mode=1)
    hc_fb_coh = call_hc5d_flux(lib, Tw_base, A_coh, zeros_x, hc_base["Kp"], hc_base["Kv"], k0_hc, k1_hc, 1, freeze_mode=1)

    # TRUE CAUSAL CRN-paired frozen-all-K trajectories (freeze_mode = 2, initialized at exact block live base!)
    A_scram_matched = scram_lam * math.sqrt(2.0 * HC_EPS_COH) * Phi_scram
    hc_frz_base = call_hc5d_flux(lib, Tw_base, zeros_x, zeros_x, hc_base["Kp"], hc_base["Kv"], k0_hc, k1_hc, 1, freeze_mode=2)
    hc_frz_coh = call_hc5d_flux(lib, Tw_base, A_coh, zeros_x, hc_base["Kp"], hc_base["Kv"], k0_hc, k1_hc, 1, freeze_mode=2)
    hc_frz_scram = call_hc5d_flux(lib, Tw_base, A_scram_matched, zeros_x, hc_base["Kp"], hc_base["Kv"], k0_hc, k1_hc, 1, freeze_mode=2)
    hc_frz_heat = call_hc5d_flux(lib, Tw_heat, zeros_x, zeros_x, hc_base["Kp"], hc_base["Kv"], k0_hc, k1_hc, 1, freeze_mode=2)
    hc_frz_pl5d = call_hc5d_flux(lib, Tw_base, A_coh, A_v5d, hc_base["Kp"], hc_base["Kv"], k0_hc, k1_hc, 1, freeze_mode=2)

    hc_Kp_mean = np.mean(hc_base["Kp"], axis=0)
    hc_Kv_mean = np.mean(hc_base["Kv"], axis=0)
    hc_Kp_th = np.array(th_hc["K_par"], dtype=np.float64)
    hc_Kv_th = np.array(th_hc["K_perp"], dtype=np.float64)
    hc_max_rel_err = float(max(
        np.max(np.abs(hc_Kp_mean - hc_Kp_th) / hc_Kp_th),
        np.max(np.abs(hc_Kv_mean - hc_Kv_th) / hc_Kv_th),
    ))
    hc_Kw0 = float(0.5 * (hc_Kp_mean[0] + hc_Kp_mean[-1]))
    hc_Kv0 = float(0.5 * (hc_Kv_mean[0] + hc_Kv_mean[-1]))
    hc_Kb0 = float(0.5 * (hc_Kp_mean[2] + hc_Kp_mean[3]))

    def hc_resp(run_r: dict[str, Any], ref_r: dict[str, Any]) -> dict[str, float]:
        dKp = run_r["Kp"] - ref_r["Kp"]
        dKv = run_r["Kv"] - ref_r["Kv"]
        dKw_x = 0.5 * (dKp[:, 0] + dKp[:, -1])
        dKw_mean = float(np.mean(dKw_x))
        dKw_wR = float(np.sum(ev.w_R * dKw_x))
        dKv_mean = float(0.5 * (np.mean(dKv[:, 0]) + np.mean(dKv[:, -1])))
        dKb1_mean = float(0.5 * (np.mean(dKp[:, 1]) + np.mean(dKp[:, -2])))
        return {
            "dK_wall_mean": dKw_mean,
            "dK_wall_wR": dKw_wR,
            "dK_perp01_mean": dKv_mean,
            "dK_bulk1_mean": dKb1_mean,
            "alpha_perp": float(dKv_mean / dKw_mean),
            "pen1": float(dKb1_mean / dKw_mean),
            "dEw_h": float(run_r["Ew_h"] - ref_r["Ew_h"]),
            "dEw_v": float(run_r["Ew_v"] - ref_r["Ew_v"]),
        }

    p1b = {
        "base_Kp_s": [float(v) for v in hc_Kp_mean],
        "base_Kv_s": [float(v) for v in hc_Kv_mean],
        "K_wall": hc_Kw0, "K_perp01": hc_Kv0, "K_bulk": hc_Kb0,
        "hierarchy_K_ok": bool(hc_Kw0 < hc_Kv0 < hc_Kb0),
        "max_rel_err_1loop": hc_max_rel_err,
        "coh": hc_resp(hc_coh, hc_base),
        "scram": {
            **hc_resp(hc_scram, hc_base),
            "scram_phases": scram_phases,
            "scram_lam": scram_lam,
            "energy_rel_err": scram_energy_rel_err,
            "secant_evals": scram_n_eval,
        },
        "heat": hc_resp(hc_heat, hc_base),
        "plaq_5d": hc_resp(hc_pl5d, hc_base),
        "frz_bulk_coh": hc_resp(hc_fb_coh, hc_fb_base),
        "min_K": float(min(hc_base["min_K"], hc_coh["min_K"], hc_scram["min_K"], hc_heat["min_K"], hc_pl5d["min_K"])),
        "max_K": float(max(hc_base["max_K"], hc_coh["max_K"], hc_scram["max_K"], hc_heat["max_K"], hc_pl5d["max_K"])),
        "kin_T_wall_base": float(hc_base["kin_T_wall"]),
        "kin_T_bulk_base": float(hc_base["kin_T_bulk"]),
    }

    # -------------------------------------------------------------------------
    # PILLAR 2: Live 5D Operational Equivalence-Principle Geometry
    # -------------------------------------------------------------------------
    p2 = measure_pillar2_5d_geometry(lib, hc_base["Kp"], hc_base["Kv"])

    # -------------------------------------------------------------------------
    # PILLAR 3: Live-Profile 5D Curvature-Response Sign Resolution
    # -------------------------------------------------------------------------
    # TRUE CAUSAL CRN-paired living-vs-frozen difference-in-differences subtraction:
    #   dF_living_only(pert) = (F[J_live(pert)] - F[J_live(base)])
    #                        - (F[J_frz(pert)]  - F[J_frz(base)])
    # where J_frz comes from ACTUAL freeze_mode=2 CRN trajectories initialized at hc_base!
    # Also archives fixed-alignment decomposition F[J_live(pert)] - F[<K_base>*<c_pert>]
    # and pure-bond F[K_live(pert)] - F[K_base] transparently.
    K_ref_J = float(0.5 * (np.mean(hc_base["Jp"][:, 0]) + np.mean(hc_base["Jp"][:, -1])))
    K_ref_K = hc_Kw0

    f_liv_base_all = ev.eval_all_ops(hc_base["Jp"], hc_base["Jv"], K_ref_J, ops=ALL_P3_OPS)
    f_frz_base_all = ev.eval_all_ops(hc_frz_base["Jp"], hc_frz_base["Jv"], K_ref_J, ops=ALL_P3_OPS)

    def eval_causal_did_shift(
        run_liv: dict[str, Any], run_frz: dict[str, Any], ops: list[str]
    ) -> dict[str, dict[str, float]]:
        f_lp = ev.eval_all_ops(run_liv["Jp"], run_liv["Jv"], K_ref_J, ops=ops)
        f_fp = ev.eval_all_ops(run_frz["Jp"], run_frz["Jv"], K_ref_J, ops=ops)
        return {
            op: {
                ch: float((f_lp[op][ch] - f_liv_base_all[op][ch]) - (f_fp[op][ch] - f_frz_base_all[op][ch]))
                for ch in CH4_SUFFIX
            }
            for op in ops
        }

    def eval_fixed_align_decomp(
        run_liv: dict[str, Any], ref_liv: dict[str, Any], ops: list[str]
    ) -> dict[str, dict[str, float]]:
        f_liv = ev.eval_all_ops(run_liv["Jp"], run_liv["Jv"], K_ref_J, ops=ops)
        f_fa = ev.eval_all_ops(ref_liv["Kp"] * run_liv["cp"], ref_liv["Kv"] * run_liv["cv"], K_ref_J, ops=ops)
        f_liv0 = ev.eval_all_ops(ref_liv["Jp"], ref_liv["Jv"], K_ref_J, ops=ops)
        f_fa0 = ev.eval_all_ops(ref_liv["Kp"] * ref_liv["cp"], ref_liv["Kv"] * ref_liv["cv"], K_ref_J, ops=ops)
        return {
            op: {
                ch: float((f_liv[op][ch] - f_fa[op][ch]) - (f_liv0[op][ch] - f_fa0[op][ch]))
                for ch in CH4_SUFFIX
            }
            for op in ops
        }

    dF_coh = eval_causal_did_shift(hc_coh, hc_frz_coh, ALL_P3_OPS)
    dF_scram = eval_causal_did_shift(hc_scram, hc_frz_scram, ALL_P3_OPS)
    dF_heat = eval_causal_did_shift(hc_heat, hc_frz_heat, ALL_P3_OPS)
    dF_pl5d = eval_causal_did_shift(hc_pl5d, hc_frz_pl5d, ALL_P3_OPS)

    # Diagnostic comparators: fixed-alignment double-difference (coh), frozen-bulk hand-Kv (coh), pure-K (coh)
    dF_coh_fixed_align = eval_fixed_align_decomp(hc_coh, hc_base, PRIMARY_PHYS_OPS)
    f_fb_base = ev.eval_all_ops(hc_fb_base["Jp"], hc_fb_base["Jv"], K_ref_J, ops=PRIMARY_PHYS_OPS + ["p2_can"])
    f_fb_coh = ev.eval_all_ops(hc_fb_coh["Jp"], hc_fb_coh["Jv"], K_ref_J, ops=PRIMARY_PHYS_OPS + ["p2_can"])
    f_frz_coh_sub = ev.eval_all_ops(hc_frz_coh["Jp"], hc_frz_coh["Jv"], K_ref_J, ops=PRIMARY_PHYS_OPS + ["p2_can"])
    dF_frz_bulk = {
        op: {
            ch: float((f_fb_coh[op][ch] - f_fb_base[op][ch]) - (f_frz_coh_sub[op][ch] - f_frz_base_all[op][ch]))
            for ch in CH4_SUFFIX
        }
        for op in PRIMARY_PHYS_OPS + ["p2_can"]
    }

    fK_base = ev.eval_all_ops(hc_base["Kp"], hc_base["Kv"], K_ref_K, ops=PRIMARY_PHYS_OPS)
    fK_coh = ev.eval_all_ops(hc_coh["Kp"], hc_coh["Kv"], K_ref_K, ops=PRIMARY_PHYS_OPS)
    dK_coh_wR = p1b["coh"]["dK_wall_wR"]
    dK_scram_wR = p1b["scram"]["dK_wall_wR"]
    dK_diff_wR = dK_coh_wR - dK_scram_wR

    slopes_coh_vs_scram: dict[str, dict[str, float]] = {}
    slopes_coh_only: dict[str, dict[str, float]] = {}
    slopes_heat: dict[str, dict[str, float]] = {}
    slopes_plaq5d: dict[str, dict[str, float]] = {}
    coh_over_scram_abs_ratio: dict[str, dict[str, float]] = {}
    for op in ALL_P3_OPS:
        slopes_coh_vs_scram[op] = {}
        slopes_coh_only[op] = {}
        slopes_heat[op] = {}
        slopes_plaq5d[op] = {}
        coh_over_scram_abs_ratio[op] = {}
        for ch in CH4_SUFFIX:
            slopes_coh_vs_scram[op][ch] = float((dF_coh[op][ch] - dF_scram[op][ch]) / dK_diff_wR)
            slopes_coh_only[op][ch] = float(dF_coh[op][ch] / dK_coh_wR)
            slopes_heat[op][ch] = float(dF_heat[op][ch] / p1b["heat"]["dK_wall_wR"])
            slopes_plaq5d[op][ch] = float(dF_pl5d[op][ch] / p1b["plaq_5d"]["dK_wall_wR"])
            coh_over_scram_abs_ratio[op][ch] = float(abs(dF_coh[op][ch]) / (abs(dF_scram[op][ch]) + 1e-30))

    slopes_fixed_align_coh = {
        op: {ch: float(dF_coh_fixed_align[op][ch] / dK_coh_wR) for ch in CH4_SUFFIX}
        for op in PRIMARY_PHYS_OPS
    }
    slopes_pureK_coh = {
        op: {ch: float((fK_coh[op][ch] - fK_base[op][ch]) / dK_coh_wR) for ch in CH4_SUFFIX}
        for op in PRIMARY_PHYS_OPS
    }
    slopes_frz_bulk_coh = {
        op: {ch: float(dF_frz_bulk[op][ch] / p1b["frz_bulk_coh"]["dK_wall_wR"]) for ch in CH4_SUFFIX}
        for op in PRIMARY_PHYS_OPS + ["p2_can"]
    }

    p3 = {
        "K_ref_J": K_ref_J,
        "dK_coh_wR": dK_coh_wR,
        "dK_scram_wR": dK_scram_wR,
        "dK_diff_wR": dK_diff_wR,
        "dF_coh_living_only": dF_coh,
        "dF_scram_living_only": dF_scram,
        "dF_heat_living_only": dF_heat,
        "dF_plaq5d_living_only": dF_pl5d,
        "coh_over_scram_abs_ratio": coh_over_scram_abs_ratio,
        "slopes_coh_vs_scram": slopes_coh_vs_scram,
        "slopes_coh_only": slopes_coh_only,
        "slopes_heat": slopes_heat,
        "slopes_plaq5d": slopes_plaq5d,
        "slopes_fixed_align_coh": slopes_fixed_align_coh,
        "slopes_pureK_coh": slopes_pureK_coh,
        "slopes_frz_bulk_coh": slopes_frz_bulk_coh,
    }

    return {
        "block_id": block_id,
        "cache_binding": meta_bind,
        "elapsed_s": float(time.perf_counter() - t0),
        "pillar1_4diamond": p1a,
        "pillar1_hypercubic": p1b,
        "pillar2_5d_geometry": p2,
        "pillar3_5d_curvature": p3,
    }


# =============================================================================
# 7. Canonical Scoring, Integrity Gate G0_global, Holm Family (M=9), & Verdicts
# =============================================================================

def score_and_summarize(
    mode: str,
    stage99: dict[str, Any],
    blocks: list[dict[str, Any]],
    git_state: dict[str, Any],
    bundle_sha: str,
    file_hashes: dict[str, str],
    c99_sha: str,
) -> dict[str, Any]:
    n_expected = 16 if mode == "confirmatory" else 2
    blocks = sorted(blocks, key=lambda b: b["block_id"])
    n_blocks = len(blocks)

    # --- G0_global integrity checks ---
    g0: dict[str, bool] = {}
    g0["exact_block_count"] = (n_blocks == n_expected) and ([b["block_id"] for b in blocks] == list(range(1, n_expected + 1)))
    g0["clean_git_confirmatory"] = bool(git_state["coherence_bridge_clean"]) if mode == "confirmatory" else True
    g0["collapse_free_4diamond"] = all(b["pillar1_4diamond"]["min_K"] > 0.50 and b["pillar1_4diamond"]["max_K"] < 15.0 for b in blocks)
    g0["collapse_free_hypercubic"] = all(b["pillar1_hypercubic"]["min_K"] > 0.50 and b["pillar1_hypercubic"]["max_K"] < 15.0 for b in blocks)
    g0["kinetic_temp_consistent"] = all(
        abs(b["pillar1_4diamond"]["kin_T_bulk"] - D4_T) / D4_T < 0.08
        and abs(b["pillar1_hypercubic"]["kin_T_bulk_base"] - HC_T) / HC_T < 0.08
        and abs(b["pillar1_hypercubic"]["kin_T_wall_base"] - HC_T) / HC_T < 0.08
        for b in blocks
    )
    gc = stage99["gauge_and_freeze_controls"]
    g0["unif_phase_shift_null"] = gc["unif_phase_shift_max_dK"] < 1e-12
    g0["pure_gauge_null"] = gc["pure_gauge_max_dK"] < 1e-12
    g0["frozen_all_K_null"] = gc["frozen_all_K_max_dK"] < 1e-12
    g0["frozen_bulk_hand_kv_control"] = (
        gc["frozen_bulk_max_dK_bulk"] < 1e-12
        and 0.49 <= gc["frozen_bulk_hand_alpha_perp"] <= 0.51
    )
    g0["mala_clr_thermal_bond_robust"] = bool(stage99["mala_clr_thermal_bond_check"]["hierarchy_and_positive_alpha_ok"])
    g0["p2_verlet_energy_drift"] = all(b["pillar2_5d_geometry"]["max_H_drift"] < 1e-4 for b in blocks)
    # Pillar 2 instrument & algebraic self-consistency checks (explicitly in G0, NOT empirical Holm gates!)
    g0["p2_instrument_yukawa_and_clocks"] = all(
        b["pillar2_5d_geometry"]["yukawa_horiz"]["wall"]["rel_err"] < 0.005
        and b["pillar2_5d_geometry"]["yukawa_vert_01"]["rel_err"] < 0.005
        and b["pillar2_5d_geometry"]["clocks"]["rel_err_liv"] < 0.01
        and abs(b["pillar2_5d_geometry"]["clocks"]["ratio_lap"] - 1.0) < 0.005
        and b["pillar2_5d_geometry"]["kk1_vertical"]["rel_err"] < 0.01
        for b in blocks
    )
    g0["p2_instrument_light_cone_and_slowing"] = all(
        abs(b["pillar2_5d_geometry"]["waves"]["c_local_wall_liv"] - 1.0) < 0.01
        and abs(b["pillar2_5d_geometry"]["waves"]["c_local_bulk_liv"] - 1.0) < 0.01
        and b["pillar2_5d_geometry"]["waves"]["slow_ratio_rel_err"] < 0.03
        and (b["pillar2_5d_geometry"]["waves"]["slow_ratio_meas"] - 1.0) > 0.80
        for b in blocks
    )
    l51 = stage99["l5_1_diffeo_control"]
    g0["l5_1_phys_diffeo_invariance"] = l51["phys_max_abs_slope"] < 1e-8
    g0["l5_1_coord_frame_violation_confirmed"] = l51["coord_min_abs_violation"] > 1e-6
    p3d = stage99["p3_deterministic_checks"]
    g0["pv_reciprocal_inertia_cancel"] = p3d["pv_reciprocal_inertia_cancel_rel_err"] < 1e-6
    g0["quadrature_identity"] = p3d["quadrature_identity_err"] < 1e-15
    cdef = p3d["conformal_default"]
    g0["conformal_weyl_default"] = (
        abs(cdef["micro_H_Z_phys"]["hk_ratio"]) < 0.05
        and abs(cdef["bare_clock"]["hk_ratio"]) < 0.05
        and abs(cdef["ep"]["hk_ratio"]) < 0.05
    )
    g0["eps_linearity"] = p3d["eps_max_rel_spread"] < 0.08
    g0["live_equal_energy_match"] = all(b["pillar1_hypercubic"]["scram"]["energy_rel_err"] < 1e-4 for b in blocks)

    G0_global = all(g0.values())

    # --- Unified Distribution-Free Holm-Bonferroni Family (M = 7, exact binomtest + IUT max-p) ---
    def iut_onesided(clause_map: dict[str, list[bool]]) -> dict[str, Any]:
        ps = {k: exact_sign_p([1.0 if ok else -1.0 for ok in arr], "greater") for k, arr in clause_map.items()}
        ks = {k: int(sum(1 for ok in arr if ok)) for k, arr in clause_map.items()}
        p_raw = max(ps.values())
        all_pass_per_block = [all(clause_map[k][i] for k in clause_map) for i in range(n_blocks)]
        return {
            "type": "one-sided-IUT",
            "p_raw": float(p_raw),
            "joint_block_pass_count": int(sum(1 for x in all_pass_per_block if x)),
            "n_blocks": n_blocks,
            "clause_pass_counts": ks,
            "clause_raw_p": ps,
        }

    def iut_twosided_signed(vec_map: dict[str, list[float]]) -> dict[str, Any]:
        ps = {k: exact_sign_p(arr, "two-sided") for k, arr in vec_map.items()}
        wilc = {k: exact_wilcoxon_p(arr, "two-sided") for k, arr in vec_map.items()}
        pos_cnt = {k: int(sum(1 for v in arr if v > 0.0)) for k, arr in vec_map.items()}
        neg_cnt = {k: int(sum(1 for v in arr if v < 0.0)) for k, arr in vec_map.items()}
        return {
            "type": "two-sided-IUT",
            "p_raw": float(max(ps.values())),
            "n_blocks": n_blocks,
            "pos_counts": pos_cnt,
            "neg_counts": neg_cnt,
            "clause_raw_p": ps,
            "clause_wilcoxon_p": wilc,
        }

    gates: dict[str, dict[str, Any]] = {}

    # H1a: 4-Diamond live hierarchy & 1-loop <= 3%
    gates["H1a_p1_4diamond_live_hierarchy_and_1loop"] = iut_onesided({
        "hierarchy_K": [b["pillar1_4diamond"]["hierarchy_K_ok"] for b in blocks],
        "hierarchy_c": [b["pillar1_4diamond"]["hierarchy_c_ok"] for b in blocks],
        "err_1loop_lt_3pct": [b["pillar1_4diamond"]["max_rel_err_1loop"] <= 0.03 for b in blocks],
    })

    # H1b: 4-Diamond live vertical susceptibility alpha_perp excitation-mode separation & thermal bulk penetration
    gates["H1b_p1_live_vertical_alpha_perp_separation"] = iut_onesided({
        "alpha_hflx_in_0_0p10": [0.0 < b["pillar1_4diamond"]["horiz_flux"]["alpha_perp"] < 0.10 for b in blocks],
        "alpha_heat_in_0p25_0p65": [0.25 < b["pillar1_4diamond"]["wall_heat"]["alpha_perp"] < 0.65 for b in blocks],
        "pen1_heat_gt_0p03": [b["pillar1_4diamond"]["wall_heat"]["pen1"] > 0.03 for b in blocks],
        "pen1_heat_gt_hflx": [b["pillar1_4diamond"]["wall_heat"]["pen1"] > b["pillar1_4diamond"]["horiz_flux"]["pen1"] for b in blocks],
        "alpha_plaq5d_gt_0p55": [b["pillar1_4diamond"]["plaq_5d"]["alpha_perp"] > 0.55 for b in blocks],
        "strict_ordering": [
            b["pillar1_4diamond"]["horiz_flux"]["alpha_perp"]
            < b["pillar1_4diamond"]["wall_heat"]["alpha_perp"]
            < b["pillar1_4diamond"]["plaq_5d"]["alpha_perp"]
            for b in blocks
        ],
    })

    # H1c: 4D-Hypercubic live hierarchy, alpha_perp separation, frozen-bulk inflation, & coherent localization
    gates["H1c_p1_hypercubic_live_profiles_and_coherence"] = iut_onesided({
        "hierarchy_K": [b["pillar1_hypercubic"]["hierarchy_K_ok"] for b in blocks],
        "err_1loop_lt_2pct": [b["pillar1_hypercubic"]["max_rel_err_1loop"] <= 0.02 for b in blocks],
        "alpha_coh_in_0_0p10": [0.0 < b["pillar1_hypercubic"]["coh"]["alpha_perp"] < 0.10 for b in blocks],
        "alpha_heat_gt_0p30": [b["pillar1_hypercubic"]["heat"]["alpha_perp"] > 0.30 for b in blocks],
        "alpha_plaq5d_gt_0p65": [b["pillar1_hypercubic"]["plaq_5d"]["alpha_perp"] > 0.65 for b in blocks],
        "alpha_frz_bulk_inflated_gt_0p25": [b["pillar1_hypercubic"]["frz_bulk_coh"]["alpha_perp"] > 0.25 for b in blocks],
        "coh_stronger_than_scram_dKw": [
            abs(b["pillar1_hypercubic"]["coh"]["dK_wall_wR"]) > abs(b["pillar1_hypercubic"]["scram"]["dK_wall_wR"])
            for b in blocks
        ],
    })

    # H3a: Coherent over equal-horizontal-energy scrambled across all 8 channels of micro_H_Z_phys & ep
    h3a_clauses: dict[str, list[bool]] = {}
    for op in ["micro_H_Z_phys", "ep"]:
        for ch in CH4_SUFFIX:
            h3a_clauses[f"{op}_{ch}"] = [
                b["pillar3_5d_curvature"]["coh_over_scram_abs_ratio"][op][ch] > 1.0 for b in blocks
            ]
    gates["H3a_p3_live_coherent_over_scrambled_microZ_and_ep"] = iut_onesided(h3a_clauses)

    # H3b: Two-sided signed slope on micro_H_Z_phys | PHYS and bare_clock | PHYS (8 channels)
    h3b_vecs: dict[str, list[float]] = {}
    for op in ["micro_H_Z_phys", "bare_clock"]:
        for ch in CH4_SUFFIX:
            h3b_vecs[f"{op}_{ch}"] = [b["pillar3_5d_curvature"]["slopes_coh_vs_scram"][op][ch] for b in blocks]
    gates["H3b_p3_signed_slope_microH_Z_and_bare_phys"] = iut_twosided_signed(h3b_vecs)

    # H3c: Two-sided signed slope on ep | COORD on live 5D profiles (4 channels)
    h3c_vecs = {
        f"ep_{ch}": [b["pillar3_5d_curvature"]["slopes_coh_vs_scram"]["ep"][ch] for b in blocks]
        for ch in CH4_SUFFIX
    }
    gates["H3c_p3_signed_slope_ep_on_live_5d"] = iut_twosided_signed(h3c_vecs)

    # H3d: Two-sided cross-regime sign stability on micro_H_Z_phys | PHYS across BOTH heat & plaq_5d (8 channels)
    h3d_vecs: dict[str, list[float]] = {}
    for reg_key, field in [("heat", "slopes_heat"), ("plaq5d", "slopes_plaq5d")]:
        for ch in CH4_SUFFIX:
            h3d_vecs[f"microZ_{reg_key}_{ch}"] = [
                b["pillar3_5d_curvature"][field]["micro_H_Z_phys"][ch] for b in blocks
            ]
    gates["H3d_p3_cross_regime_sign_stability"] = iut_twosided_signed(h3d_vecs)

    raw_p_map = {k: v["p_raw"] for k, v in gates.items()}
    holm_p_map = holm_bonferroni(raw_p_map)
    for k in gates:
        gates[k]["p_holm"] = float(holm_p_map[k])
        gates[k]["passed_holm"] = bool(holm_p_map[k] < ALPHA_FAMILY)

    # --- Sign unanimity checks strictly from confirmatory block medians (ZERO deterministic sign veto!) ---
    primary_coh_medians = {
        f"{op}_{ch}": float(np.median([b["pillar3_5d_curvature"]["slopes_coh_vs_scram"][op][ch] for b in blocks]))
        for op in PRIMARY_PHYS_OPS for ch in CH4_SUFFIX
    }
    cross_reg_medians = {
        f"microZ_{reg}_{ch}": float(np.median([b["pillar3_5d_curvature"][fld]["micro_H_Z_phys"][ch] for b in blocks]))
        for reg, fld in [("heat", "slopes_heat"), ("plaq5d", "slopes_plaq5d")]
        for ch in CH4_SUFFIX
    }
    all_primary_pos = all(v > 0.0 for v in primary_coh_medians.values()) and all(v > 0.0 for v in cross_reg_medians.values())
    all_primary_neg = all(v < 0.0 for v in primary_coh_medians.values()) and all(v < 0.0 for v in cross_reg_medians.values())

    # --- Mutually Exclusive Verdicts (100% Symmetric Positive/Negative Branches) ---
    if mode == "rehearsal":
        reh_all_mech_ok = (
            G0_global
            and all(gates[k]["joint_block_pass_count"] == n_blocks for k in [
                "H1a_p1_4diamond_live_hierarchy_and_1loop",
                "H1b_p1_live_vertical_alpha_perp_separation",
                "H1c_p1_hypercubic_live_profiles_and_coherence",
                "H3a_p3_live_coherent_over_scrambled_microZ_and_ep",
            ])
            and (all_primary_pos or all_primary_neg)
        )
        verdicts = {
            "mode": "rehearsal_non_scoring",
            "rehearsal_status": "REHEARSAL_PASS" if reh_all_mech_ok else "REHEARSAL_FAIL",
        }
    else:
        if not G0_global:
            v1 = "INTEGRITY_HOLD"
            v2 = "INTEGRITY_HOLD"
            v3 = "INTEGRITY_HOLD"
        else:
            v1 = "PASS" if all(gates[k]["passed_holm"] for k in [
                "H1a_p1_4diamond_live_hierarchy_and_1loop",
                "H1b_p1_live_vertical_alpha_perp_separation",
                "H1c_p1_hypercubic_live_profiles_and_coherence",
            ]) else "FAIL"
            v2 = "PASS_INSTRUMENT_CONSISTENCY"
            h3_all = all(gates[k]["passed_holm"] for k in [
                "H3a_p3_live_coherent_over_scrambled_microZ_and_ep",
                "H3b_p3_signed_slope_microH_Z_and_bare_phys",
                "H3c_p3_signed_slope_ep_on_live_5d",
                "H3d_p3_cross_regime_sign_stability",
            ])
            if v1 == "PASS" and h3_all and all_primary_pos:
                v3 = "LIVE_5D_LOCKED_PRESCRIPTION_POSITIVE_RESOLVED"
            elif v1 == "PASS" and h3_all and all_primary_neg:
                v3 = "LIVE_5D_LOCKED_PRESCRIPTION_NEGATIVE_RESOLVED"
            else:
                v3 = "UNRESOLVED_OR_MEASURE_SPLIT"
        verdicts = {
            "V1_live_5d_bulk_wall_dynamics": v1,
            "V2_live_5d_instrument_consistency": v2,
            "V3_live_5d_curvature_sign_resolution": v3,
        }

    # --- Ensemble Observable Summaries ---
    ens_p1a = {
        "K_wall": summarize_vec([b["pillar1_4diamond"]["K_wall"] for b in blocks]),
        "K_perp01": summarize_vec([b["pillar1_4diamond"]["K_perp01"] for b in blocks]),
        "K_bulk": summarize_vec([b["pillar1_4diamond"]["K_bulk"] for b in blocks]),
        "max_rel_err_1loop": summarize_vec([b["pillar1_4diamond"]["max_rel_err_1loop"] for b in blocks]),
        "alpha_perp_horiz_flux": summarize_vec([b["pillar1_4diamond"]["horiz_flux"]["alpha_perp"] for b in blocks]),
        "alpha_perp_wall_heat": summarize_vec([b["pillar1_4diamond"]["wall_heat"]["alpha_perp"] for b in blocks]),
        "pen1_wall_heat": summarize_vec([b["pillar1_4diamond"]["wall_heat"]["pen1"] for b in blocks]),
        "alpha_perp_plaq_5d": summarize_vec([b["pillar1_4diamond"]["plaq_5d"]["alpha_perp"] for b in blocks]),
    }
    ens_p1b = {
        "K_wall": summarize_vec([b["pillar1_hypercubic"]["K_wall"] for b in blocks]),
        "K_perp01": summarize_vec([b["pillar1_hypercubic"]["K_perp01"] for b in blocks]),
        "K_bulk": summarize_vec([b["pillar1_hypercubic"]["K_bulk"] for b in blocks]),
        "max_rel_err_1loop": summarize_vec([b["pillar1_hypercubic"]["max_rel_err_1loop"] for b in blocks]),
        "alpha_perp_coh": summarize_vec([b["pillar1_hypercubic"]["coh"]["alpha_perp"] for b in blocks]),
        "alpha_perp_heat": summarize_vec([b["pillar1_hypercubic"]["heat"]["alpha_perp"] for b in blocks]),
        "pen1_heat": summarize_vec([b["pillar1_hypercubic"]["heat"]["pen1"] for b in blocks]),
        "alpha_perp_plaq_5d": summarize_vec([b["pillar1_hypercubic"]["plaq_5d"]["alpha_perp"] for b in blocks]),
        "alpha_perp_frz_bulk_coh": summarize_vec([b["pillar1_hypercubic"]["frz_bulk_coh"]["alpha_perp"] for b in blocks]),
        "scram_energy_rel_err": summarize_vec([b["pillar1_hypercubic"]["scram"]["energy_rel_err"] for b in blocks]),
    }
    ens_p2 = {
        "yuk_wall_rel_err": summarize_vec([b["pillar2_5d_geometry"]["yukawa_horiz"]["wall"]["rel_err"] for b in blocks]),
        "yuk_vert01_rel_err": summarize_vec([b["pillar2_5d_geometry"]["yukawa_vert_01"]["rel_err"] for b in blocks]),
        "clk_ratio_liv": summarize_vec([b["pillar2_5d_geometry"]["clocks"]["ratio_liv"] for b in blocks]),
        "clk_ratio_pred": summarize_vec([b["pillar2_5d_geometry"]["clocks"]["ratio_pred_liv"] for b in blocks]),
        "c_local_wall_liv": summarize_vec([b["pillar2_5d_geometry"]["waves"]["c_local_wall_liv"] for b in blocks]),
        "c_local_bulk_liv": summarize_vec([b["pillar2_5d_geometry"]["waves"]["c_local_bulk_liv"] for b in blocks]),
        "slow_ratio_meas": summarize_vec([b["pillar2_5d_geometry"]["waves"]["slow_ratio_meas"] for b in blocks]),
        "slow_ratio_pred": summarize_vec([b["pillar2_5d_geometry"]["waves"]["slow_ratio_pred"] for b in blocks]),
        "kk1_rel_err": summarize_vec([b["pillar2_5d_geometry"]["kk1_vertical"]["rel_err"] for b in blocks]),
    }
    ens_p3: dict[str, Any] = {
        "slopes_coh_vs_scram": {
            op: {ch: summarize_vec([b["pillar3_5d_curvature"]["slopes_coh_vs_scram"][op][ch] for b in blocks]) for ch in CH4_SUFFIX}
            for op in ALL_P3_OPS
        },
        "coh_over_scram_abs_ratio": {
            op: {ch: summarize_vec([b["pillar3_5d_curvature"]["coh_over_scram_abs_ratio"][op][ch] for b in blocks]) for ch in CH4_SUFFIX}
            for op in ALL_P3_OPS
        },
        "slopes_heat": {
            op: {ch: summarize_vec([b["pillar3_5d_curvature"]["slopes_heat"][op][ch] for b in blocks]) for ch in CH4_SUFFIX}
            for op in ALL_P3_OPS
        },
        "slopes_plaq5d": {
            op: {ch: summarize_vec([b["pillar3_5d_curvature"]["slopes_plaq5d"][op][ch] for b in blocks]) for ch in CH4_SUFFIX}
            for op in ALL_P3_OPS
        },
        "slopes_fixed_align_coh": {
            op: {ch: summarize_vec([b["pillar3_5d_curvature"]["slopes_fixed_align_coh"][op][ch] for b in blocks]) for ch in CH4_SUFFIX}
            for op in PRIMARY_PHYS_OPS
        },
        "slopes_pureK_coh": {
            op: {ch: summarize_vec([b["pillar3_5d_curvature"]["slopes_pureK_coh"][op][ch] for b in blocks]) for ch in CH4_SUFFIX}
            for op in PRIMARY_PHYS_OPS
        },
        "slopes_frz_bulk_coh": {
            op: {ch: summarize_vec([b["pillar3_5d_curvature"]["slopes_frz_bulk_coh"][op][ch] for b in blocks]) for ch in CH4_SUFFIX}
            for op in PRIMARY_PHYS_OPS + ["p2_can"]
        },
        "primary_unanimous_positive": bool(all_primary_pos),
        "primary_unanimous_negative": bool(all_primary_neg),
    }

    return {
        "experiment_id": EXPERIMENT_ID,
        "protocol_version": PROTOCOL_VERSION,
        "mode": mode,
        "namespace": NAMESPACE_HEX,
        "n_blocks": n_blocks,
        "provenance": {
            "git_head": git_state["git_head"],
            "clean_git_at_run": bool(git_state["coherence_bridge_clean"]),
            "pre_run_bundle_sha256": bundle_sha,
            "bundle_file_hashes": file_hashes,
            "c99_source_sha256": c99_sha,
        },
        "G0_global": bool(G0_global),
        "G0_checks": g0,
        "holm_family_M": len(gates),
        "alpha_family": ALPHA_FAMILY,
        "gates": gates,
        "verdicts": verdicts,
        "ensemble_summary": {
            "pillar1_4diamond": ens_p1a,
            "pillar1_hypercubic": ens_p1b,
            "pillar2_5d_geometry": ens_p2,
            "pillar3_5d_curvature": ens_p3,
        },
    }


# =============================================================================
# 8. Audit-Only Mode & CLI Entry Point
# =============================================================================

def run_audit_only(out_dir: Path, require_clean_git: bool) -> int:
    git_state = get_git_state()
    if require_clean_git and not git_state["coherence_bridge_clean"]:
        print(f"ERROR: Dirty git tree under coherence_bridge:\n{git_state['porcelain']}", file=sys.stderr)
        return 2
    bundle_sha, file_hashes = compute_bundle_sha256()
    _, c99_sha = b5e.load_cb13b_engine()

    sum_path = out_dir / "summary.json"
    s99_path = out_dir / "stage99.json"
    ok_sum, sha_sum = verify_sidecar(sum_path)
    ok_s99, sha_s99 = verify_sidecar(s99_path)
    if not ok_sum or not ok_s99:
        print(f"ERROR: Sidecar mismatch (summary={ok_sum}, stage99={ok_s99})", file=sys.stderr)
        return 1

    saved_sum = json.loads(sum_path.read_text(encoding="utf-8"))
    stage99 = json.loads(s99_path.read_text(encoding="utf-8"))
    mode = saved_sum["mode"]
    n_expected = 16 if mode == "confirmatory" else 2
    stages = STAGES_CONF if mode == "confirmatory" else STAGES_REH
    expected_bind = {"pre_run_bundle_sha256": bundle_sha, "mode": mode, "stages": stages}

    assert stage99["cache_binding"] == expected_bind, "stage99 cache_binding mismatch!"
    assert saved_sum["provenance"]["pre_run_bundle_sha256"] == bundle_sha, "summary bundle SHA mismatch!"

    blocks: list[dict[str, Any]] = []
    for bid in range(1, n_expected + 1):
        bp = out_dir / f"block_{bid:02d}.json"
        ok_b, _ = verify_sidecar(bp)
        assert ok_b, f"Sidecar mismatch for {bp.name}"
        raw_txt = bp.read_text(encoding="utf-8")
        assert "/Users/" not in raw_txt, f"Host path leaked in {bp.name}"
        bd = json.loads(raw_txt)
        assert bd["cache_binding"] == expected_bind, f"{bp.name} cache_binding mismatch!"
        blocks.append(bd)

    recomp = score_and_summarize(
        mode, stage99, blocks,
        {"git_head": saved_sum["provenance"]["git_head"], "coherence_bridge_clean": saved_sum["provenance"]["clean_git_at_run"]},
        bundle_sha, file_hashes, c99_sha,
    )
    max_p_diff = max(
        abs(recomp["gates"][k]["p_holm"] - saved_sum["gates"][k]["p_holm"])
        for k in recomp["gates"]
    )
    full_exact = (recomp == saved_sum)
    print(json.dumps({
        "audit_dir": out_dir.name,
        "mode": mode,
        "summary_sha256": sha_sum,
        "stage99_sha256": sha_s99,
        "sidecars_all_ok": True,
        "cache_bindings_all_ok": True,
        "bundle_sha256_match": True,
        "max_p_holm_diff": max_p_diff,
        "full_exact_match": full_exact,
        "G0_global": recomp["G0_global"],
        "verdicts": recomp["verdicts"],
    }, indent=2))
    return 0 if (full_exact and max_p_diff == 0.0) else 1


def main() -> int:
    ap = argparse.ArgumentParser(description="CB-013B Live 5D Dynamical Bulk-Plus-Wall Study")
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
    require_clean = args.require_clean_git or (mode == "confirmatory")
    git_state = get_git_state()
    if require_clean and not git_state["coherence_bridge_clean"]:
        print(f"ABORT: Dirty git tree under experiments/physics/coherence_bridge/:\n{git_state['porcelain']}", file=sys.stderr)
        return 2

    bundle_sha, file_hashes = compute_bundle_sha256()
    lib, c99_sha = b5e.load_cb13b_engine()
    stages = STAGES_CONF if mode == "confirmatory" else STAGES_REH
    n_blocks = 16 if mode == "confirmatory" else 2
    meta_bind = {"pre_run_bundle_sha256": bundle_sha, "mode": mode, "stages": stages}

    out_dir = Path(args.out_dir) if args.out_dir else (HERE / "receipts" / ("cb-013b" if mode == "confirmatory" else "cb-013b-rehearsal"))
    out_dir.mkdir(parents=True, exist_ok=True)

    t_start = time.perf_counter()
    print(f"[{EXPERIMENT_ID} v{PROTOCOL_VERSION}] mode={mode} N={n_blocks} workers={args.workers} bundle={bundle_sha[:16]} git={git_state['git_head'][:12]} clean={git_state['coherence_bridge_clean']}", flush=True)

    # Stage 99 (cached only if exact cache_binding & sidecar match!)
    s99_path = out_dir / "stage99.json"
    stage99 = None
    if s99_path.exists():
        ok_s99, _ = verify_sidecar(s99_path)
        if ok_s99:
            cand = json.loads(s99_path.read_text(encoding="utf-8"))
            if cand.get("cache_binding") == meta_bind:
                stage99 = cand
                print("[stage99] loaded verified cache", flush=True)
    if stage99 is None:
        stage99 = run_stage_99(lib, meta_bind)
        sha99 = write_json_with_sidecar(s99_path, stage99)
        print(f"[stage99] computed in {stage99['elapsed_s']:.1f}s (sha256={sha99[:16]})", flush=True)

    th_4d = stage99["theory_1loop_4diamond"]
    th_hc = stage99["theory_1loop_hypercubic"]

    # Independent blocks (strictly zero interim outcome peeking in stdout!)
    blocks: list[dict[str, Any]] = []
    todo: list[int] = []
    for bid in range(1, n_blocks + 1):
        bp = out_dir / f"block_{bid:02d}.json"
        loaded = False
        if bp.exists():
            ok_b, _ = verify_sidecar(bp)
            if ok_b:
                cand = json.loads(bp.read_text(encoding="utf-8"))
                if cand.get("cache_binding") == meta_bind:
                    blocks.append(cand)
                    loaded = True
                    print(f"[block {bid:02d}] loaded verified cache ({len(blocks)}/{n_blocks})", flush=True)
        if not loaded:
            todo.append(bid)

    if todo:
        n_w = min(args.workers, len(todo))
        with ProcessPoolExecutor(max_workers=n_w) as ex:
            fut_map = {ex.submit(run_single_block, bid, stages, th_4d, th_hc, meta_bind): bid for bid in todo}
            for fut in as_completed(fut_map):
                bid = fut_map[fut]
                bd = fut.result()
                bp = out_dir / f"block_{bid:02d}.json"
                write_json_with_sidecar(bp, bd)
                blocks.append(bd)
                print(f"[block {bid:02d}] completed ({len(blocks)}/{n_blocks}, {bd['elapsed_s']:.1f}s)", flush=True)

    summary = score_and_summarize(mode, stage99, blocks, git_state, bundle_sha, file_hashes, c99_sha)
    sha_sum = write_json_with_sidecar(out_dir / "summary.json", summary)
    tot_s = time.perf_counter() - t_start
    print(f"[{EXPERIMENT_ID}] DONE in {tot_s:.1f}s | G0_global={summary['G0_global']} | verdicts={summary['verdicts']} | summary_sha256={sha_sum[:16]}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
