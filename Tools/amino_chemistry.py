"""Rung 31 Stage A (v1.2) — Bottom-Up Living Coherence Chemistry Bridge Driver.

Derives liquid water, the repeating peptide backbone, and all 20 canonical amino acids
strictly from our locked LP094 -> LP095 -> LP096 living atomic electron clouds and
untouched LP096 C99 SCF + CliffordCLR engine (zero neural networks, zero empirical
protein fitting, zero native coordinates in Blocks 1-4).

Incorporates all Round 1 & Round 2 Astra + Fable scientific review fixes:
  - Block 1: Exact real-space radial electron-cloud overlap S_rho(R) > 0 and exact
    Born-Mayer Tang-Toennies damping exponent b_ov = -d(ln S_rho)/dR at contact.
  - Block 2: Level-matched 6-31G -> 6-31+G(d,p) water dimer/trimer/tetramer cooperativity
    ladder, strictly fixed-R_OO (2.95 A) signed angular bend scan, and honest conditional
    living-water CliffordCLR parameterization + continuous RK4 Lyapunov descent.
  - Block 3: NMA trans/cis + 2-harmonic amide fit (checking c1>=0, c2>=0) + matched
    6-31G(d,p) H-bond exchange cycle + clearly labeled Formamide cross-molecule diffuse check.
  - Block 4: Uniform R-H Wolfenden 1981 Table I analogs (distinct LEU=isobutane vs
    ILE=n-butane; tertiary N-methylpyrrolidine PRO; out-of-plane MET/PRO/CSS lone pairs;
    C=O acceptor ASN/GLN; primary 6-31+G(d,p) on anions ASP-/GLU-); exact analytical
    E(3)-invariant stereographic Green's-theorem SASA (< 1e-9 A^2 across SO(3)); ZERO
    hand-written N_POL_SITES table; 14 neutral Wolfenden benchmark vs SASA-only null +
    separate physiological 4-ion separation gate.
  - Block 5: Exact hydration_model.cpp Trial/FreshWater breathing engine (fit::moved,
    3n-2+i phi / 4n-2+i psi, verified dRg_open > 0 & dRg_close < 0), build_hydration_lib,
    exact locked Tools/tip_coarse.py:45-55 CB placement + exact analytical SASA, primary
    burial-replacement arm (replacing Phase 5 E_burial while keeping shielded/np_live intact),
    frozen-atom sensitivity, additive secondary diagnostic, 5-permutation shuffled-h causal
    control, and full per-case raw arrays stored for 100% independent verification.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import ctypes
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
from scipy.linalg import eigh
from scipy.special import i0, i1
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[1]
LP = ROOT / "experiments" / "lattice_physics"
TOOLS = ROOT / "Tools"
if str(LP) not in sys.path:
    sys.path.insert(0, str(LP))
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import exp_lp096_living_covalent_bonding_and_cgc as lp96
import amino_geometries as ag

# Exact physical constants (CODATA 2022)
BOHR_TO_ANG = 0.529177210903
ANG_TO_BOHR = 1.0 / BOHR_TO_ANG
HA_TO_KCAL = 627.5094740631
KB_KCAL_PER_MOL_K = 0.00198720425864083
T_PHYS_K = 310.0
AU_TO_DEBYE = 2.541746473

# Locked immutable upstream paths & SHA-256 pins
FF_PATH = LP / "results" / "exp_lp096_r3d_10elem_form_factors.json"
BSE_PATH = LP / "data" / "bse_pople_bio_v1.json"
LP96_PATH = LP / "exp_lp096_living_covalent_bonding_and_cgc.py"
HYD_DOC = ROOT / "docs" / "audits" / "hydration-shell"

LP96_C99_PIN = "efe7cba95bc70d6ef77d1b8989750fcb6140a18e65ac8b53536bee196198b8dc"
UPSTREAM_PINS = {
    LP96_PATH: "415a1b2edd8177bc55fdf979d42cb65455288d687e439284be8538b9b5fd9c17",
    FF_PATH: "070adb72b410e7263fd62a9b30aa28003ca1f4481d3859a3066191fffc24c8eb",
    BSE_PATH: "2ca943393cefaba1fc21f3f7fc86932803439448539f6ae7876340a6c41408f4",
    HYD_DOC / "inputs.json.gz": "6414b94d124a0ced35d89e5d8462085616ce7e636346044e8aa35e522bb3bf08",
    HYD_DOC / "labels.json.gz": "4ef3dac545f43028c4786f63e62a6db78e5d56e0fbc630488d013d77f8895c61",
    HYD_DOC / "graded.json.gz": "1c1ce2a155d5689a5754596e4b3e71887baef4bdc5ad5fd9924d60b4f486e162",
    HYD_DOC / "native_trajectories.json.gz": "57b3efb264129eabbc70a4450660b98a223a086b3c0d7d404555ebfeba4af1a1",
}

BIO_ELEMENTS = (1, 6, 7, 8, 15, 16)
VALENCE_E = {1: 1, 6: 4, 7: 5, 8: 6, 15: 5, 16: 6}

# Standard amino-acid integer encoding in Rung 31 Tools (alphabetical 1-letter ACDEFGHIKLMNPQRSTVWY)
AA_ORDER_20 = (
    "ALA", "CYS", "ASP", "GLU", "PHE", "GLY", "HIS", "ILE", "LYS", "LEU",
    "MET", "ASN", "PRO", "GLN", "ARG", "SER", "THR", "VAL", "TRP", "TYR",
)

# 5 fixed deterministic permutations of non-Gly residue indices (for Block 5 shuffled-h causal null)
SHUFFLE_SEEDS = (3101, 3102, 3103, 3104, 3105)

# Worker process global cache
_W_SO: Optional[str] = None
_W_LIB: Optional[ctypes.CDLL] = None
_W_BSE: Optional[Dict[str, Any]] = None


def _init_worker(so_path: str, bse_path_str: str) -> None:
    global _W_SO, _W_LIB, _W_BSE
    _W_SO = so_path
    _W_LIB = lp96.get_c99_lib(so_path)
    _W_BSE = lp96.load_bse_bases(Path(bse_path_str))


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(p: Path) -> str:
    return sha256_bytes(p.read_bytes())


def encode_json(obj: Any) -> bytes:
    return (json.dumps(obj, sort_keys=True, allow_nan=False, indent=2) + "\n").encode("utf-8")


def write_sealed_json(out_dir: Path, name: str, obj: Any) -> str:
    raw = encode_json(obj)
    p = out_dir / name
    p.write_bytes(raw)
    dig = sha256_bytes(raw)
    (out_dir / f"{name}.sha256").write_text(f"{dig}  {name}\n", encoding="utf-8")
    return dig


def fib_sphere(n_pts: int) -> np.ndarray:
    i = np.arange(n_pts, dtype=np.float64)
    phi = math.pi * (3.0 - math.sqrt(5.0))
    y = 1.0 - 2.0 * (i + 0.5) / n_pts
    r = np.sqrt(np.maximum(0.0, 1.0 - y * y))
    th = phi * i
    return np.stack([np.cos(th) * r, y, np.sin(th) * r], axis=1)


FIB_26 = fib_sphere(26)  # Connolly shell grid for ESP fitting


def _sasa_arc_integral(a: float, b: float, rho: float, t1: float, t2: float) -> float:
    """Exact line integral of 2*(u dv - v du)/(1 + u^2 + v^2) along circle (a,b,rho) from t1 to t2."""
    dt = t2 - t1
    if dt <= 1e-15:
        return 0.0
    c = math.hypot(a, b)
    A = 1.0 + c * c + rho * rho
    B = 2.0 * c * rho
    disc = math.sqrt(max((1.0 + (c - rho) ** 2) * (1.0 + (c + rho) ** 2), 1e-30))
    coef = (rho * rho - c * c - 1.0) / disc
    if dt >= 2.0 * math.pi - 1e-13:
        return 2.0 * math.pi * (1.0 + coef)
    if c < 1e-14:
        return dt * (1.0 + coef)
    phi0 = math.atan2(b, a)
    k = math.sqrt((A - B) / (A + B))

    def _antideriv(s: float) -> float:
        turns = math.floor((s + math.pi) / (2.0 * math.pi))
        s_w = s - turns * 2.0 * math.pi
        hw = 0.5 * s_w
        return 2.0 * (math.atan2(k * math.sin(hw), math.cos(hw)) + turns * math.pi)

    return dt + coef * (_antideriv(t2 - phi0) - _antideriv(t1 - phi0))


def exact_exposed_solid_angle_nbrs(
    ci: np.ndarray, Ri: float, c_nbr: np.ndarray, r_nbr: np.ndarray
) -> float:
    """Exact analytical exposed solid angle in [0, 4*pi] of sphere (ci, Ri) given overlapping
    neighbor spheres (c_nbr, r_nbr), via stereographic projection + Green's theorem (ARVO/Stokes).
    Strictly E(3)-invariant (< 1e-10 A^2 across arbitrary 3D rotations)."""
    if len(r_nbr) == 0:
        return 4.0 * math.pi
    dv = c_nbr - ci[None, :]
    d = np.sqrt(np.sum(dv * dv, axis=1))
    if np.any(d + Ri <= r_nbr + 1e-12):
        return 0.0
    keep = (d > 1e-12) & (d < Ri + r_nbr - 1e-12) & (d + r_nbr > Ri + 1e-12)
    if not np.any(keep):
        return 4.0 * math.pi
    dv, d, r_nbr = dv[keep], d[keep], r_nbr[keep]
    U = dv / d[:, None]
    CA = np.clip((Ri * Ri + d * d - r_nbr * r_nbr) / (2.0 * Ri * d), -1.0, 1.0)
    uniq: List[int] = []
    for idx in range(len(CA)):
        dup = False
        for uidx in uniq:
            if float(np.dot(U[idx], U[uidx])) > 1.0 - 1e-12 and abs(float(CA[idx] - CA[uidx])) < 1e-11:
                dup = True
                break
        if not dup:
            uniq.append(idx)
    U, CA = U[uniq], CA[uniq]
    SA = np.sqrt(np.maximum(0.0, 1.0 - CA * CA))
    m = len(CA)
    if m == 1:
        return 2.0 * math.pi * (1.0 + float(CA[0]))

    N_pole = U[0].copy()
    best_gap = float(np.min(np.abs(U @ N_pole - CA)))
    if best_gap < 1e-2:
        u0 = U[0]
        ref = np.array([1.0, 0.0, 0.0]) if abs(u0[0]) < 0.8 else np.array([0.0, 1.0, 0.0])
        e1 = np.cross(u0, ref)
        e1 /= np.linalg.norm(e1)
        e2 = np.cross(u0, e1)
        a0 = math.acos(float(CA[0]))
        for step in range(1, 64):
            r_ang = min(0.5 * a0, 0.05 * (step / 8.0))
            phi = step * 2.399963229728653
            cand = math.cos(r_ang) * u0 + math.sin(r_ang) * (math.cos(phi) * e1 + math.sin(phi) * e2)
            cand /= np.linalg.norm(cand)
            if float(cand @ u0) <= float(CA[0]) + 1e-5:
                continue
            gap = float(np.min(np.abs(U @ cand - CA)))
            if gap > best_gap:
                best_gap, N_pole = gap, cand
            if best_gap > 5e-2:
                break
        if best_gap < 1e-4:
            golden = math.pi * (3.0 - math.sqrt(5.0))
            for k in range(256):
                z = 1.0 - 2.0 * (k + 0.5) / 256.0
                r = math.sqrt(max(0.0, 1.0 - z * z))
                cand = np.array([r * math.cos(golden * k), r * math.sin(golden * k), z])
                dots = U @ cand
                if np.any(dots > CA + 1e-5):
                    gap = float(np.min(np.abs(dots - CA)))
                    if gap > best_gap:
                        best_gap, N_pole = gap, cand

    ref = np.array([1.0, 0.0, 0.0]) if abs(N_pole[0]) < 0.8 else np.array([0.0, 1.0, 0.0])
    ex = np.cross(N_pole, ref)
    ex /= np.linalg.norm(ex)
    ey = np.cross(N_pole, ex)
    ux, uy, uz = U @ ex, U @ ey, U @ N_pole
    Dj = CA - uz
    a = ux / Dj
    b = uy / Dj
    rho = SA / np.abs(Dj)
    is_outer = Dj < 0.0
    total_omega = 0.0
    TWO_PI = 2.0 * math.pi
    for j in range(m):
        aj, bj, rj = float(a[j]), float(b[j]), float(rho[j])
        blocked: List[Tuple[float, float]] = []
        fully_blocked = False
        for k in range(m):
            if k == j:
                continue
            ak, bk, rk = float(a[k]), float(b[k]), float(rho[k])
            dist = math.hypot(ak - aj, bk - bj)
            if not is_outer[k]:
                if dist >= rj + rk - 1e-13:
                    continue
                if dist + rj <= rk + 1e-13:
                    fully_blocked = True
                    break
                if dist + rk <= rj + 1e-13:
                    continue
                gamma = math.acos(max(-1.0, min(1.0, (rj * rj + dist * dist - rk * rk) / (2.0 * rj * dist))))
                phi = math.atan2(bk - bj, ak - aj)
                lo, hi = phi - gamma, phi + gamma
            else:
                if dist + rj <= rk - 1e-13:
                    continue
                if dist >= rj + rk - 1e-13 or dist + rk <= rj + 1e-13:
                    fully_blocked = True
                    break
                gamma = math.acos(max(-1.0, min(1.0, (rj * rj + dist * dist - rk * rk) / (2.0 * rj * dist))))
                phi = math.atan2(bk - bj, ak - aj)
                lo, hi = phi + gamma, phi - gamma + TWO_PI
            lo_m = lo % TWO_PI
            span = hi - lo
            if span >= TWO_PI - 1e-13:
                fully_blocked = True
                break
            if span <= 1e-13:
                continue
            hi_m = lo_m + span
            if hi_m <= TWO_PI:
                blocked.append((lo_m, hi_m))
            else:
                blocked.append((lo_m, TWO_PI))
                blocked.append((0.0, hi_m - TWO_PI))
        if fully_blocked:
            continue
        sign = 1.0 if is_outer[j] else -1.0
        if not blocked:
            total_omega += sign * _sasa_arc_integral(aj, bj, rj, 0.0, TWO_PI)
            continue
        blocked.sort()
        merged = [list(blocked[0])]
        for lo, hi in blocked[1:]:
            if lo <= merged[-1][1] + 1e-13:
                if hi > merged[-1][1]:
                    merged[-1][1] = hi
            else:
                merged.append([lo, hi])
        cur = 0.0
        for lo, hi in merged:
            if lo > cur + 1e-13:
                total_omega += sign * _sasa_arc_integral(aj, bj, rj, cur, lo)
            cur = max(cur, hi)
        if cur < TWO_PI - 1e-13:
            total_omega += sign * _sasa_arc_integral(aj, bj, rj, cur, TWO_PI)
    return max(0.0, min(4.0 * math.pi, total_omega))


def tip_coarse_cb(bb: np.ndarray) -> np.ndarray:
    """Exact virtual CB placement matching locked Tools/tip_coarse.py lines 45-55."""
    bb = np.asarray(bb, dtype=np.float64)
    n_at, ca, carbon = bb[:, 0], bb[:, 1], bb[:, 2]

    def _u(v: np.ndarray) -> np.ndarray:
        return v / np.sqrt(np.sum(v * v, axis=-1, keepdims=True))

    u = _u(n_at - ca)
    v = _u(carbon - ca)
    z = _u(np.cross(u, v))
    tangent = _u(v - u * np.sum(v * u, axis=-1, keepdims=True))
    opening = math.radians(110.5)
    offset = math.radians(-122.68)
    ray = _u(u * math.cos(opening) + (tangent * math.cos(offset) - z * math.sin(offset)) * math.sin(opening))
    ray[0] = -0.57735026919 * _u(u[0] + v[0]) + 0.81649658093 * z[0]
    ray[0] = _u(ray[0])
    return ca + ray * 1.53


# =============================================================================
# Block 1: Living vs Frozen Atomic Cloud Invariants, Real-Space S_rho & b_ov
# =============================================================================

def tt_damp6(x: float) -> float:
    if x <= 0.0:
        return 0.0
    if x > 45.0:
        return 1.0
    poly = 1.0 + x * (1.0 + x * (0.5 + x * (1.0 / 6.0 + x * (1.0 / 24.0 + x * (1.0 / 120.0 + x / 720.0)))))
    return max(0.0, 1.0 - math.exp(-x) * poly)


def _realspace_overlap_bohr3(
    ru: np.ndarray, rho_a: np.ndarray, g_b: np.ndarray, R_bohr: float
) -> float:
    """Exact spherical-shell real-space convolution S_rho(R) = (2 pi / R) int r1 rho_A(r1) [G_B(R+r1) - G_B(|R-r1|)] dr1."""
    g_hi = np.interp(R_bohr + ru, ru, g_b, right=float(g_b[-1]))
    g_lo = np.interp(np.abs(R_bohr - ru), ru, g_b, right=float(g_b[-1]))
    return (2.0 * math.pi / R_bohr) * float(np.trapezoid(ru * rho_a * (g_hi - g_lo), ru))


def compute_block1_atoms() -> Dict[str, Any]:
    ff = json.loads(FF_PATH.read_bytes())
    assert ff.get("schema") == "exp_lp096_r3d_atomic_ff_v1"
    ru = np.linspace(0.0, 25.0, 2501)  # dr = 0.01 bohr uniform grid for real-space overlap
    arms_out: Dict[str, Any] = {}

    for arm in ("living", "frozen"):
        elems: Dict[str, Any] = {}
        rho_u_map: Dict[int, np.ndarray] = {}
        g_u_map: Dict[int, np.ndarray] = {}
        for z in BIO_ELEMENTS:
            el = ff["elements"][str(z)]
            b = el[arm]
            r = np.asarray(b["r_q_bohr"], dtype=np.float64)
            w = np.asarray(b["w_q_bohr"], dtype=np.float64)
            rho_rad = np.asarray(b["rho_rad_per_bohr"], dtype=np.float64)
            rho_3d = rho_rad / (4.0 * math.pi * np.maximum(r * r, 1e-30))
            z_int = float(np.sum(w * rho_rad))
            r2 = float(np.sum(w * rho_rad * r * r))
            r4 = float(np.sum(w * rho_rad * (r ** 4)))
            cs_ratio = (r2 * r2) / (z_int * r4)

            def _isodensity_ang(thresh: float) -> Tuple[float, float]:
                idx = np.where(rho_3d >= thresh)[0]
                i = int(idx[-1])
                y0 = math.log(float(rho_3d[i]))
                y1 = math.log(max(float(rho_3d[i + 1]), 1e-300))
                t = (math.log(thresh) - y0) / (y1 - y0)
                rb = float(r[i] + t * (r[i + 1] - r[i]))
                slope = -(y1 - y0) / float(r[i + 1] - r[i])
                return rb * BOHR_TO_ANG, slope

            r_vdw_002, b_tail = _isodensity_ang(0.002)
            r_vdw_001, _ = _isodensity_ang(0.001)
            alpha_kw = (4.0 / (9.0 * float(z))) * (r2 * r2)

            # Log-linear interpolation of 3D electron density onto uniform grid for exact real-space overlap
            rho_u = np.exp(np.interp(ru, r, np.log(np.maximum(rho_3d, 1e-300))))
            integ = ru * rho_u
            g_u = np.zeros_like(ru)
            g_u[1:] = np.cumsum(0.5 * (integ[:-1] + integ[1:]) * np.diff(ru))
            rho_u_map[z] = rho_u
            g_u_map[z] = g_u

            elems[str(z)] = {
                "Z": int(z),
                "symbol": el["symbol"],
                "N_val": int(VALENCE_E[z]),
                "Z_int": z_int,
                "norm_err": abs(z_int - float(z)),
                "r2_bohr2": r2,
                "r4_bohr4": r4,
                "cauchy_schwarz_ratio": cs_ratio,
                "R_vdW_ang": r_vdw_002,
                "R_vdW_bohr": r_vdw_002 * ANG_TO_BOHR,
                "R_001_ang": r_vdw_001,
                "b_tail_inv_bohr": b_tail,
                "alpha_kw_au": alpha_kw,
                "E_tot_Ha": float(b["E_tot_Ha"]),
                "living_vs_frozen_ff_max_diff": float(el["living_vs_frozen_max_abs_diff"]),
            }

        pairs: Dict[str, Any] = {}
        h_fd = 0.05  # bohr for exact log-derivative of S_rho(R) at contact
        for i_idx, za in enumerate(BIO_ELEMENTS):
            for zb in BIO_ELEMENTS[i_idx:]:
                ea = elems[str(za)]
                eb = elems[str(zb)]
                aa, ab = ea["alpha_kw_au"], eb["alpha_kw_au"]
                na, nb = float(ea["N_val"]), float(eb["N_val"])
                c6 = 1.5 * (aa * ab) / (math.sqrt(aa / na) + math.sqrt(ab / nb))
                c6_aa = 0.75 * aa * math.sqrt(aa * na)
                c6_bb = 0.75 * ab * math.sqrt(ab * nb)
                geom_mean = math.sqrt(c6_aa * c6_bb)
                r_sum_bohr = ea["R_vdW_bohr"] + eb["R_vdW_bohr"]
                r_cont_ang = ea["R_vdW_ang"] + eb["R_vdW_ang"]
                # Exact real-space electron-cloud overlap S_rho(R_contact) > 0 and Born-Mayer slope b_ov!
                s_0 = _realspace_overlap_bohr3(ru, rho_u_map[za], g_u_map[zb], r_sum_bohr)
                s_m = _realspace_overlap_bohr3(ru, rho_u_map[za], g_u_map[zb], r_sum_bohr - h_fd)
                s_p = _realspace_overlap_bohr3(ru, rho_u_map[za], g_u_map[zb], r_sum_bohr + h_fd)
                b_ov = -(math.log(s_p) - math.log(s_m)) / (2.0 * h_fd)
                f6_cont = tt_damp6(b_ov * r_sum_bohr)
                key = f"{ea['symbol']}-{eb['symbol']}"
                pairs[key] = {
                    "Za": int(za), "Zb": int(zb),
                    "C6_au": c6,
                    "C6_geom_bound_au": geom_mean,
                    "geom_margin": geom_mean - c6,
                    "S_rho_contact_bohr3": s_0,
                    "S_rho_contact_inv_A3": s_0 / (BOHR_TO_ANG ** 3),
                    "b_ov_inv_bohr": b_ov,
                    "f6_at_contact": f6_cont,
                    "R_contact_ang": r_cont_ang,
                    "E_disp_contact_kcal": -f6_cont * c6 / (r_sum_bohr ** 6) * HA_TO_KCAL,
                }
        arms_out[arm] = {"elements": elems, "pairs": pairs}

    diffs = {}
    for z in BIO_ELEMENTS:
        el_l = arms_out["living"]["elements"][str(z)]
        el_f = arms_out["frozen"]["elements"][str(z)]
        diffs[el_l["symbol"]] = {
            "dR_vdW_ang": el_l["R_vdW_ang"] - el_f["R_vdW_ang"],
            "dAlpha_au": el_l["alpha_kw_au"] - el_f["alpha_kw_au"],
            "dE_tot_Ha": el_l["E_tot_Ha"] - el_f["E_tot_Ha"],
            "ff_max_abs_diff": el_l["living_vs_frozen_ff_max_diff"],
        }
    return {
        "schema": "rung31_stageA_block1_atoms_v1_1",
        "ff_sha256": sha256_file(FF_PATH),
        "arms": arms_out,
        "living_vs_frozen_diffs": diffs,
    }


def _pair_lookup(atom_arm: Dict[str, Any], za: int, zb: int) -> Tuple[float, float]:
    sa = atom_arm["elements"][str(za)]["symbol"]
    sb = atom_arm["elements"][str(zb)]["symbol"]
    key = f"{sa}-{sb}" if f"{sa}-{sb}" in atom_arm["pairs"] else f"{sb}-{sa}"
    p = atom_arm["pairs"][key]
    return float(p["C6_au"]), float(p["b_ov_inv_bohr"])


def intermolecular_dispersion_kcal(
    Z: np.ndarray, xyz_bohr: np.ndarray, frags: List[List[int]], atom_arm: Dict[str, Any]
) -> float:
    e_ha = 0.0
    n_frags = len(frags)
    for fa_idx in range(n_frags):
        for fb_idx in range(fa_idx + 1, n_frags):
            for i in frags[fa_idx]:
                zi = int(round(float(Z[i])))
                for j in frags[fb_idx]:
                    zj = int(round(float(Z[j])))
                    r = float(np.linalg.norm(xyz_bohr[i] - xyz_bohr[j]))
                    c6, bd = _pair_lookup(atom_arm, zi, zj)
                    e_ha += -tt_damp6(bd * r) * c6 / (r ** 6)
    return e_ha * HA_TO_KCAL


# =============================================================================
# Quantum ESP Charges, Lowdin Charges, COM Dipoles, Quadrupoles, Analytical SASA
# =============================================================================

def compute_lowdin_charges(Z: np.ndarray, D_low: np.ndarray, basis: Dict[str, Any]) -> np.ndarray:
    n = len(Z)
    q = np.zeros(n, dtype=np.float64)
    ao_atom = basis["ao_atom"]
    diag = np.diag(D_low)
    for a in range(n):
        q[a] = float(Z[a]) - float(np.sum(diag[ao_atom == a]))
    return q


def compute_esp_charges(
    lib: ctypes.CDLL, xyz_bohr: np.ndarray, Z: np.ndarray, basis: Dict[str, Any],
    Ptot: np.ndarray, q_low: np.ndarray, net_charge: int, atom_arm: Dict[str, Any],
) -> Tuple[np.ndarray, float, int]:
    """Exact ChElPG-Fibonacci quantum ESP partial charges using untouched LP096 c_compute_1e."""
    n = len(Z)
    r_vdw_bohr = np.array([atom_arm["elements"][str(int(round(float(z))))]["R_vdW_bohr"] for z in Z], float)
    pts = []
    for scale in (1.5, 1.9):
        for a in range(n):
            cand = xyz_bohr[a][None, :] + (scale * r_vdw_bohr[a]) * FIB_26
            dists = np.linalg.norm(cand[:, None, :] - xyz_bohr[None, :, :], axis=-1)
            ok = np.all(dists >= (1.35 * r_vdw_bohr[None, :]), axis=1)
            if np.any(ok):
                pts.append(cand[ok])
    grid = np.vstack(pts)
    n_g = len(grid)

    n_ao = basis["n_ao"]
    S_tmp = np.zeros((n_ao, n_ao), dtype=np.float64)
    T_tmp = np.zeros((n_ao, n_ao), dtype=np.float64)
    V_tmp = np.zeros((n_ao, n_ao), dtype=np.float64)
    xyz_ext = np.zeros((n + 1, 3), dtype=np.float64)
    xyz_ext[:n] = xyz_bohr
    Z_probe = np.zeros(n + 1, dtype=np.float64)
    Z_probe[n] = 1.0

    dist_gA = np.linalg.norm(grid[:, None, :] - xyz_bohr[None, :, :], axis=-1)
    inv_r = 1.0 / dist_gA
    v_nuc = inv_r @ Z
    v_elec = np.zeros(n_g, dtype=np.float64)

    p_sh_atom = basis["sh_atom"].ctypes.data_as(lp96._C_IP)
    p_sh_L = basis["sh_L"].ctypes.data_as(lp96._C_IP)
    p_sh_ao0 = basis["sh_ao0"].ctypes.data_as(lp96._C_IP)
    p_sh_p0 = basis["sh_p0"].ctypes.data_as(lp96._C_IP)
    p_sh_np = basis["sh_np"].ctypes.data_as(lp96._C_IP)
    p_exp = basis["prim_exp"].ctypes.data_as(lp96._C_DP)
    p_coef = basis["prim_coef"].ctypes.data_as(lp96._C_DP)
    p_S = S_tmp.ctypes.data_as(lp96._C_DP)
    p_T = T_tmp.ctypes.data_as(lp96._C_DP)
    p_V = V_tmp.ctypes.data_as(lp96._C_DP)
    p_Z = Z_probe.ctypes.data_as(lp96._C_DP)

    for g in range(n_g):
        xyz_ext[n] = grid[g]
        lib.c_compute_1e(
            n + 1, xyz_ext.ctypes.data_as(lp96._C_DP), p_Z,
            basis["n_shells"], p_sh_atom, p_sh_L, p_sh_ao0, p_sh_p0, p_sh_np,
            p_exp, p_coef, n_ao, p_S, p_T, p_V,
        )
        v_elec[g] = float(np.sum(Ptot * V_tmp))

    v_esp = v_nuc + v_elec
    lam = 1e-4
    A_mat = np.zeros((n + 1, n + 1), dtype=np.float64)
    A_mat[:n, :n] = (inv_r.T @ inv_r) + lam * np.eye(n)
    A_mat[:n, n] = 1.0
    A_mat[n, :n] = 1.0
    rhs = np.zeros(n + 1, dtype=np.float64)
    rhs[:n] = (inv_r.T @ v_esp) + lam * q_low
    rhs[n] = float(net_charge)
    sol = np.linalg.solve(A_mat, rhs)
    q_esp = sol[:n]
    q_esp = q_esp + (float(net_charge) - float(np.sum(q_esp))) / float(n)
    v_fit = inv_r @ q_esp
    rms_kcal = float(np.sqrt(np.mean((v_fit - v_esp) ** 2))) * HA_TO_KCAL
    return q_esp, rms_kcal, n_g


def compute_multipoles_and_e3_check(
    xyz_bohr: np.ndarray, Z: np.ndarray, q: np.ndarray
) -> Dict[str, Any]:
    masses = np.array([ag.ATOMIC_MASS[int(round(float(z)))] for z in Z], dtype=np.float64)
    com = np.sum(masses[:, None] * xyz_bohr, axis=0) / float(np.sum(masses))
    rel = xyz_bohr - com[None, :]
    mu_au = np.sum(q[:, None] * rel, axis=0)
    mu_debye = float(np.linalg.norm(mu_au)) * AU_TO_DEBYE
    r2 = np.sum(rel * rel, axis=1)
    Q_mat = np.zeros((3, 3), dtype=np.float64)
    for a in range(3):
        for b in range(3):
            Q_mat[a, b] = float(np.sum(q * (3.0 * rel[:, a] * rel[:, b] - (r2 if a == b else 0.0))))
    th = 0.731
    c, s = math.cos(th), math.sin(th)
    R1 = np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]])
    c2, s2 = math.cos(0.419), math.sin(0.419)
    R2 = np.array([[1.0, 0.0, 0.0], [0.0, c2, -s2], [0.0, s2, c2]])
    R = R1 @ R2
    t_shift = np.array([3.14159, -2.71828, 1.61803])
    xyz_tr = (xyz_bohr @ R.T) + t_shift[None, :]
    com_tr = np.sum(masses[:, None] * xyz_tr, axis=0) / float(np.sum(masses))
    mu_tr = np.sum(q[:, None] * (xyz_tr - com_tr[None, :]), axis=0)
    e3_vec_err = float(np.linalg.norm(mu_tr - (R @ mu_au)))
    e3_norm_err = abs(float(np.linalg.norm(mu_tr)) - float(np.linalg.norm(mu_au)))
    return {
        "com_bohr": com.tolist(),
        "dipole_vec_au": mu_au.tolist(),
        "dipole_debye": mu_debye,
        "quadrupole_au": Q_mat.tolist(),
        "e3_equivariance_err_au": e3_vec_err,
        "e3_norm_invariance_err_au": e3_norm_err,
    }


def compute_mol_sasa_and_volume(
    xyz_ang: np.ndarray, Z: np.ndarray, atom_arm: Dict[str, Any]
) -> Dict[str, float]:
    """Exact analytical E(3)-invariant 3D SASA (stereographic Green's theorem) using Block 1 Bader 0.002 radii."""
    r_w = float(atom_arm["elements"]["8"]["R_vdW_ang"])
    r_at = np.array([atom_arm["elements"][str(int(round(float(z))))]["R_vdW_ang"] for z in Z], float)
    R = r_at + r_w
    n = len(Z)
    diff = xyz_ang[:, None, :] - xyz_ang[None, :, :]
    dmat = np.sqrt(np.sum(diff * diff, axis=-1))
    is_polar_h = np.zeros(n, dtype=bool)
    for i in range(n):
        if int(round(float(Z[i]))) == 1:
            for j in range(n):
                if j != i and int(round(float(Z[j]))) in (7, 8) and dmat[i, j] < 1.25:
                    is_polar_h[i] = True
                    break
    sasa_tot = 0.0
    sasa_np = 0.0
    sasa_pol = 0.0
    for a in range(n):
        nbrs = np.flatnonzero((dmat[a] < (R[a] + R)) & (np.arange(n) != a))
        omega = exact_exposed_solid_angle_nbrs(xyz_ang[a], float(R[a]), xyz_ang[nbrs], R[nbrs])
        area = (float(R[a]) ** 2) * omega
        sasa_tot += area
        za = int(round(float(Z[a])))
        if za in (7, 8) or is_polar_h[a]:
            sasa_pol += area
        else:
            sasa_np += area
    # Deterministic vdW volume on 0.20 A grid
    lo = np.min(xyz_ang - r_at[:, None], axis=0) - 0.1
    hi = np.max(xyz_ang + r_at[:, None], axis=0) + 0.1
    xs = np.arange(lo[0], hi[0], 0.20)
    ys = np.arange(lo[1], hi[1], 0.20)
    zs = np.arange(lo[2], hi[2], 0.20)
    gx, gy, gz = np.meshgrid(xs, ys, zs, indexing="ij")
    gpts = np.stack([gx.ravel(), gy.ravel(), gz.ravel()], axis=1)
    inside = np.zeros(len(gpts), dtype=bool)
    for a in range(n):
        inside |= (np.sum((gpts - xyz_ang[a][None, :]) ** 2, axis=1) <= r_at[a] ** 2)
    vol = float(np.sum(inside)) * (0.20 ** 3)
    return {
        "r_probe_ang": r_w,
        "sasa_total_A2": sasa_tot,
        "sasa_nonpolar_A2": sasa_np,
        "sasa_polar_A2": sasa_pol,
        "vdw_volume_A3": vol,
    }


def solve_scf_robust(
    lib: ctypes.CDLL, xyz_bohr: np.ndarray, Z: np.ndarray, bas: Dict[str, Any],
    charge: int = 0, mult: int = 1, tol: float = 1e-10, need_grad: bool = False,
    init_P: Optional[Tuple[np.ndarray, np.ndarray]] = None,
) -> Dict[str, Any]:
    """Call untouched pinned LP096 solve_scf with automatic warm-restart if GDM stops
    just short of tol (err < 1e-3), turning a near-converged density into ~1e-12 in 3 DIIS steps."""
    res = lp96.solve_scf(
        lib, xyz_bohr, Z, bas, charge=charge, mult=mult, tol=tol,
        need_grad=need_grad, init_P=init_P, require_converged=False,
    )
    if not res["converged"] and float(res["err"]) < 1e-3:
        res = lp96.solve_scf(
            lib, xyz_bohr, Z, bas, charge=charge, mult=mult, tol=tol,
            need_grad=need_grad, init_P=(res["Pa"], res["Pb"]), require_converged=True,
        )
    elif not res["converged"]:
        raise RuntimeError(
            f"SCF failed to converge (err={float(res['err']):.3e}, tol={tol:.3e})"
        )
    return res


def _build_sof_init_P(
    lib: ctypes.CDLL, bse: Dict[str, Any], xyz_bohr: np.ndarray, Z: np.ndarray,
    frags: List[List[int]], frag_charges: List[int], basis_name: str,
) -> Tuple[np.ndarray, np.ndarray]:
    """Superposition of Fragment Densities (SOF) initial density guess in the full complex basis."""
    bas_full = lp96.build_basis(lib, bse, Z, basis_name)
    n_ao = int(bas_full["n_ao"])
    ao_atom = bas_full["ao_atom"]
    Pa0 = np.zeros((n_ao, n_ao), dtype=np.float64)
    Pb0 = np.zeros((n_ao, n_ao), dtype=np.float64)
    scf_tol = 5e-10 if "+" in basis_name else 1e-10
    for f_atoms, f_q in zip(frags, frag_charges):
        f_idx = np.asarray(f_atoms, dtype=np.int32)
        f_set = set(int(a) for a in f_atoms)
        bas_f = lp96.build_basis(lib, bse, Z[f_idx], basis_name)
        r_f = solve_scf_robust(lib, xyz_bohr[f_idx], Z[f_idx], bas_f, charge=int(f_q), mult=1, tol=scf_tol)
        # Map fragment AOs cleanly to full-complex AO positions preserving atom order
        dst = np.array([i for a in f_atoms for i in range(n_ao) if int(ao_atom[i]) == int(a)], dtype=np.int32)
        Pa0[np.ix_(dst, dst)] = r_f["Pa"]
        Pb0[np.ix_(dst, dst)] = r_f["Pb"]
    return Pa0, Pb0


def optimize_min_robust(
    lib: ctypes.CDLL, bse: Dict[str, Any], xyz0: np.ndarray, atom_Z: np.ndarray, basis_name: str,
    charge: int = 0, mult: int = 1, max_steps: int = 160,
    gmax_tol: float = 5e-5, grms_tol: float = 2e-5, trust_r: float = 0.22,
    init_P: Optional[Tuple[np.ndarray, np.ndarray]] = None,
) -> Tuple[np.ndarray, Dict[str, Any], int, bool]:
    """Adaptive trust-region BFGS-RFO geometry minimization wrapping untouched pinned LP096 SCF
    and rigid-body projector. Grows trust radius back up on smooth energy descent so puckered
    rings (PRO) and substituted aromatics (TYR) converge cleanly below Gate A4's 1e-4 cutoff."""
    bas = lp96.build_basis(lib, bse, atom_Z, basis_name)
    scf_tol = 5e-10 if "+" in basis_name else 1e-10
    xyz = xyz0.copy()
    n = len(atom_Z)
    ndof = 3 * n
    res = solve_scf_robust(lib, xyz, atom_Z, bas, charge=charge, mult=mult, tol=scf_tol, need_grad=True, init_P=init_P)
    cur_P = (res["Pa"], res["Pb"])
    H = 0.5 * np.eye(ndof)
    step = 0
    for step in range(max_steps):
        g = res["grad"].ravel()
        gmax = float(np.max(np.abs(g)))
        grms = float(np.sqrt(np.mean(g * g)))
        if gmax < gmax_tol and grms < grms_tol:
            break
        _, P_int = lp96.build_rigid_projector(xyz, np.ones(n))
        ev_P, vec_P = eigh(P_int)
        B = vec_P[:, ev_P > 0.5]
        g_i = B.T @ g
        H_i = 0.5 * (B.T @ H @ B + (B.T @ H @ B).T)
        ev_h, U = eigh(H_i)
        f = U.T @ g_i
        A = np.zeros((len(ev_h) + 1, len(ev_h) + 1))
        A[:-1, :-1] = np.diag(ev_h)
        A[:-1, -1] = f
        A[-1, :-1] = f
        lam = float(eigh(A, eigvals_only=True)[0])
        dx = B @ (U @ (-f / np.maximum(ev_h - lam, 1e-5)))
        nrm = float(np.linalg.norm(dx))
        if nrm > trust_r:
            dx *= (trust_r / nrm)
        xyz_new = xyz + dx.reshape(n, 3)
        res_new = solve_scf_robust(lib, xyz_new, atom_Z, bas, charge=charge, mult=mult, tol=scf_tol, need_grad=True, init_P=cur_P)
        if res_new["E"] > res["E"] + 1e-4:
            trust_r = max(0.03, 0.5 * trust_r)
            xyz_new = xyz + (0.4 * dx).reshape(n, 3)
            res_new = solve_scf_robust(lib, xyz_new, atom_Z, bas, charge=charge, mult=mult, tol=scf_tol, need_grad=True, init_P=cur_P)
        else:
            if nrm >= 0.8 * trust_r and res_new["E"] < res["E"] - 1e-6:
                trust_r = min(0.35, 1.25 * trust_r)
        s = (xyz_new - xyz).ravel()
        y = res_new["grad"].ravel() - g
        sy = float(np.dot(s, y))
        if sy > 1e-10:
            Hs = H @ s
            H = H + np.outer(y, y) / sy - np.outer(Hs, Hs) / max(float(np.dot(s, Hs)), 1e-12)
        else:
            H = 0.5 * np.eye(ndof)
        xyz = xyz_new
        res = res_new
        cur_P = (res["Pa"], res["Pb"])
    g_fin = res["grad"].ravel()
    converged = bool(float(np.max(np.abs(g_fin))) < gmax_tol and float(np.sqrt(np.mean(g_fin * g_fin))) < grms_tol)
    return xyz, res, step + 1, converged


def eval_cp_complex(
    lib: ctypes.CDLL, bse: Dict[str, Any], xyz_bohr: np.ndarray, Z: np.ndarray,
    frags: List[List[int]], frag_charges: List[int], basis_name: str,
    atom_arms: Dict[str, Any], hb_pair: Optional[Tuple[int, int]] = None,
) -> Dict[str, Any]:
    total_charge = int(sum(frag_charges))
    bas = lp96.build_basis(lib, bse, Z, basis_name)
    scf_tol = 5e-10 if "+" in basis_name else 1e-10
    e_ghosts = []
    Pa_sof = np.zeros((int(bas["n_ao"]), int(bas["n_ao"])), dtype=np.float64)
    Pb_sof = np.zeros((int(bas["n_ao"]), int(bas["n_ao"])), dtype=np.float64)
    for f_atoms, f_q in zip(frags, frag_charges):
        Z_gh = np.zeros_like(Z)
        for idx in f_atoms:
            Z_gh[idx] = Z[idx]
        r_gh = solve_scf_robust(lib, xyz_bohr, Z_gh, bas, charge=int(f_q), mult=1, tol=scf_tol, need_grad=False)
        e_ghosts.append(float(r_gh["E"]))
        Pa_sof += r_gh["Pa"]
        Pb_sof += r_gh["Pb"]
    # Warm-start the full complex SCF from exact ghost-basis Superposition of Fragment Densities
    r_full = solve_scf_robust(
        lib, xyz_bohr, Z, bas, charge=total_charge, mult=1, tol=scf_tol,
        need_grad=False, init_P=(Pa_sof, Pb_sof),
    )
    de_cp_kcal = (float(r_full["E"]) - sum(e_ghosts)) * HA_TO_KCAL
    disp_living = intermolecular_dispersion_kcal(Z, xyz_bohr, frags, atom_arms["living"])
    disp_frozen = intermolecular_dispersion_kcal(Z, xyz_bohr, frags, atom_arms["frozen"])
    out: Dict[str, Any] = {
        "basis": basis_name,
        "n_ao": int(bas["n_ao"]),
        "E_complex_Ha": float(r_full["E"]),
        "E_ghosts_Ha": e_ghosts,
        "dE_CP_kcal": de_cp_kcal,
        "dE_disp_living_kcal": disp_living,
        "dE_disp_frozen_kcal": disp_frozen,
        "dE_tot_living_kcal": de_cp_kcal + disp_living,
        "dE_tot_frozen_kcal": de_cp_kcal + disp_frozen,
        "scf_err": float(r_full["err"]),
        "scf_converged": bool(r_full["converged"]),
    }
    if hb_pair is not None:
        a, b = hb_pair
        m_hb = lp96.pair_coherence_metrics(lib, r_full["D_low"], r_full["S"], bas, a, b)
        out["contact_pair"] = [int(a), int(b)]
        out["contact_dist_ang"] = float(np.linalg.norm(xyz_bohr[a] - xyz_bohr[b]) * BOHR_TO_ANG)
        out["contact_clr"] = {k: float(v) for k, v in m_hb.items()}
    return out


# =============================================================================
# Block 2: Level-Matched Water Ladder, Fixed-R_OO Angular Scan, Water CLR
# =============================================================================

def _water_dimer_scan_point(args: Tuple[Any, ...]) -> Dict[str, Any]:
    kind, val, atom_arms = args
    lib, bse = _W_LIB, _W_BSE
    if kind == "radial":
        spec = ag.build_h2o_dimer(r_oo=float(val), donor_tilt_deg=0.0)
    else:
        spec = ag.build_h2o_dimer(r_oo=2.95, donor_tilt_deg=float(val))
    cp = eval_cp_complex(
        lib, bse, spec["xyz_bohr"], spec["Z"],
        [spec["frag_a"], spec["frag_b"]], [0, 0], "6-31+G(d,p)", atom_arms, hb_pair=spec["hb_pair"],
    )
    return {
        "kind": kind,
        "value": float(val),
        "r_oo_ang": spec["r_oo_ang"],
        "angle_OHO_deg": spec["angle_OHO_deg"],
        **cp,
    }


def compute_block2_water(
    lib: ctypes.CDLL, bse: Dict[str, Any], pool: ProcessPoolExecutor, block1: Dict[str, Any]
) -> Dict[str, Any]:
    atom_arms = block1["arms"]
    # 1. H2O monomer at 6-31+G(d,p)
    w_spec = ag.build_h2o()
    xyz_w, r_w, st_w, conv_w = lp96.optimize_min(lib, bse, w_spec["xyz_bohr"], w_spec["Z"], "6-31+G(d,p)", max_steps=40, gmax_tol=1e-5, grms_tol=3e-6)
    bas_w = lp96.build_basis(lib, bse, w_spec["Z"], "6-31+G(d,p)")
    q_low_w = compute_lowdin_charges(w_spec["Z"], r_w["D_low"], bas_w)
    q_esp_w, esp_rms_w, n_g_w = compute_esp_charges(lib, xyz_w, w_spec["Z"], bas_w, r_w["Ptot"], q_low_w, 0, atom_arms["living"])
    mp_esp_w = compute_multipoles_and_e3_check(xyz_w, w_spec["Z"], q_esp_w)
    mp_low_w = compute_multipoles_and_e3_check(xyz_w, w_spec["Z"], q_low_w)
    v1 = (xyz_w[1] - xyz_w[0]) * BOHR_TO_ANG
    v2 = (xyz_w[2] - xyz_w[0]) * BOHR_TO_ANG
    r_oh = 0.5 * (float(np.linalg.norm(v1)) + float(np.linalg.norm(v2)))
    ang_hoh = math.degrees(math.acos(max(-1.0, min(1.0, float(np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2)))))))
    m_oh = lp96.pair_coherence_metrics(lib, r_w["D_low"], r_w["S"], bas_w, 0, 1)

    # 2. Level-matched (H2O)2 dimer: 6-31G opt (matched to trimer/tetramer!) -> 6-31+G(d,p) CP + disp
    d_spec = ag.build_h2o_dimer(r_oo=2.95, donor_tilt_deg=0.0)
    xyz_d_g, r_d_g, st_dg, conv_dg = lp96.optimize_min(lib, bse, d_spec["xyz_bohr"], d_spec["Z"], "6-31G", max_steps=60, gmax_tol=5e-5, grms_tol=2e-5)
    cp_d_matched = eval_cp_complex(lib, bse, xyz_d_g, d_spec["Z"], [d_spec["frag_a"], d_spec["frag_b"]], [0, 0], "6-31+G(d,p)", atom_arms, hb_pair=d_spec["hb_pair"])
    r_oo_matched = float(np.linalg.norm(xyz_d_g[3] - xyz_d_g[0]) * BOHR_TO_ANG)
    # Also polish dimer at 6-31+G(d,p) as geometry sensitivity check!
    xyz_d_p, r_d_p, st_dp, conv_dp = lp96.optimize_min(lib, bse, xyz_d_g, d_spec["Z"], "6-31+G(d,p)", max_steps=50, gmax_tol=3e-5, grms_tol=1e-5)
    cp_d_p = eval_cp_complex(lib, bse, xyz_d_p, d_spec["Z"], [d_spec["frag_a"], d_spec["frag_b"]], [0, 0], "6-31+G(d,p)", atom_arms, hb_pair=d_spec["hb_pair"])
    r_oo_dp = float(np.linalg.norm(xyz_d_p[3] - xyz_d_p[0]) * BOHR_TO_ANG)
    bas_d = lp96.build_basis(lib, bse, d_spec["Z"], "6-31+G(d,p)")
    m_cov_d = lp96.pair_coherence_metrics(lib, r_d_p["D_low"], r_d_p["S"], bas_d, 0, 1)

    # Parallel radial & strictly fixed-R_OO (2.95 A) angular scans
    scan_tasks = (
        [("radial", r_val, atom_arms) for r_val in (2.5, 2.7, 2.85, 3.0, 3.2, 3.6, 4.5, 6.0)]
        + [("angular", a_val, atom_arms) for a_val in (0.0, 20.0, 40.0, 60.0, 90.0)]
    )
    scan_rows = list(pool.map(_water_dimer_scan_point, scan_tasks))
    radial_scan = [r for r in scan_rows if r["kind"] == "radial"]
    angular_scan = [r for r in scan_rows if r["kind"] == "angular"]

    # 3. Level-matched cyclic (H2O)3 & (H2O)4 (6-31G opt -> 6-31+G(d,p) N-body CP + disp)
    clusters: Dict[str, Any] = {}
    for n_w in (3, 4):
        c_spec = ag.build_h2o_cyclic(n_w)
        xyz_c, r_c, st_c, conv_c = lp96.optimize_min(lib, bse, c_spec["xyz_bohr"], c_spec["Z"], "6-31G", max_steps=80, gmax_tol=6e-5, grms_tol=2e-5)
        cp_c = eval_cp_complex(
            lib, bse, xyz_c, c_spec["Z"], c_spec["frags"], [0] * n_w,
            "6-31+G(d,p)", atom_arms, hb_pair=(c_spec["frags"][0][1], c_spec["frags"][1][0]),
        )
        oo_dists = [
            float(np.linalg.norm(xyz_c[c_spec["frags"][k][0]] - xyz_c[c_spec["frags"][(k + 1) % n_w][0]]) * BOHR_TO_ANG)
            for k in range(n_w)
        ]
        clusters[f"H2O_{n_w}"] = {
            "n_waters": n_w,
            "n_hbonds": n_w,
            "opt_steps_631G": int(st_c),
            "opt_converged_631G": bool(conv_c),
            "gmax_631G_au": float(np.max(np.abs(r_c["grad"]))),
            "mean_R_OO_ang": fmean(oo_dists),
            "dE_per_HB_CP_kcal": cp_c["dE_CP_kcal"] / n_w,
            "dE_per_HB_tot_living_kcal": cp_c["dE_tot_living_kcal"] / n_w,
            "dE_per_HB_tot_frozen_kcal": cp_c["dE_tot_frozen_kcal"] / n_w,
            **cp_c,
        }

    # 4. Conditional living-water CliffordCLR cavity parameterization (strictly level-matched u4, u2 & R_OO!)
    def _derive_gamma(arm_name: str) -> Dict[str, Any]:
        u2 = abs(cp_d_matched[f"dE_tot_{arm_name}_kcal"])
        u4 = abs(clusters["H2O_4"][f"dE_per_HB_tot_{arm_name}_kcal"])
        coop_ratio = u4 / u2
        kbt = KB_KCAL_PER_MOL_K * T_PHYS_K
        df_surface_water = 0.5 * max(0.0, u4 - u2) + kbt * math.log(4.0 / 3.0)
        a_w = r_oo_dp * r_oo_dp  # 6-31+G(d,p) equilibrium water-water spacing^2
        c_bulk = 5.0 / 6.0
        c_surf = 0.75 * c_bulk
        k_bulk = float(lib.c_clr_equil(0, 6.0, c_bulk))
        k_surf = float(lib.c_clr_equil(0, 6.0, c_surf))
        v_bulk = (k_bulk * k_bulk) / 6.0 - c_bulk * float(math.log(float(i0(k_bulk))))
        v_surf = 0.0 if k_surf == 0.0 else (k_surf * k_surf) / 6.0 - c_surf * float(math.log(float(i0(k_surf))))
        lam_w = df_surface_water / (-v_bulk)
        gamma = lam_w * (v_surf - v_bulk) / a_w

        def _rk4_check(k0: float, c_val: float, n_steps: int = 400, dt: float = 0.5) -> Dict[str, float]:
            def drift(k: float) -> float:
                r0 = float(i1(k) / i0(k)) if k > 1e-12 else 0.5 * k
                return c_val * r0 - (2.0 * k / 6.0)
            def energy(k: float) -> float:
                return lam_w * ((k * k) / 6.0 - c_val * float(math.log(float(i0(k)))))
            k = k0
            f_prev = energy(k)
            max_inc = -1e9
            for _ in range(n_steps):
                k1 = drift(k)
                k2 = drift(max(0.0, k + 0.5 * dt * k1))
                k3 = drift(max(0.0, k + 0.5 * dt * k2))
                k4 = drift(max(0.0, k + dt * k3))
                k = max(0.0, k + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4))
                f_cur = energy(k)
                max_inc = max(max_inc, f_cur - f_prev)
                f_prev = f_cur
            return {"k_start": k0, "k_end": k, "f_end": f_prev, "max_step_dF": max_inc}

        return {
            "u2_dimer_matched_631Ggeom_kcal": u2,
            "u2_dimer_631pGdp_geom_kcal": abs(cp_d_p[f"dE_tot_{arm_name}_kcal"]),
            "u4_tetramer_per_HB_kcal": u4,
            "cooperativity_ratio_u4_over_u2": coop_ratio,
            "T_K": T_PHYS_K,
            "kBT_kcal": kbt,
            "dF_surface_water_kcal": df_surface_water,
            "a_w_ROO2_A2": a_w,
            "c_bulk": c_bulk,
            "c_surf": c_surf,
            "K_bulk": k_bulk,
            "K_surf": k_surf,
            "V_bulk": v_bulk,
            "V_surf": v_surf,
            "Lambda_w_kcal": lam_w,
            "gamma_chem_kcal_per_A2": gamma,
            "ode_bulk_to_wall": _rk4_check(k_bulk, c_surf),
            "ode_wall_to_bulk": _rk4_check(0.10, c_bulk),
        }

    return {
        "schema": "rung31_stageA_block2_water_v1_1",
        "monomer": {
            "basis": "6-31+G(d,p)",
            "opt_steps": int(st_w),
            "opt_converged": bool(conv_w),
            "E_Ha": float(r_w["E"]),
            "r_OH_ang": r_oh,
            "angle_HOH_deg": ang_hoh,
            "xyz_ang": (xyz_w * BOHR_TO_ANG).tolist(),
            "q_lowdin": q_low_w.tolist(),
            "q_esp": q_esp_w.tolist(),
            "esp_rms_kcal": esp_rms_w,
            "esp_n_grid": int(n_g_w),
            "multipoles_esp": mp_esp_w,
            "multipoles_lowdin": mp_low_w,
            "covalent_OH_clr": {k: float(v) for k, v in m_oh.items()},
        },
        "dimer_matched_631Ggeom": {
            "opt_steps_631G": int(st_dg),
            "opt_converged_631G": bool(conv_dg),
            "R_OO_ang": r_oo_matched,
            "xyz_ang": (xyz_d_g * BOHR_TO_ANG).tolist(),
            **cp_d_matched,
        },
        "dimer": {
            "opt_steps_631pGdp": int(st_dp),
            "opt_converged_631pGdp": bool(conv_dp),
            "R_OO_ang": r_oo_dp,
            "xyz_ang": (xyz_d_p * BOHR_TO_ANG).tolist(),
            "covalent_OH_clr": {k: float(v) for k, v in m_cov_d.items()},
            **cp_d_p,
        },
        "radial_scan": radial_scan,
        "angular_scan": angular_scan,
        "clusters": clusters,
        "living_water_clr": {
            "living": _derive_gamma("living"),
            "frozen": _derive_gamma("frozen"),
        },
    }


