"""Rung 31 Stage A.2 (v1.0) — Zero-Parameter Whole-Shell Coherence Hydration Bridge.

Resolves Stage A's whole-cavity vs. single-water imbalance using strictly immutable
sealed Stage A atomic clouds, water cooperativity, and 22 standing-wave amino acids
(zero neural networks, zero empirical lookup tables, zero protein fitting):
  - Block 1: Non-additive electronic water cooperativity gamma_CP (excluding fake
    additive dispersion cooperativity), living water-network CliffordCLR calibration
    + RK4 Lyapunov descent, exact tetrahedral water density rho_tet = 3*sqrt(3)/(8*R_OO^3),
    and exact Kirkwood-Frohlich bulk water dielectric eps_w.
  - Block 2: Exact intrinsic-frame E(3)-invariant ray-interval integration (N_rays=2048,
    plus 4096 convergence audit) for (a) exact closed-form Tang-Toennies W6(b,r) whole-shell
    dispersion and (b) exact CFA Born radii B_i >= R_vdW,i -> Still Generalized Born
    whole-shell electrostatics across all 22 amino acids, yielding zero-parameter
    dG_hyd^shell, oil-water interfacial tension gamma_eff, and hydrophobic weights h_shell.
  - Block 3: Blind read-only zero-fitting transfer onto sealed Phase 5 (1VII, 1CRN, 1PGB)
    using locked hydration_model.cpp breathing + exact Tools/tip_coarse.py:45-55 CB +
    exact analytical stereographic Green's-theorem SASA across 6 explicit arms.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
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
from scipy.special import i0, i1
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "Tools"
STAGEA_DOC = ROOT / "docs" / "audits" / "amino-chemistry"
HYD_DOC = ROOT / "docs" / "audits" / "hydration-shell"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import amino_geometries as ag
import amino_chemistry as ac

# Exact physical constants (CODATA 2022)
BOHR_TO_ANG = 0.529177210903
ANG_TO_BOHR = 1.0 / BOHR_TO_ANG
HA_TO_KCAL = 627.5094740631
KB_KCAL_PER_MOL_K = 0.00198720425864083
KB_ERG_PER_K = 1.380649e-16
T_PHYS_K = 310.0
COULOMB_KCAL_ANG = HA_TO_KCAL * BOHR_TO_ANG  # 332.063713 kcal*A/(mol*e^2)
C6_AU_TO_KCAL_A6 = HA_TO_KCAL * (BOHR_TO_ANG ** 6)

Z_MAP = {"H": 1, "C": 6, "N": 7, "O": 8, "P": 15, "S": 16}
SYM_MAP = {1: "H", 6: "C", 7: "N", 8: "O", 15: "P", 16: "S"}
AA_ORDER_20 = (
    "ALA", "CYS", "ASP", "GLU", "PHE", "GLY", "HIS", "ILE", "LYS", "LEU",
    "MET", "ASN", "PRO", "GLN", "ARG", "SER", "THR", "VAL", "TRP", "TYR",
)
ALKANE_4 = ("ALA", "VAL", "LEU", "ILE")
SHUFFLE_SEEDS = tuple(range(3201, 3401))  # 200 deterministic permutations for exact permutation p-value

# Immutable pinned upstream SHA-256 digests
UPSTREAM_PINS = {
    STAGEA_DOC / "block1_atoms.json": "7e77e6165660ba1600f8510f43f29b8e934f3f8d2b06680e23d10e4941daa9e6",
    STAGEA_DOC / "block2_water.json": "ca36e5cab71157f61d5d9cf2a99e5a86fc4ccd47bb6d0de3c889c8476241c74f",
    STAGEA_DOC / "block4_amino_acids.json": "c7624da22fd827a7a47f52dafa3145eea4027ea8995fc66332fe17e82a22c223",
    STAGEA_DOC / "source.json": "f195e7b3cbb6be573a77e5dca25acf17baebddcbc214a540726882dbfafdaef9",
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
# Core Exact Analytical Primitives (Matched to Tools/WholeShellHydration.lean)
# =============================================================================

def fib_sphere(n_pts: int) -> np.ndarray:
    """Mirror-symmetric Fibonacci sphere (`y -> -y` invariant), guaranteeing exact full E(3)
    invariance (proper SO(3) rotations AND improper O(3) reflections) in the intrinsic frame."""
    assert n_pts % 2 == 0 and n_pts >= 2
    n_half = n_pts // 2
    i = np.arange(n_half, dtype=np.float64)
    phi = math.pi * (3.0 - math.sqrt(5.0))
    y = (i + 0.5) / n_half  # strictly in (0, 1) -> zero equator duplicates on mirror
    r = np.sqrt(np.maximum(0.0, 1.0 - y * y))
    th = phi * i
    pos = np.stack([np.cos(th) * r, y, np.sin(th) * r], axis=1)
    neg = np.stack([np.cos(th) * r, -y, np.sin(th) * r], axis=1)
    return np.concatenate([pos, neg], axis=0)


def axisymmetric_gl_sphere(n_theta: int = 64, n_phi: int = 32) -> Tuple[np.ndarray, np.ndarray]:
    """Exact Gauss-Legendre polar x uniform azimuthal quadrature on S^2 (weights sum to 1)."""
    ct, wt = np.polynomial.legendre.leggauss(n_theta)
    st = np.sqrt(np.maximum(0.0, 1.0 - ct * ct))
    phis = (2.0 * math.pi / n_phi) * np.arange(n_phi, dtype=np.float64)
    dirs = []
    weights = []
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


def w6_tail_scalar(b: float, r: float) -> float:
    """Exact elementary tail integral r^2 W_6(b, r) = int_r^inf f_6(b t)/t^4 dt."""
    if not math.isfinite(r) or r <= 0.0:
        return 0.0
    x = b * r
    if x > 50.0:
        return 1.0 / (3.0 * r * r * r)
    ex = math.exp(-x)
    poly6 = 1.0 + x * (1.0 + x * (0.5 + x * (1.0 / 6.0 + x * (1.0 / 24.0 + x * (1.0 / 120.0 + x / 720.0)))))
    f6 = max(0.0, 1.0 - ex * poly6)
    poly3 = x * x * x + 3.0 * x * x + 6.0 * x + 6.0
    return f6 / (3.0 * r * r * r) + (b * b * b) * ex * poly3 / 2160.0


def clausius_mossotti_eps_inf(rho_w: float, alpha_w_A3: float) -> Tuple[float, float]:
    """Exact Clausius-Mossotti high-frequency optical dielectric eps_inf = (1 + 2*phi)/(1 - phi)."""
    phi = (4.0 * math.pi / 3.0) * rho_w * alpha_w_A3
    assert 0.0 < phi < 1.0, f"Invalid Clausius-Mossotti packing fraction phi={phi}"
    return phi, (1.0 + 2.0 * phi) / (1.0 - phi)


def kirkwood_frohlich_eps(eps_inf: float, y_kf: float) -> float:
    """Exact positive root of (eps - eps_inf)(2*eps + eps_inf) = y*(eps_inf + 2)^2 * eps."""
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


def _rk4_water_clr(k0: float, c_target: float, lam_w: float, r: float = 6.0, dt: float = 0.5, steps: int = 400) -> Dict[str, Any]:
    def _F(k: float) -> float:
        return lam_w * ((k * k) / r - c_target * math.log(float(i0(k))))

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


def intrinsic_frame(xyz: np.ndarray, idx: int) -> Tuple[np.ndarray, bool]:
    """Deterministic right-handed intrinsic SO(3) molecular frame centered at atom `idx`.
    Rotates rigidly (Q' = R Q) under any R in SO(3), guaranteeing exact E(3) invariance!
    Returns (Q_3x3, is_collinear)."""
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
        # Collinear molecule (e.g. GLY = H2): complete arbitrary axis-aligned frame; caller uses axisymmetric GL!
        ref = np.array([1.0, 0.0, 0.0]) if abs(e3[0]) < 0.8 else np.array([0.0, 1.0, 0.0])
        e1 = np.cross(e3, ref)
        e1 /= np.linalg.norm(e1)
        e2 = np.cross(e3, e1)
        return np.column_stack([e1, e2, e3]), True
    e2 = np.cross(e3, e1)
    return np.column_stack([e1, e2, e3]), False


def ray_exposed_intervals_integral(
    xyz: np.ndarray, radii: np.ndarray, idx: int, n_rays: int = 2048,
    b_o_ang: Optional[float] = None, b_h_ang: Optional[float] = None,
) -> Tuple[float, float, float]:
    """Exact ray-interval integration outward from atom `idx` over [radii[idx], inf) outside all
    neighbor spheres B(xyz[k], radii[k]). Strictly monotonic, strictly positive, E(3)-invariant.
    Returns (inv_B_ang_inv, I_disp_O_A_inv3, I_disp_H_A_inv3)."""
    n = len(radii)
    Ri = float(radii[idx])
    ci = xyz[idx]
    Q, is_col = intrinsic_frame(xyz, idx)
    if is_col:
        base_dirs, wts = (GL_DIRS_2048, GL_WTS_2048) if n_rays == 2048 else (GL_DIRS_4096, GL_WTS_4096)
    else:
        base_dirs = RAYS_2048 if n_rays == 2048 else RAYS_4096
        wts = np.full(len(base_dirs), 1.0 / len(base_dirs), dtype=np.float64)
    dirs = base_dirs @ Q.T  # (M, 3) rotated rigidly into molecule's intrinsic frame!
    M = len(dirs)

    if n == 1:
        inv_B = 1.0 / Ri
        i_o = 4.0 * math.pi * w6_tail_scalar(b_o_ang, Ri) if b_o_ang is not None else 0.0
        i_h = 4.0 * math.pi * w6_tail_scalar(b_h_ang, Ri) if b_h_ang is not None else 0.0
        return inv_B, i_o, i_h

    nbr = [k for k in range(n) if k != idx]
    C = xyz[nbr] - ci[None, :]              # (K, 3)
    R2 = radii[nbr] ** 2                    # (K,)
    C2 = np.sum(C * C, axis=1)              # (K,)
    q_arr = C2 - R2                         # (K,)
    P = dirs @ C.T                          # (M, K)
    disc = P * P - q_arr[None, :]           # (M, K)
    hit = disc > 0.0
    sqrt_d = np.sqrt(np.maximum(0.0, disc))
    r_lo = P - sqrt_d
    r_hi = P + sqrt_d
    active = hit & (r_hi > Ri)

    inv_B_acc = 0.0
    i_o_acc = 0.0
    i_h_acc = 0.0
    do_disp = (b_o_ang is not None) and (b_h_ang is not None)

    for m in range(M):
        w_m = float(wts[m])
        ks = np.flatnonzero(active[m])
        if len(ks) == 0:
            inv_B_acc += w_m / Ri
            if do_disp:
                i_o_acc += w_m * w6_tail_scalar(b_o_ang, Ri)
                i_h_acc += w_m * w6_tail_scalar(b_h_ang, Ri)
            continue
        # Sort blocked intervals [max(Ri, r_lo), r_hi] and merge overlaps
        ivs = sorted((max(Ri, float(r_lo[m, k])), float(r_hi[m, k])) for k in ks)
        cur = Ri
        for lo, hi in ivs:
            if lo > cur + 1e-13:
                inv_B_acc += w_m * (1.0 / cur - 1.0 / lo)
                if do_disp:
                    i_o_acc += w_m * (w6_tail_scalar(b_o_ang, cur) - w6_tail_scalar(b_o_ang, lo))
                    i_h_acc += w_m * (w6_tail_scalar(b_h_ang, cur) - w6_tail_scalar(b_h_ang, lo))
            if hi > cur:
                cur = hi
        # Final exposed tail [cur, inf)
        inv_B_acc += w_m / cur
        if do_disp:
            i_o_acc += w_m * w6_tail_scalar(b_o_ang, cur)
            i_h_acc += w_m * w6_tail_scalar(b_h_ang, cur)

    return inv_B_acc, 4.0 * math.pi * i_o_acc, 4.0 * math.pi * i_h_acc


# =============================================================================
# Block 1: Non-Additive Electronic Water Tension, Living CLR & Dielectric
# =============================================================================

def compute_block1_water_dielectric(b1_stagea: Dict[str, Any], b2_stagea: Dict[str, Any]) -> Dict[str, Any]:
    kbt = KB_KCAL_PER_MOL_K * T_PHYS_K
    r_oo = float(b2_stagea["dimer"]["R_OO_ang"])
    a_w = r_oo * r_oo
    rho_sc = 1.0 / (r_oo ** 3)
    rho_tet = (3.0 * math.sqrt(3.0)) / (8.0 * (r_oo ** 3))
    u2_cp = abs(float(b2_stagea["dimer_matched_631Ggeom"]["dE_CP_kcal"]))
    u4_cp = abs(float(b2_stagea["clusters"]["H2O_4"]["dE_per_HB_CP_kcal"]))
    df_surf_cp = 0.5 * max(0.0, u4_cp - u2_cp) + kbt * math.log(4.0 / 3.0)
    gamma_cp = df_surf_cp / a_w

    # Living water-network CliffordCLR calibration (r_bulk=6, c_bulk=5/6 -> c_surf=5/8)
    # Healing starts directly from the finite-time desorption endpoint k_des_end > 0;
    # exact zero-coupling K(0)=0 is also recorded as the stationary fixed-point control.
    r_bulk, c_bulk, c_surf = 6.0, 5.0 / 6.0, 5.0 / 8.0
    k_bulk = _solve_clr_eq(c_bulk, r_bulk)
    k_surf = _solve_clr_eq(c_surf, r_bulk)
    v_bulk = (k_bulk * k_bulk) / r_bulk - c_bulk * math.log(float(i0(k_bulk)))
    lam_w_cp = df_surf_cp / (-v_bulk)
    ode_des = _rk4_water_clr(k_bulk, c_surf, lam_w_cp, r=r_bulk)
    ode_heal = _rk4_water_clr(ode_des["k_end"], c_bulk, lam_w_cp, r=r_bulk)
    ode_zero_ctrl = _rk4_water_clr(0.0, c_bulk, lam_w_cp, r=r_bulk)

    # Exact Clausius-Mossotti optical dielectric + complete Kirkwood-Frohlich dielectric (Fröhlich 1949)
    # directly coupled to Stage A LP095 living vs frozen atomic polarizabilities (O + 2H)
    mu_w_D = float(b2_stagea["monomer"]["multipoles_esp"]["dipole_debye"])
    g_k = 7.0 / 3.0
    mu2_over_kbt_A3 = (mu_w_D * mu_w_D) * 1e-12 / (KB_ERG_PER_K * T_PHYS_K)
    y_kf_tet = (4.0 * math.pi / 9.0) * rho_tet * g_k * mu2_over_kbt_A3
    y_kf_sc = (4.0 * math.pi / 9.0) * rho_sc * g_k * mu2_over_kbt_A3

    dielectric_by_arm: Dict[str, Any] = {}
    for arm_name in ("living", "frozen"):
        el = b1_stagea["arms"][arm_name]["elements"]
        alpha_w_A3 = (float(el["8"]["alpha_kw_au"]) + 2.0 * float(el["1"]["alpha_kw_au"])) * (BOHR_TO_ANG ** 3)
        phi_tet, eps_inf_tet = clausius_mossotti_eps_inf(rho_tet, alpha_w_A3)
        phi_sc, eps_inf_sc = clausius_mossotti_eps_inf(rho_sc, alpha_w_A3)
        eps_w_tet = kirkwood_frohlich_eps(eps_inf_tet, y_kf_tet)
        eps_w_sc = kirkwood_frohlich_eps(eps_inf_sc, y_kf_sc)
        eps_w_bare_tet = kirkwood_frohlich_eps(1.0, y_kf_tet)
        dielectric_by_arm[arm_name] = {
            "alpha_water_A3": alpha_w_A3,
            "phi_CM_tet": phi_tet,
            "eps_inf_tet": eps_inf_tet,
            "n_optical_tet": math.sqrt(eps_inf_tet),
            "eps_w_tet": eps_w_tet,
            "born_prefactor_tet": 1.0 - 1.0 / eps_w_tet,
            "eps_w_bare_rigid_tet": eps_w_bare_tet,
            "phi_CM_sc": phi_sc,
            "eps_inf_sc": eps_inf_sc,
            "eps_w_sc": eps_w_sc,
        }
    dl = dielectric_by_arm["living"]

    return {
        "schema": "rung31_stageA2_block1_water_dielectric_v1_0",
        "T_K": T_PHYS_K,
        "kBT_kcal": kbt,
        "R_OO_polished_ang": r_oo,
        "a_w_ROO2_A2": a_w,
        "u2_CP_matched_kcal": u2_cp,
        "u4_CP_per_HB_kcal": u4_cp,
        "cooperativity_CP_ratio": u4_cp / u2_cp,
        "dF_surf_CP_kcal": df_surf_cp,
        "gamma_CP_kcal_per_A2": gamma_cp,
        "gamma_CP_mN_per_m": gamma_cp * 694.77,
        "stageA_gamma_tot_kcal_per_A2": float(b2_stagea["living_water_clr"]["living"]["gamma_chem_kcal_per_A2"]),
        "rho_tet_A_inv3": rho_tet,
        "rho_sc_A_inv3": rho_sc,
        "mu_water_esp_D": mu_w_D,
        "g_Kirkwood_tetrahedral": g_k,
        "y_KF_tet": y_kf_tet,
        "y_KF_sc": y_kf_sc,
        "alpha_water_living_A3": dl["alpha_water_A3"],
        "eps_inf_tet": dl["eps_inf_tet"],
        "n_optical_tet": dl["n_optical_tet"],
        "eps_w_tet": dl["eps_w_tet"],
        "born_prefactor_tet": dl["born_prefactor_tet"],
        "eps_w_bare_rigid_tet": dl["eps_w_bare_rigid_tet"],
        "eps_w_sc": dl["eps_w_sc"],
        "dielectric_by_arm": dielectric_by_arm,
        "living_water_clr_CP": {
            "r_bulk": r_bulk, "c_bulk": c_bulk, "c_surf": c_surf,
            "K_bulk": k_bulk, "K_surf": k_surf, "V_bulk": v_bulk,
            "Lambda_w_CP_kcal": lam_w_cp,
            "ode_bulk_to_wall": ode_des,
            "ode_wall_to_bulk": ode_heal,
            "ode_wall_exact_zero_control": ode_zero_ctrl,
        },
    }


# =============================================================================
# Block 2: Exact Zero-Parameter Whole-Shell Hydration Across All 22 Species
# =============================================================================

def eval_species_whole_shell(
    xyz_ang: np.ndarray, symbols: List[str], q_esp: np.ndarray,
    atom_arm: Dict[str, Any], gamma_cp: float, rho_w: float, eps_w: float,
    sasa_tot_exact: float, n_rays: int = 2048,
) -> Dict[str, Any]:
    """Compute exact zero-parameter whole-shell cavity, dispersion, and CFA-GB solvation."""
    n = len(symbols)
    Z = np.array([Z_MAP[s] for s in symbols], dtype=np.int32)
    el = atom_arm["elements"]
    pairs = atom_arm["pairs"]
    r_w = float(el["8"]["R_vdW_ang"])
    r_vdw = np.array([float(el[str(int(z))]["R_vdW_ang"]) for z in Z], dtype=np.float64)
    r_sas = r_vdw + r_w

    def _pair(z1: int, z2: int) -> Dict[str, Any]:
        s1, s2 = SYM_MAP[z1], SYM_MAP[z2]
        k = f"{s1}-{s2}" if f"{s1}-{s2}" in pairs else f"{s2}-{s1}"
        return pairs[k]

    born_radii = np.zeros(n, dtype=np.float64)
    disp_by_atom = np.zeros(n, dtype=np.float64)
    for i in range(n):
        zi = int(Z[i])
        p_o = _pair(zi, 8)
        p_h = _pair(zi, 1)
        b_o_ang = float(p_o["b_ov_inv_bohr"]) / BOHR_TO_ANG
        b_h_ang = float(p_h["b_ov_inv_bohr"]) / BOHR_TO_ANG
        c6_o = float(p_o["C6_au"]) * C6_AU_TO_KCAL_A6
        c6_h = float(p_h["C6_au"]) * C6_AU_TO_KCAL_A6

        inv_bi, _, _ = ray_exposed_intervals_integral(xyz_ang, r_vdw, i, n_rays=n_rays)
        born_radii[i] = 1.0 / inv_bi
        _, i_o, i_h = ray_exposed_intervals_integral(xyz_ang, r_sas, i, n_rays=n_rays, b_o_ang=b_o_ang, b_h_ang=b_h_ang)
        disp_by_atom[i] = -rho_w * (c6_o * i_o + 2.0 * c6_h * i_h)

    # Still Generalized Born energy
    pref = -0.5 * (1.0 - 1.0 / eps_w) * COULOMB_KCAL_ANG
    dg_gb = 0.0
    for i in range(n):
        for j in range(n):
            rij2 = float(np.sum((xyz_ang[i] - xyz_ang[j]) ** 2))
            bibj = born_radii[i] * born_radii[j]
            f_gb = math.sqrt(rij2 + bibj * math.exp(-rij2 / (4.0 * bibj)))
            dg_gb += pref * float(q_esp[i]) * float(q_esp[j]) / f_gb

    dg_cav = gamma_cp * sasa_tot_exact
    dg_disp = float(np.sum(disp_by_atom))
    dg_tot = dg_cav + dg_disp + dg_gb
    return {
        "sasa_total_A2": sasa_tot_exact,
        "born_radii_ang": born_radii.tolist(),
        "min_B_minus_R_ang": float(np.min(born_radii - r_vdw)),
        "dG_cav_kcal": dg_cav,
        "dG_disp_shell_kcal": dg_disp,
        "dG_elec_GB_kcal": dg_gb,
        "dG_hyd_shell_kcal": dg_tot,
    }


def compute_block2_whole_shell(
    b1_stagea: Dict[str, Any], b4_stagea: Dict[str, Any], block1_a2: Dict[str, Any]
) -> Dict[str, Any]:
    gamma_cp = float(block1_a2["gamma_CP_kcal_per_A2"])
    rho_tet = float(block1_a2["rho_tet_A_inv3"])
    rho_sc = float(block1_a2["rho_sc_A_inv3"])
    eps_tet_l = float(block1_a2["dielectric_by_arm"]["living"]["eps_w_tet"])
    eps_tet_f = float(block1_a2["dielectric_by_arm"]["frozen"]["eps_w_tet"])
    eps_sc_l = float(block1_a2["dielectric_by_arm"]["living"]["eps_w_sc"])

    # Deterministic SO(3) rotation + O(3) improper reflection + translation for exact full E(3) invariance verification
    rx, ry, rz = 1.20, 1.23, 0.71
    Rx = np.array([[1, 0, 0], [0, math.cos(rx), -math.sin(rx)], [0, math.sin(rx), math.cos(rx)]])
    Ry = np.array([[math.cos(ry), 0, math.sin(ry)], [0, 1, 0], [-math.sin(ry), 0, math.cos(ry)]])
    Rz = np.array([[math.cos(rz), -math.sin(rz), 0], [math.sin(rz), math.cos(rz), 0], [0, 0, 1]])
    R_rot = Rx @ Ry @ Rz
    R_ref = R_rot @ np.diag([1.0, -1.0, 1.0])
    t_test = np.array([3.7, -2.4, 5.1], dtype=np.float64)

    def _run_arm(arm_name: str, rho_w: float, eps_w: float, check_conv_and_e3: bool) -> Dict[str, Any]:
        atom_arm = b1_stagea["arms"][arm_name]
        by_species: Dict[str, Any] = {}
        max_e3_disp = 0.0
        max_e3_gb = 0.0
        max_quad_diff = 0.0
        min_b_margin = 1e9
        for aa in sorted(b4_stagea["species"].keys()):
            sp = b4_stagea["species"][aa]
            xyz = np.asarray(sp["xyz_ang"], dtype=np.float64)
            q_esp = np.asarray(sp["q_esp"], dtype=np.float64)
            sasa_tot = float(sp[f"sasa_{arm_name}"]["sasa_total_A2"])
            res = eval_species_whole_shell(xyz, sp["symbols"], q_esp, atom_arm, gamma_cp, rho_w, eps_w, sasa_tot, n_rays=2048)
            min_b_margin = min(min_b_margin, res["min_B_minus_R_ang"])
            if check_conv_and_e3:
                res_rot = eval_species_whole_shell(
                    xyz @ R_rot.T + t_test[None, :], sp["symbols"], q_esp,
                    atom_arm, gamma_cp, rho_w, eps_w, sasa_tot, n_rays=2048,
                )
                res_ref = eval_species_whole_shell(
                    xyz @ R_ref.T + t_test[None, :], sp["symbols"], q_esp,
                    atom_arm, gamma_cp, rho_w, eps_w, sasa_tot, n_rays=2048,
                )
                e3_d = max(
                    abs(res_rot["dG_disp_shell_kcal"] - res["dG_disp_shell_kcal"]),
                    abs(res_ref["dG_disp_shell_kcal"] - res["dG_disp_shell_kcal"]),
                )
                e3_g = max(
                    abs(res_rot["dG_elec_GB_kcal"] - res["dG_elec_GB_kcal"]),
                    abs(res_ref["dG_elec_GB_kcal"] - res["dG_elec_GB_kcal"]),
                )
                max_e3_disp = max(max_e3_disp, e3_d)
                max_e3_gb = max(max_e3_gb, e3_g)
                res_4096 = eval_species_whole_shell(xyz, sp["symbols"], q_esp, atom_arm, gamma_cp, rho_w, eps_w, sasa_tot, n_rays=4096)
                qdiff = abs(res_4096["dG_hyd_shell_kcal"] - res["dG_hyd_shell_kcal"])
                max_quad_diff = max(max_quad_diff, qdiff)
                res["e3_disp_err_kcal"] = e3_d
                res["e3_gb_err_kcal"] = e3_g
                res["quad_2048_vs_4096_err_kcal"] = qdiff
            res["charge"] = int(sp["charge"])
            res["analog"] = sp["analog"]
            res["wolfenden_neutral14_kcal"] = ag.WOLFENDEN_NEUTRAL_14_KCAL.get(aa)
            by_species[aa] = res

        # Oil-water effective interfacial tension strictly from the 4 pure-alkane side chains
        gamma_eff_oil_water = fmean(
            (by_species[a]["dG_cav_kcal"] + by_species[a]["dG_disp_shell_kcal"]) / by_species[a]["sasa_total_A2"]
            for a in ALKANE_4
        )
        max_pos_n14 = max(max(by_species[a]["dG_hyd_shell_kcal"] for a in ag.NEUTRAL_14_ORDER), 1e-9)
        for aa in AA_ORDER_20:
            by_species[aa]["h_shell_norm"] = 0.0 if aa == "GLY" else max(0.0, by_species[aa]["dG_hyd_shell_kcal"]) / max_pos_n14

        # 14 neutral Wolfenden 1981 Table I benchmark
        n14_exp = [ag.WOLFENDEN_NEUTRAL_14_KCAL[a] for a in ag.NEUTRAL_14_ORDER]
        n14_shell = [by_species[a]["dG_hyd_shell_kcal"] for a in ag.NEUTRAL_14_ORDER]
        n14_sasa = [by_species[a]["sasa_total_A2"] for a in ag.NEUTRAL_14_ORDER]
        sp_sh = spearmanr(n14_shell, n14_exp)
        sp_sa = spearmanr(n14_sasa, n14_exp)

        # 4 physiological ions separation
        max_ion_dg = max(by_species[a]["dG_hyd_shell_kcal"] for a in ag.IONIC_4_ORDER)
        min_n14_dg = min(by_species[a]["dG_hyd_shell_kcal"] for a in ag.NEUTRAL_14_ORDER)
        all_ions_h_zero = all(by_species[a]["h_shell_norm"] == 0.0 for a in ag.IONIC_4_ORDER)

        stagea_rho = float(b4_stagea["hydration_scale"][arm_name]["neutral14_benchmark"]["composite_spearman_rho"])
        return {
            "rho_w_A_inv3": rho_w,
            "eps_w": eps_w,
            "gamma_CP_kcal_per_A2": gamma_cp,
            "gamma_eff_oil_water_kcal_per_A2": gamma_eff_oil_water,
            "max_neutral14_dG_kcal": max_pos_n14,
            "min_B_minus_R_ang": min_b_margin,
            "max_e3_disp_err_kcal": max_e3_disp if check_conv_and_e3 else None,
            "max_e3_gb_err_kcal": max_e3_gb if check_conv_and_e3 else None,
            "max_quad_2048_vs_4096_err_kcal": max_quad_diff if check_conv_and_e3 else None,
            "neutral14_benchmark": {
                "n": 14,
                "residues": list(ag.NEUTRAL_14_ORDER),
                "whole_shell_spearman_rho": float(sp_sh.statistic),
                "whole_shell_spearman_p": float(sp_sh.pvalue),
                "null_sasa_tot_spearman_rho": float(sp_sa.statistic),
                "null_sasa_tot_spearman_p": float(sp_sa.pvalue),
                "stageA_unbalanced_rho": stagea_rho,
                "beats_sasa_null": bool(float(sp_sh.statistic) > abs(float(sp_sa.statistic))),
                "beats_stageA_unbalanced": bool(float(sp_sh.statistic) > stagea_rho),
            },
            "ionic4_separation": {
                "max_ion_dG_shell_kcal": max_ion_dg,
                "min_neutral14_dG_shell_kcal": min_n14_dg,
                "all_ions_below_minus40": bool(max_ion_dg < -40.0),
                "ions_strictly_below_neutrals": bool(max_ion_dg < min_n14_dg),
                "all_ions_h_zero": all_ions_h_zero,
            },
            "species": by_species,
        }

    return {
        "schema": "rung31_stageA2_block2_whole_shell_aa_v1_0",
        "arms": {
            "living": _run_arm("living", rho_tet, eps_tet_l, check_conv_and_e3=True),
            "frozen": _run_arm("frozen", rho_tet, eps_tet_f, check_conv_and_e3=False),
            "cubic_density_sensitivity": _run_arm("living", rho_sc, eps_sc_l, check_conv_and_e3=False),
        },
    }


# =============================================================================
# Block 3: Blind Zero-Fitting Transfer Onto Sealed Phase 5 (1VII, 1CRN, 1PGB)
# =============================================================================

def compute_block3_transfer(
    b1_stagea: Dict[str, Any], b4_stagea: Dict[str, Any], block2_a2: Dict[str, Any]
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

    # Evaluate all 75 collective-breathing structures cleanly via locked hydration_model.cpp
    breath_cache: List[Dict[str, Any]] = []
    with tempfile.TemporaryDirectory(prefix="stagea2_b3_") as td:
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

    # Precompute exact analytical per-AA side-chain SASA vectors (exact tip_coarse CB!)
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

    arm_l = block2_a2["arms"]["living"]
    arm_f = block2_a2["arms"]["frozen"]
    g_eff_l = float(arm_l["gamma_eff_oil_water_kcal_per_A2"])
    g_eff_f = float(arm_f["gamma_eff_oil_water_kcal_per_A2"])
    g_cp = float(arm_l["gamma_CP_kcal_per_A2"])
    h_sh_l = np.array([float(arm_l["species"][aa]["h_shell_norm"]) for aa in AA_ORDER_20], float)
    h_sh_f = np.array([float(arm_f["species"][aa]["h_shell_norm"]) for aa in AA_ORDER_20], float)
    g_stagea = float(b4_stagea["hydration_scale"]["living"]["gamma_chem_kcal_per_A2"])
    h_stagea = np.array([float(b4_stagea["hydration_scale"]["living"]["by_aa"][aa]["h_chem_norm"]) for aa in AA_ORDER_20], float)

    sn_l, sd_l, sb_l = _dot_h("living", h_sh_l)
    sn_f, sd_f, sb_f = _dot_h("frozen", h_sh_f)
    sn_a, sd_a, sb_a = _dot_h("living", h_stagea)
    z_nat = {pid: 0.0 for pid in ("1vii", "1crn", "1pgb")}
    z_dec = [0.0] * len(inputs["items"])
    z_br = [(0.0, 0.0, 0.0)] * len(breath_cache)

    arms_out: Dict[str, Any] = {
        "baseline": _score_arm(0.0, False, z_nat, z_dec, z_br),
        "replace_burial_living": _score_arm(g_eff_l, True, sn_l, sd_l, sb_l),
        "replace_burial_frozen": _score_arm(g_eff_f, True, sn_f, sd_f, sb_f),
        "replace_burial_gamma_cp_ablation": _score_arm(g_cp, True, sn_l, sd_l, sb_l),
        "stageA_h_at_gamma_eff": _score_arm(g_eff_l, True, sn_a, sd_a, sb_a),
        "stageA_unbalanced_reference": _score_arm(g_stagea, True, sn_a, sd_a, sb_a),
    }

    # 200 deterministic shuffled-h permutations across the 19 non-Gly residues
    non_gly = [i for i, aa in enumerate(AA_ORDER_20) if aa != "GLY"]
    shuf_rows = []
    prim_wins = arms_out["replace_burial_living"]["static_recognition"]["wins_total"]
    for sd in SHUFFLE_SEEDS:
        rng = np.random.default_rng(sd)
        perm = rng.permutation(non_gly)
        h_s = h_sh_l.copy()
        for dst, src in zip(non_gly, perm):
            h_s[dst] = h_sh_l[src]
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
        "native_sasa_living": sn_l,
        "native_sasa_frozen": sn_f,
        "native_sasa_stageA": sn_a,
        "decoy_sasa_living": sd_l,
        "decoy_sasa_frozen": sd_f,
        "decoy_sasa_stageA": sd_a,
        "breathing_rows": [
            {
                "pid": bc["pid"], "grp": bc["grp"], "idx": bc["idx"],
                "wo_base": bc["wo_base"], "wc_base": bc["wc_base"],
                "d_bur_o": bc["d_bur_o"], "d_bur_c": bc["d_bur_c"],
                "drg_o": bc["drg_o"], "drg_c": bc["drg_c"],
                "area0_living": al[0].tolist(), "area_o_living": al[1].tolist(), "area_c_living": al[2].tolist(),
                "area0_frozen": af[0].tolist(), "area_o_frozen": af[1].tolist(), "area_c_frozen": af[2].tolist(),
                "sasa0_living": s_l[0], "sasa_o_living": s_l[1], "sasa_c_living": s_l[2],
                "sasa0_frozen": s_f[0], "sasa_o_frozen": s_f[1], "sasa_c_frozen": s_f[2],
                "sasa0_stageA": s_a[0], "sasa_o_stageA": s_a[1], "sasa_c_stageA": s_a[2],
            }
            for bc, al, af, s_l, s_f, s_a in zip(breath_cache, a_br_l, a_br_f, sb_l, sb_f, sb_a)
        ],
    }

    return {
        "schema": "rung31_stageA2_block3_transfer_v1_0",
        "arms": arms_out,
        "raw": raw_cases,
    }


def evaluate_gates(b1: Dict[str, Any], b2: Dict[str, Any], b3: Dict[str, Any]) -> Dict[str, Any]:
    clr = b1["living_water_clr_CP"]
    b1_ok = bool(
        (0.085 <= b1["gamma_CP_kcal_per_A2"] <= 0.116)
        and (1.0 < b1["eps_inf_tet"] < 3.0)
        and (50.0 <= b1["eps_w_tet"] <= 100.0)
        and (0.0 < b1["rho_tet_A_inv3"] < b1["rho_sc_A_inv3"])
        and (clr["ode_bulk_to_wall"]["max_step_dF"] <= 1e-12)
        and (clr["ode_wall_to_bulk"]["max_step_dF"] <= 1e-12)
        and (clr["ode_bulk_to_wall"]["k_end"] < 0.05 * clr["K_bulk"])
        and (abs(clr["ode_wall_to_bulk"]["k_end"] - clr["K_bulk"]) < 1e-6)
        and (clr["ode_wall_exact_zero_control"]["k_end"] == 0.0)
    )
    a2l = b2["arms"]["living"]
    b2_ok = bool(
        (a2l["max_e3_disp_err_kcal"] < 1e-11)
        and (a2l["max_e3_gb_err_kcal"] < 1e-11)
        and (a2l["min_B_minus_R_ang"] >= -1e-12)
        and (a2l["max_quad_2048_vs_4096_err_kcal"] < 0.05)
        and (0.0 < a2l["gamma_eff_oil_water_kcal_per_A2"] < a2l["gamma_CP_kcal_per_A2"])
    )
    nb = a2l["neutral14_benchmark"]
    io = a2l["ionic4_separation"]
    b3_ok = bool(
        (nb["whole_shell_spearman_rho"] >= 0.80)
        and (nb["whole_shell_spearman_p"] < 1e-3)
        and nb["beats_sasa_null"]
        and nb["beats_stageA_unbalanced"]
        and io["all_ions_below_minus40"]
        and io["ions_strictly_below_neutrals"]
        and io["all_ions_h_zero"]
    )
    tr_p = b3["arms"]["replace_burial_living"]
    tr_b = b3["arms"]["baseline"]
    tr_sh = b3["arms"]["shuffled_h_null"]
    b4_ok = bool(
        (tr_p["static_recognition"]["wins_total"] >= 58)
        and (tr_sh["n_perms"] * tr_p["static_recognition"]["wins_total"] > tr_sh["sum_wins"])
        and all(v == 0 for v in tr_p["static_recognition"]["decoys_below_native"].values())
        and ((tr_p["breathing_tug_of_war"]["extended"]["mean_P_R"] - tr_b["breathing_tug_of_war"]["extended"]["mean_P_R"]) > 0.5)
        and (tr_p["breathing_tug_of_war"]["extended"]["mean_P_R"] > tr_p["breathing_tug_of_war"]["compact"]["mean_P_R"])
    )
    return {
        "gate_B1_water_dielectric": b1_ok,
        "gate_B2_whole_shell_exactness": b2_ok,
        "gate_B3_amino_hydration": b3_ok,
        "gate_B4_protein_transfer": b4_ok,
        "diagnostics": {
            "B1_gamma_CP_kcal_A2": b1["gamma_CP_kcal_per_A2"],
            "B1_gamma_CP_mN_m": b1["gamma_CP_mN_per_m"],
            "B1_eps_w_tet": b1["eps_w_tet"],
            "B2_gamma_eff_oil_water": a2l["gamma_eff_oil_water_kcal_per_A2"],
            "B2_max_e3_err_kcal": max(a2l["max_e3_disp_err_kcal"], a2l["max_e3_gb_err_kcal"]),
            "B2_max_quad_diff_kcal": a2l["max_quad_2048_vs_4096_err_kcal"],
            "B3_n14_whole_shell_rho": nb["whole_shell_spearman_rho"],
            "B3_n14_whole_shell_p": nb["whole_shell_spearman_p"],
            "B3_n14_sasa_null_rho": nb["null_sasa_tot_spearman_rho"],
            "B3_max_ion_dG_kcal": io["max_ion_dG_shell_kcal"],
            "B4_replace_wins": tr_p["static_recognition"]["wins_total"],
            "B4_shuffled_mean_wins": tr_sh["mean_wins"],
            "B4_shuffled_perm_p": tr_sh["empirical_perm_p_one_sided"],
            "B4_stageA_h_at_gamma_eff_wins": b3["arms"]["stageA_h_at_gamma_eff"]["static_recognition"]["wins_total"],
            "B4_stageA_h_at_gamma_eff_below": b3["arms"]["stageA_h_at_gamma_eff"]["static_recognition"]["decoys_below_native"],
            "B4_replace_below_native": tr_p["static_recognition"]["decoys_below_native"],
            "B4_replace_PR_ext": tr_p["breathing_tug_of_war"]["extended"]["mean_P_R"],
            "B4_replace_PR_cmp": tr_p["breathing_tug_of_war"]["compact"]["mean_P_R"],
            "B4_replace_dPR_ext_vs_base": tr_p["breathing_tug_of_war"]["extended"]["mean_P_R"] - tr_b["breathing_tug_of_war"]["extended"]["mean_P_R"],
            "B4_ablation_gamma_cp_below": b3["arms"]["replace_burial_gamma_cp_ablation"]["static_recognition"]["decoys_below_native"],
        },
    }


def run_study(out_dir: Path, allow_dirty: bool = False) -> Dict[str, Any]:
    t0 = time.perf_counter()
    git = git_info()
    if git["dirty"] and not allow_dirty:
        raise RuntimeError("Git worktree is dirty; commit cleanly before confirmatory Stage A.2 run.")
    for path, expected in UPSTREAM_PINS.items():
        got = sha256_file(path)
        if got != expected:
            raise ValueError(f"Upstream SHA-256 mismatch on {path.relative_to(ROOT)}: {got} != {expected}")

    out_dir.mkdir(parents=True, exist_ok=True)
    source_files = [
        *UPSTREAM_PINS.keys(),
        TOOLS / "whole_shell_hydration.py",
        TOOLS / "check_whole_shell_hydration.py",
        TOOLS / "test_whole_shell_hydration.py",
        TOOLS / "WholeShellHydration.lean",
        TOOLS / "amino_geometries.py",
        TOOLS / "amino_chemistry.py",
        TOOLS / "tip_coarse.py",
        TOOLS / "bend_model.py",
        TOOLS / "hydration_calibrate.py",
        TOOLS / "hydration_model.cpp",
        TOOLS / "funnel_model.py",
        TOOLS / "fit_angles.py",
        ROOT / "docs/audits/whole-shell-hydration/protocol.md",
        ROOT / "docs/audits/whole-shell-hydration/axioms.txt",
    ]
    manifest = {str(p.relative_to(ROOT)): sha256_file(p) for p in sorted(set(source_files))}
    bundle_sha = sha256_bytes(encode_json(manifest))
    write_sealed_json(out_dir, "source.json", {
        "schema": "rung31_stageA2_source_v1_0",
        "git": git,
        "pre_run_bundle_sha256": bundle_sha,
        "manifest": manifest,
    })

    b1_sa = json.loads((STAGEA_DOC / "block1_atoms.json").read_text())
    b2_sa = json.loads((STAGEA_DOC / "block2_water.json").read_text())
    b4_sa = json.loads((STAGEA_DOC / "block4_amino_acids.json").read_text())

    b1 = compute_block1_water_dielectric(b1_sa, b2_sa)
    write_sealed_json(out_dir, "block1_water_dielectric.json", b1)
    print(f"[Stage A.2] Block 1 done in {time.perf_counter()-t0:.2f}s | gamma_CP={b1['gamma_CP_kcal_per_A2']:.5f}, eps_w={b1['eps_w_tet']:.2f}", flush=True)

    b2 = compute_block2_whole_shell(b1_sa, b4_sa, b1)
    write_sealed_json(out_dir, "block2_whole_shell_aa.json", b2)
    nb = b2["arms"]["living"]["neutral14_benchmark"]
    print(f"[Stage A.2] Block 2 done in {time.perf_counter()-t0:.2f}s | N14 rho={nb['whole_shell_spearman_rho']:.4f} (p={nb['whole_shell_spearman_p']:.2e}), gamma_eff={b2['arms']['living']['gamma_eff_oil_water_kcal_per_A2']:.5f}", flush=True)

    b3 = compute_block3_transfer(b1_sa, b4_sa, b2)
    write_sealed_json(out_dir, "block3_transfer.json", b3)
    rp = b3["arms"]["replace_burial_living"]
    print(f"[Stage A.2] Block 3 done in {time.perf_counter()-t0:.2f}s | wins={rp['static_recognition']['wins_total']}/72 below={rp['static_recognition']['decoys_below_native']} PR_ext={rp['breathing_tug_of_war']['extended']['mean_P_R']:+.3f}", flush=True)

    gates = evaluate_gates(b1, b2, b3)
    summary = {
        "schema": "rung31_stageA2_summary_v1_0",
        "pre_run_bundle_sha256": bundle_sha,
        "gates": gates,
    }
    write_sealed_json(out_dir, "summary.json", summary)
    print(f"[Stage A.2] Gates: { {k: v for k, v in gates.items() if k.startswith('gate_')} }", flush=True)
    return summary


def main() -> None:
    ap = argparse.ArgumentParser(description="Rung 31 Stage A.2 — Whole-Shell Coherence Hydration")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_run = sub.add_parser("run")
    p_run.add_argument("--out", type=Path, required=True)
    p_run.add_argument("--allow-dirty", action="store_true")
    args = ap.parse_args()
    if args.cmd == "run":
        run_study(args.out, args.allow_dirty)


if __name__ == "__main__":
    main()
