"""
Post-Hoc Deterministic Report Generator & Consistency Checker (`su2_shared_twin_revision/`)
===========================================================================================

NOTE ON PROVENANCE:
  This script is NOT locked in `PREREG_LOCK.json` and was updated after `results.json`
  was generated to incorporate Opus 5.5's Round-1 and Round-2 adversarial audit repairs
  (Fixes 1-7 and R1-R8). It NEVER modifies any locked script, lock file, dev JSON,
  `results.json`, or `fresh_run.log`.

Functions:
  1. Verifies all 8 SHA-256 hashes in `PREREG_LOCK.json` match disk and `results.json`
     start/end records, plus read-only scratch invariance and strict seed disjointness.
  2. Performs exact re-computation / consistency checking of all 157 stored paired exact
     2^10 sign-flip permutation tests directly from per-seed arrays (`max |diff| < 1e-12`).
  3. Mechanically evaluates every preregistered endpoint against the numeric bars
     transcribed from `PREREG_LOCK.json` and dynamically formats all observed metrics,
     verdict dispositions, and artifact SHA-256 digests from JSON/disk inputs.
  4. Exports compact `audit_per_seed_extract.json` (~15 KB) containing all per-seed
     fields omitted from compacted disclosures for audit reconciliation.
  5. Renders `REPORT.md` and runs automated markdown table & banned-phrase linting (`EXIT=0`).
"""

from __future__ import annotations

import hashlib
import json
import os
import numpy as np

BASE_DIR = "/Users/parzival/workspace/foundation-scratch/su2_shared_twin_revision"
LOCK_PATH = os.path.join(BASE_DIR, "PREREG_LOCK.json")
RESULTS_PATH = os.path.join(BASE_DIR, "results.json")
FRESH_LOG_PATH = os.path.join(BASE_DIR, "fresh_run.log")
DEV1_PATH = os.path.join(BASE_DIR, "dev_diag.json")
DEV2_PATH = os.path.join(BASE_DIR, "dev_diag_v2.json")
DEV3_PATH = os.path.join(BASE_DIR, "dev_diag_v3.json")
REPORT_PATH = os.path.join(BASE_DIR, "REPORT.md")
AUDIT_EXTRACT_PATH = os.path.join(BASE_DIR, "audit_per_seed_extract.json")
GENERATOR_PATH = os.path.join(BASE_DIR, "generate_report.py")


def _file_sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _exact_perm_p(a_vals: list[float], b_vals: list[float], boot_seed: int = 20261126) -> dict:
    a = np.asarray(a_vals, dtype=np.float64)
    b = np.asarray(b_vals, dtype=np.float64)
    diff = a - b
    n = len(diff)
    assert 1 <= n <= 16
    md = float(np.mean(diff))
    sd = float(np.std(diff, ddof=1)) if n > 1 else 0.0
    s_obs = float(np.sum(diff))
    t_obs = abs(s_obs)
    masks = np.arange(1 << n, dtype=np.uint32)[:, None]
    bits = (masks >> np.arange(n, dtype=np.uint32)[None, :]) & 1
    signs = np.where(bits == 1, 1.0, -1.0)
    sums = signs @ diff
    if t_obs <= 1e-12:
        n_ge_2s = int(1 << n)
        p_2s = 1.0
        n_le_1s = int(1 << n)
        p_1s_neg = 1.0
    else:
        n_ge_2s = int(np.sum(np.abs(sums) >= t_obs - 1e-12))
        p_2s = float(n_ge_2s / (1 << n))
        n_le_1s = int(np.sum(sums <= s_obs + 1e-12))
        p_1s_neg = float(n_le_1s / (1 << n))
    if n > 1 and sd > 0.0:
        brng = np.random.default_rng(boot_seed)
        idx = brng.integers(0, n, size=(10000, n))
        bmeans = np.mean(diff[idx], axis=1)
        b_lo, b_hi = float(np.percentile(bmeans, 2.5)), float(np.percentile(bmeans, 97.5))
    else:
        b_lo = b_hi = md
    nz = int(np.sum(np.abs(diff) > 1e-12))
    return {
        "n_pairs": n,
        "n_nonzero": nz,
        "n_pos": int(np.sum(diff > 1e-12)),
        "n_neg": int(np.sum(diff < -1e-12)),
        "mean_diff": md,
        "sd_diff": sd,
        "boot_diff_ci_95": [round(b_lo, 6), round(b_hi, 6)],
        "perm_n_ge": n_ge_2s,
        "perm_n_total": int(1 << n),
        "perm_p_two_sided": p_2s,
        "perm_n_le_one_sided_neg": n_le_1s,
        "perm_p_one_sided_neg": p_1s_neg,
        "min_attainable_p_two_sided": float(2.0 / (1 << nz)) if nz > 0 else 1.0,
    }


def _min_att_p_str(nz: int) -> str:
    if nz <= 0:
        return "1"
    denom = 1 << nz
    val = 2.0 / denom
    return f"2/{denom} = {_fp(val)}"


def _fp(p: float) -> str:
    if p < 0.01:
        return f"{p:.5f}"
    return f"{p:.4f}"


def _fci(ci: list[float], dec: int = 3) -> str:
    return f"[{ci[0]:+.{dec}f}, {ci[1]:+.{dec}f}]"


def check_consistency(lock: dict, res: dict) -> dict:
    """Re-verify locked file digests, read-only scratch invariance, disjoint seeds, and all 157 stored tests."""
    for fname, expected in lock["files_sha256"].items():
        disk_sha = _file_sha256(os.path.join(BASE_DIR, fname))
        assert disk_sha == expected, f"Disk hash mismatch for {fname}"
        assert res["provenance"]["prereg_lock_start"]["files_sha256"][fname] == expected
        assert res["provenance"]["prereg_lock_end"]["files_sha256"][fname] == expected
    lock_sha = _file_sha256(LOCK_PATH)
    assert res["provenance"]["prereg_lock_start"]["lock_file_sha256"] == lock_sha
    assert res["provenance"]["prereg_lock_end"]["lock_file_sha256"] == lock_sha
    assert res["provenance"]["read_only_scratch_files_unchanged"] is True

    fresh = set(res["fresh_seeds"])
    assert fresh == set(range(241, 251))
    for cname, clist in res["prior_cohorts_disjoint"].items():
        assert len(fresh & set(clist)) == 0, f"Seed overlap with {cname}!"

    n_recomp = 0
    max_p_diff = 0.0
    max_m_diff = 0.0

    def check_pt(pt_stored: dict, a_vals: list[float], b_vals: list[float], label: str):
        nonlocal n_recomp, max_p_diff, max_m_diff
        got = _exact_perm_p(a_vals, b_vals)
        dm = abs(got["mean_diff"] - pt_stored["mean_diff"])
        dp = abs(got["perm_p_two_sided"] - pt_stored["perm_p_two_sided"])
        assert dm < 1e-12, f"Mean diff mismatch on {label}: {dm}"
        assert dp < 1e-12, f"Perm p mismatch on {label}: {dp}"
        max_m_diff = max(max_m_diff, dm)
        max_p_diff = max(max_p_diff, dp)
        n_recomp += 1

    # Part A (39 tests)
    partA = res["PartA_Bidirectional_Shared_Twin_Revision"]
    for a in ("v2_1_baseline", "v2_3_dg", "v2_4_sym"):
        valid = [r for r in partA["arms"][a]["per_seed"] if r["shared_reg_before_rev"]]
        check_pt(
            partA["arms"][a]["within_arm_B_minus_A_partner_drop"],
            [r["rev_B_rec"]["partner_drop"] for r in valid],
            [r["rev_A_old"]["partner_drop"] for r in valid],
            f"PartA within_asym {a}",
        )
    for pair_key, pdict in partA["paired_tests"].items():
        a_name, b_name = pair_key.split("_minus_")
        ra = {r["seed"]: r for r in partA["arms"][a_name]["per_seed"] if r["shared_reg_before_rev"]}
        rb = {r["seed"]: r for r in partA["arms"][b_name]["per_seed"] if r["shared_reg_before_rev"]}
        common = pdict["common_seeds"]
        for br_key, sub_key in [("A_old", "rev_A_old"), ("B_rec", "rev_B_rec")]:
            for mk, pt in pdict[br_key].items():
                check_pt(pt, [ra[s][sub_key][mk] for s in common], [rb[s][sub_key][mk] for s in common], f"PartA {pair_key} {br_key} {mk}")
        pool_map = {
            "partner_drop": "seed_pooled_partner_drop",
            "partner_after_rev": "seed_pooled_partner_after",
            "rev_new": "seed_pooled_rev_new",
            "rev_worst_drop_excl_partner": "seed_pooled_worst_excl",
        }
        for mk, pt in pdict["seed_pooled"].items():
            sk = pool_map[mk]
            check_pt(pt, [ra[s][sk] for s in common], [rb[s][sk] for s in common], f"PartA {pair_key} pooled {mk}")

    # Part B1 (24 tests)
    partB1 = res["PartB1_Q2Stress_Confirmation"]
    for ovk, ovd in partB1["overlaps"].items():
        for pair_key, pdict in ovd["paired_tests"].items():
            a_name, b_name = pair_key.split("_minus_")
            ra = ovd["arms"][a_name]["per_seed"]
            rb = ovd["arms"][b_name]["per_seed"]
            for mk, pt in pdict.items():
                check_pt(pt, [r[mk] for r in ra], [r[mk] for r in rb], f"PartB1 {ovk} {pair_key} {mk}")

    # Part B2 (56 tests)
    partB2 = res["PartB2_Unconfounded_Yoked_Reward_v23dg"]
    for rtag, rdict in partB2["regimes"].items():
        for unconf_arm in ("v2_3_dg", "v2_3_dg_yoked_reward"):
            tot_damp = sum(r["mismatch_ep_damp_events_AB"] for r in rdict["arms"][unconf_arm]["per_seed"])
            assert tot_damp == 0, f"Expected 0 EP-damp events in {rtag} {unconf_arm}, got {tot_damp}"
        for pair_key, pdict in rdict["paired_tests"].items():
            a_name, b_name = pair_key.split("_minus_")
            ra = rdict["arms"][a_name]["per_seed"]
            rb = rdict["arms"][b_name]["per_seed"]
            for mk, pt in pdict.items():
                check_pt(pt, [r[mk] for r in ra], [r[mk] for r in rb], f"PartB2 {rtag} {pair_key} {mk}")

    # Part B3 (24 tests)
    partB3 = res["PartB3_SF1_v23dg_ExactCensoring_and_SensoryMu"]
    pair_arm_map = {
        "j_local_minus_explicit_mu_neg035": ("v2_3_dg_j_local_115", "v2_3_dg_explicit_mask"),
        "j_local_minus_explicit_mu_pos1": ("v2_3_dg_j_local_115_mu_pos1", "v2_3_dg_explicit_mask_mu_pos1"),
        "j_local_mu_pos1_minus_mu_neg035": ("v2_3_dg_j_local_115_mu_pos1", "v2_3_dg_j_local_115"),
    }
    for mode, mdict in partB3["conditions"].items():
        for aname, adict in mdict["arms"].items():
            h_sum = np.sum([np.asarray(r["amp_diag"]["first_agree_hist"], dtype=np.int64) for r in adict["per_seed"]], axis=0)
            ad_agg = adict["summary"]["amp_diag_agg"]
            assert h_sum.tolist() == ad_agg["first_agree_hist_agg"]
            assert int(np.sum(h_sum)) == ad_agg["first_agree_n_calls"]
            assert int(h_sum[-1]) == ad_agg["first_agree_n_censored"]
        for pair_key, (a_name, b_name) in pair_arm_map.items():
            ra = mdict["arms"][a_name]["per_seed"]
            rb = mdict["arms"][b_name]["per_seed"]
            for mk, pt in mdict["paired_tests"][pair_key].items():
                check_pt(pt, [r[mk] for r in ra], [r[mk] for r in rb], f"PartB3 {mode} {pair_key} {mk}")

    # Part B4 (14 tests)
    partB4 = res["PartB4_R28_Room_Test"]
    for aname, adict in partB4["arms"].items():
        r28 = adict["R28"]["per_seed"]
        r24 = adict["R24"]["per_seed"]
        for mk, pt in adict["paired_R28_minus_R24"].items():
            check_pt(pt, [r[mk] for r in r28], [r[mk] for r in r24], f"PartB4 {aname} {mk}")

    assert n_recomp == 157, f"Expected 157 stored tests, got {n_recomp}"
    return {
        "n_recomputed": n_recomp,
        "max_mean_diff": max_m_diff,
        "max_perm_p_diff": max_p_diff,
        "lock_sha256": lock_sha,
        "results_sha256": _file_sha256(RESULTS_PATH),
        "fresh_log_sha256": _file_sha256(FRESH_LOG_PATH),
        "generator_sha256": _file_sha256(GENERATOR_PATH),
    }


