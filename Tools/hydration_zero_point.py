"""Rung 31 Stage A.3 (v1.0) — First-Principles Hydration Zero-Point Bridge.

Resolves Stage A.2's +10.98 kcal/mol systematic hydration zero-point offset with ZERO
continuous fitted parameters, ZERO empirical lookup tables in the new hydration bridge,
ZERO neural networks, and ZERO protein tuning, strictly from immutable sealed Stage A
standing-wave atoms, water, and 22 amino-acid species:
  - Block 1: Bulk water constants (gamma_CP, rho_tet, Clausius-Mossotti eps_inf, complete
    Kirkwood-Frohlich eps_w, living water CliffordCLR RK4 Lyapunov + convergence), exact
    Ashbaugh-Pratt RSPT morphometric coefficients (y_w, c0, c1, c2), living-vs-frozen
    curved-interface CliffordCLR test, and exact Tang-Toennies pair force balance A_iw.
  - Block 2: Exact analytical stereographic Minkowski functionals (A_vdW, H_vdW, chi) via
    exact conformal arc-length cancellation, exact full-E(3)-invariant ray-interval
    Tang-Toennies Pauli repulsion + dispersion (e2Tail, w6Tail), and exact Grycuk R6
    Poisson Born radii (R_vdW <= B_R6 <= B_CFA) -> Still GB across all 22 species, plus
    3-step causal ablation decomposition and N_rays=4096 convergence audit.
  - Block 3: Read-only zero-fitting repeat transfer onto locked Phase 5 panel (1VII, 1CRN,
    1PGB) with locked hydration_model.cpp breathing, pinned native backbones, exact
    tip_coarse CB, exact analytical SASA, 7 named arms (including BOTH equal-tension
    isolation controls stageA_h_at_gamma_eff_A3 and stageA2_h_at_gamma_eff_A3), and 200
    deterministic shuffled-h permutations.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import itertools
import json
import math
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
from pathlib import Path
from statistics import fmean
import subprocess
import sys
import tempfile
import time
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
from scipy.spatial import ConvexHull
from scipy.special import i0, i1
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "Tools"
STAGEA_DOC = ROOT / "docs" / "audits" / "amino-chemistry"
STAGEA2_DOC = ROOT / "docs" / "audits" / "whole-shell-hydration"
HYD_DOC = ROOT / "docs" / "audits" / "hydration-shell"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import amino_geometries as ag
import amino_chemistry as ac

# Exact physical constants (CODATA 2022)
BOHR_TO_ANG = 0.529177210903
HA_TO_KCAL = 627.5094740631
KB_KCAL_PER_MOL_K = 0.00198720425864083
KB_ERG_PER_K = 1.380649e-16
T_PHYS_K = 310.0
COULOMB_KCAL_ANG = HA_TO_KCAL * BOHR_TO_ANG
C6_AU_TO_KCAL_A6 = HA_TO_KCAL * (BOHR_TO_ANG ** 6)

Z_MAP = {"H": 1, "C": 6, "N": 7, "O": 8, "P": 15, "S": 16}
SYM_MAP = {1: "H", 6: "C", 7: "N", 8: "O", 15: "P", 16: "S"}
AA_ORDER_20 = (
    "ALA", "CYS", "ASP", "GLU", "PHE", "GLY", "HIS", "ILE", "LYS", "LEU",
    "MET", "ASN", "PRO", "GLN", "ARG", "SER", "THR", "VAL", "TRP", "TYR",
)
ALKANE_4 = ("ALA", "VAL", "LEU", "ILE")
POLAR_7 = ("SER", "THR", "TYR", "TRP", "ASN", "GLN", "HIS")
CURVED_RADII_TEST = (3.5, 4.5, 6.0, 7.47, 10.0)
SHUFFLE_SEEDS = tuple(range(3201, 3401))

UPSTREAM_PINS = {
    STAGEA_DOC / "block1_atoms.json": "7e77e6165660ba1600f8510f43f29b8e934f3f8d2b06680e23d10e4941daa9e6",
    STAGEA_DOC / "block2_water.json": "ca36e5cab71157f61d5d9cf2a99e5a86fc4ccd47bb6d0de3c889c8476241c74f",
    STAGEA_DOC / "block4_amino_acids.json": "c7624da22fd827a7a47f52dafa3145eea4027ea8995fc66332fe17e82a22c223",
    STAGEA_DOC / "source.json": "f195e7b3cbb6be573a77e5dca25acf17baebddcbc214a540726882dbfafdaef9",
    STAGEA2_DOC / "block2_whole_shell_aa.json": "b3748321f2c09e9ef43fde4f85f1630256cb8c511e41df2d887391014da91103",
    HYD_DOC / "inputs.json.gz": "6414b94d124a0ced35d89e5d8462085616ce7e636346044e8aa35e522bb3bf08",
    HYD_DOC / "labels.json.gz": "4ef3dac545f43028c4786f63e62a6db78e5d56e0fbc630488d013d77f8895c61",
    HYD_DOC / "graded.json.gz": "1c1ce2a155d5689a5754596e4b3e71887baef4bdc5ad5fd9924d60b4f486e162",
    HYD_DOC / "native_trajectories.json.gz": "57b3efb264129eabbc70a4450660b98a223a086b3c0d7d404555ebfeba4af1a1",
}


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(p: Path) -> str:
    return sha256_bytes(p.read_bytes())


def encode_json(obj: Any) -> bytes:
    return (json.dumps(obj, indent=2, sort_keys=True, allow_nan=False) + "\n").encode("utf-8")


def write_sealed_json(out_dir: Path, name: str, obj: Any) -> str:
    raw = encode_json(obj)
    (out_dir / name).write_bytes(raw)
    dig = sha256_bytes(raw)
    (out_dir / f"{name}.sha256").write_text(f"{dig}  {name}\n", encoding="utf-8")
    return dig


def git_info() -> Dict[str, Any]:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    branch = subprocess.check_output(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=ROOT, text=True).strip()
    dirty = bool(subprocess.check_output(["git", "status", "--porcelain"], cwd=ROOT, text=True).strip())
    return {"head": head, "branch": branch, "dirty": dirty}


# =============================================================================
# Core Exact Analytical Primitives (Matched to Tools/HydrationZeroPoint.lean)
# =============================================================================

def fib_sphere(n_pts: int) -> np.ndarray:
    """Mirror-symmetric Fibonacci sphere (`y -> -y` invariant) for exact full E(3) invariance."""
    assert n_pts % 2 == 0 and n_pts >= 2
    n_half = n_pts // 2
    i = np.arange(n_half, dtype=np.float64)
    phi = math.pi * (3.0 - math.sqrt(5.0))
    y = (i + 0.5) / n_half
    r = np.sqrt(np.maximum(0.0, 1.0 - y * y))
    th = phi * i
    pos = np.stack([np.cos(th) * r, y, np.sin(th) * r], axis=1)
    neg = np.stack([np.cos(th) * r, -y, np.sin(th) * r], axis=1)
    return np.concatenate([pos, neg], axis=0)


def axisymmetric_gl_sphere(n_theta: int = 64, n_phi: int = 32) -> Tuple[np.ndarray, np.ndarray]:
    ct, wt = np.polynomial.legendre.leggauss(n_theta)
    st = np.sqrt(np.maximum(0.0, 1.0 - ct * ct))
    phis = (2.0 * math.pi / n_phi) * np.arange(n_phi, dtype=np.float64)
    dirs, weights = [], []
    for c_i, s_i, w_i in zip(ct, st, wt):
        w_cell = 0.5 * float(w_i) / n_phi
        for ph in phis:
            dirs.append([s_i * math.cos(ph), s_i * math.sin(ph), c_i])
            weights.append(w_cell)
    return np.asarray(dirs, dtype=np.float64), np.asarray(weights, dtype=np.float64)


RAYS_2048 = fib_sphere(2048)
RAYS_4096 = fib_sphere(4096)
GL_DIRS_2048, GL_WTS_2048 = axisymmetric_gl_sphere(64, 32)
GL_DIRS_4096, GL_WTS_4096 = axisymmetric_gl_sphere(128, 32)


def tt_damp6(x: float) -> float:
    if x <= 0.0:
        return 0.0
    if x > 50.0:
        return 1.0
    ex = math.exp(-x)
    poly6 = 1.0 + x * (1.0 + x * (0.5 + x * (1.0 / 6.0 + x * (1.0 / 24.0 + x * (1.0 / 120.0 + x / 720.0)))))
    return max(0.0, 1.0 - ex * poly6)


def w6_tail_scalar(b: float, r: float) -> float:
    """Exact elementary tail integral int_r^inf f_6(b t)/t^4 dt."""
    if not math.isfinite(r) or r <= 0.0:
        return 0.0
    x = b * r
    if x > 50.0:
        return 1.0 / (3.0 * r * r * r)
    ex = math.exp(-x)
    f6 = tt_damp6(x)
    poly3 = x * x * x + 3.0 * x * x + 6.0 * x + 6.0
    return f6 / (3.0 * r * r * r) + (b * b * b) * ex * poly3 / 2160.0


def e2_tail_scalar(b: float, r: float) -> float:
    """Exact elementary Pauli repulsion tail integral int_r^inf e^{-b t} t^2 dt."""
    if not math.isfinite(r) or r <= 0.0:
        return 0.0
    x = b * r
    if x > 700.0:
        return 0.0
    return math.exp(-x) * (x * x + 2.0 * x + 2.0) / (b * b * b)


def tt_pair_force_balance(pair_rec: Dict[str, Any]) -> Dict[str, float]:
    """Exact zero-parameter Born-Mayer repulsion prefactor A_iw from U'(R_c) = 0."""
    b = float(pair_rec["b_ov_inv_bohr"]) / BOHR_TO_ANG
    rc = float(pair_rec["R_contact_ang"])
    c6 = float(pair_rec["C6_au"]) * C6_AU_TO_KCAL_A6
    x = b * rc
    ex = math.exp(-x)
    f6 = tt_damp6(x)
    df6_dx = ex * (x ** 6) / 720.0
    a_exp_negx = (c6 / (b * (rc ** 7))) * (6.0 * f6 - x * df6_dx)
    a_pref = a_exp_negx * math.exp(x)
    # Exact analytical derivative U'(R_c) verification
    u_prime = -b * a_exp_negx + c6 * (6.0 * f6 / (rc ** 7) - b * df6_dx / (rc ** 6))
    u_contact = a_exp_negx - c6 * f6 / (rc ** 6)
    return {
        "b_ang_inv": b,
        "R_contact_ang": rc,
        "x_c": x,
        "C6_kcal_A6": c6,
        "A_kcal": a_pref,
        "E_rep_contact_kcal": a_exp_negx,
        "E_disp_contact_kcal": -c6 * f6 / (rc ** 6),
        "U_contact_kcal": u_contact,
        "U_prime_contact": u_prime,
    }


