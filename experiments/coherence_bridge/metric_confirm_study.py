"""CB-006B: Clean Pillar I & II Confirmation Pass with Tidal-Free Compact Cavity Clocks.

Imports CB-006's exact unchanged C99 engine (`metric_engine.py`), Lean 4 formal proofs
(`SpatialMetric.lean`), 3D XY calibration & static U_CLR validator (`metric_calib.py`),
and flying/freefall/Yukawa-ruler routines (`metric_controls.py`), executing on strictly
disjoint fresh Philox stages (`21, 22, 25, 26`; rehearsal `111, 112, 115, 116`) inside
namespace `0xCB06`.

Changes ONLY the H6 cavity-clock confinement apparatus from the leaky shell defect
`(0, 9)/(9, 18)` at `y = +4` (which produced an R = 0.9997 finite-cavity tidal-gradient
bias in `lapse` in CB-006) to a tightly localized matched-barrier cavity
`(0.5, 60.0)/(9.5, 69.0)` (`99.83%` center-site weight, constant `+9.0` rung shift ->
bit-exact identical eigenvector) at `y = +3` vs `+16`, plus an explicit C99 time-domain
zero-tidal uniform-shift clock control inside G6. Keeps ALL H1-H7 scoring thresholds
and G1/G2/G3/G5/G6 gate thresholds identical to CB-006.
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import ctypes
from hashlib import sha256
import json
import math
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import time
from typing import Any

import mpmath
import numpy as np
import scipy
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import eigsh

from extract_slab import PIN
from metric_calib import (
    L_BOX,
    N_BLOCKS,
    T_FAR,
    T_HI,
    T_LO,
    T_NEAR,
    calibrate_all_blocks,
    validate_uclr_weak_static_source,
)
from metric_controls import (
    AMP_PRIM,
    CLK_FAR_OFFSET_Y,
    DT_FLY,
    H_BOWL,
    N_COMP,
    NX_FLY,
    NY_FLY,
    NZ_FLY,
    PLANES_REL,
    R_CUT,
    RULER_MU_UNIF,
    _extract_osc_frequency,
    build_flat_flying_baselines,
    build_flying_packet,
    build_resting_freefall_packets,
    calibrate_flying_species,
    generate_living_bowl_block,
    make_star_mask,
    run_flying_block,
    run_flying_probe_one,
    run_freefall_block,
    run_physical_ruler_block,
)
from metric_engine import (
    C99_SHA256,
    PHILOX_NAMESPACE,
    check_engine_primitives,
    compile_engine,
    embed_bowl,
    make_philox_key,
)
from metric_ledger import _all_finite
from metric_score import ALPHA, SCOPE_LABELS, _stat_summary, binom_upper_tail, holm_adjust
from thickness_study import encode

HERE = Path(__file__).resolve().parent

# Compact tidal-free matched-barrier cavity clock parameters (exact constant +9.0 shift -> identical eigenvector)
CLK_COMPACT_A_MU = (0.5, 60.0)
CLK_COMPACT_B_MU = (9.5, 69.0)
CLK_COMPACT_OFFSET_Y = 3
CLK_COMPACT_DT = 0.020
CLK_COMPACT_T_END = 60.0
CLK_UNIFORM_EPS = -1.0e-3

LIVE_STAGES = {"calib": 21, "bowl": 22, "ctrl": 25, "static_val": 26}
REHEARSE_STAGES = {"calib": 111, "bowl": 112, "ctrl": 115, "static_val": 116}

BUNDLE = (
    "SpatialMetric.lean",
    "metric_engine.py",
    "metric_calib.py",
    "metric_controls.py",
    "metric_ledger.py",
    "metric_score.py",
    "metric_confirm_study.py",
    "metric_confirm_audit.py",
    "metric_confirm_rehearse.py",
    "cb-006b.md",
    "review-006b.md",
)

H_KEYS = (
    "H1_helicity_partial_gamma",
    "H2_null_dual_bending_and_tangent",
    "H3_flying_massive_wep_and_dual_tangent",
    "H4_opposite_sign_massive_transit_flip",
    "H5_resting_freefall_wep_and_lapse",
    "H6_compact_cavity_clock_split",
    "H7_physical_yukawa_ruler_and_local_c",
)


def bundle() -> str:
    return sha256(b"".join(f.encode() + b"\0" + (HERE / f).read_bytes() + b"\0" for f in BUNDLE)).hexdigest()


def manifest(out: Path) -> str:
    """SHA-256 manifest covering lock, checks, summary, and all raw block JSON/NPZ files."""
    files = (
        ["lock.json", "checks.json", "summary.json"]
        + sorted(p.name for p in out.glob("block-*.json"))
        + sorted(p.name for p in out.glob("block-*.npz"))
    )
    return "".join(sha256((out / f).read_bytes()).hexdigest() + "  " + f + "\n" for f in files)


def build_compact_clock_eigenvector() -> dict[str, Any]:
    """Deterministic fixed-v0 ARPACK eigenvector for tightly confined matched-barrier clocks A & B."""
    M = 11
    mh = M // 2
    n = M ** 3

    def idx(x: int, y: int, z: int) -> int:
        return (x * M + y) * M + z

    A = lil_matrix((n, n), dtype=np.float64)
    muA = np.full((M, M, M), CLK_COMPACT_A_MU[1], dtype=np.float64)
    muA[mh, mh, mh] = CLK_COMPACT_A_MU[0]
    for x in range(M):
        for y in range(M):
            for z in range(M):
                i = idx(x, y, z)
                A[i, i] = 6.0 + muA[x, y, z]
                for dx, dy, dz in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
                    A[i, idx((x + dx) % M, (y + dy) % M, (z + dz) % M)] -= 1.0

    g = np.arange(M, dtype=np.float64) - mh
    v0 = np.exp(-0.25 * (g[:, None, None] ** 2 + g[None, :, None] ** 2 + g[None, None, :] ** 2)).ravel()
    vals, vecs = eigsh(A.tocsr(), k=1, which="SA", tol=1e-13, v0=v0)
    v11 = vecs[:, 0].reshape((M, M, M))
    if v11[mh, mh, mh] < 0.0:
        v11 = -v11
    v11 = np.ascontiguousarray(v11 / np.linalg.norm(v11), dtype=np.float64)

    d_shift = float(CLK_COMPACT_B_MU[0] - CLK_COMPACT_A_MU[0])
    assert abs((CLK_COMPACT_B_MU[1] - CLK_COMPACT_A_MU[1]) - d_shift) < 1e-15
    lamA = float(vals[0])
    lamB = lamA + d_shift
    dx = np.roll(v11, -1, 0) - v11
    dy = np.roll(v11, -1, 1) - v11
    dz = np.roll(v11, -1, 2) - v11
    eb = float(np.sum(dx * dx + dy * dy + dz * dz))
    fA = float(eb / lamA)
    fB = float(eb / lamB)
    exact_split = float((1.0 + fA) / (1.0 + fB))
    return {
        "v11": v11,
        "v11_sha256": sha256(v11.tobytes()).hexdigest(),
        "center_v2_weight": float(v11[mh, mh, mh] ** 2),
        "lamA": lamA,
        "lamB": lamB,
        "wA": float(np.sqrt(lamA)),
        "wB": float(np.sqrt(lamB)),
        "fA": fA,
        "fB": fB,
        "exact_dual_split_ratio": exact_split,
        "dt_w_max": float(CLK_COMPACT_DT * np.sqrt(12.0 + CLK_COMPACT_B_MU[1])),
    }


def _embed_compact_clock(v11: np.ndarray, y_off: int, mu_pair: tuple[float, float]) -> tuple[np.ndarray, np.ndarray]:
    N = N_COMP
    c0 = N // 2
    mh = 5
    cy = (c0 + y_off) % N
    v32 = np.zeros((N, N, N), dtype=np.float64)
    mu2 = np.full((N, N, N), mu_pair[1], dtype=np.float64)
    mu2[c0, cy, c0] = mu_pair[0]
    for dx in range(-mh, mh + 1):
        for dy in range(-mh, mh + 1):
            for dz in range(-mh, mh + 1):
                v32[(c0 + dx) % N, (cy + dy) % N, (c0 + dz) % N] = v11[dx + mh, dy + mh, dz + mh]
    return np.ascontiguousarray(v32), np.ascontiguousarray(mu2)


def run_compact_clocks_block(
    lib: ctypes.CDLL,
    bowl: dict[str, Any],
    clk_meta: dict[str, Any],
) -> dict[str, Any]:
    """Run compact matched-barrier Clocks A & B at y = +3 vs y = +16 in BOTH dual and lapse."""
    N = N_COMP
    c0 = N // 2
    v11 = clk_meta["v11"]
    Kx, Ky, Kz, Ssite = embed_bowl(lib, bowl["K_sc_phys"], bowl["K_eq"], N, N, N, R_CUT)
    n_steps = int(round(CLK_COMPACT_T_END / CLK_COMPACT_DT))
    dp = ctypes.POINTER(ctypes.c_double)

    def _rayleigh(v32: np.ndarray, mu2: np.ndarray, lam: float, is_dual: bool) -> float:
        dx = np.roll(v32, -1, 0) - v32
        dy = np.roll(v32, -1, 1) - v32
        dz = np.roll(v32, -1, 2) - v32
        dL = float(np.sum((Kx - 1.0) * dx * dx + (Ky - 1.0) * dy * dy + (Kz - 1.0) * dz * dz))
        if is_dual:
            return dL / (2.0 * lam) + 0.5 * float(np.sum((Ssite - 1.0) * v32 * v32))
        return (dL + float(np.sum((Ssite - 1.0) * mu2 * v32 * v32))) / (2.0 * lam)

    out: dict[str, Any] = {}
    for tag, is_dual in (("dual", True), ("lapse", False)):
        shifts, ray_shifts = {}, {}
        max_dH, max_Hmod = 0.0, 0.0
        for cname, mpair, lam in (
            ("A", CLK_COMPACT_A_MU, clk_meta["lamA"]),
            ("B", CLK_COMPACT_B_MU, clk_meta["lamB"]),
        ):
            freqs = {}
            for pos, y_off in (("near", CLK_COMPACT_OFFSET_Y), ("far", CLK_FAR_OFFSET_Y)):
                v32, mu2 = _embed_compact_clock(v11, y_off, mpair)
                q0 = np.ascontiguousarray(AMP_PRIM * v32)
                p0 = np.zeros_like(q0)
                Rs = np.ascontiguousarray(mu2 if is_dual else (mu2 * Ssite))
                proj = np.zeros(n_steps + 1, dtype=np.float64)
                H0, He, dr, drm = [ctypes.c_double() for _ in range(4)]
                lib.run_probe_unified(
                    N, N, N, q0.ctypes.data_as(dp), p0.ctypes.data_as(dp),
                    Kx.ctypes.data_as(dp), Ky.ctypes.data_as(dp), Kz.ctypes.data_as(dp),
                    Ssite.ctypes.data_as(dp), Rs.ctypes.data_as(dp),
                    1 if is_dual else 0, 1, 0, 0.0, CLK_COMPACT_DT, n_steps, None, c0,
                    None, None, None, ctypes.byref(H0), ctypes.byref(He), ctypes.byref(dr), ctypes.byref(drm),
                    None, None, None, None, v32.ctypes.data_as(dp), proj.ctypes.data_as(dp),
                )
                max_dH = max(max_dH, float(dr.value))
                max_Hmod = max(max_Hmod, float(drm.value))
                freqs[pos] = _extract_osc_frequency(proj, CLK_COMPACT_DT)
                if pos == "near":
                    ray_near = _rayleigh(v32, mu2, lam, is_dual)
                else:
                    ray_far = _rayleigh(v32, mu2, lam, is_dual)
            shifts[cname] = float((freqs["near"] - freqs["far"]) / freqs["far"])
            ray_shifts[cname] = float(ray_near - ray_far)
        split = float(shifts["A"] / shifts["B"]) if abs(shifts["B"]) > 1e-30 else 0.0
        ray_split = float(ray_shifts["A"] / ray_shifts["B"]) if abs(ray_shifts["B"]) > 1e-30 else 0.0
        out[tag] = {
            "shift_A": shifts["A"],
            "shift_B": shifts["B"],
            "split_ratio": split,
            "rayleigh_shift_A": ray_shifts["A"],
            "rayleigh_shift_B": ray_shifts["B"],
            "rayleigh_split_ratio": ray_split,
            "rayleigh_rel_err": float(abs(split - ray_split) / max(abs(ray_split), 1e-30)),
            "max_H_drift": max_dH,
            "max_Hmod_drift": max_Hmod,
        }
    return out


def run_v2_deterministic_controls(
    lib: ctypes.CDLL,
    calib0: dict[str, Any],
    bowl0: dict[str, Any],
    species: dict[str, dict[str, Any]],
    packets: dict[str, tuple[np.ndarray, np.ndarray]],
    flats: dict[str, dict[str, Any]],
    clk_meta: dict[str, Any],
    stage_ctrl: int = 25,
    max_workers: int = 8,
) -> dict[str, Any]:
    """Run all deterministic Pillar II controls in parallel: flying anti-bowl, dt/2, extended window,
    live continuing-CLR passage, L=32 ruler box convergence, and zero-tidal uniform-shift C99 clock control."""
    dp = ctypes.POINTER(ctypes.c_double)
    op_n = calib0["near"]
    K_eq = op_n["K_eq"]

    Kpack0 = embed_bowl(lib, bowl0["K_sc_phys"], K_eq, NX_FLY, NY_FLY, NZ_FLY, R_CUT)
    Kanti = (2.0 - Kpack0[0], 2.0 - Kpack0[1], 2.0 - Kpack0[2], 2.0 - Kpack0[3])
    sp_n, sp_h = species["null"], species["mass_heavy"]
    ones_f = np.ones((NX_FLY, NY_FLY, NZ_FLY), dtype=np.float64)
    dt_h = 0.5 * DT_FLY
    th_h2, p_h2 = build_flying_packet(sp_h["kx"], sp_h["mu"], sp_h["t0"], dt=dt_h)
    t1_ext = 96.0
    src_star = make_star_mask(L_BOX, H_BOWL)
    K_init_src = np.ascontiguousarray(bowl0["K_final"].reshape(-1), dtype=np.float64)
    K_init_off = np.full(3 * L_BOX ** 3, K_eq, dtype=np.float64)

    def _live_one(sname: str, btag: str) -> dict[str, float]:
        sp = species[sname]
        th0, p0 = packets[sname]
        n_st = int(round((sp["t1"] - sp["t0"]) / DT_FLY))
        x0, y0 = NX_FLY // 2, NY_FLY // 2
        pl = (ctypes.c_int * 3)(x0 + PLANES_REL[0], x0 + PLANES_REL[1], x0 + PLANES_REL[2])
        k0, k1 = make_philox_key(stage_ctrl, 0 if sname == "null" else 1, sub_id=10)
        Ki = K_init_src if btag == "src_on" else K_init_off
        sm = src_star if btag == "src_on" else None
        S, ST, SY = [(ctypes.c_double * 3)() for _ in range(3)]
        H0, He, Px0, dPy, Ws, Wa, jerr, mk, mstep = [ctypes.c_double() for _ in range(9)]
        lib.run_live_passage_unified(
            L_BOX, NX_FLY, NY_FLY, NZ_FLY,
            Ki.ctypes.data_as(dp), op_n["beta_eq"], K_eq, op_n["c_mean"],
            sm.ctypes.data_as(dp) if sm is not None else None, R_CUT,
            th0.ctypes.data_as(dp), p0.ctypes.data_as(dp), sp["mu"], 1, 1,
            sp["t0"], DT_FLY, n_st, 24, 12, 4, 2, 0.05, k0, k1, pl, y0,
            S, ST, SY, ctypes.byref(H0), ctypes.byref(He), ctypes.byref(Px0), ctypes.byref(dPy),
            ctypes.byref(Ws), ctypes.byref(Wa), ctypes.byref(jerr), ctypes.byref(mk), ctypes.byref(mstep),
        )
        return {
            "daP": float(dPy.value / Px0.value),
            "T18": float(ST[2] / S[2] - ST[0] / S[0]),
            "W_abs": float(Wa.value),
            "jump_err_max": float(jerr.value),
            "min_K_live": float(mk.value),
            "max_dK_step": float(mstep.value),
        }

    def _uniform_clock_ctrl() -> dict[str, Any]:
        N = N_COMP
        c0 = N // 2
        v11 = clk_meta["v11"]
        n_steps = int(round(CLK_COMPACT_T_END / CLK_COMPACT_DT))
        ones = np.ones((N, N, N), dtype=np.float64)
        sh_s = np.full((N, N, N), 1.0 + CLK_UNIFORM_EPS, dtype=np.float64)
        res_u: dict[str, Any] = {}
        for tag, is_dual in (("dual", True), ("lapse", False)):
            sh = {}
            max_dH, max_Hmod = 0.0, 0.0
            for cname, mpair in (("A", CLK_COMPACT_A_MU), ("B", CLK_COMPACT_B_MU)):
                v32, mu2 = _embed_compact_clock(v11, 0, mpair)
                fr = {}
                for pos, s_arr in (("shift", sh_s), ("flat", ones)):
                    q0 = np.ascontiguousarray(AMP_PRIM * v32)
                    p0 = np.zeros_like(q0)
                    Rs = np.ascontiguousarray(mu2 if is_dual else (mu2 * s_arr))
                    proj = np.zeros(n_steps + 1, dtype=np.float64)
                    H0, He, dr, drm = [ctypes.c_double() for _ in range(4)]
                    lib.run_probe_unified(
                        N, N, N, q0.ctypes.data_as(dp), p0.ctypes.data_as(dp),
                        s_arr.ctypes.data_as(dp), s_arr.ctypes.data_as(dp), s_arr.ctypes.data_as(dp),
                        s_arr.ctypes.data_as(dp), Rs.ctypes.data_as(dp),
                        1 if is_dual else 0, 1, 0, 0.0, CLK_COMPACT_DT, n_steps, None, c0,
                        None, None, None, ctypes.byref(H0), ctypes.byref(He), ctypes.byref(dr), ctypes.byref(drm),
                        None, None, None, None, v32.ctypes.data_as(dp), proj.ctypes.data_as(dp),
                    )
                    max_dH = max(max_dH, float(dr.value))
                    max_Hmod = max(max_Hmod, float(drm.value))
                    fr[pos] = _extract_osc_frequency(proj, CLK_COMPACT_DT)
                sh[cname] = float((fr["shift"] - fr["flat"]) / fr["flat"])
            res_u[tag] = {
                "split_ratio": float(sh["A"] / sh["B"]),
                "max_H_drift": max_dH,
                "max_Hmod_drift": max_Hmod,
            }
        return res_u

    def _ruler_L32() -> float:
        s_lo, s_hi = float(calib0["helicity_lo"]["K_eq"] / K_eq), float(calib0["helicity_hi"]["K_eq"] / K_eq)
        L32 = 32
        rhs32 = np.zeros((L32, L32, L32), dtype=np.float64)
        rhs32[0, :, :] = 1.0
        ell32 = {}
        for sk, sv in [("lo", s_lo), ("hi", s_hi)]:
            Ka = np.full((L32, L32, L32), sv, dtype=np.float64)
            Me = np.ones((L32, L32, L32), dtype=np.float64)
            sol = np.zeros((L32, L32, L32), dtype=np.float64)
            rr, it = ctypes.c_double(), ctypes.c_int()
            lib.solve_yukawa_3d_cg(
                L32, Ka.ctypes.data_as(dp), Ka.ctypes.data_as(dp), Ka.ctypes.data_as(dp),
                Me.ctypes.data_as(dp), RULER_MU_UNIF ** 2, rhs32.ctypes.data_as(dp),
                2000, 1e-13, sol.ctypes.data_as(dp), ctypes.byref(rr), ctypes.byref(it),
            )
            G1 = np.mean(sol, axis=(1, 2))
            ell32[sk] = 1.0 / float(np.mean([
                math.acosh(max(1.0, (G1[x - 1] + G1[x + 1]) / (2.0 * G1[x])))
                for x in range(2, L32 // 2 - 2)
            ]))
        return float(math.log(ell32["hi"] / ell32["lo"]) / math.log(s_hi / s_lo))

    jobs: dict[str, Any] = {
        "n_pos": lambda: run_flying_probe_one(lib, *packets["null"], Kpack0, 0.0, True, sp_n["t0"], sp_n["t1"], DT_FLY),
        "n_neg": lambda: run_flying_probe_one(lib, *packets["null"], Kanti, 0.0, True, sp_n["t0"], sp_n["t1"], DT_FLY),
        "h_pos": lambda: run_flying_probe_one(lib, *packets["mass_heavy"], Kpack0, sp_h["mu"], True, sp_h["t0"], sp_h["t1"], DT_FLY),
        "h_neg": lambda: run_flying_probe_one(lib, *packets["mass_heavy"], Kanti, sp_h["mu"], True, sp_h["t0"], sp_h["t1"], DT_FLY),
        "h_f2": lambda: run_flying_probe_one(lib, th_h2, p_h2, (ones_f, ones_f, ones_f, ones_f), sp_h["mu"], True, sp_h["t0"], sp_h["t1"], dt_h),
        "h_d2": lambda: run_flying_probe_one(lib, th_h2, p_h2, Kpack0, sp_h["mu"], True, sp_h["t0"], sp_h["t1"], dt_h),
        "h_l2": lambda: run_flying_probe_one(lib, th_h2, p_h2, Kpack0, sp_h["mu"], False, sp_h["t0"], sp_h["t1"], dt_h),
        "h_f_ext": lambda: run_flying_probe_one(lib, *packets["mass_heavy"], (ones_f, ones_f, ones_f, ones_f), sp_h["mu"], True, sp_h["t0"], t1_ext, DT_FLY),
        "h_d_ext": lambda: run_flying_probe_one(lib, *packets["mass_heavy"], Kpack0, sp_h["mu"], True, sp_h["t0"], t1_ext, DT_FLY),
        "h_l_ext": lambda: run_flying_probe_one(lib, *packets["mass_heavy"], Kpack0, sp_h["mu"], False, sp_h["t0"], t1_ext, DT_FLY),
        "live_n_on": lambda: _live_one("null", "src_on"),
        "live_n_off": lambda: _live_one("null", "src_off"),
        "live_h_on": lambda: _live_one("mass_heavy", "src_on"),
        "live_h_off": lambda: _live_one("mass_heavy", "src_off"),
        "rul32": _ruler_L32,
        "uniform_clk": _uniform_clock_ctrl,
    }
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        futs = {k: pool.submit(fn) for k, fn in jobs.items()}
        R = {k: f.result() for k, f in futs.items()}

    daP_np = R["n_pos"]["daP"] - flats["null"]["daP"]
    daP_nn = R["n_neg"]["daP"] - flats["null"]["daP"]
    daP_hp = R["h_pos"]["daP"] - flats["mass_heavy"]["daP"]
    daP_hn = R["h_neg"]["daP"] - flats["mass_heavy"]["daP"]
    anti_null_err = float(abs(daP_np + daP_nn) / max(abs(daP_np), 1e-30))
    anti_heavy_err = float(abs(daP_hp + daP_hn) / max(abs(daP_hp), 1e-30))
    dt_half_daP_err = float(abs((R["h_d2"]["daP"] - R["h_f2"]["daP"]) - daP_hp) / max(abs(daP_hp), 1e-30))
    dt_half_signs_ok = bool(
        (R["h_l2"]["T12"] - R["h_f2"]["T12"]) < 0.0 and (R["h_l2"]["T18"] - R["h_f2"]["T18"]) < 0.0
        and (R["h_d2"]["T12"] - R["h_f2"]["T12"]) > 0.0 and (R["h_d2"]["T18"] - R["h_f2"]["T18"]) > 0.0
    )
    ext_signs_ok = bool(
        (R["h_l_ext"]["T12"] - R["h_f_ext"]["T12"]) < 0.0 and (R["h_l_ext"]["T18"] - R["h_f_ext"]["T18"]) < 0.0
        and (R["h_d_ext"]["T12"] - R["h_f_ext"]["T12"]) > 0.0 and (R["h_d_ext"]["T18"] - R["h_f_ext"]["T18"]) > 0.0
    )
    live_res = {}
    for sname, k_on, k_off in (("null", "live_n_on", "live_n_off"), ("mass_heavy", "live_h_on", "live_h_off")):
        on, off = R[k_on], R[k_off]
        live_res[sname] = {
            "daP_live": float(on["daP"] - off["daP"]),
            "dT18_live": float(on["T18"] - off["T18"]),
            "W_abs": float(on["W_abs"]),
            "jump_err_max": float(max(on["jump_err_max"], off["jump_err_max"])),
            "min_K_live": float(min(on["min_K_live"], off["min_K_live"])),
            "max_dK_step": float(max(on["max_dK_step"], off["max_dK_step"])),
        }

    return {
        "flying_controls": {
            "anti_bowl_null_err": anti_null_err,
            "anti_bowl_heavy_err": anti_heavy_err,
            "dt_half_heavy_daP_err": dt_half_daP_err,
            "dt_half_heavy_signs_ok": dt_half_signs_ok,
            "ext_window_heavy_signs_ok": ext_signs_ok,
            "live_passage": live_res,
        },
        "ruler_box_conv": {
            "L32_dual_ruler_slope": float(R["rul32"]),
        },
        "uniform_clock_control": R["uniform_clk"],
    }


def check_v2_block_ledger(block: dict[str, Any]) -> dict[str, Any]:
    """Per-block physical & numerical integrity ledger for CB-006B (G2, G3, G5, G6)."""
    cal = block["calib"]
    cn, cf, clo, chi = cal["near"], cal["far"], cal["helicity_lo"], cal["helicity_hi"]
    bowl = block["bowl_meta"]
    fly = block["flying"]
    clk = block["clocks"]
    rul = block["ruler"]

    fp_ok = bool(
        cn["K_eq"] > 0.5 and cf["K_eq"] > 0.5
        and cn["fixed_point_residual"] < 1e-13 and cf["fixed_point_residual"] < 1e-13
        and cn["drift_gap_q0"] > 0.0 and cf["drift_gap_q0"] > 0.0
        and bowl["max_step_tail"] > 1e-6
    )
    min_K_all = float(bowl["min_K_all"])
    val_iso = float(cn["heldout_band_stats"]["iso_rel_rms"])
    val_aniso = float(cn["heldout_band_stats"]["aniso_rel_rms"])
    max_hel_iso = max(
        float(cn["ups_isotropy_rel_err"]),
        float(clo["ups_isotropy_rel_err"]),
        float(chi["ups_isotropy_rel_err"]),
        float(cf["ups_isotropy_rel_err"]),
    )
    fly_H, fly_Hmod, fly_flux = [], [], []
    for sp_d in fly.values():
        for tag in ("dual", "lapse"):
            fly_H.append(float(sp_d[tag]["max_rel_H_drift"]))
            fly_Hmod.append(float(sp_d[tag]["max_rel_Hmod_drift"]))
            fly_flux.append(float(sp_d[tag]["flux_ratio"]))

    return {
        "block": int(block["block"]),
        "all_finite": _all_finite(block),
        "fp_ok": fp_ok,
        "min_K_all": min_K_all,
        "any_collapse_lt_1p25": bool(min_K_all < 1.25),
        "bowl_site_mean_err": float(bowl["site_mean_preservation_err"]),
        "bowl_stationarity_mis": float(bowl["stationarity_rel_mismatch"]),
        "val_iso_rel_rms": val_iso,
        "val_aniso_rel_rms": val_aniso,
        "m_0": float(cn["m_0"]),
        "max_helicity_isotropy_err": max_hel_iso,
        "max_fly_H_drift": float(max(fly_H)),
        "max_fly_Hmod_drift": float(max(fly_Hmod)),
        "min_fly_flux": float(min(fly_flux)),
        "max_fly_flux": float(max(fly_flux)),
        "max_clock_rayleigh_err": float(max(clk["dual"]["rayleigh_rel_err"], clk["lapse"]["rayleigh_rel_err"])),
        "max_clock_Hmod_drift": float(max(clk["dual"]["max_Hmod_drift"], clk["lapse"]["max_Hmod_drift"])),
        "max_ruler_cg_res": float(rul["max_cg_rel_residual"]),
    }


def compute_v2_block_metrics(block: dict[str, Any], clk_exact_ratio: float) -> dict[str, Any]:
    """Compute exact per-block observables and boolean win flags for H1-H7 (identical thresholds to CB-006)."""
    cal = block["calib"]
    fly = block["flying"]
    ff = block["freefall"]
    clk = block["clocks"]
    rul = block["ruler"]

    delta_xy = float(cal["delta_XY_fixed_beta"])
    delta_xy_eq = float(cal["delta_XY_eq_path"])
    h1_win = bool(0.10 < delta_xy < 0.60)

    fn = fly["null"]
    null_daP_dual = float(fn["dual"]["daP"])
    null_daP_lapse = float(fn["lapse"]["daP"])
    null_daP_bd = float(fn["born_dual"]["daP"])
    null_ratio_daP = float(null_daP_dual / null_daP_lapse) if abs(null_daP_lapse) > 1e-30 else 0.0
    null_bd_err = float(abs(null_daP_dual - null_daP_bd) / max(abs(null_daP_bd), 1e-30))
    null_dT18_ratio = float(fn["dual"]["dT18"] / fn["lapse"]["dT18"]) if abs(fn["lapse"]["dT18"]) > 1e-30 else 0.0
    h2_win = bool(null_daP_dual < 0.0 and null_ratio_daP > 1.50 and null_bd_err < 0.03 and fn["dual"]["dT18"] > 0.0)

    fl, fh = fly["mass_light"], fly["mass_heavy"]
    ml_d, mh_d = float(fl["dual"]["daP"]), float(fh["dual"]["daP"])
    ml_bd, mh_bd = float(fl["born_dual"]["daP"]), float(fh["born_dual"]["daP"])
    ml_bl, mh_bl = float(fl["born_lapse"]["daP"]), float(fh["born_lapse"]["daP"])
    wep_fly_diff = float(abs(ml_d - mh_d) / max(abs(0.5 * (ml_d + mh_d)), 1e-30))
    mass_bd_err = max(
        abs(ml_d - ml_bd) / max(abs(ml_bd), 1e-30),
        abs(mh_d - mh_bd) / max(abs(mh_bd), 1e-30),
    )
    mass_over_lapse = min(ml_d / ml_bl, mh_d / mh_bl) if (abs(ml_bl) > 1e-30 and abs(mh_bl) > 1e-30) else 0.0
    h3_win = bool(wep_fly_diff < 0.05 and mass_bd_err < 0.03 and mass_over_lapse > 1.20)

    h_l12, h_l18 = float(fh["lapse"]["dT12"]), float(fh["lapse"]["dT18"])
    h_d12, h_d18 = float(fh["dual"]["dT12"]), float(fh["dual"]["dT18"])
    h4_win = bool(h_l12 < 0.0 and h_l18 < 0.0 and h_d12 > 0.0 and h_d18 > 0.0)

    ff_d, ff_l = ff["dual"], ff["lapse"]
    ff_err_m1 = float(abs(ff_d["a_m1"] - ff_l["a_m1"]) / max(abs(ff_l["a_m1"]), 1e-30))
    ff_err_m2 = float(abs(ff_d["a_m2"] - ff_l["a_m2"]) / max(abs(ff_l["a_m2"]), 1e-30))
    ff_dual_vs_lapse = max(ff_err_m1, ff_err_m2)
    h5_win = bool(ff_d["a_m1"] < 0.0 and ff_d["a_m2"] < 0.0 and ff_d["wep_rel_diff"] < 0.02 and ff_dual_vs_lapse < 0.03)

    clk_d_rat = float(clk["dual"]["split_ratio"])
    clk_l_rat = float(clk["lapse"]["split_ratio"])
    clk_d_err = abs(clk_d_rat - clk_exact_ratio) / clk_exact_ratio
    clk_l_err = abs(clk_l_rat - 1.0)
    h6_win = bool(clk_d_err < 0.03 and clk_l_err < 0.06 and (clk_d_rat - clk_l_rat) > 0.30)

    rd, rl = rul["dual"], rul["lapse"]
    ruler_slope_d = float(rd["slope_ruler"])
    ruler_slope_l = float(rl["slope_ruler"])
    ruler_exact_d = float(rd["exact_lat_ruler_slope"])
    c_fixed_slope_d = float(rd["slope_c_fixed"])
    c_local_slope_d = float(rd["slope_c_local"])
    local_restoration_frac = abs(c_local_slope_d) / max(abs(c_fixed_slope_d), 1e-30)
    bowl_ruler_d = float(rul["bowl_local_ruler"]["dual"]["frac_contraction"])
    bowl_ruler_l = float(rul["bowl_local_ruler"]["lapse"]["frac_contraction"])
    h7_win = bool(
        abs(ruler_slope_d - ruler_exact_d) / ruler_exact_d < 0.03
        and abs(ruler_slope_l) < 0.01
        and abs(c_fixed_slope_d - 0.5) < 0.03
        and local_restoration_frac < 0.02
        and bowl_ruler_d < bowl_ruler_l < 0.0
    )

    return {
        "block": int(block["block"]),
        "metrics": {
            "delta_XY_fixed_beta": delta_xy,
            "delta_XY_eq_path": delta_xy_eq,
            "null_daP_dual": null_daP_dual,
            "null_daP_lapse": null_daP_lapse,
            "null_daP_dual_over_lapse": null_ratio_daP,
            "null_daP_born_dual_err": null_bd_err,
            "null_dT18_dual_over_lapse": null_dT18_ratio,
            "wep_fly_rel_diff": wep_fly_diff,
            "mass_born_dual_err": mass_bd_err,
            "mass_dual_over_born_lapse": mass_over_lapse,
            "heavy_dT12_lapse": h_l12,
            "heavy_dT18_lapse": h_l18,
            "heavy_dT12_dual": h_d12,
            "heavy_dT18_dual": h_d18,
            "ff_wep_rel_diff_dual": float(ff_d["wep_rel_diff"]),
            "ff_dual_vs_lapse_err": ff_dual_vs_lapse,
            "clk_dual_split_ratio": clk_d_rat,
            "clk_lapse_split_ratio": clk_l_rat,
            "ruler_slope_dual": ruler_slope_d,
            "ruler_slope_lapse": ruler_slope_l,
            "ruler_c_fixed_slope_dual": c_fixed_slope_d,
            "ruler_c_local_slope_dual": c_local_slope_d,
            "ruler_bowl_contraction_dual": bowl_ruler_d,
            "ruler_bowl_contraction_lapse": bowl_ruler_l,
        },
        "wins": {
            "H1_helicity_partial_gamma": h1_win,
            "H2_null_dual_bending_and_tangent": h2_win,
            "H3_flying_massive_wep_and_dual_tangent": h3_win,
            "H4_opposite_sign_massive_transit_flip": h4_win,
            "H5_resting_freefall_wep_and_lapse": h5_win,
            "H6_compact_cavity_clock_split": h6_win,
            "H7_physical_yukawa_ruler_and_local_c": h7_win,
        },
    }


def evaluate_v2_gates(
    prim: dict[str, float],
    setup_meta: dict[str, Any],
    static_val: dict[str, Any],
    det: dict[str, Any],
    block_ledgers: list[dict[str, Any]],
) -> dict[str, bool]:
    """Single shared production evaluator for all 5 Pillar I & II integrity gates G1, G2, G3, G5, G6."""
    fc = det["flying_controls"]
    rc = det["ruler_box_conv"]
    uc = det["uniform_clock_control"]
    exact_clk = float(setup_meta["clock_exact_dual_split_ratio"])

    return {
        "G1_engine_and_primitives": bool(
            prim["max_bessel_err"] < 1e-13
            and prim["max_uloc_err"] < 1e-13
            and prim["slice_detailed_balance_err"] < 5e-3
            and prim["embedding_adjoint_rel_err"] < 1e-13
            and prim["uclr_grad_rel_err"] < 1e-9
            and prim["spectral_D_fft_parity_err"] < 1e-13
            and prim["dual_kinetic_grad_rel_err"] < 1e-8
            and prim["tangent_dual_lin_fd_rel_err"] < 1e-7
            and prim["tangent_lapse_lin_fd_rel_err"] < 1e-7
            and prim["tangent_dual_nl_fd_rel_err"] < 1e-7
            and prim["tangent_lapse_nl_fd_rel_err"] < 1e-7
            and prim["dual_poynting_continuity_rel_err"] < 1e-13
        ),
        "G2_living_fixed_points_and_stability": bool(
            all(b["all_finite"] for b in block_ledgers)
            and all(b["fp_ok"] for b in block_ledgers)
            and all(not b["any_collapse_lt_1p25"] for b in block_ledgers)
            and not static_val["any_collapse_lt_1p25"]
            and all(b["bowl_site_mean_err"] < 1e-12 for b in block_ledgers)
            and all(b["bowl_stationarity_mis"] < 0.25 for b in block_ledgers)
        ),
        "G3_calibration_and_helicity": bool(
            all(b["val_iso_rel_rms"] < 0.10 for b in block_ledgers)
            and all(b["val_aniso_rel_rms"] < 0.10 for b in block_ledgers)
            and all(b["m_0"] > 0.005 for b in block_ledgers)
            and all(b["max_helicity_isotropy_err"] < 0.03 for b in block_ledgers)
            and static_val["core_rel_err"] < 0.15
            and static_val["shell_1_rel_err"] < 0.15
        ),
        "G5_flying_probe_controls": bool(
            all(b["max_fly_H_drift"] < 1e-4 for b in block_ledgers)
            and all(b["max_fly_Hmod_drift"] < 1e-7 for b in block_ledgers)
            and all(0.985 <= b["min_fly_flux"] and b["max_fly_flux"] <= 1.015 for b in block_ledgers)
            and fc["anti_bowl_null_err"] < 0.03
            and fc["anti_bowl_heavy_err"] < 0.03
            and fc["dt_half_heavy_daP_err"] < 0.03
            and fc["dt_half_heavy_signs_ok"]
            and fc["ext_window_heavy_signs_ok"]
            and fc["live_passage"]["null"]["jump_err_max"] < 1e-12
            and fc["live_passage"]["mass_heavy"]["jump_err_max"] < 1e-12
            and fc["live_passage"]["null"]["W_abs"] > 0.0
            and fc["live_passage"]["mass_heavy"]["W_abs"] > 0.0
            and fc["live_passage"]["null"]["min_K_live"] > 1.25
            and fc["live_passage"]["mass_heavy"]["min_K_live"] > 1.25
        ),
        "G6_clock_and_ruler_controls": bool(
            all(b["max_clock_rayleigh_err"] < 0.03 for b in block_ledgers)
            and all(b["max_clock_Hmod_drift"] < 1e-7 for b in block_ledgers)
            and all(b["max_ruler_cg_res"] < 1e-12 for b in block_ledgers)
            and abs(rc["L32_dual_ruler_slope"] - setup_meta["block0_L24_ruler_slope"]) < 1e-3
            and abs(uc["dual"]["split_ratio"] - exact_clk) / exact_clk < 1e-2
            and abs(uc["lapse"]["split_ratio"] - 1.0) < 1e-2
            and uc["dual"]["max_Hmod_drift"] < 1e-7
            and uc["lapse"]["max_Hmod_drift"] < 1e-7
        ),
    }


def summarize_v2_study(block_scores: list[dict[str, Any]], gates: dict[str, bool]) -> dict[str, Any]:
    """Aggregate 7-test Holm-Bonferroni family (H1-H7) and Pillar I/II verdicts."""
    n = len(block_scores)
    wins = {k: int(sum(1 for b in block_scores if b["wins"][k])) for k in H_KEYS}
    raw_p = {k: binom_upper_tail(wins[k], n) for k in H_KEYS}
    holm_p = holm_adjust(raw_p)
    holm_pass = {k: bool(holm_p[k] < ALPHA) for k in H_KEYS}

    metric_names = sorted(block_scores[0]["metrics"].keys())
    metric_stats = {m: _stat_summary([float(b["metrics"][m]) for b in block_scores]) for m in metric_names}

    g123 = gates["G1_engine_and_primitives"] and gates["G2_living_fixed_points_and_stability"] and gates["G3_calibration_and_helicity"]
    v1_pass = bool(g123 and holm_pass["H1_helicity_partial_gamma"])
    v2_pass = bool(
        g123 and gates["G5_flying_probe_controls"] and gates["G6_clock_and_ruler_controls"]
        and all(holm_pass[k] for k in H_KEYS[1:])
    )

    return {
        "n_blocks": n,
        "alpha": ALPHA,
        "gates": gates,
        "all_gates_pass": bool(all(gates.values())),
        "wins": wins,
        "raw_p": raw_p,
        "holm_p": holm_p,
        "holm_pass": holm_pass,
        "n_holm_pass": int(sum(holm_pass.values())),
        "verdicts": {
            "V1_microscopic_xy_helicity_audit": "PASS" if v1_pass else "FAIL",
            "V2_constitutive_living_inertia_geometry_and_rulers": "PASS" if v2_pass else "FAIL",
        },
        "metric_stats": metric_stats,
        "scope_labels": SCOPE_LABELS,
    }


def _git_head() -> str:
    return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=HERE, text=True).strip()


def run_study(
    out_dir: Path,
    block_ids: list[int] | None = None,
    stage_ids: dict[str, int] | None = None,
    max_workers: int = 8,
    require_clean: bool = True,
) -> dict[str, Any]:
    """Execute CB-006B confirmatory run (or disjoint rehearsal when block_ids/stage_ids supplied)."""
    if require_clean:
        dirty = subprocess.check_output(["git", "status", "--porcelain"], cwd=HERE, text=True).strip()
        if dirty:
            raise RuntimeError(f"Refusing confirmatory run on dirty Git working tree:\n{dirty}")

    bids = block_ids if block_ids is not None else list(range(N_BLOCKS))
    st = stage_ids or LIVE_STAGES
    out_dir.mkdir(parents=True, exist_ok=True)
    t_start = time.time()

    with TemporaryDirectory() as td:
        lib = compile_engine(td)

        t0 = time.time()
        prim = check_engine_primitives(lib)
        t_prim = time.time() - t0

        species = calibrate_flying_species()
        packets, flats = build_flat_flying_baselines(lib, species)
        ff_packets = build_resting_freefall_packets()
        clk_meta = build_compact_clock_eigenvector()
        t_setup = time.time() - t0 - t_prim

        t1 = time.time()
        calibs = calibrate_all_blocks(lib, bids, stage_id=st["calib"], max_workers=max_workers)
        t_calib = time.time() - t1

        t2 = time.time()
        with ThreadPoolExecutor(max_workers=min(max_workers, len(bids))) as pool:
            bowls = list(pool.map(
                lambda pair: generate_living_bowl_block(lib, pair[1]["near"], pair[0], stage_id=st["bowl"]),
                zip(bids, calibs),
            ))
        t_bowls = time.time() - t2

        t3 = time.time()
        def _run_block(idx: int) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
            b_id = bids[idx]
            cal, bw = calibs[idx], bowls[idx]
            fly = run_flying_block(lib, bw, species, packets, flats)
            ff = run_freefall_block(lib, bw, ff_packets)
            clk = run_compact_clocks_block(lib, bw, clk_meta)
            rul = run_physical_ruler_block(lib, cal, bw, L=L_BOX)

            bowl_meta = {k: v for k, v in bw.items() if k not in ("K_raw", "K_sym", "K_sc_phys", "K_final")}
            raw_block = {
                "block": int(b_id),
                "calib": cal,
                "bowl_meta": bowl_meta,
                "flying": fly,
                "freefall": ff,
                "clocks": clk,
                "ruler": rul,
            }
            ledger = check_v2_block_ledger(raw_block)
            score = compute_v2_block_metrics(raw_block, clk_meta["exact_dual_split_ratio"])
            raw_block["ledger"] = ledger
            raw_block["score"] = score
            return raw_block, ledger, score

        with ThreadPoolExecutor(max_workers=min(max_workers, len(bids))) as pool:
            block_tuples = list(pool.map(_run_block, range(len(bids))))
        t_blocks = time.time() - t3

        raw_blocks = [t[0] for t in block_tuples]
        ledgers = [t[1] for t in block_tuples]
        scores = [t[2] for t in block_tuples]

        t4 = time.time()
        det = run_v2_deterministic_controls(
            lib, calibs[0], bowls[0], species, packets, flats, clk_meta,
            stage_ctrl=st["ctrl"], max_workers=max_workers,
        )
        static_val = validate_uclr_weak_static_source(
            lib, calibs, stage_id=st["static_val"], max_workers=max_workers,
        )
        t_ctrl = time.time() - t4

        setup_meta = {
            "clock_exact_dual_split_ratio": float(clk_meta["exact_dual_split_ratio"]),
            "clock_v11_sha256": clk_meta["v11_sha256"],
            "clock_center_v2_weight": float(clk_meta["center_v2_weight"]),
            "clock_fA": float(clk_meta["fA"]),
            "clock_fB": float(clk_meta["fB"]),
            "clock_mu_A": list(CLK_COMPACT_A_MU),
            "clock_mu_B": list(CLK_COMPACT_B_MU),
            "clock_offset_y": CLK_COMPACT_OFFSET_Y,
            "clock_dt": CLK_COMPACT_DT,
            "clock_t_end": CLK_COMPACT_T_END,
            "block0_L24_ruler_slope": float(raw_blocks[0]["ruler"]["dual"]["slope_ruler"]),
        }
        gates = evaluate_v2_gates(prim, setup_meta, static_val, det, ledgers)
        summary = summarize_v2_study(scores, gates)
        timings_doc = {
            "primitives": round(t_prim, 2),
            "setup_and_flats": round(t_setup, 2),
            "calibration": round(t_calib, 2),
            "living_bowls": round(t_bowls, 2),
            "blocks_v2": round(t_blocks, 2),
            "controls_and_static": round(t_ctrl, 2),
            "total": round(time.time() - t_start, 2),
        }

        lean_log = HERE / "receipts" / "lean-006.log"
        lock_doc = {
            "study": "CB-006B",
            "git_head": _git_head(),
            "foundation_pin": PIN,
            "pre_run_bundle_sha256": bundle(),
            "c99_sha256": C99_SHA256,
            "lean_log_sha256": sha256(lean_log.read_bytes()).hexdigest() if lean_log.exists() else None,
            "philox_namespace": hex(PHILOX_NAMESPACE),
            "stage_ids": st,
            "block_ids": bids,
            "regimes": {"t_near": T_NEAR, "t_lo": T_LO, "t_hi": T_HI, "t_far": T_FAR},
            "species": species,
            "setup_meta": setup_meta,
            "scope_labels": SCOPE_LABELS,
            "versions": {
                "python": sys.version.split()[0],
                "numpy": np.__version__,
                "scipy": scipy.__version__,
                "mpmath": mpmath.__version__,
            },
        }
        checks_doc = {
            "primitives": prim,
            "setup_meta": setup_meta,
            "static_uclr_validation": static_val,
            "deterministic_controls": det,
            "gates": gates,
        }

        (out_dir / "lock.json").write_bytes(encode(lock_doc))
        (out_dir / "checks.json").write_bytes(encode(checks_doc))
        (out_dir / "summary.json").write_bytes(encode(summary))
        for idx, rb in enumerate(raw_blocks):
            b_id = bids[idx]
            bw = bowls[idx]
            (out_dir / f"block-{b_id:02d}.json").write_bytes(encode(rb))
            np.savez(
                out_dir / f"block-{b_id:02d}.npz",
                K_raw=bw["K_raw"],
                K_sym=bw["K_sym"],
                K_sc_phys=bw["K_sc_phys"],
            )
        (out_dir / "MANIFEST.sha256").write_text(manifest(out_dir), encoding="utf-8")
        (out_dir / "timings.json").write_bytes(encode(timings_doc))
        return {"lock": lock_doc, "checks": checks_doc, "summary": summary, "timings_sec": timings_doc}


def verify_receipts(out_dir: Path) -> None:
    """Verify SHA-256 manifest, exact 5-gate recomputation, and exact 7-test Holm summary recomputation."""
    man = (out_dir / "MANIFEST.sha256").read_text(encoding="utf-8").strip().splitlines()
    for line in man:
        digest, fname = line.split("  ", 1)
        actual = sha256((out_dir / fname).read_bytes()).hexdigest()
        if actual != digest:
            raise AssertionError(f"SHA-256 mismatch on {fname}: {actual} != {digest}")

    lock = json.loads((out_dir / "lock.json").read_text(encoding="utf-8"))
    checks = json.loads((out_dir / "checks.json").read_text(encoding="utf-8"))
    summary = json.loads((out_dir / "summary.json").read_text(encoding="utf-8"))

    clk_ratio = float(lock["setup_meta"]["clock_exact_dual_split_ratio"])
    ledgers, scores = [], []
    for b_id in lock["block_ids"]:
        blk = json.loads((out_dir / f"block-{b_id:02d}.json").read_text(encoding="utf-8"))
        ledgers.append(check_v2_block_ledger(blk))
        scores.append(compute_v2_block_metrics(blk, clk_ratio))

    re_gates = evaluate_v2_gates(
        checks["primitives"],
        checks["setup_meta"],
        checks["static_uclr_validation"],
        checks["deterministic_controls"],
        ledgers,
    )
    if re_gates != checks["gates"]:
        raise AssertionError(f"Gate mismatch: {re_gates} != {checks['gates']}")
    re_sum = summarize_v2_study(scores, re_gates)
    if re_sum["wins"] != summary["wins"] or re_sum["verdicts"] != summary["verdicts"]:
        raise AssertionError("Summary wins/verdicts mismatch!")
    for k in re_sum["holm_p"]:
        if abs(re_sum["holm_p"][k] - summary["holm_p"][k]) > 1e-12:
            raise AssertionError(f"Holm p mismatch on {k}")
    print(f"VERIFIED OK: {len(man)} manifest files, gates={sum(re_gates.values())}/5, holm={re_sum['n_holm_pass']}/7, verdicts={re_sum['verdicts']}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "run"
    if cmd == "bundle":
        print(bundle())
    elif cmd == "verify":
        target = Path(sys.argv[2]) if len(sys.argv) > 2 else (HERE / "receipts" / "cb-006b")
        verify_receipts(target)
    elif cmd == "run":
        target = Path(sys.argv[2]) if len(sys.argv) > 2 else (HERE / "receipts" / "cb-006b")
        res = run_study(target, require_clean=True)
        print(json.dumps(res["summary"]["verdicts"], indent=2))
    else:
        raise SystemExit(f"Unknown command: {cmd}")
