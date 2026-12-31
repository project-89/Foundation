#!/usr/bin/env python3
"""CB-013 Provenance-Bound Study Driver (v2.0.0 — Post-R1 Multi-Model Audit Revisions):
  - Pillar 1: Microscopic Bond Susceptibility chi_K(omega, q), Emergent Elasticities
    (kappa_K^band, kappa_K(q->0), FCC kappa_R,+/-), Live Nonlocal Two-Body Bond Mediation
    (ZERO bare kappa_K, ZERO bare mu_K), Finite-T Relaxation/Linewidth Gamma_K(q), plus
    Effective-Theory Symplectic Integrator & Two-Body Momentum-Closure Checks (D1_eff, D2_eff).
  - Pillar 2: Microscopic Internal SU(2) Physical Clocks (Compact Tidal-Free Cavity Clocks A/B,
    Nonlinear S^3 Geodesic Clock) + Operational Verlet Wave-Speed Probe & Yukawa Spatial Ruler
    on Collapse-Free 3D Living SU(2) Thermal Bowls (beta = t_o4 / (2*K_eq), direction-major g3).
  - Pillar 3: Non-Circular 5D-Sector Curvature-Response Sign Test comparing EP-Normalized
    (M = K Om^4), Pillar-2 Canonical Hamiltonian (4D -Delta_g + 5D K_perp(-Delta_5) + m^2),
    and Bare-Coordinate (M = Om^4) Normalizations across Boson & Lichnerowicz-Squared Dirac
    Curvature Proxy Channels with All Four Mandatory Causal Controls (V3 gated on V2 == PASS
    and unanimous cross-normalization sign agreement).

Modes:
  --rehearsal            Disjoint 2-block mechanical/control smoke run (stages 91..94)
  --confirmatory         Locked 16-block confirmatory campaign (stages 11..14, auto clean-Git)
  --audit-only           Read-only cryptographic & full canonical statistical/verdict audit
  --require-clean-git    Abort if `experiments/physics/coherence_bridge/` has uncommitted edits
  --out-dir PATH         Optional custom receipt output directory (preserves prior rehearsals)
  --workers K            Parallel worker pool for independent blocks (default: 6)

Zero edits to CB-001..CB-012A. Disjoint Philox-4x32-10 namespace: `0xCB130000`.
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
from scipy.optimize import brentq
from scipy.sparse.linalg import LinearOperator, cg, eigsh
from scipy.special import exp1, i0e, i1e
from scipy.stats import binomtest, wilcoxon

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import micro_bridge_engine as mbe  # noqa: E402

EXPERIMENT_ID = "CB-013"
PROTOCOL_VERSION = "2.0.0"
NAMESPACE_HEX = "0xCB130000"
STAGES_CONF = {"p1_susc": 11, "p1_relax": 12, "p2_bowl": 13, "p3_scram": 14}
STAGES_REH = {"p1_susc": 91, "p1_relax": 92, "p2_bowl": 93, "p3_scram": 94}
STAGE_DET = 99
ALPHA_FAMILY = 0.05

BUNDLE_REL_FILES = [
    "cb-013.md",
    "micro_bridge_engine.py",
    "micro_bridge_study.py",
    "su2_engine.py",
]

# --- Pillar 1 locked parameters ---
P1_LX, P1_LY, P1_LZ = 60, 6, 6
P1_M0_SQ = 0.25
P1_T = 0.20
P1_GAMMA_S = 0.70
P1_ETA_CLR = 0.35
P1_NQ_GRID = [1, 2, 4, 8, 15]
P1_OMEGA_GRID = [0.06, 0.14, 0.30]
P1_OMEGA_CUT = 0.50
P1_TOL = 0.10
P1_MED_EPS_B = 0.025  # Live nonlocal 2-body mediation source amplitude (strictly linear)

P1_FCC_L = 16
P1_FCC_NQ = [1, 4]

# --- Pillar 2 locked parameters ---
P2_L = 24
P2_T_NEAR = 3.20
P2_BOWL_AMP = 0.008  # Collapse-free at true t_o4=3.20 (beta=t/(2*K_eq), dir-major g3)
P2_BOWL_RAD = 2.0
P2_Y_NEAR = 3
P2_Y_FAR = 12
P2_MU_A = (0.5, 60.0)
P2_MU_B = (9.5, 69.0)
P2_MU_C_SQ = 16.0
P2_THETA0 = 0.65
P2_YUK_KAPPA = 0.45

# --- Pillar 3 locked parameters ---
P3_LX_DEF, P3_NP_DEF, P3_L5_DEF = 32, 10, 6
P3_TAU_UV = 1.5
P3_M2_BOS = 0.15
P3_M2_LICHN = 0.30
P3_M2_CONF = 0.01
P3_PV_M1 = 2.0
P3_ETA_5D = 1.0
P3_M_MODES = 4
P3_EPS_DEF = 0.001
P3_AMP_CURV = 0.004
P3_WIDTH_CURV = 4.0
P3_PFAST_MODE = 4


# =============================================================================
# 0. Provenance, Bessel Helpers, Nonparametric Tests & Pure Philox Helper
# =============================================================================

def R_su2(K: float) -> float:
    x = 2.0 * K
    if x < 1e-8:
        return 0.25 * x
    return float(i0e(x) / i1e(x) - 2.0 / x)


def F_su2(K: float, r: float = 6.0) -> float:
    return (2.0 * K) / (r * R_su2(K))


def dF_su2(K: float, r: float = 6.0, h: float = 1e-6) -> float:
    return (F_su2(K + h, r) - F_su2(K - h, r)) / (2.0 * h)


def R0_u1(K: float) -> float:
    return float(i1e(K) / i0e(K))


def dR0_u1(K: float) -> float:
    r = R0_u1(K)
    return 1.0 - r * r - r / K


K5_CANON = float(brentq(lambda k: R0_u1(k) - 2.0 * k / 5.0, 0.5, 3.0, xtol=1e-14))
K7_CANON = float(brentq(lambda k: R0_u1(k) - 2.0 * k / 7.0, 0.5, 5.0, xtol=1e-14))


def philox4x32_10_py(c0: int, c1: int, c2: int, c3: int, k0: int, k1: int) -> tuple[int, int, int, int]:
    """Exact bit-identical Python Philox-4x32-10 for Pillar 3 scrambled mode phases."""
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
    """Exact distribution-free binomial sign test (ZERO symmetry assumption!).

    For alternative='greater': tests H_0: P(val > 0) <= 0.5 vs H_1: P(val > 0) > 0.5
    (zeros count conservatively as non-positive).
    For alternative='two-sided': tests H_0: P(val > 0) = 0.5 on non-zero entries.
    """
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


def exact_wilcoxon_p(vals: list[float] | np.ndarray, alternative: str = "greater") -> float:
    """Descriptive exact Wilcoxon signed-rank p-value (reported alongside primary sign tests)."""
    arr = np.asarray(vals, dtype=np.float64)
    if np.all(arr == 0.0):
        return 1.0
    res = wilcoxon(arr, zero_method="wilcox", alternative=alternative, method="exact")
    return float(res.pvalue)


# =============================================================================
# 1. Pillar 1 Analytical 1-Loop Derivations, Live Mediation Target & D1/D2 Checks
# =============================================================================

def cubic_1loop_c_eq(K: float, Lx: int, Ly: int, Lz: int, m0_sq: float, T: float, N_f: int = 3) -> float:
    kx = 2.0 * np.pi * np.arange(Lx) / Lx
    ky = 2.0 * np.pi * np.arange(Ly) / Ly
    kz = 2.0 * np.pi * np.arange(Lz) / Lz
    KX, KY, KZ = np.meshgrid(kx, ky, kz, indexing="ij")
    kh2 = 4.0 * (np.sin(KX / 2.0) ** 2 + np.sin(KY / 2.0) ** 2 + np.sin(KZ / 2.0) ** 2)
    return 1.0 - (N_f * T / (6.0 * Lx * Ly * Lz)) * float(np.sum(kh2 / (K * kh2 + m0_sq)))


def exact_langevin_bubble_cubic(
    Lx: int, Ly: int, Lz: int, K_eq: float, m0_sq: float, T: float, gamma_s: float,
    qx: float, omega: float | complex, N_f: int = 3,
) -> complex:
    """Exact 1-loop retarded cubic trace bubble chi_spin^R(omega, qx) for arbitrary qx, omega."""
    kx = 2.0 * np.pi * np.arange(Lx) / Lx
    ky = 2.0 * np.pi * np.arange(Ly) / Ly
    kz = 2.0 * np.pi * np.arange(Lz) / Lz
    KX, KY, KZ = np.meshgrid(kx, ky, kz, indexing="ij")
    K2X = qx - KX
    k1h2 = 4.0 * (np.sin(KX / 2.0) ** 2 + np.sin(KY / 2.0) ** 2 + np.sin(KZ / 2.0) ** 2)
    k2h2 = 4.0 * (np.sin(K2X / 2.0) ** 2 + np.sin(KY / 2.0) ** 2 + np.sin(KZ / 2.0) ** 2)
    w1_sq = K_eq * k1h2 + m0_sq
    w2_sq = K_eq * k2h2 + m0_sq
    g = 0.5 * gamma_s
    W1 = np.sqrt(w1_sq - g * g)
    W2 = np.sqrt(w2_sq - g * g)
    p1 = g - 1j * W1
    p1c = np.conj(p1)
    p2 = g - 1j * W2
    p2c = np.conj(p2)
    A1 = 1.0 - 1j * (g / W1)
    A1c = np.conj(A1)
    A2 = 1.0 - 1j * (g / W2)
    A2c = np.conj(A2)
    ker = 0.25 * (
        A1 * A2 * (p1 + p2) / (p1 + p2 - 1j * omega)
        + A1 * A2c * (p1 + p2c) / (p1 + p2c - 1j * omega)
        + A1c * A2 * (p1c + p2) / (p1c + p2 - 1j * omega)
        + A1c * A2c * (p1c + p2c) / (p1c + p2c - 1j * omega)
    )
    V_sum = -4.0 * (np.sin(KX / 2.0) * np.sin(K2X / 2.0) - np.sin(KY / 2.0) ** 2 - np.sin(KZ / 2.0) ** 2)
    pref = (N_f * T / 6.0) / (Lx * Ly * Lz)
    return pref * complex(np.sum((V_sum ** 2 / (w1_sq * w2_sq)) * ker))


def exact_zp_bubble_cubic(
    Lx: int, Ly: int, Lz: int, K_eq: float, m0_sq: float, nq: int, N_f: int = 3
) -> tuple[float, float]:
    """Exact 1-loop zero-point (hbar=1) static chi_ZP(0, q) and pair inertia mu_K^ZP(q)."""
    kx = 2.0 * np.pi * np.arange(Lx) / Lx
    ky = 2.0 * np.pi * np.arange(Ly) / Ly
    kz = 2.0 * np.pi * np.arange(Lz) / Lz
    KX, KY, KZ = np.meshgrid(kx, ky, kz, indexing="ij")
    qx = 2.0 * np.pi * nq / Lx
    K2X = qx - KX
    k1h2 = 4.0 * (np.sin(KX / 2.0) ** 2 + np.sin(KY / 2.0) ** 2 + np.sin(KZ / 2.0) ** 2)
    k2h2 = 4.0 * (np.sin(K2X / 2.0) ** 2 + np.sin(KY / 2.0) ** 2 + np.sin(KZ / 2.0) ** 2)
    w1 = np.sqrt(K_eq * k1h2 + m0_sq)
    w2 = np.sqrt(K_eq * k2h2 + m0_sq)
    Wp = w1 + w2
    V_sum = -4.0 * (np.sin(KX / 2.0) * np.sin(K2X / 2.0) - np.sin(KY / 2.0) ** 2 - np.sin(KZ / 2.0) ** 2)
    pref = N_f / (3.0 * Lx * Ly * Lz)
    base = (V_sum ** 2) / (4.0 * w1 * w2)
    chi0 = pref * float(np.sum(base / Wp))
    mu0 = pref * float(np.sum(base / (Wp ** 3)))
    return chi0, mu0


def exact_fcc_bubble_static(
    Lx: int, Ly: int, Lz: int, K_eq: float, m0_sq: float, T: float, nq_z: int, N_f: int = 3
) -> dict[str, dict[str, float]]:
    """Exact finite-box even-parity FCC (r=12) classical & ZP static susceptibilities (+ and x)."""
    kx = 2.0 * np.pi * np.arange(Lx) / Lx
    ky = 2.0 * np.pi * np.arange(Ly) / Ly
    kz = 2.0 * np.pi * np.arange(Lz) / Lz
    KX, KY, KZ = np.meshgrid(kx, ky, kz, indexing="ij")
    qz = 2.0 * np.pi * nq_z / Lz
    K2X, K2Y, K2Z = -KX, -KY, qz - KZ

    fcc_vecs = [(1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1)]
    p1 = [dx * KX + dy * KY + dz * KZ for dx, dy, dz in fcc_vecs]
    p2 = [dx * K2X + dy * K2Y + dz * K2Z for dx, dy, dz in fcc_vecs]
    k1h2 = sum(4.0 * np.sin(p / 2.0) ** 2 for p in p1)
    k2h2 = sum(4.0 * np.sin(p / 2.0) ** 2 for p in p2)
    w1_sq = K_eq * k1h2 + m0_sq
    w2_sq = K_eq * k2h2 + m0_sq
    w1 = np.sqrt(w1_sq)
    w2 = np.sqrt(w2_sq)
    Wp = w1 + w2

    Vs = [-4.0 * np.sin(p1[d] / 2.0) * np.sin(p2[d] / 2.0) for d in range(6)]
    V_plus = 0.5 * (Vs[2] + Vs[3] - Vs[4] - Vs[5])
    V_cross = (Vs[0] - Vs[1]) / math.sqrt(2.0)
    V_tr = sum(Vs) / math.sqrt(6.0)

    N_grid = Lx * Ly * Lz
    out: dict[str, dict[str, float]] = {}
    for name, V in [("tr", V_tr), ("plus", V_plus), ("cross", V_cross)]:
        chi_cl = (N_f * T / (2.0 * N_grid)) * float(np.sum((V ** 2) / (w1_sq * w2_sq)))
        chi_zp = (N_f / N_grid) * float(np.sum(((V ** 2) / (4.0 * w1 * w2)) / Wp))
        mu_zp = (N_f / N_grid) * float(np.sum(((V ** 2) / (4.0 * w1 * w2)) / (Wp ** 3)))
        out[name] = {"chi_cl": chi_cl, "chi_zp": chi_zp, "mu_zp": mu_zp}
    return out


def build_p1_disjoint_mediation_geometry(Lx: int = P1_LX, eps_B: float = P1_MED_EPS_B) -> tuple[np.ndarray, np.ndarray]:
    """Period-10 strictly disjoint localized source/probe comb on Lx=60 (6 periods).

    Source B slabs (+eps on {1,2,3}, -eps on {6,7,8}) have ZERO overlap with the exterior
    probe bonds (`ext_mask != 0`), where `h3 === 0` identically!
    """
    h3 = np.zeros((Lx, 3), dtype=np.float64)
    ext_mask = np.zeros((Lx, 3), dtype=np.float64)
    for p0 in range(0, Lx, 10):
        for d in (1, 2, 3):
            h3[p0 + d, 1] = eps_B
            h3[p0 + d, 2] = eps_B
        for d in (1, 2):
            h3[p0 + d, 0] = eps_B
        for d in (6, 7, 8):
            h3[p0 + d, 1] = -eps_B
            h3[p0 + d, 2] = -eps_B
        for d in (6, 7):
            h3[p0 + d, 0] = -eps_B
        # Strictly disjoint exterior bonds adjacent to source slabs (h3 === 0 identically!)
        for d in (0, 3):
            ext_mask[p0 + d, 0] = +1.0
        for d in (0, 4):
            ext_mask[p0 + d, 1] = +1.0
            ext_mask[p0 + d, 2] = +1.0
        for d in (5, 8):
            ext_mask[p0 + d, 0] = -1.0
        for d in (5, 9):
            ext_mask[p0 + d, 1] = -1.0
            ext_mask[p0 + d, 2] = -1.0
    assert float(np.max(np.abs(h3[ext_mask != 0.0]))) == 0.0
    return h3, ext_mask


def derive_p1_micro_theory() -> dict[str, Any]:
    """Derive all Pillar 1 microscopic bond parameters from 1-loop SU(2) + CliffordCLR."""
    K_eq = float(
        brentq(
            lambda k: F_su2(k, 6.0) - cubic_1loop_c_eq(k, P1_LX, P1_LY, P1_LZ, P1_M0_SQ, P1_T),
            0.5, 3.0, xtol=1e-13,
        )
    )
    c_eq = cubic_1loop_c_eq(K_eq, P1_LX, P1_LY, P1_LZ, P1_M0_SQ, P1_T)
    R_eq = R_su2(K_eq)
    Fp6 = dF_su2(K_eq, 6.0)
    etaR = P1_ETA_CLR * R_eq

    # FD sanity verification of exact 1-loop bubble at q=0, omega=0
    h_fd = 1e-6
    dc_dK_fd = (
        cubic_1loop_c_eq(K_eq + h_fd, P1_LX, P1_LY, P1_LZ, P1_M0_SQ, P1_T)
        - cubic_1loop_c_eq(K_eq - h_fd, P1_LX, P1_LY, P1_LZ, P1_M0_SQ, P1_T)
    ) / (2.0 * h_fd)
    chi_spin_00 = exact_langevin_bubble_cubic(
        P1_LX, P1_LY, P1_LZ, K_eq, P1_M0_SQ, P1_T, P1_GAMMA_S, 0.0, 0.0
    ).real
    bz_fd_err = abs(dc_dK_fd - chi_spin_00) / abs(dc_dK_fd)

    # Full band tables for q in P1_NQ_GRID and omega in [0.0] + P1_OMEGA_GRID
    band_chi_spin: dict[str, dict[str, list[float]]] = {}
    band_chi_K: dict[str, dict[str, list[float]]] = {}
    band_tan_phi_K: dict[str, dict[str, float]] = {}
    gamma_decay_pred: dict[str, float] = {}
    gamma_adiab_pred: dict[str, float] = {}
    gamma_hwhm_pred: dict[str, float] = {}

    for nq in P1_NQ_GRID:
        qk = str(nq)
        qx = 2.0 * math.pi * nq / P1_LX
        band_chi_spin[qk] = {}
        band_chi_K[qk] = {}
        band_tan_phi_K[qk] = {}
        for w in [0.0] + P1_OMEGA_GRID:
            wk = f"{w:.2f}"
            cs = exact_langevin_bubble_cubic(
                P1_LX, P1_LY, P1_LZ, K_eq, P1_M0_SQ, P1_T, P1_GAMMA_S, qx, w
            )
            inv_ck = (Fp6 - 1j * w / etaR) - cs
            ck = 1.0 / inv_ck
            band_chi_spin[qk][wk] = [float(cs.real), float(cs.imag)]
            band_chi_K[qk][wk] = [float(ck.real), float(ck.imag)]
            if w > 0.0:
                band_tan_phi_K[qk][wk] = float(ck.imag / ck.real)
        # Exact dynamic pole Gamma_K^pole(q) solving F'_6 - Gamma/etaR - Re chi_spin^R(-i*Gamma, q) = 0!
        gamma_decay_pred[qk] = float(
            brentq(
                lambda G: Fp6 - G / etaR - exact_langevin_bubble_cubic(
                    P1_LX, P1_LY, P1_LZ, K_eq, P1_M0_SQ, P1_T, P1_GAMMA_S, qx, -1j * G
                ).real,
                0.005, 0.25, xtol=1e-12,
            )
        )
        # Adiabatic zero-frequency approximation Gamma_adiab(q) = etaR * (Fp6 - Re chi_spin(0, q))
        gamma_adiab_pred[qk] = float(etaR * (Fp6 - band_chi_spin[qk]["0.00"][0]))
        # Exact 3-frequency Lorentzian HWHM fit prediction
        c0_sq = band_chi_K[qk]["0.00"][0] ** 2
        ws_arr = np.array(P1_OMEGA_GRID, dtype=np.float64)
        ys_arr = np.array(
            [c0_sq / (band_chi_K[qk][f"{w:.2f}"][0] ** 2 + band_chi_K[qk][f"{w:.2f}"][1] ** 2) - 1.0 for w in P1_OMEGA_GRID],
            dtype=np.float64,
        )
        alpha_fit = float(np.dot(ws_arr ** 2, ys_arr) / np.dot(ws_arr ** 2, ws_arr ** 2))
        gamma_hwhm_pred[qk] = float(1.0 / math.sqrt(alpha_fit))

    # Explicitly distinguish full-band secant kappa_K^band vs true q->0 derivative kappa_K(q->0)!
    q1 = 2.0 * math.pi * P1_NQ_GRID[0] / P1_LX
    q15 = 2.0 * math.pi * P1_NQ_GRID[-1] / P1_LX
    qh1_sq = 4.0 * math.sin(q1 / 2.0) ** 2
    qh15_sq = 4.0 * math.sin(q15 / 2.0) ** 2
    kappa_K_band = (band_chi_spin[str(P1_NQ_GRID[0])]["0.00"][0] - band_chi_spin[str(P1_NQ_GRID[-1])]["0.00"][0]) / (qh15_sq - qh1_sq)
    dq_tiny = 1e-4
    chi_dq = exact_langevin_bubble_cubic(P1_LX, P1_LY, P1_LZ, K_eq, P1_M0_SQ, P1_T, P1_GAMMA_S, dq_tiny, 0.0).real
    kappa_K_q0 = (chi_spin_00 - chi_dq) / (4.0 * math.sin(dq_tiny / 2.0) ** 2)

    # Explicitly distinguish positive pair-channel inertia (mu_K^ZP, mu_K^pair) from full dissipative
    # low-frequency curvature 0.5 * d^2(Re chi_spin^R)/dw^2|_{w=0} (which is negative in overdamped Langevin!)
    dw_tiny = 1e-3
    chi_w0 = exact_langevin_bubble_cubic(P1_LX, P1_LY, P1_LZ, K_eq, P1_M0_SQ, P1_T, P1_GAMMA_S, 0.0, 0.0).real
    chi_wp = exact_langevin_bubble_cubic(P1_LX, P1_LY, P1_LZ, K_eq, P1_M0_SQ, P1_T, P1_GAMMA_S, 0.0, dw_tiny).real
    chi_wm = exact_langevin_bubble_cubic(P1_LX, P1_LY, P1_LZ, K_eq, P1_M0_SQ, P1_T, P1_GAMMA_S, 0.0, -dw_tiny).real
    dissipative_w2_curv = 0.5 * (chi_wp + chi_wm - 2.0 * chi_w0) / (dw_tiny * dw_tiny)

    chi_zp_0, mu_K_zp = exact_zp_bubble_cubic(P1_LX, P1_LY, P1_LZ, K_eq, P1_M0_SQ, 0)
    chi_zp_1, _ = exact_zp_bubble_cubic(P1_LX, P1_LY, P1_LZ, K_eq, P1_M0_SQ, 1)
    kappa_K_zp = (chi_zp_0 - chi_zp_1) / qh1_sq
    m_eff_sq_zp = Fp6 - chi_zp_0
    kx = 2.0 * np.pi * np.arange(P1_LX) / P1_LX
    ky = 2.0 * np.pi * np.arange(P1_LY) / P1_LY
    kz = 2.0 * np.pi * np.arange(P1_LZ) / P1_LZ
    KX, KY, KZ = np.meshgrid(kx, ky, kz, indexing="ij")
    kh2 = 4.0 * (np.sin(KX / 2.0) ** 2 + np.sin(KY / 2.0) ** 2 + np.sin(KZ / 2.0) ** 2)
    w_sq = K_eq * kh2 + P1_M0_SQ
    mu_K_cl_pair = float((3.0 * P1_T / (6.0 * P1_LX * P1_LY * P1_LZ)) * np.sum((kh2 ** 2) * 0.5 / (4.0 * (w_sq ** 3))))

    # Exact 3x3 cubic static susceptibility for live nonlocal 2-body mediation prediction (ZERO bare kappa_K!)
    pref3 = (3.0 * P1_T / 2.0) / (P1_LX * P1_LY * P1_LZ)
    chi3 = np.zeros((P1_LX, 3, 3), dtype=np.float64)
    for nq in range(P1_LX):
        qx = 2.0 * np.pi * nq / P1_LX
        K2X = qx - KX
        w2_sq = K_eq * (4.0 * (np.sin(K2X / 2.0) ** 2 + np.sin(KY / 2.0) ** 2 + np.sin(KZ / 2.0) ** 2)) + P1_M0_SQ
        Vs = [-4.0 * np.sin(KX / 2.0) * np.sin(K2X / 2.0), 4.0 * (np.sin(KY / 2.0) ** 2), 4.0 * (np.sin(KZ / 2.0) ** 2)]
        inv_w = 1.0 / (w_sq * w2_sq)
        for a in range(3):
            for b in range(a, 3):
                v = pref3 * float(np.sum(Vs[a] * Vs[b] * inv_w))
                chi3[nq, a, b] = v
                chi3[nq, b, a] = v
    h3_med, ext_mask_med = build_p1_disjoint_mediation_geometry(P1_LX, P1_MED_EPS_B)
    qs_all = 2.0 * np.pi * np.arange(P1_LX) / P1_LX
    ht = np.stack([np.fft.fft(h3_med[:, 0]) * np.exp(-0.5j * qs_all), np.fft.fft(h3_med[:, 1]), np.fft.fft(h3_med[:, 2])], axis=1)
    dKt = np.array([np.linalg.solve(Fp6 * np.eye(3) - chi3[nq], ht[nq]) for nq in range(P1_LX)])
    dK_med_pred = np.stack([
        np.fft.ifft(dKt[:, 0] * np.exp(+0.5j * qs_all)).real,
        np.fft.ifft(dKt[:, 1]).real,
        np.fft.ifft(dKt[:, 2]).real,
    ], axis=1)
    med_signal_pred = float(np.sum(ext_mask_med * dK_med_pred) / np.sum(np.abs(ext_mask_med)))
    # Non-circularity sensitivity diagnostic: halving chi3 q-dispersion shifts prediction by ~51%!
    chi3_half = chi3[0:1] + 0.5 * (chi3 - chi3[0:1])
    dKt_h = np.array([np.linalg.solve(Fp6 * np.eye(3) - chi3_half[nq], ht[nq]) for nq in range(P1_LX)])
    dK_med_half = np.stack([
        np.fft.ifft(dKt_h[:, 0] * np.exp(+0.5j * qs_all)).real,
        np.fft.ifft(dKt_h[:, 1]).real,
        np.fft.ifft(dKt_h[:, 2]).real,
    ], axis=1)
    med_signal_half_kappa = float(np.sum(ext_mask_med * dK_med_half) / np.sum(np.abs(ext_mask_med)))

    # FCC (r=12, L=16^3 even parity) at its TRUE self-consistent living equilibrium K_eq^FCC(T)!
    kx_f = 2.0 * np.pi * np.arange(P1_FCC_L) / P1_FCC_L
    KFX, KFY, KFZ = np.meshgrid(kx_f, kx_f, kx_f, indexing="ij")
    fcc_vecs = [(1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1)]
    kh2_fcc = sum(4.0 * np.sin((dx * KFX + dy * KFY + dz * KFZ) / 2.0) ** 2 for dx, dy, dz in fcc_vecs)

    def fcc_1loop_c_eq(K_val: float) -> float:
        return 1.0 - (P1_T / (4.0 * (P1_FCC_L ** 3))) * float(np.sum(kh2_fcc / (K_val * kh2_fcc + P1_M0_SQ)))

    K_eq_fcc = float(brentq(lambda k: F_su2(k, 12.0) - fcc_1loop_c_eq(k), 1.0, 10.0, xtol=1e-13))
    c_eq_fcc = fcc_1loop_c_eq(K_eq_fcc)

    fcc_q1 = exact_fcc_bubble_static(P1_FCC_L, P1_FCC_L, P1_FCC_L, K_eq_fcc, P1_M0_SQ, P1_T, P1_FCC_NQ[0])
    fcc_q2 = exact_fcc_bubble_static(P1_FCC_L, P1_FCC_L, P1_FCC_L, K_eq_fcc, P1_M0_SQ, P1_T, P1_FCC_NQ[1])
    fcc_q0 = exact_fcc_bubble_static(P1_FCC_L, P1_FCC_L, P1_FCC_L, K_eq_fcc, P1_M0_SQ, P1_T, 0)
    qz1 = 2.0 * math.pi * P1_FCC_NQ[0] / P1_FCC_L
    qz2 = 2.0 * math.pi * P1_FCC_NQ[1] / P1_FCC_L
    qzh1_sq = 4.0 * math.sin(qz1 / 2.0) ** 2
    qzh2_sq = 4.0 * math.sin(qz2 / 2.0) ** 2
    kappa_R_plus_band = (fcc_q1["plus"]["chi_cl"] - fcc_q2["plus"]["chi_cl"]) / (qzh2_sq - qzh1_sq)
    kappa_R_cross_band = (fcc_q1["cross"]["chi_cl"] - fcc_q2["cross"]["chi_cl"]) / (qzh2_sq - qzh1_sq)
    kappa_R_plus_zp = (fcc_q0["plus"]["chi_zp"] - fcc_q1["plus"]["chi_zp"]) / qzh1_sq
    kappa_R_cross_zp = (fcc_q0["cross"]["chi_zp"] - fcc_q1["cross"]["chi_zp"]) / qzh1_sq
    mu_R_plus_zp = fcc_q0["plus"]["mu_zp"]
    mu_R_cross_zp = fcc_q0["cross"]["mu_zp"]
    Fp12 = dF_su2(K_eq_fcc, 12.0)

    return {
        "K_eq": K_eq,
        "c_eq": c_eq,
        "R_eq": R_eq,
        "Fp6": Fp6,
        "etaR": etaR,
        "bz_fd_err": float(bz_fd_err),
        "chi_spin_00": float(chi_spin_00),
        "kappa_K_band": float(kappa_K_band),
        "kappa_K_q0": float(kappa_K_q0),
        "mu_K_cl_pair": float(mu_K_cl_pair),
        "dissipative_w2_curv": float(dissipative_w2_curv),
        "chi_zp_0": float(chi_zp_0),
        "mu_K_zp": float(mu_K_zp),
        "kappa_K_zp": float(kappa_K_zp),
        "m_eff_sq_zp": float(m_eff_sq_zp),
        "c_K_zp": float(math.sqrt(kappa_K_zp / mu_K_zp)),
        "band_chi_spin": band_chi_spin,
        "band_chi_K": band_chi_K,
        "band_tan_phi_K": band_tan_phi_K,
        "gamma_decay_pred": gamma_decay_pred,
        "gamma_adiab_pred": gamma_adiab_pred,
        "gamma_hwhm_pred": gamma_hwhm_pred,
        "live_twobody_med_pred": float(med_signal_pred),
        "live_twobody_med_half_kappa_pred": float(med_signal_half_kappa),
        "live_twobody_med_half_kappa_rel_shift": float((med_signal_half_kappa - med_signal_pred) / med_signal_pred),
        "fcc": {
            "L": P1_FCC_L,
            "K_eq": K_eq_fcc,
            "c_eq": c_eq_fcc,
            "Fp12": float(Fp12),
            "q1": fcc_q1,
            "q2": fcc_q2,
            "kappa_R_plus_band": float(kappa_R_plus_band),
            "kappa_R_cross_band": float(kappa_R_cross_band),
            "anisotropy_ratio_band": float(kappa_R_cross_band / kappa_R_plus_band),
            "kappa_R_plus_zp": float(kappa_R_plus_zp),
            "kappa_R_cross_zp": float(kappa_R_cross_zp),
            "mu_R_plus_zp": float(mu_R_plus_zp),
            "mu_R_cross_zp": float(mu_R_cross_zp),
            "m_eff_sq_plus_zp": float(Fp12 - fcc_q0["plus"]["chi_zp"]),
            "m_eff_sq_cross_zp": float(Fp12 - fcc_q0["cross"]["chi_zp"]),
        },
    }


def run_d1_eff_integrator_check(th: dict[str, Any]) -> dict[str, Any]:
    """D1_eff: Effective-theory symplectic integrator check for zero-point (mu^ZP, kappa^ZP).

    Honest scope: verifies the conservative symplectic bond-ring integrator against the
    1-loop zero-point dispersion omega_ZP(q). Explicitly NOT an independent validation of
    the finite-T overdamped Langevin+CLR kernel (omega_ZP >> omega_cut = 0.50 and > 2*m_0;
    classical finite-T CLR is purely relaxational in-band).
    """
    def evolve_mode_ring(L: int, mu_k: float, kap_k: float, m2: float, nq: int) -> tuple[float, float, float]:
        q = 2.0 * math.pi * nq / L
        qh2 = 4.0 * math.sin(q / 2.0) ** 2
        w_pred = math.sqrt((m2 + kap_k * qh2) / mu_k)
        dt = min(0.015, 0.04 / w_pred)
        n_steps = int(math.ceil((8.0 * math.pi / w_pred) / dt))
        y = np.arange(L, dtype=np.float64)
        u = 1e-4 * np.cos(q * y)
        v = np.zeros(L, dtype=np.float64)
        proj_prev = float(np.dot(u, np.cos(q * y)))
        t_first, t_last, n_cross = -1.0, -1.0, 0
        for st in range(n_steps):
            acc = (kap_k * (np.roll(u, -1) + np.roll(u, 1) - 2.0 * u) - m2 * u) / mu_k
            v = v + 0.5 * dt * acc
            u = u + dt * v
            acc = (kap_k * (np.roll(u, -1) + np.roll(u, 1) - 2.0 * u) - m2 * u) / mu_k
            v = v + 0.5 * dt * acc
            proj = float(np.dot(u, np.cos(q * y)))
            if proj_prev <= 0.0 and proj > 0.0:
                frac = -proj_prev / (proj - proj_prev)
                tc = (st + frac) * dt
                if n_cross == 0:
                    t_first = tc
                t_last = tc
                n_cross += 1
            proj_prev = proj
        w_meas = 2.0 * math.pi * (n_cross - 1) / (t_last - t_first)
        return w_pred, w_meas, abs(w_meas - w_pred) / w_pred

    cubic_rows = []
    max_err_cubic = 0.0
    for nq in P1_NQ_GRID:
        wp, wm, re = evolve_mode_ring(P1_LX, th["mu_K_zp"], th["kappa_K_zp"], th["m_eff_sq_zp"], nq)
        max_err_cubic = max(max_err_cubic, re)
        cubic_rows.append({"nq": nq, "q": 2.0 * math.pi * nq / P1_LX, "omega_pred": wp, "omega_meas": wm, "rel_err": re})

    fcc = th["fcc"]
    fcc_rows = []
    max_err_fcc = 0.0
    for pol_name, mu_r, kap_r, m2_r in [
        ("plus", fcc["mu_R_plus_zp"], fcc["kappa_R_plus_zp"], fcc["m_eff_sq_plus_zp"]),
        ("cross", fcc["mu_R_cross_zp"], fcc["kappa_R_cross_zp"], fcc["m_eff_sq_cross_zp"]),
    ]:
        for nq in P1_NQ_GRID:
            wp, wm, re = evolve_mode_ring(P1_LX, mu_r, kap_r, m2_r, nq)
            max_err_fcc = max(max_err_fcc, re)
            fcc_rows.append({"pol": pol_name, "nq": nq, "omega_pred": wp, "omega_meas": wm, "rel_err": re})

    passed = (
        max_err_cubic <= 1e-2
        and max_err_fcc <= 1e-2
        and fcc["kappa_R_cross_zp"] > fcc["kappa_R_plus_zp"] > 0.0
    )
    return {
        "scope": "effective_theory_zp_integrator_check_not_classical_inband_validation",
        "cubic_rows": cubic_rows,
        "fcc_rows": fcc_rows,
        "max_rel_err_cubic": float(max_err_cubic),
        "max_rel_err_fcc": float(max_err_fcc),
        "fcc_3design_anisotropy_zp": float(fcc["kappa_R_cross_zp"] / fcc["kappa_R_plus_zp"]),
        "passed": bool(passed),
    }


def _spec_deriv_1d(arr: np.ndarray) -> np.ndarray:
    L = len(arr)
    ks = 2.0 * np.pi * np.fft.fftfreq(L)
    if L % 2 == 0:
        ks[L // 2] = 0.0
    return np.fft.ifft(1j * ks * np.fft.fft(arr)).real


def run_d2_eff_recoil_closure(lib: ctypes.CDLL, th: dict[str, Any]) -> dict[str, Any]:
    """D2_eff: Effective-theory two-body symplectic canonical momentum-closure check.

    Honest scope: self-consistency & canonical momentum-closure check of the conservative
    effective Hamiltonian H(phiA, phiB, K, Pi) parameterized by (mu_K^ZP, kappa_K^ZP).
    Retains BOTH Body A (at rest) and Body B (boosted k0_B = 0.45) in matched living vs
    frozen-K comparisons so the bond momentum P_K carries >50% of |Delta P_A| — omitting
    P_K breaks closure (<2x) while including P_K restores >1000x exact canonical closure.
    """
    L = 64
    K_eq = th["K_eq"]
    mu_K = th["mu_K_zp"]
    kappa_K = th["kappa_K_zp"]
    m_eff_sq = th["m_eff_sq_zp"]
    m_p_sq = 0.25

    y = np.arange(L, dtype=np.float64)
    yA, yB, sig = 20.0, 28.0, 2.8
    dA = ((y - yA + L / 2) % L) - L / 2
    dB = ((y - yB + L / 2) % L) - L / 2
    ampA = 0.035
    ampB = ampA * math.sqrt(2.0)
    k0_B = 0.45
    w_B = math.sqrt(K_eq * 4.0 * math.sin(k0_B / 2.0) ** 2 + m_p_sq)

    phiA0 = ampA * np.exp(-0.5 * (dA / sig) ** 2)
    piA0 = np.zeros(L, dtype=np.float64)
    envB = ampB * np.exp(-0.5 * (dB / sig) ** 2)
    phiB0 = envB * np.cos(k0_B * dB)
    piB0 = w_B * envB * np.sin(k0_B * dB)

    d_phiA0 = np.roll(phiA0, -1) - phiA0
    d_phiB0 = np.roll(phiB0, -1) - phiB0
    EA0 = float(0.5 * np.sum(piA0 ** 2) + 0.5 * K_eq * np.sum(d_phiA0 ** 2) + 0.5 * m_p_sq * np.sum(phiA0 ** 2))
    EB0 = float(0.5 * np.sum(piB0 ** 2) + 0.5 * K_eq * np.sum(d_phiB0 ** 2) + 0.5 * m_p_sq * np.sum(phiB0 ** 2))
    PA0 = float(-np.dot(piA0, _spec_deriv_1d(phiA0)))
    PB0 = float(-np.dot(piB0, _spec_deriv_1d(phiB0)))

    T_run = 2.4
    dt = 0.002
    n_steps = int(round(T_run / dt))
    dptr = ctypes.POINTER(ctypes.c_double)

    # 1. Living two-body run (BOTH Body A and Body B coupled dynamically to K, Pi!)
    phiA = np.ascontiguousarray(phiA0.copy(), dtype=np.float64)
    piA = np.ascontiguousarray(piA0.copy(), dtype=np.float64)
    phiB = np.ascontiguousarray(phiB0.copy(), dtype=np.float64)
    piB = np.ascontiguousarray(piB0.copy(), dtype=np.float64)
    K_liv = np.ascontiguousarray(np.full(L, K_eq, dtype=np.float64))
    Pi_liv = np.ascontiguousarray(np.zeros(L, dtype=np.float64))
    diag_liv = np.zeros(4, dtype=np.float64)
    lib.p1_twobody_micro_recoil(
        L, K_eq, mu_K, kappa_K, m_eff_sq, m_p_sq, 1, n_steps, dt,
        phiA.ctypes.data_as(dptr), piA.ctypes.data_as(dptr),
        phiB.ctypes.data_as(dptr), piB.ctypes.data_as(dptr),
        K_liv.ctypes.data_as(dptr), Pi_liv.ctypes.data_as(dptr),
        diag_liv.ctypes.data_as(dptr),
    )
    dP_A_liv = float(-np.dot(piA, _spec_deriv_1d(phiA))) - PA0
    dP_B_liv = float(-np.dot(piB, _spec_deriv_1d(phiB))) - PB0
    dP_K_liv = float(-np.dot(Pi_liv, _spec_deriv_1d(K_liv)))
    dP_tot_liv = dP_A_liv + dP_B_liv + dP_K_liv
    closure_gain_no_K = abs(dP_A_liv) / (abs(dP_A_liv + dP_B_liv) + 1e-30)
    closure_gain_with_K = abs(dP_A_liv) / (abs(dP_tot_liv) + 1e-30)
    bond_mom_frac = abs(dP_K_liv) / (abs(dP_A_liv) + 1e-30)

    # 2. Exact Born self-consistency check for boosted Body B & Body A under the same Hamiltonian
    ks = 2.0 * np.pi * np.fft.fftfreq(L)
    qh2 = 4.0 * np.sin(ks / 2.0) ** 2
    w_K_q = np.sqrt((m_eff_sq + kappa_K * qh2) / mu_K)
    w_p_q = np.sqrt(K_eq * qh2 + m_p_sq)
    phiA_k0, piA_k0 = np.fft.fft(phiA0), np.fft.fft(piA0)
    phiB_k0, piB_k0 = np.fft.fft(phiB0), np.fft.fft(piB0)
    ks_spec = ks.copy()
    if L % 2 == 0:
        ks_spec[L // 2] = 0.0

    n_quad = 240
    dt_q = T_run / n_quad
    ts_q = (np.arange(n_quad) + 0.5) * dt_q
    SA_k = np.empty((n_quad, L), dtype=np.complex128)
    SB_k = np.empty((n_quad, L), dtype=np.complex128)
    phase_fwd = np.exp(1j * ks) - 1.0
    for j, tj in enumerate(ts_q):
        ct, st = np.cos(w_p_q * tj), np.sin(w_p_q * tj) / w_p_q
        dA_t = np.fft.ifft(phase_fwd * (phiA_k0 * ct + piA_k0 * st)).real
        dB_t = np.fft.ifft(phase_fwd * (phiB_k0 * ct + piB_k0 * st)).real
        SA_k[j] = np.fft.fft(0.5 * dA_t * dA_t)
        SB_k[j] = np.fft.fft(0.5 * dB_t * dB_t)

    dK_B_k = np.zeros((n_quad, L), dtype=np.complex128)
    u_k = np.zeros(L, dtype=np.complex128)
    v_k = np.zeros(L, dtype=np.complex128)
    cw_q, sw_q = np.cos(w_K_q * dt_q), np.sin(w_K_q * dt_q)
    for j in range(n_quad):
        u_eq = -SB_k[j] / (mu_K * (w_K_q ** 2))
        u_mid = u_eq + (u_k - u_eq) * np.cos(0.5 * w_K_q * dt_q) + (v_k / w_K_q) * np.sin(0.5 * w_K_q * dt_q)
        dK_B_k[j] = u_mid
        du = u_k - u_eq
        u_k, v_k = u_eq + du * cw_q + (v_k / w_K_q) * sw_q, -du * w_K_q * sw_q + v_k * cw_q

    P_A_pred = 0.0
    for j in range(n_quad):
        F_A_j = -float(np.sum(np.conj(SA_k[j]) * (1j * ks_spec * dK_B_k[j])).real) / L
        P_A_pred += dt_q * F_A_j
    born_rel_err = abs(dP_A_liv - P_A_pred) / (abs(P_A_pred) + 1e-30)

    # 3. Matched Frozen-K flat control (BOTH bodies present, K === K_eq -> zero mutual impulse!)
    phiA_f, piA_f = np.ascontiguousarray(phiA0.copy()), np.ascontiguousarray(piA0.copy())
    phiB_f, piB_f = np.ascontiguousarray(phiB0.copy()), np.ascontiguousarray(piB0.copy())
    K_frz_flat = np.ascontiguousarray(np.full(L, K_eq, dtype=np.float64))
    Pi_frz_flat = np.ascontiguousarray(np.zeros(L, dtype=np.float64))
    diag_frz_flat = np.zeros(4, dtype=np.float64)
    lib.p1_twobody_micro_recoil(
        L, K_eq, mu_K, kappa_K, m_eff_sq, m_p_sq, 0, n_steps, dt,
        phiA_f.ctypes.data_as(dptr), piA_f.ctypes.data_as(dptr),
        phiB_f.ctypes.data_as(dptr), piB_f.ctypes.data_as(dptr),
        K_frz_flat.ctypes.data_as(dptr), Pi_frz_flat.ctypes.data_as(dptr),
        diag_frz_flat.ctypes.data_as(dptr),
    )
    dP_A_frz_flat = float(-np.dot(piA_f, _spec_deriv_1d(phiA_f))) - PA0

    # 4. Matched Frozen-K static-well control retaining BOTH Body A & Body B (P_K === 0 -> closure fails!)
    K_well_k = -np.fft.fft(0.5 * (d_phiA0 * d_phiA0 + d_phiB0 * d_phiB0)) / (m_eff_sq + kappa_K * qh2)
    K_well = np.ascontiguousarray(K_eq + np.fft.ifft(K_well_k).real, dtype=np.float64)
    phiA_w, piA_w = np.ascontiguousarray(phiA0.copy()), np.ascontiguousarray(piA0.copy())
    phiB_w, piB_w = np.ascontiguousarray(phiB0.copy()), np.ascontiguousarray(piB0.copy())
    Pi_w = np.ascontiguousarray(np.zeros(L, dtype=np.float64))
    diag_w = np.zeros(4, dtype=np.float64)
    lib.p1_twobody_micro_recoil(
        L, K_eq, mu_K, kappa_K, m_eff_sq, m_p_sq, 0, n_steps, dt,
        phiA_w.ctypes.data_as(dptr), piA_w.ctypes.data_as(dptr),
        phiB_w.ctypes.data_as(dptr), piB_w.ctypes.data_as(dptr),
        K_well.ctypes.data_as(dptr), Pi_w.ctypes.data_as(dptr),
        diag_w.ctypes.data_as(dptr),
    )
    dP_A_frz_well = float(-np.dot(piA_w, _spec_deriv_1d(phiA_w))) - PA0
    dP_B_frz_well = float(-np.dot(piB_w, _spec_deriv_1d(phiB_w))) - PB0
    closure_gain_frz_both = abs(dP_A_frz_well) / (abs(dP_A_frz_well + dP_B_frz_well) + 1e-30)

    passed = (
        dP_A_liv > 0.0
        and born_rel_err <= P1_TOL
        and bond_mom_frac > 0.20
        and closure_gain_no_K < 5.0
        and closure_gain_with_K > 1000.0
        and closure_gain_frz_both < 5.0
        and abs(dP_A_frz_flat) < 1e-13
        and diag_liv[2] < 1e-4
    )
    return {
        "scope": "effective_theory_symplectic_momentum_closure_check_both_bodies_retained",
        "E_A0": EA0,
        "E_B0": EB0,
        "dP_A_liv": dP_A_liv,
        "dP_B_liv": dP_B_liv,
        "dP_K_liv": dP_K_liv,
        "dP_tot_liv": dP_tot_liv,
        "bond_momentum_fraction": float(bond_mom_frac),
        "P_A_pred_born": float(P_A_pred),
        "born_rel_err": float(born_rel_err),
        "closure_gain_without_PK": float(closure_gain_no_K),
        "closure_gain_with_PK": float(closure_gain_with_K),
        "closure_gain_frz_well_both_bodies": float(closure_gain_frz_both),
        "dP_A_frz_flat": float(dP_A_frz_flat),
        "max_dH_rel_liv": float(diag_liv[2]),
        "min_K_liv": float(diag_liv[3]),
        "passed": bool(passed),
    }


# =============================================================================
# 2. Pillar 2 Compact SU(2) Cavity Clocks, Nonlinear S^3 Clock & Operational Wave Speed
# =============================================================================

def build_compact_cavity_eigenvector(L: int) -> dict[str, Any]:
    """Build CB-006B's exact 11^3-in-L^3 matched-barrier compact cavity clocks A & B."""
    sub = 11
    sc = sub // 2
    sx = np.arange(sub) - sc
    SX, SY, SZ = np.meshgrid(sx, sx, sx, indexing="ij")
    mu2_sub = np.full((sub, sub, sub), P2_MU_A[1], dtype=np.float64)
    mu2_sub[sc, sc, sc] = P2_MU_A[0]

    def matvec_sub(v: np.ndarray) -> np.ndarray:
        a = v.reshape((sub, sub, sub))
        lap = (
            6.0 * a
            - np.roll(a, -1, 0) - np.roll(a, 1, 0)
            - np.roll(a, -1, 1) - np.roll(a, 1, 1)
            - np.roll(a, -1, 2) - np.roll(a, 1, 2)
        )
        return (lap + mu2_sub * a).ravel()

    op = LinearOperator((sub ** 3, sub ** 3), matvec=matvec_sub, dtype=np.float64)
    v0 = np.exp(-0.5 * (SX ** 2 + SY ** 2 + SZ ** 2)).ravel()
    evals, evecs = eigsh(op, k=1, which="SA", v0=v0, tol=1e-13)
    lam_A = float(evals[0])
    v_sub = evecs[:, 0].reshape((sub, sub, sub))
    if v_sub[sc, sc, sc] < 0.0:
        v_sub = -v_sub
    v_sub /= np.linalg.norm(v_sub)

    center_weight = float(v_sub[sc, sc, sc] ** 2)
    lap_v = (
        6.0 * v_sub
        - np.roll(v_sub, -1, 0) - np.roll(v_sub, 1, 0)
        - np.roll(v_sub, -1, 1) - np.roll(v_sub, 1, 1)
        - np.roll(v_sub, -1, 2) - np.roll(v_sub, 1, 2)
    )
    kin_E = float(np.sum(v_sub * lap_v))
    lam_B = lam_A + (P2_MU_B[0] - P2_MU_A[0])
    f_A = kin_E / lam_A
    f_B = kin_E / lam_B
    return {
        "v_sub": v_sub,
        "lam_A": lam_A,
        "lam_B": lam_B,
        "f_A": float(f_A),
        "f_B": float(f_B),
        "center_weight": center_weight,
        "exact_dual_split": float((1.0 + f_A) / (1.0 + f_B)),
        "exact_frz_inertia_split": float(f_A / f_B),
        "N": L * L * L,
    }