# =============================================================================
# Block 3: Repeating Peptide Backbone & Water Exchange
# =============================================================================

def _nma_omega_point(args: Tuple[Any, ...]) -> Dict[str, Any]:
    delta_deg, nma_trans_xyz_ang = args
    lib, bse = _W_LIB, _W_BSE
    base = ag.build_nma(180.0)
    xyz = nma_trans_xyz_ang.copy()
    rot_idxs = [base["idx_ca2"], base["idx_hn"], 9, 10, 11]
    origin = xyz[base["idx_c"]]
    axis = xyz[base["idx_n"]] - xyz[base["idx_c"]]
    xyz[rot_idxs] = ag.rotate_about_axis(xyz[rot_idxs], origin, axis, float(delta_deg))
    bas = lp96.build_basis(lib, bse, base["Z"], "6-31G(d,p)")
    res = lp96.solve_scf(lib, xyz * ANG_TO_BOHR, base["Z"], bas, tol=1e-10, need_grad=False)
    m_cn = lp96.pair_coherence_metrics(lib, res["D_low"], res["S"], bas, base["idx_c"], base["idx_n"])
    return {
        "delta_deg": float(delta_deg),
        "E_Ha": float(res["E"]),
        "scf_converged": bool(res["converged"]),
        "CN_clr": {k: float(v) for k, v in m_cn.items()},
    }


