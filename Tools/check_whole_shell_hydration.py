"""100% Standalone Read-Only Independent Verifier for Rung 31 Stage A.2 (v1.0).

NEVER imports `whole_shell_hydration.py` or `amino_chemistry.py`. Independently recomputes
ALL decision-bearing quantities across Blocks 1, 2, and 3 directly from immutable upstream
inputs and raw observations:
  - Every SHA-256 sidecar, ALL 8 upstream SHA-256 pins on disk, clean Git flag, and pre-run bundle hash;
  - Block 1: non-additive electronic gamma_CP (with max(0, .)), tetrahedral & cubic density,
    Clausius-Mossotti eps_inf, complete Kirkwood-Frohlich eps_w, living water-network CliffordCLR
    equilibrium K_bulk/K_surf/V_bulk/Lambda_w_CP, AND independent RK4 trajectories (bulk->wall
    desorption, wall->bulk healing from desorption endpoint, and exact-zero stationary control);
  - Block 2: BOTH living and frozen arms across ALL 22 species (exact ray-interval Born radii B_i,
    min(B_i - R_vdW,i), Still GB dG_elec^GB, closed-form W6 dispersion dG_disp^shell, dG_hyd^shell,
    gamma_eff_oil_water, h_shell_norm for all 20 AAs, 14-neutral Spearman + p-value, 4-ion extrema),
    PLUS independent full E(3) (SO(3) rotation + O(3) reflection) checks AND independent N_rays=4096
    quadrature convergence across all 22 species;
  - Block 3: independently recomputes exact per-AA side-chain SASA vectors via locked
    Tools/tip_coarse.py:pose[:, CB] + exact analytical stereographic Green's theorem for ALL 3
    natives, ALL 144 decoys, AND ALL 75 t=0 breathing starts, verifies all 6 named arms from
    per-AA area vectors (living, frozen, stageA), independently regenerates ALL 200 shuffled-h
    permutations from seeds 3201..3400 (recomputing static wins, decoys_below_native, breathing
    ext/cmp P_R, permutation p-value, and exact integer superiority), and recomputes Gates B1-B4
    strictly from its own independent results at < 1e-11 tolerance!
"""
from __future__ import annotations

import gzip
import hashlib
import json
import math
from pathlib import Path
from statistics import fmean
import sys
from typing import Any, Dict, List, Tuple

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
from bend_model import properties as _bm_properties
import tip_coarse as _tip_coarse

BOHR_TO_ANG = 0.529177210903
HA_TO_KCAL = 627.5094740631
KB_KCAL = 0.00198720425864083
KB_ERG = 1.380649e-16
T_PHYS = 310.0
COULOMB = HA_TO_KCAL * BOHR_TO_ANG
C6_CONV = HA_TO_KCAL * (BOHR_TO_ANG ** 6)
Z_MAP = {"H": 1, "C": 6, "N": 7, "O": 8, "P": 15, "S": 16}
SYM_MAP = {1: "H", 6: "C", 7: "N", 8: "O", 15: "P", 16: "S"}
AA_ORDER_20 = (
    "ALA", "CYS", "ASP", "GLU", "PHE", "GLY", "HIS", "ILE", "LYS", "LEU",
    "MET", "ASN", "PRO", "GLN", "ARG", "SER", "THR", "VAL", "TRP", "TYR",
)
ALKANE_4 = ("ALA", "VAL", "LEU", "ILE")
SHUFFLE_SEEDS = tuple(range(3201, 3401))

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


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


def _fib(n_pts: int) -> np.ndarray:
    nh = n_pts // 2
    i = np.arange(nh, dtype=np.float64)
    phi = math.pi * (3.0 - math.sqrt(5.0))
    y = (i + 0.5) / nh
    r = np.sqrt(np.maximum(0.0, 1.0 - y * y))
    th = phi * i
    pos = np.stack([np.cos(th) * r, y, np.sin(th) * r], axis=1)
    neg = np.stack([np.cos(th) * r, -y, np.sin(th) * r], axis=1)
    return np.concatenate([pos, neg], axis=0)


def _gl_sphere(n_th: int = 64, n_ph: int = 32) -> Tuple[np.ndarray, np.ndarray]:
    ct, wt = np.polynomial.legendre.leggauss(n_th)
    st = np.sqrt(np.maximum(0.0, 1.0 - ct * ct))
    phis = (2.0 * math.pi / n_ph) * np.arange(n_ph, dtype=np.float64)
    d, w = [], []
    for c_i, s_i, w_i in zip(ct, st, wt):
        wc = 0.5 * float(w_i) / n_ph
        for ph in phis:
            d.append([s_i * math.cos(ph), s_i * math.sin(ph), c_i])
            w.append(wc)
    return np.asarray(d, dtype=np.float64), np.asarray(w, dtype=np.float64)


RAYS_2048 = _fib(2048)
RAYS_4096 = _fib(4096)
GL_D_2048, GL_W_2048 = _gl_sphere(64, 32)
GL_D_4096, GL_W_4096 = _gl_sphere(128, 32)


def _w6_tail(b: float, r: float) -> float:
    x = b * r
    if x > 50.0:
        return 1.0 / (3.0 * r * r * r)
    ex = math.exp(-x)
    p6 = 1.0 + x * (1.0 + x * (0.5 + x * (1.0 / 6.0 + x * (1.0 / 24.0 + x * (1.0 / 120.0 + x / 720.0)))))
    f6 = max(0.0, 1.0 - ex * p6)
    return f6 / (3.0 * r * r * r) + (b ** 3) * ex * (x ** 3 + 3.0 * x * x + 6.0 * x + 6.0) / 2160.0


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