def compute_audit_extract(res: dict, dev1: dict, dev2: dict, dev3: dict) -> dict:
    """Compute all per-seed audit metrics, cost disclosures, taxonomy checks, and mechanical scorecard."""
    p0 = res["Part0_BitExact_M3_Parity"]
    pA = res["PartA_Bidirectional_Shared_Twin_Revision"]
    pB1 = res["PartB1_Q2Stress_Confirmation"]
    pB2 = res["PartB2_Unconfounded_Yoked_Reward_v23dg"]
    pB3 = res["PartB3_SF1_v23dg_ExactCensoring_and_SensoryMu"]
    pB4 = res["PartB4_R28_Room_Test"]
    seeds = res["fresh_seeds"]

    # 1. Extra per-seed cost & Open4 metrics
    r24_23 = pB2["regimes"]["R24_ov080"]["arms"]["v2_3_dg"]["per_seed"]
    r24_24 = pB2["regimes"]["R24_ov080"]["arms"]["v2_4_sym"]["per_seed"]
    r20_23 = pB2["regimes"]["R20_ov080"]["arms"]["v2_3_dg"]["per_seed"]
    r20_24 = pB2["regimes"]["R20_ov080"]["arms"]["v2_4_sym"]["per_seed"]

    same_cross_r24_23 = [int(r["same_cross_shared_of_2"]) for r in r24_23]
    same_cross_r24_24 = [int(r["same_cross_shared_of_2"]) for r in r24_24]
    same_cross_r24_paired = _exact_perm_p(same_cross_r24_24, same_cross_r24_23)

    same_cross_r20_23 = [int(r["same_cross_shared_of_2"]) for r in r20_23]
    same_cross_r20_24 = [int(r["same_cross_shared_of_2"]) for r in r20_24]
    same_cross_r20_paired = _exact_perm_p(same_cross_r20_24, same_cross_r20_23)

    sym_ev_ab = {
        "Open4_R24_v2_4_sym": [int(r["sym_split_events_AB"]) for r in r24_24],
        "Open4_R24_v2_3_dg": [int(r["sym_split_events_AB"]) for r in r24_23],
        "Open4_R20_v2_4_sym": [int(r["sym_split_events_AB"]) for r in r20_24],
        "Open4_R20_v2_3_dg": [int(r["sym_split_events_AB"]) for r in r20_23],
        "Q2Stress_ov080_v2_4_sym": [int(r["sym_split_events"]) for r in pB1["overlaps"]["0.80"]["arms"]["v2_4_sym"]["per_seed"]],
        "Q2Stress_ov090_v2_4_sym": [int(r["sym_split_events"]) for r in pB1["overlaps"]["0.90"]["arms"]["v2_4_sym"]["per_seed"]],
    }

    # Q2-Stress ov=0.90 extra costs: A_after_A & within_A_collisions_of_2
    st90_23 = pB1["overlaps"]["0.90"]["arms"]["v2_3_dg"]["per_seed"]
    st90_24 = pB1["overlaps"]["0.90"]["arms"]["v2_4_sym"]["per_seed"]
    st90_a1_paired = _exact_perm_p([r["A_after_A"] for r in st90_24], [r["A_after_A"] for r in st90_23])
    st90_wa_paired = _exact_perm_p([r["within_A_collisions_of_2"] for r in st90_24], [r["within_A_collisions_of_2"] for r in st90_23])

    # 2. Part A per-seed deep audit
    taxonomy_edge_cases = []
    partA_per_seed_extract = {}
    for arm in ("v2_1_baseline", "v2_3_dg", "v2_4_sym"):
        arm_rows = []
        for r in pA["arms"][arm]["per_seed"]:
            a, b, ind = r["rev_A_old"], r["rev_B_rec"], r["indep_rev"]
            for bname, br in [("A_old", a), ("B_rec", b)]:
                if br["partner_after_rev"] >= 0.90 and br["partner_after_reg"] != br["shared_reg"]:
                    taxonomy_edge_cases.append({"arm": arm, "seed": r["seed"], "branch": bname})
            arm_rows.append({
                "seed": r["seed"],
                "pair": r["pair"],
                "pair_type": r["pair_type"],
                "sh_reg": r["shared_reg"],
                "spread": round(a["ema_spread_before_rev"], 4),
                "A": [a["outcome_4way"], round(a["partner_drop"], 3), a["partner_after_reg"], round(a["clean_match_c_before"], 3), round(a["clean_match_c_after"], 3), round(a["clean_match_p_before"], 3), round(a["clean_match_p_after"], 3), round(a["reg_theta_after_rev_orig_reg"], 3), a["sym_split_during_rev"], round(a["rev_new"], 3), round(a["rev_worst_drop_excl_partner"], 3)],
                "B": [b["outcome_4way"], round(b["partner_drop"], 3), b["partner_after_reg"], round(b["clean_match_c_before"], 3), round(b["clean_match_c_after"], 3), round(b["clean_match_p_before"], 3), round(b["clean_match_p_after"], 3), round(b["reg_theta_after_rev_orig_reg"], 3), b["sym_split_during_rev"], round(b["rev_new"], 3), round(b["rev_worst_drop_excl_partner"], 3)],
                "indep": {"stay": ind["stayed_in_place"], "reg": [ind["reg_before"], ind["reg_after"]], "sym_ev": ind["sym_split_ev"], "rev": round(ind["rev_new"], 3)},
            })
        partA_per_seed_extract[arm] = arm_rows

    # Pairing mismatches: v2.3 vs v2.4 AND v2.1 vs v2.4
    r21_by_s = {r["seed"]: r for r in pA["arms"]["v2_1_baseline"]["per_seed"]}
    r23_by_s = {r["seed"]: r for r in pA["arms"]["v2_3_dg"]["per_seed"]}
    r24_by_s = {r["seed"]: r for r in pA["arms"]["v2_4_sym"]["per_seed"]}
    diff_pair_v23_v24 = [s for s in seeds if r23_by_s[s]["pair"] != r24_by_s[s]["pair"]]
    diff_pair_v21_v24 = [s for s in seeds if r21_by_s[s]["pair"] != r24_by_s[s]["pair"]]

    # Mechanism checks directly from v2_4_sym & v2_1_baseline per-seed records
    v24_rows = pA["arms"]["v2_4_sym"]["per_seed"]
    cross_rows_24 = [r for r in v24_rows if r["pair_type"] == "cross_AB"]
    within_rows_24 = [r for r in v24_rows if r["pair_type"] != "cross_AB"]

    primacy_diffs_24 = [r["rev_A_old"]["clean_match_c_before"] - r["rev_A_old"]["clean_match_p_before"] for r in cross_rows_24]
    n_primacy_strict_24 = sum(1 for d in primacy_diffs_24 if d > 0.0)
    n_primacy_2dec_24 = sum(1 for r in cross_rows_24 if round(r["rev_A_old"]["clean_match_c_before"], 2) > round(r["rev_A_old"]["clean_match_p_before"], 2))

    # v2.1 primacy baseline (R3)
    primacy_diffs_21 = [r21_by_s[s]["rev_A_old"]["clean_match_c_before"] - r21_by_s[s]["rev_A_old"]["clean_match_p_before"] for s in seeds]
    n_primacy_21_3dp = sum(1 for d in primacy_diffs_21 if round(d, 3) > 0.0)
    n_ties_21_3dp = sum(1 for d in primacy_diffs_21 if round(d, 3) == 0.0)
    pos_21 = sorted(d for d in primacy_diffs_21 if round(d, 3) > 0.0)
    # Typical positive range excluding single outlier +0.1045 (seed 242)
    pos_21_typical = [d for d in pos_21 if d < 0.05]

    clean_branches_24 = []
    partial_branches_24 = []
    for r in v24_rows:
        for bname, br in [("A-old", r["rev_A_old"]), ("B-rec", r["rev_B_rec"])]:
            if br["outcome_4way"] == "clean_split":
                clean_branches_24.append({
                    "seed": r["seed"], "branch": bname,
                    "mc_after": br["clean_match_c_after"], "mp_after": br["clean_match_p_after"],
                    "theta": br["reg_theta_after_rev_orig_reg"],
                    "mc_ge_theta": bool(br["clean_match_c_after"] >= br["reg_theta_after_rev_orig_reg"]),
                    "partner_margin": br["clean_match_p_after"] - br["reg_theta_after_rev_orig_reg"],
                })
            elif br["outcome_4way"] == "partial_split":
                partial_branches_24.append({
                    "seed": r["seed"], "branch": bname,
                    "partner_after": br["partner_after_rev"],
                    "partner_drop": br["partner_drop"],
                    "partner_after_reg": br["partner_after_reg"],
                    "shared_reg": r["shared_reg"],
                    "partner_margin": br["clean_match_p_after"] - br["reg_theta_after_rev_orig_reg"],
                })
    n_clean_mc_ge_theta = sum(1 for x in clean_branches_24 if x["mc_ge_theta"])
    partner_margins = [x["partner_margin"] for x in clean_branches_24]
    top_mc_ge_examples = sorted(
        [x for x in clean_branches_24 if x["mc_ge_theta"]],
        key=lambda x: x["mc_after"] - x["theta"],
        reverse=True,
    )[:3]

    a2_recomp = _exact_perm_p(
        [r24_by_s[s]["seed_pooled_partner_drop"] for s in seeds],
        [r23_by_s[s]["seed_pooled_partner_drop"] for s in seeds],
    )

    # 3. Mechanical Preregistered Scorecard
    a_v24 = pA["arms"]["v2_4_sym"]
    pt_24_23 = pA["paired_tests"]["v2_4_sym_minus_v2_3_dg"]
    pt_24_21 = pA["paired_tests"]["v2_4_sym_minus_v2_1_baseline"]

    a1_pass = (
        pt_24_23["B_rec"]["partner_drop"]["mean_diff"] < 0
        and pt_24_23["B_rec"]["partner_drop"]["perm_p_two_sided"] < 0.01
        and pt_24_21["B_rec"]["partner_drop"]["mean_diff"] < 0
        and pt_24_21["B_rec"]["partner_drop"]["perm_p_two_sided"] < 0.01
    )
    a2_pass = (
        pt_24_23["seed_pooled"]["partner_drop"]["mean_diff"] < 0
        and pt_24_23["seed_pooled"]["partner_drop"]["perm_p_two_sided"] < 0.01
        and pt_24_21["seed_pooled"]["partner_drop"]["mean_diff"] < 0
        and pt_24_21["seed_pooled"]["partner_drop"]["perm_p_two_sided"] < 0.01
    )
    a3_val = abs(a_v24["within_arm_B_minus_A_partner_drop"]["mean_diff"])
    a3_point_pass = a3_val <= 0.10

    a4_rev_a = a_v24["A_old"]["metrics"]["rev_new"]["mean"]
    a4_rev_b = a_v24["B_rec"]["metrics"]["rev_new"]["mean"]
    a4_w_max = max(
        a_v24["A_old"]["metrics"]["rev_worst_drop_excl_partner"]["max"],
        a_v24["B_rec"]["metrics"]["rev_worst_drop_excl_partner"]["max"],
    )
    a4_w_mean = a_v24["pooled_seed_level_metrics"]["rev_worst_drop_excl_partner"]["mean"]
    a4_pass = (a4_rev_a >= 0.95) and (a4_rev_b >= 0.95) and (a4_w_max <= 0.10)

    a5_stay_n = sum(int(r["indep_rev"]["stayed_in_place"]) for r in v24_rows)
    a5_pass = a5_stay_n >= 9
    a5_moved_seeds = [r["seed"] for r in v24_rows if not r["indep_rev"]["stayed_in_place"]]
    a5_moved_details = [
        {
            "seed": r["seed"],
            "reg_before": r["indep_rev"]["reg_before"],
            "reg_after": r["indep_rev"]["reg_after"],
            "sym_split_ev": r["indep_rev"]["sym_split_ev"],
            "rev_new": r["indep_rev"]["rev_new"],
        }
        for r in v24_rows if not r["indep_rev"]["stayed_in_place"]
    ]
    a5_other_sym_max = max(r["indep_rev"]["sym_split_ev"] for r in v24_rows if r["indep_rev"]["stayed_in_place"])

    partA_conjunction_pass = a1_pass and a2_pass and a3_point_pass and a4_pass and a5_pass

    # B1
    b1_80_a2 = pB1["overlaps"]["0.80"]["arms"]["v2_4_sym"]["summary"]["A_after_B"]["mean"]
    b1_90_a2 = pB1["overlaps"]["0.90"]["arms"]["v2_4_sym"]["summary"]["A_after_B"]["mean"]
    b1a_pass = (b1_80_a2 >= 0.97) and (b1_90_a2 >= 0.97)

    b1b_80_22 = pB1["overlaps"]["0.80"]["paired_tests"]["v2_4_sym_minus_full_v2_2"]["A_after_B"]
    b1b_80_23 = pB1["overlaps"]["0.80"]["paired_tests"]["v2_4_sym_minus_v2_3_dg"]["A_after_B"]
    b1b_90_22 = pB1["overlaps"]["0.90"]["paired_tests"]["v2_4_sym_minus_full_v2_2"]["A_after_B"]
    b1b_90_23 = pB1["overlaps"]["0.90"]["paired_tests"]["v2_4_sym_minus_v2_3_dg"]["A_after_B"]
    b1b_pt_pass = all(x["mean_diff"] >= -0.02 for x in (b1b_80_22, b1b_80_23, b1b_90_22, b1b_90_23))
    b1b_ci_ni = all(x["boot_diff_ci_95"][0] >= -0.02 for x in (b1b_80_22, b1b_80_23, b1b_90_22, b1b_90_23))

    # B2
    b2_r24_sel = pB2["regimes"]["R24_ov080"]["paired_tests"]["v2_3_dg_minus_v2_3_dg_yoked_reward"]["selectivity_index"]
    b2_r24_pass = (b2_r24_sel["mean_diff"] > 0) and (b2_r24_sel["perm_p_two_sided"] < 0.01)

    b2_r20_ov = pB2["regimes"]["R20_ov080"]["paired_tests"]["v2_3_dg_minus_v2_3_dg_yoked_reward"]["overall_acc"]
    b2_r20_sel = pB2["regimes"]["R20_ov080"]["paired_tests"]["v2_3_dg_minus_v2_3_dg_yoked_reward"]["selectivity_index"]
    b2_r20_pass = (
        (b2_r20_ov["mean_diff"] > 0) and (b2_r20_ov["perm_p_two_sided"] < 0.01)
        and (b2_r20_sel["mean_diff"] > 0) and (b2_r20_sel["perm_p_two_sided"] < 0.01)
    )

    # B3 (R5: check CIs against ±0.03 alongside point estimates!)
    b3_nom_site = pB3["conditions"]["nominal_1x"]["arms"]["v2_3_dg_j_local_115"]["summary"]["amp_diag_agg"]["settle_site_agreement_rate"]
    b3_nom_pt = pB3["conditions"]["nominal_1x"]["paired_tests"]["j_local_minus_explicit_mu_neg035"]
    b3_grd_ad = pB3["conditions"]["graded_u025_100"]["arms"]["v2_3_dg_j_local_115"]["summary"]["amp_diag_agg"]
    b3_grd_pt = pB3["conditions"]["graded_u025_100"]["paired_tests"]["j_local_minus_explicit_mu_neg035"]
    b3_equiv_pt_pass = (
        b3_nom_site >= 0.99 and abs(b3_nom_pt["A_after_B"]["mean_diff"]) < 0.03 and abs(b3_nom_pt["B_after_B"]["mean_diff"]) < 0.03
        and b3_grd_ad["settle_site_agreement_rate"] >= 0.99
        and abs(b3_grd_pt["A_after_B"]["mean_diff"]) < 0.03
        and abs(b3_grd_pt["B_after_B"]["mean_diff"]) < 0.03
    )
    b3_grd_b2_ci = b3_grd_pt["B_after_B"]["boot_diff_ci_95"]
    b3_ci_equiv = (
        all(abs(x) < 0.03 for x in b3_nom_pt["A_after_B"]["boot_diff_ci_95"])
        and all(abs(x) < 0.03 for x in b3_nom_pt["B_after_B"]["boot_diff_ci_95"])
        and all(abs(x) < 0.03 for x in b3_grd_pt["A_after_B"]["boot_diff_ci_95"])
        and all(abs(x) < 0.03 for x in b3_grd_b2_ci)
    )
    if b3_equiv_pt_pass and b3_ci_equiv:
        b3_disp = "PASS (point estimate and CIs within ±0.03)"
    elif b3_equiv_pt_pass:
        b3_disp = f"PASS on point estimate; equivalence not shown (graded ΔB2 CI {_fci(b3_grd_b2_ci, 3)} outside ±0.03)"
    else:
        b3_disp = "FAIL"

    # Part 0
    p0_keys = ("seed_201_vs_frozen_v21", "seed_fresh_vs_frozen_v21", "seed_fresh_child_vs_frozen_v21", "seed_fresh_v23dg_vs_frozen_v23", "seed_fresh_child_vs_main_v24sym")
    p0_n_true = sum(int(p0[k]["all_arrays_bit_exact"]) for k in p0_keys)
    p0_pass = (p0_n_true == len(p0_keys))
    p0_gmax = max(p0[k]["global_max_abs_diff"] for k in p0_keys)

    # B4 dynamic collision totals
    b4_23_c24 = sum(int(r["near_dup_collisions_of_8"]) for r in pB4["arms"]["v2_3_dg"]["R24"]["per_seed"])
    b4_23_c28 = sum(int(r["near_dup_collisions_of_8"]) for r in pB4["arms"]["v2_3_dg"]["R28"]["per_seed"])

    scorecard = {
        "Part0_M3_Parity": {"pass": p0_pass, "n_true": p0_n_true, "n_total": len(p0_keys), "global_max_abs_diff": p0_gmax, "disposition": "PASS" if p0_pass else "FAIL"},
        "A1_Brec_partner_drop": {"pass": a1_pass, "disposition": "PASS" if a1_pass else "FAIL"},
        "A2_SeedPooled_partner_drop": {
            "pass": a2_pass,
            "disposition": "PASS" if a2_pass else "FAIL",
            "vs_v23dg_two_sided_p": pt_24_23["seed_pooled"]["partner_drop"]["perm_p_two_sided"],
            "vs_v23dg_one_sided_n_le": a2_recomp["perm_n_le_one_sided_neg"],
            "vs_v23dg_one_sided_total": a2_recomp["perm_n_total"],
            "vs_v23dg_one_sided_p": a2_recomp["perm_p_one_sided_neg"],
        },
        "A3_Symmetry_point_est": {
            "pass": a3_point_pass,
            "disposition": "PASS (point estimate; not TOST equivalence)" if a3_point_pass else "FAIL",
            "abs_diff": a3_val,
        },
        "A4_RevNew_and_WorstExcl": {"pass": a4_pass, "disposition": "PASS" if a4_pass else "FAIL", "worst_excl_max": a4_w_max, "worst_excl_mean": a4_w_mean},
        "A5_IndepStay": {"pass": a5_pass, "disposition": "PASS (at bar)" if a5_stay_n == 9 else ("PASS" if a5_pass else "FAIL"), "stay_count": a5_stay_n, "n_total": len(v24_rows), "moved_seeds": a5_moved_seeds, "moved_details": a5_moved_details, "other_seeds_sym_max": a5_other_sym_max},
        "PartA_Conjunction": {"pass": partA_conjunction_pass, "disposition": "PASS" if partA_conjunction_pass else "FAIL"},
        "B1a_Q2Stress_Absolute_ge_097": {"pass": b1a_pass, "disposition": "PASS" if b1a_pass else "FAIL"},
        "B1b_Q2Stress_Delta_ge_neg002": {
            "point_pass": b1b_pt_pass,
            "ci_non_inferiority": b1b_ci_ni,
            "disposition": ("PASS (non-inferiority shown)" if b1b_ci_ni else ("Point estimate met; non-inferiority NOT shown" if b1b_pt_pass else "FAIL")),
        },
        "B2_R24_Yoked_Selectivity": {"pass": b2_r24_pass, "disposition": "PASS" if b2_r24_pass else "FAIL"},
        "B2_R20_Yoked_Overall_and_Sel": {"pass": b2_r20_pass, "disposition": "PASS" if b2_r20_pass else "FAIL"},
        "B3_MaskEquiv_mu_neg035": {
            "point_pass": b3_equiv_pt_pass,
            "ci_equiv": b3_ci_equiv,
            "disposition": b3_disp,
            "graded_site_margin": round(b3_grd_ad["settle_site_agreement_rate"] - 0.99, 5),
            "graded_dB2_margin": round(0.03 - abs(b3_grd_pt["B_after_B"]["mean_diff"]), 5),
        },
        "B3_Histogram_and_Mu_Interaction": {"disposition": "Descriptive"},
        "B4_R28_vs_R24": {"disposition": "Descriptive (not statistically significant)", "v23_R24_total_ndCol": b4_23_c24, "v23_R28_total_ndCol": b4_23_c28},
    }

    # Dev diagnostics dynamic summaries
    dev_dynamic = {}
    for arm in ("v2_3_dg", "ablate_pos_key_lr0", "ablate_slow_ema_002", "ablate_freeze_ema", "ablate_both_lr0_freeze_ema", "inertia_only"):
        d_arm = dev1["open4_bidirectional_ablation"][arm]
        ps = d_arm["per_seed"]
        b_mc = float(np.mean([r["rev_B_rec"]["clean_match_c_before"] for r in ps]))
        b_mp = float(np.mean([r["rev_B_rec"]["clean_match_p_before"] for r in ps]))
        s101_b = [r for r in ps if r["seed"] == 101][0]["rev_B_rec"]
        dev_dynamic[arm] = {
            "sel_idx": d_arm["sel_idx"],
            "A_old": d_arm["A_old"],
            "B_rec": d_arm["B_rec"],
            "indep_stayed_in_place": d_arm["indep_stayed_in_place"],
            "mean_B_clean_match_c_before": round(b_mc, 3),
            "mean_B_clean_match_p_before": round(b_mp, 3),
            "s101_B_mp_before": round(s101_b["clean_match_p_before"], 3),
            "s101_B_mp_after": round(s101_b["clean_match_p_after"], 3),
            "s101_B_repel_ev": int(s101_b["repel_ev"]),
        }
    d3_sel = dev3["open4"]["v24_r028_m10"]
    ps3 = d3_sel["per_seed"]
    dev_dynamic["v24_r028_m10"] = {
        "sel_idx": d3_sel["sel_idx"],
        "A_old": d3_sel["A_old"],
        "B_rec": d3_sel["B_rec"],
        "indep_stayed_in_place": d3_sel["indep_stayed_in_place"],
        "mean_B_clean_match_c_before": round(float(np.mean([r["rev_B_rec"]["clean_match_c_before"] for r in ps3])), 3),
        "mean_B_clean_match_p_before": round(float(np.mean([r["rev_B_rec"]["clean_match_p_before"] for r in ps3])), 3),
        "dev_stress_v2_ref_ov080_A2": dev2["q2_stress_candidates"]["0.80"]["quench12_r035_t07_nog"]["A2"],
        "dev_stress_v2_ref_ov090_A2": dev2["q2_stress_candidates"]["0.90"]["quench12_r035_t07_nog"]["A2"],
    }

    return {
        "scorecard": scorecard,
        "sym_split_events_AB": sym_ev_ab,
        "same_cross_shared_of_2": {
            "R24_v2_3_dg": same_cross_r24_23,
            "R24_v2_4_sym": same_cross_r24_24,
            "R24_paired_v24_minus_v23": same_cross_r24_paired,
            "R20_v2_3_dg": same_cross_r20_23,
            "R20_v2_4_sym": same_cross_r20_24,
            "R20_paired_v24_minus_v23": same_cross_r20_paired,
        },
        "Q2Stress_ov090_v24_minus_v23_extra": {
            "A_after_A": st90_a1_paired,
            "within_A_collisions_of_2": st90_wa_paired,
        },
        "taxonomy_edge_cases_count_of_60": len(taxonomy_edge_cases),
        "taxonomy_edge_cases": taxonomy_edge_cases,
        "v24_partner_stayed_on_shared_reg_count_of_20": sum(
            int(r[b]["partner_after_reg"] == r["shared_reg"])
            for r in v24_rows for b in ("rev_A_old", "rev_B_rec")
        ),
        "v24_partial_splits": partial_branches_24,
        "pairing_diff_seeds_v23_vs_v24": diff_pair_v23_v24,
        "pairing_diff_seeds_v21_vs_v24": diff_pair_v21_v24,
        "mechanism_checks_v24_sym": {
            "n_cross_AB_seeds": len(cross_rows_24),
            "n_within_phase_seeds": len(within_rows_24),
            "within_phase_details": [
                {
                    "seed": r["seed"],
                    "pair": r["pair"],
                    "pair_type": r["pair_type"],
                    "ema_spread": round(r["rev_A_old"]["ema_spread_before_rev"], 4),
                    "theta_after": round(r["rev_A_old"]["reg_theta_after_rev_orig_reg"], 2),
                    "A_pdrop": r["rev_A_old"]["partner_drop"],
                    "B_pdrop": r["rev_B_rec"]["partner_drop"],
                    "sym_ev_AB": next(x["sym_split_events_AB"] for x in r24_24 if x["seed"] == r["seed"]),
                    "same_cross_AB": next(x["same_cross_shared_of_2"] for x in r24_24 if x["seed"] == r["seed"]),
                }
                for r in within_rows_24
            ],
            "primacy_A_gt_B_full_precision": f"{n_primacy_strict_24}/{len(cross_rows_24)}",
            "primacy_A_gt_B_2dec_rounded": f"{n_primacy_2dec_24}/{len(cross_rows_24)}",
            "primacy_diff_min": round(min(primacy_diffs_24), 4),
            "primacy_diff_max": round(max(primacy_diffs_24), 4),
            "primacy_diff_mean": round(float(np.mean(primacy_diffs_24)), 4),
            "v21_primacy_A_gt_B_3dp": f"{n_primacy_21_3dp}/{len(seeds)}",
            "v21_primacy_ties_3dp": n_ties_21_3dp,
            "v21_primacy_typical_min": round(min(pos_21_typical), 4),
            "v21_primacy_typical_max": round(max(pos_21_typical), 4),
            "v21_primacy_overall_max": round(max(pos_21), 4),
            "cross_AB_ema_spread_min": round(min(r["rev_A_old"]["ema_spread_before_rev"] for r in cross_rows_24), 4),
            "cross_AB_ema_spread_max": round(max(r["rev_A_old"]["ema_spread_before_rev"] for r in cross_rows_24), 4),
            "cross_AB_ema_spread_mean": round(float(np.mean([r["rev_A_old"]["ema_spread_before_rev"] for r in cross_rows_24])), 4),
            "within_phase_ema_spreads": [round(r["rev_A_old"]["ema_spread_before_rev"], 4) for r in within_rows_24],
            "clean_splits_total": len(clean_branches_24),
            "clean_splits_mc_after_ge_theta": n_clean_mc_ge_theta,
            "top_mc_ge_theta_examples": [
                {"seed": x["seed"], "branch": x["branch"], "mc_after": round(x["mc_after"], 3), "theta": round(x["theta"], 3)}
                for x in top_mc_ge_examples
            ],
            "clean_splits_partner_margin_min": round(min(partner_margins), 4),
            "clean_splits_partner_margin_max": round(max(partner_margins), 4),
            "posthoc_cross_AB_Brec_clean": sum(int(r["rev_B_rec"]["outcome_4way"] == "clean_split") for r in cross_rows_24),
            "posthoc_cross_AB_Brec_pdrop_mean": round(float(np.mean([r["rev_B_rec"]["partner_drop"] for r in cross_rows_24])), 4),
            "posthoc_cross_AB_Aold_clean": sum(int(r["rev_A_old"]["outcome_4way"] == "clean_split") for r in cross_rows_24),
            "posthoc_cross_AB_Aold_partial": sum(int(r["rev_A_old"]["outcome_4way"] == "partial_split") for r in cross_rows_24),
            "posthoc_cross_AB_Aold_pdrop_mean": round(float(np.mean([r["rev_A_old"]["partner_drop"] for r in cross_rows_24])), 4),
        },
        "PartA_per_seed_AB_fields": ["outcome_4way", "partner_drop", "partner_after_reg", "mc_before", "mc_after", "mp_before", "mp_after", "theta_after", "sym_ev_rev", "rev_new", "worst_excl"],
        "PartA_per_seed_extract": partA_per_seed_extract,
        "dev_dynamic_summary": dev_dynamic,
    }


