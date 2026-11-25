"""
Deterministic Report Generator & Reconciliation Gate for Promotion Packet 3 (`su2_pattern_sep_v2_3/`)
=====================================================================================================

Reads `results.json`, `PREREG_LOCK_orig_184034Z.json`, `PREREG_LOCK.json`,
`fresh_run_orig_184034Z.log`, `fresh_run.log`, and prior cohort locks strictly read-only.
Independently recomputes and verifies EVERY stored primary paired permutation p-value and
mean difference from raw per-seed arrays across Tests 1, 2, 3a, 3b, 4, and 5, computes all
post-hoc contrasts and gate booleans programmatically, writes `REPORT.md` atomically, and
runs full markdown-table / code-fence / reconciliation lint assertions on the disk file (`EXIT=0`).

Closes ALL 8 round-1 MUST-FIX items + ALL round-2 sign-off items (R1-R6, lint asserts,
§6 polish, and §7 promotable-claim edits from `opus55_packet3_v23_v2.md`, Option 4(a)).
Leaves `su2_organism_v23.py`, `run_v23_confirmatory.py`, `results.json`, logs, and lock files untouched.
"""

from __future__ import annotations

import datetime
import difflib
import hashlib
import json
import os
import re
import subprocess
import textwrap

import numpy as np
from scipy.stats import fisher_exact

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RESULTS_PATH = os.path.join(BASE_DIR, "results.json")
ORIG_LOCK_PATH = os.path.join(BASE_DIR, "PREREG_LOCK_orig_184034Z.json")
RERUN_LOCK_PATH = os.path.join(BASE_DIR, "PREREG_LOCK.json")
ORIG_LOG_PATH = os.path.join(BASE_DIR, "fresh_run_orig_184034Z.log")
RERUN_LOG_PATH = os.path.join(BASE_DIR, "fresh_run.log")
REPORT_PATH = os.path.join(BASE_DIR, "REPORT.md")

UNTOUCHED_FILES = [
    os.path.join(BASE_DIR, "su2_organism_v23.py"),
    os.path.join(BASE_DIR, "run_v23_confirmatory.py"),
    RESULTS_PATH,
    ORIG_LOCK_PATH,
    RERUN_LOCK_PATH,
    ORIG_LOG_PATH,
    RERUN_LOG_PATH,
]


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def exact_sign_flip_perm(a: list[float], b: list[float]) -> dict:
    diff = np.asarray(a, dtype=np.float64) - np.asarray(b, dtype=np.float64)
    n = len(diff)
    t_obs = float(abs(np.sum(diff)))
    n_pos = int(np.sum(diff > 1e-12))
    n_neg = int(np.sum(diff < -1e-12))
    n_tie = int(n - n_pos - n_neg)
    if t_obs <= 1e-12:
        p = 1.0
        n_ge = 1 << n
    else:
        masks = np.arange(1 << n, dtype=np.uint32)[:, None]
        bits = (masks >> np.arange(n, dtype=np.uint32)[None, :]) & 1
        signs = np.where(bits == 1, 1.0, -1.0)
        t_all = np.abs(signs @ diff)
        n_ge = int(np.sum(t_all >= t_obs - 1e-12))
        p = float(n_ge / (1 << n))
    brng = np.random.default_rng(20261126)
    if n > 1 and float(np.std(diff, ddof=1)) > 0.0:
        idx = brng.integers(0, n, size=(10000, n))
        bmeans = np.mean(diff[idx], axis=1)
        ci = [float(np.percentile(bmeans, 2.5)), float(np.percentile(bmeans, 97.5))]
    else:
        m = float(np.mean(diff))
        ci = [m, m]
    return {
        "mean_diff": float(np.mean(diff)),
        "sd_diff": float(np.std(diff, ddof=1)) if n > 1 else 0.0,
        "boot_ci_95": ci,
        "n_pos": n_pos,
        "n_neg": n_neg,
        "n_tie": n_tie,
        "n_ge": n_ge,
        "n_total": int(1 << n),
        "p_two_sided": p,
    }


def fmt_p(p: float) -> str:
    if p >= 0.9999:
        return "1.000"
    if p < 0.01:
        return f"{p:.5f}"
    return f"{p:.4f}"


def fmt_ci(ci: list[float], nd: int = 4) -> str:
    return f"[{ci[0]:+.{nd}f}, {ci[1]:+.{nd}f}]"


def verify_stored_primary_stats(res: dict) -> int:
    """Independently recompute every stored primary paired permutation p & mean_diff from per-seed arrays."""
    checked = 0

    def chk(a_vals: list[float], b_vals: list[float], stored: dict, label: str) -> None:
        nonlocal checked
        recomp = exact_sign_flip_perm(a_vals, b_vals)
        assert abs(recomp["mean_diff"] - stored["mean_diff"]) < 1e-12, f"mean_diff mismatch in {label}"
        assert abs(recomp["p_two_sided"] - stored["perm_p_two_sided"]) < 1e-12, f"perm_p mismatch in {label}"
        checked += 1

    t1 = res["Test1_Joint_Pairwise_Pruning_and_SensoryMu"]
    for ov in ("0.80", "0.90"):
        sec = t1["overlaps"][ov]
        full_ps = sec["arms"]["full_v2_2"]["per_seed"]
        for arm, vs in sec["paired_vs_full_v2_2"].items():
            arm_ps = sec["arms"][arm]["per_seed"]
            for field, key in [
                ("A_after_B", "A_after_B_arm_minus_full"),
                ("B_after_B", "B_after_B_arm_minus_full"),
                ("overall_acc", "overall_acc_arm_minus_full"),
                ("near_dup_collisions_of_8", "near_dup_col_arm_minus_full"),
            ]:
                chk([r[field] for r in arm_ps], [r[field] for r in full_ps], vs[key], f"T1/{ov}/{arm}/{field}")

    t2 = res["Test2_True_InConflict_Shared_SameAction_Revision"]
    for pair_key, a_name, b_name in [
        ("full_v2_2_minus_v2_1_baseline", "full_v2_2", "v2_1_baseline"),
        ("prune_dfg_minus_full_v2_2", "prune_dfg", "full_v2_2"),
        ("prune_dfg_minus_v2_1_baseline", "prune_dfg", "v2_1_baseline"),
    ]:
        pa = {r["seed"]: r for r in t2["arms"][a_name]["per_seed"] if r["shared_reg_before_rev"]}
        pb = {r["seed"]: r for r in t2["arms"][b_name]["per_seed"] if r["shared_reg_before_rev"]}
        cs = t2["paired_tests_on_common_shared_seeds"][pair_key]["common_seeds"]
        for field in ("partner_drop", "partner_after_rev", "rev_new", "rev_worst_drop", "rev_worst_drop_excl_partner"):
            chk([pa[s][field] for s in cs], [pb[s][field] for s in cs], t2["paired_tests_on_common_shared_seeds"][pair_key][field], f"T2/{pair_key}/{field}")

    t3a = res["Test3a_Steelmanned_Fixed_Threshold_Sweep"]
    for ov in ("0.80", "0.90"):
        full_ps = t1["overlaps"][ov]["arms"]["full_v2_2"]["per_seed"]
        dfg_ps = t1["overlaps"][ov]["arms"]["prune_dfg"]["per_seed"]
        sec = t3a["overlaps"][ov]
        for arm in t3a["arms_order"]:
            arm_ps = sec["arms"][arm]["per_seed"]
            for field, key in [
                ("A_after_B", "A_after_B_arm_minus_full"),
                ("B_after_B", "B_after_B_arm_minus_full"),
                ("overall_acc", "overall_acc_arm_minus_full"),
                ("near_dup_collisions_of_8", "near_dup_col_arm_minus_full"),
            ]:
                chk([r[field] for r in arm_ps], [r[field] for r in full_ps], sec["paired_vs_full_v2_2"][arm][key], f"T3a/{ov}/{arm}/full/{field}")
            for field, key in [("A_after_B", "A_after_B_arm_minus_dfg"), ("overall_acc", "overall_acc_arm_minus_dfg")]:
                chk([r[field] for r in arm_ps], [r[field] for r in dfg_ps], sec["paired_vs_prune_dfg"][arm][key], f"T3a/{ov}/{arm}/dfg/{field}")

    t3b = res["Test3b_Yoked_Reward_Control_Open4"]
    for reg in ("R24_ov080", "R20_ov080"):
        rsec = t3b["regimes"][reg]
        full_ps = rsec["arms"]["full_v2_2"]["per_seed"]
        for other in ("full_yoked_reward", "fixed_085_poskey", "prune_dfg"):
            oth_ps = rsec["arms"][other]["per_seed"]
            pt = rsec["paired_tests"][f"full_v2_2_minus_{other}"]
            for field in ("selectivity_index", "same_action_shared_of_4", "diff_action_shared_of_4", "A_after_B", "B_after_B", "overall_acc"):
                chk([r[field] for r in full_ps], [r[field] for r in oth_ps], pt[field], f"T3b/{reg}/{other}/{field}")

    t4 = res["Test4_Graded_Input_SF1_Stress_Test"]
    for mode, c in t4["conditions"].items():
        ref_ps = c["arms"]["full_v2_2_explicit_mask"]["per_seed"]
        for arm in ("j_local_amp_no_mask", "j_rel_amp_045_secondary"):
            arm_ps = c["arms"][arm]["per_seed"]
            for field, key in [
                ("A_after_B", "A_after_B_arm_minus_mask"),
                ("B_after_B", "B_after_B_arm_minus_mask"),
                ("overall_acc", "overall_acc_arm_minus_mask"),
            ]:
                chk([r[field] for r in arm_ps], [r[field] for r in ref_ps], c["paired_vs_explicit_mask"][arm][key], f"T4/{mode}/{arm}/{field}")

    t5 = res["Test5_R28_Room_Test_and_Phase_Order"]
    r24_ps = t5["R24_AB_ref"]["per_seed"]
    r28_ps = t5["R28_AB"]["per_seed"]
    for field in ("B_after_B", "A_after_B", "overall_acc", "within_B_collisions_of_2", "near_dup_collisions_of_8", "orphaned_registers"):
        chk([r[field] for r in r28_ps], [r[field] for r in r24_ps], t5["paired_R28_minus_R24"][field], f"T5/R28/{field}")

    return checked


def eval_t1_gate(t1: dict, arm: str) -> dict:
    """
    Programmatically evaluate the Test 1 point-estimate sufficiency gate.
    Gate criteria were pre-registered for `prune_dfg`, applied post-hoc to `prune_dg` and other fallback arms.
    Uses the lenient ndCol reading (`mean(ndCol - full) <= +0.5` collisions; verdicts identical under `<= +0.0625` fraction reading).
    """
    per_ov = {}
    all_pass = True
    noninf_ci_pass = True
    for ov in ("0.80", "0.90"):
        vs = t1["overlaps"][ov]["paired_vs_full_v2_2"][arm]
        dA = vs["A_after_B_arm_minus_full"]
        dB = vs["B_after_B_arm_minus_full"]
        dCol = vs["near_dup_col_arm_minus_full"]
        c_dA = dA["mean_diff"] >= -0.02 - 1e-12
        c_dB = dB["mean_diff"] >= -0.02 - 1e-12
        c_dCol = dCol["mean_diff"] <= 0.5 + 1e-12
        c_p = dA["perm_p_two_sided"] >= 0.05 - 1e-12
        ov_pass = bool(c_dA and c_dB and c_dCol and c_p)
        ci_noninf = bool(dA["boot_diff_ci_95"][0] >= -0.02 - 1e-12)
        if not ov_pass:
            all_pass = False
        if not ci_noninf:
            noninf_ci_pass = False
        per_ov[ov] = {
            "dA_ge_m002": c_dA,
            "dB_ge_m002": c_dB,
            "dCol_le_05": c_dCol,
            "perm_p_ge_005": c_p,
            "pass_ov": ov_pass,
            "ci_lo": dA["boot_diff_ci_95"][0],
            "noninf_ci_ge_m002": ci_noninf,
        }
    return {"pass_prereg_gate": all_pass, "noninf_ci_established": noninf_ci_pass, "by_ov": per_ov}