def _run_block3_complex(args: Tuple[Any, ...]) -> Tuple[str, Dict[str, Any]]:
    key, spec, atom_arms, max_st, gmax_t, grms_t, bases = args
    lib, bse = _W_LIB, _W_BSE
    sof_p = _build_sof_init_P(lib, bse, spec["xyz_bohr"], spec["Z"], [spec["frag_a"], spec["frag_b"]], [0, 0], "6-31G")
    x_opt, _, st, conv = optimize_min_robust(
        lib, bse, spec["xyz_bohr"], spec["Z"], "6-31G",
        max_steps=int(max_st), gmax_tol=float(gmax_t), grms_tol=float(grms_t), init_P=sof_p,
    )
    out: Dict[str, Any] = {"opt_steps_631G": int(st), "opt_converged_631G": bool(conv)}
    for bname in bases:
        out[bname] = eval_cp_complex(
            lib, bse, x_opt, spec["Z"], [spec["frag_a"], spec["frag_b"]],
            [0, 0], bname, atom_arms, hb_pair=spec["hb_pair"],
        )
    return key, out


def _dipeptide_point(args: Tuple[Any, ...]) -> Dict[str, Any]:
    kind, label, phi_deg, psi_deg = args
    lib, bse = _W_LIB, _W_BSE
    spec = ag.build_dipeptide(kind, float(phi_deg), float(psi_deg))
    bas = lp96.build_basis(lib, bse, spec["Z"], "6-31G(d,p)")
    res = lp96.solve_scf(lib, spec["xyz_bohr"], spec["Z"], bas, tol=1e-10, need_grad=False)
    c = [spec["xyz_ang"][i] for i in spec["chiral_idxs"]]
    det_v = float(np.linalg.det(np.column_stack([c[1] - c[0], c[2] - c[0], c[3] - c[0]])))
    return {
        "kind": kind, "label": label, "phi_deg": float(phi_deg), "psi_deg": float(psi_deg),
        "E_Ha": float(res["E"]), "scf_converged": bool(res["converged"]), "signed_tet_vol_A3": det_v,
    }


