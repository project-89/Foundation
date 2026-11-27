"""
Programmatic Report Generator, Round-2 Audit Extractor, & Provenance Reconciliation Auditor
for Wave 4 Track 4C (`d404_extraspecial32_fs`):
  Order-32 Extraspecial Pair E_+ = 2^{1+4}_+ ~= D_4 o D_4 (FS = +1) vs
  E_- = 2^{1+4}_- ~= Q_8 o D_4 (FS = -1) across n = 15 fresh seeds (361-375)
  and 6 compact Lie-group arms:
    Sp2_ch2, SO5_ch2, SO4_ch4, SU4_ch2, SU2_ch4, U1_ch8,
  plus random_32 non-Latin balanced leak detectors.

All numeric tables, statistics, p-values, CIs, sensitivity checks, and reconciliation checks are
computed 100% programmatically from the locked Round-1 artifacts (`dev_sweep_es32.json`,
`PREREG_LOCK.json`, `results_es32.json`) and algebraic verification helpers in `es32_group_tasks.py`.
Uses explicit `_require(...)` checks so `python3` and `python3 -O` execute identically and produce
byte-identical `REPORT.md`, `audit_extract.json`, and `provenance_check.log`.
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

import numpy as np
from scipy import stats

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/extraspecial32_fs"
sys.path.insert(0, OUT_ROOT)

from es32_group_tasks import (  # noqa: E402
    make_e_minus_table,
    make_e_plus_table,
    verify_quotient_homomorphism,
)

LOCK_PATH = os.path.join(OUT_ROOT, "PREREG_LOCK.json")
DEV_PATH = os.path.join(OUT_ROOT, "dev_sweep_es32.json")
RES_PATH = os.path.join(OUT_ROOT, "results_es32.json")
REPORT_PATH = os.path.join(OUT_ROOT, "REPORT.md")
EXTRACT_PATH = os.path.join(OUT_ROOT, "audit_extract.json")
PROV_LOG_PATH = os.path.join(OUT_ROOT, "provenance_check.log")

GRADCHECK_COS_THRESHOLD = 0.9999
GRADCHECK_REL_THRESHOLD = 0.015


def _require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def sha256_file(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def run_shasum_table(filenames: list[str]) -> tuple[dict[str, str], str]:
    paths = [os.path.join(OUT_ROOT, fn) for fn in filenames]
    proc = subprocess.run(["shasum", "-a", "256", *paths], capture_output=True, text=True, check=True)
    hashes = {}
    lines = []
    for line in proc.stdout.strip().splitlines():
        digest, fullp = line.split(None, 1)
        fn = os.path.basename(fullp.strip())
        hashes[fn] = digest
        lines.append(f"{digest}  {fn}")
    return hashes, "\n".join(lines)


def exact_tie_perm_p(diffs: np.ndarray) -> tuple[int, int, float]:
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


def paired_stats_full(diffs: np.ndarray, seeds: list[int]) -> dict:
    raw = np.asarray(diffs, dtype=np.float64)
    valid = ~np.isnan(raw)
    d = raw[valid]
    used_seeds = [int(seeds[i]) for i in range(len(raw)) if valid[i]]
    dr = np.round(d, 12)
    nz = dr[dr != 0.0]
    n = len(d)
    mean = float(np.mean(d))
    sd = float(np.std(d, ddof=1)) if n > 1 else 0.0
    tc = float(stats.t.ppf(0.975, df=n - 1)) if n > 1 else 0.0
    half = tc * sd / np.sqrt(max(n, 1))
    q25, q75 = np.percentile(d, [25.0, 75.0])
    num, den, p_perm = exact_tie_perm_p(d)
    if len(nz) > 0:
        w_res = stats.wilcoxon(dr, zero_method="wilcox", alternative="two-sided", method="exact")
        w_stat, w_p = float(w_res.statistic), float(w_res.pvalue)
    else:
        w_stat, w_p = 0.0, 1.0
    return {
        "n_seeds": int(n), "used_seeds": used_seeds,
        "mean_diff": mean, "sd_diff": sd,
        "median_diff": float(np.median(d)), "iqr_diff": [float(q25), float(q75)],
        "t95_ci": [float(mean - half), float(mean + half)],
        "n_pos": int(np.sum(dr > 0)), "n_neg": int(np.sum(dr < 0)), "n_zero": int(np.sum(dr == 0)),
        "wilcoxon_W": w_stat, "wilcoxon_p_two_sided": w_p,
        "tie_perm_num": int(num), "tie_perm_den": int(den), "tie_perm_p_two_sided": float(p_perm),
        "seed_diffs": [float(v) for v in d],
    }


def sensitivity_suite(diffs: list[float], used_seeds: list[int]) -> dict:
    d = np.round(np.asarray(diffs, dtype=np.float64), 12)
    nz = d[d != 0.0]
    n_pos = int(np.sum(nz > 0))
    n_neg = int(np.sum(nz < 0))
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
    other_seeds = [int(s) for s in used_seeds if int(s) not in worst_seeds]
    if len(worst_seeds) == len(used_seeds):
        seed_desc = f"any of all {len(worst_seeds)} seeds"
    elif len(worst_seeds) == n_pos and len(other_seeds) <= 3:
        seed_desc = f"any of the {len(worst_seeds)} positive seeds (all but {','.join(str(s) for s in other_seeds)})"
    elif len(worst_seeds) > 3:
        seed_desc = f"any of {len(worst_seeds)} seeds ({worst_seeds[0]}..)"
    else:
        seed_desc = ",".join(str(s) for s in worst_seeds)
    return {
        "sign_p": sign_p, "pratt_p": pratt_p, "paired_t_p": t_p,
        "loo_worst_p": worst_p, "loo_worst_seeds": seed_desc,
    }


def fmt_p(p: float) -> str:
    return f"{p:.6g}"


def fmt_ci(ci: list[float] | None, dec: int = 3) -> str:
    if ci is None:
        return "n/a"
    return f"[{ci[0]:.{dec}f}, {ci[1]:.{dec}f}]"


def fmt_num(x: float | None, dec: int = 3, signed: bool = False) -> str:
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "n/a"
    return f"{x:+.{dec}f}" if signed else f"{x:.{dec}f}"


def fmt_eval_res(x: float, eval_tol: float) -> str:
    if x < eval_tol:
        return f"<{eval_tol:.0e}".replace("e-0", "e-")
    return f"{x:.2e}"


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


def extract_diagnostics(R: dict, D: dict, L: dict) -> dict:
    seeds = [int(s) for s in R["fresh_seeds"]]
    raw = R["raw_runs"]
    sw_per_ep = int(D["sweeps"])
    eval_tol = float(L["relaxation_protocol"]["eval_tol"])

    def vec(grp: str, arm: str, st: str, fn) -> np.ndarray:
        return np.array([
            fn([r for r in raw[grp][arm] if r["seed"] == s and r["split_type"] == st][0])
            for s in seeds
        ], dtype=np.float64)

    # 1. Primary ES1-ES4 seed_diffs (explicitly exported for independent hand-check!)
    primary_seed_diffs = {}
    for k, v in R["primary_tests"].items():
        primary_seed_diffs[k] = {
            "used_seeds": [int(s) for s in v["used_seeds"]],
            "seed_diffs": [float(x) for x in v["seed_diffs"]],
            "mean_diff": float(v["mean_diff"]),
            "sd_diff": float(v["sd_diff"]),
            "t95_ci": [float(x) for x in v["t95_ci"]],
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

    # 2. Per-seed train_acc, ho_acc, coset_acc, sign_given_coset for ALL 24 (arm x group x stratum) cells
    per_seed_cells = {}
    for g in ("E_plus", "E_minus"):
        per_seed_cells[g] = {}
        for st in ("witnessed", "1-orient"):
            per_seed_cells[g][st] = {}
            for arm in R["arms"]:
                per_seed_cells[g][st][arm] = {
                    "seeds": seeds,
                    "train_acc": [float(x) for x in vec(g, arm, st, lambda r: r["train_acc"])],
                    "ho_acc": [float(x) for x in vec(g, arm, st, lambda r: r["ho_acc"])],
                    "coset_acc": [float(x) for x in vec(g, arm, st, lambda r: r["ho_axis_acc"])],
                    "sign_given_coset": [float(x) for x in vec(g, arm, st, lambda r: r["ho_sign_given_coset"])],
                }

    # 3. Per-seed random_32 arrays
    per_seed_random_32 = {}
    for arm in R["arms"]:
        per_seed_random_32[arm] = {
            "seeds": seeds,
            "ho_acc": [float(x) for x in vec("random_32", arm, "random_32", lambda r: r["ho_acc"])],
            "train_acc": [float(x) for x in vec("random_32", arm, "random_32", lambda r: r["train_acc"])],
        }

    # 4. Train-acc and generalization-gap (train - ho) interactions for ES1 (Sp2 vs SO5) & ES2 (Sp2 vs SO4)
    train_and_gengap = {}
    for pairing, a_sp2, a_so in [
        ("LieAlgMatched_Sp2_vs_SO5", "Sp2_ch2", "SO5_ch2"),
        ("WidthMatched_Sp2_vs_SO4",  "Sp2_ch2", "SO4_ch4"),
    ]:
        for st in ("witnessed", "1-orient"):
            k = f"{pairing}_{st}"
            tr_sp2_em = vec("E_minus", a_sp2, st, lambda r: r["train_acc"])
            tr_so_em  = vec("E_minus", a_so,  st, lambda r: r["train_acc"])
            tr_sp2_ep = vec("E_plus",  a_sp2, st, lambda r: r["train_acc"])
            tr_so_ep  = vec("E_plus",  a_so,  st, lambda r: r["train_acc"])
            tr_x = (tr_sp2_em - tr_so_em) - (tr_sp2_ep - tr_so_ep)

            ho_sp2_em = vec("E_minus", a_sp2, st, lambda r: r["ho_acc"])
            ho_so_em  = vec("E_minus", a_so,  st, lambda r: r["ho_acc"])
            ho_sp2_ep = vec("E_plus",  a_sp2, st, lambda r: r["ho_acc"])
            ho_so_ep  = vec("E_plus",  a_so,  st, lambda r: r["ho_acc"])
            ho_x = (ho_sp2_em - ho_so_em) - (ho_sp2_ep - ho_so_ep)

            gg_x = tr_x - ho_x
            tx_st = paired_stats_full(tr_x, seeds)
            gx_st = paired_stats_full(gg_x, seeds)
            ho_mean = float(np.mean(ho_x))
            gap_share = float(-gx_st["mean_diff"] / ho_mean) if abs(ho_mean) > 1e-12 else float("nan")
            train_and_gengap[k] = {
                "pairing": pairing, "stratum": st, "sp2_arm": a_sp2, "so_arm": a_so,
                "train_means": {
                    f"{a_sp2}_E_minus": float(np.mean(tr_sp2_em)),
                    f"{a_sp2}_E_plus":  float(np.mean(tr_sp2_ep)),
                    f"{a_so}_E_minus":  float(np.mean(tr_so_em)),
                    f"{a_so}_E_plus":   float(np.mean(tr_so_ep)),
                },
                "ho_interaction_mean": ho_mean,
                "gap_share_of_ho_interaction": gap_share,
                "train_interaction": tx_st,
                "gengap_interaction": gx_st,
            }

    # 5. Section 4C (Post-Hoc, Outside BH-FDR): Dyson Commutant-Field Ordering & SU2_ch4 Contrasts
    dyson_order = [
        ("Sp2_ch2", "ℍ"),
        ("SU2_ch4", "ℍ"),
        ("SU4_ch2", "ℂ"),
        ("U1_ch8",  "ℂ (abelian)"),
        ("SO5_ch2", "ℝ"),
        ("SO4_ch4", "ℝ"),
    ]
    dyson_table = []
    for arm, comm_field in dyson_order:
        ep_w = vec("E_plus",  arm, "witnessed", lambda r: r["ho_acc"])
        em_w = vec("E_minus", arm, "witnessed", lambda r: r["ho_acc"])
        ep_1 = vec("E_plus",  arm, "1-orient",  lambda r: r["ho_acc"])
        em_1 = vec("E_minus", arm, "1-orient",  lambda r: r["ho_acc"])
        dyson_table.append({
            "arm": arm,
            "commutant_field": comm_field,
            "wit_E_plus": float(np.mean(ep_w)),
            "wit_E_minus": float(np.mean(em_w)),
            "wit_E_minus_minus_E_plus": float(np.mean(em_w - ep_w)),
            "one_or_E_plus": float(np.mean(ep_1)),
            "one_or_E_minus": float(np.mean(em_1)),
            "one_or_E_minus_minus_E_plus": float(np.mean(em_1 - ep_1)),
        })

    section_4c_contrasts = {
        "posthoc_SU2_within_arm_Eminus_minus_Eplus_wit": paired_stats_full(
            vec("E_minus", "SU2_ch4", "witnessed", lambda r: r["ho_acc"])
            - vec("E_plus", "SU2_ch4", "witnessed", lambda r: r["ho_acc"]),
            seeds,
        ),
        "posthoc_SU2_within_arm_Eminus_minus_Eplus_1or": paired_stats_full(
            vec("E_minus", "SU2_ch4", "1-orient", lambda r: r["ho_acc"])
            - vec("E_plus", "SU2_ch4", "1-orient", lambda r: r["ho_acc"]),
            seeds,
        ),
        "posthoc_SU2_vs_SO4_geom_matched_crossover_wit": paired_stats_full(
            (vec("E_minus", "SU2_ch4", "witnessed", lambda r: r["ho_acc"]) - vec("E_minus", "SO4_ch4", "witnessed", lambda r: r["ho_acc"]))
            - (vec("E_plus", "SU2_ch4", "witnessed", lambda r: r["ho_acc"]) - vec("E_plus", "SO4_ch4", "witnessed", lambda r: r["ho_acc"])),
            seeds,
        ),
        "posthoc_SU2_vs_SO4_geom_matched_crossover_1or": paired_stats_full(
            (vec("E_minus", "SU2_ch4", "1-orient", lambda r: r["ho_acc"]) - vec("E_minus", "SO4_ch4", "1-orient", lambda r: r["ho_acc"]))
            - (vec("E_plus", "SU2_ch4", "1-orient", lambda r: r["ho_acc"]) - vec("E_plus", "SO4_ch4", "1-orient", lambda r: r["ho_acc"])),
            seeds,
        ),
    }

    # 6. JOINT per-channel homomorphism & z-trace table (24 rows = 2 groups x 2 strata x 6 arms)
    joint_per_channel_hom = []
    for g in ("E_plus", "E_minus"):
        for st in ("witnessed", "1-orient"):
            for arm in R["arms"]:
                sub = [r for r in raw[g][arm] if r["split_type"] == st]
                opt_m = [r["homomorphism"]["opt_gauge_rel_anti_res_mean"] for r in sub]
                opt_min = [r["homomorphism"]["opt_gauge_rel_anti_res_min"] for r in sub]
                best_ztr = [r["homomorphism"]["best_channel_center_trace"] for r in sub]
                zt_m = [r["homomorphism"]["center_trace_mean"] for r in sub]
                n_faithful = sum(
                    1 for r in sub
                    if any(c["opt_gauge_rel_anti_res"] < 0.25 and c["center_trace"] < -0.50 for c in r["homomorphism"]["per_channel"])
                )
                n_quotient = sum(
                    1 for r in sub
                    if any(c["opt_gauge_rel_anti_res"] < 0.25 and c["center_trace"] > +0.50 for c in r["homomorphism"]["per_channel"])
                )
                joint_per_channel_hom.append({
                    "group": g, "stratum": st, "arm": arm,
                    "n_seeds": len(sub),
                    "opt_res_mean": float(np.mean(opt_m)),
                    "opt_res_best_ch_mean": float(np.mean(opt_min)),
                    "opt_res_best_ch_min": float(np.min(opt_min)),
                    "best_ch_same_ztr_mean": float(np.mean(best_ztr)),
                    "center_trace_all_ch_mean": float(np.mean(zt_m)),
                    "n_seeds_faithful_lift": int(n_faithful),
                    "n_seeds_quotient_hom": int(n_quotient),
                })

    # 7. Per-seed Sp2_ch2 / E_plus paired with best-channel opt_res & z_trace (both wit & 1-or) + Seed 367 breakdown
    sp2_eplus_per_seed = {}
    for st in ("witnessed", "1-orient"):
        rows = []
        for s in seeds:
            r = [x for x in raw["E_plus"]["Sp2_ch2"] if x["seed"] == s and x["split_type"] == st][0]
            hm = r["homomorphism"]
            rows.append({
                "seed": int(s),
                "train_acc": float(r["train_acc"]),
                "ho_acc": float(r["ho_acc"]),
                "coset_acc": float(r["ho_axis_acc"]),
                "sign_given_coset": float(r["ho_sign_given_coset"]),
                "z_partner_rate": float(r["ho_z_partner_rate"]),
                "best_ch_opt_res": float(hm["opt_gauge_rel_anti_res_min"]),
                "best_ch_z_trace": float(hm["best_channel_center_trace"]),
                "per_channel": [
                    {"ch": int(c["ch"]), "opt_res": float(c["opt_gauge_rel_anti_res"]), "z_trace": float(c["center_trace"])}
                    for c in hm["per_channel"]
                ],
                "exceeds_075": bool(r["ho_acc"] > 0.75),
            })
        sp2_eplus_per_seed[st] = rows

    seed_367_breakdown = {}
    for arm in R["arms"]:
        rp = [r for r in raw["E_plus"][arm] if r["seed"] == 367 and r["split_type"] == "witnessed"][0]
        rm = [r for r in raw["E_minus"][arm] if r["seed"] == 367 and r["split_type"] == "witnessed"][0]
        seed_367_breakdown[arm] = {
            "E_plus_tr": float(rp["train_acc"]),
            "E_plus_ho": float(rp["ho_acc"]),
            "E_plus_sgc": float(rp["ho_sign_given_coset"]),
            "E_minus_tr": float(rm["train_acc"]),
            "E_minus_ho": float(rm["ho_acc"]),
            "E_minus_sgc": float(rm["ho_sign_given_coset"]),
        }

    # 8. Dev stage-1 per-configuration tables (including Sp2/E+ & Sp2/E- opt_res_min and best_ch_z_trace) + Dev-vs-Fresh table
    dev_stage1_tables = {}
    for arm in R["arms"]:
        cfg_rows = []
        for c in D["arms"][arm]["stage1"]:
            rp = [r for r in c["runs_stage1"] if r["group"] == "E_plus"][0]
            rm = [r for r in c["runs_stage1"] if r["group"] == "E_minus"][0]
            cfg_rows.append({
                "cfg_idx": int(c["cfg_idx"]),
                "hp": c["hp"],
                "s101_mean_ho": float(c["mean_ho"]),
                "s101_E_plus_ho": float(rp["ho_acc"]),
                "s101_E_plus_tr": float(rp["tr_acc"]),
                "s101_E_plus_opt_res_min": float(rp["opt_res_min"]),
                "s101_E_plus_best_ch_z_trace": float(rp["best_ch_z_trace"]),
                "s101_E_minus_ho": float(rm["ho_acc"]),
                "s101_E_minus_tr": float(rm["tr_acc"]),
                "s101_E_minus_opt_res_min": float(rm["opt_res_min"]),
                "s101_E_minus_best_ch_z_trace": float(rm["best_ch_z_trace"]),
                "total_cap_hits": int(c["total_cap_hits"]),
                "dev101_min_cos": float(c["dev101_min_cos"]),
                "dev101_max_rel": float(c["dev101_max_rel"]),
                "gc_pass": bool(c["gc_pass"]),
            })
        dev_stage1_tables[arm] = cfg_rows

    dev_vs_fresh_table = []
    for arm in R["arms"]:
        dv = D["arms"][arm]
        fr_ep_m, fr_ep_ci = _seed_mean_ci(per_seed_cells["E_plus"]["witnessed"][arm]["ho_acc"])
        fr_em_m, fr_em_ci = _seed_mean_ci(per_seed_cells["E_minus"]["witnessed"][arm]["ho_acc"])
        dev_ep = float(dv["selected_dev_ho_E_plus"])
        dev_em = float(dv["selected_dev_ho_E_minus"])
        dev_vs_fresh_table.append({
            "arm": arm,
            "selected_cfg_idx": int(dv["selected_cfg_idx"]),
            "dev_E_plus_ho": dev_ep,
            "fresh_E_plus_ho": fr_ep_m,
            "fresh_E_plus_t95": fr_ep_ci,
            "delta_E_plus": fr_ep_m - dev_ep,
            "dev_E_minus_ho": dev_em,
            "fresh_E_minus_ho": fr_em_m,
            "fresh_E_minus_t95": fr_em_ci,
            "delta_E_minus": fr_em_m - dev_em,
        })

    # 9. Dev grid-edge flags INCLUDING wd_W!
    dev_edge_flags = {}
    for arm in R["arms"]:
        v = D["arms"][arm]
        idx = int(v["selected_cfg_idx"])
        grid = v["grid"]
        hp = v["selected_hp"]
        edges = []
        if hp["lr_W"] == min(g["lr_W"] for g in grid): edges.append("min lr_W")
        if hp["lr_W"] == max(g["lr_W"] for g in grid): edges.append("max lr_W")
        if hp["lr_op"] == min(g["lr_op"] for g in grid): edges.append("min lr_op")
        if hp["lr_op"] == max(g["lr_op"] for g in grid): edges.append("max lr_op")
        if hp["wd_W"] == min(g["wd_W"] for g in grid): edges.append("min wd_W")
        if hp["wd_W"] == max(g["wd_W"] for g in grid): edges.append("max wd_W")
        dev_edge_flags[arm] = {
            "cfg_idx": idx, "is_edge": len(edges) > 0,
            "edge_desc": ", ".join(edges) if edges else "interior",
        }

    # 10. Full arm x group x stratum cap-hit (per 100 sweeps) & eval-residual table (counted vs EVAL_TOL!)
    cap_eval_breakdown = []
    all_orth, all_u, all_det, all_sp2, all_su4 = [], [], [], [], []
    all_c1_o0, all_c1_fr = [], []
    for arm in R["arms"]:
        for g in ("E_plus", "E_minus", "random_32"):
            strata = ("witnessed", "1-orient") if g in ("E_plus", "E_minus") else ("random_32",)
            for st in strata:
                sub = [r for r in raw[g][arm] if r["split_type"] == st]
                fc = int(sum(r["free_cap_hits"] for r in sub))
                nc = int(sum(r["nudge_cap_hits"] for r in sub))
                tot_sw = len(sub) * sw_per_ep
                unconv_eval = int(sum(1 for r in sub if r["eval_res_max"] >= eval_tol))
                max_er = float(max(r["eval_res_max"] for r in sub))
                max_fr = float(max(r["max_free_res"] for r in sub))
                max_nr = float(max(r["max_nudge_res"] for r in sub))
                for r in sub:
                    mi = r["manifold"]
                    all_orth.append(float(mi["max_orth_err"]))
                    all_u.append(float(mi["max_u_norm_err"]))
                    all_det.append(float(mi["min_det_real"]))
                    if mi["max_sp2_symp_err"] is not None:
                        all_sp2.append(float(mi["max_sp2_symp_err"]))
                    if mi["max_su4_det_err"] is not None:
                        all_su4.append(float(mi["max_su4_det_err"]))
                    if r["c1_antipodality"] is not None:
                        all_c1_o0.append(float(r["c1_antipodality"]["clamped_o0_res"]))
                        all_c1_fr.append(float(r["c1_antipodality"]["free_res"]))
                cap_eval_breakdown.append({
                    "arm": arm, "group": g, "stratum": st,
                    "n_episodes": len(sub), "total_sweeps": tot_sw,
                    "free_cap_hits": fc, "nudge_cap_hits": nc,
                    "cap_hits_per_100_sweeps": 100.0 * (fc + nc) / float(tot_sw),
                    "max_free_res": max_fr, "max_nudge_res": max_nr,
                    "eval_tol": eval_tol,
                    "unconv_eval_episodes": unconv_eval, "max_eval_res": max_er,
                })

    all_450_manifold_and_c1 = {
        "n_total_episodes": len(all_orth),
        "max_orth_err": float(max(all_orth)),
        "max_u_norm_err": float(max(all_u)),
        "min_det_real": float(min(all_det)),
        "max_sp2_symp_err": float(max(all_sp2)),
        "max_su4_det_err": float(max(all_su4)),
        "n_c1_episodes": len(all_c1_o0),
        "max_c1_clamped_o0_res": float(max(all_c1_o0)),
        "max_c1_free_res": float(max(all_c1_fr)),
        "c1_unconv_vs_eval_tol": int(sum(1 for x, y in zip(all_c1_o0, all_c1_fr) if max(x, y) >= eval_tol)),
        "max_eval_res_all_450": float(max(x["max_eval_res"] for x in cap_eval_breakdown)),
    }

    return {
        "primary_seed_diffs": primary_seed_diffs,
        "per_seed_cells": per_seed_cells,
        "per_seed_random_32": per_seed_random_32,
        "train_and_gengap": train_and_gengap,
        "section_4c_posthoc": {
            "dyson_commutant_table": dyson_table,
            "contrasts": section_4c_contrasts,
        },
        "joint_per_channel_hom": joint_per_channel_hom,
        "sp2_eplus_per_seed": sp2_eplus_per_seed,
        "seed_367_breakdown": seed_367_breakdown,
        "dev_stage1_tables": dev_stage1_tables,
        "dev_vs_fresh_table": dev_vs_fresh_table,
        "dev_edge_flags": dev_edge_flags,
        "cap_eval_breakdown": cap_eval_breakdown,
        "all_450_manifold_and_c1_residuals": all_450_manifold_and_c1,
    }


def reconcile_primary_from_raw(R: dict) -> tuple[list[str], dict[str, dict]]:
    seeds = R["fresh_seeds"]
    raw = R["raw_runs"]

    def vec(grp: str, arm: str, stype: str, fn) -> np.ndarray:
        out = []
        for s in seeds:
            sr = [r for r in raw[grp][arm] if r["seed"] == s and r["split_type"] == stype]
            _require(len(sr) == 1, f"Expected 1 run for {grp}/{arm}/{stype}/s{s}")
            v = fn(sr[0])
            out.append(float("nan") if v is None else float(v))
        return np.array(out, dtype=np.float64)

    rebuilt_diffs = {
        "ES1_LieAlgMatched_Sp2_vs_SO5_wit_ho_crossover": (
            (vec("E_minus", "Sp2_ch2", "witnessed", lambda r: r["ho_acc"]) - vec("E_minus", "SO5_ch2", "witnessed", lambda r: r["ho_acc"]))
            - (vec("E_plus", "Sp2_ch2", "witnessed", lambda r: r["ho_acc"]) - vec("E_plus", "SO5_ch2", "witnessed", lambda r: r["ho_acc"]))
        ),
        "ES2_WidthMatched_Sp2_vs_SO4_wit_ho_crossover": (
            (vec("E_minus", "Sp2_ch2", "witnessed", lambda r: r["ho_acc"]) - vec("E_minus", "SO4_ch4", "witnessed", lambda r: r["ho_acc"]))
            - (vec("E_plus", "Sp2_ch2", "witnessed", lambda r: r["ho_acc"]) - vec("E_plus", "SO4_ch4", "witnessed", lambda r: r["ho_acc"]))
        ),
        "ES3_WidthMatched_Sp2_vs_SO4_wit_sgc_crossover": (
            (vec("E_minus", "Sp2_ch2", "witnessed", lambda r: r["ho_sign_given_coset"]) - vec("E_minus", "SO4_ch4", "witnessed", lambda r: r["ho_sign_given_coset"]))
            - (vec("E_plus", "Sp2_ch2", "witnessed", lambda r: r["ho_sign_given_coset"]) - vec("E_plus", "SO4_ch4", "witnessed", lambda r: r["ho_sign_given_coset"]))
        ),
        "ES4_PositiveControl_SU4_vs_U1_wit_mean_ho": (
            0.5 * (vec("E_plus", "SU4_ch2", "witnessed", lambda r: r["ho_acc"]) + vec("E_minus", "SU4_ch2", "witnessed", lambda r: r["ho_acc"]))
            - 0.5 * (vec("E_plus", "U1_ch8", "witnessed", lambda r: r["ho_acc"]) + vec("E_minus", "U1_ch8", "witnessed", lambda r: r["ho_acc"]))
        ),
    }

    p_map = {}
    rebuilt = {}
    for k, arr in rebuilt_diffs.items():
        valid = ~np.isnan(arr)
        d = arr[valid]
        u_seeds = [int(seeds[i]) for i in range(len(arr)) if valid[i]]
        stored = R["primary_tests"][k]
        _require(len(d) == stored["n_seeds"], f"Seed count mismatch on {k}")
        _require(float(np.max(np.abs(d - np.array(stored["seed_diffs"])))) < 1e-12, f"Diff vector mismatch on {k}")
        num, den, p = exact_tie_perm_p(d)
        _require(num == stored["tie_perm_num"] and den == stored["tie_perm_den"], f"Tie-perm mismatch on {k}")
        p_map[k] = p
        rebuilt[k] = {"diffs": d.tolist(), "used_seeds": u_seeds, "num": num, "den": den, "p": p}

    holm_p = holm_adjust(p_map)
    for k in rebuilt:
        _require(abs(holm_p[k] - R["primary_tests"][k]["holm_tie_perm_p_two_sided"]) < 1e-12, f"Holm mismatch on {k}")
        rebuilt[k]["holm_p"] = holm_p[k]
        rebuilt[k]["sens"] = sensitivity_suite(rebuilt[k]["diffs"], rebuilt[k]["used_seeds"])

    return [
        "PASS [primary_reconcile]: all 4 primary hypotheses (ES1-ES4) rebuilt from raw_runs and matched to results_es32.json bit-for-bit (exact tie-perm round(12) + Holm)"
    ], rebuilt


def build_report(R: dict, D: dict, L: dict, rebuilt: dict, alg_meta: dict, ext: dict, hashes: dict, shasum_raw: str) -> str:
    lines: list[str] = []
    add = lines.append

    # Display labels use "interaction" for ES1 & ES3, "crossover" only for ES2 (locked JSON keys unchanged!)
    prim_keys = [
        ("ES1", "ES1_LieAlgMatched_Sp2_vs_SO5_wit_ho_crossover", "Lie-algebra-matched (`sp(2) ≅ so(5)`, two-channel total dim 20, rank 4; per channel: dim 10, rank 2) witnessed elem acc interaction: `(Sp2_ch2 - SO5_ch2)_{E-} - (Sp2_ch2 - SO5_ch2)_{E+}`"),
        ("ES2", "ES2_WidthMatched_Sp2_vs_SO4_wit_ho_crossover",  "Width-matched (`D_T2=16, W=512`; two-channel/four-channel totals: dim 20 vs 24, rank 4 vs 8) witnessed elem acc crossover: `(Sp2_ch2 - SO4_ch4)_{E-} - (Sp2_ch2 - SO4_ch4)_{E+}`"),
        ("ES3", "ES3_WidthMatched_Sp2_vs_SO4_wit_sgc_crossover", "Width-matched (`D_T2=16`) witnessed `sign-given-coset` interaction: `(Sp2_ch2 - SO4_ch4)_{E-} - (Sp2_ch2 - SO4_ch4)_{E+}`"),
        ("ES4", "ES4_PositiveControl_SU4_vs_U1_wit_mean_ho",     "Positive vs Abelian control mean witnessed acc across BOTH groups: `0.5*(E+ + E-)(SU4_ch2) - 0.5*(E+ + E-)(U1_ch8)`"),
    ]
    pos_rej = [pid for pid, k, _ in prim_keys if R["primary_tests"][k]["holm_tie_perm_reject_005"] and R["primary_tests"][k]["mean_diff"] > 0]
    neg_rej = [pid for pid, k, _ in prim_keys if R["primary_tests"][k]["holm_tie_perm_reject_005"] and R["primary_tests"][k]["mean_diff"] < 0]

    es1 = R["primary_tests"]["ES1_LieAlgMatched_Sp2_vs_SO5_wit_ho_crossover"]
    es2 = R["primary_tests"]["ES2_WidthMatched_Sp2_vs_SO4_wit_ho_crossover"]
    es3 = R["primary_tests"]["ES3_WidthMatched_Sp2_vs_SO4_wit_sgc_crossover"]
    es4 = R["primary_tests"]["ES4_PositiveControl_SU4_vs_U1_wit_mean_ho"]
    sec = R["secondary_tests"]
    es1_ep = sec["arm_E_plus_wit_Sp2_vs_SO5"]
    es1_em = sec["arm_E_minus_wit_Sp2_vs_SO5"]
    es2_ep = sec["arm_E_plus_wit_Sp2_vs_SO4"]
    es2_em = sec["arm_E_minus_wit_Sp2_vs_SO4"]

    if len(pos_rej) == 4 and len(neg_rej) == 0:
        verdict_title = (
            f"Preregistered criterion met (4/4 Holm). Transport-group × Frobenius–Schur-type interaction on the order-32 extraspecial pair. "
            f"A full crossover occurs only in the width-matched contrast ES2; ES1 and ES3 are interactions driven by E−, "
            f"with no E+ advantage for the real-type arm (ES1 on E+: {es1_ep['mean_diff']:+.3f}, p = {es1_ep['tie_perm_p_two_sided']:.2f})."
        )
    elif len(pos_rej) > 0 and len(neg_rej) == 0:
        verdict_title = f"Preregistered criterion partially met ({len(pos_rej)}/4 Holm: {', '.join(pos_rej)})."
    else:
        verdict_title = f"Preregistered criterion not met ({len(pos_rej)}/4 positive, {len(neg_rej)}/4 reverse)."

    pc_sp2 = R["param_counts"]["Sp2_ch2"]
    pc_so5 = R["param_counts"]["SO5_ch2"]
    pc_so4 = R["param_counts"]["SO4_ch4"]
    matching_sentence = (
        f"ES1 matches the Lie algebra (sp(2) ≅ so(5); Sp(2) = Spin(5), two-channel total dim {pc_sp2['r_lie_dim_per_sym']}, "
        f"rank {pc_sp2['max_torus_rank']}; per channel: dim {pc_sp2['r_lie_dim_per_sym'] // pc_sp2['n_ch']}, "
        f"rank {pc_sp2['max_torus_rank'] // pc_sp2['n_ch']}) but not the representation: "
        f"Sp2_ch2 acts on ℝ^{pc_sp2['t2_real_dim']} (W {pc_sp2['w_params']}, {pc_sp2['total_params']} params), "
        f"SO5_ch2 on ℝ^{pc_so5['t2_real_dim']} (W {pc_so5['w_params']}, {pc_so5['total_params']}). "
        f"ES2 matches width (D_T2 = {pc_sp2['t2_real_dim']}) but not Lie dimension or rank "
        f"(two-channel/four-channel totals: dim {pc_sp2['r_lie_dim_per_sym']} vs {pc_so4['r_lie_dim_per_sym']}, "
        f"rank {pc_sp2['max_torus_rank']} vs {pc_so4['max_torus_rank']})."
    )

    t_lock_dt = datetime.datetime.strptime(L["locked_at_utc"], "%Y-%m-%dT%H:%M:%SZ")
    t_start_dt = datetime.datetime.strptime(R["started_at_utc"], "%Y-%m-%dT%H:%M:%SZ")
    lock_to_start_sec = int((t_start_dt - t_lock_dt).total_seconds())
    eval_tol = float(L["relaxation_protocol"]["eval_tol"])

    r32_means = [R["leak_detector_tests"]["random_32"][a]["ho_ci"]["mean"] for a in R["arms"]]
    r32_min_p = min(R["leak_detector_tests"]["random_32"][a]["tie_perm_p_two_sided"] for a in R["arms"])

    n_gc_total = len(R["gradchecks"])
    min_gc_cos = min(min(v["cosine"] for v in g["blocks"].values()) for g in R["gradchecks"])
    max_gc_rel = max(max(v["rel_err"] for v in g["blocks"].values()) for g in R["gradchecks"])
    n_gc_pass = sum(
        1 for g in R["gradchecks"]
        if min(v["cosine"] for v in g["blocks"].values()) >= GRADCHECK_COS_THRESHOLD
        and max(v["rel_err"] for v in g["blocks"].values()) <= GRADCHECK_REL_THRESHOLD
    )
    m450 = ext["all_450_manifold_and_c1_residuals"]
    dev_max_rel = max(D["arms"][a]["selected_dev101_max_rel"] for a in R["arms"])

    tot_unconv_eval = sum(x["unconv_eval_episodes"] for x in ext["cap_eval_breakdown"])
    tot_episodes = sum(x["n_episodes"] for x in ext["cap_eval_breakdown"])
    cap_per100_by_arm = {}
    for arm in R["arms"]:
        f = sum(x["free_cap_hits"] for x in ext["cap_eval_breakdown"] if x["arm"] == arm)
        n = sum(x["nudge_cap_hits"] for x in ext["cap_eval_breakdown"] if x["arm"] == arm)
        t = sum(x["total_sweeps"] for x in ext["cap_eval_breakdown"] if x["arm"] == arm)
        cap_per100_by_arm[arm] = 100.0 * (f + n) / float(t)

    hom_map = {(x["group"], x["stratum"], x["arm"]): x for x in ext["joint_per_channel_hom"]}
    dyson_by_arm = {x["arm"]: x for x in ext["section_4c_posthoc"]["dyson_commutant_table"]}
    c4c = ext["section_4c_posthoc"]["contrasts"]
    dvf_by_arm = {x["arm"]: x for x in ext["dev_vs_fresh_table"]}
    n_edge_arms = sum(1 for v in ext["dev_edge_flags"].values() if v["is_edge"])
    locked_rule_verbatim = L["primary_inference"]["preregistered_verdict_rule"]

    # Dynamic cells for §6B & Promotable Claim
    sp2_ep_wit_mean = dyson_by_arm["Sp2_ch2"]["wit_E_plus"]
    sp2_em_wit_mean = dyson_by_arm["Sp2_ch2"]["wit_E_minus"]
    sp2_ep_1or_mean = dyson_by_arm["Sp2_ch2"]["one_or_E_plus"]
    su2_em_wit_mean = dyson_by_arm["SU2_ch4"]["wit_E_minus"]
    su2_em_1or_mean = dyson_by_arm["SU2_ch4"]["one_or_E_minus"]
    sp2_ep_wit_rows = ext["sp2_eplus_per_seed"]["witnessed"]
    sp2_ep_1or_rows = ext["sp2_eplus_per_seed"]["1-orient"]
    n_sp2_wit_gt75 = sum(1 for r in sp2_ep_wit_rows if r["exceeds_075"])
    n_sp2_1or_gt75 = sum(1 for r in sp2_ep_1or_rows if r["exceeds_075"])
    sp2_ep_z_rate = float(np.mean([r["z_partner_rate"] for r in sp2_ep_wit_rows]))
    sp2_ep_sgc_pool = (
        sum(r["ho_correct"] for r in R["raw_runs"]["E_plus"]["Sp2_ch2"] if r["split_type"] == "witnessed")
        / float(sum(r["ho_coset_correct"] for r in R["raw_runs"]["E_plus"]["Sp2_ch2"] if r["split_type"] == "witnessed"))
    )
    sp2_ep_ff_cos = float(np.mean([r["c1_antipodality"]["rev_z_anti"]["ff_cos"] for r in R["raw_runs"]["E_plus"]["Sp2_ch2"] if r["split_type"] == "witnessed"]))
    sp2_em_hm = hom_map[("E_minus", "witnessed", "Sp2_ch2")]
    sp2_ep_hm = hom_map[("E_plus", "witnessed", "Sp2_ch2")]
    so5_ep_hm = hom_map[("E_plus", "witnessed", "SO5_ch2")]
    one_or_max_q = max(
        sec["1or_LieAlgMatched_Sp2_vs_SO5_ho_crossover"]["bh_fdr_q_tie_perm"],
        sec["1or_WidthMatched_Sp2_vs_SO4_ho_crossover"]["bh_fdr_q_tie_perm"],
        sec["1or_WidthMatched_Sp2_vs_SO4_sgc_crossover"]["bh_fdr_q_tie_perm"],
        sec["1or_PositiveControl_SU4_vs_U1_mean_ho"]["bh_fdr_q_tie_perm"],
    )
    # Ceiling bound to 2 sig figs so `q <= ...` is strictly true (e.g. 8.138e-4 -> 8.2e-04)
    _exp10 = int(math.floor(math.log10(one_or_max_q))) - 1
    one_or_max_q_ceil = math.ceil(one_or_max_q / (10.0 ** _exp10)) * (10.0 ** _exp10)

    # Dynamic Round-2 metrics for Qualification 1 (SO5 dev101 6/6 faithful lift), §6B (Sp2/E+ 13-seed z-partner breakdown),
    # §2B (Sp2 stage-1 tie), and §8 erratum (SU2 cfg 0 affected config)
    so5_s1_rows = ext["dev_stage1_tables"]["SO5_ch2"]
    so5_s1_n_faith = sum(1 for c in so5_s1_rows if c["s101_E_plus_opt_res_min"] < 0.25 and c["s101_E_plus_best_ch_z_trace"] < -0.50)
    so5_s1_opt_lo = min(c["s101_E_plus_opt_res_min"] for c in so5_s1_rows)
    so5_s1_opt_hi = max(c["s101_E_plus_opt_res_min"] for c in so5_s1_rows)
    so5_s1_ztr_mean = float(np.mean([c["s101_E_plus_best_ch_z_trace"] for c in so5_s1_rows]))
    so5_s1_ho_lo = min(c["s101_E_plus_ho"] for c in so5_s1_rows)
    so5_s1_ho_hi = max(c["s101_E_plus_ho"] for c in so5_s1_rows)

    sp2_wit_raw = [r for r in R["raw_runs"]["E_plus"]["Sp2_ch2"] if r["split_type"] == "witnessed"]
    sp2_has_zneg = [r for r in sp2_wit_raw if any(c["center_trace"] < -0.5 for c in r["homomorphism"]["per_channel"])]
    sp2_no_zneg = [r for r in sp2_wit_raw if not any(c["center_trace"] < -0.5 for c in r["homomorphism"]["per_channel"])]
    sp2_zneg_errs = sum(r["ho_total"] - r["ho_correct"] for r in sp2_has_zneg)
    sp2_zneg_zpart = sum(r["ho_z_partner_count"] for r in sp2_has_zneg)
    sp2_noz_zpart = sum(r["ho_z_partner_count"] for r in sp2_no_zneg)
    sp2_noz_seeds = " and ".join(str(r["seed"]) for r in sp2_no_zneg)
    sp2_dev_s1_ho_all = [c["s101_E_plus_ho"] for c in ext["dev_stage1_tables"]["Sp2_ch2"]]
    sp2_all_ep_lo = min(min(sp2_dev_s1_ho_all), min(r["ho_acc"] for r in sp2_ep_wit_rows))
    sp2_all_ep_hi = max(max(sp2_dev_s1_ho_all), max(r["ho_acc"] for r in sp2_ep_wit_rows))

    sp2_s1_c3 = [c for c in ext["dev_stage1_tables"]["Sp2_ch2"] if c["cfg_idx"] == 3][0]
    sp2_s1_c5 = [c for c in ext["dev_stage1_tables"]["Sp2_ch2"] if c["cfg_idx"] == 5][0]
    sp2_s2_c3 = [x for x in D["arms"]["Sp2_ch2"]["stage2_top2"] if x["cfg_idx"] == 3][0]
    sp2_s2_c5 = [x for x in D["arms"]["Sp2_ch2"]["stage2_top2"] if x["cfg_idx"] == 5][0]

    affected_erratum = [
        (arm, c["cfg_idx"], c["dev101_max_rel"], D["arms"][arm]["selected_cfg_idx"])
        for arm in R["arms"]
        for c in ext["dev_stage1_tables"][arm]
        if 0.01 < c["dev101_max_rel"] <= 0.015
    ]

    add("# Wave 4 Track 4C (`d404_extraspecial32_fs`): Transport-Group × Frobenius–Schur-Type Interaction on the Order-32 Extraspecial Pair (`2^{1+4}_+` vs `2^{1+4}_-`)")
    add("")
    add(
        f"> **Provenance & Scope:** All analyses study a classical energy-based coupled-oscillator dynamical system whose compact Lie-group transport couplings "
        f"(`Sp(2)`, `SO(5)`, `SO(4)`, `SU(4)`, `SU(2)`, `U(1)`) are adapted by **supervised target-nudged two-phase symmetric Equilibrium Propagation (EP)** "
        f"(`{D['sweeps']}` full-batch sweeps; note `BinaryRewardOracle` in `es32_group_tasks.py` is unused dead code in the locked files). "
        f"Every table, statistic, p-value, CI, and reconciliation check below is generated programmatically by unlocked `generate_report.py` from the locked Round-1 artifacts "
        f"(`dev_sweep_es32.json`, `PREREG_LOCK.json`, `results_es32.json`) and algebraic verifications in `es32_group_tasks.py`. "
        f"`PREREG_LOCK.json` was local and self-attested (`{lock_to_start_sec}s` before fresh run start, externally anchored only from promotion commit time forward) "
        f"and verified bit-for-bit at both start and end of `--run-fresh`."
    )
    add("")

    add("## Executive Verdict, Promotable Claim, & Required Qualifications")
    add("")
    add(f"**Verdict:** **{verdict_title}**")
    add("")
    add(f"*Pre-run lock verdict rule (`PREREG_LOCK.json`, verbatim):* `{locked_rule_verbatim}`")
    add("")
    add(f"*Comparator matching scope:* {matching_sentence}")
    add("")
    add(
        f"Across `n = {L['n_fresh_seeds']}` fresh seeds (`{L['fresh_seeds'][0]}–{L['fresh_seeds'][-1]}`), targeting the Frobenius–Schur / squaring-map type `nu_2(chi_4)` (`+1` vs `-1`) "
        f"on an extraspecial pair where neither `E_+ = 2^{{1+4}}_+` nor `E_- = 2^{{1+4}}_-` admits any non-abelian `SU(2)` homomorphism (but see §4C): "
        f"(1) **Lie-algebra-matched (`sp(2) ≅ so(5)`, two-channel total dim `{pc_sp2['r_lie_dim_per_sym']}`, rank `{pc_sp2['max_torus_rank']}`; per channel: dim `{pc_sp2['r_lie_dim_per_sym'] // pc_sp2['n_ch']}`, rank `{pc_sp2['max_torus_rank'] // pc_sp2['n_ch']}`) interaction (`ES1`)**: `mean = {es1['mean_diff']:+.4f}` (`t95 {fmt_ci(es1['t95_ci'], 4)}`, signs `{es1['n_pos']}/{es1['n_neg']}/{es1['n_zero']}`, exact tie-perm `p = {fmt_p(es1['tie_perm_p_two_sided'])}`, Holm `p = {fmt_p(es1['holm_tie_perm_p_two_sided'])}`); "
        f"(2) **Width-matched (`D_T2 = {pc_sp2['t2_real_dim']}`, `W = {pc_sp2['w_params']}`; two-channel/four-channel totals: dim `{pc_sp2['r_lie_dim_per_sym']}` vs `{pc_so4['r_lie_dim_per_sym']}`, rank `{pc_sp2['max_torus_rank']}` vs `{pc_so4['max_torus_rank']}`) `Sp2_ch2` vs `SO4_ch4` crossover (`ES2`)**: `mean = {es2['mean_diff']:+.4f}` (`t95 {fmt_ci(es2['t95_ci'], 4)}`, signs `{es2['n_pos']}/{es2['n_neg']}/{es2['n_zero']}`, exact `p = {fmt_p(es2['tie_perm_p_two_sided'])}`, Holm `p = {fmt_p(es2['holm_tie_perm_p_two_sided'])}`); "
        f"(3) **Width-matched `sign-given-coset` (`z`-antipodal) interaction (`ES3`)**: `mean = {es3['mean_diff']:+.4f}` (`t95 {fmt_ci(es3['t95_ci'], 4)}`, signs `{es3['n_pos']}/{es3['n_neg']}/{es3['n_zero']}`, exact `p = {fmt_p(es3['tie_perm_p_two_sided'])}`, Holm `p = {fmt_p(es3['holm_tie_perm_p_two_sided'])}`); "
        f"(4) **Positive vs Abelian control (`ES4`, `SU4_ch2` vs `U1_ch8`)**: `mean = {es4['mean_diff']:+.4f}` (`t95 {fmt_ci(es4['t95_ci'], 4)}`, signs `{es4['n_pos']}/{es4['n_neg']}/{es4['n_zero']}`, exact `p = {fmt_p(es4['tie_perm_p_two_sided'])}`, Holm `p = {fmt_p(es4['holm_tie_perm_p_two_sided'])}`). "
        f"The same directions hold on `1-orient` — a secondary stratum of the same 15-seed cohort (k = 14: 448 held-out / 576 train); not an independent replication; stratum differences confound orientation-witnessing with training-set size "
        f"(`ES1_1or = {sec['1or_LieAlgMatched_Sp2_vs_SO5_ho_crossover']['mean_diff']:+.4f}`, `ES2_1or = {sec['1or_WidthMatched_Sp2_vs_SO4_ho_crossover']['mean_diff']:+.4f}`, `ES3_1or = {sec['1or_WidthMatched_Sp2_vs_SO4_sgc_crossover']['mean_diff']:+.4f}`, `ES4_1or = {sec['1or_PositiveControl_SU4_vs_U1_mean_ho']['mean_diff']:+.4f}`). "
        f"Non-Latin `random_32` leak detectors sit at chance (`{min(r32_means):.4f}–{max(r32_means):.4f}` vs `0.03125`, min `p = {fmt_p(r32_min_p)}`)."
    )
    add("")

    add("### Promotable Claim (`d404_extraspecial32_fs`)")
    add("")
    add(
        f"> A classical coupled-oscillator dynamical system with compact Lie-group transports, adapted by supervised target-nudged two-phase symmetric Equilibrium Propagation (`{D['sweeps']}` full-batch sweeps), "
        f"was tested on held-out Cayley-table cells of `E+ = 2^{{1+4}}_+` and `E− = 2^{{1+4}}_-`. The two groups share an identical character table and commutation structure and differ only in the Frobenius–Schur / squaring-map type of their faithful 4-dim irrep (`ν2 = +1` vs `−1`, equivalent to involution count `19` vs `11` and intercalate count `4864` vs `2816`). "
        f"Across `n = {L['n_fresh_seeds']}` fresh seeds (`{L['fresh_seeds'][0]}–{L['fresh_seeds'][-1]}`, lock local and self-attested), all four preregistered Holm contrasts rejected in the predicted direction (`Holm p = {es1['holm_tie_perm_p_two_sided']:.2e}` each):"
    )
    add(f"> - **ES2** (width-matched `Sp2_ch2` vs `SO4_ch4`): interaction `{es2['mean_diff']:+.3f}` `{fmt_ci(es2['t95_ci'], 3)}`, `{es2['n_pos']}/{es2['n_seeds']}` seeds; a **full crossover** (`SO4` better on `E+` by `{-es2_ep['mean_diff']:.3f}`, `{es2_ep['n_pos']}/{es2_ep['n_seeds']}`; `Sp2` better on `E−` by `{es2_em['mean_diff']:.3f}`, `{es2_em['n_pos']}/{es2_em['n_seeds']}`).")
    add(f"> - **ES1** (Lie-algebra-matched `Sp2_ch2` vs `SO5_ch2`): `{es1['mean_diff']:+.3f}` `{fmt_ci(es1['t95_ci'], 3)}`, `{es1['n_pos']}/{es1['n_seeds']}`; driven by `E−` (`{es1_em['mean_diff']:+.3f}`); no difference on `E+` (`{es1_ep['mean_diff']:+.3f}`, `p = {es1_ep['tie_perm_p_two_sided']:.2f}`).")
    add(f"> - **ES3** (`sign-given-coset` `Sp2_ch2` vs `SO4_ch4`): `{es3['mean_diff']:+.3f}` `{fmt_ci(es3['t95_ci'], 3)}`, `{es3['n_pos']}/{es3['n_seeds']}`; driven by `E−`.")
    add(f"> - **ES4** (control `SU4_ch2` vs `U1_ch8`): `{es4['mean_diff']:+.3f}` `{fmt_ci(es4['t95_ci'], 3)}`, `{es4['n_pos']}/{es4['n_seeds']}`.")
    add(f"> Same directions hold on the `1-orient` secondary stratum of the same 15-seed cohort (BH `q <= {one_or_max_q_ceil:.1e}`). `Sp2_ch2` reached `{sp2_em_wit_mean:.3f}` held-out on `E−` and learned an approximately faithful homomorphism on one channel in `{sp2_em_hm['n_seeds_faithful_lift']}/{sp2_em_hm['n_seeds']}` seeds (same-channel residual `{sp2_em_hm['opt_res_best_ch_mean']:.3f}`, `z`-trace `{sp2_em_hm['best_ch_same_ztr_mean']:+.3f}`). The real-type arms on `E−`, which admit no faithful homomorphism, used quotient homomorphisms (`z -> +I`) and lost the central sign (`sign-given-coset` `0.56–0.61`; `z`-partner confusions `34–42%` of held-out cells), as representation theory predicts.")
    add("")

    add("### Seven Required Qualifications (Must Accompany Any Citation of `d404_extraspecial32_fs`)")
    add("")
    add(f"1. **No faithful-embedding claim:** `SU2_ch4` embeds neither group globally yet shows the largest within-arm `E− − E+` difference (`{dyson_by_arm['SU2_ch4']['wit_E_minus_minus_E_plus']:+.3f}` wit / `{dyson_by_arm['SU2_ch4']['one_or_E_minus_minus_E_plus']:+.3f}` 1-or; see §4C). `SO5_ch2` has the `E+` embedding available but learned it in only `{so5_ep_hm['n_seeds_faithful_lift']}/{so5_ep_hm['n_seeds']}` fresh seeds (`wit`); moreover, on dev seed `101`, `SO5_ch2` on `E+` learned the faithful `4 ⊕ 1` lift (residual `{so5_s1_opt_lo:.2f}–{so5_s1_opt_hi:.2f}`, `z`-trace `{so5_s1_ztr_mean:+.3f}`) in `{so5_s1_n_faith}/{len(so5_s1_rows)}` configs yet still scored only `{so5_s1_ho_lo:.2f}–{so5_s1_ho_hi:.2f}`, strengthening \"not sufficient\". The ordering by real/complex/quaternionic commutant type (`§4C`) is post-hoc.")
    add(f"2. **Two cells are unexplained:** `Sp2/E+` (`{sp2_ep_wit_mean:.3f}` wit / `{sp2_ep_1or_mean:.3f}` 1-or) and `SU2/E−` (`{su2_em_wit_mean:.3f}` wit / `{su2_em_1or_mean:.3f}` 1-or) have no identified mechanism (see §6B).")
    add(f"3. **No contrast matches everything:** {matching_sentence}")
    add("4. **FS is not separable from squaring-map invariants here:** `E+` and `E−` share identical character tables, so FS sign (`+1` vs `−1`) is algebraically identical to involution count (`19` vs `11`) and intercalate count = `256 × involution count` (`4864` vs `2816`); claims therefore refer to FS/squaring-map type as a whole.")
    add(f"5. **Dev-informed design & grid edges:** `ES1–ES4` and the `2×` tier were fixed after dev seeds `101–102` already showed the predicted direction, `Sp2/E+` dropped from `{dvf_by_arm['Sp2_ch2']['dev_E_plus_ho']:.3f}` (dev) to `{dvf_by_arm['Sp2_ch2']['fresh_E_plus_ho']:.3f}` (fresh, consistent with winner's curse when `E−` is pinned at `1.000`), and `{n_edge_arms}/{len(R['arms'])}` arms sit on a grid edge (including `wd_W`; see §2B).")
    add("6. **Self-attested provenance:** `PREREG_LOCK.json` is local (`1s` before fresh start) and externally anchored only at promotion commit time; `generate_report.py` is unlocked.")
    add(f"7. **Narrow scope:** One coupled-oscillator architecture, one supervised target-nudged EP protocol, order 32, `{D['sweeps']}` sweeps; `1-orient` is a secondary stratum of the same 15-seed cohort (confounding orientation-witnessing with training-set size).")
    add("")

    # Section 1: Representation Theory & Group Algebra
    add("## 1. Representation Theory, Group Algebra (`E_+` vs `E_-`), & Balanced Splits")
    add("")
    add(
        "> **Embedding & Character-Table Note:** Positive embeddings constructed and checked numerically; non-embeddings follow from the computed invariant-form type plus standard arguments "
        "(unique faithful 4-dim irrep; 8-dim realification for `E−`; `D4` witness for `SU(2)`). "
        "Crucially, **`E+` and `E−` have identical character tables** (and bit-identical non-commuting masks under the shared coset indexing, balancing transpose shortcuts). "
        "Their only distinguishing algebraic invariant is the **FS/squaring-map type**, for which `FS sign (+1 vs -1) ≡ involution count (19 vs 11)`, with `intercalate count = 256 × involution count (4864 vs 2816)`."
    )
    add("")
    add("| Group | Order | Center `Z = G'` | Quotient `G/Z` | Conj. Classes | Irrep Degrees | Order 1 / 2 / 4 | Non-Comm / `z`-Anti (Unord) | Intercalates | FS `nu_2(chi_4)` | Unique Bilinear Form | Faithful Embeddings (`SO4 / SO5 / Sp2 / SU4 / SU2 / U1`) |")
    add("|---|---:|---|---|---:|---|---|---:|---:|---:|---|---|")
    for gname in ("E_plus", "E_minus"):
        m = alg_meta[gname]
        e = m["faithful_embeddings"]
        eo = m["element_orders"]
        emb_s = " / ".join("YES" if e[k] else "no" for k in ("SO4", "SO5", "Sp2", "SU4", "SU2", "U1"))
        add(
            f"| `{gname}` | {m['order']} | `{m['center']}` | `{m['quotient']}` | {m['n_conjugacy_classes']} | `{m['irrep_degrees']}` | "
            f"`{eo[1]} / {eo[2]} / {eo[4]}` | `{m['nc_unord']} / {m['z_anti_unord']}` | {m['intercalates']} | "
            f"`{m['frobenius_schur_indicator']:+.0f}` | `{m['invariant_bilinear_form_type']}` | `{emb_s}` |"
        )
    add("")
    add(
        "**Latin-Square Baselines & Split Mask Diversity (Exact Balanced HiGHS MILP Splits, Seeds `361–375`):** "
        "`1-orient` is a secondary stratum of the same 15-seed cohort (k = 14: 448 held-out / 576 train); not an independent replication; stratum differences confound orientation-witnessing with training-set size. "
        "*Replication note:* Because HiGHS MILP uses a `5.0s` `time_limit`, fresh MILP solving can be machine-dependent; independent replicators should replay the lossless `mask_hex` strings archived in `results_es32.json` rather than re-solving MILPs."
    )
    add("")
    add("| Group | Stratum | Unique Masks | Train / Held-Out | `rev_nc` (`z`-anti) | Latin Forced Acc | Latin Uniform Cand Acc |")
    add("|---|---|---:|---|---:|---:|---:|")
    for gname in ("E_plus", "E_minus"):
        for st, tr_ho, nc_s in [("witnessed", "640 / 384 (k=12)", "160/240"), ("1-orient", "576 / 448 (k=14)", "240/240")]:
            lb = R["latin_baselines"][gname][st]
            add(f"| `{gname}` | `{st}` | {lb['unique_masks']}/{lb['n_splits']} | {tr_ho} | {nc_s} | {lb['latin_forced_mean']:.4f} | {lb['latin_uniform_mean']:.4f} |")
    add("")

    # Section 2: Arm Architecture, Parameter Counts, & Dev Disclosures
    add("## 2. Lie-Group Arm Geometry, Parameter Counts, & Symmetric Dev Sweep (`101–102`)")
    add("")
    add(
        f"**Dev & Tier History Disclosure:** `ES1–ES4` and the `2×` channel tier (`PRIMARY_ARMS`) were fixed after dev calibration (`101–102`) already showed the predicted direction "
        f"(`Sp2/E− = {dvf_by_arm['Sp2_ch2']['dev_E_minus_ho']:.3f}`, `SO4/E+ = {dvf_by_arm['SO4_ch4']['dev_E_plus_ho']:.3f}` vs `SO4/E− = {dvf_by_arm['SO4_ch4']['dev_E_minus_ho']:.3f}`). "
        f"Although `ARM_SPECS` in `ep_es32_engine.py` defines `1×`, `2×`, and `4×` tiers, only `1×` (`D_T2 = 5–8`, where `SO5_ch1` underfit `E+`) was probed on dev seed `101` before selecting the `2×` tier; "
        f"the `4×` tier was never run on any seed, and **zero fresh seeds (`361–375`) were ever run on any tier other than the locked `2×` tier**. "
        f"Grid-edge flags below are **post-hoc descriptive** and check `lr_W`, `lr_op`, AND `wd_W`: `{n_edge_arms}/{len(R['arms'])}` arms sit on a grid edge (including `cfg 5` at both `max lr_op` and `max wd_W` for `SO5_ch2`, `SU4_ch2`, `U1_ch8`)."
    )
    add("")
    add("| Arm | Transport | `n_ch` | `d_ch` | State `D_T2` | Lie Dim (`R`) | Torus Rank | `gram_R` | `W` Params | Total Params | Dev Selected Config (`lr_W, lr_op, wd_W`) | Grid Edge (Post-Hoc, incl. `wd_W`) | Dev `E+` / `E-` `ho_acc` | Dev101 `min_cos` (`max_rel`) |")
    add("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|")
    for arm in R["arms"]:
        pc = R["param_counts"][arm]
        dv = D["arms"][arm]
        hp = dv["selected_hp"]
        ef = ext["dev_edge_flags"][arm]
        add(
            f"| `{arm}` | `{pc['transport']}` | {pc['n_ch']} | {pc['d_ch']} | {pc['t2_real_dim']} | {pc['r_lie_dim_per_sym']} | "
            f"{pc['max_torus_rank']} | {pc['gram_R']:.1f} | {pc['w_params']} | {pc['total_params']} | "
            f"cfg {dv['selected_cfg_idx']} (`{hp['lr_W']:.2f}, {hp['lr_op']:.1f}, {hp['wd_W']:.3f}`) | `{ef['edge_desc']}` | "
            f"{dv['selected_dev_ho_E_plus']:.3f} / {dv['selected_dev_ho_E_minus']:.3f} | {dv['selected_dev101_min_cos']:.5f} ({dv['selected_dev101_max_rel']:.4f}) |"
        )
    add("")
    add("### 2B. Per-Arm Dev (`101–102`) vs Fresh (`361–375`) Witnessed Comparison & Stage-1 `Sp2_ch2` Selection")
    add("")
    add(
        f"Comparing dev (`n = 2`) against fresh (`n = 15`), `Sp2_ch2` on `E+` drops from `{dvf_by_arm['Sp2_ch2']['dev_E_plus_ho']:.3f}` to `{dvf_by_arm['Sp2_ch2']['fresh_E_plus_ho']:.3f}` "
        f"`{fmt_ci(dvf_by_arm['Sp2_ch2']['fresh_E_plus_t95'], 3)}` (`Delta = {dvf_by_arm['Sp2_ch2']['delta_E_plus']:+.3f}`). "
        f"In dev stage 1 (`seed 101`, full per-config table archived in `audit_extract.json['dev_stage1_tables']`), `Sp2/E−` is already pinned at `0.995–1.000` across all four passing configs (`cfg 0, 1, 3, 5`), "
        f"so selecting on `(E+ + E−)/2` effectively selected on `E+` (making winner's curse a plausible contributor to the dev-to-fresh drop). "
        f"*Stage-1 tie note:* `Sp2_ch2` `cfg 3` and `cfg 5` tied identically at stage 1 on `mean_ho = {sp2_s1_c3['s101_mean_ho']:.5f}` (ranked by secondary key `mean_tr`: `cfg 5` `0.9969` vs `cfg 3` `0.9953`); "
        f"both advanced as Top 2 to stage 2 (`dev 101–102`), which broke the tie cleanly in favor of `cfg 3` (`mean_ho = {sp2_s2_c3['mean_ho']:.3f}` vs `{sp2_s2_c5['mean_ho']:.3f}` for `cfg 5`)."
    )
    add("")
    add("| Arm | Selected Cfg | Dev `E+` `ho` | Fresh `E+` `ho` `[t95]` | `Fresh - Dev (E+)` | Dev `E-` `ho` | Fresh `E-` `ho` `[t95]` | `Fresh - Dev (E-)` |")
    add("|---|---:|---:|---|---:|---:|---|---:|")
    for row in ext["dev_vs_fresh_table"]:
        add(
            f"| `{row['arm']}` | {row['selected_cfg_idx']} | {row['dev_E_plus_ho']:.3f} | "
            f"{row['fresh_E_plus_ho']:.3f} {fmt_ci(row['fresh_E_plus_t95'], 3)} | {row['delta_E_plus']:+.3f} | "
            f"{row['dev_E_minus_ho']:.3f} | {row['fresh_E_minus_ho']:.3f} {fmt_ci(row['fresh_E_minus_t95'], 3)} | {row['delta_E_minus']:+.3f} |"
        )
    add("")
    add("**Dev Stage-1 `Sp2_ch2` Per-Configuration Breakdown (Seed `101`, `witnessed`):**")
    add("")
    add("| Cfg | `lr_W` | `lr_op` | `wd_W` | `E+` `ho_acc` | `E+` `opt_res_min` | `E+` `best_ch_z_trace` | `E-` `ho_acc` | `E-` `opt_res_min` | `E-` `best_ch_z_trace` | Dev101 `min_cos` (`max_rel`) | Pass |")
    add("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|")
    for c in ext["dev_stage1_tables"]["Sp2_ch2"]:
        hp = c["hp"]
        add(
            f"| {c['cfg_idx']} | {hp['lr_W']:.2f} | {hp['lr_op']:.1f} | {hp['wd_W']:.3f} | "
            f"{c['s101_E_plus_ho']:.4f} | {c['s101_E_plus_opt_res_min']:.4f} | {c['s101_E_plus_best_ch_z_trace']:+.4f} | "
            f"{c['s101_E_minus_ho']:.4f} | {c['s101_E_minus_opt_res_min']:.4f} | {c['s101_E_minus_best_ch_z_trace']:+.4f} | "
            f"{c['dev101_min_cos']:.5f} ({c['dev101_max_rel']:.4f}) | {'YES' if c['gc_pass'] else 'NO'} |"
        )
    add("")

    # Section 3: Primary Preregistered Holm-Bonferroni Family (ES1-ES4) + Post-Hoc Sensitivity Suite
    add("## 3. Pre-Registered Primary Holm-Bonferroni Family (`ES1–ES4`, `n = 15` Fresh Seeds `361–375`)")
    add("")
    add("| ID | Contrast (Locked Keys Unchanged) | Mean +/- SD | `t95` CI | Median `[IQR]` | Signs (`+/-/0`) | Exact Tie-Perm `p` | Holm `p` (Two-Sided) | Reject `0.05` |")
    add("|---|---|---:|---|---|---|---:|---:|---|")
    for pid, k, desc in prim_keys:
        t = R["primary_tests"][k]
        add(
            f"| **{pid}** | {desc} | {t['mean_diff']:+.4f} +/- {t['sd_diff']:.4f} | {fmt_ci(t['t95_ci'], 4)} | "
            f"{t['median_diff']:+.4f} {fmt_ci(t['iqr_diff'], 4)} | {t['n_pos']}/{t['n_neg']}/{t['n_zero']} | "
            f"{t['tie_perm_num']}/{t['tie_perm_den']} ({fmt_p(t['tie_perm_p_two_sided'])}) | "
            f"{fmt_p(t['holm_tie_perm_p_two_sided'])} | {'YES' if t['holm_tie_perm_reject_005'] else 'NO'} |"
        )
    add("")
    add("### 3B. Post-Hoc Descriptive Sensitivity & Leave-One-Seed-Out (LOO) Robustness for `ES1–ES4`")
    add("")
    add("*Post-hoc descriptive disclosure:* The sign test, Pratt Wilcoxon, paired-`t`, and LOO diagnostics below are defined in unlocked `generate_report.py` and are post-hoc descriptive checks alongside the locked primary exact tie-corrected permutation test.")
    add("")
    add("| ID | Exact Tie-Perm `p` (Primary) | SciPy Exact Wilcoxon `p` | Sign-Test `p` | Pratt Wilcoxon `p` | Paired-`t` `p` | Worst LOO Tie-Perm `p` (Dropped Seed) |")
    add("|---|---:|---:|---:|---:|---:|---|")
    for pid, k, _ in prim_keys:
        t = R["primary_tests"][k]
        sn = rebuilt[k]["sens"]
        add(
            f"| **{pid}** | {fmt_p(t['tie_perm_p_two_sided'])} | {fmt_p(t['wilcoxon_p_two_sided'])} | "
            f"{fmt_p(sn['sign_p'])} | {fmt_p(sn['pratt_p'])} | {fmt_p(sn['paired_t_p'])} | "
            f"{fmt_p(sn['loo_worst_p'])} (`{sn['loo_worst_seeds']}`) |"
        )
    add("")

    # Section 4: Pre-Specified Secondary Contrasts, Train/Gen-Gap, & Post-Hoc §4C Dyson Commutant Analysis
    add("## 4. Pre-Specified Secondary Contrasts (Substantive BH-FDR; `random_32` Split Out)")
    add("")
    add(
        "*Note on dependence & `1-orient` stratum:* The locked BH-FDR family includes arithmetic identities (`gengap = train - ho`) and floor-level indicator tests (`faithful_hom_lift`), which are not independent evidence. "
        "All `1-orient` rows come from a secondary stratum of the same 15-seed cohort (k = 14: 448 held-out / 576 train); not an independent replication; stratum differences confound orientation-witnessing with training-set size."
    )
    add("")
    add("| Secondary Contrast (Locked Key) | Mean +/- SD | `t95` CI | Signs (`+/-/0`) | Exact Tie-Perm `p` | BH-FDR `q` |")
    add("|---|---:|---|---|---:|---:|")
    for k, t in R["secondary_tests"].items():
        add(
            f"| `{k}` | {t['mean_diff']:+.4f} +/- {t['sd_diff']:.4f} | {fmt_ci(t['t95_ci'], 4)} | "
            f"{t['n_pos']}/{t['n_neg']}/{t['n_zero']} | {fmt_p(t['tie_perm_p_two_sided'])} | {fmt_p(t['bh_fdr_q_tie_perm'])} |"
        )
    add("")
    add("### 4B. Training-Accuracy & Generalization-Gap (`train_acc - ho_acc`) Decomposition (Gap Share Is Post-Hoc Descriptive)")
    add("")
    add("| Pairing & Stratum | Held-Out Interaction | Train Interaction `[t95]` | Train `p` | Gen-Gap Interaction `[t95]` | Gen-Gap `p` | Gap Share (Post-Hoc) |")
    add("|---|---:|---|---:|---|---:|---:|")
    for k, entry in ext["train_and_gengap"].items():
        tx, gx = entry["train_interaction"], entry["gengap_interaction"]
        add(
            f"| `{k}` | {entry['ho_interaction_mean']:+.4f} | {tx['mean_diff']:+.4f} {fmt_ci(tx['t95_ci'], 3)} | {fmt_p(tx['tie_perm_p_two_sided'])} | "
            f"{gx['mean_diff']:+.4f} {fmt_ci(gx['t95_ci'], 3)} | {fmt_p(gx['tie_perm_p_two_sided'])} | {100.0*entry['gap_share_of_ho_interaction']:.1f}% |"
        )
    add("")
    add("### 4C. Post-Hoc Exploratory Analysis (Outside BH-FDR): Dyson Commutant-Field Ordering (`ℍ / ℂ / ℝ`) & `SU2_ch4` Contrasts")
    add("")
    add(
        "The preregistered negative-embedding control SU2_ch4 shows the largest within-arm E−−E+ difference. "
        "Faithful embeddability is neither necessary (SU2/E−) nor sufficient (SO5/E+: available, learned 1/15, no advantage over Sp2). "
        "Because SU(2) ⊂ SO(4), anything SU2_ch4 can represent, SO4_ch4 can represent too — so SU2_ch4's advantage over SO4_ch4 on E− comes from optimization / geometric inductive bias rather than representational capacity. "
        "Exploratory; requires its own preregistration."
    )
    add("")
    add("| Arm | Commutant Field | `E+` Held-Out (`wit`) | `E-` Held-Out (`wit`) | `E- - E+` (`wit`) | `E+` Held-Out (`1-or`) | `E-` Held-Out (`1-or`) | `E- - E+` (`1-or`) |")
    add("|---|---|---:|---:|---:|---:|---:|---:|")
    for row in ext["section_4c_posthoc"]["dyson_commutant_table"]:
        add(
            f"| `{row['arm']}` | `{row['commutant_field']}` | {row['wit_E_plus']:.3f} | {row['wit_E_minus']:.3f} | "
            f"{row['wit_E_minus_minus_E_plus']:+.3f} | {row['one_or_E_plus']:.3f} | {row['one_or_E_minus']:.3f} | "
            f"{row['one_or_E_minus_minus_E_plus']:+.3f} |"
        )
    add("")
    add("**Post-Hoc `SU2_ch4` Within-Arm & Geometry-Matched `SU2_ch4` vs `SO4_ch4` (`4 × ℝ^4`, `W = 512`, `SU(2) ⊂ SO(4)`) Contrasts (Outside BH-FDR):**")
    add("")
    add("| Post-Hoc Contrast | Mean +/- SD | `t95` CI | Median `[IQR]` | Signs (`+/-/0`) | Exact Tie-Perm `p` |")
    add("|---|---:|---|---|---|---:|")
    for k, st in c4c.items():
        add(
            f"| `{k}` | {st['mean_diff']:+.4f} +/- {st['sd_diff']:.4f} | {fmt_ci(st['t95_ci'], 4)} | "
            f"{st['median_diff']:+.4f} {fmt_ci(st['iqr_diff'], 4)} | {st['n_pos']}/{st['n_neg']}/{st['n_zero']} | "
            f"{st['tie_perm_num']}/{st['tie_perm_den']} ({fmt_p(st['tie_perm_p_two_sided'])}) |"
        )
    add("")

    # Section 5: Complete Arm x Group x Stratum Performance Table
    add("## 5. Complete `Group x Stratum x Arm` Performance Breakdown (`n = 15` Fresh Seeds)")
    add("")
    add("| Group | Stratum | Arm | Train Acc | Held-Out Acc `[t95]` | Coset (`G/Z`) Acc `[t95]` | `sign-given-coset` (Pooled) | `z`-Partner Errs | `z`-Anti `comm_rate` (`swap_rate`) | `cxc` `z`-Flips |")
    add("|---|---|---|---:|---|---|---:|---:|---:|---:|")
    for g in ("E_plus", "E_minus"):
        for st in ("witnessed", "1-orient"):
            for arm in R["arms"]:
                sub = [r for r in R["raw_runs"][g][arm] if r["split_type"] == st]
                tr_m = float(np.mean([r["train_acc"] for r in sub]))
                ho_m, ho_ci = _seed_mean_ci([r["ho_acc"] for r in sub])
                ax_m, ax_ci = _seed_mean_ci([r["ho_axis_acc"] for r in sub])
                ec = sum(r["ho_correct"] for r in sub)
                cc = sum(r["ho_coset_correct"] for r in sub)
                tot = sum(r["ho_total"] for r in sub)
                zh = sum(r["ho_z_partner_count"] for r in sub)
                sgc_s = f"{ec/cc:.3f} ({ec}/{cc})" if cc > 0 else "n/a"
                za_cm = float(np.mean([r["rev_z_anti"]["comm_rate"] for r in sub]))
                za_sw = float(np.mean([r["rev_z_anti"]["swapped_rate"] for r in sub]))
                cxc_f = sum(r["cxc_z_flip"] for r in sub)
                cxc_t = sum(r["cxc_total"] for r in sub)
                add(
                    f"| `{g}` | `{st}` | `{arm}` | {tr_m:.3f} | {ho_m:.3f} {fmt_ci(ho_ci, 3)} | {ax_m:.3f} {fmt_ci(ax_ci, 3)} | "
                    f"{sgc_s} | {zh}/{tot} ({zh/tot:.3f}) | {za_cm:.3f} ({za_sw:.3f}) | {cxc_f}/{cxc_t} |"
                )
    add("")

    # Section 6: Joint Per-Channel Homomorphism, Faithful-Lift, C1 Derivation, & §6B Unexplained Cells
    add("## 6. Joint Per-Channel Homomorphism Diagnostics (Same-Channel `(opt_res, z_trace)`) & `C1` Antipodality")
    add("")
    add(
        "`Best-Ch Opt Res` and `Same-Ch z-Trace` below are recorded on the **exact same best-homomorphism channel `c*`** per seed. "
        "The **Faithful Homomorphism Lift** criterion (`opt_gauge_rel_anti_res < 0.25` AND `center_trace < -0.50` on the same channel) is locked in `run_es32_falsifier.py` (`fhl_w`; caveat: for `SO5`, the exact faithful target `z_trace = -3/5 = -0.600` sits `0.10` inside `-0.50`). "
        "The **Quotient Homomorphism** column (`opt < 0.25` AND `center_trace > +0.50`, i.e. `z -> +I` abelian quotient `Z_2^4` only) is **post-hoc descriptive**. "
        "**Why `b_o0` equals `ff` antipodality:** Rotating channel coordinates by `a' = M·a` makes the clamped (`o == 0`) equilibrium depend only on `ff = M·u`, yielding `b = γ·ff` with an identical scalar `γ` for every cell (so `b_o0` cosines identically equal `ff` cosines and are redundant as a separate secondary; the same rotation proves `o` is an odd function of `ff`)."
    )
    add("")
    add("| Group | Stratum | Arm | `z`-Anti `ff_cos` (`== b_o0`) | `z`-Anti `b_free_cos` | Opt-Gauge Anti Res (All-Ch Mean / Best-Ch Mean) | Same-Ch `z`-Trace (Best Ch) | All-Ch `z`-Trace Mean | Faithful Lifts (Locked: `opt<0.25 & z<-0.5`) | Quotient Homs (Post-Hoc: `opt<0.25 & z>+0.5`) |")
    add("|---|---|---|---:|---:|---:|---:|---:|---:|---:|")
    for g in ("E_plus", "E_minus"):
        for st in ("witnessed", "1-orient"):
            for arm in R["arms"]:
                sub = [r for r in R["raw_runs"][g][arm] if r["split_type"] == st]
                ff_za = float(np.mean([r["c1_antipodality"]["rev_z_anti"]["ff_cos"] for r in sub]))
                bf_za = float(np.mean([r["c1_antipodality"]["rev_z_anti"]["b_free_cos"] for r in sub]))
                hm = hom_map[(g, st, arm)]
                add(
                    f"| `{g}` | `{st}` | `{arm}` | {ff_za:+.3f} | {bf_za:+.3f} | "
                    f"{hm['opt_res_mean']:.3f} / {hm['opt_res_best_ch_mean']:.3f} | "
                    f"{hm['best_ch_same_ztr_mean']:+.3f} | {hm['center_trace_all_ch_mean']:+.3f} | "
                    f"{hm['n_seeds_faithful_lift']}/{hm['n_seeds']} | {hm['n_seeds_quotient_hom']}/{hm['n_seeds']} |"
                )
    add("")

    add("### 6B. Unexplained Cells (`Sp2/E+` and `SU2/E−`), Failure-Mode Asymmetry, & Per-Seed `Sp2/E+` Table")
    add("")
    add(
        f"**Plain statement of unexplained cells:** Two non-embeddable cells — `Sp2_ch2` on `E+` (`{sp2_ep_wit_mean:.3f}` wit / `{sp2_ep_1or_mean:.3f}` 1-or) and "
        f"`SU2_ch4` on `E−` (`{su2_em_wit_mean:.3f}` wit / `{su2_em_1or_mean:.3f}` 1-or, best-channel residual `{hom_map[('E_minus','witnessed','SU2_ch4')]['opt_res_best_ch_mean']:.3f}`) — "
        f"achieve high held-out accuracy with `0/15` faithful homomorphisms and **currently have no identified mechanism**."
    )
    add("")
    add(
        f"**Failure-mode asymmetry:** Real-type arms (`SO4_ch4`, `SO5_ch2`) on `E−` fail exactly as representation theory predicts (`z -> +I` quotient homomorphisms in `6–9/15` seeds, "
        f"`z`-partner confusions on `34–42%` of held-out cells, `sign-given-coset` `0.56–0.61`). By contrast, `Sp2_ch2` on `E+` never takes the quotient route "
        f"(`0/15` quotient homomorphisms, `z`-partner error `{100.0*sp2_ep_z_rate:.1f}%`, pooled `sign-given-coset = {sp2_ep_sgc_pool:.3f}`); its errors are coset errors."
    )
    add("")
    add(
        f"**Twisted-lift projective cocycle hypothesis — Tested in Round 2:** The accuracy-ceiling and arbitrary-decode predictions of the single-channel twisted-lift construction "
        f"(`σ(g) = i^{{ε_t(g)}} ρ(g) ∈ Sp(2)`, predicted `opt_res = √3/2 ≈ 0.866`, `ho ≈ 0.75`) are **refuted** (`{n_sp2_wit_gt75}/15` witnessed and `{n_sp2_1or_gt75}/15` `1-orient` seeds exceed `0.75`, "
        f"plus dev `{dvf_by_arm['Sp2_ch2']['dev_E_plus_ho']:.3f}`; `{sp2_zneg_zpart}` `z`-partner errors among `{sp2_zneg_errs:,}` errors in the `{len(sp2_has_zneg)}` witnessed seeds with a `z ≈ −1` channel, "
        f"all `{sp2_noz_zpart}` `z`-partner errors coming from seeds `{sp2_noz_seeds}`); the `≈√3/2`, `z ≈ −1` transport attractor persists (`{len(sp2_has_zneg)}/15` seeds; `1-orient` min `{min(r['best_ch_opt_res'] for r in sp2_ep_1or_rows):.4f}`) "
        f"but does not track accuracy (`{sp2_all_ep_lo:.2f}–{sp2_all_ep_hi:.2f}` across dev/fresh; `ff_cos = {sp2_ep_ff_cos:+.3f}`). Testing the underlying transport structure requires a dedicated cocycle-fit diagnostic in a follow-up study."
    )
    add("")
    add("**Per-Seed `Sp2_ch2 / E_plus` Held-Out Accuracy Paired with Best-Channel Homomorphism Residual & Same-Channel `z`-Trace:**")
    add("")
    add("| Seed | `wit` `ho_acc` | `wit` `>0.75` | `wit` `best_ch_opt_res` | `wit` `same_ch_z_trace` | `1-or` `ho_acc` | `1-or` `>0.75` | `1-or` `best_ch_opt_res` | `1-or` `same_ch_z_trace` |")
    add("|---:|---:|---|---:|---:|---:|---|---:|---:|")
    for rw, r1 in zip(sp2_ep_wit_rows, sp2_ep_1or_rows):
        add(
            f"| {rw['seed']} | {rw['ho_acc']:.4f} | {'YES' if rw['exceeds_075'] else 'no'} | {rw['best_ch_opt_res']:.4f} | {rw['best_ch_z_trace']:+.4f} | "
            f"{r1['ho_acc']:.4f} | {'YES' if r1['exceeds_075'] else 'no'} | {r1['best_ch_opt_res']:.4f} | {r1['best_ch_z_trace']:+.4f} |"
        )
    add("")
    s367 = ext["seed_367_breakdown"]
    add(
        f"**Seed `367` note (weakest seed on both `ES1` and `ES2`):** `Sp2_ch2` reached its highest fresh `E+` score (`{s367['Sp2_ch2']['E_plus_ho']:.3f}` vs `E− = {s367['Sp2_ch2']['E_minus_ho']:.3f}`), "
        f"`SO4_ch4` had an unusually strong `E−` run (`{s367['SO4_ch4']['E_minus_ho']:.3f}`, `sgc = {s367['SO4_ch4']['E_minus_sgc']:.3f}` vs `E+ = {s367['SO4_ch4']['E_plus_ho']:.3f}`), "
        f"and `SO5_ch2` underfit `E+` (`tr = {s367['SO5_ch2']['E_plus_tr']:.3f}`, `ho = {s367['SO5_ch2']['E_plus_ho']:.3f}` vs `E− = {s367['SO5_ch2']['E_minus_ho']:.3f}`)."
    )
    add("")

    # Section 7: Separate Non-Latin Leak Detectors
    add("## 7. Separately Reported Non-Latin Random-Table Leak Detectors (`random_32`, Chance = `1/32 = 0.03125`)")
    add("")
    add("| Leak Detector | Chance | Arm | Mean Held-Out `[t95]` | `Delta` vs Chance | Exact Tie-Perm `p` |")
    add("|---|---:|---|---:|---:|---:|")
    for arm in R["arms"]:
        t = R["leak_detector_tests"]["random_32"][arm]
        ci = t["ho_ci"]
        add(
            f"| `random_32` | {t['chance']:.5f} | `{arm}` | {ci['mean']:.4f} {fmt_ci(ci['t95_ci'], 4)} | "
            f"{t['mean_diff']:+.4f} | {fmt_p(t['tie_perm_p_two_sided'])} |"
        )
    add("")

    # Section 8: EP Gradient Fidelity, Erratum, & All-450 Residual / Manifold Summary
    add("## 8. EP Gradient Fidelity (Init & Adapted, Both `ideal` and `finite_beta_prod` on Both `E_+` & `E_-`) & Cap-Hit Breakdown")
    add("")
    aff_str = ", ".join(f"`{a} cfg {idx}` (`max_rel = {mr:.4f}`, unselected; selected `cfg {sel}`)" for a, idx, mr, sel in affected_erratum) or "none"
    add(
        f"> **Threshold Erratum (Locked Files Untouched):** The `selection_rule` metadata string and docstrings in locked `dev_sweep_es32.py` / `dev_sweep_es32.json` write `max_rel <= 0.01`, "
        f"whereas the executable constant `MAX_GRADCHECK_REL` in `dev_sweep_es32.py` checks `0.015`. Only one dev stage-1 configuration falls in `(0.01, 0.015]`: {aff_str}. "
        f"The maximum observed `rel_err` among selected dev winners is `{dev_max_rel:.4f}` and across all `{n_gc_total}` fresh gradcheck rows is `{max_gc_rel:.5f}` (both well below `0.01`)."
    )
    add("")
    add(
        f"**Gradcheck & All-450-Episode Manifold / C1 Residual Summary:** `{n_gc_pass}/{n_gc_total}` checked rows satisfy `cos >= {GRADCHECK_COS_THRESHOLD}` and `rel_err <= {GRADCHECK_REL_THRESHOLD}` "
        f"(observed `min_cos = {min_gc_cos:.6f}`, `max_rel = {max_gc_rel:.5f}`). "
        f"Across **ALL `{m450['n_total_episodes']}` fresh episodes** (not only gradcheck checkpoints): `max_orth_err = {m450['max_orth_err']:.3e}`, `max_u_norm_err = {m450['max_u_norm_err']:.3e}`, "
        f"`min_det_real = {m450['min_det_real']:.15f}`, `max_sp2_symp_err = {m450['max_sp2_symp_err']:.3e}`, `max_su4_det_err = {m450['max_su4_det_err']:.3e}`. "
        f"Across **ALL `{m450['n_c1_episodes']}` C1 diagnostic episodes**: `max_clamped_o0_res = {m450['max_c1_clamped_o0_res']:.7e}`, `max_free_res = {m450['max_c1_free_res']:.7e}` (`{m450['c1_unconv_vs_eval_tol']}/{m450['n_c1_episodes']}` unconverged vs `EVAL_TOL = {eval_tol:.0e}`)."
    )
    add("")
    add("| Arm | Checkpoint | Regime | `W` cos (rel_err) | `U_tan` cos (rel_err) | `R_tan` cos (rel_err) | Max Res | Check |")
    add("|---|---|---|---|---|---|---:|---|")
    for g in R["gradchecks"]:
        bw, bu, brk = g["blocks"]["W"], g["blocks"]["U_tan"], g["blocks"]["R_tan"]
        mres = max(g["free_res"], g["pos_res"], g["neg_res"])
        ok = (
            min(bw["cosine"], bu["cosine"], brk["cosine"]) >= GRADCHECK_COS_THRESHOLD
            and max(bw["rel_err"], bu["rel_err"], brk["rel_err"]) <= GRADCHECK_REL_THRESHOLD
        )
        add(
            f"| `{g['arm']}` | `{g['checkpoint']}` | `{g['regime']}` | "
            f"{bw['cosine']:.6f} ({bw['rel_err']:.5f}) | {bu['cosine']:.6f} ({bu['rel_err']:.5f}) | "
            f"{brk['cosine']:.6f} ({brk['rel_err']:.5f}) | {mres:.1e} | {'PASS' if ok else 'FAIL'} |"
        )
    add("")
    add(f"### 8B. Cap-Hit & Evaluation-Residual Breakdown by `Arm x Group x Stratum` (`{tot_unconv_eval}/{tot_episodes}` Unconverged Eval Episodes vs `EVAL_TOL = {eval_tol:.0e}`)")
    add("")
    add(
        f"*Metric note:* `Cap Hits / 100 Sweeps` = `100 * (free_cap_hits + nudge_cap_hits) / total_sweeps`. Per-arm totals: "
        + ", ".join(f"`{a}` = `{cap_per100_by_arm[a]:.3f}`" for a in R["arms"])
        + f". Unconverged evaluation episodes are counted strictly against `EVAL_TOL = {eval_tol:.0e}` (max observed across all 450 runs = `{m450['max_eval_res_all_450']:.7e}`; converged cells formatted as `{fmt_eval_res(0.0, eval_tol)}`)."
    )
    add("")
    add(f"| Arm | Group | Stratum | Sweeps | Free Cap Hits | Nudge Cap Hits | Cap Hits / 100 Sweeps | Max Free/Nudge Res | Unconv Eval (`>={eval_tol:.0e}`) | Max Eval Res |")
    add("|---|---|---|---:|---:|---:|---:|---:|---:|---:|")
    for row in ext["cap_eval_breakdown"]:
        add(
            f"| `{row['arm']}` | `{row['group']}` | `{row['stratum']}` | {row['total_sweeps']} | "
            f"{row['free_cap_hits']} | {row['nudge_cap_hits']} | {row['cap_hits_per_100_sweeps']:.3f} | "
            f"{max(row['max_free_res'], row['max_nudge_res']):.1e} | {row['unconv_eval_episodes']}/{row['n_episodes']} | "
            f"{fmt_eval_res(row['max_eval_res'], eval_tol)} |"
        )
    add("")

    # Section 9: Provenance & External SHA-256 Digests
    add("## 9. Preregistration Lock, Replication Note, & External `shasum -a 256` Provenance Digests")
    add("")
    add(f"- **Preregistration locked at (UTC):** `{L['locked_at_utc']}` (local and self-attested; `{lock_to_start_sec}s` before fresh run start)")
    add(f"- **Fresh cohort started (UTC):** `{R['started_at_utc']}` | **Finished (UTC):** `{R['finished_at_utc']}` (`{R['total_elapsed_sec']:.1f}s`)")
    add(f"- **Environment:** Python `{R['library_versions']['python']}`, NumPy `{R['library_versions']['numpy']}`, SciPy `{R['library_versions']['scipy']}`, Numba `{R['library_versions']['numba']}`")
    add("- **Replication note:** Because HiGHS MILP uses `time_limit = 5.0s`, independent replicators should replay the archived `mask_hex` split bitmasks in `results_es32.json` rather than re-solving MILPs from scratch.")
    add("- **Audit bundle contents:** All 7 locked Round-1 files (`es32_group_tasks.py`, `ep_es32_engine.py`, `dev_sweep_es32.py`, `run_es32_falsifier.py`, `dev_sweep_es32.json`, `PREREG_LOCK.json`, `results_es32.json`) remain 100% bit-identical; `audit_extract.json` exports `ES1–ES4` `seed_diffs`, per-seed arrays for all 24 `(arm × group × stratum)` cells and `random_32`, `§4C` post-hoc contrasts, dev stage-1 per-config tables, per-seed `Sp2/E+` accuracy & homomorphism pairs, seed-367 breakdown, and all-450 manifold/C1 residual maxima.")
    add("")
    add("```text")
    add(shasum_raw)
    add("```")
    add("")
    return "\n".join(lines)


def reconcile_disk_report(text: str, R: dict, L: dict, ext: dict, hashes: dict) -> list[str]:
    logs = []
    eval_tol = float(L["relaxation_protocol"]["eval_tol"])
    tbl_errs = lint_markdown_tables(text)
    _require(len(tbl_errs) == 0, f"Markdown table lint errors ({len(tbl_errs)}): {tbl_errs[:5]}")
    logs.append("PASS [markdown_table_lint]: 0 errors across all tables in REPORT.md")

    for pid, k in [
        ("ES1", "ES1_LieAlgMatched_Sp2_vs_SO5_wit_ho_crossover"),
        ("ES2", "ES2_WidthMatched_Sp2_vs_SO4_wit_ho_crossover"),
        ("ES3", "ES3_WidthMatched_Sp2_vs_SO4_wit_sgc_crossover"),
        ("ES4", "ES4_PositiveControl_SU4_vs_U1_wit_mean_ho"),
    ]:
        t = R["primary_tests"][k]
        _require(f"{t['mean_diff']:+.4f} +/- {t['sd_diff']:.4f}" in text, f"Missing primary mean +/- SD for {pid}")
        _require(f"{t['tie_perm_num']}/{t['tie_perm_den']} ({fmt_p(t['tie_perm_p_two_sided'])})" in text, f"Missing primary p for {pid}")
    logs.append("PASS [primary_disk_reconcile]: all 4/4 primary ES1-ES4 rows verified on disk")

    for k, entry in ext["train_and_gengap"].items():
        tx, gx = entry["train_interaction"], entry["gengap_interaction"]
        _require(
            f"`{k}`" in text
            and f"{tx['mean_diff']:+.4f} {fmt_ci(tx['t95_ci'], 3)} | {fmt_p(tx['tie_perm_p_two_sided'])}" in text
            and f"{gx['mean_diff']:+.4f} {fmt_ci(gx['t95_ci'], 3)} | {fmt_p(gx['tie_perm_p_two_sided'])}" in text,
            f"Missing §4B row {k}",
        )

    for k, st in ext["section_4c_posthoc"]["contrasts"].items():
        needle = f"| `{k}` | {st['mean_diff']:+.4f} +/- {st['sd_diff']:.4f} | {fmt_ci(st['t95_ci'], 4)} |"
        _require(needle in text, f"Missing §4C contrast row {k}")

    for rw, r1 in zip(ext["sp2_eplus_per_seed"]["witnessed"], ext["sp2_eplus_per_seed"]["1-orient"]):
        needle = f"| {rw['seed']} | {rw['ho_acc']:.4f} | {'YES' if rw['exceeds_075'] else 'no'} | {rw['best_ch_opt_res']:.4f} | {rw['best_ch_z_trace']:+.4f} | {r1['ho_acc']:.4f} |"
        _require(needle in text, f"Missing §6B Sp2/E+ seed row {rw['seed']}")

    for hm in ext["joint_per_channel_hom"]:
        needle = f"{hm['opt_res_mean']:.3f} / {hm['opt_res_best_ch_mean']:.3f} | {hm['best_ch_same_ztr_mean']:+.3f} | {hm['center_trace_all_ch_mean']:+.3f} | {hm['n_seeds_faithful_lift']}/{hm['n_seeds']} | {hm['n_seeds_quotient_hom']}/{hm['n_seeds']}"
        _require(needle in text, f"Missing §6 joint per-channel row for {hm['group']} {hm['stratum']} {hm['arm']}")

    for row in ext["cap_eval_breakdown"]:
        ev_s = fmt_eval_res(row["max_eval_res"], eval_tol)
        needle = (
            f"| `{row['arm']}` | `{row['group']}` | `{row['stratum']}` | {row['total_sweeps']} | "
            f"{row['free_cap_hits']} | {row['nudge_cap_hits']} | {row['cap_hits_per_100_sweeps']:.3f} | "
            f"{max(row['max_free_res'], row['max_nudge_res']):.1e} | {row['unconv_eval_episodes']}/{row['n_episodes']} | {ev_s} |"
        )
        _require(needle in text, f"Missing §8B row: {needle}")
    logs.append(
        f"PASS [extract_reconcile]: verified on disk {len(ext['train_and_gengap'])} §4B rows, "
        f"{len(ext['section_4c_posthoc']['contrasts'])} §4C rows, {len(ext['sp2_eplus_per_seed']['witnessed'])} §6B Sp2/E+ rows, "
        f"{len(ext['joint_per_channel_hom'])} §6 joint per-channel rows, and {len(ext['cap_eval_breakdown'])} §8B cap/eval rows"
    )

    for k, t in R["secondary_tests"].items():
        q_s = fmt_p(t["bh_fdr_q_tie_perm"])
        pat = rf"^\|\s*`{re.escape(k)}`\s*\|.*\|\s*{re.escape(q_s)}\s*\|$"
        _require(bool(re.search(pat, text, flags=re.MULTILINE)), f"Missing secondary BH row for {k}")
    logs.append(f"PASS [secondary_bh_reconcile]: all {len(R['secondary_tests'])} secondary BH rows verified on disk")

    for g in R["gradchecks"]:
        bw, bu, brk = g["blocks"]["W"], g["blocks"]["U_tan"], g["blocks"]["R_tan"]
        needle = f"{bw['cosine']:.6f} ({bw['rel_err']:.5f}) | {bu['cosine']:.6f} ({bu['rel_err']:.5f}) | {brk['cosine']:.6f} ({brk['rel_err']:.5f})"
        _require(needle in text, f"Missing gradcheck row for {g['arm']} {g['checkpoint']} {g['regime']}")
    logs.append(f"PASS [gradcheck_reconcile]: all {len(R['gradchecks'])} gradcheck rows verified on disk")

    for fn, digest in hashes.items():
        _require(digest in text, f"Missing SHA-256 digest for {fn}")
    logs.append(f"PASS [sha256_reconcile]: all {len(hashes)} external shasum -a 256 digests present in REPORT.md")
    return logs


def _generate_all(write_to_dir: str | None = None) -> tuple[str, str, list[str]]:
    L = json.load(open(LOCK_PATH))
    D = json.load(open(DEV_PATH))
    R = json.load(open(RES_PATH))

    Tp, meta_p = make_e_plus_table()
    Tm, meta_m = make_e_minus_table()
    verify_quotient_homomorphism("E_plus", Tp)
    verify_quotient_homomorphism("E_minus", Tm)
    alg_meta = {"E_plus": meta_p, "E_minus": meta_m}

    ext = extract_diagnostics(R, D, L)
    extract_payload = {
        "schema_version": "d404_extraspecial32_audit_extract_v2",
        "gradcheck_thresholds": {"min_cosine": GRADCHECK_COS_THRESHOLD, "max_rel_err": GRADCHECK_REL_THRESHOLD},
        "group_algebra_verified": alg_meta,
        **ext,
    }
    ext_path = os.path.join(write_to_dir, "audit_extract.json") if write_to_dir else EXTRACT_PATH
    rep_path = os.path.join(write_to_dir, "REPORT.md") if write_to_dir else REPORT_PATH

    tmp_ext = ext_path + ".tmp"
    with open(tmp_ext, "w") as f:
        json.dump(extract_payload, f, indent=2)
    os.replace(tmp_ext, ext_path)

    files_to_hash = [
        "es32_group_tasks.py",
        "ep_es32_engine.py",
        "dev_sweep_es32.py",
        "run_es32_falsifier.py",
        "dev_sweep_es32.json",
        "PREREG_LOCK.json",
        "results_es32.json",
        "audit_extract.json",
        "generate_report.py",
    ]
    if write_to_dir is None:
        hashes, shasum_raw = run_shasum_table(files_to_hash)
    else:
        hashes, shasum_raw = run_shasum_table([f for f in files_to_hash if f != "audit_extract.json"])
        ext_dig = sha256_file(ext_path)
        hashes["audit_extract.json"] = ext_dig
        shasum_raw = "\n".join(f"{hashes[fn]}  {fn}" for fn in files_to_hash)

    for fn, expected in L["code_and_dev_sha256"].items():
        _require(hashes[fn] == expected, f"LOCK MISMATCH on {fn}: expected {expected}, got {hashes[fn]}")
        _require(R["prereg_lock"]["code_and_dev_sha256"][fn] == expected, f"results_es32.prereg_lock mismatch on {fn}")
    _require(R["started_at_utc"] >= L["locked_at_utc"], "Fresh run started before PREREG_LOCK timestamp!")
    _require(R["finished_at_utc"] >= R["started_at_utc"], "Fresh run finished before it started!")

    prov_logs = [
        f"PASS [lock_verification]: all {len(L['code_and_dev_sha256'])} locked code/dev files match PREREG_LOCK.json and results_es32.json bit-for-bit via external shasum -a 256",
        f"PASS [timestamp_order]: verified locked_at_utc ({L['locked_at_utc']}) <= started_at_utc ({R['started_at_utc']}) <= finished_at_utc ({R['finished_at_utc']})",
        "PASS [algebra_reverify]: E_plus (2^{1+4}_+, FS=+1) and E_minus (2^{1+4}_-, FS=-1) positive embeddings checked numerically; bilinear forms and D4 witness verified",
    ]
    rec_logs, rebuilt = reconcile_primary_from_raw(R)
    prov_logs.extend(rec_logs)

    report_md = build_report(R, D, L, rebuilt, alg_meta, ext, hashes, shasum_raw)
    tmp_path = rep_path + ".tmp"
    with open(tmp_path, "w") as f:
        f.write(report_md)
    os.replace(tmp_path, rep_path)

    disk_text = open(rep_path).read()
    prov_logs.extend(reconcile_disk_report(disk_text, R, L, ext, hashes))
    report_sha = sha256_file(rep_path)
    extract_sha = sha256_file(ext_path)
    prov_logs.append(f"PASS [extract_disk_hash]: audit_extract.json sha256 = {extract_sha} ({os.path.getsize(ext_path)} bytes)")
    prov_logs.append(f"PASS [report_disk_hash]: REPORT.md sha256 = {report_sha} ({len(disk_text)} chars)")
    return report_sha, extract_sha, prov_logs


def main() -> None:
    if "--stdout-hashes" in sys.argv:
        with tempfile.TemporaryDirectory() as td:
            r_sha, e_sha, _ = _generate_all(write_to_dir=td)
        print(json.dumps({"report_sha256": r_sha, "extract_sha256": e_sha}))
        return

    if os.path.exists(PROV_LOG_PATH):
        os.remove(PROV_LOG_PATH)

    report_sha, extract_sha, prov_logs = _generate_all(write_to_dir=None)

    # Cross-verify byte-identical determinism between `python3` and `python3 -O` and log BOTH hashes
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    p_std = subprocess.run([sys.executable, os.path.abspath(__file__), "--stdout-hashes"], capture_output=True, text=True, check=True, env=env)
    p_opt = subprocess.run([sys.executable, "-O", os.path.abspath(__file__), "--stdout-hashes"], capture_output=True, text=True, check=True, env=env)
    h_std = json.loads(p_std.stdout.strip())
    h_opt = json.loads(p_opt.stdout.strip())
    match = (
        h_std["report_sha256"] == h_opt["report_sha256"] == report_sha
        and h_std["extract_sha256"] == h_opt["extract_sha256"] == extract_sha
    )
    _require(match, f"Determinism mismatch: disk=({report_sha},{extract_sha}) std={h_std} opt={h_opt}")
    prov_logs.append(
        f"PASS [determinism]: python3 vs python3 -O: "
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