def place_cavity_fields(L: int, v_sub: np.ndarray, y_center: int, mu_in: float, mu_out: float) -> tuple[np.ndarray, np.ndarray, int]:
    phi0 = np.zeros((L, L, L), dtype=np.float64)
    mu2 = np.full((L, L, L), mu_out, dtype=np.float64)
    mu2[0, y_center % L, 0] = mu_in
    sub = v_sub.shape[0]
    sc = sub // 2
    for ix in range(sub):
        gx = (ix - sc) % L
        for iy in range(sub):
            gy = (y_center + iy - sc) % L
            for iz in range(sub):
                gz = (iz - sc) % L
                phi0[gx, gy, gz] = v_sub[ix, iy, iz]
    center_idx = (0 * L + (y_center % L)) * L + 0
    return np.ascontiguousarray(phi0.ravel()), np.ascontiguousarray(mu2.ravel()), center_idx


def site_avg_stiffness(s3: np.ndarray, L: int) -> np.ndarray:
    s = s3.reshape((L, L, L, 3))
    s_site = (
        s[..., 0] + np.roll(s[..., 0], 1, axis=0)
        + s[..., 1] + np.roll(s[..., 1], 1, axis=1)
        + s[..., 2] + np.roll(s[..., 2], 1, axis=2)
    ) / 6.0
    return np.ascontiguousarray(s_site.ravel(), dtype=np.float64)


