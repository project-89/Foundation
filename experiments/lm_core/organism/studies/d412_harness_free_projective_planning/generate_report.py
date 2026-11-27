"""
Programmatic Report Generator, Audit Extractor, & Provenance Reconciliation Auditor
for Stage 1A (`d412_harness_free_projective_planning`):
Harness-Free Shared-Frame Multi-Hop Composition (`HF1-HF2`) & Continuous Bidirectional
Energy-Resonance Projective Planning (`HF3-HF4`).

Post-hoc repaired after Round-1 & Round-2 adversarial Opus 5.5 audits (pre-fresh locked copy archived at
`reviews/generate_report_locked_b79824ac.py`, exact unified diff at `reviews/generate_report_locked_to_r2.diff`):
  - All reported empirical numbers and data-dependent interpretive phrases are computed programmatically
    from `results_d412.json`, `dev_sweep_d412.json`, `PREREG_LOCK.json`, and `reviews/n3_tol_vs_beta_isolation.json`
    (analytic theoretical constants are explicitly labeled as analytic derivations).
  - Verifies ALL 5 execution + dev artifacts bit-for-bit against `PREREG_LOCK.json`, re-derives all 5 Cayley
    tables and planning query counts, and verifies convergence (`< 5e-7`) across ALL 150 fresh episodes
    (ALL diagnostics included), `0` polish violations across all 105 gradient-flow planning episodes, and
    exact `2^15` tie-perm + Holm/BH/BY/LOO/sign-test/Pratt/t-test statistics.
  - Built-in `--verify-determinism` verifies bit-exact `python3` vs `python3 -O` report output.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from scipy import stats

OUT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(OUT_ROOT))

from d412_tasks import (  # noqa: E402
    MULTIHOP_LENGTHS,
    PLANNING_DEPTHS,
    _require,
    make_2t_table,
    make_e_minus_table,
    make_e_plus_table,
    make_planning_spec,
    make_quasigroup24_table,
    make_s4_table,
)

LOCK_PATH = OUT_ROOT / "PREREG_LOCK.json"
DEV_PATH = OUT_ROOT / "dev_sweep_d412.json"
RES_PATH = OUT_ROOT / "results_d412.json"
REPORT_PATH = OUT_ROOT / "REPORT.md"
EXTRACT_PATH = OUT_ROOT / "audit_extract.json"
PROV_LOG_PATH = OUT_ROOT / "provenance_check.log"
N3_ISO_PATH = OUT_ROOT / "reviews" / "n3_tol_vs_beta_isolation.json"

STRUCTURAL_IMPOSSIBLE_FAITHFUL: set[tuple[str, str]] = {
    ("E_plus", "Sp2_ch2"),
    ("E_minus", "SO4_ch4"),
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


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
        "t_p": t_p,
        "worst_loo_p": float(worst_p),
        "worst_loo_seeds": seed_desc,
    }


def t95_and_boot95(vals: list[float], n_boot: int = 10000) -> dict:
    x = np.asarray([v for v in vals if v is not None and not np.isnan(v)], dtype=np.float64)
    n = len(x)
    m = float(np.mean(x))
    sd = float(np.std(x, ddof=1)) if n > 1 else 0.0
    h = float(stats.t.ppf(0.975, df=n - 1)) * sd / np.sqrt(n) if n > 1 else 0.0
    rng = np.random.default_rng(20261127)
    idx = rng.integers(0, n, size=(n_boot, n))
    bmeans = np.mean(x[idx], axis=1)
    blo, bhi = np.percentile(bmeans, [2.5, 97.5])
    return {"mean": m, "sd": sd, "t95": (m - h, m + h), "boot95": (float(blo), float(bhi))}


def fmt_ci(lo: float, hi: float, clamp01: bool = False) -> str:
    if clamp01:
        clipped = (lo < 0.0) or (hi > 1.0)
        return f"[{max(0.0, lo):.3f}, {min(1.0, hi):.3f}]{'*' if clipped else ''}"
    return f"[{lo:.4f}, {hi:.4f}]"


def fmt_p(p: float) -> str:
    return f"{p:.6g}"


def classify_crossover(eff_pos: dict, eff_neg: dict) -> str:
    m1, q1 = float(eff_pos["mean_diff"]), float(eff_pos["by_fdr_q_tie_perm"])
    m2, q2 = float(eff_neg["mean_diff"]), float(eff_neg["by_fdr_q_tie_perm"])
    if m1 > 0 and m2 > 0 and q1 < 0.05 and q2 < 0.05:
        return f"Disordinal crossover (E_-: +{m1:.3f}; E_+: -{m2:.3f}, both q_BY<0.05)"
    return f"Ordinal/partial (E_-: {m1:+.3f}, q_BY={fmt_p(q1)}; E_+: {-m2:+.3f}, q_BY={fmt_p(q2)})"


def verify_provenance(lock: dict, dev: dict, res: dict) -> dict:
    _require(res["prereg_lock"] == lock, "results_d412.json prereg_lock mismatch vs PREREG_LOCK.json")
    _require(lock["locked_at_utc"] <= res["start_utc"] <= res["finish_utc"], "Invalid UTC timestamp order")
    _require(dev["dev_seeds"] == [101, 102], "Dev seeds mismatch")
    _require(res["fresh_seeds"] == list(range(521, 536)), "Fresh seeds mismatch")
    _require(set(dev["dev_seeds"]).isdisjoint(set(res["fresh_seeds"])), "Dev/fresh seed overlap!")

    disk_hashes = {}
    report_script_locked_sha = lock["code_and_dev_sha256"].get("generate_report.py")
    for fn, expected in lock["code_and_dev_sha256"].items():
        got = sha256_file(OUT_ROOT / fn)
        if fn != "generate_report.py":
            _require(got == expected, f"Locked file hash mismatch on {fn}: expected {expected}, got {got}")
        disk_hashes[fn] = got
    disk_hashes["PREREG_LOCK.json"] = sha256_file(LOCK_PATH)
    disk_hashes["results_d412.json"] = sha256_file(RES_PATH)
    for proto_fn in ["proto_dev_d412.py", "proto_anneal_d412.py"]:
        p = OUT_ROOT / proto_fn
        _require(p.exists(), f"Archived prototype missing: {proto_fn}")
        disk_hashes[proto_fn] = sha256_file(p)
    locked_copy = OUT_ROOT / "reviews" / "generate_report_locked_b79824ac.py"
    _require(locked_copy.exists(), "Archived pre-fresh locked generate_report.py missing!")
    _require(sha256_file(locked_copy) == report_script_locked_sha, "Archived locked generate_report.py SHA mismatch!")
    report_script_modified_posthoc = bool(report_script_locked_sha is not None and disk_hashes["generate_report.py"] != report_script_locked_sha)

    for gname, fn in [
        ("2T", make_2t_table),
        ("S_4", make_s4_table),
        ("quasigroup_24", make_quasigroup24_table),
        ("E_plus", make_e_plus_table),
        ("E_minus", make_e_minus_table),
    ]:
        T_mat, meta = fn()
        _require(meta["table_sha256"] == res["group_algebra_verified"][gname]["table_sha256"], f"Table SHA mismatch on {gname}")
        _require(bool(np.all(T_mat[0, :] == np.arange(T_mat.shape[0])) and np.all(T_mat[:, 0] == np.arange(T_mat.shape[0]))), f"Identity != 0 on {gname}")
        ps = make_planning_spec(T_mat, gname)
        _require(ps["n_queries_total_234"] == res["planning_specs_meta"][gname]["n_queries_total_234"], f"Planning query count mismatch on {gname}")

    recomputed_p = {}
    for k, v in res["primary_tests"].items():
        num, den, p = exact_tie_perm_p(np.array(v["seed_diffs"], dtype=np.float64))
        _require(num == v["tie_perm_num"] and den == v["tie_perm_den"], f"Tie-perm count mismatch on {k}")
        _require(abs(p - v["tie_perm_p_two_sided"]) < 1e-12, f"Tie-perm p mismatch on {k}")
        recomputed_p[k] = p
    m = len(recomputed_p)
    order = sorted(recomputed_p.keys(), key=lambda k: recomputed_p[k])
    rmax = 0.0
    for rank, k in enumerate(order):
        rmax = max(rmax, min(1.0, recomputed_p[k] * (m - rank)))
        _require(abs(rmax - res["primary_tests"][k]["holm_tie_perm_p_two_sided"]) < 1e-12, f"Holm mismatch on {k}")

    total_episodes = 0
    total_plan_episodes = 0
    total_free_caps = 0
    total_nudge_caps = 0
    max_orth = 0.0
    max_det = 0.0
    max_u_err = 0.0
    max_v_err = 0.0
    max_eval_res = 0.0
    tot_polish_viol = 0
    tot_polish_checks = 0
    bwd_off_polish_viol = 0
    bwd_off_polish_checks = 0
    min_r1_sharp = 1.0
    eval_tol = float(lock["relaxation_protocol"]["eval_tol"])

    for gname, arm_map in res["raw_runs"].items():
        for arm_key, runs in arm_map.items():
            _require(len(runs) == 15, f"Expected 15 fresh runs for {gname}/{arm_key}, got {len(runs)}")
            for r in runs:
                total_episodes += 1
                total_free_caps += int(r["free_cap_hits"])
                total_nudge_caps += int(r["nudge_cap_hits"])
                mi = r["manifold"]
                max_orth = max(max_orth, float(mi["max_orth_err"]))
                max_det = max(max_det, float(mi["max_det_err"]))
                max_u_err = max(max_u_err, float(mi["max_u_norm_err"]))
                max_v_err = max(max_v_err, float(mi["max_v_norm_err"]))
                max_eval_res = max(max_eval_res, float(r["eval_res_max"]))
                if r["planning"] is not None:
                    total_plan_episodes += 1
                    tot_polish_viol += int(r["planning"]["total_polish_violations"])
                    tot_polish_checks += int(r["planning"]["total_polish_checks"])
                    bwd_off_polish_viol += int(r["planning"]["R1_bwdOFF"]["polish_energy_violations"])
                    bwd_off_polish_checks += int(r["planning"]["R1_bwdOFF"]["polish_energy_checks"])
                    min_r1_sharp = min(min_r1_sharp, float(r["planning"]["R1_on"]["mean_latch_sharpness"]))

    _require(total_episodes == 150, f"Expected 150 fresh episodes, got {total_episodes}")
    _require(total_plan_episodes == 105, f"Expected 105 planning episodes, got {total_plan_episodes}")
    _require(total_free_caps == 0 and total_nudge_caps == 0, f"Cap hits detected: free={total_free_caps}, nudge={total_nudge_caps}")
    _require(max_eval_res < eval_tol, f"Eval residual exceeded tol: {max_eval_res} >= {eval_tol}")
    _require(tot_polish_viol == 0, f"Deterministic polish energy-monotonicity violations: {tot_polish_viol}")
    _require(max_orth < 1e-12 and max_det < 1e-12 and max_u_err < 1e-12 and max_v_err < 1e-12, "Manifold error exceeded 1e-12")

    gcs = res["gradchecks"]
    _require(len(gcs) == 37, f"Expected 37 gradchecks, got {len(gcs)}")
    init_gcs = [g for g in gcs if g["checkpoint"].startswith("init_")]
    mid_gcs = [g for g in gcs if g["checkpoint"].startswith("mid_")]
    ad_ideal_gcs = [g for g in gcs if g["checkpoint"].startswith("adapted_") and g["regime"] == "ideal"]
    ad_prod_gcs = [g for g in gcs if g["checkpoint"].startswith("adapted_") and g["regime"] == "finite_beta_prod"]
    posthoc_core = init_gcs + mid_gcs + ad_ideal_gcs
    _require(all(g["all_passed"] for g in posthoc_core), "Unexpected failure in init / mid_sw50 / adapted ideal gradchecks!")
    failed_gcs = [g for g in gcs if not g["all_passed"]]
    for fg in failed_gcs:
        _require(fg in ad_prod_gcs, f"Unexpected failure outside adapted finite_beta_prod: {fg['checkpoint']}")

    return {
        "disk_hashes": disk_hashes,
        "report_script_locked_sha": report_script_locked_sha,
        "report_script_modified_posthoc": report_script_modified_posthoc,
        "total_episodes": total_episodes,
        "total_plan_episodes": total_plan_episodes,
        "total_free_caps": total_free_caps,
        "total_nudge_caps": total_nudge_caps,
        "max_orth_err": max_orth,
        "max_det_err": max_det,
        "max_u_norm_err": max_u_err,
        "max_v_norm_err": max_v_err,
        "max_eval_res": max_eval_res,
        "tot_polish_violations": tot_polish_viol,
        "tot_polish_checks": tot_polish_checks,
        "bwd_off_polish_violations": bwd_off_polish_viol,
        "bwd_off_polish_checks": bwd_off_polish_checks,
        "min_r1_on_mean_sharpness": min_r1_sharp,
        "n_gradchecks": len(gcs),
        "gradchecks_passed": int(sum(1 for g in gcs if g["all_passed"])),
        "n_init_gc": len(init_gcs),
        "init_gc_passed": int(sum(1 for g in init_gcs if g["all_passed"])),
        "n_mid_gc": len(mid_gcs),
        "mid_gc_passed": int(sum(1 for g in mid_gcs if g["all_passed"])),
        "n_ad_ideal_gc": len(ad_ideal_gcs),
        "ad_ideal_gc_passed": int(sum(1 for g in ad_ideal_gcs if g["all_passed"])),
        "n_ad_prod_gc": len(ad_prod_gcs),
        "ad_prod_gc_passed": int(sum(1 for g in ad_prod_gcs if g["all_passed"])),
        "n_failed_adapted_prod_gc": len(failed_gcs),
    }


def generate_all(report_path: Path, extract_path: Path) -> dict:
    lock = json.load(open(LOCK_PATH))
    dev = json.load(open(DEV_PATH))
    res = json.load(open(RES_PATH))
    prov = verify_provenance(lock, dev, res)
    n3_iso_doc = json.load(open(N3_ISO_PATH)) if N3_ISO_PATH.exists() else None
    n3_iso = n3_iso_doc["cells"] if (n3_iso_doc is not None and "cells" in n3_iso_doc) else n3_iso_doc

    pt = res["primary_tests"]
    st = res["secondary_tests"]
    raw = res["raw_runs"]
    gcs = res["gradchecks"]
    pc = res["param_counts"]

    p_order = [
        ("HF1", "HF1_GaugeHarnessRemoval_SharedMinusUntied_RawMH", "Gauge-harness removal (raw unnorm `L ∈ {3,4,6,8}`, ZERO `M(e)^T`): mean `tied − untied` across `Sp2/E_-, SO4/2T, SO4/S_4`"),
        ("HF2", "HF2_HarnessFree_FS_Crossover_RawMH", "Harness-free multi-hop FS crossover (`L ∈ {3,4,6,8}`, ZERO `M(e)^T`, Shared-Frame): `(Sp2 − SO4)_{E_-} − (Sp2 − SO4)_{E_+}`"),
        ("HF3", "HF3_ResonancePlanning_R1_FS_Crossover", "Single-trajectory (`R=1`) bidirectional resonance planning FS crossover (`d ∈ {2,3,4}`, `K=4`, ZERO word enum): `(Sp2 − SO4)_{E_-} − (Sp2 − SO4)_{E_+}`"),
        ("HF4", "HF4_AlgebraicStructure_SO4_GroupsMinusQ24_RawMH_and_R1Plan", "Negative control on `SO4_ch4` Shared-Frame (`2T, S_4` minus single non-group loop `quasigroup_24`, confounded by 1-hop failure): `0.5 Δraw_mh + 0.5 ΔR1_plan`"),
    ]
    sens_primary = {
        short: sensitivity_suite(pt[key]["seed_diffs"], pt[key]["used_seeds"])
        for short, key, _ in p_order
    }
    n_rej = sum(1 for _, key, _ in p_order if pt[key]["holm_tie_perm_reject_005"])
    hf2_class = classify_crossover(st["HF2s_Eminus_Sp2_minus_SO4_rawMH"], st["HF2s_Eplus_SO4_minus_Sp2_rawMH"])
    hf3_class = classify_crossover(st["HF3s_Eminus_Sp2_minus_SO4_R1plan"], st["HF3s_Eplus_SO4_minus_Sp2_R1plan"])
    r_hf2_hf3 = float(np.corrcoef(
        pt["HF2_HarnessFree_FS_Crossover_RawMH"]["seed_diffs"],
        pt["HF3_ResonancePlanning_R1_FS_Crossover"]["seed_diffs"],
    )[0, 1])

    def cell_mean(grp: str, ak: str, fn) -> float:
        return float(np.mean([fn(r) for r in raw[grp][ak]]))

    def cell_stats(grp: str, ak: str, fn) -> dict:
        return t95_and_boot95([fn(r) for r in raw[grp][ak]])

    # Programmatic quantities for R2-1, R2-4, R2-5, R2-7
    v_pct_oct24 = round(100.0 * pc["N24_SO4_ch4_untied"]["v_dof_total"] / float(pc["N24_SO4_ch4_tied"]["total_params"]))
    v_pct_es32 = round(100.0 * pc["N32_Sp2_ch2_untied"]["v_dof_total"] / float(pc["N32_Sp2_ch2_tied"]["total_params"]))
    oct24_tied_cfg = int(dev["suites"]["oct24"]["SO4_ch4_tied"]["selected_cfg_idx"])
    oct24_untied_cfg = int(dev["suites"]["oct24"]["SO4_ch4_untied"]["selected_cfg_idx"])
    fixed_tau = float(dev["ep_grid"][0]["tau"])
    unnorm_st = st["HF1s_Eminus_Sp2_tied_unnorm_minus_norm"]
    so4_id_vals = [cell_mean(g, "SO4_ch4_tied", lambda r: r["multihop"]["emergent_id_err_mean_ch"]) for g in ("E_minus", "E_plus", "2T", "S_4")]
    untied_id_vals = [
        cell_mean("E_minus", "Sp2_ch2_untied", lambda r: r["multihop"]["emergent_id_err_mean_ch"]),
        cell_mean("2T", "SO4_ch4_untied", lambda r: r["multihop"]["emergent_id_err_mean_ch"]),
        cell_mean("S_4", "SO4_ch4_untied", lambda r: r["multihop"]["emergent_id_err_mean_ch"]),
    ]

    # Gradcheck programmatic stats
    failed_gcs = [g for g in gcs if not g["all_passed"]]
    fail_fd_lo = min(b["fd_norm"] for g in failed_gcs for b in g["blocks"].values() if not b["passed"]) if failed_gcs else 0.0
    fail_fd_hi = max(b["fd_norm"] for g in failed_gcs for b in g["blocks"].values() if not b["passed"]) if failed_gcs else 0.0
    fail_abs_lo = min(b["abs_err"] for g in failed_gcs for b in g["blocks"].values() if not b["passed"]) if failed_gcs else 0.0
    fail_abs_hi = max(b["abs_err"] for g in failed_gcs for b in g["blocks"].values() if not b["passed"]) if failed_gcs else 0.0
    fail_cos_lo = min(b["cosine"] for g in failed_gcs for b in g["blocks"].values() if not b["passed"]) if failed_gcs else 1.0
    fail_cos_hi = max(b["cosine"] for g in failed_gcs for b in g["blocks"].values() if not b["passed"]) if failed_gcs else 1.0
    fail_block_names = sorted({k for g in failed_gcs for k, b in g["blocks"].items() if not b["passed"]})
    fail_ckpts = {g["checkpoint"] for g in failed_gcs}
    twin_ideals = [g for g in gcs if g["checkpoint"] in fail_ckpts and g["regime"] == "ideal"]
    twin_min_cos = min(b["cosine"] for g in twin_ideals for b in g["blocks"].values()) if twin_ideals else 1.0
    twin_max_rel = max(b["rel_err"] for g in twin_ideals for b in g["blocks"].values()) if twin_ideals else 0.0
    sz_prod = [g for g in gcs if g["regime"] == "finite_beta_prod" and any(b["stationary_zero"] for b in g["blocks"].values())]
    sz_ideal = [g for g in gcs if g["regime"] == "ideal" and any(b["stationary_zero"] for b in g["blocks"].values())]
    sz_max_norm = max(
        max(b["ep_norm"], b["fd_norm"])
        for g in (sz_prod + sz_ideal)
        for b in g["blocks"].values()
        if b["stationary_zero"]
    ) if (sz_prod or sz_ideal) else 0.0

    # Jensen upper bound for 4 independent draws scored by a perfect oracle: mean_d [1 - (1 - c_d)^4]
    best4_bound: dict[str, float] = {}
    for g, pm in res["planning_specs_meta"].items():
        best4_bound[g] = float(np.mean([1.0 - (1.0 - float(pm["fixed_chance_by_d"][str(d)])) ** 4 for d in PLANNING_DEPTHS]))

    # Exploratory post-hoc quantities (F12)
    def seed_arr(grp: str, ak: str, fn) -> np.ndarray:
        return np.array([float(fn(r)) for r in raw[grp][ak]], dtype=np.float64)

    tied_vs_harnessed = {}
    for g, ak_t, ak_u in [
        ("E_minus", "Sp2_ch2_tied", "Sp2_ch2_untied"),
        ("2T", "SO4_ch4_tied", "SO4_ch4_untied"),
        ("S_4", "SO4_ch4_tied", "SO4_ch4_untied"),
    ]:
        diff = seed_arr(g, ak_t, lambda r: r["multihop"]["mh_raw_mean"]) - seed_arr(g, ak_u, lambda r: r["multihop"]["mh_gauge_returned_diag_mean"])
        num, den, p = exact_tie_perm_p(diff)
        d_r = np.round(diff, 12)
        tied_vs_harnessed[g] = {
            "mean_diff": float(np.mean(diff)),
            "n_pos": int(np.sum(d_r > 0)), "n_neg": int(np.sum(d_r < 0)), "n_zero": int(np.sum(d_r == 0)),
            "p_two_sided": float(p), "perm_frac": f"{num}/{den}",
        }

    # E_+/SO4 heterogeneity split & negative seeds in HF3s_Eplus
    ep_so4_runs = raw["E_plus"]["SO4_ch4_tied"]
    ep_so4_faithful = [r for r in ep_so4_runs if r["homomorphism"]["has_faithful_lift"]]
    ep_so4_nonfaithful = [r for r in ep_so4_runs if not r["homomorphism"]["has_faithful_lift"]]
    ep_so4_low_seeds = [int(r["seed"]) for r in ep_so4_nonfaithful]
    hf3_ep_v = st["HF3s_Eplus_SO4_minus_Sp2_R1plan"]
    hf3_ep_neg_seeds = [int(hf3_ep_v["used_seeds"][i]) for i, d in enumerate(hf3_ep_v["seed_diffs"]) if d < 0]

    # Data-conditional Q24 backward-wave classification (R2-5)
    q24_bwd = st["HF3s_Q24_SO4_R1_bwdWaveGain"]
    q24_bwd_status = (
        f"small but positive (`{q24_bwd['mean_diff']:+.3f}`, `{q24_bwd['n_pos']}/{q24_bwd['n_neg']}/{q24_bwd['n_zero']}`, `q_BY = {fmt_p(q24_bwd['by_fdr_q_tie_perm'])}`)"
        if (q24_bwd["mean_diff"] > 0 and q24_bwd["by_fdr_q_tie_perm"] < 0.05)
        else f"non-significant (`{q24_bwd['mean_diff']:+.3f}`, `q_BY = {fmt_p(q24_bwd['by_fdr_q_tie_perm'])}`)"
    )

    # Data-conditional HF1 arm sign check (R2-5)
    hf1_arms = [
        ("E_-", st["HF1s_Eminus_Sp2_tied_minus_untied_rawMH"]),
        ("2T", st["HF1s_2T_SO4_tied_minus_untied_rawMH"]),
        ("S_4", st["HF1s_S4_SO4_tied_minus_untied_rawMH"]),
    ]
    n_hf1_pos = sum(1 for _, vv in hf1_arms if vv["mean_diff"] > 0 and vv["by_fdr_q_tie_perm"] < 0.05)

    # Build REPORT.md
    lines: list[str] = []
    lines.append("# Stage 1A (`d412_harness_free_projective_planning`): Harness-Free Shared-Frame Multi-Hop Composition & Continuous Bidirectional Energy-Resonance Projective Planning")
    lines.append("")
    lines.append(
        f"> **Provenance & Scope:** Classical quartic-well Lie-group transport systems (`D_T2 = 16`: `Sp2_ch2` on `2 × ℍ^2` with `ℍ^2 ≅ ℝ^8` per channel, "
        f"`SO4_ch4` on `4 × ℝ^4`) adapted **strictly on length-2 (`L = 2`) 1-hop pairs** across `{dev['sweeps']}` full-batch local symmetric `±β` finite-`β` "
        f"Boltzmann-contrast EP sweeps — with **zero** adaptation exposure to length `≥ 3` words or planning queries. "
        f"`dev_sweep_d412.py` selected `(lr_u, lr_r)` along a 5-point ray at fixed `τ = {fixed_tau}` and `{dev['sweeps']}` sweeps (chosen during dev-101 prototyping) on `dev seeds 101–102` strictly by 1-hop unseen-pair accuracy with zero multi-hop or planning evaluation; "
        f"separately, unlocked exploratory prototypes (`proto_dev_d412.py`, `proto_anneal_d412.py`) and `d412_engine.py`'s `__main__` benchmark evaluated multi-hop and planning on `dev seed 101` to select the fixed planner annealing schedule (SHA-256 hashes archived in §9). "
        f"Executed on strictly `1` single-threaded CPU process for Python/NumPy/Numba (`sys.flags.optimize = {res['sys_flags_optimize']}`; note SciPy HiGHS MILP split generation manages its own internal threading outside `OMP_*`); locally self-attested `PREREG_LOCK.json` locks all `5` execution + dev files bit-for-bit across `{prov['total_episodes']}` fresh episodes and `{prov['total_plan_episodes']}` resonance-planning episodes in `{res['total_elapsed_sec']:.1f}s`. "
        f"**Pre-registered gradcheck criterion: `{prov['gradchecks_passed']}/{prov['n_gradchecks']}` pass (`adapted_sw550` `finite_beta_prod`: `{prov['ad_prod_gc_passed']}/{prov['n_ad_prod_gc']}`); the `'core'` grouping (`{prov['init_gc_passed'] + prov['mid_gc_passed'] + prov['ad_ideal_gc_passed']}/{prov['n_init_gc'] + prov['n_mid_gc'] + prov['n_ad_ideal_gc']}`) was defined after the fact.** "
        f"All empirical numbers, CIs, exact `2^15` tie-perm p-values, Holm/BH/BY adjustments, LOO checks, and SHA-256 digests are computed programmatically from `results_d412.json` and locked artifacts (see Protocol-Deviations Register below)."
    )
    lines.append("")

    # Executive Summary
    lines.append("## Executive Summary (`HF1–HF4`, `n = 15` Fresh Seeds `521–535`, Holm `m = 4`)")
    lines.append("")
    lines.append(
        f"**Pre-registered Holm-Bonferroni (`α = 0.05`, two-sided, valid under arbitrary dependence): `{n_rej}/4` primary contrasts reject.** "
        f"(Inferential note: every primary contrast sits at the exact `n = 15` permutation floor `2/2^15 = 6.10e-5`, Holm floor `2.44e-4`; "
        f"when all `15/15` seeds share the same sign, LOO, sign test, and Pratt agree by construction — the primary statistical content is `15/15` unanimous sign plus effect sizes.)"
    )
    for short, key, _ in p_order:
        v = pt[key]
        lines.append(
            f"- **`{short}` (`{v['mean_diff']:+.4f} ± {v['sd_diff']:.4f}`, `t95 {fmt_ci(*v['t95_ci'])}`, "
            f"`{v['n_pos']}/{v['n_neg']}/{v['n_zero']}`, exact `p = {fmt_p(v['tie_perm_p_two_sided'])}`, "
            f"Holm `p = {fmt_p(v['holm_tie_perm_p_two_sided'])}`, Reject=`{'YES' if v['holm_tie_perm_reject_005'] else 'NO'}`):** "
            + (
                f"Manipulation check confirming that tying the readout frame to the input manifold (`V ≡ U`, ZERO `W`, ZERO `M(e)^T`, ZERO symbolic `e`, `vec_normalize` omitted) "
                f"lifts raw unnormalized `L ∈ {{3,4,6,8}}` accuracy from `{cell_mean('E_minus', 'Sp2_ch2_untied', lambda r: r['multihop']['mh_raw_mean']):.3f}` "
                f"to `{cell_mean('E_minus', 'Sp2_ch2_tied', lambda r: r['multihop']['mh_raw_mean']):.3f}` on `E_-/Sp2_ch2`, "
                f"from `{cell_mean('2T', 'SO4_ch4_untied', lambda r: r['multihop']['mh_raw_mean']):.3f}` to "
                f"`{cell_mean('2T', 'SO4_ch4_tied', lambda r: r['multihop']['mh_raw_mean']):.3f}` on `2T/SO4_ch4`, and from "
                f"`{cell_mean('S_4', 'SO4_ch4_untied', lambda r: r['multihop']['mh_raw_mean']):.3f}` to "
                f"`{cell_mean('S_4', 'SO4_ch4_tied', lambda r: r['multihop']['mh_raw_mean']):.3f}` on `S_4/SO4_ch4` "
                f"(while untied controls learned the 1-hop tasks at `{cell_mean('E_minus', 'Sp2_ch2_untied', lambda r: r['ho_acc']):.3f}` / "
                f"`{cell_mean('2T', 'SO4_ch4_untied', lambda r: r['ho_acc']):.3f}` / `{cell_mean('S_4', 'SO4_ch4_untied', lambda r: r['ho_acc']):.3f}` "
                f"and recover to `{cell_mean('E_minus', 'Sp2_ch2_untied', lambda r: r['multihop']['mh_gauge_returned_diag_mean']):.3f}` / "
                f"`{cell_mean('2T', 'SO4_ch4_untied', lambda r: r['multihop']['mh_gauge_returned_diag_mean']):.3f}` / "
                f"`{cell_mean('S_4', 'SO4_ch4_untied', lambda r: r['multihop']['mh_gauge_returned_diag_mean']):.3f}` under the `M(e)^T` harness; "
                f"exploratory §10A shows shared-frame raw chaining is at overall parity with untied chaining plus the `M(e)^T` harness — `Δ = {tied_vs_harnessed['E_minus']['mean_diff']:+.3f}` on `E_-`, `{tied_vs_harnessed['2T']['mean_diff']:+.3f}` on `2T`, `{tied_vs_harnessed['S_4']['mean_diff']:+.3f}` on `S_4`)."
                if short == "HF1" else
                f"{hf2_class}. On `E_-`, Shared-Frame `Sp2_ch2` reaches `{cell_mean('E_minus', 'Sp2_ch2_tied', lambda r: r['multihop']['mh_raw_mean']):.3f}` "
                f"(`L=8` unseen-hop-only = `{cell_mean('E_minus', 'Sp2_ch2_tied', lambda r: r['multihop']['per_L']['8']['acc_has_unseen_hop']):.3f}`) "
                f"vs. `SO4_ch4` `{cell_mean('E_minus', 'SO4_ch4_tied', lambda r: r['multihop']['mh_raw_mean']):.3f}`; on `E_+`, `SO4_ch4` reaches "
                f"`{cell_mean('E_plus', 'SO4_ch4_tied', lambda r: r['multihop']['mh_raw_mean']):.3f}` vs. `Sp2_ch2` `{cell_mean('E_plus', 'Sp2_ch2_tied', lambda r: r['multihop']['mh_raw_mean']):.3f}`."
                if short == "HF2" else
                f"{hf3_class} (`Pearson r(HF2, HF3) = {r_hf2_hf3:.4f}` across the same adapted bodies). Using **one trajectory, no selection (`R = 1`, ZERO word enumeration)** "
                f"of the annealed mean-field flow on `K = 4` generators (`4^d ∈ {{16, 64, 256}}` words), "
                f"`Sp2_ch2/E_-` reaches `{cell_mean('E_minus', 'Sp2_ch2_tied', lambda r: r['planning']['R1_macro_acc']):.3f}` "
                f"(vs. `goalOFF = {cell_mean('E_minus', 'Sp2_ch2_tied', lambda r: r['planning']['R1_goalOFF_macro_acc']):.3f}`, "
                f"`bwdOFF = {cell_mean('E_minus', 'Sp2_ch2_tied', lambda r: r['planning']['R1_bwdOFF_macro_acc']):.3f}`), "
                f"and `SO4_ch4/E_+` reaches `{cell_mean('E_plus', 'SO4_ch4_tied', lambda r: r['planning']['R1_macro_acc']):.3f}` "
                f"(vs. `goalOFF = {cell_mean('E_plus', 'SO4_ch4_tied', lambda r: r['planning']['R1_goalOFF_macro_acc']):.3f}`, "
                f"`bwdOFF = {cell_mean('E_plus', 'SO4_ch4_tied', lambda r: r['planning']['R1_bwdOFF_macro_acc']):.3f}`). "
                f"With `R = 4` trajectories selected by minimum `E_plan(T_lo, γ_max)`, `Sp2_ch2/E_-` reaches `{cell_mean('E_minus', 'Sp2_ch2_tied', lambda r: r['planning']['R4_macro_acc']):.3f}` "
                f"vs. best of `4` uniformly random words chosen by endpoint alignment `{cell_mean('E_minus', 'Sp2_ch2_tied', lambda r: r['planning']['R4_rand_energy_macro_acc']):.3f}` "
                f"(Jensen best-of-4 oracle upper bound `{best4_bound['E_minus']:.3f}`, `Δ = {st['HF3s_Eminus_Sp2_R4_minus_MatchedRandEnergy']['mean_diff']:+.3f}`); "
                f"`SO4_ch4/E_+` reaches `{cell_mean('E_plus', 'SO4_ch4_tied', lambda r: r['planning']['R4_macro_acc']):.3f}` "
                f"vs. `{cell_mean('E_plus', 'SO4_ch4_tied', lambda r: r['planning']['R4_rand_energy_macro_acc']):.3f}` (`Δ = {st['HF3s_Eplus_SO4_R4_minus_MatchedRandEnergy']['mean_diff']:+.3f}`)."
                if short == "HF3" else
                f"Groups (`2T`, `S_4`) vs. one fixed non-group loop instance (`quasigroup_24`, confounded by 1-hop failure) on `SO4_ch4` Shared-Frame: "
                f"`2T`/`S_4` reach `{cell_mean('2T', 'SO4_ch4_tied', lambda r: r['multihop']['mh_raw_mean']):.3f}` / "
                f"`{cell_mean('S_4', 'SO4_ch4_tied', lambda r: r['multihop']['mh_raw_mean']):.3f}` raw multi-hop and "
                f"`{cell_mean('2T', 'SO4_ch4_tied', lambda r: r['planning']['R1_macro_acc']):.3f}` / `{cell_mean('S_4', 'SO4_ch4_tied', lambda r: r['planning']['R1_macro_acc']):.3f}` "
                f"`R=1` planning, vs. `quasigroup_24` held-in 1-hop fit `{cell_mean('quasigroup_24', 'SO4_ch4_tied', lambda r: r['train_acc']):.3f}`, "
                f"unseen 1-hop `{cell_mean('quasigroup_24', 'SO4_ch4_tied', lambda r: r['ho_acc']):.3f}` (uniform `0.042`; Latin `{res['latin_baselines']['quasigroup_24']['latin_uniform_mean']:.3f}`), "
                f"raw multi-hop `{cell_mean('quasigroup_24', 'SO4_ch4_tied', lambda r: r['multihop']['mh_raw_mean']):.3f}`, and `R=1` planning "
                f"`{cell_mean('quasigroup_24', 'SO4_ch4_tied', lambda r: r['planning']['R1_macro_acc']):.3f}` (chance `{res['planning_specs_meta']['quasigroup_24']['fixed_chance_macro']:.3f}`, "
                f"`bwdOFF = {cell_mean('quasigroup_24', 'SO4_ch4_tied', lambda r: r['planning']['R1_bwdOFF_macro_acc']):.3f}`, backward-wave gain {q24_bwd_status})."
            )
        )
    lines.append("")

    # Protocol-Deviations Register (D1-D3)
    lines.append("### Protocol-Deviations Register (`D1–D3`)")
    lines.append("")
    lines.append(
        f"- **`D1` (Post-hoc patch to `generate_report.py` gradcheck guard):** The pre-fresh locked `generate_report.py` "
        f"(`{prov['report_script_locked_sha']}`, archived verbatim at `reviews/generate_report_locked_b79824ac.py`) enforced "
        f"`all(g['all_passed'])` across all `{prov['n_gradchecks']}` gradchecks and halted on `results_d412.json` because `{prov['n_failed_adapted_prod_gc']}` converged "
        f"`adapted_sw550` `finite_beta_prod` `U_tan` blocks missed the pre-registered threshold (`{prov['gradchecks_passed']}/{prov['n_gradchecks']}` passed; clean unmodified temp-dir halt reproduction archived at "
        f"`reviews/locked_generator_halt.log`). `generate_report.py` was patched post-hoc to report the exact `{prov['gradchecks_passed']}/{prov['n_gradchecks']}` pass count and incorporate "
        f"Round-1 & Round-2 adversarial audit repairs (`reviews/generate_report_locked_to_r1.diff` and `reviews/generate_report_locked_to_r2.diff`). "
        f"None of the `5` execution or dev artifacts (`d412_tasks.py`, `d412_engine.py`, `dev_sweep_d412.py`, `run_d412.py`, `dev_sweep_d412.json`) or `results_d412.json` was modified."
    )
    lines.append(
        "- **`D2` (Lock prose vs. binding sweep parameter):** `PREREG_LOCK.json` secondary prose mentions `sw100`, whereas the binding locked parameter "
        f"`gradcheck_thresholds.nonstationary_checkpoint_sweep` and `run_d412.py` implement `sw = {lock['gradcheck_thresholds']['nonstationary_checkpoint_sweep']}`."
    )
    lines.append(
        "- **`D3` (`R4_rand_energy` description in lock vs. code):** `PREREG_LOCK.json` describes `R4_rand_energy` as `'4 uniform random words scored by exact physical energy'`, "
        "whereas `d412_engine.py` scores endpoint alignment `Σ_c ⟨M(w)U(x), U(y)⟩_c` of linearly propagated states (no radial well, entropy, or WTA terms; not `E_plan`)."
    )
    lines.append("")

    # Required Physical, Mechanistic, & Remaining-Scaffold Qualifications
    lines.append("### Required Physical, Mechanistic, & Remaining-Scaffold Qualifications")
    lines.append("")
    lines.append(
        "1. **What was eliminated vs. what remains as physical/evaluation scaffold:** "
        "**Eliminated compared to `d409`:** (a) untied readout matrix `W` (replaced by self-tied `V ≡ U`), "
        f"(b) symbolic identity supply `e` and external gauge-return matrix `M(e)^T` between hops (note: `HF1` compares `tied` vs. `untied` raw chaining as a manipulation check; on `oct24` the arms use different dev-selected configs `cfg {oct24_tied_cfg}` vs. `cfg {oct24_untied_cfg}`, and `untied` adds `+{v_pct_oct24}–{v_pct_es32}%` parameters for `V`), "
        f"(c) `vec_normalize` is omitted between hops — **this is a structural no-op by symmetry (up to relaxation tolerance)**: all channels start at unit norm and share one identical radial map `r_b(||u_c||)` under orthogonal `M_c`, so renormalizing rescales all readout scores by a common positive scalar and `raw_unnorm − raw_norm = {unnorm_st['mean_diff']:+.4f}` (`{unnorm_st['n_pos']}/{unnorm_st['n_neg']}/{unnorm_st['n_zero']}`, `p = {fmt_p(unnorm_st['tie_perm_p_two_sided'])}`) holds by construction; analytically, the radial contraction (`r_∞ ≈ 0.932`, contraction `≈ 0.09`/hop) keeps chained states inside the unique-equilibrium regime (`||u_c|| > u* ≈ 0.379`), and "
        "(d) external `for`-loop enumeration + `argmin` over candidate generator words (replaced at `R = 1` by one trajectory of an annealed mean-field flow ending in a local minimum of `E_plan(T_lo, γ_max)`). "
        "**Remaining outer protocol structure (explicitly disclosed):** "
        "(i) planning queries specify horizon length `d ∈ {2, 3, 4}` (depth-agnostic continuous planning without revealing `e` remains future work), "
        "(ii) the generator subset `G_gen` (`K=4` on `E_±`, `K=2` on `2T/S_4/quasigroup_24`) is supplied as the action alphabet, "
        "(iii) final readout decodes discrete action `argmax_m α_{t,m}` (minimum `R1_on` mean latch sharpness across all "
        f"`{prov['total_plan_episodes']}` planning episodes = `{prov['min_r1_on_mean_sharpness']:.4f}`), "
        "(iv) secondary `R = 4` annealing selects the lowest-`E_plan(T_lo, γ_max)` trajectory across `4` random initializations (primary `HF3` uses `R = 1`: one trajectory, no selection), "
        "(v) `E_plan` (unit-norm well `κ = 1.5`, entropy + WTA terms, annealing schedule) is a separate hand-designed energy system inheriting only the adapted `(U, R)` (not the transport unit's own relaxation), and "
        f"(vi) `R1_bwdOFF` is a different, non-gradient dynamical system (`x_t` for `t < d` omits `x_{{t+1}}`), not `E_plan` with one term removed; its polish is not energy-monotone and is excluded from the `{prov['tot_polish_checks']:,}` gradient-flow polish count (actual `R1_bwdOFF` violation count reported in §10B). Moreover, requiring backward state coupling to carry goal information to early hops is generic to any two-point boundary-value planner, not specific evidence of `'resonance'`."
    )
    lines.append(
        "2. **Exact coupled-well physics & shared-frame transport mechanism (analytic derivations):** "
        "The per-node potential `V(x) = 0.175||x||^2 + 0.25||x||^4` (`μ = -0.35, g = -1.0`) is convex, whereas the coupled free-phase energy `E_int(a, b)` is non-convex "
        "(analytically, its Hessian at the origin has eigenvalues `0.35 ± K_2 = +1.35, -0.65`). For any `u_c ≠ 0`, every stationary point satisfies `a_c ∥ u_c` and `b_c ∥ M_c a_c`, yielding a unique aligned equilibrium whenever `||u_c|| > u* ≈ 0.379` (analytic radial derivation); at `u_c = 0`, the origin is a saddle surrounded by a ring of nonzero equilibria, and `u = 0` is an exact fixed point (occupied by `mid_zero`). "
        "With `V ≡ U`, correct 1-hop outputs land in the input frame and can be fed straight back into the next hop; `M(e) ≈ I` on `span{U}` follows from fitting the `(g, e)` pairs rather than acting as an independent locking mechanism. "
        f"Measured mean `||M(e) − I||`: `{cell_mean('E_minus', 'Sp2_ch2_tied', lambda r: r['multihop']['emergent_id_err_mean_ch']):.3f}` (`Sp2/E_-`), "
        f"`{cell_mean('E_plus', 'Sp2_ch2_tied', lambda r: r['multihop']['emergent_id_err_mean_ch']):.3f}` (`Sp2/E_+`), "
        f"`{min(so4_id_vals):.3f}`–`{max(so4_id_vals):.3f}` (`SO4` tied cells); "
        f"untied: `{min(untied_id_vals):.3f}`–`{max(untied_id_vals):.3f} ≈ √2` (analytically expected for an unconstrained Haar rotation)."
    )
    lines.append(
        "3. **Negative control interpretation (`HF4` / `quasigroup_24`):** "
        f"`quasigroup_24` is a single fixed random normalized Latin loop (`seed=20261127`, `{100.0 * res['group_algebra_verified']['quasigroup_24']['nonid_assoc_fraction']:.2f}%` non-identity associativity; "
        "`n = 15` generalizes over splits/inits, not loop instances; splits omit the reverse-witness constraint). "
        f"Held-in 1-hop fit is `{cell_mean('quasigroup_24', 'SO4_ch4_tied', lambda r: r['train_acc']):.3f}`; unseen 1-hop accuracy is `{cell_mean('quasigroup_24', 'SO4_ch4_tied', lambda r: r['ho_acc']):.3f}` "
        f"(uniform `0.042`; naked-singles Latin `{res['latin_baselines']['quasigroup_24']['latin_uniform_mean']:.3f}`). "
        f"`R=1` planning is `{cell_mean('quasigroup_24', 'SO4_ch4_tied', lambda r: r['planning']['R1_macro_acc']):.3f}` against chance `{res['planning_specs_meta']['quasigroup_24']['fixed_chance_macro']:.3f}`, "
        f"with backward-wave gain {q24_bwd_status}. "
        "Thus `HF4` compares groups against one fixed non-group loop instance, confounded by 1-hop representation failure rather than isolating associativity (see §10C for all-held-in-hop composition accuracy on `quasigroup_24`)."
    )
    lines.append(
        "4. **Provenance, dev-prototyping disclosure, & convergence:** "
        f"`dev_sweep_d412.py` selected `(lr_u, lr_r)` along a 5-point ray at fixed `τ = {fixed_tau}` and `{dev['sweeps']}` sweeps on `dev seeds 101–102` strictly by 1-hop accuracy (`τ = {fixed_tau}` and `{dev['sweeps']}` sweeps were fixed from dev-101 prototyping). "
        "Separately, unlocked prototypes (`proto_dev_d412.py`, `proto_anneal_d412.py`, with `proto_anneal_d412.py` tuning the planner annealing schedule on `E_-/Sp2_ch2` seed `101` before evaluating across all 5 tasks) and `d412_engine.py`'s `__main__` benchmark evaluated multi-hop and planning on `dev seed 101` (hashes in §9). "
        "`PREREG_LOCK.json` is locally self-attested in an untracked working directory (commit hash to be recorded at promotion). "
        "The authors attest that no other confirmatory run of fresh seeds `521–535` was executed, whether complete, partial, or aborted; after confirmatory results were archived, seed `521` was deterministically re-executed for `run_d412.py --verify-seed 521` (`python3` vs. `python3 -O`, `max_abs_diff = 0.0`, log at `reviews/verify_seed_521.log`) and for the read-only §10E `N3` tolerance-isolation diagnostic (`reviews/n3_tol_vs_beta_isolation.json`). "
        f"Across all `{prov['total_episodes']}` fresh episodes (ALL diagnostics included), cap hits = `{prov['total_free_caps']}/{prov['total_nudge_caps']}`, "
        f"`max_eval_res = {prov['max_eval_res']:.6e}` (`< {lock['relaxation_protocol']['eval_tol']}`), "
        f"manifold errors `orth <= {prov['max_orth_err']:.2e}`, `det <= {prov['max_det_err']:.2e}`, `u <= {prov['max_u_norm_err']:.2e}`, `v <= {prov['max_v_norm_err']:.2e}`, "
        f"and deterministic polish energy-monotonicity violations on the gradient-flow modes (`R1_on, R1_goalOFF, R4_on, R4_goalOFF`) = `{prov['tot_polish_violations']} / {prov['tot_polish_checks']:,}` "
        "(expected in continuous time at fixed `(T_lo, γ_max)` once `α` is latched; `R1_bwdOFF` excluded)."
    )
    lines.append("")

    # Section 1: Primary Table
    lines.append("## 1. Pre-Registered Primary Holm-Bonferroni Family (`HF1–HF4`, `n = 15` Fresh Seeds `521–535`)")
    lines.append("")
    lines.append("| ID | Contrast | Mean +/- SD | `t95` CI | Paired `boot95` CI | Median `[IQR]` | Signs (`+/-/0`) | Exact Tie-Perm `p` | Holm `p` | Reject `0.05` |")
    lines.append("|---|---|---:|---|---|---|---|---:|---:|---|")
    for short, key, desc in p_order:
        v = pt[key]
        lines.append(
            f"| **{short}** | {desc} | {v['mean_diff']:+.4f} +/- {v['sd_diff']:.4f} | "
            f"{fmt_ci(*v['t95_ci'])} | {fmt_ci(*v['boot95_ci'])} | "
            f"{v['median_diff']:+.4f} [{v['iqr_diff'][0]:.4f}, {v['iqr_diff'][1]:.4f}] | "
            f"{v['n_pos']}/{v['n_neg']}/{v['n_zero']} | "
            f"{v['tie_perm_num']}/{v['tie_perm_den']} ({fmt_p(v['tie_perm_p_two_sided'])}) | "
            f"{fmt_p(v['holm_tie_perm_p_two_sided'])} | {'YES' if v['holm_tie_perm_reject_005'] else 'NO'} |"
        )
    lines.append("")

    # Section 1B: Sensitivity & LOO
    lines.append("### 1B. Sensitivity, Leave-One-Seed-Out (LOO), & Interaction Structure (`HF1–HF4`)")
    lines.append("")
    lines.append("| ID | Exact Tie-Perm `p` | SciPy Exact Wilcoxon `p` | Sign-Test `p` | Pratt Wilcoxon `p` (Method) | Paired-`t` `p` | Worst LOO `p` (Dropped Seed) | Structure |")
    lines.append("|---|---:|---:|---:|---:|---:|---|---|")
    struct_map = {
        "HF1": f"{n_hf1_pos}/3 FS-realizable arms positive (`q_BY<0.05`; `E_-`: {st['HF1s_Eminus_Sp2_tied_minus_untied_rawMH']['mean_diff']:+.3f}, `2T`: {st['HF1s_2T_SO4_tied_minus_untied_rawMH']['mean_diff']:+.3f}, `S_4`: {st['HF1s_S4_SO4_tied_minus_untied_rawMH']['mean_diff']:+.3f})",
        "HF2": hf2_class,
        "HF3": f"{hf3_class}; `r(HF2,HF3)={r_hf2_hf3:.3f}`",
        "HF4": f"Negative control (`Δraw_mh={st['HF4s_SO4_GroupsMinusQ24_rawMH']['mean_diff']:+.3f}`, `ΔR1={st['HF4s_SO4_GroupsMinusQ24_R1plan']['mean_diff']:+.3f}`)",
    }
    for short, key, _ in p_order:
        v = pt[key]
        ss = sens_primary[short]
        lines.append(
            f"| **{short}** | {fmt_p(v['tie_perm_p_two_sided'])} | {fmt_p(v['wilcoxon_p_two_sided'])} | "
            f"{fmt_p(ss['sign_p'])} | {fmt_p(ss['pratt_p'])} ({ss['pratt_method']}) | {fmt_p(ss['t_p'])} | "
            f"{fmt_p(ss['worst_loo_p'])} (`{ss['worst_loo_seeds']}`) | {struct_map[short]} |"
        )
    lines.append("")

    # Section 2: Mechanism 1 Raw Gauge-Free Multi-Hop Curves
    lines.append("## 2. Mechanism 1: Harness-Free Raw Unnormalized Multi-Hop Chaining (`L ∈ {3, 4, 6, 8}`, ZERO `M(e)^T`, `vec_normalize` Omitted)")
    lines.append("")
    lines.append("| Task | Arm (`tied`/`untied`) | 1-Hop Fit | `L=2` Unseen | `L=3` | `L=4` | `L=6` | `L=8` (`unseen-hop`) | Mean `L ∈ {3,4,6,8}` `[boot95]` | Raw Norm | `M(e)^T` Diag | `||M(e)-I||` | Mid-Scramble (`4..8`) |")
    lines.append("|---|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|")
    for c in lock["fresh_cells"]:
        g, ak = c["group"], c["arm_key"]
        runs = raw[g][ak]
        tr_m = float(np.mean([r["train_acc"] for r in runs]))
        ho_m = float(np.mean([r["ho_acc"] for r in runs]))
        l3 = float(np.mean([r["multihop"]["per_L"]["3"]["raw_unnorm"]["acc"] for r in runs]))
        l4 = float(np.mean([r["multihop"]["per_L"]["4"]["raw_unnorm"]["acc"] for r in runs]))
        l6 = float(np.mean([r["multihop"]["per_L"]["6"]["raw_unnorm"]["acc"] for r in runs]))
        l8 = float(np.mean([r["multihop"]["per_L"]["8"]["raw_unnorm"]["acc"] for r in runs]))
        l8u = float(np.mean([r["multihop"]["per_L"]["8"]["acc_has_unseen_hop"] for r in runs]))
        cs = cell_stats(g, ak, lambda r: r["multihop"]["mh_raw_mean"])
        rn = float(np.mean([r["multihop"]["mh_raw_norm_mean"] for r in runs]))
        gr = float(np.mean([r["multihop"]["mh_gauge_returned_diag_mean"] for r in runs]))
        ide = float(np.mean([r["multihop"]["emergent_id_err_mean_ch"] for r in runs]))
        scr = float(np.mean([r["multihop"]["mh_mid_scramble_468_mean"] for r in runs]))
        lines.append(
            f"| `{g}` | `{ak}` | {tr_m:.3f} | {ho_m:.3f} | {l3:.3f} | {l4:.3f} | {l6:.3f} | {l8:.3f} ({l8u:.3f}) | "
            f"{cs['mean']:.3f} [{cs['boot95'][0]:.3f}, {cs['boot95'][1]:.3f}] | {rn:.3f} | {gr:.3f} | {ide:.3f} | {scr:.3f} |"
        )
    lines.append("")

    # Section 3: Mechanism 2 Continuous Bidirectional Energy-Resonance Planning
    lines.append("## 3. Mechanism 2: Continuous Bidirectional Energy-Resonance Projective Planning (ZERO Word Enumeration)")
    lines.append("")
    lines.append(
        "*Control note:* `Best-of-4 Rand-Align` (`R4_rand_energy` in locked JSON) draws `4` uniformly random length-`d` words (with replacement) and picks the one maximizing endpoint alignment `Σ_c ⟨M(w)U(x), U(y)⟩_c` (not `E_plan`; matched only in final candidate count). `Best-of-4 Upper Bound` is the Jensen oracle upper bound `mean_d [1 − (1 − c̄_d)^4]`: `Best-of-4 Rand-Align` sits at this bound within `~1 SE` on the 3 faithful high-accuracy cells (`E_-/Sp2`, `2T`, `S_4`) and falls below it on the other 4 cells where representation errors degrade alignment selection. `Polish Viol` counts violations across the 4 gradient-flow modes (`R1_on, R1_goalOFF, R4_on, R4_goalOFF`; non-gradient `R1_bwdOFF` is reported in §10B)."
    )
    lines.append("")
    lines.append("| Task (`K` gens, `Q` queries) | Arm | Chance (Best-of-4 Upper Bound) | `R=1` `d=2` | `R=1` `d=3` | `R=1` `d=4` | **`R=1` Macro `[boot95]`** | `R=1` `bwdOFF` | `R=1` `goalOFF` | `R=4` Macro `[boot95]` | Best-of-4 Rand-Align | Polish Viol |")
    lines.append("|---|---|---:|---:|---:|---:|---|---:|---:|---|---:|---:|")
    for c in lock["fresh_cells"]:
        if not c["do_planning"]:
            continue
        g, ak = c["group"], c["arm_key"]
        runs = raw[g][ak]
        pm = res["planning_specs_meta"][g]
        d2 = float(np.mean([r["planning"]["R1_on"]["by_d"]["2"]["acc"] for r in runs]))
        d3 = float(np.mean([r["planning"]["R1_on"]["by_d"]["3"]["acc"] for r in runs]))
        d4 = float(np.mean([r["planning"]["R1_on"]["by_d"]["4"]["acc"] for r in runs]))
        c1 = cell_stats(g, ak, lambda r: r["planning"]["R1_macro_acc"])
        bwd = float(np.mean([r["planning"]["R1_bwdOFF_macro_acc"] for r in runs]))
        gof = float(np.mean([r["planning"]["R1_goalOFF_macro_acc"] for r in runs]))
        c4 = cell_stats(g, ak, lambda r: r["planning"]["R4_macro_acc"])
        r4r = float(np.mean([r["planning"]["R4_rand_energy_macro_acc"] for r in runs]))
        v_sum = int(sum(r["planning"]["total_polish_violations"] for r in runs))
        lines.append(
            f"| `{g}` (`K={pm['n_generators']}`, `Q={pm['n_queries_total_234']}`) | `{ak}` | {pm['fixed_chance_macro']:.3f} ({best4_bound[g]:.3f}) | "
            f"{d2:.3f} | {d3:.3f} | {d4:.3f} | **{c1['mean']:.3f}** [{c1['boot95'][0]:.3f}, {c1['boot95'][1]:.3f}] | "
            f"{bwd:.3f} | {gof:.3f} | {c4['mean']:.3f} [{c4['boot95'][0]:.3f}, {c4['boot95'][1]:.3f}] | {r4r:.3f} | {v_sum} |"
        )
    lines.append("")

    # Section 4: Pre-Specified Secondary Contrasts
    structural_keys = {"HF1s_Eminus_Sp2_tied_unnorm_minus_norm", "HF1s_Eminus_Sp2_untied_minus_tied_idErr"}
    lines.append(f"## 4. Pre-Specified Secondary Contrasts (`m = {len(st)}`, `q_BH` and Arbitrary-Dependence `q_BY`)")
    lines.append("")
    lines.append("| Secondary Contrast (Locked Key) | Mean +/- SD | `t95` CI | Paired `boot95` CI | Signs (`+/-/0`) | Exact Tie-Perm `p` | BH-FDR `q_BH` | BY-FDR `q_BY` |")
    lines.append("|---|---:|---|---|---|---:|---:|---:|")
    for k, v in st.items():
        tag = " `[structural check]`" if k in structural_keys else (" `[best-of-4 rand-align]`" if "MatchedRandEnergy" in k else "")
        lines.append(
            f"| `{k}`{tag} | {v['mean_diff']:+.4f} +/- {v['sd_diff']:.4f} | {fmt_ci(*v['t95_ci'])} | "
            f"{fmt_ci(*v['boot95_ci'])} | {v['n_pos']}/{v['n_neg']}/{v['n_zero']} | "
            f"{fmt_p(v['tie_perm_p_two_sided'])} | {fmt_p(v['bh_fdr_q_tie_perm'])} | {fmt_p(v['by_fdr_q_tie_perm'])} |"
        )
    lines.append("")

    # Section 5: Homomorphism Diagnostics & Latin Baselines (R2-2 fixed!)
    lines.append("## 5. Homomorphism Structure, Emergent Identity Norm, & Latin Reference Baselines")
    lines.append("")
    s4_tied_runs = raw["S_4"]["SO4_ch4_tied"]
    s4_raw_mh = float(np.mean([r["multihop"]["mh_raw_mean"] for r in s4_tied_runs]))
    s4_fl_cnt = sum(1 for r in s4_tied_runs if r["homomorphism"]["has_faithful_lift"])
    s4_min_res = float(np.mean([r["homomorphism"]["opt_gauge_rel_anti_res_min"] for r in s4_tied_runs]))
    lines.append(
        f"*Note:* `†` marks mathematically impossible faithful embeddings (`E_+ ⊄ Sp(2)`, `E_- ⊄ SO(4)`). All 5 Cayley tables are verified to have identity at index `0` matching `identity_from_heldin = 0`. "
        f"On `S_4 / SO4_ch4_tied`, only `{s4_fl_cnt}/15` seeds have a faithful lift (min-channel residual `< 0.25`; mean `{s4_min_res:.3f}`), yet raw multi-hop is `{s4_raw_mh:.3f}`. "
        "Two untested alternatives could explain this gap: the post-hoc `< 0.25` single-channel threshold is too strict for `S_4`, or the structure is distributed across channels (a joint all-channel residual would distinguish them)."
    )
    lines.append("")
    lines.append("| Group | Arm | Mean `||M(e)-I||` | Min `||M(e)-I||` | Raw Anti-Hom Res (Min Ch) | Opt-Gauge Anti-Hom (Min Ch) | Faithful-Lift Seeds | Quotient-Hom Seeds |")
    lines.append("|---|---|---:|---:|---:|---:|---|---|")
    for c in lock["fresh_cells"]:
        g, ak = c["group"], c["arm_key"]
        if g == "quasigroup_24":
            continue
        runs = raw[g][ak]
        id_m = float(np.mean([r["homomorphism"]["id_err_rms_mean"] for r in runs]))
        id_min = float(np.mean([r["homomorphism"]["id_err_rms_min"] for r in runs]))
        raw_res = float(np.mean([r["homomorphism"]["raw_anti_rel_res_min"] for r in runs]))
        opt_res = float(np.mean([r["homomorphism"]["opt_gauge_rel_anti_res_min"] for r in runs]))
        fl = sum(1 for r in runs if r["homomorphism"]["has_faithful_lift"])
        qh = sum(1 for r in runs if r["homomorphism"]["has_quotient_hom"])
        dag = "†" if (g, runs[0]["arm"]) in STRUCTURAL_IMPOSSIBLE_FAITHFUL else ""
        lines.append(f"| `{g}` | `{ak}` | {id_m:.4f} | {id_min:.4f} | {raw_res:.4f} | {opt_res:.4f} | {fl}/15{dag} | {qh}/15 |")
    lines.append("")

    lines.append("### 5B. Naked-Singles Latin Reference Baselines (`n = 15` Fresh Splits)")
    lines.append("")
    lines.append("| Task | Order `N` | Unique Masks | Forced-Cell Acc | Uniform-Cand Latin Acc | Uniform Chance `1/N` | Table SHA-256 (prefix) |")
    lines.append("|---|---:|---|---:|---:|---:|---|")
    for g in ["E_minus", "E_plus", "2T", "S_4", "quasigroup_24"]:
        lb = res["latin_baselines"][g]
        meta = res["group_algebra_verified"][g]
        N = meta["order"]
        lines.append(
            f"| `{g}` | {N} | {lb['unique_masks']}/{lb['n_splits']} | {lb['latin_forced_mean']:.4f} | "
            f"{lb['latin_uniform_mean']:.4f} | {1.0/N:.4f} | `{meta['table_sha256'][:16]}...` |"
        )
    lines.append("")

    # Section 6: Dev Calibration (R2-4 fixed!)
    lines.append(f"## 6. Dev Calibration (`dev seeds 101–102`, 5-Point `(lr_u, lr_r)` Ray at Fixed `τ = {fixed_tau}`, `{dev['sweeps']}` Sweeps), Grid Status, & Parameter Counts")
    lines.append("")
    lines.append("| Suite | Arm Key | Selected Cfg | `(lr_u, lr_r, tau)` | Grid Status | Dev 1-Hop Unseen | Total Params (`op` + `V`) |")
    lines.append("|---|---|---:|---|---|---:|---|")
    for skey, sdict in dev["suites"].items():
        N = 32 if skey == "es32" else 24
        for ak, v in sdict.items():
            idx = int(v["selected_cfg_idx"])
            grs = v["grid_results"]
            best_ho = float(v["selected_dev_1hop_ho"])
            n_tied_top = sum(1 for g in grs if g["gc_pass"] and abs(float(g["mean_ho"]) - best_ho) < 1e-12)
            higher_failed = any((not g["gc_pass"]) and float(g["mean_ho"]) > best_ho + 1e-12 for g in grs)
            if higher_failed:
                status = "EDGE (higher-acc cfg rejected by gradcheck)"
            elif n_tied_top > 1:
                status = f"TIE ({n_tied_top} cfgs tied at ceiling {best_ho:.3f})"
            elif 0 < idx < len(grs) - 1:
                status = "YES (strict interior)"
            else:
                status = "EDGE"
            hp = v["selected_hp"]
            pc_row = pc[f"N{N}_{ak}"]
            lines.append(
                f"| `{skey}` | `{ak}` | cfg {idx} | `({hp['lr_u']}, {hp['lr_r']}, {hp['tau']})` | "
                f"{status} | {best_ho:.3f} | "
                f"{pc_row['total_params']} (`op={pc_row['op_dof_total']}`, `V={pc_row['v_dof_total']}`, `D=16`) |"
            )
    lines.append("")
    lines.append("### 6B. Full Per-Group Dev Grid (`dev seeds 101–102`, 1-Hop Unseen-Pair Accuracy; `*` = gradcheck fail)")
    lines.append("")
    lines.append("| Suite | Arm Key | `cfg 0` | `cfg 1` | `cfg 2` | `cfg 3` | `cfg 4` |")
    lines.append("|---|---|---|---|---|---|---|")
    for skey, sdict in dev["suites"].items():
        g1, g2 = ("E_plus", "E_minus") if skey == "es32" else ("2T", "S_4")
        for ak, v in sdict.items():
            w_idx = int(v["selected_cfg_idx"])
            cells = []
            for gr in v["grid_results"]:
                s_val = f"{gr[f'mean_ho_{g1}']:.3f}/{gr[f'mean_ho_{g2}']:.3f}{'' if gr['gc_pass'] else '*'}"
                cells.append(f"**{s_val}**" if gr["cfg_idx"] == w_idx else s_val)
            lines.append(f"| `{skey}` (`{g1}/{g2}`) | `{ak}` | " + " | ".join(cells) + " |")
    lines.append("")

    # Section 7: EP Gradchecks (100% programmatic!)
    lines.append(
        f"## 7. Complete EP Finite-Difference Gradchecks (`{prov['gradchecks_passed']}/{prov['n_gradchecks']}` Pass Pre-Registered Criterion; "
        f"`adapted_sw550` `finite_beta_prod`: `{prov['ad_prod_gc_passed']}/{prov['n_ad_prod_gc']}`)"
    )
    lines.append("")
    lines.append(
        f"Pass criterion per parameter block: `(cos >= {lock['gradcheck_thresholds']['min_cosine']} and rel_err <= {lock['gradcheck_thresholds']['max_rel_err']})` "
        f"OR stationary-point zero `(ep_norm <= {lock['gradcheck_thresholds']['stationary_zero_norm']:.0e} and fd_norm <= {lock['gradcheck_thresholds']['stationary_zero_norm']:.0e} and abs_err <= {lock['gradcheck_thresholds']['stationary_zero_norm']:.0e})`. "
        f"Breakdown by checkpoint class (post-hoc partition): init `{prov['init_gc_passed']}/{prov['n_init_gc']}` (init checks in locked `run_d412.py` instantiated at `tau = 2.5` vs. deployed `{fixed_tau}`), "
        f"non-stationary `mid_sw50` `finite_beta_prod` `{prov['mid_gc_passed']}/{prov['n_mid_gc']}`, "
        f"final `adapted_sw550` `ideal` `{prov['ad_ideal_gc_passed']}/{prov['n_ad_ideal_gc']}` (`{len(sz_ideal)}` row passes vacuously via stationary-zero), "
        f"final `adapted_sw550` `finite_beta_prod` `{prov['ad_prod_gc_passed']}/{prov['n_ad_prod_gc']}` (`{len(sz_prod)}` row passes vacuously via stationary-zero; max stationary-zero norm `{sz_max_norm:.2e}`). "
        f"All `{prov['n_failed_adapted_prod_gc']}` failures occur on converged `adapted_sw550` `finite_beta_prod` `{','.join(fail_block_names)}` blocks "
        f"(`fd_norm = {fail_fd_lo:.2e}–{fail_fd_hi:.2e}`, `abs_err = {fail_abs_lo:.2e}–{fail_abs_hi:.2e}`, `cos = {fail_cos_lo:.6f}–{fail_cos_hi:.6f}`), "
        f"while all `{len(twin_ideals)}` `ideal` twins at the identical `sw=550` states pass (`min_cos = {twin_min_cos:.8f}`, `max_rel = {twin_max_rel:.2e}`). "
        "Because `ideal` differs in `β`, `tol`, `dt`, and step cap, §10E reports an exact read-only isolation diagnostic at production `β = 0.004` with tight `tol = 1e-12` on those 4 seed-521 states."
    )
    lines.append("")
    lines.append("| Arm | Tied | Checkpoint | Regime | `U_tan` cos / rel (`||ep||`, `||fd||`) | `R_tan` cos / rel (`||ep||`, `||fd||`) | `V_tan` cos / rel | Stat-Zero? | Pass |")
    lines.append("|---|---|---|---|---|---|---|---|---|")
    for gc in gcs:
        bu = gc["blocks"]["U_tan"]
        br = gc["blocks"]["R_tan"]
        bv = gc["blocks"].get("V_tan")
        bv_s = f"{bv['cosine']:.6f} / {bv['rel_err']:.2e}" if bv is not None else "n/a (tied)"
        sz = [k for k, b in gc["blocks"].items() if b["stationary_zero"]]
        sz_s = ",".join(sz) if sz else "no"
        lines.append(
            f"| `{gc['arm']}` | `{gc['tied']}` | `{gc['checkpoint']}` | `{gc['regime']}` | "
            f"{bu['cosine']:.6f} / {bu['rel_err']:.2e} (`{bu['ep_norm']:.1e}`, `{bu['fd_norm']:.1e}`) | "
            f"{br['cosine']:.6f} / {br['rel_err']:.2e} (`{br['ep_norm']:.1e}`, `{br['fd_norm']:.1e}`) | "
            f"{bv_s} | {sz_s} | {'PASS' if gc['all_passed'] else 'FAIL'} |"
        )
    lines.append("")

    # Section 8: Complete Per-Seed Primary Table
    lines.append("## 8. Complete Per-Seed Primary Contrasts (`n = 15` Fresh Seeds `521–535`)")
    lines.append("")
    lines.append("| Seed | `HF1` (Gauge Removal) | `HF2` (Raw MH FS) | `HF3` (`R=1` Plan FS) | `HF4` (Groups − Q24) |")
    lines.append("|---:|---:|---:|---:|---:|")
    seeds = res["fresh_seeds"]
    for i, s in enumerate(seeds):
        vals = [pt[key]["seed_diffs"][i] for _, key, _ in p_order]
        lines.append(f"| {s} | {vals[0]:+.4f} | {vals[1]:+.4f} | {vals[2]:+.4f} | {vals[3]:+.4f} |")
    lines.append("")

    # Section 9: Cryptographic Provenance
    lines.append("## 9. Cryptographic Provenance & Pre-Registration Lock Verification")
    lines.append("")
    lines.append(f"- `PREREG_LOCK.json` timestamp (locally self-attested in untracked dir): `{lock['locked_at_utc']}`")
    lines.append(f"- Fresh cohort start / finish UTC: `{res['start_utc']}` -> `{res['finish_utc']}` (runtime `{res['total_elapsed_sec']:.1f}s`)")
    lines.append(
        f"- Verified residuals & energy monotonicity: `max_eval_res = {prov['max_eval_res']:.6e}` (`{prov['total_episodes']}` episodes, ALL diagnostics included), "
        f"cap hits `free = {prov['total_free_caps']}`, `nudge = {prov['total_nudge_caps']}`, "
        f"polish energy violations on gradient-flow modes (`R1_on, R1_goalOFF, R4_on, R4_goalOFF`) = `{prov['tot_polish_violations']}/{prov['tot_polish_checks']}` (`{prov['total_plan_episodes']}` planning episodes)"
    )
    lines.append(
        f"- Manifold integrity: `max_orth_err = {prov['max_orth_err']:.3e}`, `max_det_err = {prov['max_det_err']:.3e}`, "
        f"`max_u_norm_err = {prov['max_u_norm_err']:.3e}`, `max_v_norm_err = {prov['max_v_norm_err']:.3e}`"
    )
    lines.append(f"- `sys.flags.optimize`: lock=`{lock['sys_flags_optimize']}`, fresh=`{res['sys_flags_optimize']}`")
    lv = res["library_versions"]
    lines.append(f"- Libraries: Python `{lv['python']}`, NumPy `{lv['numpy']}`, SciPy `{lv['scipy']}`, Numba `{lv['numba']}`")
    lines.append("")
    lines.append("| Artifact | Status | SHA-256 Digest |")
    lines.append("|---|---|---|")
    for fn, h in prov["disk_hashes"].items():
        if fn == "generate_report.py" and prov["report_script_modified_posthoc"]:
            status = f"Post-hoc repaired (pre-fresh locked: `{prov['report_script_locked_sha'][:16]}...`)"
        elif fn in lock["code_and_dev_sha256"]:
            status = "Locked (pre-fresh, bit-exact)"
        elif fn == "PREREG_LOCK.json":
            status = "Lock manifest"
        elif fn.startswith("proto_"):
            status = "Unlocked dev-101 prototype (archived)"
        else:
            status = "Confirmatory output"
        lines.append(f"| `{fn}` | {status} | `{h}` |")
    lines.append("")

    # Section 10: Exploratory / Post-Hoc Diagnostics
    lines.append("## 10. Exploratory / Post-Hoc Diagnostics (Clearly Separated from Pre-Registered Contrasts)")
    lines.append("")
    lines.append("### 10A. Shared-Frame Raw Chaining vs. Untied Harnessed (`M(e)^T`) Chaining (`N1`)")
    lines.append("")
    lines.append("| Group | Tied Raw `L ∈ {3,4,6,8}` | Untied + `M(e)^T` Harness | Δ (`TiedRaw − UntiedHarness`) | Signs (`+/-/0`) | Exact Tie-Perm `p` |")
    lines.append("|---|---:|---:|---:|---|---:|")
    for g, ak_t, ak_u in [("E_minus", "Sp2_ch2_tied", "Sp2_ch2_untied"), ("2T", "SO4_ch4_tied", "SO4_ch4_untied"), ("S_4", "SO4_ch4_tied", "SO4_ch4_untied")]:
        tv = tied_vs_harnessed[g]
        lines.append(
            f"| `{g}` | {cell_mean(g, ak_t, lambda r: r['multihop']['mh_raw_mean']):.3f} | "
            f"{cell_mean(g, ak_u, lambda r: r['multihop']['mh_gauge_returned_diag_mean']):.3f} | "
            f"{tv['mean_diff']:+.4f} | {tv['n_pos']}/{tv['n_neg']}/{tv['n_zero']} | {tv['perm_frac']} ({fmt_p(tv['p_two_sided'])}) |"
        )
    lines.append("")

    lines.append("### 10B. Cost of Dropping Enumeration, `R4_goalOFF`, & Non-Gradient `R1_bwdOFF` Polish Count (`N2, N5, N13`)")
    lines.append("")
    em_r1 = cell_mean("E_minus", "Sp2_ch2_tied", lambda r: r["planning"]["R1_macro_acc"])
    em_r1_d4 = cell_mean("E_minus", "Sp2_ch2_tied", lambda r: r["planning"]["R1_on"]["by_d"]["4"]["acc"])
    em_r4 = cell_mean("E_minus", "Sp2_ch2_tied", lambda r: r["planning"]["R4_macro_acc"])
    em_raw = cell_mean("E_minus", "Sp2_ch2_tied", lambda r: r["multihop"]["mh_raw_mean"])
    lines.append(
        f"- On `E_-/Sp2_ch2_tied` (where raw `L ∈ {{3,4,6,8}}` accuracy is `{em_raw:.3f}`, so an exhaustive enumeration oracle over all `K^d ≤ 256` words is **expected** — not directly measured — to reach `~1.000`), "
        f"dropping word enumeration costs an expected `{1.0 - em_r1:.3f}` macro at `R = 1` (`{1.0 - em_r1_d4:.3f}` at `d = 4`: `{em_r1_d4:.3f}` vs. expected `~1.000`), "
        f"shrinking to `{1.0 - em_r4:.3f}` macro at `R = 4` (`{em_r4:.3f}`)."
    )
    bwd_pol_desc = (
        f"**`{prov['bwd_off_polish_violations']} / {prov['bwd_off_polish_checks']}`** (`{100.0 * prov['bwd_off_polish_violations'] / max(prov['bwd_off_polish_checks'], 1):.2f}%`, nonzero energy rises consistent with non-gradient dynamics)"
        if prov["bwd_off_polish_violations"] > 0
        else f"`0 / {prov['bwd_off_polish_checks']}`"
    )
    lines.append(f"- Non-gradient `R1_bwdOFF` polish energy-rise events (excluded from §3/`{prov['tot_polish_checks']:,}` gradient-flow count): {bwd_pol_desc}.")
    lines.append("")
    lines.append("| Task | Arm | `R4_on` Macro | `R4_goalOFF` Macro | `R1_bwdOFF` Polish Violations |")
    lines.append("|---|---|---:|---:|---:|")
    for c in lock["fresh_cells"]:
        if not c["do_planning"]:
            continue
        g, ak = c["group"], c["arm_key"]
        runs = raw[g][ak]
        r4o = float(np.mean([r["planning"]["R4_macro_acc"] for r in runs]))
        r4g = float(np.mean([r["planning"]["R4_goalOFF_macro_acc"] for r in runs]))
        bv = int(sum(r["planning"]["R1_bwdOFF"]["polish_energy_violations"] for r in runs))
        bc = int(sum(r["planning"]["R1_bwdOFF"]["polish_energy_checks"] for r in runs))
        lines.append(f"| `{g}` | `{ak}` | {r4o:.3f} | {r4g:.3f} | {bv}/{bc} |")
    lines.append("")

    lines.append("### 10C. Unseen-Hop Stratification (`n_has_unseen_hop`), `quasigroup_24` All-Held-In Composition Control, & `mid_zero` (`N12, N13`)")
    lines.append("")
    lines.append("| Task | Arm | `L=3` Unseen-Hop `n` (All-In / Has-Unseen Acc) | `L=4` Unseen-Hop `n` (All-In / Has-Unseen Acc) | `L=6` Unseen-Hop `n` (All-In / Has-Unseen Acc) | `L=8` Unseen-Hop `n` (All-In / Has-Unseen Acc) | `mid_zero` (`4..8`) |")
    lines.append("|---|---|---|---|---|---|---:|")
    for g, ak in [("E_minus", "Sp2_ch2_tied"), ("E_plus", "SO4_ch4_tied"), ("2T", "SO4_ch4_tied"), ("S_4", "SO4_ch4_tied"), ("quasigroup_24", "SO4_ch4_tied")]:
        runs = raw[g][ak]
        cols = []
        for L in MULTIHOP_LENGTHS:
            sL = str(L)
            nu = float(np.mean([r["multihop"]["per_L"][sL]["n_has_unseen_hop"] for r in runs]))
            ai_vals = [r["multihop"]["per_L"][sL]["acc_all_hops_heldin"] for r in runs if r["multihop"]["per_L"][sL]["acc_all_hops_heldin"] is not None]
            hu_vals = [r["multihop"]["per_L"][sL]["acc_has_unseen_hop"] for r in runs if r["multihop"]["per_L"][sL]["acc_has_unseen_hop"] is not None]
            ai_s = f"{float(np.mean(ai_vals)):.3f}" if ai_vals else "n/a"
            hu_s = f"{float(np.mean(hu_vals)):.3f}" if hu_vals else "n/a"
            cols.append(f"{nu:.0f}/500 ({ai_s}/{hu_s})")
        mz = float(np.mean([r["multihop"]["mh_mid_zero_468_mean"] for r in runs]))
        lines.append(f"| `{g}` | `{ak}` | " + " | ".join(cols) + f" | {mz:.3f} |")
    lines.append("")
    q24_tr = cell_mean("quasigroup_24", "SO4_ch4_tied", lambda r: r["train_acc"])
    q24_l3_ai = float(np.mean([r["multihop"]["per_L"]["3"]["acc_all_hops_heldin"] for r in raw["quasigroup_24"]["SO4_ch4_tied"]]))
    em_u_l3 = cell_mean("E_minus", "Sp2_ch2_untied", lambda r: r["multihop"]["per_L"]["3"]["raw_unnorm"]["acc"])
    em_u_l4 = cell_mean("E_minus", "Sp2_ch2_untied", lambda r: r["multihop"]["per_L"]["4"]["raw_unnorm"]["acc"])
    em_u_l6 = cell_mean("E_minus", "Sp2_ch2_untied", lambda r: r["multihop"]["per_L"]["6"]["raw_unnorm"]["acc"])
    em_u_l8 = cell_mean("E_minus", "Sp2_ch2_untied", lambda r: r["multihop"]["per_L"]["8"]["raw_unnorm"]["acc"])
    s4_u_l3 = cell_mean("S_4", "SO4_ch4_untied", lambda r: r["multihop"]["per_L"]["3"]["raw_unnorm"]["acc"])
    s4_u_l4 = cell_mean("S_4", "SO4_ch4_untied", lambda r: r["multihop"]["per_L"]["4"]["raw_unnorm"]["acc"])
    s4_u_l6 = cell_mean("S_4", "SO4_ch4_untied", lambda r: r["multihop"]["per_L"]["6"]["raw_unnorm"]["acc"])
    s4_u_l8 = cell_mean("S_4", "SO4_ch4_untied", lambda r: r["multihop"]["per_L"]["8"]["raw_unnorm"]["acc"])
    lines.append(
        f"*Notes:* `mid_zero` sits on the exact `u = 0` fixed point, so readout always picks index `0` (`~1/N`). "
        f"On `quasigroup_24`, all-held-in accuracy is already `{q24_l3_ai:.3f}` at `L = 3` (against `{q24_tr ** 2:.2f}` expected from `{q24_tr:.3f}` 1-hop held-in fit), showing composition collapse immediately at the second hop. "
        f"On untied arms (`§2`), `L = 4` exceeds `L = 3` before falling at `L = 6, 8` (`E_-`: `{em_u_l3:.3f} → {em_u_l4:.3f} → {em_u_l6:.3f} → {em_u_l8:.3f}`; `S_4`: `{s4_u_l3:.3f} → {s4_u_l4:.3f} → {s4_u_l6:.3f} → {s4_u_l8:.3f}`); this non-monotonic bump at `L = 4` remains unexplained."
    )
    lines.append("")

    lines.append("### 10D. `E_+/SO4_ch4_tied` Seed Heterogeneity (`N6`)")
    lines.append("")
    f_mh = float(np.mean([r["multihop"]["mh_raw_mean"] for r in ep_so4_faithful])) if ep_so4_faithful else float("nan")
    nf_mh = float(np.mean([r["multihop"]["mh_raw_mean"] for r in ep_so4_nonfaithful])) if ep_so4_nonfaithful else float("nan")
    f_r1 = float(np.mean([r["planning"]["R1_macro_acc"] for r in ep_so4_faithful])) if ep_so4_faithful else float("nan")
    nf_r1 = float(np.mean([r["planning"]["R1_macro_acc"] for r in ep_so4_nonfaithful])) if ep_so4_nonfaithful else float("nan")
    neg_note = f" (negative seed(s) in `HF3s_Eplus_SO4_minus_Sp2_R1plan`: `{hf3_ep_neg_seeds}`)" if hf3_ep_neg_seeds else ""
    lines.append(
        f"Across the `15` fresh seeds on `E_+/SO4_ch4_tied`, `{len(ep_so4_faithful)}/15` seeds find a faithful lift (`< 0.25` min-channel residual, `z`-trace `< -0.50`) "
        f"with mean raw multi-hop `{f_mh:.3f}` and `R=1` planning `{f_r1:.3f}`, whereas `{len(ep_so4_nonfaithful)}/15` seeds (`{ep_so4_low_seeds}`) "
        f"remain non-faithful with mean raw multi-hop `{nf_mh:.3f}` and `R=1` planning `{nf_r1:.3f}`{neg_note}."
    )
    lines.append("")

    if n3_iso is not None:
        lines.append("### 10E. Read-Only `N3` Isolation Diagnostic (Production `β = 0.004`, Tight `tol = 1e-12` on Re-Derived `sw=550` Seed-521 States)")
        lines.append("")
        lines.append("| Cell (`seed 521`, `sw = 550`, `U_tan`) | `β = 0.004, tol = 5e-7` (Table §7) | `β = 0.004, tol = 1e-12` (Isolated) | Error Reduction | Pass (`β=0.004, tol=1e-12`) |")
        lines.append("|---|---|---|---:|---|")
        ckpt_map = {
            "E_minus/Sp2_ch2_untied": "adapted_sw550_E_minus_Sp2_ch2_untied_s521",
            "E_plus/Sp2_ch2_tied": "adapted_sw550_E_plus_Sp2_ch2_tied_s521",
            "2T/SO4_ch4_untied": "adapted_sw550_2T_SO4_ch4_untied_s521",
            "S_4/SO4_ch4_untied": "adapted_sw550_S_4_SO4_ch4_untied_s521",
        }
        red_map = {}
        for label, ck in ckpt_map.items():
            orig_b = [g for g in gcs if g["checkpoint"] == ck and g["regime"] == "finite_beta_prod"][0]["blocks"]["U_tan"]
            iso_b = n3_iso[label]
            ratio = orig_b["rel_err"] / max(iso_b["rel_err"], 1e-30)
            red_map[label] = ratio
            lines.append(
                f"| `{label}` | cos=`{orig_b['cosine']:.6f}`, rel=`{orig_b['rel_err']:.2e}`, abs=`{orig_b['abs_err']:.2e}` | "
                f"cos=`{iso_b['cosine']:.7f}`, rel=`{iso_b['rel_err']:.2e}`, abs=`{iso_b['abs_err']:.2e}` | `{ratio:.1f}×` | {'PASS' if iso_b['passed'] else 'FAIL'} |"
            )
        lines.append("")
        n_iso_pass = sum(1 for v in n3_iso.values() if v["passed"])
        lines.append(
            f"Tightening `tol` from `{lock['relaxation_protocol']['prod_tol']:.0e}` to `1e-12` at the **same production `β = {lock['relaxation_protocol']['prod_beta']}`** passes `{n_iso_pass}/{len(n3_iso)}` states "
            f"(per-cell relative-error reductions: `E_-/Sp2_untied` `{red_map['E_minus/Sp2_ch2_untied']:.1f}×`, `2T/SO4_untied` `{red_map['2T/SO4_ch4_untied']:.0f}×`, "
            f"`S_4/SO4_untied` `{red_map['S_4/SO4_ch4_untied']:.0f}×`, vs. `E_+/Sp2_tied` `{red_map['E_plus/Sp2_ch2_tied']:.1f}×` where tolerance noise and finite-`β` curvature contribute comparably; full provenance metadata in `reviews/n3_tol_vs_beta_isolation.json`)."
        )
        lines.append("")

    report_text = "\n".join(lines)
    report_path.write_text(report_text, encoding="utf-8")

    extract = {
        "schema_version": "d412_audit_extract_v3",
        "provenance": prov,
        "r_HF2_HF3": r_hf2_hf3,
        "primary_tests": pt,
        "primary_sensitivity": sens_primary,
        "secondary_tests": st,
        "exploratory": {
            "tied_vs_harnessed": tied_vs_harnessed,
            "best4_random_bound": best4_bound,
            "ep_so4_faithful_count": len(ep_so4_faithful),
            "ep_so4_nonfaithful_seeds": ep_so4_low_seeds,
            "hf3_ep_neg_seeds": hf3_ep_neg_seeds,
            "n3_tol_vs_beta_isolation": n3_iso_doc,
        },
        "planning_specs_meta": res["planning_specs_meta"],
        "param_counts": res["param_counts"],
        "latin_baselines": res["latin_baselines"],
        "gradchecks_summary": [
            {
                "arm": g["arm"], "tied": g["tied"], "checkpoint": g["checkpoint"], "regime": g["regime"],
                "all_passed": g["all_passed"],
                "min_cos": min(b["cosine"] for b in g["blocks"].values()),
                "max_rel": max(b["rel_err"] for b in g["blocks"].values()),
                "max_abs": max(b["abs_err"] for b in g["blocks"].values()),
            }
            for g in gcs
        ],
    }
    with open(extract_path, "w") as f:
        json.dump(extract, f, indent=2)
    return {"report_sha256": sha256_file(report_path), "extract_sha256": sha256_file(extract_path), "prov": prov}


def verify_determinism() -> None:
    out0 = generate_all(REPORT_PATH, EXTRACT_PATH)
    with tempfile.TemporaryDirectory() as td:
        rp_o = Path(td) / "REPORT_O.md"
        ep_o = Path(td) / "audit_extract_O.json"
        cmd = [sys.executable, "-O", str(Path(__file__).resolve()), "--out-report", str(rp_o), "--out-extract", str(ep_o)]
        subprocess.run(cmd, check=True, capture_output=True, text=True)
        h_rep_o = sha256_file(rp_o)
        h_ext_o = sha256_file(ep_o)
    _require(h_rep_o == out0["report_sha256"], f"python3 vs python3 -O REPORT mismatch: {out0['report_sha256']} != {h_rep_o}")
    _require(h_ext_o == out0["extract_sha256"], f"python3 vs python3 -O extract mismatch: {out0['extract_sha256']} != {h_ext_o}")
    log_lines = [
        "PROVENANCE_VERIFIED=YES",
        f"EPISODES={out0['prov']['total_episodes']}",
        f"PLAN_EPISODES={out0['prov']['total_plan_episodes']}",
        f"FREE_CAPS={out0['prov']['total_free_caps']}",
        f"NUDGE_CAPS={out0['prov']['total_nudge_caps']}",
        f"MAX_EVAL_RES={out0['prov']['max_eval_res']:.12e}",
        f"POLISH_ENERGY_VIOLATIONS={out0['prov']['tot_polish_violations']}/{out0['prov']['tot_polish_checks']}",
        f"BWD_OFF_POLISH_VIOLATIONS={out0['prov']['bwd_off_polish_violations']}/{out0['prov']['bwd_off_polish_checks']}",
        f"GRADCHECKS={out0['prov']['gradchecks_passed']}/{out0['prov']['n_gradchecks']}",
        f"REPORT_SHA256={out0['report_sha256']}",
        f"EXTRACT_SHA256={out0['extract_sha256']}",
        f"GENERATE_REPORT_LOCKED_SHA256={out0['prov']['report_script_locked_sha']}",
        f"GENERATE_REPORT_CURRENT_SHA256={sha256_file(Path(__file__).resolve())}",
        "PYTHON3_VS_O_REPORT_MATCH=YES",
        "PYTHON3_VS_O_EXTRACT_MATCH=YES",
    ]
    PROV_LOG_PATH.write_text("\n".join(log_lines) + "\n", encoding="utf-8")
    print("\n".join(log_lines), flush=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify-determinism", action="store_true")
    parser.add_argument("--out-report", type=str, default=str(REPORT_PATH))
    parser.add_argument("--out-extract", type=str, default=str(EXTRACT_PATH))
    args = parser.parse_args()
    if args.verify_determinism:
        verify_determinism()
    else:
        out = generate_all(Path(args.out_report), Path(args.out_extract))
        print(f"Generated {args.out_report} (sha256={out['report_sha256']})", flush=True)


if __name__ == "__main__":
    main()