def clausius_mossotti_eps_inf(rho_w: float, alpha_w_A3: float) -> Tuple[float, float]:
    phi = (4.0 * math.pi / 3.0) * rho_w * alpha_w_A3
    assert 0.0 < phi < 1.0, f"Invalid Clausius-Mossotti packing fraction phi={phi}"
    return phi, (1.0 + 2.0 * phi) / (1.0 - phi)


def kirkwood_frohlich_eps(eps_inf: float, y_kf: float) -> float:
    f_term = y_kf * ((eps_inf + 2.0) ** 2)
    b_q = eps_inf + f_term
    return (b_q + math.sqrt(b_q * b_q + 8.0 * eps_inf * eps_inf)) / 4.0


def _solve_clr_eq(c: float, r: float = 6.0) -> float:
    if c * r <= 4.0:
        return 0.0
    lo, hi = 1e-9, max(1.0, c * r)
    for _ in range(120):
        mid = 0.5 * (lo + hi)
        if c * float(i1(mid) / i0(mid)) - 2.0 * mid / r > 0.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def _clr_V(k: float, c: float, r: float = 6.0) -> float:
    return (k * k) / r - c * math.log(float(i0(k)))


def _rk4_water_clr(k0: float, c_target: float, lam_w: float, r: float = 6.0, dt: float = 0.5, steps: int = 400) -> Dict[str, Any]:
    def _F(k: float) -> float:
        return lam_w * _clr_V(k, c_target, r)

    def _drift(k: float) -> float:
        return c_target * float(i1(k) / i0(k)) - 2.0 * k / r

    k = float(k0)
    f_prev = _F(k)
    max_df = -1e9
    for _ in range(steps):
        k1 = _drift(k)
        k2 = _drift(max(0.0, k + 0.5 * dt * k1))
        k3 = _drift(max(0.0, k + 0.5 * dt * k2))
        k4 = _drift(max(0.0, k + dt * k3))
        k = max(0.0, k + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4))
        f_cur = _F(k)
        max_df = max(max_df, f_cur - f_prev)
        f_prev = f_cur
    return {"k_start": float(k0), "k_end": float(k), "f_end": float(f_prev), "max_step_dF": float(max_df)}


# =============================================================================
# Exact Analytical Minkowski Functionals (A_vdW, H_vdW, chi) via Conformal Arcs
# =============================================================================

def _stereo_arc_solid_and_len(a: float, b: float, rho: float, sa: float, t1: float, t2: float) -> Tuple[float, float]:
    """Exact solid angle contribution AND exact 3D unit-sphere arc length on circle j
    via the exact conformal identity 2*rho / sqrt(A^2 - B^2) = sin(alpha)."""
    dt = t2 - t1
    if dt <= 1e-15:
        return 0.0, 0.0
    c = math.hypot(a, b)
    A = 1.0 + c * c + rho * rho
    B = 2.0 * c * rho
    disc = math.sqrt(max((1.0 + (c - rho) ** 2) * (1.0 + (c + rho) ** 2), 1e-30))
    coef = (rho * rho - c * c - 1.0) / disc
    if dt >= 2.0 * math.pi - 1e-13:
        return 2.0 * math.pi * (1.0 + coef), 2.0 * math.pi * sa
    if c < 1e-14:
        return dt * (1.0 + coef), dt * sa
    phi0 = math.atan2(b, a)
    k = math.sqrt((A - B) / (A + B))

    def _F(s: float) -> float:
        turns = math.floor((s + math.pi) / (2.0 * math.pi))
        hw = 0.5 * (s - turns * 2.0 * math.pi)
        return 2.0 * (math.atan2(k * math.sin(hw), math.cos(hw)) + turns * math.pi)

    dF = _F(t2 - phi0) - _F(t1 - phi0)
    return dt + coef * dF, sa * dF


def _power_center(pts: np.ndarray, r2: np.ndarray) -> Tuple[Optional[np.ndarray], float]:
    """Exact minimum-norm point p in affine hull of pts with equal power ||p - pts[i]||^2 - r2[i] = w."""
    if len(pts) == 1:
        return pts[0].copy(), -float(r2[0])
    p0 = pts[0]
    D = pts[1:] - p0[None, :]
    G = 2.0 * (D @ D.T)
    rhs = np.sum(D * D, axis=1) - r2[1:] + r2[0]
    try:
        alpha = np.linalg.solve(G, rhs)
    except np.linalg.LinAlgError:
        return None, float("inf")
    p = p0 + D.T @ alpha
    return p, float(np.sum((p - p0) ** 2) - r2[0])


def exact_ball_union_euler_char(C: np.ndarray, R: np.ndarray) -> int:
    """Exact Euler characteristic chi(U_i B(C[i], R[i])) via Edelsbrunner Weighted Alpha Complex
    (apex-lifted regular triangulation + Gabriel power-center test across 0D/1D/2D/3D spans)."""
    C = np.asarray(C, dtype=np.float64)
    R = np.asarray(R, dtype=np.float64)
    n = len(R)
    if n == 0:
        return 0
    keep = []
    for i in range(n):
        covered = False
        for j in range(n):
            if i == j:
                continue
            d = float(np.linalg.norm(C[i] - C[j]))
            if d + R[i] < R[j] + 1e-12:
                if d < 1e-12 and abs(R[i] - R[j]) < 1e-12 and i < j:
                    continue
                covered = True
                break
        if not covered:
            keep.append(i)
    C = C[keep]; R = R[keep]; n = len(R)
    if n == 1:
        return 1

    mu = C.mean(axis=0)
    X = C - mu[None, :]
    _, s, vt = np.linalg.svd(X, full_matrices=False)
    dim = int(np.sum(s > 1e-9))
    if dim == 0:
        return 1
    P = X @ vt[:dim].T
    R2 = R * R
    if dim == 1:
        ivs = sorted((float(P[i, 0] - R[i]), float(P[i, 0] + R[i])) for i in range(n))
        mg = [list(ivs[0])]
        for lo, hi in ivs[1:]:
            if lo <= mg[-1][1] + 1e-12:
                mg[-1][1] = max(mg[-1][1], hi)
            else:
                mg.append([lo, hi])
        return len(mg)

    z = np.sum(P * P, axis=1) - R2
    span2 = max(1.0, float(np.max(np.sum(P * P, axis=1))))
    apex = np.zeros(dim + 1, dtype=np.float64)
    apex[-1] = float(np.max(z)) + 10.0 * span2
    lifted = np.vstack([np.column_stack([P, z]), apex[None, :]])
    hull = ConvexHull(lifted, qhull_options="Qt")
    top_simplices = [
        tuple(sorted(int(v) for v in simplex))
        for simplex, eq in zip(hull.simplices, hull.equations)
        if (n not in simplex) and (eq[-2] < -1e-12)
    ]
    simplices_by_k = [set() for _ in range(dim + 1)]
    for ts in top_simplices:
        for k in range(dim + 1):
            for sub in itertools.combinations(ts, k + 1):
                simplices_by_k[k].add(sub)
    alpha_by_k = [set() for _ in range(dim + 1)]
    for k in range(dim, -1, -1):
        if k < dim:
            for sup in alpha_by_k[k + 1]:
                for sub in itertools.combinations(sup, k + 1):
                    alpha_by_k[k].add(sub)
        for sig in simplices_by_k[k]:
            if sig in alpha_by_k[k]:
                continue
            idxs = list(sig)
            pc, w = _power_center(P[idxs], R2[idxs])
            if pc is None or w > 1e-11:
                continue
            pw_all = np.sum((P - pc[None, :]) ** 2, axis=1) - R2
            mask = np.ones(n, dtype=bool)
            mask[idxs] = False
            if np.any(pw_all[mask] < w - 1e-9):
                continue
            alpha_by_k[k].add(sig)
    return int(sum(((-1) ** k) * len(alpha_by_k[k]) for k in range(dim + 1)))