def compute_block3_peptide(
    lib: ctypes.CDLL, bse: Dict[str, Any], pool: ProcessPoolExecutor,
    block1: Dict[str, Any], block2: Dict[str, Any],
) -> Dict[str, Any]:
    atom_arms = block1["arms"]
    nma_out: Dict[str, Any] = {}
    nma_trans_xyz_ang = None
    for tag, w_deg in (("trans", 180.0), ("cis", 0.0)):
        spec = ag.build_nma(w_deg)
        x1, _, _, _ = lp96.optimize_min(lib, bse, spec["xyz_bohr"], spec["Z"], "6-31G", max_steps=60, gmax_tol=5e-5, grms_tol=2e-5)
        x2, r2, st2, conv2 = lp96.optimize_min(lib, bse, x1, spec["Z"], "6-31G(d,p)", max_steps=45, gmax_tol=3e-5, grms_tol=1e-5)
        bas = lp96.build_basis(lib, bse, spec["Z"], "6-31G(d,p)")
        q_low = compute_lowdin_charges(spec["Z"], r2["D_low"], bas)
        q_esp, esp_rms, n_g = compute_esp_charges(lib, x2, spec["Z"], bas, r2["Ptot"], q_low, 0, atom_arms["living"])
        mp = compute_multipoles_and_e3_check(x2, spec["Z"], q_esp)
        x_ang = x2 * BOHR_TO_ANG
        if tag == "trans":
            nma_trans_xyz_ang = x_ang
        bond_clr = {}
        for a, b in spec["bonds"]:
            mc = lp96.pair_coherence_metrics(lib, r2["D_low"], r2["S"], bas, a, b)
            bond_clr[f"{a}-{b}:{spec['symbols'][a]}-{spec['symbols'][b]}"] = {
                "dist_ang": float(np.linalg.norm(x_ang[a] - x_ang[b])),
                **{k: float(v) for k, v in mc.items()},
            }
        nma_out[tag] = {
            "E_Ha": float(r2["E"]),
            "opt_steps_631Gdp": int(st2),
            "opt_converged_631Gdp": bool(conv2),
            "xyz_ang": x_ang.tolist(),
            "symbols": spec["symbols"],
            "q_lowdin": q_low.tolist(),
            "q_esp": q_esp.tolist(),
            "esp_rms_kcal": esp_rms,
            "esp_n_grid": int(n_g),
            "multipoles_esp": mp,
            "r_CN_ang": float(np.linalg.norm(x_ang[spec["idx_c"]] - x_ang[spec["idx_n"]])),
            "r_CO_ang": float(np.linalg.norm(x_ang[spec["idx_c"]] - x_ang[spec["idx_o"]])),
            "r_NH_ang": float(np.linalg.norm(x_ang[spec["idx_n"]] - x_ang[spec["idx_hn"]])),
            "bonds_clr": bond_clr,
        }
    nma_cis_minus_trans_kcal = (nma_out["cis"]["E_Ha"] - nma_out["trans"]["E_Ha"]) * HA_TO_KCAL

    # 2-harmonic rigid amide scan
    deltas = (0.0, 15.0, 30.0, 45.0, 60.0, 75.0, 90.0)
    scan_rows = list(pool.map(_nma_omega_point, [(d, nma_trans_xyz_ang) for d in deltas]))
    e0 = scan_rows[0]["E_Ha"]
    y_scan = np.array([(r["E_Ha"] - e0) * HA_TO_KCAL for r in scan_rows], dtype=np.float64)
    rad = np.radians(np.array(deltas, dtype=np.float64))
    X2 = np.column_stack([np.sin(0.5 * rad) ** 2, np.sin(rad) ** 2])
    c1, c2 = [float(v) for v in np.linalg.lstsq(X2, y_scan, rcond=None)[0]]
    y_fit2 = c1 * (np.sin(0.5 * rad) ** 2) + c2 * (np.sin(rad) ** 2)
    v1_90 = 2.0 * float(y_scan[-1])
    y_fit1 = v1_90 * (np.sin(0.5 * rad) ** 2)
    for idx_d, r in enumerate(scan_rows):
        r["dE_kcal"] = float(y_scan[idx_d])
        r["fit_2harmonic_kcal"] = float(y_fit2[idx_d])
        r["err_2harmonic_kcal"] = float(y_scan[idx_d] - y_fit2[idx_d])
        r["fit_1harmonic_kcal"] = float(y_fit1[idx_d])
        r["err_1harmonic_kcal"] = float(y_scan[idx_d] - y_fit1[idx_d])

    # H-bond exchange cycle: all 4 complexes 6-31G optimized in parallel -> matched 6-31G(d,p) CP + living disp
    nh_w_spec = ag.build_nma_nh_water(nma_trans_xyz_ang)
    co_w_spec = ag.build_nma_co_water(nma_trans_xyz_ang)
    nma_d_spec = ag.build_nma_dimer(nma_trans_xyz_ang)
    fm_d_spec = ag.build_formamide_dimer()

    b3_cplx_tasks = [
        ("nma_dimer", nma_d_spec, atom_arms, 35, 8e-5, 3e-5, ("6-31G(d,p)",)),
        ("nh_w", nh_w_spec, atom_arms, 45, 6e-5, 2e-5, ("6-31G(d,p)", "6-31+G(d,p)")),
        ("co_w", co_w_spec, atom_arms, 45, 6e-5, 2e-5, ("6-31G(d,p)", "6-31+G(d,p)")),
        ("fm_d", fm_d_spec, atom_arms, 45, 6e-5, 2e-5, ("6-31+G(d,p)",)),
    ]
    b3_cplx = dict(pool.map(_run_block3_complex, b3_cplx_tasks))
    st_nhw, cv_nhw = b3_cplx["nh_w"]["opt_steps_631G"], b3_cplx["nh_w"]["opt_converged_631G"]
    cp_nhw_g, cp_nhw_p = b3_cplx["nh_w"]["6-31G(d,p)"], b3_cplx["nh_w"]["6-31+G(d,p)"]
    st_cow, cv_cow = b3_cplx["co_w"]["opt_steps_631G"], b3_cplx["co_w"]["opt_converged_631G"]
    cp_cow_g, cp_cow_p = b3_cplx["co_w"]["6-31G(d,p)"], b3_cplx["co_w"]["6-31+G(d,p)"]
    st_nmad, cv_nmad = b3_cplx["nma_dimer"]["opt_steps_631G"], b3_cplx["nma_dimer"]["opt_converged_631G"]
    cp_nmad_g = b3_cplx["nma_dimer"]["6-31G(d,p)"]
    st_fm, cv_fm = b3_cplx["fm_d"]["opt_steps_631G"], b3_cplx["fm_d"]["opt_converged_631G"]
    cp_fm_p = b3_cplx["fm_d"]["6-31+G(d,p)"]

    # Matched (H2O)2 at 6-31G(d,p) on Block 2's 6-31G-optimized dimer geometry
    d2_spec = ag.build_h2o_dimer()
    xyz_d2_g = np.asarray(block2["dimer_matched_631Ggeom"]["xyz_ang"], dtype=np.float64) * ANG_TO_BOHR
    cp_w2_g = eval_cp_complex(lib, bse, xyz_d2_g, d2_spec["Z"], [d2_spec["frag_a"], d2_spec["frag_b"]], [0, 0], "6-31G(d,p)", atom_arms, hb_pair=d2_spec["hb_pair"])

    de_pp_g = cp_nmad_g["dE_tot_living_kcal"]
    de_ww_g = cp_w2_g["dE_tot_living_kcal"]
    de_don_g = cp_nhw_g["dE_tot_living_kcal"]
    de_acc_g = cp_cow_g["dE_tot_living_kcal"]
    de_exch_g = de_pp_g + de_ww_g - de_don_g - de_acc_g
    rho_desolv_g = (abs(de_don_g) + abs(de_acc_g)) / abs(de_pp_g)

    de_pp_p = cp_fm_p["dE_tot_living_kcal"]
    de_ww_p = block2["dimer_matched_631Ggeom"]["dE_tot_living_kcal"]
    de_don_p = cp_nhw_p["dE_tot_living_kcal"]
    de_acc_p = cp_cow_p["dE_tot_living_kcal"]
    de_exch_p = de_pp_p + de_ww_p - de_don_p - de_acc_p
    rho_desolv_p = (abs(de_don_p) + abs(de_acc_p)) / abs(de_pp_p)

    # Parallel Ramachandran conformers
    rama_pts = [("alpha_R", -60.0, -45.0), ("beta", -135.0, 135.0), ("C7_eq", -82.0, 75.0), ("C5", -155.0, 155.0), ("alpha_L", 60.0, 45.0)]
    dp_rows = list(pool.map(_dipeptide_point, [(k, lbl, ph, ps) for k in ("GLY", "ALA") for lbl, ph, ps in rama_pts]))
    rama_out: Dict[str, Any] = {}
    for k in ("GLY", "ALA"):
        sub = [r for r in dp_rows if r["kind"] == k]
        e_min = min(r["E_Ha"] for r in sub)
        by_lbl = {}
        for r in sub:
            r["rel_kcal"] = (r["E_Ha"] - e_min) * HA_TO_KCAL
            by_lbl[r["label"]] = r
        rama_out[k] = {
            "conformers": by_lbl,
            "alphaL_minus_alphaR_kcal": (by_lbl["alpha_L"]["E_Ha"] - by_lbl["alpha_R"]["E_Ha"]) * HA_TO_KCAL,
        }

    return {
        "schema": "rung31_stageA_block3_peptide_v1_1",
        "nma": nma_out,
        "nma_cis_minus_trans_kcal": nma_cis_minus_trans_kcal,
        "amide_scan": {
            "rows": scan_rows,
            "fit_2harmonic": {
                "c1_kcal": c1, "c2_kcal": c2,
                "coeffs_nonneg": bool(c1 >= 0.0 and c2 >= 0.0),
                "max_abs_err_kcal": float(np.max(np.abs(y_scan - y_fit2))),
            },
            "fit_1harmonic": {"v_amide_kcal": v1_90, "max_abs_err_kcal": float(np.max(np.abs(y_scan - y_fit1)))},
        },
        "hbond_exchange": {
            "NMA_NH_H2O_631Gdp": {"opt_steps": int(st_nhw), "opt_converged": bool(cv_nhw), **cp_nhw_g},
            "NMA_CO_H2O_631Gdp": {"opt_steps": int(st_cow), "opt_converged": bool(cv_cow), **cp_cow_g},
            "NMA_dimer_631Gdp": {"opt_steps": int(st_nmad), "opt_converged": bool(cv_nmad), **cp_nmad_g},
            "H2O_dimer_631Gdp": cp_w2_g,
            "NMA_NH_H2O_631pGdp_sensitivity": cp_nhw_p,
            "NMA_CO_H2O_631pGdp_sensitivity": cp_cow_p,
            "Formamide_dimer_631pGdp_cross_molecule_sensitivity": {"opt_steps": int(st_fm), "opt_converged": bool(cv_fm), **cp_fm_p},
            "cycle_matched_631Gdp": {
                "dE_PP_kcal": de_pp_g, "dE_WW_kcal": de_ww_g,
                "dE_PW_don_kcal": de_don_g, "dE_PW_acc_kcal": de_acc_g,
                "dE_exch_kcal": de_exch_g, "rho_desolv": rho_desolv_g,
            },
            "cycle_cross_molecule_diffuse_sensitivity": {
                "dE_PP_formamide_kcal": de_pp_p, "dE_WW_kcal": de_ww_p,
                "dE_PW_don_kcal": de_don_p, "dE_PW_acc_kcal": de_acc_p,
                "dE_exch_kcal": de_exch_p, "rho_desolv": rho_desolv_p,
            },
        },
        "ramachandran_dipeptides": rama_out,
    }


