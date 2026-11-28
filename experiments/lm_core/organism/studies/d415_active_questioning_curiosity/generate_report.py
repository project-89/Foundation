"""
Programmatic Report Generator, Audit Extractor, & Provenance Reconciliation Auditor
for Stage 2B (`d415_active_questioning_curiosity`):
Geometric Active Questioning (`AQ1-AQ2`), Channel-Geometry & Representation-Type Polarity
Commutator Questioning (`AQ3` + `E_+` Disordinal Crossover), and Multi-Step Noisy-Embedding
Probe Horizon Diagnostics (`Part C`).

Post-hoc repaired after Opus 5.5 Round-1 & Round-2 hostile audits (pre-fresh locked copy archived
verbatim at `reviews/generate_report_locked_e804f704.py`, exact unified diff at
`reviews/generate_report_locked_to_final.diff`; ALL 5 execution + dev artifacts and
`results_d415.json` remain 100% unmodified bit-for-bit):
  - Withdraws `AQ4` as a confirmatory claim (`D1`), retaining Holm `m = 4` for `AQ1-AQ3`.
  - Computes EVERY empirical number in `REPORT.md` programmatically from `results_d415.json`,
    `dev_sweep_d415.json`, `PREREG_LOCK.json`, and `reviews/r1_audit_diagnostics.json` (`m3`).
  - Fixes §10C (`N1`) with exact stored Part B hit/toxin/miss rates per policy, fixes `m = 9`
    deduplicated secondary BH/BY (`m1`), restores outer-loop menu & depth-2 disclosures (`N4`),
    documents `dev_sweep_d415.py` docstring mismatch (`N5`), and hashes `reviews/run_r1_diagnostics.py`
    and `reviews/r1_audit_diagnostics.json` (`N6`).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

OUT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(OUT_ROOT))

from d415_tasks import (  # noqa: E402
    PART_C_DEPTHS,
    _require,
    make_e_minus_table,
    make_e_plus_table,
)
from run_d415 import (  # noqa: E402
    bh_and_by_adjust,
    exact_dp_wilcoxon_p,
    holm_adjust,
)

LOCK_PATH = OUT_ROOT / "PREREG_LOCK.json"
DEV_PATH = OUT_ROOT / "dev_sweep_d415.json"
RES_PATH = OUT_ROOT / "results_d415.json"
REPLAY_PATH = OUT_ROOT / "artifacts" / "d415_curiosity_replay.jsonl"
DIAG_SCRIPT_PATH = OUT_ROOT / "reviews" / "run_r1_diagnostics.py"
DIAG_PATH = OUT_ROOT / "reviews" / "r1_audit_diagnostics.json"
LOCKED_GEN_ARCHIVE = OUT_ROOT / "reviews" / "generate_report_locked_e804f704.py"
REPORT_PATH = OUT_ROOT / "REPORT.md"
EXTRACT_PATH = OUT_ROOT / "audit_extract.json"
PROV_LOG_PATH = OUT_ROOT / "provenance_check.log"

SECONDARY_IDENTITY_NOTES: dict[str, str] = {
    "AQ2s_Eminus_Sp2_ID_CuriosityMinusRandom": "[4:2 probe-mix ceiling 1/3 (M2)]",
    "AQ2s_Eminus_Sp2_AdvNoise_AntiMinusCoset": "[deterministic worst-case step (N2)]",
    "AQ4s_Eminus_GateMinusAlwaysBlind_HighPenalty": "[= AQ1 identity]",
    "AQ4s_Eminus_GateMinusAlwaysBlind_Combined": "[= 0.5 * AQ1 identity]",
    "AQ4s_Eminus_GateMinusAlwaysProbe_Combined": "[= 0.5 * Low-Penalty Gate identity; forced >= +0.10]",
    "AQ4s_Eminus_GateMinusAlwaysProbe_LowPenalty": "[forced >= +0.20 for any agent (C1)]",
    "AQ4s_Eplus_SO4_GateMinusAlwaysProbe_Low": "[forced >= +0.20 for any agent (C1)]",
    "AQ4s_Eplus_SO4_PhaseBoundaryInteraction": "[shifted q=0.5 null = +0.40 (C1)]",
    "AQ3s_Full_FS_Crossover_PolarityViab": "[= AQ3 + E_+ reversal]",
    "AQ3s_Full_FS_Crossover_PolarityID": "[= E_- ID gap + E_+ ID gap]",
}

# Deduplicated non-redundant secondary subset (m = 9; excludes exact algebraic identities & C1-shifted contrasts)
DEDUP_SECONDARY_KEYS: list[str] = [
    "AQ2s_Eminus_Sp2_ID_CuriosityMinusRandom",
    "AQ2s_Eminus_Sp2_AdvNoise_AntiMinusCoset",
    "AQ3s_Eminus_PolarityID_Sp2MinusSO4",
    "AQ3s_Eminus_Qgap_Sp2MinusSO4",
    "AQ3s_Eminus_PlanAcc_Sp2MinusSO4",
    "AQ3s_Eplus_PolarityViab_SO4MinusSp2",
    "AQ3s_Eplus_PolarityID_SO4MinusSp2",
    "AQ1s_Eplus_SO4_CuriosityMinusBlind_High",
    "AQ2s_Eplus_SO4_CuriosityMinusRandom_High",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fmt_p(p: float) -> str:
    return f"{p:.6g}"


def fmt_ci(lo: float, hi: float) -> str:
    return f"[{lo:+.4f}, {hi:+.4f}]"


def fmt_seeds_desc(worst_seeds: list[int], total_n: int) -> str:
    if len(worst_seeds) == total_n:
        return f"any of all {total_n} seeds"
    if len(worst_seeds) > 3:
        return f"any of {len(worst_seeds)} seeds ({worst_seeds[0]}..)"
    return ",".join(str(s) for s in worst_seeds)


def scan_all_finite(obj) -> int:
    count = 0

    def _walk(x, p: str) -> None:
        nonlocal count
        if isinstance(x, dict):
            for k, v in x.items():
                _walk(v, f"{p}.{k}")
        elif isinstance(x, list):
            for i, v in enumerate(x):
                _walk(v, f"{p}[{i}]")
        elif isinstance(x, float):
            _require(math.isfinite(x), f"Non-finite float at {p}: {x}")
            count += 1

    _walk(obj, "results")
    return count


def verify_replay_file(path: Path) -> dict:
    _require(path.exists(), f"Replay file missing: {path}")
    lines = [ln for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    _require(len(lines) >= 20, f"Replay too short: {len(lines)} frames")
    req_top = {"step", "nodes", "edges", "world", "telemetry"}
    req_node = {"id", "pos3d", "phase", "amp", "region", "flash"}
    req_edge = {"i", "j", "weight", "elig"}
    for idx, ln in enumerate(lines):
        rec = json.loads(ln)
        _require(req_top.issubset(rec.keys()), f"Replay frame {idx} missing top keys")
        _require(len(rec["nodes"]) == 16, f"Replay frame {idx} expected 16 nodes")
        for nd in rec["nodes"]:
            _require(req_node.issubset(nd.keys()), f"Replay frame {idx} node missing keys")
        for ed in rec["edges"]:
            _require(req_edge.issubset(ed.keys()), f"Replay frame {idx} edge missing keys")
    return {"n_frames": len(lines), "sha256": sha256_file(path), "schema_valid": True}


def verify_provenance(lock: dict, dev: dict, res: dict) -> dict:
    _require(res["prereg_lock"] == lock, "results_d415.json prereg_lock mismatch vs PREREG_LOCK.json")
    _require(lock["locked_at_utc"] <= res["start_utc"] <= res["finish_utc"], "Invalid UTC timestamp order")
    _require(dev["dev_seeds"] == [101, 102], "Dev seeds mismatch")
    _require(res["fresh_seeds"] == list(range(701, 721)), "Fresh seeds mismatch")
    _require(set(dev["dev_seeds"]).isdisjoint(set(res["fresh_seeds"])), "Dev/fresh seed overlap!")

    n_floats_scanned = scan_all_finite(res)

    disk_hashes: dict[str, str] = {}
    locked_gen_sha = lock["code_and_dev_sha256"]["generate_report.py"]
    for fn, expected in lock["code_and_dev_sha256"].items():
        got = sha256_file(OUT_ROOT / fn)
        if fn != "generate_report.py":
            _require(got == expected, f"Locked file hash mismatch on {fn}: expected {expected}, got {got}")
        disk_hashes[fn] = got
    report_script_modified = bool(disk_hashes["generate_report.py"] != locked_gen_sha)
    if report_script_modified:
        _require(LOCKED_GEN_ARCHIVE.exists(), f"Pre-fresh locked archive missing: {LOCKED_GEN_ARCHIVE}")
        _require(
            sha256_file(LOCKED_GEN_ARCHIVE) == locked_gen_sha,
            "Archived pre-fresh generate_report.py SHA-256 does not match PREREG_LOCK.json!",
        )

    disk_hashes["PREREG_LOCK.json"] = sha256_file(LOCK_PATH)
    disk_hashes["results_d415.json"] = sha256_file(RES_PATH)
    for opt_fn, opt_p in [
        ("proto_dev_d415.py", OUT_ROOT / "proto_dev_d415.py"),
        ("reviews/run_r1_diagnostics.py", DIAG_SCRIPT_PATH),
        ("reviews/r1_audit_diagnostics.json", DIAG_PATH),
    ]:
        if opt_p.exists():
            disk_hashes[opt_fn] = sha256_file(opt_p)

    for gname, fn in [("E_minus", make_e_minus_table), ("E_plus", make_e_plus_table)]:
        T_mat, meta = fn()
        _require(meta["table_sha256"] == res["group_algebra_verified"][gname]["table_sha256"], f"Table SHA mismatch on {gname}")
        _require(bool(np.all(T_mat[0, :] == np.arange(32)) and np.all(T_mat[:, 0] == np.arange(32))), f"Identity != 0 on {gname}")

    re_p = {}
    for k, v in res["primary_tests"].items():
        num, den, p = exact_dp_wilcoxon_p(np.array(v["seed_diffs"], dtype=np.float64))
        _require(num == v["dp_wilcoxon_num"] and den == v["dp_wilcoxon_den"], f"DP count mismatch on {k}")
        _require(abs(p - v["dp_wilcoxon_p_two_sided"]) < 1e-12, f"DP p mismatch on {k}")
        re_p[k] = p
    re_holm = holm_adjust(re_p)
    for k in re_holm:
        _require(abs(re_holm[k] - res["primary_tests"][k]["holm_dp_wilcoxon_p_two_sided"]) < 1e-12, f"Holm mismatch on {k}")

    sec_p = {}
    for k, v in res["secondary_tests"].items():
        num, den, p = exact_dp_wilcoxon_p(np.array(v["seed_diffs"], dtype=np.float64))
        _require(num == v["dp_wilcoxon_num"] and den == v["dp_wilcoxon_den"], f"Secondary DP mismatch on {k}")
        sec_p[k] = p
    re_bh, re_by = bh_and_by_adjust(sec_p)
    for k in sec_p:
        _require(abs(re_bh[k] - res["secondary_tests"][k]["bh_fdr_q"]) < 1e-12, f"BH mismatch on {k}")
        _require(abs(re_by[k] - res["secondary_tests"][k]["by_fdr_q"]) < 1e-12, f"BY mismatch on {k}")

    eval_tol = float(lock["relaxation_protocol"]["eval_tol"])
    total_bodies = 0
    total_caps = 0
    max_eval_res = 0.0
    max_orth = 0.0
    max_det = 0.0
    max_u_err = 0.0
    tot_polish_viol = 0
    tot_polish_checks = 0
    tot_lean_cert = 0
    tot_lean_err = 0

    for ck, runs in res["raw_runs"].items():
        _require(len(runs) == 20, f"Expected 20 fresh seeds for {ck}, got {len(runs)}")
        for r in runs:
            total_bodies += 1
            total_caps += int(r["free_cap_hits"]) + int(r["nudge_cap_hits"])
            max_eval_res = max(max_eval_res, float(r["eval_res_max"]))
            mi = r["manifold"]
            max_orth = max(max_orth, float(mi["max_orth_err"]))
            max_det = max(max_det, float(mi["max_det_err"]))
            max_u_err = max(max_u_err, float(mi["max_u_norm_err"]))
            tot_polish_viol += int(r["part_a"]["polish_violations"]) + int(r["part_b"]["polish_violations"])
            tot_polish_checks += int(r["part_a"]["polish_checks"]) + int(r["part_b"]["polish_checks"])
            tot_lean_cert += int(r["part_c"]["lean_certified_total"])
            tot_lean_err += int(r["part_c"]["lean_certified_errors"])
            if r.get("part_c_mid50") is not None:
                tot_lean_cert += int(r["part_c_mid50"]["lean_certified_total"])
                tot_lean_err += int(r["part_c_mid50"]["lean_certified_errors"])

    _require(total_bodies == 80, f"Expected 80 fresh adapted bodies (4 cells x 20 seeds), got {total_bodies}")
    _require(total_caps == 0, f"Relaxation cap hits detected: {total_caps}")
    _require(max_eval_res < eval_tol, f"Eval residual exceeded tol: {max_eval_res} >= {eval_tol}")
    _require(max_orth < 1e-12 and max_det < 1e-12 and max_u_err < 1e-12, "Manifold error exceeded 1e-12")
    _require(tot_polish_viol == 0, f"Polish energy monotonicity violations: {tot_polish_viol}")
    _require(tot_lean_err == 0, f"Lean horizon certified errors: {tot_lean_err}")

    gcs = res["gradchecks"]
    gc_pass = sum(1 for g in gcs if g["all_passed"])
    gc_tot = len(gcs)
    gc_stat_zero = sum(1 for g in gcs if any(b["stationary_zero"] for b in g["blocks"].values()))
    nonstat_rels = [
        b["rel_err"]
        for g in gcs
        for b in g["blocks"].values()
        if not b["stationary_zero"]
    ]
    nonstat_min_cos = min(
        b["cosine"]
        for g in gcs
        for b in g["blocks"].values()
        if not b["stationary_zero"]
    )
    for g in gcs:
        _require(g["all_passed"], f"Gradcheck failed: {g['checkpoint']} ({g['regime']})")

    replay_check = verify_replay_file(REPLAY_PATH)
    disk_hashes["artifacts/d415_curiosity_replay.jsonl"] = replay_check["sha256"]

    return {
        "disk_hashes": disk_hashes,
        "report_script_modified_posthoc": report_script_modified,
        "report_script_locked_sha256": locked_gen_sha,
        "total_floats_scanned": n_floats_scanned,
        "total_bodies": total_bodies,
        "total_caps": total_caps,
        "max_eval_res": max_eval_res,
        "max_orth_err": max_orth,
        "max_det_err": max_det,
        "max_u_norm_err": max_u_err,
        "total_polish_violations": tot_polish_viol,
        "total_polish_checks": tot_polish_checks,
        "total_lean_certified": tot_lean_cert,
        "total_lean_errors": tot_lean_err,
        "gradcheck_passed": gc_pass,
        "gradcheck_total": gc_tot,
        "gradcheck_stationary_zero_rows": gc_stat_zero,
        "gradcheck_nonstat_max_rel": float(max(nonstat_rels)),
        "gradcheck_nonstat_min_cos": float(nonstat_min_cos),
        "replay_check": replay_check,
    }


def _agg(runs: list[dict], fn) -> tuple[float, float]:
    vals = np.array([float(fn(r)) for r in runs], dtype=np.float64)
    return float(np.mean(vals)), float(np.std(vals, ddof=1)) if len(vals) > 1 else 0.0


def build_report(lock: dict, dev: dict, res: dict, prov: dict, diag: dict | None) -> tuple[str, dict]:
    seeds = res["fresh_seeds"]
    n = len(seeds)
    prim = res["primary_tests"]
    sec = res["secondary_tests"]
    raw = res["raw_runs"]

    aq1 = prim["AQ1_Curiosity_Minus_Blind_HighPenalty"]
    aq2 = prim["AQ2_Curiosity_Minus_Random_MatchedCost"]
    aq3 = prim["AQ3_Spinor_Minus_Quotient_PolarityViability"]
    aq4 = prim["AQ4_ActVsProbe_PhaseBoundary_Interaction"]

    valid_prim_keys = [
        "AQ1_Curiosity_Minus_Blind_HighPenalty",
        "AQ2_Curiosity_Minus_Random_MatchedCost",
        "AQ3_Spinor_Minus_Quotient_PolarityViability",
    ]
    n_valid_rej = sum(1 for k in valid_prim_keys if prim[k]["reject_holm_0_05"])

    # Programmatically derive ALL config and empirical values used in prose (strict m3 compliance)
    n_sweeps = int(dev["n_sweeps"])
    tau_sp2 = float(lock["selected_hyperparams"]["Sp2_ch2"]["tau"])
    prod_beta = float(lock["relaxation_protocol"]["prod_beta"])
    prod_tol = float(lock["relaxation_protocol"]["prod_tol"])
    eval_tol = float(lock["relaxation_protocol"]["eval_tol"])
    hi_reg = lock["task_protocol"]["part_a"]["high_penalty_regime"]
    lo_reg = lock["task_protocol"]["part_a"]["low_penalty_regime"]
    pb_reg = lock["task_protocol"]["part_b"]["regime"]
    c_hi, c_lo = float(hi_reg["c_probe"]), float(lo_reg["c_probe"])
    R_hi, L_hi = float(hi_reg["R"]), float(hi_reg["L"])
    R_lo, L_lo = float(lo_reg["R"]), float(lo_reg["L"])
    R_b, L_b = float(pb_reg["R"]), float(pb_reg["L"])
    eta_a = float(lock["task_protocol"]["part_a"]["noise_eta_unit_sphere"])
    k_probes_a = int(lock["task_protocol"]["part_a"]["k_probes"])
    d_plan_a = int(lock["task_protocol"]["part_a"]["plan_depth"])
    n_polish_steps = int(lock["planner_protocol"]["n_polish"]) - 1
    aq4_uninformed_null = c_lo - c_hi
    aq1_ceiling = 0.5 * (R_hi + L_hi) - c_hi
    aq2_ceiling = (4.0 / 6.0) * 0.5 * (R_hi + L_hi)
    low_gate_floor = c_lo - 0.5 * (R_lo + L_lo)

    # Compute exact finite-beta and ideal non-stationary gradcheck rel_err ranges from res["gradchecks"]
    fb_rels = [
        b["rel_err"]
        for g in res["gradchecks"] if g["regime"] == "finite_beta_prod"
        for b in g["blocks"].values() if not b["stationary_zero"]
    ]
    id_rels = [
        b["rel_err"]
        for g in res["gradchecks"] if g["regime"] == "ideal"
        for b in g["blocks"].values() if not b["stationary_zero"]
    ]
    fb_rel_min, fb_rel_max = min(fb_rels), max(fb_rels)
    id_rel_min, id_rel_max = min(id_rels), max(id_rels)

    # Derived cell-level prose metrics
    em_sp2_runs = raw["E_minus__Sp2_ch2"]
    em_so4_runs = raw["E_minus__SO4_ch4"]
    ep_so4_runs = raw["E_plus__SO4_ch4"]

    em_sp2_p_a, _ = _agg(em_sp2_runs, lambda r: r["part_a"]["plan_acc_mean"])
    em_sp2_q_a, _ = _agg(em_sp2_runs, lambda r: r["part_a"]["id_acc_curiosity"])
    em_so4_id_a, _ = _agg(em_so4_runs, lambda r: r["part_a"]["id_acc_curiosity"])
    em_so4_q_comm, _ = _agg(em_so4_runs, lambda r: r["part_b"]["Q_mean_comm"])
    em_so4_q_anti, _ = _agg(em_so4_runs, lambda r: r["part_b"]["Q_mean_anticomm"])
    em_so4_q_gap, _ = _agg(em_so4_runs, lambda r: r["part_b"]["Q_commutator_gap"])
    em_so4_polid, _ = _agg(em_so4_runs, lambda r: r["part_b"]["polarity_id_acc_curiosity"])
    em_so4_viab_cur, _ = _agg(em_so4_runs, lambda r: r["part_b"]["Curiosity_Probe"]["mean_viability"])
    em_so4_viab_bld, _ = _agg(em_so4_runs, lambda r: r["part_b"]["Blind_Act"]["mean_viability"])
    em_so4_eps, _ = _agg(em_so4_runs, lambda r: r["part_c"]["eps_1hop_mean"])
    em_sp2_eps_fin, _ = _agg(em_sp2_runs, lambda r: r["part_c"]["eps_1hop_mean"])
    em_sp2_eps_mid, _ = _agg(em_sp2_runs, lambda r: r["part_c_mid50"]["eps_1hop_mean"])

    em_sp2_any_f = sum(1 for r in em_sp2_runs if any(c["is_faithful_lift"] for c in r["homomorphism"]["per_channel"]))
    em_sp2_all_f = sum(1 for r in em_sp2_runs if all(c["is_faithful_lift"] for c in r["homomorphism"]["per_channel"]))
    em_sp2_partial_seeds = sorted(
        int(r["seed"]) for r in em_sp2_runs
        if 0 < sum(1 for c in r["homomorphism"]["per_channel"] if c["is_faithful_lift"]) < len(r["homomorphism"]["per_channel"])
    )
    # Programmatically verify partial-lift seeds match negative AdvNoise seeds AND lowest Q-gap seeds (R3 Cond 2)
    adv_diffs_em = sec["AQ2s_Eminus_Sp2_AdvNoise_AntiMinusCoset"]["seed_diffs"]
    neg_adv_seeds = sorted(int(seeds[i]) for i, d in enumerate(adv_diffs_em) if d < 0.0)
    qgap_diffs_em = sec["AQ3s_Eminus_Qgap_Sp2MinusSO4"]["seed_diffs"]
    k_part = len(em_sp2_partial_seeds)
    lowest_qgap_seeds = sorted(int(seeds[i]) for i in np.argsort(qgap_diffs_em)[:k_part])
    _require(
        neg_adv_seeds == em_sp2_partial_seeds and lowest_qgap_seeds == em_sp2_partial_seeds,
        f"Partial-lift seed alignment mismatch: partial={em_sp2_partial_seeds}, neg_adv={neg_adv_seeds}, low_qgap={lowest_qgap_seeds}",
    )

    ep_so4_any_f = sum(1 for r in ep_so4_runs if any(c["is_faithful_lift"] for c in r["homomorphism"]["per_channel"]))
    ep_so4_all_f = sum(1 for r in ep_so4_runs if all(c["is_faithful_lift"] for c in r["homomorphism"]["per_channel"]))
    ep_so4_mean_f = float(np.mean([sum(1 for c in r["homomorphism"]["per_channel"] if c["is_faithful_lift"]) for r in ep_so4_runs]))

    # Crossover data-driven labels (exact Holm vs BY test labels: N7)
    ep_v = sec["AQ3s_Eplus_PolarityViab_SO4MinusSp2"]
    fs_x_v = sec["AQ3s_Full_FS_Crossover_PolarityViab"]
    em_id = sec["AQ3s_Eminus_PolarityID_Sp2MinusSO4"]
    ep_id = sec["AQ3s_Eplus_PolarityID_SO4MinusSp2"]
    fs_x_id = sec["AQ3s_Full_FS_Crossover_PolarityID"]
    adv_sec = sec["AQ2s_Eminus_Sp2_AdvNoise_AntiMinusCoset"]
    viab_cross_label = (
        "disordinal crossover (opposite signs on E_- [Holm p < 0.05] and E_+ [q_BY < 0.05])"
        if (aq3["mean_diff"] > 0 and ep_v["mean_diff"] > 0 and aq3["holm_dp_wilcoxon_p_two_sided"] < 0.05 and ep_v["by_fdr_q"] < 0.05)
        else "ordinal/partial crossover"
    )
    id_cross_label = (
        "disordinal crossover (opposite signs on E_- and E_+, both q_BY < 0.05)"
        if (em_id["mean_diff"] > 0 and ep_id["mean_diff"] > 0 and em_id["by_fdr_q"] < 0.05 and ep_id["by_fdr_q"] < 0.05)
        else "ordinal/partial crossover"
    )
    ep_dir_phrase = "favors `SO4_ch4`" if ep_v["mean_diff"] > 0 else "favors `Sp2_ch2`"
    lean_acc_pct = 100.0 * (1.0 - prov["total_lean_errors"] / float(max(prov["total_lean_certified"], 1)))

    # Deduplicated secondary family BH/BY (m = 9 non-redundant, non-C1 contrasts)
    dedup_p = {k: sec[k]["dp_wilcoxon_p_two_sided"] for k in DEDUP_SECONDARY_KEYS}
    _, dedup_by = bh_and_by_adjust(dedup_p)

    # Exact oracle-plan ID gap (model-free = (R_b + L_b) * delta_polID) from Part B regime in lock
    aq3_oracle_plan_id_gap = float((R_b + L_b) * em_id["mean_diff"])

    # Compute stressed-noise summary deltas dynamically if diag is present (R3 Cond 2 item 2)
    stress_max_vs_qpos_pp = 0.0
    stress_min_vs_coset_pp = 0.0
    stress_max_vs_coset_pp = 0.0
    stress_at_eta_vals = (0.0, 0.0, 0.0)
    if diag is not None:
        srows = diag["M2_M3_seed701_stressed_isotropic_noise"]
        r_hi_s = [r for r in srows if r["eta_isotropic"] >= 2.0]
        stress_max_vs_qpos_pp = 100.0 * max(r["id_curiosity_maxQ"] - r["id_random_among_Qpos"] for r in srows)
        stress_min_vs_coset_pp = 100.0 * min(r["id_curiosity_maxQ"] - r["id_coset_only"] for r in r_hi_s)
        stress_max_vs_coset_pp = 100.0 * max(r["id_curiosity_maxQ"] - r["id_coset_only"] for r in r_hi_s)
        r0_s = srows[0]
        stress_at_eta_vals = (r0_s["id_curiosity_maxQ"], r0_s["id_random_among_Qpos"], r0_s["id_coset_only"])

    lines: list[str] = []
    lines.append("# Stage 2B (`d415_active_questioning_curiosity`): Geometric Active Questioning & Channel-Geometry Polarity Commutator Discrimination in Lie-Transport Oscillator Bodies")
    lines.append("")
    lines.append(
        f"> **Provenance & Scope:** Classical coupled-oscillator Lie-transport bodies (`D_T2 = 16`: `Sp2_ch2_tied` on `2 × ℍ^2 ≅ 2 × ℝ^8`, `SO4_ch4_tied` on `4 × ℝ^4`, no neural networks) adapted strictly on 1-hop (`L_word = 2`) pairs (`640/1024` held-in pairs per balanced HiGHS MILP `k = 12` split, `{n_sweeps}` sweeps of local two-phase symmetric `±β` Boltzmann-contrast Equilibrium Propagation — symmetric-`β` EP estimate with `O(β^2)` bias, non-stationary finite-`β` rel err `{fb_rel_min:.2e}–{fb_rel_max:.2e}` vs ideal `{id_rel_min:.2e}–{id_rel_max:.2e}` — at `τ = {tau_sp2}`, `β = {prod_beta}`, `PROD_TOL = {prod_tol:.0e}`). Dev calibration (`dev_sweep_d415.py`) selected `(lr_u, lr_r)` on `dev seeds {dev['dev_seeds']}` strictly by 1-hop unseen-pair accuracy; separately, unlocked prototype `proto_dev_d415.py` ran Parts A, B, and C on dev seed `101` so task regimes were designed with sight of dev-101 outcomes (strictly disjoint from fresh seeds `{seeds[0]}–{seeds[-1]}`). All `6` pre-fresh files were hashed into `PREREG_LOCK.json` prior to executing `n = {n}` fresh disjoint seeds `{seeds[0]}–{seeds[-1]}` (`{prov['total_bodies']}` adapted bodies, `{res['runtime_sec']:.1f}s`; Python/NumPy/Numba pinned to 1 thread via `OMP/OPENBLAS/MKL/NUMBA/VECLIB=1`, while SciPy HiGHS MILP manages its own internal solver threads during split generation; `sys.flags.optimize = {res['sys_flags_optimize']}`). **Post-hoc audit update (`D1–D2`):** Following independent Opus 5.5 adversarial audits, **`AQ4` is withdrawn as a confirmatory claim** because varying `c_probe` (`{c_hi:.2f}` vs `{c_lo:.2f}`) shifts its uninformed `q = 0.5` null to `{aq4_uninformed_null:+.2f}`; Holm `m = 4` is retained conservatively for the `3` valid confirmatory primaries (`AQ1–AQ3`, **`{n_valid_rej}/3` reject** at Holm `p = {fmt_p(aq1['holm_dp_wilcoxon_p_two_sided'])}`). None of the `5` execution/dev artifacts or `results_d415.json` was modified (`generate_report.py` post-hoc patch archived with pre-fresh copy + unified diff). Gradchecks: `{prov['gradcheck_passed']}/{prov['gradcheck_total']}` PASS (`{prov['gradcheck_passed'] - prov['gradcheck_stationary_zero_rows']}` non-stationary directional + `{prov['gradcheck_stationary_zero_rows']}` stationary-zero on seed `{seeds[0]}`); cap hits: `{prov['total_caps']}`; `max_eval_res = {prov['max_eval_res']:.3e}` (`< {eval_tol:.0e}`); `E_plan` fixed-`T_lo` polish violations: `{prov['total_polish_violations']}/{prov['total_polish_checks']}`; `NaN/Inf` scan: `0/{prov['total_floats_scanned']}` floats."
    )
    lines.append("")

    # Executive Summary
    lines.append(f"## Executive Summary (`AQ1–AQ3` Valid Confirmatory Primaries; `AQ4` Withdrawn; `n = {n}` Fresh Seeds `{seeds[0]}–{seeds[-1]}`, Holm `m = 4`)")
    lines.append("")
    lines.append(
        f"**Pre-registered Holm-Bonferroni (`α = 0.05`, family size `m = 4` retained conservatively after withdrawing `AQ4`; Holm-Bonferroni is valid under arbitrary dependence across tests, while each exact two-sided Wilcoxon signed-rank test assumes independent paired seed differences symmetric under `H_0`):** "
        f"**`{n_valid_rej}/3` valid confirmatory primaries (`AQ1–AQ3`) reject** at the exact `n = {n}` permutation floor (`{aq1['dp_wilcoxon_num']}/{aq1['dp_wilcoxon_den']} = {fmt_p(aq1['dp_wilcoxon_p_two_sided'])}`, Holm `m = 4` floor `{fmt_p(aq1['holm_dp_wilcoxon_p_two_sided'])}`; because all `{n}/{n}` seeds share the same sign, Wilcoxon, sign test, and LOO saturate at the floor — primary statistical content is unanimous `{n}/{n}` sign plus effect magnitudes and mechanistic decomposition)."
    )
    lines.append(
        f"- **`AQ1` (Active Questioning vs. Blind Rushing, High-Penalty Regime `R={R_hi}, L={L_hi}, c_probe={c_hi}` — VALID CONFIRMATORY):** "
        f"`{aq1['mean_diff']:+.4f} ± {aq1['sd_diff']:.4f}`, `t95 {fmt_ci(aq1['t95_lo'], aq1['t95_hi'])}`, signs `{aq1['n_pos']}/{aq1['n_neg']}/{aq1['n_zero']}`, exact DP `p = {fmt_p(aq1['dp_wilcoxon_p_two_sided'])}`, Holm `p = {fmt_p(aq1['holm_dp_wilcoxon_p_two_sided'])}`, Reject=`{'YES' if aq1['reject_holm_0_05'] else 'NO'}` (proper uninformed `q = 0.5` null `= -{c_hi:.2f} < 0`; near the `p = q = 1` ceiling `{aq1_ceiling:+.3f}`)."
    )
    lines.append(
        f"- **`AQ2` (Max-Divergence Question vs. Random Probe at Matched `c_probe={c_hi}` — VALID CONFIRMATORY, Narrowed Scope):** "
        f"`{aq2['mean_diff']:+.4f} ± {aq2['sd_diff']:.4f}`, `t95 {fmt_ci(aq2['t95_lo'], aq2['t95_hi'])}`, signs `{aq2['n_pos']}/{aq2['n_neg']}/{aq2['n_zero']}`, exact DP `p = {fmt_p(aq2['dp_wilcoxon_p_two_sided'])}`, Holm `p = {fmt_p(aq2['holm_dp_wilcoxon_p_two_sided'])}`, Reject=`{'YES' if aq2['reject_holm_0_05'] else 'NO'}` (proper uninformed `q = 0.5` null `= 0.000`; near the `4:2` probe-mix ceiling `{aq2_ceiling:+.3f}`). "
        f"*Qualification (`M2, N2`):* Because 4 of 6 scripted probes have `op_1 == op_2` (`Q ≡ 0` identically for any transport), rejecting dummy probes is structural; `AQ2` measures the payoff of learned transport on the chosen informative probe versus random 4:2 dilution. Among pre-registered contrasts, learning-dependent separation between antipodal (`Q ≈ 4`) and coset (`Q ≈ 2`) probes appears only in the deterministic worst-case `AdvNoise` step (`{adv_sec['mean_diff']:+.4f}`, `{adv_sec['n_pos']}/{adv_sec['n_neg']}/{adv_sec['n_zero']}`, `q_BY = {fmt_p(adv_sec['by_fdr_q'])}`, not realistic isotropic noise), while exploratory 1-seed stressed isotropic noise (§10D) shows a `≤ {stress_max_vs_qpos_pp:.1f}` pp gap vs. random-among-`Q>0` (`+{stress_min_vs_coset_pp:.1f}–{stress_max_vs_coset_pp:.1f}` pp vs. `Coset-Only`) without a formal test."
    )
    lines.append(
        f"- **`AQ3` (`Sp2_ch2` 8D `ℍ`-Linear vs. `SO4_ch4` 4D Real Channel-Geometry Polarity Commutator Viability on `E_- = 2^{{1+4}}_-` — VALID CONFIRMATORY):** "
        f"`{aq3['mean_diff']:+.4f} ± {aq3['sd_diff']:.4f}`, `t95 {fmt_ci(aq3['t95_lo'], aq3['t95_hi'])}`, signs `{aq3['n_pos']}/{aq3['n_neg']}/{aq3['n_zero']}`, exact DP `p = {fmt_p(aq3['dp_wilcoxon_p_two_sided'])}`, Holm `p = {fmt_p(aq3['holm_dp_wilcoxon_p_two_sided'])}`, Reject=`{'YES' if aq3['reject_holm_0_05'] else 'NO'}`. "
        f"On matched `E_+ = 2^{{1+4}}_+` (`FS = +1`), the viability difference {ep_dir_phrase} (`SO4 − Sp2 = {ep_v['mean_diff']:+.4f}`, `q_BY = {fmt_p(ep_v['by_fdr_q'])}`), yielding a **{viab_cross_label}** (`{fs_x_v['mean_diff']:+.4f}` on viability; `{fs_x_id['mean_diff']:+.4f}`, {id_cross_label}, on pure pre-planning polarity-ID). "
        f"*Notable structural strengths:* (i) dev tuning worked *against* this crossover (each arm was saturated on its matched group and effectively tuned on the group where it loses); (ii) within `E_-`, `SO4_ch4` achieves high Part A 1-hop ID (`{em_so4_id_a:.3f}`) yet collapses on Part B 2-step commutator polarity-ID (`{em_so4_polid:.3f}`); (iii) under model-free oracle planning, pure polarity-ID accounts for `{aq3_oracle_plan_id_gap:+.4f}` of the gap, while actual Part B toxin-hit rates (§10C) show `E_-/SO4_ch4` planning errors also land on the antipodal toxin `z·g_hat`. *Qualifications (`M6, M7`):* `AQ3` is an end-to-end architectural capacity effect pairing a dimension-`< 8` real obstruction on `E_-` against a quaternionic commutant obstruction on `E_+` (no `SO8_ch2` arm is included)."
    )
    lines.append(
        f"- **`AQ4` (Act-vs-Probe Phase Boundary Interaction — WITHDRAWN AS CONFIRMATORY [`D1`/`C1`]):** "
        f"Raw locked value `{aq4['mean_diff']:+.4f} ± {aq4['sd_diff']:.4f}` (`{aq4['n_pos']}/{aq4['n_neg']}/{aq4['n_zero']}`, nominal Holm `p = {fmt_p(aq4['holm_dp_wilcoxon_p_two_sided'])}`), **WITHDRAWN from confirmatory claims** because varying `c_probe` between regimes (`{c_hi:.2f}` vs `{c_lo:.2f}`) makes the uninformed `q = 0.5` null equal `{aq4_uninformed_null:+.2f} > 0` (empirically verified on untrained `sw=0` and `R`-shuffled bodies in §10B) and algebraically forces `Gate − Always_Probe ≥ {low_gate_floor:+.2f}` in the low regime for every possible agent (`+{c_lo:.2f}` for an uninformed agent). Moreover, `Act_vs_Probe_Gate` evaluates supplied task constants `(R, L, c_probe, p_0)` rather than an internally estimated reliability `q̂`."
    )
    lines.append("")

    # Protocol-Deviations Register
    lines.append("### Protocol-Deviations Register (`D1–D2`)")
    lines.append("")
    lines.append(
        f"- **`D1` (Withdrawal of `AQ4` from confirmatory claims & post-hoc repair of `generate_report.py`):** "
        f"Pre-fresh locked `generate_report.py` (`{prov['report_script_locked_sha256'][:16]}...`, archived verbatim at `reviews/generate_report_locked_e804f704.py`) presented `AQ4` as a confirmed primary rejection. Opus 5.5 Round-1 audit (`C1`) showed that shifting `c_probe` (`{c_hi:.2f}` vs `{c_lo:.2f}`) shifts `AQ4`'s uninformed `q = 0.5` null to `{aq4_uninformed_null:+.2f}` and forces low-regime `Gate − Always_Probe ≥ {low_gate_floor:+.2f}` for any agent. `generate_report.py` was patched post-hoc (`reviews/generate_report_locked_to_final.diff`) to withdraw `AQ4` as confirmatory while retaining Holm `m = 4` for `AQ1–AQ3`, tighten all scope disclosures (`M1–M10`, `m1–m12`, `N1–N7`), and add §10 exploratory read-only diagnostics. None of the `5` execution/dev files or `results_d415.json` was modified."
    )
    lines.append(
        "- **`D2` (Docstring & trace-logging discrepancies in locked files):** "
        "(a) Locked `d415_tasks.py` docstrings retain an earlier unnormalized scale note (`Q ≈ 4.0 / 8.0`) whereas locked `d415_engine.py` evaluates on the unit sphere `S^{15}` (`Q_max = 4.0`, `Q_coset ≈ 2.0`), plus an unedited draft remark in `make_part_b_polarity_episodes`; "
        "(b) locked `dev_sweep_d415.py`'s docstring mentions both `finite_beta_prod` and `ideal` dev gradchecks, whereas the locked code runs `finite_beta_prod` only (at `sw = 50` and final `sw = 550`, seed `101`); "
        "(c) `d415_engine.py::eval_part_b_polarity` logged raw `R_all[z_idx]` traces while `compute_homomorphism_diagnostics` computed gauge-fixed `R_c(0)^T R_c(z)` traces; §3 reports gauge-fixed `z_trace_mean` and `z_trace_min` consistently from `homomorphism.per_channel`."
    )
    lines.append("")

    # Honest Scope, Payoff Algebra & Boundary Disclosures
    lines.append("### Honest Physical Scope, Closed-Form Payoff Algebra, & Remaining-Scaffold Disclosures")
    lines.append("")
    lines.append(
        f"1. **Closed-form Part A payoff structure (`C1`, `M1`):** With paired draws, misses scoring `0`, probe ID accuracy `q`, and planning accuracy `p`, Part A contrasts follow closed-form linear functions of `p(q − 0.5)`: `AQ1 ≈ {R_hi + L_hi:.1f}p(q − 0.5) − {c_hi:.1f}` (`q=0.5` null `-{c_hi:.1f}`, ceiling `{aq1_ceiling:+.3f}`), `AQ2 ≈ (8/3)p(q − 0.5)` (`q=0.5` null `0.0`, ceiling `{aq2_ceiling:+.3f}`), `AQ4 ≈ {(R_hi + L_hi) - (R_lo + L_lo):.1f}p(q − 0.5) + {aq4_uninformed_null:.1f}` (`q=0.5` null **`{aq4_uninformed_null:+.1f}`**, invalid!), and low-regime `Gate − Always_Probe ≈ {c_lo:.1f} − {R_lo + L_lo:.1f}p(q − 0.5)` (`≥ {low_gate_floor:+.2f}` for every agent, `+{c_lo:.2f}` for uninformed). Thus on `E_-/Sp2_ch2` (`p = {em_sp2_p_a:.3f}, q = {em_sp2_q_a:.3f}`), `AQ1` and `AQ2` reflect near-exact learned 1-hop transport rather than independent behavioral primitives."
    )
    lines.append(
        f"2. **Exact algebraic transport at evaluation vs. oscillator dynamics (`M3`, `n5`):** Quartic-well coupled-oscillator relaxation (`_nb_relax_boltz_ep`) is used for 1-hop symmetric-`β` EP adaptation (`O(β^2)` bias, non-stationary finite-`β` rel err `{fb_rel_min:.2e}–{fb_rel_max:.2e}` vs ideal `{id_rel_min:.2e}–{id_rel_max:.2e}`, without explicit computational-graph backprop) and 1-hop accuracy readout; continuous ODE annealing (`E_plan`, `R = 1`) is used for depth-`{d_plan_a}` planning. Parts A, B, and C probe predictions and `classifyHyp` evaluate exact orthogonal Lie-transport matrix action `M(g) û(x)` on the unit sphere `S^{{15}}` (`û(g) = U(g)/√n_ch`, `‖û‖₂ = 1.000`). The sensory observation `obs = û(y_true) + η·dir` lives in the learner's own learned coordinates (modeling sensory transduction matching Lean's `euclidDist obs (z y_true) ≤ η`, not an independent external sensor), and isotropic noise `η = {eta_a:.2f}` in `ℝ^{{16}}` projects only `~η/4 ≈ {eta_a / 4.0:.2f}` onto the decision axis (`≪ 0.707` coset margin), so noise barely stresses primary Part A ID (stressed isotropic noise is explored in §10D)."
    )
    lines.append(
        f"3. **Channel-dimension vs. commutant mechanisms in `AQ3` (`M6`, `M10`):** On `E_- = 2^{{1+4}}_-`, `SO4_ch4` (`d_ch = 4 < 8`) is blocked by the Lean dimension-`< 8` real obstruction (`extraspecial32Minus_real_lt_eight_zero_polarity_questionDiv`), whereas an `SO(8)` real 8D channel can embed `E_-`; on `E_+ = 2^{{1+4}}_+`, `Sp2_ch2` is blocked by its quaternionic (`ℍ`) commutant. The `E_-`/`E_+` crossover therefore pairs a channel-dimension obstruction with a commutant obstruction (an `SO8_ch2` arm is future work). Moreover, the Lean real-obstruction theorem governs exact homomorphisms (`Q = 0`); adapted `E_-/SO4_ch4` is non-homomorphic (`Q_comm = {em_so4_q_comm:.3f}`, `Q_anti = {em_so4_q_anti:.3f}`), empirically failing via high transport error (`ε_1hop = {em_so4_eps:.3f}`) and collapsed commutator discrimination (`Q_gap = {em_so4_q_gap:+.3f}`, `polID = {em_so4_polid:.3f}`)."
    )
    lines.append(
        f"4. **Partial multi-channel lifts (`M5`):** `has_faithful_lift` counts a seed if *any* channel lifts (`any(...)`). Across `{n}` seeds, `E_-/Sp2_ch2` achieves `{em_sp2_any_f}/{n}` any-channel faithful lifts and **`{em_sp2_all_f}/{n}` all-channel (`2/2`) faithful lifts** (partial-lift seeds `{em_sp2_partial_seeds}` lift on 1 of 2 channels, yielding `Q_anti = 2.0` and `Δ = √2`; programmatically verified via `_require` to equal both the negative `AdvNoise` seeds `{neg_adv_seeds}` and the `{k_part}` lowest `Q`-gap seeds `{lowest_qgap_seeds}`); `E_+/SO4_ch4` achieves `{ep_so4_any_f}/{n}` any-channel and `{ep_so4_all_f}/{n}` all-channel (`4/4`) faithful lifts (mean `{ep_so4_mean_f:.2f}/4` faithful channels). `Q_max = 4.0` is the sphere theoretical ceiling, attained only when all channels lift faithfully."
    )
    lines.append(
        f"5. **Part C Lean certificate status (`M8`):** The `{prov['total_lean_errors']} / {prov['total_lean_certified']}` error count inside `η + L·ε_path < Δ/2` is a **numerical consistency / unit-check verification** of the kernel-checked Euclidean triangle inequality under orthogonal transport (`max_orth_err = {prov['max_orth_err']:.2e}`), not an empirical test that could falsify the theorem; likewise the boundary-aligned curve uses the exact worst-case direction `adv_dir`. The genuine empirical content of Part C is the measured `ε_1hop` reduction across adaptation (`{em_sp2_eps_mid:.3f} -> {em_sp2_eps_fin:.4f}`), the architectural gap (`{em_sp2_eps_fin:.4f}` vs `{em_so4_eps:.3f}`), and the resulting depth-dependent accuracy curves."
    )
    lines.append(
        f"6. **Remaining outer-loop & protocol scaffold (`N4`, `m7–m9`, `n4`, `n6`):** (a) Probes are selected by an outer-loop `argmax Q(a)` over a scripted `{k_probes_a}`-probe menu (`4` dummy `op_1 == op_2`, `1` coset, `1` antipodal in Part A; `4` commuting, `2` anticommuting in Part B), and planning uses fixed depth `d = {d_plan_a}` over `K = 4` generators `(1, 2, 4, 8)` via single-trajectory (`R = 1`) `E_plan` (zero word enumeration, zero replicas); (b) tie-breaking sends exact `|d1 − d2| ≤ 1e-12` ties to `blind_choice` in Parts A/B (sharing `blind_choice` with `Blind_Act`, which reduces `AQ2` variance on dummy probes) and uses `d1 < d2` in Part C/replay; (c) `E_-` and `E_+` share initial body RNG draws per `(arm, seed)` (paired, not independent); (d) `artifacts/d415_curiosity_replay.jsonl` is an **illustrative visual replay** (separate planner seed tag `41590`, sinusoidal mental-simulation blend, synthetic `energy = -Q`, hard-coded `ep_invariant_ok = True`), verified against `d414`'s `normalize_frame_record`; (e) `max_eval_res < {eval_tol:.0e}` holds by solver stopping rule, and polish checks cover the `{n_polish_steps}` fixed-`T_lo` steps per trajectory; (f) `PREREG_LOCK.json` is locally self-attested prior to running fresh seeds `{seeds[0]}–{seeds[-1]}`."
    )
    lines.append("")

    # Section 1: Primary Table
    lines.append(f"## 1. Pre-Registered Primary Holm-Bonferroni Family (`AQ1–AQ3` Valid; `AQ4` Withdrawn; `n = {n}` Fresh Seeds `{seeds[0]}–{seeds[-1]}`)")
    lines.append("")
    lines.append("| ID | Status | Contrast | Mean ± SD | `t95` CI | Paired `boot95` CI | Median `[IQR]` | Signs (`+/-/0`) | Exact `2^{n_nz}` DP `p` | Holm `p` (`m=4`) | Confirmatory Decision |")
    lines.append("|---|---|---|---:|---|---|---|---:|---:|---:|---|")
    prim_specs = [
        ("AQ1_Curiosity_Minus_Blind_HighPenalty", "**AQ1**", "Valid", f"Active questioning vs. blind rushing (`E_-/Sp2`, `R={R_hi}, L={L_hi}, c={c_hi}`)"),
        ("AQ2_Curiosity_Minus_Random_MatchedCost", "**AQ2**", "Valid (see Exec Summary & Scope §1)", f"Max-`Q(a)` vs. random probe at matched `c={c_hi}` (`E_-/Sp2`, 4:2 mix)"),
        ("AQ3_Spinor_Minus_Quotient_PolarityViability", "**AQ3**", "Valid (end-to-end)", "`Sp2_ch2` (8D `ℍ`) vs. `SO4_ch4` (4D `ℝ`) polarity viability (`E_-`)"),
        ("AQ4_ActVsProbe_PhaseBoundary_Interaction", "**AQ4**", "**WITHDRAWN (`D1`/`C1`)**", f"Phase interaction (`c={c_hi}` vs `c={c_lo}`; invalid `q=0.5` null `{aq4_uninformed_null:+.2f}`)"),
    ]
    for k, short_id, st, desc in prim_specs:
        v = prim[k]
        dec = "WITHDRAWN (C1)" if k.startswith("AQ4") else ("REJECT (YES)" if v["reject_holm_0_05"] else "NO")
        lines.append(
            f"| {short_id} | {st} | {desc} | {v['mean_diff']:+.4f} ± {v['sd_diff']:.4f} | "
            f"{fmt_ci(v['t95_lo'], v['t95_hi'])} | {fmt_ci(v['boot95_lo'], v['boot95_hi'])} | "
            f"{v['median']:+.4f} [{v['iqr_lo']:+.4f}, {v['iqr_hi']:+.4f}] | "
            f"{v['n_pos']}/{v['n_neg']}/{v['n_zero']} | "
            f"{v['dp_wilcoxon_num']}/{v['dp_wilcoxon_den']} ({fmt_p(v['dp_wilcoxon_p_two_sided'])}) | "
            f"{fmt_p(v['holm_dp_wilcoxon_p_two_sided'])} | {dec} |"
        )
    lines.append("")

    # Section 1B: Sensitivity & LOO
    lines.append("### 1B. Sensitivity Tests & Leave-One-Seed-Out (LOO) Robustness (`AQ1–AQ4`)")
    lines.append("")
    lines.append("*Note (`n1–n3`):* Primary decision rule is the exact `2^{n_nz}` DP Wilcoxon signed-rank test; sign test, Pratt Wilcoxon (`pratt_method` is inferred from tie/zero presence), and paired-`t` are sensitivity checks. Bootstrap 95% percentile CIs reuse RNG seed `20261128` across contrasts (`10,000` resamples).")
    lines.append("")
    lines.append("| ID | Confirmatory Status | Exact `2^{n_nz}` DP `p` | Exact Sign-Test `p` | Pratt Wilcoxon `p` (Inferred Method) | Paired-`t` `p` | Worst LOO `2^{n_nz-1}` `p` (Dropped Seed) |")
    lines.append("|---|---|---:|---:|---:|---:|---|")
    for k, short_id, st, _ in prim_specs:
        v = prim[k]
        lines.append(
            f"| {short_id} | {st} | {fmt_p(v['dp_wilcoxon_p_two_sided'])} | {fmt_p(v['sign_p_two_sided'])} | "
            f"{fmt_p(v['pratt_p_two_sided'])} ({v['pratt_method']}) | {fmt_p(v['paired_t_p_two_sided'])} | "
            f"{fmt_p(v['worst_loo_p'])} (`{fmt_seeds_desc(v['worst_loo_seeds'], n)}`) |"
        )
    lines.append("")

    # Section 2: Part A Detailed Breakdown
    lines.append("## 2. Part A: Hidden-Hypothesis Probe Discrimination & Viability Across All 4 Cells")
    lines.append("")
    lines.append("| Cell (`Group / Arm`) | 1-Hop Unseen | `Q` (Uninf / Coset / Anti) | Sel Informative (Anti) | ID Acc (Cur / Rand / Blind) | Adv-Noise ID (Anti / Coset) | `E_plan` `R=1` | High Viab (Cur / Rand / Blind) | Low Viab (Cur / Blind) |")
    lines.append("|---|---:|---|---:|---|---|---:|---|---|")
    for ck in ("E_minus__Sp2_ch2", "E_minus__SO4_ch4", "E_plus__SO4_ch4", "E_plus__Sp2_ch2"):
        runs = raw[ck]
        g_l, a_l = ck.split("__")
        u1, _ = _agg(runs, lambda r: r["unseen_1hop_acc"])
        qu, _ = _agg(runs, lambda r: r["part_a"]["Q_mean_uninf"])
        qc, _ = _agg(runs, lambda r: r["part_a"]["Q_mean_coset"])
        qa, _ = _agg(runs, lambda r: r["part_a"]["Q_mean_antipodal"])
        si, _ = _agg(runs, lambda r: r["part_a"]["curiosity_sel_informative_rate"])
        sa, _ = _agg(runs, lambda r: r["part_a"]["curiosity_sel_antipodal_rate"])
        idc, _ = _agg(runs, lambda r: r["part_a"]["id_acc_curiosity"])
        idr, _ = _agg(runs, lambda r: r["part_a"]["id_acc_random"])
        idb, _ = _agg(runs, lambda r: r["part_a"]["id_acc_blind"])
        ada, _ = _agg(runs, lambda r: r["part_a"]["adv_noise_id_antipodal"])
        adc, _ = _agg(runs, lambda r: r["part_a"]["adv_noise_id_coset"])
        pl, _ = _agg(runs, lambda r: r["part_a"]["plan_acc_mean"])
        hc, _ = _agg(runs, lambda r: r["part_a"]["high_penalty"]["Curiosity_Probe"]["mean_viability"])
        hr, _ = _agg(runs, lambda r: r["part_a"]["high_penalty"]["Random_Probe"]["mean_viability"])
        hb, _ = _agg(runs, lambda r: r["part_a"]["high_penalty"]["Blind_Act"]["mean_viability"])
        lc, _ = _agg(runs, lambda r: r["part_a"]["low_penalty"]["Curiosity_Probe"]["mean_viability"])
        lb, _ = _agg(runs, lambda r: r["part_a"]["low_penalty"]["Blind_Act"]["mean_viability"])
        lines.append(
            f"| `{g_l} / {a_l}` | {u1:.3f} | {qu:.2f} / {qc:.2f} / {qa:.2f} | {si:.3f} ({sa:.3f}) | "
            f"{idc:.3f} / {idr:.3f} / {idb:.3f} | {ada:.3f} / {adc:.3f} | {pl:.3f} | "
            f"{hc:+.3f} / {hr:+.3f} / {hb:+.3f} | {lc:+.3f} / {lb:+.3f} |"
        )
    lines.append("")

    # Section 3: Part B with All-Channel Faithfulness & Gauge-Fixed z-Traces
    lines.append("## 3. Part B: Hidden-Polarity Commutator Questioning (`E_-` & `E_+` Disordinal Crossover)")
    lines.append("")
    lines.append(
        f"*Note (`M5, m11`):* Both `Any-Ch` and `All-Ch` faithful lift counts are reported, and `z`-traces are gauge-fixed (`R_c(0)^T R_c(z)`) consistently from `homomorphism.per_channel`. "
        f"On `E_-/Sp2_ch2`, `{em_sp2_all_f}/{n}` seeds lift faithfully on both channels (`Q_anti = 4.0`, `Δ = 2.0`), while partial-lift seeds `{em_sp2_partial_seeds}` lift on 1 of 2 channels (`Q_anti = 2.0`, `Δ = √2`). "
        f"On obstructed `E_-/SO4_ch4`, probing reduces viability (`{em_so4_viab_cur:+.3f}` vs. Blind `{em_so4_viab_bld:+.3f}`)."
    )
    lines.append("")
    lines.append("| Cell (`Group / Arm`) | Faithful Seeds (`Any` / `All` / Mean Ch) | Gauge-Fixed `z`-Trace (Mean / Min) | `Q` (Comm / Anti) | `Q` Gap | Sel Anti-Comm | Polarity-ID (Cur / Rand) | `E_plan` `R=1` | Net Viability (Cur / Rand / Blind) |")
    lines.append("|---|---|---|---:|---:|---:|---|---:|---|")
    for ck in ("E_minus__Sp2_ch2", "E_minus__SO4_ch4", "E_plus__SO4_ch4", "E_plus__Sp2_ch2"):
        runs = raw[ck]
        g_l, a_l = ck.split("__")
        n_ch = len(runs[0]["homomorphism"]["per_channel"])
        any_f = sum(1 for r in runs if any(c["is_faithful_lift"] for c in r["homomorphism"]["per_channel"]))
        all_f = sum(1 for r in runs if all(c["is_faithful_lift"] for c in r["homomorphism"]["per_channel"]))
        m_f = float(np.mean([sum(1 for c in r["homomorphism"]["per_channel"] if c["is_faithful_lift"]) for r in runs]))
        zm = float(np.mean([np.mean([c["center_trace"] for c in r["homomorphism"]["per_channel"]]) for r in runs]))
        zmin = float(np.mean([np.min([c["center_trace"] for c in r["homomorphism"]["per_channel"]]) for r in runs]))
        qc, _ = _agg(runs, lambda r: r["part_b"]["Q_mean_comm"])
        qa, _ = _agg(runs, lambda r: r["part_b"]["Q_mean_anticomm"])
        qg, _ = _agg(runs, lambda r: r["part_b"]["Q_commutator_gap"])
        sa, _ = _agg(runs, lambda r: r["part_b"]["curiosity_sel_anticomm_rate"])
        pic, _ = _agg(runs, lambda r: r["part_b"]["polarity_id_acc_curiosity"])
        pir, _ = _agg(runs, lambda r: r["part_b"]["polarity_id_acc_random"])
        pl, _ = _agg(runs, lambda r: r["part_b"]["plan_acc_mean"])
        vc, _ = _agg(runs, lambda r: r["part_b"]["Curiosity_Probe"]["mean_viability"])
        vr, _ = _agg(runs, lambda r: r["part_b"]["Random_Probe"]["mean_viability"])
        vb, _ = _agg(runs, lambda r: r["part_b"]["Blind_Act"]["mean_viability"])
        lines.append(
            f"| `{g_l} / {a_l}` | {any_f}/{n} / {all_f}/{n} / {m_f:.2f}/{n_ch} | {zm:+.3f} / {zmin:+.3f} | "
            f"{qc:.3f} / {qa:.3f} | {qg:+.3f} | {sa:.3f} | {pic:.3f} / {pir:.3f} | {pl:.3f} | "
            f"{vc:+.3f} / {vr:+.3f} / {vb:+.3f} |"
        )
    lines.append("")

    # Section 4: Part C Multi-Step Horizon
    lines.append("## 4. Part C: Multi-Step Transport Error & Probe Horizon Diagnostics (`η + L·ε < Δ/2`)")
    lines.append("")
    lines.append(
        f"Numerical consistency check of `ActiveQuestioningHorizon.multihop_question_identifies_with_approx_transport`: "
        f"across all `{prov['total_bodies']}` final adapted bodies plus `{n}` mid-adaptation (`sw = 50`) `E_-/Sp2_ch2` snapshots, "
        f"trials satisfying `η + L·ε_path < Δ/2` achieved `{lean_acc_pct:.1f}%` accuracy (`{prov['total_lean_errors']} / {prov['total_lean_certified']}` errors; "
        f"as disclosed in Scope §5, this is a numerical unit check of the triangle inequality under orthogonal transport, whereas the empirical measurements are `ε_1hop`, `Δ`, and the depth-dependent accuracy curves below)."
    )
    lines.append("")
    lines.append("| Body Snapshot | Mean `ε_1hop` (p95) | Depth `L` | True `Δ` | Mean Lean `η* = Δ/2 − L·ε` | Boundary-Aligned Acc (`η = 0.50 / 0.85 / 0.95 / 1.00 / 1.05`) | Isotropic Acc (`η = 0.85 / 1.25 / 2.20`) |")
    lines.append("|---|---:|---:|---:|---:|---|---|")

    def _part_c_rows(label: str, getter) -> None:
        c_list = [getter(r) for r in raw["E_minus__Sp2_ch2"]] if label.startswith("E_-/Sp2") else [getter(r) for r in raw[label.split(" ")[0]]]
        e_m = float(np.mean([c["eps_1hop_mean"] for c in c_list]))
        e_p = float(np.mean([c["eps_1hop_p95"] for c in c_list]))
        for L in PART_C_DEPTHS:
            Ls = str(L)
            dl = float(np.mean([c["by_L"][Ls]["mean_delta_true"] for c in c_list]))
            es = float(np.mean([c["by_L"][Ls]["mean_theoretical_eta_star"] for c in c_list]))
            eta_map_adv = {}
            eta_map_iso = {}
            for e_idx, et in enumerate(c_list[0]["by_L"][Ls]["per_eta"]):
                ev = round(float(et["eta"]), 2)
                eta_map_adv[ev] = float(np.mean([c["by_L"][Ls]["per_eta"][e_idx]["acc_adversarial"] for c in c_list]))
                eta_map_iso[ev] = float(np.mean([c["by_L"][Ls]["per_eta"][e_idx]["acc_isotropic"] for c in c_list]))
            adv_str = " / ".join(f"{eta_map_adv[v]:.2f}" for v in (0.50, 0.85, 0.95, 1.00, 1.05))
            iso_str = " / ".join(f"{eta_map_iso[v]:.2f}" for v in (0.85, 1.25, 2.20))
            lines.append(
                f"| `{label}` | {e_m:.4f} ({e_p:.4f}) | {L} | {dl:.3f} | {es:+.3f} | {adv_str} | {iso_str} |"
            )

    _part_c_rows("E_-/Sp2 (final sw=550)", lambda r: r["part_c"])
    _part_c_rows("E_-/Sp2 (mid sw=50)", lambda r: r["part_c_mid50"])
    _part_c_rows("E_minus__SO4_ch4 (sw=550)", lambda r: r["part_c"])
    _part_c_rows("E_plus__SO4_ch4 (sw=550)", lambda r: r["part_c"])
    _part_c_rows("E_plus__Sp2_ch2 (sw=550)", lambda r: r["part_c"])
    lines.append("")

    # Section 5: Secondary Contrasts
    lines.append(f"## 5. Pre-Registered Secondary Contrasts (`m = {len(sec)}` Locked Family + Deduplicated `m = {len(DEDUP_SECONDARY_KEYS)}` Subset)")
    lines.append("")
    lines.append(
        f"*Note (`m1, m2`):* `q_BY` is valid under arbitrary dependence across tests; `Exact 2^{{n_nz}} DP p` uses `n_nz = n_pos + n_neg` (e.g., `2^19` for `Eplus_PolarityViab` due to 1 zero tie). Exact algebraic identities, `M2`/`N2` scope caveats, and `C1`-affected contrasts are explicitly tagged; `Dedup q_BY` reports BY on the `{len(DEDUP_SECONDARY_KEYS)}` non-redundant, non-`C1` secondary contrasts alone."
    )
    lines.append("")
    lines.append("| Secondary Contrast | Mean ± SD | `t95` CI | Signs (`+/-/0`) | Exact `2^{n_nz}` DP `p` | Full `m=17` `q_BY` | Dedup `m=9` `q_BY` |")
    lines.append("|---|---:|---|---:|---:|---:|---:|")
    for k, v in sec.items():
        tag = f" {SECONDARY_IDENTITY_NOTES[k]}" if k in SECONDARY_IDENTITY_NOTES else ""
        dq = fmt_p(dedup_by[k]) if k in dedup_by else "excluded (dup/C1)"
        lines.append(
            f"| `{k}`{tag} | {v['mean_diff']:+.4f} ± {v['sd_diff']:.4f} | {fmt_ci(v['t95_lo'], v['t95_hi'])} | "
            f"{v['n_pos']}/{v['n_neg']}/{v['n_zero']} | {fmt_p(v['dp_wilcoxon_p_two_sided'])} | "
            f"{fmt_p(v['by_fdr_q'])} | {dq} |"
        )
    lines.append("")

    # Section 6: Dev Calibration Summary
    lines.append(f"## 6. Dev Calibration (`dev seeds {dev['dev_seeds']}`, 3-Point Pre-Registered Ray at Fixed `τ = {tau_sp2}`, `{n_sweeps}` Sweeps, `PROD_TOL = {prod_tol:.0e}`)")
    lines.append("")
    lines.append("| Arm | Selected Cfg | `(lr_u, lr_r, tau)` | Pre-Reg Grid Status | `cfg 0` (`E_-/E_+`) | `cfg 1` (`E_-/E_+`) | `cfg 2` (`E_-/E_+`) |")
    lines.append("|---|---:|---|---|---|---|---|")
    for arm in ("Sp2_ch2", "SO4_ch4"):
        s_a = dev["selected"][arm]
        rows = dev["grid_results"][arm]
        cells_s = [
            f"{r['per_group']['E_minus']['mean_unseen_acc']:.3f}/{r['per_group']['E_plus']['mean_unseen_acc']:.3f}"
            + ("" if r["eligible"] else "*")
            for r in rows
        ]
        lines.append(
            f"| `{arm}` | cfg {s_a['cfg_id']} | `({s_a['lr_u']}, {s_a['lr_r']}, {s_a['tau']})` | `{s_a['grid_status']}` | "
            f"{cells_s[0]} | {cells_s[1]} | {cells_s[2]} |"
        )
    lines.append("")
    lines.append(
        "*Note (`M9`):* On the locked 3-point ray, `SO4_ch4` landed at `edge_cfg0`. Section 10E reports a post-hoc dev-only lower-LR extension (`cfg -2`, `cfg -1` on dev seeds `101–102` only) showing a flat plateau from `cfg -1` to `cfg 2` and confirming `SO4_ch4`'s `E_-` deficit is not a learning-rate calibration artifact."
    )
    lines.append("")

    # Section 7: Complete EP Gradchecks
    lines.append(f"## 7. Complete EP Finite-Difference Gradchecks (`{prov['gradcheck_passed']}/{prov['gradcheck_total']}` PASS; `{prov['gradcheck_stationary_zero_rows']}` Stationary-Zero Rows; Seed `{seeds[0]}` Only)")
    lines.append("")
    lines.append(
        f"*Note (`m5`):* All adapted-body gradchecks are evaluated on fresh seed `{seeds[0]}` only. "
        f"`{prov['gradcheck_stationary_zero_rows']}` converged `E_-/Sp2_ch2` rows pass on `R_tan` via the pre-registered stationary-point zero rule (`‖ep‖ ≤ 1e-6`, `‖fd‖ ≤ 1e-6`, `abs_err ≤ 1e-6`), "
        f"while all `{prov['gradcheck_passed'] - prov['gradcheck_stationary_zero_rows']}` remaining rows pass non-stationary directional checks (`min cos = {prov['gradcheck_nonstat_min_cos']:.6f}`, `max rel = {prov['gradcheck_nonstat_max_rel']:.3e}`)."
    )
    lines.append("")
    lines.append("| Arm | Checkpoint | Regime | `U_tan` cos / rel (`‖ep‖`, `‖fd‖`) | `R_tan` cos / rel (`‖ep‖`, `‖fd‖`) | Stat-Zero? | Pass |")
    lines.append("|---|---|---|---|---|---|---|")
    for g in res["gradchecks"]:
        bu = g["blocks"]["U_tan"]
        br = g["blocks"]["R_tan"]
        sz = ",".join(bn for bn, b in g["blocks"].items() if b["stationary_zero"]) or "no"
        lines.append(
            f"| `{g['arm']}` | `{g['checkpoint']}` | `{g['regime']}` | "
            f"{bu['cosine']:.6f} / {bu['rel_err']:.2e} (`{bu['ep_norm']:.1e}`, `{bu['fd_norm']:.1e}`) | "
            f"{br['cosine']:.6f} / {br['rel_err']:.2e} (`{br['ep_norm']:.1e}`, `{br['fd_norm']:.1e}`) | "
            f"{sz} | {'PASS' if g['all_passed'] else 'FAIL'} |"
        )
    lines.append("")

    # Section 8: Complete Per-Seed Table
    lines.append(f"## 8. Complete Per-Seed Primary Contrasts (`n = {n}` Fresh Seeds `{seeds[0]}–{seeds[-1]}`)")
    lines.append("")
    lines.append("| Seed | `AQ1` (`Cur − Blind`, High) | `AQ2` (`Cur − Rand`, High) | `AQ3` (`Sp2 − SO4`, `E_-` Polarity) | `AQ4` (`WITHDRAWN`) | `E_+` Polarity (`SO4 − Sp2`) |")
    lines.append("|---:|---:|---:|---:|---:|---:|")
    for i, s in enumerate(seeds):
        lines.append(
            f"| {s} | {aq1['seed_diffs'][i]:+.4f} | {aq2['seed_diffs'][i]:+.4f} | "
            f"{aq3['seed_diffs'][i]:+.4f} | {aq4['seed_diffs'][i]:+.4f} | "
            f"{ep_v['seed_diffs'][i]:+.4f} |"
        )
    lines.append("")

    # Section 9: Replay & Cryptographic Provenance
    lines.append("## 9. Illustrative Observatory Replay Artifact & Cryptographic Provenance")
    lines.append("")
    rm = res["replay_export"]
    lines.append(
        f"- **Illustrative Observatory Replay (`artifacts/d415_curiosity_replay.jsonl`):** `{prov['replay_check']['n_frames']}` frames "
        f"(seed `{seeds[0]}`, `E_- / Sp2_ch2_tied`, episode `{rm['episode_idx']}`, separate planner seed tag `41590`, sinusoidal visual blend during mental simulation, synthetic `energy = -Q`, hard-coded `ep_invariant_ok = True`), "
        f"verified against `d414` `observatory_adapter.normalize_frame_record` (`max_Q = {rm['max_Q']:.4f}`, `id_correct = {rm['id_correct']}`, `reached_true_goal = {rm['reached_true_goal']}`, SHA-256 `{prov['replay_check']['sha256'][:16]}...`)."
    )
    lines.append(f"- `PREREG_LOCK.json` timestamp (locally self-attested): `{lock['locked_at_utc']}`")
    lines.append(f"- Fresh cohort UTC: `{res['start_utc']}` -> `{res['finish_utc']}` (runtime `{res['runtime_sec']:.1f}s`)")
    lines.append(
        f"- Verified integrity: `NaN/Inf = 0/{prov['total_floats_scanned']}`, `max_eval_res = {prov['max_eval_res']:.3e}` (`< {eval_tol:.0e}`), "
        f"`caps = {prov['total_caps']}`, `polish_viol = {prov['total_polish_violations']}/{prov['total_polish_checks']}`, "
        f"`max_orth_err = {prov['max_orth_err']:.3e}`, `max_det_err = {prov['max_det_err']:.3e}`, `max_u_norm_err = {prov['max_u_norm_err']:.3e}`"
    )
    lines.append(f"- `sys.flags.optimize`: lock=`{lock['sys_flags_optimize']}`, fresh=`{res['sys_flags_optimize']}`")
    libs = res["libraries"]
    lines.append(f"- Libraries: Python `{libs['python']}`, NumPy `{libs['numpy']}`, SciPy `{libs['scipy']}`, Numba `{libs['numba']}`")
    lines.append("")
    lines.append("| Artifact | Status | SHA-256 Digest |")
    lines.append("|---|---|---|")
    for fn, digest in prov["disk_hashes"].items():
        if fn in lock["code_and_dev_sha256"]:
            st = (
                f"Post-hoc repaired (locked archive: `{prov['report_script_locked_sha256'][:12]}...`)"
                if (fn == "generate_report.py" and prov["report_script_modified_posthoc"])
                else "Locked (pre-fresh, bit-exact)"
            )
        elif fn == "PREREG_LOCK.json":
            st = "Lock manifest"
        elif fn == "results_d415.json":
            st = "Confirmatory output (unmodified)"
        elif fn.startswith("artifacts/"):
            st = "Illustrative observatory replay JSONL"
        elif fn.startswith("reviews/"):
            st = "Post-hoc read-only diagnostic artifact"
        else:
            st = "Unlocked dev-101 prototype (archived)"
        lines.append(f"| `{fn}` | {st} | `{digest}` |")
    lines.append("")

    # Section 10: Exploratory Post-Hoc Audit Diagnostics
    if diag is not None:
        lines.append("## 10. Exploratory Post-Hoc Audit Diagnostics (Strictly Separated from Confirmatory Contrasts)")
        lines.append("")
        lines.append("All metrics below come from read-only post-hoc script `reviews/run_r1_diagnostics.py` (`reviews/r1_audit_diagnostics.json`), which imports the locked `d415_engine.py` and `d415_tasks.py` and leaves `results_d415.json` and all 5 locked execution/dev files completely untouched.")
        lines.append("")

        # 10A: Fixed-c_probe exploratory rescoring (C1 + N3 honest caveats; all numbers computed)
        c1 = diag["C1_fixed_c_probe_exploratory"]
        rs = c1["regime_spec"]
        c1_hi, c1_lo, c1_int = c1["high_cur_minus_blind"], c1["low_cur_minus_blind"], c1["interaction_fixed_c"]
        c1_lo_ceil = 0.5 * (float(rs["R"]) + float(rs["L_low"])) - float(rs["c_probe_fixed"])
        c1_dL = float(rs["L_high"]) - float(rs["L_low"])
        lines.append(f"### 10A. Exploratory Fixed-`c_probe` Rescoring (`C1, N3`, `R={rs['R']}, c_probe={rs['c_probe_fixed']}` Fixed, `L={rs['L_high']}` vs `{rs['L_low']}`)")
        lines.append("")
        lines.append(
            f"Rescoring the stored `E_-/Sp2_ch2` hit/toxin rates across all `{n}` fresh seeds at fixed `c_probe = {rs['c_probe_fixed']:.2f}` (`L_high = {rs['L_high']:.1f}` vs `L_low = {rs['L_low']:.1f}`, where any uninformed `q = 0.5` agent scores `{rs['uninformed_q05_null']:.3f}` on the interaction): "
            f"High `Cur − Blind = {c1_hi['mean_diff']:+.4f}` (`{c1_hi['n_pos']}/{c1_hi['n_neg']}/{c1_hi['n_zero']}`), "
            f"Low `Cur − Blind = {c1_lo['mean_diff']:+.4f}` (`{c1_lo['n_pos']}/{c1_lo['n_neg']}/{c1_lo['n_zero']}`), "
            f"Fixed-`c` Interaction `= {c1_int['mean_diff']:+.4f} ± {c1_int['sd_diff']:.4f}` (`{c1_int['n_pos']}/{c1_int['n_neg']}/{c1_int['n_zero']}`). "
            f"*Caveat (`N3`):* Even at fixed `c_probe = {rs['c_probe_fixed']:.2f}` and `L_low = {rs['L_low']:.1f}`, `Low Cur − Blind ≤ {0.5 * (float(rs['R']) + float(rs['L_low'])):.2f} − {float(rs['c_probe_fixed']):.2f} = {c1_lo_ceil:+.2f}` is algebraically forced for every agent (so `{c1_lo['n_pos']}/{c1_lo['n_neg']}/{c1_lo['n_zero']}` carries no statistical information), and the fixed-`c` interaction reduces algebraically to `{c1_dL:.1f} × (toxin_blind − toxin_cur)` — i.e., the toxin-avoidance component of `AQ1`, not an independent phase-boundary capability. Testing an adaptive act-vs-probe phase boundary requires a new locked cohort with an internally estimated reliability gate `q̂` near the threshold."
        )
        lines.append("")

        # 10B: Untrained & R-Shuffled Negative Controls (M1 + C1 confirmation)
        m1 = diag["M1_seed701_negative_controls"]
        u0, rs0 = m1["untrained_sw0"], m1["R_shuffled"]
        lines.append(f"### 10B. Read-Only Negative Controls on Seed `{seeds[0]}` (`M1`, Empirical Confirmation of `C1`)")
        lines.append("")
        lines.append("| Negative Control (`E_-/Sp2_ch2`, Seed 701) | Part A `AQ1` (`Cur−Blind`) | Part A `AQ2` (`Cur−Rand`) | Locked `AQ4` (`Spurious Null +0.40`) | Part A ID (`Cur`) | Part A `E_plan` | Part B Pol-ID | Part B Viab |")
        lines.append("|---|---:|---:|---:|---:|---:|---:|---:|")
        lines.append(f"| Untrained (`sw = 0`) | {u0['part_a_AQ1_high']:+.3f} | {u0['part_a_AQ2_high']:+.3f} | {u0['part_a_AQ4_spurious_interaction']:+.3f} | {u0['part_a_id_cur']:.3f} | {u0['part_a_plan']:.3f} | {u0['part_b_polID_cur']:.3f} | {u0['part_b_viab_cur']:+.3f} |")
        lines.append(f"| `R`-Shuffled (trained `U`, permuted `R`) | {rs0['part_a_AQ1_high']:+.3f} | {rs0['part_a_AQ2_high']:+.3f} | {rs0['part_a_AQ4_spurious_interaction']:+.3f} | {rs0['part_a_id_cur']:.3f} | {rs0['part_a_plan']:.3f} | {rs0['part_b_polID_cur']:.3f} | {rs0['part_b_viab_cur']:+.3f} |")
        lines.append("")

        # 10C: AQ3 Model-Free Oracle-Plan Decomposition + Exact Stored Part B Hit/Toxin/Miss Table (M7 + N1!)
        m7 = diag["M7_AQ3_oracle_decomposition"]
        m7_id = m7["oracle_plan_pure_ID_gap"]
        m7_pl = m7["oracle_ID_pure_plan_gap"]
        lines.append(f"### 10C. Part B Outcome Rates & Counterfactual Apportionment of `AQ3` (`M7, N1`, All `{n}` Fresh Seeds)")
        lines.append("")
        lines.append(f"| Cell (`E_-`) | Policy | Mean Hit True (`+{R_b:g}`) | Mean Hit Toxin (`−{L_b:g}`) | Mean Miss (`0`) | Mean Net Viability |")
        lines.append("|---|---|---:|---:|---:|---:|")
        for label_c, runs_c in [("`E_- / Sp2_ch2`", em_sp2_runs), ("`E_- / SO4_ch4`", em_so4_runs)]:
            for pol in ("Curiosity_Probe", "Random_Probe", "Blind_Act"):
                ht, _ = _agg(runs_c, lambda r, p=pol: r["part_b"][p]["hit_true_rate"])
                hx, _ = _agg(runs_c, lambda r, p=pol: r["part_b"][p]["hit_toxin_rate"])
                hm, _ = _agg(runs_c, lambda r, p=pol: r["part_b"][p]["miss_rate"])
                mv, _ = _agg(runs_c, lambda r, p=pol: r["part_b"][p]["mean_viability"])
                lines.append(f"| {label_c} | `{pol}` | {ht:.3f} | {hx:.3f} | {hm:.3f} | {mv:+.3f} |")
        lines.append("")
        so4_bld_ht, _ = _agg(em_so4_runs, lambda r: r["part_b"]["Blind_Act"]["hit_true_rate"])
        so4_bld_hx, _ = _agg(em_so4_runs, lambda r: r["part_b"]["Blind_Act"]["hit_toxin_rate"])
        so4_bld_hm, _ = _agg(em_so4_runs, lambda r: r["part_b"]["Blind_Act"]["miss_rate"])
        so4_cur_hx, _ = _agg(em_so4_runs, lambda r: r["part_b"]["Curiosity_Probe"]["hit_toxin_rate"])
        so4_p_b, _ = _agg(em_so4_runs, lambda r: r["part_b"]["plan_acc_mean"])
        so4_q_b, _ = _agg(em_so4_runs, lambda r: r["part_b"]["polarity_id_acc_curiosity"])
        misses0_expected_coupling = -(R_b + L_b) * (1.0 - so4_p_b) * (1.0 - so4_q_b)
        so4_plan_err = 1.0 - so4_p_b
        so4_antipode_spill_frac = 100.0 * (so4_plan_err - so4_bld_hm) / max(so4_plan_err, 1e-12)
        lines.append(
            f"- **Model-free headline (oracle planning, `p = 1`, no misses):** Holding planning perfect eliminates misses, so the pure polarity-ID viability gap is identically `({R_b:g} + {L_b:g}) × ΔpolID =` **`{m7_id['mean_diff']:+.4f} ± {m7_id['sd_diff']:.4f}`** (`{m7_id['n_pos']}/{m7_id['n_neg']}/{m7_id['n_zero']}`) out of the actual `{m7['actual_AQ3_mean']:+.4f}` `AQ3` gap."
        )
        lines.append(
            f"- **Model-dependent planning term & antipodal-toxin spillover (`N1`):** Under a *misses-score-0* approximation (`V_oracleID = p·R − c`), the pure planning term equals `Δplan_acc =` `{m7_pl['mean_diff']:+.4f} ± {m7_pl['sd_diff']:.4f}` (`{m7_pl['n_pos']}/{m7_pl['n_neg']}/{m7_pl['n_zero']}`) and the residual is `{m7['coupling_residual_mean']:+.4f}`. However, as the stored outcome table above shows, the misses-score-0 model understates `E_-/SO4_ch4`'s planning penalty: under `Blind_Act`, `E_-/SO4_ch4` reaches `hit_true = {so4_bld_ht:.3f}` and `hit_toxin = {so4_bld_hx:.3f}` (`miss = {so4_bld_hm:.3f}`, whereas `1 − p_SO4 = {so4_plan_err:.3f}`), meaning approximately **`{so4_antipode_spill_frac:.1f}%`** of planning errors land directly on the central antipode `z·(intended target)` (which is the toxin whenever polarity-ID was correct, pushing `Curiosity_Probe` `hit_toxin` to `{so4_cur_hx:.3f}` and shifting the coupling residual from the misses-score-0 prediction `{misses0_expected_coupling:+.3f}` to `{m7['coupling_residual_mean']:+.3f}`). Thus on `E_-/SO4_ch4`, the dimension-`< 8` obstruction drives both polarity-ID failure and antipodal planning spillover jointly."
        )
        lines.append("")

        # 10D: Held-In vs Held-Out Stratification (M4) & Stressed Isotropic Noise (M2, M3, N2)
        m4 = diag["M4_seed701_heldin_vs_heldout"]
        m4s, m4o = m4["E_minus_Sp2"], m4["E_minus_SO4"]
        lines.append(f"### 10D. Held-In vs. Held-Out Stratification (`M4`) & Exploratory 1-Seed Stressed Isotropic Noise (`M2, M3, N2`, Seed `{seeds[0]}`)")
        lines.append("")
        lines.append(
            f"- **Held-In (`640`) vs. Strictly Unseen Held-Out (`384`) 1-Hop Transport Error (`M4`, Seed `{seeds[0]}`):** "
            f"`E_-/Sp2_ch2`: `ε_heldin = {m4s['eps_heldin_mean']:.2e}`, `ε_heldout = {m4s['eps_heldout_mean']:.2e}` (`max = {m4s['eps_heldout_max']:.2e}`); "
            f"Part A held-in (`n={m4s['part_a_n_heldin']}`): `ID = {m4s['part_a_id_heldin']:.3f}`, `Q = {m4s['part_a_Q_heldin']:.3f}` vs. strictly unseen held-out (`n={m4s['part_a_n_heldout']}`): `ID = {m4s['part_a_id_heldout']:.3f}`, `Q = {m4s['part_a_Q_heldout']:.3f}`. "
            f"`E_-/SO4_ch4`: `ε_heldin = {m4o['eps_heldin_mean']:.4f}` vs. `ε_heldout = {m4o['eps_heldout_mean']:.4f}`."
        )
        lines.append(
            f"- **Exploratory 1-seed stressed isotropic noise sweep (seed `{seeds[0]}`, no formal hypothesis test):** compares `Curiosity` (`argmax Q`, antipodal) against `Random-among-Q>0` (50/50 antipodal/coset) and `Coset-Only` (`Q ≈ 2`). At deployed `η = {eta_a:.2f}`, the three policies score `{stress_at_eta_vals[0]:.3f} / {stress_at_eta_vals[1]:.3f} / {stress_at_eta_vals[2]:.3f}`; at `η = 2.0–3.5`, `Curiosity` exceeds `Random-among-Q>0` by at most `{stress_max_vs_qpos_pp:.1f}` pp (`+{stress_min_vs_coset_pp:.1f}–{stress_max_vs_coset_pp:.1f}` pp vs `Coset-Only`)."
        )
        lines.append("")
        lines.append("| Isotropic `η` (on `S^{15}`, Seed 701 `E_-/Sp2`) | `Curiosity` (`argmax Q`, Anti) | `Random-among-Q>0` (50/50 Anti/Coset) | `Coset-Only` (`Q ≈ 2`) |")
        lines.append("|---:|---:|---:|---:|")
        for row in diag["M2_M3_seed701_stressed_isotropic_noise"]:
            lines.append(f"| {row['eta_isotropic']:.2f} | {row['id_curiosity_maxQ']:.3f} | {row['id_random_among_Qpos']:.3f} | {row['id_coset_only']:.3f} |")
        lines.append("")

        # 10E: Extended Dev-Only SO4 Ray (M9 full 5-point profile incl cfg 2!) & Lean Verification (M10)
        lines.append("### 10E. Dev-Only Lower-LR Extension for `SO4_ch4` (`M9`) & Lean 4 Source Verification (`M10`)")
        lines.append("")
        so4_locked_rows = dev["grid_results"]["SO4_ch4"]
        all_so4_dev = [
            (r["cfg_id"], r["lr_u"], r["lr_r"], r["E_minus_unseen"], r["E_plus_unseen"], r["mean_unseen"])
            for r in diag["M9_dev_only_SO4_lower_ray"]
        ] + [
            (r["cfg_id"], r["lr_u"], r["lr_r"], r["per_group"]["E_minus"]["mean_unseen_acc"], r["per_group"]["E_plus"]["mean_unseen_acc"], r["mean_unseen_score"])
            for r in so4_locked_rows
        ]
        m9_full_str = "; ".join(
            f"cfg {cid} `({lu}, {lr})`: `E_-={em:.3f}`, `E_+={ep:.3f}`, mean=`{mn:.4f}`"
            for cid, lu, lr, em, ep, mn in all_so4_dev
        )
        em_min_so4 = min(x[3] for x in all_so4_dev)
        em_max_so4 = max(x[3] for x in all_so4_dev)
        plateau_means = [x[5] for x in all_so4_dev if x[0] >= -1]
        plat_min_so4 = min(plateau_means)
        plat_max_so4 = max(plateau_means)
        lines.append(
            f"- **Full 5-point dev-only `SO4_ch4` ray (`dev seeds {dev['dev_seeds']}` only):** {m9_full_str}. "
            f"The profile is flat across `cfg -1` through `cfg 2` (`{plat_min_so4:.3f}–{plat_max_so4:.3f}`), and `SO4_ch4`'s `E_-` unseen accuracy remains `{em_min_so4:.3f}–{em_max_so4:.3f}` at every learning rate, confirming its deficit on `E_-` is not a learning-rate artifact along this ray (`τ`, sweeps, and `lr` ratio fixed)."
        )
        lines.append("- **Lean 4 Source & Pre-Built `.olean` Verification (`M10`, read-only text & `.olean` presence check; no `lake build` executed to preserve disjoint write scope):**")
        for lf, info in diag["M10_lean_verification"].items():
            lines.append(
                f"  - `{lf}`: SHA-256 `{info['sha256'][:16]}...`, `.olean` built=`{info['olean_exists']}` (`mtime >= .lean`: `{info['olean_mtime_ge_lean']}`), "
                f"`no_sorry={info['no_sorry']}`, `no_custom_axiom={info['no_custom_axiom']}`, `all_cited_decls_found={info['all_cited_found']}`."
            )
        lines.append("")

    report_md = "\n".join(lines)
    extract = {
        "study": "d415_active_questioning_curiosity",
        "provenance": prov,
        "confirmatory_status": {
            "AQ1_Curiosity_Minus_Blind_HighPenalty": "VALID_REJECT_HOLM_M4",
            "AQ2_Curiosity_Minus_Random_MatchedCost": "VALID_REJECT_HOLM_M4",
            "AQ3_Spinor_Minus_Quotient_PolarityViability": "VALID_REJECT_HOLM_M4",
            "AQ4_ActVsProbe_PhaseBoundary_Interaction": "WITHDRAWN_INVALID_NULL_C1",
        },
        "primary_tests": prim,
        "secondary_tests": sec,
        "dedup_secondary_by_q": dedup_by,
        "replay_export": rm,
        "gradcheck_summary": [
            {
                "arm": g["arm"],
                "checkpoint": g["checkpoint"],
                "regime": g["regime"],
                "all_passed": g["all_passed"],
                "U_cos": g["blocks"]["U_tan"]["cosine"],
                "U_rel": g["blocks"]["U_tan"]["rel_err"],
                "R_cos": g["blocks"]["R_tan"]["cosine"],
                "R_rel": g["blocks"]["R_tan"]["rel_err"],
            }
            for g in res["gradchecks"]
        ],
    }
    return report_md, extract


def run_generate(out_report: Path, out_extract: Path, out_log: Path) -> None:
    lock = json.load(open(LOCK_PATH))
    dev = json.load(open(DEV_PATH))
    res = json.load(open(RES_PATH))
    diag = json.load(open(DIAG_PATH)) if DIAG_PATH.exists() else None
    prov = verify_provenance(lock, dev, res)
    report_md, extract = build_report(lock, dev, res, prov, diag)

    out_report.write_text(report_md, encoding="utf-8")
    out_extract.write_text(json.dumps(extract, indent=2), encoding="utf-8")
    log_lines = [
        f"PROVENANCE PASS: sys.flags.optimize={sys.flags.optimize}",
        f"floats_finite={prov['total_floats_scanned']}, total_bodies={prov['total_bodies']}, caps={prov['total_caps']}, max_eval_res={prov['max_eval_res']:.3e}",
        f"polish_violations={prov['total_polish_violations']}/{prov['total_polish_checks']}",
        f"lean_horizon_errors={prov['total_lean_errors']}/{prov['total_lean_certified']}",
        f"gradchecks={prov['gradcheck_passed']}/{prov['gradcheck_total']} (stat_zero_rows={prov['gradcheck_stationary_zero_rows']})",
        f"report_script_modified_posthoc={prov['report_script_modified_posthoc']}",
        f"replay_frames={prov['replay_check']['n_frames']}, schema_valid={prov['replay_check']['schema_valid']}",
        f"report_sha256={sha256_file(out_report)}",
    ]
    out_log.write_text("\n".join(log_lines) + "\n", encoding="utf-8")
    print("\n".join(log_lines))


def verify_determinism() -> None:
    with tempfile.TemporaryDirectory() as td:
        td_p = Path(td)
        r0, e0, l0 = td_p / "R0.md", td_p / "E0.json", td_p / "L0.log"
        r1, e1, l1 = td_p / "R1.md", td_p / "E1.json", td_p / "L1.log"
        subprocess.run(
            [sys.executable, str(Path(__file__).resolve()), "--out-report", str(r0), "--out-extract", str(e0), "--out-log", str(l0)],
            check=True,
        )
        subprocess.run(
            [sys.executable, "-O", str(Path(__file__).resolve()), "--out-report", str(r1), "--out-extract", str(e1), "--out-log", str(l1)],
            check=True,
        )
        b0, b1 = r0.read_bytes(), r1.read_bytes()
        _require(b0 == b1, "REPORT.md bytes differ between python3 and python3 -O!")
        _require(e0.read_bytes() == e1.read_bytes(), "audit_extract.json bytes differ between python3 and python3 -O!")
        print(f"REPORT DETERMINISM PASS: byte-exact match python3 vs python3 -O ({len(b0)} bytes, sha256={hashlib.sha256(b0).hexdigest()[:16]}...)")


def main() -> None:
    ap = argparse.ArgumentParser(description="d415 Programmatic Report & Provenance Auditor")
    ap.add_argument("--verify-determinism", action="store_true", help="Verify byte-exact python3 vs python3 -O report output")
    ap.add_argument("--out-report", type=Path, default=REPORT_PATH)
    ap.add_argument("--out-extract", type=Path, default=EXTRACT_PATH)
    ap.add_argument("--out-log", type=Path, default=PROV_LOG_PATH)
    args = ap.parse_args()

    if args.verify_determinism:
        verify_determinism()
    else:
        run_generate(args.out_report, args.out_extract, args.out_log)


if __name__ == "__main__":
    main()