def exact_union_minkowski_A_H(C: np.ndarray, R: np.ndarray) -> Tuple[float, float, float, float, int]:
    """Exact analytical surface area A, integrated mean curvature H (smooth + exact concave
    seams), H_sph, H_seam, and exact Euler characteristic chi of union_i B(C[i], R[i])."""
    C = np.asarray(C, dtype=np.float64)
    R = np.asarray(R, dtype=np.float64)
    chi = exact_ball_union_euler_char(C, R)
    # Deduplicate coincident equal balls so identical spheres never mutually cancel to zero
    keep_idx = []
    for i in range(len(R)):
        dup = False
        for j in range(i):
            if float(np.linalg.norm(C[i] - C[j])) < 1e-12 and abs(float(R[i] - R[j])) < 1e-12:
                dup = True
                break
        if not dup:
            keep_idx.append(i)
    C = C[keep_idx]; R = R[keep_idx]
    n = len(R)
    dm = np.sqrt(np.sum((C[:, None, :] - C[None, :, :]) ** 2, axis=-1))
    A_tot = 0.0
    H_sph = 0.0
    H_seam = 0.0
    TWO_PI = 2.0 * math.pi

    for i in range(n):
        Ri = float(R[i])
        ci = C[i]
        nbr = np.flatnonzero((dm[i] < (Ri + R)) & (np.arange(n) != i))
        if len(nbr) == 0:
            A_tot += 4.0 * math.pi * Ri * Ri
            H_sph += 4.0 * math.pi * Ri
            continue
        cn, rn = C[nbr], R[nbr]
        dv = cn - ci[None, :]
        d = np.sqrt(np.sum(dv * dv, axis=1))
        if np.any(d + Ri <= rn + 1e-12):
            continue
        keep = (d > 1e-12) & (d < Ri + rn - 1e-12) & (d + rn > Ri + 1e-12)
        if not np.any(keep):
            A_tot += 4.0 * math.pi * Ri * Ri
            H_sph += 4.0 * math.pi * Ri
            continue
        dv, d, rn = dv[keep], d[keep], rn[keep]
        U = dv / d[:, None]
        CA = np.clip((Ri * Ri + d * d - rn * rn) / (2.0 * Ri * d), -1.0, 1.0)
        uniq = []
        for idx in range(len(CA)):
            if not any(float(np.dot(U[idx], U[u])) > 1.0 - 1e-12 and abs(float(CA[idx] - CA[u])) < 1e-11 for u in uniq):
                uniq.append(idx)
        U, CA, d, rn = U[uniq], CA[uniq], d[uniq], rn[uniq]
        SA = np.sqrt(np.maximum(0.0, 1.0 - CA * CA))
        m = len(CA)
        if m == 1:
            om = 2.0 * math.pi * (1.0 + float(CA[0]))
            A_tot += Ri * Ri * om
            H_sph += Ri * om
            beta = math.acos(max(-1.0, min(1.0, (Ri * Ri + float(rn[0]) ** 2 - float(d[0]) ** 2) / (2.0 * Ri * float(rn[0])))))
            H_seam -= 0.25 * beta * (2.0 * math.pi * Ri * float(SA[0]))
            continue

        # Select best-conditioned covered projection pole across ALL m cap centers (plus ring/sphere search)
        best_gap = -1.0
        N_pole = U[0].copy()
        for q_i in range(m):
            cand = U[q_i]
            gap = float(np.min(np.abs(U @ cand - CA)))
            if gap > best_gap:
                best_gap, N_pole = gap, cand.copy()
        if best_gap < 5e-2:
            for q_i in range(m):
                u0 = U[q_i]
                ref = np.array([1.0, 0.0, 0.0]) if abs(u0[0]) < 0.8 else np.array([0.0, 1.0, 0.0])
                e1 = np.cross(u0, ref); e1 /= np.linalg.norm(e1); e2 = np.cross(u0, e1)
                a0 = math.acos(float(CA[q_i]))
                for step in range(1, 64):
                    r_ang = min(0.5 * a0, 0.05 * (step / 8.0))
                    phi = step * 2.399963229728653
                    cand = math.cos(r_ang) * u0 + math.sin(r_ang) * (math.cos(phi) * e1 + math.sin(phi) * e2)
                    cand /= np.linalg.norm(cand)
                    if float(cand @ u0) <= float(CA[q_i]) + 1e-5:
                        continue
                    gap = float(np.min(np.abs(U @ cand - CA)))
                    if gap > best_gap:
                        best_gap, N_pole = gap, cand
                    if best_gap > 0.15:
                        break
                if best_gap > 0.15:
                    break
            if best_gap < 5e-2:
                golden = math.pi * (3.0 - math.sqrt(5.0))
                for k in range(256):
                    z = 1.0 - 2.0 * (k + 0.5) / 256.0
                    r_xy = math.sqrt(max(0.0, 1.0 - z * z))
                    cand = np.array([r_xy * math.cos(golden * k), r_xy * math.sin(golden * k), z])
                    dots = U @ cand
                    if np.any(dots > CA + 1e-5):
                        gap = float(np.min(np.abs(dots - CA)))
                        if gap > best_gap:
                            best_gap, N_pole = gap, cand

        ref = np.array([1.0, 0.0, 0.0]) if abs(N_pole[0]) < 0.8 else np.array([0.0, 1.0, 0.0])
        ex = np.cross(N_pole, ref); ex /= np.linalg.norm(ex); ey = np.cross(N_pole, ex)
        ux, uy, uz = U @ ex, U @ ey, U @ N_pole
        Dj = CA - uz
        a, b_c, rho, is_outer = ux / Dj, uy / Dj, SA / np.abs(Dj), Dj < 0.0
        om = 0.0
        for j in range(m):
            aj, bj, rj, sj = float(a[j]), float(b_c[j]), float(rho[j]), float(SA[j])
            blocked, fb = [], False
            for k in range(m):
                if k == j:
                    continue
                ak, bk, rk = float(a[k]), float(b_c[k]), float(rho[k])
                dist = math.hypot(ak - aj, bk - bj)
                if not is_outer[k]:
                    if dist >= rj + rk - 1e-13:
                        continue
                    if dist + rj <= rk + 1e-13:
                        fb = True; break
                    if dist + rk <= rj + 1e-13:
                        continue
                    g = math.acos(max(-1.0, min(1.0, (rj * rj + dist * dist - rk * rk) / (2.0 * rj * dist))))
                    p = math.atan2(bk - bj, ak - aj); lo, hi = p - g, p + g
                else:
                    if dist + rj <= rk - 1e-13:
                        continue
                    if dist >= rj + rk - 1e-13 or dist + rk <= rj + 1e-13:
                        fb = True; break
                    g = math.acos(max(-1.0, min(1.0, (rj * rj + dist * dist - rk * rk) / (2.0 * rj * dist))))
                    p = math.atan2(bk - bj, ak - aj); lo, hi = p + g, p - g + TWO_PI
                lo_m, span = lo % TWO_PI, hi - lo
                if span >= TWO_PI - 1e-13:
                    fb = True; break
                if span <= 1e-13:
                    continue
                if lo_m + span <= TWO_PI:
                    blocked.append((lo_m, lo_m + span))
                else:
                    blocked.append((lo_m, TWO_PI)); blocked.append((0.0, lo_m + span - TWO_PI))
            if fb:
                continue
            sgn = 1.0 if is_outer[j] else -1.0
            beta = math.acos(max(-1.0, min(1.0, (Ri * Ri + float(rn[j]) ** 2 - float(d[j]) ** 2) / (2.0 * Ri * float(rn[j])))))
            if not blocked:
                da, dl = _stereo_arc_solid_and_len(aj, bj, rj, sj, 0.0, TWO_PI)
                om += sgn * da
                H_seam -= 0.25 * beta * Ri * dl
                continue
            blocked.sort()
            merged = [list(blocked[0])]
            for lo, hi in blocked[1:]:
                if lo <= merged[-1][1] + 1e-13:
                    merged[-1][1] = max(merged[-1][1], hi)
                else:
                    merged.append([lo, hi])
            cur = 0.0
            for lo, hi in merged:
                if lo > cur + 1e-13:
                    da, dl = _stereo_arc_solid_and_len(aj, bj, rj, sj, cur, lo)
                    om += sgn * da
                    H_seam -= 0.25 * beta * Ri * dl
                cur = max(cur, hi)
            if cur < TWO_PI - 1e-13:
                da, dl = _stereo_arc_solid_and_len(aj, bj, rj, sj, cur, TWO_PI)
                om += sgn * da
                H_seam -= 0.25 * beta * Ri * dl
        om = max(0.0, min(4.0 * math.pi, om))
        A_tot += Ri * Ri * om
        H_sph += Ri * om
    return A_tot, H_sph + H_seam, H_sph, H_seam, chi


# =============================================================================
# Full E(3)-Invariant Intrinsic-Frame Ray-Interval Integrator (CFA + R6 + TT)
# =============================================================================

def intrinsic_frame(xyz: np.ndarray, idx: int) -> Tuple[np.ndarray, bool]:
    n = len(xyz)
    origin = xyz[idx]
    e3 = None
    for j in range(n):
        if j == idx:
            continue
        v = xyz[j] - origin
        nv = float(np.linalg.norm(v))
        if nv > 1e-8:
            e3 = v / nv
            break
    if e3 is None:
        return np.eye(3, dtype=np.float64), True
    e1 = None
    for j in range(n):
        if j == idx:
            continue
        v = xyz[j] - origin
        vp = v - float(np.dot(v, e3)) * e3
        nvp = float(np.linalg.norm(vp))
        if nvp > 1e-6:
            e1 = vp / nvp
            break
    if e1 is None:
        ref = np.array([1.0, 0.0, 0.0]) if abs(e3[0]) < 0.8 else np.array([0.0, 1.0, 0.0])
        e1 = np.cross(e3, ref); e1 /= np.linalg.norm(e1)
        return np.column_stack([e1, np.cross(e3, e1), e3]), True
    return np.column_stack([e1, np.cross(e3, e1), e3]), False


def ray_born_cfa_and_r6(xyz: np.ndarray, radii: np.ndarray, idx: int, n_rays: int = 2048) -> Tuple[float, float]:
    """Exact ray-interval CFA (1/B_CFA) and Grycuk R6 (1/B_R6^3) Born integrals on [R_i, inf)."""
    n = len(radii)
    Ri = float(radii[idx])
    if n == 1:
        return 1.0 / Ri, 1.0 / (Ri ** 3)
    Q, is_col = intrinsic_frame(xyz, idx)
    if is_col:
        bd, wts = (GL_DIRS_2048, GL_WTS_2048) if n_rays == 2048 else (GL_DIRS_4096, GL_WTS_4096)
    else:
        bd = RAYS_2048 if n_rays == 2048 else RAYS_4096
        wts = np.full(len(bd), 1.0 / len(bd), dtype=np.float64)
    dirs = bd @ Q.T
    nbr = [k for k in range(n) if k != idx]
    C = xyz[nbr] - xyz[idx][None, :]
    q_arr = np.sum(C * C, axis=1) - radii[nbr] ** 2
    P = dirs @ C.T
    disc = P * P - q_arr[None, :]
    sd = np.sqrt(np.maximum(0.0, disc))
    rlo, rhi = P - sd, P + sd
    act = (disc > 0.0) & (rhi > Ri)
    a4 = a6 = 0.0
    for m in range(len(dirs)):
        wm = float(wts[m])
        ks = np.flatnonzero(act[m])
        if len(ks) == 0:
            a4 += wm / Ri
            a6 += wm / (Ri ** 3)
            continue
        cur = Ri
        for lo, hi in sorted((max(Ri, float(rlo[m, k])), float(rhi[m, k])) for k in ks):
            if lo > cur + 1e-13:
                a4 += wm * (1.0 / cur - 1.0 / lo)
                a6 += wm * (1.0 / (cur ** 3) - 1.0 / (lo ** 3))
            if hi > cur:
                cur = hi
        a4 += wm / cur
        a6 += wm / (cur ** 3)
    return a4, a6