# =============================================================================
# Block 4: All 22 Uniform R-H Amino-Acid Species + Zero-Table Hydration Scale
# =============================================================================

def _run_one_amino_acid(args: Tuple[Any, ...]) -> Tuple[str, Dict[str, Any]]:
    aa_key, spec, atom_arms, do_diffuse_check = args
    lib, bse = _W_LIB, _W_BSE
    Z = spec["Z"]
    q_net = int(spec["charge"])
    # Primary basis: diffuse 6-31+G(d,p) on anions (ASP-, GLU-), homogeneous 6-31G(d,p) on neutrals/cations
    primary_basis = "6-31+G(d,p)" if q_net < 0 else "6-31G(d,p)"

    # Stage 1: Full geometry optimization at 6-31G (adaptive trust-region BFGS so PRO/TYR converge < 5e-5)
    xyz_opt, r_631g, st_o, conv_o = optimize_min_robust(
        lib, bse, spec["xyz_bohr"], Z, "6-31G",
        charge=q_net, mult=int(spec["mult"]), max_steps=160, gmax_tol=5e-5, grms_tol=2e-5,
    )
    gmax_631g = float(np.max(np.abs(r_631g["grad"])))
    xyz_opt_ang = xyz_opt * BOHR_TO_ANG

    # Stage 2: Primary electronic wavefunction + analytic gradient + ESP/Lowdin + covalent CLR
    bas_pr = lp96.build_basis(lib, bse, Z, primary_basis)
    scf_tol_pr = 5e-10 if "+" in primary_basis else 1e-10
    r_pr = solve_scf_robust(lib, xyz_opt, Z, bas_pr, charge=q_net, mult=int(spec["mult"]), tol=scf_tol_pr, need_grad=True)
    gmax_pr = float(np.max(np.abs(r_pr["grad"])))
    q_low = compute_lowdin_charges(Z, r_pr["D_low"], bas_pr)
    q_esp, esp_rms, n_g = compute_esp_charges(lib, xyz_opt, Z, bas_pr, r_pr["Ptot"], q_low, q_net, atom_arms["living"])
    mp_esp = compute_multipoles_and_e3_check(xyz_opt, Z, q_esp)
    mp_low = compute_multipoles_and_e3_check(xyz_opt, Z, q_low)

    bonds_clr = []
    min_c_cov = 1.0
    min_k_cov = 1e9
    for a, b in spec["bonds"]:
        mc = lp96.pair_coherence_metrics(lib, r_pr["D_low"], r_pr["S"], bas_pr, a, b)
        min_c_cov = min(min_c_cov, float(mc["c_AB"]))
        min_k_cov = min(min_k_cov, float(mc["K_star"]))
        bonds_clr.append({
            "a": int(a), "b": int(b),
            "label": f"{spec['symbols'][a]}-{spec['symbols'][b]}",
            "dist_ang": float(np.linalg.norm(xyz_opt_ang[a] - xyz_opt_ang[b])),
            **{k: float(v) for k, v in mc.items()},
        })

    sasa_living = compute_mol_sasa_and_volume(xyz_opt_ang, Z, atom_arms["living"])
    sasa_frozen = compute_mol_sasa_and_volume(xyz_opt_ang, Z, atom_arms["frozen"])
    alpha_mol_living = float(sum(atom_arms["living"]["elements"][str(int(round(float(z))))]["alpha_kw_au"] for z in Z))
    alpha_mol_frozen = float(sum(atom_arms["frozen"]["elements"][str(int(round(float(z))))]["alpha_kw_au"] for z in Z))

    # Optional diffuse monomer cross-check (on SER, PHE, VAL, CYS)
    mon_diff = None
    if do_diffuse_check and primary_basis != "6-31+G(d,p)":
        bas_df = lp96.build_basis(lib, bse, Z, "6-31+G(d,p)")
        r_df = solve_scf_robust(lib, xyz_opt, Z, bas_df, charge=q_net, mult=int(spec["mult"]), tol=5e-10, need_grad=False)
        mon_diff = {"basis": "6-31+G(d,p)", "E_Ha": float(r_df["E"]), "scf_converged": bool(r_df["converged"])}

    # Stage 3: Side-Chain...H2O hydration probe (SOF initial density guess -> 6-31G opt -> primary basis CP)
    w_spec = ag.attach_water_probe(spec, xyz_opt_ang)
    bas_w6 = lp96.build_basis(lib, bse, w_spec["Z"], "6-31G")
    fb = w_spec["frag_b"]
    bas_b6 = lp96.build_basis(lib, bse, w_spec["Z"][fb], "6-31G")
    r_b6 = solve_scf_robust(lib, w_spec["xyz_bohr"][fb], w_spec["Z"][fb], bas_b6, charge=0, mult=1, tol=1e-10)
    na_ao, nb_ao = r_631g["Pa"].shape[0], r_b6["Pa"].shape[0]
    Pa_w0 = np.zeros((int(bas_w6["n_ao"]), int(bas_w6["n_ao"])), dtype=np.float64)
    Pb_w0 = np.zeros((int(bas_w6["n_ao"]), int(bas_w6["n_ao"])), dtype=np.float64)
    Pa_w0[:na_ao, :na_ao] = r_631g["Pa"]
    Pa_w0[na_ao:na_ao + nb_ao, na_ao:na_ao + nb_ao] = r_b6["Pa"]
    Pb_w0[:na_ao, :na_ao] = r_631g["Pb"]
    Pb_w0[na_ao:na_ao + nb_ao, na_ao:na_ao + nb_ao] = r_b6["Pb"]
    xw_opt, r_w6, st_w, conv_w = optimize_min_robust(
        lib, bse, w_spec["xyz_bohr"], w_spec["Z"], "6-31G",
        charge=q_net, mult=int(spec["mult"]), max_steps=30, gmax_tol=1e-4, grms_tol=4e-5,
        init_P=(Pa_w0, Pb_w0),
    )
    cp_w_pr = eval_cp_complex(
        lib, bse, xw_opt, w_spec["Z"], [w_spec["frag_a"], w_spec["frag_b"]], [q_net, 0],
        primary_basis, atom_arms, hb_pair=w_spec["hb_pair"],
    )
    cp_w_diff = None
    if do_diffuse_check and primary_basis != "6-31+G(d,p)":
        cp_w_diff = eval_cp_complex(
            lib, bse, xw_opt, w_spec["Z"], [w_spec["frag_a"], w_spec["frag_b"]], [q_net, 0],
            "6-31+G(d,p)", atom_arms, hb_pair=w_spec["hb_pair"],
        )

    rec = {
        "aa": aa_key,
        "analog": spec["analog"],
        "charge": q_net,
        "mult": int(spec["mult"]),
        "n_atoms": int(len(Z)),
        "symbols": list(spec["symbols"]),
        "Z": [int(round(float(z))) for z in Z],
        "bonds": [[int(a), int(b)] for a, b in spec["bonds"]],
        "opt_631G": {"steps": int(st_o), "converged": bool(conv_o), "gmax_au": gmax_631g, "E_Ha": float(r_631g["E"])},
        "sp_primary": {
            "basis": primary_basis,
            "n_ao": int(bas_pr["n_ao"]),
            "E_Ha": float(r_pr["E"]),
            "scf_err": float(r_pr["err"]),
            "scf_converged": bool(r_pr["converged"]),
            "grad_max_au": gmax_pr,
            "grad_finite": bool(np.all(np.isfinite(r_pr["grad"]))),
        },
        "sp_diffuse_sensitivity": mon_diff,
        "xyz_ang": xyz_opt_ang.tolist(),
        "q_lowdin": q_low.tolist(),
        "q_lowdin_sum_err": abs(float(np.sum(q_low)) - float(q_net)),
        "q_esp": q_esp.tolist(),
        "q_esp_sum_err": abs(float(np.sum(q_esp)) - float(q_net)),
        "esp_rms_kcal": esp_rms,
        "esp_n_grid": int(n_g),
        "multipoles_esp": mp_esp,
        "multipoles_lowdin": mp_low,
        "covalent_clr_summary": {
            "n_bonds": len(bonds_clr),
            "min_c_AB": min_c_cov,
            "min_K_star": min_k_cov,
            "all_supercritical": bool(min_c_cov > 2.0 / 3.0 and min_k_cov > 0.0),
        },
        "bonds_clr": bonds_clr,
        "sasa_living": sasa_living,
        "sasa_frozen": sasa_frozen,
        "alpha_mol_living_au": alpha_mol_living,
        "alpha_mol_frozen_au": alpha_mol_frozen,
        "water_probe": {
            "mode": w_spec["water_mode"],
            "opt_steps_631G": int(st_w),
            "opt_converged_631G": bool(conv_w),
            "opt_gmax_631G_au": float(np.max(np.abs(r_w6["grad"]))),
            "cp_primary": cp_w_pr,
            "cp_diffuse_sensitivity": cp_w_diff,
        },
    }
    return aa_key, rec


def _run_chi_torsion(args: Tuple[Any, ...]) -> Tuple[str, Dict[str, Any]]:
    label, spec, opt_xyz_ang, bond_pair, rot_idxs = args
    lib, bse = _W_LIB, _W_BSE
    Z = spec["Z"]
    q_net = int(spec["charge"])
    bas = lp96.build_basis(lib, bse, Z, "6-31G(d,p)")
    origin = opt_xyz_ang[bond_pair[0]]
    axis = opt_xyz_ang[bond_pair[1]] - origin
    angles_deg = [0.0, 30.0, 60.0, 90.0, 120.0, 150.0, 180.0]
    energies = []
    for ang in angles_deg:
        xyz = opt_xyz_ang.copy()
        xyz[rot_idxs] = ag.rotate_about_axis(xyz[rot_idxs], origin, axis, ang)
        r = lp96.solve_scf(lib, xyz * ANG_TO_BOHR, Z, bas, charge=q_net, mult=1, tol=1e-10, need_grad=False)
        energies.append(float(r["E"]))
    e_min = min(energies)
    rel = [(e - e_min) * HA_TO_KCAL for e in energies]
    return label, {"angles_deg": angles_deg, "E_Ha": energies, "rel_kcal": rel, "barrier_kcal": max(rel) - min(rel)}


def _run_ref_pair(args: Tuple[Any, ...]) -> Tuple[str, Dict[str, Any]]:
    name, spec, atom_arms = args
    lib, bse = _W_LIB, _W_BSE
    qa = int(spec.get("charge_a", 0))
    qb = int(spec.get("charge_b", 0))
    xyz = spec["xyz_bohr"]
    st_o = 0; conv_o = True
    if name == "SaltBridge":
        sof_sb = _build_sof_init_P(lib, bse, xyz, spec["Z"], [spec["frag_a"], spec["frag_b"]], [qa, qb], "6-31G")
        xyz, _, st_o, conv_o = optimize_min_robust(
            lib, bse, xyz, spec["Z"], "6-31G", charge=qa + qb, max_steps=30, gmax_tol=8e-5, grms_tol=3e-5, init_P=sof_sb,
        )
    cp = eval_cp_complex(lib, bse, xyz, spec["Z"], [spec["frag_a"], spec["frag_b"]], [qa, qb], "6-31G(d,p)", atom_arms, hb_pair=spec["contact_pair"])
    return name, {"opt_steps_631G": int(st_o), "opt_converged_631G": bool(conv_o), **cp}