def main() -> None:
    before_hashes = {p: sha256_file(p) for p in UNTOUCHED_FILES}

    with open(RESULTS_PATH) as f:
        res = json.load(f)
    with open(ORIG_LOCK_PATH) as f:
        orig_lock = json.load(f)
    with open(RERUN_LOCK_PATH) as f:
        rerun_lock = json.load(f)

    # -------------------------------------------------------------------------
    # 0. Independently Recompute & Assert All Stored Primary Paired Statistics
    # -------------------------------------------------------------------------
    n_recomp_primary = verify_stored_primary_stats(res)

    # -------------------------------------------------------------------------
    # 1. Programmatic Provenance, Seed-Disjointness, & Hygiene Checks (P1-P5)
    # -------------------------------------------------------------------------
    orig_lines_all = [l.rstrip("\n") for l in open(ORIG_LOG_PATH)]
    rerun_lines_all = [l.rstrip("\n") for l in open(RERUN_LOG_PATH)]

    def split_log_lines(lines: list[str]) -> tuple[list[str], list[str]]:
        headers = []
        data = []
        for l in lines:
            s = l.strip()
            if s.startswith("[Test ") and "—" in s:
                headers.append(s)
            elif (
                s.startswith("[Test 6]")
                or s.startswith("[Test1 ")
                or s.startswith("[Test2 ")
                or s.startswith("[Test3a ")
                or s.startswith("[Test5 ")
                or s.startswith("[Open4 ")
                or s.startswith("[SF1 ")
            ):
                data.append(re.sub(r"main_pid=\d+, child_pid=\d+", "PID", s))
        return headers, data

    orig_hdrs, orig_data = split_log_lines(orig_lines_all)
    rerun_hdrs, rerun_data = split_log_lines(rerun_lines_all)
    assert orig_hdrs == rerun_hdrs, "Header mismatch between Run 1 and Run 2 logs!"
    assert orig_data == rerun_data, "Data line mismatch between Run 1 and Run 2 logs!"
    assert len(orig_hdrs) == 14 and len(orig_data) == 53

    # Programmatic seed-disjointness assertion across all prior fresh cohorts
    v21_seeds = [
        r["seed"]
        for r in json.load(open("/Users/parzival/workspace/foundation-scratch/su2_organism_v2_1/results.json"))["fresh"]["Q2_Stress"]["per_seed"]
    ]
    t2b_seeds = json.load(open("/Users/parzival/workspace/foundation-scratch/su2_pattern_sep/PREREG_LOCK.json"))["fresh_seeds"]
    t2c_seeds = json.load(open("/Users/parzival/workspace/foundation-scratch/su2_pattern_sep_ablation/PREREG_LOCK.json"))["fresh_seeds"]
    p3_seeds = list(res["fresh_seeds"])
    assert p3_seeds == orig_lock["fresh_seeds"] == rerun_lock["fresh_seeds"]
    prior_all = set(v21_seeds) | set(t2b_seeds) | set(t2c_seeds)
    assert len(prior_all & set(p3_seeds)) == 0, f"Seed overlap detected: {prior_all & set(p3_seeds)}"
    assert len(set(v21_seeds) & set(t2b_seeds)) == 0 and len(set(t2b_seeds) & set(t2c_seeds)) == 0

    # Unified diff between the two lock JSONs
    orig_lock_txt = open(ORIG_LOCK_PATH).read().splitlines(keepends=True)
    rerun_lock_txt = open(RERUN_LOCK_PATH).read().splitlines(keepends=True)
    lock_diff_str = "".join(
        difflib.unified_diff(
            orig_lock_txt,
            rerun_lock_txt,
            fromfile="PREREG_LOCK_orig_184034Z.json",
            tofile="PREREG_LOCK.json",
            n=2,
        )
    )

    # Read-only git log WITH committer ISO timestamps (R3)
    lean_repo = "/Users/parzival/workspace/foundation-lean-integrate2"
    orig_lean_head = orig_lock["read_only_snapshot_at_lock"]["git_repos"][lean_repo]["head"]
    rerun_lean_head = rerun_lock["read_only_snapshot_at_lock"]["git_repos"][lean_repo]["head"]
    lean_log_out = subprocess.run(
        ["git", "-C", lean_repo, "log", "--format=%h %cI %s", f"{orig_lean_head[:9]}..{rerun_lean_head[:9]}"],
        capture_output=True, text=True, check=True,
    ).stdout.strip()

    # Dynamic UTC mtime of su2_organism_v2_1/__pycache__ (no hardcoded string!)
    v21_pycache_dir = "/Users/parzival/workspace/foundation-scratch/su2_organism_v2_1/__pycache__"
    v21_pycache_exists = os.path.isdir(v21_pycache_dir)
    v21_pycache_files = sorted(os.listdir(v21_pycache_dir)) if v21_pycache_exists else []
    v21_pycache_mtime_utc = (
        datetime.datetime.fromtimestamp(os.stat(v21_pycache_dir).st_mtime, tz=datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        if v21_pycache_exists else None
    )
    v21_py_sha_lock = orig_lock["read_only_snapshot_at_lock"]["scratch_files_sha256"][
        "/Users/parzival/workspace/foundation-scratch/su2_organism_v2_1/su2_organism.py"
    ]
    v21_py_sha_now = sha256_file("/Users/parzival/workspace/foundation-scratch/su2_organism_v2_1/su2_organism.py")
    assert v21_py_sha_lock == v21_py_sha_now

    # Determine which run window the __pycache__ mtime falls in dynamically
    prov = res["provenance"]
    run1_start_utc = "2026-11-25T18:40:45Z"
    run2_start_utc = prov["started_utc"]
    run2_end_utc = prov["finished_utc"]
    if v21_pycache_mtime_utc is None:
        pycache_window = "absent"
    elif run1_start_utc <= v21_pycache_mtime_utc < run2_start_utc:
        pycache_window = f"Run 1 window (`{run1_start_utc}` .. `{rerun_lock['locked_at_utc']}`)"
    elif run2_start_utc <= v21_pycache_mtime_utc <= run2_end_utc:
        pycache_window = f"Run 2 window (`{run2_start_utc}` .. `{run2_end_utc}`)"
    else:
        pycache_window = "outside Run 1/Run 2 windows"

    # -------------------------------------------------------------------------
    # 2. Extract & Recompute Derived Contrasts Directly from results.json
    # -------------------------------------------------------------------------
    t1 = res["Test1_Joint_Pairwise_Pruning_and_SensoryMu"]
    t2 = res["Test2_True_InConflict_Shared_SameAction_Revision"]
    t3a = res["Test3a_Steelmanned_Fixed_Threshold_Sweep"]
    t3b = res["Test3b_Yoked_Reward_Control_Open4"]
    t4 = res["Test4_Graded_Input_SF1_Stress_Test"]
    t5 = res["Test5_R28_Room_Test_and_Phase_Order"]
    t6 = res["Test6_StateLevel_M3_Differential_Parity"]

    # Test 1 gate booleans + direct post-hoc prune_dg vs prune_dfg contrast
    t1_gates = {
        arm: eval_t1_gate(t1, arm)
        for arm in ["prune_dfg", "prune_df", "prune_dg", "prune_fg", "full_minus_sensory_mu", "freeze_theta"]
    }
    assert t1_gates["prune_dg"]["pass_prereg_gate"] is True
    assert t1_gates["prune_dg"]["noninf_ci_established"] is False
    assert t1_gates["prune_dfg"]["pass_prereg_gate"] is False
    assert t1_gates["prune_df"]["pass_prereg_gate"] is False
    assert t1_gates["prune_fg"]["pass_prereg_gate"] is False

    dg_vs_dfg = {}
    for ov in ("0.80", "0.90"):
        dg_a2 = [r["A_after_B"] for r in t1["overlaps"][ov]["arms"]["prune_dg"]["per_seed"]]
        dfg_a2 = [r["A_after_B"] for r in t1["overlaps"][ov]["arms"]["prune_dfg"]["per_seed"]]
        dg_vs_dfg[ov] = exact_sign_flip_perm(dg_a2, dfg_a2)
    assert abs(dg_vs_dfg["0.90"]["mean_diff"] - (69.0 / 1440.0)) < 1e-12
    assert abs(dg_vs_dfg["0.90"]["p_two_sided"] - (8.0 / 1024.0)) < 1e-12
    assert dg_vs_dfg["0.90"]["n_pos"] == 8 and dg_vs_dfg["0.90"]["n_neg"] == 0 and dg_vs_dfg["0.90"]["n_tie"] == 2

    sub_f = t1["overlaps"]["0.90"]["arms"]["full_v2_2"]["summary"]["subtype_acc_after_B"]
    sub_dg = t1["overlaps"]["0.90"]["arms"]["prune_dg"]["summary"]["subtype_acc_after_B"]
    sub_dfg = t1["overlaps"]["0.90"]["arms"]["prune_dfg"]["summary"]["subtype_acc_after_B"]
    # Exact contribution of A_cross_dup_0_3 (4 of 12 A cues = 1/3 weight) to dg - dfg A2 diff
    cross_contrib = (sub_dg["A_cross_dup_0_3"]["mean"] - sub_dfg["A_cross_dup_0_3"]["mean"]) / 3.0
    within_contrib = (sub_dg["A_within_dup_4_7"]["mean"] - sub_dfg["A_within_dup_4_7"]["mean"]) / 3.0
    cross_share_pct = 100.0 * cross_contrib / dg_vs_dfg["0.90"]["mean_diff"]
    assert abs((cross_contrib + within_contrib) - dg_vs_dfg["0.90"]["mean_diff"]) < 1e-9

    # Test 2 three-way breakdown + post-hoc Fisher exact test
    t2_full_ps = t2["arms"]["full_v2_2"]["per_seed"]
    t2_dfg_ps = t2["arms"]["prune_dfg"]["per_seed"]
    t2_v21_ps = t2["arms"]["v2_1_baseline"]["per_seed"]

    clean_splits = sum(1 for r in t2_full_ps if r["split_after_rev"] and r["partner_after_rev"] >= 0.99)
    harmful_splits = sum(1 for r in t2_full_ps if r["split_after_rev"] and r["partner_after_rev"] < 0.5)
    overwrites = sum(1 for r in t2_full_ps if not r["split_after_rev"])
    assert (clean_splits, harmful_splits, overwrites) == (3, 2, 5)

    older_kept = sum(1 for r in t2_full_ps if r["c_star"] < 12 and r["partner_after_rev"] >= 0.99)
    older_lost = sum(1 for r in t2_full_ps if r["c_star"] < 12 and r["partner_after_rev"] < 0.5)
    recent_kept = sum(1 for r in t2_full_ps if r["c_star"] >= 12 and r["partner_after_rev"] >= 0.99)
    recent_lost = sum(1 for r in t2_full_ps if r["c_star"] >= 12 and r["partner_after_rev"] < 0.5)
    assert (older_kept, older_lost, recent_kept, recent_lost) == (3, 0, 0, 7)
    _, t2_fisher_p = fisher_exact([[older_kept, older_lost], [recent_kept, recent_lost]], alternative="two-sided")
    assert abs(t2_fisher_p - (1.0 / 120.0)) < 1e-12

    rpm_vals = [r["reg_pos_match_before_rev"] for r in t2_full_ps]
    rpm_mean = float(np.mean(rpm_vals))
    rpm_sd = float(np.std(rpm_vals, ddof=1))
    rpm_min, rpm_max = float(min(rpm_vals)), float(max(rpm_vals))

    # Test 3b unconfounded post-hoc contrast & yoked donor-vs-true mean gaps
    r20_dfg_recs = t3b["regimes"]["R20_ov080"]["arms"]["prune_dfg"]["per_seed"]
    r20_f85_recs = t3b["regimes"]["R20_ov080"]["arms"]["fixed_085_poskey"]["per_seed"]
    r20_dfg_vs_f85_ov = exact_sign_flip_perm(
        [r["overall_acc"] for r in r20_dfg_recs], [r["overall_acc"] for r in r20_f85_recs]
    )
    r20_dfg_vs_f85_B2 = exact_sign_flip_perm(
        [r["B_after_B"] for r in r20_dfg_recs], [r["B_after_B"] for r in r20_f85_recs]
    )
    assert r20_dfg_vs_f85_ov["n_pos"] == 10 and abs(r20_dfg_vs_f85_ov["p_two_sided"] - 2.0 / 1024.0) < 1e-12
    assert r20_dfg_vs_f85_B2["n_pos"] == 9 and r20_dfg_vs_f85_B2["n_neg"] == 1 and abs(r20_dfg_vs_f85_B2["p_two_sided"] - 4.0 / 1024.0) < 1e-12

    yoked_gaps = {}
    for reg in ("R24_ov080", "R20_ov080"):
        yps = t3b["regimes"][reg]["arms"]["full_yoked_reward"]["per_seed"]
        yoked_gaps[reg] = {
            "A": float(np.mean([r["yoked_reward_rate_A"] - r["true_train_reward_rate_A"] for r in yps])),
            "B": float(np.mean([r["yoked_reward_rate_B"] - r["true_train_reward_rate_B"] for r in yps])),
        }

    r20_full_vs_yok = t3b["regimes"]["R20_ov080"]["paired_tests"]["full_v2_2_minus_full_yoked_reward"]
    r20_ov_pass = r20_full_vs_yok["overall_acc"]["perm_p_two_sided"] < 0.01
    r20_B2_pass = r20_full_vs_yok["B_after_B"]["perm_p_two_sided"] < 0.01
    r20_conj_pass = bool(r20_ov_pass and r20_B2_pass)
    assert r20_ov_pass is True and r20_B2_pass is False and r20_conj_pass is False

    # Test 4 dynamic maxima & CI-crossing count across ALL 5 conditions (R2)
    t4_modes = list(t4["conditions"].keys())
    t4_fail_flags = {m: t4["conditions"][m]["fixed_115_fails_prereg_equiv"] for m in t4_modes}
    assert all(v is False for v in t4_fail_flags.values())
    t4_min_site_agr = min(
        t4["conditions"][m]["arms"]["j_local_amp_no_mask"]["summary"]["amp_diag_agg"]["settle_site_agreement_rate"]
        for m in t4_modes
    )
    t4_max_abs_dA2 = max(
        abs(t4["conditions"][m]["paired_vs_explicit_mask"]["j_local_amp_no_mask"]["A_after_B_arm_minus_mask"]["mean_diff"])
        for m in t4_modes
    )
    t4_max_abs_dB2 = max(
        abs(t4["conditions"][m]["paired_vs_explicit_mask"]["j_local_amp_no_mask"]["B_after_B_arm_minus_mask"]["mean_diff"])
        for m in t4_modes
    )
    t4_ci_cross_modes = []
    for m in t4_modes:
        cA = t4["conditions"][m]["paired_vs_explicit_mask"]["j_local_amp_no_mask"]["A_after_B_arm_minus_mask"]["boot_diff_ci_95"]
        cB = t4["conditions"][m]["paired_vs_explicit_mask"]["j_local_amp_no_mask"]["B_after_B_arm_minus_mask"]["boot_diff_ci_95"]
        if (cA[0] < -0.03 or cA[1] > 0.03) or (cB[0] < -0.03 or cB[1] > 0.03):
            t4_ci_cross_modes.append(m)
    assert t4_ci_cross_modes == ["nominal_1x", "graded_u025_100", "masked_noise_035"]

    # Test 5 orphan-reduction check (R4)
    assert t5["R28_AB"]["summary"]["orphaned_registers"]["mean"] >= t5["R24_AB_ref"]["summary"]["orphaned_registers"]["mean"]
    r24_colliding = [
        (r["seed"], r["B_after_B"])
        for r in t5["R24_AB_ref"]["per_seed"]
        if r["near_dup_collisions_of_8"] > 0
    ]
    r24_nd_tot = sum(r["near_dup_collisions_of_8"] for r in t5["R24_AB_ref"]["per_seed"])
    r28_nd_tot = sum(r["near_dup_collisions_of_8"] for r in t5["R28_AB"]["per_seed"])
    assert r24_nd_tot == 4 and r28_nd_tot == 0

    # -------------------------------------------------------------------------
    # 3. Render REPORT.md Deterministically From Computed Values
    # -------------------------------------------------------------------------
    t1_90 = t1["overlaps"]["0.90"]
    t1_80 = t1["overlaps"]["0.80"]
    dfg_90_vs = t1_90["paired_vs_full_v2_2"]["prune_dfg"]["A_after_B_arm_minus_full"]
    df_90_vs = t1_90["paired_vs_full_v2_2"]["prune_df"]["A_after_B_arm_minus_full"]
    dg_90_vs = t1_90["paired_vs_full_v2_2"]["prune_dg"]["A_after_B_arm_minus_full"]
    fg_90_vs = t1_90["paired_vs_full_v2_2"]["prune_fg"]["A_after_B_arm_minus_full"]
    mu_90_vs = t1_90["paired_vs_full_v2_2"]["full_minus_sensory_mu"]["A_after_B_arm_minus_full"]
    frz_90_vs = t1_90["paired_vs_full_v2_2"]["freeze_theta"]["A_after_B_arm_minus_full"]
    r24_full_vs_yok = t3b["regimes"]["R24_ov080"]["paired_tests"]["full_v2_2_minus_full_yoked_reward"]

    g_ad = t4["conditions"]["graded_u025_100"]["arms"]["j_local_amp_no_mask"]["summary"]["amp_diag_agg"]
    g_ad_mask = t4["conditions"]["graded_u025_100"]["arms"]["full_v2_2_explicit_mask"]["summary"]["amp_diag_agg"]
    g_ad_rel = t4["conditions"]["graded_u025_100"]["arms"]["j_rel_amp_045_secondary"]["summary"]["amp_diag_agg"]
    m_ad_rel = t4["conditions"]["masked_noise_035"]["arms"]["j_rel_amp_045_secondary"]["summary"]["amp_diag_agg"]
    g05_ad_rel = t4["conditions"]["gain_05x"]["arms"]["j_rel_amp_045_secondary"]["summary"]["amp_diag_agg"]
    n_ad = t4["conditions"]["nominal_1x"]["arms"]["j_local_amp_no_mask"]["summary"]["amp_diag_agg"]
    g_vA = t4["conditions"]["graded_u025_100"]["paired_vs_explicit_mask"]["j_local_amp_no_mask"]["A_after_B_arm_minus_mask"]
    g_vB = t4["conditions"]["graded_u025_100"]["paired_vs_explicit_mask"]["j_local_amp_no_mask"]["B_after_B_arm_minus_mask"]

    f80_sm = t1_80["arms"]["full_v2_2"]["summary"]
    f90_sm = t1_90["arms"]["full_v2_2"]["summary"]
    t3a_f85_90_dfg = t3a["overlaps"]["0.90"]["paired_vs_prune_dfg"]["fixed_085_poskey"]
    t3a_f90_90_dfg = t3a["overlaps"]["0.90"]["paired_vs_prune_dfg"]["fixed_090_poskey"]
    t3a_f85_90_ful = t3a["overlaps"]["0.90"]["paired_vs_full_v2_2"]["fixed_085_poskey"]

    L: list[str] = []

    L.append("# Promotion Packet 3: Reduced Sufficient `v2.3-dg` Confirmatory Gate (`su2_pattern_sep_v2_3/`)\n")
    L.append(
        f"**Directory:** `{BASE_DIR}/`  \n"
        f"**Cohort:** Brand-new unused fresh seeds `231–240` (`n = 10`, paired stimuli across all arms)  \n"
        f"**Target Audit:** All 6 closing items from Opus 5.5's Track 2c audit (`opus55_track2c_ablation.md`, lines 137–145), all 8 round-1 MUST-FIX repairs (`opus55_packet3_v23.md`), and all round-2 sign-off repairs (`R1–R6`, lint asserts, §6–§7 in `opus55_packet3_v23_v2.md`, Option 4(a))  \n"
        f"**Philosophy & Framing:** Pure SU(2) quaternion coherence physics and manifold geometry (zero neural networks, zero gradient descent).  \n"
        f"**Generation:** Programmatically rendered from `results.json` and both lock files by `generate_report.py` with independent recomputation of all `{n_recomp_primary}` stored primary paired permutation tests and automated markdown/reconciliation lint assertions (`EXIT=0`).\n"
    )

    # §7 Promotable Claim for project-89/Foundation (with Opus 5.5's exact 3 round-2 edits!)
    L.append("## Promotable Claim for `project-89/Foundation` (Option 4(a), Scope-Exact)\n")
    L.append(
        "> **SU(2) organism pattern separation: confirmed on one fresh cohort (seeds 231–240, n = 10, paired, exact 2¹⁰ sign-flip tests).** Q2-Stress (24 cues, two phases, near-duplicate overlap 0.80/0.90, R = 24) and Open #4 (R = 24/20), drive-derived sensory mask unless stated.\n"
        "> 1. **Reduction.** Removing `carve_only_uncommitted` and `mismatch_ep_scale` from v2.2 (\"v2.3-dg\") showed no detected loss in `A_after_B`: −0.008 [−0.024, 0.000] at ov 0.80 and −0.003 [−0.020, +0.010] at ov 0.90. It passed the pre-registered point-estimate sufficiency gate, but non-inferiority at −0.02 is not established. Also removing `repel_lr` failed the gate at ov 0.90 (−0.051; raw p 0.023, Holm 0.094). v2.3-dg beat it on 8/8 informative seeds (post-hoc, p 0.008). v2.3-dg is a sufficient reduced configuration; it has not been shown to be minimal.\n"
        "> 2. **Adaptive thresholds (v2.2).** Freezing the reward-adapted per-register thresholds collapses `A_after_B` at ov 0.90 (0.978 → 0.595, Holm p 0.012) (freezing θ at 0.55 also silences the selectivity penalty). None of four fixed thresholds {0.85, 0.90, 0.93, 0.96} (with `pos_key_lr` on) matched adaptive v2.2 at both overlaps. At ov 0.90 the best one (0.85) trails v2.2 by 0.094 overall (p 0.004), and trails the matched-background adaptive arm by 0.066 (p 0.014).\n"
        "> 3. **Reward contingency (v2.2).** Giving the pattern-separation plasticity a yoked donor reward stream lowers the action-selectivity index from 0.875 to 0.250 (R 24) and from 0.875 to −0.025 (R 20), p 0.002 each, and lowers overall accuracy at R 20 by 0.082 (p 0.002). Answer EP keeps the true reward sign, but mismatch damping follows the yoked stream. The pre-registered R 20 `B_after_B` endpoint was not met (p 0.070).\n"
        "> 4. **Parity.** The kernel's v2.1-compatible branch is bit-identical (`np.array_equal`) to frozen v2.1 on Q, `key_weight`, q, and `bells` through init, World A, World B, and revision (seeds 201 and 231; in-process and in a spawned child).\n"
        ">\n"
        "> **Open limitations (measured on v2.2, not yet on v2.3-dg):**\n"
        "> - Revising one twin of a shared register keeps the partner on 3/10 seeds (v2.1: 0/10; p 0.25). All three were revisions of the older twin (3/3 vs 0/7; twin chosen at random; post-hoc Fisher p ≈ 0.008). The mechanism has not been ablated.\n"
        "> - Local `|q_s| > 1.15` gating passed the pre-registered mask-equivalence criterion in all five input conditions (point estimates; CIs cross ±0.03 in 3/5 conditions), falsifying the pre-registered failure prediction. Under graded drive, post-hoc settle-vector agreement is 0.886 with 2,868 missed sites. Its dependence on `sensory_mu = −0.35` is untested.\n"
        "> - With zero spare registers (R 24), last-phase collisions occur (0.4 of 8 near-duplicate pairs). R 28 removed all of them (0/80) and repaired all three affected seeds (p 0.25, underpowered); orphaned registers did not fall (0.40 → 0.50), contrary to the pre-registered prediction.\n"
    )

    # -------------------------------------------------------------------------
    # Executive Summary Table (ZERO unescaped pipes inside any cell!)
    # -------------------------------------------------------------------------
    L.append("## Executive Summary & Verdicts Across All 6 Opus Checks\n")
    L.append(
        "Primary paired inference uses exact $2^{10} = 1024$ two-sided sign-flip permutation tests (exact under ties and zeros); "
        "Holm–Bonferroni adjustment is applied across each test/overlap family of pre-registered `A_after_B` contrasts; "
        "SciPy Wilcoxon p-values are reported as secondary and are **approximate under ties/zeros**. "
        "Pre-registered endpoints, locked-runner secondary diagnostics, and truly post-hoc analyses are distinguished explicitly throughout. "
        "**Scope discipline (Option 4(a)):** `v2.3-dg` (`prune_dg`) was tested in Test 1 ONLY; all Test 2, Test 3b, Test 4, and Test 5 measurements apply strictly to `full_v2_2` (and `prune_dfg` where explicitly run).\n"
    )
    L.append("| # | Opus 5.5 Check | Scope Tested | Verdict | Headline Finding (Fresh `231–240`, `n = 10`; Raw + Holm `p`) |")
    L.append("|---|---|---|---|---|")
    L.append(
        f"| **1** | **Joint & Pairwise Pruning (`v2.3-dg`) + `sensory_mu` + `freeze_theta`** | `v2.2`, `prune_*`, `-μ`, `freeze_theta` | **MIXED — `prune_dfg` REJECTED; `v2.3-dg` PASSES point-estimate gate** | "
        f"`prune_dfg` fails pre-registered `-0.02` margin at `ov=0.90` (`A2 = {t1_90['arms']['prune_dfg']['summary']['A_after_B']['mean']:.3f}`, {t1_90['arms']['prune_dfg']['pass_A_after_B_ge_090']} ≥ 0.90, `ΔA2 = {dfg_90_vs['mean_diff']:+.4f}`, raw `p = {fmt_p(dfg_90_vs['perm_p_two_sided'])}`, Holm `p = {fmt_p(dfg_90_vs['perm_p_holm'])}`); "
        f"`prune_df` (`ΔA2 = {df_90_vs['mean_diff']:+.4f}`, raw `p = {fmt_p(df_90_vs['perm_p_two_sided'])}`, Holm `p = {fmt_p(df_90_vs['perm_p_holm'])}`) and `prune_fg` (`ΔA2 = {fg_90_vs['mean_diff']:+.4f}`, raw `p = {fmt_p(fg_90_vs['perm_p_two_sided'])}`, Holm `p = {fmt_p(fg_90_vs['perm_p_holm'])}`) also fail the `-0.02` margin. "
        f"Reduced sufficient **`v2.3-dg` (`prune_dg`)** passes the gate (criteria pre-registered for `prune_dfg`, applied post-hoc to `prune_dg`: `ov=0.90` `ΔA2 = {dg_90_vs['mean_diff']:+.4f}`, raw/Holm `p = {fmt_p(dg_90_vs['perm_p_two_sided'])}`; non-inferiority at `-0.02` NOT established by CIs) and beats `prune_dfg` directly on `8/8` non-tied seeds (`{dg_vs_dfg['0.90']['mean_diff']:+.4f}`, **post-hoc** `p = {fmt_p(dg_vs_dfg['0.90']['p_two_sided'])}`). "
        f"`sensory_mu = +1.0` shows no accuracy loss under drive-derived mask (`ov=0.90` `ΔA2 = {mu_90_vs['mean_diff']:+.4f}`, raw `p = {fmt_p(mu_90_vs['perm_p_two_sided'])}`, Holm `p = {fmt_p(mu_90_vs['perm_p_holm'])}`; SF1 interaction untested). "
        f"`freeze_theta` collapses at `ov=0.90` (`ΔA2 = {frz_90_vs['mean_diff']:+.4f}`, raw `p = {fmt_p(frz_90_vs['perm_p_two_sided'])}`, Holm `p = {fmt_p(frz_90_vs['perm_p_holm'])}`). |"
    )
    L.append(
        f"| **2** | **TRUE In-Conflict Revision of a *Shared* Same-Action Pair** | `v2.2`, `prune_dfg`, `v2.1` *(not `v2.3-dg`)* | **PARTIAL / ASYMMETRIC FAILURE (`3/10` clean, `p = 0.25`)** | "
        f"On Open #4 (`R=24`), `10/10` seeds had a shared same-action cross-AB pair. `v2.2` (and identically `prune_dfg`): **clean split `3/10`** (`partner_after = 1.000`), **harmful split evicting absent partner `2/10`** (`partner_after = 0.000`), **overwrite in place `5/10`** (`partner_after = 0.000`). Overall `partner_drop = 0.700 ± 0.483` (`p = 0.2500` vs `v2.1`). "
        f"Stratified (**post-hoc**): `3/3` older World-A twin revisions kept partner vs `0/7` recent World-B twin revisions (two-sided Fisher `p = {fmt_p(t2_fisher_p)}`). Unrelated cues: `worst_drop_excl_partner = 0.025` vs `0.150` in `v2.1` (`p = 0.0938`). |"
    )
    L.append(
        f"| **3a** | **Steelmanned Fixed-Threshold Sweep `{{0.85, 0.90, 0.93, 0.96}}` (`pos_key_lr=0.22` ON)** | `v2.2`, `prune_dfg`, 4 fixed arms | **PASS over tested grid `{{0.85, 0.90, 0.93, 0.96}}`** | "
        f"Matched-background (`prune_dfg`) lead comparison at `ov=0.90`: `fixed_085 - prune_dfg` `ΔA2 = {t3a_f85_90_dfg['A_after_B_arm_minus_dfg']['mean_diff']:+.4f}` (`p = {fmt_p(t3a_f85_90_dfg['A_after_B_arm_minus_dfg']['perm_p_two_sided'])}`), `Δoverall = {t3a_f85_90_dfg['overall_acc_arm_minus_dfg']['mean_diff']:+.4f}` (`p = {fmt_p(t3a_f85_90_dfg['overall_acc_arm_minus_dfg']['perm_p_two_sided'])}`); "
        f"`fixed_090 - prune_dfg` `Δoverall = {t3a_f90_90_dfg['overall_acc_arm_minus_dfg']['mean_diff']:+.4f}` (`p = {fmt_p(t3a_f90_90_dfg['overall_acc_arm_minus_dfg']['perm_p_two_sided'])}`). "
        f"Vs `full_v2_2` at `ov=0.90`: best tested fixed (`0.85`) trails by `ΔA2 = {t3a_f85_90_ful['A_after_B_arm_minus_full']['mean_diff']:+.4f}` (raw `p = {fmt_p(t3a_f85_90_ful['A_after_B_arm_minus_full']['perm_p_two_sided'])}`, Holm `p = {fmt_p(t3a_f85_90_ful['A_after_B_arm_minus_full']['perm_p_holm'])}`), `Δoverall = {t3a_f85_90_ful['overall_acc_arm_minus_full']['mean_diff']:+.4f}` (`p = {fmt_p(t3a_f85_90_ful['overall_acc_arm_minus_full']['perm_p_two_sided'])}`); `0.90/0.93/0.96` exhaust `20.3–24.0` registers in World A (`B2 = 0.753 → 0.182`, `p = 0.00195`). Untested `0.86–0.89` gap and unswept maturity gate (`220×`) disclosed. |"
    )
    L.append(
        f"| **3b** | **Yoked-Reward Control on Open #4 (`R=24` & `R=20`)** | `v2.2`, `yoked`, `prune_dfg`, `fixed_085` *(not `v2.3-dg`)* | **PARTIAL PASS (`overall` & `R24 sel_idx` pass; `R=20 B2 p = 0.0703` misses `<0.01` gate)** | "
        f"`R=24`: `sel_idx +0.875 → +0.250` (`p = {fmt_p(r24_full_vs_yok['selectivity_index']['perm_p_two_sided'])}`); `v2.2` ties `fixed_085` on accuracy (`1.000`). "
        f"`R=20`: `sel_idx +0.875 → -0.025` (descriptive, `p = {fmt_p(r20_full_vs_yok['selectivity_index']['perm_p_two_sided'])}`), `overall 0.980 → 0.899` (`Δ = {r20_full_vs_yok['overall_acc']['mean_diff']:+.4f}`, `p = {fmt_p(r20_full_vs_yok['overall_acc']['perm_p_two_sided'])}`), but **`B_after_B` `Δ = {r20_full_vs_yok['B_after_B']['mean_diff']:+.4f}` (`p = {fmt_p(r20_full_vs_yok['B_after_B']['perm_p_two_sided'])}`) misses the `<0.01` conjunction target**. "
        f"Confound disclosed: yoked donor gates `mismatch_ep_scale` magnitude on Answer EP. Cleanest unconfounded `R=20` contrast (**post-hoc**): `prune_dfg - fixed_085` `Δoverall = {r20_dfg_vs_f85_ov['mean_diff']:+.4f}` (`10/10`, `p = {fmt_p(r20_dfg_vs_f85_ov['p_two_sided'])}`). |"
    )
    # R2: ZERO unescaped pipes in exec-summary row 4, dynamic maxima over all 5 conditions, 3/5 CI-crossing disclosure!
    L.append(
        f"| **4** | **Graded-Input, Masked-Noise & Gain-Scaled SF1 Stress Test** | `v2.2` only *(not `v2.3-dg`)* | **PRE-REGISTERED FAILURE PREDICTION FALSIFIED (`5/5` pass point-estimate equiv.)** | "
        f"`fixed_115_fails_prereg_equiv = false` in **`5/5`** conditions across all regimes (min settle per-site agreement `= {t4_min_site_agr:.5f}`, max abs `ΔA2 = {t4_max_abs_dA2:.4f}`, max abs `ΔB2 = {t4_max_abs_dB2:.4f}`; bootstrap 95% CIs cross `±0.03` in **`{len(t4_ci_cross_modes)}/5`** conditions: `{', '.join(t4_ci_cross_modes)}`, so equivalence is point-estimate only). "
        f"Locked-runner secondary diagnostics under graded `U[0.25,1.0]·6`: `{g_ad['settle_false_neg_sites']:,}` FN sites (`{100.0 * g_ad['settle_false_neg_sites'] / g_ad['settle_site_total_checks']:.2f}%`), settle 16-site vector agreement `{g_ad['settle_vec_agreement_rate']:.4f}`, step-vector agreement `{g_ad['comp_step_vec_agreement_mean']:.4f}`, censored mean first-agree step `{g_ad['comp_mean_first_vec_agree_step']:.2f}` (`==75` never-agree calls mixed with ramps; censoring fraction unidentified). Secondary `0.45·max‖q_s‖` fails on masked noise (`vec = {m_ad_rel['settle_vec_agreement_rate']:.4f}`) and `0.5×` gain (`vec = {g05_ad_rel['settle_vec_agreement_rate']:.4f}`). |"
    )
    # R4: Honest PARTIAL verdict on Test 5 (pre-registered orphan reduction NOT met!)
    L.append(
        f"| **5** | **`R=28` Room Test & Reversed `B->A` Phase Order (`ov=0.80`)** | `v2.2` only *(not `v2.3-dg`)* | **PARTIAL — collisions → `0/80` and `B2 → 1.000` as predicted (`p = 0.25`, underpowered); pre-registered orphan reduction NOT met (`0.40 → 0.50`)** | "
        f"`R=28` (4 spare regs) removes all collisions across `10/10` seeds (`{r28_nd_tot}/80` vs `{r24_nd_tot}/80` in `R=24`, `B2 = 1.000` on `10/10` seeds; `ΔB2 = {t5['paired_R28_minus_R24']['B_after_B']['mean_diff']:+.4f}`, `p = {fmt_p(t5['paired_R28_minus_R24']['B_after_B']['perm_p_two_sided'])}` because `7/10` seeds are at ceiling in `R=24`), **but orphaned registers rose `0.40 → 0.50`**, missing the pre-registered orphan-reduction sub-prediction. Reversed `R=24 B→A` drops `within_B_col` to `0.00/2` and shifts collisions to World A (`within_A = 0.10/2`, `cross_AB = 0.20/4`). |"
    )
    L.append(
        f"| **6** | **True State-Level `np.array_equal` Differential Parity (Opus M3)** | `v2.1`-compat branch + `v2.2` child proc | **100% BIT-EXACT PASS** | "
        f"`np.array_equal == True` (`max_abs_diff = 0.000e+00`) against read-only frozen `su2_organism_v2_1/su2_organism.py` on `Q`, `key_weight`, `q`, `bells` across `init`, `World A`, `World B`, `Revision` (`seed 201`, fresh `seed 231` main & child proc `pid={t6['seed_fresh_child_v23base_vs_frozen_v21']['got_pid']}` vs `{t6['seed_fresh_child_v23base_vs_frozen_v21']['ref_pid']}`), plus `full_v2_2` child vs main across all 7 state arrays. |"
    )
    L.append("")

    # -------------------------------------------------------------------------
    # 1. Provenance, Lock Transparency, Seed Disjointness & Post-Hoc Inventory
    # -------------------------------------------------------------------------
    lean_log_indented = textwrap.indent(lean_log_out, "    ")
    lock_diff_indented = textwrap.indent(lock_diff_str.rstrip(), "    ")

    L.append("## 1. Provenance, Lock Transparency, Seed Disjointness & Analysis Inventory (P1–P5)\n")
    L.append(
        f"- **True pre-registration (`PREREG_LOCK_orig_184034Z.json`):** Written at `{orig_lock['locked_at_utc']}` "
        f"(`lock_sha256 = {before_hashes[ORIG_LOCK_PATH]}`) strictly **before** any fresh seed `231–240` was executed.\n"
        f"  - `su2_organism_v23.py` SHA-256: `{orig_lock['files_sha256']['su2_organism_v23.py']}` (unchanged across Run 1 and Run 2)\n"
        f"  - Original `run_v23_confirmatory.py` SHA-256: `{orig_lock['files_sha256']['run_v23_confirmatory.py']}`\n"
        f"- **Post-visibility rerun lock (`PREREG_LOCK.json`):** Written at `{rerun_lock['locked_at_utc']}` "
        f"(`lock_sha256 = {before_hashes[RERUN_LOCK_PATH]}`) **after** Run 1's full stdout summary (`fresh_run_orig_184034Z.log`) was visible. "
        f"It is a **rerun lock**, NOT an independent pre-registration.\n"
        f"- **P1 — Reconciled `foundation-lean-integrate2` commit sequence (with committer ISO timestamps):**\n"
        f"  - At `18:40:34Z` (`PREREG_LOCK_orig_184034Z.json`): HEAD = `{orig_lean_head}`.\n"
        f"  - Two commits were added to `foundation-lean-integrate2` by an external Lean agent between the `18:40:34Z` lock and the `19:41:14Z` rerun lock (`git log --format='%h %cI %s' {orig_lean_head[:9]}..{rerun_lean_head[:9]}`):\n"
        f"\n    ```text\n{lean_log_indented}\n    ```\n\n"
        f"  - Run 1 started at `{run1_start_utc}` (per `fresh_run_orig_184034Z.log`) and exited at `19:39:40Z` (per orchestrator task-completion timestamp; not printed inside the stdout log) on line 1936's `assert ro_before == ro_after` when `9a811025e` (`12:39:53-07:00`) advanced `foundation-lean-integrate2` HEAD past `{orig_lean_head[:9]}` (the ~13s difference reflects host orchestrator vs git committer clock/amend timing); `2be72ef75` (`12:40:31-07:00`) landed 43s before our `19:41:14Z` rerun lock. Run 2 (`{run2_start_utc} → {run2_end_utc}`, `{prov['total_wall_s']:.2f}s`) finished with `read_only_scratch_files_unchanged = {prov['read_only_scratch_files_unchanged']}` and `read_only_git_repos_unchanged = {prov['read_only_git_repos_unchanged']}`.\n"
        f"- **P2 — Runner overwrite disclosure & exact lock-JSON diff:**\n"
        f"  - **Honest disclosure:** The original `run_v23_confirmatory.py` (`sha256 = {orig_lock['files_sha256']['run_v23_confirmatory.py']}`) was **overwritten in place** to create the rerun runner (`sha256 = {rerun_lock['files_sha256']['run_v23_confirmatory.py']}`), so the original `.py` file is not separately archived on disk. The only edit made was replacing lines 1935–1955's combined `assert ro_before == ro_after` with `assert scratch_unchanged` plus separate `read_only_scratch_files_unchanged`, `read_only_git_repos_unchanged`, and `original_pre_touch_*` metadata fields in `provenance` (zero changes to `su2_organism_v23.py`, arms, worlds, RNG streams, or test logic).\n"
        f"  - **Exact unified diff between `PREREG_LOCK_orig_184034Z.json` and `PREREG_LOCK.json`** (only 3 lines differ: `locked_at_utc`, runner hash, and external Lean repo HEAD):\n"
        f"\n    ```diff\n{lock_diff_indented}\n    ```\n\n"
        f"- **P3 — Log-parity qualification:** Comparing `fresh_run_orig_184034Z.log` vs `fresh_run.log` shows **`{len(orig_data)}/{len(orig_data)}` printed metric lines + `{len(orig_hdrs)}/{len(orig_hdrs)}` constant section headers (`67/67` total)** match character-for-character at printed precision (3 decimals; 4 decimals for SF1 rates, excluding OS PIDs). Because Run 1 exited before writing `results.json`, bit-level per-seed identity across Run 1 vs Run 2 is **unverified** (though `su2_organism_v23.py` is byte-identical and Test 6 proves cross-process bit-exact determinism).\n"
        f"- **P4 — Analysis Status Inventory (Truly Post-Hoc vs. Locked-Runner Secondary Diagnostics):**\n"
        f"  - *Pre-specified in `PREREG_LOCK_orig_184034Z.json` (selection criterion undefined):* Test 3a best fixed threshold per overlap and across both overlaps.\n"
        f"  - *Locked-runner secondary diagnostics (computed by the locked runner and printed in Run 1, not primary endpoints):* Test 3a contrasts vs `prune_dfg`; Test 4 settle 16-site vector agreement (`{g_ad['settle_vec_agreement_rate']:.4f}`), competition step-vector agreement (`{g_ad['comp_step_vec_agreement_mean']:.4f}`), FN site count (`{g_ad['settle_false_neg_sites']:,}`), and censored ramp-step mean (`{g_ad['comp_mean_first_vec_agree_step']:.2f}`); Test 3b `R=20` `selectivity_index`.\n"
        f"  - *Truly post-hoc analyses (added after Run 1's output was visible):*\n"
        f"    1. Selecting `prune_dg` (`v2.3-dg`) from the three fallback pairwise prunes and applying `prune_dfg`'s gate criteria to it.\n"
        f"    2. Direct contrast `prune_dg - prune_dfg` at `ov = 0.90` (`{dg_vs_dfg['0.90']['mean_diff']:+.4f}`, `8/8`, `p = {fmt_p(dg_vs_dfg['0.90']['p_two_sided'])}`) and subtype attribution (`~{cross_share_pct:.0f}%` from `A_cross_dup_0_3`).\n"
        f"    3. Test 2 stratification by revised twin recency (`3/3` older World-A vs `0/7` recent World-B) and two-sided Fisher exact test (`p = {fmt_p(t2_fisher_p)}`).\n"
        f"    4. Test 3b unconfounded `prune_dfg - fixed_085_poskey` contrast at `R = 20` (`{r20_dfg_vs_f85_ov['mean_diff']:+.4f}`, `10/10`, `p = {fmt_p(r20_dfg_vs_f85_ov['p_two_sided'])}`).\n"
        f"- **P5 — Complete Seed Cohort Disjointness (Programmatically Asserted From Prior Lock/Result Files):**\n"
        f"  - Dev calibration / smoke seed: `101`\n"
        f"  - `v2.1` fresh cohort (`su2_organism_v2_1/results.json`): **`{min(v21_seeds)}–{max(v21_seeds)}`** (`seed 201` reused strictly as M3 parity reference)\n"
        f"  - Track 2b fresh cohort (`su2_pattern_sep/PREREG_LOCK.json`): **`{min(t2b_seeds)}–{max(t2b_seeds)}`**\n"
        f"  - Track 2c fresh cohort (`su2_pattern_sep_ablation/PREREG_LOCK.json`): **`{min(t2c_seeds)}–{max(t2c_seeds)}`**\n"
        f"  - Promotion Packet 3 fresh cohort (`su2_pattern_sep_v2_3/`): **`{min(p3_seeds)}–{max(p3_seeds)}`** (intersection with all prior cohorts = `∅`, asserted programmatically)\n"
        f"- **Bytecode & Numba cache hygiene check (`os.stat` UTC):** `/Users/parzival/workspace/foundation-scratch/su2_organism_v2_1/su2_organism.py` is 100% byte-for-byte unchanged (`sha256 = {v21_py_sha_now}`), while `su2_organism_v2_1/__pycache__/` exists on disk (`mtime = {v21_pycache_mtime_utc}`, falling inside the {pycache_window}, containing `{len(v21_pycache_files)}` derived cache files: `{', '.join(v21_pycache_files)}`). Note that `sys.dont_write_bytecode = True` only stops `.pyc` writes and does NOT stop Numba `.nbi`/`.nbc` writes; preventing both requires setting `PYTHONDONTWRITEBYTECODE=1` and `NUMBA_CACHE_DIR` in the environment before importing `numba`. These cache files are derived artifacts with zero effect on parity; per workspace preservation rules, nothing in `su2_organism_v2_1/` was deleted or modified.\n"
        f"- **Multiplicity & verification disclosure:** Across all 6 tests, `results.json` contains ~210 paired contrasts; `generate_report.py` independently recomputed and verified `{n_recomp_primary}` stored primary paired permutation tests from per-seed arrays (`max |diff| < 1e-12`). Pre-registered primary endpoints are named explicitly in each section (and Holm-corrected within each Test 1 / Test 3a `A_after_B` overlap family); all remaining metrics are descriptive.\n"
    )

    # -------------------------------------------------------------------------
    # 2. Test 1
    # -------------------------------------------------------------------------
    L.append("## 2. Test 1 — Joint & Pairwise Pruning (`v2.3-dg`), `sensory_mu`, and `freeze_theta`\n")
    L.append(
        "**Setup:** `Q2-Stress`, `R = 24`, fresh seeds `231–240` (`n = 10`), `ov = 0.80` and `ov = 0.90` (drive-derived sensory mask `|drive_s|^2 > 1e-12`).  \n"
        "**Point-estimate sufficiency gate:** Criteria **pre-registered for `prune_dfg`**, applied **post-hoc** to `prune_dg` and the other pairwise fallback arms: "
        "at BOTH `ov = 0.80` and `ov = 0.90`, `mean(A2 - full) >= -0.02`, `mean(B2 - full) >= -0.02`, `mean(ndCol - full) <= +0.5` collisions (lenient count reading; verdicts are identical under the `+0.5/8 = +0.0625` fraction reading), and exact $2^{10}$ perm `p >= 0.05` on `A_after_B`. "
        "(At `ov = 0.80` only 2 seeds differ for `prune_dg/df/dfg`, so the minimum attainable permutation `p` is `0.50`; and bootstrap CIs do NOT establish non-inferiority at `-0.02`.)\n"
    )

    for ov in ("0.80", "0.90"):
        sec = t1["overlaps"][ov]
        L.append(f"### `ov = {ov}` (`R = 24`, Fresh `231–240`)\n")
        L.append("| Arm | `A_after_B` (mean ± SD, min, ≥0.90) | `B_after_B` | `overall` | `ndCol/8` | `ΔA2 vs full` [95% Boot CI] | Exact $2^{10}$ Perm `p` (Holm) | Approx. Wilc `p`* | Gate (`by ov` / overall) |")
        L.append("|---|---:|---:|---:|---:|---:|---:|---:|---|")
        for arm in t1["arms_order"]:
            ad = sec["arms"][arm]
            sm = ad["summary"]
            a2_str = f"`{sm['A_after_B']['mean']:.4f} ± {sm['A_after_B']['sd_sample']:.4f}` (min `{sm['A_after_B']['min']:.3f}`, {ad['pass_A_after_B_ge_090']})"
            if arm == "full_v2_2":
                L.append(
                    f"| **`full_v2_2`** | {a2_str} | `{sm['B_after_B']['mean']:.4f}` | `{sm['overall_acc']['mean']:.4f}` | `{sm['near_dup_collisions_of_8']['mean']:.2f}` | ref | ref | ref | Reference |"
                )
            else:
                vs = sec["paired_vs_full_v2_2"][arm]["A_after_B_arm_minus_full"]
                g = t1_gates[arm]
                g_ov = "PASS" if g["by_ov"][ov]["pass_ov"] else "FAIL"
                g_all = "PASS (pt-est, post-hoc)" if (g["pass_prereg_gate"] and arm != "prune_dfg") else ("PASS" if g["pass_prereg_gate"] else "FAIL")
                if arm in ("full_minus_sensory_mu", "freeze_theta"):
                    g_cell = f"{g_ov} *(control)*"
                else:
                    g_cell = f"**{g_ov}** / **{g_all}**"
                L.append(
                    f"| `{arm}` | {a2_str} | `{sm['B_after_B']['mean']:.4f}` | `{sm['overall_acc']['mean']:.4f}` | `{sm['near_dup_collisions_of_8']['mean']:.2f}` | "
                    f"`{vs['mean_diff']:+.4f}` `{fmt_ci(vs['boot_diff_ci_95'])}` | `{fmt_p(vs['perm_p_two_sided'])}` (`{fmt_p(vs['perm_p_holm'])}`) | `{fmt_p(vs['wilcoxon_p_two_sided'])}` | {g_cell} |"
                )
        L.append("")

    ft90 = t1_90["arms"]["freeze_theta"]["summary"]
    fl90 = t1_90["arms"]["full_v2_2"]["summary"]
    L.append("### Test 1 Key Findings (Programmatically Verified)\n")
    L.append(
        f"1. **`prune_dfg` is REJECTED; failure rests on the pre-registered `-0.02` margin (not Holm `p < 0.05`):** "
        f"At `ov = 0.90`, `prune_dfg` drops `A_after_B` by `{dfg_90_vs['mean_diff']:+.4f}` (`{t1_90['arms']['prune_dfg']['pass_A_after_B_ge_090']} >= 0.90`; raw `p = {fmt_p(dfg_90_vs['perm_p_two_sided'])}`, Holm `p = {fmt_p(dfg_90_vs['perm_p_holm'])}`), "
        f"`prune_df` by `{df_90_vs['mean_diff']:+.4f}` (`{t1_90['arms']['prune_df']['pass_A_after_B_ge_090']}`; raw `p = {fmt_p(df_90_vs['perm_p_two_sided'])}`, Holm `p = {fmt_p(df_90_vs['perm_p_holm'])}`), and "
        f"`prune_fg` by `{fg_90_vs['mean_diff']:+.4f}` (`{t1_90['arms']['prune_fg']['pass_A_after_B_ge_090']}`; raw `p = {fmt_p(fg_90_vs['perm_p_two_sided'])}`, Holm `p = {fmt_p(fg_90_vs['perm_p_holm'])}`). "
        f"None of the three arms dropping `f` (`repel_lr`) is significant at `alpha = 0.05` after 6-arm Holm correction, but all three fail the pre-registered `-0.02` effect-size gate.\n"
        f"2. **Direct single-factor evidence for `repel_lr` (**post-hoc** `prune_dg - prune_dfg`):** "
        f"`prune_dg` and `prune_dfg` differ ONLY in `repel_lr` (`0.08` vs `0.0`). At `ov = 0.90`, `prune_dg - prune_dfg` is **`{dg_vs_dfg['0.90']['mean_diff']:+.4f}`** "
        f"(`{dg_vs_dfg['0.90']['n_pos']}/{dg_vs_dfg['0.90']['n_pos'] + dg_vs_dfg['0.90']['n_neg']}` non-tied seeds positive, `{dg_vs_dfg['0.90']['n_tie']}` ties, exact $2^{{10}}$ perm **`p = {fmt_p(dg_vs_dfg['0.90']['p_two_sided'])}`**; `95% CI {fmt_ci(dg_vs_dfg['0.90']['boot_ci_95'])}`). "
        f"**`~{cross_share_pct:.0f}%`** of this gain (`{cross_contrib:+.4f}` of `{dg_vs_dfg['0.90']['mean_diff']:+.4f}`) comes from cross-world near-duplicates `A_cross_dup_0_3` (`prune_dfg = {sub_dfg['A_cross_dup_0_3']['mean']:.3f}` vs `prune_dg = {sub_dg['A_cross_dup_0_3']['mean']:.3f}` vs `full_v2_2 = {sub_f['A_cross_dup_0_3']['mean']:.3f}`), "
        f"with the remaining `{within_contrib:+.4f}` from `A_within_dup_4_7` (`{sub_dfg['A_within_dup_4_7']['mean']:.3f}` / `{sub_dg['A_within_dup_4_7']['mean']:.3f}` / `{sub_f['A_within_dup_4_7']['mean']:.3f}`) and `A_indep_8_11 = 1.000` for all three. "
        f"At `ov = 0.80`, `prune_dg - prune_dfg` is `{dg_vs_dfg['0.80']['mean_diff']:+.4f}` (1 seed differs by `-1/144`, `p = 1.000`).\n"
        f"3. **`v2.3-dg` (`prune_dg`) is a *reduced sufficient configuration*, NOT proven minimal or non-inferior:** "
        f"Applying `prune_dfg`'s point-estimate gate criteria post-hoc to `prune_dg`, it passes at both overlaps (`ov = 0.80`: `ΔA2 = {t1_80['paired_vs_full_v2_2']['prune_dg']['A_after_B_arm_minus_full']['mean_diff']:+.4f}`, `p = 0.5000`; "
        f"`ov = 0.90`: `ΔA2 = {dg_90_vs['mean_diff']:+.4f}`, raw/Holm `p = {fmt_p(dg_90_vs['perm_p_two_sided'])}`). "
        f"However: (i) **non-inferiority at `-0.02` is NOT established**, because the 95% bootstrap lower bounds are `{t1_gates['prune_dg']['by_ov']['0.80']['ci_lo']:+.4f}` (`ov = 0.80`) and `{t1_gates['prune_dg']['by_ov']['0.90']['ci_lo']:+.4f}` (`ov = 0.90`), both below `-0.02`; "
        f"(ii) no leave-one-out ablation has been run on the `prune_dg` background; "
        f"(iii) `prune_dg` was selected **post-hoc** from the three fallback pairwise prunes; and "
        f"(iv) `prune_dg` was NOT tested in Tests 2, 3b, 4, or 5.\n"
        f"4. **`sensory_mu` (`full_minus_sensory_mu`, `μ = +1.0`):** Under the **drive-derived mask** (`use_explicit_true_mask = False`), restoring `sensory_mu = +1.0` causes **no accuracy loss** "
        f"(`ov = 0.80`: `ΔA2 = +0.0000`, `p = 1.000`; `ov = 0.90`: `A2 = {t1_90['arms']['full_minus_sensory_mu']['summary']['A_after_B']['mean']:.4f}`, `ΔA2 = {mu_90_vs['mean_diff']:+.4f}`, nominally higher, raw `p = {fmt_p(mu_90_vs['perm_p_two_sided'])}`, Holm `p = {fmt_p(mu_90_vs['perm_p_holm'])}`). "
        f"Its interaction with local `|q_s| > 1.15` amplitude gating was **NOT tested** in this packet (no arm combined `sensory_mu = +1.0` with `use_local_amp_mask = True`).\n"
        f"5. **`freeze_theta` qualification:** Freezing `reg_theta = 0.55` collapses `ov = 0.90` `A_after_B` to `{ft90['A_after_B']['mean']:.4f}` (`0/10 >= 0.90`, `ndCol = {ft90['near_dup_collisions_of_8']['mean']:.2f}/8`, raw `p = {fmt_p(frz_90_vs['perm_p_two_sided'])}`, Holm `p = {fmt_p(frz_90_vs['perm_p_holm'])}`). "
        f"However, because the selectivity penalty is `slope · max(reg_theta - match, 0)`, freezing `reg_theta` at `0.55` effectively silences the selectivity penalty as well AND triggers a plasticity cascade (`{ft90['repel_events']['mean']:.1f}` repel and `{ft90['mismatch_ep_damp_events']['mean']:.1f}` EP-damp events at `ov = 0.90`, vs `{fl90['repel_events']['mean']:.1f}` in `full_v2_2`). Thus `freeze_theta` demonstrates the necessity of mechanism 3 as a whole, not a clean isolation of `reg_theta` from `selectivity_slope`.\n"
        f"\n*Note: All SciPy `wilcoxon(..., method='exact')` p-values are approximate whenever paired differences contain ties or zeros; exact $2^{{10}}$ sign-flip permutation p-values are exact and primary.*\n"
    )

    # -------------------------------------------------------------------------
    # 3. Test 2
    # -------------------------------------------------------------------------
    L.append("## 3. Test 2 — TRUE In-Conflict Revision of a *Shared* Same-Action Pair (`v2.2`, `prune_dfg`, `v2.1`)\n")
    L.append(
        "**Scope:** Tested on `full_v2_2`, `prune_dfg`, and `v2_1_baseline` (**NOT** yet tested on `v2.3-dg`).  \n"
        "**Setup:** Open #4 (`ov = 0.80`, `R = 24`, fresh `231–240`). Locate a same-action pair `(u, v)` sharing one modal register after A+B training, randomly select one twin `c*` via `crng`, and revise `c*` to `new_act != old_act` (28 trials).\n"
    )
    L.append("### Three-Way Outcome Breakdown (`10/10` Seeds Shared a Cross-AB Same-Action Pair)\n")
    L.append("| Arm | Shared Before | Clean Split (`partner_after = 1.0`) | Harmful Split (Evicted Partner, `partner_after = 0.0`) | Overwrite in Place (`partner_after = 0.0`) | `rev_new` | `partner_drop` (mean ± SD) | `worst_drop_excl_partner` |")
    L.append("|---|---:|---:|---:|---:|---:|---:|---:|")
    for arm in ("full_v2_2", "prune_dfg", "v2_1_baseline"):
        ps = t2["arms"][arm]["per_seed"]
        sm = t2["arms"][arm]["summary"]
        cs = sum(1 for r in ps if r["split_after_rev"] and r["partner_after_rev"] >= 0.99)
        hs = sum(1 for r in ps if r["split_after_rev"] and r["partner_after_rev"] < 0.5)
        ow = sum(1 for r in ps if not r["split_after_rev"])
        L.append(
            f"| `{arm}` | `10/10` | **`{cs}/10`** | `{hs}/10` | `{ow}/10` | `{sm['rev_new']['mean']:.3f}` | "
            f"`{sm['partner_drop']['mean']:.3f} ± {sm['partner_drop']['sd_sample']:.3f}` | `{sm['rev_worst_drop_excl_partner']['mean']:.3f}` |"
        )
    L.append("")

    t2_pv = t2["paired_tests_on_common_shared_seeds"]["full_v2_2_minus_v2_1_baseline"]
    L.append(
        f"- **Primary paired comparison (`full_v2_2 - v2_1_baseline`, `n = 10`):** "
        f"`Δpartner_drop = {t2_pv['partner_drop']['mean_diff']:+.3f}` (`95% CI {fmt_ci(t2_pv['partner_drop']['boot_diff_ci_95'], 3)}`, exact perm **`p = {fmt_p(t2_pv['partner_drop']['perm_p_two_sided'])}`** — NOT significant); "
        f"`Δworst_drop_excl_partner = {t2_pv['rev_worst_drop_excl_partner']['mean_diff']:+.3f}` (`95% CI {fmt_ci(t2_pv['rev_worst_drop_excl_partner']['boot_diff_ci_95'], 3)}`, exact perm **`p = {fmt_p(t2_pv['rev_worst_drop_excl_partner']['perm_p_two_sided'])}`**). "
        f"`prune_dfg` shows **no detectable effect (identical per-seed outcomes)** on partner retention (`Δpartner_drop = 0.000`, `p = 1.000`).\n"
        f"- **Post-hoc stratification by revised twin recency:** Twin choice (`u` vs `v`) was randomized by `crng`. "
        f"Revisions of the older World-A twin (`c* in {{2, 3}}`) achieved clean partner retention on **`3/3`** seeds (`231, 233, 239`), whereas revisions of the recent World-B twin (`c* in {{14, 15}}`) achieved clean retention on **`0/7`** seeds (two-sided **post-hoc** Fisher exact **`p = 1/120 ≈ {t2_fisher_p:.5f}`**, `n = 10`).\n"
        f"- **Mechanistic caveat (unablated):** While logged `mean_gap` on negative revision trials aligns with this split (`+0.104` to `+0.202` on older-twin revisions vs `-0.011` to `+0.008` on recent-twin revisions), the code has two interacting recency tracks — `pos_key_lr = 0.22` (moving the key toward recent rewarded cues) and the `reg_pos_match` exponential moving average (`α = 0.25`, which centers on recent rewarded matches even if `pos_key_lr = 0`). Neither piece was separately ablated here.\n"
        f"- **Pairing caveat across arms:** Because each arm selects `c*` from its own `shared_same_pairs` pool using `crng`, `v2_1_baseline` revised a different cue than `full_v2_2` on seeds `232` (`c*=3` vs `15`) and `237` (`c*=15` vs `14`), as shown directly in the complete per-seed table below.\n"
    )

    L.append("### Complete Per-Seed `shared_pair_revision` Table (All 3 Arms, Directly From `results.json`)\n")
    L.append("| Seed | `v2.2` Pair & `c*` (Phase) | `v2.2` Free | `v2.2` Reg `pre→(c*,p)` | `v2.2` Outcome | `v2.2` `th/rep` | `v2.2` `max_gap` (`mean`) | `v2.2` `p_drop` / `w_excl` | `dfg` `c*` & `p_drop` | `v2.1` `c*` & `p_drop` / `w_excl` |")
    L.append("|---:|---|---:|---|---|---:|---:|---:|---|---|")
    for rf, rd, rv in zip(t2_full_ps, t2_dfg_ps, t2_v21_ps):
        assert rf["seed"] == rd["seed"] == rv["seed"]
        ph = "A-old" if rf["c_star"] < 12 else "B-rec"
        if rf["split_after_rev"] and rf["partner_after_rev"] >= 0.99:
            outc = "**Clean split**"
        elif rf["split_after_rev"]:
            outc = "Harmful split"
        else:
            outc = "Overwrite"
        mg = f"{rf['max_gap_on_neg_rev_trials']:+.3f} (`{rf['mean_gap_on_neg_rev_trials']:+.3f}`)"
        L.append(
            f"| {rf['seed']} | `{rf['pair']}` `c*={rf['c_star']}` ({ph}) | {rf['free_regs_before_rev']} | "
            f"`{rf['c_star_before_reg']}→({rf['c_star_after_reg']},{rf['partner_after_reg']})` | {outc} | "
            f"`{rf['theta_tighten_during_rev']}/{rf['repel_during_rev']}` | {mg} | "
            f"`{rf['partner_drop']:.3f}` / `{rf['rev_worst_drop_excl_partner']:.3f}` | "
            f"`c*={rd['c_star']}` `{rd['partner_drop']:.3f}` | "
            f"`c*={rv['c_star']}` `{rv['partner_drop']:.3f}` / `{rv['rev_worst_drop_excl_partner']:.3f}` |"
        )
    L.append("")

    # -------------------------------------------------------------------------
    # 4. Test 3a (R6 + §6 polish)
    # -------------------------------------------------------------------------
    L.append("## 4. Test 3a — Steelmanned Fixed-Threshold Sweep (`pos_key_lr = 0.22` ON)\n")
    L.append(
        "**Setup:** `Q2-Stress`, `R = 24`, fresh `231–240`, `ov = 0.80` and `0.90`. All four fixed thresholds `{0.85, 0.90, 0.93, 0.96}` run with `pos_key_lr = 0.22` ON and `carve_only_uncommitted = False, repel_lr = 0.0, mismatch_ep_scale = 1.0`. "
        "**Matched-background comparator:** Because fixed-threshold mode disables `d`, `f`, and `g`, the apples-to-apples adaptive comparator on the exact same background is **`prune_dfg`** (locked-runner secondary comparison shown first below, with `prune_dfg`'s own Test 1 Δ vs `full_v2_2` displayed in the right-hand columns), alongside `full_v2_2`.\n"
    )

    L.append("| Overlap | Arm | `A2` | `B2` | **`overall`** | `ndCol/8` | `carvA` | `frag/24` | `purA / purB` | `ΔA2` vs **`prune_dfg`** (`p`) | `Δov` vs **`prune_dfg`** (`p`) | `ΔA2` vs `v2.2` (`p` / Holm) | `Δov` vs `v2.2` (`p`) |")
    L.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for ov in ("0.80", "0.90"):
        dfg_sm = t1["overlaps"][ov]["arms"]["prune_dfg"]["summary"]
        dfg_t1_vs = t1["overlaps"][ov]["paired_vs_full_v2_2"]["prune_dfg"]
        L.append(
            f"| `{ov}` | **`prune_dfg` (matched bg)** | `{dfg_sm['A_after_B']['mean']:.3f}` | `{dfg_sm['B_after_B']['mean']:.3f}` | **`{dfg_sm['overall_acc']['mean']:.3f}`** | "
            f"`{dfg_sm['near_dup_collisions_of_8']['mean']:.2f}` | `{dfg_sm['carved_after_phase1']['mean']:.1f}` | `{dfg_sm['n_cues_fragmented_24']['mean']:.1f}` | "
            f"`{dfg_sm['mean_winner_purity_A']['mean']:.3f} / {dfg_sm['mean_winner_purity_B']['mean']:.3f}` | ref | ref | "
            f"`{dfg_t1_vs['A_after_B_arm_minus_full']['mean_diff']:+.3f}` (`{fmt_p(dfg_t1_vs['A_after_B_arm_minus_full']['perm_p_two_sided'])}` / `{fmt_p(dfg_t1_vs['A_after_B_arm_minus_full']['perm_p_holm'])}`) | "
            f"`{dfg_t1_vs['overall_acc_arm_minus_full']['mean_diff']:+.3f}` (`{fmt_p(dfg_t1_vs['overall_acc_arm_minus_full']['perm_p_two_sided'])}`) |"
        )
        ful_sm = t1["overlaps"][ov]["arms"]["full_v2_2"]["summary"]
        L.append(
            f"| `{ov}` | **`full_v2_2` (adaptive)** | `{ful_sm['A_after_B']['mean']:.3f}` | `{ful_sm['B_after_B']['mean']:.3f}` | **`{ful_sm['overall_acc']['mean']:.3f}`** | "
            f"`{ful_sm['near_dup_collisions_of_8']['mean']:.2f}` | `{ful_sm['carved_after_phase1']['mean']:.1f}` | `{ful_sm['n_cues_fragmented_24']['mean']:.1f}` | "
            f"`{ful_sm['mean_winner_purity_A']['mean']:.3f} / {ful_sm['mean_winner_purity_B']['mean']:.3f}` | — | — | ref | ref |"
        )
        sec3 = t3a["overlaps"][ov]
        for arm in t3a["arms_order"]:
            sm = sec3["arms"][arm]["summary"]
            v_dfg = sec3["paired_vs_prune_dfg"][arm]
            v_ful = sec3["paired_vs_full_v2_2"][arm]
            L.append(
                f"| `{ov}` | `{arm}` | `{sm['A_after_B']['mean']:.3f}` | `{sm['B_after_B']['mean']:.3f}` | `{sm['overall_acc']['mean']:.3f}` | "
                f"`{sm['near_dup_collisions_of_8']['mean']:.2f}` | `{sm['carved_after_phase1']['mean']:.1f}` | `{sm['n_cues_fragmented_24']['mean']:.1f}` | "
                f"`{sm['mean_winner_purity_A']['mean']:.3f} / {sm['mean_winner_purity_B']['mean']:.3f}` | "
                f"`{v_dfg['A_after_B_arm_minus_dfg']['mean_diff']:+.3f}` (`{fmt_p(v_dfg['A_after_B_arm_minus_dfg']['perm_p_two_sided'])}`) | "
                f"`{v_dfg['overall_acc_arm_minus_dfg']['mean_diff']:+.3f}` (`{fmt_p(v_dfg['overall_acc_arm_minus_dfg']['perm_p_two_sided'])}`) | "
                f"`{v_ful['A_after_B_arm_minus_full']['mean_diff']:+.3f}` (`{fmt_p(v_ful['A_after_B_arm_minus_full']['perm_p_two_sided'])}` / `{fmt_p(v_ful['A_after_B_arm_minus_full']['perm_p_holm'])}`) | "
                f"`{v_ful['overall_acc_arm_minus_full']['mean_diff']:+.3f}` (`{fmt_p(v_ful['overall_acc_arm_minus_full']['perm_p_two_sided'])}`) |"
            )
    L.append("")

    L.append(
        f"- **Matched-background result (`prune_dfg` comparator) at `ov = 0.90`:** Even against the weaker `prune_dfg` background, "
        f"`fixed_085_poskey` loses **`ΔA2 = {t3a_f85_90_dfg['A_after_B_arm_minus_dfg']['mean_diff']:+.4f}`** (`p = {fmt_p(t3a_f85_90_dfg['A_after_B_arm_minus_dfg']['perm_p_two_sided'])}`) and **`Δoverall = {t3a_f85_90_dfg['overall_acc_arm_minus_dfg']['mean_diff']:+.4f}`** (`p = {fmt_p(t3a_f85_90_dfg['overall_acc_arm_minus_dfg']['perm_p_two_sided'])}`), while "
        f"`fixed_090_poskey` loses **`Δoverall = {t3a_f90_90_dfg['overall_acc_arm_minus_dfg']['mean_diff']:+.4f}`** (`p = {fmt_p(t3a_f90_90_dfg['overall_acc_arm_minus_dfg']['perm_p_two_sided'])}`) due to World-A over-carving (`{t3a['overlaps']['0.90']['arms']['fixed_090_poskey']['summary']['carved_after_phase1']['mean']:.1f}/24`) starving World B (`B2 = {t3a['overlaps']['0.90']['arms']['fixed_090_poskey']['summary']['B_after_B']['mean']:.3f}`).\n"
        f"- **Corrected `full_v2_2` fragmentation profile (S1 repair):** From `results.json`, `full_v2_2` has `carved_after_A = {f80_sm['carved_after_phase1']['mean']:.1f}` (`ov=0.80`) / `{f90_sm['carved_after_phase1']['mean']:.1f}` (`ov=0.90`), `frag = {f80_sm['n_cues_fragmented_24']['mean']:.1f}/24` / `{f90_sm['n_cues_fragmented_24']['mean']:.1f}/24`, and `purity = {f80_sm['mean_winner_purity_A']['mean']:.3f} / {f80_sm['mean_winner_purity_B']['mean']:.3f}` (`0.80`) and `{f90_sm['mean_winner_purity_A']['mean']:.3f} / {f90_sm['mean_winner_purity_B']['mean']:.3f}` (`0.90`). At `ov = 0.80`, `fixed_085_poskey` actually fragments *less* than `full_v2_2` (`{t3a['overlaps']['0.80']['arms']['fixed_085_poskey']['summary']['n_cues_fragmented_24']['mean']:.1f}` vs `{f80_sm['n_cues_fragmented_24']['mean']:.1f}` cues). Adaptive's genuine advantage is maintaining `A2` at `ov = 0.90` (`{f90_sm['A_after_B']['mean']:.3f}` vs `{t3a['overlaps']['0.90']['arms']['fixed_085_poskey']['summary']['A_after_B']['mean']:.3f}`, `p = {fmt_p(t3a_f85_90_ful['A_after_B_arm_minus_full']['perm_p_two_sided'])}`) without suffering World-B starvation (`B2 = {f90_sm['B_after_B']['mean']:.3f}` vs `{t3a['overlaps']['0.90']['arms']['fixed_090_poskey']['summary']['B_after_B']['mean']:.3f}` at `fixed_090`).\n"
        # R6: Honest self-match bullet — no self-contradictory "lower tail" claim!
        f"- **Self-match reference & scope of inference (R6):** For a unit quaternion with `σ = 0.22` noise renormalized back to $S^3$, radial noise is projected out, giving $\\mathbb{{E}}[\\cos] \\approx 1 - \\tfrac{{3}}{{2}}\\sigma^2 \\approx 0.927$. The only self-match scalar saved in `results.json` is the **shared-register EMA (`reg_pos_match_before_rev`) in Open #4 (`n = 10`)**, which averages **`{rpm_mean:.4f} ± {rpm_sd:.4f}`** (range `[{rpm_min:.4f}, {rpm_max:.4f}]`). **Q2-Stress's per-trial self-match distribution was NOT logged**, so the over-carving mechanism at fixed thresholds `>= 0.90` (`carved_after_A = 20.3–24.0`) is **inferred from the carved-register counts, not directly measured** from per-trial match logs.\n"
        f"- **Scope qualification (pre-specified best-fixed reporting, criterion undefined in lock):** Over the four tested grid points **`{{0.85, 0.90, 0.93, 0.96}}`**, the best single fixed threshold by min/mean overall accuracy is `fixed_085_poskey` (`overall = {t3a['overlaps']['0.80']['arms']['fixed_085_poskey']['summary']['overall_acc']['mean']:.3f}` at `0.80`, `{t3a['overlaps']['0.90']['arms']['fixed_085_poskey']['summary']['overall_acc']['mean']:.3f}` at `0.90`; trailing `full_v2_2` at `0.90` by `{t3a_f85_90_ful['overall_acc_arm_minus_full']['mean_diff']:+.4f}`, **`p = {fmt_p(t3a_f85_90_ful['overall_acc_arm_minus_full']['perm_p_two_sided'])}`**). The untested **`0.86–0.89`** interval (between under-splitting `0.85` and over-carving `0.90`) and the fixed maturity gate (`fixed_commit_kw_mult = 220.0`) were not swept.\n"
    )

    # -------------------------------------------------------------------------
    # 5. Test 3b (§6 polish: mark R20 sel_idx descriptive + yoked donor-rate sentence)
    # -------------------------------------------------------------------------
    L.append("## 5. Test 3b — Yoked-Reward Control on Open #4 (`R = 24` and `R = 20`)\n")
    L.append(
        "**Scope:** Tested on `full_v2_2`, `full_yoked_reward`, `prune_dfg`, `fixed_085_poskey`, and (`R=24`) `v2_1_baseline` (**NOT** yet tested on `v2.3-dg`).  \n"
        "**Verdict:** **PARTIAL PASS** — pre-registered `R = 24` `selectivity_index` and `R = 20` `overall_acc` pass at `p = 0.00195` (`R = 20` `selectivity_index` is descriptive), **but the pre-registered `R = 20` conjunction endpoint (`overall_acc AND B_after_B`, each at `p < 0.01`) was MISSED** because `B_after_B` came in at exact perm **`p = 0.0703`** (`ΔB2 = +0.0438`).  \n"
        "**Confound disclosure (verified in `su2_organism_v23.py`):** In `full_yoked_reward`, Answer EP always uses the TRUE binary reward *sign*, **but** when the donor's yoked reward is `0` on a committed register with `gap > mismatch_gap`, the pattern-separation block sets `ep_scale_per_reg[m] = mismatch_ep_scale = 0.05`, scaling the magnitude of the true-reward Answer EP update `dQ_mh`. Therefore yoking tests the entire pattern-separation reward channel (including its EP-damping interaction), not an isolated single component; running yoking on `v2.3-dg` (where `g` is off) would remove this confound.\n"
    )

    for reg in ("R24_ov080", "R20_ov080"):
        rsec = t3b["regimes"][reg]
        L.append(f"### `{reg}` (`ov = 0.80`, Fresh `231–240`)\n")
        L.append("| Arm | `A2` | `B2` | **`overall`** | `uniq` | `diff_sh/4` | `same_sh/4` | **`sel_idx` (mean ± SD)** |")
        L.append("|---|---:|---:|---:|---:|---:|---:|---:|")
        for a in rsec["arms_order"]:
            sm = rsec["arms"][a]["summary"]
            L.append(
                f"| `{a}` | `{sm['A_after_B']['mean']:.4f}` | `{sm['B_after_B']['mean']:.4f}` | **`{sm['overall_acc']['mean']:.4f}`** | "
                f"`{sm['unique_regs_all_24']['mean']:.2f}` | `{sm['diff_action_shared_of_4']['mean']:.2f}` | `{sm['same_action_shared_of_4']['mean']:.2f}` | "
                f"**`{sm['selectivity_index']['mean']:+.4f} ± {sm['selectivity_index']['sd_sample']:.4f}`** |"
            )
        L.append("")
        pt_y = rsec["paired_tests"]["full_v2_2_minus_full_yoked_reward"]
        pt_f = rsec["paired_tests"]["full_v2_2_minus_fixed_085_poskey"]
        sel_tag = " *(pre-registered)*" if reg == "R24_ov080" else " *(descriptive)*"
        L.append(
            f"- **Paired `full_v2_2 - full_yoked_reward`:** "
            f"`Δsel_idx = {pt_y['selectivity_index']['mean_diff']:+.4f}`{sel_tag} (`CI {fmt_ci(pt_y['selectivity_index']['boot_diff_ci_95'], 3)}`, perm `p = {fmt_p(pt_y['selectivity_index']['perm_p_two_sided'])}`), "
            f"`Δoverall = {pt_y['overall_acc']['mean_diff']:+.4f}` (`CI {fmt_ci(pt_y['overall_acc']['boot_diff_ci_95'])}`, perm `p = {fmt_p(pt_y['overall_acc']['perm_p_two_sided'])}`), "
            f"`ΔA2 = {pt_y['A_after_B']['mean_diff']:+.4f}` (`p = {fmt_p(pt_y['A_after_B']['perm_p_two_sided'])}`), "
            f"`ΔB2 = {pt_y['B_after_B']['mean_diff']:+.4f}` (`CI {fmt_ci(pt_y['B_after_B']['boot_diff_ci_95'])}`, perm **`p = {fmt_p(pt_y['B_after_B']['perm_p_two_sided'])}`**, approx. Wilc `p = {fmt_p(pt_y['B_after_B']['wilcoxon_p_two_sided'])}`).\n"
            f"- **Paired `full_v2_2 - fixed_085_poskey`:** "
            f"`Δsel_idx = {pt_f['selectivity_index']['mean_diff']:+.4f}` (`p = {fmt_p(pt_f['selectivity_index']['perm_p_two_sided'])}`), "
            f"`Δoverall = {pt_f['overall_acc']['mean_diff']:+.4f}` (`p = {fmt_p(pt_f['overall_acc']['perm_p_two_sided'])}`), "
            f"`ΔB2 = {pt_f['B_after_B']['mean_diff']:+.4f}` (`p = {fmt_p(pt_f['B_after_B']['perm_p_two_sided'])}`).\n"
        )

    L.append(
        f"- **Where the accuracy gain actually lives:** At `R = 24`, adaptive `full_v2_2` (`1.000`) gains **zero accuracy** over `fixed_085_poskey` (`1.000`); "
        f"`full_yoked_reward` (`0.933`) shows that mis-rewarded plasticity degrades accuracy, not that adaptive gating raises `R = 24` accuracy. "
        f"The accuracy gain appears specifically under capacity pressure (`R = 20`, 4 forced collisions), where the **cleanest unconfounded evidence (**post-hoc**, identical background with `g` OFF in both)** is "
        f"**`prune_dfg - fixed_085_poskey`**: **`Δoverall = {r20_dfg_vs_f85_ov['mean_diff']:+.4f}`** (`{r20_dfg_vs_f85_ov['n_pos']}/10` seeds up, `CI {fmt_ci(r20_dfg_vs_f85_ov['boot_ci_95'])}`, exact perm **`p = {fmt_p(r20_dfg_vs_f85_ov['p_two_sided'])}`**) and "
        f"**`ΔB_after_B = {r20_dfg_vs_f85_B2['mean_diff']:+.4f}`** (`{r20_dfg_vs_f85_B2['n_pos']}/10` seeds up, `{r20_dfg_vs_f85_B2['n_neg']}/10` down, exact perm **`p = {fmt_p(r20_dfg_vs_f85_B2['p_two_sided'])}`**).\n"
    )

    L.append("### Per-Seed True vs. Donor Reward Rates in `full_yoked_reward` (From `results.json`)\n")
    L.append(
        f"Cyclic yoking matches the `full_v2_2` cohort's reward rate exactly, while the yoked arm's pattern-separation block experienced donor reward rates averaging "
        f"`{yoked_gaps['R24_ov080']['A']:+.3f}` (`R=24 A`), `{yoked_gaps['R24_ov080']['B']:+.3f}` (`R=24 B`), "
        f"`{yoked_gaps['R20_ov080']['A']:+.3f}` (`R=20 A`), and `{yoked_gaps['R20_ov080']['B']:+.3f}` (`R=20 B`) above its own degraded realized training accuracy.\n"
    )
    L.append("| Seed | Donor | `R=24` True A / Donor A | `R=24` True B / Donor B | `R=20` True A / Donor A | `R=20` True B / Donor B |")
    L.append("|---:|---:|---:|---:|---:|---:|")
    y24 = t3b["regimes"]["R24_ov080"]["arms"]["full_yoked_reward"]["per_seed"]
    y20 = t3b["regimes"]["R20_ov080"]["arms"]["full_yoked_reward"]["per_seed"]
    for r4, r0 in zip(y24, y20):
        assert r4["seed"] == r0["seed"] and r4["donor_seed"] == r0["donor_seed"]
        L.append(
            f"| {r4['seed']} | {r4['donor_seed']} | `{r4['true_train_reward_rate_A']:.3f} / {r4['yoked_reward_rate_A']:.3f}` | "
            f"`{r4['true_train_reward_rate_B']:.3f} / {r4['yoked_reward_rate_B']:.3f}` | "
            f"`{r0['true_train_reward_rate_A']:.3f} / {r0['yoked_reward_rate_A']:.3f}` | "
            f"`{r0['true_train_reward_rate_B']:.3f} / {r0['yoked_reward_rate_B']:.3f}` |"
        )
    L.append("")

    # -------------------------------------------------------------------------
    # 6. Test 4 (R1: 12-cell delimiter, R2: 3/5 CIs, R5: honest censoring)
    # -------------------------------------------------------------------------
    L.append("## 6. Test 4 — Graded-Input, Masked-Noise, and Gain-Scaled SF1 Stress Test (`v2.2` Only)\n")
    L.append(
        "**Scope:** Tested on `full_v2_2` only (**NOT** tested on `v2.3-dg`, and **NOT** tested with `sensory_mu = +1.0`).  \n"
        f"**Pre-registered Failure Prediction — EXPLICITLY FALSIFIED:** We pre-registered that `j_local_amp_no_mask` (`|q_s| > 1.15`) would FAIL the equivalence criterion "
        f"(`settle_site_agreement < 0.99 OR abs(ΔA2) >= 0.03 OR abs(ΔB2) >= 0.03`) under `graded_u025_100` and `masked_noise_035`. "
        f"In fact, **`fixed_115_fails_prereg_equiv = false` in `5/5` conditions**. "
        f"However, bootstrap 95% CIs cross `±0.03` in **`{len(t4_ci_cross_modes)}/5` conditions (`{', '.join(t4_ci_cross_modes)}`)** — e.g., under `graded_u025_100`, `ΔA2 = {g_vA['mean_diff']:+.4f} {fmt_ci(g_vA['boot_diff_ci_95'])}` and `ΔB2 = {g_vB['mean_diff']:+.4f} {fmt_ci(g_vB['boot_diff_ci_95'])}`, and under `nominal_1x` and `masked_noise_035` `ΔB2` CIs reach `+0.050` — so **equivalence holds on point estimates only, NOT as established non-inferiority**.\n"
    )
    # R1: exact 12-cell header AND exact 12-cell delimiter!
    L.append("| Condition | Arm | `A2` | `B2` | Prereg Site Agr (FN / FP) | Secondary Settle Vec Agr | Secondary Comp Step Site / Vec Agr | Secondary Censored Ramp (/75) | Fresh `minD` global (mean) | Fresh `maxU` global (mean) | `ΔA2` / `ΔB2` [95% CI] | Prereg Fail Flag |")
    L.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|")
    for mode in t4_modes:
        c = t4["conditions"][mode]
        for arm in ("full_v2_2_explicit_mask", "j_local_amp_no_mask", "j_rel_amp_045_secondary"):
            sm = c["arms"][arm]["summary"]
            ad = sm["amp_diag_agg"]
            lbl = {"full_v2_2_explicit_mask": "`explicit_mask`", "j_local_amp_no_mask": "**`j_local_115`**", "j_rel_amp_045_secondary": "`j_rel_045` *(sec.)*"}[arm]
            if arm == "full_v2_2_explicit_mask":
                dstr = "ref"
                fflag = "—"
            else:
                vA = c["paired_vs_explicit_mask"][arm]["A_after_B_arm_minus_mask"]
                vB = c["paired_vs_explicit_mask"][arm]["B_after_B_arm_minus_mask"]
                dstr = f"`{vA['mean_diff']:+.3f}` `{fmt_ci(vA['boot_diff_ci_95'], 3)}` / `{vB['mean_diff']:+.3f}` `{fmt_ci(vB['boot_diff_ci_95'], 3)}`"
                fflag = f"**`{c['fixed_115_fails_prereg_equiv']}`**" if arm == "j_local_amp_no_mask" else "*(secondary)*"
            L.append(
                f"| `{mode}` | {lbl} | `{sm['A_after_B']['mean']:.3f}` | `{sm['B_after_B']['mean']:.3f}` | "
                f"`{ad['settle_site_agreement_rate']:.5f}` ({ad['settle_false_neg_sites']} / {ad['settle_false_pos_sites']}) | "
                f"`{ad['settle_vec_agreement_rate']:.4f}` | "
                f"`{ad['comp_step_site_agreement_mean']:.4f}` / `{ad['comp_step_vec_agreement_mean']:.4f}` | "
                f"`{ad['comp_mean_first_vec_agree_step']:.2f}` | "
                f"`{ad['min_driven_amp_global_across_seeds']:.3f}` (`{ad['mean_min_driven_amp']:.3f}`) | "
                f"`{ad['max_undriven_amp_global_across_seeds']:.3f}` (`{ad['mean_max_undriven_amp']:.3f}`) | "
                f"{dstr} | {fflag} |"
            )
    L.append("")

    # R5: Honest censoring disclosure (NO invalid bound!)
    L.append("### Secondary Diagnostic Breakdown & Censoring Disclosure (Test 4)\n")
    L.append(
        f"- **Censoring in the `{g_ad['comp_mean_first_vec_agree_step']:.2f}`-step graded mean (R5):** Inside `_nb_step_competition_v23`, `first_agree_step` is recorded as `75` whenever the 16-site mask vector **never** agrees across steps `0..74`. "
        f"Thus `{g_ad['comp_mean_first_vec_agree_step']:.2f}` is a **censored mean**, NOT an uncensored ramp time, and the censored fraction $f_c$ is **not identified from `results.json`**: "
        f"the settle-phase disagreement (`{100.0 * (1.0 - g_ad['settle_vec_agreement_rate']):.2f}%`, from `{g_ad['settle_false_neg_sites']:,}` missed sites = `{100.0 * g_ad['settle_false_neg_sites'] / g_ad['settle_site_total_checks']:.2f}%` of settle sites) comes from a **different phase and denominator** than competition `first_agree_step`, and step-vector agreement (`{g_ad['comp_step_vec_agreement_mean']:.4f}`) carries essentially the same aggregate information as `1 - {g_ad['comp_mean_first_vec_agree_step']:.2f}/75 = {1.0 - g_ad['comp_mean_first_vec_agree_step'] / 75.0:.4f}`. "
        f"Writing ${g_ad['comp_mean_first_vec_agree_step']:.2f} = 75 f_c + (1 - f_c) \\bar{{r}}_u$ is **illustrative only**; per-call `first_agree_step` histograms are needed to separate right-censored (`== 75`) calls from the uncensored ramp distribution. "
        f"By contrast, the fixed-gain ramps (`6.0` at `1×`, `12.0` at `0.5×`, `3.0` at `2×`) have `1.0000` settle vector agreement and follow directly from `1.15 / (dt · |drive|)` plus damping.\n"
        f"- **Observed overlap & apples-to-apples amplitude check:** "
        f"In the explicit-mask `graded_u025_100` run, the global minimum driven amplitude (`{g_ad_mask['min_driven_amp_global_across_seeds']:.3f}`) and global maximum undriven amplitude (`{g_ad_mask['max_undriven_amp_global_across_seeds']:.3f}`) show an **observed overlap** at the extreme tails. "
        f"On `nominal_1x`, the fresh **mean of the per-settle maximum undriven amplitude** is **`{n_ad['mean_max_undriven_amp']:.3f}`** (consistent with Track 2c's dev typical range up to `0.67`), while the **global maximum across all settles/seeds** reaches `{n_ad['max_undriven_amp_global_across_seeds']:.3f}` (vs global minimum driven `{n_ad['min_driven_amp_global_across_seeds']:.3f}`).\n"
        f"- **Secondary relative threshold (`j_rel_amp_045_secondary`, disclosed non-site-local pooled max):** Recovers graded vector agreement (`{g_ad_rel['settle_vec_agreement_rate']:.4f}`, `{g_ad_rel['settle_false_neg_sites']}` FN) but degrades sharply under `masked_noise_035` (`{m_ad_rel['settle_false_pos_sites']:,}` FP, `vec = {m_ad_rel['settle_vec_agreement_rate']:.4f}`) and `gain_05x` (`{g05_ad_rel['settle_false_pos_sites']:,}` FP, `vec = {g05_ad_rel['settle_vec_agreement_rate']:.4f}`).\n"
        f"- **Remaining global scope:** `key_matches_driven` still normalizes by pooled sensory norm `s_drv_norm` across active sites.\n"
    )

    # -------------------------------------------------------------------------
    # 7. Test 5 (R4: honest PARTIAL verdict + untested hypothesis label)
    # -------------------------------------------------------------------------
    L.append("## 7. Test 5 — `R = 28` Room Test & Reversed `B->A` Phase Order (`v2.2` Only, `ov = 0.80`)\n")
    L.append(
        "**Scope:** Tested on `full_v2_2` only (**NOT** yet tested on `v2.3-dg`).  \n"
        "**Verdict:** **PARTIAL — collisions → `0/80` and `B2 → 1.000` as predicted (`p = 0.25`, underpowered); pre-registered orphan reduction NOT met (`0.40 → 0.50`).**\n"
    )
    L.append("| Regime (`full_v2_2`, `ov=0.80`) | `phase1_end` | `phase2_end` | `A_after_B` | `B_after_B` | `wA_col/2` | `wB_col/2` | `xAB_col/4` | `ndCol/8` | `uniq/24` | `orphans` |")
    L.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for lbl, obj in [("`R24_AB` (Test 1 ref)", t5["R24_AB_ref"]), ("**`R28_AB` (4 spare)**", t5["R28_AB"]), ("`R24_BA` (reversed B→A)", t5["R24_BA_reversed"])]:
        s = obj["summary"]
        L.append(
            f"| {lbl} | `{s['phase1_after_phase2']['mean']:.3f}` | `{s['phase2_after_phase2']['mean']:.3f}` | "
            f"`{s['A_after_B']['mean']:.3f}` | `{s['B_after_B']['mean']:.3f}` | "
            f"`{s['within_A_collisions_of_2']['mean']:.2f}` | `{s['within_B_collisions_of_2']['mean']:.2f}` | "
            f"`{s['cross_AB_collisions_of_4']['mean']:.2f}` | `{s['near_dup_collisions_of_8']['mean']:.2f}` | "
            f"`{s['unique_regs_all_24']['mean']:.1f}` | `{s['orphaned_registers']['mean']:.2f}` |"
        )
    L.append("")
    p5 = t5["paired_R28_minus_R24"]
    col_seed_str = ", ".join(str(s) for s, _ in r24_colliding)
    col_b2_str = " / ".join(f"{b:.3f}" for _, b in r24_colliding)
    L.append(
        f"- **Paired `R28 - R24`:** `ΔB_after_B = {p5['B_after_B']['mean_diff']:+.4f}` (`CI {fmt_ci(p5['B_after_B']['boot_diff_ci_95'])}`, exact perm **`p = {fmt_p(p5['B_after_B']['perm_p_two_sided'])}`** — underpowered because `7/10` seeds are already at `1.000` in `R24`, while all `{len(r24_colliding)}/{len(r24_colliding)}` colliding seeds `{col_seed_str}` jump from `{col_b2_str}` to `1.000 / 1.000 / 1.000` and total collisions drop from `{r24_nd_tot}/80` to `{r28_nd_tot}/80`).\n"
        f"- **Missed pre-registered sub-prediction (`orphaned_registers`):** Pre-registered hypothesis (a) predicted that `R = 28` would reduce *both* `within_B_collisions` **and** `orphaned_registers` toward 0. In fact, `orphaned_registers` rose from `{t5['R24_AB_ref']['summary']['orphaned_registers']['mean']:.2f}` (`R=24`) to `{t5['R28_AB']['summary']['orphaned_registers']['mean']:.2f}` (`R=28`, `Δ = {p5['orphaned_registers']['mean_diff']:+.2f}`, `p = {fmt_p(p5['orphaned_registers']['perm_p_two_sided'])}`), with `5/10` seeds carving `25` registers while `24` win at eval.\n"
        f"- **Transient orphan hypothesis *(untested)*:** One plausible interpretation is that noisy early carving occasionally strands ~0.4–0.5 transient registers per run — harmless when 4 spare registers exist (`R = 28`), but forcing a last-phase collision when headroom is zero (`R = 24`). Reversing training order (`R24_BA`) is descriptively consistent (`within_B_col` drops to `0.00/2`, `within_A_col` rises to `0.10/2`, `cross_AB_col` rises from `0.10` to `0.20/4`), though this transient-orphan hypothesis was not directly ablated or logged trial-by-trial.\n"
    )

    # -------------------------------------------------------------------------
    # 8. Test 6
    # -------------------------------------------------------------------------
    L.append("## 8. Test 6 — True State-Level `np.array_equal` Differential Parity (Opus M3 Repair)\n")
    L.append(
        "Read-only import of frozen `/Users/parzival/workspace/foundation-scratch/su2_organism_v2_1/su2_organism.py`, "
        "comparing raw `float64` state arrays across all 4 checkpoints (`after_init`, `after_world_A`, `after_world_B`, `after_revision`):\n"
    )
    L.append("| Differential Parity Check | Arrays Checked | All 4 Phases `np.array_equal`? | `global_max_abs_diff` | PIDs (`ref` vs `got`) |")
    L.append("|---|---|---:|---:|---|")
    t6_rows = [
        ("`seed 201`: `v23_baseline` vs frozen `v2.1`", "`Q, key_weight, q, bells`", t6["seed_201_v23base_vs_frozen_v21"]),
        ("`seed 231` (fresh): `v23_baseline` (main) vs frozen `v2.1`", "`Q, key_weight, q, bells`", t6["seed_fresh_v23base_vs_frozen_v21"]),
        ("`seed 231` (fresh): `v23_baseline` (child) vs frozen `v2.1`", "`Q, key_weight, q, bells`", t6["seed_fresh_child_v23base_vs_frozen_v21"]),
        ("`seed 231` (fresh): `v23_baseline` child vs main", "`Q, key_weight, reg_theta, reg_pos_trace, reg_pos_match, q, bells`", t6["seed_fresh_child_vs_main_v23base"]),
        ("`seed 231` (fresh): `full_v2_2` child vs main", "`Q, key_weight, reg_theta, reg_pos_trace, reg_pos_match, q, bells`", t6["seed_fresh_child_vs_main_v23full"]),
    ]
    for lbl, arrs, obj in t6_rows:
        assert obj["all_arrays_bit_exact"] is True and obj["global_max_abs_diff"] == 0.0
        L.append(f"| {lbl} | {arrs} | **`True`** | **`0.000e+00`** | `{obj['ref_pid']}` vs `{obj['got_pid']}` |")
    L.append(
        f"\nIn addition, `v23_baseline` `reg_theta` remained identically `0.48` (`ff_floor`) on both seeds "
        f"(`seed_201 = {t6['v23base_reg_theta_untouched']['seed_201']}`, `seed_fresh = {t6['v23base_reg_theta_untouched']['seed_fresh']}`).\n"
    )

    # -------------------------------------------------------------------------
    # 9. Final Spec & Artifacts
    # -------------------------------------------------------------------------
    L.append("## 9. Recommended Reduced Sufficient Configuration (`v2.3-dg`) & Artifacts\n")
    L.append(
        "- **Reduced sufficient configuration (`v2.3-dg` = `prune_dg`):** Retains 5 mechanisms (`use_driven_match`, `ff_exclude_self`, reward-adapted `reg_theta` + `selectivity_slope`, `pos_key_lr`, and `repel_lr = 0.08`) while dropping `carve_only_uncommitted` (`d`) and `mismatch_ep_scale` (`g`). Verified in Test 1 ONLY (point-estimate gate PASS when `prune_dfg`'s criteria are applied post-hoc; non-inferiority at `-0.02` and minimality not yet established; Tests 2–5 measured on `v2.2`/`prune_dfg` only).\n"
        "- **Artifacts:**\n"
        f"  - [su2_organism_v23.py](file://{os.path.join(BASE_DIR, 'su2_organism_v23.py')})\n"
        f"  - [run_v23_confirmatory.py](file://{os.path.join(BASE_DIR, 'run_v23_confirmatory.py')})\n"
        f"  - [generate_report.py](file://{os.path.join(BASE_DIR, 'generate_report.py')})\n"
        f"  - [PREREG_LOCK_orig_184034Z.json](file://{ORIG_LOCK_PATH}) & [fresh_run_orig_184034Z.log](file://{ORIG_LOG_PATH}) (original pre-touch pre-registration & Run 1 log)\n"
        f"  - [PREREG_LOCK.json](file://{RERUN_LOCK_PATH}) & [fresh_run.log](file://{RERUN_LOG_PATH}) (post-visibility rerun lock & Run 2 log)\n"
        f"  - [results.json](file://{RESULTS_PATH})\n"
        f"  - [REPORT.md](file://{REPORT_PATH})\n"
    )

    # Atomic write via temp file
    report_text = "\n".join(L)
    tmp_path = REPORT_PATH + ".tmp"
    with open(tmp_path, "w") as f:
        f.write(report_text)
    os.replace(tmp_path, REPORT_PATH)

    # -------------------------------------------------------------------------
    # 4. Post-Write Lint, Formatting, & Reconciliation Assertions (Reading From Disk)
    # -------------------------------------------------------------------------
    disk_text = open(REPORT_PATH).read()

    # Verbatim Opus §5 Lint Assert #1: exact markdown table cell-count equality across every table block
    def _ncells(r: str) -> int:
        return len(re.split(r"(?<!\\)\|", r.strip()[1:-1]))

    blk: list[str] = []
    n_tables = 0
    for ln in disk_text.splitlines() + [""]:
        if ln.startswith("|"):
            blk.append(ln)
            continue
        if blk:
            assert len({_ncells(r) for r in blk}) == 1, f"table cell mismatch: {blk[0][:60]}"
            n_tables += 1
            blk = []
    assert n_tables >= 10, f"Expected >= 10 markdown tables, got {n_tables}"

    # Verbatim Opus §5 Lint Assert #2: indented code fences inside list items
    for b in (lean_log_out, lock_diff_str.rstrip()):
        assert textwrap.indent(b, "    ") in disk_text, "Indented fence block missing in REPORT.md!"

    banned_patterns = [
        r"zero fragmentation!",
        r"DECISIVE PASS",
        r"100% deterministic",
        r"exact geometric cause",
        r"fundamental geometric limit",
        r"hard physical SNR floor",
        r"sole functional role",
        r"proving `sensory_mu = -0\.35` is required",
        r"isolated from every other component",
        r"1/\\sqrt\{1 \+ 4",
        r"CONFIRMS OPUS §2 MECHANISM",
        r"bounds them directly",
        r"cut directly into the lower tail",
        r"0\.979 → 0\.595",
        r"play no role in this outcome",
    ]
    for pat in banned_patterns:
        assert re.search(pat, disk_text, flags=re.IGNORECASE) is None, f"Banned overclaim phrase found: {pat}"

    after_hashes = {p: sha256_file(p) for p in UNTOUCHED_FILES}
    assert before_hashes == after_hashes, "An untouched artifact changed during report generation!"

    print(
        f"[generate_report.py] ALL RECONCILIATION & LINT CHECKS PASSED (EXIT=0) "
        f"[recomputed_primary={n_recomp_primary}, verified_tables={n_tables}]"
    )
    print(f"  REPORT.md:          {sha256_file(REPORT_PATH)} ({len(disk_text)} bytes)")
    print(f"  generate_report.py: {sha256_file(os.path.join(BASE_DIR, 'generate_report.py'))}")
    for p in UNTOUCHED_FILES:
        print(f"  [UNTOUCHED] {os.path.basename(p):32s} {after_hashes[p]}")


if __name__ == "__main__":
    main()