def ray_tt_shell_integrals(
    xyz: np.ndarray, radii: np.ndarray, idx: int, b_o_ang: float, b_h_ang: float, n_rays: int = 2048
) -> Tuple[float, float, float, float]:
    """Exact ray-interval Tang-Toennies dispersion (I_disp_O, I_disp_H) AND Born-Mayer
    Pauli repulsion (I_rep_O, I_rep_H) integrals on [R_SAS,i, inf)."""
    n = len(radii)
    Ri = float(radii[idx])
    if n == 1:
        return (
            4.0 * math.pi * w6_tail_scalar(b_o_ang, Ri),
            4.0 * math.pi * w6_tail_scalar(b_h_ang, Ri),
            4.0 * math.pi * e2_tail_scalar(b_o_ang, Ri),
            4.0 * math.pi * e2_tail_scalar(b_h_ang, Ri),
        )
    Q, is_col = intrinsic_frame(xyz, idx)
    if is_col:
        bd, wts = (GL_DIRS_2048, GL_WTS_2048) if n_rays == 2048 else (GL_DIRS_4096, GL_WTS_4096)
    else:
        bd = RAYS_2048 if n_rays == 2048 else RAYS_4096
        wts = np.full(len(bd), 1.0 / len(bd), dtype=np.float64)
    dirs = bd @ Q.T
    nbr = [k for k in range(n) if k != idx]
    C = xyz[nbr] - xyz[idx][None, :]
    q_arr = np.sum(C * C, axis=1) - radii[nbr] ** 2
    P = dirs @ C.T
    disc = P * P - q_arr[None, :]
    sd = np.sqrt(np.maximum(0.0, disc))
    rlo, rhi = P - sd, P + sd
    act = (disc > 0.0) & (rhi > Ri)
    io = ih = eo = eh = 0.0
    for m in range(len(dirs)):
        wm = float(wts[m])
        ks = np.flatnonzero(act[m])
        if len(ks) == 0:
            io += wm * w6_tail_scalar(b_o_ang, Ri)
            ih += wm * w6_tail_scalar(b_h_ang, Ri)
            eo += wm * e2_tail_scalar(b_o_ang, Ri)
            eh += wm * e2_tail_scalar(b_h_ang, Ri)
            continue
        cur = Ri
        for lo, hi in sorted((max(Ri, float(rlo[m, k])), float(rhi[m, k])) for k in ks):
            if lo > cur + 1e-13:
                io += wm * (w6_tail_scalar(b_o_ang, cur) - w6_tail_scalar(b_o_ang, lo))
                ih += wm * (w6_tail_scalar(b_h_ang, cur) - w6_tail_scalar(b_h_ang, lo))
                eo += wm * (e2_tail_scalar(b_o_ang, cur) - e2_tail_scalar(b_o_ang, lo))
                eh += wm * (e2_tail_scalar(b_h_ang, cur) - e2_tail_scalar(b_h_ang, lo))
            if hi > cur:
                cur = hi
        io += wm * w6_tail_scalar(b_o_ang, cur)
        ih += wm * w6_tail_scalar(b_h_ang, cur)
        eo += wm * e2_tail_scalar(b_o_ang, cur)
        eh += wm * e2_tail_scalar(b_h_ang, cur)
    f4 = 4.0 * math.pi
    return f4 * io, f4 * ih, f4 * eo, f4 * eh


# =============================================================================
# Block 1: Water, RSPT Morphometric Coeffs, Living Curved CLR & Pair Force Balance
# =============================================================================

def compute_block1_water_and_rspt(b1_stagea: Dict[str, Any], b2_stagea: Dict[str, Any]) -> Dict[str, Any]:
    kbt = KB_KCAL_PER_MOL_K * T_PHYS_K
    r_oo = float(b2_stagea["dimer"]["R_OO_ang"])
    a_w = r_oo * r_oo
    rho_sc = 1.0 / (r_oo ** 3)
    rho_tet = (3.0 * math.sqrt(3.0)) / (8.0 * (r_oo ** 3))
    u2_cp = abs(float(b2_stagea["dimer_matched_631Ggeom"]["dE_CP_kcal"]))
    u4_cp = abs(float(b2_stagea["clusters"]["H2O_4"]["dE_per_HB_CP_kcal"]))
    df_surf_cp = 0.5 * max(0.0, u4_cp - u2_cp) + kbt * math.log(4.0 / 3.0)
    gamma_cp = df_surf_cp / a_w

    # Living water-network CliffordCLR calibration & RK4 convergence
    r_bulk, c_bulk, c_surf = 6.0, 5.0 / 6.0, 5.0 / 8.0
    k_bulk = _solve_clr_eq(c_bulk, r_bulk)
    k_surf = _solve_clr_eq(c_surf, r_bulk)
    v_bulk = _clr_V(k_bulk, c_bulk, r_bulk)
    lam_w_cp = df_surf_cp / (-v_bulk)
    ode_des = _rk4_water_clr(k_bulk, c_surf, lam_w_cp, r=r_bulk)
    ode_heal = _rk4_water_clr(ode_des["k_end"], c_bulk, lam_w_cp, r=r_bulk)
    ode_zero_ctrl = _rk4_water_clr(0.0, c_bulk, lam_w_cp, r=r_bulk)

    # Living vs frozen-bulk curved-interface CliffordCLR test across spherical radii
    curved_clr_rows = []
    for R_s in CURVED_RADII_TEST:
        f_blk = 0.5 * (1.0 - r_oo / (2.0 * R_s))
        c_loc = c_bulk * (1.0 - 0.5 * f_blk)
        k_loc = _solve_clr_eq(c_loc, r_bulk)
        df_liv = lam_w_cp * (_clr_V(k_loc, c_loc, r_bulk) - v_bulk)
        df_frz = lam_w_cp * (_clr_V(k_bulk, c_loc, r_bulk) - v_bulk)
        curved_clr_rows.append({
            "R_SAS_ang": R_s,
            "f_block": f_blk,
            "c_local": c_loc,
            "K_eq_living": k_loc,
            "dF_living_kcal": df_liv,
            "dF_frozen_bulk_kcal": df_frz,
            "living_lt_frozen": bool(df_liv < df_frz),
        })

    # Complete Clausius-Mossotti + Kirkwood-Frohlich dielectric & exact RSPT coeffs per arm
    mu_w_D = float(b2_stagea["monomer"]["multipoles_esp"]["dipole_debye"])
    g_k = 7.0 / 3.0
    mu2_over_kbt_A3 = (mu_w_D * mu_w_D) * 1e-12 / (KB_ERG_PER_K * T_PHYS_K)
    y_kf_tet = (4.0 * math.pi / 9.0) * rho_tet * g_k * mu2_over_kbt_A3
    y_kf_sc = (4.0 * math.pi / 9.0) * rho_sc * g_k * mu2_over_kbt_A3

    by_arm: Dict[str, Any] = {}
    for arm_name in ("living", "frozen"):
        el = b1_stagea["arms"][arm_name]["elements"]
        pr = b1_stagea["arms"][arm_name]["pairs"]
        rw = float(el["8"]["R_vdW_ang"])
        y_pack = (4.0 * math.pi / 3.0) * rho_tet * (rw ** 3)
        c0 = -kbt * math.log(1.0 - y_pack)
        c1 = (3.0 * y_pack * kbt) / (4.0 * math.pi * (1.0 - y_pack) * rw)
        alpha_w_A3 = (float(el["8"]["alpha_kw_au"]) + 2.0 * float(el["1"]["alpha_kw_au"])) * (BOHR_TO_ANG ** 3)
        phi_tet, eps_inf_tet = clausius_mossotti_eps_inf(rho_tet, alpha_w_A3)
        phi_sc, eps_inf_sc = clausius_mossotti_eps_inf(rho_sc, alpha_w_A3)
        eps_w_tet = kirkwood_frohlich_eps(eps_inf_tet, y_kf_tet)
        eps_w_sc = kirkwood_frohlich_eps(eps_inf_sc, y_kf_sc)

        pair_fb: Dict[str, Any] = {}
        for s in ("H", "C", "N", "O", "P", "S"):
            for w in ("O", "H"):
                pk = f"{s}-{w}" if f"{s}-{w}" in pr else f"{w}-{s}"
                pair_fb[f"{s}-{w}"] = tt_pair_force_balance(pr[pk])

        by_arm[arm_name] = {
            "R_w_vdW_ang": rw,
            "y_packing_tet": y_pack,
            "rspt_c0_kcal": c0,
            "rspt_c1_kcal_per_A": c1,
            "rspt_c2_gamma_CP_kcal_per_A2": gamma_cp,
            "alpha_water_A3": alpha_w_A3,
            "phi_CM_tet": phi_tet,
            "eps_inf_tet": eps_inf_tet,
            "n_optical_tet": math.sqrt(eps_inf_tet),
            "eps_w_tet": eps_w_tet,
            "eps_w_sc": eps_w_sc,
            "tt_pair_force_balance": pair_fb,
        }

    dl = by_arm["living"]
    return {
        "schema": "rung31_stageA3_block1_water_rspt_v1_0",
        "T_K": T_PHYS_K,
        "kBT_kcal": kbt,
        "R_OO_polished_ang": r_oo,
        "R_crit_LCW_ang": 2.5 * r_oo,
        "u2_CP_matched_kcal": u2_cp,
        "u4_CP_per_HB_kcal": u4_cp,
        "dF_surf_CP_kcal": df_surf_cp,
        "gamma_CP_kcal_per_A2": gamma_cp,
        "gamma_CP_mN_per_m": gamma_cp * 694.77,
        "rho_tet_A_inv3": rho_tet,
        "rho_sc_A_inv3": rho_sc,
        "mu_water_esp_D": mu_w_D,
        "g_Kirkwood_tetrahedral": g_k,
        "y_KF_tet": y_kf_tet,
        "eps_inf_tet": dl["eps_inf_tet"],
        "n_optical_tet": dl["n_optical_tet"],
        "eps_w_tet": dl["eps_w_tet"],
        "y_packing_tet": dl["y_packing_tet"],
        "rspt_c0_kcal": dl["rspt_c0_kcal"],
        "rspt_c1_kcal_per_A": dl["rspt_c1_kcal_per_A"],
        "by_arm": by_arm,
        "living_water_clr_CP": {
            "r_bulk": r_bulk, "c_bulk": c_bulk, "c_surf": c_surf,
            "K_bulk": k_bulk, "K_surf": k_surf, "V_bulk": v_bulk,
            "Lambda_w_CP_kcal": lam_w_cp,
            "ode_bulk_to_wall": ode_des,
            "ode_wall_to_bulk": ode_heal,
            "ode_wall_exact_zero_control": ode_zero_ctrl,
            "curved_interface_living_vs_frozen": curved_clr_rows,
        },
    }


# =============================================================================
# Block 2: Exact Morphometric RSPT + Force-Balanced TT-vdW + Grycuk R6-GB
# =============================================================================