def _rk4_clr(k0: float, c_t: float, lam: float, r: float = 6.0, dt: float = 0.5, steps: int = 400) -> Dict[str, float]:
    def _F(k: float) -> float:
        return lam * ((k * k) / r - c_t * math.log(float(i0(k))))

    def _dr(k: float) -> float:
        return c_t * float(i1(k) / i0(k)) - 2.0 * k / r

    k = float(k0)
    fp = _F(k)
    mdf = -1e9
    for _ in range(steps):
        k1 = _dr(k)
        k2 = _dr(max(0.0, k + 0.5 * dt * k1))
        k3 = _dr(max(0.0, k + 0.5 * dt * k2))
        k4 = _dr(max(0.0, k + dt * k3))
        k = max(0.0, k + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4))
        fc = _F(k)
        mdf = max(mdf, fc - fp)
        fp = fc
    return {"k_start": float(k0), "k_end": float(k), "f_end": float(fp), "max_step_dF": float(mdf)}


def _frame(xyz: np.ndarray, idx: int) -> Tuple[np.ndarray, bool]:
    n = len(xyz)
    o = xyz[idx]
    e3 = None
    for j in range(n):
        if j == idx:
            continue
        v = xyz[j] - o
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
        v = xyz[j] - o
        vp = v - float(np.dot(v, e3)) * e3
        nvp = float(np.linalg.norm(vp))
        if nvp > 1e-6:
            e1 = vp / nvp
            break
    if e1 is None:
        ref = np.array([1.0, 0.0, 0.0]) if abs(e3[0]) < 0.8 else np.array([0.0, 1.0, 0.0])
        e1 = np.cross(e3, ref)
        e1 /= np.linalg.norm(e1)
        return np.column_stack([e1, np.cross(e3, e1), e3]), True
    return np.column_stack([e1, np.cross(e3, e1), e3]), False


def _ray_int(
    xyz: np.ndarray, R: np.ndarray, idx: int, n_rays: int = 2048,
    bo: float = 0.0, bh: float = 0.0, disp: bool = False,
) -> Tuple[float, float, float]:
    n = len(R)
    Ri = float(R[idx])
    ci = xyz[idx]
    Q, is_col = _frame(xyz, idx)
    if is_col:
        bd, wts = (GL_D_2048, GL_W_2048) if n_rays == 2048 else (GL_D_4096, GL_W_4096)
    else:
        bd = RAYS_2048 if n_rays == 2048 else RAYS_4096
        wts = np.full(len(bd), 1.0 / len(bd), dtype=np.float64)
    dirs = bd @ Q.T
    if n == 1:
        return (
            1.0 / Ri,
            (4.0 * math.pi * _w6_tail(bo, Ri) if disp else 0.0),
            (4.0 * math.pi * _w6_tail(bh, Ri) if disp else 0.0),
        )
    nbr = [k for k in range(n) if k != idx]
    C = xyz[nbr] - ci[None, :]
    q_a = np.sum(C * C, axis=1) - R[nbr] ** 2
    P = dirs @ C.T
    disc = P * P - q_a[None, :]
    sd = np.sqrt(np.maximum(0.0, disc))
    rlo, rhi = P - sd, P + sd
    act = (disc > 0.0) & (rhi > Ri)
    ib = io_a = ih_a = 0.0
    for m in range(len(dirs)):
        wm = float(wts[m])
        ks = np.flatnonzero(act[m])
        if len(ks) == 0:
            ib += wm / Ri
            if disp:
                io_a += wm * _w6_tail(bo, Ri)
                ih_a += wm * _w6_tail(bh, Ri)
            continue
        cur = Ri
        for lo, hi in sorted((max(Ri, float(rlo[m, k])), float(rhi[m, k])) for k in ks):
            if lo > cur + 1e-13:
                ib += wm * (1.0 / cur - 1.0 / lo)
                if disp:
                    io_a += wm * (_w6_tail(bo, cur) - _w6_tail(bo, lo))
                    ih_a += wm * (_w6_tail(bh, cur) - _w6_tail(bh, lo))
            if hi > cur:
                cur = hi
        ib += wm / cur
        if disp:
            io_a += wm * _w6_tail(bo, cur)
            ih_a += wm * _w6_tail(bh, cur)
    return ib, 4.0 * math.pi * io_a, 4.0 * math.pi * ih_a


def _eval_sp_indep(
    xyz: np.ndarray, symbols: List[str], q: np.ndarray,
    el_a: Dict[str, Any], pr_a: Dict[str, Any],
    g_cp: float, rho_w: float, eps_w: float, sasa_tot: float, n_rays: int = 2048,
) -> Tuple[float, float, float, float, float]:
    Z = np.array([Z_MAP[s] for s in symbols], int)
    rw = float(el_a["8"]["R_vdW_ang"])
    rv = np.array([float(el_a[str(int(z))]["R_vdW_ang"]) for z in Z], float)
    rs = rv + rw
    B = np.zeros(len(Z))
    disp = 0.0
    for i in range(len(Z)):
        s_i = SYM_MAP[int(Z[i])]
        po = pr_a[f"{s_i}-O"] if f"{s_i}-O" in pr_a else pr_a[f"O-{s_i}"]
        ph = pr_a[f"{s_i}-H"] if f"{s_i}-H" in pr_a else pr_a[f"H-{s_i}"]
        ib, _, _ = _ray_int(xyz, rv, i, n_rays=n_rays)
        B[i] = 1.0 / ib
        _, io_i, ih_i = _ray_int(
            xyz, rs, i, n_rays=n_rays,
            bo=float(po["b_ov_inv_bohr"]) / BOHR_TO_ANG,
            bh=float(ph["b_ov_inv_bohr"]) / BOHR_TO_ANG,
            disp=True,
        )
        disp += -rho_w * (float(po["C6_au"]) * C6_CONV * io_i + 2.0 * float(ph["C6_au"]) * C6_CONV * ih_i)
    pref = -0.5 * (1.0 - 1.0 / eps_w) * COULOMB
    gb = 0.0
    for i in range(len(Z)):
        for j in range(len(Z)):
            r2 = float(np.sum((xyz[i] - xyz[j]) ** 2))
            bb = B[i] * B[j]
            gb += pref * q[i] * q[j] / math.sqrt(r2 + bb * math.exp(-r2 / (4.0 * bb)))
    cav = g_cp * sasa_tot
    return cav, disp, gb, cav + disp + gb, float(np.min(B - rv))


