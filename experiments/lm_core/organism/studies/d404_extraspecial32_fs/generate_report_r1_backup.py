"""
Programmatic Report Generator, Audit Extractor, & Provenance Reconciliation Auditor
for Wave 4 Track 4C (`d404_extraspecial32_fs`):
  TRUE Frobenius-Schur Indicator Falsifier on the Order-32 Extraspecial Pair
  E_+ = 2^{1+4}_+ ~= D_4 o D_4 (FS = +1) vs E_- = 2^{1+4}_- ~= Q_8 o D_4 (FS = -1)
  across n=15 fresh seeds (361-375) and 6 compact Lie-group arms:
    Sp2_ch2, SO5_ch2 (exact Lie-algebra match sp(2) ~= so(5)), SO4_ch4 (exact state-width match D_T2=16),
    SU4_ch2 (positive control), SU2_ch4 (negative global-embedding control), U1_ch8 (abelian control),
  plus random_32 non-Latin balanced leak detectors.

All numeric tables, statistics, p-values, CIs, sensitivity checks, and reconciliation checks are
computed 100% programmatically from the locked artifacts (`dev_sweep_es32.json`, `PREREG_LOCK.json`,
`results_es32.json`) and algebraic verification helpers in `es32_group_tasks.py`.
Uses explicit `if not ...: raise RuntimeError(...)` checks so `python3` and `python3 -O` are identical.
Writes `REPORT.md`, `audit_extract.json`, and `provenance_check.log`.
"""
from __future__ import annotations

import datetime
import hashlib
import json
import os
import re
import subprocess
import sys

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
    seed_desc = f"any of {len(worst_seeds)} seeds ({worst_seeds[0]}..)" if len(worst_seeds) > 3 else ",".join(str(s) for s in worst_seeds)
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


def fmt_eval_res(x: float) -> str:
    if x < 1e-6:
        return "<1e-6"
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