def solve_yukawa_ruler_slope(s3: np.ndarray, L: int, y_probe: int, kappa: float = P2_YUK_KAPPA) -> tuple[float, float]:
    """Solve 3D planar Yukawa equation (-div(s grad G) + kappa^2 G = delta(y - y_probe)) via CG."""
    s = s3.reshape((L, L, L, 3))
    sx, sy, sz = s[..., 0], s[..., 1], s[..., 2]
    sxm, sym, szm = np.roll(sx, 1, axis=0), np.roll(sy, 1, axis=1), np.roll(sz, 1, axis=2)
    N = L * L * L
    k2 = kappa * kappa

    def matvec(v: np.ndarray) -> np.ndarray:
        a = v.reshape((L, L, L))
        out = (
            sx * (a - np.roll(a, -1, 0)) + sxm * (a - np.roll(a, 1, 0))
            + sy * (a - np.roll(a, -1, 1)) + sym * (a - np.roll(a, 1, 1))
            + sz * (a - np.roll(a, -1, 2)) + szm * (a - np.roll(a, 1, 2))
            + k2 * a
        )
        return out.ravel()

    rhs = np.zeros((L, L, L), dtype=np.float64)
    rhs[:, y_probe % L, :] = 1.0 / (L * L)
    rhs_f = rhs.ravel()
    op = LinearOperator((N, N), matvec=matvec, dtype=np.float64)
    sol, info = cg(op, rhs_f, rtol=1e-13, atol=1e-15, maxiter=2000)
    assert info == 0, f"Yukawa CG failed with info={info}"
    res = float(np.linalg.norm(matvec(sol) - rhs_f) / np.linalg.norm(rhs_f))
    G_y = np.mean(sol.reshape((L, L, L)), axis=(0, 2))
    g0 = float(G_y[y_probe % L])
    gp = float(0.5 * (G_y[(y_probe + 1) % L] + G_y[(y_probe - 1) % L]))
    ratio = g0 / gp
    mu_loc = float(
        brentq(
            lambda m: math.cosh(m * L / 2.0) / math.cosh(m * (L / 2.0 - 1.0)) - ratio,
            1e-6, 5.0, xtol=1e-13,
        )
    )
    return 1.0 / (2.0 * math.sinh(0.5 * mu_loc)), res


