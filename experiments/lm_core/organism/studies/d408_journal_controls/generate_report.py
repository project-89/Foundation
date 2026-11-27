"""
Programmatic Report Generator, Audit Extractor, & Provenance Reconciliation Auditor
for Wave 5 Track 5E (`d408_journal_controls` — Four Distinct *Physical Review Research* Journal Controls `J1-J4`):
  - J1: Prospective nested-class inductive-bias & FS/power-map control (SU(2) subset U(2) subset SO(4) on E_+ vs E_-)
        + exploratory M7 cell-level (Q8_nc, D4_nc, comm) & involution-vs-order-4 distance diagnostics vs sweep-0 & Haar baselines
  - J2: Matched state-width & parameter-count (`D_T2=16, W=384, 960` params; SO(3) transports 3 of 4 coords/ch)
        SU2_ch4 vs SO3pad1_ch4 on 2T vs S_4 + train & held-out z-partner error rate and A_4 coset diagnostics
  - J3: Group tasks vs single fixed unstructured random order-24 Latin loop (`quasigroup_24`, non-isotopic to any group)
  - J4: Architecture-plus-rule exact feedforward bilinear Riemannian-GD ablation (`b = M(h) U(g)`, `o = W b`, zero EP relaxation)

Strict Engineering Hygiene:
  - 100% portable paths via `Path(__file__).resolve().parent` (zero hardcoded user paths).
  - Pure-Python `hashlib.sha256` (zero external `shasum` dependency for portability).
  - ZERO bare `assert` statements (all checks use explicit `_require(...)`, active under both `python3` and `python3 -O`).
  - All statistical tables, CIs, exact tie-perm p-values (decimal rounding to 12 places), Holm/BH/BY adjustments,
    and digests are computed programmatically from the locked artifacts, `PREREG_LOCK.json`, and `results_jcontrols.json`;
    every interpretive prose claim is guarded by explicit data-conditional `_require(...)` predicates.
  - Byte-identical `python3` vs `python3 -O` determinism verification (`MATCH=YES`) on `generate_report.py`.
"""
from __future__ import annotations

import datetime
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from scipy import integrate, stats

OUT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(OUT_ROOT))

from jcontrols_engine import (  # noqa: E402
    JournalControlTransportSystem,
    c2_to_r4_mat,
    compute_homomorphism_diagnostics,
    quat_to_mat4,
    random_haar_so,
    random_haar_u2,
    vec_normalize,
)
from jcontrols_tasks import (  # noqa: E402
    _require,
    make_2t_table,
    make_e_minus_table,
    make_e_plus_table,
    make_quasigroup24_table,
    make_s4_table,
    make_shared_codebook,
)

LOCK_PATH = OUT_ROOT / "PREREG_LOCK.json"
DEV_PATH = OUT_ROOT / "dev_sweep_jcontrols.json"
RES_PATH = OUT_ROOT / "results_jcontrols.json"
REPORT_PATH = OUT_ROOT / "REPORT.md"
EXTRACT_PATH = OUT_ROOT / "audit_extract.json"
PROV_LOG_PATH = OUT_ROOT / "provenance_check.log"

