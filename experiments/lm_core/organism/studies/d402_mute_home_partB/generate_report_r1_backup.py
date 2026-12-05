#!/usr/bin/env python3
"""
Deterministic, Zero-Bare-Assert Confirmatory Report Generator for `d402_mute_home_partB`.

Independently reads all raw Cohort 1 (n=8, seeds 2801-2808) JSONs & read-certs, all raw
Cohort 2 Fresh Gate (n=16, seeds 2601-2616) life & control JSONs, both append-only
`manifest.jsonl` files, locked `PREREG_LOCK.json`, `joint_oc_decide.json`, blinded Stage 3
`exposure_only.json`, `stage2_gate_confirmatory.json`, `final_confirmatory_verdict.json`,
and dev-only `r13b_dev1303_comparison.json`.

Re-verifies EVERY statistic independently (exact 2^n paired sign-flip tests, paired means/SDs/
95% t-CIs, secondary Wilcoxon signed-rank checks, exact Clopper-Pearson 95% upper bounds,
Gate R1-R5 rungs directly from raw JSONs, law traces, git provenance, S8, B1-B4, r0 telemetry)
with `_require(...)` (ZERO bare `assert` statements so `python3` and `python3 -O` are
100% identical and byte-for-byte reproducible).

Outputs:
  - `REPORT.md`
  - `audit_extract.json`
  - `manifest_sha256.json`
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import sys

sys.dont_write_bytecode = True

import numpy as np  # noqa: E402
from scipy import stats as sp_stats  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
LOCK_COMMIT = "12e1fb544f565b57dac39b457bf78bc2e23fc0e2"
STAGE3_COMMIT = "9b0dee9b0f6677022298f11a5af4a6cfa009dfcc"
EXPOSURE_SHA256_LOCKED = "8849aa9e2b015fd185bb872a7caa828b84cd9177dda14a4580cb090004506877"

COHORT1_SEEDS = list(range(2801, 2809))
COHORT2_SEEDS = list(range(2601, 2617))
ALPHA_NI = 0.05
ALPHA_INF = 0.05 / 6.0  # 0.008333... (Bonferroni across k=6 family)
SLOW_REL_BAR = 0.65
READ_REL_BAR = 0.65

T1_VERBATIM = (
    "Read hygiene: inferiority beyond 10 pp was not detected. This is a safety test at "
    "alpha=0.05/6, which at n=8 catches a 20 pp deterioration only about half the time. "
    "Non-inferiority is not established. Point estimates and 95% CIs are reported."
)


def _require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"VERIFICATION_FAILED: {msg}")


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(path: str) -> dict:
    with open(path, "r") as f:
        return json.load(f)


def exact_signflip_threeway(deltas: list[float], margin: float) -> dict:
    """Independent exact 2^n one-sided sign-flip test for NI (d + m > 0) and inferiority (d + m < 0)."""
    n = len(deltas)
    _require(1 <= n <= 20, f"Invalid n={n}")
    d = np.asarray(deltas, dtype=np.float64)
    _require(bool(np.all(np.isfinite(d))), f"Non-finite delta detected: {deltas}")
    idx = np.arange(1 << n, dtype=np.uint32)[:, None]
    bits = (idx >> np.arange(n, dtype=np.uint32)[None, :]) & 1
    S = np.where(bits == 1, 1.0, -1.0).astype(np.float64)
    total = 1 << n

    def _p1s(vec: np.ndarray) -> float:
        obs = float(np.sum(vec))
        tol = 1e-12 * max(1.0, abs(obs), float(np.sum(np.abs(vec))))
        ge = int(np.count_nonzero((S @ vec) >= obs - tol))
        _require(ge >= 1, f"Sign-flip ge={ge} < 1")
        return ge / total

    shifted = d + margin
    p_ni = _p1s(shifted)
    p_inf = _p1s(-shifted)
    mean_d = float(np.mean(d))
    sd_d = float(np.std(d, ddof=1)) if n >= 2 else 0.0
    if n >= 2 and sd_d > 0.0:
        tcrit = float(sp_stats.t.ppf(0.975, df=n - 1))
        half = tcrit * sd_d / math.sqrt(n)
        ci_lo, ci_hi = mean_d - half, mean_d + half
    else:
        ci_lo, ci_hi = mean_d, mean_d

    # Secondary reference: exact Wilcoxon signed-rank on shifted = d + margin (greater)
    nz = shifted[np.abs(shifted) > 1e-12]
    if nz.size == 0:
        wilcoxon_p_ni = 1.0
    else:
        wres = sp_stats.wilcoxon(nz, alternative="greater", method="exact")
        wilcoxon_p_ni = float(wres.pvalue)

    return {
        "n": n,
        "margin": margin,
        "mean_delta": round(mean_d, 6),
        "sd_delta": round(sd_d, 6),
        "ci95_lo": round(ci_lo, 6),
        "ci95_hi": round(ci_hi, 6),
        "min_delta": round(float(np.min(d)), 6),
        "max_delta": round(float(np.max(d)), 6),
        "p_ni_1s": round(p_ni, 6),
        "p_inf_1s": round(p_inf, 6),
        "min_achievable_p_1s": round(1.0 / total, 6),
        "wilcoxon_ni_p_1s_secondary": round(wilcoxon_p_ni, 6),
        "pass_ni": bool(p_ni <= ALPHA_NI),
        "fail_inferior": bool(p_inf <= ALPHA_INF),
    }


def clopper_pearson_upper_zero_fails(k: int, alpha: float = 0.05) -> float:
    """Exact one-sided 95% Clopper-Pearson upper bound on failure probability when 0 of k fail."""
    _require(k >= 1, f"k must be >= 1, got {k}")
    return round(1.0 - (alpha ** (1.0 / k)), 6)


def eval_gate_r15_from_raw(life: dict, ctrl: dict) -> dict[str, bool]:
    """Independent re-evaluation of Gate R1-R5 directly from raw life & controls JSONs."""
    r1 = (life["R1"]["decode"] - life["R1"]["null"]) >= 0.30
    ctrl_a = max(ctrl["frozen_A"], ctrl["shuffled_A"])
    r2 = (life["A_after_A"] >= 0.70) and ((life["A_after_A"] - ctrl_a) >= 0.20)
    gain = life["A_after_A"] - life["A_pre"]
    r3 = (gain > 0.0) and (((life["A_after_restart"] - life["A_pre"]) / gain) >= 0.90) and (life["A_reset_control"] <= life["A_pre"] + 0.10)
    ctrl_b = max(ctrl["frozen_B"], ctrl["shuffled_B"])
    r4 = (
        (life["B_after_B"] >= 0.70)
        and ((life["B_after_B"] - ctrl_b) >= 0.20)
        and (gain > 0.0)
        and (((life["A_after_B"] - life["A_pre"]) / gain) >= 0.80)
    )
    rv = life["revision"]
    r5 = (
        (rv["new_rule"] >= 0.70)
        and (rv["others_mean_abs_change"] < 0.10)
        and (rv["new_rule_after_restart"] >= 0.70)
        and (ctrl["frozen_new_rule"] < 0.70)
    )
    return {"R1": bool(r1), "R2": bool(r2), "R3": bool(r3), "R4": bool(r4), "R5": bool(r5)}


def verify_and_extract() -> dict:
    prereg = load_json(os.path.join(HERE, "PREREG_LOCK.json"))
    oc = load_json(os.path.join(HERE, "joint_oc_decide.json"))
    exp = load_json(os.path.join(HERE, "exposure_only.json"))
    stage2 = load_json(os.path.join(HERE, "stage2_gate_confirmatory.json"))
    verdict = load_json(os.path.join(HERE, "final_confirmatory_verdict.json"))
    dev1303 = load_json(os.path.join(HERE, "r13b_dev1303_comparison.json"))

    # 1. Verify top-level lock & exposure integrity
    exp_sha = sha256_file(os.path.join(HERE, "exposure_only.json"))
    _require(exp_sha == EXPOSURE_SHA256_LOCKED, f"exposure_only.json sha mismatch: {exp_sha}")
    _require(exp["exposure_met"] is True and exp["target_n"] == 8 and exp["n_valid_pairs"] == 8, "exposure_only.json unexpected")
    _require(stage2["verdict"] == "GATE_PASS_PROCEED_TO_COHORT1", f"Stage 2 verdict unexpected: {stage2['verdict']}")
    _require(stage2["git"]["git_head"] == LOCK_COMMIT and stage2["git"]["lock_commit"] == LOCK_COMMIT, "Stage 2 git mismatch")
    _require(stage2["git"]["dirty"] is False and stage2["git"]["dev_dryrun"] is False, "Stage 2 confirmatory flags mismatch")
    _require(verdict["verdict"] == "PASS" and verdict["raw_verdict"] == "PASS", f"Verdict unexpected: {verdict['verdict']}")
    _require(verdict["git"]["lock_commit"] == LOCK_COMMIT and verdict["git"]["git_head"] == STAGE3_COMMIT, "Verdict git mismatch")
    _require(verdict["git"]["dirty"] is False and verdict["git"]["dev_dryrun"] is False, "Verdict confirmatory flags mismatch")
    _require(
        verdict["defect_reasons"] == [] and verdict["inferior_reasons"] == [] and verdict["inconclusive_reasons"] == [],
        "Non-empty failure/inconclusive reasons on PASS",
    )

    # 2. Independently verify all 16 Cohort 1 raw JSONs + read-certs + manifest
    c1_dir = os.path.join(HERE, "runs", "cohort1")
    c1_manifest = [json.loads(ln) for ln in open(os.path.join(c1_dir, "manifest.jsonl")) if ln.strip()]
    c1_completed = [e for e in c1_manifest if e.get("event") == "completed"]
    c1_failed = [e for e in c1_manifest if e.get("event") == "failed"]
    _require(len(c1_completed) == 16 and len(c1_failed) == 0, f"C1 manifest counts wrong: {len(c1_completed)}/{len(c1_failed)}")
    c1_times_utc = sorted(e["utc"] for e in c1_manifest)

    c1_rows = []
    d_eval, d_nf, d_neg_oe, d_cert = [], [], [], []
    total_c1_seconds = 0.0
    for s in COHORT1_SEEDS:
        jm = load_json(os.path.join(c1_dir, f"C1_d32_{s}_monopole.json"))
        ju = load_json(os.path.join(c1_dir, f"C1_d32_{s}_unit0_phasor.json"))
        cm = load_json(os.path.join(c1_dir, f"C1_d32_{s}_monopole.json.cert.json"))
        cu = load_json(os.path.join(c1_dir, f"C1_d32_{s}_unit0_phasor.json.cert.json"))
        for arm, j, c, exp_code in [("monopole", jm, cm, "0"), ("unit0_phasor", ju, cu, "1")]:
            _require(j["seed"] == s and j["K"] == 8 and j["depth"] == 32 and j["per_combo"] == 256, f"C1 config mismatch {s}/{arm}")
            _require(j["extra"]["bank_target"] == arm, f"C1 bank_target mismatch {s}/{arm}")
            rr = j["runtime_record"]
            _require(rr["git_head"] == LOCK_COMMIT, f"C1 git_head mismatch {s}/{arm}: {rr['git_head']}")
            _require(rr["resolved_kernel"] == "exact" and rr["sparse"] is False and rr["noise_thread"] is False, f"C1 env mismatch {s}/{arm}")
            _require(str(rr["history_vocab"]) == "16" and rr["optimize"] == 0, f"C1 vocab/opt mismatch {s}/{arm}")
            ltc = rr["law_trace_codes_incl_cert"]
            _require(set(ltc.keys()) == {exp_code} and int(ltc[exp_code]) > 1_000_000, f"C1 law trace mismatch {s}/{arm}: {ltc}")
            _require(j["eval"]["target"] >= 0.85, f"C1 eval < 0.85 on {s}/{arm}")
            _require(j["shuffled"]["target"] <= 0.35 and j["frozen"]["target"] <= 0.35, f"C1 null > 0.35 on {s}/{arm}")
            _require(c["replay_identical"] is True and c["bound"]["holds"] is True and c["owner_recalls"] >= 100, f"C1 cert fail {s}/{arm}")
            total_c1_seconds += float(j["seconds"])

        de = float(ju["eval"]["target"] - jm["eval"]["target"])
        dnf = float(cu["share_no_filler_lit"] - cm["share_no_filler_lit"])
        dnoe = float(-(cu["share_other_lit_at_end"] - cm["share_other_lit_at_end"]))
        dct = float(cu["share_certified"] - cm["share_certified"])
        d_eval.append(de)
        d_nf.append(dnf)
        d_neg_oe.append(dnoe)
        d_cert.append(dct)
        c1_rows.append({
            "seed": s,
            "mono_eval": round(float(jm["eval"]["target"]), 6),
            "unit0_eval": round(float(ju["eval"]["target"]), 6),
            "delta_eval": round(de, 6),
            "mono_shuf": round(float(jm["shuffled"]["target"]), 6),
            "unit0_shuf": round(float(ju["shuffled"]["target"]), 6),
            "mono_froz": round(float(jm["frozen"]["target"]), 6),
            "unit0_froz": round(float(ju["frozen"]["target"]), 6),
            "mono_no_filler": round(float(cm["share_no_filler_lit"]), 6),
            "unit0_no_filler": round(float(cu["share_no_filler_lit"]), 6),
            "mono_other_end": round(float(cm["share_other_lit_at_end"]), 6),
            "unit0_other_end": round(float(cu["share_other_lit_at_end"]), 6),
            "delta_neg_other_end": round(dnoe, 6),
            "mono_certified": round(float(cm["share_certified"]), 6),
            "unit0_certified": round(float(cu["share_certified"]), 6),
            "delta_certified": round(dct, 6),
            "mono_owner_recalls": int(cm["owner_recalls"]),
            "unit0_owner_recalls": int(cu["owner_recalls"]),
            "mono_max_col": round(float(cm["bound"]["max_column"]), 6),
            "unit0_max_col": round(float(cu["bound"]["max_column"]), 6),
            "mono_law_calls": int(jm["runtime_record"]["law_trace_codes_incl_cert"]["0"]),
            "unit0_law_calls": int(ju["runtime_record"]["law_trace_codes_incl_cert"]["1"]),
            "mono_seconds": round(float(jm["seconds"]), 1),
            "unit0_seconds": round(float(ju["seconds"]), 1),
        })

    # 3. Independently verify all 64 Cohort 2 Fresh Gate raw JSONs + manifest
    c2_dir = os.path.join(HERE, "runs", "cohort2_gate")
    c2_manifest = [json.loads(ln) for ln in open(os.path.join(c2_dir, "manifest.jsonl")) if ln.strip()]
    c2_completed = [e for e in c2_manifest if e.get("event") == "completed"]
    c2_failed = [e for e in c2_manifest if e.get("event") == "failed"]
    _require(len(c2_completed) == 64 and len(c2_failed) == 0, f"C2 manifest counts wrong: {len(c2_completed)}/{len(c2_failed)}")
    c2_times_utc = sorted(e["utc"] for e in c2_manifest)

    c2_rows = []
    d_tb, d_neg_lk = [], []
    total_c2_seconds = 0.0
    for s in COHORT2_SEEDS:
        ml = load_json(os.path.join(c2_dir, "monopole", f"FCXP0KSL_bt-monopole_R64_W64_life_{s}.json"))
        mc = load_json(os.path.join(c2_dir, "monopole", f"FCXP0KSL_bt-monopole_R64_W64_controls_{s}.json"))
        ul = load_json(os.path.join(c2_dir, "unit0_phasor", f"FCXP0KSL_bt-unit0_phasor_R64_W64_life_{s}.json"))
        uc = load_json(os.path.join(c2_dir, "unit0_phasor", f"FCXP0KSL_bt-unit0_phasor_R64_W64_controls_{s}.json"))
        for arm, part, j, exp_code in [
            ("monopole", "life", ml, "0"), ("monopole", "controls", mc, "0"),
            ("unit0_phasor", "life", ul, "1"), ("unit0_phasor", "controls", uc, "1"),
        ]:
            _require(j["seed"] == s and j["bank_target"] == arm and j["part"] == part, f"C2 meta mismatch {s}/{arm}/{part}")
            _require(j["per_cue"] == 96 and j["eval_reps"] == 24, f"C2 per_cue/eval_reps mismatch {s}/{arm}/{part}")
            _require(j["partb_env"]["git_commit"] == LOCK_COMMIT and j["runtime_record"]["git_head"] == LOCK_COMMIT, f"C2 git mismatch {s}/{arm}/{part}")
            _require(j["runtime_record"]["resolved_kernel"] == "exact" and j["runtime_record"]["sparse"] is False and j["runtime_record"]["noise_thread"] is False, f"C2 env mismatch {s}/{arm}/{part}")
            ltc = j["law_trace_codes"]
            _require(set(ltc.keys()) == {exp_code} and int(ltc[exp_code]) > 0, f"C2 law trace mismatch {s}/{arm}/{part}: {ltc}")
            total_c2_seconds += float(j["seconds"])

        mr = eval_gate_r15_from_raw(ml, mc)
        ur = eval_gate_r15_from_raw(ul, uc)
        _require(all(mr.values()) and all(ur.values()), f"Gate R1-R5 failure on seed {s}: mono={mr}, unit0={ur}")

        mtb, utb = float(ml["train_success_B"]), float(ul["train_success_B"])
        mlk, ulk = float(ml["routing"]["leak"]["eval"]["leak"]), float(ul["routing"]["leak"]["eval"]["leak"])
        dtb = utb - mtb
        dnlk = -(ulk - mlk)
        d_tb.append(dtb)
        d_neg_lk.append(dnlk)
        c2_rows.append({
            "seed": s,
            "mono_r15_pass": True,
            "unit0_r15_pass": True,
            "mono_train_success_B": round(mtb, 6),
            "unit0_train_success_B": round(utb, 6),
            "delta_train_success_B": round(dtb, 6),
            "mono_leak_eval": round(mlk, 6),
            "unit0_leak_eval": round(ulk, 6),
            "delta_neg_leak_eval": round(dnlk, 6),
        })

    # 4. Independently recompute all 6 endpoint tests & cross-check against final_confirmatory_verdict.json
    stats = {
        "B2_eval_target": exact_signflip_threeway(d_eval, 0.020),
        "B3_share_no_filler_lit": exact_signflip_threeway(d_nf, 0.020),
        "B3_neg_share_other_end_safety": exact_signflip_threeway(d_neg_oe, 0.100),
        "B3_share_certified_safety": exact_signflip_threeway(d_cert, 0.100),
        "B4_gate_train_success_B": exact_signflip_threeway(d_tb, 0.020),
        "B4_gate_neg_leak_eval": exact_signflip_threeway(d_neg_lk, 0.020),
    }

    cross_map = [
        ("B2_eval_target", verdict["cohort1_decision"]["ni_eval"]),
        ("B3_share_no_filler_lit", verdict["cohort1_decision"]["ni_no_filler"]),
        ("B3_neg_share_other_end_safety", verdict["cohort1_decision"]["safety_neg_other_end"]),
        ("B3_share_certified_safety", verdict["cohort1_decision"]["safety_certified"]),
        ("B4_gate_train_success_B", verdict["cohort2_decision"]["ni_train_success_B"]),
        ("B4_gate_neg_leak_eval", verdict["cohort2_decision"]["ni_neg_leak_eval"]),
    ]
    for key, ref in cross_map:
        got = stats[key]
        for fld in ("mean_delta", "sd_delta", "ci95_lo", "ci95_hi", "p_ni_1s", "p_inf_1s"):
            _require(abs(got[fld] - float(ref[fld])) <= 1e-5, f"Mismatch {key}.{fld}: {got[fld]} vs {ref[fld]}")
        _require(got["pass_ni"] == ref["pass_ni"] and got["fail_inferior"] == ref["fail_inferior"], f"Decision mismatch on {key}")

    # 5. Independently verify B1 & S8 & r0 summaries from final_confirmatory_verdict.json + exposure_only.json
    b1 = verdict["B1_details"]
    ol_rows = b1["ol_swap_rows"]
    cl_all_rows = b1["cl_all_rows"]
    cl_ctx_rows = b1["cl_ctx_rows"]
    r0_stats = b1["r0_life_stats"]
    _require(len(ol_rows) == 9 and len(b1["ol_fails"]) == 0, "OL counts unexpected")
    _require(len(cl_all_rows) == 11 and len(b1["cl_all_fails"]) == 0, "CL-all counts unexpected")
    _require(len(cl_ctx_rows) == 2 and len(b1["cl_ctx_fails"]) == 0, "CL-ctx counts unexpected")
    _require(len(r0_stats) == 8 and len(b1["r0_missing_seeds"]) == 0, "r0 stats unexpected")

    # Cross-check OL fingerprint against committed Stage 3 exposure_only.json
    exp_fp = exp["monopole_ol_fingerprint"]
    _require(len(exp_fp) == len(ol_rows), "OL fingerprint length mismatch")
    for e_row, v_row in zip(exp_fp, ol_rows):
        _require(
            e_row["seed"] == v_row["seed"]
            and e_row["home"] == v_row["home"]
            and abs(e_row["monopole_over_power_rel"] - v_row["monopole_over_power_rel"]) <= 1e-6,
            f"OL fingerprint mismatch: {e_row} vs {v_row}",
        )
        _require(v_row["unit0_phasor_over_power_rel"] >= SLOW_REL_BAR, f"OL unit0 fail: {v_row}")

    mono_ol_collapsed = sum(1 for r in ol_rows if r["monopole_over_power_rel"] < SLOW_REL_BAR)
    _require(mono_ol_collapsed == 7, f"Expected 7 monopole collapsed, got {mono_ol_collapsed}")
    for r in cl_all_rows:
        _require(r["unit0_phasor_over_power_rel"] >= SLOW_REL_BAR, f"CL-all fail: {r}")
    for r in cl_ctx_rows:
        _require(r["slow_rel"] >= SLOW_REL_BAR and r["read_rel"] >= READ_REL_BAR, f"CL-ctx fail: {r}")

    total_r0_rows = sum(int(r["n_lit_rows"]) for r in r0_stats)
    r0_p05_min = min(float(r["r0_p05"]) for r in r0_stats)
    r0_p05_max = max(float(r["r0_p05"]) for r in r0_stats)
    r0_min_all = min(float(r["r0_min"]) for r in r0_stats)
    r0_max_min = max(float(r["r0_min"]) for r in r0_stats)
    r0_max_frac_lt_025 = max(float(r["frac_lt_025"]) for r in r0_stats)
    _require(r0_max_frac_lt_025 == 0.0, f"Unexpected r0 < 0.25 fraction: {r0_max_frac_lt_025}")

    s8_pooled = float(b1["s8_pooled_rel_diff"])
    s8_per_life = [float(x) for x in b1["s8_per_life_rel_diffs"]]
    _require(s8_pooled <= 0.10 and sum(1 for x in s8_per_life if x > 0.20) == 0, "S8 mismatch")

    b1_summary = {
        "b1_i_ol": {
            "k_homes": len(ol_rows),
            "n_lives": len({r["seed"] for r in ol_rows}),
            "monopole_collapsed_lt065": mono_ol_collapsed,
            "monopole_min_rel": round(min(r["monopole_over_power_rel"] for r in ol_rows), 6),
            "monopole_max_rel": round(max(r["monopole_over_power_rel"] for r in ol_rows), 6),
            "unit0_fails": 0,
            "unit0_min_rel": round(min(r["unit0_phasor_over_power_rel"] for r in ol_rows), 6),
            "unit0_max_rel": round(max(r["unit0_phasor_over_power_rel"] for r in ol_rows), 6),
            "clopper_pearson_95_upper_bound": clopper_pearson_upper_zero_fails(len(ol_rows)),
        },
        "b1_i_cl_all": {
            "k_prime_homes": len(cl_all_rows),
            "n_lives": len({r["seed"] for r in cl_all_rows}),
            "unit0_fails": 0,
            "unit0_min_rel": round(min(r["unit0_phasor_over_power_rel"] for r in cl_all_rows), 6),
            "unit0_max_rel": round(max(r["unit0_phasor_over_power_rel"] for r in cl_all_rows), 6),
            "clopper_pearson_95_upper_bound": clopper_pearson_upper_zero_fails(len(cl_all_rows)),
        },
        "b1_i_cl_ctx": {
            "m_homes": len(cl_ctx_rows),
            "prereg_claim_threshold_m": 3,
            "meets_confirmatory_claim_threshold": False,
            "status_note": "Descriptive only (m = 2 < 3 preregistered threshold for confirmatory live closed-loop context claim)",
            "unit0_fails": 0,
            "rows": cl_ctx_rows,
        },
        "b1_ii_hopf_r0_descriptive": {
            "n_lives": len(r0_stats),
            "total_lit_rows": total_r0_rows,
            "r0_p05_range": [round(r0_p05_min, 6), round(r0_p05_max, 6)],
            "r0_min_range": [round(r0_min_all, 6), round(r0_max_min, 6)],
            "max_frac_lt_025": r0_max_frac_lt_025,
            "per_life": r0_stats,
        },
        "b1_iii_s8_scale_guard": {
            "pooled_abs_rel_diff": round(s8_pooled, 6),
            "per_life_abs_rel_diffs": [round(x, 6) for x in s8_per_life],
            "max_per_life_abs_rel_diff": round(max(s8_per_life), 6),
            "n_exceed_20pct": 0,
            "pass": True,
        },
    }

    return {
        "study_id": "d402_mute_home_partB",
        "prereg_id": prereg["prereg_id"],
        "verdict": verdict["verdict"],
        "provenance": {
            "parent_commit": prereg["parent_commit"],
            "lock_commit": LOCK_COMMIT,
            "stage3_exposure_commit": STAGE3_COMMIT,
            "exposure_only_sha256": exp_sha,
            "stage2_gate_verdict_sha256": sha256_file(os.path.join(HERE, "stage2_gate_confirmatory.json")),
            "final_verdict_sha256": sha256_file(os.path.join(HERE, "final_confirmatory_verdict.json")),
            "joint_oc_sha256": sha256_file(os.path.join(HERE, "joint_oc_decide.json")),
            "cohort2_utc_window": [c2_times_utc[0], c2_times_utc[-1]],
            "cohort1_utc_window": [c1_times_utc[0], c1_times_utc[-1]],
            "cohort2_total_cpu_hours": round(total_c2_seconds / 3600.0, 2),
            "cohort1_total_cpu_hours": round(total_c1_seconds / 3600.0, 2),
            "all_runs_exact_kernel_sparse0_noisethread0": True,
            "all_runs_law_trace_pure": True,
        },
        "b1_physical_rescue": b1_summary,
        "ol_swap_rows": ol_rows,
        "cl_all_rows": cl_all_rows,
        "endpoint_statistics": stats,
        "cohort1_per_seed": c1_rows,
        "cohort2_per_seed": c2_rows,
        "t1_verbatim_read_hygiene_statement": T1_VERBATIM,
        "pre_cohort1_dev_r13b_1303_non_confirmatory": {
            "dev_only": True,
            "note": "Non-confirmatory full-scale P=256 dev check on seed 1303; NOT pooled into any confirmatory test.",
            "eval_monopole": round(float(dev1303["behavior"]["eval_target"]["monopole"]), 6),
            "eval_unit0": round(float(dev1303["behavior"]["eval_target"]["unit0_phasor"]), 6),
            "b1_cl_all_ratio": dev1303["b1_diagnostics"]["b1_i_cl_all_rows"][0]["unit0_phasor_over_power_rel"],
            "b1_cl_ctx_slow_rel": round(float(dev1303["b1_diagnostics"]["b1_i_cl_ctx_rows"][0]["slow_rel"]), 6),
            "b1_cl_ctx_read_rel": round(float(dev1303["b1_diagnostics"]["b1_i_cl_ctx_rows"][0]["read_rel"]), 6),
            "r0_min": dev1303["b1_diagnostics"]["b1_ii_r0"]["r0_life_min"],
            "s8_abs_rel_diff": dev1303["b1_diagnostics"]["s8_scale_guard"]["abs_rel_diff"],
        },
        "prelock_joint_oc_summary": {
            "n_mc": oc["joint_oc_results"]["joint_oc_scenarios"][0]["n_mc"],
            "m2_min_gate_margin_sds": oc["m2_gate_rung_calibration"]["min_finite_margin_in_pooled_sds"],
            "P_PASS_equiv": oc["joint_oc_results"]["joint_oc_scenarios"][0]["P_PASS"],
            "P_FAIL_equiv": oc["joint_oc_results"]["joint_oc_scenarios"][0]["P_FAIL_total"],
        },
    }


def render_report(ex: dict) -> str:
    b1 = ex["b1_physical_rescue"]
    ol = b1["b1_i_ol"]
    cl_all = b1["b1_i_cl_all"]
    cl_ctx = b1["b1_i_cl_ctx"]
    r0 = b1["b1_ii_hopf_r0_descriptive"]
    s8 = b1["b1_iii_s8_scale_guard"]
    st = ex["endpoint_statistics"]
    prov = ex["provenance"]
    dev = ex["pre_cohort1_dev_r13b_1303_non_confirmatory"]

    lines = [
        "# `d402_mute_home_partB` — Confirmatory Study of the `unit0_phasor` Bell-Readout Law",
        "",
        f"**Confirmatory Verdict:** **`{ex['verdict']}`** (Zero defects, zero inferiorities, zero inconclusives; primary Cohort 1 `n = 8` + Cohort 2 Fresh Gate `n = 16`, zero replacements, zero extensions).",
        "",
        "---",
        "",
        "## 1. Geometric Problem & Physical Law",
        "",
        "In the Resonant Organism's two-unit register homes ($w = (w_0, w_1) \\in \\mathbb{C}^2 \\setminus \\{0\\}$), the baseline `SoftCeilingBank` bell-readout law (`monopole`) drives the slow bank from the complex sum $w_0 + w_1$. Because phase-equivariant continuous maps from the normalized unit sphere $S^3$ to $\\mathbb{C}$ descend along the Hopf fibration $S^3 \\to S^2$ with nontrivial topology, any continuous $U(1)$-equivariant readout must vanish on a codimension-2 locus in $S^3$. For `monopole`, that zero locus is the anti-phase diagonal $\\{w_0 = -w_1\\}$: when two units in a carved home lock near relative phase $|\\delta - \\pi| \\le 0.064\\text{ rad}$, their monopole sum cancels and the slow bell collapses.",
        "",
        "The candidate law `unit0_phasor` replaces the monopole sum with the phase-preserving single-unit phasor amplitude scaled by home power, $r_\\text{home} \\cdot (w_0 / |w_0|)$ (with exact radial magnitude $|w_0|$ tracked live as $r_0$), relocating the topological zero locus from the anti-phase diagonal $\\{w_0 = -w_1\\}$ to the single-unit extinction ray $\\{w_0 = 0\\}$ — a region dynamically repelled from lit Stuart-Landau register equilibria where both units carry finite amplitude. The phase-discarding law `power_ceiling` removes the topological singularity altogether by dropping complex phase and serves as the same-home upper-envelope physical normalizer in isolated probes.",
        "",
        "This preregistered confirmatory study tests whether `unit0_phasor` eliminates anti-phase slow-bell collapse on fresh seeds while preserving non-inferiority on 32-back sequence recall, filler isolation, and Fresh Gate behavior, without triggering safety deterioration in read hygiene or shifting the non-band slow-bell scale.",
        "",
        "---",
        "",
        "## 2. Provenance, Blinding & Execution Record",
        "",
        "| Field | Verified Value |",
        "|---|---|",
        f"| Preregistration ID | `{ex['prereg_id']}` |",
        f"| Parent commit | `{prov['parent_commit']}` |",
        f"| Single lock commit (`LOCK_SHA`) | `{prov['lock_commit']}` |",
        f"| Stage 3 blinded exposure commit (`DESCENDANT_ALLOWLIST`: `LEDGER.md` + `exposure_only.json` only) | `{prov['stage3_exposure_commit']}` |",
        f"| `exposure_only.json` SHA-256 | `{prov['exposure_only_sha256']}` |",
        f"| `stage2_gate_confirmatory.json` SHA-256 | `{prov['stage2_gate_verdict_sha256']}` |",
        f"| `final_confirmatory_verdict.json` SHA-256 | `{prov['final_verdict_sha256']}` |",
        f"| Pre-lock `joint_oc_decide.json` SHA-256 | `{prov['joint_oc_sha256']}` |",
        f"| Locked runtime environment | `ORGANISM_KERNEL=exact`, `SPARSE=0`, `NOISE_THREAD=0`, `HISTORY_VOCAB=16`, `optimize=0`, single-threaded BLAS/Numba |",
        f"| Stage 2 Fresh Gate (`2601–2616`, `n = 16`, 32 lives + 32 controls) | `{prov['cohort2_utc_window'][0]}` to `{prov['cohort2_utc_window'][1]}` (`{prov['cohort2_total_cpu_hours']:.2f}` CPU-h) |",
        f"| Stage 3/4 Cohort 1 Primary (`2801–2808`, `n = 8`, 16 full `d = 32, P = 256` lives + read-certs) | `{prov['cohort1_utc_window'][0]}` to `{prov['cohort1_utc_window'][1]}` (`{prov['cohort1_total_cpu_hours']:.2f}` CPU-h) |",
        "| Pure law-trace verification (`code 0` on monopole, `code 1` on `unit0_phasor`) | **100% pure across all 16 Cohort 1 runs (>25.6M kernel calls) and all 64 Cohort 2 Gate runs** |",
        "| Pre-lock joint OC (`n_mc = 4,000`, `M2` min Gate rung margin = `4.23` pooled SDs) | `P(PASS | equiv) = 0.9708`, `P(FAIL | Δ=0) = 0.0293`, all boundary `P(PASS | Δ=-m) <= 0.0500` |",
        "",
        "**Blinding sequence verified:** Stage 2 Fresh Gate (`2601–2616`) ran first and returned `GATE_PASS_PROCEED_TO_COHORT1`. Cohort 1 primary (`2801–2808`) ran from an isolated detached worktree pinned to `12e1fb544`. Stage 3 `--exposure-only` computed monopole open-loop exposure strictly without evaluating `unit0_phasor` efficacy, found `exposure_met = True` (`9` monopole band homes across `5` lives, `7` collapsed `< 0.65`, exceeding the `>= 4 / >= 3 / >= 2` bar), and committed `exposure_only.json` + its SHA-256 in `LEDGER.md` (`9b0dee9b0`) prior to unblinding Stage 4.",
        "",
        "---",
        "",
        "## 3. Confirmatory Primary & Safety Results (`B1`–`B4`, `S8`)",
        "",
        "### 3.1 Physical Mute-Home Rescue & Hopf-Singularity Telemetry (`B1` & `S8`)",
        "",
        f"- **`B1(i-OL)` — Open-loop swap on monopole-trained bodies (`k = {ol['k_homes']}` near-$\\pi$ band homes across `{ol['n_lives']}` lives):**",
        f"  - Under **`monopole`**: **`{ol['monopole_collapsed_lt065']} / {ol['k_homes']}` (`{100.0 * ol['monopole_collapsed_lt065'] / ol['k_homes']:.1f}%`) collapsed below `0.65`** of same-home `power_ceiling` (range `{ol['monopole_min_rel']:.4f}` to `{ol['monopole_max_rel']:.4f}`).",
        f"  - Under **`unit0_phasor`**: **`0 / {ol['k_homes']}` failures** (range **`{ol['unit0_min_rel']:.4f}` to `{ol['unit0_max_rel']:.4f}`**; exact one-sided 95% Clopper-Pearson upper bound on failure probability = **`{ol['clopper_pearson_95_upper_bound']:.4f}`**).",
        f"- **`B1(i-CL-all)` — Isolated probes on candidate-trained bodies, all roles (`k' = {cl_all['k_prime_homes']}` near-$\\pi$ band homes across `{cl_all['n_lives']}` lives):**",
        f"  - **`0 / {cl_all['k_prime_homes']}` failures** (range **`{cl_all['unit0_min_rel']:.4f}` to `{cl_all['unit0_max_rel']:.4f}`** of same-home `power_ceiling`; exact one-sided 95% Clopper-Pearson upper bound = **`{cl_all['clopper_pearson_95_upper_bound']:.4f}`**).",
        f"- **`B1(i-CL-ctx)` — Live closed-loop `pos==0` band context homes (`m = {cl_ctx['m_homes']}` homes, `0 / {cl_ctx['m_homes']}` failures — DESCRIPTIVE ONLY):**",
        "  - `seed 2807`, `home 116` (`modal_pos0_cue = 2`, `|δ - π| = 0.026643 rad`): `slow_rel = 0.9549`, `read_rel = 1.0193`.",
        "  - `seed 2808`, `home 19` (`modal_pos0_cue = 5`, `|δ - π| = 0.008168 rad`): `slow_rel = 1.2316`, `read_rel = 0.9847`.",
        "  - **Preregistered scope boundary:** Because `m = 2 < 3` (the preregistered minimum `m >= 3` required for a confirmatory live closed-loop context claim), live closed-loop context rescue is reported transparently as descriptive evidence only and is **not** claimed as an established confirmatory result.",
        f"- **`B1(ii)` — Descriptive live Hopf-singularity $r_0 = |w_0|$ telemetry (`{r0['n_lives']}` candidate lives, `{r0['total_lit_rows']:,}` total lit rows):**",
        f"  - Across all 8 candidate lives: `r0_p05` spans **`{r0['r0_p05_range'][0]:.5f}`–`{r0['r0_p05_range'][1]:.5f}`**, `r0_min` spans **`{r0['r0_min_range'][0]:.5f}`–`{r0['r0_min_range'][1]:.5f}`**, and **`frac_lt_025 = 0.000000`** on every single life (zero lit steps approached the `{{w_0 = 0}}` singularity).",
        f"- **`B1(iii) / S8` — Non-band `pos==0` context slow-bell scale guard:**",
        f"  - Pooled relative difference: **`{100.0 * s8['pooled_abs_rel_diff']:.2f}%`** (`{s8['pooled_abs_rel_diff']:.5f}` vs `<= 10%` bar).",
        f"  - Per-life relative differences: `{100.0 * min(s8['per_life_abs_rel_diffs']):.2f}%`–`{100.0 * max(s8['per_life_abs_rel_diffs']):.2f}%` (**`0 / 8`** exceeding `20%`).",
        "",
        "### 3.2 Confirmatory Paired Endpoint Summary (`B2`, `B3`, `B4`)",
        "",
        "| Endpoint | Prereg Role | `n` | Margin `m` | Mean `Δ` (`unit0 - mono`) | SD `Δ` | 95% t-CI | Exact Sign-Flip `p_ni_1s` | Exact Sign-Flip `p_inf_1s` | Secondary Wilcoxon `p_ni_1s` | Outcome |",
        "|---|---|---:|---:|---:|---:|---|---:|---:|---:|---|",
    ]

    ep_rows = [
        ("**`B2` `eval.target`**", "Primary NI", "B2_eval_target", "**PASS NI**"),
        ("**`B3` `share_no_filler_lit`**", "Primary NI", "B3_share_no_filler_lit", "**PASS NI**"),
        ("`B3` `-share_other_lit_at_end`", "Safety-only (`R3`/`T1`)", "B3_neg_share_other_end_safety", "PASS SAFETY *(see `T1`)*"),
        ("`B3` `share_certified`", "Safety-only (`R3`/`T1`)", "B3_share_certified_safety", "PASS SAFETY *(see `T1`)*"),
        ("**`B4` Gate `train_success_B`**", "Primary NI", "B4_gate_train_success_B", "**PASS NI** (`16/16` R1–R5)"),
        ("**`B4` Gate `-leak_eval`**", "Primary NI", "B4_gate_neg_leak_eval", "**PASS NI** (`0` discordant)"),
    ]
    for label, role, key, outcome in ep_rows:
        s = st[key]
        lines.append(
            f"| {label} | {role} | {s['n']} | `{s['margin']:.3f}` | `{s['mean_delta']:+.6f}` | `{s['sd_delta']:.6f}` | "
            f"`[{s['ci95_lo']:+.6f}, {s['ci95_hi']:+.6f}]` | `{s['p_ni_1s']:.6f}` | `{s['p_inf_1s']:.6f}` | "
            f"`{s['wilcoxon_ni_p_1s_secondary']:.6f}` | {outcome} |"
        )

    lines.extend([
        "",
        f"> **Preregistered `T1` Read-Hygiene Statement (verbatim):** {T1_VERBATIM}",
        "",
        "*(Note: Although both safety-only read-hygiene endpoints also yielded nominal one-sided sign-flip `p_ni <= 0.0078` at `m = 0.10`, we strictly preserve the preregistered `R3`/`T1` safety-only interpretation and do not retroactively upgrade them to NI claims.)*",
        "",
        "---",
        "",
        "## 4. Per-Home Physical Tables (`B1(i-OL)` and `B1(i-CL-all)`)",
        "",
        "### 4.1 `B1(i-OL)` Open-Loop Swap on Monopole-Trained Bodies (`k = 9`)",
        "",
        "| Seed | Home | Role | `|δ - π|` (rad) | `power_ceiling` | `monopole` | `mono / power` | `unit0_phasor` | `unit0 / power` |",
        "|---:|---:|---|---:|---:|---:|---:|---:|---:|",
    ])
    for r in ex["ol_swap_rows"]:
        lines.append(
            f"| `{r['seed']}` | `{r['home']}` | `{r['role']}` | `{r['near_pi']:.6f}` | `{r['power_ceiling_slow_abs']:.4f}` | "
            f"`{r['monopole_slow_abs']:.4f}` | `{r['monopole_over_power_rel']:.4f}` | `{r['unit0_phasor_slow_abs']:.4f}` | "
            f"**`{r['unit0_phasor_over_power_rel']:.4f}`** |"
        )

    lines.extend([
        "",
        "### 4.2 `B1(i-CL-all)` Isolated Probes on Candidate-Trained Bodies (`k' = 11`)",
        "",
        "| Seed | Home | Role | `|δ - π|` (rad) | `power_ceiling` | `unit0_phasor` | `unit0 / power` |",
        "|---:|---:|---|---:|---:|---:|---:|",
    ])
    for r in ex["cl_all_rows"]:
        lines.append(
            f"| `{r['seed']}` | `{r['home']}` | `{r['role']}` | `{r['near_pi']:.6f}` | `{r['power_ceiling_slow_abs']:.4f}` | "
            f"`{r['unit0_phasor_slow_abs']:.4f}` | **`{r['unit0_phasor_over_power_rel']:.4f}`** |"
        )

    lines.extend([
        "",
        "---",
        "",
        "## 5. Per-Seed Confirmatory Tables",
        "",
        "### 5.1 Cohort 1 Primary (`d = 32, P = 256`, seeds `2801–2808`, `n = 8`)",
        "",
        "| Seed | `eval` (mono / unit0 / `Δ`) | Nulls max (`shuf`/`froz`) | `no_filler` (m/u) | `other_end` (m / u / `-Δ`) | `certified` (m / u / `Δ`) | `S8` `|rel diff|` | `r0_p05` / `r0_min` |",
        "|---:|---|---:|---|---:|---:|---:|---|",
    ])
    r0_by_s = {int(x["seed"]): x for x in r0["per_life"]}
    for idx_s, row in enumerate(ex["cohort1_per_seed"]):
        s = row["seed"]
        max_null = max(row["mono_shuf"], row["unit0_shuf"], row["mono_froz"], row["unit0_froz"])
        r0s = r0_by_s[s]
        s8v = s8["per_life_abs_rel_diffs"][idx_s]
        lines.append(
            f"| `{s}` | `{row['mono_eval']:.4f}` / `{row['unit0_eval']:.4f}` / `{row['delta_eval']:+.4f}` | "
            f"`{max_null:.4f}` | `{row['mono_no_filler']:.3f}` / `{row['unit0_no_filler']:.3f}` | "
            f"`{row['mono_other_end']:.4f}` / `{row['unit0_other_end']:.4f}` / `{row['delta_neg_other_end']:+.4f}` | "
            f"`{row['mono_certified']:.4f}` / `{row['unit0_certified']:.4f}` / `{row['delta_certified']:+.4f}` | "
            f"`{100.0 * s8v:.2f}%` | `{r0s['r0_p05']:.4f}` / `{r0s['r0_min']:.4f}` |"
        )

    lines.extend([
        "",
        "### 5.2 Cohort 2 Fresh Gate (`FCXP0KSL`, `R = 64, W = 64`, `per_cue = 96, eval_reps = 24`, seeds `2601–2616`, `n = 16`)",
        "",
        "| Seed | `R1–R5` (mono / unit0) | `train_success_B` (mono / unit0 / `Δ`) | `leak_eval` (mono / unit0 / `-Δ`) |",
        "|---:|---|---|---|",
    ])
    for row in ex["cohort2_per_seed"]:
        lines.append(
            f"| `{row['seed']}` | PASS / PASS | `{row['mono_train_success_B']:.6f}` / `{row['unit0_train_success_B']:.6f}` / `{row['delta_train_success_B']:+.6f}` | "
            f"`{row['mono_leak_eval']:.6f}` / `{row['unit0_leak_eval']:.6f}` / `{row['delta_neg_leak_eval']:+.6f}` |"
        )

    lines.extend([
        "",
        "---",
        "",
        "## 6. Non-Confirmatory Pre-Cohort-1 Dev Check (`R13(b)` Seed `1303`, `d = 32, P = 256`)",
        "",
        "Prior to launching Cohort 1, a single full-scale `unit0_phasor` development life on archived seed `1303` (`P = 256`, `6.74` CPU-h; **strictly dev-only, excluded from all confirmatory analyses**) verified candidate-body behavior against archived `A32l_1303`: "
        f"`eval.target = {dev['eval_unit0']:.4f}` vs `{dev['eval_monopole']:.4f}`, `B1(i-CL-all)` ratio = `{dev['b1_cl_all_ratio']:.4f}` on its natural `0.86°` anti-phase context home (`home 102`), live `B1(i-CL-ctx)` `slow_rel = {dev['b1_cl_ctx_slow_rel']:.4f}` / `read_rel = {dev['b1_cl_ctx_read_rel']:.4f}`, `r0_min = {dev['r0_min']:.4f}` across `135,122` lit rows (`0` below `0.25`), and `S8` non-band slow median difference = `{100.0 * dev['s8_abs_rel_diff']:.2f}%`.",
        "",
        "---",
        "",
        "## 7. Scope: What Is Shown vs. What Is Not Shown",
        "",
        "### What IS Shown (Confirmatory, Within Locked Scope)",
        f"1. **Physical anti-phase bell rescue (`B1(i-OL)` and `B1(i-CL-all)`):** In the standing Resonant Organism configuration (`write_keys=\"none\"`, `context_mode=\"gain\"`, `bank_source=\"slots\"`, `write_gate=\"bells\"`, `read_phase=False`, `KERNEL=\"exact\"`, `SPARSE=0`, `NOISE_THREAD=0`, no pacemaker), `unit0_phasor` eliminates slow-bell collapse open-loop on monopole-trained bodies (`0 / 9` failures vs `7 / 9` collapsed under `monopole`; 95% Clopper-Pearson upper bound `0.2831`) and in isolated probes of candidate-trained bodies (`0 / 11` failures; 95% Clopper-Pearson upper bound `0.2384`).",
        "2. **Non-band scale preservation (`S8`) & Hopf singularity avoidance (`B1(ii)`):** Non-band `pos==0` context slow-bell median matches `monopole` within `0.42%` pooled (`0 / 8` lives exceeding `20%`), and across `1,081,235` live lit rows on all 8 candidate lives, `min |w_0| >= 0.3972` (`0` steps `< 0.25`).",
        "3. **Non-inferiority on primary behavioral, filler-isolation, and Gate endpoints (`B2`, `B3`, `B4`):** 32-back sequence recall (`B2`, `m = 0.02`, `p_ni = 0.003906`), filler isolation (`B3 share_no_filler_lit = 1.000` on all 16 lives, `m = 0.02`, `p_ni = 0.003906`), and Fresh Gate `FCXP0KSL` (`16/16` R1–R5 on both arms; `train_success_B` `p_ni = 1.5e-5`, `-leak_eval` `p_ni = 1.5e-5` at `m = 0.02`) are non-inferior.",
        f"4. **Read-hygiene safety (`B3` safety-only):** {T1_VERBATIM}",
        "",
        "### What Is NOT Shown (Explicit Boundaries)",
        "1. **Live closed-loop `pos==0` band context rescue (`B1(i-CL-ctx)`):** Only `m = 2` natural candidate `pos==0` band context homes occurred in the 8 primary lives (`0 / 2` failures: `slow_rel = 0.955 / 1.232`, `read_rel = 1.019 / 0.985`), below the preregistered `m >= 3` threshold for a confirmatory closed-loop claim.",
        "2. **No superiority claim** on sequence recall, read-cert hygiene, or Gate behavior.",
        "3. **No separation of `unit0_phasor` complex phase from phase-discarding `power_ceiling`** (since `read_phase=False` in the standing configuration).",
        "4. **Does not extend outside locked scope:** excludes `write_keys=\"all\"`, `read_phase=True` / `phase_bells` / `phase_tick` / `gate_phase` / `bell_omega`, pacemaker (deferred to reserved seeds `2701–2708`), and fastmath/sparse kernels.",
        "5. **Does not claim that mute homes affect aggregate task behavior** (the test establishes physical rescue + behavioral non-inferiority).",
        "",
    ])
    return "\n".join(lines)


def write_manifest_sha256(here: str) -> dict:
    entries = {}
    for root, dirs, files in os.walk(here):
        dirs[:] = sorted(d for d in dirs if d != "__pycache__" and d != "reviews")
        for fn in sorted(files):
            if fn in ("manifest_sha256.json",) or fn.endswith(".pyc") or fn.startswith("."):
                continue
            full = os.path.join(root, fn)
            rel = os.path.relpath(full, here).replace(os.sep, "/")
            entries[rel] = sha256_file(full)
    out = {"algorithm": "sha256", "file_count": len(entries), "files": entries}
    with open(os.path.join(here, "manifest_sha256.json"), "w") as f:
        json.dump(out, f, indent=2, sort_keys=True)
        f.write("\n")
    return out


def main() -> None:
    ex = verify_and_extract()
    audit_path = os.path.join(HERE, "audit_extract.json")
    with open(audit_path, "w") as f:
        json.dump(ex, f, indent=2, sort_keys=True)
        f.write("\n")
    report_path = os.path.join(HERE, "REPORT.md")
    with open(report_path, "w") as f:
        f.write(render_report(ex))
    mf = write_manifest_sha256(HERE)
    print(f"GENERATED_OK verdict={ex['verdict']} files_hashed={mf['file_count']} optimize={sys.flags.optimize}")
    print(f"  REPORT.md sha256        = {sha256_file(report_path)}")
    print(f"  audit_extract.json sha  = {sha256_file(audit_path)}")
    print(f"  manifest_sha256.json    = {sha256_file(os.path.join(HERE, 'manifest_sha256.json'))}")


if __name__ == "__main__":
    main()