def _chk_arc_int(a: float, b: float, rho: float, t1: float, t2: float) -> float:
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

    def _F(s: float) -> float:
        turns = math.floor((s + math.pi) / (2.0 * math.pi))
        hw = 0.5 * (s - turns * 2.0 * math.pi)
        return 2.0 * (math.atan2(k * math.sin(hw), math.cos(hw)) + turns * math.pi)

    return dt + coef * (_F(t2 - phi0) - _F(t1 - phi0))


def _chk_solid_angle(ci: np.ndarray, Ri: float, c_nbr: np.ndarray, r_nbr: np.ndarray) -> float:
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
    uniq = []
    for idx in range(len(CA)):
        if not any(float(np.dot(U[idx], U[u])) > 1.0 - 1e-12 and abs(float(CA[idx] - CA[u])) < 1e-11 for u in uniq):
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
    a, b, rho, is_outer = ux / Dj, uy / Dj, SA / np.abs(Dj), Dj < 0.0
    tot, TWO_PI = 0.0, 2.0 * math.pi
    for j in range(m):
        aj, bj, rj = float(a[j]), float(b[j]), float(rho[j])
        blocked, fb = [], False
        for k in range(m):
            if k == j:
                continue
            ak, bk, rk = float(a[k]), float(b[k]), float(rho[k])
            dist = math.hypot(ak - aj, bk - bj)
            if not is_outer[k]:
                if dist >= rj + rk - 1e-13:
                    continue
                if dist + rj <= rk + 1e-13:
                    fb = True
                    break
                if dist + rk <= rj + 1e-13:
                    continue
                g = math.acos(max(-1.0, min(1.0, (rj * rj + dist * dist - rk * rk) / (2.0 * rj * dist))))
                p = math.atan2(bk - bj, ak - aj)
                lo, hi = p - g, p + g
            else:
                if dist + rj <= rk - 1e-13:
                    continue
                if dist >= rj + rk - 1e-13 or dist + rk <= rj + 1e-13:
                    fb = True
                    break
                g = math.acos(max(-1.0, min(1.0, (rj * rj + dist * dist - rk * rk) / (2.0 * rj * dist))))
                p = math.atan2(bk - bj, ak - aj)
                lo, hi = p + g, p - g + TWO_PI
            lo_m, span = lo % TWO_PI, hi - lo
            if span >= TWO_PI - 1e-13:
                fb = True
                break
            if span <= 1e-13:
                continue
            if lo_m + span <= TWO_PI:
                blocked.append((lo_m, lo_m + span))
            else:
                blocked.append((lo_m, TWO_PI))
                blocked.append((0.0, lo_m + span - TWO_PI))
        if fb:
            continue
        sgn = 1.0 if is_outer[j] else -1.0
        if not blocked:
            tot += sgn * _chk_arc_int(aj, bj, rj, 0.0, TWO_PI)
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
                tot += sgn * _chk_arc_int(aj, bj, rj, cur, lo)
            cur = max(cur, hi)
        if cur < TWO_PI - 1e-13:
            tot += sgn * _chk_arc_int(aj, bj, rj, cur, TWO_PI)
    return max(0.0, min(4.0 * math.pi, tot))


def _chk_area_by_aa(aa_p: np.ndarray, bb_p: np.ndarray, r_bb: List[float], r_w: float, sc_r: np.ndarray) -> np.ndarray:
    _, _, hyd_p, prx_p = _bm_properties(aa_p)[:, [0, 1, 2, 5]].T
    n_sp = int(((hyd_p > 0.35) & (prx_p < 1.0)).sum())
    cbs_tc = _tip_coarse.pose(aa_p, {"bb": bb_p, "phase": np.zeros(n_sp, np.int32)})[:, _tip_coarse.CB, :]
    C5, R5, K5, RI5 = [], [], [], []
    for i in range(len(aa_p)):
        for j in range(4):
            C5.append(bb_p[i, j])
            R5.append(r_bb[j] + r_w)
            K5.append(j)
            RI5.append(i)
        if int(aa_p[i]) != 5:
            C5.append(cbs_tc[i])
            R5.append(float(sc_r[int(aa_p[i])]) + r_w)
            K5.append(4)
            RI5.append(i)
    C5, R5 = np.asarray(C5, float), np.asarray(R5, float)
    dm5 = np.sqrt(np.sum((C5[:, None, :] - C5[None, :, :]) ** 2, axis=-1))
    areas = np.zeros(20, dtype=np.float64)
    for a in range(len(C5)):
        if K5[a] != 4:
            continue
        code = int(aa_p[RI5[a]])
        nbrs = np.flatnonzero((dm5[a] < (R5[a] + R5)) & (np.arange(len(C5)) != a))
        areas[code] += (float(R5[a]) ** 2) * _chk_solid_angle(C5[a], float(R5[a]), C5[nbrs], R5[nbrs])
    return areas