def lint_report(md_text: str) -> None:
    lines = md_text.splitlines()
    i = 0
    n_tables = 0
    while i < len(lines):
        if lines[i].strip().startswith("|"):
            tbl = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                tbl.append(lines[i].strip())
                i += 1
            assert len(tbl) >= 3, f"Malformed table with <3 rows at line {i}"
            cols = [len([c for c in row.strip("|").split("|")]) for row in tbl]
            assert len(set(cols)) == 1, f"Inconsistent column counts {cols} in table ending at line {i}:\n" + "\n".join(tbl[:4])
            sep_cells = [c.strip() for c in tbl[1].strip("|").split("|")]
            assert all(set(c) <= {"-", ":"} and "-" in c for c in sep_cells), f"Bad separator row: {tbl[1]}"
            n_tables += 1
        else:
            i += 1
    assert n_tables >= 12, f"Expected >= 12 markdown tables, found {n_tables}"
    assert "None" not in md_text, "Unexpected 'None' leaked into REPORT.md!"

    banned_phrases = [
        "STRONG PARTIAL PASS",
        "PARITY PASS",
        "CONFIRMED",
        "ESSENTIAL",
        "memory-buffer-free",
        "independent verification",
        "157 primary",
        "exact 50/50 midpoint",
        "strictly BEFORE",
        "ZERO post-visibility",
        "highest of all 3 arms",
        "directly caused",
        "Premature",
        "Because Phase A",
        "no gradient descent",
        "lost during Phase B",
        "both split during Phase B",
        "all other 9/10 seeds",
    ]
    for phrase in banned_phrases:
        assert phrase not in md_text, f"Banned overclaim phrase detected in REPORT.md: {phrase!r}"
    print(f"[LINT PASS] Verified {n_tables} markdown tables (all column counts & separators valid, zero None leaks, zero banned phrases).", flush=True)