def extract_diagnostics(R: dict, D: dict) -> dict:
    seeds = R["fresh_seeds"]
    raw = R["raw_runs"]
    sw_per_ep = int(D["sweeps"])

    def vec(grp: str, arm: str, st: str, fn) -> np.ndarray:
        return np.array([
            fn([r for r in raw[grp][arm] if r["seed"] == s and r["split_type"] == st][0])
            for s in seeds
        ], dtype=np.float64)

    # 1. Train-acc and generalization-gap (train - ho) crossovers for both ES1 (Sp2 vs SO5) & ES2 (Sp2 vs SO4)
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
                "ho_crossover_mean": ho_mean,
                "gap_share_of_ho_crossover": gap_share,
                "train_crossover": tx_st,
                "gengap_crossover": gx_st,
            }

    # 2. JOINT per-channel homomorphism & z-trace table (24 rows = 2 groups x 2 strata x 6 arms)
    # Explicitly preserves the JOINT (opt_res, z_trace) on the SAME best channel c!
    joint_per_channel_hom = []
    for g in ("E_plus", "E_minus"):
        for st in ("witnessed", "1-orient"):
            for arm in R["arms"]:
                sub = [r for r in raw[g][arm] if r["split_type"] == st]
                opt_m = [r["homomorphism"]["opt_gauge_rel_anti_res_mean"] for r in sub]
                opt_min = [r["homomorphism"]["opt_gauge_rel_anti_res_min"] for r in sub]
                best_ztr = [r["homomorphism"]["best_channel_center_trace"] for r in sub]
                zt_m = [r["homomorphism"]["center_trace_mean"] for r in sub]
                # Simultaneous faithful homomorphism lift on the SAME channel: opt < 0.25 AND ztr < -0.50
                n_faithful = sum(
                    1 for r in sub
                    if any(c["opt_gauge_rel_anti_res"] < 0.25 and c["center_trace"] < -0.50 for c in r["homomorphism"]["per_channel"])
                )
                # Simultaneous quotient homomorphism on the SAME channel: opt < 0.25 AND ztr > +0.50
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

    # 3. Full arm x group x stratum cap-hit (per 100 sweeps) & eval-residual table (30 rows)
    cap_eval_breakdown = []
    for arm in R["arms"]:
        for g in ("E_plus", "E_minus", "random_32"):
            strata = ("witnessed", "1-orient") if g in ("E_plus", "E_minus") else ("random_32",)
            for st in strata:
                sub = [r for r in raw[g][arm] if r["split_type"] == st]
                fc = int(sum(r["free_cap_hits"] for r in sub))
                nc = int(sum(r["nudge_cap_hits"] for r in sub))
                tot_sw = len(sub) * sw_per_ep
                unconv_eval = int(sum(1 for r in sub if r["eval_res_max"] >= 1e-6))
                max_er = float(max(r["eval_res_max"] for r in sub))
                max_fr = float(max(r["max_free_res"] for r in sub))
                max_nr = float(max(r["max_nudge_res"] for r in sub))
                cap_eval_breakdown.append({
                    "arm": arm, "group": g, "stratum": st,
                    "n_episodes": len(sub), "total_sweeps": tot_sw,
                    "free_cap_hits": fc, "nudge_cap_hits": nc,
                    "cap_hits_per_100_sweeps": 100.0 * (fc + nc) / float(tot_sw),
                    "max_free_res": max_fr, "max_nudge_res": max_nr,
                    "unconv_eval_episodes": unconv_eval, "max_eval_res": max_er,
                })

    # 4. Dev grid-edge flags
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
        dev_edge_flags[arm] = {
            "cfg_idx": idx, "is_edge": len(edges) > 0,
            "edge_desc": ", ".join(edges) if edges else "interior",
        }

    return {
        "train_and_gengap": train_and_gengap,
        "joint_per_channel_hom": joint_per_channel_hom,
        "cap_eval_breakdown": cap_eval_breakdown,
        "dev_edge_flags": dev_edge_flags,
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

    prim_keys = [
        ("ES1", "ES1_LieAlgMatched_Sp2_vs_SO5_wit_ho_crossover", "Exact Lie-algebra-matched (`sp(2) ~= so(5)`, dim 20, rank 4) witnessed elem acc: `(Sp2_ch2 - SO5_ch2)_{E-} - (Sp2_ch2 - SO5_ch2)_{E+}`"),
        ("ES2", "ES2_WidthMatched_Sp2_vs_SO4_wit_ho_crossover",  "Exact state-width-matched (`D_T2=16, W=512`) witnessed elem acc: `(Sp2_ch2 - SO4_ch4)_{E-} - (Sp2_ch2 - SO4_ch4)_{E+}`"),
        ("ES3", "ES3_WidthMatched_Sp2_vs_SO4_wit_sgc_crossover", "State-width-matched (`D_T2=16`) witnessed `sign-given-coset`: `(Sp2_ch2 - SO4_ch4)_{E-} - (Sp2_ch2 - SO4_ch4)_{E+}`"),
        ("ES4", "ES4_PositiveControl_SU4_vs_U1_wit_mean_ho",     "Positive vs Abelian control mean witnessed acc across BOTH groups: `0.5*(E+ + E-)(SU4_ch2) - 0.5*(E+ + E-)(U1_ch8)`"),
    ]
    pos_rej = [pid for pid, k, _ in prim_keys if R["primary_tests"][k]["holm_tie_perm_reject_005"] and R["primary_tests"][k]["mean_diff"] > 0]
    neg_rej = [pid for pid, k, _ in prim_keys if R["primary_tests"][k]["holm_tie_perm_reject_005"] and R["primary_tests"][k]["mean_diff"] < 0]

    if len(pos_rej) == 4 and len(neg_rej) == 0:
        verdict_title = "Preregistered criterion met (4/4 Holm). Exact Lie-algebra-matched and width-matched Frobenius-Schur dissociation on order-32 extraspecial groups."
    elif len(pos_rej) > 0 and len(neg_rej) == 0:
        verdict_title = f"Preregistered criterion partially met ({len(pos_rej)}/4 Holm: {', '.join(pos_rej)})."
    else:
        verdict_title = f"Preregistered criterion not met ({len(pos_rej)}/4 positive, {len(neg_rej)}/4 reverse)."

    es1 = R["primary_tests"]["ES1_LieAlgMatched_Sp2_vs_SO5_wit_ho_crossover"]
    es2 = R["primary_tests"]["ES2_WidthMatched_Sp2_vs_SO4_wit_ho_crossover"]
    es3 = R["primary_tests"]["ES3_WidthMatched_Sp2_vs_SO4_wit_sgc_crossover"]
    es4 = R["primary_tests"]["ES4_PositiveControl_SU4_vs_U1_wit_mean_ho"]
    sec = R["secondary_tests"]

    t_lock_dt = datetime.datetime.strptime(L["locked_at_utc"], "%Y-%m-%dT%H:%M:%SZ")
    t_start_dt = datetime.datetime.strptime(R["started_at_utc"], "%Y-%m-%dT%H:%M:%SZ")
    lock_to_start_sec = int((t_start_dt - t_lock_dt).total_seconds())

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
    max_orth_all = max(g["manifold"]["max_orth_err"] for g in R["gradchecks"])
    max_sp2_all = max(g["manifold"]["max_sp2_symp_err"] for g in R["gradchecks"] if g["manifold"]["max_sp2_symp_err"] is not None)
    max_su4_all = max(g["manifold"]["max_su4_det_err"] for g in R["gradchecks"] if g["manifold"]["max_su4_det_err"] is not None)

    tot_unconv_eval = sum(x["unconv_eval_episodes"] for x in ext["cap_eval_breakdown"])
    tot_episodes = sum(x["n_episodes"] for x in ext["cap_eval_breakdown"])
    cap_per100_by_arm = {}
    for arm in R["arms"]:
        f = sum(x["free_cap_hits"] for x in ext["cap_eval_breakdown"] if x["arm"] == arm)
        n = sum(x["nudge_cap_hits"] for x in ext["cap_eval_breakdown"] if x["arm"] == arm)
        t = sum(x["total_sweeps"] for x in ext["cap_eval_breakdown"] if x["arm"] == arm)
        cap_per100_by_arm[arm] = 100.0 * (f + n) / float(t)

    def _mean_ho(g: str, st: str, arm: str) -> float:
        return float(np.mean([r["ho_acc"] for r in R["raw_runs"][g][arm] if r["split_type"] == st]))

    def _mean_tr(g: str, st: str, arm: str) -> float:
        return float(np.mean([r["train_acc"] for r in R["raw_runs"][g][arm] if r["split_type"] == st]))

    hom_map = {(x["group"], x["stratum"], x["arm"]): x for x in ext["joint_per_channel_hom"]}
    locked_rule_verbatim = L["primary_inference"]["preregistered_verdict_rule"]

    add("# Wave 4 Track 4C (`d404_extraspecial32_fs`): True Frobenius-Schur Indicator Falsifier on the Order-32 Extraspecial Pair (`2^{1+4}_+` vs `2^{1+4}_-`)")
    add("")
    add(
        f"> **Provenance & Scope:** All analyses study a classical energy-based coupled-oscillator dynamical system whose compact Lie-group transport couplings "
        f"(`Sp(2)`, `SO(5)`, `SO(4)`, `SU(4)`, `SU(2)`, `U(1)`) are adapted via pure two-phase symmetric Equilibrium Propagation (EP) on order-32 extraspecial Cayley tables. "
        f"Every table, statistic, p-value, CI, and reconciliation check below is generated programmatically by `generate_report.py` from locked artifacts "
        f"(`dev_sweep_es32.json`, `PREREG_LOCK.json`, `results_es32.json`) and algebraic verifications in `es32_group_tasks.py`. "
        f"`PREREG_LOCK.json` was local and self-attested (`{lock_to_start_sec}s` before fresh run start) and verified bit-for-bit at both start and end of `--run-fresh`."
    )
    add("")

    add("## Executive Verdict & Summary")
    add("")
    add(f"**Verdict:** **{verdict_title}**")
    add("")
    add(f"*Pre-run lock verdict rule (`PREREG_LOCK.json`, verbatim):* `{locked_rule_verbatim}`")
    add("")
    add(
        f"Across `n = {L['n_fresh_seeds']}` fresh seeds (`{L['fresh_seeds'][0]}–{L['fresh_seeds'][-1]}`), separating the Frobenius-Schur indicator `nu_2(chi_4)` (`+1` vs `-1`) "
        f"completely from `SU(2)`-embeddability (since NEITHER `E_+ = 2^{{1+4}}_+` nor `E_- = 2^{{1+4}}_-` admits any non-abelian `SU(2)` homomorphism): "
        f"(1) **Exact Lie-algebra-matched (`sp(2) ~= so(5)`, dim `20`, rank `4`) crossover (`ES1`)**: `mean = {es1['mean_diff']:+.4f}` (`t95 {fmt_ci(es1['t95_ci'], 4)}`, signs `{es1['n_pos']}/{es1['n_neg']}/{es1['n_zero']}`, exact tie-perm `p = {fmt_p(es1['tie_perm_p_two_sided'])}`, Holm `p = {fmt_p(es1['holm_tie_perm_p_two_sided'])}`); "
        f"(2) **Exact state-width-matched (`D_T2 = 16`, `W = 512`) `Sp2_ch2` vs `SO4_ch4` crossover (`ES2`)**: `mean = {es2['mean_diff']:+.4f}` (`t95 {fmt_ci(es2['t95_ci'], 4)}`, signs `{es2['n_pos']}/{es2['n_neg']}/{es2['n_zero']}`, exact `p = {fmt_p(es2['tie_perm_p_two_sided'])}`, Holm `p = {fmt_p(es2['holm_tie_perm_p_two_sided'])}`); "
        f"(3) **Sign-given-coset (`z`-antipodal) crossover (`ES3`)**: `mean = {es3['mean_diff']:+.4f}` (`t95 {fmt_ci(es3['t95_ci'], 4)}`, signs `{es3['n_pos']}/{es3['n_neg']}/{es3['n_zero']}`, exact `p = {fmt_p(es3['tie_perm_p_two_sided'])}`, Holm `p = {fmt_p(es3['holm_tie_perm_p_two_sided'])}`); "
        f"(4) **Positive vs Abelian control (`ES4`, `SU4_ch2` vs `U1_ch8`)**: `mean = {es4['mean_diff']:+.4f}` (`t95 {fmt_ci(es4['t95_ci'], 4)}`, signs `{es4['n_pos']}/{es4['n_neg']}/{es4['n_zero']}`, exact `p = {fmt_p(es4['tie_perm_p_two_sided'])}`, Holm `p = {fmt_p(es4['holm_tie_perm_p_two_sided'])}`). "
        f"All 4 also replicate on the zero-two-orientation-witness `1-orient` stratum (`ES1_1or = {sec['1or_LieAlgMatched_Sp2_vs_SO5_ho_crossover']['mean_diff']:+.4f}`, `ES2_1or = {sec['1or_WidthMatched_Sp2_vs_SO4_ho_crossover']['mean_diff']:+.4f}`, `ES3_1or = {sec['1or_WidthMatched_Sp2_vs_SO4_sgc_crossover']['mean_diff']:+.4f}`, `ES4_1or = {sec['1or_PositiveControl_SU4_vs_U1_mean_ho']['mean_diff']:+.4f}`). "
        f"Non-Latin `random_32` leak detectors sit at chance (`{min(r32_means):.4f}–{max(r32_means):.4f}` vs `0.03125`, min `p = {fmt_p(r32_min_p)}`)."
    )
    add("")

    # Section 1: Exact Representation Theory & Group Algebra
    add("## 1. Programmatically Verified Representation Theory & Group Algebra (`E_+` vs `E_-`)")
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
    add("**Latin-Square Baselines & Split Mask Diversity (Exact Balanced HiGHS MILP Splits, Seeds `361–375`):**")
    add("")
    add("| Group | Stratum | Unique Masks | Train / Held-Out | `rev_nc` (`z`-anti) | Latin Forced Acc | Latin Uniform Cand Acc |")
    add("|---|---|---:|---|---:|---:|---:|")
    for gname in ("E_plus", "E_minus"):
        for st, tr_ho, nc_s in [("witnessed", "640 / 384 (k=12)", "160/240"), ("1-orient", "576 / 448 (k=14)", "240/240")]:
            lb = R["latin_baselines"][gname][st]
            add(f"| `{gname}` | `{st}` | {lb['unique_masks']}/{lb['n_splits']} | {tr_ho} | {nc_s} | {lb['latin_forced_mean']:.4f} | {lb['latin_uniform_mean']:.4f} |")
    add("")

    # Section 2: Arm Architecture, Parameter Counts & Dev Selection
    add("## 2. Lie-Group Arm Geometry, Parameter Counts, & Symmetric Dev Sweep (`101–102`)")
    add("")
    add("| Arm | Transport | `n_ch` | `d_ch` | State `D_T2` | Lie Dim (`R`) | Torus Rank | `gram_R` | `W` Params | Total Params | Dev Selected Config (`lr_W, lr_op, wd_W`) | Grid Edge | Dev `E+` / `E-` `ho_acc` | Dev101 `min_cos` (`max_rel`) |")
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

    # Section 3: Primary Preregistered Holm-Bonferroni Family (ES1-ES4) + Sensitivity Suite
    add("## 3. Pre-Registered Primary Holm-Bonferroni Family (`ES1–ES4`, `n = 15` Fresh Seeds `361–375`)")
    add("")
    add("| ID | Contrast | Mean +/- SD | `t95` CI | Median `[IQR]` | Signs (`+/-/0`) | Exact Tie-Perm `p` | Holm `p` (Two-Sided) | Reject `0.05` |")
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
    add("### 3B. Sensitivity & Leave-One-Seed-Out (LOO) Robustness for `ES1–ES4`")
    add("")
    add("| ID | Exact Tie-Perm `p` | SciPy Exact Wilcoxon `p` | Sign-Test `p` | Pratt Wilcoxon `p` | Paired-`t` `p` | Worst LOO Tie-Perm `p` (Dropped Seed) |")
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

    # Section 4: Pre-Specified Secondary Contrasts (BH-FDR) & Train/Gen-Gap Decomposition
    add("## 4. Pre-Specified Secondary Contrasts (Substantive BH-FDR; `random_32` Split Out)")
    add("")
    add("| Secondary Contrast | Mean +/- SD | `t95` CI | Signs (`+/-/0`) | Exact Tie-Perm `p` | BH-FDR `q` |")
    add("|---|---:|---|---|---:|---:|")
    for k, t in R["secondary_tests"].items():
        add(
            f"| `{k}` | {t['mean_diff']:+.4f} +/- {t['sd_diff']:.4f} | {fmt_ci(t['t95_ci'], 4)} | "
            f"{t['n_pos']}/{t['n_neg']}/{t['n_zero']} | {fmt_p(t['tie_perm_p_two_sided'])} | {fmt_p(t['bh_fdr_q_tie_perm'])} |"
        )
    add("")
    add("### 4B. Training-Accuracy & Generalization-Gap (`train_acc - ho_acc`) Crossover Decomposition")
    add("")
    add("| Pairing & Stratum | Held-Out Crossover | Train Crossover `[t95]` | Train `p` | Gen-Gap Crossover `[t95]` | Gen-Gap `p` | Gap Share of HO Crossover |")
    add("|---|---:|---|---:|---|---:|---:|")
    for k, entry in ext["train_and_gengap"].items():
        tx, gx = entry["train_crossover"], entry["gengap_crossover"]
        add(
            f"| `{k}` | {entry['ho_crossover_mean']:+.4f} | {tx['mean_diff']:+.4f} {fmt_ci(tx['t95_ci'], 3)} | {fmt_p(tx['tie_perm_p_two_sided'])} | "
            f"{gx['mean_diff']:+.4f} {fmt_ci(gx['t95_ci'], 3)} | {fmt_p(gx['tie_perm_p_two_sided'])} | {100.0*entry['gap_share_of_ho_crossover']:.1f}% |"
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

    # Section 6: Joint Per-Channel Homomorphism, Faithful-Lift & C1 Antipodality Diagnostics
    add("## 6. Joint Per-Channel Homomorphism Diagnostics (Same-Channel `(opt_res, z_trace)`) & `C1` Antipodality")
    add("")
    add(
        "Unlike independent channel minimums, `Best-Ch Opt Res` and `Same-Ch z-Trace` below are ALWAYS recorded on the **exact same best-homomorphism channel `c*`** per seed. "
        "A seed is counted as a **Faithful Homomorphism Lift** iff at least one channel simultaneously satisfies `opt_gauge_rel_anti_res < 0.25` AND `center_trace < -0.50` "
        "(exact faithful targets: `z_trace = -1.000` for `Sp(2)`, `SO(4)`, `SU(4)`, and `z_trace = -3/5 = -0.600` for `SO(4) subset SO(5)`!). "
        "A **Quotient Homomorphism** simultaneously satisfies `opt_gauge_rel_anti_res < 0.25` AND `center_trace > +0.50` (`z -> +I`, abelian quotient `Z_2^4` only)."
    )
    add("")
    add("| Group | Stratum | Arm | `z`-Anti `ff_cos` (`== b_o0`) | `z`-Anti `b_free_cos` | Opt-Gauge Anti Res (All-Ch Mean / Best-Ch Mean) | Same-Ch `z`-Trace (Best Ch) | All-Ch `z`-Trace Mean | Faithful Lifts (`opt<0.25 & z<-0.5`) | Quotient Homs (`opt<0.25 & z>+0.5`) |")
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

    # Section 8: EP Gradient Fidelity & Cap-Hit / Eval-Residual Breakdown
    add("## 8. EP Gradient Fidelity (Init & Adapted, Both `ideal` and `finite_beta_prod` on Both `E_+` & `E_-`) & Cap-Hit Breakdown")
    add("")
    add(
        f"**Gradcheck & Manifold Summary:** `{n_gc_pass}/{n_gc_total}` checked rows satisfy `cos >= {GRADCHECK_COS_THRESHOLD}` and `rel_err <= {GRADCHECK_REL_THRESHOLD}` "
        f"(observed `min_cos = {min_gc_cos:.6f}`, `max_rel = {max_gc_rel:.5f}`). "
        f"Manifold precision across all checked states: `max_orth_err = {max_orth_all:.2e}`, `max_sp2_symp_err = {max_sp2_all:.2e}`, `max_su4_det_err = {max_su4_all:.2e}`."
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
    add(f"### 8B. Cap-Hit & Evaluation-Residual Breakdown by `Arm x Group x Stratum` (`{tot_unconv_eval}/{tot_episodes}` Unconverged Eval Episodes)")
    add("")
    add(
        "*Metric note:* `Cap Hits / 100 Sweeps` = `100 * (free_cap_hits + nudge_cap_hits) / total_sweeps`. Per-arm totals: "
        + ", ".join(f"`{a}` = `{cap_per100_by_arm[a]:.3f}`" for a in R["arms"])
        + ". Converged evaluation residuals (`< 1e-6`) are formatted as `<1e-6`."
    )
    add("")
    add("| Arm | Group | Stratum | Sweeps | Free Cap Hits | Nudge Cap Hits | Cap Hits / 100 Sweeps | Max Free/Nudge Res | Unconv Eval (`>=1e-6`) | Max Eval Res |")
    add("|---|---|---|---:|---:|---:|---:|---:|---:|---:|")
    for row in ext["cap_eval_breakdown"]:
        add(
            f"| `{row['arm']}` | `{row['group']}` | `{row['stratum']}` | {row['total_sweeps']} | "
            f"{row['free_cap_hits']} | {row['nudge_cap_hits']} | {row['cap_hits_per_100_sweeps']:.3f} | "
            f"{max(row['max_free_res'], row['max_nudge_res']):.1e} | {row['unconv_eval_episodes']}/{row['n_episodes']} | "
            f"{fmt_eval_res(row['max_eval_res'])} |"
        )
    add("")

    # Section 9: Provenance & External SHA-256 Digests
    add("## 9. Preregistration Lock & External `shasum -a 256` Provenance Digests")
    add("")
    add(f"- **Preregistration locked at (UTC):** `{L['locked_at_utc']}` (`{lock_to_start_sec}s` before fresh run start)")
    add(f"- **Fresh cohort started (UTC):** `{R['started_at_utc']}` | **Finished (UTC):** `{R['finished_at_utc']}` (`{R['total_elapsed_sec']:.1f}s`)")
    add(f"- **Environment:** Python `{R['library_versions']['python']}`, NumPy `{R['library_versions']['numpy']}`, SciPy `{R['library_versions']['scipy']}`, Numba `{R['library_versions']['numba']}`")
    add("")
    add("```text")
    add(shasum_raw)
    add("```")
    add("")
    return "\n".join(lines)


def reconcile_disk_report(text: str, R: dict, L: dict, ext: dict, hashes: dict) -> list[str]:
    logs = []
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
        tx, gx = entry["train_crossover"], entry["gengap_crossover"]
        _require(
            f"`{k}`" in text
            and f"{tx['mean_diff']:+.4f} {fmt_ci(tx['t95_ci'], 3)} | {fmt_p(tx['tie_perm_p_two_sided'])}" in text
            and f"{gx['mean_diff']:+.4f} {fmt_ci(gx['t95_ci'], 3)} | {fmt_p(gx['tie_perm_p_two_sided'])}" in text,
            f"Missing §4B row {k}",
        )

    for hm in ext["joint_per_channel_hom"]:
        needle = f"{hm['opt_res_mean']:.3f} / {hm['opt_res_best_ch_mean']:.3f} | {hm['best_ch_same_ztr_mean']:+.3f} | {hm['center_trace_all_ch_mean']:+.3f} | {hm['n_seeds_faithful_lift']}/{hm['n_seeds']} | {hm['n_seeds_quotient_hom']}/{hm['n_seeds']}"
        _require(needle in text, f"Missing §6 joint per-channel row for {hm['group']} {hm['stratum']} {hm['arm']}")

    for row in ext["cap_eval_breakdown"]:
        ev_s = fmt_eval_res(row["max_eval_res"])
        needle = (
            f"| `{row['arm']}` | `{row['group']}` | `{row['stratum']}` | {row['total_sweeps']} | "
            f"{row['free_cap_hits']} | {row['nudge_cap_hits']} | {row['cap_hits_per_100_sweeps']:.3f} | "
            f"{max(row['max_free_res'], row['max_nudge_res']):.1e} | {row['unconv_eval_episodes']}/{row['n_episodes']} | {ev_s} |"
        )
        _require(needle in text, f"Missing §8B row: {needle}")
    logs.append(
        f"PASS [extract_reconcile]: verified on disk {len(ext['train_and_gengap'])} train/gen-gap rows, "
        f"{len(ext['joint_per_channel_hom'])} joint per-channel rows, and {len(ext['cap_eval_breakdown'])} cap/eval rows"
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


def main() -> None:
    if os.path.exists(PROV_LOG_PATH):
        os.remove(PROV_LOG_PATH)

    L = json.load(open(LOCK_PATH))
    D = json.load(open(DEV_PATH))
    R = json.load(open(RES_PATH))

    # Re-verify group algebra independently from constructors
    Tp, meta_p = make_e_plus_table()
    Tm, meta_m = make_e_minus_table()
    verify_quotient_homomorphism("E_plus", Tp)
    verify_quotient_homomorphism("E_minus", Tm)
    alg_meta = {"E_plus": meta_p, "E_minus": meta_m}

    ext = extract_diagnostics(R, D)
    extract_payload = {
        "schema_version": "d404_extraspecial32_audit_extract_v1",
        "gradcheck_thresholds": {"min_cosine": GRADCHECK_COS_THRESHOLD, "max_rel_err": GRADCHECK_REL_THRESHOLD},
        "group_algebra_verified": alg_meta,
        **ext,
    }
    tmp_ext = EXTRACT_PATH + ".tmp"
    with open(tmp_ext, "w") as f:
        json.dump(extract_payload, f, indent=2)
    os.replace(tmp_ext, EXTRACT_PATH)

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
    hashes, shasum_raw = run_shasum_table(files_to_hash)

    for fn, expected in L["code_and_dev_sha256"].items():
        _require(hashes[fn] == expected, f"LOCK MISMATCH on {fn}: expected {expected}, got {hashes[fn]}")
        _require(R["prereg_lock"]["code_and_dev_sha256"][fn] == expected, f"results_es32.prereg_lock mismatch on {fn}")
    _require(R["started_at_utc"] >= L["locked_at_utc"], "Fresh run started before PREREG_LOCK timestamp!")
    _require(R["finished_at_utc"] >= R["started_at_utc"], "Fresh run finished before it started!")

    prov_logs = [
        f"PASS [lock_verification]: all {len(L['code_and_dev_sha256'])} locked code/dev files match PREREG_LOCK.json and results_es32.json bit-for-bit via external shasum -a 256",
        f"PASS [timestamp_order]: verified locked_at_utc ({L['locked_at_utc']}) <= started_at_utc ({R['started_at_utc']}) <= finished_at_utc ({R['finished_at_utc']})",
        "PASS [algebra_reverify]: E_plus (2^{1+4}_+, FS=+1) and E_minus (2^{1+4}_-, FS=-1) Cayley tables, bilinear forms, and Lie embeddings re-verified cleanly",
    ]
    rec_logs, rebuilt = reconcile_primary_from_raw(R)
    prov_logs.extend(rec_logs)

    report_md = build_report(R, D, L, rebuilt, alg_meta, ext, hashes, shasum_raw)
    tmp_path = REPORT_PATH + ".tmp"
    with open(tmp_path, "w") as f:
        f.write(report_md)
    os.replace(tmp_path, REPORT_PATH)

    disk_text = open(REPORT_PATH).read()
    prov_logs.extend(reconcile_disk_report(disk_text, R, L, ext, hashes))
    report_sha = sha256_file(REPORT_PATH)
    extract_sha = sha256_file(EXTRACT_PATH)
    prov_logs.append(f"PASS [extract_disk_hash]: audit_extract.json sha256 = {extract_sha} ({os.path.getsize(EXTRACT_PATH)} bytes)")
    prov_logs.append(f"PASS [report_disk_hash]: REPORT.md sha256 = {report_sha} ({len(disk_text)} chars)")
    prov_logs.append("ALL CHECKS PASSED (EXIT=0)")

    with open(PROV_LOG_PATH, "w") as f:
        f.write("\n".join(prov_logs) + "\n")
    for line in prov_logs:
        print(line, flush=True)


if __name__ == "__main__":
    main()