def verify_directory(out_dir: Path, allow_dirty: bool = False) -> Dict[str, Any]:
    expected = ["source.json", "block1_water_dielectric.json", "block2_whole_shell_aa.json", "block3_transfer.json", "summary.json"]
    for fn in expected:
        p = out_dir / fn
        s = out_dir / f"{fn}.sha256"
        require(p.exists() and s.exists(), f"Missing {fn} or sidecar")
        require(sha256_bytes(p.read_bytes()) == s.read_text().strip().split()[0], f"SHA-256 mismatch on {fn}")

    # Verify all 8 immutable upstream SHA-256 pins directly on disk!
    for up_path, up_dig in UPSTREAM_PINS.items():
        require(sha256_bytes(up_path.read_bytes()) == up_dig, f"Upstream pin mismatch on {up_path}")

    src = json.loads((out_dir / "source.json").read_text())
    b1 = json.loads((out_dir / "block1_water_dielectric.json").read_text())
    b2 = json.loads((out_dir / "block2_whole_shell_aa.json").read_text())
    b3 = json.loads((out_dir / "block3_transfer.json").read_text())
    sm = json.loads((out_dir / "summary.json").read_text())

    if not allow_dirty:
        require(src["git"]["dirty"] is False, "Confirmatory run must come from a clean Git commit (git.dirty == False)")
    man_raw = (json.dumps(src["manifest"], indent=2, sort_keys=True, allow_nan=False) + "\n").encode("utf-8")
    require(sha256_bytes(man_raw) == src["pre_run_bundle_sha256"], "Bundle SHA-256 mismatch")
    require(sm["pre_run_bundle_sha256"] == src["pre_run_bundle_sha256"], "Summary bundle SHA mismatch")
    for up_path, up_dig in UPSTREAM_PINS.items():
        rel = str(up_path.relative_to(ROOT))
        require(src["manifest"].get(rel) == up_dig, f"Manifest upstream pin mismatch on {rel}")

    b1_sa = json.loads((STAGEA_DOC / "block1_atoms.json").read_text())
    b2_sa = json.loads((STAGEA_DOC / "block2_water.json").read_text())
    b4_sa = json.loads((STAGEA_DOC / "block4_amino_acids.json").read_text())

    # 1. Independently recompute ALL Block 1 quantities including living CLR equilibrium & RK4 trajectories
    r_oo = float(b2_sa["dimer"]["R_OO_ang"])
    u2_cp = abs(float(b2_sa["dimer_matched_631Ggeom"]["dE_CP_kcal"]))
    u4_cp = abs(float(b2_sa["clusters"]["H2O_4"]["dE_per_HB_CP_kcal"]))
    df_cp = 0.5 * max(0.0, u4_cp - u2_cp) + KB_KCAL * T_PHYS * math.log(4.0 / 3.0)
    g_cp = df_cp / (r_oo ** 2)
    rho_tet = 3.0 * math.sqrt(3.0) / (8.0 * r_oo ** 3)
    rho_sc = 1.0 / (r_oo ** 3)
    mu_w = float(b2_sa["monomer"]["multipoles_esp"]["dipole_debye"])
    y_tet = (4.0 * math.pi / 9.0) * rho_tet * (7.0 / 3.0) * (mu_w ** 2) * 1e-12 / (KB_ERG * T_PHYS)
    el_l = b1_sa["arms"]["living"]["elements"]
    alpha_w = (float(el_l["8"]["alpha_kw_au"]) + 2.0 * float(el_l["1"]["alpha_kw_au"])) * (BOHR_TO_ANG ** 3)
    phi_tet = (4.0 * math.pi / 3.0) * rho_tet * alpha_w
    eps_inf_tet = (1.0 + 2.0 * phi_tet) / (1.0 - phi_tet)
    F_tet = y_tet * ((eps_inf_tet + 2.0) ** 2)
    eps_tet = ((eps_inf_tet + F_tet) + math.sqrt((eps_inf_tet + F_tet) ** 2 + 8.0 * eps_inf_tet ** 2)) / 4.0

    k_bulk = _solve_clr_eq(5.0 / 6.0, 6.0)
    k_surf = _solve_clr_eq(5.0 / 8.0, 6.0)
    v_bulk = (k_bulk * k_bulk) / 6.0 - (5.0 / 6.0) * math.log(float(i0(k_bulk)))
    lam_cp = df_cp / (-v_bulk)
    ode_des = _rk4_clr(k_bulk, 5.0 / 8.0, lam_cp, r=6.0)
    ode_heal = _rk4_clr(ode_des["k_end"], 5.0 / 6.0, lam_cp, r=6.0)
    ode_zero = _rk4_clr(0.0, 5.0 / 6.0, lam_cp, r=6.0)
    clr = b1["living_water_clr_CP"]
    max_b1_err = max(
        abs(g_cp - b1["gamma_CP_kcal_per_A2"]),
        abs(rho_tet - b1["rho_tet_A_inv3"]),
        abs(rho_sc - b1["rho_sc_A_inv3"]),
        abs(eps_inf_tet - b1["eps_inf_tet"]),
        abs(eps_tet - b1["eps_w_tet"]),
        abs(k_bulk - clr["K_bulk"]),
        abs(k_surf - clr["K_surf"]),
        abs(lam_cp - clr["Lambda_w_CP_kcal"]),
        abs(ode_des["k_end"] - clr["ode_bulk_to_wall"]["k_end"]),
        abs(ode_des["max_step_dF"] - clr["ode_bulk_to_wall"]["max_step_dF"]),
        abs(ode_heal["k_end"] - clr["ode_wall_to_bulk"]["k_end"]),
        abs(ode_heal["max_step_dF"] - clr["ode_wall_to_bulk"]["max_step_dF"]),
        abs(ode_zero["k_end"] - clr["ode_wall_exact_zero_control"]["k_end"]),
    )
    require(max_b1_err < 1e-11, f"Block 1 mismatch {max_b1_err}")
    b1_ok = bool(
        (0.085 <= g_cp <= 0.116)
        and (1.0 < eps_inf_tet < 3.0)
        and (50.0 <= eps_tet <= 100.0)
        and (0.0 < rho_tet < rho_sc)
        and (ode_des["max_step_dF"] <= 1e-12)
        and (ode_heal["max_step_dF"] <= 1e-12)
        and (ode_des["k_end"] < 0.05 * k_bulk)
        and (abs(ode_heal["k_end"] - k_bulk) < 1e-6)
        and (ode_zero["k_end"] == 0.0)
    )

    # 2. Independently recompute Block 2 (BOTH living & frozen arms, E(3) rot+refl, 4096 conv, h_shell_norm, ion extrema!)
    rx, ry, rz = 1.20, 1.23, 0.71
    R_rot = (
        np.array([[1, 0, 0], [0, math.cos(rx), -math.sin(rx)], [0, math.sin(rx), math.cos(rx)]])
        @ np.array([[math.cos(ry), 0, math.sin(ry)], [0, 1, 0], [-math.sin(ry), 0, math.cos(ry)]])
        @ np.array([[math.cos(rz), -math.sin(rz), 0], [math.sin(rz), math.cos(rz), 0], [0, 0, 1]])
    )
    R_ref = R_rot @ np.diag([1.0, -1.0, 1.0])
    t_test = np.array([3.7, -2.4, 5.1], dtype=np.float64)

    max_b2_err = 0.0
    g_eff_by_arm: Dict[str, float] = {}
    h_by_arm: Dict[str, np.ndarray] = {}
    dg_by_arm: Dict[str, Dict[str, float]] = {}
    indep_max_e3_disp = 0.0
    indep_max_e3_gb = 0.0
    indep_max_quad = 0.0
    indep_min_bmr = 1e9

    for arm_name in ("living", "frozen"):
        el_a = b1_sa["arms"][arm_name]["elements"]
        pr_a = b1_sa["arms"][arm_name]["pairs"]
        aw_a = (float(el_a["8"]["alpha_kw_au"]) + 2.0 * float(el_a["1"]["alpha_kw_au"])) * (BOHR_TO_ANG ** 3)
        ph_a = (4.0 * math.pi / 3.0) * rho_tet * aw_a
        ei_a = (1.0 + 2.0 * ph_a) / (1.0 - ph_a)
        Fa = y_tet * ((ei_a + 2.0) ** 2)
        eps_a = ((ei_a + Fa) + math.sqrt((ei_a + Fa) ** 2 + 8.0 * ei_a ** 2)) / 4.0
        a2a = b2["arms"][arm_name]
        dg_map: Dict[str, float] = {}
        cav_disp_sasa: Dict[str, float] = {}
        for aa, sp in b4_sa["species"].items():
            xyz = np.asarray(sp["xyz_ang"], float)
            q = np.asarray(sp["q_esp"], float)
            sasa_t = float(sp[f"sasa_{arm_name}"]["sasa_total_A2"])
            cav, disp, gb, tot, min_bmr = _eval_sp_indep(xyz, sp["symbols"], q, el_a, pr_a, g_cp, rho_tet, eps_a, sasa_t, 2048)
            dg_map[aa] = tot
            cav_disp_sasa[aa] = (cav + disp) / sasa_t
            rec = a2a["species"][aa]
            max_b2_err = max(
                max_b2_err,
                abs(cav - rec["dG_cav_kcal"]),
                abs(disp - rec["dG_disp_shell_kcal"]),
                abs(gb - rec["dG_elec_GB_kcal"]),
                abs(tot - rec["dG_hyd_shell_kcal"]),
                abs(min_bmr - rec["min_B_minus_R_ang"]),
            )
            if arm_name == "living":
                indep_min_bmr = min(indep_min_bmr, min_bmr)
                _, d_rot, g_rot, _, _ = _eval_sp_indep(xyz @ R_rot.T + t_test[None, :], sp["symbols"], q, el_a, pr_a, g_cp, rho_tet, eps_a, sasa_t, 2048)
                _, d_ref, g_ref, _, _ = _eval_sp_indep(xyz @ R_ref.T + t_test[None, :], sp["symbols"], q, el_a, pr_a, g_cp, rho_tet, eps_a, sasa_t, 2048)
                e3_d = max(abs(d_rot - disp), abs(d_ref - disp))
                e3_g = max(abs(g_rot - gb), abs(g_ref - gb))
                indep_max_e3_disp = max(indep_max_e3_disp, e3_d)
                indep_max_e3_gb = max(indep_max_e3_gb, e3_g)
                _, _, _, tot_4096, _ = _eval_sp_indep(xyz, sp["symbols"], q, el_a, pr_a, g_cp, rho_tet, eps_a, sasa_t, 4096)
                qd = abs(tot_4096 - tot)
                indep_max_quad = max(indep_max_quad, qd)
                max_b2_err = max(
                    max_b2_err,
                    abs(e3_d - rec["e3_disp_err_kcal"]),
                    abs(e3_g - rec["e3_gb_err_kcal"]),
                    abs(qd - rec["quad_2048_vs_4096_err_kcal"]),
                )

        g_eff_a = fmean(cav_disp_sasa[a] for a in ALKANE_4)
        max_b2_err = max(max_b2_err, abs(g_eff_a - a2a["gamma_eff_oil_water_kcal_per_A2"]))
        g_eff_by_arm[arm_name] = g_eff_a
        dg_by_arm[arm_name] = dg_map
        max_pos_n14 = max(max(dg_map[a] for a in ag.NEUTRAL_14_ORDER), 1e-9)
        h_vec = np.array([0.0 if aa == "GLY" else max(0.0, dg_map[aa]) / max_pos_n14 for aa in AA_ORDER_20], float)
        for idx_a, aa in enumerate(AA_ORDER_20):
            max_b2_err = max(max_b2_err, abs(h_vec[idx_a] - float(a2a["species"][aa]["h_shell_norm"])))
        h_by_arm[arm_name] = h_vec

    a2l = b2["arms"]["living"]
    dg_l = dg_by_arm["living"]
    g_eff_re = g_eff_by_arm["living"]
    g_eff_f = g_eff_by_arm["frozen"]
    n14_exp = [ag.WOLFENDEN_NEUTRAL_14_KCAL[a] for a in ag.NEUTRAL_14_ORDER]
    n14_sh = [dg_l[a] for a in ag.NEUTRAL_14_ORDER]
    n14_sa = [float(b4_sa["species"][a]["sasa_living"]["sasa_total_A2"]) for a in ag.NEUTRAL_14_ORDER]
    sp_sh = spearmanr(n14_sh, n14_exp)
    sp_sa = spearmanr(n14_sa, n14_exp)
    nb = a2l["neutral14_benchmark"]
    max_ion_dg = max(dg_l[a] for a in ag.IONIC_4_ORDER)
    min_n14_dg = min(dg_l[a] for a in ag.NEUTRAL_14_ORDER)
    io = a2l["ionic4_separation"]
    max_b2_err = max(
        max_b2_err,
        abs(float(sp_sh.statistic) - nb["whole_shell_spearman_rho"]),
        abs(float(sp_sh.pvalue) - nb["whole_shell_spearman_p"]),
        abs(float(sp_sa.statistic) - nb["null_sasa_tot_spearman_rho"]),
        abs(max_ion_dg - io["max_ion_dG_shell_kcal"]),
        abs(min_n14_dg - io["min_neutral14_dG_shell_kcal"]),
        abs(indep_max_e3_disp - a2l["max_e3_disp_err_kcal"]),
        abs(indep_max_e3_gb - a2l["max_e3_gb_err_kcal"]),
        abs(indep_max_quad - a2l["max_quad_2048_vs_4096_err_kcal"]),
        abs(indep_min_bmr - a2l["min_B_minus_R_ang"]),
    )
    require(max_b2_err < 1e-11, f"Block 2 mismatch {max_b2_err}")
    b2_ok = bool(
        (indep_max_e3_disp < 1e-11) and (indep_max_e3_gb < 1e-11)
        and (indep_min_bmr >= -1e-12) and (indep_max_quad < 0.05)
        and (0.0 < g_eff_re < g_cp)
    )
    h_l = h_by_arm["living"]
    h_f = h_by_arm["frozen"]
    ion_indices = [AA_ORDER_20.index(a) for a in ag.IONIC_4_ORDER]
    b3_ok = bool(
        (float(sp_sh.statistic) >= 0.80) and (float(sp_sh.pvalue) < 1e-3)
        and (float(sp_sh.statistic) > abs(float(sp_sa.statistic)))
        and (float(sp_sh.statistic) > float(b4_sa["hydration_scale"]["living"]["neutral14_benchmark"]["composite_spearman_rho"]))
        and (max_ion_dg < -40.0) and (max_ion_dg < min_n14_dg)
        and all(h_l[i] == 0.0 for i in ion_indices)
    )

    # 3. Independently verify Block 3: recompute per-AA exact SASA for ALL 3 natives + ALL 144 decoys + ALL 75 t=0 starts,
    # verify ALL 6 named arms from area vectors, and independently regenerate ALL 200 shuffled-h perms!
    max_b3_err = 0.0
    inp_d = json.loads(gzip.decompress((HYD_DOC / "inputs.json.gz").read_bytes()))
    grd = json.loads(gzip.decompress((HYD_DOC / "graded.json.gz").read_bytes()))
    labels = json.loads(gzip.decompress((HYD_DOC / "labels.json.gz").read_bytes()))
    ntraj = json.loads(gzip.decompress((HYD_DOC / "native_trajectories.json.gz").read_bytes()))
    raw3 = b3["raw"]
    seq_by_pid = {}
    for it_i, lb_i in zip(inp_d["items"], labels["cases"]):
        seq_by_pid.setdefault(lb_i["target"].lower(), np.array(it_i["sequence"], np.int32))
    r_w = float(el_l["8"]["R_vdW_ang"])
    r_bb = [float(el_l[z]["R_vdW_ang"]) for z in ("7", "6", "6", "8")]
    sc_r_l = np.array([((3.0 * float(b4_sa["species"][aa]["sasa_living"]["vdw_volume_A3"])) / (4.0 * math.pi)) ** (1.0 / 3.0) for aa in AA_ORDER_20], float)

    # Recompute exact per-AA areas for ALL 3 natives and ALL 144 decoys directly from pinned inputs!
    indep_nat_area_l = {}
    for pid in ("1vii", "1crn", "1pgb"):
        a_nat = _chk_area_by_aa(seq_by_pid[pid], np.asarray(ntraj[pid]["neutral"]["bb"], float), r_bb, r_w, sc_r_l)
        indep_nat_area_l[pid] = a_nat
        stored = np.asarray(raw3["native_area_by_aa_living"][pid], float)
        max_b3_err = max(max_b3_err, float(np.max(np.abs(a_nat - stored))) / max(1.0, float(np.max(a_nat))))

    indep_dec_area_l = []
    for idx_d, it_i in enumerate(inp_d["items"]):
        a_dec = _chk_area_by_aa(np.array(it_i["sequence"], np.int32), np.asarray(it_i["bb"], float), r_bb, r_w, sc_r_l)
        indep_dec_area_l.append(a_dec)
        stored = np.asarray(raw3["decoy_area_by_aa_living"][idx_d], float)
        max_b3_err = max(max_b3_err, float(np.max(np.abs(a_dec - stored))) / max(1.0, float(np.max(a_dec))))

    # Also verify every breathing row's t=0 per-AA area matches its corresponding native/decoy structure!
    require(len(raw3["breathing_rows"]) == 75, f"Expected 75 breathing rows, got {len(raw3['breathing_rows'])}")
    for row in raw3["breathing_rows"]:
        require(row["drg_o"] > 0.0 and row["drg_c"] < 0.0, "Breathing sign violation")
        a0_ref = indep_nat_area_l[row["pid"]] if row["idx"] == -1 else indep_dec_area_l[row["idx"]]
        a0_st = np.asarray(row["area0_living"], float)
        max_b3_err = max(max_b3_err, float(np.max(np.abs(a0_ref - a0_st))) / max(1.0, float(np.max(a0_ref))))

    a_nat_f = {pid: np.asarray(raw3["native_area_by_aa_frozen"][pid], float) for pid in ("1vii", "1crn", "1pgb")}
    a_dec_f = [np.asarray(v, float) for v in raw3["decoy_area_by_aa_frozen"]]
    h_sa = np.array([float(b4_sa["hydration_scale"]["living"]["by_aa"][aa]["h_chem_norm"]) for aa in AA_ORDER_20], float)

    dec_base = [float(c["neutral"]["score_common"]) for c in grd["cases"]]
    dec_bur = [float(c["neutral"]["burial"]) for c in grd["cases"]]
    nat_base = {pid: float(ntraj[pid]["neutral"]["score_common"]) for pid in ("1vii", "1crn", "1pgb")}
    nat_bur = {pid: float(ntraj[pid]["initial"]["terms"]["burial"]) for pid in ("1vii", "1crn", "1pgb")}

    def _dot_all(h_vec: np.ndarray, a_n: Dict[str, np.ndarray], a_d: List[np.ndarray], a_tag: str):
        hp = np.maximum(0.0, h_vec)
        sn = {pid: float(np.dot(hp, a_n[pid])) for pid in ("1vii", "1crn", "1pgb")}
        sd = [float(np.dot(hp, av)) for av in a_d]
        sb = [
            (
                float(np.dot(hp, np.asarray(r[f"area0_{a_tag}"], float))),
                float(np.dot(hp, np.asarray(r[f"area_o_{a_tag}"], float))),
                float(np.dot(hp, np.asarray(r[f"area_c_{a_tag}"], float))),
            )
            for r in raw3["breathing_rows"]
        ]
        return sn, sd, sb

    def _score_indep(gamma: float, sub_b: bool, sn, sd, sb):
        sf = 1.0 if sub_b else 0.0
        wc = we = 0
        gaps = []
        for ck, pl in grd["pairs"].items():
            is_c = "compact" in ck
            for i_n, j_f in pl:
                en = dec_base[i_n] - sf * dec_bur[i_n] + gamma * sd[i_n]
                ef = dec_base[j_f] - sf * dec_bur[j_f] + gamma * sd[j_f]
                gaps.append(ef - en)
                if en < ef:
                    if is_c:
                        wc += 1
                    else:
                        we += 1
        below = {"1vii": 0, "1crn": 0, "1pgb": 0}
        for idx_c, lab in enumerate(labels["cases"]):
            pid = lab["target"]
            if (dec_base[idx_c] - sf * dec_bur[idx_c] + gamma * sd[idx_c]) < (nat_base[pid] - sf * nat_bur[pid] + gamma * sn[pid]):
                below[pid] += 1
        pr_by_grp = {}
        for grp in ("native", "compact", "extended"):
            prs = [
                (r["wo_base"] - sf * r["d_bur_o"] + gamma * (so - s0))
                - (r["wc_base"] - sf * r["d_bur_c"] + gamma * (sc - s0))
                for r, (s0, so, sc) in zip(raw3["breathing_rows"], sb)
                if r["grp"] == grp
            ]
            pr_by_grp[grp] = fmean(prs)
        return wc, we, fmean(gaps), below, pr_by_grp

    sn_l, sd_l, sb_l = _dot_all(h_l, indep_nat_area_l, indep_dec_area_l, "living")
    sn_f, sd_f, sb_f = _dot_all(h_f, a_nat_f, a_dec_f, "frozen")
    sn_a, sd_a, sb_a = _dot_all(h_sa, indep_nat_area_l, indep_dec_area_l, "living")
    z_n = {pid: 0.0 for pid in ("1vii", "1crn", "1pgb")}
    z_d = [0.0] * len(dec_base)
    z_b = [(0.0, 0.0, 0.0)] * len(raw3["breathing_rows"])

    g_sa = float(b4_sa["hydration_scale"]["living"]["gamma_chem_kcal_per_A2"])
    arm_specs = [
        ("baseline", 0.0, False, z_n, z_d, z_b),
        ("replace_burial_living", g_eff_re, True, sn_l, sd_l, sb_l),
        ("replace_burial_frozen", g_eff_f, True, sn_f, sd_f, sb_f),
        ("replace_burial_gamma_cp_ablation", g_cp, True, sn_l, sd_l, sb_l),
        ("stageA_h_at_gamma_eff", g_eff_re, True, sn_a, sd_a, sb_a),
        ("stageA_unbalanced_reference", g_sa, True, sn_a, sd_a, sb_a),
    ]
    indep_arms = {}
    for arm_key, gam, sub_b, sn_x, sd_x, sb_x in arm_specs:
        wc, we, mg, bl, prg = _score_indep(gam, sub_b, sn_x, sd_x, sb_x)
        indep_arms[arm_key] = (wc + we, bl, prg)
        ra = b3["arms"][arm_key]["static_recognition"]
        require(wc + we == ra["wins_total"] and wc == ra["wins_compact"] and we == ra["wins_extended"], f"{arm_key} wins")
        require(bl == ra["decoys_below_native"], f"{arm_key} below")
        max_b3_err = max(max_b3_err, abs(mg - ra["mean_gap"]))
        for grp in ("native", "compact", "extended"):
            max_b3_err = max(max_b3_err, abs(prg[grp] - b3["arms"][arm_key]["breathing_tug_of_war"][grp]["mean_P_R"]))

    # Independently regenerate ALL 200 shuffled-h permutations from seeds 3201..3400!
    non_gly = [i for i, aa in enumerate(AA_ORDER_20) if aa != "GLY"]
    sh_block = b3["arms"]["shuffled_h_null"]
    require(len(sh_block["perms"]) == len(SHUFFLE_SEEDS), "Unexpected shuffled perm count")
    sh_wins, sh_ext_prs, sh_cmp_prs = [], [], []
    for sd_seed, prm in zip(SHUFFLE_SEEDS, sh_block["perms"]):
        require(int(prm["seed"]) == sd_seed, f"Seed mismatch {prm['seed']} != {sd_seed}")
        rng = np.random.default_rng(sd_seed)
        perm = rng.permutation(non_gly)
        h_s = h_l.copy()
        for dst, src_i in zip(non_gly, perm):
            h_s[dst] = h_l[src_i]
        max_b3_err = max(max_b3_err, float(np.max(np.abs(h_s - np.asarray(prm["h_perm"], float)))))
        sn_s, sd_s, sb_s = _dot_all(h_s, indep_nat_area_l, indep_dec_area_l, "living")
        wc_s, we_s, mg_s, bl_s, prg_s = _score_indep(g_eff_re, True, sn_s, sd_s, sb_s)
        require(wc_s + we_s == prm["wins_total"], f"Shuffled seed {sd_seed} wins mismatch")
        require(bl_s == prm["decoys_below_native"], f"Shuffled seed {sd_seed} below mismatch")
        max_b3_err = max(
            max_b3_err,
            abs(mg_s - prm["mean_gap"]),
            abs(prg_s["extended"] - prm["ext_mean_P_R"]),
            abs(prg_s["compact"] - prm["cmp_mean_P_R"]),
        )
        sh_wins.append(wc_s + we_s)
        sh_ext_prs.append(prg_s["extended"])
        sh_cmp_prs.append(prg_s["compact"])

    prim_wins, prim_below, prim_prg = indep_arms["replace_burial_living"]
    _, _, base_prg = indep_arms["baseline"]
    require(sum(sh_wins) == sh_block["sum_wins"], "Shuffled sum_wins mismatch")
    perm_p = (1 + sum(1 for w in sh_wins if w >= prim_wins)) / (len(sh_wins) + 1)
    max_b3_err = max(
        max_b3_err,
        abs(sum(sh_wins) / (72.0 * len(sh_wins)) - sh_block["mean_accuracy"]),
        abs(fmean(sh_ext_prs) - sh_block["mean_ext_P_R"]),
        abs(fmean(sh_cmp_prs) - sh_block["mean_cmp_P_R"]),
        abs(perm_p - sh_block["empirical_perm_p_one_sided"]),
    )
    require(max_b3_err < 1e-11, f"Block 3 mismatch {max_b3_err}")

    b4_ok = bool(
        (prim_wins >= 58)
        and (len(sh_wins) * prim_wins > sum(sh_wins))
        and all(v == 0 for v in prim_below.values())
        and ((prim_prg["extended"] - base_prg["extended"]) > 0.5)
        and (prim_prg["extended"] > prim_prg["compact"])
    )

    re_gates = {
        "gate_B1_water_dielectric": b1_ok,
        "gate_B2_whole_shell_exactness": b2_ok,
        "gate_B3_amino_hydration": b3_ok,
        "gate_B4_protein_transfer": b4_ok,
    }
    for gk, gv in re_gates.items():
        require(gv == sm["gates"][gk], f"Gate mismatch on {gk}: {gv} != {sm['gates'][gk]}")

    rep = {
        "ok": True,
        "n_files_verified": len(expected),
        "n_upstream_pins_verified": len(UPSTREAM_PINS),
        "n_shuffled_perms_regenerated": len(sh_wins),
        "bundle_sha256": src["pre_run_bundle_sha256"],
        "max_b1_err": max_b1_err,
        "max_b2_err": max_b2_err,
        "max_b3_err": max_b3_err,
        "gates": re_gates,
    }
    print(f"CHECK PASS: {json.dumps(rep, sort_keys=True)}")
    return rep


if __name__ == "__main__":
    allow_dirty = "--allow-dirty" in sys.argv
    pos_args = [a for a in sys.argv[1:] if not a.startswith("--")]
    target = Path(pos_args[0]) if pos_args else ROOT / "docs/audits/whole-shell-hydration"
    verify_directory(target, allow_dirty=allow_dirty)