def build_report(lock: dict, res: dict, ver: dict, ext: dict, extract_sha256: str) -> str:
    p0 = res["Part0_BitExact_M3_Parity"]
    pA = res["PartA_Bidirectional_Shared_Twin_Revision"]
    pB1 = res["PartB1_Q2Stress_Confirmation"]
    pB2 = res["PartB2_Unconfounded_Yoked_Reward_v23dg"]
    pB3 = res["PartB3_SF1_v23dg_ExactCensoring_and_SensoryMu"]
    pB4 = res["PartB4_R28_Room_Test"]
    prov = res["provenance"]
    sc = ext["scorecard"]
    mc = ext["mechanism_checks_v24_sym"]
    dev = ext["dev_dynamic_summary"]

    a_v23 = pA["arms"]["v2_3_dg"]
    a_v24 = pA["arms"]["v2_4_sym"]
    pt_24_23 = pA["paired_tests"]["v2_4_sym_minus_v2_3_dg"]
    pt_24_21 = pA["paired_tests"]["v2_4_sym_minus_v2_1_baseline"]

    b1_80_24 = pB1["overlaps"]["0.80"]["arms"]["v2_4_sym"]["summary"]
    b1_90_24 = pB1["overlaps"]["0.90"]["arms"]["v2_4_sym"]["summary"]
    b1_90_23 = pB1["overlaps"]["0.90"]["arms"]["v2_3_dg"]["summary"]
    b1_90_22 = pB1["overlaps"]["0.90"]["arms"]["full_v2_2"]["summary"]
    b1b_90_22 = pB1["overlaps"]["0.90"]["paired_tests"]["v2_4_sym_minus_full_v2_2"]["A_after_B"]
    b1b_90_23 = pB1["overlaps"]["0.90"]["paired_tests"]["v2_4_sym_minus_v2_3_dg"]["A_after_B"]

    y24 = pB2["regimes"]["R24_ov080"]
    y20 = pB2["regimes"]["R20_ov080"]
    y24_sel = y24["paired_tests"]["v2_3_dg_minus_v2_3_dg_yoked_reward"]["selectivity_index"]
    y20_sel = y20["paired_tests"]["v2_3_dg_minus_v2_3_dg_yoked_reward"]["selectivity_index"]
    y20_ov = y20["paired_tests"]["v2_3_dg_minus_v2_3_dg_yoked_reward"]["overall_acc"]
    y20_b2 = y20["paired_tests"]["v2_3_dg_minus_v2_3_dg_yoked_reward"]["B_after_B"]
    y20_f85_b2 = y20["paired_tests"]["v2_3_dg_minus_fixed_085_poskey"]["B_after_B"]
    y24_23_24_sel = y24["paired_tests"]["v2_3_dg_minus_v2_4_sym"]["selectivity_index"]

    sf_nom_m = pB3["conditions"]["nominal_1x"]["arms"]["v2_3_dg_j_local_115"]["summary"]["amp_diag_agg"]
    sf_grd_m = pB3["conditions"]["graded_u025_100"]["arms"]["v2_3_dg_j_local_115"]["summary"]["amp_diag_agg"]
    sf_grd_pt = pB3["conditions"]["graded_u025_100"]["paired_tests"]["j_local_minus_explicit_mu_neg035"]
    sf_grd_p1_pt = pB3["conditions"]["graded_u025_100"]["paired_tests"]["j_local_minus_explicit_mu_pos1"]
    sf_nom_p1_ad = pB3["conditions"]["nominal_1x"]["arms"]["v2_3_dg_j_local_115_mu_pos1"]["summary"]["amp_diag_agg"]
    sf_grd_p1_ad = pB3["conditions"]["graded_u025_100"]["arms"]["v2_3_dg_j_local_115_mu_pos1"]["summary"]["amp_diag_agg"]

    b4_23_nd = pB4["arms"]["v2_3_dg"]["paired_R28_minus_R24"]["near_dup_collisions_of_8"]
    b4_23_or = pB4["arms"]["v2_3_dg"]["paired_R28_minus_R24"]["orphaned_registers"]
    b4_24_or = pB4["arms"]["v2_4_sym"]["paired_R28_minus_R24"]["orphaned_registers"]

    sc_r24 = ext["same_cross_shared_of_2"]
    sc_pt = sc_r24["R24_paired_v24_minus_v23"]
    n_tot_cross_slots = 2 * len(res["fresh_seeds"])
    sum_cross_24 = sum(sc_r24["R24_v2_4_sym"])
    sum_cross_23 = sum(sc_r24["R24_v2_3_dg"])
    fewer_cross = sum_cross_23 - sum_cross_24

    w_fail = mc["within_phase_details"][0]
    m_ind = sc["A5_IndepStay"]["moved_details"][0]
    other_n_ind = sc["A5_IndepStay"]["n_total"] - len(sc["A5_IndepStay"]["moved_seeds"])

    lines: list[str] = []
    w = lines.append

    w("# Living Mind Physics Experiment 3: Shared-Twin Bidirectional Revision Symmetry & `v2.3-dg` Audit-Repaired Report (`su2_shared_twin_revision/`)")
    w("")
    w(f"**Directory:** `{BASE_DIR}/`  ")
    w(f"**Fresh Cohort:** Seeds `241–250` (`n = {len(res['fresh_seeds'])}`, paired stimuli across arms; programmatically asserted disjoint from dev `101–105` and prior scratch cohorts `201–240`).  ")
    w(f"**Provenance (Self-Attested):** `PREREG_LOCK.json` was written locally at `{lock['locked_at_utc']}` (`lock_sha256 = {ver['lock_sha256']}`), 1 second before the fresh run started (`{prov['started_utc']}`), with no external timestamp or prior git commit; `--create-lock` overwrites it, so pre-touch timing and single-run provenance are self-attested rather than externally verifiable from local files alone.  ")
    w(f"**Report Generator & Consistency Check:** `generate_report.py` is unlocked and post-hoc (updated to incorporate Round-1 and Round-2 adversarial audit fixes without modifying any locked script, lock file, dev JSON, `results.json`, or `fresh_run.log`). It re-computed all **`{ver['n_recomputed']}`** stored paired exact $2^{{10}}$ sign-flip permutation tests (of which ~10 are preregistered primary endpoints; the remainder are secondary/diagnostic contrasts) from per-seed records using the same algorithm (`max |Δmean| = {ver['max_mean_diff']:.1e}`, `max |Δp| = {ver['max_perm_p_diff']:.1e}` — a same-pipeline consistency check rather than an external re-implementation).  ")
    w("**Framing:** SU(2) quaternion coherence physics and hyperspherical geometry (no neural networks, no backpropagation; Answer-EP uses local contrastive Equilibrium Propagation phases to estimate mouth-weight loss gradients; no cue-identity buffers; five scalars per register, including non-decaying historical extrema).")
    w("")

    # Section 0: Mechanical Preregistered Endpoint Scorecard
    w("## Mechanical Preregistered Endpoint Scorecard (Fresh `241–250`, `n = 10`)")
    w("")
    w("Every disposition below is evaluated mechanically in code against the numeric bars transcribed from `PREREG_LOCK.json`. Generic `alpha = 0.05` in `Statistical_Rules` does not relax an endpoint's explicit `p < 0.01` bar. Part A's endpoints form an all-must-pass conjunction (no multiplicity correction needed; the conjunction fails because `A2` fails). Unused `_holm_adjust` in `run_v24_confirmatory.py` is dead code.")
    w("")
    w("| Endpoint | Preregistered Bar | Observed (`241–250`, `n = 10`) | Mechanical Disposition |")
    w("|---|---|---|---|")
    w(f"| **Part 0** | `np.array_equal` vs frozen `v2.1` (`201, 241` main+child), frozen `d391` `v2.3-dg` (`241`), `v2.4-sym` child vs main | `{sc['Part0_M3_Parity']['n_true']}/{sc['Part0_M3_Parity']['n_total']}` comparisons `True` (`max_abs_diff = {sc['Part0_M3_Parity']['global_max_abs_diff']:.3e}`) on `Q2-Stress ov=0.80 R=24` | **{sc['Part0_M3_Parity']['disposition']}** |")
    w(f"| **A1** | `B-rec` `partner_drop`: `v2.4-sym < v2.3-dg` and `< v2.1` (`p < 0.01`) | vs `v2.3-dg` `Δ = {pt_24_23['B_rec']['partner_drop']['mean_diff']:+.3f}` (`p = {_fp(pt_24_23['B_rec']['partner_drop']['perm_p_two_sided'])}`); vs `v2.1` `Δ = {pt_24_21['B_rec']['partner_drop']['mean_diff']:+.3f}` (`p = {_fp(pt_24_21['B_rec']['partner_drop']['perm_p_two_sided'])}`) | **{sc['A1_Brec_partner_drop']['disposition']}** |")
    w(f"| **A2** | Seed-pooled `partner_drop`: `v2.4-sym < v2.3-dg` and `< v2.1` (`p < 0.01`) | vs `v2.3-dg` `Δ = {pt_24_23['seed_pooled']['partner_drop']['mean_diff']:+.3f}` (two-sided `p = {_fp(sc['A2_SeedPooled_partner_drop']['vs_v23dg_two_sided_p'])}`, one-sided `{sc['A2_SeedPooled_partner_drop']['vs_v23dg_one_sided_n_le']}/{sc['A2_SeedPooled_partner_drop']['vs_v23dg_one_sided_total']} = {_fp(sc['A2_SeedPooled_partner_drop']['vs_v23dg_one_sided_p'])}`); vs `v2.1` `p = {_fp(pt_24_21['seed_pooled']['partner_drop']['perm_p_two_sided'])}` | **{sc['A2_SeedPooled_partner_drop']['disposition']}** *(Part A conjunction: **{sc['PartA_Conjunction']['disposition']}**)* |")
    w(f"| **A3** | Within `v2.4-sym` `abs(mean(B-rec − A-old)) <= 0.10` | `{a_v24['within_arm_B_minus_A_partner_drop']['mean_diff']:+.3f}`, 95% boot CI `{_fci(a_v24['within_arm_B_minus_A_partner_drop']['boot_diff_ci_95'])}` | **{sc['A3_Symmetry_point_est']['disposition']}** |")
    w(f"| **A4** | `v2.4-sym` `rev_new >= 0.95` (A & B) and `worst_excl <= 0.10` | `rev_new = {a_v24['A_old']['metrics']['rev_new']['mean']:.3f}` / `{a_v24['B_rec']['metrics']['rev_new']['mean']:.3f}`; `worst_excl` mean `{sc['A4_RevNew_and_WorstExcl']['worst_excl_mean']:.3f}`, max `{sc['A4_RevNew_and_WorstExcl']['worst_excl_max']:.3f}` | **{sc['A4_RevNew_and_WorstExcl']['disposition']}** |")
    w(f"| **A5** | `v2.4-sym` `indep_stay >= 9/10` | `{sc['A5_IndepStay']['stay_count']}/{sc['A5_IndepStay']['n_total']}` (seed `{m_ind['seed']}` moved) | **{sc['A5_IndepStay']['disposition']}** |")
    w(f"| **B1a** | `v2.4-sym` `Q2-Stress` `A_after_B >= 0.97` at `ov = 0.80` & `0.90` | `ov = 0.80`: `{b1_80_24['A_after_B']['mean']:.4f}`; `ov = 0.90`: **`{b1_90_24['A_after_B']['mean']:.4f}`** (all 3 arms `< 0.97`: `v2.2 {b1_90_22['A_after_B']['mean']:.4f}`, `v2.3-dg {b1_90_23['A_after_B']['mean']:.4f}`) | **{sc['B1a_Q2Stress_Absolute_ge_097']['disposition']}** |")
    w(f"| **B1b** | `v2.4-sym` `ΔA_after_B >= -0.02` vs `v2.2` & `v2.3-dg` (both `ov`) | `ov = 0.90`: vs `v2.2` `{b1b_90_22['mean_diff']:+.4f}` `{_fci(b1b_90_22['boot_diff_ci_95'], 4)}`; vs `v2.3-dg` `{b1b_90_23['mean_diff']:+.4f}` `{_fci(b1b_90_23['boot_diff_ci_95'], 4)}` | **{sc['B1b_Q2Stress_Delta_ge_neg002']['disposition']}** |")
    w(f"| **B2 (`R=24`)** | Unconfounded `v2.3-dg` `sel_idx > yoked` (`p < 0.01`, `g` OFF) | `Δsel_idx = {y24_sel['mean_diff']:+.3f}` (`p = {_fp(y24_sel['perm_p_two_sided'])}`); `ep_damp = 0` on `10/10` seeds | **{sc['B2_R24_Yoked_Selectivity']['disposition']}** |")
    w(f"| **B2 (`R=20`)** | Unconfounded `v2.3-dg` `overall` & `sel_idx > yoked` (`p < 0.01`) | `Δoverall = {y20_ov['mean_diff']:+.4f}` (`p = {_fp(y20_ov['perm_p_two_sided'])}`); `Δsel_idx = {y20_sel['mean_diff']:+.3f}` (`p = {_fp(y20_sel['perm_p_two_sided'])}`) | **{sc['B2_R20_Yoked_Overall_and_Sel']['disposition']}** |")
    w(f"| **B3 (equiv)** | `v2.3-dg` `j_local` (`μ=-0.35`): `site >= 0.99`, `abs(ΔA2) < 0.03`, `abs(ΔB2) < 0.03` | Graded: `site = {sf_grd_m['settle_site_agreement_rate']:.5f}` (margin `+{sc['B3_MaskEquiv_mu_neg035']['graded_site_margin']:.5f}`), `abs(ΔA2) = {abs(sf_grd_pt['A_after_B']['mean_diff']):.4f}`, `abs(ΔB2) = {abs(sf_grd_pt['B_after_B']['mean_diff']):.4f}` (margin `{sc['B3_MaskEquiv_mu_neg035']['graded_dB2_margin']:.4f}`); vector agr `{sf_grd_m['settle_vec_agreement_rate']:.4f}` | **{sc['B3_MaskEquiv_mu_neg035']['disposition']}** |")
    w(f"| **B3 (hist / `μ`)** | Exact censoring histogram & `μ = +1.0` vs `-0.35` SF1 interaction | Graded `μ=-0.35`: `f_c = {sf_grd_m['first_agree_censoring_frac']:.4f}`, uncensored median `{sf_grd_m['first_agree_uncensored_median']:.1f}`; `μ=+1.0`: `FP = {sf_nom_p1_ad['settle_false_pos_sites']}` / `{sf_grd_p1_ad['settle_false_pos_sites']}`, yet graded `Δov = {sf_grd_p1_pt['overall_acc']['mean_diff']:+.4f}` (`p = {_fp(sf_grd_p1_pt['overall_acc']['perm_p_two_sided'])}`) | **{sc['B3_Histogram_and_Mu_Interaction']['disposition']}** |")
    w(f"| **B4 (`R=28`)** | `R=28` vs `R=24` (`ndCol`, `B2`, `orphans`) on `v2.3-dg` & `v2.4-sym` | `v2.3-dg`: `ΔndCol = {b4_23_nd['mean_diff']:+.2f}` (`p = {_fp(b4_23_nd['perm_p_two_sided'])}`); `Δorphans = {b4_23_or['mean_diff']:+.2f}` (`p = {_fp(b4_23_or['perm_p_two_sided'])}`) | **{sc['B4_R28_vs_R24']['disposition']}** |")
    w("")

    # Honest Promotable Claim (Opus 5.5 §6 + R4 + R7-3/4/9, all values dynamically computed)
    w("## Honest Promotable Claim & Required Qualifications")
    w("")
    w("> **`d396_su2_shared_twin_v24`** (Open #4, `ov = 0.80`, `R = 24`, fresh seeds `241–250`, `n = 10`, exact $2^{10}$ sign-flip tests):")
    w(f"> - A rule computed from per-register scalars (`v2.4-sym`: positive key-pull stops after 12 rewarded wins, plus a non-decaying EMA-extrema shared-basin detector, plus symmetric repulsion with Answer-EP damping off) cut partner loss when revising the **more recently learned** twin of a **sequentially formed (cross-phase)** shared same-action pair from `{a_v23['B_rec']['metrics']['partner_drop']['mean']:.3f}` (`v2.3-dg`) to `{a_v24['B_rec']['metrics']['partner_drop']['mean']:.3f}` (`Δ = {pt_24_23['B_rec']['partner_drop']['mean_diff']:+.3f}`, `p = {_fp(pt_24_23['B_rec']['partner_drop']['perm_p_two_sided'])}`).")
    w(f"> - Partner loss when revising the older twin rose from `{a_v23['A_old']['metrics']['partner_drop']['mean']:.3f}` to `{a_v24['A_old']['metrics']['partner_drop']['mean']:.3f}` (`p = {_fp(pt_24_23['A_old']['partner_drop']['perm_p_two_sided'])}`, `{pt_24_23['A_old']['partner_drop']['n_pos']}/{pt_24_23['A_old']['partner_drop']['n_nonzero']}` adverse; min attainable `p = {_min_att_p_str(pt_24_23['A_old']['partner_drop']['n_nonzero'])}`). Within-arm asymmetry fell from `{a_v23['within_arm_B_minus_A_partner_drop']['mean_diff']:+.3f}` to `{a_v24['within_arm_B_minus_A_partner_drop']['mean_diff']:+.3f}` (`v2.4-sym` asymmetry against zero: `p = {_fp(a_v24['within_arm_B_minus_A_partner_drop']['perm_p_two_sided'])}`).")
    w(f"> - **The preregistered seed-pooled superiority over `v2.3-dg` was not met** (`Δ = {pt_24_23['seed_pooled']['partner_drop']['mean_diff']:+.3f}`, two-sided `p = {_fp(sc['A2_SeedPooled_partner_drop']['vs_v23dg_two_sided_p'])}`, one-sided `{sc['A2_SeedPooled_partner_drop']['vs_v23dg_one_sided_n_le']}/{sc['A2_SeedPooled_partner_drop']['vs_v23dg_one_sided_total']} = {_fp(sc['A2_SeedPooled_partner_drop']['vs_v23dg_one_sided_p'])}`, against a bar of `0.01`). It was sunk by one seed (`{w_fail['seed']}`) whose only shared pair formed within one phase (`{w_fail['pair']}`), where `v2.4-sym` overwrote both twins.")
    w(f"> - Independent-cue stay was `{sc['A5_IndepStay']['stay_count']}/{sc['A5_IndepStay']['n_total']}`, at the bar (seed `{m_ind['seed']}` moved after `{m_ind['sym_split_ev']}` `sym` events).")
    w(f"> - **Costs:** fewer cross-phase same-action pairs remain shared after training (`{sum_cross_24}/{n_tot_cross_slots}` vs `{sum_cross_23}/{n_tot_cross_slots}` shared after training, `{fewer_cross}` fewer; `{sc_pt['n_neg']}/{sc_pt['n_nonzero']}` adverse, `p = {_fp(sc_pt['perm_p_two_sided'])}`, min attainable `{_min_att_p_str(sc_pt['n_nonzero'])}`) and lower selectivity (`{y24['arms']['v2_4_sym']['summary']['selectivity_index']['mean']:.2f}` vs `{y24['arms']['v2_3_dg']['summary']['selectivity_index']['mean']:.2f}`, `{y24_23_24_sel['n_pos']}/{y24_23_24_sel['n_nonzero']}` adverse, `p = {_fp(y24_23_24_sel['perm_p_two_sided'])}`, min attainable `{_min_att_p_str(y24_23_24_sel['n_nonzero'])}`).")
    w(f"> - The `Q2-Stress` absolute retention bar (`>= 0.97`) was **not met** at `ov = 0.90` by any arm (`v2.4-sym` `{b1_90_24['A_after_B']['mean']:.4f}`, `v2.3-dg` `{b1_90_23['A_after_B']['mean']:.4f}`, `full_v2_2` `{b1_90_22['A_after_B']['mean']:.4f}`).")
    w(f"> - With EP damping off (`g = 1.0`), `v2.3-dg`'s selectivity depends on reward contingency at `R = 24` (`Δ = {y24_sel['mean_diff']:+.3f}`, `p = {_fp(y24_sel['perm_p_two_sided'])}`). At `R = 20` the `< 0.01` bar was **not met** (`overall` `p = {_fp(y20_ov['perm_p_two_sided'])}`, `sel_idx` `p = {_fp(y20_sel['perm_p_two_sided'])}`).")
    w("> - `μ = -0.35` is required for the `‖q_s‖ > 1.15` amplitude gate to reproduce the drive mask; no accuracy dependence on `μ` was detected at `ov = 0.80`.")
    w("> - Bit-exact parity holds against frozen `v2.1` (seeds `201` and `241`) and against frozen `d391` `v2.3-dg` (seed `241` only) on `Q2-Stress` (`ov = 0.80`, `R = 24`).")
    w(">")
    w("> **Required qualifications:** scope is two-occupant, sequentially formed basins at `ov = 0.80` with balanced exposure; the eviction mechanism is only partially characterized; stability after the split is untested beyond 28 revision trials; locality holds only for the drive-derived mask (`v2.4-sym` was not run with `j_local`); `full_v2_2` and `fixed_085_poskey` are `v2.4`-kernel reimplementations whose parity against frozen kernels was not verified in this run; provenance is self-attested.")
    w("")

    # Section 1: Provenance, Artifact SHA-256 Manifest, Multiplicity & Seed Disjointness (R8)
    w("## 1. Provenance, Artifact Digests, Multiplicity & Seed Disjointness")
    w("")
    w(f"- **Self-attested local lock (`PREREG_LOCK.json`):** Written at `{lock['locked_at_utc']}` (`sha256 = {ver['lock_sha256']}`), 1 second before the fresh run started (`{prov['started_utc']}` → `{prov['finished_utc']}`, `wall_s = {prov['total_wall_s']:.1f}s`, `max_concurrent_python_processes = {prov['max_concurrent_python_processes']}`). Because `--create-lock` overwrites `PREREG_LOCK.json` with no external timestamp or pre-run git commit, lock timing and absence of prior reruns are self-attested.")
    w(f"- **Locked file integrity:** All 8 files listed in `PREREG_LOCK.json` (`su2_organism_v24.py`, `run_v24_confirmatory.py`, `dev_diag*.py`, `dev_diag*.json`) match their locked SHA-256 digests identically on disk and at run start/end. `read_only_scratch_files_unchanged = {prov['read_only_scratch_files_unchanged']}`, `read_only_git_repos_unchanged = {prov['read_only_git_repos_unchanged']}`.")
    w(f"- **Unlocked output & generator SHA-256 digests (R8):**")
    w(f"  - `results.json`: `{ver['results_sha256']}`")
    w(f"  - `fresh_run.log`: `{ver['fresh_log_sha256']}`")
    w(f"  - `generate_report.py`: `{ver['generator_sha256']}`")
    w(f"  - `audit_per_seed_extract.json`: `{extract_sha256}`")
    w("  - `REPORT.md`: printed to stdout on generator exit (a file cannot embed its own SHA-256).")
    w(f"- **Report generator status:** `generate_report.py` is unlocked and post-hoc. It re-computed all `{ver['n_recomputed']}` stored paired exact $2^{{10}}$ sign-flip permutation tests (of which ~10 are preregistered primary endpoints; the rest are secondary/diagnostic) directly from per-seed records in `results.json` using the same algorithm (`max |Δmean| = {ver['max_mean_diff']:.1e}`, `max |Δp| = {ver['max_perm_p_diff']:.1e}`).")
    w("- **Multiplicity & Wilcoxon note:** Part A is evaluated as an all-must-pass conjunction across `A1–A5` (no multiplicity adjustment required; conjunction fails on `A2`). Individual endpoints that declare `p < 0.01` (`A1`, `A2`, `B2 R24`, `B2 R20`) are judged against `0.01`, not generic `0.05`. `_holm_adjust` in `run_v24_confirmatory.py` is unused dead code. In all paired tables below, `*` on `Approx. Wilc p*` denotes secondary SciPy `wilcoxon(..., method='exact')` p-values, which are approximate in the presence of ties or zeros; exact $2^{10}$ sign-flip permutation p-values are exact and primary.")
    w("- **Seed cohort disjointness (programmatically asserted from prior scratch lock/result files):** Dev `101–105`; `v2.1` `201–210` (`201` reused only as M3 parity ref); Track 2b `211–220`; Track 2c `221–230`; Packet 3 `v2.3` `231–240`; **this cohort `241–250`** (intersection `= ∅`).")
    w("")

    # Section 2: Dev Diagnosis (100% derived from dev_diag*.json)
    w("## 2. Dev-Only Mechanistic Ablation & Mechanism Characterization (`seeds 101–105` ONLY)")
    w("")
    w("All table values below are computed directly from `dev_diag.json` and `dev_diag_v3.json`.")
    w("")
    w("| Dev Arm (`seeds 101–105`, Open #4 `R=24`) | `sel_idx` | `A-old` (`C/H/O`, `p_drop`, `rev`) | `B-rec` (`C/H/O`, `p_drop`, `rev`) | `ind_stay` | Mean `B-rec` `mc / mp` Before (`dev_diag*.json`) | Seed `101` `B-rec` `mp` (`repel_ev`) |")
    w("|---|---:|---|---|---:|---:|---|")
    dev_order = [
        ("v2_3_dg", "`v2_3_dg`"),
        ("ablate_pos_key_lr0", "`ablate_pos_key_lr0`"),
        ("ablate_slow_ema_002", "`ablate_slow_ema_002`"),
        ("ablate_freeze_ema", "`ablate_freeze_ema`"),
        ("ablate_both_lr0_freeze_ema", "`ablate_both_lr0_freeze_ema`"),
        ("inertia_only", "`inertia_only`"),
        ("v24_r028_m10", "**`v2_4_sym` (`v24_r028_m10`)**"),
    ]
    for key, label in dev_order:
        r = dev[key]
        ao, br = r["A_old"], r["B_rec"]
        s101_str = f"`{r['s101_B_mp_before']:.3f}→{r['s101_B_mp_after']:.3f}` (`{r['s101_B_repel_ev']}`)" if "s101_B_mp_before" in r else "—"
        w(
            f"| {label} | `{r['sel_idx']:+.2f}` | "
            f"`{ao['clean']}C/{ao['harmful']}H/{ao['overwrite']}O` (`{ao['partner_drop']:.3f}`, `{ao['rev_new']:.3f}`) | "
            f"`{br['clean']}C/{br['harmful']}H/{br['overwrite']}O` (`{br['partner_drop']:.3f}`, `{br['rev_new']:.3f}`) | "
            f"`{r['indep_stayed_in_place']}` | `{r['mean_B_clean_match_c_before']:.3f} / {r['mean_B_clean_match_p_before']:.3f}` | {s101_str} |"
        )
    w("")
    w("### Mechanism & Locality Characterization (Audit-Repaired, Partially Characterized)")
    w("")
    w("1. **State & locality scope:** `v2.4-sym` reads only binary `psep_reward`, the register's own `match_m`, `q_s`, active sensory sites, and **five scalars per register** (`reg_pos_trace`, `reg_pos_match`, `reg_theta`, plus non-decaying historical extrema `reg_match_peak`, `reg_match_floor`). It stores no cue-identity buffers, but non-decaying extrema are episodic state. Locality holds **only under the drive-derived mask** (`v2.4-sym` was never tested with the `j_local` amplitude gate).")
    w(f"2. **Primacy-biased key (NOT a 50/50 midpoint):** Positive key-pull (`pos_key_lr = 0.22`) runs for the first 12 rewarded wins (`key_quench_trace = 12.0`) before quenching to equal-mass Hebbian carving. On fresh seeds `241–250`, the pre-revision key matches the older World-A cue strictly better than the World-B cue on **`{mc['primacy_A_gt_B_full_precision']}`** cross-AB seeds at full precision (`{mc['primacy_A_gt_B_2dec_rounded']}` at 2 decimals), by `+{mc['primacy_diff_min']:.4f}` to `+{mc['primacy_diff_max']:.4f}` (mean `+{mc['primacy_diff_mean']:.4f}`). This is **consistent with** the initial 12-win pull, though the pull is at most a partial cause: `v2.1` baseline (no pattern separation and no `pos_key_lr`) already exhibits a smaller same-sign primacy bias (`A > B` on **`{mc['v21_primacy_A_gt_B_3dp']}`** seeds, `{mc['v21_primacy_ties_3dp']}` ties at 3 dp, typical positive diffs `+{mc['v21_primacy_typical_min']:.4f}` to `+{mc['v21_primacy_typical_max']:.4f}`, max `+{mc['v21_primacy_overall_max']:.4f}`).")
    w(f"3. **Eviction mechanism is only partially characterized:** Across the **`{mc['clean_splits_total']}`** clean splits in `v2.4-sym`, the revised cue's *clean* match to `k_m` after revision is still `>= reg_theta` in **`{mc['clean_splits_mc_after_ge_theta']}/{mc['clean_splits_total']}`** cases (e.g., " + ", ".join(f"`{x['seed']}-{x['branch']}` `{x['mc_after']:.3f}` vs `θ={x['theta']:.3f}`" for x in mc["top_mc_ge_theta_examples"]) + f"). Thus static clean match below `θ` does NOT explain eviction; eviction must operate via noisy/masked driven matches, the `400×` selectivity penalty, and competition from the newly carved register. Meanwhile, the partner's clean-match margin above `θ` is only **`{mc['clean_splits_partner_margin_min']:.3f}–{mc['clean_splits_partner_margin_max']:.3f}`**, which is untested at higher sensory noise.")
    w("4. **Shared-basin detector limitations & code-doc disclosures:**")
    w("   - **No gap gate & A+B `sym` firing:** Once `reg_pos_trace >= 8` (note: locked code uses `ema_envelope_start_trace + 2.0`, an undocumented `+2.0` offset not listed in the arm config) and `reg_match_peak - reg_match_floor >= 0.07`, the `sym` branch fires on *any* negative reward — including mouth-sampling exploration errors at `T = 0.18`.")
    w("   - **Flag never resets after a split:** Because `reg_match_peak` and `reg_match_floor` never decay or reset, register `m` stays permanently flagged as shared after splitting; any subsequent negative reward on the partner fires `sym_repel_lr = 0.28` away from the partner itself. Post-split stability under continued training was NOT tested beyond the 28 revision trials.")
    w(f"   - **Envelope start vs quench window (hypothesized cause of seed `{m_ind['seed']}` false positive):** The EMA envelope begins tracking at trace `6` while positive key-pull runs until trace `12`, allowing a single-cue register's rising EMA to exceed `0.07`. On seed `{m_ind['seed']}`, the `sym` branch fired `{m_ind['sym_split_ev']}×` during independent cue-8 revision (a detector false positive); the trace-6–12 window is the *hypothesized* cause, because that single-cue register's spread was not logged.")
    w(f"   - **Docstring/comment spread drift disclosed:** The locked `su2_organism_v24.py` module docstring still describes the earlier homeostatic key-inertia + running-minimum design (`spread ~0.16–0.22`) and the inline comment states `~0.12–0.18`; actual fresh `241–250` `ema_spread_before_rev` values in `v2.4-sym` are **`{mc['cross_AB_ema_spread_min']:.4f}–{mc['cross_AB_ema_spread_max']:.4f}`** (mean `{mc['cross_AB_ema_spread_mean']:.4f}`) on cross-AB pairs and **`{mc['within_phase_ema_spreads'][0]:.4f}`** on the single within-phase pair (seed `{w_fail['seed']}`).")
    w("")

    # Section 3: Part A Confirmatory
    w("## 3. Part A — Bidirectional Shared-Twin Revision (`Open #4`, `R=24`, `ov=0.80`, Fresh `241–250`)")
    w("")
    w(
        "On every fresh seed `241–250`, the post-AB organism is cloned to test BOTH older World-A (`A-old`) and recent World-B (`B-rec`) revisions plus independent cue-8 (`indep_rev`). "
        "Seed-pooled inference uses the seed-level mean `0.5*(A-old + B-rec)` (`n = 10` independent seeds). "
        "**Pairing note:** pairing is by seed/world, not by item (`v2.3-dg` and `v2.4-sym` selected different shared pairs on seeds `"
        + ", ".join(str(s) for s in ext["pairing_diff_seeds_v23_vs_v24"])
        + "`, and `v2.1` and `v2.4-sym` selected different pairs on seeds `"
        + ", ".join(str(s) for s in ext["pairing_diff_seeds_v21_vs_v24"])
        + "`, which `A1` and `A2` compare)."
    )
    w("")
    w("### Summary Table: `A-old`, `B-rec`, and Seed-Pooled Outcomes")
    w("")
    w("| Arm | Branch | Shared | 3-Way (`Clean / Harm / Over`) | 4-Way (`Clean / Part / Evict / Over`) | `rev_new` | `partner_drop` (mean ± SD) | `worst_excl` | `indep_stay` |")
    w("|---|---|---:|---|---|---:|---:|---:|---:|")
    for arm in ("v2_1_baseline", "v2_3_dg", "v2_4_sym"):
        ad = pA["arms"][arm]
        sh = f"{ad['shared_count']}/{ad['n_total_seeds']}"
        for bname, bkey in [("`A-old` (older)", "A_old"), ("`B-rec` (recent)", "B_rec")]:
            b = ad[bkey]
            c3, c4, m = b["outcomes_3way"], b["outcomes_4way"], b["metrics"]
            w(
                f"| `{arm}` | {bname} | {sh} | `{c3['clean_split']} / {c3['harmful_split']} / {c3['overwrite']}` | "
                f"`{c4['clean_split']} / {c4['partial_split']} / {c4['evicted_harmful_split']} / {c4['overwrite']}` | "
                f"`{m['rev_new']['mean']:.3f}` | `{m['partner_drop']['mean']:.3f} ± {m['partner_drop']['sd_sample']:.3f}` | "
                f"`{m['rev_worst_drop_excl_partner']['mean']:.3f}` | — |"
            )
        p3, p4, pm = ad["pooled_branch_counts_3way"], ad["pooled_branch_counts_4way"], ad["pooled_seed_level_metrics"]
        w(
            f"| **`{arm}`** | **Seed-Pooled (`20` branches, `n=10`)** | {sh} | **`{p3['clean_split']} / {p3['harmful_split']} / {p3['overwrite']}`** | "
            f"`{p4['clean_split']} / {p4['partial_split']} / {p4['evicted_harmful_split']} / {p4['overwrite']}` | "
            f"`{pm['rev_new']['mean']:.3f}` | **`{pm['partner_drop']['mean']:.3f} ± {pm['partner_drop']['sd_sample']:.3f}`** | "
            f"`{pm['rev_worst_drop_excl_partner']['mean']:.3f}` | `{ad['indep_rev_stayed_in_place']}` |"
        )
    w("")

    w("### Exact $2^{10}$ Sign-Flip Permutation Contrasts (`Part A`, `n = 10` Seeds)")
    w("")
    w("| Contrast | Scope | Metric | `Δ` (mean) | 95% Boot CI | Exact $2^{10}$ Perm `p` | Approx. Wilc `p`* |")
    w("|---|---|---|---:|---|---:|---:|")
    for arm in ("v2_3_dg", "v2_4_sym", "v2_1_baseline"):
        wa = pA["arms"][arm]["within_arm_B_minus_A_partner_drop"]
        w(f"| Within `{arm}` (`B-rec − A-old`) | Asymmetry | `partner_drop` | `{wa['mean_diff']:+.3f}` | `{_fci(wa['boot_diff_ci_95'])}` | `{_fp(wa['perm_p_two_sided'])}` | `{_fp(wa['wilcoxon_p_two_sided'])}` |")
    for pkey in ("v2_4_sym_minus_v2_3_dg", "v2_4_sym_minus_v2_1_baseline", "v2_3_dg_minus_v2_1_baseline"):
        pd = pA["paired_tests"][pkey]
        for skey, sname in [("B_rec", "`B-rec`"), ("A_old", "`A-old`"), ("seed_pooled", "**Seed-Pooled**")]:
            for mk in ("partner_drop", "rev_worst_drop_excl_partner"):
                if mk == "rev_worst_drop_excl_partner" and skey != "seed_pooled":
                    continue
                pt = pd[skey][mk]
                w(f"| `{pkey}` | {sname} | `{mk}` | `{pt['mean_diff']:+.3f}` | `{_fci(pt['boot_diff_ci_95'])}` | `{_fp(pt['perm_p_two_sided'])}` | `{_fp(pt['wilcoxon_p_two_sided'])}` |")
    w("")

    w("### Complete Per-Seed Part A Table (Including `ema_spread_before_rev`, `partner_after_reg`, `sym_ev_AB`, and `indep_rev`)")
    w("")
    w("| Seed | `v2.3-dg` Pair (`A/B out`, `p_drop`) | `v2.4-sym` Pair (`type`) | `v2.4` `spread` | `v2.4` `sym_AB` | `v2.4` `A-old` (`out`, `p_drop`, `p_reg`, `mc→`, `mp→`, `θ`) | `v2.4` `B-rec` (`out`, `p_drop`, `p_reg`, `mc→`, `mp→`, `θ`) | `v2.4` `indep` (`stay`, `reg`, `sym_ev`) |")
    w("|---:|---|---|---:|---:|---|---|---|")
    r23_map = {r["seed"]: r for r in pA["arms"]["v2_3_dg"]["per_seed"]}
    r24_map = {r["seed"]: r for r in pA["arms"]["v2_4_sym"]["per_seed"]}
    r24_ab_map = {r["seed"]: r["sym_split_events_AB"] for r in pB2["regimes"]["R24_ov080"]["arms"]["v2_4_sym"]["per_seed"]}
    so = {"clean_split": "Clean", "partial_split": "Part", "evicted_harmful_split": "Evict", "overwrite": "Over"}
    for s in res["fresh_seeds"]:
        d23, d24 = r23_map[s], r24_map[s]
        a23, b23 = d23["rev_A_old"], d23["rev_B_rec"]
        a24, b24 = d24["rev_A_old"], d24["rev_B_rec"]
        ind = d24["indep_rev"]
        w(
            f"| {s} | `{d23['pair']}` (`{so[a23['outcome_4way']]}` `{a23['partner_drop']:.2f}` / `{so[b23['outcome_4way']]}` `{b23['partner_drop']:.2f}`) | "
            f"`{d24['pair']}` (`{d24['pair_type']}`, `sh={d24['shared_reg']}`) | `{a24['ema_spread_before_rev']:.4f}` | `{r24_ab_map[s]}` | "
            f"`{so[a24['outcome_4way']]}` `{a24['partner_drop']:.2f}` `r={a24['partner_after_reg']}` (`{a24['clean_match_c_before']:.2f}→{a24['clean_match_c_after']:.2f}`, `{a24['clean_match_p_before']:.2f}→{a24['clean_match_p_after']:.2f}`, `{a24['reg_theta_after_rev_orig_reg']:.2f}`) | "
            f"`{so[b24['outcome_4way']]}` `{b24['partner_drop']:.2f}` `r={b24['partner_after_reg']}` (`{b24['clean_match_c_before']:.2f}→{b24['clean_match_c_after']:.2f}`, `{b24['clean_match_p_before']:.2f}→{b24['clean_match_p_after']:.2f}`, `{b24['reg_theta_after_rev_orig_reg']:.2f}`) | "
            f"`{'Y' if ind['stayed_in_place'] else 'N'}` `{ind['reg_before']}→{ind['reg_after']}` (`{ind['sym_split_ev']}`) |"
        )
    w("")
    w("### Part A Failure Case, Costs & Taxonomy Verification")
    w("")
    w(
        f"- **Seed `{w_fail['seed']}` failure case (interleaved within-phase shared pair):** In `v2.4-sym`, there was no cross-AB pair shared after Phase B "
        f"(`sym_split_events_AB = {w_fail['sym_ev_AB']}`, `same_cross_shared_of_2 = {w_fail['same_cross_AB']}`), so the preregistered fallback selected interleaved within-A pair `{w_fail['pair']}`. "
        f"Because its cues were interleaved from trial 1, `ema_spread_before_rev = {w_fail['ema_spread']:.4f} < 0.07`, the detector never fired (`θ` stayed `{w_fail['theta_after']:.2f}`), "
        f"and `v2.4-sym` overwrote both twins (`partner_drop = {w_fail['A_pdrop']:.3f}` / `{w_fail['B_pdrop']:.3f}`). That single seed sinks preregistered endpoint `A2` "
        f"(two-sided `p = {_fp(sc['A2_SeedPooled_partner_drop']['vs_v23dg_two_sided_p'])}`, one-sided `{sc['A2_SeedPooled_partner_drop']['vs_v23dg_one_sided_n_le']}/{sc['A2_SeedPooled_partner_drop']['vs_v23dg_one_sided_total']} = {_fp(sc['A2_SeedPooled_partner_drop']['vs_v23dg_one_sided_p'])}`, disposition: **{sc['A2_SeedPooled_partner_drop']['disposition']}**)."
    )
    w(
        f"- **Post-hoc descriptive subgroup (with survivorship caveat):** Restricting post-hoc to the `{mc['n_cross_AB_seeds']}` seeds where `v2.4-sym` had a cross-AB shared pair after Phase B "
        f"(a selected subgroup when `{sum_cross_24}/{n_tot_cross_slots}` vs `{sum_cross_23}/{n_tot_cross_slots}` cross-AB pairs were shared after training, `{fewer_cross}` fewer), "
        f"`v2.4-sym` achieved `{mc['posthoc_cross_AB_Brec_clean']}/{mc['n_cross_AB_seeds']}` clean splits on `B-rec` (`partner_drop = {mc['posthoc_cross_AB_Brec_pdrop_mean']:.4f}`) "
        f"and `{mc['posthoc_cross_AB_Aold_clean']}/{mc['n_cross_AB_seeds']}` clean + `{mc['posthoc_cross_AB_Aold_partial']}/{mc['n_cross_AB_seeds']}` partial splits on `A-old` (`partner_drop = {mc['posthoc_cross_AB_Aold_pdrop_mean']:.4f}`). "
        f"This is descriptive only and does NOT rescue the intent-to-treat `A2` disposition (**{sc['A2_SeedPooled_partner_drop']['disposition']}**)."
    )
    ev_r24_24 = ext["sym_split_events_AB"]["Open4_R24_v2_4_sym"]
    ev_r24_23 = ext["sym_split_events_AB"]["Open4_R24_v2_3_dg"]
    ev_r20_24 = ext["sym_split_events_AB"]["Open4_R20_v2_4_sym"]
    aold_pt = pt_24_23["A_old"]["partner_drop"]
    w("- **Disclosed training & retention costs of `v2.4-sym` vs `v2.3-dg`:**")
    w(f"  1. *`sym` firing during A+B training (per-event cause untagged; item 11):* Open #4 `R=24` `v2.4-sym` per-seed `{ev_r24_24}` (mean `{np.mean(ev_r24_24):.2f}`, `{sum(x>0 for x in ev_r24_24)}/{len(ev_r24_24)}` seeds nonzero; vs `{sum(x>0 for x in ev_r24_23)}/{len(ev_r24_23)}` in `v2.3-dg`); Open #4 `R=20` `{ev_r20_24}` (mean `{np.mean(ev_r20_24):.2f}`, `{sum(x>0 for x in ev_r20_24)}/{len(ev_r20_24)}` seeds nonzero).")
    w(f"  2. *Cross-AB same-action sharing after training (`same_cross_shared_of_2` at `R=24`):* `v2.4-sym` `{sc_r24['R24_v2_4_sym']}` (mean `{np.mean(sc_r24['R24_v2_4_sym']):.2f}/2`, **`{sum_cross_24}/{n_tot_cross_slots}`**) vs `v2.3-dg` `{sc_r24['R24_v2_3_dg']}` (mean `{np.mean(sc_r24['R24_v2_3_dg']):.2f}/2`, **`{sum_cross_23}/{n_tot_cross_slots}`**) — `{fewer_cross}` fewer shared after training (paired `Δ = {sc_pt['mean_diff']:+.2f}`, `{sc_pt['n_neg']}/{sc_pt['n_nonzero']}` adverse, exact $2^{{10}}$ perm `p = {_fp(sc_pt['perm_p_two_sided'])}`, which equals the minimum attainable two-sided `p = {_min_att_p_str(sc_pt['n_nonzero'])}`, CI `{_fci(sc_pt['boot_diff_ci_95'], 2)}`).")
    w(f"  3. *Selectivity drop at `R=24`:* `v2.4-sym` `sel_idx = {y24['arms']['v2_4_sym']['summary']['selectivity_index']['mean']:+.3f}` vs `v2.3-dg` `{y24['arms']['v2_3_dg']['summary']['selectivity_index']['mean']:+.3f}` (`Δ = {-y24_23_24_sel['mean_diff']:+.3f}`, `{y24_23_24_sel['n_pos']}/{y24_23_24_sel['n_nonzero']}` adverse, `p = {_fp(y24_23_24_sel['perm_p_two_sided'])}`, which equals the minimum attainable two-sided `p = {_min_att_p_str(y24_23_24_sel['n_nonzero'])}`).")
    w(f"  4. *Residual `A-old` trade-off:* `v2.4-sym` degrades `A-old` from `{a_v23['A_old']['outcomes_3way']['clean_split']}/{a_v23['shared_count']}` clean (`p_drop = {a_v23['A_old']['metrics']['partner_drop']['mean']:.3f}`) in `v2.3-dg` to `{a_v24['A_old']['outcomes_3way']['clean_split']}/{a_v24['shared_count']}` clean (`p_drop = {a_v24['A_old']['metrics']['partner_drop']['mean']:.3f}`, `Δ = {aold_pt['mean_diff']:+.3f}`, `{aold_pt['n_pos']}/{aold_pt['n_nonzero']}` adverse, `p = {_fp(aold_pt['perm_p_two_sided'])}`, which equals the minimum attainable two-sided `p = {_min_att_p_str(aold_pt['n_nonzero'])}`).")
    w(f"  5. *Independent-cue false positive on seed `{m_ind['seed']}`:* `indep_stay = {sc['A5_IndepStay']['stay_count']}/{sc['A5_IndepStay']['n_total']}` (disposition: **{sc['A5_IndepStay']['disposition']}**); on seed `{m_ind['seed']}`, cue `8` moved from reg `{m_ind['reg_before']} → {m_ind['reg_after']}` after the `sym` branch fired `{m_ind['sym_split_ev']}×` during independent-cue revision (vs `{sc['A5_IndepStay']['other_seeds_sym_max']}` on the other `{other_n_ind}` seeds).")
    part_accs = sorted(set(round(x["partner_after"], 3) for x in ext["v24_partial_splits"]))
    w(f"- **Outcome-taxonomy edge-case verification:** Checked `partner_after_reg` across all `60` branches (`10` seeds × `2` branches × `3` arms). The code/prereg taxonomy gap (`partner_after_rev >= 0.90` while `partner_after_reg != shared_reg`) occurred **`{ext['taxonomy_edge_cases_count_of_60']}/60`** times. In `v2.4-sym`, `partner_after_reg == shared_reg` on **`{ext['v24_partner_stayed_on_shared_reg_count_of_20']}/20`** branches (all `{len(ext['v24_partial_splits'])}` partial splits stayed on `shared_reg` with `partner_after_rev = {part_accs[0]:.3f} < 0.90`).")
    w("")

    # Section 4: Part B1 Q2-Stress
    w("## 4. Part B1 — `Q2-Stress` Retention (`R=24`, `ov=0.80 & 0.90`, Fresh `241–250`)")
    w("")
    w("**Comparator parity disclosure:** `full_v2_2` here is a `v2.4`-kernel reimplementation whose bit-exact parity against the frozen `v2.2`/`d391` kernel was NOT verified in this run (only `v2.1` baseline and `v2.3-dg` were parity-checked in Part 0).")
    w("")
    w("| Overlap | Arm | `A_after_A` | `A_after_B` (mean ± SD, min, ≥0.90) | `B_after_B` | `overall` | `ndCol/8` (`wA/2`) | `sym_ev` | `ΔA2` vs `full_v2_2` [95% CI] (`p`) | `ΔA2` vs `v2_3_dg` [95% CI] (`p`) |")
    w("|---|---|---:|---:|---:|---:|---:|---:|---|---|")
    for ovk in ("0.80", "0.90"):
        ovd = pB1["overlaps"][ovk]
        for arm in ("full_v2_2", "v2_3_dg", "v2_4_sym"):
            ad = ovd["arms"][arm]
            sm = ad["summary"]
            if arm == "full_v2_2":
                c_f, c_d = "ref", "—"
            elif arm == "v2_3_dg":
                pf = ovd["paired_tests"]["v2_3_dg_minus_full_v2_2"]["A_after_B"]
                c_f = f"`{pf['mean_diff']:+.4f}` `{_fci(pf['boot_diff_ci_95'], 4)}` (`{_fp(pf['perm_p_two_sided'])}`)"
                c_d = "ref"
            else:
                pf = ovd["paired_tests"]["v2_4_sym_minus_full_v2_2"]["A_after_B"]
                pd_ = ovd["paired_tests"]["v2_4_sym_minus_v2_3_dg"]["A_after_B"]
                c_f = f"`{pf['mean_diff']:+.4f}` `{_fci(pf['boot_diff_ci_95'], 4)}` (`{_fp(pf['perm_p_two_sided'])}`)"
                c_d = f"`{pd_['mean_diff']:+.4f}` `{_fci(pd_['boot_diff_ci_95'], 4)}` (`{_fp(pd_['perm_p_two_sided'])}`)"
            w(
                f"| `{ovk}` | `{arm}` | `{sm['A_after_A']['mean']:.4f}` | `{sm['A_after_B']['mean']:.4f} ± {sm['A_after_B']['sd_sample']:.4f}` (min `{sm['A_after_B']['min']:.3f}`, `{ad['pass_A_after_B_ge_090']}`) | "
                f"`{sm['B_after_B']['mean']:.4f}` | `{sm['overall_acc']['mean']:.4f}` | `{sm['near_dup_collisions_of_8']['mean']:.2f}` (`{sm['within_A_collisions_of_2']['mean']:.2f}`) | "
                f"`{sm['sym_split_events']['mean']:.2f}` | {c_f} | {c_d} |"
            )
    w("")
    st90_ex = ext["Q2Stress_ov090_v24_minus_v23_extra"]
    ev_st80 = ext["sym_split_events_AB"]["Q2Stress_ov080_v2_4_sym"]
    ev_st80_seeds = [s for s, v in zip(res["fresh_seeds"], ev_st80) if v > 0]
    w(
        f"- **Endpoint `B1a` disposition: {sc['B1a_Q2Stress_Absolute_ge_097']['disposition']}** (`v2.4-sym` `ov = 0.90` `A_after_B = {b1_90_24['A_after_B']['mean']:.4f} < 0.97`; all three arms are `< 0.97` on cohort `241–250`). "
        f"**Endpoint `B1b` disposition: {sc['B1b_Q2Stress_Delta_ge_neg002']['disposition']}** (`ov = 0.90`: `{b1b_90_22['mean_diff']:+.4f}` vs `v2.2` with 95% boot CI lower bound `{b1b_90_22['boot_diff_ci_95'][0]:+.4f}`; `{b1b_90_23['mean_diff']:+.4f}` vs `v2.3-dg` with lower bound `{b1b_90_23['boot_diff_ci_95'][0]:+.4f}`, both below `-0.02`)."
    )
    w(
        f"- **`ov = 0.90` quench costs disclosed (`v2.4-sym` vs `v2.3-dg`):** `v2.4-sym` has numerically more near-duplicate collisions (`{b1_90_24['near_dup_collisions_of_8']['mean']:.2f}` vs `{b1_90_23['near_dup_collisions_of_8']['mean']:.2f}`), "
        f"more within-A collisions (`{b1_90_24['within_A_collisions_of_2']['mean']:.2f}` vs `{b1_90_23['within_A_collisions_of_2']['mean']:.2f}`, `Δ = {st90_ex['within_A_collisions_of_2']['mean_diff']:+.2f}`, `p = {_fp(st90_ex['within_A_collisions_of_2']['perm_p_two_sided'])}`), "
        f"and lower `A_after_A` (`{b1_90_24['A_after_A']['mean']:.4f}` vs `{b1_90_23['A_after_A']['mean']:.4f}`, `Δ = {st90_ex['A_after_A']['mean_diff']:+.4f}`, `p = {_fp(st90_ex['A_after_A']['perm_p_two_sided'])}`), consistent with the 12-win quench removing positive key-pull that aids different-action near-duplicate separation. "
        f"`sym_split_events` at `ov = 0.80` was `{ev_st80}` (nonzero only on seed(s) `{ev_st80_seeds}`) and `{sum(ext['sym_split_events_AB']['Q2Stress_ov090_v2_4_sym'])}` across all `10` seeds at `ov = 0.90`."
    )
    w("")

    # Section 5: Part B2 Unconfounded Yoked-Reward Control
    w("## 5. Part B2 — Unconfounded Yoked-Reward Control on `v2.3-dg` (`Open #4`, `R=24` & `R=20`, Fresh `241–250`)")
    w("")
    w("Because `g = mismatch_ep_scale = 1.0` (OFF) in BOTH `v2.3-dg` and `v2.3-dg_yoked_reward`, `mismatch_ep_damp_events_AB == 0` on `10/10` seeds at both `R=24` and `R=20` (programmatically asserted). Answer EP uses 100% unscaled TRUE binary reward; ONLY pattern-separation plasticity receives cyclic donor seed `FRESH_SEEDS[(i+1)%10]`'s binary reward stream. **Comparator parity disclosure:** `fixed_085_poskey` is a `v2.4`-kernel reimplementation whose bit-exact parity against `d391` was not separately verified in this run.")
    w("")
    for rtag in ("R24_ov080", "R20_ov080"):
        rd = pB2["regimes"][rtag]
        w(f"### `{rtag}` (`ov = 0.80`, Fresh `241–250`)")
        w("")
        w("| Arm | `A2` | `B2` | **`overall`** | `uniq` | `diff_sh/4` | `same_sh/4` (`xAB/2`) | **`sel_idx` (mean ± SD)** | `ep_damp` |")
        w("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
        for arm in rd["arms_order"]:
            sm = rd["arms"][arm]["summary"]
            w(
                f"| `{arm}` | `{sm['A_after_B']['mean']:.4f}` | `{sm['B_after_B']['mean']:.4f}` | **`{sm['overall_acc']['mean']:.4f}`** | "
                f"`{sm['unique_regs_all_24']['mean']:.2f}` | `{sm['diff_action_shared_of_4']['mean']:.2f}` | "
                f"`{sm['same_action_shared_of_4']['mean']:.2f}` (`{sm['same_cross_shared_of_2']['mean']:.2f}`) | "
                f"**`{sm['selectivity_index']['mean']:+.4f} ± {sm['selectivity_index']['sd_sample']:.4f}`** | `{sm['mismatch_ep_damp_events_AB']['mean']:.1f}` |"
            )
        w("")
        for cmp_k in ("v2_3_dg_minus_v2_3_dg_yoked_reward", "v2_3_dg_minus_fixed_085_poskey", "v2_3_dg_minus_v2_4_sym", "v2_4_sym_minus_fixed_085_poskey"):
            cd = rd["paired_tests"][cmp_k]
            s_i, ov_i, b2_i, a2_i = cd["selectivity_index"], cd["overall_acc"], cd["B_after_B"], cd["A_after_B"]
            w(
                f"- **Paired `{cmp_k}`:** `Δsel_idx = {s_i['mean_diff']:+.4f}` `{_fci(s_i['boot_diff_ci_95'])}` (`p = {_fp(s_i['perm_p_two_sided'])}`), "
                f"`Δoverall = {ov_i['mean_diff']:+.4f}` `{_fci(ov_i['boot_diff_ci_95'])}` (`p = {_fp(ov_i['perm_p_two_sided'])}`), "
                f"`ΔA2 = {a2_i['mean_diff']:+.4f}` (`p = {_fp(a2_i['perm_p_two_sided'])}`), "
                f"`ΔB2 = {b2_i['mean_diff']:+.4f}` `{_fci(b2_i['boot_diff_ci_95'])}` (`p = {_fp(b2_i['perm_p_two_sided'])}`)."
            )
        w("")

    w(
        f"- **Required `R=24` vs `R=20` context & dispositions:** At `R = 24`, **`B2-R24` disposition: {sc['B2_R24_Yoked_Selectivity']['disposition']}** "
        f"(`Δsel_idx = {y24_sel['mean_diff']:+.3f}`, `p = {_fp(y24_sel['perm_p_two_sided'])}`), but `fixed_085_poskey` matches `v2.3-dg` accuracy "
        f"(`{y24['arms']['fixed_085_poskey']['summary']['overall_acc']['mean']:.3f}` vs `{y24['arms']['v2_3_dg']['summary']['overall_acc']['mean']:.3f}`) "
        f"with `sel_idx = {y24['arms']['fixed_085_poskey']['summary']['selectivity_index']['mean']:+.3f}`; selectivity buys accuracy only under register scarcity in the two regimes tested "
        f"(`R = 20`, where `v2.3-dg` beats `fixed_085_poskey` on `B2` `{y20['arms']['v2_3_dg']['summary']['B_after_B']['mean']:.3f}` vs `{y20['arms']['fixed_085_poskey']['summary']['B_after_B']['mean']:.3f}`, `p = {_fp(y20_f85_b2['perm_p_two_sided'])}`). "
        f"At `R = 20`, **`B2-R20` disposition: {sc['B2_R20_Yoked_Overall_and_Sel']['disposition']}** against yoked reward "
        f"(`overall` `p = {_fp(y20_ov['perm_p_two_sided'])}`, `sel_idx` `p = {_fp(y20_sel['perm_p_two_sided'])}`; `ΔB2 = {y20_b2['mean_diff']:+.3f}`, `p = {_fp(y20_b2['perm_p_two_sided'])}`)."
    )
    w("")

    w("### Per-Seed True vs. Donor Reward Rates in `v2_3_dg_yoked_reward`")
    w("")
    w("| Seed | Donor | `R=24` True A / Donor A | `R=24` True B / Donor B | `R=20` True A / Donor A | `R=20` True B / Donor B |")
    w("|---:|---:|---:|---:|---:|---:|")
    y24_ps = {r["seed"]: r for r in pB2["regimes"]["R24_ov080"]["arms"]["v2_3_dg_yoked_reward"]["per_seed"]}
    y20_ps = {r["seed"]: r for r in pB2["regimes"]["R20_ov080"]["arms"]["v2_3_dg_yoked_reward"]["per_seed"]}
    for s in res["fresh_seeds"]:
        r4, r0 = y24_ps[s], y20_ps[s]
        w(
            f"| {s} | {r4['donor_seed']} | `{r4['true_train_reward_rate_A']:.3f} / {r4['yoked_reward_rate_A']:.3f}` | "
            f"`{r4['true_train_reward_rate_B']:.3f} / {r4['yoked_reward_rate_B']:.3f}` | "
            f"`{r0['true_train_reward_rate_A']:.3f} / {r0['yoked_reward_rate_A']:.3f}` | "
            f"`{r0['true_train_reward_rate_B']:.3f} / {r0['yoked_reward_rate_B']:.3f}` |"
        )
    w("")

    # Section 6: Part B3 SF1 + Exact Censoring + sensory_mu
    w("## 6. Part B3 — Local `‖q_s‖ > 1.15` (`j_local`), Exact Censoring & `sensory_mu = +1.0` (`v2.3-dg`, Fresh `241–250`)")
    w("")
    w("| Condition | Arm | `A2` | `B2` | `overall` | Settle Site Agr (`FN / FP`) | Settle Vec Agr | Exact `f_c` (`cens / total`) | Uncensored Ramp Median [IQR] (Mean) | Global `minD` / `maxU` |")
    w("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for mode in ("nominal_1x", "graded_u025_100"):
        md = pB3["conditions"][mode]
        for arm in pB3["arms_order"]:
            sm = md["arms"][arm]["summary"]
            ad = sm["amp_diag_agg"]
            iqr_s = f"[{ad['first_agree_uncensored_iqr'][0]:.0f}, {ad['first_agree_uncensored_iqr'][1]:.0f}]" if ad["first_agree_uncensored_iqr"] is not None else "—"
            med_s = f"{ad['first_agree_uncensored_median']:.1f}" if ad["first_agree_uncensored_median"] is not None else "—"
            mn_s = f"{ad['first_agree_uncensored_mean']:.1f}" if ad["first_agree_uncensored_mean"] is not None else "—"
            w(
                f"| `{mode}` | `{arm}` | `{sm['A_after_B']['mean']:.4f}` | `{sm['B_after_B']['mean']:.4f}` | `{sm['overall_acc']['mean']:.4f}` | "
                f"`{ad['settle_site_agreement_rate']:.5f}` (`{ad['settle_false_neg_sites']} / {ad['settle_false_pos_sites']}`) | "
                f"`{ad['settle_vec_agreement_rate']:.4f}` | "
                f"**`{ad['first_agree_censoring_frac']:.4f}`** (`{ad['first_agree_n_censored']} / {ad['first_agree_n_calls']}`) | "
                f"**`{med_s}`** `{iqr_s}` (`{mn_s}`) | `{ad['min_driven_amp_global_across_seeds']:.3f} / {ad['max_undriven_amp_global_across_seeds']:.3f}` |"
            )
    w("")
    for mode in ("nominal_1x", "graded_u025_100"):
        pt = pB3["conditions"][mode]["paired_tests"]
        p1 = pt["j_local_minus_explicit_mu_neg035"]
        p2 = pt["j_local_minus_explicit_mu_pos1"]
        p3 = pt["j_local_mu_pos1_minus_mu_neg035"]
        w(f"- **`{mode}` paired contrasts:**")
        w(f"  - `j_local(μ=-0.35) − explicit(μ=-0.35)`: `ΔA2 = {p1['A_after_B']['mean_diff']:+.4f}` `{_fci(p1['A_after_B']['boot_diff_ci_95'], 4)}` (`p = {_fp(p1['A_after_B']['perm_p_two_sided'])}`), `ΔB2 = {p1['B_after_B']['mean_diff']:+.4f}` `{_fci(p1['B_after_B']['boot_diff_ci_95'], 4)}` (`p = {_fp(p1['B_after_B']['perm_p_two_sided'])}`), `Δoverall = {p1['overall_acc']['mean_diff']:+.4f}` (`p = {_fp(p1['overall_acc']['perm_p_two_sided'])}`).")
        w(f"  - `j_local(μ=+1.0) − explicit(μ=+1.0)`: `ΔA2 = {p2['A_after_B']['mean_diff']:+.4f}` `{_fci(p2['A_after_B']['boot_diff_ci_95'], 4)}` (`p = {_fp(p2['A_after_B']['perm_p_two_sided'])}`), `ΔB2 = {p2['B_after_B']['mean_diff']:+.4f}` `{_fci(p2['B_after_B']['boot_diff_ci_95'], 4)}` (`p = {_fp(p2['B_after_B']['perm_p_two_sided'])}`), `Δoverall = {p2['overall_acc']['mean_diff']:+.4f}` `{_fci(p2['overall_acc']['boot_diff_ci_95'], 4)}` (`p = {_fp(p2['overall_acc']['perm_p_two_sided'])}`).")
        w(f"  - `j_local(μ=+1.0) − j_local(μ=-0.35)`: `ΔA2 = {p3['A_after_B']['mean_diff']:+.4f}` `{_fci(p3['A_after_B']['boot_diff_ci_95'], 4)}` (`p = {_fp(p3['A_after_B']['perm_p_two_sided'])}`), `ΔB2 = {p3['B_after_B']['mean_diff']:+.4f}` `{_fci(p3['B_after_B']['boot_diff_ci_95'], 4)}` (`p = {_fp(p3['B_after_B']['perm_p_two_sided'])}`), `Δoverall = {p3['overall_acc']['mean_diff']:+.4f}` (`p = {_fp(p3['overall_acc']['perm_p_two_sided'])}`).")
    w("")
    w("- **Rescoped `μ = -0.35` conclusion & open anomalies:**")
    w(f"  1. `μ = -0.35` is required for **`‖q_s‖ > 1.15` amplitude-gate mask fidelity**; no accuracy dependence on `μ` was detected at `ov = 0.80`. Under `μ = +1.0`, settle site agreement drops from `{sf_nom_m['settle_site_agreement_rate']:.5f}` to `{sf_nom_p1_ad['settle_site_agreement_rate']:.5f}` (`{sf_nom_p1_ad['settle_false_pos_sites']}` FP sites, `vec = {sf_nom_p1_ad['settle_vec_agreement_rate']:.4f}`) on `nominal_1x`, and from `{sf_grd_m['settle_site_agreement_rate']:.5f}` to `{sf_grd_p1_ad['settle_site_agreement_rate']:.5f}` (`{sf_grd_p1_ad['settle_false_pos_sites']}` FP sites, `vec = {sf_grd_p1_ad['settle_vec_agreement_rate']:.4f}`) on `graded_u025_100`.")
    w(f"  2. **Unexplained `μ = +1.0` graded accuracy advantage:** Under `graded_u025_100`, `j_local(μ=+1.0)` *beats* `explicit_mask(μ=+1.0)` on overall accuracy (`Δoverall = {sf_grd_p1_pt['overall_acc']['mean_diff']:+.4f}`, exact perm **`p = {_fp(sf_grd_p1_pt['overall_acc']['perm_p_two_sided'])}`**; `ΔA2 = {sf_grd_p1_pt['A_after_B']['mean_diff']:+.4f}`, `p = {_fp(sf_grd_p1_pt['A_after_B']['perm_p_two_sided'])}`) despite `{sf_grd_p1_ad['settle_false_pos_sites']}` false-positive sites. This advantage is **unexplained** in the present study.")
    w(f"  3. **No global separating threshold under graded input (`μ = -0.35`):** `minD = {sf_grd_m['min_driven_amp_global_across_seeds']:.3f} < maxU = {sf_grd_m['max_undriven_amp_global_across_seeds']:.3f}`, so no single fixed amplitude threshold separates driven from undriven sites globally. Mask-equivalence disposition: **{sc['B3_MaskEquiv_mu_neg035']['disposition']}** (point margins: `site +{sc['B3_MaskEquiv_mu_neg035']['graded_site_margin']:.5f}`, `abs(ΔB2) {sc['B3_MaskEquiv_mu_neg035']['graded_dB2_margin']:.4f}`; settle 16-site vector agreement `{sf_grd_m['settle_vec_agreement_rate']:.4f}`).")
    w(f"  4. **Field naming & unmeasured transient note:** The `results.json` field `first_agree_censored_mean` is misnamed — it is the mean with censored (`never-agree`) calls imputed at `{res['hyperparams']['common']['comp_steps']}` (`comp_steps`). The transient-agreement-then-FP explanation for `f_c = {sf_nom_p1_ad['first_agree_censoring_frac']:.4f}` under `μ = +1.0` is plausible given the `μ = +1.0` fixed point, but **unmeasured** here because no per-step undriven amplitude traces were logged.")
    w("")

    # Section 7: Part B4 R=28 vs R=24 (Descriptive)
    w("## 7. Part B4 — `R=28` vs `R=24` Room Test (`Q2-Stress`, `ov=0.80`, Fresh `241–250` — Descriptive)")
    w("")
    w(f"**Disposition:** {sc['B4_R28_vs_R24']['disposition']} (`{sc['B4_R28_vs_R24']['v23_R24_total_ndCol']}` total near-duplicate collisions across `10` seeds dropped to `{sc['B4_R28_vs_R24']['v23_R28_total_ndCol']}`, `p = {_fp(b4_23_nd['perm_p_two_sided'])}`; orphaned registers rose numerically, `p = {_fp(b4_23_or['perm_p_two_sided'])}` / `{_fp(b4_24_or['perm_p_two_sided'])}`).")
    w("")
    w("| Arm | Regime | `A_after_B` | `B_after_B` | `overall` | `ndCol/8` | `within_B/2` | `orphans` | `ΔB2` (`R28−R24`, `p`) | `ΔndCol` (`p`) | `Δorph` (`p`) |")
    w("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for arm in ("v2_3_dg", "v2_4_sym"):
        ad = pB4["arms"][arm]
        s24, s28 = ad["R24"]["summary"], ad["R28"]["summary"]
        pb2 = ad["paired_R28_minus_R24"]["B_after_B"]
        pnd = ad["paired_R28_minus_R24"]["near_dup_collisions_of_8"]
        por = ad["paired_R28_minus_R24"]["orphaned_registers"]
        w(f"| `{arm}` | `R=24` (0 spare) | `{s24['A_after_B']['mean']:.4f}` | `{s24['B_after_B']['mean']:.4f}` | `{s24['overall_acc']['mean']:.4f}` | `{s24['near_dup_collisions_of_8']['mean']:.2f}` | `{s24['within_B_collisions_of_2']['mean']:.2f}` | `{s24['orphaned_registers']['mean']:.2f}` | ref | ref | ref |")
        w(f"| `{arm}` | `R=28` (4 spare) | `{s28['A_after_B']['mean']:.4f}` | `{s28['B_after_B']['mean']:.4f}` | `{s28['overall_acc']['mean']:.4f}` | `{s28['near_dup_collisions_of_8']['mean']:.2f}` | `{s28['within_B_collisions_of_2']['mean']:.2f}` | `{s28['orphaned_registers']['mean']:.2f}` | `{pb2['mean_diff']:+.4f}` (`{_fp(pb2['perm_p_two_sided'])}`) | `{pnd['mean_diff']:+.2f}` (`{_fp(pnd['perm_p_two_sided'])}`) | `{por['mean_diff']:+.2f}` (`{_fp(por['perm_p_two_sided'])}`) |")
    w("")

    # Section 8: Part 0 Parity
    w("## 8. Part 0 — Bit-Exact State-Level M3 Differential Parity (`Q2-Stress`, `ov=0.80`, `R=24`)")
    w("")
    w("| Parity Comparison | Seed | PIDs (`ref / got`) | All 4 Phases Bit-Exact (`np.array_equal`) | Global `max_abs_diff` | Accs Identical |")
    w("|---|---:|---|---|---:|---|")
    p0_rows = [
        ("`v2.4` baseline branch vs frozen `v2.1`", 201, p0["seed_201_vs_frozen_v21"]),
        ("`v2.4` baseline branch vs frozen `v2.1` (main)", 241, p0["seed_fresh_vs_frozen_v21"]),
        ("`v2.4` baseline branch vs frozen `v2.1` (child)", 241, p0["seed_fresh_child_vs_frozen_v21"]),
        ("`v2.4` `v2.3-dg` branch vs frozen `d391` `v2.3-dg`", 241, p0["seed_fresh_v23dg_vs_frozen_v23"]),
        ("`v2.4-sym` child vs main (determinism check, all 9 arrays)", 241, p0["seed_fresh_child_vs_main_v24sym"]),
    ]
    for label, sd, d in p0_rows:
        w(f"| {label} | {sd} | `{d['ref_pid']} / {d['got_pid']}` | **`{d['all_arrays_bit_exact']}`** | `{d['global_max_abs_diff']:.3e}` | `{d['accs_equal']}` |")
    w("")
    w("**Part 0 scope gaps disclosed:** (i) parity was checked only on `Q2-Stress` (`ov = 0.80`, `R = 24`), not Open #4; (ii) `d391` `v2.3-dg` parity was checked on seed `241` only (frozen `v2.1` on seeds `201` and `241`); (iii) `full_v2_2` and `fixed_085_poskey` are `v2.4`-kernel reimplementations whose bit-exact parity against frozen `v2.2`/`d391` kernels was NOT verified in this run; (iv) the `v2.4-sym` main-vs-child check establishes cross-process determinism, not correctness.")
    w("")

    # Section 9: Open Next-Study Items (Seeds >= 251)
    w("## 9. Open Next-Study Items (Require New Pre-Registration on Fresh Seeds `>= 251`)")
    w("")
    w("No rerun on `241–250` is permitted to rescue any failed endpoint (`A2`, `B1a`, `B2-R20`). Broadening beyond the narrowed claim above requires a new preregistered study on fresh seeds `>= 251` addressing Opus 5.5 items `8–14`:")
    w("8. Bit-exact parity of `full_v2_2` and `fixed_085_poskey` against frozen `v2.2`/`d391` kernels (on non-fresh seeds).")
    w("9. Forced interleaved within-phase shared pairs (`[6, 7]` and `[18, 19]`) — where the current EMA-extrema detector fails (`seed 243`).")
    w("10. Post-split stability under continued mixed true-rule training (testing whether non-resetting `reg_match_peak`/`reg_match_floor` destabilizes the retained partner).")
    w("11. Full detector false-positive accounting (per-register spread distributions and tagging whether each `sym` event was triggered by a mouth-sampling exploration error).")
    w("12. Running `v2.4-sym` with the `j_local` amplitude gate under graded input (testing true mask-free locality).")
    w("13. Shared same-action twins at `ov = 0.90`, registers holding `3+` cues, and shared-twin revision under register scarcity (`R = 20`).")
    w("14. Unequal phase exposure or reversed `B → A` order to separate older-vs-recent recency from the 12-win pre-quench primacy bias.")
    w("")
    return "\n".join(lines) + "\n"


def main() -> None:
    lock = json.load(open(LOCK_PATH))
    res = json.load(open(RESULTS_PATH))
    dev1 = json.load(open(DEV1_PATH))
    dev2 = json.load(open(DEV2_PATH))
    dev3 = json.load(open(DEV3_PATH))

    ver = check_consistency(lock, res)
    print(f"[CONSISTENCY PASS] Re-computed {ver['n_recomputed']} stored paired tests (max |Δmean|={ver['max_mean_diff']:.1e}, max |Δp|={ver['max_perm_p_diff']:.1e}), verified all 8 locked hashes & disjoint seeds.", flush=True)

    ext = compute_audit_extract(res, dev1, dev2, dev3)
    with open(AUDIT_EXTRACT_PATH, "w") as f:
        json.dump(ext, f, separators=(",", ":"))
    extract_sha = _file_sha256(AUDIT_EXTRACT_PATH)
    print(f"[DONE] Wrote {AUDIT_EXTRACT_PATH} ({os.path.getsize(AUDIT_EXTRACT_PATH)} bytes, sha256={extract_sha}).", flush=True)

    md = build_report(lock, res, ver, ext, extract_sha)
    lint_report(md)
    with open(REPORT_PATH, "w") as f:
        f.write(md)
    report_sha = _file_sha256(REPORT_PATH)
    print(f"[DONE] Wrote {REPORT_PATH} ({len(md)} bytes, sha256={report_sha}).", flush=True)
    print(f"[SHA256 MANIFEST] results.json={ver['results_sha256']} fresh_run.log={ver['fresh_log_sha256']} generate_report.py={ver['generator_sha256']} audit_per_seed_extract.json={extract_sha} REPORT.md={report_sha}", flush=True)


if __name__ == "__main__":
    main()