def eval_species_stageA3(
    xyz_ang: np.ndarray, symbols: List[str], q_esp: np.ndarray,
    atom_arm: Dict[str, Any], b1_arm: Dict[str, Any],
    gamma_cp: float, rho_w: float, sasa_tot_exact: float, n_rays: int = 2048,
) -> Dict[str, Any]:
    n = len(symbols)
    Z = np.array([Z_MAP[s] for s in symbols], dtype=np.int32)
    el = atom_arm["elements"]
    rw = float(b1_arm["R_w_vdW_ang"])
    c0 = float(b1_arm["rspt_c0_kcal"])
    c1 = float(b1_arm["rspt_c1_kcal_per_A"])
    eps_w = float(b1_arm["eps_w_tet"])
    pfb = b1_arm["tt_pair_force_balance"]

    r_vdw = np.array([float(el[str(int(z))]["R_vdW_ang"]) for z in Z], dtype=np.float64)
    r_sas = r_vdw + rw

    # 1. Exact analytical Minkowski functionals of K_vdW
    a_vdw, h_vdw, h_sph, h_seam, chi = exact_union_minkowski_A_H(xyz_ang, r_vdw)
    w_cav_rspt = c0 * chi + c1 * h_vdw + gamma_cp * a_vdw
    dg_cav_flat_sas = gamma_cp * sasa_tot_exact

    # 2. Exact ray-interval Born radii (CFA & Grycuk R6) + force-balanced TT shell (rep + disp)
    b_cfa = np.zeros(n, dtype=np.float64)
    b_r6 = np.zeros(n, dtype=np.float64)
    dg_disp = 0.0
    dg_rep = 0.0
    for i in range(n):
        s_i = SYM_MAP[int(Z[i])]
        po = pfb[f"{s_i}-O"]
        ph = pfb[f"{s_i}-H"]
        a4, a6 = ray_born_cfa_and_r6(xyz_ang, r_vdw, i, n_rays=n_rays)
        b_cfa[i] = 1.0 / a4
        b_r6[i] = a6 ** (-1.0 / 3.0)
        io, ih, eo, eh = ray_tt_shell_integrals(xyz_ang, r_sas, i, po["b_ang_inv"], ph["b_ang_inv"], n_rays=n_rays)
        dg_disp += -rho_w * (po["C6_kcal_A6"] * io + 2.0 * ph["C6_kcal_A6"] * ih)
        dg_rep += rho_w * (po["A_kcal"] * eo + 2.0 * ph["A_kcal"] * eh)

    dg_vdw = dg_disp + dg_rep

    # 3. Still Generalized Born electrostatics (both R6 primary and CFA ablation)
    pref = -0.5 * (1.0 - 1.0 / eps_w) * COULOMB_KCAL_ANG
    dg_gb_r6 = 0.0
    dg_gb_cfa = 0.0
    for i in range(n):
        for j in range(n):
            r2 = float(np.sum((xyz_ang[i] - xyz_ang[j]) ** 2))
            bb6 = b_r6[i] * b_r6[j]
            bb4 = b_cfa[i] * b_cfa[j]
            dg_gb_r6 += pref * float(q_esp[i]) * float(q_esp[j]) / math.sqrt(r2 + bb6 * math.exp(-r2 / (4.0 * bb6)))
            dg_gb_cfa += pref * float(q_esp[i]) * float(q_esp[j]) / math.sqrt(r2 + bb4 * math.exp(-r2 / (4.0 * bb4)))

    # 3-step causal ablation ladder + full Stage A.3
    dg_stagea2 = dg_cav_flat_sas + dg_disp + dg_gb_cfa
    dg_step1_rspt = w_cav_rspt + dg_disp + dg_gb_cfa
    dg_step2_tt_rep = w_cav_rspt + dg_vdw + dg_gb_cfa
    dg_a3 = w_cav_rspt + dg_vdw + dg_gb_r6

    return {
        "chi_vdW": int(chi),
        "A_vdW_A2": a_vdw,
        "H_vdW_A": h_vdw,
        "H_sph_A": h_sph,
        "H_seam_A": h_seam,
        "sasa_total_A2": sasa_tot_exact,
        "born_radii_CFA_ang": b_cfa.tolist(),
        "born_radii_R6_ang": b_r6.tolist(),
        "min_B_R6_minus_R_vdW_ang": float(np.min(b_r6 - r_vdw)),
        "min_B_CFA_minus_B_R6_ang": float(np.min(b_cfa - b_r6)),
        "W_cav_RSPT_kcal": w_cav_rspt,
        "dG_cav_flat_SAS_kcal": dg_cav_flat_sas,
        "dG_disp_shell_kcal": dg_disp,
        "dG_rep_shell_kcal": dg_rep,
        "dG_vdW_TT_shell_kcal": dg_vdw,
        "dG_elec_CFA_GB_kcal": dg_gb_cfa,
        "dG_elec_R6_GB_kcal": dg_gb_r6,
        "ablation_stageA2_kcal": dg_stagea2,
        "ablation_step1_RSPT_only_kcal": dg_step1_rspt,
        "ablation_step2_RSPT_plus_TTrep_kcal": dg_step2_tt_rep,
        "dG_hyd_A3_kcal": dg_a3,
    }


def _n14_metrics(vals: List[float], exp: List[float]) -> Dict[str, float]:
    sp = spearmanr(vals, exp)
    resids = [v - e for v, e in zip(vals, exp)]
    return {
        "spearman_rho": float(sp.statistic),
        "spearman_p": float(sp.pvalue),
        "mae_kcal": fmean(abs(r) for r in resids),
        "mean_signed_residual_kcal": fmean(resids),
        "min_residual_kcal": min(resids),
        "max_residual_kcal": max(resids),
    }


def compute_block2_hydration_zero_point(
    b1_stagea: Dict[str, Any], b4_stagea: Dict[str, Any], b1_a3: Dict[str, Any]
) -> Dict[str, Any]:
    gamma_cp = float(b1_a3["gamma_CP_kcal_per_A2"])
    rho_tet = float(b1_a3["rho_tet_A_inv3"])

    rx, ry, rz = 1.20, 1.23, 0.71
    R_rot = (
        np.array([[1, 0, 0], [0, math.cos(rx), -math.sin(rx)], [0, math.sin(rx), math.cos(rx)]])
        @ np.array([[math.cos(ry), 0, math.sin(ry)], [0, 1, 0], [-math.sin(ry), 0, math.cos(ry)]])
        @ np.array([[math.cos(rz), -math.sin(rz), 0], [math.sin(rz), math.cos(rz), 0], [0, 0, 1]])
    )
    R_ref = R_rot @ np.diag([1.0, -1.0, 1.0])
    t_test = np.array([3.7, -2.4, 5.1], dtype=np.float64)

    def _run_arm(arm_name: str, check_conv_and_e3: bool) -> Dict[str, Any]:
        atom_arm = b1_stagea["arms"][arm_name]
        b1_arm = b1_a3["by_arm"][arm_name]
        by_species: Dict[str, Any] = {}
        max_e3 = {"A_vdW": 0.0, "H_vdW": 0.0, "W_cav_RSPT": 0.0, "dG_vdW": 0.0, "dG_R6_GB": 0.0}
        max_quad_diff = 0.0
        min_r6_minus_rvdw = 1e9
        min_cfa_minus_r6 = 1e9

        for aa in sorted(b4_stagea["species"].keys()):
            sp = b4_stagea["species"][aa]
            xyz = np.asarray(sp["xyz_ang"], dtype=np.float64)
            q_esp = np.asarray(sp["q_esp"], dtype=np.float64)
            sasa_tot = float(sp[f"sasa_{arm_name}"]["sasa_total_A2"])
            res = eval_species_stageA3(xyz, sp["symbols"], q_esp, atom_arm, b1_arm, gamma_cp, rho_tet, sasa_tot, 2048)
            min_r6_minus_rvdw = min(min_r6_minus_rvdw, res["min_B_R6_minus_R_vdW_ang"])
            min_cfa_minus_r6 = min(min_cfa_minus_r6, res["min_B_CFA_minus_B_R6_ang"])
            if check_conv_and_e3:
                res_rot = eval_species_stageA3(xyz @ R_rot.T + t_test[None, :], sp["symbols"], q_esp, atom_arm, b1_arm, gamma_cp, rho_tet, sasa_tot, 2048)
                res_ref = eval_species_stageA3(xyz @ R_ref.T + t_test[None, :], sp["symbols"], q_esp, atom_arm, b1_arm, gamma_cp, rho_tet, sasa_tot, 2048)
                e3_sp = {}
                for tag, key in (
                    ("A_vdW", "A_vdW_A2"), ("H_vdW", "H_vdW_A"), ("W_cav_RSPT", "W_cav_RSPT_kcal"),
                    ("dG_vdW", "dG_vdW_TT_shell_kcal"), ("dG_R6_GB", "dG_elec_R6_GB_kcal"),
                ):
                    denom = max(1.0, abs(float(res[key])))
                    err = max(abs(res_rot[key] - res[key]), abs(res_ref[key] - res[key])) / denom
                    e3_sp[tag] = err
                    max_e3[tag] = max(max_e3[tag], err)
                res_4096 = eval_species_stageA3(xyz, sp["symbols"], q_esp, atom_arm, b1_arm, gamma_cp, rho_tet, sasa_tot, 4096)
                qdiff = abs(res_4096["dG_hyd_A3_kcal"] - res["dG_hyd_A3_kcal"])
                max_quad_diff = max(max_quad_diff, qdiff)
                res["e3_errors"] = e3_sp
                res["quad_2048_vs_4096_err_kcal"] = qdiff
            res["charge"] = int(sp["charge"])
            res["analog"] = sp["analog"]
            res["wolfenden_neutral14_kcal"] = ag.WOLFENDEN_NEUTRAL_14_KCAL.get(aa)
            by_species[aa] = res

        # Macroscopic alkane oil-water interfacial tension: gamma_CP + mean(dG_vdW^TT-shell / A_SAS)
        gamma_eff_a3 = fmean(
            (gamma_cp * by_species[a]["sasa_total_A2"] + by_species[a]["dG_vdW_TT_shell_kcal"]) / by_species[a]["sasa_total_A2"]
            for a in ALKANE_4
        )
        max_pos_n14 = max(max(by_species[a]["dG_hyd_A3_kcal"] for a in ag.NEUTRAL_14_ORDER), 1e-9)
        for aa in AA_ORDER_20:
            by_species[aa]["h_A3_norm"] = 0.0 if aa == "GLY" else max(0.0, by_species[aa]["dG_hyd_A3_kcal"]) / max_pos_n14

        n14_exp = [ag.WOLFENDEN_NEUTRAL_14_KCAL[a] for a in ag.NEUTRAL_14_ORDER]
        n14_a3 = [by_species[a]["dG_hyd_A3_kcal"] for a in ag.NEUTRAL_14_ORDER]
        n14_sasa = [by_species[a]["sasa_total_A2"] for a in ag.NEUTRAL_14_ORDER]
        m_a3 = _n14_metrics(n14_a3, n14_exp)
        sp_sa = spearmanr(n14_sasa, n14_exp)
        stagea_rho = float(b4_stagea["hydration_scale"][arm_name]["neutral14_benchmark"]["composite_spearman_rho"])

        # 3-step causal ablation decomposition on Wolfenden N14
        ablation = {
            "stageA2_baseline": _n14_metrics([by_species[a]["ablation_stageA2_kcal"] for a in ag.NEUTRAL_14_ORDER], n14_exp),
            "step1_RSPT_cavity_only": _n14_metrics([by_species[a]["ablation_step1_RSPT_only_kcal"] for a in ag.NEUTRAL_14_ORDER], n14_exp),
            "step2_RSPT_plus_TT_repulsion": _n14_metrics([by_species[a]["ablation_step2_RSPT_plus_TTrep_kcal"] for a in ag.NEUTRAL_14_ORDER], n14_exp),
            "step3_full_A3_plus_R6_GB": m_a3,
        }

        all_alkanes_pos = all(by_species[a]["dG_hyd_A3_kcal"] > 0.0 for a in ALKANE_4)
        all_polar7_neg = all(by_species[a]["dG_hyd_A3_kcal"] < 0.0 for a in POLAR_7)
        all_polar7_h_zero = all(by_species[a]["h_A3_norm"] == 0.0 for a in POLAR_7)
        max_ion_dg = max(by_species[a]["dG_hyd_A3_kcal"] for a in ag.IONIC_4_ORDER)
        min_n14_dg = min(by_species[a]["dG_hyd_A3_kcal"] for a in ag.NEUTRAL_14_ORDER)
        all_ions_h_zero = all(by_species[a]["h_A3_norm"] == 0.0 for a in ag.IONIC_4_ORDER)

        return {
            "gamma_CP_kcal_per_A2": gamma_cp,
            "gamma_eff_A3_kcal_per_A2": gamma_eff_a3,
            "gamma_eff_A3_mN_per_m": gamma_eff_a3 * 694.77,
            "max_neutral14_dG_kcal": max_pos_n14,
            "min_B_R6_minus_R_vdW_ang": min_r6_minus_rvdw,
            "min_B_CFA_minus_B_R6_ang": min_cfa_minus_r6,
            "max_e3_errors": max_e3 if check_conv_and_e3 else None,
            "max_e3_err_overall": max(max_e3.values()) if check_conv_and_e3 else None,
            "max_quad_2048_vs_4096_err_kcal": max_quad_diff if check_conv_and_e3 else None,
            "neutral14_benchmark": {
                "n": 14,
                "residues": list(ag.NEUTRAL_14_ORDER),
                **m_a3,
                "null_sasa_tot_spearman_rho": float(sp_sa.statistic),
                "null_sasa_tot_spearman_p": float(sp_sa.pvalue),
                "stageA_unbalanced_rho": stagea_rho,
                "beats_sasa_null": bool(m_a3["spearman_rho"] > abs(float(sp_sa.statistic))),
                "beats_stageA_unbalanced": bool(m_a3["spearman_rho"] > stagea_rho),
                "all_alkanes_4_positive": all_alkanes_pos,
                "all_polar_7_negative": all_polar7_neg,
                "all_polar_7_h_zero": all_polar7_h_zero,
            },
            "ablation_ladder_n14": ablation,
            "ionic4_separation": {
                "max_ion_dG_A3_kcal": max_ion_dg,
                "min_neutral14_dG_A3_kcal": min_n14_dg,
                "all_ions_below_minus40": bool(max_ion_dg < -40.0),
                "ions_strictly_below_neutrals": bool(max_ion_dg < min_n14_dg),
                "all_ions_h_zero": all_ions_h_zero,
            },
            "species": by_species,
        }

    return {
        "schema": "rung31_stageA3_block2_hydration_zero_point_v1_0",
        "arms": {
            "living": _run_arm("living", check_conv_and_e3=True),
            "frozen": _run_arm("frozen", check_conv_and_e3=False),
        },
    }


