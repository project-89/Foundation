"""
Programmatic Report Generator, Round-2 Audit Extractor, & Reconciliation Auditor
for Next-Wave Physics Track C (`d400_frobenius_schur_control`):
  - Part 1 (Exploratory): d395 Mechanism Audit (C1 identity & forward transport at inference,
    C2 per-cell exclusion & Q8 readout geometry, C4 3x2 gradcheck attribution & cap-hit checks)
  - Part 2 (Preregistered, n=15 fresh seeds 341-355): Dic_n-vs-D_{2n} crossover at orders 12 & 16
    (Dic3 vs D6, Q16 vs D8) across 5 arms (Rank-4, Rank-8, Width-matched, Abelian U(1)).

Note: `generate_report.py` is unlocked; all numeric tables, statistics, p-values, CIs,
and reconciliation checks are computed programmatically from the locked artifacts
(`part1_d395_audit.json`, `dev_sweep_fs.json`, `PREREG_LOCK.json`, `results_fs.json`)
plus algebraic verification helpers in `fs_group_tasks.py`.
Writes `REPORT.md`, `audit_round2_extract.json`, and `provenance_check.log`.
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

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/frobenius_schur_control"
sys.path.insert(0, OUT_ROOT)

from fs_group_tasks import (  # noqa: E402
    make_d6_table,
    make_d8_table,
    make_dic3_table,
    make_q16_table,
    verify_group_properties,
)

PART1_PATH = os.path.join(OUT_ROOT, "part1_d395_audit.json")
LOCK_PATH = os.path.join(OUT_ROOT, "PREREG_LOCK.json")
DEV_PATH = os.path.join(OUT_ROOT, "dev_sweep_fs.json")
RES_PATH = os.path.join(OUT_ROOT, "results_fs.json")
DIFF_PATH = os.path.join(OUT_ROOT, "d395_replay_lib.diff")
REPORT_PATH = os.path.join(OUT_ROOT, "REPORT.md")
EXTRACT_PATH = os.path.join(OUT_ROOT, "audit_round2_extract.json")
PROV_LOG_PATH = os.path.join(OUT_ROOT, "provenance_check.log")

# Post-hoc reporting thresholds (explicitly disclosed as post-hoc in REPORT §8!)
GRADCHECK_COS_THRESHOLD = 0.999
GRADCHECK_REL_THRESHOLD = 0.05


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
        "n_seeds": int(n),
        "used_seeds": used_seeds,
        "mean_diff": mean,
        "sd_diff": sd,
        "median_diff": float(np.median(d)),
        "iqr_diff": [float(q25), float(q75)],
        "t95_ci": [float(mean - half), float(mean + half)],
        "n_pos": int(np.sum(dr > 0)),
        "n_neg": int(np.sum(dr < 0)),
        "n_zero": int(np.sum(dr == 0)),
        "wilcoxon_W": w_stat,
        "wilcoxon_p_two_sided": w_p,
        "tie_perm_num": int(num),
        "tie_perm_den": int(den),
        "tie_perm_p_two_sided": float(p_perm),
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
        "sign_p": sign_p,
        "pratt_p": pratt_p,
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


def fmt_num(x: float | None, dec: int = 3, signed: bool = False) -> str:
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "n/a"
    return f"{x:+.{dec}f}" if signed else f"{x:.{dec}f}"


def fmt_eval_res(x: float) -> str:
    """Format evaluation residual cleanly so converged (<1e-6) values never round to '1.00e-06'."""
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


def compute_group_algebra_metadata() -> list[dict]:
    """Programmatically verify and compute all group algebraic invariants (incl. intercalates I*(N/2)^2)."""
    specs = [
        ("Dic3", make_dic3_table(), 12, 3, 1, 72, 0, -1.0, True, "D3 ~= S3", "k=4, 96/48, 24 NC (cxc=2)", "k=6, 72/72, 36 NC (cxc=4)"),
        ("D6",   make_d6_table(),   12, 3, 7, 72, 0, +1.0, False, "D3 ~= S3", "k=4, 96/48, 24 NC (cxc=2)", "k=6, 72/72, 36 NC (cxc=4)"),
        ("Q16",  make_q16_table(),  16, 4, 1, 144, 48, -1.0, True, "D4", "k=4, 192/64, 40 NC (12 za, cxc=2)", "k=7, 144/112, 72 NC (24 za, cxc=4)"),
        ("D8",   make_d8_table(),   16, 4, 9, 144, 48, +1.0, False, "D4", "k=4, 192/64, 40 NC (12 za, cxc=2)", "k=7, 144/112, 72 NC (24 za, cxc=4)"),
    ]
    rows = []
    for name, tab, n, z, ord2, nc_ord, za_ord, fs, su2_emb, quot, wit_s, one_s in specs:
        props = verify_group_properties(tab, n, z, ord2, nc_ord, za_ord, fs)
        intercalates = 0
        for r1 in range(n):
            for r2 in range(r1 + 1, n):
                for c1 in range(n):
                    for c2 in range(c1 + 1, n):
                        if tab[r1, c1] == tab[r2, c2] and tab[r1, c2] == tab[r2, c1]:
                            intercalates += 1
        assert intercalates == props["n_order2"] * (n // 2) ** 2
        rows.append({
            "group": name,
            **props,
            "intercalates": intercalates,
            "faithful_su2": su2_emb,
            "quotient": quot,
            "witnessed_spec": wit_s,
            "one_orient_spec": one_s,
            "approx_random_opt_res_null": float(np.sqrt(1.0 - 1.0 / (n * n))),
        })
    return rows


def extract_round2_diagnostics(R: dict, D: dict, P1: dict) -> dict:
    """Extract all Round-2 audit tables directly from results_fs.json['raw_runs'] & part1_d395_audit.json."""
    seeds = R["fresh_seeds"]
    raw = R["raw_runs"]

    def vec(grp: str, arm: str, st: str, fn) -> np.ndarray:
        return np.array([
            fn([r for r in raw[grp][arm] if r["seed"] == s and r["split_type"] == st][0])
            for s in seeds
        ], dtype=np.float64)

    # 1. Post-hoc FS4 Q16-vs-D8 crossovers (+ Holm across the 3 pairings!)
    fs4_by_arm = {}
    for arm in R["arms"]:
        q_v = vec("Q16", arm, "1-orient", lambda r: r["rev_z_anti"]["comm_rate"])
        d_v = vec("D8", arm, "1-orient", lambda r: r["rev_z_anti"]["comm_rate"])
        qm, qci = _seed_mean_ci(q_v.tolist())
        dm, dci = _seed_mean_ci(d_v.tolist())
        fs4_by_arm[arm] = {
            "Q16_1or_za_comm_mean": qm, "Q16_1or_za_comm_t95": qci,
            "D8_1or_za_comm_mean": dm, "D8_1or_za_comm_t95": dci,
        }

    fs4_posthoc_d8_crossovers = {}
    for key, a_so4, a_su2 in [
        ("rank4_FS4_Q16_vs_D8_posthoc", "SO4_ch2__R_lin", "SU2_ch4__R_lin"),
        ("rank8_FS4_Q16_vs_D8_posthoc", "SO4_ch4__R_lin", "SU2_ch8__R_lin"),
        ("width_FS4_Q16_vs_D8_posthoc", "SO4_ch4__R_lin", "SU2_ch4__R_lin"),
    ]:
        dq = vec("Q16", a_so4, "1-orient", lambda r: r["rev_z_anti"]["comm_rate"]) - vec("Q16", a_su2, "1-orient", lambda r: r["rev_z_anti"]["comm_rate"])
        dd = vec("D8",  a_so4, "1-orient", lambda r: r["rev_z_anti"]["comm_rate"]) - vec("D8",  a_su2, "1-orient", lambda r: r["rev_z_anti"]["comm_rate"])
        st = paired_stats_full(dq - dd, seeds)
        st["Q16_arm_diff_mean"] = float(np.mean(dq))
        st["D8_arm_diff_mean"] = float(np.mean(dd))
        st["so4_arm"] = a_so4
        st["su2_arm"] = a_su2
        fs4_posthoc_d8_crossovers[key] = st
    holm_fs4_ph = holm_adjust({k: v["tie_perm_p_two_sided"] for k, v in fs4_posthoc_d8_crossovers.items()})
    for k, hp in holm_fs4_ph.items():
        fs4_posthoc_d8_crossovers[k]["holm3_tie_perm_p_two_sided"] = hp

    # 2. Training-accuracy & Generalization-gap (train - ho) crossovers on witnessed splits
    train_and_gengap_crossovers = {}
    for ord_n, gneg, gpos in [(12, "Dic3", "D6"), (16, "Q16", "D8")]:
        for pairing, a_su2, a_so4 in [
            ("rank4", "SU2_ch4__R_lin", "SO4_ch2__R_lin"),
            ("rank8", "SU2_ch8__R_lin", "SO4_ch4__R_lin"),
            ("width", "SU2_ch4__R_lin", "SO4_ch4__R_lin"),
        ]:
            k = f"O{ord_n}_{pairing}_wit"
            tr_su2_neg = vec(gneg, a_su2, "witnessed", lambda r: r["train_acc"])
            tr_so4_neg = vec(gneg, a_so4, "witnessed", lambda r: r["train_acc"])
            tr_su2_pos = vec(gpos, a_su2, "witnessed", lambda r: r["train_acc"])
            tr_so4_pos = vec(gpos, a_so4, "witnessed", lambda r: r["train_acc"])
            tr_x = (tr_su2_neg - tr_so4_neg) - (tr_su2_pos - tr_so4_pos)

            ho_su2_neg = vec(gneg, a_su2, "witnessed", lambda r: r["ho_acc"])
            ho_so4_neg = vec(gneg, a_so4, "witnessed", lambda r: r["ho_acc"])
            ho_su2_pos = vec(gpos, a_su2, "witnessed", lambda r: r["ho_acc"])
            ho_so4_pos = vec(gpos, a_so4, "witnessed", lambda r: r["ho_acc"])
            ho_x = (ho_su2_neg - ho_so4_neg) - (ho_su2_pos - ho_so4_pos)

            gg_x = tr_x - ho_x  # exact identity: gap = train - ho => gap_x = train_x - ho_x
            tx_st = paired_stats_full(tr_x, seeds)
            gx_st = paired_stats_full(gg_x, seeds)
            ho_mean = float(np.mean(ho_x))
            unexplained_frac = float(-gx_st["mean_diff"] / ho_mean) if abs(ho_mean) > 1e-12 else float("nan")
            train_and_gengap_crossovers[k] = {
                "order": ord_n, "pairing": pairing, "su2_arm": a_su2, "so4_arm": a_so4,
                "groups": [gneg, gpos],
                "train_means": {
                    f"{a_su2}_{gneg}": float(np.mean(tr_su2_neg)),
                    f"{a_su2}_{gpos}": float(np.mean(tr_su2_pos)),
                    f"{a_so4}_{gneg}": float(np.mean(tr_so4_neg)),
                    f"{a_so4}_{gpos}": float(np.mean(tr_so4_pos)),
                },
                "ho_crossover_mean": ho_mean,
                "gap_share_of_ho_crossover": unexplained_frac,
                "train_crossover": tx_st,
                "gengap_crossover": gx_st,
            }

    # 3. Per-channel homomorphism & center-trace table (40 rows)
    per_channel_hom = []
    for g in ("Dic3", "D6", "Q16", "D8"):
        for st in ("witnessed", "1-orient"):
            for arm in R["arms"]:
                sub = [r for r in raw[g][arm] if r["split_type"] == st]
                opt_m = [r["homomorphism"]["opt_gauge_rel_anti_res_mean"] for r in sub if r["homomorphism"]["opt_gauge_rel_anti_res_mean"] is not None]
                opt_min = [r["homomorphism"]["opt_gauge_rel_anti_res_min"] for r in sub if r["homomorphism"]["opt_gauge_rel_anti_res_min"] is not None]
                zt_m = [r["homomorphism"]["center_trace_mean"] for r in sub]
                zt_min = [r["homomorphism"]["center_trace_min"] for r in sub]
                per_channel_hom.append({
                    "group": g, "stratum": st, "arm": arm,
                    "opt_res_mean": float(np.mean(opt_m)) if opt_m else None,
                    "opt_res_min_mean": float(np.mean(opt_min)) if opt_min else None,
                    "opt_res_min_best": float(np.min(opt_min)) if opt_min else None,
                    "center_trace_mean": float(np.mean(zt_m)),
                    "center_trace_min_mean": float(np.mean(zt_min)),
                    "center_trace_min_best": float(np.min(zt_min)),
                })

    # 4. Cap hits & unconverged evaluation relaxations by arm x group x stratum (50 rows)
    cap_eval_breakdown = []
    for arm in R["arms"]:
        for g in ("Dic3", "D6", "Q16", "D8", "random_12", "random_16"):
            N = 12 if g in ("Dic3", "D6", "random_12") else 16
            sw_per_ep = int(D["order_config"][str(N)]["sweeps"])
            strata = ("witnessed", "1-orient") if g in ("Dic3", "D6", "Q16", "D8") else (g,)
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

    # 5. Dynamic C1 max |ff_cos - b_o0_cos| across all 24 Part-1 rows & C4 scaling ratios
    c1_max_id_diff = 0.0
    for arm in P1["arms"]:
        for grp in ("Q8", "D4"):
            for st in ("12-pair", "8-pair"):
                r = P1["c1_summary"][arm][grp][st]["rev_nc"]
                c1_max_id_diff = max(c1_max_id_diff, abs(r["ff_cos_full"] - r["b_o0_cos_full"]))

    c4_fac = {x["label"]: x for x in P1["c4_gradcheck_attribution"]["so4_ch2_sw600_factorial"]}
    c4_ratios = {}
    for blk in ("W", "U_tan", "R_tan"):
        e01 = c4_fac["prod_beta0.01_tol1e-6"]["blocks"][blk]["rel_err"]
        e01_t12 = c4_fac["attr_beta0.01_tol1e-12"]["blocks"][blk]["rel_err"]
        e003 = c4_fac["attr_beta0.003_tol1e-6"]["blocks"][blk]["rel_err"]
        e001 = c4_fac["ideal_beta0.001_tol1e-12"]["blocks"][blk]["rel_err"]
        b1, b2 = 0.01, 0.003
        A = np.array([[b1 ** 2, b1 ** 4], [b2 ** 2, b2 ** 4]])
        a_c, b_c = np.linalg.solve(A, np.array([e01, e003]))
        c4_ratios[blk] = {
            "err_b001_t6": e01, "err_b001_t12": e01_t12, "err_b0003_t6": e003, "err_ideal": e001,
            "drop_ratio_0.01_to_0.003": e01 / max(e003, 1e-15),
            "pure_beta2_expected_ratio": (0.01 / 0.003) ** 2,
            "fitted_beta2_term_at_0.01": float(a_c * (b1 ** 2)),
            "fitted_beta4_term_at_0.01": float(b_c * (b1 ** 4)),
        }

    # 6. Dev edge-selection flags (Order 12 & Order 16)
    dev_edge_flags = {}
    for N_s in ("12", "16"):
        dev_edge_flags[N_s] = {}
        for arm in R["arms"]:
            v = D["arms"][arm][N_s]
            idx = int(v["selected_cfg_idx"])
            grid = v["grid"]
            hp = v["selected_hp"]
            max_lrW = max(g["lr_W"] for g in grid)
            min_lrW = min(g["lr_W"] for g in grid)
            max_lrO = max(g["lr_op"] for g in grid)
            min_lrO = min(g["lr_op"] for g in grid)
            edges = []
            if hp["lr_W"] == min_lrW: edges.append("min lr_W")
            if hp["lr_W"] == max_lrW: edges.append("max lr_W")
            if hp["lr_op"] == min_lrO: edges.append("min lr_op")
            if hp["lr_op"] == max_lrO: edges.append("max lr_op")
            dev_edge_flags[N_s][arm] = {
                "cfg_idx": idx, "is_edge": len(edges) > 0,
                "edge_desc": ", ".join(edges) if edges else "interior",
            }

    # 7. Diff summary for d395_replay_lib.diff
    diff_lines = open(DIFF_PATH).read().splitlines() if os.path.exists(DIFF_PATH) else []
    diff_summary = {
        "diff_file": "d395_replay_lib.diff",
        "total_lines": len(diff_lines),
        "added_lines": sum(1 for l in diff_lines if l.startswith("+") and not l.startswith("+++")),
        "removed_lines": sum(1 for l in diff_lines if l.startswith("-") and not l.startswith("---")),
        "note": "Mostly reformatting plus d395 task/split/codebook code inlined from group_tasks.py, together with the 6 new diagnostic symbols",
        "new_diagnostic_symbols": [
            "_nb_relax_r4_clamped_o0",
            "_nb_relax_u1_clamped_o0",
            "RankControlTransportEP.relax_clamped_o0",
            "RankControlTransportEP.learn_step(..., capture_cap_hit=)",
            "compute_c1_diagnostics",
            "run_ep_gradcheck_custom",
        ],
    }

    return {
        "fs4_by_arm": fs4_by_arm,
        "fs4_posthoc_d8_crossovers": fs4_posthoc_d8_crossovers,
        "train_and_gengap_crossovers": train_and_gengap_crossovers,
        "per_channel_homomorphism": per_channel_hom,
        "cap_eval_breakdown": cap_eval_breakdown,
        "c1_max_identity_diff_24rows": c1_max_id_diff,
        "c4_beta_scaling_analysis": c4_ratios,
        "dev_edge_flags": dev_edge_flags,
        "d395_replay_lib_diff_summary": diff_summary,
    }


def reconcile_primary_from_raw(R: dict) -> tuple[list[str], dict[str, dict]]:
    seeds = R["fresh_seeds"]
    raw = R["raw_runs"]

    def vec(grp: str, arm: str, stype: str, fn) -> np.ndarray:
        out = []
        for s in seeds:
            sr = [r for r in raw[grp][arm] if r["seed"] == s and r["split_type"] == stype]
            assert len(sr) == 1
            v = fn(sr[0])
            out.append(float("nan") if v is None else float(v))
        return np.array(out, dtype=np.float64)

    rebuilt_diffs = {
        "FS1_O12_rank4_wit_ho_crossover": (
            (vec("Dic3", "SU2_ch4__R_lin", "witnessed", lambda r: r["ho_acc"]) - vec("Dic3", "SO4_ch2__R_lin", "witnessed", lambda r: r["ho_acc"]))
            - (vec("D6", "SU2_ch4__R_lin", "witnessed", lambda r: r["ho_acc"]) - vec("D6", "SO4_ch2__R_lin", "witnessed", lambda r: r["ho_acc"]))
        ),
        "FS2_O16_rank4_wit_ho_crossover": (
            (vec("Q16", "SU2_ch4__R_lin", "witnessed", lambda r: r["ho_acc"]) - vec("Q16", "SO4_ch2__R_lin", "witnessed", lambda r: r["ho_acc"]))
            - (vec("D8", "SU2_ch4__R_lin", "witnessed", lambda r: r["ho_acc"]) - vec("D8", "SO4_ch2__R_lin", "witnessed", lambda r: r["ho_acc"]))
        ),
        "FS3_O16_rank4_wit_sgc_crossover": (
            (vec("Q16", "SU2_ch4__R_lin", "witnessed", lambda r: r["ho_sign_given_coset"]) - vec("Q16", "SO4_ch2__R_lin", "witnessed", lambda r: r["ho_sign_given_coset"]))
            - (vec("D8", "SU2_ch4__R_lin", "witnessed", lambda r: r["ho_sign_given_coset"]) - vec("D8", "SO4_ch2__R_lin", "witnessed", lambda r: r["ho_sign_given_coset"]))
        ),
        "FS4_O16_Q16_1or_zanti_comm_SO4_vs_SU2": (
            vec("Q16", "SO4_ch2__R_lin", "1-orient", lambda r: r["rev_z_anti"]["comm_rate"])
            - vec("Q16", "SU2_ch4__R_lin", "1-orient", lambda r: r["rev_z_anti"]["comm_rate"])
        ),
    }

    p_map = {}
    rebuilt = {}
    for k, arr in rebuilt_diffs.items():
        valid = ~np.isnan(arr)
        d = arr[valid]
        u_seeds = [int(seeds[i]) for i in range(len(arr)) if valid[i]]
        stored = R["primary_tests"][k]
        assert len(d) == stored["n_seeds"], f"Seed count mismatch on {k}"
        assert np.max(np.abs(d - np.array(stored["seed_diffs"]))) < 1e-12, f"Diff vector mismatch on {k}"
        num, den, p = exact_tie_perm_p(d)
        assert num == stored["tie_perm_num"] and den == stored["tie_perm_den"], f"Tie-perm mismatch on {k}"
        p_map[k] = p
        rebuilt[k] = {"diffs": d.tolist(), "used_seeds": u_seeds, "num": num, "den": den, "p": p}

    holm_p = holm_adjust(p_map)
    for k in rebuilt:
        assert abs(holm_p[k] - R["primary_tests"][k]["holm_tie_perm_p_two_sided"]) < 1e-12, f"Holm mismatch on {k}"
        rebuilt[k]["holm_p"] = holm_p[k]
        rebuilt[k]["sens"] = sensitivity_suite(rebuilt[k]["diffs"], rebuilt[k]["used_seeds"])

    return [
        "PASS [primary_reconcile]: all 4 primary hypotheses (FS1-FS4) rebuilt from raw_runs and matched to results_fs.json bit-for-bit (exact tie-perm round(12) + Holm)"
    ], rebuilt


def build_report(P1: dict, R: dict, D: dict, L: dict, rebuilt: dict, alg_rows: list[dict], ext: dict, hashes: dict, shasum_raw: str) -> str:
    lines: list[str] = []
    add = lines.append

    prim_keys = [
        ("FS1", "FS1_O12_rank4_wit_ho_crossover", "Order-12 (`Dic3` vs `D6`) witnessed elem acc: `(SU2_ch4 - SO4_ch2)_Dic3 - (SU2_ch4 - SO4_ch2)_D6`"),
        ("FS2", "FS2_O16_rank4_wit_ho_crossover", "Order-16 (`Q16` vs `D8`) witnessed elem acc: `(SU2_ch4 - SO4_ch2)_Q16 - (SU2_ch4 - SO4_ch2)_D8`"),
        ("FS3", "FS3_O16_rank4_wit_sgc_crossover", "Order-16 (`Q16` vs `D8`) witnessed `sign-given-coset`: `(SU2_ch4 - SO4_ch2)_Q16 - (SU2_ch4 - SO4_ch2)_D8`"),
        ("FS4", "FS4_O16_Q16_1or_zanti_comm_SO4_vs_SU2", "Order-16 `Q16` `1-orient` z-anti `comm_rate` (within-`Q16` arm contrast, no `D8` control): `SO4_ch2 - SU2_ch4`"),
    ]
    pos_rej = [pid for pid, k, _ in prim_keys if R["primary_tests"][k]["holm_tie_perm_reject_005"] and R["primary_tests"][k]["mean_diff"] > 0]
    neg_rej = [pid for pid, k, _ in prim_keys if R["primary_tests"][k]["holm_tie_perm_reject_005"] and R["primary_tests"][k]["mean_diff"] < 0]

    if len(pos_rej) == 4 and len(neg_rej) == 0:
        verdict_title = "Preregistered criterion met (4/4 Holm). Dic_n-vs-D_{2n} crossover at orders 12 and 16."
    elif len(pos_rej) > 0 and len(neg_rej) == 0:
        verdict_title = f"Preregistered criterion partially met ({len(pos_rej)}/4 Holm: {', '.join(pos_rej)})."
    else:
        verdict_title = f"Preregistered criterion not met ({len(pos_rej)}/4 positive, {len(neg_rej)}/4 reverse)."

    # Dynamic values for Executive Summary, Promotable Claim, & Qualifications
    fs1 = R["primary_tests"]["FS1_O12_rank4_wit_ho_crossover"]
    fs2 = R["primary_tests"]["FS2_O16_rank4_wit_ho_crossover"]
    fs3 = R["primary_tests"]["FS3_O16_rank4_wit_sgc_crossover"]
    fs4 = R["primary_tests"]["FS4_O16_Q16_1or_zanti_comm_SO4_vs_SU2"]
    fs4_ph_r4 = ext["fs4_posthoc_d8_crossovers"]["rank4_FS4_Q16_vs_D8_posthoc"]
    fs4_ph_r8 = ext["fs4_posthoc_d8_crossovers"]["rank8_FS4_Q16_vs_D8_posthoc"]
    fs4_ph_wm = ext["fs4_posthoc_d8_crossovers"]["width_FS4_Q16_vs_D8_posthoc"]
    fs4_ph_min_holm = min(v["holm3_tie_perm_p_two_sided"] for v in ext["fs4_posthoc_d8_crossovers"].values())

    r8_o12 = R["secondary_tests"]["rank8_O12_wit_ho_crossover"]
    r8_o16 = R["secondary_tests"]["rank8_O16_wit_ho_crossover"]
    wm_o12 = R["secondary_tests"]["width_O12_wit_ho_crossover"]
    wm_o16 = R["secondary_tests"]["width_O16_wit_ho_crossover"]
    q16_arm_r4 = R["secondary_tests"]["arm_Q16_wit_ho_SU2ch4_vs_SO4ch2"]
    d8_arm_r4 = R["secondary_tests"]["arm_D8_wit_ho_SU2ch4_vs_SO4ch2"]
    dic3_arm_r8 = R["secondary_tests"]["arm_Dic3_wit_ho_SU2ch8_vs_SO4ch4"]
    d6_arm_r8 = R["secondary_tests"]["arm_D6_wit_ho_SU2ch8_vs_SO4ch4"]

    # Dynamic FS1-FS3 per-test sign & p summary (R4: never reuse FS1 blindly!)
    fs13_all_same = (
        fs1["n_pos"] == fs2["n_pos"] == fs3["n_pos"] == L["n_fresh_seeds"]
        and fs1["tie_perm_p_two_sided"] == fs2["tie_perm_p_two_sided"] == fs3["tie_perm_p_two_sided"]
        and fs1["holm_tie_perm_p_two_sided"] == fs2["holm_tie_perm_p_two_sided"] == fs3["holm_tie_perm_p_two_sided"]
    )
    if fs13_all_same:
        fs13_stat_str = (
            f"All three (`FS1`, `FS2`, `FS3`) are `{fs1['n_pos']}/{fs1['n_seeds']}` seeds, "
            f"exact tie-corrected permutation `p = {fmt_p(fs1['tie_perm_p_two_sided'])}` (Holm `{fmt_p(fs1['holm_tie_perm_p_two_sided'])}`)"
        )
    else:
        fs13_stat_str = (
            f"`FS1`: `{fs1['n_pos']}/{fs1['n_seeds']}` (`p={fmt_p(fs1['tie_perm_p_two_sided'])}`, Holm `{fmt_p(fs1['holm_tie_perm_p_two_sided'])}`); "
            f"`FS2`: `{fs2['n_pos']}/{fs2['n_seeds']}` (`p={fmt_p(fs2['tie_perm_p_two_sided'])}`, Holm `{fmt_p(fs2['holm_tie_perm_p_two_sided'])}`); "
            f"`FS3`: `{fs3['n_pos']}/{fs3['n_seeds']}` (`p={fmt_p(fs3['tie_perm_p_two_sided'])}`, Holm `{fmt_p(fs3['holm_tie_perm_p_two_sided'])}`)"
        )

    # Dynamic random-table leak detector check (R4)
    r12_means = [R["leak_detector_tests"]["random_12"][a]["ho_ci"]["mean"] for a in R["arms"]]
    r16_means = [R["leak_detector_tests"]["random_16"][a]["ho_ci"]["mean"] for a in R["arms"]]
    r12_min_p = min(R["leak_detector_tests"]["random_12"][a]["tie_perm_p_two_sided"] for a in R["arms"])
    r16_min_p = min(R["leak_detector_tests"]["random_16"][a]["tie_perm_p_two_sided"] for a in R["arms"])
    rand_at_chance = (r12_min_p >= 0.05 and r16_min_p >= 0.05)
    rand_claim_str = (
        f"Non-Latin random-table controls are consistent with chance (`random_12`: `{min(r12_means):.3f}–{max(r12_means):.3f}` vs `0.083`, min `p = {fmt_p(r12_min_p)}`; "
        f"`random_16`: `{min(r16_means):.3f}–{max(r16_means):.3f}` vs `0.063`, min `p = {fmt_p(r16_min_p)}`)"
        if rand_at_chance
        else f"Non-Latin random-table controls show a nominal deviation (`min p = {fmt_p(min(r12_min_p, r16_min_p))}`)"
    )

    # Dynamic timestamp delta (R4)
    t_lock_dt = datetime.datetime.strptime(L["locked_at_utc"], "%Y-%m-%dT%H:%M:%SZ")
    t_start_dt = datetime.datetime.strptime(R["started_at_utc"], "%Y-%m-%dT%H:%M:%SZ")
    lock_to_start_sec = int((t_start_dt - t_lock_dt).total_seconds())

    # Dynamic Part 1 values
    br = P1["bit_for_bit_repro_vs_d395"]
    c1_q12_su2 = P1["c1_summary"]["SU2_ch4__R_lin"]["Q8"]["12-pair"]["rev_nc"]
    c1_q12_so4_r4 = P1["c1_summary"]["SO4_ch2__R_lin"]["Q8"]["12-pair"]["rev_nc"]
    c1_q12_so4_r8 = P1["c1_summary"]["SO4_ch4__R_lin"]["Q8"]["12-pair"]["rev_nc"]
    c1_id_max = ext["c1_max_identity_diff_24rows"]
    c2_q12_su2 = P1["c2_summary"]["SU2_ch4__R_lin"]["Q8"]["12-pair"]["all_heldout"]
    c2_q8_su2 = P1["c2_summary"]["SU2_ch4__R_lin"]["Q8"]["8-pair"]["all_heldout"]
    c2_d12_su2 = P1["c2_summary"]["SU2_ch4__R_lin"]["D4"]["12-pair"]["all_heldout"]
    c2_d12_cxc = P1["c2_summary"]["SU2_ch4__R_lin"]["D4"]["12-pair"]["center_x_center"]

    c4_r = ext["c4_beta_scaling_analysis"]["R_tan"]
    c4_w = ext["c4_beta_scaling_analysis"]["W"]
    c4_u = ext["c4_beta_scaling_analysis"]["U_tan"]

    # Dynamic training & gap crossover counts (R2)
    tgg = ext["train_and_gengap_crossovers"]
    n_train_sig = sum(1 for v in tgg.values() if v["train_crossover"]["tie_perm_p_two_sided"] < 0.05)
    tgg_o12_r8 = tgg["O12_rank8_wit"]
    gap_shares = [100.0 * v["gap_share_of_ho_crossover"] for v in tgg.values()]

    # Dynamic homomorphism range across all 32 non-U1 rows
    opt_means_all = [x["opt_res_mean"] for x in ext["per_channel_homomorphism"] if x["opt_res_mean"] is not None]
    opt_min_all = min(opt_means_all)
    opt_max_all = max(opt_means_all)
    alg_by_g = {r["group"]: r for r in alg_rows}
    null_n12 = alg_by_g["Dic3"]["approx_random_opt_res_null"]
    null_n16 = alg_by_g["Q16"]["approx_random_opt_res_null"]

    # Dynamic gradcheck pass check & n_dirs & min_SO4_det (R4, R5)
    n_gc_total = len(R["gradchecks"])
    gc_n_dirs_set = {g["blocks"]["W"]["n_dirs"] for g in R["gradchecks"]}
    assert len(gc_n_dirs_set) == 1
    gc_n_dirs = next(iter(gc_n_dirs_set))
    min_gc_cos = min(min(v["cosine"] for v in g["blocks"].values()) for g in R["gradchecks"])
    max_gc_rel = max(max(v["rel_err"] for v in g["blocks"].values()) for g in R["gradchecks"])
    worst_gc = max(R["gradchecks"], key=lambda g: max(v["rel_err"] for v in g["blocks"].values()))
    min_so4_det_all = min(g["min_so4_det"] for g in R["gradchecks"] if g["min_so4_det"] is not None)
    n_gc_pass = sum(
        1 for g in R["gradchecks"]
        if min(v["cosine"] for v in g["blocks"].values()) >= GRADCHECK_COS_THRESHOLD
        and max(v["rel_err"] for v in g["blocks"].values()) <= GRADCHECK_REL_THRESHOLD
    )
    assert n_gc_pass == n_gc_total, f"Gradcheck threshold failure: {n_gc_pass}/{n_gc_total}"

    # Dynamic cap-hit per 100 sweeps (ALL 5 arms incl. U1 = 0!) & eval-residual totals (R5)
    tot_unconv_eval = sum(x["unconv_eval_episodes"] for x in ext["cap_eval_breakdown"])
    tot_episodes = sum(x["n_episodes"] for x in ext["cap_eval_breakdown"])
    cap_per100_by_arm = {}
    for arm in R["arms"]:
        f = sum(x["free_cap_hits"] for x in ext["cap_eval_breakdown"] if x["arm"] == arm)
        n = sum(x["nudge_cap_hits"] for x in ext["cap_eval_breakdown"] if x["arm"] == arm)
        t = sum(x["total_sweeps"] for x in ext["cap_eval_breakdown"] if x["arm"] == arm)
        cap_per100_by_arm[arm] = 100.0 * (f + n) / float(t)
    min_cap100_all = min(cap_per100_by_arm.values())
    max_cap100_all = max(cap_per100_by_arm.values())
    min_cap100_nonu1 = min(v for a, v in cap_per100_by_arm.items() if a != "U1_ch4")

    n_edge_16 = sum(1 for v in ext["dev_edge_flags"]["16"].values() if v["is_edge"])
    n_arms = len(R["arms"])
    all_uniq_15 = all(
        R["latin_baselines"][g][st]["unique_masks"] == R["latin_baselines"][g][st]["n_splits"]
        for g in ("Dic3", "D6", "Q16", "D8") for st in ("witnessed", "1-orient")
    )
    uniq_counts = [R["latin_baselines"][g][st]["unique_masks"] for g in ("Dic3", "D6", "Q16", "D8") for st in ("witnessed", "1-orient")]
    uniq_str = f"{min(uniq_counts)}/{L['n_fresh_seeds']}" if all_uniq_15 else f"{min(uniq_counts)}-{max(uniq_counts)}/{L['n_fresh_seeds']}"
    fs2_q16_share = 100.0 * q16_arm_r4["mean_diff"] / fs2["mean_diff"]

    def _mean_ho(g: str, st: str, arm: str) -> float:
        return float(np.mean([r["ho_acc"] for r in R["raw_runs"][g][arm] if r["split_type"] == st]))

    def _mean_tr(g: str, st: str, arm: str) -> float:
        return float(np.mean([r["train_acc"] for r in R["raw_runs"][g][arm] if r["split_type"] == st]))

    # Exact locked verdict rule string read directly from PREREG_LOCK.json (R9)
    locked_rule_verbatim = L["primary_inference"]["preregistered_verdict_rule"]

    add("# Next-Wave Physics Track C (`d400_frobenius_schur_control`): `Dic_n`-vs-`D_{2n}` Transport Crossover & `d395` `C1/C2/C4` Mechanism Audit")
    add("")
    add(
        f"> **Provenance & Scope:** All analyses study an energy-based coupled-oscillator dynamical system with couplings adapted via Equilibrium Propagation (EP) from binary reward on finite-group Cayley tables. "
        f"All numeric tables, statistics, p-values, CIs, and reconciliation diagnostics are computed programmatically by `generate_report.py` from the locked artifacts (`part1_d395_audit.json`, `dev_sweep_fs.json`, `PREREG_LOCK.json`, `results_fs.json`) and algebraic verification helpers in `fs_group_tasks.py`; fixed study-design metadata (such as split specifications, quotient labels, and cap-hit batch selection criteria) are documented alongside them. "
        f"`generate_report.py` itself is unlocked; its output is reconciled against disk in `provenance_check.log` and `audit_round2_extract.json`. `PREREG_LOCK.json` was local and self-attested (`{lock_to_start_sec}s` before fresh run start) and is externally anchored only from promotion commit time forward."
    )
    add("")

    add("## Executive Verdict & Promotable Claim")
    add("")
    add(f"**Verdict:** **{verdict_title}**")
    add("")
    add(f"*Pre-run lock verdict rule (`PREREG_LOCK.json`, preserved verbatim as the decision criterion while narrowing the scientific interpretation below):* `{locked_rule_verbatim}`")
    add("")
    add("### Promotable Claim (`project-89/Foundation`, `d400`)")
    add("")
    add(
        f"> In an energy-based coupled-oscillator dynamical system with couplings adapted via Equilibrium Propagation from binary reward on group Cayley tables, "
        f"the transport family interacts with group type. On the dicyclic groups `Dic3` and `Q16`, whose faithful 2-dim irrep is quaternionic (`FS = -1`) "
        f"and which embed faithfully in `SU(2)`, `SU(2)`-transport arms outperform `SO(4)`-transport arms by more than on their dihedral partners `D6` and `D8` "
        f"(`FS = +1`, no non-abelian `SU(2)` image at all), matched on order and central quotient. On `n = {L['n_fresh_seeds']}` fresh seeds (`{L['fresh_seeds'][0]}–{L['fresh_seeds'][-1]}`, preregistered), "
        f"the witnessed-split element-accuracy crossover is `{fs1['mean_diff']:+.2f}` at order 12 (`FS1`) and `{fs2['mean_diff']:+.2f}` at order 16 (`FS2`), "
        f"and the `sign-given-coset` crossover is `{fs3['mean_diff']:+.2f}` at order 16 (`FS3`). {fs13_stat_str}. "
        f"The crossover replicates with width-matched arm pairs (`SU2_ch4` vs `SO4_ch4`: `{wm_o12['mean_diff']:+.2f}` at order 12, `{wm_o16['mean_diff']:+.2f}` at order 16) "
        f"and torus-rank-8 pairs (`SU2_ch8` vs `SO4_ch4`: `{r8_o12['mean_diff']:+.2f}` at order 12, `{r8_o16['mean_diff']:+.2f}` at order 16). "
        f"{rand_claim_str}."
    )
    add("")
    add("### Eight Required Qualifications (Must Accompany Any Citation of `d400`)")
    add("")
    add(
        f"1. **Scope (`n = 2` pairs from one family):** The group-family evidence rests on two dicyclic-vs-dihedral pairs (`Dic3/D6`, `Q16/D8`). "
        f"Frobenius–Schur sign (`-1` vs `+1`) is perfectly confounded across these two pairs with faithful `SU(2)`-embeddability, involution count (`{alg_by_g['Dic3']['n_order2']}` vs `{alg_by_g['D6']['n_order2']}`/`{alg_by_g['D8']['n_order2']}`), intercalate count (`{alg_by_g['Dic3']['intercalates']}` vs `{alg_by_g['D6']['intercalates']}`, `{alg_by_g['Q16']['intercalates']}` vs `{alg_by_g['D8']['intercalates']}`), Sylow 2-subgroup type, and faithful real Wedderburn block (`H` vs `M_2(R)`). "
        f"Separating FS sign from `SU(2)`-embeddability requires a next-stage discriminating pair such as the order-32 extraspecial groups `2^{{1+4}}_+` vs `2^{{1+4}}_-` (neither embeds in `SU(2)`), plus `Dic5` vs `D10` for breadth within the family."
    )
    add(
        f"2. **Fitting AND completion; both arms contribute:** The training-accuracy crossover is significant in `{n_train_sig}` of `6` pairings (not significant for Order-12 rank-8: `{tgg_o12_r8['train_crossover']['mean_diff']:+.3f}`, `t95 {fmt_ci(tgg_o12_r8['train_crossover']['t95_ci'], 3)}`, `p = {fmt_p(tgg_o12_r8['train_crossover']['tie_perm_p_two_sided'])}`, signs `{tgg_o12_r8['train_crossover']['n_pos']}/{tgg_o12_r8['train_crossover']['n_neg']}/{tgg_o12_r8['train_crossover']['n_zero']}`, where both arms fit at `>= 0.93`; see §4B), and BOTH `SU(2)` and `SO(4)` contribute (`SO4_ch4` scores `{_mean_ho('Dic3','witnessed','SO4_ch4__R_lin'):.3f}` on `Dic3` vs `{_mean_ho('D6','witnessed','SO4_ch4__R_lin'):.3f}` on `D6`, and `{_mean_ho('Q16','witnessed','SO4_ch4__R_lin'):.3f}` on `Q16` vs `{_mean_ho('D8','witnessed','SO4_ch4__R_lin'):.3f}` on `D8`, and still underfits `Q16` at width `D_T2 = 16`: train `{_mean_tr('Q16','witnessed','SO4_ch4__R_lin'):.3f}` vs `{_mean_tr('D8','witnessed','SO4_ch4__R_lin'):.3f}` on `D8`)."
    )
    add(
        f"3. **No arm learned exact group homomorphisms across channels:** Channel-mean optimal-gauge anti-homomorphism residuals sit at `{opt_min_all:.3f}–{opt_max_all:.3f}` across all non-`U(1)` rows against an approximate Haar-random null of `sqrt(1 - 1/N^2) ~= {null_n12:.3f}` (`N=12`) / `{null_n16:.3f}` (`N=16`). Best single-channel residuals (`opt_gauge_rel_anti_res_min`) and most-negative single-channel traces (`center_trace_min`, computed independently across channels) are tabulated in §6 alongside channel means."
    )
    add(
        f"4. **`FS4` does NOT test Frobenius–Schur type:** `FS4` (`{fs4['mean_diff']:+.4f}`, signs `{fs4['n_pos']}/{fs4['n_neg']}/{fs4['n_zero']}`) is a within-`Q16` arm contrast with no `D8` control: `SO4_ch2`'s `z`-anti commutation rate is nearly identical on `Q16` (`{ext['fs4_by_arm']['SO4_ch2__R_lin']['Q16_1or_za_comm_mean']:.3f}`) and `D8` (`{ext['fs4_by_arm']['SO4_ch2__R_lin']['D8_1or_za_comm_mean']:.3f}`), so `FS4` is driven by `SU2_ch4`'s `Q16` accuracy (`{ext['fs4_by_arm']['SU2_ch4__R_lin']['Q16_1or_za_comm_mean']:.3f}` vs `{ext['fs4_by_arm']['SU2_ch4__R_lin']['D8_1or_za_comm_mean']:.3f}` on `D8`). "
        f"The post-hoc `Q16`-vs-`D8` crossover is positive in all three pairings (Rank-4 `{fs4_ph_r4['mean_diff']:+.3f}`, `p = {fmt_p(fs4_ph_r4['tie_perm_p_two_sided'])}`; Rank-8 `{fs4_ph_r8['mean_diff']:+.3f}`, `p = {fmt_p(fs4_ph_r8['tie_perm_p_two_sided'])}`; Width-matched `{fs4_ph_wm['mean_diff']:+.3f}`, nominal `p = {fmt_p(fs4_ph_wm['tie_perm_p_two_sided'])}`), but not significant after Holm adjustment across the three pairings (`min p_Holm = {fmt_p(fs4_ph_min_holm)}`). The group-type evidence rests on `FS1–FS3` plus the secondary replications."
    )
    add(
        f"5. **Confirmatory replication after dev, grid-edge selections, & Rank-4 comparator underfitting at `N=16`:** Dev seeds `101–105` already exhibited the full crossover (`SU2_ch4` `{D['arms']['SU2_ch4__R_lin']['12']['selected_dev5_ho_Dic3']:.3f}` vs `{D['arms']['SU2_ch4__R_lin']['12']['selected_dev5_ho_D6']:.3f}`; `SO4_ch2` `{D['arms']['SO4_ch2__R_lin']['12']['selected_dev5_ho_Dic3']:.3f}` vs `{D['arms']['SO4_ch2__R_lin']['12']['selected_dev5_ho_D6']:.3f}`), `{n_edge_16}/{n_arms}` Order-16 arms landed at a grid edge, and `SO4_ch2` underfits at `N = 16` (`train {_mean_tr('Q16','witnessed','SO4_ch2__R_lin'):.3f}/{_mean_tr('D8','witnessed','SO4_ch2__R_lin'):.3f}`, dev `ho = {D['arms']['SO4_ch2__R_lin']['16']['selected_dev5_ho']:.3f}` at lock time), making `FS2` `{fs2_q16_share:.0f}%` the `Q16` arm (`{q16_arm_r4['mean_diff']:+.3f}` vs `D8` `{d8_arm_r4['mean_diff']:+.3f}`, `p = {fmt_p(d8_arm_r4['tie_perm_p_two_sided'])}`)."
    )
    add(
        f"6. **EP gradient-check coverage & cap hits:** All `{n_gc_pass}/{n_gc_total}` checked rows met the post-hoc reporting threshold (`cos >= {GRADCHECK_COS_THRESHOLD}` and `rel_err <= {GRADCHECK_REL_THRESHOLD}`; observed `min_cos = {min_gc_cos:.5f}`, `max_rel = {max_gc_rel:.4f}`; pre-lock dev gate was `min_cos >= {D['min_gradcheck_cos_filter']}` on dev seed `101` `FS=-1` models only). Coverage is limited to seed `{L['fresh_seeds'][0]}` converged end-of-training full-batch states (`{gc_n_dirs}` random tangent directions/block), and ideal-regime checks on adapted models exist only for `Dic3` and `Q16` (not for the worst production row, `{worst_gc['arm']}` on `{worst_gc['checkpoint']}`). Across all `{tot_episodes}` fresh episodes, cap-hit rates span `{min_cap100_all:.3f}–{max_cap100_all:.3f}` cap hits per 100 sweeps across all 5 arms (`U1_ch4 = {cap_per100_by_arm['U1_ch4']:.3f}`, non-`U1` `{min_cap100_nonu1:.3f}–{max_cap100_all:.3f}`, summing free and nudge hits so a sweep hitting both counts twice; `{tot_unconv_eval}/{tot_episodes}` episodes have an unconverged evaluation residual `>= 1e-6`), and Part 1 `C4` confirms cap-hit sweeps can suffer severe gradient distortion."
    )
    add(
        f"7. **Latin-square & intercalate asymmetry (`witnessed` vs `1-orient`):** `witnessed` splits are nearly Latin-determined (`naked-single` forced fractions `{R['latin_baselines']['Dic3']['witnessed']['latin_forced_mean']:.3f}`/`{R['latin_baselines']['Q16']['witnessed']['latin_forced_mean']:.3f}` on dicyclic vs `{R['latin_baselines']['D6']['witnessed']['latin_forced_mean']:.3f}`/`{R['latin_baselines']['D8']['witnessed']['latin_forced_mean']:.3f}` on dihedral, reflecting built-in intercalate asymmetry `I*(N/2)^2`). Evidence of completion beyond Latin constraints comes only from `1-orient` (`Q16`: `SU2_ch4 = {_mean_ho('Q16','1-orient','SU2_ch4__R_lin'):.3f}`, `SU2_ch8 = {_mean_ho('Q16','1-orient','SU2_ch8__R_lin'):.3f}` vs Latin uniform `{R['latin_baselines']['Q16']['1-orient']['latin_uniform_mean']:.3f}`; `D6`: `SO4_ch4 = {_mean_ho('D6','1-orient','SO4_ch4__R_lin'):.3f}` vs `{R['latin_baselines']['D6']['1-orient']['latin_uniform_mean']:.3f}`; `Dic3`: `SU2_ch4 = {_mean_ho('Dic3','1-orient','SU2_ch4__R_lin'):.3f}` vs `{R['latin_baselines']['Dic3']['1-orient']['latin_uniform_mean']:.3f}`, marginal)."
    )
    add(
        f"8. **Part 1 (`C1`, `C2`, `C4`) is exploratory:** Part 1 replayed `{len(P1['replay_seeds'])}` `d395` seeds (`{P1['replay_seeds'][0]}–{P1['replay_seeds'][-1]}`, `{c2_q12_su2['n']}`-cell pools per stratum) and is exploratory; `d395_replay_lib.diff` and `part1_d395_audit.py` document all newly added diagnostic routines."
    )
    add("")

    add("### Summary of Width/Rank Bracketing Across All Three Arm Pairings")
    add("")
    add(
        f"Capacity and width differences **bracket** (rather than isolate) the transport-family effect across three complementary pairings — none gives `SU(2)` fewer hidden dimensions, while in the width-matched pair `SO(4)` has more parameters (`{R['param_counts']['12']['SO4_ch4__R_lin']['total_params']}/{R['param_counts']['16']['SO4_ch4__R_lin']['total_params']}` vs `{R['param_counts']['12']['SU2_ch4__R_lin']['total_params']}/{R['param_counts']['16']['SU2_ch4__R_lin']['total_params']}`) and double the Lie DOF (`24` vs `12`) and torus rank (`8` vs `4`). "
        f"Note that `D_T2 = 8` is already below `N` at order 12 as well as order 16 (yet `SO4_ch2` fits `D6` to train `{_mean_tr('D6','witnessed','SO4_ch2__R_lin'):.3f}` — `8` hidden dimensions is not a hard geometric limit for 12 or 16 argmax regions — and `SO4_ch4` still underfits `Q16` at `D_T2 = 16`, train `{_mean_tr('Q16','witnessed','SO4_ch4__R_lin'):.3f}` vs `{_mean_tr('D8','witnessed','SO4_ch4__R_lin'):.3f}` on `D8`):"
    )
    add(f"- **Rank-4 matched (`SU2_ch4` vs `SO4_ch2`):** Order 12 `FS1 = {fs1['mean_diff']:+.4f} +/- {fs1['sd_diff']:.4f}` (`{fs1['n_pos']}/{fs1['n_neg']}/{fs1['n_zero']}`, Holm `p = {fmt_p(fs1['holm_tie_perm_p_two_sided'])}`); Order 16 `FS2 = {fs2['mean_diff']:+.4f} +/- {fs2['sd_diff']:.4f}` (`{fs2['n_pos']}/{fs2['n_neg']}/{fs2['n_zero']}`, Holm `p = {fmt_p(fs2['holm_tie_perm_p_two_sided'])}`, `{fs2_q16_share:.0f}%` from `Q16` arm).")
    add(f"- **Width-matched (`SU2_ch4` vs `SO4_ch4`, identical `D_T2 = 16, W = 512`; differs in rank `4 vs 8`, Lie dim `12 vs 24`, params `800/896 vs 944/1088`):** Order 12 `{wm_o12['mean_diff']:+.4f} +/- {wm_o12['sd_diff']:.4f}` (`{wm_o12['n_pos']}/{wm_o12['n_neg']}/{wm_o12['n_zero']}`, `p = {fmt_p(wm_o12['tie_perm_p_two_sided'])}`, BH `q = {fmt_p(wm_o12['bh_fdr_q_tie_perm'])}`); Order 16 `{wm_o16['mean_diff']:+.4f} +/- {wm_o16['sd_diff']:.4f}` (`{wm_o16['n_pos']}/{wm_o16['n_neg']}/{wm_o16['n_zero']}`, `p = {fmt_p(wm_o16['tie_perm_p_two_sided'])}`, BH `q = {fmt_p(wm_o16['bh_fdr_q_tie_perm'])}`).")
    add(f"- **Rank-8 matched (`SU2_ch8` vs `SO4_ch4`; differs in width `32 vs 16`, params `1600/1792 vs 944/1088`):** Order 12 `{r8_o12['mean_diff']:+.4f} +/- {r8_o12['sd_diff']:.4f}` (`{r8_o12['n_pos']}/{r8_o12['n_neg']}/{r8_o12['n_zero']}`, `p = {fmt_p(r8_o12['tie_perm_p_two_sided'])}`, BH `q = {fmt_p(r8_o12['bh_fdr_q_tie_perm'])}` — weakest replication: `D6` arm `{d6_arm_r8['mean_diff']:+.3f}`, `p = {fmt_p(d6_arm_r8['tie_perm_p_two_sided'])}` n.s., `Dic3` arm `{dic3_arm_r8['n_pos']}/{dic3_arm_r8['n_neg']}/{dic3_arm_r8['n_zero']}` with `{dic3_arm_r8['n_zero']}` ties near ceiling); Order 16 `{r8_o16['mean_diff']:+.4f} +/- {r8_o16['sd_diff']:.4f}` (`{r8_o16['n_pos']}/{r8_o16['n_neg']}/{r8_o16['n_zero']}`, `p = {fmt_p(r8_o16['tie_perm_p_two_sided'])}`, BH `q = {fmt_p(r8_o16['bh_fdr_q_tie_perm'])}`).")
    add("")

    # =========================================================================
    # PART 1 (EXPLORATORY): d395 Mechanism Audit (C1, C2, C4)
    # =========================================================================
    add("---")
    add("")
    add(f"## PART 1 (Exploratory): `d395` Mechanism Audit (`C1`, `C2`, `C4` — Seeds `{P1['replay_seeds'][0]}–{P1['replay_seeds'][-1]}`)")
    add("")
    ds = ext["d395_replay_lib_diff_summary"]
    add(
        f"**Bit-for-Bit Replay Verification & Diff Disclosure:** `{br['exact_matches']}/{br['checked']}` replayed episodes "
        f"(`{len(P1['arms'])}` arms x `2` groups x `{len(P1['replay_seeds'])}` `d395` seeds `{P1['replay_seeds'][0]}–{P1['replay_seeds'][-1]}` x `4` splits; `{c2_q12_su2['n']}`-cell pools per stratum, exploratory) "
        f"matched `d395` `results.json` identically (`max_abs_diff = {br['max_abs_diff']:.1e}` across `ho_acc`, `train_acc`, `b_cos_rev_nc_mean`, `free_cap_hits`, `nudge_cap_hits`). "
        f"This validates the adaptation and free-relaxation paths on seeds `{P1['replay_seeds'][0]}–{P1['replay_seeds'][-1]}`. "
        f"Against `d395`'s `ep_rank_control.py`, `d395_replay_lib.diff` has `{ds['added_lines']}` added / `{ds['removed_lines']}` removed lines (`{ds['note']}`: `{', '.join(ds['new_diagnostic_symbols'])}`), and `part1_d395_audit.py` is archived alongside `d395_replay_lib.py` in the study bundle."
    )
    add("")

    add("### P1-A. `C1` Forward Transport at Inference vs Clamped-Output (`o = 0`) Identity vs Free-Relaxed State")
    add("")
    add(
        f"**Exact Mathematical Identity (Code Cross-Check, Not Independent Evidence):** With `o == 0` clamped, orthogonal `M in O(4)` (and `|U| = |R| = 1` for `U(1)`), and unit `|u_c| = 1`, starting from `(a, b) = (0, 0)` preserves the form `a_c(t) = alpha(t) u_c`, `b_c(t) = beta(t) M_c u_c` at every iteration (including momentum restart, whose dot product is identical across channels). "
        f"The relaxation dynamics follow the channel- and cell-independent scalar forces `F_alpha = (mu + g alpha^2) alpha + K1 + K2 beta` and `F_beta = (mu + g beta^2) beta + K2 alpha` (with fixed-point conditions `F_alpha = 0`, `F_beta = 0`). "
        f"Because `alpha(t)` and `beta(t)` are identical for every channel and every cell `(g, h)`, `b_{{o=0}}(g, h; t) = beta(t) M(R(h)) U(g)` cell by cell at every step, so `ff_cos == b_o0_cos` is an exact mathematical identity (maximum numerical difference `{c1_id_max:.1e}` across all `24` rows, serving purely as a cross-check of the feedforward and clamped-relaxation implementations)."
    )
    add("")
    add(
        f"**Inference-Time Finding (Scoped Strictly to Inference):** On `Q8 12-pair`, antipodality is **present in the learned forward transport at inference** (`SU2_ch4`: `ff_cos = {c1_q12_su2['ff_cos_full']:+.3f}`, linear drive `W b_{{o=0}} = {c1_q12_su2['wb_o0_cos_full']:+.3f}`, `b_free = {c1_q12_su2['b_free_cos_full']:+.3f}`, `cos(b_{{o=0}}, b_free) = {c1_q12_su2['cos_b_o0_vs_b_free']:+.3f}`), whereas rank-matched `SO4_ch2` (`ff_cos = {c1_q12_so4_r4['ff_cos_full']:+.3f}`), width-matched `SO4_ch4` (`{c1_q12_so4_r8['ff_cos_full']:+.3f}`), and `U(1)` arms are aligned. Because `(U, R)` were adapted coupled with `W` during EP dynamics, this does **not** establish causal independence from `W` during adaptation — only that the antipodal structure sits in `(U, R)` at inference time, with `W^T o` acting as a small perturbation."
    )
    add("")
    add("| Group | Stratum | Arm | Feedforward `M(R(h))U(g)` cos | Clamped `b_{o=0}` cos | Linear `W b_{o=0}` cos | Free `b_free` cos | Free `o_free` cos | `cos(b_{o=0}, b_free)` |")
    add("|---|---|---|---:|---:|---:|---:|---:|---:|")
    for grp in ("Q8", "D4"):
        for st in ("12-pair", "8-pair"):
            for arm in P1["arms"]:
                r = P1["c1_summary"][arm][grp][st]["rev_nc"]
                add(
                    f"| {grp} | {st} | `{arm}` | {fmt_num(r['ff_cos_full'], 3, True)} | {fmt_num(r['b_o0_cos_full'], 3, True)} | "
                    f"{fmt_num(r['wb_o0_cos_full'], 3, True)} | {fmt_num(r['b_free_cos_full'], 3, True)} | "
                    f"{fmt_num(r['o_free_cos_full'], 3, True)} | {fmt_num(r['cos_b_o0_vs_b_free'], 3, True)} |"
                )
    add("")

    add("### P1-B. `C2` Per-Cell Exclusion, Pure-Feedforward Readout, & Energy-Rank Analysis (`Q8` & `D4`, Exploratory)")
    add("")
    add(
        f"Free-equilibrium energy rank `0` is the lowest mouth energy (predicted label) and `7` is the highest energy. "
        f"On `Q8`, `SU2_ch4` places `z*y` at mean rank `{c2_q12_su2['free_mean_rank_z']:.2f}/7.0` (`12-pair`, `z`-partner hits `{c2_q12_su2['free_z_partner']}/{c2_q12_su2['n']}` in free and `{c2_q12_su2['wb0_z_partner']}/{c2_q12_su2['n']}` in `W b_{{o=0}}`, `P(rank_true < rank_z) = {c2_q12_su2['free_rank_true_gt_z_frac']:.3f}`). "
        f"**Q8 readout geometry:** if the transport carries the central sign (`v_{{zy}} = -v_y`), the least-squares linear readout onto orthogonal codewords is `W v_y = (c_y - c_{{zy}})/2`, which places `c_{{zy}}` at maximum energy for every cell labelled `y` regardless of whether it has a twin (testable via `cos(o, c_y - c_{{zy}})` on training cells). "
        f"Notably, inference-time feedback actually **hurts** `SU2_ch4` on `Q8`: pure feedforward `W b_{{o=0}}` beats the free equilibrium on both `12-pair` (`{c2_q12_su2['wb0_correct']}/{c2_q12_su2['n']}` vs `{c2_q12_su2['free_correct']}/{c2_q12_su2['n']}`) and `8-pair` (`{c2_q8_su2['wb0_correct']}/{c2_q8_su2['n']}` vs `{c2_q8_su2['free_correct']}/{c2_q8_su2['n']}`). "
        f"**D4 remains unexplained:** on `D4 12-pair`, `SU2_ch4` places `y_true` at mean rank `{c2_d12_su2['free_mean_rank_true']:.2f}/7.0` (`{c2_d12_su2['free_correct']}/{c2_d12_su2['n']}` correct in free and `{c2_d12_su2['wb0_correct']}/{c2_d12_su2['n']}` in `W b_{{o=0}}`; `center x center` subset rank `{c2_d12_cxc['free_mean_rank_true']:.2f}/7.0`, `{c2_d12_cxc['free_correct']}/{c2_d12_cxc['n']}` correct) alongside `rank_z = {c2_d12_su2['free_mean_rank_z']:.2f}/7.0` (`P(rank_true < rank_z) = {c2_d12_su2['free_rank_true_gt_z_frac']:.3f}`), which rules out a simple sign flip or twin-copy (either would put `rank_z ~= 0`)."
    )
    add("")
    add("| Group | Stratum | Arm | Free Correct | Free z-Partner | `W b_{o=0}` Correct | `W b_{o=0}` z-Partner | Free == `W b_{o=0}` | Mean Rank `y_true` (free) | Mean Rank `z*y` (free) | `P(rank_true < rank_z)` (free) |")
    add("|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for grp in ("Q8", "D4"):
        for st in ("12-pair", "8-pair"):
            for arm in P1["arms"]:
                c = P1["c2_summary"][arm][grp][st]["all_heldout"]
                n = c["n"]
                add(
                    f"| {grp} | {st} | `{arm}` | {c['free_correct']}/{n} | {c['free_z_partner']}/{n} | "
                    f"{c['wb0_correct']}/{n} | {c['wb0_z_partner']}/{n} | {c['free_agrees_wb0']}/{n} | "
                    f"{c['free_mean_rank_true']:.2f} | {c['free_mean_rank_z']:.2f} | {c['free_rank_true_gt_z_frac']:.3f} |"
                )
    add("")

    add("### P1-C. `C4` `SO4_ch2__R_lin` Sw600 3x2 Grid Attribution & Actual Cap-Hit Batches (Exploratory)")
    add("")
    add("#### Four Cells of a `3 (beta) x 2 (tol)` Grid on Exact `d395` `SO4_ch2` `Q8 12-pair s326 sp2 sw600` Batch (`12` directions/block)")
    add("")
    add(
        f"Protocol note: the `tol = 1e-12` cells use `IDEAL_DT = 0.08` and step cap `12000` (vs `PROD_DT = 0.10`, cap `2500` for `tol = 1e-6`). "
        f"Tightening `tol` at fixed `beta = 0.01` shifts `R_tan rel_err` from `{c4_r['err_b001_t6']:.5f}` to `{c4_r['err_b001_t12']:.5f}` (**negligible tolerance error**, slightly higher at tighter `tol`). "
        f"Reducing `beta` from `0.01` to `0.003` at fixed `tol = 1e-6` cuts error by `{c4_w['drop_ratio_0.01_to_0.003']:.1f}x` (`W`), `{c4_u['drop_ratio_0.01_to_0.003']:.1f}x` (`U_tan`), and `{c4_r['drop_ratio_0.01_to_0.003']:.1f}x` (`R_tan`) — steeper than the `{c4_r['pure_beta2_expected_ratio']:.1f}x` predicted by pure `O(beta^2)` scaling. "
        f"Decomposing the two `tol = 1e-6` points into `a beta^2 + b beta^4` (a 2-point algebraic decomposition with `0` degrees of freedom, not a statistical test) gives `{c4_r['fitted_beta4_term_at_0.01']:.4f}` in the `beta^4` term vs `{c4_r['fitted_beta2_term_at_0.01']:.4f}` in the `beta^2` term for `R_tan` at `beta = 0.01`, **consistent with beyond-asymptotic finite-`beta` bias at a soft mode** (with the `beta = 0.001` point near the finite-difference floor)."
    )
    add("")
    add("| Regime Label | `beta` | `tol` | Cap (logged) / `dt` (protocol) | `W` cos (rel_err) | `U_tan` cos (rel_err) | `R_tan` cos (rel_err) | Steps (`0/+/-`) | Max Res |")
    add("|---|---:|---:|---|---|---|---|---|---:|")
    for g in P1["c4_gradcheck_attribution"]["so4_ch2_sw600_factorial"]:
        bw, bu, brk = g["blocks"]["W"], g["blocks"]["U_tan"], g["blocks"]["R_tan"]
        mres = max(g["free_res"], g["pos_res"], g["neg_res"])
        cap_logged = g["free_steps_cap"]
        dt_proto = "0.08" if cap_logged == 12000 else "0.10"
        add(
            f"| `{g['label']}` | {g['beta']:.4g} | {g['tol']:.0e} | {cap_logged} / {dt_proto} | "
            f"{bw['cosine']:.6f} ({bw['rel_err']:.5f}) | {bu['cosine']:.6f} ({bu['rel_err']:.5f}) | "
            f"{brk['cosine']:.6f} ({brk['rel_err']:.5f}) | {g['free_steps']}/{g['pos_steps']}/{g['neg_steps']} | {mres:.2e} |"
        )
    add("")
    add("#### Actual Cap-Hit Training Batches (`SO4_ch2__R_lin`, Production vs Ideal Regime)")
    add("")
    caps_c4 = P1["c4_gradcheck_attribution"]["so4_ch2_cap_hit_batches"]
    c4_0, c4_1, c4_2 = caps_c4[0], caps_c4[1], caps_c4[2]
    c4_0p, c4_0i = c4_0["prod_gradcheck"], c4_0["ideal_gradcheck"]
    c4_1p, c4_1i = c4_1["prod_gradcheck"], c4_1["ideal_gradcheck"]
    c4_2p = c4_2["prod_gradcheck"]
    c4_0_res = max(c4_0p["free_res"], c4_0p["pos_res"], c4_0p["neg_res"])
    c4_1p_rels = [v["rel_err"] for v in c4_1p["blocks"].values()]
    c4_1i_rels = [v["rel_err"] for v in c4_1i["blocks"].values()]
    c4_1i_coss = [v["cosine"] for v in c4_1i["blocks"].values()]
    c4_2_res = max(c4_2p["free_res"], c4_2p["pos_res"], c4_2p["neg_res"])
    add(
        f"**Batch selection & replay scope disclosure (`part1_d395_audit.py`):** Three episodes were selected from all `120` `Q8 + D4` fresh episodes of `SO4_ch2__R_lin` in `d395` `results.json` (`15` seeds `326–340` x `2` groups x `4` splits): "
        f"`{c4_0['group']} s{c4_0['seed']} sp{c4_0['split_idx']}` (seed-326 nudge cap hit, inside the `326–330` bit-for-bit replay set), "
        f"`{c4_1['group']} s{c4_1['seed']} sp{c4_1['split_idx']}` (highest total cap-hit count among `Q8 12-pair` episodes in `d395`), and "
        f"`{c4_2['group']} s{c4_2['seed']} sp{c4_2['split_idx']}` (largest `max_free_res = {c4_2_res:.2e}` across all `120` `Q8 + D4` `SO4_ch2` episodes in `d395`), "
        f"capturing up to the first 3 cap-hit sweeps per episode and gradchecking the worst-residual captured sweep. "
        f"Note that `s{c4_1['seed']}` and `s{c4_2['seed']}` lie **outside** the `240/240` `326–330` automated bit-for-bit replay check in `part1_d395_audit.py` (their replays were not programmatically verified for `ho_acc` against `d395`, though their captured cap-hit residuals `{c4_1['recorded_free_res']:.2e}` and `{c4_2['recorded_free_res']:.2e}` match `d395` `results.json`). "
        f"**Findings:** (i) `{c4_0['group']} s{c4_0['seed']} sp{c4_0['split_idx']} sw{c4_0['sweep']}` (nudge cap hit, `res = {c4_0_res:.2e}`) shows **severe gradient distortion** "
        f"(`R_tan cos = {c4_0p['blocks']['R_tan']['cosine']:.3f}, rel_err = {c4_0p['blocks']['R_tan']['rel_err']:.2f}; U_tan rel_err = {c4_0p['blocks']['U_tan']['rel_err']:.2f}` — "
        f"error larger than the gradient itself, while ideal converges with `cos >= {min(v['cosine'] for v in c4_0i['blocks'].values()):.6f}, rel_err <= {max(v['rel_err'] for v in c4_0i['blocks'].values()):.4f}`); "
        f"(ii) `{c4_1['group']} s{c4_1['seed']} sp{c4_1['split_idx']} sw{c4_1['sweep']}` (free cap hit) has **`{100*min(c4_1p_rels):.1f}–{100*max(c4_1p_rels):.1f}%` production-regime error (`W cos = {c4_1p['blocks']['W']['cosine']:.3f}`)** AND retains **`{100*min(c4_1i_rels):.1f}–{100*max(c4_1i_rels):.1f}%` ideal-regime error (`cos {min(c4_1i_coss):.4f}–{max(c4_1i_coss):.4f}`)**, "
        f"pointing to a near-degenerate equilibrium or finite-difference basin jump; "
        f"(iii) `{c4_2['group']} s{c4_2['seed']} sp{c4_2['split_idx']} sw{c4_2['sweep']}` (worst free residual `{c4_2_res:.2e}`) was benign "
        f"(`prod cos >= {min(v['cosine'] for v in c4_2p['blocks'].values()):.5f}, rel_err <= {max(v['rel_err'] for v in c4_2p['blocks'].values()):.3f}`)."
    )
    add("")
    add("| Episode & Sweep | Regime | Cap Hit (`free/nudge`) | Max Res | `W` cos (rel_err) | `U_tan` cos (rel_err) | `R_tan` cos (rel_err) |")
    add("|---|---|---|---:|---|---|---|")
    for item in caps_c4:
        ep_lbl = f"`{item['group']} s{item['seed']} sp{item['split_idx']} ({item['split_type']}) sw{item['sweep']}`"
        for reg_name, g in (("prod (`beta=0.01, tol=1e-6`)", item["prod_gradcheck"]), ("ideal (`beta=0.001, tol=1e-12`)", item["ideal_gradcheck"])):
            bw, bu, brk = g["blocks"]["W"], g["blocks"]["U_tan"], g["blocks"]["R_tan"]
            mres = max(g["free_res"], g["pos_res"], g["neg_res"])
            add(
                f"| {ep_lbl} | {reg_name} | {int(g['hit_free_cap'])}/{int(g['hit_nudge_cap'])} | {mres:.2e} | "
                f"{bw['cosine']:.6f} ({bw['rel_err']:.5f}) | {bu['cosine']:.6f} ({bu['rel_err']:.5f}) | {brk['cosine']:.6f} ({brk['rel_err']:.5f}) |"
            )
    add("")

    # =========================================================================
    # PART 2: Preregistered Dic_n-vs-D_{2n} Crossover (n = 15 Fresh Seeds 341-355)
    # =========================================================================
    add("---")
    add("")
    add(f"## PART 2: Preregistered `Dic_n`-vs-`D_{{2n}}` Crossover (`n = {L['n_fresh_seeds']}` Fresh Seeds `{L['fresh_seeds'][0]}–{L['fresh_seeds'][-1]}`)")
    add("")
    add("### 1. Verified Group Algebra, Odd-Plex Parity Obstruction, Intercalate Asymmetry, & Arm Budgets")
    add("")
    add("| Group | Order `N` | FS (`2D` irrep) | Faithful `SU(2)`? | Center `Z` | Involutions `I` | Intercalates `I(N/2)^2` | Unord NC | Unord `z`-Anti | Quotient `G/Z` | `witnessed` Split (design) | `1-orient` Split (design) |")
    add("|---|---:|---:|---|---|---:|---:|---:|---:|---|---|---|")
    for ar in alg_rows:
        fs_s = f"`{ar['frobenius_schur_indicator']:+.0f}` ({'quaternionic' if ar['frobenius_schur_indicator'] < 0 else 'real'})"
        emb_s = "**YES**" if ar["faithful_su2"] else "**NO** (max image ord 2)"
        add(
            f"| `{ar['group']}` | {ar['order']} | {fs_s} | {emb_s} | `{{{ar['center'][0]}, {ar['center'][1]}}}` | "
            f"{ar['n_order2']} | {ar['intercalates']} | {ar['nc_unord']} | {ar['z_anti_unord']} | `{ar['quotient']}` | "
            f"`{ar['witnessed_spec']}` | `{ar['one_orient_spec']}` |"
        )
    add("")
    add(
        f"*Algebraic & combinatorial disclosures:* "
        f"(i) **Stronger `SU(2)` obstruction on `D6`/`D8`:** every homomorphism from `D6` or `D8` into `SU(2)` has image of order at most `2` (their quotients `D3`, `D4`, `Z2 x Z2` each contain more than one involution), so `D6` and `D8` have **no non-abelian `SU(2)` image at all** — any above-chance `SU(2)` completion on `D6`/`D8` (e.g. `SU2_ch8` `{_mean_ho('D6','witnessed','SU2_ch8__R_lin'):.3f}` on `D6`) is necessarily non-homomorphic. "
        f"(ii) **Odd-plex parity obstruction (Wanless 2002, *A generalisation of transversals for Latin squares*, Electronic J. Combinatorics 9(1), R12):** direct abelianization proof — `Dic3 / [Dic3, Dic3] ~= Z4` has element sum `3*(0+1+2+3) == 2 (mod 4)`, so in any `k`-plex where every element appears `k` times as row, column, and symbol (`symbol = row * col`), the sum constraint gives `k(2 + 2 - 2) = 2k == 0 (mod 4)`, forcing `k` to be even; whereas `D6`, `Q16`, and `D8` have abelianization `Z2 x Z2` with element sum `0`, allowing odd `k` (e.g., `k = 7` at order 16). Even `k = 4, 6` yield exact row/col/class-balanced splits on both `Dic3` and `D6` (`{uniq_str}` unique masks per stratum). "
        f"(iii) **Built-in intercalate / Latin-square asymmetry:** `2x2` Latin subsquares (intercalates) count as `I * (N/2)^2`, giving `Dic3 = {alg_by_g['Dic3']['intercalates']} vs D6 = {alg_by_g['D6']['intercalates']}` and `Q16 = {alg_by_g['Q16']['intercalates']} vs D8 = {alg_by_g['D8']['intercalates']}` — a structural property that covaries with group type and yields lower naked-single Latin forced fractions on dihedral witnessed splits (`D6 = {R['latin_baselines']['D6']['witnessed']['latin_forced_mean']:.3f}`, `D8 = {R['latin_baselines']['D8']['witnessed']['latin_forced_mean']:.3f}` vs `{R['latin_baselines']['Dic3']['witnessed']['latin_forced_mean']:.3f}`/`{R['latin_baselines']['Q16']['witnessed']['latin_forced_mean']:.3f}` on dicyclic). "
        f"(iv) **Order-12 has zero `z`-anti-commuting pairs** (`z = r^3 not in [G,G] = <r^2>`, verified `{alg_by_g['Dic3']['z_anti_unord']}` unordered pairs), separating the `Dic3/D6` crossover from `gh = z(hg)` anti-commutation."
    )
    add("")
    add("#### Arm Parameter Budgets (`N = 12` and `N = 16`, Shared `R^32` Orthonormal Codebook)")
    add("")
    add("| Arm | Transport | Channels | Torus Rank | `R(g)` Lie Dim | `D_T2` | `W` Params | Total Params (`N=12`) | Total Params (`N=16`) | `Gram_R` |")
    add("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for arm in R["arms"]:
        p12 = R["param_counts"]["12"][arm]
        p16 = R["param_counts"]["16"][arm]
        add(
            f"| `{arm}` | {p12['transport']} | {p12['n_ch']} | {p12['max_torus_rank']} | {p12['r_lie_dim_per_sym']} | "
            f"{p12['t2_real_dim']} | {p12['w_params']} | {p12['total_params']} | {p16['total_params']} | {p12['gram_R']:.1f} |"
        )
    add("")

    # Section 2: Dev Sweep & Disclosures
    add("### 2. Symmetric Dev Hyperparameter Selection & Disclosures (Dev Seeds `101–105` ONLY)")
    add("")
    add(
        f"**Dev protocol disclosures:** "
        f"(i) Selection was symmetric per order on `witnessed` mean held-out accuracy across `(Dic3 + D6)` for `N=12` and `(Q16 + D8)` for `N=16`. "
        f"(ii) **Dev already showed the full crossover** (`SU2_ch4` `{D['arms']['SU2_ch4__R_lin']['12']['selected_dev5_ho_Dic3']:.3f} vs {D['arms']['SU2_ch4__R_lin']['12']['selected_dev5_ho_D6']:.3f}` at `N=12`, `{D['arms']['SU2_ch4__R_lin']['16']['selected_dev5_ho_Q16']:.3f} vs {D['arms']['SU2_ch4__R_lin']['16']['selected_dev5_ho_D8']:.3f}` at `N=16`; `SO4_ch2` `{D['arms']['SO4_ch2__R_lin']['12']['selected_dev5_ho_Dic3']:.3f} vs {D['arms']['SO4_ch2__R_lin']['12']['selected_dev5_ho_D6']:.3f}` at `N=12`), so the fresh cohort (`341–355`) is a **confirmatory replication** of an effect already visible in dev, not a blind prediction. "
        f"(iii) **`{n_edge_16}/{n_arms}` Order-16 arms landed at a grid edge** (flagged below). "
        f"(iv) Stage-1 screening used only **2 dev seeds (`101–102`)** before expanding Top-2 to `101–105`. "
        f"(v) `neg_scale` (`0.22` at `N=12`, `0.16` at `N=16`) was scaled via `(N-1) * neg_scale ~= 2.4` to match `d395`'s `7 * 0.35 = 2.45` negative/positive reward ratio at random initialization, and `sweeps` (`700` at `N=12`, `850` at `N=16`) were set after dev-seed-101 convergence checks. "
        f"(vi) The pre-lock dev gradient-fidelity gate (`dev101 min_cos >= {D['min_gradcheck_cos_filter']}`) ran **only on the `FS = -1` group (`Dic3`, `Q16`)**, not on `D6`/`D8`."
    )
    add("")
    add("| Order | Arm | Sel Cfg | Grid Boundary | `lr_W` | `lr_op` | `wd_W` | Dev5 Mean ho | Dev5 `FS=-1` ho | Dev5 `FS=+1` ho | Dev5 train | `dev101` (`FS=-1`) min_cos (max_rel) |")
    add("|---:|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for N_s, gneg, gpos in (("12", "Dic3", "D6"), ("16", "Q16", "D8")):
        for arm in R["arms"]:
            v = D["arms"][arm][N_s]
            hp = v["selected_hp"]
            ef = ext["dev_edge_flags"][N_s][arm]
            add(
                f"| {N_s} | `{arm}` | {v['selected_cfg_idx']} | {ef['edge_desc']} | {hp['lr_W']:.2f} | {hp['lr_op']:.2f} | {hp['wd_W']:.3f} | "
                f"{v['selected_dev5_ho']:.3f} | {v[f'selected_dev5_ho_{gneg}']:.3f} | {v[f'selected_dev5_ho_{gpos}']:.3f} | "
                f"{v['selected_dev5_tr']:.3f} | {v['selected_dev101_min_cos']:.5f} ({v['selected_dev101_max_rel']:.4f}) |"
            )
    add("")

    # Section 3: Primary Holm Family (FS1-FS4) + Sensitivity + Post-hoc FS4 D8 Control
    add(f"### 3. Preregistered Primary Holm-Bonferroni Family (`FS1–FS4`, `n = {L['n_fresh_seeds']}` Fresh Seeds `{L['fresh_seeds'][0]}–{L['fresh_seeds'][-1]}`)")
    add("")
    add("| ID | Contrast | `n` | Mean +/- SD | Median [IQR] | `t95` CI | Signs (`+/-/0`) | `W` | Exact Tie-Perm `p` | Holm Tie-Perm `p` | Exact Wilcoxon `p` | Holm Wilcoxon `p` | Reject (`0.05`) |")
    add("|---|---|---:|---|---|---|---:|---:|---:|---:|---:|---:|---|")
    for pid, k, desc in prim_keys:
        t = R["primary_tests"][k]
        rej = "**YES**" if t["holm_tie_perm_reject_005"] else "no"
        add(
            f"| **{pid}** | {desc} | {t['n_seeds']} | {t['mean_diff']:+.4f} +/- {t['sd_diff']:.4f} | "
            f"{t['median_diff']:+.4f} {fmt_ci(t['iqr_diff'], 4)} | {fmt_ci(t['t95_ci'], 4)} | "
            f"{t['n_pos']}/{t['n_neg']}/{t['n_zero']} | {t['wilcoxon_W']:.1f} | "
            f"{t['tie_perm_num']}/{t['tie_perm_den']} ({fmt_p(t['tie_perm_p_two_sided'])}) | "
            f"{fmt_p(t['holm_tie_perm_p_two_sided'])} | {fmt_p(t['wilcoxon_p_two_sided'])} | "
            f"{fmt_p(t['holm_wilcoxon_p_two_sided'])} | {rej} |"
        )
    add("")
    add("#### 3B. Primary Sensitivity Suite (Sign Test, Exact Tie-Perm `round 12`, Pratt Wilcoxon, Paired-t, Leave-One-Out)")
    add("")
    add("| ID | Sign Test `p` | Exact Tie-Perm (`round 12`) | Pratt Wilcoxon `p` | Paired-`t` `p` | LOO Worst Tie-Perm `p` | LOO Worst Seed(s) |")
    add("|---|---:|---|---:|---:|---:|---|")
    for pid, k, _ in prim_keys:
        rb = rebuilt[k]
        sn = rb["sens"]
        add(
            f"| **{pid}** | {fmt_p(sn['sign_p'])} | {rb['num']}/{rb['den']} ({fmt_p(rb['p'])}) | "
            f"{fmt_p(sn['pratt_p'])} | {fmt_p(sn['paired_t_p'])} | {fmt_p(sn['loo_worst_p'])} | {sn['loo_worst_seeds']} |"
        )
    add("")

    add("#### 3C. Post-Hoc `FS4` Control Against `D8` (Why `FS4` Does NOT Test Group Type)")
    add("")
    add(
        f"`FS4` contrasts `SO4_ch2 - SU2_ch4` inside `Q16` alone without a `D8` control. `SO4_ch2`'s `1-orient` `z`-anti commutation rate is virtually identical on `Q16` (`{ext['fs4_by_arm']['SO4_ch2__R_lin']['Q16_1or_za_comm_mean']:.3f}`) and `D8` (`{ext['fs4_by_arm']['SO4_ch2__R_lin']['D8_1or_za_comm_mean']:.3f}`), so `FS4` is driven by `SU2_ch4` (`{ext['fs4_by_arm']['SU2_ch4__R_lin']['Q16_1or_za_comm_mean']:.3f}` on `Q16` vs `{ext['fs4_by_arm']['SU2_ch4__R_lin']['D8_1or_za_comm_mean']:.3f}` on `D8`, where any accurate non-commuting prediction necessarily has zero commutation with its twin). "
        f"Across all three arm pairings, the post-hoc `Q16 - D8` crossover is positive (`{fs4_ph_r4['mean_diff']:+.3f}`, `{fs4_ph_r8['mean_diff']:+.3f}`, `{fs4_ph_wm['mean_diff']:+.3f}`), nominally significant only for width-matched (`p = {fmt_p(fs4_ph_wm['tie_perm_p_two_sided'])}`), and not significant after Holm adjustment across the 3 pairings (`min p_Holm = {fmt_p(fs4_ph_min_holm)}`):"
    )
    add("")
    add("| Post-Hoc `D8`-Controlled Contrast (`1-orient` `z`-anti `comm_rate`) | `Q16` Arm Diff | `D8` Arm Diff | `Q16 - D8` Crossover Mean +/- SD | `t95` CI | Signs (`+/-/0`) | Exact Tie-Perm `p` | Holm-3 `p` | Exact Wilcoxon `p` |")
    add("|---|---:|---:|---|---|---:|---:|---:|---:|")
    for k, st in ext["fs4_posthoc_d8_crossovers"].items():
        add(
            f"| `{k}` (`{st['so4_arm']} - {st['su2_arm']}`) | {st['Q16_arm_diff_mean']:+.4f} | {st['D8_arm_diff_mean']:+.4f} | "
            f"{st['mean_diff']:+.4f} +/- {st['sd_diff']:.4f} | {fmt_ci(st['t95_ci'], 4)} | "
            f"{st['n_pos']}/{st['n_neg']}/{st['n_zero']} | {st['tie_perm_num']}/{st['tie_perm_den']} ({fmt_p(st['tie_perm_p_two_sided'])}) | "
            f"{fmt_p(st['holm3_tie_perm_p_two_sided'])} | {fmt_p(st['wilcoxon_p_two_sided'])} |"
        )
    add("")

    # Section 4: Substantive Secondary Contrasts + §4B Train-Acc & Gen-Gap Crossovers (R2, R7)
    m_sec = len(R["secondary_tests"])
    add(f"### 4. Pre-Specified Substantive Secondary Contrasts (`m = {m_sec}`, BH-FDR; Leak Detectors Split Out)")
    add("")
    add("| Contrast Key | `n` | Mean +/- SD | `t95` CI | Signs (`+/-/0`) | Exact Tie-Perm `p` | Exact Wilcoxon `p` | BH-FDR `q` |")
    add("|---|---:|---|---|---:|---:|---:|---:|")
    for k, t in R["secondary_tests"].items():
        add(
            f"| `{k}` | {t['n_seeds']} | {t['mean_diff']:+.4f} +/- {t['sd_diff']:.4f} | {fmt_ci(t['t95_ci'], 3)} | "
            f"{t['n_pos']}/{t['n_neg']}/{t['n_zero']} | {fmt_p(t['tie_perm_p_two_sided'])} | "
            f"{fmt_p(t['wilcoxon_p_two_sided'])} | {fmt_p(t['bh_fdr_q_tie_perm'])} |"
        )
    add("")

    add("#### 4B. Post-Hoc Training-Accuracy & Generalization-Gap (`train - ho`) Crossovers (Fitting vs Completion; Both Arms Contribute)")
    add("")
    add(
        f"The training-accuracy crossover is significant in **`{n_train_sig}` of `6` pairings** — it is **not** significant for `O12_rank8_wit` (`{tgg_o12_r8['train_crossover']['mean_diff']:+.4f}`, `t95 {fmt_ci(tgg_o12_r8['train_crossover']['t95_ci'], 3)}`, `p = {fmt_p(tgg_o12_r8['train_crossover']['tie_perm_p_two_sided'])}`, signs `{tgg_o12_r8['train_crossover']['n_pos']}/{tgg_o12_r8['train_crossover']['n_neg']}/{tgg_o12_r8['train_crossover']['n_zero']}`, where both `SU2_ch8` and `SO4_ch4` fit at `>= 0.93`). "
        f"**Sign convention & algebraic identity:** with `gap = train_acc - ho_acc`, `ho_crossover = train_crossover - gap_crossover` is an exact algebraic identity (not an independent test), so a **negative** gap crossover means the held-out crossover exceeds the fitting crossover; across the 6 pairings, `{min(gap_shares):.0f}%–{max(gap_shares):.0f}%` of each held-out crossover is not explained by the fitting difference. "
        f"**Both `SU(2)` and `SO(4)` contribute:** `SO4_ch4` prefers the dihedral partner within each order (`Dic3 {_mean_ho('Dic3','witnessed','SO4_ch4__R_lin'):.3f} < D6 {_mean_ho('D6','witnessed','SO4_ch4__R_lin'):.3f}`; `Q16 {_mean_ho('Q16','witnessed','SO4_ch4__R_lin'):.3f} < D8 {_mean_ho('D8','witnessed','SO4_ch4__R_lin'):.3f}`). "
        f"A candidate algebraic account for the `SO(4)` side (untested here; testable via left/right isoclinic decomposition of `SO(4)`): `Q16`'s abelianization is `Z2 x Z2` (`z in [Q16, Q16]`) and every irrep with `z -> -I` is quaternionic, so any faithful `SO(4)` channel for `Q16` must conjugate into the thin `SU(2)_L` or `SU(2)_R` subgroup, whereas `Dic3` admits an alternative faithful real 4-dim rep (`Z4` character plus 2-dim `D3` irrep) and `D6`/`D8` admit many — predicting `Q16 < Dic3` and dicyclic below dihedral within each order (it does not predict `D8 < D6` across orders)."
    )
    add("")
    add("| Pairing & Order (`witnessed`) | `SU2` Train (`FS=-1 / +1`) | `SO4` Train (`FS=-1 / +1`) | Train Crossover `[t95]` | Train Tie-Perm `p` | Gen-Gap Crossover (`train-ho`) `[t95]` | Gen-Gap Tie-Perm `p` | Gap Share of HO Xover |")
    add("|---|---:|---:|---|---:|---|---:|---:|")
    for k, entry in tgg.items():
        gneg, gpos = entry["groups"]
        a1, a2 = entry["su2_arm"], entry["so4_arm"]
        tm = entry["train_means"]
        tx = entry["train_crossover"]
        gx = entry["gengap_crossover"]
        add(
            f"| `{k}` (`{a1}` vs `{a2}`) | {tm[f'{a1}_{gneg}']:.3f} / {tm[f'{a1}_{gpos}']:.3f} | "
            f"{tm[f'{a2}_{gneg}']:.3f} / {tm[f'{a2}_{gpos}']:.3f} | "
            f"{tx['mean_diff']:+.4f} {fmt_ci(tx['t95_ci'], 3)} | {fmt_p(tx['tie_perm_p_two_sided'])} | "
            f"{gx['mean_diff']:+.4f} {fmt_ci(gx['t95_ci'], 3)} | {fmt_p(gx['tie_perm_p_two_sided'])} | "
            f"{100.0 * entry['gap_share_of_ho_crossover']:.0f}% |"
        )
    add("")

    # Section 5: Latin Baselines & Full 40-Row Decomposition
    add("### 5. Deterministic Split-Mask / Latin-Square Baselines & Full 40-Row Decomposition")
    add("")
    add("| Group | Stratum | Splits | Unique Masks | Latin Forced Mean (Naked Singles) | Latin Uniform Cand Mean |")
    add("|---|---|---:|---:|---:|---:|")
    for g in ("Dic3", "D6", "Q16", "D8"):
        for st in ("witnessed", "1-orient"):
            lb = R["latin_baselines"][g][st]
            add(f"| `{g}` | `{st}` | {lb['n_splits']} | {lb['unique_masks']} | {lb['latin_forced_mean']:.3f} | {lb['latin_uniform_mean']:.3f} |")
    add("")
    add("#### 5B. Complete 40-Row Decomposition (`5 Arms x 4 Groups x 2 Strata`, Pooled Counts & Seed-Level `t95` CIs)")
    add("")
    add("| Group | Stratum | Arm | Train | Elem Acc `[t95]` | Coset Acc `[t95]` | Pooled `sign-given-coset` | `z`-Partner Hits | NC `comm_rate` | `z`-Anti `comm_rate` (swap) | `cxc` Flips |")
    add("|---|---|---|---:|---|---|---:|---:|---:|---:|---:|")
    for g in ("Dic3", "D6", "Q16", "D8"):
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
                sgc_s = f"{ec/cc:.3f} ({ec}/{cc})" if cc > 0 else "n/a (0/0)"
                nc_cm = float(np.mean([r["rev_nc"]["comm_rate"] for r in sub]))
                if sub[0]["rev_z_anti"]["n"] > 0:
                    za_cm = float(np.mean([r["rev_z_anti"]["comm_rate"] for r in sub]))
                    za_sw = float(np.mean([r["rev_z_anti"]["swapped_rate"] for r in sub]))
                    za_s = f"{za_cm:.3f} ({za_sw:.3f})"
                else:
                    za_s = "n/a (0 za)"
                cxc_f = sum(r["cxc_z_flip"] for r in sub)
                cxc_t = sum(r["cxc_total"] for r in sub)
                add(
                    f"| `{g}` | `{st}` | `{arm}` | {tr_m:.3f} | {ho_m:.3f} {fmt_ci(ho_ci, 3)} | {ax_m:.3f} {fmt_ci(ax_ci, 3)} | "
                    f"{sgc_s} | {zh}/{tot} ({zh/tot:.3f}) | {nc_cm:.3f} | {za_s} | {cxc_f}/{cxc_t} |"
                )
    add("")

    # Section 6: Operator Representation Diagnostics & C1 (R7)
    add("### 6. Part 2 Operator Representation Diagnostics (Homomorphism Null & Per-Channel Best) & `C1` Forward Transport")
    add("")
    hom_map = {(x["group"], x["stratum"], x["arm"]): x for x in ext["per_channel_homomorphism"]}
    su2_dih_mins = [hom_map[(g, st, a)]["opt_res_min_mean"] for g in ("D6", "D8") for st in ("witnessed", "1-orient") for a in ("SU2_ch4__R_lin", "SU2_ch8__R_lin")]
    add(
        f"**Homomorphism null & per-channel structure:** Because `K = R(h) kron R(g)^T` is orthogonal, the optimal-gauge anti-homomorphism twist is closed-form `G* = mean_{{g,h}} R(h)^T R(gh) R(g)^T` with relative residual `sqrt(1 - ||G*||_F^2 / 4)`. "
        f"Haar-random operators give an approximate null residual of `sqrt(1 - 1/N^2) ~= {null_n12:.3f}` (`N=12`) and `{null_n16:.3f}` (`N=16`), while an exact twisted anti-homomorphism gives `0`. "
        f"**No arm learned an exact group homomorphism across all channels** (channel means `{opt_min_all:.3f}–{opt_max_all:.3f}`). "
        f"Per-channel minimums (`opt_min`, `ztr_min` below, averaged across `{L['n_fresh_seeds']}` seeds; **note: `opt_min` and `ztr_min` are computed independently across channels and may come from different channels**, so they do not by themselves prove a single channel achieves both simultaneously) show a clear channel-level split: "
        f"`SU(2)` on `D6`/`D8` remains **far from homomorphic** even in its best channel (`opt_min = {min(su2_dih_mins):.3f}–{max(su2_dih_mins):.3f}`; `D6` and `D8` do possess exact central `SU(2)` homomorphisms into `{{+I, -I}}`, which the adapted channels do not select, and have no non-abelian `SU(2)` image), "
        f"whereas `SU2_ch4` and `SU2_ch8` on `Q16 witnessed` reach low single-channel residuals (`opt_min = {hom_map[('Q16','witnessed','SU2_ch4__R_lin')]['opt_res_min_mean']:.3f}` / `{hom_map[('Q16','witnessed','SU2_ch8__R_lin')]['opt_res_min_mean']:.3f}`) and strongly negative minimum channel traces (`ztr_min = {hom_map[('Q16','witnessed','SU2_ch4__R_lin')]['center_trace_min_mean']:+.3f}` / `{hom_map[('Q16','witnessed','SU2_ch8__R_lin')]['center_trace_min_mean']:+.3f}`), "
        f"`Dic3 witnessed` reaches `opt_min = {hom_map[('Dic3','witnessed','SU2_ch4__R_lin')]['opt_res_min_mean']:.3f}` / `{hom_map[('Dic3','witnessed','SU2_ch8__R_lin')]['opt_res_min_mean']:.3f}` "
        f"(`ztr_min = {hom_map[('Dic3','witnessed','SU2_ch4__R_lin')]['center_trace_min_mean']:+.3f}` / `{hom_map[('Dic3','witnessed','SU2_ch8__R_lin')]['center_trace_min_mean']:+.3f}`), "
        f"and `SO4_ch4` reaches `opt_min = {hom_map[('D6','witnessed','SO4_ch4__R_lin')]['opt_res_min_mean']:.3f}` on `D6` and `{hom_map[('D8','witnessed','SO4_ch4__R_lin')]['opt_res_min_mean']:.3f}` on `D8`."
    )
    add("")
    add("| Group | Stratum | Arm | NC `ff_cos` (`== b_o0`) | NC `b_free_cos` | `z`-Anti `ff_cos` | Opt-Gauge Anti Res (Mean / Best Ch) | Center Trace `Tr(R_hat(z))/4` (Mean / Min Ch) |")
    add("|---|---|---|---:|---:|---:|---:|---:|")
    for g in ("Dic3", "D6", "Q16", "D8"):
        for st in ("witnessed", "1-orient"):
            for arm in R["arms"]:
                sub = [r for r in R["raw_runs"][g][arm] if r["split_type"] == st]
                ff_nc = float(np.mean([r["c1_antipodality"]["rev_nc"]["ff_cos"] for r in sub]))
                bf_nc = float(np.mean([r["c1_antipodality"]["rev_nc"]["b_free_cos"] for r in sub]))
                if sub[0]["c1_antipodality"]["rev_z_anti"] is not None:
                    ff_za = fmt_num(float(np.mean([r["c1_antipodality"]["rev_z_anti"]["ff_cos"] for r in sub])), 3, True)
                else:
                    ff_za = "n/a"
                hm = hom_map[(g, st, arm)]
                opt_s = f"{hm['opt_res_mean']:.3f} / {hm['opt_res_min_mean']:.3f}" if hm["opt_res_mean"] is not None else "n/a (U1)"
                ztr_s = f"{hm['center_trace_mean']:+.3f} / {hm['center_trace_min_mean']:+.3f}"
                add(f"| `{g}` | `{st}` | `{arm}` | {ff_nc:+.3f} | {bf_nc:+.3f} | {ff_za} | {opt_s} | {ztr_s} |")
    add("")

    # Section 7: Separate Leak Detectors
    add("### 7. Separately Reported Non-Latin Random-Table Leak Detectors (Pipeline Hygiene Controls)")
    add("")
    add("*Note:* These balanced random tables are **not** Latin squares; they test pipeline hygiene and absence of target leakage (not group structure vs Latin structure).")
    add("")
    add("| Leak Detector | Chance | Arm | Mean Held-Out `[t95]` | `Delta` vs Chance | Exact Tie-Perm `p` |")
    add("|---|---:|---|---:|---:|---:|")
    for rname in ("random_12", "random_16"):
        for arm in R["arms"]:
            t = R["leak_detector_tests"][rname][arm]
            ci = t["ho_ci"]
            add(
                f"| `{rname}` | {t['chance']:.4f} | `{arm}` | {ci['mean']:.4f} {fmt_ci(ci['t95_ci'], 4)} | "
                f"{t['mean_diff']:+.4f} | {fmt_p(t['tie_perm_p_two_sided'])} |"
            )
    add("")

    # Section 8: EP Gradchecks & Cap-Hit / Eval-Residual Breakdown (R4, R5)
    add("### 8. EP Gradient Fidelity & `Arm x Group x Stratum` Cap-Hit / Eval-Residual Breakdown")
    add("")
    add(
        f"**Post-Hoc Reporting Threshold & Coverage Scope:** The reporting threshold `cosine >= {GRADCHECK_COS_THRESHOLD}` and `rel_err <= {GRADCHECK_REL_THRESHOLD}` was set **post hoc** (sitting just above the observed maximum relative error `{max_gc_rel:.4f}`); the pre-lock dev gate was `min cosine >= {D['min_gradcheck_cos_filter']}` on dev seed `101` (`FS = -1` models only). "
        f"**`{n_gc_pass}/{n_gc_total}`** checked rows satisfy the post-hoc reporting threshold (`min_cos = {min_gc_cos:.5f}`, `max_rel = {max_gc_rel:.4f}`, `min_SO4_det = {min_so4_det_all:.6f}`). "
        f"Coverage is restricted to init and seed `{L['fresh_seeds'][0]}` converged end-of-training full-batch states (`{gc_n_dirs}` random tangent directions/block). "
        f"Ideal-regime checks on adapted models were run **only for `Dic3` and `Q16`**, so the worst production row (`{worst_gc['arm']}` on `{worst_gc['checkpoint']}`, `rel_err = {max_gc_rel:.4f}`) has **no ideal-regime counterpart**. Cap-hit sweeps are not gradchecked in Part 2 (see Part 1 `C4`)."
    )
    add("")
    add("| Arm | `N` | Checkpoint | Regime | `W` cos (rel_err) | `U_tan` cos (rel_err) | `R_tan` cos (rel_err) | Max Res | Post-Hoc Check |")
    add("|---|---:|---|---|---|---|---|---:|---|")
    for g in R["gradchecks"]:
        bw, bu, brk = g["blocks"]["W"], g["blocks"]["U_tan"], g["blocks"]["R_tan"]
        mres = max(g["free_res"], g["pos_res"], g["neg_res"])
        ok = (
            min(bw["cosine"], bu["cosine"], brk["cosine"]) >= GRADCHECK_COS_THRESHOLD
            and max(bw["rel_err"], bu["rel_err"], brk["rel_err"]) <= GRADCHECK_REL_THRESHOLD
        )
        add(
            f"| `{g['arm']}` | {g['n_symbols']} | `{g['checkpoint']}` | `{g['regime']}` | "
            f"{bw['cosine']:.5f} ({bw['rel_err']:.4f}) | {bu['cosine']:.5f} ({bu['rel_err']:.4f}) | "
            f"{brk['cosine']:.5f} ({brk['rel_err']:.4f}) | {mres:.1e} | {'PASS' if ok else 'FAIL'} |"
        )
    add("")

    add(f"#### 8B. Cap-Hit & Unconverged Evaluation Breakdown by `Arm x Group x Stratum` (`{tot_unconv_eval}/{tot_episodes}` Episodes with `eval_res >= 1e-6`)")
    add("")
    add(
        f"*Metric note:* `Cap Hits / 100 Sweeps` sums free and nudge cap hits (`100 * (free + nudge) / sweeps`, so a sweep hitting both caps counts twice). Across all 5 arms: "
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

    # Section 9: Provenance, Self-Attested Lock Disclosure, & External SHA-256 Digests
    add("### 9. Preregistration Lock (Self-Attested) & External `shasum -a 256` Provenance Digests")
    add("")
    add(f"- **Preregistration locked at (UTC):** `{L['locked_at_utc']}` *(local and self-attested — `{lock_to_start_sec}s` before run start, unlocked `generate_report.py`; externally anchored only from promotion commit time forward)*")
    add(f"- **Fresh cohort started (UTC):** `{R['started_at_utc']}` | **Finished (UTC):** `{R['finished_at_utc']}` (`{R['total_elapsed_sec']:.1f}s`)")
    add(f"- **Environment:** Python `{R['library_versions']['python']}`, NumPy `{R['library_versions']['numpy']}`, SciPy `{R['library_versions']['scipy']}`, Numba `{R['library_versions']['numba']}`")
    add("- **Full bundle:** `results_fs.json` (including full `raw_runs`), `d395_replay_lib.py` + `d395_replay_lib.diff`, `part1_d395_audit.py`, `part1_d395_audit.json`, `dev_sweep_fs.json`, `PREREG_LOCK.json`, `audit_round2_extract.json`, `REPORT.md`, and `provenance_check.log`.")
    add("")
    add("```text")
    add(shasum_raw)
    add("```")
    add("")
    return "\n".join(lines)


def reconcile_disk_report(text: str, R: dict, L: dict, ext: dict, hashes: dict) -> list[str]:
    logs = []
    # 1. Markdown table lint
    tbl_errs = lint_markdown_tables(text)
    assert len(tbl_errs) == 0, f"Markdown table lint errors ({len(tbl_errs)}): {tbl_errs[:5]}"
    logs.append("PASS [markdown_table_lint]: 0 errors across all tables in REPORT.md")

    # 2. Overclaim / banned phrasing guard (allows the single attributed quote of the pre-run lock rule!)
    locked_quote_line = f"`{L['primary_inference']['preregistered_verdict_rule']}`"
    assert text.count(locked_quote_line) == 1, "Expected exactly 1 attributed quote of locked verdict rule"
    text_no_quote = text.replace(locked_quote_line, "")
    banned_phrases = (
        "FROBENIUS-SCHUR HYPOTHESIS CONFIRMED",
        "Frobenius-Schur hypothesis confirmed",
        "Frobenius–Schur hypothesis confirmed",
        "zero hardcoded observed literals",
        "NOT readout feedback",
        "cleanly eliminate width confounds",
        "ZERO tolerance error",
        "100% pure O(beta^2)",
        "No AI, No Neural Networks",
        "Hall–Paige theorem",
        "Hall-Paige theorem",
        "provably infeasible by MILP",
        "strongly confirm the Frobenius",
    )
    for bp in banned_phrases:
        assert bp not in text_no_quote, f"Overclaim guard failed: found banned phrase '{bp}' outside attributed lock quote"
    logs.append(f"PASS [overclaim_guard]: 0 of {len(banned_phrases)} retired/overclaimed phrases present outside the single attributed lock quote")

    # 3. Primary FS1-FS4 rows on disk
    for pid, k in [
        ("FS1", "FS1_O12_rank4_wit_ho_crossover"),
        ("FS2", "FS2_O16_rank4_wit_ho_crossover"),
        ("FS3", "FS3_O16_rank4_wit_sgc_crossover"),
        ("FS4", "FS4_O16_Q16_1or_zanti_comm_SO4_vs_SU2"),
    ]:
        t = R["primary_tests"][k]
        assert f"{t['mean_diff']:+.4f} +/- {t['sd_diff']:.4f}" in text, f"Missing primary mean +/- SD for {pid}"
        assert f"{t['tie_perm_num']}/{t['tie_perm_den']} ({fmt_p(t['tie_perm_p_two_sided'])})" in text, f"Missing primary tie-perm p for {pid}"
    logs.append("PASS [primary_disk_reconcile]: all 4/4 primary FS1-FS4 rows verified on disk")

    # 4. R1: Exhaustive disk verification of FS4-D8 post-hoc, ALL 6 train/gen-gap values, ALL 40 per-channel rows, & ALL 50 cap/eval rows!
    for k, st in ext["fs4_posthoc_d8_crossovers"].items():
        needle = f"{st['mean_diff']:+.4f} +/- {st['sd_diff']:.4f} | {fmt_ci(st['t95_ci'], 4)} | {st['n_pos']}/{st['n_neg']}/{st['n_zero']} | {st['tie_perm_num']}/{st['tie_perm_den']} ({fmt_p(st['tie_perm_p_two_sided'])}) | {fmt_p(st['holm3_tie_perm_p_two_sided'])}"
        assert k in text and needle in text, f"Missing/mismatched post-hoc FS4 D8 row {k}"

    for k, entry in ext["train_and_gengap_crossovers"].items():
        tx, gx = entry["train_crossover"], entry["gengap_crossover"]
        t_needle = f"{tx['mean_diff']:+.4f} {fmt_ci(tx['t95_ci'], 3)} | {fmt_p(tx['tie_perm_p_two_sided'])}"
        g_needle = f"{gx['mean_diff']:+.4f} {fmt_ci(gx['t95_ci'], 3)} | {fmt_p(gx['tie_perm_p_two_sided'])}"
        assert f"`{k}`" in text and t_needle in text and g_needle in text, f"Missing/mismatched §4B row {k}"

    for hm in ext["per_channel_homomorphism"]:
        opt_s = f"{hm['opt_res_mean']:.3f} / {hm['opt_res_min_mean']:.3f}" if hm["opt_res_mean"] is not None else "n/a (U1)"
        ztr_s = f"{hm['center_trace_mean']:+.3f} / {hm['center_trace_min_mean']:+.3f}"
        pat = rf"^\|\s*`{re.escape(hm['group'])}`\s*\|\s*`{re.escape(hm['stratum'])}`\s*\|\s*`{re.escape(hm['arm'])}`\s*\|.*\|\s*{re.escape(opt_s)}\s*\|\s*{re.escape(ztr_s)}\s*\|$"
        assert re.search(pat, text, flags=re.MULTILINE), f"Missing/mismatched §6 per-channel row {hm['group']} {hm['stratum']} {hm['arm']}"

    for row in ext["cap_eval_breakdown"]:
        ev_s = fmt_eval_res(row["max_eval_res"])
        needle = (
            f"| `{row['arm']}` | `{row['group']}` | `{row['stratum']}` | {row['total_sweeps']} | "
            f"{row['free_cap_hits']} | {row['nudge_cap_hits']} | {row['cap_hits_per_100_sweeps']:.3f} | "
            f"{max(row['max_free_res'], row['max_nudge_res']):.1e} | {row['unconv_eval_episodes']}/{row['n_episodes']} | {ev_s} |"
        )
        assert needle in text, f"Missing/mismatched §8B row: {needle}"

    logs.append(
        f"PASS [round2_extract_reconcile]: verified on disk all {len(ext['fs4_posthoc_d8_crossovers'])} post-hoc FS4-D8 rows, "
        f"{len(ext['train_and_gengap_crossovers'])} train/gen-gap value rows, {len(ext['per_channel_homomorphism'])} per-channel homomorphism rows, "
        f"and {len(ext['cap_eval_breakdown'])} cap/eval rows"
    )

    # 5. Secondary rows on disk
    for k, t in R["secondary_tests"].items():
        q_s = fmt_p(t["bh_fdr_q_tie_perm"])
        pat = rf"^\|\s*`{re.escape(k)}`\s*\|.*\|\s*{re.escape(q_s)}\s*\|$"
        assert re.search(pat, text, flags=re.MULTILINE), f"Missing secondary BH row for {k}"
    logs.append(f"PASS [secondary_bh_reconcile]: all {len(R['secondary_tests'])} substantive secondary BH rows verified on disk")

    # 6. Gradchecks on disk (post-hoc threshold verified!)
    for g in R["gradchecks"]:
        bw, bu, brk = g["blocks"]["W"], g["blocks"]["U_tan"], g["blocks"]["R_tan"]
        assert min(bw["cosine"], bu["cosine"], brk["cosine"]) >= GRADCHECK_COS_THRESHOLD
        assert max(bw["rel_err"], bu["rel_err"], brk["rel_err"]) <= GRADCHECK_REL_THRESHOLD
        needle = f"{bw['cosine']:.5f} ({bw['rel_err']:.4f}) | {bu['cosine']:.5f} ({bu['rel_err']:.4f}) | {brk['cosine']:.5f} ({brk['rel_err']:.4f})"
        assert needle in text, f"Missing gradcheck row for {g['arm']} N={g['n_symbols']} {g['checkpoint']} {g['regime']}"
    logs.append(f"PASS [gradcheck_reconcile]: all {len(R['gradchecks'])} gradcheck rows verified against post-hoc threshold (cos>={GRADCHECK_COS_THRESHOLD}, rel<={GRADCHECK_REL_THRESHOLD})")

    # 7. SHA-256 digests on disk
    for fn, digest in hashes.items():
        assert digest in text, f"Missing SHA-256 digest for {fn}"
    logs.append(f"PASS [sha256_reconcile]: all {len(hashes)} external shasum -a 256 digests present in REPORT.md")
    return logs


def main() -> None:
    if os.path.exists(PROV_LOG_PATH):
        os.remove(PROV_LOG_PATH)

    P1 = json.load(open(PART1_PATH))
    L = json.load(open(LOCK_PATH))
    D = json.load(open(DEV_PATH))
    R = json.load(open(RES_PATH))

    alg_rows = compute_group_algebra_metadata()
    ext = extract_round2_diagnostics(R, D, P1)

    extract_payload = {
        "schema_version": "d400_audit_round2_extract_v2",
        "gradcheck_reporting_thresholds_posthoc": {"min_cosine": GRADCHECK_COS_THRESHOLD, "max_rel_err": GRADCHECK_REL_THRESHOLD},
        "group_algebra_verified": alg_rows,
        **ext,
    }
    tmp_ext = EXTRACT_PATH + ".tmp"
    with open(tmp_ext, "w") as f:
        json.dump(extract_payload, f, indent=2)
    os.replace(tmp_ext, EXTRACT_PATH)

    files_to_hash = [
        "d395_replay_lib.py",
        "d395_replay_lib.diff",
        "part1_d395_audit.py",
        "part1_d395_audit.json",
        "fs_group_tasks.py",
        "ep_fs_engine.py",
        "dev_sweep_fs.py",
        "run_fs_falsifier.py",
        "dev_sweep_fs.json",
        "PREREG_LOCK.json",
        "results_fs.json",
        "audit_round2_extract.json",
        "generate_report.py",
    ]
    hashes, shasum_raw = run_shasum_table(files_to_hash)

    for fn, expected in L["code_and_dev_sha256"].items():
        assert hashes[fn] == expected, f"LOCK MISMATCH on {fn}: expected {expected}, got {hashes[fn]}"
        assert R["prereg_lock"]["code_and_dev_sha256"][fn] == expected, f"results_fs.prereg_lock mismatch on {fn}"
    # R1: assert full timestamp chain locked <= started <= finished!
    assert R["started_at_utc"] >= L["locked_at_utc"], "Fresh run started before PREREG_LOCK timestamp!"
    assert R["finished_at_utc"] >= R["started_at_utc"], "Fresh run finished before it started!"

    prov_logs = [
        f"PASS [lock_verification]: all {len(L['code_and_dev_sha256'])} locked code/dev files match PREREG_LOCK.json and results_fs.json bit-for-bit via external shasum -a 256",
        f"PASS [timestamp_order]: asserted locked_at_utc ({L['locked_at_utc']}) <= started_at_utc ({R['started_at_utc']}) <= finished_at_utc ({R['finished_at_utc']})",
        f"PASS [part1_bit_repro]: d395 replay exact_matches = {P1['bit_for_bit_repro_vs_d395']['exact_matches']}/{P1['bit_for_bit_repro_vs_d395']['checked']} (max_abs_diff = {P1['bit_for_bit_repro_vs_d395']['max_abs_diff']:.1e})",
    ]
    rec_logs, rebuilt = reconcile_primary_from_raw(R)
    prov_logs.extend(rec_logs)

    report_md = build_report(P1, R, D, L, rebuilt, alg_rows, ext, hashes, shasum_raw)
    tmp_path = REPORT_PATH + ".tmp"
    with open(tmp_path, "w") as f:
        f.write(report_md)
    os.replace(tmp_path, REPORT_PATH)

    disk_text = open(REPORT_PATH).read()
    prov_logs.extend(reconcile_disk_report(disk_text, R, L, ext, hashes))
    report_sha = sha256_file(REPORT_PATH)
    extract_sha = sha256_file(EXTRACT_PATH)
    prov_logs.append(f"PASS [extract_disk_hash]: audit_round2_extract.json sha256 = {extract_sha} ({os.path.getsize(EXTRACT_PATH)} bytes)")
    prov_logs.append(f"PASS [report_disk_hash]: REPORT.md sha256 = {report_sha} ({len(disk_text)} chars)")
    prov_logs.append("ALL CHECKS PASSED (EXIT=0)")

    with open(PROV_LOG_PATH, "w") as f:
        f.write("\n".join(prov_logs) + "\n")
    for line in prov_logs:
        print(line, flush=True)


if __name__ == "__main__":
    main()
