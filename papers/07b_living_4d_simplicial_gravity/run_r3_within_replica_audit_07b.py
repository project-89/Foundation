#!/usr/bin/env python3
"""
Supplemental R3 Audit for Paper 07B:
  Part 1 (m10): Per-batch D_S(sigma) and source-ID provenance audit on
                living_align57_210k_droplet.npz vs coh57_112k_droplet.npz
                (exact seeds 78700 and 78719 from exp_lp078).
  Part 2 (R3-M1 / R3-M2 / m2 / m6 / m8):
                Bitwise reproduction of all 18 replicas across 32k/64k/128k
                at P2 (3.72, 0.18) and P3 (3.85, 0.15), computing:
                  - Per-replica within-replica covariance k1, a/lPl (Method A & B),
                    s0, xi, K4_crit, R2_cos3, beta2 (ddof=0), BC, half1->half2 drift,
                  - Within-replica-centered pooled covariance C_within vs
                    pooled-mean covariance C_pooled (quantifying offset bias),
                  - Exact bare Regge alpha_tilde(k0, k4, Delta) & C4_tilde ratios.
"""

from __future__ import annotations

import ctypes
import hashlib
import importlib.util
import json
import math
import pathlib
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np
from scipy import linalg as la

ROOT = pathlib.Path(__file__).resolve().parents[2]
EXP_DIR = ROOT / "experiments" / "lattice_physics"
RES_DIR = EXP_DIR / "results"
OUT_PATH = pathlib.Path(__file__).resolve().parent / "r3_within_replica_audit_07b.json"

C4_REG_4SIMP = math.sqrt(5.0) / 96.0