# =============================================================================
# Block 3: Locked Repeat Protein Transfer With Both Equal-Tension Isolation Arms
# =============================================================================

def compute_block3_transfer(
    b1_stagea: Dict[str, Any], b4_stagea: Dict[str, Any], b2_stagea2: Dict[str, Any], b2_a3: Dict[str, Any]
) -> Dict[str, Any]:
    from bend_model import properties
    from fit_angles import angles
    from funnel_model import initialize
    from hydration_calibrate import build_hydration_lib, compose_burial, eval_hydration_shell
    from tip_coarse import pose

    inputs = json.loads(gzip.decompress((HYD_DOC / "inputs.json.gz").read_bytes()))
    labels = json.loads(gzip.decompress((HYD_DOC / "labels.json.gz").read_bytes()))
    grd = json.loads(gzip.decompress((HYD_DOC / "graded.json.gz").read_bytes()))
    ntraj = json.loads(gzip.decompress((HYD_DOC / "native_trajectories.json.gz").read_bytes()))
    springs = np.array(inputs["springs"], dtype=np.float64)
    gcases = grd["cases"]

    seq_by_pid = {}
    for it, lab in zip(inputs["items"], labels["cases"]):
        seq_by_pid.setdefault(lab["target"].lower(), it["sequence"])

    nat_base_score = {pid: float(ntraj[pid]["neutral"]["score_common"]) for pid in ("1vii", "1crn", "1pgb")}
    nat_burial = {pid: float(ntraj[pid]["initial"]["terms"]["burial"]) for pid in ("1vii", "1crn", "1pgb")}
    nat_bb = {pid: np.asarray(ntraj[pid]["neutral"]["bb"], dtype=np.float64) for pid in ("1vii", "1crn", "1pgb")}
    nat_aa = {pid: np.array(seq_by_pid[pid], np.int32) for pid in ("1vii", "1crn", "1pgb")}
    dec_base_score = [float(gcases[i]["neutral"]["score_common"]) for i in range(len(inputs["items"]))]
    dec_burial = [float(gcases[i]["neutral"]["burial"]) for i in range(len(inputs["items"]))]

    breath_cache: List[Dict[str, Any]] = []
    with tempfile.TemporaryDirectory(prefix="stagea3_b3_") as td:
        td_p = Path(td)
        tlib = ac.compile_transfer_probe(td_p)
        hlib = build_hydration_lib(td_p)

        def _eval_breath(pid: str, grp: str, idx: int, seq: List[int], bb_in: Any) -> Dict[str, Any]:
            aa = np.array(seq, np.int32)
            n = len(aa)
            data = properties(aa)
            t = initialize(hlib, aa, data, springs, bb_in)
            xyz = np.ascontiguousarray(pose(aa, t), dtype=np.float64)
            theta = np.ascontiguousarray(angles(t["bb"]), dtype=np.float64)
            sh0 = eval_hydration_shell(hlib, aa, data, xyz, need_edges=True)
            b_init = np.ascontiguousarray(compose_burial(2, 1, sh0), dtype=np.float64)
            d_tor = ac._build_collective_mode(tlib, aa, data, xyz, b_init, springs, theta, t["bb"])
            eb, eo, ec = np.zeros(10), np.zeros(10), np.zeros(10)
            bb_o = np.zeros((n, 4, 3)); bb_c = np.zeros((n, 4, 3))
            rc = tlib.stagea_breathing_counterfactual(
                n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
                b_init.ctypes.data, springs.ctypes.data, theta.ctypes.data,
                d_tor.ctypes.data, eb.ctypes.data, eo.ctypes.data, ec.ctypes.data,
                bb_o.ctypes.data, bb_c.ctypes.data,
            )
            assert rc == 0, f"Breathing counterfactual failed on {pid}/{grp}/{idx}: rc={rc}"
            drg_o = float(eo[8] - eb[8])
            drg_c = float(ec[8] - eb[8])
            assert drg_o > 0.0 and drg_c < 0.0, f"Breathing sign violation on {pid}/{grp}/{idx}"
            return {
                "pid": pid, "grp": grp, "idx": idx,
                "aa": aa, "bb0": np.asarray(t["bb"], float), "bb_o": bb_o, "bb_c": bb_c,
                "wo_base": float(eo[0] - eb[0]), "wc_base": float(ec[0] - eb[0]),
                "d_bur_o": float(eo[5] - eb[5]), "d_bur_c": float(ec[5] - eb[5]),
                "drg_o": drg_o, "drg_c": drg_c,
            }

        for pid in ("1vii", "1crn", "1pgb"):
            breath_cache.append(_eval_breath(pid, "native", -1, seq_by_pid[pid], nat_bb[pid].tolist()))
        for idx, lab in enumerate(labels["cases"]):
            if lab["band"] != "near":
                continue
            grp = "compact" if lab["stratum"] == "compact" else "extended"
            it = inputs["items"][idx]
            breath_cache.append(_eval_breath(lab["target"], grp, idx, it["sequence"], it["bb"]))

    area_cache: Dict[str, Any] = {}

    def _get_areas(arm_name: str):
        if arm_name in area_cache:
            return area_cache[arm_name]
        atom_arm = b1_stagea["arms"][arm_name]
        sc_rad = np.array([
            ((3.0 * float(b4_stagea["species"][aa][f"sasa_{arm_name}"]["vdw_volume_A3"])) / (4.0 * math.pi)) ** (1.0 / 3.0)
            for aa in AA_ORDER_20
        ], float)
        a_nat = {pid: ac.protein_sasa_by_aa(nat_aa[pid], nat_bb[pid], atom_arm, sc_rad) for pid in ("1vii", "1crn", "1pgb")}
        a_dec = [ac.protein_sasa_by_aa(np.array(it["sequence"], np.int32), np.asarray(it["bb"], float), atom_arm, sc_rad) for it in inputs["items"]]
        a_br = [
            (
                ac.protein_sasa_by_aa(bc["aa"], bc["bb0"], atom_arm, sc_rad),
                ac.protein_sasa_by_aa(bc["aa"], bc["bb_o"], atom_arm, sc_rad),
                ac.protein_sasa_by_aa(bc["aa"], bc["bb_c"], atom_arm, sc_rad),
            )
            for bc in breath_cache
        ]
        area_cache[arm_name] = (a_nat, a_dec, a_br)
        return area_cache[arm_name]

    def _dot_h(arm_name: str, h_vec: np.ndarray):
        h_pos = np.maximum(0.0, np.asarray(h_vec, dtype=np.float64))
        a_nat, a_dec, a_br = _get_areas(arm_name)
        s_nat = {pid: float(np.dot(h_pos, a_nat[pid])) for pid in ("1vii", "1crn", "1pgb")}
        s_dec = [float(np.dot(h_pos, av)) for av in a_dec]
        s_br = [(float(np.dot(h_pos, a0)), float(np.dot(h_pos, ao)), float(np.dot(h_pos, ac_v))) for a0, ao, ac_v in a_br]
        return s_nat, s_dec, s_br

    def _score_arm(gamma: float, subtract_burial: bool, s_nat, s_dec, s_br) -> Dict[str, Any]:
        sub_f = 1.0 if subtract_burial else 0.0
        wins_cmp = wins_ext = 0
        gaps = []
        for ck, pl in grd["pairs"].items():
            is_cmp = "compact" in ck
            for i_near, j_far in pl:
                en = dec_base_score[i_near] - sub_f * dec_burial[i_near] + gamma * s_dec[i_near]
                ef = dec_base_score[j_far] - sub_f * dec_burial[j_far] + gamma * s_dec[j_far]
                gaps.append(ef - en)
                if en < ef:
                    if is_cmp:
                        wins_cmp += 1
                    else:
                        wins_ext += 1
        below = {"1vii": 0, "1crn": 0, "1pgb": 0}
        for idx, lab in enumerate(labels["cases"]):
            pid = lab["target"]
            if (dec_base_score[idx] - sub_f * dec_burial[idx] + gamma * s_dec[idx]) < (nat_base_score[pid] - sub_f * nat_burial[pid] + gamma * s_nat[pid]):
                below[pid] += 1
        by_grp: Dict[str, Any] = {}
        for grp in ("native", "compact", "extended"):
            wo_l, wc_l, pr_l, per_nat = [], [], [], {}
            for bc, (s0, so, sc_v) in zip(breath_cache, s_br):
                if bc["grp"] != grp:
                    continue
                wo = bc["wo_base"] - sub_f * bc["d_bur_o"] + gamma * (so - s0)
                wc = bc["wc_base"] - sub_f * bc["d_bur_c"] + gamma * (sc_v - s0)
                pr = wo - wc
                wo_l.append(wo); wc_l.append(wc); pr_l.append(pr)
                if grp == "native":
                    per_nat[bc["pid"]] = {"W_open": wo, "W_close": wc, "P_R": pr}
            by_grp[grp] = {
                "n": len(pr_l), "inward_wins": sum(1 for x in pr_l if x > 0.0),
                "mean_W_open": fmean(wo_l), "mean_W_close": fmean(wc_l), "mean_P_R": fmean(pr_l),
            }
            if grp == "native":
                by_grp[grp]["by_target"] = per_nat
        return {
            "gamma_kcal_per_A2": gamma,
            "subtract_burial": subtract_burial,
            "static_recognition": {
                "wins_total": wins_cmp + wins_ext, "n_pairs": 72,
                "accuracy": (wins_cmp + wins_ext) / 72.0,
                "wins_compact": wins_cmp, "wins_extended": wins_ext,
                "mean_gap": fmean(gaps), "decoys_below_native": below,
            },
            "breathing_tug_of_war": by_grp,
        }

    arm_l = b2_a3["arms"]["living"]
    arm_f = b2_a3["arms"]["frozen"]
    g_eff_l = float(arm_l["gamma_eff_A3_kcal_per_A2"])
    g_eff_f = float(arm_f["gamma_eff_A3_kcal_per_A2"])
    g_cp = float(arm_l["gamma_CP_kcal_per_A2"])
    h_a3_l = np.array([float(arm_l["species"][aa]["h_A3_norm"]) for aa in AA_ORDER_20], float)
    h_a3_f = np.array([float(arm_f["species"][aa]["h_A3_norm"]) for aa in AA_ORDER_20], float)
    h_a2_l = np.array([float(b2_stagea2["arms"]["living"]["species"][aa]["h_shell_norm"]) for aa in AA_ORDER_20], float)
    g_stagea = float(b4_stagea["hydration_scale"]["living"]["gamma_chem_kcal_per_A2"])
    h_stagea = np.array([float(b4_stagea["hydration_scale"]["living"]["by_aa"][aa]["h_chem_norm"]) for aa in AA_ORDER_20], float)

    sn_l, sd_l, sb_l = _dot_h("living", h_a3_l)
    sn_f, sd_f, sb_f = _dot_h("frozen", h_a3_f)
    sn_a2, sd_a2, sb_a2 = _dot_h("living", h_a2_l)
    sn_a, sd_a, sb_a = _dot_h("living", h_stagea)
    z_nat = {pid: 0.0 for pid in ("1vii", "1crn", "1pgb")}
    z_dec = [0.0] * len(inputs["items"])
    z_br = [(0.0, 0.0, 0.0)] * len(breath_cache)

    arms_out: Dict[str, Any] = {
        "baseline": _score_arm(0.0, False, z_nat, z_dec, z_br),
        "replace_burial_living": _score_arm(g_eff_l, True, sn_l, sd_l, sb_l),
        "replace_burial_frozen": _score_arm(g_eff_f, True, sn_f, sd_f, sb_f),
        "stageA2_h_at_gamma_eff_A3": _score_arm(g_eff_l, True, sn_a2, sd_a2, sb_a2),
        "stageA_h_at_gamma_eff_A3": _score_arm(g_eff_l, True, sn_a, sd_a, sb_a),
        "replace_burial_gamma_cp_ablation": _score_arm(g_cp, True, sn_l, sd_l, sb_l),
        "stageA_unbalanced_reference": _score_arm(g_stagea, True, sn_a, sd_a, sb_a),
    }

    # 200 deterministic shuffled-h permutations across the 19 non-Gly residues
    non_gly = [i for i, aa in enumerate(AA_ORDER_20) if aa != "GLY"]
    shuf_rows = []
    prim_wins = arms_out["replace_burial_living"]["static_recognition"]["wins_total"]
    for sd in SHUFFLE_SEEDS:
        rng = np.random.default_rng(sd)
        perm = rng.permutation(non_gly)
        h_s = h_a3_l.copy()
        for dst, src in zip(non_gly, perm):
            h_s[dst] = h_a3_l[src]
        sn_s, sd_s, sb_s = _dot_h("living", h_s)
        res_s = _score_arm(g_eff_l, True, sn_s, sd_s, sb_s)
        shuf_rows.append({
            "seed": int(sd),
            "h_perm": h_s.tolist(),
            "wins_total": res_s["static_recognition"]["wins_total"],
            "accuracy": res_s["static_recognition"]["accuracy"],
            "mean_gap": res_s["static_recognition"]["mean_gap"],
            "decoys_below_native": res_s["static_recognition"]["decoys_below_native"],
            "ext_mean_P_R": res_s["breathing_tug_of_war"]["extended"]["mean_P_R"],
            "cmp_mean_P_R": res_s["breathing_tug_of_war"]["compact"]["mean_P_R"],
        })
    shuf_wins_list = [r["wins_total"] for r in shuf_rows]
    n_ge_prim = sum(1 for w in shuf_wins_list if w >= prim_wins)
    arms_out["shuffled_h_null"] = {
        "n_perms": len(shuf_rows),
        "sum_wins": int(sum(shuf_wins_list)),
        "mean_wins": fmean(shuf_wins_list),
        "mean_accuracy": sum(shuf_wins_list) / (72.0 * len(shuf_rows)),
        "mean_ext_P_R": fmean(r["ext_mean_P_R"] for r in shuf_rows),
        "mean_cmp_P_R": fmean(r["cmp_mean_P_R"] for r in shuf_rows),
        "primary_strictly_beats_null_int": bool(len(shuf_rows) * prim_wins > sum(shuf_wins_list)),
        "empirical_perm_p_one_sided": (1 + n_ge_prim) / (len(shuf_rows) + 1),
        "perms": shuf_rows,
    }

    a_nat_l, a_dec_l, a_br_l = _get_areas("living")
    a_nat_f, a_dec_f, a_br_f = _get_areas("frozen")
    raw_cases = {
        "native_area_by_aa_living": {pid: a_nat_l[pid].tolist() for pid in ("1vii", "1crn", "1pgb")},
        "native_area_by_aa_frozen": {pid: a_nat_f[pid].tolist() for pid in ("1vii", "1crn", "1pgb")},
        "decoy_area_by_aa_living": [av.tolist() for av in a_dec_l],
        "decoy_area_by_aa_frozen": [av.tolist() for av in a_dec_f],
        "breathing_rows": [
            {
                "pid": bc["pid"], "grp": bc["grp"], "idx": bc["idx"],
                "wo_base": bc["wo_base"], "wc_base": bc["wc_base"],
                "d_bur_o": bc["d_bur_o"], "d_bur_c": bc["d_bur_c"],
                "drg_o": bc["drg_o"], "drg_c": bc["drg_c"],
                "area0_living": al[0].tolist(), "area_o_living": al[1].tolist(), "area_c_living": al[2].tolist(),
                "area0_frozen": af[0].tolist(), "area_o_frozen": af[1].tolist(), "area_c_frozen": af[2].tolist(),
            }
            for bc, al, af in zip(breath_cache, a_br_l, a_br_f)
        ],
    }

    return {
        "schema": "rung31_stageA3_block3_transfer_v1_0",
        "arms": arms_out,
        "raw": raw_cases,
    }