def compute_block4_amino_acids(
    lib: ctypes.CDLL, bse: Dict[str, Any], pool: ProcessPoolExecutor,
    block1: Dict[str, Any], block2: Dict[str, Any],
) -> Dict[str, Any]:
    atom_arms = block1["arms"]
    specs = ag.build_amino_acid_sidechains()
    diffuse_check_set = {"SER", "PHE", "VAL", "CYS"}

    # Submit heaviest molecules (and diffuse-checked species) first for optimal load balance; re-order canonically afterwards
    aa_sched = sorted(specs.keys(), key=lambda k: (-len(specs[k]["Z"]) - (8 if k in diffuse_check_set else 0), k))
    tasks = [(k, specs[k], atom_arms, k in diffuse_check_set) for k in aa_sched]
    species_raw = dict(pool.map(_run_one_amino_acid, tasks))
    species = {k: species_raw[k] for k in sorted(specs.keys())}
    print("[Stage A] Block 4: all 22 amino-acid species + water probes finished", flush=True)

    # Zero-table hydration scale: dG_hyd_chem = gamma_chem * SASA_np + dE_tot(Xaa...H2O) (NO N_POL_SITES!)
    def _hyd_scale(arm_name: str) -> Dict[str, Any]:
        gamma = float(block2["living_water_clr"][arm_name]["gamma_chem_kcal_per_A2"])
        vals = {}
        for aa in AA_ORDER_20:
            rec = species[aa]
            sasa_np = float(rec[f"sasa_{arm_name}"]["sasa_nonpolar_A2"])
            de_w = float(rec["water_probe"]["cp_primary"][f"dE_tot_{arm_name}_kcal"])
            dg_cav = gamma * sasa_np
            dg_hyd = dg_cav + de_w
            vals[aa] = {
                "sasa_nonpolar_A2": sasa_np,
                "dE_water_kcal": de_w,
                "dG_cavity_kcal": dg_cav,
                "dG_hyd_chem_kcal": dg_hyd,
                "wolfenden_neutral14_kcal": ag.WOLFENDEN_NEUTRAL_14_KCAL.get(aa),
            }

        # Primary benchmark strictly on the 14 unambiguous neutral Wolfenden Table I analogs!
        n14_exp = [ag.WOLFENDEN_NEUTRAL_14_KCAL[aa] for aa in ag.NEUTRAL_14_ORDER]
        n14_chem = [vals[aa]["dG_hyd_chem_kcal"] for aa in ag.NEUTRAL_14_ORDER]
        n14_de = [vals[aa]["dE_water_kcal"] for aa in ag.NEUTRAL_14_ORDER]
        n14_sasa = [vals[aa]["sasa_nonpolar_A2"] for aa in ag.NEUTRAL_14_ORDER]

        sp_chem = spearmanr(n14_chem, n14_exp)
        sp_de = spearmanr(n14_de, n14_exp)
        sp_sasa = spearmanr(n14_sasa, n14_exp)

        # Physiological 4-ion separation vs 14 neutrals
        max_ion_de = max(vals[aa]["dE_water_kcal"] for aa in ag.IONIC_4_ORDER)
        min_neut_de = min(vals[aa]["dE_water_kcal"] for aa in ag.NEUTRAL_14_ORDER)
        max_ion_dg = max(vals[aa]["dG_hyd_chem_kcal"] for aa in ag.IONIC_4_ORDER)
        min_neut_dg = min(vals[aa]["dG_hyd_chem_kcal"] for aa in ag.NEUTRAL_14_ORDER)

        # Normalize positive hydrophobic weights strictly by max neutral dG_hyd_chem (zero protein fitting!)
        max_pos_neut = max(max(vals[aa]["dG_hyd_chem_kcal"] for aa in ag.NEUTRAL_14_ORDER), 1e-9)
        for aa in AA_ORDER_20:
            vals[aa]["h_chem_norm"] = 0.0 if aa == "GLY" else max(0.0, vals[aa]["dG_hyd_chem_kcal"]) / max_pos_neut

        return {
            "gamma_chem_kcal_per_A2": gamma,
            "max_neutral_scale_kcal": max_pos_neut,
            "neutral14_benchmark": {
                "n": 14,
                "residues": list(ag.NEUTRAL_14_ORDER),
                "composite_spearman_rho": float(sp_chem.statistic),
                "composite_spearman_p": float(sp_chem.pvalue),
                "direct_water_spearman_rho": float(sp_de.statistic),
                "direct_water_spearman_p": float(sp_de.pvalue),
                "null_sasa_only_spearman_rho": float(sp_sasa.statistic),
                "null_sasa_only_spearman_p": float(sp_sasa.pvalue),
                "composite_beats_sasa_null": bool(float(sp_chem.statistic) > float(sp_sasa.statistic)),
            },
            "ionic4_separation": {
                "max_ion_dE_water_kcal": max_ion_de,
                "min_neutral_dE_water_kcal": min_neut_de,
                "ions_strictly_stronger_dE": bool(max_ion_de < min_neut_de),
                "max_ion_dG_hyd_kcal": max_ion_dg,
                "min_neutral_dG_hyd_kcal": min_neut_dg,
                "ions_strictly_stronger_dG": bool(max_ion_dg < min_neut_dg),
            },
            "by_aa": vals,
        }

    hydration = {"living": _hyd_scale("living"), "frozen": _hyd_scale("frozen")}

    # 5 representative chi-torsion scans (matched to updated R-H indices!)
    def _subtree(bonds: List[Tuple[int, int]], start: int, block: int) -> List[int]:
        adj: Dict[int, List[int]] = {}
        for a, b in bonds:
            adj.setdefault(a, []).append(b)
            adj.setdefault(b, []).append(a)
        seen = {block, start}
        stack = [start]
        out = [start]
        while stack:
            u = stack.pop()
            for v in adj.get(u, []):
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
                    out.append(v)
        return sorted(out)

    chi_defs = [
        ("C-C_sp3_VAL", "VAL", (1, 0)),
        ("C-O_SER", "SER", (0, 1)),
        ("C-S_CYS", "CYS", (0, 1)),
        ("C-Ph_PHE", "PHE", (0, 6)),
        ("C-CONH2_ASN", "ASN", (0, 1)),
    ]
    chi_tasks = []
    for lbl, aa_k, (a, b) in chi_defs:
        sp = specs[aa_k]
        opt_ang = np.asarray(species[aa_k]["xyz_ang"], dtype=np.float64)
        rot_sub = _subtree(sp["bonds"], b, a)
        chi_tasks.append((lbl, sp, opt_ang, (a, b), rot_sub))
    chi_results = dict(pool.map(_run_chi_torsion, chi_tasks))
    print("[Stage A] Block 4: 5 chi-torsion scans finished", flush=True)

    # Key biological reference pairs + Disulfide redox (largest first, canonical output order)
    ref_specs = ag.build_reference_pairs(np.asarray(species["ALA"]["xyz_ang"], dtype=np.float64))
    ref_sched = sorted(ref_specs.keys(), key=lambda k: (-len(ref_specs[k]["Z"]), k))
    ref_raw = dict(pool.map(_run_ref_pair, [(k, ref_specs[k], atom_arms) for k in ref_sched]))
    ref_results = {k: ref_raw[k] for k in sorted(ref_specs.keys())}
    e_cys = species["CYS"]["sp_primary"]["E_Ha"]
    e_css = species["CSS"]["sp_primary"]["E_Ha"]
    e_h2 = species["GLY"]["sp_primary"]["E_Ha"]
    ss_a, ss_b = specs["CSS"]["ss_pair"]
    ss_bond = [b for b in species["CSS"]["bonds_clr"] if (b["a"] == ss_a and b["b"] == ss_b)][0]
    ref_results["Disulfide_redox"] = {
        "reaction": "2 CH3SH -> CH3SSCH3 + H2",
        "dE_rxn_631Gdp_kcal": (e_css + e_h2 - 2.0 * e_cys) * HA_TO_KCAL,
        "r_SS_ang": ss_bond["dist_ang"],
        "SS_clr_c_AB": ss_bond["c_AB"],
        "SS_clr_K_star": ss_bond["K_star"],
    }

    return {
        "schema": "rung31_stageA_block4_amino_acids_v1_1",
        "species": species,
        "hydration_scale": hydration,
        "chi_torsions": chi_results,
        "reference_pairs": ref_results,
    }


# =============================================================================
# Block 5: Read-Only Zero-Fitting Transfer (Verified hydration_model.cpp C++ API + Replace Burial)
# =============================================================================

TRANSFER_PROBE_CPP = r"""
#include "hydration_model.cpp"

namespace {
inline double ca_rg(const Chain& x) {
    const int n = static_cast<int>(x.size());
    auto mean = x[0][CA] * 0.;
    for (int i = 0; i < n; ++i) mean = mean + x[i][CA];
    mean = mean * (1.0 / n);
    double s = 0.;
    for (int i = 0; i < n; ++i) {
        auto d = x[i][CA] - mean;
        s += dot(d, d);
    }
    return std::sqrt(s / n);
}

inline void write_decomp(hydmodel::Trial& t, hydmodel::FreshWater& water, double* out) {
    // out[10]: [total, clash, polar_bb, polar_sc, internal, burial, np_live, hb_live, rg, np_eq]
    t.eval_lattice_terms(water.calc);
    const double pack = t.full_packing();
    const auto& pk = *t.p;
    double p_bb = 0., p_sc = 0.;
    for (int g : pk.active) {
        const double c = std::min(t.burial[g], 1. - pk.remaining[g]);
        const double v = cap::WEIGHT * t.site_scale(g) * (t.burial[g] - c);
        if ((g % 3) != 2) p_bb += v;
        else p_sc += v;
    }
    const double internal = t.change();
    const double d_bur = water.calc(pk.frames).burial - water.initial.burial;
    const double d_sh = t.np_shielded_cur - water.initial.shielded;
    const double np_live = d_sh + t.np_lag;
    const double hb_live = t.hb_eq_shift + t.hb_lag;
    const double total = pack + internal + t.background_change + t.hb_eq_shift + t.hb_lag + t.np_lag;
    out[0] = total; out[1] = pk.clash + pk.bonds.bonus; out[2] = p_bb; out[3] = p_sc;
    out[4] = internal; out[5] = d_bur; out[6] = np_live; out[7] = hb_live;
    out[8] = ca_rg(pk.frames); out[9] = d_sh;
}
}  // namespace

extern "C" int stagea_torsion_jacobian(int n, const int* aa, const double* data, const double* xyz,
                                       const double* b_in, const double* spring, const double* torsions,
                                       int* indices_out, int* m_out, double* jb_out) {
    try {
        hydmodel::Trial t(n, aa, data, xyz, b_in, spring, torsions, 0, 3,
                          hydmodel::BB_FS40, hydmodel::SC_FWD, bbmodel::HB_LIVE,
                          dirmodel::NP_LIVE, hydmodel::CAP_LIVE, 1.0, 1.0);
        const Chain& x0 = t.p->frames;
        std::vector<int> idxs;
        for (int i = 1; i < n - 1; ++i) {
            if (aa[i] != 12) idxs.push_back(3 * n - 2 + i);  // phi_i in 6n-2 layout
            idxs.push_back(4 * n - 2 + i);                   // psi_i in 6n-2 layout
        }
        const int m = static_cast<int>(idxs.size());
        *m_out = m;
        constexpr double eps = 1.e-5;
        for (int col = 0; col < m; ++col) {
            indices_out[col] = idxs[col];
            hydmodel::Vec dp(t.angles.size(), 0.), dm(t.angles.size(), 0.);
            dp[idxs[col]] = eps;
            dm[idxs[col]] = -eps;
            Chain xp = fit::moved(x0, dp);
            Chain xm = fit::moved(x0, dm);
            double* row = jb_out + col * 12 * n;
            for (int i = 0; i < n; ++i)
                for (int j = 0; j <= OXY; ++j) {
                    auto d = (xp[i][j] - xm[i][j]) * (0.5 / eps);
                    row[12 * i + 3 * j + 0] = d.x;
                    row[12 * i + 3 * j + 1] = d.y;
                    row[12 * i + 3 * j + 2] = d.z;
                }
        }
        return 0;
    } catch (const std::exception&) { return 901; }
}

extern "C" int stagea_breathing_counterfactual(int n, const int* aa, const double* data, const double* xyz,
                                               const double* b_in, const double* spring, const double* torsions,
                                               const double* delta_torsions,
                                               double* base_out, double* plus_rep_out, double* minus_rep_out,
                                               double* bb_plus_out, double* bb_minus_out) {
    try {
        auto make_base = [&]() {
            auto t = std::make_unique<hydmodel::Trial>(
                n, aa, data, xyz, b_in, spring, torsions, 0, 3,
                hydmodel::BB_FS40, hydmodel::SC_FWD, bbmodel::HB_LIVE,
                dirmodel::NP_LIVE, hydmodel::CAP_LIVE, 1.0, 1.0);
            auto w = std::make_unique<hydmodel::FreshWater>(*t);
            t->bind_initial_lattices(w->initial, w->calc);
            for (int sw = 0; sw < 4; ++sw) {
                if (sw % 2) {
                    for (auto it = t->p->moves.rbegin(); it != t->p->moves.rend(); ++it) t->turn(*it, sw);
                } else {
                    for (const auto& mv : t->p->moves) t->turn(mv, sw);
                }
                if (sw < 3) { t->step_hb_living(); t->step_np_living(); }
            }
            return std::make_pair(std::move(t), std::move(w));
        };

        auto [t0, w0] = make_base();
        write_decomp(*t0, *w0, base_out);
        const Chain x0 = t0->p->frames;

        auto eval_sign = [&](double sgn, double* rep_out, double* bb_out) {
            auto [t, w] = make_base();
            hydmodel::Vec d(t->angles.size(), 0.);
            hydmodel::Vec next_ang = t->angles;
            for (size_t k = 0; k < t->angles.size(); ++k) {
                d[k] = sgn * delta_torsions[k];
                next_ang[k] += d[k];
            }
            Chain y = fit::moved(x0, d);
            const hydmodel::ShellState st = w->calc(y);
            if (st.degenerate) throw std::domain_error("degenerate branch");
            t->install(y, next_ang, st, w->shift(st));
            for (int i = 0; i < n; ++i)
                for (int j = 0; j <= OXY; ++j) {
                    bb_out[12 * i + 3 * j + 0] = y[i][j].x;
                    bb_out[12 * i + 3 * j + 1] = y[i][j].y;
                    bb_out[12 * i + 3 * j + 2] = y[i][j].z;
                }
            for (int sw = 4; sw < 6; ++sw) {
                if (sw % 2) {
                    for (auto it = t->p->moves.rbegin(); it != t->p->moves.rend(); ++it) t->turn(*it, sw);
                } else {
                    for (const auto& mv : t->p->moves) t->turn(mv, sw);
                }
            }
            write_decomp(*t, *w, rep_out);
        };

        eval_sign(+1.0, plus_rep_out, bb_plus_out);
        eval_sign(-1.0, minus_rep_out, bb_minus_out);
        return 0;
    } catch (const std::exception&) { return 902; }
}
"""


def compile_transfer_probe(work_dir: Path) -> ctypes.CDLL:
    cpp_p = work_dir / "stagea_transfer_probe.cpp"
    so_p = work_dir / "stagea_transfer_probe.so"
    cpp_p.write_text(TRANSFER_PROBE_CPP, encoding="utf-8")
    subprocess.run(
        ["clang++", "-std=c++17", "-O3", "-ffp-contract=off", "-fPIC", "-shared",
         f"-I{TOOLS}", "-o", str(so_p), str(cpp_p)],
        check=True,
    )
    tlib = ctypes.CDLL(str(so_p))
    p_t, i_t = ctypes.c_void_p, ctypes.c_int
    tlib.stagea_torsion_jacobian.argtypes = [i_t] + [p_t] * 9
    tlib.stagea_torsion_jacobian.restype = i_t
    tlib.stagea_breathing_counterfactual.argtypes = [i_t] + [p_t] * 12
    tlib.stagea_breathing_counterfactual.restype = i_t
    return tlib


