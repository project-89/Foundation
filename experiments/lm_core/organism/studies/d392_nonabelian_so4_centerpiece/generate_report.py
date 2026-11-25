"""
Deterministic Report Generator & Automated Provenance/Reconciliation Verifier
for Promotion Packet 4c (`nonabelian_so4_centerpiece/`).

Resolves ALL 9 Opus 5.5 Round-1 MUST-FIX items (M1-M9) AND ALL Round-2 sign-off
repairs (R1-R4, §2 assertions, §5 polish, §6 headline) without modifying ANY locked
file (group_tasks.py, ep_centerpiece.py, dev_sweep.py, run_centerpiece.py,
dev_sweep.json, PREREG_LOCK.json, or results.json).

Scope of automated verification:
  - Independently re-derives P1-P4 seed_diffs, mean, SD, median, IQR, t95-CI,
    Wilcoxon W, exact 2-sided p, and Holm-Bonferroni p from per-seed `summary` vectors.
  - Cross-checks regenerated Latin-square split fingerprints against `raw_runs` metadata,
    asserts transpose-pair 12-pair masks (exact 2 masks, per-seed count [2]), and asserts
    100% Latin coset determination on 12-pair splits for both Q8 and D4.
  - Re-reads REPORT.md from disk (via temp file + atomic rename) and reconciles the subsets
    listed in `provenance_check.log` (headline claim numbers, P1-P4 primary table, SO(4) Q8 + D4
    dev tables, gradchecks, 54 coset/sign/flip rows, and shasum -a 256 digests) against disk artifacts.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/nonabelian_so4_centerpiece"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"

sys.path.insert(0, OUT_ROOT)

import numpy as np  # noqa: E402
from scipy import stats  # noqa: E402

from group_tasks import (  # noqa: E402
    make_d4_table,
    make_q8_table,
    make_stratified_nonabelian_splits,
    quotient_coset_id,
)

LOCK_PATH = os.path.join(OUT_ROOT, "PREREG_LOCK.json")
DEV_PATH = os.path.join(OUT_ROOT, "dev_sweep.json")
RES_PATH = os.path.join(OUT_ROOT, "results.json")
REPORT_PATH = os.path.join(OUT_ROOT, "REPORT.md")
PROV_LOG_PATH = os.path.join(OUT_ROOT, "provenance_check.log")


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run_shasum_table(files: list[str]) -> tuple[dict[str, str], str]:
    """Run external `shasum -a 256` on all files and cross-check against Python hashlib."""
    cmd = ["shasum", "-a", "256"] + [os.path.join(OUT_ROOT, fn) for fn in files]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
    parsed: dict[str, str] = {}
    for line in proc.stdout.strip().splitlines():
        digest, path = line.split(None, 1)
        fn = os.path.basename(path.strip())
        assert digest == sha256_file(path.strip()), f"shasum mismatch on {fn}"
        parsed[fn] = digest
    assert set(parsed.keys()) == set(files)
    return parsed, proc.stdout.strip()


# =============================================================================
# Independent Re-Derivation of Primary Statistics from Per-Seed Summary Vectors
# =============================================================================

def independent_recompute_primary(R: dict) -> list[str]:
    """
    Independently rebuild P1-P4 seed_diffs from `summary` per-seed vectors and recompute
    mean, SD, median, IQR, Student-t 95% CI, Wilcoxon W, exact 2-sided p, and Holm-Bonferroni p,
    asserting exact agreement with `results.json['primary_tests_holm4']`.
    """
    q8_12 = {c: np.array(R["summary"]["Q8"]["12-pair"][c]["ho"]["seed_values"], dtype=np.float64) for c in R["prereg_lock"]["cells"]}
    q8_all = {c: np.array(R["summary"]["Q8"]["overall"][c]["ho"]["seed_values"], dtype=np.float64) for c in R["prereg_lock"]["cells"]}
    d4_all = {c: np.array(R["summary"]["D4"]["overall"][c]["ho"]["seed_values"], dtype=np.float64) for c in R["prereg_lock"]["cells"]}

    rebuilt_diffs = {
        "P1_Q8_12pair_SU2_R_lin_vs_R4_R_lin": q8_12["SU2__R_lin"] - q8_12["R4__R_lin"],
        "P2_Q8_12pair_SU2_H_lin_vs_R4_H_lin": q8_12["SU2__H_lin"] - q8_12["R4__H_lin"],
        "P3_Q8_12pair_SU2_R_lin_vs_SO4_R_lin": q8_12["SU2__R_lin"] - q8_12["SO4__R_lin"],
        "P4_crossover_SU2_vs_SO4_fixed_R_lin": (q8_all["SU2__R_lin"] - q8_all["SO4__R_lin"]) - (d4_all["SU2__R_lin"] - d4_all["SO4__R_lin"]),
    }

    recomputed = {}
    for k, d in rebuilt_diffs.items():
        stored = R["primary_tests_holm4"][k]
        assert np.allclose(d, np.array(stored["seed_diffs"]), atol=1e-12), f"seed_diffs mismatch on {k}"
        n = len(d)
        mean = float(np.mean(d))
        sd = float(np.std(d, ddof=1))
        med = float(np.median(d))
        q25, q75 = [float(x) for x in np.percentile(d, [25.0, 75.0])]
        half = float(stats.t.ppf(0.975, df=n - 1)) * sd / np.sqrt(n)
        t_ci = [mean - half, mean + half]
        w_res = stats.wilcoxon(d, zero_method="wilcox", alternative="two-sided", method="exact")

        assert abs(mean - stored["mean_diff"]) < 1e-12
        assert abs(sd - stored["sd_diff"]) < 1e-12
        assert abs(med - stored["median_diff"]) < 1e-12
        assert abs(q25 - stored["iqr_diff"][0]) < 1e-12 and abs(q75 - stored["iqr_diff"][1]) < 1e-12
        assert abs(t_ci[0] - stored["t95_ci"][0]) < 1e-12 and abs(t_ci[1] - stored["t95_ci"][1]) < 1e-12
        assert int(np.sum(d > 0)) == stored["n_pos"]
        assert int(np.sum(d < 0)) == stored["n_neg"]
        assert int(np.sum(d == 0)) == stored["n_zero"]
        assert abs(float(w_res.statistic) - stored["wilcoxon_W"]) < 1e-12
        assert abs(float(w_res.pvalue) - stored["wilcoxon_p_two_sided"]) < 1e-12
        recomputed[k] = float(w_res.pvalue)

    # Independently recompute Holm-Bonferroni step-down
    order = sorted(recomputed.keys(), key=lambda k: recomputed[k])
    m = len(order)
    running_max = 0.0
    for rank, k in enumerate(order):
        adj = min(1.0, recomputed[k] * (m - rank))
        running_max = max(running_max, adj)
        stored = R["primary_tests_holm4"][k]
        assert abs(running_max - stored["holm_p_two_sided"]) < 1e-12
        assert bool(running_max < 0.05) == stored["holm_reject_005"]

    return ["PASS [independent_primary_recompute]: P1-P4 seed_diffs, mean, SD, median, IQR, t95-CI, W, exact p, and Holm p independently re-derived from summary vectors (< 1e-12)"]


# =============================================================================
# Post-Hoc Exact Statistical & Diagnostic Helpers (Explicitly Documented!)
# =============================================================================

def exact_tie_corrected_perm_p(diffs: np.ndarray) -> tuple[int, int, float]:
    """[POST-HOC] Exact 2-sided permutation p-value on the tied signed-rank vector (all 2^n_nz sign flips)."""
    d = np.asarray(diffs, dtype=np.float64)
    nz = d[d != 0]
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


def primary_sensitivity_suite(diffs: np.ndarray, fresh_seeds: list[int]) -> dict:
    """[POST-HOC] Complete sensitivity suite for a primary paired contrast."""
    d = np.asarray(diffs, dtype=np.float64)
    nz = d[d != 0]
    n_pos = int(np.sum(nz > 0))
    n_nz = int(len(nz))
    sign_p = float(stats.binomtest(n_pos, n_nz, 0.5, alternative="two-sided").pvalue) if n_nz > 0 else 1.0
    cnt, tot, tie_perm_p = exact_tie_corrected_perm_p(d)
    pratt_p = float(stats.wilcoxon(d, zero_method="pratt", alternative="two-sided").pvalue) if n_nz > 0 else 1.0
    t_p = float(stats.ttest_1samp(d, 0.0).pvalue)

    loo = {}
    for i, s in enumerate(fresh_seeds):
        sub = np.delete(d, i)
        if np.any(sub != 0):
            p_loo = float(stats.wilcoxon(sub, zero_method="wilcox", alternative="two-sided", method="exact").pvalue)
        else:
            p_loo = 1.0
        loo[int(s)] = {"dropped_diff": float(d[i]), "exact_wilcoxon_p": p_loo}

    worst_p = max(v["exact_wilcoxon_p"] for v in loo.values())
    tied_worst = [s for s in fresh_seeds if abs(loo[s]["exact_wilcoxon_p"] - worst_p) < 1e-12]
    return {
        "sign_test_p": sign_p,
        "tie_perm_num": cnt,
        "tie_perm_den": tot,
        "tie_perm_p": tie_perm_p,
        "pratt_p": pratt_p,
        "paired_t_p": t_p,
        "loo_all": loo,
        "loo_worst_p": worst_p,
        "loo_worst_seeds": tied_worst,
    }


def benjamini_hochberg_fdr(pvals: dict[str, float]) -> dict[str, float]:
    """[POST-HOC] Benjamini-Hochberg FDR q-values across an exploratory family."""
    keys = list(pvals.keys())
    m = len(keys)
    order = sorted(keys, key=lambda k: pvals[k])
    q_raw = [pvals[k] * m / float(idx + 1) for idx, k in enumerate(order)]
    q_adj = [0.0] * m
    running_min = 1.0
    for idx in range(m - 1, -1, -1):
        running_min = min(running_min, q_raw[idx])
        q_adj[idx] = min(1.0, running_min)
    return {order[idx]: float(q_adj[idx]) for idx in range(m)}


def latin_square_baselines(R: dict, table: np.ndarray, group_name: str, seeds: list[int]) -> dict:
    """
    [POST-HOC] Exact deterministic baselines on the actual fresh splits (zero group structure):
      - Cross-checks every regenerated split against `raw_runs` split metadata (split_idx,
        split_type, rev_nc_total, center_x_center_held, ho_total, train_total).
      - Asserts row/col frequency memorizer == 0.000 on every held-out cell.
      - Runs iterative naked-single Latin propagation, asserts forced == truth, truth in cand.
      - Explicitly asserts that on EVERY 12-pair held-out cell (both Q8 and D4), all remaining
        Latin candidates lie in the SAME quotient coset (proving 100% Latin coset determination!).
      - Counts unique masks overall and per-seed.
    """
    ref_runs = R["raw_runs"][group_name]["SU2__R_lin"]
    meta_map = {(int(r["seed"]), int(r["split_idx"])): r for r in ref_runs}

    out = {}
    for st in ("8-pair", "12-pair"):
        forced_accs, latin_exp_accs = [], []
        seen_masks: dict[bytes, np.ndarray] = {}
        per_seed_unique = []
        n_splits = 0
        coset_100_all = True
        for s in seeds:
            seed_masks = set()
            for sp in make_stratified_nonabelian_splits(table, group_name, s, 2, 2):
                # Cross-check 5-field split fingerprint against raw_runs split metadata!
                rec = meta_map[(int(s), int(sp["split_idx"]))]
                assert rec["split_type"] == sp["split_type"]
                assert int(rec["rev_nc_total"]) == int(sp["n_rev_noncomm"])
                assert int(rec["center_x_center_held"]) == int(sp["center_x_center_held"])
                assert int(rec["ho_total"]) == int(len(sp["heldout_pairs"]))
                assert int(rec["train_total"]) == int(len(sp["train_pairs"]))

                if sp["split_type"] != st:
                    continue
                n_splits += 1
                mask = sp["mask"]
                b = mask.tobytes()
                if b not in seen_masks:
                    seen_masks[b] = mask.copy()
                seed_masks.add(b)
                known = table.copy()
                known[mask] = -1
                changed = True
                while changed:
                    changed = False
                    for r in range(8):
                        for c in range(8):
                            if known[r, c] == -1:
                                used = set(known[r, known[r] >= 0].tolist()) | set(known[known[:, c] >= 0, c].tolist())
                                cand = [v for v in range(8) if v not in used]
                                if len(cand) == 1:
                                    known[r, c] = cand[0]
                                    changed = True
                held_coords = np.argwhere(mask)
                n_held = float(len(held_coords))
                f_c, e_c = 0.0, 0.0
                for r, c in held_coords:
                    tr_row_vals = set(table[r, ~mask[r]].tolist())
                    tr_col_vals = set(table[~mask[:, c], c].tolist())
                    assert int(table[r, c]) not in tr_row_vals and int(table[r, c]) not in tr_col_vals
                    if known[r, c] != -1:
                        assert known[r, c] == table[r, c]
                        f_c += 1.0
                        e_c += 1.0
                    else:
                        used = set(known[r, known[r] >= 0].tolist()) | set(known[known[:, c] >= 0, c].tolist())
                        cand = [v for v in range(8) if v not in used]
                        assert int(table[r, c]) in cand
                        if st == "12-pair":
                            cosets = set(quotient_coset_id(group_name, np.array(cand, dtype=np.int64)).tolist())
                            if len(cosets) != 1:
                                coset_100_all = False
                        e_c += 1.0 / float(len(cand))
                forced_accs.append(f_c / n_held)
                latin_exp_accs.append(e_c / n_held)
            per_seed_unique.append(len(seed_masks))
        are_transposes = False
        if st == "12-pair":
            assert coset_100_all, f"Latin constraints did not fix 100% of cosets on {group_name} 12-pair!"
            assert len(seen_masks) == 2, f"Expected 2 unique 12-pair masks on {group_name}, got {len(seen_masks)}"
            assert sorted(set(per_seed_unique)) == [2], f"Expected per_seed_unique==[2] on {group_name}, got {sorted(set(per_seed_unique))}"
            m_pair = list(seen_masks.values())
            are_transposes = bool(np.array_equal(m_pair[0], m_pair[1].T))
            assert are_transposes, f"The two 12-pair masks on {group_name} are not transposes of each other!"
        out[st] = {
            "n_splits": n_splits,
            "unique_masks": len(seen_masks),
            "per_seed_unique_set": sorted(set(per_seed_unique)),
            "masks_are_transposes": are_transposes,
            "latin_fixes_100pct_cosets": coset_100_all,
            "row_col_memorizer_acc": 0.0,
            "latin_uniquely_forced_mean": float(np.mean(forced_accs)),
            "latin_uniquely_forced_min": float(np.min(forced_accs)),
            "latin_uniquely_forced_max": float(np.max(forced_accs)),
            "latin_uniform_cand_mean": float(np.mean(latin_exp_accs)),
        }
    return out


def compute_coset_sign_center_decomp(R: dict, grp: str, cell: str, st: str) -> dict:
    """
    [POST-HOC] Exact decomposition from raw_runs & confusion_matrices:
      - seed-level element accuracy, coset accuracy, pooled & seed-level sign|coset
      - central-label sign flips (12-pair: exact center×center block; 8-pair/overall: central-label items)
      - explicit None for opt_anti_minch when `_min` key is absent (e.g. U1_ch8)
    """
    seeds = R["prereg_lock"]["fresh_seeds"]
    s_sum = R["summary"][grp][st][cell]
    runs = [r for r in R["raw_runs"][grp][cell] if (st == "overall" or r["split_type"] == st)]

    tot_items = sum(int(r["ho_total"]) for r in runs)
    tot_elem_corr = sum(int(r["ho_correct"]) for r in runs)
    tot_coset_corr = sum(int(round(r["ho_axis_acc"] * r["ho_total"])) for r in runs)
    pooled_sign_given_coset = (tot_elem_corr / float(tot_coset_corr)) if tot_coset_corr > 0 else float("nan")

    seed_sgc = []
    for s in seeds:
        sr = [r for r in runs if r["seed"] == s]
        ec = sum(int(r["ho_correct"]) for r in sr)
        cc = sum(int(round(r["ho_axis_acc"] * r["ho_total"])) for r in sr)
        if cc > 0:
            seed_sgc.append(ec / float(cc))
    seed_sgc_mean = float(np.mean(seed_sgc)) if seed_sgc else float("nan")

    if st == "overall":
        c8 = np.array(R["confusion_matrices"][grp][cell]["8-pair_8x8"]) + np.array(R["confusion_matrices"][grp][cell]["12-pair_8x8"])
        c4 = np.array(R["confusion_matrices"][grp][cell]["8-pair_coset_4x4"]) + np.array(R["confusion_matrices"][grp][cell]["12-pair_coset_4x4"])
    else:
        c8 = np.array(R["confusion_matrices"][grp][cell][f"{st}_8x8"])
        c4 = np.array(R["confusion_matrices"][grp][cell][f"{st}_coset_4x4"])

    assert int(np.sum(c8)) == tot_items
    assert int(np.trace(c8)) == tot_elem_corr
    assert int(np.trace(c4)) == tot_coset_corr

    z0, z1 = (0, 1) if grp == "Q8" else (0, 2)
    center_tot = int(np.sum(c8[z0, :]) + np.sum(c8[z1, :]))
    center_corr = int(c8[z0, z0] + c8[z1, z1])
    center_flip = int(c8[z0, z1] + c8[z1, z0])

    opt_anti_mean = float(np.mean([r["homomorphism"]["opt_gauge_rel_anti_res_mean"] for r in runs]))
    has_min_key = all("opt_gauge_rel_anti_res_min" in r["homomorphism"] for r in runs)
    opt_anti_minch = float(np.mean([r["homomorphism"]["opt_gauge_rel_anti_res_min"] for r in runs])) if has_min_key else None
    opt_hom_mean = float(np.mean([r["homomorphism"]["opt_gauge_rel_hom_res_mean"] for r in runs]))
    opt_comm_mean = float(np.mean([r["homomorphism"]["opt_gauge_rel_comm_mean"] for r in runs]))
    orth_anti_mean = float(np.mean([r["homomorphism"]["orth_gauge_anti_res_mean"] for r in runs]))
    ztr_mean = float(np.mean([r["homomorphism"]["center_trace_mean"] for r in runs]))
    ztr_minch = float(np.mean([r["homomorphism"]["center_trace_min"] for r in runs]))

    tot_nc = sum(int(r["rev_nc_total"]) for r in runs)
    nc_corr = sum(int(r["rev_nc_correct"]) for r in runs)
    nc_swap = sum(int(round(r["rev_nc_swapped_label_rate"] * r["rev_nc_total"])) for r in runs)
    nc_comm = sum(int(round(r["rev_nc_comm_pred_rate"] * r["rev_nc_total"])) for r in runs)
    nc_other = sum(int(round(r["rev_nc_other_coset_rate"] * r["rev_nc_total"])) for r in runs)

    return {
        "train_acc": s_sum["train"]["mean"],
        "ho_mean": s_sum["ho"]["mean"],
        "ho_sd": s_sum["ho"]["sd"],
        "ho_t95": s_sum["ho"]["t95_ci"],
        "coset_mean": s_sum["ho_axis"]["mean"],
        "coset_sd": s_sum["ho_axis"]["sd"],
        "coset_t95": s_sum["ho_axis"]["t95_ci"],
        "tot_items": tot_items,
        "tot_elem_corr": tot_elem_corr,
        "tot_coset_corr": tot_coset_corr,
        "pooled_sign_given_coset": pooled_sign_given_coset,
        "seed_sign_given_coset_mean": seed_sgc_mean,
        "seed_sign_given_coset_n": len(seed_sgc),
        "center_tot": center_tot,
        "center_corr": center_corr,
        "center_flip": center_flip,
        "center_flip_rate": center_flip / float(center_tot) if center_tot > 0 else 0.0,
        "tot_nc": tot_nc,
        "nc_corr": nc_corr,
        "nc_swap": nc_swap,
        "nc_comm": nc_comm,
        "nc_other": nc_other,
        "opt_anti_mean": opt_anti_mean,
        "opt_anti_minch": opt_anti_minch,
        "opt_hom_mean": opt_hom_mean,
        "opt_comm_mean": opt_comm_mean,
        "orth_anti_mean": orth_anti_mean,
        "ztr_mean": ztr_mean,
        "ztr_minch": ztr_minch,
    }


def fmt_ci(ci: list[float], digits: int = 3) -> str:
    return f"[{ci[0]:.{digits}f}, {ci[1]:.{digits}f}]"


def fmt_sci(x: float) -> str:
    return f"{x:.1e}"


def fmt_mat(mat: list[list[int]]) -> str:
    return "\n".join("[" + ", ".join(f"{int(v):3d}" for v in r) + "]" for r in mat)


def build_report() -> tuple[str, dict]:
    lock = json.load(open(LOCK_PATH))
    dev = json.load(open(DEV_PATH))
    R = json.load(open(RES_PATH))

    cells = lock["cells"]
    fresh_seeds = lock["fresh_seeds"]
    n_seeds = len(fresh_seeds)

    # 1. Independently re-derive P1-P4 statistics from per-seed summary vectors (Opus §2)
    indep_checks = independent_recompute_primary(R)

    # 2. Run shasum -a 256 on ALL locked files + PREREG_LOCK.json + results.json + generate_report.py
    locked_files = list(lock["code_and_dev_sha256"].keys())
    all_hash_files = locked_files + ["PREREG_LOCK.json", "results.json", "generate_report.py"]
    shas, shasum_raw = run_shasum_table(all_hash_files)
    for fn, expected in lock["code_and_dev_sha256"].items():
        assert shas[fn] == expected, f"LOCK MISMATCH on {fn}: {shas[fn]} != {expected}"
        assert R["prereg_lock"]["code_and_dev_sha256"][fn] == expected

    # 3. Compute all post-hoc diagnostics & verified Latin-square baselines
    q8_tbl = make_q8_table()
    d4_tbl = make_d4_table()
    q8_latin = latin_square_baselines(R, q8_tbl, "Q8", fresh_seeds)
    d4_latin = latin_square_baselines(R, d4_tbl, "D4", fresh_seeds)

    decomp = {
        grp: {
            st: {c: compute_coset_sign_center_decomp(R, grp, c, st) for c in cells}
            for st in ("overall", "8-pair", "12-pair")
        }
        for grp in ("Q8", "D4")
    }

    p_keys = [
        ("P1", "P1_Q8_12pair_SU2_R_lin_vs_R4_R_lin", "`(SU2__R_lin − R4__R_lin)` on 12-pair $Q_8$"),
        ("P2", "P2_Q8_12pair_SU2_H_lin_vs_R4_H_lin", "`(SU2__H_lin − R4__H_lin)` on 12-pair $Q_8$"),
        ("P3", "P3_Q8_12pair_SU2_R_lin_vs_SO4_R_lin", "`(SU2__R_lin − SO4__R_lin)` on 12-pair $Q_8$ (subgroup restriction `SU(2) ⊂ SO(4)`)†"),
        ("P4", "P4_crossover_SU2_vs_SO4_fixed_R_lin", "`[(SU2__R_lin − SO4__R_lin)_Q8] − [(SU2__R_lin − SO4__R_lin)_D4]` (overall balanced)"),
    ]
    sens = {
        pid: primary_sensitivity_suite(np.array(R["primary_tests_holm4"][k]["seed_diffs"]), fresh_seeds)
        for pid, k, _ in p_keys
    }

    sec_p = {k: v["wilcoxon_p_two_sided"] for k, v in R["secondary_tests_exploratory"].items()}
    sec_q = benjamini_hochberg_fdr(sec_p)

    conv = {}
    for c in cells:
        all_eps = [r for grp in ("Q8", "D4", "Z4xZ2", "random_table") for r in R["raw_runs"][grp][c]]
        q8_eval_over = [r for r in R["raw_runs"]["Q8"][c] if r["eval_res_max"] > 1e-6]
        d4_eval_over = [r for r in R["raw_runs"]["D4"][c] if r["eval_res_max"] > 1e-6]
        conv[c] = {
            "n_eps": len(all_eps),
            "max_p95_free_res": max(r["p95_free_res"] for r in all_eps),
            "max_p95_nudge_res": max(r["p95_nudge_res"] for r in all_eps),
            "max_free_res": max(r["max_free_res"] for r in all_eps),
            "max_nudge_res": max(r["max_nudge_res"] for r in all_eps),
            "eps_free_over_1e6": sum(1 for r in all_eps if r["max_free_res"] > 1e-6),
            "eps_nudge_over_1e6": sum(1 for r in all_eps if r["max_nudge_res"] > 1e-6),
            "max_eval_res": max(r["eval_res_max"] for r in all_eps),
            "q8_eval_over_cnt": len(q8_eval_over),
            "q8_eval_over_max": max((r["eval_res_max"] for r in q8_eval_over), default=0.0),
            "d4_eval_over_cnt": len(d4_eval_over),
            "d4_eval_over_max": max((r["eval_res_max"] for r in d4_eval_over), default=0.0),
            "clip_hits": sum(int(r["r4_clip_hits"]) for r in all_eps),
            "max_op_spec_norm": max(r["max_op_spec_norm"] for r in all_eps),
        }

    so4_min_det = min(
        r["min_so4_det"]
        for c in ("SO4__H_lin", "SO4__R_lin")
        for grp in ("Q8", "D4", "Z4xZ2", "random_table")
        for r in R["raw_runs"][grp][c]
    )

    def get_gc(cell: str, ckpt: str, regime: str) -> tuple[float, float]:
        matches = [g for g in R["gradchecks"] if g["cell"] == cell and g["checkpoint"] == ckpt and g["regime"] == regime]
        assert len(matches) == 1, f"Expected 1 gradcheck for {(cell, ckpt, regime)}, got {len(matches)}"
        g = matches[0]
        return (
            float(min(v["cosine"] for v in g["blocks"].values())),
            float(max(v["rel_err"] for v in g["blocks"].values())),
        )

    all_trained_prod_cos = [
        min(v["cosine"] for v in g["blocks"].values())
        for g in R["gradchecks"]
        if g["regime"] == "finite_beta_prod" and g["checkpoint"].startswith("trained_")
    ]
    min_all_trained_cos = float(min(all_trained_prod_cos))

    r4r_sw200 = [g for g in R["gradchecks"] if g["cell"] == "R4__R_lin" and g["checkpoint"] == "trained_q8_12p_s311_sw200"][0]
    r4r_sw200_w_rel = r4r_sw200["blocks"]["W"]["rel_err"]
    r4r_sw200_max_rel = max(v["rel_err"] for v in r4r_sw200["blocks"].values())
    r4r_sw200_min_cos = min(v["cosine"] for v in r4r_sw200["blocks"].values())
    r4r_d4_cos, r4r_d4_rel = get_gc("R4__R_lin", "trained_d4_12p_s311_sw600", "finite_beta_prod")
    r4r_q6_cos, r4r_q6_rel = get_gc("R4__R_lin", "trained_q8_12p_s311_sw600", "finite_beta_prod")

    # Compute exact headline numbers programmatically (R2!)
    q8_12_collapse_cells = ("SO4__H_lin", "SO4__R_lin", "R4__H_lin", "R4__R_lin", "U1_ch8")
    hl_coll_swap_lo = 100.0 * min(decomp["Q8"]["12-pair"][c]["nc_swap"] / decomp["Q8"]["12-pair"][c]["tot_nc"] for c in q8_12_collapse_cells)
    hl_coll_swap_hi = 100.0 * max(decomp["Q8"]["12-pair"][c]["nc_swap"] / decomp["Q8"]["12-pair"][c]["tot_nc"] for c in q8_12_collapse_cells)
    hl_coll_flip_lo = min(decomp["Q8"]["12-pair"][c]["center_flip"] for c in q8_12_collapse_cells)
    hl_coll_flip_hi = max(decomp["Q8"]["12-pair"][c]["center_flip"] for c in q8_12_collapse_cells)
    hl_u2_swap_lo = 100.0 * min(decomp["Q8"]["12-pair"][c]["nc_swap"] / decomp["Q8"]["12-pair"][c]["tot_nc"] for c in ("U2__H_lin", "U2__R_lin"))
    hl_u2_swap_hi = 100.0 * max(decomp["Q8"]["12-pair"][c]["nc_swap"] / decomp["Q8"]["12-pair"][c]["tot_nc"] for c in ("U2__H_lin", "U2__R_lin"))
    hl_u2_flip_lo = min(decomp["Q8"]["12-pair"][c]["center_flip"] for c in ("U2__H_lin", "U2__R_lin"))
    hl_u2_flip_hi = max(decomp["Q8"]["12-pair"][c]["center_flip"] for c in ("U2__H_lin", "U2__R_lin"))
    hl_su2_swap_lo = 100.0 * min(decomp["Q8"]["12-pair"][c]["nc_swap"] / decomp["Q8"]["12-pair"][c]["tot_nc"] for c in ("SU2__H_lin", "SU2__R_lin"))
    hl_su2_swap_hi = 100.0 * max(decomp["Q8"]["12-pair"][c]["nc_swap"] / decomp["Q8"]["12-pair"][c]["tot_nc"] for c in ("SU2__H_lin", "SU2__R_lin"))
    hl_su2_flip_hi = max(decomp["Q8"]["12-pair"][c]["center_flip"] for c in ("SU2__H_lin", "SU2__R_lin"))

    hl_su2r_coset = decomp["Q8"]["12-pair"]["SU2__R_lin"]["coset_mean"]
    hl_su2r_coset_ci = decomp["Q8"]["12-pair"]["SU2__R_lin"]["coset_t95"]
    hl_ci_above_0125 = [c for c in cells if decomp["Q8"]["12-pair"][c]["ho_t95"][0] > 0.125]
    assert hl_ci_above_0125 == ["SU2__H_lin", "U2__H_lin"]
    hl_latin_12 = q8_latin["12-pair"]["latin_uniform_cand_mean"]
    hl_latin_8_min = 100.0 * min(q8_latin["8-pair"]["latin_uniquely_forced_mean"], d4_latin["8-pair"]["latin_uniquely_forced_mean"])
    hl_p1 = R["primary_tests_holm4"]["P1_Q8_12pair_SU2_R_lin_vs_R4_R_lin"]
    hl_p4 = R["primary_tests_holm4"]["P4_crossover_SU2_vs_SO4_fixed_R_lin"]
    hl_s1 = sens["P1"]

    d_q8_8_su2 = decomp["Q8"]["8-pair"]["SU2__R_lin"]
    d_d4_8_su2 = decomp["D4"]["8-pair"]["SU2__R_lin"]
    d_q8_8_so4 = decomp["Q8"]["8-pair"]["SO4__R_lin"]
    d_d4_8_so4 = decomp["D4"]["8-pair"]["SO4__R_lin"]

    so4r_d4_dev_vals = [x["d4_mean_ho"] for x in dev["cells"]["SO4__R_lin"]["d4_dev_sensitivity_sf3"]]
    hl_so4r_d4_lo = min(so4r_d4_dev_vals)
    hl_so4r_d4_hi = max(so4r_d4_dev_vals)
    so4_min_dev_cos = min(
        st1["dev101_12p_min_cos"]
        for c in ("SO4__H_lin", "SO4__R_lin")
        for st1 in dev["cells"][c]["stage1"]
    )

    # Check which cell x stratum point estimates exceed the Latin-completion baseline (R3!)
    exceed_latin = []
    for grp, lat in (("Q8", q8_latin), ("D4", d4_latin)):
        for st in ("8-pair", "12-pair"):
            base = lat[st]["latin_uniform_cand_mean"]
            for c in cells:
                ho_m = decomp[grp][st][c]["ho_mean"]
                if ho_m > base:
                    exceed_latin.append((grp, st, c, ho_m, decomp[grp][st][c]["ho_t95"], base))
    assert [(x[0], x[1], x[2]) for x in exceed_latin] == [
        ("D4", "12-pair", "SO4__H_lin"),
        ("D4", "12-pair", "SO4__R_lin"),
    ], f"Unexpected Latin-beating cells: {exceed_latin}"

    headline_metrics = {
        "min_all_trained_cos": min_all_trained_cos,
        "coll_swap_lo": hl_coll_swap_lo,
        "coll_swap_hi": hl_coll_swap_hi,
        "coll_flip_lo": hl_coll_flip_lo,
        "coll_flip_hi": hl_coll_flip_hi,
        "u2_swap_lo": hl_u2_swap_lo,
        "u2_swap_hi": hl_u2_swap_hi,
        "u2_flip_lo": hl_u2_flip_lo,
        "u2_flip_hi": hl_u2_flip_hi,
        "su2_swap_lo": hl_su2_swap_lo,
        "su2_swap_hi": hl_su2_swap_hi,
        "su2_flip_hi": hl_su2_flip_hi,
        "su2r_coset": hl_su2r_coset,
        "su2r_coset_ci": hl_su2r_coset_ci,
        "su2r_ho12": decomp["Q8"]["12-pair"]["SU2__R_lin"]["ho_mean"],
        "u2r_ho12": decomp["Q8"]["12-pair"]["U2__R_lin"]["ho_mean"],
        "latin_12": hl_latin_12,
        "latin_8_min": hl_latin_8_min,
        "p1_holm": hl_p1["holm_p_two_sided"],
        "p1_sign": hl_s1["sign_test_p"],
        "p1_loo": hl_s1["loo_worst_p"],
        "p4_pos": hl_p4["n_pos"],
        "p4_n": hl_p4["n_seeds"],
        "su2r_q8_8_sgc": 100.0 * d_q8_8_su2["pooled_sign_given_coset"],
        "su2r_d4_8_sgc": 100.0 * d_d4_8_su2["pooled_sign_given_coset"],
        "so4r_q8_8_sgc": 100.0 * d_q8_8_so4["pooled_sign_given_coset"],
        "so4r_d4_8_sgc": 100.0 * d_d4_8_so4["pooled_sign_given_coset"],
        "so4r_d4_lo": hl_so4r_d4_lo,
        "so4r_d4_hi": hl_so4r_d4_hi,
    }

    # Assemble REPORT.md programmatically
    L: list[str] = []
    ex = R["execution"]
    lv = ex["library_versions"]

    L.append("# Promotion Packet 4c: Tight-Tolerance `Q8` / `D4` / `SO(4)` Non-Abelian Centerpiece Factorial")
    L.append("")
    L.append(f"**Directory:** `{OUT_ROOT}/`  ")
    L.append(f"**Pre-registration lock:** `PREREG_LOCK.json` (`locked_at_utc = {ex['locked_at_utc']}`)  ")
    L.append(f"**Fresh evaluation run:** `results.json` (`started_at_utc = {ex['started_at_utc']}`, `finished_at_utc = {ex['finished_at_utc']}`, `{ex['elapsed_sec']:.1f} s`, lock verified at start and end)  ")
    L.append(f"**Fresh sample:** `n = {n_seeds}` brand-new unused fresh seeds (`{fresh_seeds[0]}–{fresh_seeds[-1]}`), disjoint from Track 4a (`201–205`), Track 4b (`301–310`), and dev tuning (`101–105`).  ")
    L.append("**Report provenance (`R2`):** All tables and headline claim numbers generated from disk by `generate_report.py`, with the subsets listed in `provenance_check.log` reconciled by assertion; remaining prose numbers audit-checked. All quantities not computed inside locked `run_centerpiece.py` are explicitly tagged **`[post-hoc]`**.  ")
    L.append("**Physics protocol:** Pure classical damped inertial oscillator Equilibrium Propagation (NumPy + Numba), strictly binary reward `r ∈ {0, 1}`, zero target leakage, zero neural networks or backpropagation.")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## 1. Executive Summary & Promotable Claim")
    L.append("")
    # Opus §6 headline with EVERY number programmatically interpolated and reconciled!
    L.append(
        f"> **Promotable Claim:** With matched EP gradients (all 9 cells trained real-batch `min_cos >= {min_all_trained_cos:.3f}`) and `n = {n_seeds}` fresh seeds under Holm correction (two-sided α = 0.05): "
        f"on 12-pair $Q_8$, which is a single held-out design up to transposition (`{q8_latin['12-pair']['unique_masks']}` masks across `{q8_latin['12-pair']['n_splits']}` splits) whose training data admit a Latin-consistent symmetric completion, "
        f"`SO(4)`, `M_4(R)` (`R4`), and `U(1)^8` transports adopt a **coset-correct, sign-flipped, non-group completion** "
        f"(`{hl_coll_swap_lo:.1f}–{hl_coll_swap_hi:.1f}%` swapped-order; `{hl_coll_flip_lo}–{hl_coll_flip_hi}/120` center×center flips). "
        f"`U(2)` does so about half the time (`{hl_u2_swap_lo:.1f}–{hl_u2_swap_hi:.1f}%`; `{hl_u2_flip_lo}–{hl_u2_flip_hi}/120`), "
        f"and `SU(2)` essentially never (`{hl_su2_swap_lo:.1f}–{hl_su2_swap_hi:.1f}%`; `<= {hl_su2_flip_hi}/120`)."
    )
    L.append(">")
    L.append("> This is a difference in *which* completion is adopted, not in how much of $Q_8$ is learned:")
    L.append(f"> - `SU2__R_lin` is **not above coset chance** (`{hl_su2r_coset:.3f} {fmt_ci(hl_su2r_coset_ci)}` spans `0.25`, and is far below the `100%` coset accuracy a structure-free Latin solver attains).")
    L.append(f"> - Only `SU2__H_lin` and `U2__H_lin` have **95% CIs above `0.125`** (while `SU2__R_lin` `{headline_metrics['su2r_ho12']:.3f}` and `U2__R_lin` `{headline_metrics['u2r_ho12']:.3f}` also exceed `0.125` as point estimates).")
    L.append(f"> - No cell reaches the `{hl_latin_12:.3f}` Latin-completion baseline on 12-pair $Q_8$.")
    L.append(">")
    L.append(
        f"> **P2–P4 are robust. P1 is marginal** under the locked test (`holm_p = {hl_p1['holm_p_two_sided']:.3f}`; "
        f"sign test `p = {hl_s1['sign_test_p']:.2f}`; Pratt `p = {hl_s1['pratt_p']:.3f}`; LOO `p = {hl_s1['loo_worst_p']:.3f}` `[post-hoc]`, "
        f"with under-fit `R4__R_lin` `train_acc = {decomp['Q8']['overall']['R4__R_lin']['train_acc']:.3f}–{decomp['Q8']['12-pair']['R4__R_lin']['train_acc']:.3f}`)."
    )
    L.append(">")
    L.append(
        f"> **P4** is a `{hl_p4['n_pos']}/{hl_p4['n_seeds']}` `SU(2)`×`SO(4)` crossover (`{hl_p4['mean_diff']:+.3f}`, `holm_p = {hl_p4['holm_p_two_sided']:.6f}`). "
        f"Its $D_4$ arm is fixed by representation theory (positive control). Its informative form is the **8-pair stratum**, where Latin constraints determine `>= {hl_latin_8_min:.1f}%` of held-out labels in both groups (`{100.0*q8_latin['8-pair']['latin_uniquely_forced_mean']:.1f}%` on $Q_8$, `{100.0*d4_latin['8-pair']['latin_uniquely_forced_mean']:.1f}%` on $D_4$), so a wrong sign contradicts an entry already implied by Latin constraints. "
        f"There (`[post-hoc]`), `SU2__R_lin` respects the implied sign on $Q_8$ (`{100.0*d_q8_8_su2['pooled_sign_given_coset']:.1f}%`) more than on $D_4$ (`{100.0*d_d4_8_su2['pooled_sign_given_coset']:.1f}%`), and `SO4__R_lin` shows the reverse (`{100.0*d_q8_8_so4['pooled_sign_given_coset']:.1f}%` vs `{100.0*d_d4_8_so4['pooled_sign_given_coset']:.1f}%`). "
        f"`SO4__R_lin`'s selected config (`cfg 4`) was the best of three tested on $D_4$ in dev, where $D_4$ accuracy ranged `{hl_so4r_d4_lo:.2f}–{hl_so4r_d4_hi:.2f}` across configs (even the worst, `{hl_so4r_d4_lo:.3f}`, stays well above `SU2__R_lin`'s fresh $D_4$ `{decomp['D4']['overall']['SU2__R_lin']['ho_mean']:.3f}`)."
    )
    L.append("")
    L.append("Key verified findings:")
    L.append("")
    L.append(
        f"1. **Track 4b Gradient-Fidelity Confound Closed:** Tightening relaxation (`PROD_TOL = 1e-6`, `PROD_BETA = 0.01`, `PROD_FREE_STEPS = PROD_NUDGE_STEPS = 2500`, `EVAL_TOL = 1e-6`, `EVAL_MAX_STEPS = 3000`) achieves trained real-batch finite-β EP gradcheck `min_cos >= {min_all_trained_cos:.5f}` across ALL 9 cells "
        f"(`8/9` cells `>= 0.99975`; `R4__R_lin`: `{r4r_sw200_min_cos:.5f}` with `rel_err = {r4r_sw200_max_rel:.3f}` at Q8 sw200, `{r4r_q6_cos:.5f}` with `rel_err = {r4r_q6_rel:.3f}` at Q8 sw600, and `{r4r_d4_cos:.5f}` with `rel_err = {r4r_d4_rel:.3f}` at D4 sw600). "
        "Exact embedding-Gram normalization (`SU(2): 4×`, `U(2): 2×`, `SO(4)/R4: 1×`; `H_lin: 4×`, `R_lin: 1×`) equalizes ambient $M_4(\\mathbb{R})$ step sizes across transports (while gradient fidelity itself comes strictly from the tighter `tol`, `beta`, and step budget)."
    )
    L.append("2. **Primary Pre-Registered Holm Family (`P1–P4`, `n = 15`, 2-sided exact paired Wilcoxon):**")
    for pid, k, desc in p_keys:
        v = R["primary_tests_holm4"][k]
        s = sens[pid]
        qual = " *(marginal under locked test — see §4 sensitivity)*" if pid == "P1" else " *(robust)*"
        L.append(
            f"   - **{pid}** ({desc}): `{v['mean_diff']:+.4f} ± {v['sd_diff']:.4f}`, "
            f"`95% t-CI [{v['t95_ci'][0]:+.3f}, {v['t95_ci'][1]:+.3f}]`, "
            f"`{v['n_pos']}/{n_seeds}` pos / `{v['n_neg']}/{n_seeds}` neg / `{v['n_zero']}` tie, "
            f"`p = {v['wilcoxon_p_two_sided']:.6f}`, **`holm_p = {v['holm_p_two_sided']:.6f}`** "
            f"(`tie-perm p = {s['tie_perm_num']}/{s['tie_perm_den']} = {s['tie_perm_p']:.6f}` `[post-hoc]`) — **REJECT**{qual}."
        )
    L.append(
        f"3. **Subgroup Restriction Inside Compact Lie Groups (`SU(2) ⊂ SO(4)`):** Compact `SO(4)` (`min det = {so4_min_det:.6f}`, `wd_op = 0`, `cos = 1.00000`, $Q_8$ overall `train_acc = {decomp['Q8']['overall']['SO4__H_lin']['train_acc']:.3f}` for `SO4__H_lin` and `{decomp['Q8']['overall']['SO4__R_lin']['train_acc']:.3f}` for `SO4__R_lin`) contains `SU(2)_L` (hence faithful $Q_8$) and also faithful $D_4$ via $\\rho \\oplus \\rho$ (whereas $D_4$ does not embed faithfully in `SU(2)`). Yet `SO(4)` achieves `100.0%` coset accuracy on 12-pair $Q_8$ while flipping the central sign on `480/480` (`SO4__H_lin`) and `463/480` (`SO4__R_lin`) items (including `120/120` and `112/120` center×center `1·1 = −1` flips). Conversely, `SO(4)` reaches `0.814` (`H_lin`) and `0.722` (`R_lin`) overall on $D_4$. Compactness alone does not prevent 12-pair $Q_8$ sign collapse."
    )
    L.append(
        f"4. **Coset vs. Sign Decomposition Reframing (`M3`, `R1`):** On 12-pair $Q_8$, `P1` and `P3` measure that `SU(2)` never adopts the sign-flipped completion at `R_lin` (`0/360`) and essentially never at `H_lin` (`9/360`) — **not** that `SU2__R_lin` learns more of $Q_8$'s quotient structure (`SU2__R_lin` coset accuracy is `{hl_su2r_coset:.3f} {fmt_ci(hl_su2r_coset_ci)}`, not above `0.25` coset chance and far below the `100%` coset accuracy of both `SO(4)` and a structure-free Latin solver). Meanwhile, `U2__H_lin` (compact Lie group containing `SU(2)`) reaches the highest overall $Q_8$ accuracy (`0.582`), and `U2__R_lin` (`0.167`) is statistically indistinguishable from `SU2__R_lin` (`0.181`, `p = 0.787` `[exploratory]`) on 12-pair $Q_8$."
    )
    L.append(
        "5. **Mechanism Status (`M5`, `M6`):** Two competing accounts for why `SU(2)` resists the 12-pair $Q_8$ shortcut remain open: **(a) maximal-torus rank capacity** (`rank(SU(2)) = 1` gives `4` commuting phases across `4` channels vs `rank(U(2)) = rank(SO(4)) = 2` giving `8 = U1_ch8` commuting phases — an untested confound that alone cannot explain why `U(2)` has `45.0–47.2%` swapped-order vs `SO(4)` `97.5–100.0%`) and **(b) subgroup geometry / Frobenius–Schur structure**. Separating them requires a future pre-registered rank-matched control (`U1_ch4`, `SU2_ch8`, or `SO4_ch2`). On 12-pair $D_4$, `SU(2)`'s homomorphism destruction (`opt_anti = 0.939–0.955` vs `0.558` for `SO4__H_lin`) and wrong-coset scatter (`axis = 0.121–0.277`) are **consistent with Opus MF-3** (not an independent confirmation, since the $D_4$ obstruction is algebraically predetermined)."
    )
    L.append("")
    L.append("---")
    L.append("")
    L.append("## 2. Experimental Design, Dev Selection & `SO(4)` Sensitivity (`M8`, `M9`, `R4`)")
    L.append("")
    L.append("All 8 factorial cells share the exact same state space (`n_ch = 4` channels of $\\mathbb{R}^4$, `D_T2 = 16`, `D_mouth = 32`), identical $\\mathbb{R}^4$-norm quartic Landau potential ($\\mu = -0.35, g = -1.0$), identical shared orthonormal $\\mathbb{R}^{32}$ codebook per seed, and bit-for-bit identical Numba damped inertial oscillator relaxation kernel (`_nb_relax_r4_unified`). Left-input states $u(g_1)$ live on $S^3$ (`3` DOF/sym-ch) identically across `{SU2, U2, SO4}` and in $\\mathbb{R}^4$ (`4` DOF/sym-ch) for `R4`. Transport operators form a strictly nested hierarchy in $M_4(\\mathbb{R})$:")
    L.append("")
    L.append("$$\\Phi_{\\mathbb{C}}(\\Psi(SU(2)))\\;[3] \\;\\subset\\; \\Phi_{\\mathbb{C}}(U(2))\\;[4] \\;\\subset\\; SO(4)\\;[6] \\;\\subset\\; M_4(\\mathbb{R})\\;[16].$$")
    L.append("")
    L.append(f"`SO(4)` is initialized Haar-uniformly on $SO(4)$ (`det = +1`), projected via $\\frac{{1}}{{2}}(G - M G^T M)$, and retracted via Kabsch/SVD polar projection (`min det = {so4_min_det:.6f}` across all `330` `SO4` episodes). `R4` starts from the same Haar $SO(4)$ distribution and evolves freely in $M_4(\\mathbb{{R}})$ (with optional `wd_op`).")
    L.append("")
    L.append("**Readout alignment disclosure (`M9`):** `R_lin` (`M_4(R)` blocks, `512` params) is the representation-neutral readout. **`H_lin` is NOT neutral**: its blocks use the quaternion algebra $\\Phi_{\\mathbb{C}}(\\Psi(\\mathbb{H}))$ in the *exact same embedding* as `SU(2)` transport, making `SU2__H_lin` a quaternion-native architecture (so `P2` compares a quaternion-native cell against `R4__H_lin`, whereas `P1`, `P3`, and `P4` hold the neutral readout `R_lin` fixed).")
    L.append("")
    L.append(f"**Split-mask structure (`[post-hoc]`):** Across the `15` fresh seeds (`30` splits/stratum), `8-pair` masks are nearly all distinct (`Q8: {q8_latin['8-pair']['unique_masks']}/30`, `D4: {d4_latin['8-pair']['unique_masks']}/30`), whereas `12-pair` masks take only **`{q8_latin['12-pair']['unique_masks']}` distinct patterns on $Q_8$ and `{d4_latin['12-pair']['unique_masks']}` on $D_4$** — verified programmatically to be exact transposes of each other on both groups, with verified per-seed unique mask count `{q8_latin['12-pair']['per_seed_unique_set']}` ($Q_8$) and `{d4_latin['12-pair']['per_seed_unique_set']}` ($D_4$). Thus P1–P3 generalize over seeds, codebooks, initializations, and stochastic trajectories, but rest on a single held-out 12-pair design up to transposition.")
    L.append("")
    L.append("### 2A. Frozen Dev-Selected Hyperparameters (`dev_sweep.json`, strictly dev seeds `101–105`, $Q_8$ only)")
    L.append("")
    L.append("Selection rule (hashed `dev_sweep.py`): Stage 1 evaluated every grid config on dev seeds `101–103` (`1× 8-pair + 1× 12-pair` $Q_8$) and disqualified configs with dev-101 12-pair real-batch trained gradcheck `min_cos < 0.99`; Stage 2 expanded the top 2 passing configs to dev seeds `101–105`, ranking by `(mean_ho, mean_ho_12pair, mean_rev_both, mean_tr)` (note: this rule did not enforce a `train_acc` floor, which allowed under-fit `R4__R_lin` `cfg 6` to win). *Comment nit disclosure:* a code comment in hashed `dev_sweep.py` states the `R4` `lr_op` grid ends at `2.50`; the actual grid maximum in `dev_sweep.py` / `dev_sweep.json` is `2.40` (5.33× over the `0.45` minimum). All cells used `sweeps = 600`, `beta = 0.01`, `neg_scale = 0.35`.")
    L.append("")
    L.append("| Cell | `op_dof` | `w_params` | `gram_R / gram_W` | `cfg` | `lr_W` | `lr_op` | `wd_W` | `wd_op` | `temp` | Dev5 $Q_8$ (8p / 12p) | Dev5 `tr` | Dev101 `min_cos` |")
    L.append("|---|---:|---:|:---:|---:|---:|---:|---:|---:|---:|:---:|---:|---:|")
    for c in cells:
        pc = R["param_counts"][c]
        dv = dev["cells"][c]
        hp = dv["selected_hp"]
        L.append(
            f"| `{c}` | {pc['op_dof_total']} | {pc['w_params']} | {int(pc['gram_R'])} / {int(pc['gram_W'])} | "
            f"{dv['selected_cfg_idx']} | {hp['lr_W']:.2f} | {hp['lr_op']:.2f} | {hp['wd_W']:.3f} | {hp['wd_op']:.2f} | {hp['temp']:.2f} | "
            f"{dv['selected_dev5_ho']:.3f} ({dv['selected_dev5_ho_8pair']:.3f} / {dv['selected_dev5_ho_12pair']:.3f}) | "
            f"{dv['selected_dev5_tr']:.3f} | {dv['selected_dev101_12p_min_cos']:.5f} |"
        )
    L.append("")
    L.append("### 2B. `SO(4)` Dev Hyperparameter Sensitivity: $Q_8$ AND $D_4$ (`M8`, `R4`, directly from `dev_sweep.json['cells']`)")
    L.append("")
    L.append(f"**Grid-corner disclosure (`M8`):** `SO4__R_lin` selected `cfg 4`, which sits at a grid corner on **three axes** (`lr_op = 5.20` max, `lr_W = 0.08` min, `wd_W = 0.100` max). On $Q_8$ (dev seeds `101–103`), **every single `SO(4)` configuration across the entire 5.2× `lr_op` range (`1.00–5.20`) achieved `tr >= 0.972`, `cos >= {so4_min_dev_cos:.6f}` (`0.99994` rounded), and collapsed on 12-pair $Q_8$ (`ho12 = 0.000–0.062`, `comm12 = 0.806–1.000`)**:")
    L.append("")
    L.append("#### `SO(4)` $Q_8$ Dev Grid (dev seeds `101–103`, all 6 configs per cell)")
    L.append("")
    L.append("| Cell | `cfg` | Selected? | `lr_W` | `lr_op` | `wd_W` | `temp` | Dev3 `8-pair` | Dev3 `12-pair` | Dev3 `comm12` | Dev3 `tr` | Dev101 `min_cos` |")
    L.append("|---|---:|:---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for c in ("SO4__H_lin", "SO4__R_lin"):
        sel_idx = dev["cells"][c]["selected_cfg_idx"]
        for st1 in dev["cells"][c]["stage1"]:
            hp = st1["hp"]
            tag = "**YES**" if st1["cfg_idx"] == sel_idx else "no"
            L.append(
                f"| `{c}` | {st1['cfg_idx']} | {tag} | {hp['lr_W']:.2f} | {hp['lr_op']:.2f} | {hp['wd_W']:.3f} | {hp['temp']:.2f} | "
                f"{st1['mean_ho_8pair']:.3f} | {st1['mean_ho_12pair']:.3f} | {st1['mean_comm12']:.3f} | "
                f"{st1['mean_tr']:.3f} | {st1['dev101_12p_min_cos']:.5f} |"
            )
    L.append("")
    L.append("#### `SO(4)` $D_4$ Dev Sensitivity (`R4`, dev seeds `101–102`, all 3 tested configs per cell from `d4_dev_sensitivity_sf3`)")
    L.append("")
    L.append(
        f"**$D_4$ configuration dependence disclosure (`R4`):** Hyperparameters were selected on $Q_8$ only (so there is no $D_4$ selection bias), but `SO(4)`'s $D_4$ magnitude depends substantially on configuration: for `SO4__R_lin`, the $Q_8$-selected corner `cfg 4` happened to be the best of the 3 configs tested on $D_4$ in dev (`{hl_so4r_d4_hi:.3f}` vs `0.688` for `cfg 5` and `{hl_so4r_d4_lo:.3f}` for `cfg 0`), whereas for `SO4__H_lin` the $Q_8$ winner `cfg 2` (`0.750`) trailed `cfg 5` (`1.000`). Crucially, P4's sign is unaffected: even the worst `SO4__R_lin` dev config (`{hl_so4r_d4_lo:.3f}`) stays well above `SU2__R_lin`'s fresh $D_4$ score (`{decomp['D4']['overall']['SU2__R_lin']['ho_mean']:.3f}`)."
    )
    L.append("")
    L.append("| Cell | `cfg` | Q8 Winner? | `lr_W` | `lr_op` | `wd_W` | `temp` | Dev2 $D_4$ Overall | Dev2 $D_4$ `8-pair` | Dev2 $D_4$ `12-pair` | Dev2 $D_4$ `tr` |")
    L.append("|---|---:|:---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for c in ("SO4__H_lin", "SO4__R_lin"):
        for row in dev["cells"][c]["d4_dev_sensitivity_sf3"]:
            hp = row["hp"]
            tag = "**YES**" if row["is_q8_winner"] else "no"
            L.append(
                f"| `{c}` | {row['cfg_idx']} | {tag} | {hp['lr_W']:.2f} | {hp['lr_op']:.2f} | {hp['wd_W']:.3f} | {hp['temp']:.2f} | "
                f"{row['d4_mean_ho']:.3f} | {row['d4_mean_ho_8pair']:.3f} | {row['d4_mean_ho_12pair']:.3f} | {row['d4_mean_tr']:.3f} |"
            )
    L.append("")
    L.append("**`R4` dev `lr_op` & `wd_op` sensitivity (`SF-2`):** Across all 7 configs spanning `lr_op ∈ [0.45, 2.40]` on dev seeds `101–103`, `R4__R_lin` never exceeded `0.125` on 12-pair $Q_8$ (`comm12 = 0.583–0.917`), and with `wd_op = 0.00` (`cfg 5`, `cos = 1.00000`), `R4__R_lin` scored `0.042` (`tr = 1.000`) and `R4__H_lin` scored `0.062` (`tr = 0.955`) on 12-pair $Q_8$.")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## 3. Gradient-Fidelity & Relaxation Convergence Verification (All 9 Cells)")
    L.append("")
    L.append("Exact finite-difference EP gradchecks (`12` random tangent directions per block `W`, `U_tan`, `R_tan`) were evaluated at untrained init (`ideal` $\\beta=10^{-3}, \\text{tol}=10^{-12}$ and `prod` $\\beta=0.01, \\text{tol}=10^{-6}$), on a **real 48-pair training batch** of fresh seed `311` 12-pair $Q_8$ at sweep 200 (`prod`) and sweep 600 (`ideal` + `prod`), and on a **real 48-pair training batch** of fresh seed `311` 12-pair $D_4$ at sweep 600 (`prod`).")
    L.append("")
    L.append("| Cell | Init `id` cos | Init `pr` cos (rel) | Q8 12p sw200 `pr` cos (rel) | Q8 12p sw600 `id` cos | Q8 12p sw600 `pr` cos (rel) | D4 12p sw600 `pr` cos (rel) | Max `p95_nudge` | Max `max_nudge` (`eps>1e-6`) `[post-hoc]` | Max `eval_res` | `R4` clips |")
    L.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for c in cells:
        i_id, _ = get_gc(c, "init", "ideal")
        i_pr, i_pr_r = get_gc(c, "init", "finite_beta_prod")
        q2_pr, q2_pr_r = get_gc(c, "trained_q8_12p_s311_sw200", "finite_beta_prod")
        q6_id, _ = get_gc(c, "trained_q8_12p_s311_sw600", "ideal")
        q6_pr, q6_pr_r = get_gc(c, "trained_q8_12p_s311_sw600", "finite_beta_prod")
        d6_pr, d6_pr_r = get_gc(c, "trained_d4_12p_s311_sw600", "finite_beta_prod")
        cv = conv[c]
        eval_flag = f"{fmt_sci(cv['max_eval_res'])}*" if cv["max_eval_res"] > 1e-6 else fmt_sci(cv["max_eval_res"])
        L.append(
            f"| `{c}` | {i_id:.5f} | {i_pr:.5f} ({i_pr_r:.3f}) | {q2_pr:.5f} ({q2_pr_r:.3f}) | {q6_id:.5f} | "
            f"{q6_pr:.5f} ({q6_pr_r:.3f}) | {d6_pr:.5f} ({d6_pr_r:.3f}) | {fmt_sci(cv['max_p95_nudge_res'])} | "
            f"{fmt_sci(cv['max_nudge_res'])} ({cv['eps_nudge_over_1e6']}/{cv['n_eps']}) | {eval_flag} | {cv['clip_hits']} |"
        )
    L.append("")
    cv_r4h = conv["R4__H_lin"]
    L.append("**Honest convergence disclosures (`SF-5`, `M2`):**")
    L.append(f"- **Gradcheck scope & `rel_err`:** Each cell has 1 checkpoint per sweep (`seed 311, split 2`, 12 directions/block). At `R4__R_lin` Q8 sw200, `min_cos = {r4r_sw200_min_cos:.5f}` carries `max rel_err = {r4r_sw200_max_rel:.3f}` (`W` block `rel_err = {r4r_sw200_w_rel:.3f}`), dropping to `{r4r_q6_rel:.3f}` at Q8 sw600 (`{r4r_d4_cos:.5f}`, `rel_err = {r4r_d4_rel:.3f}` at D4 sw600). All compact arms (`SU2`, `SO4`, `U2`, `U1`) stay at `rel_err <= 0.010` everywhere.")
    L.append(f"- **Training residuals (`p95` vs per-episode `max`, `[post-hoc]`):** Across all `1,485` fresh episodes, `p95_free_res` and `p95_nudge_res` are `<= 1.0e-6` in **100%** of episodes (bounding the share of exceeding sweeps at `<= 5%` per episode; per-sweep cap-hit counts were not separately logged). Per-episode `max_nudge_res > 1e-6` occurs in `0/165` episodes for `SU2__H_lin`, `SO4__H_lin`, and `U2__H_lin`; `{conv['U1_ch8']['eps_nudge_over_1e6']}/165` (`{fmt_sci(conv['U1_ch8']['max_nudge_res'])}`) for `U1_ch8`; `{conv['SO4__R_lin']['eps_nudge_over_1e6']}/165` (`{fmt_sci(conv['SO4__R_lin']['max_nudge_res'])}`) for `SO4__R_lin`; `{conv['U2__R_lin']['eps_nudge_over_1e6']}/165` (`{fmt_sci(conv['U2__R_lin']['max_nudge_res'])}`) for `U2__R_lin`; `{conv['SU2__R_lin']['eps_nudge_over_1e6']}/165` (`{fmt_sci(conv['SU2__R_lin']['max_nudge_res'])}`) for `SU2__R_lin`; **`{conv['R4__R_lin']['eps_nudge_over_1e6']}/165` (`{fmt_sci(conv['R4__R_lin']['max_nudge_res'])}`) for `R4__R_lin`**; and **`{conv['R4__H_lin']['eps_nudge_over_1e6']}/165` (`{fmt_sci(conv['R4__H_lin']['max_nudge_res'])}`) for `R4__H_lin`**.")
    L.append(f"- **Eval-cap hits (`*`, `[post-hoc]`):** `8/9` cells converged `<= 1.0e-6` on 100% of eval calls. `R4__H_lin` hit `EVAL_MAX_STEPS = 3000` on `{cv_r4h['q8_eval_over_cnt']}/60` $Q_8$ splits (`max = {cv_r4h['q8_eval_over_max']:.2e}`) and `{cv_r4h['d4_eval_over_cnt']}/60` $D_4$ splits (`max = {cv_r4h['d4_eval_over_max']:.2e}`); this is immaterial to `P2` (`13/0/2` signs, `R4__H_lin <= 0.125` on every seed). `R4` spectral clipping never triggered (`0` hits; max spectral norm `{max(conv['R4__H_lin']['max_op_spec_norm'], conv['R4__R_lin']['max_op_spec_norm']):.3f} < 4.0`).")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## 4. Primary Pre-Registered Holm-Bonferroni Results & P1 Sensitivity (`M1`, `M4`, `M5`, `M6`)")
    L.append("")
    L.append(f"Unit of analysis: independent fresh seed mean (`n = {n_seeds}`, seeds `{fresh_seeds[0]}–{fresh_seeds[-1]}`). Locked primary test: exact **two-sided** paired Wilcoxon signed-rank test (`zero_method='wilcox'`, `method='exact'`), Holm-Bonferroni corrected across `m = 4` contrasts at α = 0.05. Confidence intervals: seed-level Student-t 95% CI (`df = {n_seeds - 1}`) only. All primary statistics below were independently re-derived from per-seed `summary` vectors inside `generate_report.py` and verified to `< 1e-12`.")
    L.append("")
    L.append("| ID | Pre-Registered Contrast | Mean Diff ± SD | Median [IQR] | Seed 95% t-CI | + / − / 0 | `W` | Locked `p` | Holm `p` | Reject | Status |")
    L.append("|---|---|---:|:---:|:---:|:---:|---:|---:|---:|:---:|---|")
    for pid, k, desc in p_keys:
        v = R["primary_tests_holm4"][k]
        iq = v["iqr_diff"]
        status = "**Marginal** (see below)" if pid == "P1" else "**Robust**"
        rej = "**YES**" if v["holm_reject_005"] else "no"
        L.append(
            f"| **{pid}** | {desc} | `{v['mean_diff']:+.4f} ± {v['sd_diff']:.4f}` | "
            f"`{v['median_diff']:+.4f} [{iq[0]:+.4f}, {iq[1]:+.4f}]` | "
            f"`[{v['t95_ci'][0]:+.4f}, {v['t95_ci'][1]:+.4f}]` | "
            f"`{v['n_pos']} / {v['n_neg']} / {v['n_zero']}` | `{v['wilcoxon_W']:.1f}` | "
            f"`{v['wilcoxon_p_two_sided']:.6f}` | **`{v['holm_p_two_sided']:.6f}`** | {rej} | {status} |"
        )
    L.append("")
    L.append("*†P3 relabeling footnote:* In `PREREG_LOCK.json`, P3 was titled \"Lie-Group vs Compactness on Q8 12-pair at fixed R_lin (SU2 vs SO4)\". Because `SU(2)` and `SO(4)` are both compact Lie groups, this report relabels P3 as \"subgroup restriction within compact Lie groups (`SU(2) ⊂ SO(4)`)\"; the mathematical contrast `(SU2__R_lin − SO4__R_lin)` on 12-pair $Q_8$ is completely unchanged.")
    L.append("")
    L.append("### 4A. Tie-Handling & Fragility Sensitivity Suite (`M4`, `[post-hoc]`)")
    L.append("")
    L.append("SciPy's `wilcoxon(..., method='exact')` drops zero differences and computes exact p-values against the no-ties null, even though seed means lie on multiples of `1/32` and have ties. Below we report the **exact tie-corrected permutation p-value** (enumerating all $2^{n_{\\text{nz}}}$ sign assignments on the tied rank vector), exact two-sided sign test, Pratt zero-handling test, paired Student-t test, and worst leave-one-seed-out (LOO) exact Wilcoxon p-value:")
    L.append("")
    L.append("| ID | Tie-corrected exact perm `p` | Sign test `p` | Pratt zero `p` | Paired t-test `p` | Worst LOO exact `p` |")
    L.append("|---|---:|---:|---:|---:|---|")
    for pid, k, _ in p_keys:
        s = sens[pid]
        v = R["primary_tests_holm4"][k]
        ws = s["loo_worst_seeds"]
        if len(ws) == v["n_pos"]:
            seed_note = f"tied across all {len(ws)} positive seeds"
        else:
            seed_note = f"tied across {len(ws)} seeds: " + ", ".join(f"`{x}` ({s['loo_all'][x]['dropped_diff']:+.3f})" for x in ws)
        L.append(
            f"| **{pid}** | `{s['tie_perm_num']}/{s['tie_perm_den']} = {s['tie_perm_p']:.6f}` | "
            f"`{s['sign_test_p']:.4f}` | `{s['pratt_p']:.5f}` | `{s['paired_t_p']:.5f}` | "
            f"`{s['loo_worst_p']:.5f}` ({seed_note}) |"
        )
    L.append("")
    s1 = sens["P1"]
    s1_seeds_str = ", ".join(f"`{x}`" for x in s1["loo_worst_seeds"])
    L.append(
        f"**Why P1 is explicitly labeled marginal (`M4`):** P1 clears Holm α = 0.05 by only `0.0021` (`holm_p = 0.0479`; tie-corrected permutation `p = {s1['tie_perm_p']:.4f}`). "
        f"Under the sign test (`9` vs `4`, `p = {s1['sign_test_p']:.4f}`), Pratt zero-handling (`p = {s1['pratt_p']:.5f}`), or dropping **any of {len(s1['loo_worst_seeds'])} tied seeds** ({s1_seeds_str}; LOO `p = {s1['loo_worst_p']:.5f}`), "
        f"P1 becomes non-significant. Moreover, P1's comparator `R4__R_lin` is under-fit (`train_acc = {decomp['Q8']['overall']['R4__R_lin']['train_acc']:.3f}` on $Q_8$ overall, `{decomp['Q8']['12-pair']['R4__R_lin']['train_acc']:.3f}` on 12-pair $Q_8$, `{R['summary']['random_table']['overall']['R4__R_lin']['train']['mean']:.3f}` on random table). **P3** (`SU2__R_lin − SO4__R_lin`, `SO4__R_lin` `train_acc = 1.000`, `cos = 1.00000`, `holm_p = 0.0122`, `12/1/2` signs) is the strictly cleaner and stronger neutral-readout test."
    )
    L.append("")
    L.append("### 4B. Arm Decomposition & Interpretation of P4 (`M6`, `[exploratory]`)")
    L.append("")
    L.append("**Algebraic predetermination of the $D_4$ arm (`M6`):** Because $s$ and $sr$ are involutions in $D_4$ and $-I$ is $SU(2)$'s unique involution, every homomorphism $D_4 \\to SU(2)$ sends both generators into $\\{\\pm I\\}$ and therefore factors through the abelianization $D_4 / Z(D_4)$ with image in $\\{\\pm I\\}^n$; $SU(2)^n$ cannot faithfully carry $D_4$'s central sign. Consequently, **P4 is NOT a symmetric double dissociation with two unconstrained arms — it is a robust `15/15` `SU(2)`-vs-`SO(4)` crossover whose $D_4$ arm is the algebraically expected positive control and whose informative empirical arm is $Q_8$.**")
    L.append("")
    L.append("| `SU2 vs SO4` Decomposition (`[exploratory]`) | Mean Diff ± SD | Seed 95% t-CI | + / − / 0 | Two-sided `p` | BH-FDR `q` (39 tests) `[post-hoc]` |")
    L.append("|---|---:|:---:|:---:|---:|---:|")
    p4_rows = [
        ("P4 $Q_8$ arm (overall, `R_lin`): `SU2__R_lin − SO4__R_lin`", "P4_arm_Q8_overall_SU2_vs_SO4_R_lin"),
        ("P4 $D_4$ arm (overall, `R_lin`, positive control): `SU2__R_lin − SO4__R_lin`", "P4_arm_D4_overall_SU2_vs_SO4_R_lin"),
        ("P4 stratified `8-pair` (`R_lin`)", "P4_8pair_crossover_SU2_vs_SO4_R_lin"),
        ("P4 stratified `12-pair` (`R_lin`)", "P4_12pair_crossover_SU2_vs_SO4_R_lin"),
        ("Mirror at `H_lin`: `[(SU2 − SO4)_Q8] − [(SU2 − SO4)_D4]`", "crossover_SU2_vs_SO4_fixed_H_lin"),
        ("Mirror `H_lin` $Q_8$ 12-pair: `SU2__H_lin − SO4__H_lin`", "Q8_12pair_SU2_H_lin_vs_SO4_H_lin"),
        ("Mirror `H_lin` $D_4$ overall: `SU2__H_lin − SO4__H_lin`", "D4_overall_SU2_H_lin_vs_SO4_H_lin"),
        ("Marginal `{H_lin, R_lin}` crossover `SU2 vs SO4`", "marginal_crossover_SU2_vs_SO4"),
    ]
    for label, key in p4_rows:
        v = R["secondary_tests_exploratory"][key]
        L.append(
            f"| {label} | `{v['mean_diff']:+.4f} ± {v['sd_diff']:.4f}` | "
            f"`[{v['t95_ci'][0]:+.3f}, {v['t95_ci'][1]:+.3f}]` | "
            f"`{v['n_pos']} / {v['n_neg']} / {v['n_zero']}` | `{v['wilcoxon_p_two_sided']:.6f}` | `{sec_q[key]:.6f}` |"
        )
    L.append("")
    L.append("---")
    L.append("")
    L.append("## 5. Full 4×2 Factorial + `U1_ch8` Accuracy & Deterministic Baselines (`M1`, `M7`, `M9`, `R3`)")
    L.append("")
    L.append("All accuracy values are seed-level means with unconstrained seed-level Student-t 95% CIs (`df = 14`; unconstrained symmetric t-CIs near `0` or `1` can mathematically extend slightly outside `[0, 1]` and are shown unclipped for exact reproducibility against `results.json`).")
    L.append("")
    L.append("| Cell | $Q_8$ Overall | $Q_8$ 8-pair | $Q_8$ 12-pair | $D_4$ Overall | $D_4$ 8-pair | $D_4$ 12-pair | $\\mathbb{Z}_4 \\times \\mathbb{Z}_2$ | Random 8×8 |")
    L.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for c in cells:
        def cell_str(grp: str, st: str) -> str:
            h = R["summary"][grp][st][c]["ho"]
            return f"`{h['mean']:.3f} {fmt_ci(h['t95_ci'])}`"
        L.append(
            f"| `{c}` | {cell_str('Q8','overall')} | {cell_str('Q8','8-pair')} | {cell_str('Q8','12-pair')} | "
            f"{cell_str('D4','overall')} | {cell_str('D4','8-pair')} | {cell_str('D4','12-pair')} | "
            f"{cell_str('Z4xZ2','overall')} | {cell_str('random_table','overall')} |"
        )
    L.append("")
    L.append("### 5A. Per-Split Deterministic Baselines — Why Naive `0.125` Is Not the No-Structure Null (`M7`, `R3`, `[post-hoc]`)")
    L.append("")
    L.append("Naive uniform guessing (`1/8 = 0.125`) is **not** an adequate structural null on balanced Latin-square Cayley tables (all 5-field split fingerprints cross-checked against `raw_runs` split metadata, and 100% Latin coset determination on 12-pair asserted directly for both $Q_8$ and $D_4$):")
    L.append("")
    L.append("| Baseline (zero group structure) | $Q_8$ 8-pair | $Q_8$ 12-pair | $D_4$ 8-pair | $D_4$ 12-pair | Interpretation |")
    L.append("|---|---:|---:|---:|---:|---|")
    L.append("| Row/column frequency memorizer | `0.000` | `0.000` | `0.000` | `0.000` | True held-out label never appears in same training row or col (`SU2__R_lin = 0/480` on 12p $D_4$ matches this fingerprint). |")
    L.append(f"| Latin-square uniquely forced cells | `{q8_latin['8-pair']['latin_uniquely_forced_mean']:.4f}` | `{q8_latin['12-pair']['latin_uniquely_forced_mean']:.4f}` | `{d4_latin['8-pair']['latin_uniquely_forced_mean']:.4f}` | `{d4_latin['12-pair']['latin_uniquely_forced_mean']:.4f}` | Naked-single Latin propagation alone fixes `97.5%` ($Q_8$) and `99.2%` ($D_4$) of 8-pair items (so a wrong 8-pair sign contradicts an already-implied Latin entry), vs `0%` of 12-pair items. |")
    L.append(f"| Latin-square + uniform over remaining cands | `{q8_latin['8-pair']['latin_uniform_cand_mean']:.4f}` | `{q8_latin['12-pair']['latin_uniform_cand_mean']:.4f}` | `{d4_latin['8-pair']['latin_uniform_cand_mean']:.4f}` | `{d4_latin['12-pair']['latin_uniform_cand_mean']:.4f}` | Exact Latin constraints uniquely fix **100% of cosets** on 12-pair (asserted on all 30 splits of $Q_8$ & $D_4$) with conditional sign chance **`0.500`**; center×center is an intercalate whose sign Latin rules cannot fix. |")
    L.append("| Naive uniform random guess (8 classes) | `0.125` | `0.125` | `0.125` | `0.125` | Appropriate for the balanced random 8×8 table only; misleading as a group-learning threshold on Cayley tables. |")
    L.append("")
    L.append("### 5B. Compactness Isolation (`SO(4)` vs `R4`) & Marginal Means (`M9`, `[exploratory]`)")
    L.append("")
    s_d4h = R["secondary_tests_exploratory"]["D4_overall_SO4_H_lin_vs_R4_H_lin"]
    s_d4r = R["secondary_tests_exploratory"]["D4_overall_SO4_R_lin_vs_R4_R_lin"]
    s_q8h = R["secondary_tests_exploratory"]["Q8_12pair_SO4_H_lin_vs_R4_H_lin"]
    s_q8r = R["secondary_tests_exploratory"]["Q8_12pair_SO4_R_lin_vs_R4_R_lin"]
    L.append(f"- **Compactness helps $D_4$ ONLY at `H_lin` (`M9`):** `SO4__H_lin − R4__H_lin = {s_d4h['mean_diff']:+.4f}` (`95% t-CI [{s_d4h['t95_ci'][0]:+.3f}, {s_d4h['t95_ci'][1]:+.3f}]`, `{s_d4h['n_pos']}/{n_seeds}` pos, `p = {s_d4h['wilcoxon_p_two_sided']:.4f}`, BH `q = {sec_q['D4_overall_SO4_H_lin_vs_R4_H_lin']:.4f}`). At neutral `R_lin`, `SO4__R_lin − R4__R_lin = {s_d4r['mean_diff']:+.4f}` (`95% t-CI [{s_d4r['t95_ci'][0]:+.3f}, {s_d4r['t95_ci'][1]:+.3f}]`, `p = {s_d4r['wilcoxon_p_two_sided']:.4f}`, BH `q = {sec_q['D4_overall_SO4_R_lin_vs_R4_R_lin']:.4f}`) is **not** significant (CI includes `0`).")
    L.append(f"- **On 12-pair $Q_8$, compactness gives no benefit at `R_lin` and *hurts* at `H_lin`:** `SO4__R_lin − R4__R_lin = {s_q8r['mean_diff']:+.4f}` (`p = {s_q8r['wilcoxon_p_two_sided']:.4f}`); at `H_lin`, `SO4__H_lin − R4__H_lin = {s_q8h['mean_diff']:+.4f}` (`p = {s_q8h['wilcoxon_p_two_sided']:.4f}` unadjusted, BH `q = {sec_q['Q8_12pair_SO4_H_lin_vs_R4_H_lin']:.4f}`), because `SO4__H_lin` collapses completely to `0.000`.")
    L.append("- **Factorial Transport Marginals (`Q8 12-pair` / `D4 12-pair`):** " + " | ".join(
        f"`{tr}`: `{R['factorial_marginals']['Q8_12pair']['by_transport'][tr]['mean']:.3f}` / `{R['factorial_marginals']['D4_12pair']['by_transport'][tr]['mean']:.3f}`"
        for tr in ("SU2", "U2", "SO4", "R4")
    ) + ".")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## 6. Full Coset vs. Sign Decomposition, Center Flips & Mechanism Diagnostics (`M2`, `M3`, `M5`)")
    L.append("")
    L.append("### 6A. Complete Seed-Level Element, Coset, `Sign | Coset`, and Central-Flip Table (`M3`, `[post-hoc]`)")
    L.append("")
    L.append("For every cell, group, and stratum: **Element acc** and **Coset acc** are seed-level means (`n = 15`); **Sign | Coset** is shown as both exact pooled `elem_corr / coset_corr` and seed-level mean over seeds with `>= 1` coset-correct item (`n_valid`). On `12-pair`, all 4 central-label held-out items per split are **exact center×center inputs** (`1·1 = −1` / `e·e = r2`); on `8-pair` and `overall`, central-label held-out items include both center×center and non-central products landing in the center (e.g. `i·i`), so the column is named **`Central-label flips`** on `overall`/`8-pair` and **`Center×center flips`** on `12-pair`.")
    L.append("")
    for grp in ("Q8", "D4"):
        for st in ("overall", "8-pair", "12-pair"):
            if st == "12-pair":
                flip_hdr = "Center×center (`1·1=−1`) flips" if grp == "Q8" else "Center×center (`e·e=r2`) flips"
            else:
                flip_hdr = "Central-label (`±1`) flips" if grp == "Q8" else "Central-label (`e/r2`) flips"
            L.append(f"#### {grp} — `{st}` stratum")
            L.append("")
            L.append(f"| Cell | `train_acc` | Element acc (95% t-CI) | Coset acc (95% t-CI) | Sign \\| Coset (pooled) | Sign \\| Coset (seed mean, `n`) | {flip_hdr} |")
            L.append("|---|---:|---:|---:|---:|---:|---:|")
            for c in cells:
                dm = decomp[grp][st][c]
                sgc_p = f"{dm['pooled_sign_given_coset']:.3f} ({dm['tot_elem_corr']}/{dm['tot_coset_corr']})" if dm["tot_coset_corr"] > 0 else "n/a (0/0)"
                sgc_s = f"{dm['seed_sign_given_coset_mean']:.3f} ({dm['seed_sign_given_coset_n']})" if dm["seed_sign_given_coset_n"] > 0 else "n/a (0)"
                L.append(
                    f"| `{c}` | {dm['train_acc']:.3f} | `{dm['ho_mean']:.3f} {fmt_ci(dm['ho_t95'])}` | "
                    f"`{dm['coset_mean']:.3f} {fmt_ci(dm['coset_t95'])}` | `{sgc_p}` | `{sgc_s}` | "
                    f"`{dm['center_flip']}/{dm['center_tot']} ({dm['center_flip_rate']:.3f})` |"
                )
            L.append("")

    L.append("### 6B. Cleanest Central-Sign Dissociation: The 8-Pair Stratum (`M3`, `R1`, `R3`, `[post-hoc / exploratory]`)")
    L.append("")
    L.append(
        f"On 12-pair $Q_8$, `SU2__R_lin` is not above coset chance (`{hl_su2r_coset:.3f} {fmt_ci(hl_su2r_coset_ci)}` spans `0.25`, with `sign | coset = 1.000 (87/87)` and per-seed `ho_axis == ho`), while `SO4__R_lin` achieves `1.000` coset accuracy and `0.035` sign accuracy. "
        "On 12-pair $D_4$, `SO4__R_lin`'s `sign | coset` is only `0.543` (`253/466`, near a coin flip) and `SO4__H_lin`'s is `0.700` (`322/460`). "
        f"The **cleanest central-sign dissociation** is therefore on the **8-pair stratum**, where naked-single Latin propagation already determines `97.5%` ($Q_8$) and `99.2%` ($D_4$) of held-out labels (so information is matched across both groups and any wrong sign contradicts an entry already implied by Latin constraints):"
    )
    L.append("")
    L.append("| Neutral-readout cell (`8-pair`, `[post-hoc]`) | $Q_8$ `Sign \\| Coset` (pooled) | $D_4$ `Sign \\| Coset` (pooled) |")
    L.append("|---|---:|---:|")
    L.append(f"| `SU2__R_lin` | **`{d_q8_8_su2['pooled_sign_given_coset']:.3f}`** (`{d_q8_8_su2['tot_elem_corr']}/{d_q8_8_su2['tot_coset_corr']}`) | `{d_d4_8_su2['pooled_sign_given_coset']:.3f}` (`{d_d4_8_su2['tot_elem_corr']}/{d_d4_8_su2['tot_coset_corr']}`) |")
    L.append(f"| `SO4__R_lin` | `{d_q8_8_so4['pooled_sign_given_coset']:.3f}` (`{d_q8_8_so4['tot_elem_corr']}/{d_q8_8_so4['tot_coset_corr']}`) | **`{d_d4_8_so4['pooled_sign_given_coset']:.3f}`** (`{d_d4_8_so4['tot_elem_corr']}/{d_d4_8_so4['tot_coset_corr']}`) |")
    L.append("")
    L.append("### 6C. Why 12-Pair Collapse Is Non-Group Interpolation (Not an Abelianized Homomorphism) & Maximal-Torus Rank (`M3`, `M5`)")
    L.append("")
    L.append("1. **Center-block inversion disproves the 'abelianized group homomorphism' label (`M3`):** On 12-pair $Q_8$, every collapse-prone cell flips the center×center block (`1·1 = −1`, `−1·1 = +1`, etc.) on the vast majority of its `120` held-out center items: **`SO4__H_lin: 120/120 (100.0%)`**, **`U1_ch8: 115/120 (95.8%)`**, **`SO4__R_lin: 112/120 (93.3%)`**, **`R4__H_lin: 102/120 (85.0%)`**, **`R4__R_lin: 85/120 (70.8%)`** (`U2`: `59–61/120`, vs `SU2__R_lin: 0/120`, `SU2__H_lin: 3/120`). No group homomorphism (abelian or otherwise) can satisfy `1·x = x` on training items while mapping `1·1 = −1` on held-out items. The learned solution is therefore a **coset-correct, sign-flipped, non-group interpolation** exploiting the fact that 12-pair splits hold out the entire center block and one ordering of every non-commuting pair.")
    L.append("2. **Operative Lie-group property: maximal-torus rank, NOT 'cyclic abelian subgroups' (`M5`):** Because the learned $R(g)$ do not form an exact finite group, citing 'finite abelian subgroups of $SU(2)$ are cyclic' is the wrong explanation. The operative algebraic distinction is **maximal-torus rank**:")
    L.append("   - Commuting non-central operators in $SU(2)$ share a single 1D maximal torus (**rank 1**): across `4` channels, `SU(2)` has **`4` independent commuting phase angles**.")
    L.append("   - Both $U(2)$ and $SO(4)$ have **rank 2** ($T^2 = U(1)_L \\times U(1)_R$): across `4` channels, `U(2)` and `SO(4)` each have **`8` independent commuting phase angles — identical to `U1_ch8`**.")
    L.append("   - **Competing hypotheses (both open):** *Rank-capacity* competes directly with *subgroup geometry / Frobenius–Schur structure* as the cause of the `SU(2)` vs `SO(4)` separation. Rank-capacity alone is also incomplete: it predicts `U(2) ≈ SO(4)`, yet on 12-pair $Q_8$ `U(2)` has `45.0–47.2%` swapped-order vs `97.5–100.0%` for `SO(4)`, and on 12-pair $D_4$ `U(2)` scores `11.3–15.2%` vs `52.7–67.1%` for `SO(4)`. Decisively separating rank-capacity from subgroup geometry requires a **pre-registered rank-matched control** (`U1_ch4`, `SU2_ch8`, or `SO4_ch2`).")
    L.append("")
    L.append("### 6D. Operator Homomorphism Residuals & Non-Commuting Breakdown (`M2`, `M3`, `[post-hoc]`)")
    L.append("")
    L.append("**Diagnostic caveats (`M3`):** (i) `U1_ch8`'s `opt_anti` uses identity-gauge mean-absolute residual (a different formula from the least-squares Frobenius `opt_anti` of the 8 factorial cells, and has no separate `_min` key, shown explicitly as `n/a`); (ii) `R4` `orth_anti` and `center_trace` use `pinv(R(e))` and produce blow-up artifacts (`outside [-1, 1]`) when a channel shrinks $R(e)$ near zero; (iii) `minCh` is a post-hoc best-of-4-channels selection; (iv) $\\widehat{R}(-1) \\approx -I$ is largely pinned by trained $(\\pm 1, x)$ pairs and is not independent proof of non-commutative structure.")
    L.append("")
    for grp in ("Q8", "D4"):
        L.append(f"#### {grp} 12-pair Operator & Non-Commuting Diagnostics (`360` non-commuting items / cell, `[post-hoc]`)")
        L.append("")
        L.append("| Cell | NC `correct` | NC `swapped_label` | NC `other_coset` | `opt_anti` mean (`minCh`) | `opt_hom` mean | `opt_comm` mean | `orth_anti` | `ztr` mean (`minCh`) |")
        L.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
        for c in cells:
            dm = decomp[grp]["12-pair"][c]
            orth_s = "—*" if c.startswith("R4__") else (f"{dm['orth_anti_mean']:.3f}†" if c == "U1_ch8" else f"{dm['orth_anti_mean']:.3f}")
            ztr_s = f"{dm['ztr_mean']:+.3f}* ({dm['ztr_minch']:+.3f}*)" if c.startswith("R4__") else f"{dm['ztr_mean']:+.3f} ({dm['ztr_minch']:+.3f})"
            oa_tag = "†" if c == "U1_ch8" else ""
            minch_s = "n/a" if dm["opt_anti_minch"] is None else f"{dm['opt_anti_minch']:.3f}"
            L.append(
                f"| `{c}` | `{dm['nc_corr']}/{dm['tot_nc']} ({dm['nc_corr']/dm['tot_nc']:.3f})` | "
                f"`{dm['nc_swap']}/{dm['tot_nc']} ({dm['nc_swap']/dm['tot_nc']:.3f})` | "
                f"`{dm['nc_other']}/{dm['tot_nc']} ({dm['nc_other']/dm['tot_nc']:.3f})` | "
                f"`{dm['opt_anti_mean']:.3f}{oa_tag} ({minch_s})` | "
                f"`{dm['opt_hom_mean']:.3f}{oa_tag}` | `{dm['opt_comm_mean']:.3f}` | `{orth_s}` | `{ztr_s}` |"
            )
        L.append("")
    L.append("*\\*`R4` `pinv(R(e))` artifact when a channel shrinks $R(e)$ near zero; †`U1_ch8` uses identity-gauge mean-absolute residual (different formula; `_min` key not computed, shown as `n/a`).*")
    L.append("")
    L.append("#### 4×4 Quotient-Coset Confusion Matrices on 12-Pair $D_4$ (rows = true coset, cols = pred coset; `0={e,r2}, 1={r,r3}, 2={s,sr2}, 3={sr,sr3}`)")
    L.append("")
    L.append("```text")
    for c in ("SU2__R_lin", "SO4__H_lin", "U1_ch8"):
        dm = decomp["D4"]["12-pair"][c]
        if c == "U1_ch8":
            L.append(f"{c} (coset_acc={dm['coset_mean']:.3f}; identity-gauge abs residual={dm['opt_anti_mean']:.3f}, not comparable to M_4(R) opt_anti):")
        else:
            L.append(f"{c} (coset_acc={dm['coset_mean']:.3f}, opt_anti={dm['opt_anti_mean']:.3f}):")
        L.append(fmt_mat(R["confusion_matrices"]["D4"][c]["12-pair_coset_4x4"]))
        L.append("")
    L.append("```")
    L.append("")
    L.append("On 12-pair $D_4$, `SU2__R_lin` (`train_acc = 1.000`, `ho = 0/480`) shows the worst Frobenius homomorphism residual of any factorial cell (`opt_anti = 0.955` vs `0.558` for `SO4__H_lin` and `0.559` for `R4__H_lin`) and below-chance coset accuracy (`0.121`), whereas both `SO4__H_lin` (`0.958`) and `U1_ch8` (`0.965`) preserve the quotient coset. This pattern is **consistent with Opus MF-3** (fitting central-sign training distinctions impossible for any $D_4 \\to SU(2)^n$ homomorphism pushes `SU(2)` into non-homomorphic memorization), while not constituting an independent confirmation because the $D_4$ obstruction is algebraically predetermined (`M6`).")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## 7. Control Tasks: Abelian $\\mathbb{Z}_4 \\times \\mathbb{Z}_2$ and Random 8×8 Leak Detector (`M5`, `M7`)")
    L.append("")
    L.append("- **Random 8×8 Leak Detector (`null = 0.125`):** Eight of nine cells have 95% t-CIs covering `0.125` (`0.092–0.154`). `SU2__R_lin` scores `0.154 [0.132, 0.176]` (`8/9` non-tied seeds > `0.125`, unadjusted `p ≈ 0.04` `[post-hoc]`), which is consistent with 1 marginal excursion across 9 unadjusted tests; code inspection confirms zero oracle target leakage (strictly binary reward, `predict` does not consume model RNG). Increasing random-table splits per seed is recommended in future runs to sharpen leak-detector power.")
    L.append("- **Abelian $\\mathbb{Z}_4 \\times \\mathbb{Z}_2$ Control:** `U2__H_lin` (`0.963`), `U1_ch8` (`0.950`), and `SO4__H_lin` (`0.946`) solve the abelian control cleanly, whereas `SU2__H_lin` scores `0.494` (`SU2__R_lin = 0.740`). **Consistent with** `rank(SU(2)) = 1` (`4` commuting phases across 4 channels vs `8` for `U2`/`SO4`/`U1_ch8`), representing $\\mathbb{Z}_4 \\times \\mathbb{Z}_2$ inside `SU(2)^4` has tighter commuting-phase capacity (though rank-capacity itself remains untested until a rank-matched control is run).")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## 8. Comprehensive Honest Limitations & Open Questions (`M3–M9`, `R1–R4`)")
    L.append("")
    L.append(
        f"1. **Relative inductive-bias contrasts vs. absolute group learning (`R1`, `R3`, `M7`):** Point estimates fall below the structure-free Latin-completion baseline (`0.9875`/`0.9958` on 8-pair; `0.5000` on 12-pair) in **every cell × stratum except two**, both on 12-pair $D_4$: `SO4__H_lin` (`0.671 [0.518, 0.824]`, CI above `0.500`) and `SO4__R_lin` (`0.527 [0.354, 0.700]`, CI spans `0.500`). **All contrasts in this study therefore compare inductive biases relative to each other, not absolute group learning.** On 12-pair $Q_8$, `SU2__R_lin` (`{hl_su2r_coset:.3f} {fmt_ci(hl_su2r_coset_ci)}`) is not above `0.25` coset chance (and far below the `100%` coset accuracy a Latin solver attains), `SO4__R_lin` (`1.000` coset, `0.035` element) recovers far more of $Q_8$'s quotient structure while flipping the central sign (including `112/120` center×center items), and only `SU2__H_lin` (`0.348`) and `U2__H_lin` (`0.267`) have 95% CIs above `0.125` (both below the `0.500` Latin baseline)."
    )
    L.append(f"2. **P1 fragility & `R4__R_lin` underfitting (`M4`):** P1 (`holm_p = 0.0479`) is marginal under sign test (`p = 0.267`), Pratt (`p = 0.056`), and LOO dropping **any of {len(s1['loo_worst_seeds'])} tied seeds** (`p = {s1['loo_worst_p']:.3f}`), and compares against under-fit `R4__R_lin` (`train_acc = 0.789–0.830`, random-table `train_acc = 0.603`). P3 (`SO4__R_lin`, `train_acc = 1.000`, `cos = 1.00000`, `holm_p = 0.0122`) closes the underfitting concern for the effect's direction.")
    L.append("3. **`H_lin` quaternion alignment (`M9`):** `H_lin` shares the exact quaternion embedding of `SU(2)`, so `P2` compares a quaternion-native cell (`SU2__H_lin`) against `R4__H_lin`. Likewise, `SO(4) > R4` on $D_4$ is significant only at `H_lin` (`p = 0.0085`), not at neutral `R_lin` (`p = 0.0554`, CI includes `0`).")
    L.append("4. **`U(2)` undercuts any 'uniquely `SU(2)`' reading:** Compact `U(2)` (`SU(2) ⊂ U(2)`) sits midway on 12-pair $Q_8$ (`45.0–47.2%` swapped, `59–61/120` flips), achieves the highest overall $Q_8$ score at `H_lin` (`0.582`), and ties `SU2__R_lin` on 12-pair $Q_8$ (`0.167` vs `0.181`, `p = 0.787` `[exploratory]`).")
    L.append("5. **Untested rank-capacity alternative (`M5`):** `rank(SU(2)) = 1` vs `rank(U(2)) = rank(SO(4)) = 2` gives `4` vs `8` commuting phases across 4 channels. Distinguishing rank-capacity from subgroup geometry requires a pre-registered rank-matched control (`U1_ch4`, `SU2_ch8`, or `SO4_ch2`).")
    L.append("6. **Predetermined $D_4$ arm (`M6`) & `SO(4)` $D_4$ config sensitivity (`R4`):** The $D_4$ arm of P4 is algebraically guaranteed by `SU(2)` having only one involution (`−I`); it serves as a positive control. `SO4__R_lin` landed on a 3-axis dev grid corner (`cfg 4`) that also gave the highest of 3 tested $D_4$ dev accuracies (`1.000` vs `0.688` and `0.516`), though all 6 `SO(4)` configs collapsed on 12-pair $Q_8$ and even `0.516` exceeds `SU2__R_lin`'s fresh `0.182`.")
    L.append("7. **Single 12-pair design, lock custody (`SF-1`), & next group pair (`Centerpiece #5`):** P1–P3 generalize over seeds, codebooks, and initializations, but rest on a single held-out 12-pair design up to transposition (`2` masks total). `PREREG_LOCK.json` was written 9 s before fresh execution in an uncommitted scratch folder (committing the packet to git provides the external anchor). Future promotion work should pre-register the **8-pair `sign | coset` crossover** + a **rank-matched control** + a **second group pair** ($Dic_3$ vs $D_6$ or $Q_{16}$ vs $D_8$).")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## 9. Pre-Registration, Full SHA-256 Provenance & Automated Verification (`M1`, `M2`)")
    L.append("")
    L.append(f"- **Lock file:** `{LOCK_PATH}`")
    L.append(f"- **Timestamps:** `locked_at_utc = {ex['locked_at_utc']}` < `started_at_utc = {ex['started_at_utc']}` < `finished_at_utc = {ex['finished_at_utc']}` (`elapsed = {ex['elapsed_sec']:.1f} s`)")
    L.append(f"- **Lock verification:** `prereg_verified_at_start = {ex['prereg_verified_at_start']}`, `prereg_verified_at_end = {ex['prereg_verified_at_end']}`, re-verified live by `shasum -a 256` during `generate_report.py` (**5/5 locked files match `PREREG_LOCK.json` bit-for-bit**).")
    L.append(f"- **Provenance log:** `{PROV_LOG_PATH}`")
    L.append(f"- **Environment:** `Python {lv['python']}`, `NumPy {lv['numpy']}`, `SciPy {lv['scipy']}`, `Numba {lv['numba']}`, `{lv['platform']}`, `OMP_NUM_THREADS=1`, `NUMBA_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`, `PYTHONDONTWRITEBYTECODE=1`, strictly `<= 2` concurrent Python processes. Source git repositories and prior scratch directories untouched.")
    L.append("")
    L.append("### Verified `shasum -a 256` Hashes (All 5 Locked Files + Uncompacted Data + Report Verifier)")
    L.append("")
    L.append("| File | Role / Lock Status | Size (bytes) | `shasum -a 256` |")
    L.append("|---|:---:|---:|---|")
    for fn in all_hash_files:
        fpath = os.path.join(OUT_ROOT, fn)
        if fn in locked_files:
            role = "YES (verified match)"
        elif fn == "PREREG_LOCK.json":
            role = "pre-run lockfile"
        elif fn == "results.json":
            role = "post-run data (uncompacted)"
        else:
            role = "post-run report verifier"
        L.append(f"| `{fn}` | {role} | {os.path.getsize(fpath):,} | `{shas[fn]}` |")
    L.append("")
    L.append("### Verbatim `shasum -a 256` Output")
    L.append("")
    L.append("```text")
    L.append(shasum_raw)
    L.append("```")
    L.append("")

    report_text = "\n".join(L)
    ctx = {
        "lock": lock,
        "dev": dev,
        "R": R,
        "shas": shas,
        "shasum_raw": shasum_raw,
        "decomp": decomp,
        "sens": sens,
        "conv": conv,
        "p_keys": p_keys,
        "all_hash_files": all_hash_files,
        "locked_files": locked_files,
        "get_gc": get_gc,
        "indep_checks": indep_checks,
        "headline_metrics": headline_metrics,
        "q8_latin": q8_latin,
        "d4_latin": d4_latin,
    }
    return report_text, ctx


# =============================================================================
# Automated Reconciliation Assertion Block (Reads Written REPORT.md from Disk!)
# =============================================================================

def reconcile_report_from_disk(report_path: str, ctx: dict) -> list[str]:
    """Re-read REPORT.md from disk and assert all tables, headline metrics, and hashes match disk data."""
    with open(report_path, "r") as f:
        report_text = f.read()

    R = ctx["R"]
    dev = ctx["dev"]
    lock = ctx["lock"]
    shas = ctx["shas"]
    decomp = ctx["decomp"]
    get_gc = ctx["get_gc"]
    hm = ctx["headline_metrics"]
    checks: list[str] = list(ctx["indep_checks"])

    # 1. Verify all 8 shasum -a 256 digests appear verbatim in REPORT.md
    for fn in ctx["all_hash_files"]:
        expected = shas[fn]
        assert f"`{fn}`" in report_text and f"`{expected}`" in report_text, f"Hash missing in REPORT for {fn}"
    checks.append(f"PASS [hashes]: all {len(ctx['all_hash_files'])} shasum -a 256 digests verified verbatim in on-disk REPORT.md")

    # 2. Reconcile ALL interpolated headline claim numbers (R2!)
    hl_idx = report_text.index("> **Promotable Claim:**")
    hl_end = report_text.index("Key verified findings:")
    hl_txt = report_text[hl_idx:hl_end]
    expected_hl_snippets = [
        f"`min_cos >= {hm['min_all_trained_cos']:.3f}`",
        f"`{hm['coll_swap_lo']:.1f}–{hm['coll_swap_hi']:.1f}%`",
        f"`{hm['coll_flip_lo']}–{hm['coll_flip_hi']}/120`",
        f"`{hm['u2_swap_lo']:.1f}–{hm['u2_swap_hi']:.1f}%`",
        f"`{hm['u2_flip_lo']}–{hm['u2_flip_hi']}/120`",
        f"`{hm['su2_swap_lo']:.1f}–{hm['su2_swap_hi']:.1f}%`",
        f"`<= {hm['su2_flip_hi']}/120`",
        f"`{hm['su2r_coset']:.3f} {fmt_ci(hm['su2r_coset_ci'])}`",
        f"`SU2__R_lin` `{hm['su2r_ho12']:.3f}`",
        f"`U2__R_lin` `{hm['u2r_ho12']:.3f}`",
        f"`{hm['latin_12']:.3f}`",
        f"`holm_p = {hm['p1_holm']:.3f}`",
        f"`p = {hm['p1_sign']:.2f}`",
        f"`p = {hm['p1_loo']:.3f}`",
        f"`{hm['p4_pos']}/{hm['p4_n']}`",
        f"`>= {hm['latin_8_min']:.1f}%`",
        f"`{hm['su2r_q8_8_sgc']:.1f}%`",
        f"`{hm['su2r_d4_8_sgc']:.1f}%`",
        f"`{hm['so4r_q8_8_sgc']:.1f}%`",
        f"`{hm['so4r_d4_8_sgc']:.1f}%`",
        f"`{hm['so4r_d4_lo']:.2f}–{hm['so4r_d4_hi']:.2f}`",
    ]
    for snip in expected_hl_snippets:
        assert snip in hl_txt, f"Headline snippet missing or mismatched: {snip}"
    checks.append(f"PASS [headline_reconcile]: all {len(expected_hl_snippets)} interpolated headline claim numbers verified against disk data")

    # 3. Verify Latin-square split fingerprint cross-check, transpose-pair 12-pair masks & 100% 12-pair coset assertion
    assert ctx["q8_latin"]["12-pair"]["latin_fixes_100pct_cosets"]
    assert ctx["d4_latin"]["12-pair"]["latin_fixes_100pct_cosets"]
    assert ctx["q8_latin"]["12-pair"]["unique_masks"] == 2 and ctx["q8_latin"]["12-pair"]["per_seed_unique_set"] == [2] and ctx["q8_latin"]["12-pair"]["masks_are_transposes"]
    assert ctx["d4_latin"]["12-pair"]["unique_masks"] == 2 and ctx["d4_latin"]["12-pair"]["per_seed_unique_set"] == [2] and ctx["d4_latin"]["12-pair"]["masks_are_transposes"]
    checks.append("PASS [latin_baselines]: all 120 Q8/D4 fresh split fingerprints cross-checked vs raw_runs metadata; 100% Latin coset determination and transpose-pair 12-pair masks ([2] per seed) asserted on both Q8 and D4")

    # 4. Parse Primary Table rows (P1-P4) and reconcile EVERY numeric field against results.json
    for pid, k, _ in ctx["p_keys"]:
        v = R["primary_tests_holm4"][k]
        m = re.search(rf"^\| \*\*{pid}\*\* \|.*$", report_text, flags=re.MULTILINE)
        assert m is not None, f"Missing primary row {pid}"
        cols = [c.strip() for c in m.group(0).strip("|").split("|")]
        mean_m = re.match(r"`([+-]?\d+\.\d+) ± (\d+\.\d+)`", cols[2])
        assert mean_m and abs(float(mean_m.group(1)) - v["mean_diff"]) < 5.5e-5 and abs(float(mean_m.group(2)) - v["sd_diff"]) < 5.5e-5
        iqr_m = re.match(r"`([+-]?\d+\.\d+) \[([+-]?\d+\.\d+), ([+-]?\d+\.\d+)\]`", cols[3])
        assert iqr_m and abs(float(iqr_m.group(1)) - v["median_diff"]) < 5.5e-5
        assert abs(float(iqr_m.group(2)) - v["iqr_diff"][0]) < 5.5e-5 and abs(float(iqr_m.group(3)) - v["iqr_diff"][1]) < 5.5e-5
        ci_m = re.match(r"`\[([+-]?\d+\.\d+), ([+-]?\d+\.\d+)\]`", cols[4])
        assert ci_m and abs(float(ci_m.group(1)) - v["t95_ci"][0]) < 5.5e-5 and abs(float(ci_m.group(2)) - v["t95_ci"][1]) < 5.5e-5
        sgn_m = re.match(r"`(\d+) / (\d+) / (\d+)`", cols[5])
        assert sgn_m and (int(sgn_m.group(1)), int(sgn_m.group(2)), int(sgn_m.group(3))) == (v["n_pos"], v["n_neg"], v["n_zero"])
        assert abs(float(cols[6].strip("`")) - v["wilcoxon_W"]) < 1e-6
        assert abs(float(cols[7].strip("`")) - v["wilcoxon_p_two_sided"]) < 1e-6
        assert abs(float(cols[8].strip("*`")) - v["holm_p_two_sided"]) < 1e-6
    checks.append("PASS [primary_table]: P1-P4 mean, SD, median, IQR, t95-CI, +/-/0, W, exact p, Holm p all match results.json (< 5.5e-5)")

    # 5. Verify §6A coset/sign/central-flip tables across ALL 54 cell×group×stratum rows
    n_decomp_checked = 0
    for grp in ("Q8", "D4"):
        for st in ("overall", "8-pair", "12-pair"):
            hdr = f"#### {grp} — `{st}` stratum"
            idx = report_text.index(hdr)
            nxt = report_text.find("#### ", idx + len(hdr))
            sec_txt = report_text[idx:nxt] if nxt != -1 else report_text[idx:]
            for c in lock["cells"]:
                dm = decomp[grp][st][c]
                m = re.search(rf"^\| `{c}` \|.*$", sec_txt, flags=re.MULTILINE)
                assert m is not None, f"Missing decomp row {grp} {st} {c}"
                cols = [x.strip() for x in m.group(0).strip("|").split("|")]
                assert abs(float(cols[1]) - dm["train_acc"]) < 5.5e-4
                el_m = re.match(r"`(\d+\.\d+) \[([+-]?\d+\.\d+), ([+-]?\d+\.\d+)\]`", cols[2])
                assert el_m and abs(float(el_m.group(1)) - dm["ho_mean"]) < 5.5e-4
                co_m = re.match(r"`(\d+\.\d+) \[([+-]?\d+\.\d+), ([+-]?\d+\.\d+)\]`", cols[3])
                assert co_m and abs(float(co_m.group(1)) - dm["coset_mean"]) < 5.5e-4
                if dm["tot_coset_corr"] > 0:
                    sg_m = re.match(r"`(\d+\.\d+) \((\d+)/(\d+)\)`", cols[4])
                    assert sg_m and abs(float(sg_m.group(1)) - dm["pooled_sign_given_coset"]) < 5.5e-4
                    assert int(sg_m.group(2)) == dm["tot_elem_corr"] and int(sg_m.group(3)) == dm["tot_coset_corr"]
                cf_m = re.match(r"`(\d+)/(\d+) \((\d+\.\d+)\)`", cols[6])
                assert cf_m and int(cf_m.group(1)) == dm["center_flip"] and int(cf_m.group(2)) == dm["center_tot"]
                assert abs(float(cf_m.group(3)) - dm["center_flip_rate"]) < 5.5e-4
                n_decomp_checked += 1
    checks.append(f"PASS [decomp_tables]: all {n_decomp_checked} cell×group×stratum rows match results.json & confusion_matrices")

    # 6. Verify §3 gradcheck table for all 9 cells
    gc_idx = report_text.index("## 3. Gradient-Fidelity")
    gc_end = report_text.index("## 4. Primary")
    gc_sec = report_text[gc_idx:gc_end]
    for c in lock["cells"]:
        m = re.search(rf"^\| `{c}` \|.*$", gc_sec, flags=re.MULTILINE)
        assert m is not None, f"Missing gradcheck row for {c}"
        cols = [x.strip() for x in m.group(0).strip("|").split("|")]
        q2_c, q2_r = get_gc(c, "trained_q8_12p_s311_sw200", "finite_beta_prod")
        q6_c, q6_r = get_gc(c, "trained_q8_12p_s311_sw600", "finite_beta_prod")
        d6_c, d6_r = get_gc(c, "trained_d4_12p_s311_sw600", "finite_beta_prod")
        m2 = re.match(r"(\d+\.\d+) \((\d+\.\d+)\)", cols[3])
        m6 = re.match(r"(\d+\.\d+) \((\d+\.\d+)\)", cols[5])
        md = re.match(r"(\d+\.\d+) \((\d+\.\d+)\)", cols[6])
        assert m2 and abs(float(m2.group(1)) - q2_c) < 5.5e-6 and abs(float(m2.group(2)) - q2_r) < 5.5e-4
        assert m6 and abs(float(m6.group(1)) - q6_c) < 5.5e-6 and abs(float(m6.group(2)) - q6_r) < 5.5e-4
        assert md and abs(float(md.group(1)) - d6_c) < 5.5e-6 and abs(float(md.group(2)) - d6_r) < 5.5e-4
    checks.append("PASS [gradcheck_table]: all 9 cells sw200, Q8 sw600, and D4 sw600 min_cos & max_rel_err match results.json")

    # 7. Verify §2B SO(4) Q8 dev grid (12 rows) AND SO(4) D4 dev sensitivity table (6 rows, R4!)
    q8_dev_idx = report_text.index("#### `SO(4)` $Q_8$ Dev Grid")
    d4_dev_idx = report_text.index("#### `SO(4)` $D_4$ Dev Sensitivity")
    s3_idx = report_text.index("## 3. Gradient-Fidelity")
    q8_dev_sec = report_text[q8_dev_idx:d4_dev_idx]
    d4_dev_sec = report_text[d4_dev_idx:s3_idx]
    n_so4_q8, n_so4_d4 = 0, 0
    for c in ("SO4__H_lin", "SO4__R_lin"):
        for st1 in dev["cells"][c]["stage1"]:
            m = re.search(rf"^\| `{c}` \| {st1['cfg_idx']} \|.*$", q8_dev_sec, flags=re.MULTILINE)
            assert m is not None, f"Missing SO4 Q8 dev row {c} cfg {st1['cfg_idx']}"
            cols = [x.strip() for x in m.group(0).strip("|").split("|")]
            assert abs(float(cols[7]) - st1["mean_ho_8pair"]) < 5.5e-4
            assert abs(float(cols[8]) - st1["mean_ho_12pair"]) < 5.5e-4
            assert abs(float(cols[9]) - st1["mean_comm12"]) < 5.5e-4
            assert abs(float(cols[10]) - st1["mean_tr"]) < 5.5e-4
            n_so4_q8 += 1
        for row in dev["cells"][c]["d4_dev_sensitivity_sf3"]:
            m = re.search(rf"^\| `{c}` \| {row['cfg_idx']} \|.*$", d4_dev_sec, flags=re.MULTILINE)
            assert m is not None, f"Missing SO4 D4 dev row {c} cfg {row['cfg_idx']}"
            cols = [x.strip() for x in m.group(0).strip("|").split("|")]
            assert abs(float(cols[7]) - row["d4_mean_ho"]) < 5.5e-4
            assert abs(float(cols[8]) - row["d4_mean_ho_8pair"]) < 5.5e-4
            assert abs(float(cols[9]) - row["d4_mean_ho_12pair"]) < 5.5e-4
            assert abs(float(cols[10]) - row["d4_mean_tr"]) < 5.5e-4
            n_so4_d4 += 1
    checks.append(f"PASS [so4_dev_tables]: all {n_so4_q8} Q8 dev rows + all {n_so4_d4} D4 dev rows match dev_sweep.json")

    # 8. Format & retracted-claim hygiene assertions
    assert len(report_text) < 80_000, f"Report unexpectedly huge ({len(report_text)} chars)"
    for bad_ch in ("\x07", "\x08", "\x0b", "\x0c"):
        assert bad_ch not in report_text, f"Stray control char {repr(bad_ch)} in REPORT.md"
    assert "q8_latin[" not in report_text and "d4_latin[" not in report_text
    forbidden = [
        "true compact-Lie-group double dissociation",
        "only transport that learns an oriented, faithful quaternionic irrep",
        "Direct Confirmation of Opus MF-3",
        "Mechanism Diagnostics Confirm Opus MF-3",
        "Generated 100% programmatically",
        "Because `rank(SU(2)) = 1`",
        "rare single-sweep cap hits",
    ]
    for phrase in forbidden:
        assert phrase.lower() not in report_text.lower(), f"Forbidden phrase still present: {phrase}"
    checks.append(f"PASS [claim_hygiene_and_format]: clean on-disk markdown ({len(report_text):,} chars) and all {len(forbidden)} retracted/incorrect phrases absent")

    return checks


def main() -> None:
    # Hygiene: remove any stale provenance_check.log before generating/reconciling,
    # write REPORT.md to a temp file, reconcile from disk, and atomically rename ONLY on PASS!
    if os.path.exists(PROV_LOG_PATH):
        os.remove(PROV_LOG_PATH)

    report_text, ctx = build_report()
    tmp_report = REPORT_PATH + ".tmp"
    tmp_log = PROV_LOG_PATH + ".tmp"
    with open(tmp_report, "w") as f:
        f.write(report_text)

    checks = reconcile_report_from_disk(tmp_report, ctx)

    os.replace(tmp_report, REPORT_PATH)
    rep_sha = sha256_file(REPORT_PATH)
    log_lines = [
        "=== Promotion Packet 4c Provenance & Reconciliation Log ===",
        f"OUT_ROOT: {OUT_ROOT}",
        f"PREREG_LOCK locked_at_utc: {ctx['lock']['locked_at_utc']}",
        f"results.json started_at_utc: {ctx['R']['execution']['started_at_utc']}",
        f"results.json finished_at_utc: {ctx['R']['execution']['finished_at_utc']}",
        "",
        "--- Verbatim shasum -a 256 (Locked Files + Pre-Run Lock + Uncompacted Data + Report Verifier) ---",
        ctx["shasum_raw"],
        "",
        "--- Post-Write REPORT.md SHA-256 (Python hashlib.sha256) ---",
        f"{rep_sha}  {REPORT_PATH}",
        "",
        "--- Automated Reconciliation Assertions (Verified on On-Disk REPORT.md) ---",
        *checks,
        "",
        "ALL CHECKS PASSED (EXIT=0)",
    ]
    with open(tmp_log, "w") as f:
        f.write("\n".join(log_lines) + "\n")
    os.replace(tmp_log, PROV_LOG_PATH)

    print("\n".join(log_lines), flush=True)


if __name__ == "__main__":
    main()