def evaluate_gates(b1: Dict[str, Any], b2: Dict[str, Any], b3: Dict[str, Any]) -> Dict[str, Any]:
    clr = b1["living_water_clr_CP"]
    pfb_l = b1["by_arm"]["living"]["tt_pair_force_balance"]
    c1_ok = bool(
        (0.085 <= b1["gamma_CP_kcal_per_A2"] <= 0.116)
        and (1.0 < b1["eps_inf_tet"] < 3.0)
        and (50.0 <= b1["eps_w_tet"] <= 100.0)
        and (0.0 < b1["rho_tet_A_inv3"] < b1["rho_sc_A_inv3"])
        and (clr["ode_bulk_to_wall"]["max_step_dF"] <= 1e-12)
        and (clr["ode_wall_to_bulk"]["max_step_dF"] <= 1e-12)
        and (clr["ode_bulk_to_wall"]["k_end"] < 0.05 * clr["K_bulk"])
        and (abs(clr["ode_wall_to_bulk"]["k_end"] - clr["K_bulk"]) < 1e-6)
        and (clr["ode_wall_exact_zero_control"]["k_end"] == 0.0)
        and (0.30 <= b1["y_packing_tet"] <= 0.45)
        and (b1["rspt_c0_kcal"] > 0.0) and (b1["rspt_c1_kcal_per_A"] > 0.0) and (b1["gamma_CP_kcal_per_A2"] > 0.0)
        and all(row["living_lt_frozen"] for row in clr["curved_interface_living_vs_frozen"])
        and all(
            (abs(p["U_prime_contact"]) < 1e-12) and (p["A_kcal"] > 0.0) and (p["x_c"] > 8.0) and (p["U_contact_kcal"] < 0.0)
            for p in pfb_l.values()
        )
    )

    a2l = b2["arms"]["living"]
    sp_l = a2l["species"]
    c2_ok = bool(
        all(
            (r["chi_vdW"] == 1) and (r["A_vdW_A2"] > 0.0) and (r["H_vdW_A"] > 0.0)
            and (r["W_cav_RSPT_kcal"] > 0.0) and (r["dG_vdW_TT_shell_kcal"] < 0.0)
            for r in sp_l.values()
        )
        and (a2l["max_e3_err_overall"] < 1e-10)
        and (a2l["max_e3_errors"]["dG_vdW"] < 1e-11)
        and (a2l["max_e3_errors"]["dG_R6_GB"] < 1e-11)
        and (a2l["min_B_R6_minus_R_vdW_ang"] >= -1e-12)
        and (a2l["min_B_CFA_minus_B_R6_ang"] >= -1e-12)
        and (a2l["max_quad_2048_vs_4096_err_kcal"] < 0.05)
        and (0.0 < a2l["gamma_eff_A3_kcal_per_A2"] < a2l["gamma_CP_kcal_per_A2"])
    )

    nb = a2l["neutral14_benchmark"]
    io = a2l["ionic4_separation"]
    c3_ok = bool(
        (nb["spearman_rho"] >= 0.85)
        and (nb["spearman_p"] < 1e-3)
        and nb["beats_sasa_null"]
        and nb["beats_stageA_unbalanced"]
        and (nb["mae_kcal"] < 3.5)
        and (abs(nb["mean_signed_residual_kcal"]) < 2.5)
        and nb["all_alkanes_4_positive"]
        and nb["all_polar_7_negative"]
        and nb["all_polar_7_h_zero"]
        and io["all_ions_below_minus40"]
        and io["ions_strictly_below_neutrals"]
        and io["all_ions_h_zero"]
    )

    tr_p = b3["arms"]["replace_burial_living"]
    tr_b = b3["arms"]["baseline"]
    tr_sh = b3["arms"]["shuffled_h_null"]
    tr_sa = b3["arms"]["stageA_h_at_gamma_eff_A3"]
    tr_sa2 = b3["arms"]["stageA2_h_at_gamma_eff_A3"]
    c4_ok = bool(
        (tr_p["static_recognition"]["wins_total"] >= 58)
        and (tr_sh["n_perms"] * tr_p["static_recognition"]["wins_total"] > tr_sh["sum_wins"])
        and all(v == 0 for v in tr_p["static_recognition"]["decoys_below_native"].values())
        and ((tr_p["breathing_tug_of_war"]["extended"]["mean_P_R"] - tr_b["breathing_tug_of_war"]["extended"]["mean_P_R"]) > 0.5)
        and (tr_p["breathing_tug_of_war"]["extended"]["mean_P_R"] > tr_p["breathing_tug_of_war"]["compact"]["mean_P_R"])
    )
    prim_w = tr_p["static_recognition"]["wins_total"]
    scale_spec_beat = bool(
        prim_w > max(tr_sa["static_recognition"]["wins_total"], tr_sa2["static_recognition"]["wins_total"])
        and all(v == 0 for v in tr_p["static_recognition"]["decoys_below_native"].values())
    )

    return {
        "gate_C1_water_rspt_forcebalance": c1_ok,
        "gate_C2_minkowski_r6_exactness": c2_ok,
        "gate_C3_zero_point_hydration": c3_ok,
        "gate_C4_protein_transfer": c4_ok,
        "diagnostics": {
            "C1_gamma_CP_mN_m": b1["gamma_CP_mN_per_m"],
            "C1_eps_w_tet": b1["eps_w_tet"],
            "C1_y_packing_tet": b1["y_packing_tet"],
            "C2_gamma_eff_A3": a2l["gamma_eff_A3_kcal_per_A2"],
            "C2_max_e3_err": a2l["max_e3_err_overall"],
            "C2_max_quad_diff": a2l["max_quad_2048_vs_4096_err_kcal"],
            "C3_n14_rho": nb["spearman_rho"],
            "C3_n14_p": nb["spearman_p"],
            "C3_n14_mae_kcal": nb["mae_kcal"],
            "C3_n14_mean_resid_kcal": nb["mean_signed_residual_kcal"],
            "C3_max_ion_dG_kcal": io["max_ion_dG_A3_kcal"],
            "C4_replace_wins": prim_w,
            "C4_stageA2_at_gA3_wins": tr_sa2["static_recognition"]["wins_total"],
            "C4_stageA_at_gA3_wins": tr_sa["static_recognition"]["wins_total"],
            "C4_scale_specific_beats_both_old": scale_spec_beat,
            "C4_shuffled_mean_wins": tr_sh["mean_wins"],
            "C4_shuffled_perm_p": tr_sh["empirical_perm_p_one_sided"],
            "C4_replace_below_native": tr_p["static_recognition"]["decoys_below_native"],
            "C4_replace_PR_ext": tr_p["breathing_tug_of_war"]["extended"]["mean_P_R"],
            "C4_replace_PR_cmp": tr_p["breathing_tug_of_war"]["compact"]["mean_P_R"],
            "C4_replace_dPR_ext_vs_base": tr_p["breathing_tug_of_war"]["extended"]["mean_P_R"] - tr_b["breathing_tug_of_war"]["extended"]["mean_P_R"],
        },
    }