def protein_sasa_by_aa(
    aa_codes: np.ndarray, bb: np.ndarray, atom_arm: Dict[str, Any], sc_rad_by_code: np.ndarray
) -> np.ndarray:
    """Exact analytical E(3)-invariant per-amino-acid side-chain SASA vector (length 20) using
    strictly Block 1 Bader 0.002 radii (N, CA, C, O; r_w = R_vdW(O)), Stage A equivalent
    side-chain sphere radii (3V/4pi)^(1/3), and exact Tools/tip_coarse.py:45-55 CB placement."""
    n = len(aa_codes)
    bb = np.asarray(bb, dtype=np.float64)
    cbs = tip_coarse_cb(bb)
    r_w = float(atom_arm["elements"]["8"]["R_vdW_ang"])
    r_bb = [
        float(atom_arm["elements"]["7"]["R_vdW_ang"]),
        float(atom_arm["elements"]["6"]["R_vdW_ang"]),
        float(atom_arm["elements"]["6"]["R_vdW_ang"]),
        float(atom_arm["elements"]["8"]["R_vdW_ang"]),
    ]
    centers = []
    radii = []
    kinds = []
    res_idx = []
    for i in range(n):
        for j in range(4):
            centers.append(bb[i, j])
            radii.append(r_bb[j] + r_w)
            kinds.append(j)
            res_idx.append(i)
        code = int(aa_codes[i])
        if code != 5:  # non-GLY
            centers.append(cbs[i])
            radii.append(float(sc_rad_by_code[code]) + r_w)
            kinds.append(4)
            res_idx.append(i)
    C = np.asarray(centers, dtype=np.float64)
    R = np.asarray(radii, dtype=np.float64)
    K = np.asarray(kinds, dtype=np.int32)
    RI = np.asarray(res_idx, dtype=np.int32)
    diff = C[:, None, :] - C[None, :, :]
    dmat = np.sqrt(np.sum(diff * diff, axis=-1))
    area_by_aa = np.zeros(20, dtype=np.float64)
    m = len(C)
    for a in range(m):
        if K[a] != 4:  # side-chain-only hydrophobic water cavity!
            continue
        code = int(aa_codes[RI[a]])
        nbrs = np.flatnonzero((dmat[a] < (R[a] + R)) & (np.arange(m) != a))
        omega = exact_exposed_solid_angle_nbrs(C[a], float(R[a]), C[nbrs], R[nbrs])
        area_by_aa[code] += (float(R[a]) ** 2) * omega
    return area_by_aa


def protein_sasa_chem(
    aa_codes: np.ndarray, bb: np.ndarray, atom_arm: Dict[str, Any],
    h_chem_by_code: np.ndarray, sc_rad_by_code: np.ndarray,
) -> float:
    """Side-chain-only exact analytical 3D hydrophobic SASA_chem (zero undeclared CA weight)."""
    area_by_aa = protein_sasa_by_aa(aa_codes, bb, atom_arm, sc_rad_by_code)
    h_pos = np.maximum(0.0, np.asarray(h_chem_by_code, dtype=np.float64))
    return float(np.dot(h_pos, area_by_aa))


def _build_collective_mode(
    tlib: ctypes.CDLL, aa: np.ndarray, data: np.ndarray, xyz: np.ndarray,
    b_init: np.ndarray, springs: np.ndarray, theta: np.ndarray, bb0: np.ndarray,
) -> np.ndarray:
    n = len(aa)
    idxs = np.zeros(2 * n, np.int32)
    m_out = np.zeros(1, np.int32)
    jb = np.zeros((2 * n, 12 * n), dtype=np.float64)
    rc = tlib.stagea_torsion_jacobian(
        n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
        b_init.ctypes.data, springs.ctypes.data, theta.ctypes.data,
        idxs.ctypes.data, m_out.ctypes.data, jb.ctypes.data,
    )
    assert rc == 0, f"stagea_torsion_jacobian failed rc={rc}"
    m = int(m_out[0])
    JB = jb[:m].T
    ca_rows = np.concatenate([np.arange(12 * i + 3, 12 * i + 6) for i in range(n)])
    JA = JB[ca_rows, :].reshape(n, 3, m)
    JA_c = (JA - JA.mean(axis=0, keepdims=True)).reshape(3 * n, m)
    ca = np.asarray(bb0, float)[:, 1, :]
    r_c = (ca - ca.mean(axis=0, keepdims=True)).reshape(-1)
    r_hat = r_c / (float(np.linalg.norm(r_c)) + 1e-12)
    H = JB.T @ JB
    v = np.linalg.solve(H + (float(np.trace(H)) / m) * np.eye(m), JA_c.T @ r_hat)
    disp = (JB @ v).reshape(4 * n, 3)
    lam = 0.20 / max(float(np.max(np.linalg.norm(disp, axis=1))), 1e-12)
    max_a = float(np.max(np.abs(lam * v)))
    if max_a > 0.12:
        lam *= 0.12 / max_a
    d_tor = np.zeros(len(theta), dtype=np.float64)
    for k in range(m):
        d_tor[int(idxs[k])] = lam * v[k]
    return d_tor


def compute_block5_transfer(block1: Dict[str, Any], block2: Dict[str, Any], block4: Dict[str, Any]) -> Dict[str, Any]:
    """Read-only zero-fitting transfer onto sealed docs/audits/hydration-shell/."""
    from bend_model import properties
    from check_elastic_results import measured
    from fit_angles import angles
    from funnel_model import initialize
    from hydration_calibrate import build_hydration_lib, compose_burial, eval_hydration_shell
    from tip_coarse import pose

    inputs = json.loads(gzip.decompress((HYD_DOC / "inputs.json.gz").read_bytes()))
    labels = json.loads(gzip.decompress((HYD_DOC / "labels.json.gz").read_bytes()))
    grd = json.loads(gzip.decompress((HYD_DOC / "graded.json.gz").read_bytes()))
    ntraj = json.loads(gzip.decompress((HYD_DOC / "native_trajectories.json.gz").read_bytes()))
    springs = np.array(inputs["springs"], dtype=np.float64)
    seq_by_len = {len(it["sequence"]): it["sequence"] for it in inputs["items"]}

    with tempfile.TemporaryDirectory(prefix="stagea_transfer_") as td:
        td_p = Path(td)
        tlib = compile_transfer_probe(td_p)
        hlib = build_hydration_lib(td_p)

        eval_items = []
        for pid, n_res in (("1vii", 36), ("1crn", 46), ("1pgb", 56)):
            eval_items.append(("native", pid, -1, dict(sequence=seq_by_len[n_res], bb=measured(pid)[1].tolist())))
        for idx, lab in enumerate(labels["cases"]):
            if lab["band"] == "near":
                eval_items.append((lab["stratum"], lab["target"], idx, inputs["items"][idx]))

        breath_cache = []
        for grp, pid, case_idx, it in eval_items:
            aa = np.array(it["sequence"], np.int32)
            n = len(aa)
            data = properties(aa)
            t = initialize(hlib, aa, data, springs, it["bb"])
            xyz = np.ascontiguousarray(pose(aa, t), dtype=np.float64)
            theta = np.ascontiguousarray(angles(t["bb"]), dtype=np.float64)
            sh0 = eval_hydration_shell(hlib, aa, data, xyz, need_edges=True)
            b_init = np.ascontiguousarray(compose_burial(2, 1, sh0), dtype=np.float64)
            d_tor = _build_collective_mode(tlib, aa, data, xyz, b_init, springs, theta, t["bb"])
            eb, eo, ec = np.zeros(10), np.zeros(10), np.zeros(10)
            bb_o = np.zeros((n, 4, 3)); bb_c = np.zeros((n, 4, 3))
            rc = tlib.stagea_breathing_counterfactual(
                n, aa.ctypes.data, data.ctypes.data, xyz.ctypes.data,
                b_init.ctypes.data, springs.ctypes.data, theta.ctypes.data,
                d_tor.ctypes.data, eb.ctypes.data, eo.ctypes.data, ec.ctypes.data,
                bb_o.ctypes.data, bb_c.ctypes.data,
            )
            assert rc == 0, f"stagea_breathing_counterfactual failed on {grp} {pid} rc={rc}"
            drg_o = float(eo[8] - eb[8])
            drg_c = float(ec[8] - eb[8])
            assert drg_o > 0.0 and drg_c < 0.0, f"Breathing sign error on {grp} {pid}: drg_o={drg_o}, drg_c={drg_c}"
            breath_cache.append({
                "grp": grp, "pid": pid, "case_idx": int(case_idx),
                "aa": aa, "bb0": np.asarray(t["bb"], float), "bb_o": bb_o, "bb_c": bb_c,
                "wo_base": float(eo[0] - eb[0]), "wc_base": float(ec[0] - eb[0]),
                "d_bur_o": float(eo[5] - eb[5]), "d_bur_c": float(ec[5] - eb[5]),
                "drg_o": drg_o, "drg_c": drg_c,
            })

    gcases = grd["cases"]
    nat_base_score = {pid: float(ntraj[pid]["neutral"]["score_common"]) for pid in ("1vii", "1crn", "1pgb")}
    nat_burial = {pid: float(ntraj[pid]["initial"]["terms"]["burial"]) for pid in ("1vii", "1crn", "1pgb")}
    nat_bb = {pid: measured(pid)[1] for pid in ("1vii", "1crn", "1pgb")}
    nat_aa = {pid: np.array(seq_by_len[len(nat_bb[pid])], np.int32) for pid in ("1vii", "1crn", "1pgb")}
    dec_base_score = [float(gcases[i]["neutral"]["score_common"]) for i in range(len(inputs["items"]))]
    dec_burial = [float(gcases[i]["neutral"]["burial"]) for i in range(len(inputs["items"]))]

    area_cache: Dict[str, Any] = {}

    def _get_area_vectors(arm_name: str):
        if arm_name in area_cache:
            return area_cache[arm_name]
        atom_arm = block1["arms"][arm_name]
        sc_rad = np.array([
            ((3.0 * float(block4["species"][aa][f"sasa_{arm_name}"]["vdw_volume_A3"])) / (4.0 * math.pi)) ** (1.0 / 3.0)
            for aa in AA_ORDER_20
        ], float)
        a_nat = {pid: protein_sasa_by_aa(nat_aa[pid], nat_bb[pid], atom_arm, sc_rad) for pid in ("1vii", "1crn", "1pgb")}
        a_dec = [
            protein_sasa_by_aa(np.array(it["sequence"], np.int32), np.asarray(it["bb"], float), atom_arm, sc_rad)
            for it in inputs["items"]
        ]
        a_br = [
            (
                protein_sasa_by_aa(bc["aa"], bc["bb0"], atom_arm, sc_rad),
                protein_sasa_by_aa(bc["aa"], bc["bb_o"], atom_arm, sc_rad),
                protein_sasa_by_aa(bc["aa"], bc["bb_c"], atom_arm, sc_rad),
            )
            for bc in breath_cache
        ]
        area_cache[arm_name] = (a_nat, a_dec, a_br)
        return area_cache[arm_name]

    def _eval_sasa_arrays(arm_name: str, h_override: Optional[np.ndarray] = None):
        hyd_arm = block4["hydration_scale"][arm_name]
        h_by_code = np.maximum(
            0.0,
            h_override if h_override is not None else np.array(
                [float(hyd_arm["by_aa"][aa]["h_chem_norm"]) for aa in AA_ORDER_20], float
            ),
        )
        a_nat, a_dec, a_br = _get_area_vectors(arm_name)
        s_nat = {pid: float(np.dot(h_by_code, a_nat[pid])) for pid in ("1vii", "1crn", "1pgb")}
        s_dec = [float(np.dot(h_by_code, av)) for av in a_dec]
        s_br = [(float(np.dot(h_by_code, a0)), float(np.dot(h_by_code, ao)), float(np.dot(h_by_code, ac_v))) for a0, ao, ac_v in a_br]
        return float(hyd_arm["gamma_chem_kcal_per_A2"]), s_nat, s_dec, s_br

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
            e_d = dec_base_score[idx] - sub_f * dec_burial[idx] + gamma * s_dec[idx]
            e_n = nat_base_score[pid] - sub_f * nat_burial[pid] + gamma * s_nat[pid]
            if e_d < e_n:
                below[pid] += 1

        by_grp: Dict[str, Any] = {}
        for grp in ("native", "compact", "extended"):
            wo_l, wc_l, pr_l, per_nat = [], [], [], {}
            for bc, (s0, so, sc) in zip(breath_cache, s_br):
                if bc["grp"] != grp:
                    continue
                wo = bc["wo_base"] - sub_f * bc["d_bur_o"] + gamma * (so - s0)
                wc = bc["wc_base"] - sub_f * bc["d_bur_c"] + gamma * (sc - s0)
                pr = wo - wc
                wo_l.append(wo); wc_l.append(wc); pr_l.append(pr)
                if grp == "native":
                    per_nat[bc["pid"]] = {"W_open": wo, "W_close": wc, "P_R": pr}
            by_grp[grp] = {
                "n": len(pr_l),
                "inward_wins": sum(1 for x in pr_l if x > 0.0),
                "mean_W_open": fmean(wo_l),
                "mean_W_close": fmean(wc_l),
                "mean_P_R": fmean(pr_l),
            }
            if grp == "native":
                by_grp[grp]["by_target"] = per_nat
        return {
            "gamma_chem_kcal_per_A2": gamma,
            "subtract_burial": subtract_burial,
            "static_recognition": {
                "wins_total": wins_cmp + wins_ext,
                "n_pairs": 72,
                "accuracy": (wins_cmp + wins_ext) / 72.0,
                "wins_compact": wins_cmp,
                "wins_extended": wins_ext,
                "mean_gap": fmean(gaps),
                "decoys_below_native": below,
            },
            "breathing_tug_of_war": by_grp,
        }

    # Compute living, frozen, baseline, and 5 deterministic shuffled-h permutations
    g_liv, sn_liv, sd_liv, sb_liv = _eval_sasa_arrays("living")
    g_frz, sn_frz, sd_frz, sb_frz = _eval_sasa_arrays("frozen")
    z_nat = {pid: 0.0 for pid in ("1vii", "1crn", "1pgb")}
    z_dec = [0.0] * len(inputs["items"])
    z_br = [(0.0, 0.0, 0.0)] * len(breath_cache)

    arms_out: Dict[str, Any] = {
        "baseline": _score_arm(0.0, False, z_nat, z_dec, z_br),
        "replace_burial_living": _score_arm(g_liv, True, sn_liv, sd_liv, sb_liv),
        "replace_burial_frozen": _score_arm(g_frz, True, sn_frz, sd_frz, sb_frz),
        "additive_living_diagnostic": _score_arm(g_liv, False, sn_liv, sd_liv, sb_liv),
    }

    # 5 deterministic shuffled-h permutations on non-Gly residues (causal null control!)
    h_orig = np.array([float(block4["hydration_scale"]["living"]["by_aa"][aa]["h_chem_norm"]) for aa in AA_ORDER_20], float)
    non_gly = [i for i, aa in enumerate(AA_ORDER_20) if aa != "GLY"]
    shuf_rows = []
    for sd in SHUFFLE_SEEDS:
        rng = np.random.default_rng(sd)
        perm = rng.permutation(non_gly)
        h_shuf = h_orig.copy()
        for dst, src in zip(non_gly, perm):
            h_shuf[dst] = h_orig[src]
        _, sn_s, sd_s, sb_s = _eval_sasa_arrays("living", h_override=h_shuf)
        res_s = _score_arm(g_liv, True, sn_s, sd_s, sb_s)
        shuf_rows.append({
            "seed": int(sd),
            "h_perm": h_shuf.tolist(),
            "wins_total": res_s["static_recognition"]["wins_total"],
            "accuracy": res_s["static_recognition"]["accuracy"],
            "mean_gap": res_s["static_recognition"]["mean_gap"],
            "decoys_below_native": res_s["static_recognition"]["decoys_below_native"],
            "ext_mean_P_R": res_s["breathing_tug_of_war"]["extended"]["mean_P_R"],
            "cmp_mean_P_R": res_s["breathing_tug_of_war"]["compact"]["mean_P_R"],
            "sasa_native": sn_s,
            "sasa_decoys": sd_s,
        })
    arms_out["shuffled_h_null"] = {
        "n_perms": len(shuf_rows),
        "mean_wins": fmean(r["wins_total"] for r in shuf_rows),
        "mean_accuracy": fmean(r["accuracy"] for r in shuf_rows),
        "mean_ext_P_R": fmean(r["ext_mean_P_R"] for r in shuf_rows),
        "perms": shuf_rows,
    }

    # Store full raw per-case arrays so check_amino_chemistry.py recomputes EVERYTHING independently!
    raw_cases = {
        "native_base_score": nat_base_score,
        "native_burial": nat_burial,
        "native_sasa_living": sn_liv,
        "native_sasa_frozen": sn_frz,
        "decoy_sasa_living": sd_liv,
        "decoy_sasa_frozen": sd_frz,
        "breathing_rows": [
            {
                "grp": bc["grp"], "pid": bc["pid"], "case_idx": bc["case_idx"],
                "wo_base": bc["wo_base"], "wc_base": bc["wc_base"],
                "d_bur_o": bc["d_bur_o"], "d_bur_c": bc["d_bur_c"],
                "drg_o": bc["drg_o"], "drg_c": bc["drg_c"],
                "sasa0_living": sb_liv[k][0], "sasa_o_living": sb_liv[k][1], "sasa_c_living": sb_liv[k][2],
                "sasa0_frozen": sb_frz[k][0], "sasa_o_frozen": sb_frz[k][1], "sasa_c_frozen": sb_frz[k][2],
            }
            for k, bc in enumerate(breath_cache)
        ],
    }

    return {
        "schema": "rung31_stageA_block5_transfer_v1_1",
        "hydration_shell_inputs_sha256": sha256_file(HYD_DOC / "inputs.json.gz"),
        "arms": arms_out,
        "raw": raw_cases,
    }