def load_module(name: str, path: pathlib.Path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def regge_coeffs(a: float):
    sq = math.sqrt(4.0 * a - 1.0)
    A41 = sq * (
        -math.pi / 2.0
        - math.sqrt(3.0) / sq * math.asin(1.0 / (2.0 * math.sqrt(2.0) * math.sqrt(3.0 * a - 1.0)))
        + 1.5 * math.acos((2.0 * a - 1.0) / (6.0 * a - 2.0))
    )
    A32 = sq * (
        -math.pi
        + math.sqrt(3.0) / (4.0 * sq) * math.acos((6.0 * a - 5.0) / (6.0 * a - 2.0))
        + 0.75 * math.acos((4.0 * a - 3.0) / (8.0 * a - 4.0))
        + 1.5 * math.acos(1.0 / (2.0 * math.sqrt(2.0) * math.sqrt(2.0 * a - 1.0) * math.sqrt(3.0 * a - 1.0)))
    )
    V41 = math.sqrt(8.0 * a - 3.0) / 96.0
    V32 = math.sqrt(12.0 * a - 7.0) / 96.0
    return math.pi * sq, A41, A32, V41, V32


def solve_bare_regge_alpha(k0: float, delta: float, K4_gorlich: float, xi: float) -> dict:
    # Gorlich K4 = kappa4 + delta => AJL bare kappa4 = K4_gorlich - delta
    k4_ajl = K4_gorlich - delta
    def resid(a: float) -> float:
        c0, A41, A32, V41, V32 = regge_coeffs(a)
        kb = (k0 + 6.0 * delta) / c0
        lamb = (k4_ajl + 2.0 * delta - kb * A41) / V41
        return kb * A32 + lamb * V32 - (k4_ajl + delta)

    lo_a, hi_a = 7.0 / 12.0 + 1e-6, 1.5
    grid = [lo_a + i * (hi_a - lo_a) / 5000.0 for i in range(5001)]
    root = float("nan")
    for i in range(len(grid) - 1):
        r0, r1 = resid(grid[i]), resid(grid[i + 1])
        if r0 * r1 <= 0.0:
            lo, hi = grid[i], grid[i + 1]
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                if resid(lo) * resid(mid) <= 0.0:
                    hi = mid
                else:
                    lo = mid
            root = 0.5 * (lo + hi)
            break
    c4_eq = C4_REG_4SIMP * (1.0 + xi)
    if math.isfinite(root):
        c4_regge = C4_REG_4SIMP * (
            math.sqrt(8.0 * root - 3.0) / math.sqrt(5.0)
            + xi * math.sqrt(12.0 * root - 7.0) / math.sqrt(5.0)
        )
        factor = (c4_eq / c4_regge) ** 0.25
    else:
        c4_regge, factor = float("nan"), float("nan")
    return {
        "kappa4_ajl": k4_ajl,
        "alpha_tilde": root,
        "C4_tilde_regge": c4_regge,
        "C4_tilde_eq": c4_eq,
        "a_over_lPl_factor_regge_vs_eq": factor,
    }


def moment_stats_ddof0(arr: np.ndarray) -> dict:
    x = np.asarray(arr, dtype=np.float64)
    mu = float(np.mean(x))
    sd = float(np.std(x, ddof=0))
    n = len(x)
    h1 = float(np.mean(x[: n // 2]))
    h2 = float(np.mean(x[n // 2 :]))
    if sd <= 1e-15 or n < 10:
        return {"mean": mu, "sd": sd, "skew": 0.0, "beta2": float("nan"), "bc": float("nan"), "half1": h1, "half2": h2}
    z = (x - mu) / sd
    sk = float(np.mean(z ** 3))
    b2 = float(np.mean(z ** 4))
    bc = float((sk * sk + 1.0) / b2)
    # Also compute ddof=1 version for exact 078 bitwise verification
    sd1 = float(np.std(x, ddof=1))
    z1 = (x - mu) / sd1
    b2_d1 = float(np.mean(z1 ** 4))
    bc_d1 = float((float(np.mean(z1 ** 3)) ** 2 + 1.0) / b2_d1)
    return {
        "mean": mu, "sd": sd, "skew": sk, "beta2": b2, "bc": bc,
        "beta2_ddof1": b2_d1, "bc_ddof1": bc_d1,
        "half1": h1, "half2": h2,
        "drift_pct": 100.0 * (h2 - h1) / max(abs(h1), 1e-15),
    }


def audit_ds_batches(m78, so_path: pathlib.Path) -> dict:
    lib = m78.load_c_lib(so_path)
    droplets = [
        ("living_210k", RES_DIR / "cdt_droplets_exp078" / "living_align57_210k_droplet.npz", 78700),
        ("quenched_coh57_210k", RES_DIR / "cdt_droplets_exp070" / "coh57_112k_droplet.npz", 78719),
    ]
    out = {}
    for tag, dpath, seed in droplets:
        dat = np.load(dpath)
        nbr5 = np.ascontiguousarray(dat["nbr5"], dtype=np.int32)
        t_simp = np.ascontiguousarray(dat["t_simp"], dtype=np.int32)
        sv3 = np.ascontiguousarray(dat["slice_v3"], dtype=np.int32)
        N = int(len(nbr5))
        T = int(len(sv3))
        t_pk = int(np.argmax(sv3))
        sel_slices = {(t_pk - 1) % T, t_pk, (t_pk + 1) % T}
        pool = np.array([i for i in range(N) if int(t_simp[i]) in sel_slices], dtype=np.int32)
        rng = np.random.default_rng(seed)
        n_src = 256
        batch_size = 16
        src = np.ascontiguousarray(rng.choice(pool, size=n_src, replace=False), dtype=np.int32)
        half_steps = 500 // 2 + 2
        n_out = 2 * half_steps + 2
        n_batches = n_src // batch_size
        out_batches = np.zeros((n_batches, n_out), dtype=np.float64)
        lib.reg_return_prob_batches_mt(
            nbr5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), N, 5,
            src.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), n_src,
            batch_size, half_steps, ctypes.c_double(1.0), 6,
            out_batches.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        P_mean = np.mean(out_batches, axis=0)
        sigmas, ds_mean = m78.spectral_dim_curve_from_P(P_mean, even_only=True)
        idx40 = int(np.argmin(np.abs(sigmas - 40.0)))
        idx332 = int(np.argmin(np.abs(sigmas - 332.0)))
        idx400 = int(np.argmin(np.abs(sigmas - 400.0)))
        idx500 = int(np.argmin(np.abs(sigmas - 500.0)))
        per_batch_40, per_batch_332, per_batch_400 = [], [], []
        for bi in range(n_batches):
            _, dsb = m78.spectral_dim_curve_from_P(out_batches[bi], even_only=True)
            per_batch_40.append(round(float(dsb[idx40]), 4))
            per_batch_332.append(round(float(dsb[idx332]), 4))
            per_batch_400.append(round(float(dsb[idx400]), 4))
        out[tag] = {
            "npz_relpath": str(dpath.relative_to(ROOT)),
            "nbr5_sha256_16": hashlib.sha256(nbr5.tobytes()).hexdigest()[:16],
            "N4": int(dat["N4"]), "N41": int(dat["N41"]), "T_slices": T,
            "kappa0": float(dat["kappa0"]), "Delta": float(dat["Delta"]),
            "peak_slice": t_pk, "peak_v3": int(sv3[t_pk]), "pool_size": int(len(pool)),
            "seed": seed,
            "first_12_sources": [int(x) for x in src[:12]],
            "mean_dS_40": float(ds_mean[idx40]),
            "mean_dS_332": float(ds_mean[idx332]),
            "mean_dS_400": float(ds_mean[idx400]),
            "mean_dS_500": float(ds_mean[idx500]),
            "per_batch_dS_40": per_batch_40,
            "per_batch_dS_40_min_max_sd": [min(per_batch_40), max(per_batch_40), round(float(np.std(per_batch_40, ddof=1)), 4)],
            "per_batch_dS_332": per_batch_332,
            "per_batch_dS_332_min_max_sd": [min(per_batch_332), max(per_batch_332), round(float(np.std(per_batch_332, ddof=1)), 4)],
            "per_batch_dS_400": per_batch_400,
        }
    return out


def replica_worker(cfg: dict) -> dict:
    m78 = load_module("exp_lp078_mod", EXP_DIR / "exp_lp078_large_volume_continuum_fss_living_210k_and_smeared_spin2_qrc.py")
    lib = m78.load_c_lib(pathlib.Path(cfg["so_path"]))
    t0 = time.time()
    r = m78.part1_fss_replica_worker(cfg)
    # Compute single-replica minisuperspace fit from strictly within-replica covariance!
    profs = r["profs"]
    aligned = m78.com_align_profiles(profs)
    v3_mean = np.mean(aligned, axis=0)
    N4_m = float(np.mean(r["n4_s"]))
    N41_m = float(np.mean(r["n41_s"]))
    xi_m = float(np.mean(r["r32_s"]))
    cos3 = m78.fit_cos3_profile(v3_mean, N4_m)
    ms_rep = m78.analyze_minisuperspace_zero_mode_free(
        aligned, N4_m, N41_m, cos3["w"], replica_lengths=[len(profs)], use_com_mode=True
    )
    regge = solve_bare_regge_alpha(cfg["kappa0"], cfg["delta"], float(r["K4_crit"]), xi_m)
    s0_n41 = float(cos3["w"] / (N41_m ** 0.25)) if (N41_m > 0 and math.isfinite(cos3["w"])) else float("nan")
    al_A2 = ms_rep["method_A"]["a_lPl_2d"]
    al_B2 = ms_rep["method_B"]["a_lPl_2d"]
    fac_bare_N4s0 = (1.0 + xi_m) ** 0.5
    return {
        "group": cfg["group"], "tier": cfg["tier"], "pt_id": cfg["pt_id"],
        "kappa0": cfg["kappa0"], "delta": cfg["delta"],
        "rep": cfg["rep"], "seed": cfg["seed"],
        "K4_crit": float(r["K4_crit"]),
        "N4_mean": N4_m, "N41_mean": N41_m, "xi_mean": xi_m,
        "R2_cos3": float(cos3["R2"]), "w_fit": float(cos3["w"]), "s0_N41": s0_n41,
        "Omax_stats": moment_stats_ddof0(r["omax_s"]),
        "r32_stats": moment_stats_ddof0(r["r32_s"]),
        "within_rep_ms": {
            "T_blob": ms_rep["T_blob"], "n_core": ms_rep["n_core"],
            "n_eff_median": ms_rep["n_eff_median"], "hartlap": ms_rep["hartlap_factor"],
            "k1_A2": ms_rep["method_A"]["k1_2d"], "k1_B2": ms_rep["method_B"]["k1_2d"],
            "a_lPl_A2_eq": al_A2,
            "a_lPl_A2_regge": al_A2 * regge["a_over_lPl_factor_regge_vs_eq"] if math.isfinite(al_A2) else float("nan"),
            "a_lPl_A2_bareC4_N4s0": al_A2 * fac_bare_N4s0 if math.isfinite(al_A2) else float("nan"),
            "a_lPl_A2_deb_eq": ms_rep["method_A"]["a_lPl_2d_debiased"],
            "a_lPl_B2_eq": al_B2,
            "dAIC_4d_minus_2d": ms_rep["method_A"]["dAIC_4d_minus_2d"],
        },
        "regge_alpha": regge,
        # Return raw arrays as lists for pooled vs within-centered pooled analysis in parent
        "profs": profs.tolist(),
        "omax_s": r["omax_s"].tolist(),
        "r32_s": r["r32_s"].tolist(),
        "n4_s": r["n4_s"].tolist(),
        "n41_s": r["n41_s"].tolist(),
        "elapsed_s": round(time.time() - t0, 2),
    }


def analyze_pooled_vs_within_centered(m78, reps: list[dict]) -> dict:
    reps = sorted(reps, key=lambda x: x["rep"])
    T = len(reps[0]["profs"][0])
    rep_profs = [np.asarray(r["profs"], dtype=np.int32) for r in reps]
    rep_lens = [len(p) for p in rep_profs]
    profs_raw = np.concatenate(rep_profs, axis=0)
    aligned = m78.com_align_profiles(profs_raw)
    v3_mean = np.mean(aligned, axis=0)

    n4_all = np.concatenate([np.asarray(r["n4_s"]) for r in reps])
    n41_all = np.concatenate([np.asarray(r["n41_s"]) for r in reps])
    omax_all = np.concatenate([np.asarray(r["omax_s"]) for r in reps])
    r32_all = np.concatenate([np.asarray(r["r32_s"]) for r in reps])
    N4_mean = float(np.mean(n4_all))
    N41_mean = float(np.mean(n41_all))
    xi_mean = float(np.mean(r32_all))
    cos3_pool = m78.fit_cos3_profile(v3_mean, N4_mean)

    # 1. Exact exp_lp078 pooled-mean covariance
    ms_pooled = m78.analyze_minisuperspace_zero_mode_free(
        aligned, N4_mean, N41_mean, cos3_pool["w"], replica_lengths=rep_lens, use_com_mode=True
    )

    # 2. Exact WITHIN-REPLICA-CENTERED pooled covariance on the EXACT SAME blob_idx & core_20 as C_pool!
    M = len(aligned)
    v_stalk = float(np.percentile(v3_mean, 20.0))
    blob_idx = m78.find_connected_blob(v3_mean, v3_thresh=55.0)
    T_blob = len(blob_idx)
    is_full_ring = (T_blob == T)
    vb = np.mean(aligned[:, blob_idx].astype(np.float64), axis=0)

    dV_within_list = []
    off = 0
    for rlen in rep_lens:
        sub = aligned[off : off + rlen, blob_idx].astype(np.float64)
        sub_mean = np.mean(sub, axis=0, keepdims=True)
        dV_within_list.append(sub - sub_mean)
        off += rlen
    dV_within = np.concatenate(dV_within_list, axis=0)
    C_within = 0.5 * (((dV_within.T @ dV_within) / float(M - len(rep_lens))) + ((dV_within.T @ dV_within) / float(M - len(rep_lens))).T)
    evals_w, evecs_w = la.eigh(C_within)
    if M <= T_blob + 2 or float(evals_w[0]) <= 1e-11 * max(float(evals_w[-1]), 1e-30):
        P_within = la.pinv(C_within, rtol=1e-9)
    else:
        try:
            P_within = la.inv(C_within)
        except Exception:
            P_within = la.pinv(C_within, rtol=1e-9)
    P_within = 0.5 * (P_within + P_within.T)
    core_20 = m78.select_core_indices(vb, is_full_ring=is_full_ring, tau=0.20, v_stalk=v_stalk)
    fp_w = m78.fit_method_a_and_b_core(C_within, P_within, vb, blob_idx, T, core_20, use_com_mode=True)

    # n_eff on within-replica-centered modes
    all_neffs = []
    for k in range(1, T_blob + 1):
        neffs = []
        mode_s = dV_within @ evecs_w[:, -k]
        o2 = 0
        for rlen in rep_lens:
            _, nr = m78.madras_sokal_tau_int(mode_s[o2 : o2 + rlen])
            neffs.append(nr)
            o2 += rlen
        all_neffs.append(float(np.sum(neffs)))
    n_eff_w = float(np.median(all_neffs))
    h_w = float(max(0.10, (n_eff_w - T_blob - 2.0) / max(n_eff_w - 1.0, 1.0)))

    s0_pool = float(cos3_pool["w"] / (N41_mean ** 0.25))
    c4_eq = C4_REG_4SIMP * (N4_mean / max(N41_mean, 1.0))

    def gn_al(k1_v3: float):
        if not math.isfinite(k1_v3) or k1_v3 <= 0.0:
            return float("nan"), float("nan")
        gn = math.sqrt(c4_eq) * (s0_pool ** 2) / (3.0 * math.sqrt(6.0) * 0.5 * k1_v3)
        return float(gn), float(1.0 / math.sqrt(gn))

    _, al_A2_w = gn_al(fp_w["k1_V3_A_2d"])
    _, al_A2_w_deb = gn_al(h_w * fp_w["k1_V3_A_2d"])
    _, al_B2_w = gn_al(fp_w["k1_V3_B_2d"])
    _, al_B2_w_deb = gn_al(h_w * fp_w["k1_V3_B_2d"])

    regge = solve_bare_regge_alpha(reps[0]["kappa0"], reps[0]["delta"], float(np.mean([r["K4_crit"] for r in reps])), xi_mean)
    fac_bare_N4s0 = (1.0 + xi_mean) ** 0.5

    # Per-replica summary (clean JSON without raw profs)
    per_rep_clean = []
    for r in reps:
        rc = {k: v for k, v in r.items() if k not in ("profs", "omax_s", "r32_s", "n4_s", "n41_s")}
        per_rep_clean.append(rc)

    al_reps_A = [r["within_rep_ms"]["a_lPl_A2_eq"] for r in reps if math.isfinite(r["within_rep_ms"]["a_lPl_A2_eq"])]
    al_reps_B = [r["within_rep_ms"]["a_lPl_B2_eq"] for r in reps if math.isfinite(r["within_rep_ms"]["a_lPl_B2_eq"])]
    k1_reps_A = [r["within_rep_ms"]["k1_A2"] for r in reps if math.isfinite(r["within_rep_ms"]["k1_A2"])]

    return {
        "group": reps[0]["group"], "tier": reps[0]["tier"], "pt_id": reps[0]["pt_id"],
        "kappa0": reps[0]["kappa0"], "delta": reps[0]["delta"],
        "N4_mean": N4_mean, "N41_mean": N41_mean, "xi_mean": xi_mean,
        "K4_crit_mean": float(np.mean([r["K4_crit"] for r in reps])),
        "pooled_R2_cos3": float(cos3_pool["R2"]), "pooled_s0_N41": s0_pool,
        "per_rep_R2_cos3": [round(r["R2_cos3"], 4) for r in reps],
        "pass_0p85_count": sum(1 for r in reps if r["R2_cos3"] >= 0.85),
        "pass_0p94_count": sum(1 for r in reps if r["R2_cos3"] > 0.94),
        "pooled_Omax_stats": moment_stats_ddof0(omax_all),
        "pooled_r32_stats": moment_stats_ddof0(r32_all),
        "regge_alpha_mean": regge,
        "pooled_mean_cov_078": {
            "T_blob": ms_pooled["T_blob"], "n_core": ms_pooled["n_core"],
            "n_eff_median": ms_pooled["n_eff_median"], "hartlap": ms_pooled["hartlap_factor"],
            "k1_A2": ms_pooled["method_A"]["k1_2d"], "k1_B2": ms_pooled["method_B"]["k1_2d"],
            "a_lPl_A2_eq": ms_pooled["method_A"]["a_lPl_2d"],
            "a_lPl_A2_se_loo": ms_pooled["method_A"]["a_lPl_2d_se"],
            "a_lPl_A2_regge": ms_pooled["method_A"]["a_lPl_2d"] * regge["a_over_lPl_factor_regge_vs_eq"],
            "a_lPl_A2_bareC4_N4s0": ms_pooled["method_A"]["a_lPl_2d"] * fac_bare_N4s0,
            "a_lPl_A2_deb_eq": ms_pooled["method_A"]["a_lPl_2d_debiased"],
            "a_lPl_B2_eq": ms_pooled["method_B"]["a_lPl_2d"],
            "dAIC_4d_minus_2d": ms_pooled["method_A"]["dAIC_4d_minus_2d"],
        },
        "within_centered_pooled_cov": {
            "T_blob": T_blob, "n_core": int(fp_w["n_core"]),
            "n_eff_median": n_eff_w, "hartlap": h_w,
            "k1_A2": fp_w["k1_V3_A_2d"], "k1_B2": fp_w["k1_V3_B_2d"],
            "a_lPl_A2_eq": al_A2_w,
            "a_lPl_A2_regge": al_A2_w * regge["a_over_lPl_factor_regge_vs_eq"] if math.isfinite(al_A2_w) else float("nan"),
            "a_lPl_A2_bareC4_N4s0": al_A2_w * fac_bare_N4s0 if math.isfinite(al_A2_w) else float("nan"),
            "a_lPl_A2_deb_eq": al_A2_w_deb,
            "a_lPl_B2_eq": al_B2_w,
            "a_lPl_B2_deb_eq": al_B2_w_deb,
            "blob_slices": [int(x) for x in blob_idx],
            "core_slices": [int(x) for x in core_20],
            "dAIC_4d_minus_2d": fp_w["dAIC_4d_minus_2d"],
        },
        "per_replica_summary": {
            "k1_A2_list": [round(x, 5) for x in k1_reps_A],
            "a_lPl_A2_eq_list": [round(x, 4) for x in al_reps_A],
            "a_lPl_A2_eq_mean": float(np.mean(al_reps_A)) if al_reps_A else float("nan"),
            "a_lPl_A2_eq_sd": float(np.std(al_reps_A, ddof=1)) if len(al_reps_A) > 1 else float("nan"),
            "a_lPl_A2_eq_se": float(np.std(al_reps_A, ddof=1) / math.sqrt(len(al_reps_A))) if len(al_reps_A) > 1 else float("nan"),
            "a_lPl_B2_eq_list": [round(x, 4) for x in al_reps_B],
            "a_lPl_B2_eq_mean": float(np.mean(al_reps_B)) if al_reps_B else float("nan"),
        },
        "replicas": per_rep_clean,
    }


def sanitize_json(obj):
    if isinstance(obj, float):
        return obj if math.isfinite(obj) else None
    if isinstance(obj, dict):
        return {k: sanitize_json(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [sanitize_json(v) for v in obj]
    return obj


def compute_bare_regge_benchmarks() -> dict:
    d69 = json.loads((RES_DIR / "exp_lp069_results.json").read_text())
    d70 = json.loads((RES_DIR / "exp_lp070_results.json").read_text())
    ajl8 = d69["part1_ajl_positive_control"]["minisuperspace_T40_8k_cov"]
    ajl96 = d70["part1_large_volume_cds"]["ajl_96k"]
    coh8 = d69["part2_coherence_lattice_point"]["coh_T40_8k_cov"]
    coh16 = d69["part2_coherence_lattice_point"]["coh_T60_16k"]
    coh112 = d70["part1_large_volume_cds"]["coh57_112k"]
    specs = [
        ("ajl_8k_069_own_xi", "exp_lp069:ajl_T40_8k_cov (N4=18008)", 2.2, 0.6, float(ajl8["K4_crit"]), float(ajl8["N32_over_N41"]), True),
        ("ajl_8k_069_K4_with_ajl362k_xi", "exp_lp069:ajl_T40_8k_cov K4_crit + AJL 2008 362k xi=(362-160)/160=1.2625", 2.2, 0.6, float(ajl8["K4_crit"]), 1.2625, True),
        ("ajl_96k_070_own_xi", "exp_lp070:ajl_96k (N4=214863)", 2.2, 0.6, float(ajl96["K4_crit"]), float(ajl96["N32_over_N41"]), True),
        ("coh57_8k_069_own_xi", "exp_lp069:coh_T40_8k_cov (N4=14948)", 3.1270655409674277, 0.6478721837015751, float(coh8["K4_crit"]), float(coh8["N32_over_N41"]), False),
        ("coh57_16k_069_own_xi", "exp_lp069:coh_T60_16k (N4=30864)", 3.1270655409674277, 0.6478721837015751, float(coh16["K4_crit"]), float(coh16["N32_over_N41"]), False),
        ("coh57_112k_070_own_xi", "exp_lp070:coh57_112k (N4=207878)", 3.1270655409674277, 0.6478721837015751, float(coh112["K4_crit"]), float(coh112["N32_over_N41"]), False),
    ]
    out = {}
    for key, src, k0, delta, k4c, xi, is_ajl in specs:
        res = solve_bare_regge_alpha(k0, delta, k4c, xi)
        entry = {"source": src, "kappa0": k0, "delta": delta, "K4_crit": k4c, "xi": xi, **res}
        if is_ajl:
            gn = math.sqrt(res["C4_tilde_regge"]) * (0.7235 ** 2) / (3.0 * math.sqrt(6.0) * 0.038)
            entry["ajl_closure_G_N_over_a2"] = gn
            entry["ajl_closure_lPl_over_a"] = math.sqrt(gn)
            entry["ajl_closure_a_over_lPl"] = 1.0 / math.sqrt(gn)
            entry["ajl_closure_R_over_a_N41_160k"] = (3.0 * res["C4_tilde_regge"] * 160000.0 / (8.0 * math.pi ** 2)) ** 0.25
        out[key] = entry
    return out


def main():
    t_start = time.time()
    m78 = load_module("exp_lp078_mod", EXP_DIR / "exp_lp078_large_volume_continuum_fss_living_210k_and_smeared_spin2_qrc.py")
    build_dir = pathlib.Path("/tmp/r3_07b_build")
    build_dir.mkdir(parents=True, exist_ok=True)
    so78, _ = m78.compile_c_engine(build_dir)

    print("=== Part 1 (m10): Spectral Dimension 16-Batch & Source Provenance Audit ===", flush=True)
    ds_audit = audit_ds_batches(m78, so78)
    for tag, info in ds_audit.items():
        print(f"  {tag:20s}: sha={info['nbr5_sha256_16']} N4={info['N4']} pk={info['peak_slice']} "
              f"dS40={info['mean_dS_40']:.4f} batches[min,max,sd]={info['per_batch_dS_40_min_max_sd']} "
              f"dS332={info['mean_dS_332']:.4f} src[:6]={info['first_12_sources'][:6]}", flush=True)

    print("\n=== Part 2 (R3-M1/M2): Exact 18-Replica Within-Replica vs Pooled Covariance Audit ===", flush=True)
    d78 = json.loads((RES_DIR / "exp_lp078_results.json").read_text())
    p64_map = {p["pt_id"]: p for p in d78["part1_route2_fss"]["tiers"]["64k"]}

    corridor_specs = [
        ("P2_372_018", 2, 3.72, 0.18, 1.057, 0.50),
        ("P3_385_015", 3, 3.85, 0.15, 1.071, 0.43),
    ]
    tier_specs = [
        ("32k", 32000.0, 80, 130, 55000, 3500000, 78100),
        ("64k", 64000.0, 100, 120, 85000, 6000000, 78200),
        ("128k", 128000.0, 120, 110, 135000, 10000000, 78300),
    ]

    jobs = []
    for tier, n4_tgt, T_sl, n_meas, steps_pm, therm_st, seed_base in tier_specs:
        for pt_id, pi, k0, delta, k4_init, r32_est in corridor_specs:
            if tier == "128k":
                p64 = p64_map[pt_id]
                k4_use = float(p64["K4_crit"])
                r32_use = float(max(0.15, p64["N32_over_N41"]))
            else:
                k4_use = k4_init
                r32_use = r32_est
            t_n41 = float(round(n4_tgt / (1.0 + r32_use)))
            eps_v = 0.05 / t_n41
            grp = f"{tier}_{pt_id[:2]}"
            for ri in range(3):
                jobs.append({
                    "so_path": str(so78), "group": grp, "tier": tier, "pt_id": pt_id,
                    "rep": ri, "T": T_sl, "kappa0": k0, "delta": delta,
                    "target_N41": t_n41, "eps_vol": eps_v, "K4_init": k4_use,
                    "n_meas": n_meas, "steps_per_meas": steps_pm, "therm_steps": therm_st,
                    "seed": seed_base + pi * 100 + ri * 17, "quick": False,
                })

    by_group = {}
    with ProcessPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(replica_worker, j): j for j in jobs}
        for fut in as_completed(futs):
            r = fut.result()
            by_group.setdefault(r["group"], []).append(r)
            wm = r["within_rep_ms"]
            print(
                f"  [{r['group']}] rep{r['rep']}: N4={r['N4_mean']:.0f} xi={r['xi_mean']:.3f} "
                f"K4={r['K4_crit']:.4f} R2={r['R2_cos3']:.3f} s0={r['s0_N41']:.3f} "
                f"within_aA2={wm['a_lPl_A2_eq']:.3f} (B2={wm['a_lPl_B2_eq']:.3f}) "
                f"Omax_b2={r['Omax_stats']['beta2']:.2f} BC={r['Omax_stats']['bc']:.3f} ({r['elapsed_s']}s)",
                flush=True,
            )

    groups_out = {}
    print("\n=== Pooled-Mean vs Within-Replica-Centered vs Per-Replica Summary ===", flush=True)
    for grp in ["32k_P2", "64k_P2", "128k_P2", "32k_P3", "64k_P3", "128k_P3"]:
        g = analyze_pooled_vs_within_centered(m78, by_group[grp])
        groups_out[grp] = g
        pm = g["pooled_mean_cov_078"]
        wc = g["within_centered_pooled_cov"]
        pr = g["per_replica_summary"]
        print(
            f"  {grp:7s}: pooled_aA2={pm['a_lPl_A2_eq']:.3f}+/-{pm['a_lPl_A2_se_loo']:.3f} "
            f"| within_centered_aA2={wc['a_lPl_A2_eq']:.3f} (B2={wc['a_lPl_B2_eq']:.3f}, Regge={wc['a_lPl_A2_regge']:.3f}) "
            f"| per_rep_A2={pr['a_lPl_A2_eq_list']} (mean={pr['a_lPl_A2_eq_mean']:.3f}+/-{pr['a_lPl_A2_eq_se']:.3f}) "
            f"| per_rep_R2={g['per_rep_R2_cos3']} (pooled={g['pooled_R2_cos3']:.3f})",
            flush=True,
        )

    final_out = {
        "script": "papers/07b_living_4d_simplicial_gravity/run_r3_within_replica_audit_07b.py",
        "elapsed_s": round(time.time() - t_start, 2),
        "part0_bare_regge_solver_benchmarks": compute_bare_regge_benchmarks(),
        "part1_ds_batch_provenance_m10": ds_audit,
        "part2_within_replica_fss_audit": groups_out,
    }
    OUT_PATH.write_text(json.dumps(sanitize_json(final_out), indent=2, allow_nan=False))
    print(f"\nSaved {OUT_PATH} in {final_out['elapsed_s']}s", flush=True)


if __name__ == "__main__":
    main()