def measure_operational_wave_speed(
    lib: ctypes.CDLL, s3_c: np.ndarray, Z_arr: np.ndarray, L: int, y_probe: int
) -> tuple[float, float]:
    """Measure operational coordinate wave speed c_prop(y_probe) via real-time symplectic Verlet
    averaged over both (cos, sin) x-quadratures (shifts 0 and L//4 -> exact uniform planar average).
    ZERO algebraic sqrt(s*Z) substitution!
    """
    dptr = ctypes.POINTER(ctypes.c_double)
    s4 = s3_c.reshape((L, L, L, 3))
    Z3 = Z_arr.reshape((L, L, L))
    cs = []
    max_dh = 0.0
    for sh in (0, L // 4):
        s_sh = np.ascontiguousarray(np.roll(s4, sh, axis=0).ravel(), dtype=np.float64)
        Z_sh = np.ascontiguousarray(np.roll(Z3, sh, axis=0).ravel(), dtype=np.float64)
        out = np.zeros(4, dtype=np.float64)
        lib.p2_planar_wave_speed_verlet(
            L, s_sh.ctypes.data_as(dptr), Z_sh.ctypes.data_as(dptr),
            y_probe, 0.04, 8000, out.ctypes.data_as(dptr),
        )
        cs.append(float(out[0]))
        max_dh = max(max_dh, float(out[3]))
    return math.sqrt(cs[0] * cs[1]), max_dh


def measure_p2_clocks_and_ruler(
    lib: ctypes.CDLL, s3: np.ndarray, cav: dict[str, Any], L: int, y_near: int, y_far: int
) -> dict[str, float]:
    """Run Clocks 1A/1B (living & lapse), Nonlinear S^3 Clock 2, Yukawa Ruler, and Operational Wave Speed."""
    dptr = ctypes.POINTER(ctypes.c_double)
    s3_c = np.ascontiguousarray(s3, dtype=np.float64)
    Z_liv = site_avg_stiffness(s3_c, L)
    Z_lap = np.ascontiguousarray(np.ones(L ** 3, dtype=np.float64))
    v_sub = cav["v_sub"]

    dt_cav = 0.020
    n_cav = 2500
    max_Hdrift = 0.0
    omegas: dict[str, float] = {}
    for pos_name, ypos in [("near", y_near), ("far", y_far)]:
        for cname, (mu_in, mu_out) in [("A", P2_MU_A), ("B", P2_MU_B)]:
            phi0, mu2, cidx = place_cavity_fields(L, v_sub, ypos, mu_in, mu_out)
            for mname, Z_arr in [("liv", Z_liv), ("lap", Z_lap)]:
                out = np.zeros(4, dtype=np.float64)
                lib.p2_compact_cavity_verlet(
                    L, s3_c.ctypes.data_as(dptr), Z_arr.ctypes.data_as(dptr),
                    mu2.ctypes.data_as(dptr), phi0.ctypes.data_as(dptr),
                    cidx, dt_cav, n_cav, out.ctypes.data_as(dptr),
                )
                omegas[f"{pos_name}_{cname}_{mname}"] = float(out[0])
                max_Hdrift = max(max_Hdrift, float(out[2]))

    dwA_liv = (omegas["near_A_liv"] - omegas["far_A_liv"]) / omegas["far_A_liv"]
    dwB_liv = (omegas["near_B_liv"] - omegas["far_B_liv"]) / omegas["far_B_liv"]
    dwA_lap = (omegas["near_A_lap"] - omegas["far_A_lap"]) / omegas["far_A_lap"]
    dwB_lap = (omegas["near_B_lap"] - omegas["far_B_lap"]) / omegas["far_B_lap"]
    split_dual = dwA_liv / dwB_liv if abs(dwB_liv) > 1e-12 else 0.0
    split_lapse = dwA_lap / dwB_lap if abs(dwB_lap) > 1e-12 else 0.0

    # Pure rest-mass log-redshift extracted from Clocks A & B (eliminating kinetic fraction f!)
    f_A, f_B = cav["f_A"], cav["f_B"]
    dln_w_rest_cav_liv = (
        f_A * math.log(omegas["near_B_liv"] / omegas["far_B_liv"])
        - f_B * math.log(omegas["near_A_liv"] / omegas["far_A_liv"])
    ) / (f_A - f_B)

    # Independent Nonlinear S^3 Geodesic Clock (Clock 2) at site s_near vs s_far
    idx_near = (0 * L + y_near) * L + 0
    idx_far = (0 * L + y_far) * L + 0
    s_near = float(Z_liv[idx_near])
    s_far = float(Z_liv[idx_far])

    dt_g = 0.004
    n_g = 5000
    out_gn, out_gf, out_glap = np.zeros(4), np.zeros(4), np.zeros(4)
    lib.p2_nonlinear_s3_geodesic_clock(s_near, P2_MU_C_SQ, P2_THETA0, dt_g, n_g, out_gn.ctypes.data_as(dptr))
    lib.p2_nonlinear_s3_geodesic_clock(s_far, P2_MU_C_SQ, P2_THETA0, dt_g, n_g, out_gf.ctypes.data_as(dptr))
    lib.p2_nonlinear_s3_geodesic_clock(1.0, P2_MU_C_SQ, P2_THETA0, dt_g, n_g, out_glap.ctypes.data_as(dptr))

    w2_near_liv, w2_far_liv, w2_lapse = float(out_gn[0]), float(out_gf[0]), float(out_glap[0])
    dln_w_geod_liv = math.log(w2_near_liv / w2_far_liv)
    clock_ratio_12 = dln_w_rest_cav_liv / dln_w_geod_liv if abs(dln_w_geod_liv) > 1e-12 else 1.0
    direct_tick_ratio_12 = math.exp(dln_w_rest_cav_liv) / (w2_near_liv / w2_far_liv)

    # Operational Yukawa ruler + Operational real-time Verlet wave speeds (living Z=s AND frozen Z=1!)
    s_3d = s3_c.reshape((L, L, L, 3))
    s_plane_near = float(np.mean(s_3d[:, y_near, :, 1]))
    s_plane_far = float(np.mean(s_3d[:, y_far, :, 1]))
    Z_plane_near = float(np.mean(Z_liv.reshape((L, L, L))[:, y_near, :]))
    Z_plane_far = float(np.mean(Z_liv.reshape((L, L, L))[:, y_far, :]))

    ell_near, cg_res_n = solve_yukawa_ruler_slope(s3_c, L, y_near)
    ell_far, cg_res_f = solve_yukawa_ruler_slope(s3_c, L, y_far)
    out_pn, out_pf = np.zeros(4), np.zeros(4)
    lib.p2_nonlinear_s3_geodesic_clock(Z_plane_near, P2_MU_C_SQ, P2_THETA0, dt_g, n_g, out_pn.ctypes.data_as(dptr))
    lib.p2_nonlinear_s3_geodesic_clock(Z_plane_far, P2_MU_C_SQ, P2_THETA0, dt_g, n_g, out_pf.ctypes.data_as(dptr))

    c_prop_nl, dh_w1 = measure_operational_wave_speed(lib, s3_c, Z_liv, L, y_near)
    c_prop_fl, dh_w2 = measure_operational_wave_speed(lib, s3_c, Z_liv, L, y_far)
    c_prop_np, dh_w3 = measure_operational_wave_speed(lib, s3_c, Z_lap, L, y_near)
    c_prop_fp, dh_w4 = measure_operational_wave_speed(lib, s3_c, Z_lap, L, y_far)
    max_wave_Hdrift = max(dh_w1, dh_w2, dh_w3, dh_w4)

    c_coord_ratio_liv = c_prop_nl / c_prop_fl
    c_coord_ratio_lap = c_prop_np / c_prop_fp
    ruler_ratio = ell_near / ell_far
    clock_ratio_liv = float(out_pn[0] / out_pf[0])
    clock_ratio_lap = 1.0  # frozen-inertia clock has Z === 1 -> zero gravitational redshift!

    # Consistent local speed-of-light closure using EACH model's own operational wave speed!
    c_local_liv = c_coord_ratio_liv / (ruler_ratio * clock_ratio_liv)
    c_local_lap = c_coord_ratio_lap / (ruler_ratio * clock_ratio_lap)
    # Operational GR dual-metric coordinate-light-slowing doubling: ln(c_liv_ratio)/ln(c_lap_ratio) -> 2.000!
    ln_lap = math.log(c_coord_ratio_lap)
    light_slowing_ratio = (math.log(c_coord_ratio_liv) / ln_lap) if abs(ln_lap) > 1e-12 else 0.0

    return {
        "s_near": s_near,
        "s_far": s_far,
        "s_plane_near": s_plane_near,
        "s_plane_far": s_plane_far,
        "split_dual": float(split_dual),
        "split_lapse": float(split_lapse),
        "dln_w_rest_cav_liv": float(dln_w_rest_cav_liv),
        "dln_w_geod_liv": float(dln_w_geod_liv),
        "clock_ratio_12": float(clock_ratio_12),
        "direct_tick_ratio_12": float(direct_tick_ratio_12),
        "w2_near_liv": w2_near_liv,
        "w2_far_liv": w2_far_liv,
        "w2_lapse": w2_lapse,
        "ell_near": float(ell_near),
        "ell_far": float(ell_far),
        "c_prop_ratio_liv": float(c_coord_ratio_liv),
        "c_prop_ratio_lap": float(c_coord_ratio_lap),
        "light_slowing_ratio": float(light_slowing_ratio),
        "c_local_liv": float(c_local_liv),
        "c_local_lap": float(c_local_lap),
        "max_cav_Hdrift": float(max_Hdrift),
        "max_wave_Hdrift": float(max_wave_Hdrift),
        "max_geod_dH": float(max(out_gn[2], out_gf[2], out_glap[2], out_pn[2], out_pf[2])),
        "max_geod_nerr": float(max(out_gn[3], out_gf[3], out_glap[3], out_pn[3], out_pf[3])),
        "max_cg_res": float(max(cg_res_n, cg_res_f)),
    }


def make_su2_bowl_source_dirmajor(L: int, amp: float = P2_BOWL_AMP, rad: float = P2_BOWL_RAD) -> np.ndarray:
    """Smooth localized Gaussian thermal source at (0, 0, 0) in exact direction-major (3, L, L, L)
    layout matching `su2_engine.run_su2_living_bowl` (`g3_dm[d * N + i]`)."""
    xs = np.arange(L)
    dx = ((xs + L // 2) % L) - L // 2
    DX, DY, DZ = np.meshgrid(dx, dx, dx, indexing="ij")
    r2_site = DX * DX + DY * DY + DZ * DZ
    g3_dm = np.zeros((3, L, L, L), dtype=np.float64)
    for d in range(3):
        r2_nbr = np.roll(r2_site, -1, axis=d)
        r2_mid = 0.5 * (r2_site + r2_nbr)
        g3_dm[d] = amp * np.exp(-0.5 * r2_mid / (rad * rad))
    return np.ascontiguousarray(g3_dm.ravel(), dtype=np.float64)


# =============================================================================
# 3. Pillar 3 Non-Circular 5D Curved-Base Slab Engine (EP, P2-Canonical & Bare)
# =============================================================================

CH4_EP = ["ep_hk_bos", "ep_hk_lichn", "ep_pv_bos", "ep_pv_lichn"]
CH4_P2 = ["p2_hk_bos", "p2_hk_lichn", "p2_pv_bos", "p2_pv_lichn"]
CH4_BARE = ["bare_hk_bos", "bare_hk_lichn", "bare_pv_bos", "bare_pv_lichn"]


class Slab5DProbe:
    """Exact quadrature-matched localized 5D curved-base curvature probe (zero alpha(K) formula!).

    Supports all three explicit 5D field-measure / vertical-coupling normalizations:
      - `norm_mode = "ep"`: EP physical-clock normalization (M = K * Om^4; 4D = -Delta_g,
        5D vertical = K_perp / sqrt(K_s K_{s+1}), mass = +m^2).
      - `norm_mode = "p2_can"`: Pillar-2 canonical Hamiltonian normalization derived from
        H_{5D}^{P2} in physical clock & Yukawa ruler units (4D = -Delta_g, 5D vertical =
        K_perp (-Delta_5) unrescaled, mass = +m^2).
      - `norm_mode = "bare"`: Non-EP fixed bare-coordinate comparator (D4, M = Om^4;
        4D = K(-Delta_g), 5D vertical = K_perp(-Delta_5), mass = +m^2).

    Both Boson (xi = 0, +1/2 loop) and Lichnerowicz-squared Dirac curvature proxy
    (xi = 1/4, -2 loop; omits lattice spin-connection and domain-wall Wilson-Dirac transport)
    are evaluated under BOTH Heat-Kernel (tau_UV = 1.5) and UV-finite Pauli-Villars!
    """

    def __init__(self, Lx: int, Np: int, L5: int, amp: float = P3_AMP_CURV):
        self.Lx = Lx
        self.Np = Np
        self.L5 = L5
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
        self.kp_cnt = kp_cnt.astype(np.float64) / float(Np ** 3)

        dx = ((self.x + Lx // 2) % Lx) - Lx // 2
        width = P3_WIDTH_CURV * (Lx / float(P3_LX_DEF))
        E_env = amp * np.exp(-0.5 * (dx / width) ** 2)
        p_fast = 2.0 * math.pi * max(2, int(round(P3_PFAST_MODE * Lx / float(P3_LX_DEF)))) / Lx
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

    def _eval_zero_mass_eigs(
        self, geom_key: str, Kw_x: np.ndarray, xi: float, norm_mode: str = "ep"
    ) -> np.ndarray:
        """Vectorized assembly & exact eigenvalues of the m^2 = 0 5D operator (n_kp, N5)."""
        Om, R, _, _ = self.geoms[geom_key]
        Lx, L5 = self.Lx, self.L5
        N5 = Lx * L5
        Ks = np.full((Lx, L5), K7_CANON, dtype=np.float64)
        Ks[:, 0] = Kw_x
        if L5 > 1:
            Ks[:, L5 - 1] = Kw_x

        if norm_mode == "ep":
            norm_k = Ks
            horiz_k = 0.5 * (Ks + np.roll(Ks, -1, axis=0))
            dk = np.broadcast_to((1.0 / (Om ** 2))[:, None], (Lx, L5)).ravel()
            curv_k = Ks
        elif norm_mode == "p2_can":
            norm_k = np.ones_like(Ks)
            horiz_k = np.ones_like(Ks)
            dk = np.broadcast_to((1.0 / (Om ** 2))[:, None], (Lx, L5)).ravel()
            curv_k = np.ones_like(Ks)
        elif norm_mode == "bare":
            norm_k = np.ones_like(Ks)
            horiz_k = 0.5 * (Ks + np.roll(Ks, -1, axis=0))
            dk = (Ks / (Om[:, None] ** 2)).ravel()
            curv_k = Ks
        else:
            raise ValueError(f"Unknown norm_mode={norm_mode}")

        inv2 = (1.0 / (np.sqrt(norm_k) * (Om[:, None] ** 2))).ravel()
        A0 = np.zeros((N5, N5), dtype=np.float64)
        ix = np.arange(Lx)
        ip = (ix + 1) % Lx
        s_idx = np.arange(L5)
        u_grid = (ix[:, None] * L5 + s_idx[None, :]).ravel()
        v_grid = (ip[:, None] * L5 + s_idx[None, :]).ravel()

        wh = (horiz_k * (Om * np.roll(Om, -1))[:, None]).ravel()
        np.add.at(A0, (u_grid, u_grid), wh)
        np.add.at(A0, (v_grid, v_grid), wh)
        A0[u_grid, v_grid] -= wh
        A0[v_grid, u_grid] -= wh

        if L5 > 1:
            s_v = np.arange(L5 - 1)
            uv = (ix[:, None] * L5 + s_v[None, :]).ravel()
            vv = (ix[:, None] * L5 + (s_v[None, :] + 1)).ravel()
            kv = 0.5 * (Ks[:, :-1] + Ks[:, 1:])
            wv = (kv * (Om[:, None] ** 4)).ravel()
            np.add.at(A0, (uv, uv), wv)
            np.add.at(A0, (vv, vv), wv)
            A0[uv, vv] -= wv
            A0[vv, uv] -= wv

        if xi != 0.0:
            curv_diag = (curv_k * xi * (R * (Om ** 4))[:, None]).ravel()
            A0[np.arange(N5), np.arange(N5)] += curv_diag

        B0 = A0 * inv2[:, None] * inv2[None, :]
        M_batch = B0[None, :, :] + self.kp_u[:, None, None] * np.diag(dk)[None, :, :]
        return np.linalg.eigvalsh(M_batch)

    def _hk_and_pv_from_xi(
        self, Kw_x: np.ndarray, xi: float, m2_light: float, stat_sign: float, norm_mode: str = "ep"
    ) -> tuple[float, float]:
        M1 = P3_PV_M1
        M2 = 2.0 * M1 - m2_light
        hk_map: dict[str, float] = {}
        pv_map: dict[str, float] = {}
        for gk in ("fc_p", "fc_m", "fs_p", "fs_m", "sl_p", "sl_m"):
            ev0 = self._eval_zero_mass_eigs(gk, Kw_x, xi, norm_mode=norm_mode)
            ev_l = ev0 + m2_light
            ev_1 = ev0 + M1
            ev_2 = ev0 + M2
            hk_vals = (-stat_sign) * np.sum(exp1(P3_TAU_UV * ev_l), axis=1)
            pv_vals = stat_sign * np.sum(np.log(ev_l) - 2.0 * np.log(ev_1) + np.log(ev_2), axis=1)
            hk_map[gk] = float(np.dot(self.kp_cnt, hk_vals))
            pv_map[gk] = float(np.dot(self.kp_cnt, pv_vals))

        def combine(m: dict[str, float]) -> float:
            g_fc = 0.5 * (m["fc_p"] + m["fc_m"])
            g_fs = 0.5 * (m["fs_p"] + m["fs_m"])
            g_sl = 0.5 * (m["sl_p"] + m["sl_m"])
            return -(0.5 * (g_fc + g_fs) - g_sl) / self.d_intR

        return combine(hk_map), combine(pv_map)

    def eval_four_channels(self, Kw_x: np.ndarray, norm_mode: str) -> dict[str, float]:
        hk_b, pv_b = self._hk_and_pv_from_xi(Kw_x, 0.0, P3_M2_BOS, +0.5, norm_mode=norm_mode)
        hk_l, pv_l = self._hk_and_pv_from_xi(Kw_x, 0.25, P3_M2_LICHN, -2.0, norm_mode=norm_mode)
        pfx = {"ep": "ep", "p2_can": "p2", "bare": "bare"}[norm_mode]
        return {
            f"{pfx}_hk_bos": hk_b,
            f"{pfx}_hk_lichn": hk_l,
            f"{pfx}_pv_bos": pv_b,
            f"{pfx}_pv_lichn": pv_l,
        }

    def eval_ep_and_p2(self, Kw_x: np.ndarray) -> dict[str, float]:
        out = self.eval_four_channels(Kw_x, "ep")
        out.update(self.eval_four_channels(Kw_x, "p2_can"))
        return out

    def eval_conformal_ratios(self, Kw_x: np.ndarray, norm_mode: str) -> dict[str, float]:
        hk_b, pv_b = self._hk_and_pv_from_xi(Kw_x, 0.0, P3_M2_BOS, +0.5, norm_mode=norm_mode)
        hk_c, pv_c = self._hk_and_pv_from_xi(Kw_x, 1.0 / 6.0, P3_M2_CONF, +0.5, norm_mode=norm_mode)
        return {
            "hk_ratio": float(hk_c / hk_b),
            "pv_ratio": float(pv_c / pv_b),
            "F_bos_hk": float(hk_b),
            "F_conf_hk": float(hk_c),
        }


def solve_5d_wall_clr_eq(c_x: np.ndarray) -> np.ndarray:
    """Exact static living equilibrium K_wall(x) solving c(x)*R_0(K) - 2*K/5 = 0."""
    return np.array(
        [brentq(lambda k: float(cv) * R0_u1(k) - 0.4 * k, 0.5, 2.5, xtol=1e-13) for cv in c_x],
        dtype=np.float64,
    )


def calc_5d_living_source_energy(K_wall: np.ndarray, c_wall: np.ndarray) -> float:
    """Exact total 5D-slab living source energy E_src = 2 * sum_x K_wall(x) * (1 - c_wall(x))
    across both symmetric boundary walls s in {0, L5-1} (interior bulk has c_bulk === 1)."""
    return float(2.0 * np.sum(K_wall * (1.0 - c_wall)))


def evolve_5d_wall_clr_harmonic(
    Phi_x: np.ndarray, eps: float, omega: float, eta: float = P3_ETA_5D,
    n_trans_cycles: int = 10, n_meas_cycles: int = 1, n_samp_per_cycle: int = 8,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """RK4 evolution of living 5D-wall CliffordCLR (bulk fixed at living K7_CANON equilibrium)."""
    Lx = len(Phi_x)
    K = np.full(Lx, K5_CANON, dtype=np.float64)
    period = 2.0 * math.pi / omega
    n_sub = 8
    dt = period / (n_samp_per_cycle * n_sub)
    tot_samples = (n_trans_cycles + n_meas_cycles) * n_samp_per_cycle

    def c_of_t(t_val: float) -> np.ndarray:
        env = math.sqrt(max(0.0, 0.5 * (1.0 + math.cos(omega * t_val))))
        return np.cos(math.sqrt(2.0 * eps) * Phi_x * env)

    def rhs(k_arr: np.ndarray, c_arr: np.ndarray) -> np.ndarray:
        return eta * (c_arr * (i1e(k_arr) / i0e(k_arr)) - 0.4 * k_arr)

    n_keep = n_meas_cycles * n_samp_per_cycle
    ts_out = np.empty(n_keep, dtype=np.float64)
    K_out = np.empty((n_keep, Lx), dtype=np.float64)
    c_out = np.empty((n_keep, Lx), dtype=np.float64)
    t = 0.0
    ki = 0
    for si in range(tot_samples):
        if si >= n_trans_cycles * n_samp_per_cycle:
            ts_out[ki] = t
            K_out[ki] = K.copy()
            c_out[ki] = c_of_t(t)
            ki += 1
        for _ in range(n_sub):
            c1 = c_of_t(t)
            c2 = c_of_t(t + 0.5 * dt)
            c4 = c_of_t(t + dt)
            k1 = rhs(K, c1)
            k2 = rhs(K + 0.5 * dt * k1, c2)
            k3 = rhs(K + 0.5 * dt * k2, c2)
            k4 = rhs(K + dt * k3, c4)
            K = K + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
            t += dt
    return ts_out, K_out, c_out


def build_p3_coherent_drive(Lx: int) -> np.ndarray:
    x = np.arange(Lx, dtype=np.float64)
    return sum(np.cos(2.0 * math.pi * m * x / Lx) for m in range(1, P3_M_MODES + 1)) / math.sqrt(P3_M_MODES)


def run_d3_d4_p3_deterministic() -> dict[str, Any]:
    """D3 & D4: Non-circular 5D curvature-response deterministic controls across EP-normalized,
    Pillar-2 canonical Hamiltonian, and Bare-coordinate normalizations."""
    probe = Slab5DProbe(P3_LX_DEF, P3_NP_DEF, P3_L5_DEF)
    K5_arr = np.full(P3_LX_DEF, K5_CANON, dtype=np.float64)

    # 1. 4D Conformal Weyl diagnostic (xi = 1/6 vs xi = 0) across BOTH EP & P2-canonical, HK & PV!
    conf_ep_def = probe.eval_conformal_ratios(K5_arr, "ep")
    conf_p2_def = probe.eval_conformal_ratios(K5_arr, "p2_can")

    # 2. Genuine Uniform Global Phase Shift null: actually construct theta_i = alpha_0 != 0
    #    and compute c_e = cos(theta_{i+1} - theta_i) from site differences!
    F_base_8 = probe.eval_ep_and_p2(K5_arr)
    unif_dK_err = 0.0
    unif_dF_err = 0.0
    for alpha_0 in (1.23456789, -2.71828183):
        theta_unif = np.full(P3_LX_DEF, alpha_0, dtype=np.float64)
        c_unif = np.cos(np.roll(theta_unif, -1) - theta_unif)
        K_unif = solve_5d_wall_clr_eq(c_unif)
        F_unif_8 = probe.eval_ep_and_p2(K_unif * c_unif)
        unif_dK_err = max(unif_dK_err, float(np.max(np.abs(K_unif - K5_CANON))))
        unif_dF_err = max(unif_dF_err, float(max(abs(F_unif_8[k] - F_base_8[k]) for k in F_base_8)))

    # 3. Exact uniform dF/dK at K5 for spatial-vs-uniform consistency verification
    h = 1e-3
    F_p = probe.eval_ep_and_p2(np.full(P3_LX_DEF, K5_CANON + h))
    F_m = probe.eval_ep_and_p2(np.full(P3_LX_DEF, K5_CANON - h))
    unif_slopes = {k: (F_p[k] - F_m[k]) / (2.0 * h) for k in F_base_8}
    unif_log_slopes = {k: unif_slopes[k] / F_base_8[k] for k in F_base_8}

    # 4. Coherent spatially resolved static (Omega = 0) baseline + frozen-K subtraction + LIVING E_src!
    Phi_coh = build_p3_coherent_drive(P3_LX_DEF)
    c_coh = np.cos(math.sqrt(2.0 * P3_EPS_DEF) * Phi_coh)
    K_coh = solve_5d_wall_clr_eq(c_coh)
    E_src_coh_living = calc_5d_living_source_energy(K_coh, c_coh)
    E_src_coh_frozen = float(2.0 * np.sum(K5_CANON * (1.0 - c_coh)))
    dK_eff_coh = float(np.sum(probe.w_R * (K_coh - K5_CANON)))
    F_coh_liv = probe.eval_ep_and_p2(K_coh * c_coh)
    F_coh_frz = probe.eval_ep_and_p2(K5_CANON * c_coh)
    dF_coh_liv_only = {k: F_coh_liv[k] - F_coh_frz[k] for k in F_base_8}
    spatial_slopes_dc = {k: dF_coh_liv_only[k] / dK_eff_coh for k in F_base_8}
    spatial_over_unif = {k: spatial_slopes_dc[k] / unif_slopes[k] for k in F_base_8}

    # 5. Quasi-static complex lock-in response S(Omega) across Omega + dynamic living E_src tracking!
    omega_list = [0.2, 0.5, 1.0]
    omega_sweep: dict[str, Any] = {
        "0.0": {
            "channels": {k: {"re": spatial_slopes_dc[k], "im": 0.0, "dK_lag_rad": 0.0} for k in F_base_8},
            "E_src_living_min": E_src_coh_living,
            "E_src_living_max": E_src_coh_living,
            "E_src_living_mean": E_src_coh_living,
        }
    }
    for om in omega_list:
        ts, K_hist, c_hist = evolve_5d_wall_clr_harmonic(Phi_coh, P3_EPS_DEF, om)
        e_wt = np.exp(-1j * om * ts)
        dK_eff_t = np.array([float(np.sum(probe.w_R * (K_hist[i] - K5_CANON))) for i in range(len(ts))])
        dc_eff_t = np.array([float(np.sum(probe.w_R * (c_hist[i] - 1.0))) for i in range(len(ts))])
        E_liv_t = np.array([calc_5d_living_source_energy(K_hist[i], c_hist[i]) for i in range(len(ts))])
        dK_ph = complex(2.0 * np.mean(dK_eff_t * e_wt))
        dc_ph = complex(2.0 * np.mean(dc_eff_t * e_wt))
        lag_rad = float(np.angle(dK_ph / dc_ph))

        dF_hist = {k: np.empty(len(ts), dtype=np.float64) for k in F_base_8}
        for i in range(len(ts)):
            fl = probe.eval_ep_and_p2(K_hist[i] * c_hist[i])
            ff = probe.eval_ep_and_p2(K5_CANON * c_hist[i])
            for k in F_base_8:
                dF_hist[k][i] = fl[k] - ff[k]
        ch_entry: dict[str, Any] = {}
        for k in F_base_8:
            dF_ph = complex(2.0 * np.mean(dF_hist[k] * e_wt))
            S_om = dF_ph / dK_ph
            ch_entry[k] = {"re": float(S_om.real), "im": float(S_om.imag), "dK_lag_rad": lag_rad}
        omega_sweep[f"{om:.1f}"] = {
            "channels": ch_entry,
            "E_src_living_min": float(np.min(E_liv_t)),
            "E_src_living_max": float(np.max(E_liv_t)),
            "E_src_living_mean": float(np.mean(E_liv_t)),
        }

    # 6. Zero-drive linearity convergence (eps -> 0: {0.002, 0.001, 0.0005, 0.00025})
    eps_ladder = [0.002, 0.001, 0.0005, 0.00025]
    eps_rows: dict[str, dict[str, float]] = {}
    for ep in eps_ladder:
        c_e = np.cos(math.sqrt(2.0 * ep) * Phi_coh)
        K_e = solve_5d_wall_clr_eq(c_e)
        dKe = float(np.sum(probe.w_R * (K_e - K5_CANON)))
        fl = probe.eval_ep_and_p2(K_e * c_e)
        ff = probe.eval_ep_and_p2(K5_CANON * c_e)
        eps_rows[f"{ep:.5f}"] = {k: float((fl[k] - ff[k]) / dKe) for k in F_base_8}
    eps_max_rel_spread = max(
        abs(eps_rows["0.00200"][k] - eps_rows["0.00025"][k]) / abs(eps_rows["0.00025"][k])
        for k in F_base_8
    )

    # 7. Volume & 5D-thickness scaling + conformal Weyl diagnostic reported transparently on every volume!
    vol_configs = [(16, 8, 4), (24, 8, 6), (32, 10, 8)]
    vol_rows: dict[str, dict[str, float]] = {}
    vol_conformal: dict[str, dict[str, Any]] = {}
    for lx_v, np_v, l5_v in vol_configs:
        vkey = f"{lx_v}x{np_v}x{l5_v}"
        pr_v = Slab5DProbe(lx_v, np_v, l5_v)
        Phi_v = build_p3_coherent_drive(lx_v)
        c_v = np.cos(math.sqrt(2.0 * P3_EPS_DEF) * Phi_v)
        K_v = solve_5d_wall_clr_eq(c_v)
        dKv = float(np.sum(pr_v.w_R * (K_v - K5_CANON)))
        fl = pr_v.eval_ep_and_p2(K_v * c_v)
        ff = pr_v.eval_ep_and_p2(K5_CANON * c_v)
        vol_rows[vkey] = {k: float((fl[k] - ff[k]) / dKv) for k in F_base_8}
        K5_v = np.full(lx_v, K5_CANON, dtype=np.float64)
        vol_conformal[vkey] = {
            "ep": pr_v.eval_conformal_ratios(K5_v, "ep"),
            "p2_can": pr_v.eval_conformal_ratios(K5_v, "p2_can"),
        }

    # 8. D4: Bare-coordinate comparator (M = Om^4) — now included in cross-normalization V3 agreement check!
    F_bare_liv = probe.eval_four_channels(K_coh * c_coh, "bare")
    F_bare_frz = probe.eval_four_channels(K5_CANON * c_coh, "bare")
    bare_slopes = {k: float((F_bare_liv[k] - F_bare_frz[k]) / dK_eff_coh) for k in CH4_BARE}

    # Check sign unanimity separately for EP, P2-canonical, Bare, and ALL THREE COMBINED!
    def collect_re(ch_list: list[str]) -> list[float]:
        vals: list[float] = []
        for om_d in omega_sweep.values():
            for k in ch_list:
                vals.append(om_d["channels"][k]["re"])
        for ep_d in eps_rows.values():
            for k in ch_list:
                vals.append(ep_d[k])
        for v_d in vol_rows.values():
            for k in ch_list:
                vals.append(v_d[k])
        return vals

    ep_vals = collect_re(CH4_EP)
    p2_vals = collect_re(CH4_P2)
    bare_vals = [bare_slopes[k] for k in CH4_BARE]

    ep_pos, ep_neg = all(v > 0.0 for v in ep_vals), all(v < 0.0 for v in ep_vals)
    p2_pos, p2_neg = all(v > 0.0 for v in p2_vals), all(v < 0.0 for v in p2_vals)
    bare_pos, bare_neg = all(v > 0.0 for v in bare_vals), all(v < 0.0 for v in bare_vals)

    all_norm_unanimous_pos = ep_pos and p2_pos and bare_pos
    all_norm_unanimous_neg = ep_neg and p2_neg and bare_neg
    normalization_sign_split = (ep_pos or ep_neg) and (p2_pos or p2_neg) and not (all_norm_unanimous_pos or all_norm_unanimous_neg)

    max_im_ratio = max(
        abs(om_d["channels"][k]["im"]) / (abs(om_d["channels"][k]["re"]) + 1e-30)
        for om_d in omega_sweep.values()
        for k in F_base_8
    )
    spatial_unif_ok = all(0.85 <= spatial_over_unif[k] <= 1.15 for k in F_base_8)

    return {
        "K5_canon": K5_CANON,
        "K7_canon": K7_CANON,
        "bridge_audit_ref": {
            "P_fixed": float(((1.0 - R0_u1(K5_CANON) ** 2) / (4.0 * K5_CANON)) * K5_CANON * (1.0 - R0_u1(K5_CANON) ** 2)),
            "D_track": float((1.0 - 3.0 * R0_u1(K5_CANON) ** 2) * dR0_u1(K5_CANON) / 4.0),
        },
        "quadrature_identity_err": probe.quadrature_identity_err,
        "conformal_default_ep": conf_ep_def,
        "conformal_default_p2_can": conf_p2_def,
        "conformal_by_volume": vol_conformal,
        "unif_phase_dK_err": unif_dK_err,
        "unif_phase_dF_err": unif_dF_err,
        "E_src_coh_living": E_src_coh_living,
        "E_src_coh_frozen": E_src_coh_frozen,
        "dK_eff_coh": dK_eff_coh,
        "F_base_8": F_base_8,
        "unif_slopes": unif_slopes,
        "unif_log_slopes": unif_log_slopes,
        "F_coh_liv": F_coh_liv,
        "F_coh_frz": F_coh_frz,
        "dF_coh_liv_only": dF_coh_liv_only,
        "spatial_slopes_dc": spatial_slopes_dc,
        "spatial_over_unif": spatial_over_unif,
        "spatial_unif_ok": bool(spatial_unif_ok),
        "omega_sweep_quasistatic": omega_sweep,
        "max_im_over_re_ratio": float(max_im_ratio),
        "eps_convergence": eps_rows,
        "eps_max_rel_spread": float(eps_max_rel_spread),
        "volume_scaling": vol_rows,
        "d4_bare_coordinate_slopes": bare_slopes,
        "ep_unanimous_positive": bool(ep_pos),
        "ep_unanimous_negative": bool(ep_neg),
        "p2_can_unanimous_positive": bool(p2_pos),
        "p2_can_unanimous_negative": bool(p2_neg),
        "bare_unanimous_positive": bool(bare_pos),
        "bare_unanimous_negative": bool(bare_neg),
        "d3_all_norm_unanimous_positive": bool(all_norm_unanimous_pos),
        "d3_all_norm_unanimous_negative": bool(all_norm_unanimous_neg),
        "d3_normalization_sign_split": bool(normalization_sign_split),
        "d3_each_norm_internally_consistent": bool((ep_pos or ep_neg) and (p2_pos or p2_neg) and (bare_pos or bare_neg) and max_im_ratio < 0.05),
    }


# =============================================================================
# 4. Deterministic Stage 99 (Fixed-Key Philox Controls) & Stochastic Block Worker
# =============================================================================

def run_stage_99(lib: ctypes.CDLL, meta_bind: dict[str, Any]) -> dict[str, Any]:
    t0 = time.perf_counter()
    p1_th = derive_p1_micro_theory()
    d1_eff = run_d1_eff_integrator_check(p1_th)
    d2_eff = run_d2_eff_recoil_closure(lib, p1_th)

    # Pillar 2 deterministic controls: compact cavity localization & exact uniform-shift control
    cav = build_compact_cavity_eigenvector(P2_L)
    s_flat = np.ones(3 * (P2_L ** 3), dtype=np.float64)
    s_unif = np.full(3 * (P2_L ** 3), 1.0 - 1e-3, dtype=np.float64)
    dptr = ctypes.POINTER(ctypes.c_double)
    v_sub = cav["v_sub"]
    u_om: dict[str, float] = {}
    u_Hdrift = 0.0
    for s_tag, s_arr, z_val in [("flat", s_flat, 1.0), ("unif", s_unif, 1.0 - 1e-3)]:
        Z_liv = np.ascontiguousarray(np.full(P2_L ** 3, z_val, dtype=np.float64))
        Z_lap = np.ascontiguousarray(np.ones(P2_L ** 3, dtype=np.float64))
        for cname, (mu_in, mu_out) in [("A", P2_MU_A), ("B", P2_MU_B)]:
            phi0, mu2, cidx = place_cavity_fields(P2_L, v_sub, P2_Y_FAR, mu_in, mu_out)
            for mname, Z_arr in [("liv", Z_liv), ("lap", Z_lap)]:
                out = np.zeros(4, dtype=np.float64)
                lib.p2_compact_cavity_verlet(
                    P2_L, s_arr.ctypes.data_as(dptr), Z_arr.ctypes.data_as(dptr),
                    mu2.ctypes.data_as(dptr), phi0.ctypes.data_as(dptr),
                    cidx, 0.020, 2500, out.ctypes.data_as(dptr),
                )
                u_om[f"{s_tag}_{cname}_{mname}"] = float(out[0])
                u_Hdrift = max(u_Hdrift, float(out[2]))
    unif_dual_split = (
        ((u_om["unif_A_liv"] - u_om["flat_A_liv"]) / u_om["flat_A_liv"])
        / ((u_om["unif_B_liv"] - u_om["flat_B_liv"]) / u_om["flat_B_liv"])
    )
    unif_lapse_split = (
        ((u_om["unif_A_lap"] - u_om["flat_A_lap"]) / u_om["flat_A_lap"])
        / ((u_om["unif_B_lap"] - u_om["flat_B_lap"]) / u_om["flat_B_lap"])
    )
    p2_frz_null = measure_p2_clocks_and_ruler(lib, s_flat, cav, P2_L, P2_Y_NEAR, P2_Y_FAR)

    # Pillar 1 fixed-key deterministic Philox controls (disjoint STAGE_DET = 99)
    k0_d, k1_d = mbe.make_cb13_philox_key(STAGE_DET, 0, 0)
    out_frz_k = np.zeros(10, dtype=np.float64)
    lib.p1_cubic_langevin_susceptibility(
        P1_LX, P1_LY, P1_LZ, p1_th["K_eq"], P1_M0_SQ, P1_T, P1_GAMMA_S, P1_ETA_CLR,
        4, 0.14, 0.015, 0.0, 200, 150, 300, 0.025, 2, k0_d, k1_d, 1, out_frz_k.ctypes.data_as(dptr),
    )
    unc_gammas = {}
    for nq in [P1_NQ_GRID[0], P1_NQ_GRID[-1]]:
        n_st = 400
        dt_r = 0.025
        amp = np.zeros(n_st + 1, dtype=np.float64)
        dg = np.zeros(3, dtype=np.float64)
        lib.p1_cubic_langevin_ringdown(
            P1_LX, P1_LY, P1_LZ, p1_th["K_eq"], P1_M0_SQ, P1_T, P1_GAMMA_S, P1_ETA_CLR,
            nq, 0.015, 250, 200, n_st, dt_r, 1, k0_d, k1_d, 2 + nq,
            amp.ctypes.data_as(dptr), dg.ctypes.data_as(dptr),
        )
        ts_r = np.arange(n_st + 1) * dt_r
        sl = slice(20, 260)
        y_log = np.log(amp[sl] / amp[20])
        t_rel = ts_r[sl] - ts_r[20]
        unc_gammas[str(nq)] = float(-np.dot(t_rel, y_log) / np.dot(t_rel, t_rel))
    gamma0_bare = float(p1_th["etaR"] * p1_th["Fp6"])
    unc_flat_err = abs(unc_gammas[str(P1_NQ_GRID[-1])] - unc_gammas[str(P1_NQ_GRID[0])]) / unc_gammas[str(P1_NQ_GRID[0])]
    unc_bare_err = max(abs(g - gamma0_bare) / gamma0_bare for g in unc_gammas.values())

    amp_fk = np.zeros(201, dtype=np.float64)
    dg_fk = np.zeros(3, dtype=np.float64)
    lib.p1_cubic_langevin_ringdown(
        P1_LX, P1_LY, P1_LZ, p1_th["K_eq"], P1_M0_SQ, P1_T, P1_GAMMA_S, P1_ETA_CLR,
        4, 0.015, 100, 50, 200, 0.025, 2, k0_d, k1_d, 99,
        amp_fk.ctypes.data_as(dptr), dg_fk.ctypes.data_as(dptr),
    )
    frz_ringdown_drift = float(np.max(np.abs(amp_fk - amp_fk[0])))

    # Nonlocal 2-body mediation null controls: uncoupled spins (ctrl_mode=1) & frozen-K (ctrl_mode=2)
    h3_med, ext_mask_med = build_p1_disjoint_mediation_geometry(P1_LX, P1_MED_EPS_B)
    h3_c = np.ascontiguousarray(h3_med.ravel(), dtype=np.float64)
    dK_med_unc = np.zeros(3 * P1_LX, dtype=np.float64)
    dK_med_frz = np.zeros(3 * P1_LX, dtype=np.float64)
    dg_mu, dg_mf = np.zeros(4), np.zeros(4)
    lib.p1_cubic_live_twobody_mediation(
        P1_LX, P1_LY, P1_LZ, p1_th["K_eq"], P1_M0_SQ, P1_T, P1_GAMMA_S, P1_ETA_CLR,
        h3_c.ctypes.data_as(dptr), 200, 400, 200, 0.04, 1, k0_d, k1_d, 111,
        dK_med_unc.ctypes.data_as(dptr), dg_mu.ctypes.data_as(dptr),
    )
    lib.p1_cubic_live_twobody_mediation(
        P1_LX, P1_LY, P1_LZ, p1_th["K_eq"], P1_M0_SQ, P1_T, P1_GAMMA_S, P1_ETA_CLR,
        h3_c.ctypes.data_as(dptr), 100, 100, 100, 0.04, 2, k0_d, k1_d, 112,
        dK_med_frz.ctypes.data_as(dptr), dg_mf.ctypes.data_as(dptr),
    )
    med_unc_ext_max = float(np.max(np.abs(dK_med_unc.reshape((P1_LX, 3))[ext_mask_med != 0.0])))
    med_frz_ext_max = float(np.max(np.abs(dK_med_frz.reshape((P1_LX, 3))[ext_mask_med != 0.0])))

    p3_det = run_d3_d4_p3_deterministic()

    return {
        "stage_id": STAGE_DET,
        "cache_binding": meta_bind,
        "elapsed_s": float(time.perf_counter() - t0),
        "p1_theory": p1_th,
        "d1_eff_integrator": d1_eff,
        "d2_eff_recoil_closure": d2_eff,
        "p1_det_controls": {
            "frz_K_max_dK_abs": float(out_frz_k[8]),
            "uncoupled_spin_gammas": unc_gammas,
            "gamma0_bare": gamma0_bare,
            "uncoupled_flat_rel_err": float(unc_flat_err),
            "uncoupled_bare_rel_err": float(unc_bare_err),
            "frz_ringdown_drift": frz_ringdown_drift,
            "med_uncoupled_ext_max_abs": med_unc_ext_max,
            "med_frozen_ext_max_abs": med_frz_ext_max,
        },
        "p2_det_controls": {
            "center_weight": cav["center_weight"],
            "lam_A": cav["lam_A"],
            "lam_B": cav["lam_B"],
            "f_A": cav["f_A"],
            "f_B": cav["f_B"],
            "exact_dual_split": cav["exact_dual_split"],
            "exact_frz_inertia_split": cav["exact_frz_inertia_split"],
            "unif_dual_split": float(unif_dual_split),
            "unif_frz_inertia_split": float(unif_lapse_split),
            "unif_dual_rel_err": float(abs(unif_dual_split - cav["exact_dual_split"]) / cav["exact_dual_split"]),
            "unif_frz_inertia_rel_err": float(abs(unif_lapse_split - cav["exact_frz_inertia_split"]) / cav["exact_frz_inertia_split"]),
            "unif_Hdrift": float(u_Hdrift),
            "frz_c_local_null_err": float(abs(p2_frz_null["c_local_liv"] - 1.0)),
            "frz_c_local_lap_null_err": float(abs(p2_frz_null["c_local_lap"] - 1.0)),
            "frz_cg_res": float(p2_frz_null["max_cg_res"]),
            "frz_wave_Hdrift": float(p2_frz_null["max_wave_Hdrift"]),
        },
        "p3_det": p3_det,
    }


def run_single_block(
    block_id: int, stages: dict[str, int], p1_th: dict[str, Any], p3_coh_ref: dict[str, Any],
    meta_bind: dict[str, Any],
) -> dict[str, Any]:
    """Execute one strictly independent block across all three pillars."""
    t0 = time.perf_counter()
    lib, _ = mbe.build_cb13_lib()
    dptr = ctypes.POINTER(ctypes.c_double)
    iptr = ctypes.POINTER(ctypes.c_int)

    K_eq = p1_th["K_eq"]
    # -------------------------------------------------------------------------
    # Pillar 1A: Live coupled nonlinear S^3 + living CliffordCLR chi_K(omega, q) & tan(phi_K)
    # -------------------------------------------------------------------------
    k0_s, k1_s = mbe.make_cb13_philox_key(stages["p1_susc"], block_id, 1)
    chi_K_meas: dict[str, dict[str, list[float]]] = {}
    chi_spin_meas: dict[str, dict[str, list[float]]] = {}
    tan_phi_meas: dict[str, dict[str, float]] = {}
    max_err_chiK = 0.0
    max_err_chispin = 0.0
    max_err_tan_phi = 0.0
    p1_min_K = 1e9
    p1_max_qerr = 0.0
    K_means_live: list[float] = []
    c_means_live: list[float] = []
    gamma_hwhm_meas: dict[str, float] = {}

    eps_h = 0.012
    tag_idx = 1
    for nq in P1_NQ_GRID:
        qk = str(nq)
        chi_K_meas[qk] = {}
        chi_spin_meas[qk] = {}
        tan_phi_meas[qk] = {}
        for w in [0.0] + P1_OMEGA_GRID:
            wk = f"{w:.2f}"
            if w == 0.0:
                # Fully converged DC transient T_trans = 100.0 (> 5/Gamma_K), ZERO init_dk assumption!
                dt_w = 0.04
                n_therm, n_trans, n_win = 350, 2500, 600
                init_dk = 0.0
            else:
                n_cyc = 1 if w < 0.10 else (2 if w < 0.20 else 3)
                T_win = n_cyc * (2.0 * math.pi / w)
                dt_base = 0.04 if w < 0.10 else 0.03
                n_win = max(600, int(round(T_win / dt_base)))
                dt_w = T_win / n_win
                n_therm = 300
                n_trans = max(400, min(900, int(round((1.5 * math.pi / w) / dt_w))))
                init_dk = 0.0

            out = np.zeros(10, dtype=np.float64)
            lib.p1_cubic_langevin_susceptibility(
                P1_LX, P1_LY, P1_LZ, K_eq, P1_M0_SQ, P1_T, P1_GAMMA_S, P1_ETA_CLR,
                nq, w, eps_h, init_dk, n_therm, n_trans, n_win, dt_w, 0,
                k0_s, k1_s, tag_idx, out.ctypes.data_as(dptr),
            )
            tag_idx += 1
            ck_m = complex(out[0], out[1])
            dc_m = complex(out[2], out[3])
            cs_m = dc_m / ck_m
            chi_K_meas[qk][wk] = [float(ck_m.real), float(ck_m.imag)]
            chi_spin_meas[qk][wk] = [float(cs_m.real), float(cs_m.imag)]
            p1_min_K = min(p1_min_K, float(out[4]))
            p1_max_qerr = max(p1_max_qerr, float(out[5]))
            K_means_live.append(float(out[6]))
            c_means_live.append(float(out[7]))

            if w == 0.0:
                ck_p0 = p1_th["band_chi_K"][qk]["0.00"][0]
                max_err_chiK = max(max_err_chiK, abs(ck_m.real - ck_p0) / abs(ck_p0))
            else:
                ck_p = complex(*p1_th["band_chi_K"][qk][wk])
                cs_p = complex(*p1_th["band_chi_spin"][qk][wk])
                tp_m = float(ck_m.imag / ck_m.real)
                tp_p = float(p1_th["band_tan_phi_K"][qk][wk])
                tan_phi_meas[qk][wk] = tp_m
                max_err_chiK = max(max_err_chiK, abs(ck_m - ck_p) / abs(ck_p))
                max_err_chispin = max(max_err_chispin, abs(cs_m - cs_p) / abs(cs_p))
                max_err_tan_phi = max(max_err_tan_phi, abs(tp_m - tp_p) / abs(tp_p))

        c0_sq = chi_K_meas[qk]["0.00"][0] ** 2
        ws_arr = np.array(P1_OMEGA_GRID, dtype=np.float64)
        ys_arr = np.array(
            [c0_sq / (chi_K_meas[qk][f"{w:.2f}"][0] ** 2 + chi_K_meas[qk][f"{w:.2f}"][1] ** 2) - 1.0 for w in P1_OMEGA_GRID],
            dtype=np.float64,
        )
        alpha_fit = float(np.dot(ws_arr ** 2, ys_arr) / np.dot(ws_arr ** 2, ws_arr ** 2))
        gamma_hwhm_meas[qk] = float(1.0 / math.sqrt(max(alpha_fit, 1e-12)))

    # Pillar 1D: Live Microscopic Nonlocal Two-Body Bond Mediation (ZERO bare kappa_K, ZERO overlap!)
    k0_m, k1_m = mbe.make_cb13_philox_key(stages["p1_susc"], block_id, 5)
    h3_med, ext_mask_med = build_p1_disjoint_mediation_geometry(P1_LX, P1_MED_EPS_B)
    h3_c = np.ascontiguousarray(h3_med.ravel(), dtype=np.float64)
    dK_med_out = np.zeros(3 * P1_LX, dtype=np.float64)
    dg_med = np.zeros(4, dtype=np.float64)
    lib.p1_cubic_live_twobody_mediation(
        P1_LX, P1_LY, P1_LZ, K_eq, P1_M0_SQ, P1_T, P1_GAMMA_S, P1_ETA_CLR,
        h3_c.ctypes.data_as(dptr), 350, 2500, 1400, 0.04, 0, k0_m, k1_m, 1,
        dK_med_out.ctypes.data_as(dptr), dg_med.ctypes.data_as(dptr),
    )
    p1_min_K = min(p1_min_K, float(dg_med[0]))
    p1_max_qerr = max(p1_max_qerr, float(dg_med[1]))
    live_med_signal = float(np.sum(ext_mask_med * dK_med_out.reshape((P1_LX, 3))) / np.sum(np.abs(ext_mask_med)))
    live_med_pred = float(p1_th["live_twobody_med_pred"])
    live_med_rel_err = abs(live_med_signal - live_med_pred) / abs(live_med_pred)

    # Pillar 1E: Exact Equilibrium FDT Wood-Slice + OR Cubic kappa_K^band (4000 sweeps for high power!)
    k0_fc, k1_fc = mbe.make_cb13_philox_key(stages["p1_susc"], block_id, 3)
    nq_arr = np.ascontiguousarray(P1_NQ_GRID, dtype=np.int32)
    fdt_cub_chi = np.zeros(len(P1_NQ_GRID), dtype=np.float64)
    fdt_cub_sd = np.zeros(4, dtype=np.float64)
    lib.p1_cubic_fdt_susc(
        P1_LX, P1_LY, P1_LZ, K_eq, P1_M0_SQ, P1_T, 80, 4000, 1, 2,
        len(P1_NQ_GRID), nq_arr.ctypes.data_as(iptr), k0_fc, k1_fc,
        fdt_cub_chi.ctypes.data_as(dptr), fdt_cub_sd.ctypes.data_as(dptr),
    )
    max_err_fdt_cub = max(
        abs(float(fdt_cub_chi[i]) - p1_th["band_chi_spin"][str(nq)]["0.00"][0])
        / p1_th["band_chi_spin"][str(nq)]["0.00"][0]
        for i, nq in enumerate(P1_NQ_GRID)
    )
    q1 = 2.0 * math.pi * P1_NQ_GRID[0] / P1_LX
    q15 = 2.0 * math.pi * P1_NQ_GRID[-1] / P1_LX
    qh1_sq = 4.0 * math.sin(q1 / 2.0) ** 2
    qh15_sq = 4.0 * math.sin(q15 / 2.0) ** 2
    kappa_K_band_meas = float((fdt_cub_chi[0] - fdt_cub_chi[-1]) / (qh15_sq - qh1_sq))
    kappa_K_band_rel_err = abs(kappa_K_band_meas - p1_th["kappa_K_band"]) / p1_th["kappa_K_band"]

    # Pillar 1B: Explicit Finite-T Free Ring-Down Relaxation Gamma_K^decay(q) (CRN within block!)
    k0_r, k1_r = mbe.make_cb13_philox_key(stages["p1_relax"], block_id, 1)
    gamma_decay_meas: dict[str, float] = {}
    max_err_gamma_decay = 0.0
    max_err_gamma_hwhm = 0.0
    for nq in P1_NQ_GRID:
        qk = str(nq)
        n_st = 300
        dt_r = 0.025
        amp = np.zeros(n_st + 1, dtype=np.float64)
        dg = np.zeros(3, dtype=np.float64)
        lib.p1_cubic_langevin_ringdown(
            P1_LX, P1_LY, P1_LZ, K_eq, P1_M0_SQ, P1_T, P1_GAMMA_S, P1_ETA_CLR,
            nq, 0.015, 350, 200, n_st, dt_r, 0, k0_r, k1_r, 1,
            amp.ctypes.data_as(dptr), dg.ctypes.data_as(dptr),
        )
        p1_min_K = min(p1_min_K, float(dg[0]))
        p1_max_qerr = max(p1_max_qerr, float(dg[1]))
        ts_r = np.arange(n_st + 1) * dt_r
        sl = slice(80, 280)
        y_log = np.log(amp[sl] / amp[80])
        t_rel = ts_r[sl] - ts_r[80]
        gd_m = float(-np.dot(t_rel, y_log) / np.dot(t_rel, t_rel))
        gamma_decay_meas[qk] = gd_m
        gd_p = p1_th["gamma_decay_pred"][qk]
        gh_p = p1_th["gamma_hwhm_pred"][qk]
        max_err_gamma_decay = max(max_err_gamma_decay, abs(gd_m - gd_p) / gd_p)
        max_err_gamma_hwhm = max(max_err_gamma_hwhm, abs(gamma_hwhm_meas[qk] - gh_p) / gh_p)

    # Pillar 1C: Exact Equilibrium FDT Even-Parity 3D FCC (r=12) Quadrupole kappa_R (+ and x)
    K_eq_fcc = float(p1_th["fcc"]["K_eq"])
    k0_f, k1_f = mbe.make_cb13_philox_key(stages["p1_susc"], block_id, 4)
    fcc_out = np.zeros(4, dtype=np.float64)
    fdt_fcc_sd = np.zeros(4, dtype=np.float64)
    lib.p1_fcc_fdt_susc(
        P1_FCC_L, K_eq_fcc, P1_M0_SQ, P1_T, 80, 2400, 1, 2,
        P1_FCC_NQ[0], P1_FCC_NQ[1], k0_f, k1_f,
        fcc_out.ctypes.data_as(dptr), fdt_fcc_sd.ctypes.data_as(dptr),
    )
    fcc_meas = {
        "plus": {str(P1_FCC_NQ[0]): float(fcc_out[0]), str(P1_FCC_NQ[1]): float(fcc_out[1])},
        "cross": {str(P1_FCC_NQ[0]): float(fcc_out[2]), str(P1_FCC_NQ[1]): float(fcc_out[3])},
    }
    max_err_fcc_chi = max(
        abs(fcc_meas["plus"][str(P1_FCC_NQ[0])] - p1_th["fcc"]["q1"]["plus"]["chi_cl"]) / p1_th["fcc"]["q1"]["plus"]["chi_cl"],
        abs(fcc_meas["plus"][str(P1_FCC_NQ[1])] - p1_th["fcc"]["q2"]["plus"]["chi_cl"]) / p1_th["fcc"]["q2"]["plus"]["chi_cl"],
        abs(fcc_meas["cross"][str(P1_FCC_NQ[0])] - p1_th["fcc"]["q1"]["cross"]["chi_cl"]) / p1_th["fcc"]["q1"]["cross"]["chi_cl"],
        abs(fcc_meas["cross"][str(P1_FCC_NQ[1])] - p1_th["fcc"]["q2"]["cross"]["chi_cl"]) / p1_th["fcc"]["q2"]["cross"]["chi_cl"],
    )
    qz1 = 2.0 * math.pi * P1_FCC_NQ[0] / P1_FCC_L
    qz2 = 2.0 * math.pi * P1_FCC_NQ[1] / P1_FCC_L
    qzh_diff = 4.0 * math.sin(qz2 / 2.0) ** 2 - 4.0 * math.sin(qz1 / 2.0) ** 2
    kappa_R_plus_meas = (fcc_meas["plus"][str(P1_FCC_NQ[0])] - fcc_meas["plus"][str(P1_FCC_NQ[1])]) / qzh_diff
    kappa_R_cross_meas = (fcc_meas["cross"][str(P1_FCC_NQ[0])] - fcc_meas["cross"][str(P1_FCC_NQ[1])]) / qzh_diff
    kappa_R_plus_err = abs(kappa_R_plus_meas - p1_th["fcc"]["kappa_R_plus_band"]) / p1_th["fcc"]["kappa_R_plus_band"]
    kappa_R_cross_err = abs(kappa_R_cross_meas - p1_th["fcc"]["kappa_R_cross_band"]) / p1_th["fcc"]["kappa_R_cross_band"]

    # -------------------------------------------------------------------------
    # Pillar 2: Fresh Collapse-Free Living SU(2) Thermal Bowl (FIXED beta & dir-major g3!)
    # -------------------------------------------------------------------------
    k0_c, k1_c = mbe.make_cb13_philox_key(stages["p2_bowl"], block_id, 1)
    c_mean_c, cp_c, var_s_c = ctypes.c_double(0.0), ctypes.c_double(0.0), ctypes.c_double(0.0)
    ups_xyz, c_xyz, j2_xyz = np.zeros(3), np.zeros(3), np.zeros(3)
    sd_cal = np.zeros(4)
    lib.sample_su2_calib_and_helicity(
        P2_L, P2_T_NEAR, 80, 100, 2, 2, k0_c, k1_c,
        ctypes.cast(0, dptr), ctypes.byref(c_mean_c), ctypes.byref(cp_c), ctypes.byref(var_s_c),
        ups_xyz.ctypes.data_as(dptr), c_xyz.ctypes.data_as(dptr), j2_xyz.ctypes.data_as(dptr),
        sd_cal.ctypes.data_as(dptr),
    )
    c_inf_b = float(c_mean_c.value)
    K_eq_b = float(brentq(lambda k: F_su2(k, 6.0) - c_inf_b, 0.2, 5.0, xtol=1e-13))
    beta_b = P2_T_NEAR / (2.0 * K_eq_b)  # Exact CB-008 conversion (2*beta*K_eq = t_o4 = 3.20)!

    k0_b, k1_b = mbe.make_cb13_philox_key(stages["p2_bowl"], block_id, 2)
    g3_src_dm = make_su2_bowl_source_dirmajor(P2_L, amp=P2_BOWL_AMP, rad=P2_BOWL_RAD)
    K_bowl = np.zeros(3 * (P2_L ** 3), dtype=np.float64)
    bowl_diag = np.zeros(10, dtype=np.float64)
    lib.run_su2_living_bowl(
        P2_L, beta_b, K_eq_b, c_inf_b, g3_src_dm.ctypes.data_as(dptr),
        40, 220, 120, 2, 2, 0.45, k0_b, k1_b,
        K_bowl.ctypes.data_as(dptr), bowl_diag.ctypes.data_as(dptr),
    )
    s3_bowl = K_bowl / K_eq_b
    cav = build_compact_cavity_eigenvector(P2_L)
    p2_res = measure_p2_clocks_and_ruler(lib, s3_bowl, cav, P2_L, P2_Y_NEAR, P2_Y_FAR)
    p2_res["K_eq_bowl"] = K_eq_b
    p2_res["beta_bowl"] = beta_b
    p2_res["t_o4_effective"] = 2.0 * beta_b * K_eq_b
    p2_res["c_inf_bowl"] = c_inf_b
    p2_res["min_K_bowl"] = float(bowl_diag[0])
    p2_res["slice_bad"] = float(sd_cal[1] + bowl_diag[6])
    p2_res["slice_cap"] = float(sd_cal[2] + bowl_diag[7])
    p2_res["slice_max_root_err"] = float(max(sd_cal[3], bowl_diag[8]))

    # -------------------------------------------------------------------------
    # Pillar 3: Equal-Living-Energy Phase-Scrambled Control (EP & P2-Canonical!)
    # -------------------------------------------------------------------------
    k0_p3, k1_p3 = mbe.make_cb13_philox_key(stages["p3_scram"], block_id, 1)
    u4 = philox4x32_10_py(block_id, stages["p3_scram"], 1, 0x33, k0_p3, k1_p3)
    phases = [2.0 * math.pi * ((u + 0.5) / 4294967296.0) for u in u4]
    probe = Slab5DProbe(P3_LX_DEF, P3_NP_DEF, P3_L5_DEF)
    Phi_s = sum(
        np.cos(2.0 * math.pi * (m + 1) * probe.x / P3_LX_DEF + phases[m])
        for m in range(P3_M_MODES)
    ) / math.sqrt(P3_M_MODES)
    E_coh_liv = float(p3_coh_ref["E_src_coh_living"])

    def living_src_energy(sc: float) -> float:
        c_try = np.cos(sc * Phi_s)
        K_try = solve_5d_wall_clr_eq(c_try)
        return calc_5d_living_source_energy(K_try, c_try)

    sc_hi = min(0.20, 0.55 / float(np.max(np.abs(Phi_s))))
    sc_s = float(brentq(lambda sc: living_src_energy(sc) - E_coh_liv, 1e-6, sc_hi, xtol=1e-14))
    c_scram = np.cos(sc_s * Phi_s)
    K_scram = solve_5d_wall_clr_eq(c_scram)
    E_scram_liv = calc_5d_living_source_energy(K_scram, c_scram)
    E_scram_frz = float(2.0 * np.sum(K5_CANON * (1.0 - c_scram)))
    dK_eff_scram = float(np.sum(probe.w_R * (K_scram - K5_CANON)))
    F_scram_liv = probe.eval_ep_and_p2(K_scram * c_scram)
    F_scram_frz = probe.eval_ep_and_p2(K5_CANON * c_scram)
    dF_scram_liv_only = {k: float(F_scram_liv[k] - F_scram_frz[k]) for k in F_scram_liv}

    dK_coh = float(p3_coh_ref["dK_eff_coh"])
    dF_coh = p3_coh_ref["dF_coh_liv_only"]
    dK_diff = dK_coh - dK_eff_scram
    slope_cal = {
        k: float((float(dF_coh[k]) - dF_scram_liv_only[k]) / dK_diff) if abs(dK_diff) > 1e-12 else 0.0
        for k in dF_scram_liv_only
    }

    return {
        "block_id": block_id,
        "cache_binding": meta_bind,
        "elapsed_s": float(time.perf_counter() - t0),
        "p1": {
            "chi_K_meas": chi_K_meas,
            "chi_spin_meas": chi_spin_meas,
            "tan_phi_meas": tan_phi_meas,
            "K_mean_live_avg": float(np.mean(K_means_live)),
            "c_mean_live_avg": float(np.mean(c_means_live)),
            "max_rel_err_chiK": float(max_err_chiK),
            "max_rel_err_chispin": float(max_err_chispin),
            "max_rel_err_tan_phi": float(max_err_tan_phi),
            "live_twobody_med_signal": float(live_med_signal),
            "live_twobody_med_rel_err": float(live_med_rel_err),
            "max_rel_err_fdt_cub": float(max_err_fdt_cub),
            "max_rel_err_fcc_chi": float(max_err_fcc_chi),
            "kappa_K_band_meas": float(kappa_K_band_meas),
            "kappa_K_band_rel_err": float(kappa_K_band_rel_err),
            "gamma_decay_meas": gamma_decay_meas,
            "gamma_hwhm_meas": gamma_hwhm_meas,
            "max_rel_err_gamma_decay": float(max_err_gamma_decay),
            "max_rel_err_gamma_hwhm": float(max_err_gamma_hwhm),
            "gamma_q_dispersion_diff": float(
                gamma_decay_meas[str(P1_NQ_GRID[-1])] - gamma_decay_meas[str(P1_NQ_GRID[0])]
            ),
            "fcc_meas": fcc_meas,
            "kappa_R_plus_meas": float(kappa_R_plus_meas),
            "kappa_R_cross_meas": float(kappa_R_cross_meas),
            "kappa_R_plus_rel_err": float(kappa_R_plus_err),
            "kappa_R_cross_rel_err": float(kappa_R_cross_err),
            "fcc_anisotropy_diff": float(kappa_R_cross_meas - kappa_R_plus_meas),
            "fdt_cub_chi": [float(x) for x in fdt_cub_chi],
            "fdt_slice_bad": float(fdt_cub_sd[1] + fdt_fcc_sd[1]),
            "fdt_slice_cap": float(fdt_cub_sd[2] + fdt_fcc_sd[2]),
            "fdt_slice_max_root_err": float(max(fdt_cub_sd[3], fdt_fcc_sd[3])),
            "min_K": float(p1_min_K),
            "max_qerr": float(p1_max_qerr),
        },
        "p2": p2_res,
        "p3": {
            "phases": phases,
            "E_src_scram_living": E_scram_liv,
            "E_src_scram_frozen": E_scram_frz,
            "E_match_living_rel_err": float(abs(E_scram_liv - E_coh_liv) / E_coh_liv),
            "dK_eff_scram": dK_eff_scram,
            "dK_coh_minus_scram": float(dK_diff),
            "dF_scram_liv_only": dF_scram_liv_only,
            "coh_minus_scram_abs_dF": {
                k: float(abs(float(dF_coh[k])) - abs(dF_scram_liv_only[k])) for k in dF_scram_liv_only
            },
            "calibrated_slope": slope_cal,
        },
    }


# =============================================================================
# 5. Canonical Summary, Exact Sign-Test Holm-Bonferroni (M = 10) & Verdicts
# =============================================================================

def compute_summary(
    mode: str,
    n_expected: int,
    stages: dict[str, int],
    stage99: dict[str, Any],
    blocks: list[dict[str, Any]],
    meta: dict[str, Any],
) -> dict[str, Any]:
    p1_th = stage99["p1_theory"]
    d1_eff = stage99["d1_eff_integrator"]
    d2_eff = stage99["d2_eff_recoil_closure"]
    p1c = stage99["p1_det_controls"]
    p2c = stage99["p2_det_controls"]
    p3d = stage99["p3_det"]

    # --- Pre-Admission Integrity Gate G0_global ---
    g0_checks = {
        "exact_block_count": len(blocks) == n_expected,
        "clean_git_confirmatory": (mode != "confirmatory") or bool(meta.get("clean_git_at_run", False)),
        "p1_bz_fd_exact": p1_th["bz_fd_err"] < 1e-8,
        "p1_frz_K_null": p1c["frz_K_max_dK_abs"] < 1e-14,
        "p1_uncoupled_flat": p1c["uncoupled_flat_rel_err"] < 5e-3 and p1c["uncoupled_bare_rel_err"] < 0.03,
        "p1_frz_ringdown_null": p1c["frz_ringdown_drift"] < 1e-14,
        "p1_med_null_controls": p1c["med_uncoupled_ext_max_abs"] < 1e-14 and p1c["med_frozen_ext_max_abs"] < 1e-14,
        "p1_all_blocks_norm_and_K": all(
            b["p1"]["max_qerr"] < 1e-12
            and b["p1"]["min_K"] > 1.0
            and b["p1"]["fdt_slice_bad"] == 0.0
            and b["p1"]["fdt_slice_cap"] == 0.0
            and b["p1"]["fdt_slice_max_root_err"] < 1e-12
            for b in blocks
        ),
        "p1_d1_d2_eff_integrator_checks": bool(d1_eff["passed"]) and bool(d2_eff["passed"]),
        "p2_cavity_localized": p2c["center_weight"] > 0.995,
        "p2_unif_clock_ctrl": (
            p2c["unif_dual_rel_err"] < 1e-2
            and p2c["unif_frz_inertia_rel_err"] < 1e-2
            and p2c["unif_Hdrift"] < 1e-7
        ),
        "p2_frz_c_local_null": (
            p2c["frz_c_local_null_err"] < 1e-10
            and p2c["frz_c_local_lap_null_err"] < 1e-10
            and p2c["frz_cg_res"] < 1e-12
            and p2c["frz_wave_Hdrift"] < 1e-8
        ),
        "p2_all_blocks_integrity": all(
            b["p2"]["min_K_bowl"] > 0.40
            and abs(b["p2"]["t_o4_effective"] - P2_T_NEAR) < 1e-12
            and b["p2"]["slice_bad"] == 0.0
            and b["p2"]["slice_cap"] == 0.0
            and b["p2"]["slice_max_root_err"] < 1e-12
            and b["p2"]["max_cav_Hdrift"] < 1e-7
            and b["p2"]["max_wave_Hdrift"] < 1e-7
            and b["p2"]["max_geod_dH"] < 1e-6
            and b["p2"]["max_geod_nerr"] < 1e-12
            and b["p2"]["max_cg_res"] < 1e-12
            for b in blocks
        ),
        "p3_quadrature_identity": p3d["quadrature_identity_err"] < 1e-15,
        "p3_4d_conformal_weyl_default": (
            abs(p3d["conformal_default_ep"]["hk_ratio"]) < 0.05
            and abs(p3d["conformal_default_p2_can"]["hk_ratio"]) < 0.05
        ),
        "p3_unif_phase_null": p3d["unif_phase_dK_err"] < 1e-13 and p3d["unif_phase_dF_err"] < 1e-10,
        "p3_eps_linearity": p3d["eps_max_rel_spread"] < 0.05,
        "p3_spatial_unif_consistency": bool(p3d["spatial_unif_ok"]),
        "p3_all_blocks_equal_living_energy": all(
            b["p3"]["E_match_living_rel_err"] < 1e-11 and abs(b["p3"]["dK_coh_minus_scram"]) > 1e-6
            for b in blocks
        ),
    }
    G0_global = all(g0_checks.values())

    # --- Unified Stochastic Holm-Bonferroni Family (M = 10, Exact Binomial Sign Test + IUT Max-p) ---
    exact_split = p2c["exact_dual_split"]
    exact_frz_split = p2c["exact_frz_inertia_split"]
    ch8 = CH4_EP + CH4_P2

    # H1a: Live chi_K(omega, q) AND live in-band phase-lag dispersion tan(phi_K) <= 10%
    h1a_c1 = [P1_TOL - b["p1"]["max_rel_err_chiK"] for b in blocks]
    h1a_c2 = [P1_TOL - b["p1"]["max_rel_err_tan_phi"] for b in blocks]
    p_h1a = max(exact_sign_p(h1a_c1, "greater"), exact_sign_p(h1a_c2, "greater"))

    # H1b: Live chi_spin^R, exact FDT chi_spin, positive kappa_K^band, AND live nonlocal 2-body mediation!
    h1b_c1 = [P1_TOL - b["p1"]["max_rel_err_chispin"] for b in blocks]
    h1b_c2 = [P1_TOL - b["p1"]["max_rel_err_fdt_cub"] for b in blocks]
    h1b_c3 = [b["p1"]["kappa_K_band_meas"] for b in blocks]
    h1b_c4 = [P1_TOL - b["p1"]["live_twobody_med_rel_err"] for b in blocks]
    p_h1b = max(
        exact_sign_p(h1b_c1, "greater"),
        exact_sign_p(h1b_c2, "greater"),
        exact_sign_p(h1b_c3, "greater"),
        exact_sign_p(h1b_c4, "greater"),
    )

    # H1c: FCC quadrupole FDT + positive kappa_R,+ / kappa_R,x + 3-design anisotropy
    h1c_c1 = [P1_TOL - b["p1"]["max_rel_err_fcc_chi"] for b in blocks]
    h1c_c2 = [b["p1"]["kappa_R_plus_meas"] for b in blocks]
    h1c_c3 = [b["p1"]["kappa_R_cross_meas"] for b in blocks]
    h1c_c4 = [b["p1"]["fcc_anisotropy_diff"] for b in blocks]
    p_h1c = max(
        exact_sign_p(h1c_c1, "greater"),
        exact_sign_p(h1c_c2, "greater"),
        exact_sign_p(h1c_c3, "greater"),
        exact_sign_p(h1c_c4, "greater"),
    )

    # H1d: Finite-T ring-down Gamma_K^decay(q), converged HWHM linewidth, and emergent q-dispersion
    h1d_c1 = [P1_TOL - b["p1"]["max_rel_err_gamma_decay"] for b in blocks]
    h1d_c2 = [P1_TOL - b["p1"]["max_rel_err_gamma_hwhm"] for b in blocks]
    h1d_c3 = [b["p1"]["gamma_q_dispersion_diff"] for b in blocks]
    p_h1d = max(
        exact_sign_p(h1d_c1, "greater"),
        exact_sign_p(h1d_c2, "greater"),
        exact_sign_p(h1d_c3, "greater"),
    )

    # H2a: Compact SU(2) cavity clocks dual-metric vs frozen-inertia splits
    h2a_c1 = [0.03 - abs(b["p2"]["split_dual"] - exact_split) / exact_split for b in blocks]
    h2a_c2 = [0.03 - abs(b["p2"]["split_lapse"] - exact_frz_split) / exact_frz_split for b in blocks]
    h2a_c3 = [b["p2"]["split_lapse"] - b["p2"]["split_dual"] - 0.80 for b in blocks]
    p_h2a = max(
        exact_sign_p(h2a_c1, "greater"),
        exact_sign_p(h2a_c2, "greater"),
        exact_sign_p(h2a_c3, "greater"),
    )

    # H2b: Nonlinear S^3 geodesic clock log-redshift universality |dln_w_cav_rest / dln_w_geod - 1| < 0.015
    h2b_m = [0.015 - abs(b["p2"]["clock_ratio_12"] - 1.0) for b in blocks]
    p_h2b = exact_sign_p(h2b_m, "greater")

    # H2c: Operational local speed-of-light closure (c_local_liv = 1.00 +/- 0.01) AND
    #      operational GR dual-metric coordinate-light-slowing doubling (ln_liv/ln_lap = 2.00 +/- 0.10)!
    h2c_c1 = [0.01 - abs(b["p2"]["c_local_liv"] - 1.0) for b in blocks]
    h2c_c2 = [0.10 - abs(b["p2"]["light_slowing_ratio"] - 2.0) for b in blocks]
    p_h2c = max(exact_sign_p(h2c_c1, "greater"), exact_sign_p(h2c_c2, "greater"))

    # H3a: Coherent > equal-living-energy scrambled across HK channels (BOTH EP and P2-canonical!)
    h3a_chs = ["ep_hk_bos", "ep_hk_lichn", "p2_hk_bos", "p2_hk_lichn"]
    h3a_lists = {k: [b["p3"]["coh_minus_scram_abs_dF"][k] for b in blocks] for k in h3a_chs}
    p_h3a = max(exact_sign_p(h3a_lists[k], "greater") for k in h3a_chs)

    # H3b: Coherent > equal-living-energy scrambled across PV channels (BOTH EP and P2-canonical!)
    h3b_chs = ["ep_pv_bos", "ep_pv_lichn", "p2_pv_bos", "p2_pv_lichn"]
    h3b_lists = {k: [b["p3"]["coh_minus_scram_abs_dF"][k] for b in blocks] for k in h3b_chs}
    p_h3b = max(exact_sign_p(h3b_lists[k], "greater") for k in h3b_chs)

    # H3c: Two-sided sign test across ALL 8 (EP & P2-canonical) channels (presupposes NEITHER sign!)
    h3c_by_ch = {k: [b["p3"]["calibrated_slope"][k] for b in blocks] for k in ch8}
    p_h3c_by_ch = {k: exact_sign_p(h3c_by_ch[k], "two-sided") for k in ch8}
    p_h3c_wilcox_by_ch = {k: exact_wilcoxon_p(h3c_by_ch[k], "two-sided") for k in ch8}
    p_h3c = max(p_h3c_by_ch.values())
    med_slope_by_ch = {k: float(np.median(h3c_by_ch[k])) for k in ch8}

    raw_p = {
        "H1a_p1_live_chiK_and_phase_dispersion": p_h1a,
        "H1b_p1_live_chispin_kappa_and_twobody_mediation": p_h1b,
        "H1c_p1_fcc_quadrupole_kappaR_micro": p_h1c,
        "H1d_p1_finiteT_relaxation_and_linewidth": p_h1d,
        "H2a_p2_compact_su2_clock_dual_split": p_h2a,
        "H2b_p2_nonlinear_s3_clock_universality": p_h2b,
        "H2c_p2_operational_c_local_and_light_doubling": p_h2c,
        "H3a_p3_coherent_over_scrambled_hk_all_norms": p_h3a,
        "H3b_p3_coherent_over_scrambled_pv_all_norms": p_h3b,
        "H3c_p3_signed_slope_discriminating_test": p_h3c,
    }
    holm_p = holm_bonferroni(raw_p)
    pass_h = {k: bool(holm_p[k] < ALPHA_FAMILY) for k in raw_p}

    mean_kap_K = float(np.mean([b["p1"]["kappa_K_band_meas"] for b in blocks]))
    ens_kap_K_err = abs(mean_kap_K - p1_th["kappa_K_band"]) / p1_th["kappa_K_band"]
    mean_med_sig = float(np.mean([b["p1"]["live_twobody_med_signal"] for b in blocks]))
    ens_med_err = abs(mean_med_sig - p1_th["live_twobody_med_pred"]) / abs(p1_th["live_twobody_med_pred"])

    # Conditional per-normalization sign diagnostics (transparently reported regardless of split!)
    ep_cond_pos = p3d["ep_unanimous_positive"] and all(med_slope_by_ch[k] > 0.0 for k in CH4_EP)
    ep_cond_neg = p3d["ep_unanimous_negative"] and all(med_slope_by_ch[k] < 0.0 for k in CH4_EP)
    p2_cond_pos = p3d["p2_can_unanimous_positive"] and all(med_slope_by_ch[k] > 0.0 for k in CH4_P2)
    p2_cond_neg = p3d["p2_can_unanimous_negative"] and all(med_slope_by_ch[k] < 0.0 for k in CH4_P2)
    bare_cond_pos = p3d["bare_unanimous_positive"]
    bare_cond_neg = p3d["bare_unanimous_negative"]

    # --- Mutually Exclusive Pillar Verdicts ---
    if mode == "rehearsal":
        h3c_per_norm_unanimous = (
            (all(v > 0.0 for k in CH4_EP for v in h3c_by_ch[k]) or all(v < 0.0 for k in CH4_EP for v in h3c_by_ch[k]))
            and (all(v > 0.0 for k in CH4_P2 for v in h3c_by_ch[k]) or all(v < 0.0 for k in CH4_P2 for v in h3c_by_ch[k]))
        )
        smoke_ok = (
            G0_global
            and p3d["d3_each_norm_internally_consistent"]
            and ens_kap_K_err <= P1_TOL
            and ens_med_err <= P1_TOL
            and all(v > 0.0 for v in h1a_c1 + h1a_c2 + h1b_c1 + h1b_c2 + h1b_c3 + h1b_c4)
            and all(v > 0.0 for v in h1c_c1 + h1c_c2 + h1c_c3 + h1c_c4 + h1d_c1 + h1d_c2 + h1d_c3)
            and all(v > 0.0 for v in h2a_c1 + h2a_c2 + h2a_c3 + h2b_m + h2c_c1 + h2c_c2)
            and all(v > 0.0 for k in h3a_chs for v in h3a_lists[k])
            and all(v > 0.0 for k in h3b_chs for v in h3b_lists[k])
            and h3c_per_norm_unanimous
        )
        verdicts = {
            "rehearsal_status": "REHEARSAL_PASS" if smoke_ok else "REHEARSAL_FAIL",
            "V1_microscopic_susceptibility": "NON_SCORING_REHEARSAL",
            "V2_microscopic_physical_clock": "NON_SCORING_REHEARSAL",
            "V3_5d_jordan_sign_test": "NON_SCORING_REHEARSAL",
        }
    else:
        if not G0_global:
            v1 = "INTEGRITY_HOLD"
            v2 = "INTEGRITY_HOLD"
            v3 = "INTEGRITY_HOLD"
        else:
            v1 = "PASS" if (
                ens_kap_K_err <= P1_TOL
                and ens_med_err <= P1_TOL
                and pass_h["H1a_p1_live_chiK_and_phase_dispersion"]
                and pass_h["H1b_p1_live_chispin_kappa_and_twobody_mediation"]
                and pass_h["H1c_p1_fcc_quadrupole_kappaR_micro"]
                and pass_h["H1d_p1_finiteT_relaxation_and_linewidth"]
            ) else "FAIL"
            v2 = "PASS" if (
                pass_h["H2a_p2_compact_su2_clock_dual_split"]
                and pass_h["H2b_p2_nonlinear_s3_clock_universality"]
                and pass_h["H2c_p2_operational_c_local_and_light_doubling"]
            ) else "FAIL"
            h3_sig = (
                pass_h["H3a_p3_coherent_over_scrambled_hk_all_norms"]
                and pass_h["H3b_p3_coherent_over_scrambled_pv_all_norms"]
                and pass_h["H3c_p3_signed_slope_discriminating_test"]
            )
            # V3 strictly requires V2 == PASS AND unanimous sign agreement across ALL 3 normalizations!
            if (
                v2 == "PASS"
                and h3_sig
                and p3d["d3_each_norm_internally_consistent"]
                and p3d["d3_all_norm_unanimous_positive"]
                and ep_cond_pos and p2_cond_pos and bare_cond_pos
            ):
                v3 = "POSITIVE_SLOPE_RULES_OUT_TRACKING"
            elif (
                v2 == "PASS"
                and h3_sig
                and p3d["d3_each_norm_internally_consistent"]
                and p3d["d3_all_norm_unanimous_negative"]
                and ep_cond_neg and p2_cond_neg and bare_cond_neg
            ):
                v3 = "NEGATIVE_SLOPE_RULES_OUT_FIXED"
            else:
                v3 = "NULL_OR_REGULATOR_SPLIT_UNESTABLISHED"
        verdicts = {
            "V1_microscopic_susceptibility": v1,
            "V2_microscopic_physical_clock": v2,
            "V3_5d_jordan_sign_test": v3,
        }

    desc = {
        "p1_mean_max_err_chiK": float(np.mean([b["p1"]["max_rel_err_chiK"] for b in blocks])),
        "p1_mean_max_err_tan_phi": float(np.mean([b["p1"]["max_rel_err_tan_phi"] for b in blocks])),
        "p1_mean_max_err_chispin": float(np.mean([b["p1"]["max_rel_err_chispin"] for b in blocks])),
        "p1_mean_live_med_signal": mean_med_sig,
        "p1_pred_live_med_signal": float(p1_th["live_twobody_med_pred"]),
        "p1_ens_live_med_rel_err": float(ens_med_err),
        "p1_mean_kappa_K_band_meas": mean_kap_K,
        "p1_pred_kappa_K_band": float(p1_th["kappa_K_band"]),
        "p1_pred_kappa_K_q0": float(p1_th["kappa_K_q0"]),
        "p1_ens_kappa_K_band_rel_err": float(ens_kap_K_err),
        "p1_mean_kappa_R_plus_meas": float(np.mean([b["p1"]["kappa_R_plus_meas"] for b in blocks])),
        "p1_pred_kappa_R_plus_band": float(p1_th["fcc"]["kappa_R_plus_band"]),
        "p1_mean_kappa_R_cross_meas": float(np.mean([b["p1"]["kappa_R_cross_meas"] for b in blocks])),
        "p1_pred_kappa_R_cross_band": float(p1_th["fcc"]["kappa_R_cross_band"]),
        "p1_mean_max_err_gamma_decay": float(np.mean([b["p1"]["max_rel_err_gamma_decay"] for b in blocks])),
        "p1_mean_max_err_gamma_hwhm": float(np.mean([b["p1"]["max_rel_err_gamma_hwhm"] for b in blocks])),
        "p1_mean_gamma_q_disp": float(np.mean([b["p1"]["gamma_q_dispersion_diff"] for b in blocks])),
        "p2_min_K_across_blocks": float(min(b["p2"]["min_K_bowl"] for b in blocks)),
        "p2_mean_split_dual": float(np.mean([b["p2"]["split_dual"] for b in blocks])),
        "p2_mean_split_lapse": float(np.mean([b["p2"]["split_lapse"] for b in blocks])),
        "p2_exact_dual_split": float(exact_split),
        "p2_mean_clock_ratio_12": float(np.mean([b["p2"]["clock_ratio_12"] for b in blocks])),
        "p2_mean_direct_tick_ratio_12": float(np.mean([b["p2"]["direct_tick_ratio_12"] for b in blocks])),
        "p2_mean_c_local_liv": float(np.mean([b["p2"]["c_local_liv"] for b in blocks])),
        "p2_mean_c_local_lap": float(np.mean([b["p2"]["c_local_lap"] for b in blocks])),
        "p2_mean_light_slowing_ratio": float(np.mean([b["p2"]["light_slowing_ratio"] for b in blocks])),
        "p3_median_calibrated_slope": med_slope_by_ch,
        "p3_h3c_sign_p_by_channel": p_h3c_by_ch,
        "p3_h3c_wilcoxon_p_desc": p_h3c_wilcox_by_ch,
        "p3_conditional_signs": {
            "ep_normalized": "POSITIVE" if ep_cond_pos else ("NEGATIVE" if ep_cond_neg else "MIXED"),
            "p2_canonical": "POSITIVE" if p2_cond_pos else ("NEGATIVE" if p2_cond_neg else "MIXED"),
            "bare_coordinate": "POSITIVE" if bare_cond_pos else ("NEGATIVE" if bare_cond_neg else "MIXED"),
            "normalization_split_detected": bool(p3d["d3_normalization_sign_split"]),
        },
        "p3_coh_over_mean_scram_ratio": {
            k: float(
                abs(float(p3d["dF_coh_liv_only"][k]))
                / (float(np.mean([abs(b["p3"]["dF_scram_liv_only"][k]) for b in blocks])) + 1e-30)
            )
            for k in ch8
        },
        "per_block_pass_counts": {
            "H1a": int(sum(a > 0 and b > 0 for a, b in zip(h1a_c1, h1a_c2))),
            "H1b": int(sum(a > 0 and b > 0 and c > 0 and d > 0 for a, b, c, d in zip(h1b_c1, h1b_c2, h1b_c3, h1b_c4))),
            "H1c": int(sum(a > 0 and b > 0 and c > 0 and d > 0 for a, b, c, d in zip(h1c_c1, h1c_c2, h1c_c3, h1c_c4))),
            "H1d": int(sum(a > 0 and b > 0 and c > 0 for a, b, c in zip(h1d_c1, h1d_c2, h1d_c3))),
            "H2a": int(sum(a > 0 and b > 0 and c > 0 for a, b, c in zip(h2a_c1, h2a_c2, h2a_c3))),
            "H2b": int(sum(v > 0 for v in h2b_m)),
            "H2c": int(sum(a > 0 and b > 0 for a, b in zip(h2c_c1, h2c_c2))),
            "H3a": int(sum(all(h3a_lists[k][i] > 0 for k in h3a_chs) for i in range(len(blocks)))),
            "H3b": int(sum(all(h3b_lists[k][i] > 0 for k in h3b_chs) for i in range(len(blocks)))),
            "H3c_positive_counts": {k: int(sum(v > 0 for v in h3c_by_ch[k])) for k in ch8},
        },
    }

    return {
        "experiment_id": EXPERIMENT_ID,
        "protocol_version": PROTOCOL_VERSION,
        "mode": mode,
        "namespace": NAMESPACE_HEX,
        "stages": stages,
        "n_blocks": len(blocks),
        "meta": meta,
        "G0_global": bool(G0_global),
        "G0_checks": g0_checks,
        "deterministic_gates": {
            "D1_eff_zp_integrator_check": bool(d1_eff["passed"]),
            "D2_eff_symplectic_momentum_closure": bool(d2_eff["passed"]),
            "D3_p3_each_norm_internally_consistent": bool(p3d["d3_each_norm_internally_consistent"]),
            "D3_all_norm_unanimous_positive": bool(p3d["d3_all_norm_unanimous_positive"]),
            "D3_all_norm_unanimous_negative": bool(p3d["d3_all_norm_unanimous_negative"]),
            "D3_normalization_sign_split": bool(p3d["d3_normalization_sign_split"]),
        },
        "holm_family": {
            "test_family": "exact_binomial_sign_test_iut_holm_bonferroni",
            "M": len(raw_p),
            "alpha": ALPHA_FAMILY,
            "raw_p": raw_p,
            "holm_p": holm_p,
            "pass_holm": pass_h,
        },
        "verdicts": verdicts,
        "descriptive": desc,
    }


def strip_timing_for_audit(summary: dict[str, Any]) -> dict[str, Any]:
    out = json.loads(json.dumps(summary))
    if "meta" in out and isinstance(out["meta"], dict):
        out["meta"].pop("total_wall_s", None)
    return out


# =============================================================================
# 6. CLI Entrypoint (`--rehearsal`, `--confirmatory`, `--audit-only`)
# =============================================================================

def main() -> int:
    ap = argparse.ArgumentParser(description="CB-013 Microscopic Susceptibility, Clocks & 5D Sign Study (v2.0.0)")
    grp = ap.add_mutually_exclusive_group(required=True)
    grp.add_argument("--rehearsal", action="store_true", help="Run disjoint 2-block mechanical rehearsal")
    grp.add_argument("--confirmatory", action="store_true", help="Run locked 16-block confirmatory study (auto clean-Git)")
    grp.add_argument("--audit-only", type=str, default=None, help="Read-only audit of an archive directory")
    ap.add_argument("--require-clean-git", action="store_true", help="Require clean coherence_bridge git tree")
    ap.add_argument("--out-dir", type=str, default=None, help="Optional output archive directory")
    ap.add_argument("--workers", type=int, default=6, help="Parallel worker count for independent blocks")
    args = ap.parse_args()

    git_state = get_git_state()
    need_clean = bool(args.require_clean_git or args.confirmatory)
    if need_clean and not git_state["coherence_bridge_clean"]:
        print(f"ABORT: coherence_bridge git tree is dirty:\n{git_state['porcelain']}", file=sys.stderr)
        return 2

    bundle_sha, file_hashes = compute_bundle_sha256()

    if args.audit_only is not None:
        arch = Path(args.audit_only)
        if not arch.is_absolute():
            arch = (HERE / arch).resolve()
        sum_path = arch / "summary.json"
        s99_path = arch / "stage99.json"
        ok_sum, sha_sum = verify_sidecar(sum_path)
        ok_s99, _ = verify_sidecar(s99_path)
        assert ok_sum and ok_s99, f"Sidecar mismatch on summary/stage99 in {arch.name}"
        archived = json.loads(sum_path.read_text(encoding="utf-8"))
        stage99 = json.loads(s99_path.read_text(encoding="utf-8"))
        n_exp = int(archived["n_blocks"])
        expected_bind = {
            "pre_run_bundle_sha256": archived["meta"]["pre_run_bundle_sha256"],
            "mode": archived["mode"],
            "stages": archived["stages"],
        }
        assert stage99.get("cache_binding") == expected_bind, "stage99 cache_binding mismatch!"
        blocks = []
        for b in range(1, n_exp + 1):
            bp = arch / f"block_{b:02d}.json"
            ok_b, _ = verify_sidecar(bp)
            assert ok_b, f"Sidecar mismatch on {bp.name}"
            blk = json.loads(bp.read_text(encoding="utf-8"))
            assert blk.get("cache_binding") == expected_bind, f"block_{b:02d} cache_binding mismatch!"
            blocks.append(blk)
        recomputed = compute_summary(
            archived["mode"], n_exp, archived["stages"], stage99, blocks, archived["meta"]
        )
        max_p_diff = max(
            abs(recomputed["holm_family"]["holm_p"][k] - archived["holm_family"]["holm_p"][k])
            for k in archived["holm_family"]["holm_p"]
        )
        exact_match = strip_timing_for_audit(recomputed) == strip_timing_for_audit(archived)
        print(json.dumps({
            "audit_archive": arch.name,
            "summary_sha256": sha_sum,
            "sidecars_verified": True,
            "cache_bindings_verified": True,
            "n_blocks_verified": len(blocks),
            "G0_global": recomputed["G0_global"],
            "verdicts": recomputed["verdicts"],
            "max_p_holm_diff": max_p_diff,
            "full_exact_match": exact_match,
            "clean_git": git_state["coherence_bridge_clean"],
        }, indent=2))
        return 0 if exact_match else 1

    mode = "rehearsal" if args.rehearsal else "confirmatory"
    n_blocks = 2 if args.rehearsal else 16
    stages = STAGES_REH if args.rehearsal else STAGES_CONF
    if args.out_dir is not None:
        out_dir = Path(args.out_dir)
        if not out_dir.is_absolute():
            out_dir = (HERE / out_dir).resolve()
    else:
        out_dir = HERE / "receipts" / ("cb-013-rehearsal-r2" if args.rehearsal else "cb-013")
    out_dir.mkdir(parents=True, exist_ok=True)

    meta_bind = {
        "pre_run_bundle_sha256": bundle_sha,
        "mode": mode,
        "stages": stages,
    }

    t_wall0 = time.perf_counter()
    lib, c99_sha = mbe.build_cb13_lib()

    # Stage 99 deterministic phase (cache strictly bound to bundle SHA + mode + stages!)
    s99_path = out_dir / "stage99.json"
    loaded_s99 = False
    if s99_path.exists() and verify_sidecar(s99_path)[0]:
        cand = json.loads(s99_path.read_text(encoding="utf-8"))
        if cand.get("cache_binding") == meta_bind:
            stage99 = cand
            loaded_s99 = True
            print(f"[CB-013] stage99 loaded from provenance-verified cache ({mode})", flush=True)
    if not loaded_s99:
        print(f"[CB-013] running deterministic stage99 ({mode})...", flush=True)
        stage99 = run_stage_99(lib, meta_bind)
        write_json_with_sidecar(s99_path, stage99)
        print(f"[CB-013] stage99 done ({stage99['elapsed_s']:.2f}s)", flush=True)

    p1_th = stage99["p1_theory"]
    p3_coh_ref = {
        "E_src_coh_living": stage99["p3_det"]["E_src_coh_living"],
        "dK_eff_coh": stage99["p3_det"]["dK_eff_coh"],
        "dF_coh_liv_only": stage99["p3_det"]["dF_coh_liv_only"],
    }
    todo = []
    blocks_by_id: dict[int, dict[str, Any]] = {}
    for b in range(1, n_blocks + 1):
        bp = out_dir / f"block_{b:02d}.json"
        if bp.exists() and verify_sidecar(bp)[0]:
            cand_b = json.loads(bp.read_text(encoding="utf-8"))
            if cand_b.get("cache_binding") == meta_bind:
                blocks_by_id[b] = cand_b
                continue
        todo.append(b)

    if todo:
        n_workers = max(1, min(args.workers, len(todo)))
        done_cnt = len(blocks_by_id)
        with ProcessPoolExecutor(max_workers=n_workers) as pool:
            futs = {
                pool.submit(run_single_block, b, stages, p1_th, p3_coh_ref, meta_bind): b
                for b in todo
            }
            for fut in as_completed(futs):
                b = futs[fut]
                res = fut.result()
                write_json_with_sidecar(out_dir / f"block_{b:02d}.json", res)
                blocks_by_id[b] = res
                done_cnt += 1
                print(
                    f"[CB-013] block {b:02d}/{n_blocks} done ({done_cnt}/{n_blocks}, {res['elapsed_s']:.1f}s)",
                    flush=True,
                )

    blocks = [blocks_by_id[b] for b in range(1, n_blocks + 1)]
    meta = {
        "pre_run_bundle_sha256": bundle_sha,
        "bundle_file_hashes": file_hashes,
        "c99_sha256": c99_sha,
        "git_head": git_state["git_head"],
        "clean_git_at_run": git_state["coherence_bridge_clean"],
        "total_wall_s": float(time.perf_counter() - t_wall0),
    }
    summary = compute_summary(mode, n_blocks, stages, stage99, blocks, meta)
    sum_sha = write_json_with_sidecar(out_dir / "summary.json", summary)

    print(json.dumps({
        "experiment_id": EXPERIMENT_ID,
        "protocol_version": PROTOCOL_VERSION,
        "mode": mode,
        "summary_sha256": sum_sha,
        "G0_global": summary["G0_global"],
        "G0_checks": summary["G0_checks"],
        "deterministic_gates": summary["deterministic_gates"],
        "verdicts": summary["verdicts"],
        "holm_p": summary["holm_family"]["holm_p"],
        "descriptive": summary["descriptive"],
        "total_wall_s": meta["total_wall_s"],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