PINNED_ARCHIVE_DIGESTS = {
    "PREREG_LOCK.json": "3146b33fe0c3d4c22d50db6e6c222ec06441b7698e07659249e923c03c39f79e",
    "results_jcontrols.json": "1020ad2e91aa66cf249b25cb69b876fde2950db7c25025eff17365a20ab9e3e6",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def compute_sha256_table(filenames: list[str], overrides: dict[str, Path] | None = None) -> tuple[dict[str, str], str]:
    ov = overrides or {}
    hashes: dict[str, str] = {}
    lines: list[str] = []
    for fn in filenames:
        p = ov.get(fn, OUT_ROOT / fn)
        d = sha256_file(p)
        hashes[fn] = d
        lines.append(f"{d}  {fn}")
    return hashes, "\n".join(lines)


def exact_tie_perm_p(diffs: np.ndarray) -> tuple[int, int, float]:
    """Exact two-sided 2^m signed-rank permutation p-value (decimal rounding to 12 places)."""
    d = np.round(np.asarray(diffs, dtype=np.float64), 12)
    nz = d[d != 0.0]
    n = len(nz)
    if n == 0:
        return 1, 1, 1.0
    ranks = stats.rankdata(np.abs(nz))
    obs_w = min(float(np.sum(ranks[nz > 0])), float(np.sum(ranks[nz < 0])))
    tot = 1 << n
    masks = ((np.arange(tot)[:, None] >> np.arange(n)) & 1).astype(np.float64)
    w_pos = masks @ ranks
    w_tot = float(np.sum(ranks))
    w_min = np.minimum(w_pos, w_tot - w_pos)
    cnt = int(np.sum(w_min <= obs_w + 1e-12))
    return cnt, tot, cnt / float(tot)


def paired_summary(diffs: np.ndarray, boot_seed: int = 20261127, n_boot: int = 20000) -> dict:
    """Paired summary with mean, SD, t95, percentile boot95 (note: anti-conservative at n=15), signs, exact tie-perm p."""
    d = np.asarray(diffs, dtype=np.float64)
    n = len(d)
    mean_d = float(np.mean(d))
    sd_d = float(np.std(d, ddof=1)) if n > 1 else 0.0
    tc = float(stats.t.ppf(0.975, df=n - 1)) if n > 1 else 0.0
    half = tc * sd_d / np.sqrt(max(n, 1))
    rng = np.random.default_rng(boot_seed)
    idx = rng.integers(0, n, size=(n_boot, n))
    bmeans = np.mean(d[idx], axis=1)
    blo, bhi = float(np.quantile(bmeans, 0.025)), float(np.quantile(bmeans, 0.975))
    dr = np.round(d, 12)
    n_pos = int(np.sum(dr > 0.0))
    n_neg = int(np.sum(dr < 0.0))
    n_zero = int(np.sum(dr == 0.0))
    num, den, p = exact_tie_perm_p(d)
    return {
        "n": n,
        "mean_diff": mean_d,
        "sd_diff": sd_d,
        "t95_ci": [mean_d - half, mean_d + half],
        "boot95_ci": [blo, bhi],
        "n_pos": n_pos,
        "n_neg": n_neg,
        "n_zero": n_zero,
        "tie_perm_num": num,
        "tie_perm_den": den,
        "tie_perm_p_two_sided": p,
    }


def holm_adjust(p_map: dict[str, float]) -> dict[str, float]:
    keys = list(p_map.keys())
    m = len(keys)
    order = sorted(keys, key=lambda k: p_map[k])
    out = {}
    rmax = 0.0
    for rank, k in enumerate(order):
        adj = min(1.0, p_map[k] * (m - rank))
        rmax = max(rmax, adj)
        out[k] = float(rmax)
    return out


def by_adjust(p_map: dict[str, float]) -> dict[str, float]:
    """Benjamini-Yekutieli (2001) step-up FDR q-values valid under arbitrary dependence."""
    keys = list(p_map.keys())
    m = len(keys)
    c_m = sum(1.0 / float(j) for j in range(1, m + 1))
    order = sorted(keys, key=lambda k: p_map[k], reverse=True)
    out = {}
    rmin = 1.0
    for rev_i, k in enumerate(order):
        rank_1based = m - rev_i
        adj = min(1.0, float(p_map[k]) * m * c_m / float(rank_1based))
        rmin = min(rmin, adj)
        out[k] = float(rmin)
    return out


def sensitivity_suite(diffs: list[float], used_seeds: list[int]) -> dict:
    d = np.round(np.asarray(diffs, dtype=np.float64), 12)
    nz = d[d != 0.0]
    n_pos = int(np.sum(nz > 0))
    n_neg = int(np.sum(nz < 0))
    has_abs_ties = bool(len(np.unique(np.abs(d))) < len(d))
    has_zeros = bool(np.any(d == 0.0))
    pratt_method = "norm-approx" if (has_abs_ties or has_zeros) else "exact"
    sign_p = float(stats.binomtest(min(n_pos, n_neg), len(nz), 0.5, alternative="two-sided").pvalue) if len(nz) > 0 else 1.0
    pratt_p = float(stats.wilcoxon(d, zero_method="pratt", alternative="two-sided").pvalue) if len(nz) > 0 else 1.0
    if len(d) > 1 and np.std(d, ddof=1) > 0:
        t_p = float(stats.ttest_1samp(d, 0.0).pvalue)
    elif len(d) > 1 and abs(np.mean(d)) > 0:
        t_p = 0.0
    else:
        t_p = 1.0
    loo_ps = []
    for i in range(len(d)):
        _, _, lp = exact_tie_perm_p(np.delete(d, i))
        loo_ps.append((lp, int(used_seeds[i])))
    worst_p = max(x[0] for x in loo_ps) if loo_ps else 1.0
    worst_seeds = [s for lp, s in loo_ps if abs(lp - worst_p) < 1e-15]
    if len(worst_seeds) == len(used_seeds):
        seed_desc = f"any of all {len(worst_seeds)} seeds"
    elif len(worst_seeds) > 3:
        seed_desc = f"any of {len(worst_seeds)} seeds ({worst_seeds[0]}..)"
    else:
        seed_desc = ",".join(str(s) for s in worst_seeds)
    return {
        "sign_p": sign_p,
        "pratt_p": pratt_p,
        "pratt_method": pratt_method,
        "paired_t_p": t_p,
        "loo_worst_p": worst_p,
        "loo_worst_seeds": seed_desc,
    }


def fmt_p(p: float) -> str:
    return f"{p:.6g}"


def fmt_ci(ci: list[float] | None, dec: int = 3) -> str:
    if ci is None:
        return "n/a"
    return f"[{ci[0]:.{dec}f}, {ci[1]:.{dec}f}]"


def fmt_prop_ci(ci: list[float] | None, dec: int = 3) -> str:
    if ci is None:
        return "n/a"
    lo, hi = float(ci[0]), float(ci[1])
    clipped = (lo < 0.0) or (hi > 1.0)
    return f"[{max(0.0, lo):.{dec}f}, {min(1.0, hi):.{dec}f}]*" if clipped else f"[{lo:.{dec}f}, {hi:.{dec}f}]"


def _seed_mean_ci(vals: list[float]) -> tuple[float, list[float]]:
    x = np.array([v for v in vals if v is not None and not np.isnan(v)], dtype=np.float64)
    if len(x) == 0:
        return float("nan"), [float("nan"), float("nan")]
    m = float(np.mean(x))
    sd = float(np.std(x, ddof=1)) if len(x) > 1 else 0.0
    tc = float(stats.t.ppf(0.975, df=len(x) - 1)) if len(x) > 1 else 0.0
    h = tc * sd / np.sqrt(max(len(x), 1))
    return m, [m - h, m + h]


def lint_markdown_tables(text: str) -> list[str]:
    errors = []
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        if lines[i].startswith("|") and lines[i].endswith("|"):
            block = []
            start = i + 1
            while i < len(lines) and lines[i].startswith("|") and lines[i].endswith("|"):
                block.append(lines[i])
                i += 1
            if len(block) < 2:
                errors.append(f"Line {start}: table block has <2 rows")
                continue
            cols0 = len(block[0].split("|")) - 2
            for off, row in enumerate(block):
                c = len(row.split("|")) - 2
                if c != cols0:
                    errors.append(f"Line {start + off}: expected {cols0} cols, got {c}: {row[:80]}")
            sep = block[1].strip("|").split("|")
            for cell in sep:
                if not re.match(r"^\s*:?-{3,}:?\s*$", cell):
                    errors.append(f"Line {start + 1}: invalid separator cell '{cell}'")
        else:
            i += 1
    return errors


def compute_haar_and_sweep0_baselines(seeds: list[int], t_ep: np.ndarray, t_em: np.ndarray) -> dict:
    """Compute exact analytical SU(2) Haar baseline, deterministic MC Haar baselines (N=20000) for SU(2)/U(2)/SO(4),
    and exact paired sweep-0 initialization baselines reproducing `run_jcontrols.py` system seeds bit-for-bit."""
    I4 = np.eye(4, dtype=np.float64)
    su2_analytical, _ = integrate.quad(lambda th: np.sin(th / 2.0) * (np.sin(th) ** 2), 0.0, np.pi / 2.0)
    su2_analytical = float((8.0 / np.pi) * su2_analytical)

    rng = np.random.default_rng(2026112708)
    n_mc = 20000
    haar_mc: dict[str, float] = {}
    for arm in ("SU2_ch4", "U2_ch4", "SO4_ch4"):
        if arm == "SU2_ch4":
            q = vec_normalize(rng.standard_normal((n_mc, 4)))
            M = quat_to_mat4(q)
        elif arm == "U2_ch4":
            M = c2_to_r4_mat(random_haar_u2(rng, (n_mc,)))
        else:
            M = random_haar_so(rng, (n_mc,), 4)
        dp = np.linalg.norm(M - I4, axis=(-2, -1))
        dm = np.linalg.norm(M + I4, axis=(-2, -1))
        haar_mc[arm] = float(np.mean(np.minimum(dp, dm) / 2.0))

    # Exact paired sweep-0 init matching `run_jcontrols.py` line 262:
    # sys_seed = int(seed) * 1000 + N * 100 + g_tag * 17 + m_tag
    tables = {"E_plus": t_ep, "E_minus": t_em}
    sw0: dict[str, dict] = {}
    for mode in ("ep", "ff"):
        m_tag = 1 if mode == "ep" else 2
        sw0[mode] = {}
        for gname in ("E_plus", "E_minus"):
            g_tag = sum(ord(c) for c in gname)
            sw0[mode][gname] = {}
            for arm in ("SU2_ch4", "U2_ch4", "SO4_ch4"):
                inv_s, ord4_s = [], []
                for s in seeds:
                    cb = make_shared_codebook(s, 32)
                    sys_seed = int(s) * 1000 + 32 * 100 + g_tag * 17 + m_tag
                    sys0 = JournalControlTransportSystem(arm=arm, codebook=cb, seed=sys_seed, n_symbols=32, mode=mode)
                    hm = compute_homomorphism_diagnostics(sys0, tables[gname], gname)
                    inv_s.append(float(hm["inv_dist_pmI_mean"]))
                    ord4_s.append(float(hm["ord4_dist_pmI_mean"]))
                sw0[mode][gname][arm] = {"inv": inv_s, "ord4": ord4_s}

    return {
        "su2_analytical_haar": su2_analytical,
        "su2_max_pure_quat": float(math.sqrt(2.0)),
        "mc_n": n_mc,
        "haar_mc": haar_mc,
        "sweep0_paired": sw0,
    }


def extract_diagnostics(R: dict, D: dict, L: dict, t_ep: np.ndarray, t_em: np.ndarray) -> dict:
    seeds = [int(s) for s in R["fresh_seeds"]]
    raw = R["raw_runs"]
    sw_per_ep = int(D["sweeps"])
    eval_tol = float(L["relaxation_protocol"]["eval_tol"])

    def vec(mode: str, grp: str, arm: str, fn) -> np.ndarray:
        return np.array([fn([r for r in raw[mode][grp][arm] if r["seed"] == s][0]) for s in seeds], dtype=np.float64)

    # 1. Primary J1-J4 seed_diffs
    primary_seed_diffs = {}
    for k, v in R["primary_tests"].items():
        primary_seed_diffs[k] = {
            "used_seeds": [int(s) for s in v["used_seeds"]],
            "seed_diffs": [float(x) for x in v["seed_diffs"]],
            "mean_diff": float(v["mean_diff"]),
            "sd_diff": float(v["sd_diff"]),
            "t95_ci": [float(x) for x in v["t95_ci"]],
            "boot95_ci": [float(x) for x in v["boot95_ci"]],
            "median_diff": float(v["median_diff"]),
            "iqr_diff": [float(x) for x in v["iqr_diff"]],
            "n_pos": int(v["n_pos"]),
            "n_neg": int(v["n_neg"]),
            "n_zero": int(v["n_zero"]),
            "tie_perm_num": int(v["tie_perm_num"]),
            "tie_perm_den": int(v["tie_perm_den"]),
            "tie_perm_p_two_sided": float(v["tie_perm_p_two_sided"]),
            "holm_tie_perm_p_two_sided": float(v["holm_tie_perm_p_two_sided"]),
        }

    # 2. Per-seed arrays across ALL 30 (mode x task x arm) cells
    per_seed_cells: dict[str, dict] = {"ep": {}, "ff": {}}
    for mode in ("ep", "ff"):
        for g in ("E_plus", "E_minus", "2T", "S_4", "quasigroup_24"):
            arms = R["es32_arms"] if g in ("E_plus", "E_minus") else R["oct24_arms"]
            per_seed_cells[mode][g] = {}
            for arm in arms:
                cell = {
                    "seeds": seeds,
                    "train_acc": [float(x) for x in vec(mode, g, arm, lambda r: r["train_acc"])],
                    "ho_acc": [float(x) for x in vec(mode, g, arm, lambda r: r["ho_acc"])],
                    "ho_acc_mid": [float(x) for x in vec(mode, g, arm, lambda r: r["ho_acc_mid"])],
                }
                if g in ("E_plus", "E_minus", "2T"):
                    cell["ho_coset_acc"] = [float(x) for x in vec(mode, g, arm, lambda r: r["ho_axis_acc"])]
                    cell["ho_sgc"] = [float(x) for x in vec(mode, g, arm, lambda r: r["ho_sign_given_coset"])]
                    cell["ho_zpr"] = [float(x) for x in vec(mode, g, arm, lambda r: r["ho_z_partner_rate"])]
                    cell["train_coset_acc"] = [float(x) for x in vec(mode, g, arm, lambda r: r["train_coset_acc"])]
                    cell["train_sgc"] = [float(x) for x in vec(mode, g, arm, lambda r: r["train_sign_given_coset"])]
                    cell["train_zpr"] = [float(x) for x in vec(mode, g, arm, lambda r: r["train_z_partner_rate"])]
                if g in ("E_plus", "E_minus"):
                    for pt_k in ("Q8_nc", "D4_nc", "comm"):
                        cell[f"ho_{pt_k}_acc"] = [float(x) for x in vec(mode, g, arm, lambda r, k=pt_k: r["ho_pair_strata"][k]["acc"])]
                        cell[f"ho_{pt_k}_zpr"] = [float(x) for x in vec(mode, g, arm, lambda r, k=pt_k: r["ho_pair_strata"][k]["z_partner_rate"])]
                    cell["inv_dist_pmI_mean"] = [float(x) for x in vec(mode, g, arm, lambda r: r["homomorphism"]["inv_dist_pmI_mean"])]
                    cell["ord4_dist_pmI_mean"] = [float(x) for x in vec(mode, g, arm, lambda r: r["homomorphism"]["ord4_dist_pmI_mean"])]
                    cell["inv_dist_pmI_per_ch"] = [
                        [float(ch["inv_dist_pmI"]) for ch in [r for r in raw[mode][g][arm] if r["seed"] == s][0]["homomorphism"]["per_channel"]]
                        for s in seeds
                    ]
                    cell["ord4_dist_pmI_per_ch"] = [
                        [float(ch["ord4_dist_pmI"]) for ch in [r for r in raw[mode][g][arm] if r["seed"] == s][0]["homomorphism"]["per_channel"]]
                        for s in seeds
                    ]
                per_seed_cells[mode][g][arm] = cell

    # 3. M7 Cell-Level Stratification + Exploratory Involution-vs-Order-4 & Sweep-0 / Haar Baselines
    haar_sw0 = compute_haar_and_sweep0_baselines(seeds, t_ep, t_em)
    m7_summary = []
    inv_ord4_audit = []
    for mode in ("ep", "ff"):
        for g in ("E_plus", "E_minus"):
            for arm in R["es32_arms"]:
                c = per_seed_cells[mode][g][arm]
                inv_v = np.array(c["inv_dist_pmI_mean"], dtype=np.float64)
                o4_v = np.array(c["ord4_dist_pmI_mean"], dtype=np.float64)
                sw0_inv = np.array(haar_sw0["sweep0_paired"][mode][g][arm]["inv"], dtype=np.float64)
                sw0_o4 = np.array(haar_sw0["sweep0_paired"][mode][g][arm]["ord4"], dtype=np.float64)
                inv_ch = np.array(c["inv_dist_pmI_per_ch"], dtype=np.float64)   # (n_seeds, 4)
                o4_ch = np.array(c["ord4_dist_pmI_per_ch"], dtype=np.float64)   # (n_seeds, 4)
                def _det_seed(tag: str) -> int:
                    return int(hashlib.sha256(f"{mode}:{g}:{arm}:{tag}".encode("utf-8")).hexdigest()[:8], 16)
                st_io = paired_summary(inv_v - o4_v, boot_seed=_det_seed("io"))
                st_isw = paired_summary(inv_v - sw0_inv, boot_seed=_det_seed("isw"))
                st_osw = paired_summary(o4_v - sw0_o4, boot_seed=_det_seed("osw"))
                m7_summary.append({
                    "mode": mode, "group": g, "arm": arm,
                    "ho_acc": float(np.mean(c["ho_acc"])),
                    "ho_Q8_nc_acc": float(np.mean(c["ho_Q8_nc_acc"])),
                    "ho_Q8_nc_zpr": float(np.mean(c["ho_Q8_nc_zpr"])),
                    "ho_D4_nc_acc": float(np.mean(c["ho_D4_nc_acc"])),
                    "ho_D4_nc_zpr": float(np.mean(c["ho_D4_nc_zpr"])),
                    "ho_comm_acc": float(np.mean(c["ho_comm_acc"])),
                    "ho_comm_zpr": float(np.mean(c["ho_comm_zpr"])),
                    "inv_dist_pmI_mean": float(np.mean(inv_v)),
                    "ord4_dist_pmI_mean": float(np.mean(o4_v)),
                })
                inv_ord4_audit.append({
                    "mode": mode, "group": g, "arm": arm,
                    "haar_ref": haar_sw0["su2_analytical_haar"] if arm == "SU2_ch4" else haar_sw0["haar_mc"][arm],
                    "sw0_inv_mean": float(np.mean(sw0_inv)),
                    "sw0_ord4_mean": float(np.mean(sw0_o4)),
                    "inv_mean": float(np.mean(inv_v)),
                    "inv_min_ch_mean": float(np.mean(np.min(inv_ch, axis=1))),
                    "inv_max_ch_mean": float(np.mean(np.max(inv_ch, axis=1))),
                    "inv_ch_sd_mean": float(np.mean(np.std(inv_ch, axis=1, ddof=1))),
                    "ord4_mean": float(np.mean(o4_v)),
                    "ord4_min_ch_mean": float(np.mean(np.min(o4_ch, axis=1))),
                    "ord4_max_ch_mean": float(np.mean(np.max(o4_ch, axis=1))),
                    "ord4_ch_sd_mean": float(np.mean(np.std(o4_ch, axis=1, ddof=1))),
                    "inv_minus_sw0": st_isw,
                    "ord4_minus_sw0": st_osw,
                    "inv_minus_ord4": st_io,
                })

    # 3B. Post-Hoc J1 Simple Effects & Exact `ho = coset - zpr` Decomposition (EP & FF)
    j1_posthoc: dict[str, dict] = {}
    for mode in ("ep", "ff"):
        su2_em = per_seed_cells[mode]["E_minus"]["SU2_ch4"]
        u2_em = per_seed_cells[mode]["E_minus"]["U2_ch4"]
        su2_ep = per_seed_cells[mode]["E_plus"]["SU2_ch4"]
        u2_ep = per_seed_cells[mode]["E_plus"]["U2_ch4"]

        d_em_ho = np.array(su2_em["ho_acc"]) - np.array(u2_em["ho_acc"])
        d_ep_ho = np.array(su2_ep["ho_acc"]) - np.array(u2_ep["ho_acc"])
        d_j1_coset = (np.array(su2_em["ho_coset_acc"]) - np.array(u2_em["ho_coset_acc"])) - (
            np.array(su2_ep["ho_coset_acc"]) - np.array(u2_ep["ho_coset_acc"])
        )
        d_j1_neg_zpr = -(
            (np.array(su2_em["ho_zpr"]) - np.array(u2_em["ho_zpr"]))
            - (np.array(su2_ep["ho_zpr"]) - np.array(u2_ep["ho_zpr"]))
        )
        # Verify exact algebraic identity ho = coset - zpr seed-by-seed
        for cell_d, lbl in ((su2_em, "SU2/E-"), (u2_em, "U2/E-"), (su2_ep, "SU2/E+"), (u2_ep, "U2/E+")):
            max_id_err = float(np.max(np.abs(np.array(cell_d["ho_acc"]) - (np.array(cell_d["ho_coset_acc"]) - np.array(cell_d["ho_zpr"])))))
            _require(max_id_err < 1e-12, f"ho != coset - zpr on {mode} {lbl}: {max_id_err}")

        sgc_em = np.array(su2_em["ho_sgc"], dtype=np.float64)
        j1_posthoc[mode] = {
            "SU2_minus_U2_on_E_minus_ho": paired_summary(d_em_ho, boot_seed=40811 if mode == "ep" else 40821),
            "SU2_minus_U2_on_E_plus_ho": paired_summary(d_ep_ho, boot_seed=40812 if mode == "ep" else 40822),
            "J1_coset_component": paired_summary(d_j1_coset, boot_seed=40813 if mode == "ep" else 40823),
            "J1_neg_zpr_sign_component": paired_summary(d_j1_neg_zpr, boot_seed=40814 if mode == "ep" else 40824),
            "zpr_means": {
                "SU2_E_minus": float(np.mean(su2_em["ho_zpr"])),
                "U2_E_minus": float(np.mean(u2_em["ho_zpr"])),
                "SU2_E_plus": float(np.mean(su2_ep["ho_zpr"])),
                "U2_E_plus": float(np.mean(u2_ep["ho_zpr"])),
            },
            "coset_means": {
                "SU2_E_minus": float(np.mean(su2_em["ho_coset_acc"])),
                "U2_E_minus": float(np.mean(u2_em["ho_coset_acc"])),
                "SU2_E_plus": float(np.mean(su2_ep["ho_coset_acc"])),
                "U2_E_plus": float(np.mean(u2_ep["ho_coset_acc"])),
            },
            "SU2_E_minus_sgc_exact_one_count": int(np.sum(np.abs(sgc_em - 1.0) < 1e-12)),
            "SU2_E_minus_sgc_min": float(np.min(sgc_em)),
            "SU2_E_minus_sgc_mean": float(np.mean(sgc_em)),
        }

    # 3C. Benjamini-Yekutieli (BY) FDR sensitivity check on all pre-specified secondary tests
    sec_p_map = {k: float(v["tie_perm_p_two_sided"]) for k, v in R["secondary_tests"].items()}
    sec_by_q = by_adjust(sec_p_map)

    # 4. Joint same-channel homomorphism diagnostics with COMPLETE structural-impossibility flags
    # Exact algebraic impossibility as exact group homomorphism:
    #   - Faithful lift impossible: (E_plus, SU2/U2), (E_minus, SU2/U2/SO4), (2T, SO3pad1), (S_4, SU2)
    #   - Non-abelian quotient impossible: ALL arms on E_plus & E_minus (E_±/Z ≅ (Z_2)^4 is abelian),
    #     SU2 on 2T (every A_4 -> SU(2) kills V_4 and factors through abelian Z_3),
    #     SU2 on S_4 (every S_4 -> SU(2) factors through abelian sign character).
    joint_hom = []
    nonab_q_false_positives = []
    for mode in ("ep", "ff"):
        for g in ("E_plus", "E_minus", "2T", "S_4"):
            arms = R["es32_arms"] if g in ("E_plus", "E_minus") else R["oct24_arms"]
            for arm in arms:
                sub = raw[mode][g][arm]
                opt_m = [r["homomorphism"]["opt_gauge_rel_anti_res_mean"] for r in sub]
                opt_min = [r["homomorphism"]["opt_gauge_rel_anti_res_min"] for r in sub]
                best_comm = [r["homomorphism"]["best_channel_commutator_norm"] for r in sub]
                n_faith = sum(1 for r in sub if r["homomorphism"]["has_faithful_lift"])
                n_quot = sum(1 for r in sub if r["homomorphism"]["has_quotient_hom"])
                n_naq = sum(1 for r in sub if r["homomorphism"]["has_nonab_quotient_hom"])
                f_imp = bool(
                    (g in ("E_plus", "E_minus") and arm in ("SU2_ch4", "U2_ch4"))
                    or (g == "E_minus" and arm == "SO4_ch4")
                    or (g == "2T" and arm == "SO3pad1_ch4")
                    or (g == "S_4" and arm == "SU2_ch4")
                )
                naq_imp = bool(
                    g in ("E_plus", "E_minus")
                    or (g in ("2T", "S_4") and arm == "SU2_ch4")
                )
                if naq_imp and n_naq > 0:
                    for r in sub:
                        if r["homomorphism"]["has_nonab_quotient_hom"]:
                            for ch in r["homomorphism"]["per_channel"]:
                                if ch["is_nonab_quotient_hom"]:
                                    nonab_q_false_positives.append({
                                        "mode": mode, "group": g, "arm": arm,
                                        "seed": int(r["seed"]), "ch": int(ch["ch"]),
                                        "opt_res": float(ch["opt_gauge_rel_anti_res"]),
                                        "comm_norm": float(ch["commutator_norm"]),
                                        "center_trace": float(ch["center_trace"]) if ch["center_trace"] is not None else None,
                                    })
                wit_v = (
                    float(np.mean([r["homomorphism"]["best_channel_center_trace"] for r in sub]))
                    if g in ("E_plus", "E_minus", "2T")
                    else float(np.mean([r["homomorphism"]["best_channel_v4_dev_norm"] for r in sub]))
                )
                joint_hom.append({
                    "mode": mode, "group": g, "arm": arm, "n_seeds": len(sub),
                    "faithful_structurally_impossible": f_imp,
                    "nonab_quotient_structurally_impossible": naq_imp,
                    "opt_res_mean": float(np.mean(opt_m)),
                    "opt_res_best_ch_mean": float(np.mean(opt_min)),
                    "best_ch_witness_mean": wit_v,
                    "best_ch_comm_mean": float(np.mean(best_comm)),
                    "n_seeds_faithful_lift": int(n_faith),
                    "n_seeds_quotient_hom": int(n_quot),
                    "n_seeds_nonab_quotient_hom": int(n_naq),
                })

    # 5. Dev grid-edge flags (checking lr_W, lr_op, AND wd_W!) + Dev-vs-Fresh table
    dev_edge_flags: dict[str, dict] = {}
    dev_vs_fresh: list[dict] = []
    for skey, sdict in D["suites"].items():
        mode = "ep" if skey.endswith("_ep") else "ff"
        gpair = ("E_plus", "E_minus") if skey.startswith("es32") else ("2T", "S_4")
        dev_edge_flags[skey] = {}
        for arm, v in sdict.items():
            grid = v["grid"]
            hp = v["selected_hp"]
            edges = []
            if hp["lr_W"] == min(g["lr_W"] for g in grid): edges.append("min lr_W")
            if hp["lr_W"] == max(g["lr_W"] for g in grid): edges.append("max lr_W")
            if hp["lr_op"] == min(g["lr_op"] for g in grid): edges.append("min lr_op")
            if hp["lr_op"] == max(g["lr_op"] for g in grid): edges.append("max lr_op")
            if hp["wd_W"] == min(g["wd_W"] for g in grid): edges.append("min wd_W")
            if hp["wd_W"] == max(g["wd_W"] for g in grid): edges.append("max wd_W")
            dev_edge_flags[skey][arm] = {
                "cfg_idx": int(v["selected_cfg_idx"]),
                "is_edge": len(edges) > 0,
                "edge_desc": ", ".join(edges) if edges else "marginally interior",
            }
            g1, g2 = gpair
            fr1_m, fr1_ci = _seed_mean_ci(per_seed_cells[mode][g1][arm]["ho_acc"])
            fr2_m, fr2_ci = _seed_mean_ci(per_seed_cells[mode][g2][arm]["ho_acc"])
            d1 = float(v[f"selected_dev_ho_{g1}"])
            d2 = float(v[f"selected_dev_ho_{g2}"])
            dev_vs_fresh.append({
                "suite": skey, "mode": mode, "arm": arm, "cfg_idx": int(v["selected_cfg_idx"]),
                "g1": g1, "dev_g1": d1, "fresh_g1": fr1_m, "fresh_g1_t95": fr1_ci, "delta_g1": fr1_m - d1,
                "g2": g2, "dev_g2": d2, "fresh_g2": fr2_m, "fresh_g2_t95": fr2_ci, "delta_g2": fr2_m - d2,
            })

    # 6. Cap-hit, eval-residual & manifold summary across ALL 450 fresh episodes
    cap_eval_rows = []
    all_orth, all_det, all_u, all_u2, all_pad = [], [], [], [], []
    ep_eval_res = []
    for mode in ("ep", "ff"):
        for g in ("E_plus", "E_minus", "2T", "S_4", "quasigroup_24"):
            arms = R["es32_arms"] if g in ("E_plus", "E_minus") else R["oct24_arms"]
            for arm in arms:
                sub = raw[mode][g][arm]
                fc = int(sum(r["free_cap_hits"] for r in sub))
                nc = int(sum(r["nudge_cap_hits"] for r in sub))
                tot_sw = len(sub) * sw_per_ep
                unconv = int(sum(1 for r in sub if r["eval_res_max"] >= eval_tol))
                max_er = float(max(r["eval_res_max"] for r in sub))
                if mode == "ep":
                    ep_eval_res.append(max_er)
                for r in sub:
                    mi = r["manifold"]
                    all_orth.append(float(mi["max_orth_err"]))
                    all_det.append(float(mi["max_det_err"]))
                    all_u.append(float(mi["max_u_norm_err"]))
                    if mi["max_u2_unitary_err"] is not None:
                        all_u2.append(float(mi["max_u2_unitary_err"]))
                    if mi["max_so3pad1_pad_err"] is not None:
                        all_pad.append(float(mi["max_so3pad1_pad_err"]))
                cap_eval_rows.append({
                    "mode": mode, "group": g, "arm": arm,
                    "n_episodes": len(sub), "total_sweeps": tot_sw,
                    "free_cap_hits": fc, "nudge_cap_hits": nc,
                    "cap_hits_per_100_sweeps": 100.0 * (fc + nc) / float(tot_sw),
                    "unconv_eval_episodes": unconv, "max_eval_res": max_er,
                })

    all_manifold = {
        "n_total_episodes": len(all_orth),
        "n_ep_episodes": sum(x["n_episodes"] for x in cap_eval_rows if x["mode"] == "ep"),
        "n_ff_episodes": sum(x["n_episodes"] for x in cap_eval_rows if x["mode"] == "ff"),
        "total_ep_sweeps": sum(x["total_sweeps"] for x in cap_eval_rows if x["mode"] == "ep"),
        "total_ep_cap_hits": sum(x["free_cap_hits"] + x["nudge_cap_hits"] for x in cap_eval_rows if x["mode"] == "ep"),
        "ep_unconv_eval": sum(x["unconv_eval_episodes"] for x in cap_eval_rows if x["mode"] == "ep"),
        "max_ep_eval_res": float(max(ep_eval_res)),
        "max_orth_err": float(max(all_orth)),
        "max_det_err": float(max(all_det)),
        "max_u_norm_err": float(max(all_u)),
        "max_u2_unitary_err": float(max(all_u2)) if all_u2 else None,
        "max_so3pad1_pad_err": float(max(all_pad)) if all_pad else None,
    }

    return {
        "primary_seed_diffs": primary_seed_diffs,
        "secondary_by_q": sec_by_q,
        "per_seed_cells": per_seed_cells,
        "m7_pair_stratification": m7_summary,
        "haar_and_sweep0_baselines": {
            "su2_analytical_haar": haar_sw0["su2_analytical_haar"],
            "su2_max_pure_quat": haar_sw0["su2_max_pure_quat"],
            "mc_n": haar_sw0["mc_n"],
            "haar_mc": haar_sw0["haar_mc"],
        },
        "inv_vs_ord4_exploratory_audit": inv_ord4_audit,
        "j1_posthoc_decomposition": j1_posthoc,
        "joint_per_channel_hom": joint_hom,
        "nonab_quotient_false_positives": nonab_q_false_positives,
        "dev_edge_flags": dev_edge_flags,
        "dev_vs_fresh": dev_vs_fresh,
        "cap_eval_breakdown": cap_eval_rows,
        "all_manifold_summary": all_manifold,
    }


def reconcile_primary_from_raw(R: dict) -> tuple[list[str], dict[str, dict]]:
    seeds = R["fresh_seeds"]
    raw = R["raw_runs"]

    def V(mode: str, grp: str, arm: str, fn) -> np.ndarray:
        return np.array([fn([r for r in raw[mode][grp][arm] if r["seed"] == s][0]) for s in seeds], dtype=np.float64)

    rebuilt_diffs = {
        "J1_ProspectiveDyson_SU2_vs_U2_Eminus_vs_Eplus_EP": (
            (V("ep", "E_minus", "SU2_ch4", lambda r: r["ho_acc"]) - V("ep", "E_minus", "U2_ch4", lambda r: r["ho_acc"]))
            - (V("ep", "E_plus", "SU2_ch4", lambda r: r["ho_acc"]) - V("ep", "E_plus", "U2_ch4", lambda r: r["ho_acc"]))
        ),
        "J2_WidthMatched_SU2_vs_SO3pad1_2T_vs_S4_EP": (
            (V("ep", "2T", "SU2_ch4", lambda r: r["ho_acc"]) - V("ep", "2T", "SO3pad1_ch4", lambda r: r["ho_acc"]))
            - (V("ep", "S_4", "SU2_ch4", lambda r: r["ho_acc"]) - V("ep", "S_4", "SO3pad1_ch4", lambda r: r["ho_acc"]))
        ),
        "J3_GroupVsQuasigroup_SO4_mean2TS4_minus_Q24_EP": (
            0.5 * (V("ep", "2T", "SO4_ch4", lambda r: r["ho_acc"]) + V("ep", "S_4", "SO4_ch4", lambda r: r["ho_acc"]))
            - V("ep", "quasigroup_24", "SO4_ch4", lambda r: r["ho_acc"])
        ),
        "J4_Feedforward_SU2_vs_SO3pad1_2T_vs_S4_FF": (
            (V("ff", "2T", "SU2_ch4", lambda r: r["ho_acc"]) - V("ff", "2T", "SO3pad1_ch4", lambda r: r["ho_acc"]))
            - (V("ff", "S_4", "SU2_ch4", lambda r: r["ho_acc"]) - V("ff", "S_4", "SO3pad1_ch4", lambda r: r["ho_acc"]))
        ),
    }
    p_map = {}
    rebuilt = {}
    for k, arr in rebuilt_diffs.items():
        stored = R["primary_tests"][k]
        _require(len(arr) == stored["n_seeds"], f"Seed count mismatch on {k}")
        _require(float(np.max(np.abs(arr - np.array(stored["seed_diffs"])))) < 1e-12, f"Diff vector mismatch on {k}")
        num, den, p = exact_tie_perm_p(arr)
        _require(num == stored["tie_perm_num"] and den == stored["tie_perm_den"], f"Tie-perm mismatch on {k}")
        p_map[k] = p
        rebuilt[k] = {"diffs": arr.tolist(), "used_seeds": [int(s) for s in seeds], "num": num, "den": den, "p": p}
    holm_p = holm_adjust(p_map)
    for k in rebuilt:
        _require(abs(holm_p[k] - R["primary_tests"][k]["holm_tie_perm_p_two_sided"]) < 1e-12, f"Holm mismatch on {k}")
        rebuilt[k]["holm_p"] = holm_p[k]
        rebuilt[k]["sens"] = sensitivity_suite(rebuilt[k]["diffs"], rebuilt[k]["used_seeds"])
    return [
        "PASS [primary_reconcile]: all 4 primary hypotheses (J1-J4) rebuilt from raw_runs and matched to results_jcontrols.json bit-for-bit (exact tie-perm decimal rounding to 12 places + Holm)"
    ], rebuilt


def build_report(R: dict, D: dict, L: dict, rebuilt: dict, alg_meta: dict, ext: dict, hashes: dict, shasum_raw: str) -> str:
    lines: list[str] = []
    add = lines.append

    gc_cos_thr = float(L["gradcheck_thresholds"]["min_cosine"])
    gc_rel_thr = float(L["gradcheck_thresholds"]["max_rel_err"])
    eval_tol = float(L["relaxation_protocol"]["eval_tol"])
    n_fresh = int(L["n_fresh_seeds"])
    f_lo, f_hi = int(L["fresh_seeds"][0]), int(L["fresh_seeds"][-1])
    d_lo, d_hi = int(D["dev_seeds"][0]), int(D["dev_seeds"][-1])
    n_locked = len(L["code_and_dev_sha256"])
    m_prim = len(R["primary_tests"])

    t_lock_dt = datetime.datetime.strptime(L["locked_at_utc"], "%Y-%m-%dT%H:%M:%SZ")
    t_start_dt = datetime.datetime.strptime(R["start_utc"], "%Y-%m-%dT%H:%M:%SZ")
    lock_to_start_sec = int((t_start_dt - t_lock_dt).total_seconds())

    pc24 = R["param_counts"]["N24"]
    pc32 = R["param_counts"]["N32"]
    mq24 = alg_meta["quasigroup_24"]
    m_all = ext["all_manifold_summary"]
    sec = R["secondary_tests"]
    sec_by = ext["secondary_by_q"]
    j1_ph_ep = ext["j1_posthoc_decomposition"]["ep"]
    j1_ph_ff = ext["j1_posthoc_decomposition"]["ff"]
    haar_info = ext["haar_and_sweep0_baselines"]
    io_lu = {(r["mode"], r["group"], r["arm"]): r for r in ext["inv_vs_ord4_exploratory_audit"]}

    d_t2_24 = int(pc24["SU2_ch4"]["t2_real_dim"])
    w_p_24 = int(pc24["SU2_ch4"]["w_params"])
    tot_p_24 = int(pc24["SU2_ch4"]["total_params"])
    _require(
        int(pc24["SO3pad1_ch4"]["t2_real_dim"]) == d_t2_24
        and int(pc24["SO3pad1_ch4"]["w_params"]) == w_p_24
        and int(pc24["SO3pad1_ch4"]["total_params"]) == tot_p_24,
        "SU2_ch4 vs SO3pad1_ch4 parameter count mismatch!",
    )

    prim_keys = [
        ("J1", "J1_ProspectiveDyson_SU2_vs_U2_Eminus_vs_Eplus_EP", "Nested-class inductive-bias & FS/power-map crossover (`SU(2) ⊂ U(2)`): `(SU2 - U2)_{E-} - (SU2 - U2)_{E+}` (EP)"),
        ("J2", "J2_WidthMatched_SU2_vs_SO3pad1_2T_vs_S4_EP",       f"Matched state-width & param-count (`D={d_t2_24}, W={w_p_24}, {tot_p_24}` params) covering crossover: `(SU2 - SO3pad1)_{{2T}} - (SU2 - SO3pad1)_{{S_4}}` (EP)"),
        ("J3", "J3_GroupVsQuasigroup_SO4_mean2TS4_minus_Q24_EP",   "Group tasks vs single fixed unstructured random loop (`quasigroup_24`): `0.5*(2T + S_4) - quasigroup_24` on `SO4_ch4` (EP)"),
        ("J4", "J4_Feedforward_SU2_vs_SO3pad1_2T_vs_S4_FF",        "Architecture-plus-rule feedforward bilinear Riemannian-GD ablation (zero EP relaxation): `(SU2 - SO3pad1)_{2T} - (SU2 - SO3pad1)_{S_4}` (FF)"),
    ]

    # --- Data-conditional guards for EVERY interpretive claim (B7) ---
    gc_pass_list = [
        g for g in R["gradchecks"]
        if min(v["cosine"] for v in g["blocks"].values()) >= gc_cos_thr
        and max(v["rel_err"] for v in g["blocks"].values()) <= gc_rel_thr
    ]
    gc_fail_list = [g for g in R["gradchecks"] if g not in gc_pass_list]
    _require(
        len(gc_fail_list) == 1
        and gc_fail_list[0]["arm"] == "SO4_ch4"
        and gc_fail_list[0]["mode"] == "ff"
        and gc_fail_list[0]["checkpoint"] == "adapted_ff_E_plus_s401"
        and gc_fail_list[0]["regime"] == "ff_exact",
        f"Unexpected gradcheck failure set: {[(g['arm'], g['mode'], g['checkpoint'], g['regime']) for g in gc_fail_list]}",
    )
    _require(
        m_all["total_ep_cap_hits"] == 0 and m_all["ep_unconv_eval"] == 0,
        f"Unexpected EP cap hits ({m_all['total_ep_cap_hits']}) or unconverged evals ({m_all['ep_unconv_eval']})",
    )
    for _, pk, _ in prim_keys:
        _require(bool(R["primary_tests"][pk]["holm_tie_perm_reject_005"]), f"Expected Holm rejection on {pk}")
    _require(
        j1_ph_ep["SU2_minus_U2_on_E_minus_ho"]["mean_diff"] > 0.0
        and j1_ph_ep["SU2_minus_U2_on_E_minus_ho"]["tie_perm_p_two_sided"] < 0.05
        and j1_ph_ep["SU2_minus_U2_on_E_plus_ho"]["mean_diff"] < 0.0
        and j1_ph_ep["SU2_minus_U2_on_E_plus_ho"]["tie_perm_p_two_sided"] < 0.05,
        "J1 EP disordinal simple-effect guard failed",
    )
    _require(
        sec["J1s_EP_U2_vs_SO4_Eminus_vs_Eplus"]["bh_fdr_q_tie_perm"] >= 0.05
        and sec["J1s_EP_U2_vs_SO4_Eminus_vs_Eplus"]["t95_ci"][0] < 0.0 < sec["J1s_EP_U2_vs_SO4_Eminus_vs_Eplus"]["t95_ci"][1]
        and sec["J1s_EP_U2_vs_SO4_Eminus_vs_Eplus"]["boot95_ci"][0] > 0.0,
        "U2 vs SO4 unresolved / t95-vs-boot95 guard failed",
    )
    # Guard F3: all 12 cells contract involutions; ONLY SU2/E_minus (EP & FF) leave order-4 uncontracted;
    # and under Holm-36 across all 36 tests in §2C, ONLY the two E_minus inv-ord4 gaps survive.
    p36_map = {}
    for r in ext["inv_vs_ord4_exploratory_audit"]:
        kb = f"{r['mode']}:{r['group']}:{r['arm']}"
        p36_map[f"{kb}:inv-sw0"] = float(r["inv_minus_sw0"]["tie_perm_p_two_sided"])
        p36_map[f"{kb}:ord4-sw0"] = float(r["ord4_minus_sw0"]["tie_perm_p_two_sided"])
        p36_map[f"{kb}:inv-ord4"] = float(r["inv_minus_ord4"]["tie_perm_p_two_sided"])
    holm36 = holm_adjust(p36_map)
    inv_ord4_h36_surv = sorted(k for k, v in holm36.items() if k.endswith(":inv-ord4") and v < 0.05)
    ord4_noncontract = sorted(
        (r["mode"], r["group"], r["arm"])
        for r in ext["inv_vs_ord4_exploratory_audit"]
        if r["ord4_minus_sw0"]["mean_diff"] > 0.0
    )
    _require(
        all(r["inv_minus_sw0"]["mean_diff"] < 0.0 for r in ext["inv_vs_ord4_exploratory_audit"])
        and ord4_noncontract == [("ep", "E_minus", "SU2_ch4"), ("ff", "E_minus", "SU2_ch4")]
        and inv_ord4_h36_surv == ["ep:E_minus:SU2_ch4:inv-ord4", "ff:E_minus:SU2_ch4:inv-ord4"]
        and io_lu[("ep", "E_plus", "SU2_ch4")]["inv_minus_ord4"]["mean_diff"] < 0.0
        and io_lu[("ep", "E_minus", "SU2_ch4")]["inv_minus_ord4"]["mean_diff"] < 0.0,
        f"SU2/E_minus order-4 non-contraction & Holm-36 guard failed: nc={ord4_noncontract}, surv={inv_ord4_h36_surv}",
    )
    bh_only_fail_by = sorted(
        k for k, v in sec.items()
        if v["bh_fdr_q_tie_perm"] < 0.05 and sec_by[k] >= 0.05
    )
    _require(
        bh_only_fail_by == ["J3s_EP_SO4_Q24_minus_chance24", "J4s_FF_SU2_vs_U2_Eminus_vs_Eplus"],
        f"Unexpected BH-only / fail-BY set: {bh_only_fail_by}",
    )
    _require(
        sec["J4s_FF_2T_SU2_vs_SO3pad1_ho"]["bh_fdr_q_tie_perm"] >= 0.05
        and sec["J2s_EP_2T_SU2_vs_SO3pad1_ho"]["bh_fdr_q_tie_perm"] < 0.05
        and sec["J2s_EP_S4_SO3pad1_vs_SU2_ho"]["bh_fdr_q_tie_perm"] < 0.05,
        "J2 crossover vs J4 interaction guard failed",
    )
    _require(
        sec["J3s_EP_SO4_Q24_minus_chance24"]["mean_diff"] < 0.0
        and sec["J3s_EP_SO4_Q24_minus_chance24"]["bh_fdr_q_tie_perm"] < 0.05,
        "J3 SO4 EP below-1/24 guard failed",
    )
    _require(
        len(ext["nonab_quotient_false_positives"]) == 1
        and ext["nonab_quotient_false_positives"][0]["mode"] == "ep"
        and ext["nonab_quotient_false_positives"][0]["group"] == "E_plus"
        and ext["nonab_quotient_false_positives"][0]["arm"] == "SO4_ch4",
        f"Unexpected nonab quotient false-positive set: {ext['nonab_quotient_false_positives']}",
    )

    n_gc_tot = len(R["gradchecks"])
    n_gc_pass = len(gc_pass_list)
    n_ep_gc_tot = sum(1 for g in R["gradchecks"] if g["mode"] == "ep")
    n_ep_gc_pass = sum(1 for g in gc_pass_list if g["mode"] == "ep")
    n_ff_gc_tot = sum(1 for g in R["gradchecks"] if g["mode"] == "ff")
    n_ff_gc_pass = sum(1 for g in gc_pass_list if g["mode"] == "ff")
    min_gc_cos = min(min(v["cosine"] for v in g["blocks"].values()) for g in gc_pass_list)
    max_gc_rel = max(max(v["rel_err"] for v in g["blocks"].values()) for g in gc_pass_list)
    gc_f0 = gc_fail_list[0]
    ep_s401_ff = [r for r in R["raw_runs"]["ff"]["E_plus"]["SO4_ch4"] if r["seed"] == f_lo][0]

    ep_edges = sum(1 for sk in ("es32_ep", "oct24_ep") for v in ext["dev_edge_flags"][sk].values() if v["is_edge"])
    ff_edges = sum(1 for sk in ("es32_ff", "oct24_ff") for v in ext["dev_edge_flags"][sk].values() if v["is_edge"])
    ep_n_arms = sum(len(ext["dev_edge_flags"][sk]) for sk in ("es32_ep", "oct24_ep"))
    ff_n_arms = sum(len(ext["dev_edge_flags"][sk]) for sk in ("es32_ff", "oct24_ff"))
    ff_edge_list = [
        f"`{sk}/{arm}` (cfg {v['cfg_idx']}: {v['edge_desc']})"
        for sk in ("es32_ff", "oct24_ff")
        for arm, v in ext["dev_edge_flags"][sk].items()
        if v["is_edge"]
    ]
    fp0 = ext["nonab_quotient_false_positives"][0]
    hm_lu = {(h["mode"], h["group"], h["arm"]): h for h in ext["joint_per_channel_hom"]}
    su2_e_opt_min = min(hm_lu[(m, g, "SU2_ch4")]["opt_res_best_ch_mean"] for m in ("ep", "ff") for g in ("E_plus", "E_minus"))
    su2_e_opt_max = max(hm_lu[(m, g, "SU2_ch4")]["opt_res_best_ch_mean"] for m in ("ep", "ff") for g in ("E_plus", "E_minus"))
    su2_em_ep_opt = hm_lu[("ep", "E_minus", "SU2_ch4")]["opt_res_best_ch_mean"]
    su2_em_ff_opt = hm_lu[("ff", "E_minus", "SU2_ch4")]["opt_res_best_ch_mean"]
    q8_ho_ep_mean = float(np.mean([r["ho_pair_strata"]["Q8_nc"]["n"] for r in R["raw_runs"]["ep"]["E_plus"]["SU2_ch4"]]))
    u2_dvf = {(r["suite"], r["arm"]): r for r in ext["dev_vs_fresh"]}
    u2_sh_ep1 = u2_dvf[("es32_ep", "U2_ch4")]["delta_g1"]
    u2_sh_ff1 = u2_dvf[("es32_ff", "U2_ch4")]["delta_g1"]
    u2_sh_ff2 = u2_dvf[("es32_ff", "U2_ch4")]["delta_g2"]

    # =========================================================================
    # Header & Executive Summary
    # =========================================================================
    add("# Wave 5 Track 5E (`d408_journal_controls`): Four Distinct Pre-Registered *Physical Review Research* Journal Controls (`J1–J4`)")
    add("")
    add(
        f"> **Provenance & Scope:** Classical Lie-group transport systems on matched `4 × ℝ^4` state width (`D_T2 = {d_t2_24}`, `S^3` inputs) adapted across `{D['sweeps']}` full-batch sweeps "
        f"under BOTH supervised target-nudged two-phase symmetric Equilibrium Propagation (`ep`) and an architecture-plus-rule exact feedforward bilinear Riemannian gradient-descent ablation (`ff`, `b = M(h) U(g)`, `o = W b`, zero iterative relaxation). "
        f"Executed on strictly `1` single-threaded CPU process (`sys.flags.optimize = {R['sys_flags_optimize']}` recorded directly in `results_jcontrols.json`; `PREREG_LOCK.json` created `{lock_to_start_sec}s` before fresh cohort start, verified bit-for-bit at start and end). "
        f"All statistical tables, CIs, exact tie-perm p-values (decimal rounding to 12 places), Holm/BH/BY adjustments, and SHA-256 digests are computed programmatically from the `{n_locked}` locked artifacts, `PREREG_LOCK.json`, and `results_jcontrols.json`; key interpretive claims are guarded by data-conditional `_require(...)` predicates in `build_report`; the rival table, algebraic constants, calibration history and attestations are human-authored discussion."
    )
    add("")

    add(f"## Executive Summary of All Four Distinct Pre-Registered Controls (`J1–J4`, `n = {n_fresh}` Fresh Seeds `{f_lo}–{f_hi}`, Holm `m = {m_prim}`)")
    add("")
    for pid, k, desc in prim_keys:
        t = R["primary_tests"][k]
        st_lbl = "REJECT (Holm alpha=0.05)" if t["holm_tie_perm_reject_005"] else "FAIL TO REJECT"
        add(
            f"- **{pid} (`{st_lbl}`):** {desc} -> "
            f"`mean = {t['mean_diff']:+.4f} +/- {t['sd_diff']:.4f}`, `t95 {fmt_ci(t['t95_ci'], 4)}`, `boot95 {fmt_ci(t['boot95_ci'], 4)}`, "
            f"signs `{t['n_pos']}/{t['n_neg']}/{t['n_zero']}`, exact tie-perm `p = {fmt_p(t['tie_perm_p_two_sided'])}`, **Holm `p = {fmt_p(t['holm_tie_perm_p_two_sided'])}`**."
        )
    add("")
    add(
        f"**Core mechanistic takeaway (data-conditional summary; full exploratory diagnostics in §2B–§2D):** "
        f"Because `SU(2) ⊂ U(2) ⊂ SO(4)` as exact real `4×4` matrices with shared `U` and `W`, `SU2_ch4`'s function class is a **strict subset** of `U2_ch4`'s. "
        f"Yet in `J1`, the subgroup `SU2_ch4` beats its own supergroup `U2_ch4` on `E_-` (post-hoc simple effect `{j1_ph_ep['SU2_minus_U2_on_E_minus_ho']['mean_diff']:+.4f}`, signs `{j1_ph_ep['SU2_minus_U2_on_E_minus_ho']['n_pos']}/{j1_ph_ep['SU2_minus_U2_on_E_minus_ho']['n_neg']}/{j1_ph_ep['SU2_minus_U2_on_E_minus_ho']['n_zero']}`, exact `p = {fmt_p(j1_ph_ep['SU2_minus_U2_on_E_minus_ho']['tie_perm_p_two_sided'])}`) while trailing on `E_+` (`{j1_ph_ep['SU2_minus_U2_on_E_plus_ho']['mean_diff']:+.4f}`, `{j1_ph_ep['SU2_minus_U2_on_E_plus_ho']['n_pos']}/{j1_ph_ep['SU2_minus_U2_on_E_plus_ho']['n_neg']}/{j1_ph_ep['SU2_minus_U2_on_E_plus_ho']['n_zero']}`, exact `p = {fmt_p(j1_ph_ep['SU2_minus_U2_on_E_plus_ho']['tie_perm_p_two_sided'])}`) — "
        f"an **optimization / implicit geometric inductive-bias effect** where roughly half the interaction comes from exact central-sign resolution (`ho_sign_given_coset = 1.000` on `{j1_ph_ep['SU2_E_minus_sgc_exact_one_count']}/{n_fresh}` EP seeds and `{j1_ph_ff['SU2_E_minus_sgc_exact_one_count']}/{n_fresh}` FF seeds on `E_-`). "
        f"Across the three-arm chain, `SU2_ch4` differs from both `U2_ch4` and `SO4_ch4`, whereas `U2_ch4` vs. `SO4_ch4` is unresolved (EP `q_BH = {fmt_p(sec['J1s_EP_U2_vs_SO4_Eminus_vs_Eplus']['bh_fdr_q_tie_perm'])}`, `q_BY = {fmt_p(sec_by['J1s_EP_U2_vs_SO4_Eminus_vs_Eplus'])}`)."
    )
    add("")

    add("### Required Qualifications")
    add("")
    add(
        f"1. **Matched state width & parameter count vs. effective `h`-modulated width (`J2`/`J4`) and nested classes (`J1`):** "
        f"In `J2`/`J4`, `SU2_ch4` and `SO3pad1_ch4` match on state width (`D_T2 = {d_t2_24}`), readout `W` (`{w_p_24}`), `U` DOF (`{pc24['SU2_ch4']['u_dof_per_sym']}`/sym), Lie dim (`{pc24['SU2_ch4']['r_lie_dim_per_sym']}`), rank (`{pc24['SU2_ch4']['max_torus_rank']}`), and total parameter count (`{tot_p_24}` vs. `{tot_p_24}`). "
        f"However, `diag(R, 1)` leaves the 4th coordinate of each channel unmodulated by `h`, so `SO(3)` transports `3` of `4` coordinates per channel (effective `h`-modulated width `12` vs. `16`, unavoidable since every faithful 4D real representation of `SO(3)` decomposes as `3 ⊕ 1`). `J2` confirms embeddability theory at matched state width (`2T ⊂ SU(2)`, `S_4 ⊂ SO(3)`), not `H_type`. "
        f"In `J1`, `SU(2) ⊂ U(2) ⊂ SO(4)` is an exact set-theoretic subgroup chain on `ℝ^4` (`W = {pc32['SU2_ch4']['w_params']}` matched; Lie dims `{pc32['SU2_ch4']['r_lie_dim_per_sym']} < {pc32['U2_ch4']['r_lie_dim_per_sym']} < {pc32['SO4_ch4']['r_lie_dim_per_sym']}`): `SU(2)` and `U(2)` are matched on non-embeddability (zero non-abelian homomorphism from `E_±`, verified via irrep spectrum `1^16 + 4^1`), while the `SO4` (`ℝ`) leg is already predicted by faithful embeddability `H_emb` (`E_+ ↪ SO(4)`, `E_- ⊄ SO(4)`)."
    )
    add(
        f"2. **`H_type` vs. `H_pow` equivalence on `E_±` & non-homomorphic `SU2` mechanism:** "
        f"Within the isoclinic, character-table-identical pair `E_±`, Frobenius–Schur sign (`FS = ±1`), involution count (`19` vs. `11`), square roots of `z` (`12` vs. `20`), and intercalate count (`4,864` vs. `2,816`) are **one mathematical invariant**; therefore `H_type` (Frobenius–Schur / power-map compatibility via commutant geometry) and `H_pow` (global power-map / involution scarcity) cannot be separated by `E_±` group-level comparisons alone. "
        f"Moreover, `SU2_ch4`'s `E_-` win is non-homomorphic (best-channel `opt_res = {su2_em_ep_opt:.3f}` EP / `{su2_em_ff_opt:.3f}` FF; range `{su2_e_opt_min:.3f}–{su2_e_opt_max:.3f}` across `E_±`), so parameter-space homomorphism diagnostics cannot explain it; the mechanism acts in function space."
    )
    j4_prim = R["primary_tests"]["J4_Feedforward_SU2_vs_SO3pad1_2T_vs_S4_FF"]
    j4_2t_sec = sec["J4s_FF_2T_SU2_vs_SO3pad1_ho"]
    add(
        f"3. **`J3` scope & `J4` architecture-plus-rule scope:** "
        f"`J3` compares two groups against a **single fixed unstructured random loop** (`quasigroup_24`, never seen during dev tuning, inheriting `2T`/`S_4` hyperparameters) — testing algebraic structure vs. no structure rather than associativity in isolation. "
        f"`J4` is an **architecture-plus-rule ablation** (removing quartic wells, `a/b` split, and `W^T o` feedback as well as iterative EP relaxation), demonstrating that the interaction lives in bilinear group-transport geometry rather than crediting `J1–J3` to EP dynamics. Under FF, the `J4` interaction (`{j4_prim['mean_diff']:+.4f}`, `{j4_prim['n_pos']}/{j4_prim['n_neg']}/{j4_prim['n_zero']}`) is strong, whereas its `2T` simple effect (`{j4_2t_sec['mean_diff']:+.4f}`, `{j4_2t_sec['n_pos']}/{j4_2t_sec['n_neg']}/{j4_2t_sec['n_zero']}`, `q_BH = {fmt_p(j4_2t_sec['bh_fdr_q_tie_perm'])}`, `q_BY = {fmt_p(sec_by['J4s_FF_2T_SU2_vs_SO3pad1_ho'])}`) does not clear FDR (unlike EP `J2`, which clears both legs). Paired `EP − FF` CIs across the three crossover `EP − FF` contrasts indicate no detectable difference, NOT equivalence (e.g., `EP − FF` on `J1` is `{sec['J4s_EP_minus_FF_J1_SU2_U2_crossover']['mean_diff']:+.4f}`, `t95 {fmt_ci(sec['J4s_EP_minus_FF_J1_SU2_U2_crossover']['t95_ci'], 4)}`)."
    )
    add(
        f"4. **Dev calibration history, grid edges, shrinkage, & non-independence:** "
        f"Symmetric dev calibration on seeds `{d_lo}–{d_hi}` used Stage-1 screening on single seed `{d_lo}` along non-factorial 1D-path grids (`6` EP configs; FF grid was expanded once via `--refresh-ff` from `7` configs `cfg 0–6` to `9` configs `cfg 0–8` strictly on dev seeds `{d_lo}–{d_hi}` prior to locking `PREREG_LOCK.json` because `6/6` FF arms initially hit `cfg 6`). "
        f"Final selections put `{ep_edges}/{ep_n_arms}` EP arms and `{ff_edges}/{ff_n_arms}` FF arms on a grid edge ({'; '.join(ff_edge_list)} — note that under-tuning `SU2_ch4` on `oct24_ff` could inflate the dominant `S_4` leg, though interior EP `J2` replicates). Marginally interior selections do not certify full 3D-grid interiority, and `U2_ch4` exhibits notable dev-to-fresh shrinkage (`{u2_sh_ep1:+.3f}` EP `E_+`, `{u2_sh_ff1:+.3f}` FF `E_+`, `{u2_sh_ff2:+.3f}` FF `E_-`). "
        f"The four primary controls share seeds and splits (four distinct controls; Holm remains valid under arbitrary dependence). Secondary contrasts include algebraic identities (`ho = coset - zpr`, `EP - FF`), so §4 reports BOTH `q_BH` and arbitrary-dependence Benjamini–Yekutieli `q_BY`; percentile bootstrap CIs at `n = {n_fresh}` are anti-conservative relative to `t95`."
    )
    add(
        f"5. **Self-attested lock, determinism scope, & `47/48` gradcheck stationary-point caveat:** "
        f"`PREREG_LOCK.json` is locally self-attested (`{lock_to_start_sec}s` before fresh start; zero aborted confirmatory runs). `results_jcontrols.json` records `sys.flags.optimize = {R['sys_flags_optimize']}` and all modules use explicit `_require(...)` checks (zero bare `assert`s); the `python3` vs. `python3 -O` determinism check verifies `generate_report.py` (training itself was not bitwise-replayed). "
        f"In §7, `{n_gc_pass}/{n_gc_tot}` gradchecks pass (`{n_ep_gc_pass}/{n_ep_gc_tot}` EP + `{n_ff_gc_pass}/{n_ff_gc_tot}` FF; passing `min_cos = {min_gc_cos:.6f}`, `max_rel = {max_gc_rel:.5f}`). "
        f"The sole failing row (`{gc_f0['arm']} | {gc_f0['mode']} | {gc_f0['checkpoint']} | {gc_f0['regime']}`) has `W` exact (`cos = {gc_f0['blocks']['W']['cosine']:.6f}`, `rel_err = {gc_f0['blocks']['W']['rel_err']:.2e}`), while `U_tan`/`R_tan` show degenerate ratios (`cos = {gc_f0['blocks']['U_tan']['cosine']:+.2e}` / `{gc_f0['blocks']['R_tan']['cosine']:+.2e}`, `rel_err = {gc_f0['blocks']['U_tan']['rel_err']:.5f}` / `{gc_f0['blocks']['R_tan']['rel_err']:.5f}`). That episode converged to `train_acc = {ep_s401_ff['train_acc']:.3f}`, `ho_acc = {ep_s401_ff['ho_acc']:.3f}`, `ho_acc_mid = {ep_s401_ff['ho_acc_mid']:.3f}`, `opt_res_best_ch = {ep_s401_ff['homomorphism']['opt_gauge_rel_anti_res_min']:.4f}`: unregularized `U`/`R` tangent gradients vanish to machine zero at the stationary point while `W` stays balanced against `wd_W`; this account is consistent with the serialized values (`W` exact, `train_acc = ho_acc = {ep_s401_ff['ho_acc']:.3f}`, `opt_res_best_ch = {ep_s401_ff['homomorphism']['opt_gauge_rel_anti_res_min']:.4f}`) but not directly demonstrated, since tangent-gradient norms were not logged (future releases should log analytic/FD norms, use a mixed absolute/relative tolerance, and include a non-stationary checkpoint)."
    )
    add("")

    # =========================================================================
    # Section 1: Primary Table + Sensitivity
    # =========================================================================
    add(f"## 1. Pre-Registered Primary Holm-Bonferroni Family (`J1–J4`, `n = {n_fresh}` Fresh Seeds `{f_lo}–{f_hi}`)")
    add("")
    add("| ID | Contrast | Mean +/- SD | `t95` CI | Paired `boot95` CI | Median `[IQR]` | Signs (`+/-/0`) | Exact Tie-Perm `p` | Holm `p` | Reject `0.05` |")
    add("|---|---|---:|---|---|---|---|---:|---:|---|")
    for pid, k, desc in prim_keys:
        t = R["primary_tests"][k]
        add(
            f"| **{pid}** | {desc} | {t['mean_diff']:+.4f} +/- {t['sd_diff']:.4f} | {fmt_ci(t['t95_ci'], 4)} | "
            f"{fmt_ci(t['boot95_ci'], 4)} | {t['median_diff']:+.4f} {fmt_ci(t['iqr_diff'], 4)} | "
            f"{t['n_pos']}/{t['n_neg']}/{t['n_zero']} | {t['tie_perm_num']}/{t['tie_perm_den']} ({fmt_p(t['tie_perm_p_two_sided'])}) | "
            f"{fmt_p(t['holm_tie_perm_p_two_sided'])} | {'YES' if t['holm_tie_perm_reject_005'] else 'NO'} |"
        )
    add("")
    add(
        "*Note (F5):* Contrast descriptions were revised in Round 2 for accuracy; locked keys, contrasts, data, and tests are unchanged. "
        "Pre-registered `J1` label: 'Prospective Dyson commutant (`H` vs `C`) at matched non-embeddability'. "
        "`J1`'s direction was predicted prospectively; its mechanistic reading (§2B–§2D) is post hoc."
    )
    add("")
    add("### 1B. Post-Hoc Sensitivity & Leave-One-Seed-Out (LOO) Robustness (`J1–J4`)")
    add("")
    add("| ID | Exact Tie-Perm `p` (decimal 12-place) | SciPy Exact Wilcoxon `p` | Sign-Test `p` | Pratt Wilcoxon `p` (Method) | Paired-`t` `p` | Worst LOO `p` (Dropped Seed) |")
    add("|---|---:|---:|---:|---:|---:|---|")
    for pid, k, _ in prim_keys:
        t = R["primary_tests"][k]
        sn = rebuilt[k]["sens"]
        add(
            f"| **{pid}** | {fmt_p(t['tie_perm_p_two_sided'])} | {fmt_p(t['wilcoxon_p_two_sided'])} | "
            f"{fmt_p(sn['sign_p'])} | {fmt_p(sn['pratt_p'])} ({sn['pratt_method']}) | {fmt_p(sn['paired_t_p'])} | "
            f"{fmt_p(sn['loo_worst_p'])} (`{sn['loo_worst_seeds']}`) |"
        )
    add("")

    # =========================================================================
    # Section 2: J1, Exploratory M7 Stratification, Involution/Haar Audit, & Post-Hoc Simple Effects
    # =========================================================================
    add("## 2. Control `J1` & Exploratory `M7` Diagnostics (`E_+` vs. `E_-`)")
    add("")
    add(
        f"**Algebraic verification of `E_+` and `E_-`:** Complete irrep spectrum `1^16 + 4^1` verified (`16*1^2 + 4^2 = 32`), proving ZERO 2D irreps exist -> "
        f"every homomorphism `E_± → U(2)` (and `SU(2)`) splits into two 1D characters killing `G' = Z = {{0, 16}}`. "
        f"Exact ordered cell-type counts: `E_+` has `{alg_meta['E_plus']['pair_type_counts_ordered']['Q8_nc']}` `Q8_nc`, `{alg_meta['E_plus']['pair_type_counts_ordered']['D4_nc']}` `D4_nc`, `{alg_meta['E_plus']['pair_type_counts_ordered']['comm']}` `comm` (`19` involutions, `12` order-4, `4,864` intercalates); "
        f"`E_-` has `{alg_meta['E_minus']['pair_type_counts_ordered']['Q8_nc']}` `Q8_nc`, `{alg_meta['E_minus']['pair_type_counts_ordered']['D4_nc']}` `D4_nc`, `{alg_meta['E_minus']['pair_type_counts_ordered']['comm']}` `comm` (`11` involutions, `20` order-4, `2,816` intercalates)."
    )
    add("")
    add("| Mode | Group | Arm | Commutant | Held-Out Acc | `Q8_nc` Acc (`zpr`) | `D4_nc` Acc (`zpr`) | `comm` Acc (`zpr`) | Mean `dist(R_hat(inv), +-I)` | Mean `dist(R_hat(ord4), +-I)` |")
    add("|---|---|---|---|---:|---:|---:|---:|---:|---:|")
    comm_lbl = {"SU2_ch4": "H", "U2_ch4": "C", "SO4_ch4": "R"}
    for row in ext["m7_pair_stratification"]:
        add(
            f"| `{row['mode']}` | `{row['group']}` | `{row['arm']}` | `{comm_lbl[row['arm']]}` | {row['ho_acc']:.3f} | "
            f"{row['ho_Q8_nc_acc']:.3f} ({row['ho_Q8_nc_zpr']:.3f}) | {row['ho_D4_nc_acc']:.3f} ({row['ho_D4_nc_zpr']:.3f}) | "
            f"{row['ho_comm_acc']:.3f} ({row['ho_comm_zpr']:.3f}) | {row['inv_dist_pmI_mean']:.3f} | {row['ord4_dist_pmI_mean']:.3f} |"
        )
    add("")

    # §2B: Post-Hoc J1 Simple Effects & Exact Coset/Sign Decomposition (B3)
    add("### 2B. Post-Hoc `J1` Simple Effects & Exact `ho = coset − zpr` Decomposition (`SU2_ch4` vs. `U2_ch4`)")
    add("")
    cm_ep = j1_ph_ep["coset_means"]
    zm_ep = j1_ph_ep["zpr_means"]
    em_c_diff = cm_ep["SU2_E_minus"] - cm_ep["U2_E_minus"]
    em_s_diff = -(zm_ep["SU2_E_minus"] - zm_ep["U2_E_minus"])
    ep_c_diff = cm_ep["SU2_E_plus"] - cm_ep["U2_E_plus"]
    ep_s_diff = -(zm_ep["SU2_E_plus"] - zm_ep["U2_E_plus"])
    add(
        f"Because `SU(2) ⊂ U(2) ⊂ SO(4)` as exact real `4×4` matrices with shared `U` and `W` (and EP energy depends on `M` only), `SU2_ch4`'s function class is a strict subset of `U2_ch4`'s. "
        f"On `E_±`, held-out accuracy satisfies the exact identity `ho = coset − zpr` on every seed, so `J1 = J1_coset + (−J1_zpr)`. "
        f"On `E_-`, `SU2_ch4` reaches `ho_sign_given_coset = 1.000` on **`{j1_ph_ep['SU2_E_minus_sgc_exact_one_count']}/{n_fresh}` EP seeds** (`min = {j1_ph_ep['SU2_E_minus_sgc_min']:.4f}`, `mean = {j1_ph_ep['SU2_E_minus_sgc_mean']:.4f}`) and **`{j1_ph_ff['SU2_E_minus_sgc_exact_one_count']}/{n_fresh}` FF seeds** (`min = {j1_ph_ff['SU2_E_minus_sgc_min']:.4f}`). "
        f"Seed-mean `z`-partner rates (EP): `SU2/E_- = {zm_ep['SU2_E_minus']:.3f}`, `U2/E_- = {zm_ep['U2_E_minus']:.3f}`, `SU2/E_+ = {zm_ep['SU2_E_plus']:.3f}`, `U2/E_+ = {zm_ep['U2_E_plus']:.3f}`. "
        f"Leg-by-leg, the two halves are asymmetric: on `E_-`, `{j1_ph_ep['SU2_minus_U2_on_E_minus_ho']['mean_diff']:+.3f} = coset ({em_c_diff:+.3f}) + sign ({em_s_diff:+.3f})`, whereas on `E_+`, `{j1_ph_ep['SU2_minus_U2_on_E_plus_ho']['mean_diff']:+.3f} = coset ({ep_c_diff:+.3f}) + sign ({ep_s_diff:+.3f})` — "
        f"`SU2_ch4` wins `E_-` almost entirely on the central sign and loses `E_+` almost entirely on the `(Z_2)^4` quotient (`SU2` coset `{cm_ep['SU2_E_plus']:.3f} → {cm_ep['SU2_E_minus']:.3f}` vs. `U2` `{cm_ep['U2_E_plus']:.3f} → {cm_ep['U2_E_minus']:.3f}`, even though `E_+/Z ≅ E_-/Z ≅ (Z_2)^4`; split differences between `E_+` and `E_-` could contribute)."
    )
    add("")
    add("| Mode | Post-Hoc Contrast | Mean +/- SD | `t95` CI | Paired `boot95` CI | Signs (`+/-/0`) | Exact Tie-Perm `p` |")
    add("|---|---|---:|---|---|---|---:|")
    for mode, ph in (("ep", j1_ph_ep), ("ff", j1_ph_ff)):
        for lbl, key in [
            ("Simple effect `(SU2 - U2)` on `E_-` (`ho`)", "SU2_minus_U2_on_E_minus_ho"),
            ("Simple effect `(SU2 - U2)` on `E_+` (`ho`)", "SU2_minus_U2_on_E_plus_ho"),
            ("Decomposition: `J1_coset` component", "J1_coset_component"),
            ("Decomposition: `-J1_zpr` (central-sign) component", "J1_neg_zpr_sign_component"),
        ]:
            st = ph[key]
            add(
                f"| `{mode}` | {lbl} | {st['mean_diff']:+.4f} +/- {st['sd_diff']:.4f} | {fmt_ci(st['t95_ci'], 4)} | "
                f"{fmt_ci(st['boot95_ci'], 4)} | {st['n_pos']}/{st['n_neg']}/{st['n_zero']} | "
                f"{st['tie_perm_num']}/{st['tie_perm_den']} ({fmt_p(st['tie_perm_p_two_sided'])}) |"
            )
    add("")

    # §2C: Exploratory Involution vs. Order-4 Distance Audit vs. Exact Sweep-0 & Haar Baselines (B1)
    add("### 2C. Exploratory Involution-vs.-Order-4 Distance Audit Against Sweep-0 & Haar Baselines (Unregistered)")
    add("")
    add(
        f"**Haar reference values:** For `R = L_q ∈ SU(2)` with `q_0 = cos θ`, `min_± ||R ∓ I||_F / 2 = 2 min(sin(θ/2), cos(θ/2))`, giving analytical Haar expectation "
        f"`(8/π) ∫_0^(π/2) sin(θ/2) sin^2(θ) dθ = {haar_info['su2_analytical_haar']:.4f}` (max `√2 ≈ {haar_info['su2_max_pure_quat']:.4f}` on the pure-quaternion 2-sphere). "
        f"Deterministic Monte Carlo Haar baselines (`N = {haar_info['mc_n']:,}` draws): `SU2_ch4 = {haar_info['haar_mc']['SU2_ch4']:.4f}`, `U2_ch4 = {haar_info['haar_mc']['U2_ch4']:.4f}`, `SO4_ch4 = {haar_info['haar_mc']['SO4_ch4']:.4f}`. "
        f"Paired sweep-0 baselines below are reconstructed from the `run_jcontrols.py` seed formula (`sys_seed = seed*1000 + 3200 + g_tag*17 + m_tag`; not checked against a stored init fingerprint) across seeds `{f_lo}–{f_hi}`."
    )
    add("")
    add("| Mode | Group | Arm | Haar Base | Sw-0 (`inv` / `ord4`) | Adapted `inv` (`min–max` ch) | Adapted `ord4` (`min–max` ch) | `Δ(inv − sw0)` (`p`) | `Δ(ord4 − sw0)` (`p`) | Paired `inv − ord4` (`<0/>0`, exact `p`) |")
    add("|---|---|---|---:|---|---|---|---|---|---|")
    for r in ext["inv_vs_ord4_exploratory_audit"]:
        s_isw = r["inv_minus_sw0"]
        s_osw = r["ord4_minus_sw0"]
        s_io = r["inv_minus_ord4"]
        add(
            f"| `{r['mode']}` | `{r['group']}` | `{r['arm']}` | {r['haar_ref']:.3f} | "
            f"{r['sw0_inv_mean']:.3f} / {r['sw0_ord4_mean']:.3f} | "
            f"{r['inv_mean']:.3f} ({r['inv_min_ch_mean']:.3f}–{r['inv_max_ch_mean']:.3f}) | "
            f"{r['ord4_mean']:.3f} ({r['ord4_min_ch_mean']:.3f}–{r['ord4_max_ch_mean']:.3f}) | "
            f"{s_isw['mean_diff']:+.3f} ({fmt_p(s_isw['tie_perm_p_two_sided'])}) | "
            f"{s_osw['mean_diff']:+.3f} ({fmt_p(s_osw['tie_perm_p_two_sided'])}) | "
            f"{s_io['mean_diff']:+.3f} ({s_io['n_neg']}/{s_io['n_pos']}, {fmt_p(s_io['tie_perm_p_two_sided'])}) |"
        )
    add("")

    # §2D: Exploratory Mechanism Synthesis & Rival Separation (B1, B2, B4)
    s_wep = sec["M7_EP_SU2_within_Eplus_Q8nc_minus_D4nc"]
    s_wem = sec["M7_EP_SU2_within_Eminus_Q8nc_minus_D4nc"]
    s_d4 = sec["M7_EP_SU2_Eminus_minus_Eplus_on_D4_nc"]
    s_q8 = sec["M7_EP_SU2_Eminus_minus_Eplus_on_Q8_nc"]
    s_cm = sec["M7_EP_SU2_Eminus_minus_Eplus_on_comm"]
    s_su2_so4 = sec["J1s_EP_SU2_vs_SO4_Eminus_vs_Eplus"]
    s_u2_so4 = sec["J1s_EP_U2_vs_SO4_Eminus_vs_Eplus"]
    io_su2_ep = io_lu[("ep", "E_plus", "SU2_ch4")]
    io_su2_em = io_lu[("ep", "E_minus", "SU2_ch4")]
    io_su2_em_ff = io_lu[("ff", "E_minus", "SU2_ch4")]
    add("### 2D. Exploratory Mechanism Interpretation & Rival Separation (No Pre-Registered Decision Rule)")
    add("")
    add(
        f"- **Partial power-map-compatible geometry on `SU2_ch4` (NOT absence of collapse):** "
        f"Relative to the analytical `SU(2)` Haar baseline (`{haar_info['su2_analytical_haar']:.3f}`) and reconstructed sweep-0 baselines (`{io_su2_ep['sw0_inv_mean']:.3f}` / `{io_su2_em['sw0_inv_mean']:.3f}`), "
        f"`SU2_ch4` pulls non-central involutions **below** sweep-0/Haar toward `±I` in *both* groups (`E_+`: `{io_su2_ep['inv_mean']:.3f}`, `Δ_sw0 = {io_su2_ep['inv_minus_sw0']['mean_diff']:+.3f}`, `p = {fmt_p(io_su2_ep['inv_minus_sw0']['tie_perm_p_two_sided'])}`; "
        f"`E_-`: `{io_su2_em['inv_mean']:.3f}`, `Δ_sw0 = {io_su2_em['inv_minus_sw0']['mean_diff']:+.3f}`, `p = {fmt_p(io_su2_em['inv_minus_sw0']['tie_perm_p_two_sided'])}`), "
        f"while leaving order-4 elements uncontracted in `E_-` (`Δ_sw0 = {io_su2_em['ord4_minus_sw0']['mean_diff']:+.3f}`, `p = {io_su2_em['ord4_minus_sw0']['tie_perm_p_two_sided']:.2f}`; FF `{io_su2_em_ff['ord4_minus_sw0']['mean_diff']:+.3f}`, `p = {io_su2_em_ff['ord4_minus_sw0']['tie_perm_p_two_sided']:.2f}`), the only arm × group cell in either mode where order-4 distances do not fall, and contracting them in `E_+` (`{io_su2_ep['ord4_mean']:.3f}`, `Δ_sw0 = {io_su2_ep['ord4_minus_sw0']['mean_diff']:+.3f}`). "
        f"Involution contraction occurs in all 12 cells; §2C p-values are nominal over 36 tests, and only the `E_-` `inv − ord4` gaps survive Holm-36 (`EP` `p = {fmt_p(io_su2_em['inv_minus_ord4']['tie_perm_p_two_sided'])}`, Holm-36 `{holm36['ep:E_minus:SU2_ch4:inv-ord4']:.3f}`; `FF` `p = {fmt_p(io_su2_em_ff['inv_minus_ord4']['tie_perm_p_two_sided'])}`, Holm-36 `{holm36['ff:E_minus:SU2_ch4:inv-ord4']:.3f}`). "
        f"This is consistent with partial power-map geometry in `SU(2)` (`q^2 = +1` only at `±1`, `q^2 = -1` on the whole pure-quaternion 2-sphere)."
    )
    add(
        f"- **Pair-local `H_loc` largely disfavored (not cleanly refuted):** "
        f"Across `E_- − E_+` holding pair type fixed, `SU2_ch4` (EP) jumps uniformly on all three strata (`D4_nc`: `{s_d4['mean_diff']:+.4f}`, `q_BH = {fmt_p(s_d4['bh_fdr_q_tie_perm'])}`, `q_BY = {fmt_p(sec_by['M7_EP_SU2_Eminus_minus_Eplus_on_D4_nc'])}`; "
        f"`Q8_nc`: `{s_q8['mean_diff']:+.4f}`, `q_BH = {fmt_p(s_q8['bh_fdr_q_tie_perm'])}`; `comm`: `{s_cm['mean_diff']:+.4f}`, `q_BH = {fmt_p(s_cm['bh_fdr_q_tie_perm'])}`), even though `D_4` does not embed in `SU(2)`. "
        f"Within-group `Q8_nc − D4_nc` contrasts are null (`E_+`: `{s_wep['mean_diff']:+.4f}`, `t95 {fmt_ci(s_wep['t95_ci'], 3)}`, `p = {fmt_p(s_wep['tie_perm_p_two_sided'])}`; `E_-`: `{s_wem['mean_diff']:+.4f}`, `t95 {fmt_ci(s_wem['t95_ci'], 3)}`, `p = {fmt_p(s_wem['tie_perm_p_two_sided'])}`), but `E_+` has only `{q8_ho_ep_mean:.1f}` mean held-out `Q8_nc` cells/seed (wide CI up to `{s_wep['t95_ci'][1]:+.2f}` on `E_+` and `{s_wem['t95_ci'][1]:+.2f}` on `E_-`), so a null is not equivalence and global `Q_8`-abundance variants remain untouched."
    )
    add(
        f"- **Three-arm chain (`SU2` vs. `U2` vs. `SO4`) — no monotonic-ordering claim:** "
        f"`SU2_ch4` differs from both `U2_ch4` (`J1`: Holm `p = {fmt_p(R['primary_tests']['J1_ProspectiveDyson_SU2_vs_U2_Eminus_vs_Eplus_EP']['holm_tie_perm_p_two_sided'])}`) and `SO4_ch4` (`{s_su2_so4['mean_diff']:+.4f}`, `q_BH = {fmt_p(s_su2_so4['bh_fdr_q_tie_perm'])}`, `q_BY = {fmt_p(sec_by['J1s_EP_SU2_vs_SO4_Eminus_vs_Eplus'])}`), "
        f"whereas `U2_ch4` vs. `SO4_ch4` is **unresolved** (`{s_u2_so4['mean_diff']:+.4f}`, `q_BH = {fmt_p(s_u2_so4['bh_fdr_q_tie_perm'])}`, `q_BY = {fmt_p(sec_by['J1s_EP_U2_vs_SO4_Eminus_vs_Eplus'])}`, `t95 {fmt_ci(s_u2_so4['t95_ci'], 4)}` includes `0` while anti-conservative percentile `boot95 {fmt_ci(s_u2_so4['boot95_ci'], 4)}` excludes `0`; FF `U2` vs. `SO4` was not a pre-specified secondary test)."
    )
    add("")
    add("| Rival Account | Separated by `d408`? | Scope & Exact Basis |")
    add("|---|---|---|")
    add("| **`H_emb`** (faithful embeddability) | **Yes for `SU2` vs. `U2`; No for `SO4` leg** | Neither `SU(2)` nor `U(2)` admits a non-abelian homomorphism from `E_±` (`1^16 + 4^1`). The `SO4` (`ℝ`) leg is already predicted by `E_+ ↪ SO(4)`, `E_- ⊄ SO(4)`. |")
    add("| **`H_cap`** (Lie dim `12/16/24`, rank `4/8/8`) | **Yes for `SU2 > U2` on `E_-`; No for `U2 > SU2` on `E_+`** | Exact nesting `SU(2) ⊂ U(2)` makes `SU2_ch4` a strict function-class subset of `U2_ch4`; a subgroup beating its supergroup on `E_-` rules out capacity on that leg. |")
    add(f"| **`H_loc`** (pair-local `Q_8`) | **Largely disfavored (not cleanly refuted)** | Cross-group jumps are equal on `D4_nc`, `Q8_nc`, and `comm` (`D_4 ⊄ SU(2)`), but `E_+` `Q8_nc` averages only `{q8_ho_ep_mean:.1f}` cells/seed (wide CI) and global `Q_8`-abundance variants remain untested. |")
    add("| **`H_pow`** (global power map / involution scarcity) | **No (impossible within `E_±`)** | `E_+` and `E_-` are isoclinic with identical character tables: `FS = ±1 ⇔ 19 vs. 11` involutions `⇔ 12 vs. 20` square roots of `z ⇔ 4,864 vs. 2,816` intercalates (one invariant). §2C shows partial power-map geometry in `SU(2)`. |")
    add("| **Hyperparameter × group interaction** | **Not addressed** | Arms use distinct dev-selected configs; symmetric pair-mean tuning can still tilt toward one group. |")
    add("")

    # =========================================================================
    # Section 3: Controls J2, J3, & J4 + Complete Latin Baselines Table
    # =========================================================================
    add("## 3. Controls `J2`, `J3`, & `J4`: Matched-Width `SU2_ch4` vs. `SO3pad1_ch4`, Unstructured Loop `quasigroup_24`, & Feedforward Ablation")
    add("")
    so4_ep_q24 = float(np.mean(ext["per_seed_cells"]["ep"]["quasigroup_24"]["SO4_ch4"]["ho_acc"]))
    so4_ff_q24, so4_ff_q24_ci = _seed_mean_ci(ext["per_seed_cells"]["ff"]["quasigroup_24"]["SO4_ch4"]["ho_acc"])
    add(
        f"**`quasigroup_24` algebraic non-isotopy certificate (`J3`):** Normalized order-`{mq24['order']}` Latin loop (`table_sha256 = {mq24['table_sha256'][:16]}...`, cross-checked against locked `results_jcontrols.json`). "
        f"By **Albert's theorem**, any loop isotopic to a group is isomorphic to it, so non-associativity (`nonid_assoc = {mq24['nonid_assoc_triples']}/{mq24['nonid_total_triples']} = {100.0*mq24['nonid_assoc_fraction']:.2f}%`) alone proves non-isotopy; the **Brandt/Frolov quadrangle criterion** provides a redundant direct certificate (`{mq24['quadrangles_failed_r1_0']}/{mq24['quadrangles_checked_r1_0']} = {100.0*mq24['quadrangle_fail_rate']:.2f}%` failed quadrangles at `r1=0`; `{mq24['intercalates']}` intercalates). "
        f"**`J3` chance-reference precision:** `SO4_ch4` EP (`{so4_ep_q24:.3f}`) lies *below* (BH only) `1/24 = {1.0/24.0:.4f}` (`J3s_EP_SO4_Q24_minus_chance24`: `mean = {sec['J3s_EP_SO4_Q24_minus_chance24']['mean_diff']:+.4f}`, `q_BH = {fmt_p(sec['J3s_EP_SO4_Q24_minus_chance24']['bh_fdr_q_tie_perm'])}`, `q_BY = {fmt_p(sec_by['J3s_EP_SO4_Q24_minus_chance24'])}`), while `SO4_ch4` FF (`{so4_ff_q24:.3f}`, `t95 {fmt_prop_ci(so4_ff_q24_ci, 3)}`) sits slightly *above* `1/24` (note that `1/24` is not the pure Latin-exclusion null, since memorizing training rows/columns scores `0` on held-out cells). "
        f"Crucially, the weak naked-singles Latin solver scores `{R['latin_baselines']['quasigroup_24']['latin_uniform_mean']:.4f}` on `quasigroup_24`, showing that all transport arms exploit zero naked-single Latin propagation on the unstructured loop (meanwhile, `SU2_ch4` on `S_4` — `{float(np.mean(ext['per_seed_cells']['ep']['S_4']['SU2_ch4']['ho_acc'])):.3f}` EP / `{float(np.mean(ext['per_seed_cells']['ff']['S_4']['SU2_ch4']['ho_acc'])):.3f}` FF — sits barely above the `S_4` naked-singles reference `{R['latin_baselines']['S_4']['latin_uniform_mean']:.4f}`, placing the dominant `S_4` leg of `J2`/`J4` near a Latin-propagation floor)."
    )
    add("")
    add("### 3A. Weak Naked-Singles Latin Reference Baselines Across All Five Tasks (`n = " + f"{n_fresh}" + "` Fresh Splits)")
    add("")
    add("| Task | Order `N` | Unique Split Masks | Forced-Cell Acc | Uniform-Candidate Latin Acc | Uniform Chance `1/N` |")
    add("|---|---:|---|---:|---:|---:|")
    for gname, ord_n in (("E_plus", 32), ("E_minus", 32), ("2T", 24), ("S_4", 24), ("quasigroup_24", 24)):
        lb = R["latin_baselines"][gname]
        add(
            f"| `{gname}` | {ord_n} | {lb['unique_masks']}/{lb['n_splits']} | "
            f"{lb['latin_forced_mean']:.4f} | {lb['latin_uniform_mean']:.4f} | {1.0/float(ord_n):.4f} |"
        )
    add("")
    add("### 3B. Held-Out & Central-Sign Performance (`2T`, `S_4`, `quasigroup_24`; EP vs. Feedforward)")
    add("")
    add("| Mode | Task | Arm | Train Acc | Held-Out Acc `[t95]` | `2T/Z ≅ A_4` Coset (Train / HO) | `sgc` Seed-Mean (Train / HO) | `z`-Partner Rate (Train / HO) |")
    add("|---|---|---|---:|---|---|---|---|")
    for mode in ("ep", "ff"):
        for g in ("2T", "S_4", "quasigroup_24"):
            for arm in R["oct24_arms"]:
                c = ext["per_seed_cells"][mode][g][arm]
                tr_m = float(np.mean(c["train_acc"]))
                ho_m, ho_ci = _seed_mean_ci(c["ho_acc"])
                if g == "2T":
                    ax_s = f"{float(np.mean(c['train_coset_acc'])):.3f} / {float(np.mean(c['ho_coset_acc'])):.3f}"
                    sgc_s = f"{float(np.mean(c['train_sgc'])):.3f} / {float(np.mean(c['ho_sgc'])):.3f}"
                    zpr_s = f"{float(np.mean(c['train_zpr'])):.3f} / {float(np.mean(c['ho_zpr'])):.3f}"
                else:
                    ax_s, sgc_s, zpr_s = "n/a", "n/a", "n/a"
                add(f"| `{mode}` | `{g}` | `{arm}` | {tr_m:.3f} | {ho_m:.3f} {fmt_prop_ci(ho_ci, 3)} | {ax_s} | {sgc_s} | {zpr_s} |")
    add("")

    # =========================================================================
    # Section 4: Pre-Specified Secondary Contrasts (BH-FDR + BY-FDR)
    # =========================================================================
    add("## 4. Pre-Specified Secondary Contrasts (`q_BH` and Arbitrary-Dependence `q_BY`)")
    add("")
    add(
        f"*Dependence note:* Secondary contrasts include algebraic identities (`ho = coset − zpr`, `EP − FF`) with mixed-sign correlations; `q_BY` (Benjamini–Yekutieli) is valid under arbitrary dependence. "
        f"At `n = {n_fresh}`, percentile `boot95` is anti-conservative relative to `t95`. "
        f"Under `q_BY`, exactly two BH rejections do not survive: `J4s_FF_SU2_vs_U2_Eminus_vs_Eplus` (the FF replication of `J1`, `q_BY = {sec_by['J4s_FF_SU2_vs_U2_Eminus_vs_Eplus']:.3f}`) and `J3s_EP_SO4_Q24_minus_chance24` (`q_BY = {sec_by['J3s_EP_SO4_Q24_minus_chance24']:.3f}`)."
    )
    add("")
    add("| Secondary Contrast (Locked Key) | Mean +/- SD | `t95` CI | Paired `boot95` CI | Signs (`+/-/0`) | Exact Tie-Perm `p` | BH-FDR `q_BH` | BY-FDR `q_BY` |")
    add("|---|---:|---|---|---|---:|---:|---:|")
    for k, t in R["secondary_tests"].items():
        add(
            f"| `{k}` | {t['mean_diff']:+.4f} +/- {t['sd_diff']:.4f} | {fmt_ci(t['t95_ci'], 4)} | "
            f"{fmt_ci(t['boot95_ci'], 4)} | {t['n_pos']}/{t['n_neg']}/{t['n_zero']} | "
            f"{fmt_p(t['tie_perm_p_two_sided'])} | {fmt_p(t['bh_fdr_q_tie_perm'])} | {fmt_p(sec_by[k])} |"
        )
    add("")

    # =========================================================================
    # Section 5: Joint Same-Channel Approximate Homomorphism Diagnostics (Complete † & 1/15 FP)
    # =========================================================================
    add("## 5. Joint Same-Channel Approximate Homomorphism Diagnostics (`opt_res < 0.25`, Uncalibrated Against Null)")
    add("")
    add(
        f"*Complete structural-impossibility marking (`†`):* Every cell where an **exact** homomorphism of the indicated type is algebraically impossible is marked `†`: "
        f"(i) faithful lifts for `SU2_ch4` and `U2_ch4` on `E_±` (`1^16 + 4^1` has no 2D irrep), `SO4_ch4` on `E_-` (no 4D real irrep), `SO3pad1_ch4` on `2T` (`Tr(diag(R,1))/4 >= 0.0 > -0.50` for all `R ∈ SO(3)`), and `SU2_ch4` on `S_4` (all `S_4 → SU(2)` factor through `{{±1}}`); "
        f"(ii) non-abelian quotients for **all arms** on `E_±` (`E_±/Z ≅ (Z_2)^4` is abelian), and for `SU2_ch4` on `2T` (every `A_4 → SU(2)` kills `V_4` and factors through `Z_3`) and `S_4`. "
        f"**Threshold false-positive disclosure (`‡`):** `{fp0['arm']}` on `{fp0['group']}` (`{fp0['mode']}`, seed `{fp0['seed']}`, ch `{fp0['ch']}`) triggers `1/{n_fresh}†‡` non-abelian quotient (`opt_res = {fp0['opt_res']:.3f} < 0.25`, `comm_norm = {fp0['comm_norm']:.3f} > 0.50`, `z_trace = {fp0['center_trace']:+.3f}`), which is an **algebraically impossible threshold false positive** demonstrating diagnostic looseness. "
        f"Furthermore, `SU2_ch4` on `E_-` has best-channel `opt_res = {su2_em_ep_opt:.3f}` (EP) / `{su2_em_ff_opt:.3f}` (FF) (non-homomorphic), confirming its `E_-` win operates in function space rather than as a parameter-space homomorphism."
    )
    add("")
    add("| Mode | Group | Arm | Opt-Gauge Anti Res (All-Ch / Best-Ch) | Best-Ch Witness (`z_trace` / `v4_dev`) | Best-Ch `comm_norm` | Faithful Lifts (Same-Ch) | Quotient Homs (All / Non-Abelian) |")
    add("|---|---|---|---:|---:|---:|---:|---:|")
    for hm in ext["joint_per_channel_hom"]:
        wit_s = f"{hm['best_ch_witness_mean']:+.3f}" if hm["group"] in ("E_plus", "E_minus", "2T") else f"{hm['best_ch_witness_mean']:.3f}"
        f_s = f"{hm['n_seeds_faithful_lift']}/{hm['n_seeds']}†" if hm["faithful_structurally_impossible"] else f"{hm['n_seeds_faithful_lift']}/{hm['n_seeds']}"
        naq_suf = "†‡" if (hm["nonab_quotient_structurally_impossible"] and hm["n_seeds_nonab_quotient_hom"] > 0) else ("†" if hm["nonab_quotient_structurally_impossible"] else "")
        q_s = f"{hm['n_seeds_quotient_hom']}/{hm['n_seeds']} ({hm['n_seeds_nonab_quotient_hom']}/{hm['n_seeds']}{naq_suf})"
        add(
            f"| `{hm['mode']}` | `{hm['group']}` | `{hm['arm']}` | "
            f"{hm['opt_res_mean']:.3f} / {hm['opt_res_best_ch_mean']:.3f} | {wit_s} | {hm['best_ch_comm_mean']:.3f} | "
            f"{f_s} | {q_s} |"
        )
    add("")

    # =========================================================================
    # Section 6: Dev Calibration, Grid Edges, & Dev-vs-Fresh Shrinkage
    # =========================================================================
    add(f"## 6. Symmetric Dev Calibration (`{d_lo}–{d_hi}`), Grid-Edge Audit (incl. `wd_W`), & Dev-vs-Fresh Shrinkage")
    add("")
    add(
        f"*Calibration disclosure:* Stage 1 screened on single seed `{d_lo}` along non-factorial 1D-path grids (`6` EP configs; `9` FF configs after one pre-lock `--refresh-ff` expansion from `cfg 0–6` to `cfg 0–8` strictly on dev seeds `{d_lo}–{d_hi}`); `marginally interior` indicates interiority along the tested path, not full 3D factorial interiority. `quasigroup_24` was never seen during dev calibration."
    )
    add("")
    add("| Suite | Arm | Selected Cfg (`lr_W, lr_op, wd_W`) | Grid Edge | Dev `g1` / `g2` | Fresh `g1` `[t95]` (`Delta`) | Fresh `g2` `[t95]` (`Delta`) |")
    add("|---|---|---|---|---|---|---|")
    for row in ext["dev_vs_fresh"]:
        sk, arm = row["suite"], row["arm"]
        hp = D["suites"][sk][arm]["selected_hp"]
        ef = ext["dev_edge_flags"][sk][arm]
        add(
            f"| `{sk}` | `{arm}` | cfg {row['cfg_idx']} (`{hp['lr_W']:.2f}, {hp['lr_op']:.1f}, {hp['wd_W']:.3f}`) | `{ef['edge_desc']}` | "
            f"{row['dev_g1']:.3f} / {row['dev_g2']:.3f} | "
            f"{row['fresh_g1']:.3f} {fmt_prop_ci(row['fresh_g1_t95'], 3)} ({row['delta_g1']:+.3f}) | "
            f"{row['fresh_g2']:.3f} {fmt_prop_ci(row['fresh_g2_t95'], 3)} ({row['delta_g2']:+.3f}) |"
        )
    add("")

    # =========================================================================
    # Section 7: Gradchecks, Manifold Integrity, & Cap Hits
    # =========================================================================
    add("## 7. EP & Feedforward Gradient Fidelity, Manifold Integrity, & Cap-Hit Audit")
    add("")
    add(
        f"**Summary:** `{n_gc_pass}/{n_gc_tot}` gradcheck rows (`{n_ep_gc_pass}/{n_ep_gc_tot}` EP + `{n_ff_gc_pass}/{n_ff_gc_tot}` FF) satisfy `cos >= {gc_cos_thr}` and `rel_err <= {gc_rel_thr}` "
        f"(across the `{n_gc_pass}` passing rows: `min_cos = {min_gc_cos:.6f}`, `max_rel = {max_gc_rel:.5f}`). "
        f"The sole failing row (`{gc_f0['arm']} | {gc_f0['mode']} | {gc_f0['checkpoint']} | {gc_f0['regime']}`) has `W` exact (`cos = {gc_f0['blocks']['W']['cosine']:.6f}`, `rel_err = {gc_f0['blocks']['W']['rel_err']:.2e}`), "
        f"while `U_tan`/`R_tan` exhibit a stationary-point `0 / FD-roundoff` degeneracy because that episode converged to `train_acc = {ep_s401_ff['train_acc']:.3f}`, `ho_acc = {ep_s401_ff['ho_acc']:.3f}`, `opt_res_best_ch = {ep_s401_ff['homomorphism']['opt_gauge_rel_anti_res_min']:.4f}` where unregularized `U`/`R` tangent gradients vanish to machine zero; this account is consistent with the serialized values (`W` exact, `train_acc = ho_acc = {ep_s401_ff['ho_acc']:.3f}`, `opt_res_best_ch = {ep_s401_ff['homomorphism']['opt_gauge_rel_anti_res_min']:.4f}`) but not directly demonstrated, since tangent-gradient norms were not logged. "
        f"Across ALL `{m_all['n_total_episodes']}` fresh episodes (`{m_all['n_ep_episodes']}` EP + `{m_all['n_ff_episodes']}` FF; `{m_all['total_ep_sweeps']:,}` EP sweeps): "
        f"**`{m_all['total_ep_cap_hits']}` EP cap hits**, `{m_all['ep_unconv_eval']}/{m_all['n_ep_episodes']}` unconverged EP eval episodes (`max_ep_eval_res = {m_all['max_ep_eval_res']:.7e}` vs `EVAL_TOL = {eval_tol:.0e}`), "
        f"`max_orth_err = {m_all['max_orth_err']:.3e}`, `max_det_err = {m_all['max_det_err']:.3e}`, `max_u_norm_err = {m_all['max_u_norm_err']:.3e}`, "
        f"`max_u2_unitary_err = {m_all['max_u2_unitary_err']:.3e}`, `max_so3pad1_pad_err = {m_all['max_so3pad1_pad_err']:.3e}`."
    )
    add("")
    add("| Arm | Mode | Checkpoint | Regime | `W` cos (rel_err) | `U_tan` cos (rel_err) | `R_tan` cos (rel_err) | Check |")
    add("|---|---|---|---|---|---|---|---|")
    for g in R["gradchecks"]:
        bw, bu, brk = g["blocks"]["W"], g["blocks"]["U_tan"], g["blocks"]["R_tan"]
        ok = (
            min(bw["cosine"], bu["cosine"], brk["cosine"]) >= gc_cos_thr
            and max(bw["rel_err"], bu["rel_err"], brk["rel_err"]) <= gc_rel_thr
        )
        add(
            f"| `{g['arm']}` | `{g['mode']}` | `{g['checkpoint']}` | `{g['regime']}` | "
            f"{bw['cosine']:.6f} ({bw['rel_err']:.5f}) | {bu['cosine']:.6f} ({bu['rel_err']:.5f}) | "
            f"{brk['cosine']:.6f} ({brk['rel_err']:.5f}) | {'PASS' if ok else 'FAIL'} |"
        )
    add("")

    # =========================================================================
    # Section 8: Provenance & Pure-Python SHA-256 Digests
    # =========================================================================
    add("## 8. Preregistration Lock & SHA-256 Provenance Digests (`hashlib.sha256`)")
    add("")
    add(f"- **Preregistration locked (UTC):** `{L['locked_at_utc']}` (`{lock_to_start_sec}s` before fresh start; locally self-attested)")
    add(f"- **Fresh cohort (UTC):** `{R['start_utc']}` to `{R['finish_utc']}` (`{R['total_elapsed_sec']:.1f}s`, `sys.flags.optimize = {R['sys_flags_optimize']}`)")
    add(f"- **Environment:** Python `{R['library_versions']['python']}`, NumPy `{R['library_versions']['numpy']}`, SciPy `{R['library_versions']['scipy']}`, Numba `{R['library_versions']['numba']}`")
    add(f"- **Pinned archive verification:** `PREREG_LOCK.json` and `results_jcontrols.json` bit-identical to Round-1 locked digests; regenerated `quasigroup_24` `table_sha256` (`{mq24['table_sha256']}`) matches `results_jcontrols.json` bit-for-bit.")
    add("")
    add("```text")
    add(shasum_raw)
    add("```")
    add("")
    return "\n".join(lines)


def reconcile_disk_report(text: str, R: dict, ext: dict, hashes: dict) -> list[str]:
    logs = []
    tbl_errs = lint_markdown_tables(text)
    _require(len(tbl_errs) == 0, f"Markdown table lint errors ({len(tbl_errs)}): {tbl_errs[:5]}")
    logs.append("PASS [markdown_table_lint]: 0 errors across all tables in REPORT.md")

    for pid, k in [
        ("J1", "J1_ProspectiveDyson_SU2_vs_U2_Eminus_vs_Eplus_EP"),
        ("J2", "J2_WidthMatched_SU2_vs_SO3pad1_2T_vs_S4_EP"),
        ("J3", "J3_GroupVsQuasigroup_SO4_mean2TS4_minus_Q24_EP"),
        ("J4", "J4_Feedforward_SU2_vs_SO3pad1_2T_vs_S4_FF"),
    ]:
        t = R["primary_tests"][k]
        _require(f"{t['mean_diff']:+.4f} +/- {t['sd_diff']:.4f}" in text, f"Missing primary mean +/- SD for {pid}")
        _require(f"{t['tie_perm_num']}/{t['tie_perm_den']} ({fmt_p(t['tie_perm_p_two_sided'])})" in text, f"Missing primary p for {pid}")
    logs.append("PASS [primary_disk_reconcile]: all 4/4 primary J1-J4 rows verified on disk")

    sec_by = ext["secondary_by_q"]
    for k, t in R["secondary_tests"].items():
        q_bh_s = fmt_p(t["bh_fdr_q_tie_perm"])
        q_by_s = fmt_p(sec_by[k])
        pat = rf"^\|\s*`{re.escape(k)}`\s*\|.*\|\s*{re.escape(q_bh_s)}\s*\|\s*{re.escape(q_by_s)}\s*\|$"
        _require(bool(re.search(pat, text, flags=re.MULTILINE)), f"Missing secondary BH/BY row for {k}")
    logs.append(f"PASS [secondary_bh_by_reconcile]: all {len(R['secondary_tests'])} secondary BH + BY rows verified on disk")

    for g in R["gradchecks"]:
        bw, bu, brk = g["blocks"]["W"], g["blocks"]["U_tan"], g["blocks"]["R_tan"]
        needle = f"{bw['cosine']:.6f} ({bw['rel_err']:.5f}) | {bu['cosine']:.6f} ({bu['rel_err']:.5f}) | {brk['cosine']:.6f} ({brk['rel_err']:.5f})"
        _require(needle in text, f"Missing gradcheck row for {g['arm']} {g['checkpoint']} {g['regime']}")
    logs.append(f"PASS [gradcheck_reconcile]: all {len(R['gradchecks'])} gradcheck rows verified on disk")

    for fn, digest in hashes.items():
        _require(digest in text, f"Missing SHA-256 digest for {fn}")
    logs.append(f"PASS [sha256_reconcile]: all {len(hashes)} hashlib SHA-256 digests present in REPORT.md")
    return logs


def _generate_all(write_to_dir: Path | None = None) -> tuple[str, str, list[str]]:
    L = json.load(open(LOCK_PATH))
    D = json.load(open(DEV_PATH))
    R = json.load(open(RES_PATH))

    t_ep, mep = make_e_plus_table()
    t_em, mem = make_e_minus_table()
    _, m2t = make_2t_table()
    _, ms4 = make_s4_table()
    _, mq24 = make_quasigroup24_table()
    alg_meta = {"E_plus": mep, "E_minus": mem, "2T": m2t, "S_4": ms4, "quasigroup_24": mq24}

    # Cross-check regenerated Q24 SHA-256 against locked results_jcontrols.json (P5)
    stored_q24_sha = R["group_algebra_verified"]["quasigroup_24"]["table_sha256"]
    _require(
        mq24["table_sha256"] == stored_q24_sha,
        f"Regenerated quasigroup_24 table_sha256 ({mq24['table_sha256']}) != stored ({stored_q24_sha})!",
    )

    ext = extract_diagnostics(R, D, L, t_ep, t_em)
    extract_payload = {
        "schema_version": "d408_journal_controls_audit_extract_v2",
        "gradcheck_thresholds": L["gradcheck_thresholds"],
        "group_algebra_verified": alg_meta,
        **ext,
    }
    ext_path = (write_to_dir / "audit_extract.json") if write_to_dir else EXTRACT_PATH
    rep_path = (write_to_dir / "REPORT.md") if write_to_dir else REPORT_PATH

    tmp_ext = ext_path.with_suffix(".json.tmp")
    with open(tmp_ext, "w") as f:
        json.dump(extract_payload, f, indent=2)
    os.replace(tmp_ext, ext_path)

    files_to_hash = [
        "jcontrols_tasks.py",
        "jcontrols_engine.py",
        "dev_sweep_jcontrols.py",
        "run_jcontrols.py",
        "dev_sweep_jcontrols.json",
        "PREREG_LOCK.json",
        "results_jcontrols.json",
        "audit_extract.json",
        "generate_report.py",
    ]
    overrides = {"audit_extract.json": ext_path} if write_to_dir is not None else None
    hashes, shasum_raw = compute_sha256_table(files_to_hash, overrides=overrides)

    _require(R["prereg_lock"] == L, "Full PREREG_LOCK dict mismatch between results_jcontrols.json and PREREG_LOCK.json!")
    for fn, expected in L["code_and_dev_sha256"].items():
        _require(hashes[fn] == expected, f"LOCK MISMATCH on {fn}: expected {expected}, got {hashes[fn]}")
    for fn, expected in PINNED_ARCHIVE_DIGESTS.items():
        _require(hashes[fn] == expected, f"PINNED ARCHIVE MISMATCH on {fn}: expected {expected}, got {hashes[fn]}")
    _require(R["start_utc"] >= L["locked_at_utc"], "Fresh run started before PREREG_LOCK timestamp!")
    _require(R["finish_utc"] >= R["start_utc"], "Fresh run finished before it started!")

    prov_logs = [
        f"PASS [lock_verification]: full PREREG_LOCK.json dict equals results_jcontrols['prereg_lock'] and all {len(L['code_and_dev_sha256'])} locked code/dev files match bit-for-bit via hashlib.sha256",
        f"PASS [round1_pinned_digests]: PREREG_LOCK.json ({PINNED_ARCHIVE_DIGESTS['PREREG_LOCK.json']}) and results_jcontrols.json ({PINNED_ARCHIVE_DIGESTS['results_jcontrols.json']}) verified bit-identical",
        f"PASS [timestamp_order]: locked_at_utc ({L['locked_at_utc']}) <= start_utc ({R['start_utc']}) <= finish_utc ({R['finish_utc']}); sys.flags.optimize={R['sys_flags_optimize']}",
        f"PASS [algebra_reverify]: E_+, E_-, 2T, S_4, and non-group quasigroup_24 (table_sha256={mq24['table_sha256'][:16]}... matched stored, nonid_assoc={mq24['nonid_assoc_fraction']:.4f}, quad_fail={mq24['quadrangle_fail_rate']:.4f}) verified via explicit _require checks",
    ]
    rec_logs, rebuilt = reconcile_primary_from_raw(R)
    prov_logs.extend(rec_logs)

    report_md = build_report(R, D, L, rebuilt, alg_meta, ext, hashes, shasum_raw)
    tmp_rep = rep_path.with_suffix(".md.tmp")
    with open(tmp_rep, "w") as f:
        f.write(report_md)
    os.replace(tmp_rep, rep_path)

    disk_text = open(rep_path).read()
    prov_logs.extend(reconcile_disk_report(disk_text, R, ext, hashes))
    report_sha = sha256_file(rep_path)
    extract_sha = sha256_file(ext_path)
    prov_logs.append(f"PASS [extract_disk_hash]: audit_extract.json sha256 = {extract_sha} ({ext_path.stat().st_size} bytes)")
    prov_logs.append(f"PASS [report_disk_hash]: REPORT.md sha256 = {report_sha} ({len(disk_text)} chars)")
    return report_sha, extract_sha, prov_logs


def main() -> None:
    if "--stdout-hashes" in sys.argv:
        with tempfile.TemporaryDirectory() as td:
            r_sha, e_sha, _ = _generate_all(write_to_dir=Path(td))
        print(json.dumps({"report_sha256": r_sha, "extract_sha256": e_sha}))
        return

    if PROV_LOG_PATH.exists():
        PROV_LOG_PATH.unlink()

    report_sha, extract_sha, prov_logs = _generate_all(write_to_dir=None)

    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    p_std = subprocess.run([sys.executable, str(Path(__file__).resolve()), "--stdout-hashes"], capture_output=True, text=True, check=True, env=env)
    p_opt = subprocess.run([sys.executable, "-O", str(Path(__file__).resolve()), "--stdout-hashes"], capture_output=True, text=True, check=True, env=env)
    h_std = json.loads(p_std.stdout.strip())
    h_opt = json.loads(p_opt.stdout.strip())
    match = (
        h_std["report_sha256"] == h_opt["report_sha256"] == report_sha
        and h_std["extract_sha256"] == h_opt["extract_sha256"] == extract_sha
    )
    _require(match, f"Determinism mismatch: disk=({report_sha},{extract_sha}) std={h_std} opt={h_opt}")
    prov_logs.append(
        f"PASS [determinism]: generate_report.py python3 vs python3 -O: "
        f"REPORT.md (python3={h_std['report_sha256']}, python3-O={h_opt['report_sha256']}), "
        f"audit_extract.json (python3={h_std['extract_sha256']}, python3-O={h_opt['extract_sha256']}) -> MATCH=YES"
    )
    prov_logs.append("ALL CHECKS PASSED (EXIT=0)")

    with open(PROV_LOG_PATH, "w") as f:
        f.write("\n".join(prov_logs) + "\n")
    for line in prov_logs:
        print(line, flush=True)


if __name__ == "__main__":
    main()