# =============================================================================
# Pre-Registered Gate Evaluation (A1 - A5; Strict Protocol Parity)
# =============================================================================

def evaluate_gates(
    b1: Dict[str, Any], b2: Dict[str, Any], b3: Dict[str, Any], b4: Dict[str, Any], b5: Dict[str, Any],
) -> Dict[str, Any]:
    # Gate A1
    a1_ok = True
    for arm in ("living", "frozen"):
        els = b1["arms"][arm]["elements"]
        prs = b1["arms"][arm]["pairs"]
        max_norm_err = max(e["norm_err"] for e in els.values())
        cs_ok = all(0.0 < e["cauchy_schwarz_ratio"] < 1.0 for e in els.values())
        ord_r = [els[str(z)]["R_vdW_ang"] for z in (15, 16, 6, 7, 8, 1)]
        ord_a = [els[str(z)]["alpha_kw_au"] for z in (15, 16, 6, 7, 8, 1)]
        ord_ok = all(ord_r[i] > ord_r[i + 1] for i in range(5)) and all(ord_a[i] > ord_a[i + 1] for i in range(5))
        pair_ok = all(
            p["geom_margin"] >= -1e-12 and p["C6_au"] > 0.0
            and p["S_rho_contact_inv_A3"] > 0.0 and p["b_ov_inv_bohr"] > 0.0
            for p in prs.values()
        )
        a1_ok = a1_ok and (max_norm_err < 1e-12) and cs_ok and ord_ok and pair_ok

    # Gate A2 (signed angular energies, strict dimer/trimer/tetramer convergence, CP & tot windows)
    d2 = b2["dimer"]
    ang_signed = {r["value"]: r["dE_tot_living_kcal"] for r in b2["angular_scan"]}
    ang_roo_ok = all(abs(r["r_oo_ang"] - 2.95) < 1e-10 for r in b2["angular_scan"])
    lw = b2["living_water_clr"]["living"]
    cl3, cl4 = b2["clusters"]["H2O_3"], b2["clusters"]["H2O_4"]
    a2_ok = bool(
        b2["monomer"]["opt_converged"]
        and b2["dimer_matched_631Ggeom"]["opt_converged_631G"]
        and d2["opt_converged_631pGdp"]
        and cl3["opt_converged_631G"]
        and cl4["opt_converged_631G"]
        and (3.0 <= -d2["dE_CP_kcal"] <= 7.5)
        and (4.0 <= -d2["dE_tot_living_kcal"] <= 8.5)
        and ang_roo_ok
        and (ang_signed[0.0] < 0.0)
        and (ang_signed[0.0] < ang_signed[90.0])
        and (lw["u4_tetramer_per_HB_kcal"] > lw["u2_dimer_matched_631Ggeom_kcal"])
        and (lw["gamma_chem_kcal_per_A2"] > 0.0)
        and (lw["ode_bulk_to_wall"]["max_step_dF"] <= 1e-12)
        and (lw["ode_wall_to_bulk"]["max_step_dF"] <= 1e-12)
    )

    # Gate A3 (c1 >= 0, c2 >= 0, strict Ala > 0)
    cyc = b3["hbond_exchange"]["cycle_matched_631Gdp"]
    gly_sym = abs(b3["ramachandran_dipeptides"]["GLY"]["alphaL_minus_alphaR_kcal"])
    ala_chir = b3["ramachandran_dipeptides"]["ALA"]["alphaL_minus_alphaR_kcal"]
    f2 = b3["amide_scan"]["fit_2harmonic"]
    a3_ok = bool(
        b3["nma"]["trans"]["opt_converged_631Gdp"]
        and b3["nma"]["cis"]["opt_converged_631Gdp"]
        and (b3["nma_cis_minus_trans_kcal"] > 0.0)
        and f2["coeffs_nonneg"]
        and (f2["max_abs_err_kcal"] < 0.5)
        and (cyc["dE_PW_don_kcal"] < 0.0 and cyc["dE_PW_acc_kcal"] < 0.0 and cyc["dE_PP_kcal"] < 0.0)
        and (cyc["rho_desolv"] > 1.0)
        and (gly_sym < 1e-4)
        and (ala_chir > 0.0)
    )

    # Gate A4 (strict 1e-12 charge conservation for BOTH ESP & Lowdin, 14-neutral Wolfenden beats SASA null, 4 ions stronger)
    sp_map = b4["species"]
    all_conv = all(
        r["sp_primary"]["scf_converged"]
        and r["sp_primary"]["scf_err"] < 1e-9
        and r["opt_631G"]["gmax_au"] < 1e-4
        and r["sp_primary"]["grad_finite"]
        for r in sp_map.values()
    )
    all_q = all(r["q_esp_sum_err"] < 1e-12 and r["q_lowdin_sum_err"] < 1e-12 for r in sp_map.values())
    all_cov = all(r["covalent_clr_summary"]["all_supercritical"] for r in sp_map.values())
    all_e3 = all(r["multipoles_esp"]["e3_equivariance_err_au"] < 1e-11 for r in sp_map.values())
    n14 = b4["hydration_scale"]["living"]["neutral14_benchmark"]
    ion4 = b4["hydration_scale"]["living"]["ionic4_separation"]
    a4_ok = bool(
        all_conv and all_q and all_cov and all_e3
        and (n14["composite_spearman_rho"] >= 0.80)
        and (n14["composite_spearman_p"] < 1e-3)
        and n14["composite_beats_sasa_null"]
        and ion4["ions_strictly_stronger_dE"]
    )

    # Gate A5 (primary replace_burial arm + beats shuffled-h null!)
    tr_p = b5["arms"]["replace_burial_living"]
    tr_b = b5["arms"]["baseline"]
    tr_sh = b5["arms"]["shuffled_h_null"]
    pr_ext_p = tr_p["breathing_tug_of_war"]["extended"]["mean_P_R"]
    pr_cmp_p = tr_p["breathing_tug_of_war"]["compact"]["mean_P_R"]
    pr_ext_b = tr_b["breathing_tug_of_war"]["extended"]["mean_P_R"]
    a5_ok = bool(
        tr_p["static_recognition"]["wins_total"] >= 58
        and all(v == 0 for v in tr_p["static_recognition"]["decoys_below_native"].values())
        and ((pr_ext_p - pr_ext_b) > 0.5)
        and (pr_ext_p > pr_cmp_p)
        and (tr_p["static_recognition"]["accuracy"] > tr_sh["mean_accuracy"])
    )

    return {
        "gate_A1_atoms": a1_ok,
        "gate_A2_water": a2_ok,
        "gate_A3_peptide": a3_ok,
        "gate_A4_amino_acids": a4_ok,
        "gate_A5_transfer": a5_ok,
        "diagnostics": {
            "A2_dimer_dE_CP_kcal": d2["dE_CP_kcal"],
            "A2_dimer_dE_tot_kcal": d2["dE_tot_living_kcal"],
            "A2_ang_0_vs_90_kcal": [ang_signed[0.0], ang_signed[90.0]],
            "A2_coop_ratio": lw["cooperativity_ratio_u4_over_u2"],
            "A2_gamma_chem_kcal_per_A2": lw["gamma_chem_kcal_per_A2"],
            "A3_amide_2h_c1_c2": [f2["c1_kcal"], f2["c2_kcal"]],
            "A3_amide_2h_max_err_kcal": f2["max_abs_err_kcal"],
            "A3_rho_desolv": cyc["rho_desolv"],
            "A3_gly_sym_kcal": gly_sym,
            "A3_ala_chiral_kcal": ala_chir,
            "A4_all_conv": all_conv,
            "A4_all_q": all_q,
            "A4_all_cov_supercritical": all_cov,
            "A4_all_e3_invariant": all_e3,
            "A4_n14_composite_rho": n14["composite_spearman_rho"],
            "A4_n14_composite_p": n14["composite_spearman_p"],
            "A4_n14_direct_water_rho": n14["direct_water_spearman_rho"],
            "A4_n14_sasa_null_rho": n14["null_sasa_only_spearman_rho"],
            "A4_ions_strictly_stronger_dE": ion4["ions_strictly_stronger_dE"],
            "A5_replace_rec_wins": tr_p["static_recognition"]["wins_total"],
            "A5_shuffled_mean_wins": tr_sh["mean_wins"],
            "A5_replace_decoys_below_native": tr_p["static_recognition"]["decoys_below_native"],
            "A5_replace_dPR_ext_vs_base": pr_ext_p - pr_ext_b,
            "A5_replace_PR_ext": pr_ext_p,
            "A5_replace_PR_cmp": pr_cmp_p,
            "A5_additive_rec_wins": b5["arms"]["additive_living_diagnostic"]["static_recognition"]["wins_total"],
        },
    }


def _git_info() -> Dict[str, Any]:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    dirty = subprocess.check_output(["git", "status", "--porcelain"], cwd=ROOT, text=True).strip()
    return {"head": head, "dirty": bool(dirty), "dirty_files": dirty.splitlines() if dirty else []}


def run_study(out_dir: Path, workers: int, allow_dirty: bool) -> None:
    t0 = time.perf_counter()
    git = _git_info()
    if git["dirty"] and not allow_dirty:
        raise RuntimeError(f"Refusing confirmatory run on dirty worktree: {git['dirty_files']}")

    # Verify ALL locked upstream pins (including LP96 source + C99 kernel + sealed Phase 5 inputs!)
    if lp96.c99_source_sha256() != LP96_C99_PIN:
        raise ValueError(f"LP096 C99 kernel SHA mismatch: {lp96.c99_source_sha256()} != {LP96_C99_PIN}")
    for path, expected in UPSTREAM_PINS.items():
        got = sha256_file(path)
        if got != expected:
            raise ValueError(f"Upstream SHA-256 mismatch for {path.relative_to(ROOT)}: {got} != {expected}")

    out_dir.mkdir(parents=True, exist_ok=True)
    source_files = [
        *UPSTREAM_PINS.keys(),
        TOOLS / "amino_geometries.py",
        TOOLS / "amino_chemistry.py",
        TOOLS / "check_amino_chemistry.py",
        TOOLS / "test_amino_chemistry.py",
        TOOLS / "AminoAcidChemistry.lean",
        ROOT / "docs/audits/amino-chemistry/protocol.md",
    ]
    manifest = {str(p.relative_to(ROOT)): sha256_file(p) for p in sorted(set(source_files))}
    bundle_sha = sha256_bytes(encode_json(manifest))
    source_rec = {
        "schema": "rung31_stageA_source_v1_1",
        "git": git,
        "lp96_c99_sha256": lp96.c99_source_sha256(),
        "pre_run_bundle_sha256": bundle_sha,
        "manifest": manifest,
    }
    write_sealed_json(out_dir, "source.json", source_rec)

    print(f"[Stage A v1.1] Bundle SHA-256: {bundle_sha} | workers={workers}", flush=True)
    b1 = compute_block1_atoms()
    write_sealed_json(out_dir, "block1_atoms.json", b1)
    print(f"[Stage A] Block 1 (Atoms) done in {time.perf_counter() - t0:.1f}s", flush=True)

    with tempfile.TemporaryDirectory(prefix="stagea_lp96_") as td:
        so_path, _ = lp96.compile_c99_kernel(Path(td))
        lib = lp96.get_c99_lib(so_path)
        bse = lp96.load_bse_bases(BSE_PATH)
        with ProcessPoolExecutor(max_workers=workers, initializer=_init_worker, initargs=(so_path, str(BSE_PATH))) as pool:
            b2 = compute_block2_water(lib, bse, pool, b1)
            write_sealed_json(out_dir, "block2_water.json", b2)
            print(
                f"[Stage A] Block 2 (Water) done in {time.perf_counter() - t0:.1f}s | "
                f"dimer CP={b2['dimer']['dE_CP_kcal']:+.3f} tot={b2['dimer']['dE_tot_living_kcal']:+.3f} kcal/mol, "
                f"gamma_chem={b2['living_water_clr']['living']['gamma_chem_kcal_per_A2']:.4f} kcal/(mol*A^2)",
                flush=True,
            )

            b3 = compute_block3_peptide(lib, bse, pool, b1, b2)
            write_sealed_json(out_dir, "block3_peptide.json", b3)
            print(
                f"[Stage A] Block 3 (Peptide) done in {time.perf_counter() - t0:.1f}s | "
                f"amide 2h err={b3['amide_scan']['fit_2harmonic']['max_abs_err_kcal']:.3f}, "
                f"rho_desolv={b3['hbond_exchange']['cycle_matched_631Gdp']['rho_desolv']:.3f}",
                flush=True,
            )

            b4 = compute_block4_amino_acids(lib, bse, pool, b1, b2)
            write_sealed_json(out_dir, "block4_amino_acids.json", b4)
            n14 = b4["hydration_scale"]["living"]["neutral14_benchmark"]
            print(
                f"[Stage A] Block 4 (22 Species) done in {time.perf_counter() - t0:.1f}s | "
                f"n14 composite rho={n14['composite_spearman_rho']:+.3f} (p={n14['composite_spearman_p']:.2e}) "
                f"vs SASA null={n14['null_sasa_only_spearman_rho']:+.3f}",
                flush=True,
            )

    b5 = compute_block5_transfer(b1, b2, b4)
    write_sealed_json(out_dir, "block5_transfer.json", b5)
    tr_p = b5["arms"]["replace_burial_living"]
    print(
        f"[Stage A] Block 5 (Transfer) done in {time.perf_counter() - t0:.1f}s | "
        f"replace_burial rec={tr_p['static_recognition']['wins_total']}/72 "
        f"(shuffled={b5['arms']['shuffled_h_null']['mean_wins']:.1f}/72), "
        f"ext P_R={tr_p['breathing_tug_of_war']['extended']['mean_P_R']:+.3f} vs "
        f"cmp P_R={tr_p['breathing_tug_of_war']['compact']['mean_P_R']:+.3f}",
        flush=True,
    )

    gates = evaluate_gates(b1, b2, b3, b4, b5)
    summary = {
        "schema": "rung31_stageA_summary_v1_1",
        "pre_run_bundle_sha256": bundle_sha,
        "gates": gates,
    }
    write_sealed_json(out_dir, "summary.json", summary)
    print(f"[Stage A] COMPLETE in {time.perf_counter() - t0:.1f}s. Gates:", {k: v for k, v in gates.items() if k.startswith("gate_")}, flush=True)


def main() -> None:
    ap = argparse.ArgumentParser(description="Rung 31 Stage A Coherence Chemistry Bridge (v1.1)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    rp = sub.add_parser("run")
    rp.add_argument("--out", type=Path, default=ROOT / "docs/audits/amino-chemistry")
    rp.add_argument("--workers", type=int, default=8)
    rp.add_argument("--allow-dirty", action="store_true")
    cp = sub.add_parser("check")
    cp.add_argument("dir", type=Path, nargs="?", default=ROOT / "docs/audits/amino-chemistry")
    args = ap.parse_args()
    if args.cmd == "run":
        run_study(args.out, args.workers, args.allow_dirty)
    else:
        import check_amino_chemistry as chk
        chk.verify_directory(args.dir)


if __name__ == "__main__":
    main()