def run_study(out_dir: Path, allow_dirty: bool = False) -> Dict[str, Any]:
    t0 = time.perf_counter()
    git = git_info()
    if git["dirty"] and not allow_dirty:
        raise RuntimeError("Git worktree is dirty; commit cleanly before confirmatory Stage A.3 run.")
    for path, expected in UPSTREAM_PINS.items():
        got = sha256_file(path)
        if got != expected:
            raise ValueError(f"Upstream SHA-256 mismatch on {path.relative_to(ROOT)}: {got} != {expected}")

    out_dir.mkdir(parents=True, exist_ok=True)
    source_files = [
        *UPSTREAM_PINS.keys(),
        TOOLS / "hydration_zero_point.py",
        TOOLS / "check_hydration_zero_point.py",
        TOOLS / "test_hydration_zero_point.py",
        TOOLS / "HydrationZeroPoint.lean",
        TOOLS / "amino_geometries.py",
        TOOLS / "amino_chemistry.py",
        TOOLS / "tip_coarse.py",
        TOOLS / "bend_model.py",
        TOOLS / "hydration_calibrate.py",
        TOOLS / "hydration_model.cpp",
        TOOLS / "directional_model.cpp",
        TOOLS / "backbone_model.cpp",
        TOOLS / "funnel_model.py",
        TOOLS / "fit_angles.py",
        ROOT / "docs/audits/hydration-zero-point/protocol.md",
        ROOT / "docs/audits/hydration-zero-point/axioms.txt",
    ]
    manifest = {str(p.relative_to(ROOT)): sha256_file(p) for p in sorted(set(source_files))}
    bundle_sha = sha256_bytes(encode_json(manifest))
    write_sealed_json(out_dir, "source.json", {
        "schema": "rung31_stageA3_source_v1_0",
        "git": git,
        "pre_run_bundle_sha256": bundle_sha,
        "manifest": manifest,
    })

    b1_sa = json.loads((STAGEA_DOC / "block1_atoms.json").read_text())
    b2_sa = json.loads((STAGEA_DOC / "block2_water.json").read_text())
    b4_sa = json.loads((STAGEA_DOC / "block4_amino_acids.json").read_text())
    b2_sa2 = json.loads((STAGEA2_DOC / "block2_whole_shell_aa.json").read_text())

    b1 = compute_block1_water_and_rspt(b1_sa, b2_sa)
    write_sealed_json(out_dir, "block1_water_rspt.json", b1)
    print(f"[Stage A.3] Block 1 done in {time.perf_counter()-t0:.2f}s | gamma_CP={b1['gamma_CP_kcal_per_A2']:.5f}, y={b1['y_packing_tet']:.4f}, eps_w={b1['eps_w_tet']:.2f}", flush=True)

    b2 = compute_block2_hydration_zero_point(b1_sa, b4_sa, b1)
    write_sealed_json(out_dir, "block2_hydration_zero_point.json", b2)
    nb = b2["arms"]["living"]["neutral14_benchmark"]
    print(f"[Stage A.3] Block 2 done in {time.perf_counter()-t0:.2f}s | N14 rho={nb['spearman_rho']:.4f} (p={nb['spearman_p']:.2e}), MAE={nb['mae_kcal']:.2f}, mean_res={nb['mean_signed_residual_kcal']:+.2f}, max_ion={b2['arms']['living']['ionic4_separation']['max_ion_dG_A3_kcal']:.2f}", flush=True)

    b3 = compute_block3_transfer(b1_sa, b4_sa, b2_sa2, b2)
    write_sealed_json(out_dir, "block3_transfer.json", b3)
    rp = b3["arms"]["replace_burial_living"]
    print(f"[Stage A.3] Block 3 done in {time.perf_counter()-t0:.2f}s | wins={rp['static_recognition']['wins_total']}/72 below={rp['static_recognition']['decoys_below_native']} PR_ext={rp['breathing_tug_of_war']['extended']['mean_P_R']:+.3f}", flush=True)

    gates = evaluate_gates(b1, b2, b3)
    summary = {
        "schema": "rung31_stageA3_summary_v1_0",
        "pre_run_bundle_sha256": bundle_sha,
        "gates": gates,
    }
    write_sealed_json(out_dir, "summary.json", summary)
    print(f"[Stage A.3] Gates: { {k: v for k, v in gates.items() if k.startswith('gate_')} }", flush=True)
    return summary


def main() -> None:
    ap = argparse.ArgumentParser(description="Rung 31 Stage A.3 — First-Principles Hydration Zero-Point Bridge")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_run = sub.add_parser("run")
    p_run.add_argument("--out", type=Path, required=True)
    p_run.add_argument("--allow-dirty", action="store_true")
    args = ap.parse_args()
    if args.cmd == "run":
        run_study(args.out, args.allow_dirty)


if __name__ == "__main__":
    main()
